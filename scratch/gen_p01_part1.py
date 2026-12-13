import os
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

from quiz_builder_helper import save_quiz

with open('scratch/key_plan.json', 'r', encoding='utf-8') as f:
    key_plan = json.load(f)

# Helper to place options according to key_plan
def build_mcq(qid, level, lkp_source, stem, correct_text, distractors, key_pos, exp, ref):
    # distractors: list of 3 tuples (text, misconception)
    options = [None] * 4
    options[key_pos] = {"text": correct_text, "correct": True, "misconception": None}
    d_idx = 0
    for i in range(4):
        if i != key_pos:
            d_text, d_mis = distractors[d_idx]
            options[i] = {"text": d_text, "correct": False, "misconception": d_mis}
            d_idx += 1
            
    # Check length ratio
    lens = [len(opt["text"]) for opt in options]
    ratio = max(lens) / max(min(lens), 1)
    if ratio > 1.48:
        print(f"[WARN RATIO] {qid}: max={max(lens)}, min={min(lens)}, ratio={ratio:.2f}")
        
    return {
        "id": qid,
        "type": "mcq",
        "level": level,
        "lkp_source": lkp_source,
        "stem": stem,
        "options": options,
        "explanation": exp,
        "ref": ref,
        "verified": True
    }

# ==============================================================================
# PERTEMUAN 1
# ==============================================================================

# --- Subbab 1: Pengantar Analisis Algoritme dan Urgensi Efisiensi ---
p1s1_kp = key_plan["1_1"] # [pos_q1, pos_q2, pos_q3]
p1s1_q1 = build_mcq(
    "p01s01q1", "C2", None,
    "Mengapa dalam ilmu komputer teoretis, efisiensi suatu algoritme diukur berdasarkan laju pertumbuhan asimtotik fungsi dan bukan menggunakan waktu jam fisik (stopwatch)?",
    "Karena waktu fisik sangat dipengaruhi oleh spesifikasi perangkat keras, sistem operasi, dan beban memori latar belakang saat pengujian berlangsung.",
    [
        ("Karena seluruh bahasa pemrograman modern secara otomatis mengoptimasi instruksi mesin menjadi waktu konstan pada prosesor tingkat tinggi.", "Mengira compiler modern selalu mengeliminasi perbedaan kompleksitas antar algoritme."),
        ("Karena stopwatch fisik tidak memiliki presisi waktu mikrodetik yang cukup akurat untuk mencatat eksekusi instruksi perulangan sederhana.", "Menganggap kendala stopwatch hanya masalah resolusi alat ukur fisik, bukan ketergantungan arsitektur."),
        ("Karena laju pertumbuhan asimtotik dapat menghitung konsumsi energi baterai perangkat keras secara eksak pada skala industri komputasi.", "Mencampuradukkan efisiensi komputasi teoretis dengan efisiensi konsumsi daya listrik perangkat.")
    ],
    p1s1_kp[0],
    "Efisiensi teoretis mengukur performa secara bebas mesin karena waktu riil bergantung pada jenis CPU, compiler, dan kondisi sistem (lihat [[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]).",
    "[[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]"
)

p1s1_q2 = build_mcq(
    "p01s01q2", "C3", "LKP P1 no.1",
    "Variasi perbandingan algoritme LKP P1: Dua algoritme pengurutan data memiliki fungsi kebutuhan langkah T₁(n) = 4n + 15 dan T₂(n) = 2n + 45. Pada ukuran masukan n berapakah kedua algoritme membutuhkan jumlah langkah eksekusi yang tepat sama?",
    "Tepat pada ukuran masukan n = 15 elemen data",
    [
        ("Tepat pada ukuran masukan n = 30 elemen data", "Kesalahan aljabar: lupa membagi selisih konstanta dengan selisih koefisien variabel n."),
        ("Tepat pada ukuran masukan n = 20 elemen data", "Salah menghitung selisih konstanta (mengira 45 - 15 = 40 lalu dibagi 2)."),
        ("Tepat pada ukuran masukan n = 10 elemen data", "Salah memasukkan suku persamaan saat memindahkan variabel ke ruas kiri.")
    ],
    p1s1_kp[1],
    "Titik potong dicari dengan menyamakan 4n + 15 = 2n + 45, menghasilkan 2n = 30 sehingga n = 15 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]"
)

p1s1_q3 = build_mcq(
    "p01s01q3", "C4", None,
    "Seorang praktisi mengamati bahwa untuk data kecil n ≤ 20, Algoritme Kuadratik A berjalan lebih cepat daripada Algoritme Linearitmik B. Kesimpulan manakah yang paling tepat menjelaskan fenomena ini?",
    "Algoritme B memiliki konstanta pengali atau biaya inisialisasi awal yang jauh lebih besar daripada Algoritme A, meskipun laju pertumbuhannya lebih lambat.",
    [
        ("Analisis asimtotik terbukti keliru secara matematis karena pada kenyataannya algoritme kuadratik selalu lebih unggul daripada algoritme logaritmik.", "Miskonsepsi fatal: mengira anomali masukan kecil membantah kebenaran analisis asimtotik global."),
        ("Algoritme A mengalami penurunan kompleksitas otomatis menjadi konstan berkat mekanisme cache prosesor yang mengabaikan perulangan bersarang.", "Mencampuradukkan optimasi hardware level-cache dengan penurunan kelas kompleksitas esensial."),
        ("Algoritme B gagal melakukan proses kompilasi optimal sehingga eksekusinya melambat drastis pada seluruh rentang ukuran data tanpa terkecuali.", "Menyalahkan compiler tanpa memahami pengaruh dominasi konstanta suku rendah pada n kecil.")
    ],
    p1s1_kp[2],
    "Pada input kecil, suku konstanta dan suku berderajat rendah dapat mendominasi sehingga algoritme berkelas lebih tinggi bisa unggul sementara sebelum titik temu crossover n₀ (lihat [[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]).",
    "[[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]"
)

p1s1_q4 = {
    "id": "p01s01q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.1",
    "stem": "Variasi titik potong LKP P1: Diberikan Algoritme Alpha dengan T(n) = 5n - 8 dan Algoritme Beta dengan T(n) = 3n + 16. Berapakah nilai n di mana kedua algoritme memiliki beban komputasi yang identik?",
    "answer": "12",
    "accepted": ["12", "n=12", "n = 12"],
    "explanation": "Penyelesaian persamaan 5n - 8 = 3n + 16 menghasilkan 2n = 24 sehingga n = 12 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "ref": "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]",
    "verified": True
}

p1s1_q5 = {
    "id": "p01s01q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Dalam metodologi analisis algoritme bebas mesin, satuan teoretis baku yang dihitung untuk merepresentasikan waktu eksekusi tanpa memedulikan mikroprosesor fisik disebut operasi ...",
    "answer": "operasi dasar",
    "accepted": ["operasi dasar", "basic operation", "dasar", "operasi primitif"],
    "explanation": "Operasi dasar (basic operation) adalah operasi yang paling dominan berkontribusi terhadap total waktu eksekusi program (lihat [[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]).",
    "ref": "[[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]",
    "verified": True
}

p1s1_verify = """
def test_p01s01():
    # q2: 4n + 15 == 2n + 45 -> n = 15
    assert 4*15 + 15 == 2*15 + 45 == 75
    # q4: 5n - 8 == 3n + 16 -> n = 12
    assert 5*12 - 8 == 3*12 + 16 == 52
    print("P1S1 verified successfully!")

test_p01s01()
"""

save_quiz(1, 1, "Pengantar Analisis Algoritme dan Urgensi Efisiensi", "[[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]",
          [p1s1_q1, p1s1_q2, p1s1_q3, p1s1_q4, p1s1_q5], p1s1_verify)

# --- Subbab 2: Metodologi Analisis Bebas Mesin (Machine-Independent Analysis) ---
p1s2_kp = key_plan["1_2"]
p1s2_q1 = build_mcq(
    "p01s02q1", "C2", None,
    "Manakah karakteristik utama dari model komputasi teoritis Random Access Machine (RAM) yang digunakan dalam analisis algoritme standar?",
    "Instruksi dasar seperti aritmetika dan pemanggilan nilai variabel dieksekusi secara sekuensial dengan biaya satu satuan waktu seragam.",
    [
        ("Instruksi dijalankan secara paralel tak hingga pada seluruh inti prosesor fisik tanpa batasan antrean memori utama sistem.", "Mencampuradukkan model RAM abstrak dengan arsitektur komputasi kuantum paralel."),
        ("Waktu eksekusi memori selalu bervariasi bergantung pada letak fisik piringan hard drive penyimpanan magnetik eksternal komputer.", "Model RAM teoretis mengasumsikan akses memori acak seragam, bukan latency mekanik disk."),
        ("Setiap baris kode program secara otomatis membutuhkan waktu eksponensial terhadap kapasitas memori RAM terpasang di motherboard.", "Asumsi keliru mengenai hubungan kompleksitas instruksi dengan kapasitas total RAM.")
    ],
    p1s2_kp[0],
    "Model RAM mengasumsikan eksekusi instruksi primitif standar secara sekuensial dengan biaya konstan satu satuan waktu (lihat [[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]).",
    "[[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]"
)

p1s2_q2 = build_mcq(
    "p01s02q2", "C3", "LKP P1 no.3",
    "Variasi pohon keputusan LKP P1: Jika sebuah pohon analisis eksekusi memiliki faktor percabangan b = 3 dan kedalaman d = 2 (akar pada kedalaman 0), berapakah total seluruh simpul (node) dalam pohon tersebut?",
    "Tepat 13 simpul pohon komputasi",
    [
        ("Tepat 9 simpul pohon komputasi", "Hanya menghitung simpul pada tingkat terbawah (3² = 9) dan melupakan simpul induk serta akar."),
        ("Tepat 27 simpul pohon komputasi", "Salah menghitung pangkat kedalaman (menggunakan 3³ alih-alih jumlah deret hingga d=2)."),
        ("Tepat 12 simpul pohon komputasi", "Kesalahan penjumlahan deret geometri (mengabaikan simpul akar pada tingkat 0).")
    ],
    p1s2_kp[1],
    "Total simpul pohon dengan b=3 dan d=2 adalah 3⁰ + 3¹ + 3² = 1 + 3 + 9 = 13 simpul (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]] dan [[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]).",
    "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]"
)

p1s2_q3 = build_mcq(
    "p01s02q3", "C4", None,
    "Mengapa membandingkan dua algoritme semata-mata dengan mencatat runtime milidetik pada laptop penguji sering kali menghasilkan simpulan yang bias dan tidak valid?",
    "Karena hasil pencatatan waktu dipengaruhi oleh arsitektur CPU, teknik caching compiler, dan proses background sistem operasi.",
    [
        ("Karena seluruh bahasa pemrograman secara otomatis menghasilkan waktu eksekusi nol milidetik saat dieksekusi di lingkungan laptop modern.", "Klaim mustahil bahwa kode selalu selesai dalam nol waktu di laptop."),
        ("Karena model RAM melarang pencatatan waktu fisik menggunakan sistem operasi komersial apapun dalam publikasi ilmiah komputasi.", "Miskonsepsi aturan: mengira ada larangan legal sistem operasi daripada batasan validitas ilmiah."),
        ("Karena prosesor laptop tidak mampu mengeksekusi operasi aritmetika dasar biner dengan akurasi logika yang presisi dan stabil.", "Menyalahkan keandalan fisis prosesor daripada faktor reliabilitas metodologi.")
    ],
    p1s2_kp[2],
    "Uji empiris mentah tidak reliabel karena dipengaruhi oleh cache CPU, penjadwalan OS, dan spesifikasi mesin (lihat [[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]).",
    "[[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]"
)

p1s2_q4 = {
    "id": "p01s02q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.3b",
    "stem": "Variasi LKP P1 Soal 3: Pada pohon percabangan biner (b = 2), berapakah banyaknya simpul daun (leaf nodes) yang terletak tepat pada kedalaman d = 5 (di mana akar berada pada kedalaman 0)?",
    "answer": "32",
    "accepted": ["32", "32 simpul", "32 node"],
    "explanation": "Banyaknya simpul pada kedalaman d untuk pohon dengan percabangan b adalah b^d = 2^5 = 32 simpul (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]).",
    "ref": "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]",
    "verified": True
}

p1s2_q5 = {
    "id": "p01s02q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Singkatan standar untuk model komputasi teoretis sekuensial yang mengasumsikan memori dapat diakses secara seragam dalam waktu konstan tanpa hierarki cache adalah ...",
    "answer": "RAM",
    "accepted": ["RAM", "Random Access Machine"],
    "explanation": "RAM (Random Access Machine) adalah model standar yang digunakan dalam analisis kompleksitas algoritme klasik (lihat [[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]).",
    "ref": "[[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]",
    "verified": True
}

p1s2_verify = """
def test_p01s02():
    # q2: sum(3**i for i in range(3)) = 1 + 3 + 9 = 13
    assert sum(3**i for i in range(3)) == 13
    # q4: 2**5 = 32
    assert 2**5 == 32
    print("P1S2 verified successfully!")

test_p01s02()
"""

save_quiz(1, 2, "Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)", "[[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]",
          [p1s2_q1, p1s2_q2, p1s2_q3, p1s2_q4, p1s2_q5], p1s2_verify)

print("P1S1 and P1S2 done!")
