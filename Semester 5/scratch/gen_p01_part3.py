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

# --- Subbab 6: Suplemen Landasan Matematika Komputasi Lanjutan ---
p1s6_kp = key_plan["1_6"]
p1s6_q1 = build_mcq(
    "p01s06q1", "C2", None,
    "Mengapa fungsi logaritma biner log₂ n secara alami muncul dalam analisis algoritme pencarian biner dan paradigma divide and conquer?",
    "Karena setiap tahapan eksekusi secara berulang membagi ruang pencarian atau ukuran masalah menjadi separuh bagian berukuran n/2 hingga tersisa basis 1.",
    [
        ("Karena seluruh komputer modern beroperasi menggunakan arsitektur bilangan desimal basis sepuluh yang otomatis dikonversi oleh compiler sistem.", "Keliru: komputer beroperasi pada biner (basis 2), bukan desimal basis 10."),
        ("Karena fungsi logaritma merupakan kebalikan dari fungsi faktorial sehingga membatasi jumlah variabel lokal pada memori stack rekursif.", "Miskonsepsi: kebalikan logaritma adalah fungsi eksponensial, bukan faktorial."),
        ("Karena operasi logaritma selalu dieksekusi dalam nol siklus waktu prosesor oleh unit aritmetika floating point mikroprosesor perangkat keras.", "Klaim fiktif bahwa operasi logaritma tidak memakan waktu komputasi fisik.")
    ],
    p1s6_kp[0],
    "Logaritma basis 2 muncul saat ukuran masalah berulang kali dibagi dua n -> n/2 -> n/4 ... hingga bernilai 1 dalam log₂ n langkah (lihat [[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]).",
    "[[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]"
)

p1s6_q2 = build_mcq(
    "p01s06q2", "C3", "LKP P1 no.3a",
    "Variasi pohon kombinatorial LKP P1: Jika sebuah pohon ruang pencarian biner memiliki percabangan b = 2 dan kedalaman d = 4 (di mana akar berada pada kedalaman 0), berapakah jumlah total seluruh simpul (node) dalam pohon tersebut?",
    "Tepat 31 simpul pohon komputasi",
    [
        ("Tepat 16 simpul pohon komputasi", "Hanya menghitung simpul daun pada kedalaman terbawah (2⁴ = 16) dan melupakan simpul internal."),
        ("Tepat 63 simpul pohon komputasi", "Kesalahan rumus deret geometri (menggunakan 2⁶ - 1 alih-alih 2⁵ - 1)."),
        ("Tepat 30 simpul pohon komputasi", "Lupa menambahkan simpul akar pada tingkat 0 saat menjumlahkan deret biner.")
    ],
    p1s6_kp[1],
    "Total simpul pohon biner hingga kedalaman d=4 adalah Σ 2^i dari i=0 sampai 4 = 2^5 - 1 = 32 - 1 = 31 simpul (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]).",
    "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]"
)

p1s6_q3 = build_mcq(
    "p01s06q3", "C4", None,
    "Berdasarkan aproksimasi asimtotik dan sifat logaritma, manakah justifikasi matematis yang paling tepat mengapa fungsi log(n!) memiliki kelas kompleksitas Θ(n log n)?",
    "Karena log(n!) = Σ log(i) dibatasi atas oleh n log(n) dan dibatasi bawah oleh penjumlahan separuh suku terakhir (n/2) log(n/2) yang bernilai Ω(n log n).",
    [
        ("Karena n! selalu identik dengan n pangkat n sehingga fungsi logaritma langsung menurunkan eksponen n menjadi konstanta pengali tunggal.", "Miskonsepsi fatal: menganggap n! bernilai sama persis dengan n^n."),
        ("Karena deret faktorial selalu disederhanakan oleh compiler menjadi perkalian matriks identitas yang berukuran tetap n kali n pada memori.", "Mencampuradukkan aljabar matriks fiktif dengan penurunan asimtotik faktorial."),
        ("Karena batas bawah fungsi faktorial adalah konstan nol sehingga kelas asimtotiknya hanya ditentukan oleh fungsi batas atas n log n.", "Mengabaikan pembuktian batas bawah (Omega) yang esensial untuk notasi Theta.")
    ],
    p1s6_kp[2],
    "Berdasarkan sifat Stirling atau batas deret: (n/2) log(n/2) <= log(n!) <= n log n, yang membuktikan bahwa log(n!) = Θ(n log n) (lihat [[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]).",
    "[[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]"
)

p1s6_q4 = {
    "id": "p01s06q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.3a",
    "stem": "Variasi pohon keputusan LKP P1: Suatu pohon memiliki faktor percabangan b = 3 dan kedalaman d = 3 (akar pada kedalaman 0). Berapakah jumlah total seluruh simpul (node) dalam pohon tersebut?",
    "answer": "40",
    "accepted": ["40", "40 simpul", "40 node"],
    "explanation": "Total simpul adalah (3^(3+1) - 1) / (3 - 1) = (81 - 1) / 2 = 80 / 2 = 40 simpul (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]).",
    "ref": "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]",
    "verified": True
}

p1s6_q5 = {
    "id": "p01s06q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Berapakah nilai eksak dari logaritma biner basis dua log₂(512)?",
    "answer": "9",
    "accepted": ["9", "9.0"],
    "explanation": "Karena 2^9 = 512, maka nilai log₂(512) = 9 (lihat [[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]).",
    "ref": "[[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]",
    "verified": True
}

p1s6_verify = """
def test_p01s06():
    # q2: sum(2**i for i in range(5)) = 31
    assert sum(2**i for i in range(5)) == 31
    # q4: sum(3**i for i in range(4)) = 1 + 3 + 9 + 27 = 40
    assert sum(3**i for i in range(4)) == 40
    # q5: 2**9 = 512
    assert 2**9 == 512
    print("P1S6 verified successfully!")

test_p01s06()
"""

save_quiz(1, 6, "Suplemen Landasan Matematika Komputasi Lanjutan", "[[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]",
          [p1s6_q1, p1s6_q2, p1s6_q3, p1s6_q4, p1s6_q5], p1s6_verify)

# --- Subbab 7: Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika ---
p1s7_kp = key_plan["1_7"]
p1s7_q1 = build_mcq(
    "p01s07q1", "C2", None,
    "Manakah strategi pemilihan perangkat matematika (toolbox) yang paling tepat ketika menganalisis perulangan bersarang di mana batas iterasi gelung dalam bergantung pada nilai variabel indeks gelung luar?",
    "Menggunakan evaluasi deret aritmetika bertingkat melalui manipulasi notasi sigma, karena batas perulangan dalam berubah di setiap putaran gelung luar.",
    [
        ("Menerapkan aturan perkalian MULTIPLY langsung dengan mengalikan kedua batas atas loop seolah-olah kedua gelung bersifat saling independen.", "Miskonsepsi: aturan perkalian hanya berlaku jika batas gelung dalam independen dari gelung luar."),
        ("Menyelesaikan fungsi dengan rumus Teorema Master karena perulangan bersarang selalu identik dengan pohon dekomposisi rekursif biner.", "Teorema Master hanya untuk relasi rekursif divide and conquer, bukan iterasi bersarang bertingkat."),
        ("Mengubah seluruh variabel perulangan menjadi matriks kofaktor determinan untuk mengeliminasi iterasi dalam menjadi kompleksitas konstan.", "Metode determinan matriks tidak relevan untuk menentukan frekuensi eksekusi iterasi.")
    ],
    p1s7_kp[0],
    "Gelung dependen diselesaikan dengan deret sigma bertingkat (misal Σ i = n(n+1)/2) karena aturan perkalian langsung tidak valid (lihat [[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]).",
    "[[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]"
)

p1s7_q2 = build_mcq(
    "p01s07q2", "C3", "LKP P1 no.4",
    "Variasi Prinsip Inklusi-Eksklusi LKP P1: Dari 50 modul perangkat lunak, 28 modul lulus uji beban (A) dan 24 modul lulus uji keamanan (B). Jika 12 modul lulus kedua pengujian tersebut, berapa banyak modul yang lulus sedikitnya salah satu dari kedua pengujian?",
    "Tepat 40 modul perangkat lunak",
    [
        ("Tepat 52 modul perangkat lunak", "Menjumlahkan langsung 28 + 24 = 52 dan lupa mengurangkan irisan yang terhitung ganda."),
        ("Tepat 38 modul perangkat lunak", "Salah melakukan pengurangan (mengurangkan 14 alih-alih 12)."),
        ("Tepat 24 modul perangkat lunak", "Hanya mengambil jumlah modul keamanan tanpa menerapkan formula gabungan inklusi-eksklusi.")
    ],
    p1s7_kp[1],
    "Berdasarkan PIE, |A ∪ B| = |A| + |B| - |A ∩ B| = 28 + 24 - 12 = 40 modul (lihat [[#8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi]]).",
    "[[#8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi]]"
)

p1s7_q3 = build_mcq(
    "p01s07q3", "C4", None,
    "Seorang analis berusaha menghitung kompleksitas gelung while di mana variabel i dimulai dari n dan dibagi dua (i = i / 2) pada setiap langkah hingga i ≤ 1. Mengapa memodelkannya sebagai deret aritmetika linier merupakan kesalahan analisis?",
    "Karena deret nilai variabel i menyusut secara rasio geometri (eksponensial menurun), sehingga jumlah langkah adalah logaritma log₂ n dan bukan linier n.",
    [
        ("Karena nilai variabel i yang dibagi dua akan menghasilkan bilangan pecahan tak hingga yang menyebabkan sistem mengalami error komputasi.", "Miskonsepsi floating point: perulangan integer division berhenti saat i mencapai 1 atau 0."),
        ("Karena perulangan while secara otomatis digolongkan sebagai algoritme nondeterministik yang tidak dapat dianalisis dengan matematika pasti.", "Mengira perulangan while selalu nondeterministik."),
        ("Karena deret aritmetika hanya berlaku khusus jika bahasa pemrograman yang digunakan adalah bahasa tingkat rendah perakitan (assembly).", "Mengklaim penerapan konsep matematika dibatasi oleh level bahasa pemrograman.")
    ],
    p1s7_kp[2],
    "Langkah i = i / 2 membagi masalah dengan rasio tetap 1/2, membentuk deret pembagian yang menghasilkan jumlah iterasi log₂ n (lihat [[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]).",
    "[[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]"
)

p1s7_q4 = {
    "id": "p01s07q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.4",
    "stem": "Variasi Prinsip Inklusi-Eksklusi LKP P1: Dalam audit kode, 35 fungsi memanggil pustaka jaringan (N) dan 30 fungsi memanggil pustaka database (D). Jika terdapat 15 fungsi yang memanggil kedua pustaka tersebut, berapakah jumlah fungsi yang memanggil minimal salah satu pustaka?",
    "answer": "50",
    "accepted": ["50", "50 fungsi"],
    "explanation": "|N ∪ D| = |N| + |D| - |N ∩ D| = 35 + 30 - 15 = 50 fungsi (lihat [[#8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi]]).",
    "ref": "[[#8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi]]",
    "verified": True
}

p1s7_q5 = {
    "id": "p01s07q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Notasi matematika standar bersimbol Σ yang digunakan untuk menyatakan penjumlahan formal frekuensi eksekusi instruksi perulangan dari indeks awal hingga akhir disebut notasi ...",
    "answer": "sigma",
    "accepted": ["sigma", "notasi sigma", "penjumlahan sigma", "deret sigma"],
    "explanation": "Notasi sigma (Σ) digunakan secara universal untuk merumuskan total eksekusi instruksi dalam perulangan (lihat [[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]).",
    "ref": "[[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]",
    "verified": True
}

p1s7_verify = """
def test_p01s07():
    # q2: 28 + 24 - 12 = 40
    assert 28 + 24 - 12 == 40
    # q4: 35 + 30 - 15 = 50
    assert 35 + 30 - 15 == 50
    print("P1S7 verified successfully!")

test_p01s07()
"""

save_quiz(1, 7, "Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika", "[[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]",
          [p1s7_q1, p1s7_q2, p1s7_q3, p1s7_q4, p1s7_q5], p1s7_verify)

# --- Subbab 8: Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1 ---
p1s8_kp = key_plan["1_8"]
p1s8_q1 = build_mcq(
    "p01s08q1", "C2", "LKP P1 no.2b",
    "Berdasarkan pembahasan formal LKP P1 Soal 2b, mengapa secara konseptual dan komputasi pemilihan 0 proyek dari n proyek yang tersedia menghasilkan tepat C(n, 0) = 1 cara?",
    "Karena secara logika terdapat tepat satu keputusan tunggal yang sah, yaitu tindakan pasif untuk memilih himpunan kosong tanpa mengambil proyek apapun.",
    [
        ("Karena nilai faktorial dari 0! selalu didefinisikan sebagai tak hingga sehingga membatalkan seluruh pembagian variabel kombinasi.", "Miskonsepsi: konvensi baku 0! = 1, bukan tak hingga."),
        ("Karena sistem manajer proyek secara otomatis membatalkan seluruh anggaran saat tidak ada proyek yang dipilih oleh pengembang.", "Membawa alasan manajerial fiktif alih-alih penalaran logika himpunan kombinasi."),
        ("Karena koefisien binomial selalu bernilai nol jika elemen yang dipilih lebih kecil dari satu satuan komputasi.", "Miskonsepsi: C(n, 0) bernilai 1, bukan 0.")
    ],
    p1s8_kp[0],
    "C(n, 0) = n! / (0! * n!) = 1/1 = 1 cara, yang merepresentasikan pemilihan himpunan bagian kosong (lihat [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]).",
    "[[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]"
)

p1s8_q2 = build_mcq(
    "p01s08q2", "C3", "LKP P1 no.1",
    "Variasi Soal 1 LKP P1: Diberikan dua fungsi laju pertumbuhan f(n) = 3n - 5 dan g(n) = n + 11. Tentukan titik potong ambang efisiensi (crossover point) n saat kedua fungsi memiliki nilai yang identik!",
    "Tepat pada absis ukuran n = 8",
    [
        ("Tepat pada absis ukuran n = 16", "Lupa membagi 16 dengan koefisien (3 - 1 = 2)."),
        ("Tepat pada absis ukuran n = 6", "Salah mengurangkan konstanta (mengira 11 - 5 = 6 lalu dibagi 1)."),
        ("Tepat pada absis ukuran n = 4", "Salah membagi suku persamaan (16 dibagi 4 alih-alih 2).")
    ],
    p1s8_kp[1],
    "Samakan 3n - 5 = n + 11 -> 2n = 16 -> n = 8 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]"
)

p1s8_q3 = build_mcq(
    "p01s08q3", "C4", "LKP P1 no.3b",
    "Pada analisis pohon kombinatorial LKP P1 Soal 3b dengan percabangan b = 3 dan 4 level keputusan, mengapa muncul dua interpretasi berbeda untuk jumlah node pada level ke-2 (9 node vs 3 node)?",
    "Karena perbedaan konvensi indeks: sistem berakar nol menempatkan akar pada level 0 sehingga level 2 memuat 3² = 9, sedangkan sistem berakar satu menempatkan akar di level 1 sehingga level 2 memuat 3¹ = 3.",
    [
        ("Karena pohon keputusan secara otomatis memangkas separuh cabangnya menjadi 3 node jika dijalankan pada lingkungan sistem komputer berbasis cloud dengan arsitektur server paralel terdistribusi.", "Alasan hardware/cloud fiktif yang tidak berhubungan dengan matematika pohon."),
        ("Karena faktor percabangan b = 3 selalu berkurang menjadi b = 1 pada level kedua akibat keterbatasan alokasi memori stack rekursif yang ditetapkan oleh sistem operasi pada lingkungan pengujian.", "Mengklaim faktor percabangan berubah sendiri pada runtime."),
        ("Karena pada level genap seluruh simpul daun otomatis digabungkan kembali menjadi simpul induk tunggal oleh mekanisme pembersihan memori otomatis (garbage collector) saat program dijalankan.", "Miskonsepsi struktur pohon hierarki.")
    ],
    p1s8_kp[2],
    "Perbedaan timbul dari konvensi indexing: 0-based root (level 2 = 3^2 = 9) vs 1-based root (level 2 = 3^1 = 3) (lihat [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]).",
    "[[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]"
)

p1s8_q4 = {
    "id": "p01s08q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.2a",
    "stem": "Variasi LKP P1 Soal 2a: Berapakah banyaknya cara yang dapat dilakukan seorang manajer untuk memilih kombinasi 3 proyek dari 7 proyek yang tersedia tanpa memperhatikan urutan?",
    "answer": "35",
    "accepted": ["35", "35 cara", "35 kombinasi"],
    "explanation": "C(7, 3) = (7 * 6 * 5) / (3 * 2 * 1) = 35 cara (lihat [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]).",
    "ref": "[[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]",
    "verified": True
}

p1s8_q5 = {
    "id": "p01s08q5",
    "type": "short",
    "level": "C4",
    "lkp_source": "LKP P1 no.1",
    "stem": "Variasi titik potong LKP P1 Soal 1: Tentukan nilai absis masukan n positif terbesar yang menjadi titik temu antara fungsi kuadratik f(n) = n² - 6n + 5 dan garis linier g(n) = 2n - 2.",
    "answer": "7",
    "accepted": ["7", "n=7", "n = 7"],
    "explanation": "Persamaan n² - 6n + 5 = 2n - 2 disederhanakan menjadi n² - 8n + 7 = 0 -> (n - 7)(n - 1) = 0. Nilai positif terbesar adalah n = 7 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "ref": "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]",
    "verified": True
}

p1s8_verify = """
import math
def test_p01s08():
    # q2: 3*8 - 5 == 8 + 11 == 19
    assert 3*8 - 5 == 8 + 11 == 19
    # q4: C(7, 3) = 35
    assert math.comb(7, 3) == 35
    # q5: n=7 -> 7^2 - 6*7 + 5 = 49 - 42 + 5 = 12; 2*7 - 2 = 12
    assert 7**2 - 6*7 + 5 == 2*7 - 2 == 12
    print("P1S8 verified successfully!")

test_p01s08()
"""

save_quiz(1, 8, "Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1", "[[#8. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1]]",
          [p1s8_q1, p1s8_q2, p1s8_q3, p1s8_q4, p1s8_q5], p1s8_verify)

print("P1S6, P1S7, P1S8 done! Pertemuan 1 Complete!")
