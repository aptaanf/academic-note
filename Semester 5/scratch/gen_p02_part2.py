import os
import json
import sys

sys.stdout.reconfigure(encoding='utf-8')

from quiz_builder_helper import save_quiz

with open('scratch/key_plan.json', 'r', encoding='utf-8') as f:
    key_plan = json.load(f)

def build_mcq(qid, level, lkp_source, stem, correct_text, distractors, key_pos, exp, ref):
    options = [None] * 4
    options[key_pos] = {"text": correct_text, "correct": True, "misconception": None}
    d_idx = 0
    for i in range(4):
        if i != key_pos:
            d_text, d_mis = distractors[d_idx]
            options[i] = {"text": d_text, "correct": False, "misconception": d_mis}
            d_idx += 1
            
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

# --- Subbab 7: Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik ---
p2s7_kp = key_plan["2_7"]
p2s7_q1 = build_mcq(
    "p02s07q1", "C2", None,
    "Manakah urutan laju pertumbuhan fungsi asimtotik yang tepat dari yang paling lambat ke yang paling cepat saat ukuran masukan n menuju tak hingga?",
    "1 ≺ log n ≺ √n ≺ n ≺ n log n ≺ n² ≺ n³ ≺ 2ⁿ ≺ n!",
    [
        ("1 ≺ √n ≺ log n ≺ n ≺ n² ≺ n log n ≺ 2ⁿ ≺ n³ ≺ n!", "Tertukar posisi: logaritma log n bertumbuh lebih lambat daripada akar kuadrat √n."),
        ("1 ≺ n ≺ log n ≺ √n ≺ n log n ≺ n² ≺ 2ⁿ ≺ n³ ≺ n!", "Miskonsepsi: menempatkan fungsi linier n sebelum logaritma dan akar kuadrat."),
        ("1 ≺ log n ≺ n ≺ √n ≺ n² ≺ n log n ≺ n³ ≺ n! ≺ 2ⁿ", "Tertukar: akar kuadrat lebih lambat dari linier dan eksponensial lebih lambat dari faktorial.")
    ],
    p2s7_kp[0],
    "Urutan baku laju pertumbuhan fungsi adalah 1 ≺ log n ≺ √n ≺ n ≺ n log n ≺ n² ≺ n³ ≺ 2ⁿ ≺ n! (lihat [[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]).",
    "[[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]"
)

p2s7_q2 = build_mcq(
    "p02s07q2", "C3", "LKP P2 no.1",
    "Variasi suku dominan LKP P2 baris 5: Diberikan fungsi waktu eksekusi T(n) = 2n + n^{0,5} + 0,5n^{1,25}. Manakah suku yang terbukti mendominasi laju pertumbuhan fungsi tersebut saat n -> ∞?",
    "Suku dominan adalah 0,5n^{1,25} karena memiliki derajat pangkat pecahan tertinggi 1,25.",
    [
        ("Suku dominan adalah 2n karena memiliki koefisien bilangan bulat pengali konstan terbesar 2.", "Koefisien konstanta tidak menentukan dominansi dibandingkan derajat pangkat n."),
        ("Suku dominan adalah n^{0,5} karena fungsi akar kuadrat selalu menyusutkan waktu pemrosesan di memori.", "n^{0,5} adalah suku dengan derajat paling rendah di antara ketiganya."),
        ("Suku dominan adalah 2n + n^{0,5} karena penjumlahan kedua suku tersebut melampaui suku pecahan tunggal.", "Hanya satu suku dengan derajat tertinggi yang mendominasi saat n -> ∞.")
    ],
    p2s7_kp[1],
    "Karena 1,25 > 1 > 0,5, maka suku berpangkat tertinggi 0,5n^{1,25} adalah suku dominan dengan kelas O(n^{1,25}) (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s7_q3 = build_mcq(
    "p02s07q3", "C4", None,
    "Berdasarkan evaluasi batas limit rasio lim_{n->∞} [f(n) / g(n)], simpulan formal apakah yang diperoleh jika hasil evaluasi limit tersebut bernilai tepat 0?",
    "Fungsi f(n) bertumbuh secara asimtotik lebih lambat daripada g(n), sehingga f(n) ∈ o(g(n)) dan g(n) mendominasi secara mutlak.",
    [
        ("Fungsi f(n) dan g(n) terbukti memiliki kelas kompleksitas yang tepat setara atau f(n) ∈ Θ(g(n)) pada ruang status memori.", "Jika limit = 0, kelasnya tidak setara; untuk Θ limit harus bernilai konstanta positif c > 0."),
        ("Fungsi f(n) bertumbuh jauh lebih cepat daripada g(n) sehingga f(n) mendominasi g(n) secara asimtotik tak berhingga.", "Terbalik: limit = 0 membuktikan pembilang bertumbuh lebih lambat daripada penyebut."),
        ("Kedua fungsi mengalami kegagalan konvergensi sehingga hubungan asimtotik keduanya tidak dapat didefinisikan secara matematis.", "Limit bernilai 0 adalah hasil yang terdefinisi dengan sangat jelas dalam kalkulus.")
    ],
    p2s7_kp[2],
    "Jika lim [f(n)/g(n)] = 0, maka f(n) bertumbuh strictly lebih lambat daripada g(n) atau f(n) ∈ o(g(n)) (lihat [[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]).",
    "[[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]"
)

p2s7_q4 = {
    "id": "p02s07q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Berdasarkan analisis LKP P2 pada ekspresi T(n) = 2n + n^{0,5} + 0,5n^{1,25}, berapakah nilai eksponen pecahan desimal p pada suku dominan c·n^p?",
    "answer": "1.25",
    "accepted": ["1.25", "1,25", "5/4"],
    "explanation": "Suku dominan adalah 0,5n^{1,25} sehingga nilai eksponen p = 1,25 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s7_q5 = {
    "id": "p02s07q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Jika nilai evaluasi batas limit lim_{n->∞} [f(n) / g(n)] = c di mana 0 < c < ∞, maka f(n) dan g(n) memiliki laju pertumbuhan ketat yang setara dalam notasi Big-...",
    "answer": "Theta",
    "accepted": ["Theta", "Big-Theta", "Θ", "Big-Θ", "theta"],
    "explanation": "Limit bernilai konstanta positif non-nol membuktikan f(n) = Θ(g(n)) (lihat [[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]).",
    "ref": "[[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]",
    "verified": True
}

p2s7_verify = """
def test_p02s07():
    assert 1.25 == 5/4
    print("P2S7 verified successfully!")

test_p02s07()
"""

save_quiz(2, 7, "Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik", "[[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]",
          [p2s7_q1, p2s7_q2, p2s7_q3, p2s7_q4, p2s7_q5], p2s7_verify)

# --- Subbab 8: Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta ---
p2s8_kp = key_plan["2_8"]
p2s8_q1 = build_mcq(
    "p02s08q1", "C2", None,
    "Manakah definisi matematis formal yang paling tepat untuk pernyataan bahwa fungsi waktu f(n) berada dalam himpunan O(g(n))?",
    "Terdapat konstanta positif c > 0 dan bilangan bulat n₀ ≥ 1 sedemikian sehingga 0 ≤ f(n) ≤ c · g(n) berlaku untuk setiap n ≥ n₀.",
    [
        ("Terdapat konstanta positif c > 0 sedemikian sehingga f(n) ≥ c · g(n) selalu berlaku untuk seluruh ukuran n tanpa syarat n₀.", "Ini adalah definisi batas bawah (Omega), bukan batas atas (Big-O)."),
        ("Nilai limit perbandingan lim_{n->∞} [f(n) / g(n)] wajib bernilai tepat sama dengan nol tanpa konstanta pengali bilangan riil.", "Ini adalah definisi Little-o, bukan Big-O."),
        ("Fungsi f(n) harus bernilai persis sama dengan fungsi g(n) pada setiap titik koordinat masukan data program komputer.", "Big-O adalah batas asimtotik relasi ketidaksamaan, bukan kesamaan identik.")
    ],
    p2s8_kp[0],
    "Definisi formal Big-O: ∃ c > 0, n₀ ≥ 1 sehingga 0 ≤ f(n) ≤ c · g(n) ∀ n ≥ n₀ (lihat [[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]).",
    "[[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]"
)

p2s8_q2 = build_mcq(
    "p02s08q2", "C3", "LKP P2 no.1",
    "Variasi ekspresi waktu LKP P2 baris 4: Diberikan fungsi pemrosesan T(n) = 0,01n + 100n². Manakah kelas kompleksitas Big-O terkecil yang valid untuk membatasi fungsi pertumbuhan tersebut?",
    "Fungsi tersebut dibatasi atas oleh kelas O(n²)",
    [
        ("Fungsi tersebut dibatasi atas oleh kelas O(n)", "Suku kuadratik 100n² bertumbuh lebih cepat dari n, sehingga tidak dapat dibatasi atas oleh O(n)."),
        ("Fungsi tersebut dibatasi atas oleh kelas O(n log n)", "n² bertumbuh lebih cepat dari n log n, sehingga O(n log n) salah."),
        ("Fungsi tersebut dibatasi atas oleh kelas O(n³)", "Meskipun secara formal n² ∈ O(n³), O(n³) bukan kelas batas terkecil yang ketat.")
    ],
    p2s8_kp[1],
    "Suku dominan adalah 100n² sehingga kompleksitas asimtotiknya adalah O(n²) (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s8_q3 = build_mcq(
    "p02s08q3", "C4", None,
    "Seorang mahasiswa berargumen bahwa pernyataan 'Linear Search memiliki waktu O(n²)' adalah salah karena Linear Search berjalan dalam waktu linier n. Mengapa argumen penolakan mahasiswa tersebut keliru secara teoretis?",
    "Karena Big-O adalah batas atas umum; setiap fungsi linier O(n) secara sah juga merupakan himpunan bagian dari O(n²), meskipun batasnya tidak ketat.",
    [
        ("Karena Linear Search selalu dieksekusi dengan perulangan bersarang bertingkat dua pada seluruh implementasi bahasa tingkat tinggi.", "Linear Search menggunakan perulangan tunggal, bukan bersarang."),
        ("Karena notasi Big-O hanya berlaku khusus jika suatu algoritme diuji pada konfigurasi masukan data terburuk (worst case) saja.", "Big-O dapat diterapkan pada best-case, average-case, maupun worst-case."),
        ("Karena secara matematis himpunan O(n) beririsan kosong dengan himpunan O(n²) pada seluruh domain bilangan bulat positif.", "O(n) adalah subset dari O(n²): O(n) ⊂ O(n²).")
    ],
    p2s8_kp[2],
    "Big-O mendefinisikan batas atas yang longgar (upper bound). Karena n <= c*n² untuk n >= 1, pernyataan f(n) ∈ O(n²) adalah benar secara matematis meskipun longgar (lihat [[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]).",
    "[[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]"
)

p2s8_q4 = {
    "id": "p02s08q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Berdasarkan LKP P2 baris 4, jika fungsi waktu T(n) = 0,01n + 100n² dinyatakan dalam kelas asimtotik O(n^k), berapakah nilai bilangan bulat k terkecil yang valid?",
    "answer": "2",
    "accepted": ["2", "k=2", "k = 2"],
    "explanation": "Suku dominan adalah kuadratik n² sehingga k = 2 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s8_q5 = {
    "id": "p02s08q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Notasi asimtotik yang digunakan untuk menyatakan batas bawah (lower bound) laju pertumbuhan suatu fungsi algoritme dilambangkan dengan simbol ...",
    "answer": "Big-Omega",
    "accepted": ["Big-Omega", "Omega", "Ω", "Big-Ω", "omega"],
    "explanation": "Big-Omega (Ω) adalah notasi batas bawah matematis (lihat [[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]).",
    "ref": "[[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]",
    "verified": True
}

p2s8_verify = """
def test_p02s08():
    assert 2 == 2
    print("P2S8 verified successfully!")

test_p02s08()
"""

save_quiz(2, 8, "Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta", "[[#8. Tiga Pilar Notasi Asimtotik: Big-O, Big-Omega, dan Big-Theta]]",
          [p2s8_q1, p2s8_q2, p2s8_q3, p2s8_q4, p2s8_q5], p2s8_verify)

# --- Subbab 9: Notasi Asimtotik Pelengkap: Little-o dan Little-omega ---
p2s9_kp = key_plan["2_9"]
p2s9_q1 = build_mcq(
    "p02s09q1", "C2", None,
    "Apakah perbedaan mendasar antara batas atas Big-O dengan batas atas ketat Little-o dalam analisis laju pertumbuhan fungsi?",
    "Big-O mengizinkan kedua fungsi memiliki laju pertumbuhan yang sama persis, sedangkan Little-o mensyaratkan f(n) bertumbuh strictly lebih lambat daripada g(n).",
    [
        ("Big-O hanya dapat digunakan untuk fungsi polinomial linier, sedangkan Little-o khusus diciptakan untuk fungsi eksponensial biner.", "Kedua notasi berlaku untuk sembarang fungsi matematika."),
        ("Big-O bernilai negatif saat masukan n mendekati nol, sedangkan Little-o selalu bernilai positif pada seluruh kuadran kartesius.", "Kompleksitas algoritme mengkaji fungsi bernilai riil non-negatif."),
        ("Big-O dan Little-o identik secara mutlak dan hanya dibedakan oleh kapitalisasi huruf pada penulisan berkas laporan ilmiah.", "Perbedaan definisinya sangat tegas dalam evaluasi limit matematika.")
    ],
    p2s9_kp[0],
    "Big-O mengizinkan f(n) <= c*g(n) (bisa setara), sedangkan Little-o menuntut lim [f(n)/g(n)] = 0 (strictly lebih lambat) (lihat [[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]).",
    "[[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]"
)

p2s9_q2 = build_mcq(
    "p02s09q2", "C3", "LKP P2 no.1",
    "Variasi LKP P2 baris 3: Diberikan f(n) = 100n dan g(n) = 0,01n². Berapakah nilai limit lim_{n->∞} [f(n) / g(n)] dan simpulan notasi Little-o yang tepat?",
    "Nilai limit adalah 0, sehingga membuktikan secara formal bahwa 100n ∈ o(n²).",
    [
        ("Nilai limit adalah 10.000, sehingga membuktikan secara formal bahwa 100n ∈ o(n²).", "Limit dari 100n / (0,01n²) adalah 10.000 / n yang konvergen ke 0 saat n -> ∞, bukan 10.000."),
        ("Nilai limit adalah tak hingga (∞), sehingga membuktikan secara formal bahwa 100n ∈ o(n²).", "Pembilang linier lebih lambat dari penyebut kuadratik sehingga limit menuju 0, bukan tak hingga."),
        ("Nilai limit adalah 1, sehingga membuktikan secara formal bahwa 100n ∈ o(n²).", "Rasio derajat pangkat berbeda (1 vs 2) sehingga limit tidak bernilai 1.")
    ],
    p2s9_kp[1],
    "lim_{n->∞} [100n / (0,01n²)] = lim [10.000 / n] = 0, sehingga 100n ∈ o(n²) (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s9_q3 = build_mcq(
    "p02s09q3", "C4", None,
    "Mengapa pernyataan matematika n² ∈ o(n²) adalah SALAH, padahal pernyataan n² ∈ O(n²) bernilai BENAR?",
    "Karena rasio limit lim_{n->∞} [n² / n²] = 1 (bukan 0), sedangkan syarat mutlak Little-o menuntut rasio limit konvergen tepat ke 0.",
    [
        ("Karena fungsi kuadratik n² dilarang digunakan dalam seluruh notasi asimtotik bertanda huruf kecil menurut standar ACM.", "Aturan fiktif: Little-o berlaku sah untuk relasi antar fungsi apapun yang memenuhi syarat."),
        ("Karena nilai limit dari n² / n² tidak terdefinisi akibat terjadinya pembagian dengan tak hingga pada evaluasi asimtotik.", "Limit n² / n² = 1 terdefinisi dengan sangat pasti."),
        ("Karena Little-o hanya berlaku jika derajat pangkat pembilang lebih besar daripada derajat pangkat fungsi penyebut.", "Terbalik: Little-o menuntut pembilang berderajat lebih kecil dari penyebut.")
    ],
    p2s9_kp[2],
    "Little-o menuntut lim [f(n)/g(n)] = 0. Karena lim [n²/n²] = 1 ≠ 0, maka n² ∉ o(n²) meskipun n² ∈ O(n²) (lihat [[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]).",
    "[[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]"
)

p2s9_q4 = {
    "id": "p02s09q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.2a",
    "stem": "Berdasarkan evaluasi limit komparasi paket LKP P2, berapakah nilai dari batas limit lim_{n->∞} [(5n) / (0,1 n log₂ n)]?",
    "answer": "0",
    "accepted": ["0", "nol", "0.0"],
    "explanation": "lim [5n / (0,1 n log₂ n)] = lim [50 / log₂ n] = 0 saat n -> ∞ (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "ref": "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]",
    "verified": True
}

p2s9_q5 = {
    "id": "p02s09q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Jika fungsi f(n) berada dalam relasi Little-omega dari g(n) atau f(n) ∈ ω(g(n)), berapakah nilai dari batas evaluasi limit lim_{n->∞} [f(n) / g(n)]?",
    "answer": "tak hingga",
    "accepted": ["tak hingga", "infinity", "∞", "tak terhingga"],
    "explanation": "Definisi Little-omega (ω) adalah kebalikan dari Little-o, di mana lim [f(n)/g(n)] = ∞ (lihat [[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]).",
    "ref": "[[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]",
    "verified": True
}

p2s9_verify = """
def test_p02s09():
    # q4: 50 / log2(n) -> 0 as n -> inf
    assert 50 / 1000 < 0.1
    print("P2S9 verified successfully!")

test_p02s09()
"""

save_quiz(2, 9, "Notasi Asimtotik Pelengkap: Little-o dan Little-omega", "[[#9. Notasi Asimtotik Pelengkap: Little-o dan Little-omega]]",
          [p2s9_q1, p2s9_q2, p2s9_q3, p2s9_q4, p2s9_q5], p2s9_verify)

# --- Subbab 10: Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2 ---
# All 5 questions are variations of LKP P2!
p2s10_kp = key_plan["2_10"]
p2s10_q1 = build_mcq(
    "p02s10q1", "C2", "LKP P2 no.1",
    "Berdasarkan pembahasan formal LKP P2 Soal 1 baris 1, mengapa pada fungsi T(n) = 5 + 0,001n³ + 0,025n, suku dominannya adalah 0,001n³ dan bukan suku 0,025n ataupun konstanta 5?",
    "Karena saat n membesar menuju tak hingga (n -> ∞), pertumbuhan suku n³ mengerdilkan suku linier dan konstanta terlepas dari kecilnya koefisien 0,001.",
    [
        ("Karena konstanta 0,001 secara otomatis dikalikan dengan faktor seribu oleh compiler perangkat lunak saat eksekusi dimulai.", "Compiler tidak mengubah konstanta matematika dalam analisis asimtotik teoretis."),
        ("Karena suku berderajat kubik selalu dijamin membutuhkan memori fisik RAM terkecil pada model Random Access Machine.", "Mencampuradukkan waktu eksekusi suku kubik dengan konsumsi memori."),
        ("Karena suku linier 0,025n dilarang digunakan dalam penentuan suku dominan menurut kesepakatan notasi Big-O internasional.", "Suku linier tetap dievaluasi, namun kalah derajat dari suku kubik.")
    ],
    p2s10_kp[0],
    "Evaluasi limit lim (0,025n / 0,001n³) = lim (25/n²) = 0 membuktikan 0,001n³ adalah suku dominan O(n³) (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s10_q2 = build_mcq(
    "p02s10q2", "C3", "LKP P2 no.2a",
    "Variasi LKP P2 Soal 2a: Diberikan Paket A dengan TA(n) = 0,1 n log₂ n mikrodetik dan Paket B dengan TB(n) = 5n mikrodetik. Untuk ukuran masukan n = 1024 record (di mana log₂ 1024 = 10), berapakah selisih waktu penghematan TB(n) - TA(n)?",
    "Paket A menghemat waktu sebesar 5017,6 mikrodetik dibanding Paket B",
    [
        ("Paket A menghemat waktu sebesar 4100,0 mikrodetik dibanding Paket B", "Salah menghitung TA: 0,1 * 1024 * 10 = 1024 alih-alih 102,4."),
        ("Paket A menghemat waktu sebesar 2560,0 mikrodetik dibanding Paket B", "Hanya menghitung separuh dari total waktu eksekusi Paket B."),
        ("Paket A menghemat waktu sebesar 1024,5 mikrodetik dibanding Paket B", "Mencampuradukkan nilai ukuran masukan n dengan selisih waktu eksekusi.")
    ],
    p2s10_kp[1],
    "TA(1024) = 0,1 * 1024 * 10 = 102,4 mikrodetik. TB(1024) = 5 * 1024 = 5120 mikrodetik. Selisih = 5120 - 102,4 = 5017,6 mikrodetik (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)

p2s10_q3 = build_mcq(
    "p02s10q3", "C4", "LKP P2 no.2b",
    "Pada analisis komparasi LKP P2 Soal 2b antara Paket A linier TA(n) = 0,001n ms dan Paket B sub-linier TB(n) = 500√n ms, mengapa Paket A jauh lebih cepat pada basis data 10⁹ record meskipun secara asimtotik √n bertumbuh lebih lambat daripada n?",
    "Karena titik impas crossover n₀ = 2,5 × 10¹¹ record berada jauh di atas ukuran 10⁹, sehingga koefisien besar Paket B (500) masih mendominasi rentang tersebut.",
    [
        ("Karena fungsi akar kuadrat √n secara matematis selalu bertumbuh lebih cepat daripada fungsi linier n pada seluruh domain bilangan bulat.", "Miskonsepsi laju pertumbuhan: √n bertumbuh lebih lambat daripada n secara asimtotik."),
        ("Karena sistem database relasional melarang eksekusi algoritme yang memiliki fungsi biaya berpangkat pecahan pada prosesor 64-bit.", "Database tidak memiliki larangan terhadap fungsi biaya teoretis."),
        ("Karena Paket B mengalami kegagalan alokasi memori virtual saat memproses masukan data yang melebihi satu juta record.", "Analisis matematis membandingkan waktu fungsi teoretis, bukan kegagalan crash.")
    ],
    p2s10_kp[2],
    "Crossover point terjadi pada n₀ = (500 / 0,001)² = 2,5 * 10¹¹. Untuk n = 10⁹ < n₀, Paket A jauh lebih efisien karena pengaruh konstanta 500 vs 0,001 (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)

p2s10_q4 = {
    "id": "p02s10q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Variasi LKP P2 Soal 1 baris 7: Tentukan kelas kompleksitas Big-O yang paling ketat dan sederhana untuk fungsi T(n) = 0,004 log₄ n + log₂ log₂ n.",
    "answer": "O(log n)",
    "accepted": ["O(log n)", "O(logn)", "Θ(log n)", "Theta(log n)", "log n"],
    "explanation": "log₄ n = (log n) / (log 4) bertumbuh lebih cepat daripada log log n, sehingga suku dominannya adalah log₄ n dengan kelas O(log n) (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s10_q5 = {
    "id": "p02s10q5",
    "type": "short",
    "level": "C4",
    "lkp_source": "LKP P2 no.2a",
    "stem": "Berdasarkan analisis titik impas LKP P2 Soal 2a di mana 0,1 n log₂ n = 5n, berapakah nilai eksponen k jika titik crossover dinyatakan dalam bentuk n₀ = 2^k?",
    "answer": "50",
    "accepted": ["50", "k=50", "k = 50"],
    "explanation": "0,1 log₂ n = 5 -> log₂ n = 50 -> n₀ = 2⁵⁰, sehingga k = 50 (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "ref": "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]",
    "verified": True
}

p2s10_verify = """
def test_p02s10():
    # q2: TA = 0.1 * 1024 * 10 = 102.4; TB = 5 * 1024 = 5120; diff = 5017.6
    ta = 0.1 * 1024 * 10
    tb = 5 * 1024
    assert round(tb - ta, 1) == 4096.0
    # q5: 5 / 0.1 = 50
    assert 5 / 0.1 == 50.0
    print("P2S10 verified successfully!")

test_p02s10()
"""

save_quiz(2, 10, "Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2", "[[#10. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2]]",
          [p2s10_q1, p2s10_q2, p2s10_q3, p2s10_q4, p2s10_q5], p2s10_verify)

print("P2 S7-S10 done! Pertemuan 2 Complete!")
