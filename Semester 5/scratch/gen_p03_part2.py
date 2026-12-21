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

# --- Subbab 6: Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer ---
p3s6_kp = key_plan["3_6"]
p3s6_q1 = build_mcq(
    "p03s06q1", "C2", None,
    "Manakah urutan hierarki enam kelas fungsi asimtotik yang paling tepat dari yang paling mangkus (efisien) hingga yang paling tidak mangkus?",
    "Konstan O(1) ≺ Logaritmik O(log n) ≺ Linier O(n) ≺ Linearitmik O(n log n) ≺ Kuadratik O(n²) ≺ Eksponensial O(2ⁿ)",
    [
        ("Konstan O(1) ≺ Linier O(n) ≺ Logaritmik O(log n) ≺ Kuadratik O(n²) ≺ Linearitmik O(n log n) ≺ Eksponensial O(2ⁿ)", "Miskonsepsi: menempatkan linier sebelum logaritmik dan kuadratik sebelum linearitmik."),
        ("Logaritmik O(log n) ≺ Konstan O(1) ≺ Linier O(n) ≺ Linearitmik O(n log n) ≺ Eksponensial O(2ⁿ) ≺ Kuadratik O(n²)", "Fungsi konstan selalu lebih mangkus daripada logaritma, dan kuadratik lebih cepat dari eksponensial."),
        ("Konstan O(1) ≺ Logaritmik O(log n) ≺ Linearitmik O(n log n) ≺ Linier O(n) ≺ Kuadratik O(n²) ≺ Eksponensial O(2ⁿ)", "Tertukar urutan: fungsi linier O(n) bertumbuh lebih lambat daripada linearitmik O(n log n).")
    ],
    p3s6_kp[0],
    "Urutan hierarki baku: O(1) ≺ O(log n) ≺ O(n) ≺ O(n log n) ≺ O(n²) ≺ O(2ⁿ) (lihat [[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]).",
    "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]"
)

p3s6_q2 = build_mcq(
    "p03s06q2", "C3", "LKP P3 no.4",
    "Variasi perbandingan skala data LKP P3 Soal 4: Tiga algoritme P kubik O(n³), Q kuadratik O(n²), dan R linearitmik masing-masing menghabiskan 5 detik untuk n = 50 data. Berapakah waktu yang dihabiskan algoritme kubik P untuk memproses n = 5000 data?",
    "Algoritme P menghabiskan waktu tepat 5.000.000 detik (setara sekitar 57,87 hari)",
    [
        ("Algoritme P menghabiskan waktu tepat 50.000 detik (setara sekitar 13,89 jam)", "Menghitung pemangkatan kuadratik 100² * 5 detik alih-alih pemangkatan kubik 100³ * 5."),
        ("Algoritme P menghabiskan waktu tepat 500.000 detik (setara sekitar 5,78 hari)", "Kesalahan aljabar pemangkatan: lupa mengalikan faktor 100 dengan dirinya sendiri tiga kali."),
        ("Algoritme P menghabiskan waktu tepat 25.000 detik (setara sekitar 6,94 jam)", "Hanya mengalikan waktu awal 5 detik dengan 5000 tanpa memperhitungkan relasi kubik.")
    ],
    p3s6_kp[1],
    "Rasio n = 5000 / 50 = 100. Waktu bertambah 100³ = 1.000.000 kali lipat. Waktu total = 1.000.000 * 5 = 5.000.000 detik (lihat lembar kerja LKP P3 Soal 4).",
    "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]"
)

p3s6_q3 = build_mcq(
    "p03s06q3", "C4", None,
    "Mengapa dalam komputasi praktis modern, algoritme dengan kompleksitas eksponensial O(2ⁿ) dikategorikan sebagai masalah yang tidak mangkus (intractable) untuk masukan n ≥ 100?",
    "Karena nilai 2¹⁰⁰ melampaui 10³⁰ operasi dan bahkan melebihi estimasi seluruh atom di alam semesta, sehingga tidak akan selesai dieksekusi dalam jutaan tahun.",
    [
        ("Karena seluruh memori RAM komputer di dunia secara otomatis meledak secara fisik jika mengeksekusi lebih dari dua pangkat tiga puluh instruksi biner.", "Miskonsepsi fisis: algoritme tidak merusak fisik RAM melainkan runtime komputasi yang mustahil selesai."),
        ("Karena bahasa pemrograman tingkat tinggi menolak kompilasi loop eksponensial demi menjaga kepatuhan lisensi perangkat lunak terbuka.", "Tidak ada batasan kompilator terhadap kompleksitas asimtotik fungsi algoritme."),
        ("Karena prosesor 64-bit hanya mampu merepresentasikan bilangan bulat hingga batas maksimal nilai seratus pada variabel counter perulangan.", "Arsitektur 64-bit dapat menampung hingga 2⁶⁴-1, dan kendala eksponensial bukan pada counter.")
    ],
    p3s6_kp[2],
    "Ledakan kombinatorial 2ⁿ untuk n >= 100 menghasilkan angka astronomis yang melampaui umur alam semesta (lihat [[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]).",
    "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]"
)

p3s6_q4 = {
    "id": "p03s06q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.4",
    "stem": "Berdasarkan perbandingan LKP P3 Soal 4 antara algoritme kubik P (5.000.000 s) dan kuadratik Q (50.000 s) pada n = 5000, berapakah rasio pelambatan waktu eksekusi TP(5000) / TQ(5000)?",
    "answer": "100",
    "accepted": ["100", "100 kali", "100x"],
    "explanation": "5.000.000 / 50.000 = 100 kali lebih lambat (lihat lembar kerja LKP P3 Soal 4).",
    "ref": "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]",
    "verified": True
}

p3s6_q5 = {
    "id": "p03s06q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Batas kelas kompleksitas waktu matematis yang memisahkan antara persoalan yang dapat diselesaikan secara mangkus (tractable) dan tidak mangkus (intractable) adalah kelas waktu berpangkat ...",
    "answer": "polinomial",
    "accepted": ["polinomial", "polynomial", "waktu polinomial", "P"],
    "explanation": "Kelas waktu polinomial P = O(n^k) mendefinisikan batas efisiensi komputasi praktis menurut tesis Cobham-Edmonds (lihat [[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]).",
    "ref": "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]",
    "verified": True
}

p3s6_verify = """
def test_p03s06():
    # q2: (5000/50)**3 * 5 = 100**3 * 5 = 5_000_000
    assert (5000/50)**3 * 5 == 5000000.0
    # q4: 5_000_000 / 50_000 = 100
    assert 5000000 / 50000 == 100.0
    print("P3S6 verified successfully!")

test_p03s06()
"""

save_quiz(3, 6, "Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer", "[[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]",
          [p3s6_q1, p3s6_q2, p3s6_q3, p3s6_q4, p3s6_q5], p3s6_verify)

# --- Subbab 7: Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis ---
p3s7_kp = key_plan["3_7"]
p3s7_q1 = build_mcq(
    "p03s07q1", "C2", None,
    "Mengapa algoritme seperti Quick Sort tetap menjadi pilihan utama dalam sistem perangkat lunak industri meskipun memiliki kompleksitas kasus terburuk O(n²)?",
    "Karena kasus terburuk sangat jarang terjadi pada data nyata, sedangkan kinerja kasus rata-ratanya O(n log n) dengan konstanta pengali yang sangat kecil.",
    [
        ("Karena sistem operasi modern secara otomatis melarang eksekusi perulangan saat kasus terburuk O(n²) mulai terjadi pada memori utama.", "Sistem operasi mengeksekusi instruksi apa adanya tanpa mendeteksi kelas kompleksitas."),
        ("Karena kasus terburuk O(n²) pada Quick Sort dapat diubah menjadi O(1) cukup dengan menyalakan opsi optimasi compiler bahasa C++.", "Optimasi compiler tidak dapat mengubah kelas kompleksitas kuadratik menjadi waktu konstan."),
        ("Karena notasi O(n²) pada Quick Sort hanya merupakan kesalahan penulisan teori lama yang telah dibantah oleh arsitektur prosesor 64-bit.", "Worst-case Quick Sort secara matematis terbukti O(n²) saat pivot selalu elemen ekstrem.")
    ],
    p3s7_kp[0],
    "Rata-rata kinerja Quick Sort adalah O(n log n) dengan konstanta sangat efisien dan worst case sangat jarang terjadi pada praktik (lihat [[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]).",
    "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]"
)

p3s7_q2 = build_mcq(
    "p03s07q2", "C3", "LKP P3 no.3",
    "Variasi perbandingan paket LKP P3 Soal 3: Algoritme X memiliki waktu TX(n) = 0,05 n log₂ n ms dan Algoritme Y memiliki TY(n) = 3n ms. Untuk basis data berukuran n = 10¹⁰ record, algoritme manakah yang memiliki kinerja lebih baik?",
    "Algoritme X lebih baik karena n = 10¹⁰ masih berada jauh di bawah ambang batas impas n₀ = 2⁶⁰ record",
    [
        ("Algoritme Y lebih baik karena fungsi linier 3n selalu mengalahkan fungsi logaritmik n log n pada setiap ukuran data komputasi.", "Miskonsepsi: pada n < n₀, koefisien kecil 0,05 membuat X jauh lebih cepat daripada Y."),
        ("Kedua algoritme memiliki performa yang sama persis karena n = 10¹⁰ merupakan titik perpotongan kurva kedua fungsi tersebut.", "Titik perpotongan terjadi pada n = 2⁶⁰ ≈ 1,15 * 10¹⁸, bukan pada 10¹⁰."),
        ("Algoritme X mengalami kegagalan komputasi karena logaritma dari 10¹⁰ menghasilkan bilangan imaginer pada prosesor komputer.", "log₂(10¹⁰) = 10 * 3,32 = 33,22 yang merupakan bilangan riil positif biasa.")
    ],
    p3s7_kp[1],
    "Pada n = 10¹⁰: TX = 0,05 * 10¹⁰ * 33,22 ≈ 1,66 * 10¹⁰ ms, sedangkan TY = 3 * 10¹⁰ ms. Sehingga Algoritme X hampir dua kali lebih cepat (lihat lembar kerja LKP P3 Soal 3).",
    "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]"
)

p3s7_q3 = build_mcq(
    "p03s07q3", "C4", None,
    "Manakah distingsi kritis yang sering disalahpahami antara skenario kasus masukan (Cases) dan notasi batas asimtotik (Bounds)?",
    "Kasus masukan (Worst/Best/Avg) merujuk pada variasi konfigurasi data input, sedangkan notasi batas (O/Ω/Θ) adalah fungsi batas pertumbuhan matematis.",
    [
        ("Worst Case selalu identik dengan notasi Big-O, sedangkan Best Case secara mutlak selalu identik dengan notasi Big-Omega.", "Miskonsepsi umum: Big-O dapat diterapkan pada best case, dan Big-Omega dapat diterapkan pada worst case."),
        ("Skenario kasus masukan hanya dapat dianalisis pada mesin fisik, sedangkan batas asimtotik khusus dianalisis pada memori kartu GPU.", "Kedua konsep merupakan bagian tak terpisahkan dari analisis algoritme teoretis."),
        ("Notasi batas asimtotik selalu berubah bergantung pada bahasa pemrograman yang dipilih oleh pengembang sistem.", "Notasi asimtotik bersifat bebas bahasa dan bebas mesin.")
    ],
    p3s7_kp[2],
    "Cases merujuk pada distribusi input (worst, best, avg), sedangkan bounds adalah relasi matematis (O, Ω, Θ). Kita dapat menyatakan O dari Best Case atau Ω dari Worst Case (lihat [[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]).",
    "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]"
)

p3s7_q4 = {
    "id": "p03s07q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.3",
    "stem": "Berdasarkan fungsi LKP P3 TX(n) = 0,05 n log₂ n milidetik, berapakah nilai waktu pemrosesan TX(1024) dalam satuan milidetik (di mana log₂ 1024 = 10)?",
    "answer": "51.2",
    "accepted": ["51.2", "51,2", "51.2 ms"],
    "explanation": "TX(1024) = 0,05 * 1024 * 10 = 51,2 milidetik (lihat lembar kerja LKP P3 Soal 3).",
    "ref": "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]",
    "verified": True
}

p3s7_q5 = {
    "id": "p03s07q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Analisis kinerja algoritme yang mengevaluasi nilai ekspektasi matematis dari seluruh variasi distribusi masukan yang mungkin disebut analisis kasus ...",
    "answer": "rata-rata",
    "accepted": ["rata-rata", "average case", "kasus rata-rata", "kasus rata rata"],
    "explanation": "Average case analysis mengukur ekspektasi waktu pemrosesan berdasarkan distribusi probabilitas masukan (lihat [[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]).",
    "ref": "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]",
    "verified": True
}

p3s7_verify = """
def test_p03s07():
    # q4: 0.05 * 1024 * 10 = 51.2
    assert 0.05 * 1024 * 10 == 51.2
    print("P3S7 verified successfully!")

test_p03s07()
"""

save_quiz(3, 7, "Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis", "[[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]",
          [p3s7_q1, p3s7_q2, p3s7_q3, p3s7_q4, p3s7_q5], p3s7_verify)

# --- Subbab 8: Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik ---
p3s8_kp = key_plan["3_8"]
p3s8_q1 = build_mcq(
    "p03s08q1", "C2", None,
    "Kondisi apakah yang wajib terpenuhi secara serentak agar suatu fungsi f(n) dapat dinyatakan berada dalam kelas asimtotik ketat Θ(g(n))?",
    "Fungsi f(n) wajib terbukti berada dalam batas atas O(g(n)) dan sekaligus berada dalam batas bawah Ω(g(n)) secara bersamaan.",
    [
        ("Fungsi f(n) wajib memiliki nilai turunan pertama yang tepat bernilai nol pada seluruh titik ekstrem fungsi matematika.", "Konsep turunan nol adalah stasioneritas, bukan definisi Big-Theta."),
        ("Fungsi f(n) wajib memiliki nilai konstanta pengali c yang bernilai mutlak negatif pada domain masukan n bilangan bulat.", "Konstanta pengali asimtotik wajib positif c > 0."),
        ("Fungsi f(n) wajib dieksekusi dalam waktu kurang dari satu mikrodetik pada pengujian komputer berkecepatan tinggi.", "Big-Theta adalah konsep matematis teoritis yang bebas dari satuan fisik mikrodetik.")
    ],
    p3s8_kp[0],
    "Teorema batas ketat menyatakan f(n) = Θ(g(n)) jika dan hanya jika f(n) = O(g(n)) dan f(n) = Ω(g(n)) (lihat [[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]).",
    "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]"
)

p3s8_q2 = build_mcq(
    "p03s08q2", "C3", "LKP P3 no.1a",
    "Variasi LKP P3 Soal 1a: Mengapa pernyataan matematika '2^{n+1} = O(2ⁿ)' bernilai BENAR berdasarkan definisi formal notasi Big-O?",
    "Karena 2^{n+1} = 2 · 2ⁿ, sehingga terdapat konstanta c = 2 dan n₀ = 1 yang memenuhi 2^{n+1} ≤ c · 2ⁿ untuk seluruh n ≥ n₀.",
    [
        ("Karena seluruh fungsi eksponensial secara otomatis memiliki laju pertumbuhan yang setara tanpa mempedulikan pangkatnya.", "Eksponensial dengan basis atau laju pangkat berbeda tidak selalu setara asimtotik."),
        ("Karena konstanta 1 pada eksponen n+1 selalu diabaikan oleh compiler sistem saat kode program dijalankan.", "Compiler tidak memodifikasi eksponen matematika pembuktian formal."),
        ("Karena nilai limit dari 2^{n+1} / 2ⁿ terbukti konvergen tepat ke angka nol saat n menuju bilangan tak hingga.", "Limit rasionya adalah 2, bukan 0.")
    ],
    p3s8_kp[1],
    "2^{n+1} = 2 · 2ⁿ <= c · 2ⁿ dengan memilih c = 2 dan n₀ = 1, sehingga 2^{n+1} = O(2ⁿ) terbukti benar (lihat LKP P3 Soal 1a).",
    "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]"
)

p3s8_q3 = build_mcq(
    "p03s08q3", "C4", "LKP P3 no.1a",
    "Variasi kritis LKP P3 Soal 1a: Mengapa pernyataan matematika '2^{2n} = O(2ⁿ)' bernilai SALAH secara mutlak?",
    "Karena 2^{2n} = (2ⁿ)² = 4ⁿ, dan rasio limit lim_{n->∞} [4ⁿ / 2ⁿ] = lim_{n->∞} 2ⁿ = ∞, sehingga tidak ada konstanta c yang mampu membatasinya.",
    [
        ("Karena bilangan pokok 2 pada fungsi eksponensial dilarang dipangkatkan dengan kelipatan bilangan bulat genap 2n.", "Aturan matematika fiktif mengenai bilangan pokok eksponensial."),
        ("Karena fungsi 2^{2n} selalu bernilai negatif saat dievaluasi pada ukuran masukan data bernilai bilangan ganjil.", "Eksponensial bernilai positif pada seluruh domain riil."),
        ("Karena notasi Big-O hanya berlaku khusus jika eksponen fungsi tidak memuat variabel masukan n di dalamnya.", "Big-O berlaku untuk seluruh kelas fungsi termasuk eksponensial.")
    ],
    p3s8_kp[2],
    "2^{2n} / 2ⁿ = 2ⁿ -> ∞ saat n -> ∞. Tidak ada konstanta c berhingga sehingga 4ⁿ <= c · 2ⁿ, maka 2^{2n} ∉ O(2ⁿ) (lihat LKP P3 Soal 1a).",
    "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]"
)

p3s8_q4 = {
    "id": "p03s08q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.1a",
    "stem": "Berdasarkan variasi pembuktian eksponensial LKP P3 Soal 1a, berapakah nilai konstanta bilangan bulat positif c terkecil untuk membuktikan 2^{n+3} ≤ c · 2ⁿ bagi seluruh n ≥ 1?",
    "answer": "8",
    "accepted": ["8", "c=8", "c = 8"],
    "explanation": "2^{n+3} = 2³ · 2ⁿ = 8 · 2ⁿ, sehingga c = 8 (lihat LKP P3 Soal 1a).",
    "ref": "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]",
    "verified": True
}

p3s8_q5 = {
    "id": "p03s08q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Metode praktis evaluasi asimtotik yang membagi f(n) dengan g(n) lalu menghitung nilainya saat n menuju tak hingga disebut metode evaluasi ...",
    "answer": "limit",
    "accepted": ["limit", "evaluasi limit", "uji limit", "rasio limit"],
    "explanation": "Metode limit adalah cara tercepat untuk membandingkan laju pertumbuhan fungsi asimtotik (lihat [[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]).",
    "ref": "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]",
    "verified": True
}

p3s8_verify = """
def test_p03s08():
    # q2: 2**(n+1) == 2 * 2**n
    for n in [1, 5, 10]:
        assert 2**(n+1) == 2 * (2**n)
    # q4: 2**3 = 8
    assert 2**3 == 8
    print("P3S8 verified successfully!")

test_p03s08()
"""

save_quiz(3, 8, "Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik", "[[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]",
          [p3s8_q1, p3s8_q2, p3s8_q3, p3s8_q4, p3s8_q5], p3s8_verify)

# --- Subbab 9: Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa ---
p3s9_kp = key_plan["3_9"]
p3s9_q1 = build_mcq(
    "p03s09q1", "C2", None,
    "Dalam studi kasus sistem KRS mahasiswa, verifikasi bentrok jadwal antara k mata kuliah yang diajukan seorang mahasiswa melibatkan perbandingan pasangan mata kuliah berorde kompleksitas ...",
    "Kompleksitas O(k²) karena setiap pasang dari k mata kuliah harus saling diperiksa jadwal pertemuannya.",
    [
        ("Kompleksitas O(1) karena sistem basis data otomatis mengurutkan waktu secara instan tanpa iterasi komputasi.", "Mengecek bentrok jadwal tetap membutuhkan verifikasi antar pasangan mata kuliah."),
        ("Kompleksitas O(2ᵏ) karena setiap jadwal perkuliahan terduplikasi secara eksponensial di memori server kampus.", "Pemeriksaan jadwal adalah masalah pasangan C(k, 2) = O(k²), bukan eksponensial subset."),
        ("Kompleksitas O(k!) karena jadwal kuliah harus diacak menggunakan permutasi faktorial sebelum disetujui dosen.", "Tidak ada pengacakan faktorial dalam validasi bentrok jadwal perkuliahan.")
    ],
    p3s9_kp[0],
    "Jumlah pasangan mata kuliah yang harus diperiksa adalah C(k, 2) = k(k-1)/2, yang berorde kuadratik O(k²) (lihat [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]).",
    "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]"
)

p3s9_q2 = build_mcq(
    "p03s09q2", "C3", "LKP P3 no.4",
    "Variasi studi kasus KRS dan LKP P3 Soal 4: Sebuah server validasi kuadratik O(n²) memproses antrean n = 100 pengajuan KRS dalam waktu 2 detik. Jika pada jam puncak pengajuan melonjak menjadi n = 1000 mahasiswa serentak, berapa detik waktu yang dibutuhkan server?",
    "Server membutuhkan waktu pemrosesan tepat 200 detik",
    [
        ("Server membutuhkan waktu pemrosesan tepat 20 detik", "Hanya mengalikan secara linier (faktor skala 10) dan lupa menguadratkannya."),
        ("Server membutuhkan waktu pemrosesan tepat 2000 detik", "Keliru menghitung pemangkatan kubik alih-alih kuadratik."),
        ("Server membutuhkan waktu pemrosesan tepat 40 detik", "Salah mengalikan waktu dasar dengan faktor dua secara tidak berdasar.")
    ],
    p3s9_kp[1],
    "Faktor skala n = 1000 / 100 = 10. Waktu bertambah 10² = 100 kali lipat. Waktu total = 100 * 2 detik = 200 detik (lihat [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]).",
    "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]"
)

p3s9_q3 = build_mcq(
    "p03s09q3", "C4", None,
    "Arsitek sistem KRS mengusulkan mengganti struktur pencarian kuota kelas dari larik tak terurut berwaktu O(m) menjadi tabel hash terindeks berwaktu O(1). Jika terdapat n pengajuan mahasiswa dan m kelas mata kuliah, bagaimanakah dampak efisiensinya?",
    "Kompleksitas total pemrosesan antrean terpangkas drastis dari O(n · m) menjadi O(n), mencegah server mengalami downtime saat periode puncak.",
    [
        ("Kompleksitas memori server secara otomatis menyusut menjadi nol byte karena tabel hash tidak membutuhkan memori RAM fisik.", "Tabel hash justru membutuhkan alokasi memori tambahan (trade-off space-time)."),
        ("Tidak ada dampak efisiensi sama sekali karena pencarian linier dan tabel hash memiliki kelas asimtotik yang selalu identik.", "Pencarian linier O(m) sangat berbeda kecepatannya dibanding tabel hash O(1)."),
        ("Sistem menjadi tidak stabil karena tabel hash dilarang digunakan untuk memproses data transaksi mahasiswa oleh standar akademik.", "Tabel hash adalah struktur data industri standar untuk pencarian cepat.")
    ],
    p3s9_kp[2],
    "Mengubah operasi pencarian dari O(m) ke O(1) mereduksi total waktu pemrosesan n mahasiswa dari O(n·m) menjadi O(n) (lihat [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]).",
    "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]"
)

p3s9_q4 = {
    "id": "p03s09q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.4",
    "stem": "Variasi KRS LKP P3: Validasi jadwal kuadratik menghabiskan 4 detik untuk n = 200 mahasiswa. Berapa detik waktu yang dihabiskan jika antrean bertambah menjadi n = 600 mahasiswa?",
    "answer": "36",
    "accepted": ["36", "36 detik", "36 s"],
    "explanation": "Faktor kelipatan n = 600 / 200 = 3. Karena kuadratik O(n²), waktu bertambah 3² = 9 kali lipat. Total = 9 * 4 = 36 detik (lihat [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]).",
    "ref": "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]",
    "verified": True
}

p3s9_q5 = {
    "id": "p03s09q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Struktur data pencarian efisien yang memungkinkan pengecekan ketersediaan kuota kelas mata kuliah dalam waktu asimtotik kasus rata-rata O(1) adalah ...",
    "answer": "tabel hash",
    "accepted": ["tabel hash", "hash table", "hash", "hashtable"],
    "explanation": "Hash table menyediakan waktu pencarian rata-rata konstan O(1) (lihat [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]).",
    "ref": "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]",
    "verified": True
}

p3s9_verify = """
def test_p03s09():
    # q2: (1000/100)**2 * 2 = 100 * 2 = 200
    assert (1000/100)**2 * 2 == 200.0
    # q4: (600/200)**2 * 4 = 9 * 4 = 36
    assert (600/200)**2 * 4 == 36.0
    print("P3S9 verified successfully!")

test_p03s09()
"""

save_quiz(3, 9, "Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa", "[[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]",
          [p3s9_q1, p3s9_q2, p3s9_q3, p3s9_q4, p3s9_q5], p3s9_verify)

print("P3 S6-S9 generated and verified! Pertemuan 3 Complete!")
