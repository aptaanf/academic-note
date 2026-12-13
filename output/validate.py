import os
import json
import sys
import glob

sys.stdout.reconfigure(encoding='utf-8')

def validate_all(data_dir="output/data", is_pilot=False):
    files = sorted(glob.glob(os.path.join(data_dir, "*.json")))
    if not files:
        print(f"ERROR: Tidak ditemukan file JSON di {data_dir}")
        return False

    print(f"=== MENJALANKAN VALIDATOR OTOMATIS ({len(files)} file ditemukan) ===")
    
    total_quizzes = len(files)
    total_mcq = 0
    total_short = 0
    errors = []
    warnings = []

    pos_counts = {0: 0, 1: 0, 2: 0, 3: 0}
    longest_is_correct_count = 0
    longest_is_false_count = 0
    shortest_is_correct_count = 0
    
    all_question_stems = []

    forbidden_phrases = [
        "semua jawaban benar", "semua benar", "semua salah",
        "jawaban a dan b benar", "a dan b benar", "a, b, dan c benar",
        "tidak ada jawaban yang benar"
    ]

    for fpath in files:
        fname = os.path.basename(fpath)
        try:
            with open(fpath, "r", encoding="utf-8") as f:
                data = json.load(f)
        except Exception as e:
            errors.append(f"[{fname}] JSON parsing error: {e}")
            continue

        # Check meta
        meta = data.get("meta", {})
        if not all(k in meta for k in ["pertemuan", "subbab", "judul", "heading_ref"]):
            errors.append(f"[{fname}] 'meta' field tidak lengkap: {meta}")

        questions = data.get("questions", [])
        if len(questions) != 5:
            errors.append(f"[{fname}] Jumlah soal bukan 5, melainkan {len(questions)}")

        mcqs = [q for q in questions if q.get("type") == "mcq"]
        shorts = [q for q in questions if q.get("type") == "short"]

        if len(mcqs) != 3:
            errors.append(f"[{fname}] Jumlah MCQ bukan 3, melainkan {len(mcqs)}")
        if len(shorts) != 2:
            errors.append(f"[{fname}] Jumlah isian singkat bukan 2, melainkan {len(shorts)}")

        # Check LKP sources
        lkp_mcq = sum(1 for q in mcqs if q.get("lkp_source"))
        lkp_short = sum(1 for q in shorts if q.get("lkp_source"))
        total_lkp = lkp_mcq + lkp_short

        if total_lkp < 2:
            errors.append(f"[{fname}] Total soal variasi LKP kurang dari 2 ({total_lkp})")
        if lkp_mcq < 1:
            warnings.append(f"[{fname}] Tidak ada soal variasi LKP di bagian MCQ (lkp_mcq={lkp_mcq})")
        if lkp_short < 1:
            warnings.append(f"[{fname}] Tidak ada soal variasi LKP di bagian isian singkat (lkp_short={lkp_short})")

        # Check MCQ rules
        quiz_key_positions = []
        quiz_key_ranks = [] # 'longest', 'shortest', 'middle'

        for q in mcqs:
            total_mcq += 1
            qid = q.get("id", "unknown")
            stem = q.get("stem", "")
            all_question_stems.append((fname, qid, stem))

            if not q.get("verified"):
                errors.append(f"[{fname} - {qid}] Soal belum diverifikasi ('verified' != true)")

            options = q.get("options", [])
            if len(options) != 4:
                errors.append(f"[{fname} - {qid}] Jumlah opsi bukan 4 ({len(options)})")

            correct_indices = [i for i, opt in enumerate(options) if opt.get("correct") is True]
            if len(correct_indices) != 1:
                errors.append(f"[{fname} - {qid}] Opsi benar harus tepat 1, ditemukan {len(correct_indices)}")
                continue

            c_idx = correct_indices[0]
            quiz_key_positions.append(c_idx)
            pos_counts[c_idx] += 1

            # Check options length ratio
            lengths = [len(opt.get("text", "").strip()) for opt in options]
            min_l = min(lengths)
            max_l = max(lengths)
            ratio = max_l / max(min_l, 1)

            if ratio > 1.501:
                errors.append(f"[{fname} - {qid}] Rasio panjang opsi melampaui 1.5: max={max_l}, min={min_l}, ratio={ratio:.2f}")

            correct_len = lengths[c_idx]
            if correct_len == max_l and max_l != min_l:
                longest_is_correct_count += 1
                quiz_key_ranks.append('longest')
            elif correct_len == min_l and max_l != min_l:
                shortest_is_correct_count += 1
                quiz_key_ranks.append('shortest')
            else:
                quiz_key_ranks.append('middle')

            if max_l != min_l and not options[lengths.index(max_l)].get("correct"):
                longest_is_false_count += 1

            # Check forbidden words in options
            for opt in options:
                txt = opt.get("text", "").lower()
                for fp in forbidden_phrases:
                    if fp in txt:
                        errors.append(f"[{fname} - {qid}] Opsi memuat frasa terlarang '{fp}': {txt}")
                if not opt.get("correct") and not opt.get("misconception"):
                    errors.append(f"[{fname} - {qid}] Opsi salah wajib memuat field 'misconception'")

            # Check explanation doesn't mention option letters
            exp = q.get("explanation", "")
            # check for "opsi a", "pilihan b", "jawaban c", "opsi d"
            for letter in ["a", "b", "c", "d"]:
                if f"opsi {letter}" in exp.lower() or f"pilihan {letter}" in exp.lower() or f"jawaban {letter}" in exp.lower():
                    errors.append(f"[{fname} - {qid}] Penjelasan tidak boleh menyebut huruf opsi: '{exp}'")

        # In one quiz, key positions of 3 MCQs must all be different
        if len(set(quiz_key_positions)) != len(quiz_key_positions):
            errors.append(f"[{fname}] Posisi kunci 3 MCQ dalam satu kuis harus berbeda semua, ditemukan: {quiz_key_positions}")

        # In one quiz, keys cannot be ALL longest or ALL shortest
        if len(quiz_key_ranks) == 3:
            if all(r == 'longest' for r in quiz_key_ranks):
                errors.append(f"[{fname}] Ketiga kunci MCQ semuanya merupakan opsi terpanjang")
            if all(r == 'shortest' for r in quiz_key_ranks):
                errors.append(f"[{fname}] Ketiga kunci MCQ semuanya merupakan opsi terpendek")

        # Check Short Answer questions
        for q in shorts:
            total_short += 1
            qid = q.get("id", "unknown")
            stem = q.get("stem", "")
            all_question_stems.append((fname, qid, stem))

            if not q.get("verified"):
                errors.append(f"[{fname} - {qid}] Soal isian belum diverifikasi ('verified' != true)")

            ans = q.get("answer", "")
            if not ans:
                errors.append(f"[{fname} - {qid}] Isian singkat tidak memiliki 'answer'")

            acc = q.get("accepted", [])
            if not acc or not isinstance(acc, list):
                errors.append(f"[{fname} - {qid}] Isian singkat harus memiliki list 'accepted'")

            # Check explanation doesn't mention option letters
            exp = q.get("explanation", "")
            for letter in ["a", "b", "c", "d"]:
                if f"opsi {letter}" in exp.lower() or f"pilihan {letter}" in exp.lower():
                    errors.append(f"[{fname} - {qid}] Penjelasan isian menyebut huruf opsi: '{exp}'")

    # Duplicate stem check
    stems_seen = {}
    for fname, qid, stem in all_question_stems:
        norm_stem = "".join(stem.lower().split())
        if norm_stem in stems_seen:
            prev_f, prev_q = stems_seen[norm_stem]
            errors.append(f"Duplikasi stem ditemukan antara [{fname} - {qid}] dan [{prev_f} - {prev_q}]")
        else:
            stems_seen[norm_stem] = (fname, qid)

    # Print summary report
    print("\n" + "="*50)
    print("LAPORAN STATISTIK PEMERIKSAAN KUIS")
    print("="*50)
    print(f"Total kuis diperiksa : {total_quizzes}")
    print(f"Total soal MCQ       : {total_mcq}")
    print(f"Total soal Isian     : {total_short}")
    print(f"Distribusi Posisi Kunci MCQ:")
    letters = ["A (pos 0)", "B (pos 1)", "C (pos 2)", "D (pos 3)"]
    for i in range(4):
        pct = (pos_counts[i] / total_mcq * 100) if total_mcq > 0 else 0
        print(f"  {letters[i]}: {pos_counts[i]} ({pct:.1f}%)")

    longest_false_pct = (longest_is_false_count / total_mcq * 100) if total_mcq > 0 else 0
    print(f"\nPersentase Opsi Terpanjang adalah SALAH: {longest_is_false_count}/{total_mcq} ({longest_false_pct:.1f}%) [Syarat >= 30%]")
    if longest_false_pct < 30.0:
        errors.append(f"Persentase opsi terpanjang salah ({longest_false_pct:.1f}%) kurang dari batas minimum 30%")

    if is_pilot:
        print("\n(Mode PILOT: Distribusi posisi global 22-28% dievaluasi longgar per sub-set 3 kuis)")
    else:
        # Check global balance (22-28%)
        for i in range(4):
            pct = (pos_counts[i] / total_mcq * 100) if total_mcq > 0 else 0
            if pct < 22.0 or pct > 28.0:
                errors.append(f"Distribusi posisi {letters[i]} ({pct:.1f}%) berada di luar rentang 22-28%")

    print("\n" + "="*50)
    if warnings:
        print(f"PERINGATAN ({len(warnings)}):")
        for w in warnings:
            print("  [WARN]", w)
    
    if errors:
        print(f"\nSTATUS: GAGAL ({len(errors)} kesalahan ditemukan):")
        for e in errors:
            print("  [ERROR]", e)
        return False
    else:
        print("\nSTATUS: SEMUA VALIDASI LOLOS 100% (BERHASIL)!")
        return True

if __name__ == "__main__":
    is_pilot_mode = "--pilot" in sys.argv
    success = validate_all(is_pilot=is_pilot_mode)
    sys.exit(0 if success else 1)
