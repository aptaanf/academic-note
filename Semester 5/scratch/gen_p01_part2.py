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

# --- Subbab 3: Model Waktu Eksekusi Teoretis (Cost and Frequency Model) ---
p1s3_kp = key_plan["1_3"]
p1s3_q1 = build_mcq(
    "p01s03q1", "C2", None,
    "Dalam model Cost and Frequency, bagaimanakah formulasi matematis formal yang digunakan untuk menghitung total waktu eksekusi teoretis T(n) suatu algoritme?",
    "T(n) = Σ (c_i * f_i(n)), di mana c_i adalah biaya per eksekusi instruksi ke-i dan f_i(n) adalah frekuensi eksekusinya.",
    [
        ("T(n) = max(c_i) * log₂(n), di mana waktu total selalu dibatasi oleh operasi aritmetika floating point terberat.", "Keliru membatasi model waktu hanya pada operasi terberat dikali logaritma."),
        ("T(n) = Σ c_i / n!, di mana biaya setiap instruksi dibagi dengan permutasi seluruh variabel memori sistem.", "Rumus fiktif yang membagi biaya instruksi dengan faktorial n!."),
        ("T(n) = c₁ * n + c₂, di mana seluruh algoritme wajib disederhanakan menjadi persamaan garis lurus bergradien konstan.", "Menyamaratakan semua algoritme menjadi fungsi linier derajat satu.")
    ],
    p1s3_kp[0],
    "Total waktu dihitung sebagai penjumlahan hasil kali biaya instruksi konstan dengan frekuensi eksekusinya T(n) = Σ c_i * f_i(n) (lihat [[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]).",
    "[[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]"
)

p1s3_q2 = build_mcq(
    "p01s03q2", "C3", "LKP P1 no.1",
    "Variasi perpotongan fungsi LKP P1: Algoritme P memiliki waktu T₁(n) = n² - 3n dan Algoritme Q memiliki waktu T₂(n) = 5n + 20. Berapakah nilai ukuran masukan n positif saat kedua algoritme memiliki beban komputasi tepat sama?",
    "Tepat pada ukuran masukan n = 10 elemen data",
    [
        ("Tepat pada ukuran masukan n = 20 elemen data", "Kesalahan pemfaktoran: salah menentukan akar positif dari persamaan n² - 8n - 20 = 0."),
        ("Tepat pada ukuran masukan n = 8 elemen data", "Hanya mengambil koefisien suku linier tanpa memperhitungkan konstanta persamaan kuadrat."),
        ("Tepat pada ukuran masukan n = 5 elemen data", "Mencampuradukkan nilai akar kuadrat dengan membagi konstanta 20 dengan 4.")
    ],
    p1s3_kp[1],
    "Samakan n² - 3n = 5n + 20 menghasilkan n² - 8n - 20 = 0 -> (n - 10)(n + 2) = 0. Karena n positif, maka n = 10 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]"
)

p1s3_q3 = build_mcq(
    "p01s03q3", "C4", None,
    "Suatu algoritme memiliki fungsi waktu eksekusi T(n) = 0,001n² + 1000n + 50000. Mengapa suku 0,001n² menjadi penentu utama perilaku asimtotik meskipun untuk n kecil nilainya jauh lebih kecil daripada 1000n?",
    "Karena saat n menuju tak hingga (n -> ∞), pertumbuhan laju suku berpangkat tertinggi n² melampaui suku linier berapapun besarnya konstanta pengali.",
    [
        ("Karena konstanta 0,001 secara otomatis dibulatkan oleh compiler modern menjadi bilangan bulat 1 sehingga mendominasi seluruh fungsi.", "Mengira compiler membulatkan konstanta teoretis dalam analisis matematika."),
        ("Karena suku linier 1000n dan konstanta 50000 akan otomatis dihapus oleh prosesor saat alokasi heap memori utama penuh.", "Mencampuradukkan alokasi memori fisik dengan evaluasi limit asimtotik fungsi."),
        ("Karena suku kuadratik selalu merepresentasikan operasi percabangan IF yang memakan clock cycle CPU tertinggi secara fisik.", "Mengaitkan derajat kuadratik secara kaku dengan instruksi percabangan IF hardware.")
    ],
    p1s3_kp[2],
    "Dalam analisis asimtotik, suku berpangkat tertinggi menentukan laju pertumbuhan saat n membesar menuju tak hingga (lihat [[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]).",
    "[[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]"
)

p1s3_q4 = {
    "id": "p01s03q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.1",
    "stem": "Variasi titik potong LKP P1: Diberikan fungsi biaya perulangan linier T₁(n) = 6n + 10 dan fungsi kuadratik T₂(n) = n² - 2n - 10. Tentukan nilai ukuran masukan n positif ketika kedua fungsi bernilai sama persis.",
    "answer": "10",
    "accepted": ["10", "n=10", "n = 10"],
    "explanation": "Persamaan n² - 2n - 10 = 6n + 10 menjadi n² - 8n - 20 = 0 -> (n - 10)(n + 2) = 0, sehingga nilai positifnya adalah n = 10 (lihat [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]).",
    "ref": "[[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]",
    "verified": True
}

p1s3_q5 = {
    "id": "p01s03q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Instruksi primitif dalam suatu algoritme yang frekuensi eksekusinya paling menentukan laju pertumbuhan fungsi waktu total T(n) secara asimtotik disebut ...",
    "answer": "operasi dasar",
    "accepted": ["operasi dasar", "basic operation", "operasi dominan"],
    "explanation": "Operasi dasar adalah instruksi yang memberikan kontribusi terbesar terhadap fungsi waktu T(n) (lihat [[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]).",
    "ref": "[[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]",
    "verified": True
}

p1s3_verify = """
def test_p01s03():
    # q2: n^2 - 3n == 5n + 20 for n=10
    n = 10
    assert n**2 - 3*n == 5*n + 20 == 70
    # q4: 6n + 10 == n^2 - 2n - 10 for n=10
    assert 6*n + 10 == n**2 - 2*n - 10 == 70
    print("P1S3 verified successfully!")

test_p01s03()
"""

save_quiz(1, 3, "Model Waktu Eksekusi Teoretis (Cost and Frequency Model)", "[[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]",
          [p1s3_q1, p1s3_q2, p1s3_q3, p1s3_q4, p1s3_q5], p1s3_verify)

# --- Subbab 4: Enam Perangkat Matematika (The 6 Mathematical Toolboxes) ---
p1s4_kp = key_plan["1_4"]
p1s4_q1 = build_mcq(
    "p01s04q1", "C2", None,
    "Manakah pasangan yang paling tepat antara jenis struktur algoritme dengan perangkat matematika utama (toolbox) yang digunakan untuk menganalisisnya?",
    "Algoritme rekursif dianalisis dengan relasi rekurensi, sedangkan gelung bersarang independen dianalisis dengan notasi sigma deret.",
    [
        ("Algoritme rekursif dianalisis dengan kalkulus diferensial, sedangkan gelung bersarang dianalisis dengan teori graf pohon biner.", "Salah memasangkan alat matematika: rekursi diselesaikan dengan rekurensi, bukan turunan fungsi."),
        ("Algoritme sekuensial tunggal dianalisis dengan integral lipat tiga, sedangkan algoritme devide and conquer dianalisis dengan aljabar linier matriks.", "Memasangkan metode kalkulus tingkat lanjut yang tidak relevan untuk perulangan tunggal."),
        ("Algoritme probabilistik dianalisis dengan geometri analitik, sedangkan perulangan while tak berhingga dianalisis dengan faktorisasi prima.", "Mencampuradukkan bidang matematika yang sama sekali tidak sesuai dengan karakteristik algoritme.")
    ],
    p1s4_kp[0],
    "Relasi rekurensi digunakan untuk rekursi (misal Teorema Master), sedangkan deret/sigma digunakan untuk perulangan bersarang (lihat [[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]).",
    "[[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]"
)

p1s4_q2 = build_mcq(
    "p01s04q2", "C3", "LKP P1 no.2a",
    "Variasi kombinatorika LKP P1: Seorang manajer proyek teknologi informasi harus memilih 3 proyek perangkat lunak dari 8 proyek yang tersedia tanpa memperhatikan urutan. Berapakah banyak cara pemilihan kombinasi proyek tersebut?",
    "Tepat 56 cara pemilihan kombinasi unik",
    [
        ("Tepat 336 cara pemilihan kombinasi unik", "Menghitung permutasi P(8, 3) = 8 * 7 * 6 dan lupa membagi dengan 3! = 6."),
        ("Tepat 24 cara pemilihan kombinasi unik", "Hanya mengalikan 8 dengan 3 tanpa menerapkan rumus kombinasi binomial."),
        ("Tepat 64 cara pemilihan kombinasi unik", "Menghitung 8 pangkat 2 alih-alih mengevaluasi koefisien binomial C(8, 3).")
    ],
    p1s4_kp[1],
    "C(8, 3) = 8! / (3! * 5!) = (8 * 7 * 6) / (3 * 2 * 1) = 56 cara (lihat [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]] dan [[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]).",
    "[[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]"
)

p1s4_q3 = build_mcq(
    "p01s04q3", "C4", None,
    "Mengapa dalam analisis algoritme, fungsi kompleksitas logaritma log_a(n) dan log_b(n) dengan basis berbeda selalu berada dalam kelas asimtotik yang sama Θ(log n)?",
    "Karena rumus perubahan basis log_b(n) = log_a(n) / log_a(b) membuktikan bahwa perbedaan basis hanya berupa perkalian konstanta positif tetap 1 / log_a(b).",
    [
        ("Karena seluruh logaritma secara otomatis dibulatkan menjadi basis sepuluh oleh standar baku IEEE 754 pada arsitektur perangkat keras.", "Mengira basis logaritma ditentukan oleh spesifikasi representasi floating point IEEE."),
        ("Karena fungsi logaritma memiliki laju pertumbuhan yang selalu identik dengan fungsi linier n pada skala masukan tak hingga.", "Miskonsepsi fatal: menyamakan laju pertumbuhan fungsi logaritmik dengan fungsi linier."),
        ("Karena basis logaritma tidak pernah mempengaruhi hasil perhitungan komputasi apapun saat dieksekusi di prosesor 64-bit.", "Mengklaim arsitektur prosesor mengabaikan basis matematika alih-alih prinsip konstanta asimtotik.")
    ],
    p1s4_kp[2],
    "Perubahan basis log_b(n) = log_a(n) / log_a(b) menunjukkan kedua fungsi hanya berselisih faktor konstanta pengali c = 1 / log_a(b), sehingga kelas asimtotiknya identik (lihat [[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]).",
    "[[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]"
)

p1s4_q4 = {
    "id": "p01s04q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.2c",
    "stem": "Variasi sub-tim LKP P1: Dari suatu tim pengembang perangkat lunak beranggotakan 6 orang, akan dibentuk sub-tim pengujian beranggotakan 2 orang. Berapakah banyak kombinasi sub-tim berbeda yang dapat dibentuk?",
    "answer": "15",
    "accepted": ["15", "15 kombinasi", "15 cara"],
    "explanation": "C(6, 2) = (6 * 5) / (2 * 1) = 15 cara kombinasi sub-tim (lihat [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]).",
    "ref": "[[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]",
    "verified": True
}

p1s4_q5 = {
    "id": "p01s04q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Perangkat matematika toolbox yang digunakan untuk memodelkan hubungan waktu eksekusi sub-masalah rekursif T(n) dengan sub-masalah berukuran lebih kecil T(n/2) disebut persamaan ...",
    "answer": "relasi rekurensi",
    "accepted": ["relasi rekurensi", "rekurensi", "recurrence relation", "persamaan rekurensi"],
    "explanation": "Relasi rekurensi (recurrence relation) memodelkan waktu eksekusi fungsi rekursif terhadap ukuran masukan yang lebih kecil (lihat [[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]).",
    "ref": "[[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]",
    "verified": True
}

p1s4_verify = """
import math
def test_p01s04():
    # q2: C(8, 3) = 8*7*6 / 6 = 56
    assert math.comb(8, 3) == 56
    # q4: C(6, 2) = 6*5 / 2 = 15
    assert math.comb(6, 2) == 15
    print("P1S4 verified successfully!")

test_p01s04()
"""

save_quiz(1, 4, "Enam Perangkat Matematika (The 6 Mathematical Toolboxes)", "[[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]",
          [p1s4_q1, p1s4_q2, p1s4_q3, p1s4_q4, p1s4_q5], p1s4_verify)

# --- Subbab 5: Pembuktian Kebenaran Algoritme Berbasis Loop Invariant ---
p1s5_kp = key_plan["1_5"]
p1s5_q1 = build_mcq(
    "p01s05q1", "C2", None,
    "Tiga kondisi esensial apakah yang wajib dibuktikan secara berurutan dalam membuktikan kebenaran algoritme iteratif menggunakan teknik Loop Invariant?",
    "Inisialisasi (bernilai benar sebelum perulangan), Pemeliharaan (tetap benar antaran iterasi), dan Terminasi (menjamin kebenaran saat gelung berhenti).",
    [
        ("Kompilasi (bebas error sintaks), Eksekusi (berjalan di CPU), dan Terminasi (program keluar tanpa memory leak pada memori utama).", "Mencampuradukkan syarat pembuktian matematis dengan siklus build software."),
        ("Inisialisasi (variabel bernilai nol), Paralelisasi (dibagi ke multi-thread), dan Optimasi (kecepatan meningkat dua kali lipat).", "Menggunakan istilah komputasi performa tinggi yang tidak relevan dengan logika kebenaran."),
        ("Abstraksi (menyembunyikan detail), Enkapsulasi (mengamankan data), dan Polimorfisme (mendukung berbagai tipe masukan data larik).", "Mencantumkan pilar Object-Oriented Programming (OOP) alih-alih metode pembuktian invarian.")
    ],
    p1s5_kp[0],
    "Tiga syarat Loop Invariant adalah Inisialisasi, Pemeliharaan (Maintenance), dan Terminasi (lihat [[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]).",
    "[[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]"
)

p1s5_q2 = build_mcq(
    "p01s05q2", "C3", "LKP P1 no.3",
    "Pada analisis struktur perulangan pencarian beruntun berukuran n, invarian menyatakan bahwa elemen target tidak ada di A[1..i-1]. Jika perulangan berhenti pada iterasi ke-i = n + 1 tanpa menemukan target, kesimpulan formal apakah yang diperoleh pada tahap Terminasi?",
    "Elemen target terbukti secara deduktif tidak terdapat di seluruh larik A[1..n] karena invarian tetap terpelihara hingga batas terminasi.",
    [
        ("Algoritme mengalami kegagalan sistematis (crash) karena variabel indeks indeks i melampaui batas fisik alokasi memori larik.", "Miskonsepsi: mengira terminasi loop normal sebagai error out-of-bounds."),
        ("Elemen target secara otomatis disisipkan ke indeks terakhir A[n] oleh sistem untuk memulihkan kebenaran invarian program.", "Miskonsepsi fiktif mengenai manipulasi array otomatis."),
        ("Nilai invarian menjadi tidak terdefinisi sehingga status kebenaran algoritme harus diverifikasi ulang dengan uji coba empiris.", "Mengabaikan kekuatan inferensi logika deduktif saat terminasi tercapai.")
    ],
    p1s5_kp[1],
    "Pada terminasi i = n + 1, substitusi ke invarian A[1..i-1] menghasilkan A[1..n], yang membuktikan target memang tidak ada di seluruh array (lihat [[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]).",
    "[[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]"
)

p1s5_q3 = build_mcq(
    "p01s05q3", "C4", None,
    "Seorang mahasiswa membuktikan bahwa pernyataan invarian bernilai benar pada iterasi pertama (i = 1), lalu langsung menyimpulkan algoritme pasti benar saat berhenti tanpa memeriksa langkah pemeliharaan. Mengapa penalaran ini cacat logika?",
    "Karena tanpa pembuktian langkah pemeliharaan (induksi), pernyataan invarian bisa saja rusak dan menjadi salah pada iterasi berikutnya sebelum perulangan berhenti.",
    [
        ("Karena inisialisasi pada i = 1 tidak pernah diakui sebagai langkah pembuktian yang valid dalam literatur matematika komputer.", "Inisialisasi adalah langkah valid, namun tidak cukup tanpa langkah pemeliharaan."),
        ("Karena setiap algoritme perulangan otomatis berubah menjadi algoritme rekursif jika pemeliharaan tidak dibuktikan secara manual.", "Klaim tak berdasar bahwa ketiadaan bukti mengubah struktur kode iteratif."),
        ("Karena sistem compiler akan menolak mengeksekusi program jika berkas kode tidak menyertakan komentar anotasi loop invariant formal.", "Mencampuradukkan verifikasi logika formal dengan proses kompilasi kode.")
    ],
    p1s5_kp[2],
    "Loop Invariant mengadopsi prinsip induksi matematika: basis (inisialisasi) harus disertai langkah induktif (pemeliharaan) agar klaim berlaku di seluruh iterasi (lihat [[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]).",
    "[[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]"
)

p1s5_q4 = {
    "id": "p01s05q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P1 no.2b",
    "stem": "Berdasarkan prinsip kombinatorika dasar pada LKP P1, berapakah banyaknya cara yang dapat dilakukan seorang analis untuk memilih himpunan kosong (0 proyek) dari 12 proyek yang tersedia?",
    "answer": "1",
    "accepted": ["1", "1 cara", "satu cara"],
    "explanation": "C(12, 0) = 12! / (0! * 12!) = 1 cara, merepresentasikan satu keputusan tunggal untuk tidak memilih proyek apapun (lihat [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]).",
    "ref": "[[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]",
    "verified": True
}

p1s5_q5 = {
    "id": "p01s05q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Tahapan pembuktian Loop Invariant yang menunjukkan bahwa jika pernyataan benar sebelum suatu iterasi, maka pernyataan tersebut tetap bernilai benar sebelum iterasi berikutnya disebut tahap ...",
    "answer": "pemeliharaan",
    "accepted": ["pemeliharaan", "maintenance", "tahap pemeliharaan"],
    "explanation": "Tahap pemeliharaan (maintenance) adalah analogi dari langkah induksi matematis dalam Loop Invariant (lihat [[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]).",
    "ref": "[[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]",
    "verified": True
}

p1s5_verify = """
import math
def test_p01s05():
    # q4: C(12, 0) = 1
    assert math.comb(12, 0) == 1
    print("P1S5 verified successfully!")

test_p01s05()
"""

save_quiz(1, 5, "Pembuktian Kebenaran Algoritme Berbasis Loop Invariant", "[[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]",
          [p1s5_q1, p1s5_q2, p1s5_q3, p1s5_q4, p1s5_q5], p1s5_verify)

print("P1S3, P1S4, P1S5 done!")
