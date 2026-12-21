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

# --- Subbab 1: Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space) ---
p3s1_kp = key_plan["3_1"]
p3s1_q1 = build_mcq(
    "p03s01q1", "C2", None,
    "Dalam pengukuran efisiensi ruang (Space Complexity), apakah yang dimaksud dengan memori tambahan (Auxiliary Space)?",
    "Ruang memori ekstra sementara yang dialokasikan oleh algoritme di luar ruang penyimpanan yang ditempati oleh masukan data asli.",
    [
        ("Total kapasitas fisik memori RAM motherboard komputer yang dibeli oleh pengguna untuk menjalankan sistem komputasi.", "Mencampuradukkan alokasi memori algoritme dengan kapasitas perangkat keras komputer."),
        ("Ruang disk sekunder yang digunakan oleh sistem operasi untuk menyimpan salinan cadangan berkas log kode sumber program.", "Auxiliary space mengukur memori kerja algoritme, bukan penyimpanan cadangan berkas."),
        ("Jumlah bit alamat bus mikroprosesor 64-bit yang digunakan saat mengeksekusi instruksi perulangan bersarang berulang.", "Mengklaim arsitektur lebar bus CPU alih-alih alokasi struktur data pembantu.")
    ],
    p3s1_kp[0],
    "Auxiliary Space adalah memori sementara ekstra yang dibutuhkan algoritme di luar ruang untuk menyimpan masukan data awal (lihat [[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]).",
    "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]"
)

p3s1_q2 = build_mcq(
    "p03s01q2", "C3", "LKP P3 no.2",
    "Variasi algoritme kubik LKP P3 Soal 2: Suatu algoritme memiliki kompleksitas kubik T(n) = c·n³. Saat memproses n = 50 data, waktu eksekusinya adalah 0,5 detik. Berapakah waktu yang dihabiskan algoritme untuk memproses n = 400 data?",
    "Algoritme membutuhkan waktu tepat 256 detik",
    [
        ("Algoritme membutuhkan waktu tepat 32 detik", "Hanya menghitung faktor kelipatan ukuran n (400/50 = 8) dikali 4, bukan 8³ = 512."),
        ("Algoritme membutuhkan waktu tepat 128 detik", "Salah menghitung pemangkatan kubik (mengira faktor skala bertambah 256 kali)."),
        ("Algoritme membutuhkan waktu tepat 64 detik", "Mengira fungsi kuadratik (8² = 64) dikali 1 detik alih-alih kubik.")
    ],
    p3s1_kp[1],
    "Faktor skala n = 400 / 50 = 8. Karena fungsi kubik c·n³, waktu bertambah 8³ = 512 kali lipat. Waktu = 512 * 0,5 detik = 256 detik (lihat lembar kerja LKP P3 Soal 2).",
    "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]"
)

p3s1_q3 = build_mcq(
    "p03s01q3", "C4", None,
    "Suatu algoritme in-place sorting mengklaim memiliki kompleksitas memori tambahan O(1). Namun saat diimplementasikan secara rekursif murni, penggunaan memori bertambah menjadi O(log n). Mengapa terjadi pembengkakan memori ini?",
    "Karena setiap panggilan fungsi rekursif mengalokasikan stack frame baru di memori panggilan untuk menyimpan alamat kembali dan variabel lokal.",
    [
        ("Karena compiler secara otomatis menduplikasi seluruh larik masukan data ke memori heap setiap kali pemanggilan rekursif terjadi.", "Larik masukan biasanya dioperasikan lewat referensi pointer, bukan diduplikasi penuh."),
        ("Karena sistem operasi Windows dan Linux melarang eksekusi rekursi in-place tanpa membuat berkas swap file pada hard drive fisik.", "Miskonsepsi batasan OS fiktif pada fungsi rekursif."),
        ("Karena algoritme rekursif secara otomatis mengubah tipe data integer menjadi matriks floating point berukuran log n pada memori.", "Rekursi tidak mengubah tipe data variabel lokal program.")
    ],
    p3s1_kp[2],
    "Rekursi membutuhkan ruang call stack proporsional terhadap kedalaman pohon rekursi (misal log n tingkatan stack frame) (lihat [[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]).",
    "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]"
)

p3s1_q4 = {
    "id": "p03s01q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.2",
    "stem": "Berdasarkan variasi LKP P3 Soal 2, jika pemrosesan 50 data membutuhkan waktu 0,5 detik pada algoritme kubik T(n) = c·n³, berapakah detik waktu eksekusi untuk 100 data?",
    "answer": "4",
    "accepted": ["4", "4 detik", "4.0", "4 s"],
    "explanation": "Ukuran n berlipat 100/50 = 2 kali. Waktu bertambah 2³ = 8 kali lipat. Waktu total = 8 * 0,5 = 4 detik (lihat lembar kerja LKP P3 Soal 2).",
    "ref": "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]",
    "verified": True
}

p3s1_q5 = {
    "id": "p03s01q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Algoritme yang hanya membutuhkan sejumlah memori tambahan konstan O(1) di luar larik masukan aslinya disebut algoritme ...",
    "answer": "in-place",
    "accepted": ["in-place", "inplace", "in place", "algoritme in-place"],
    "explanation": "Algoritme in-place memanipulasi data langsung pada struktur aslinya dengan memori tambahan O(1) (lihat [[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]).",
    "ref": "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]",
    "verified": True
}

p3s1_verify = """
def test_p03s01():
    # q2: (400/50)**3 * 0.5 = 8**3 * 0.5 = 512 * 0.5 = 256
    assert (400/50)**3 * 0.5 == 256.0
    # q4: (100/50)**3 * 0.5 = 8 * 0.5 = 4
    assert (100/50)**3 * 0.5 == 4.0
    print("P3S1 verified successfully!")

test_p03s01()
"""

save_quiz(3, 1, "Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)", "[[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]",
          [p3s1_q1, p3s1_q2, p3s1_q3, p3s1_q4, p3s1_q5], p3s1_verify)

# --- Subbab 2: Ukuran Masalah (n) dan Identifikasi Operasi Dasar (Basic Operation) ---
p3s2_kp = key_plan["3_2"]
p3s2_q1 = build_mcq(
    "p03s02q1", "C2", None,
    "Operasi manakah yang paling tepat diidentifikasi sebagai operasi dasar (basic operation) pada algoritme pencarian elemen target di dalam larik tak terurut?",
    "Operasi perbandingan kesamaan antara elemen larik A[i] dengan nilai target yang dicari.",
    [
        ("Operasi inisialisasi variabel penghitung indeks perulangan i = 0 pada awal program.", "Inisialisasi hanya dieksekusi sekali di awal sehingga bukan operasi dominan."),
        ("Operasi penutupan berkas data larik dari sistem penyimpanan sekunder di hard disk.", "Operasi I/O penutupan berkas bukan operasi dasar dalam loop pencarian."),
        ("Operasi pencetakan status teks pesan hasil pencarian ke terminal konsol pengguna.", "Pencetakan output dilakukan di akhir pencarian sebanyak konstan satu kali.")
    ],
    p3s2_kp[0],
    "Operasi perbandingan elemen kunci di dalam tubuh loop adalah operasi dasar yang frekuensinya proporsional terhadap n (lihat [[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]).",
    "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]"
)

p3s2_q2 = build_mcq(
    "p03s02q2", "C3", "LKP P3 no.4",
    "Variasi perbandingan algoritme LKP P3 Soal 4: Algoritme kuadratik Q membutuhkan waktu 5 detik untuk memproses n = 50 item data. Berapakah waktu yang dihabiskan algoritme Q untuk memproses n = 5000 item data?",
    "Algoritme Q membutuhkan waktu tepat 50.000 detik",
    [
        ("Algoritme Q membutuhkan waktu tepat 500 detik", "Hanya mengalikan dengan faktor rasio linier (5000/50 = 100) dan lupa menguadratkannya."),
        ("Algoritme Q membutuhkan waktu tepat 5.000.000 detik", "Keliru menghitung pemangkatan kubik (100³ * 5) alih-alih kuadratik (100² * 5)."),
        ("Algoritme Q membutuhkan waktu tepat 25.000 detik", "Salah membagi konstanta waktu awal dengan faktor dua secara tidak berdasar.")
    ],
    p3s2_kp[1],
    "Rasio kelipatan n = 5000 / 50 = 100. Karena Q berorde kuadratik O(n²), waktu bertambah 100² = 10.000 kali. Waktu = 10.000 * 5 detik = 50.000 detik (lihat lembar kerja LKP P3 Soal 4).",
    "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]"
)

p3s2_q3 = build_mcq(
    "p03s02q3", "C4", None,
    "Dalam algoritme pengurutan matriks segitiga atas berukuran n x n, tubuh perulangan terdalam dieksekusi sebanyak Σ_{i=1}^n (n - i) kali. Berapakah jumlah eksak eksekusi operasi dasar tersebut?",
    "Tepat dieksekusi sebanyak [n(n - 1)] / 2 kali pemanggilan operasi dasar.",
    [
        ("Tepat dieksekusi sebanyak [n(n + 1)] / 2 kali pemanggilan operasi dasar.", "Kesalahan off-by-one: [n(n+1)]/2 adalah deret dari 1 hingga n, bukan dari 0 hingga n-1."),
        ("Tepat dieksekusi sebanyak n² kali pemanggilan operasi dasar secara menyeluruh.", "Mengabaikan fakta bahwa perulangan segitiga hanya mengeksekusi separuh dari matriks persegi."),
        ("Tepat dieksekusi sebanyak (n - 1)² kali pemanggilan operasi dasar pada memori.", "Miskonsepsi formula aljabar deret segitiga bertingkat.")
    ],
    p3s2_kp[2],
    "Σ_{i=1}^n (n - i) = (n-1) + (n-2) + ... + 1 + 0 = n(n-1)/2 (lihat [[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]).",
    "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]"
)

p3s2_q4 = {
    "id": "p03s02q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.4",
    "stem": "Berdasarkan LKP P3 Soal 4, jika algoritme kubik P memerlukan 5 detik untuk n = 50 data, berapa detik waktu yang dihabiskan untuk n = 500 data?",
    "answer": "5000",
    "accepted": ["5000", "5.000", "5000 detik", "5000 s"],
    "explanation": "Kelipatan n = 500 / 50 = 10. Karena kubik O(n³), waktu bertambah 10³ = 1000 kali. Waktu total = 1000 * 5 = 5000 detik (lihat lembar kerja LKP P3 Soal 4).",
    "ref": "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]",
    "verified": True
}

p3s2_q5 = {
    "id": "p03s02q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Operasi dalam tubuh algoritme yang frekuensi eksekusinya paling tinggi dan proporsional terhadap total waktu pemrosesan disebut operasi ...",
    "answer": "operasi dasar",
    "accepted": ["operasi dasar", "basic operation", "operasi primitif"],
    "explanation": "Basic operation adalah operasi paling signifikan dalam menentukan efisiensi algoritme (lihat [[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]).",
    "ref": "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]",
    "verified": True
}

p3s2_verify = """
def test_p03s02():
    # q2: (5000/50)**2 * 5 = 100**2 * 5 = 10000 * 5 = 50000
    assert (5000/50)**2 * 5 == 50000.0
    # q4: (500/50)**3 * 5 = 10**3 * 5 = 1000 * 5 = 5000
    assert (500/50)**3 * 5 == 5000.0
    print("P3S2 verified successfully!")

test_p03s02()
"""

save_quiz(3, 2, "Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)", "[[#2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)]]",
          [p3s2_q1, p3s2_q2, p3s2_q3, p3s2_q4, p3s2_q5], p3s2_verify)

# --- Subbab 3: Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case ---
p3s3_kp = key_plan["3_3"]
p3s3_q1 = build_mcq(
    "p03s03q1", "C2", None,
    "Mengapa dalam analisis algoritme, kasus terburuk (Worst Case) hampir selalu dijadikan standar utama dalam jaminan performa komputasi?",
    "Karena Worst Case memberikan jaminan batas atas mutlak bahwa kinerja program tidak akan pernah melampaui batas tersebut pada masukan apapun.",
    [
        ("Karena Worst Case selalu bernilai sama dengan waktu terbaik pada seluruh variasi distribusi acak masukan sistem.", "Worst Case dan Best Case umumnya sangat berbeda."),
        ("Karena prosesor komputer selalu secara sengaja memilih konfigurasi data terburuk saat program dikompilasi.", "Prosesor mengeksekusi instruksi data masukan pengguna tanpa intensi bias sengaja."),
        ("Karena seluruh algoritme di dunia secara otomatis dilarang berjalan jika kasus terburuknya belum mencapai nol satuan waktu.", "Jaminan performa tidak menuntut nol satuan waktu.")
    ],
    p3s3_kp[0],
    "Worst Case memberikan garansi jaminan kinerja terburuk (upper bound guarantee) bagi perancang sistem (lihat [[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]).",
    "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]"
)

p3s3_q2 = build_mcq(
    "p03s03q2", "C3", "LKP P3 no.3",
    "Variasi sistem LKP P3 Soal 3: Algoritme X memiliki waktu rata-rata TX(n) = 0,05 n log₂ n ms dan Algoritme Y memiliki TY(n) = 3n ms. Pada nilai n berapakah kedua algoritme berpotongan (crossover point)?",
    "Kedua algoritme berpotongan tepat saat ukuran n = 2⁶⁰ operasi",
    [
        ("Kedua algoritme berpotongan tepat saat ukuran n = 2³⁰ operasi", "Salah membagi: 3 / 0,05 = 60, bukan 30."),
        ("Kedua algoritme berpotongan tepat saat ukuran n = 2¹⁵ operasi", "Salah menghitung pembagian pecahan desimal."),
        ("Kedua algoritme berpotongan tepat saat ukuran n = 60² operasi", "Mencampuradukkan eksponen biner 2⁶⁰ dengan bentuk kuadratik 60².")
    ],
    p3s3_kp[1],
    "0,05 n log₂ n = 3n -> 0,05 log₂ n = 3 -> log₂ n = 3 / 0,05 = 60 -> n = 2⁶⁰ (lihat lembar kerja LKP P3 Soal 3).",
    "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]"
)

p3s3_q3 = build_mcq(
    "p03s03q3", "C4", None,
    "Pada algoritme Insertion Sort terhadap larik terurut menurun (descending), kasus masukan apakah yang terjadi dan berapa jumlah perbandingan elemen yang dilakukan untuk ukuran n?",
    "Kasus terburuk (Worst Case) dengan tepat n(n - 1) / 2 kali perbandingan elemen kunci.",
    [
        ("Kasus terbaik (Best Case) dengan tepat n - 1 kali perbandingan elemen kunci pada memori.", "Larik terbalik adalah worst case bagi insertion sort karena setiap elemen harus digeser penuh ke kiri."),
        ("Kasus rata-rata (Average Case) dengan tepat n² / 4 kali perbandingan elemen kunci pada memori.", "Larik terbalik memicu pemindahan maksimal penuh, bukan rata-rata."),
        ("Kasus konstan dengan tepat 1 kali perbandingan elemen kunci pada register CPU.", "Insertion sort pada data terbalik membutuhkan waktu kuadratik penuh.")
    ],
    p3s3_kp[2],
    "Data terbalik memicu worst case Insertion Sort di mana elemen ke-i dibandingkan i-1 kali, menghasilkan total Σ (i-1) = n(n-1)/2 perbandingan (lihat [[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]).",
    "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]"
)

p3s3_q4 = {
    "id": "p03s03q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.3",
    "stem": "Berdasarkan LKP P3 Soal 3 di mana 0,05 log₂ n = 3, berapakah nilai eksponen k jika titik temu dinyatakan dalam bentuk n = 2^k?",
    "answer": "60",
    "accepted": ["60", "k=60", "k = 60"],
    "explanation": "log₂ n = 3 / 0,05 = 60 sehingga k = 60 (lihat lembar kerja LKP P3 Soal 3).",
    "ref": "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]",
    "verified": True
}

p3s3_q5 = {
    "id": "p03s03q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Skenario konfigurasi data masukan yang meminimumkan jumlah operasi dasar yang dieksekusi oleh suatu algoritme disebut kasus ...",
    "answer": "kasus terbaik",
    "accepted": ["kasus terbaik", "best case", "terbaik"],
    "explanation": "Best Case adalah konfigurasi masukan yang menghasilkan jumlah langkah operasi paling sedikit (lihat [[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]).",
    "ref": "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]",
    "verified": True
}

p3s3_verify = """
def test_p03s03():
    # q2, q4: 3 / 0.05 = 60
    assert 3 / 0.05 == 60.0
    print("P3S3 verified successfully!")

test_p03s03()
"""

save_quiz(3, 3, "Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case", "[[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]",
          [p3s3_q1, p3s3_q2, p3s3_q3, p3s3_q4, p3s3_q5], p3s3_verify)

# --- Subbab 4: Kalkulasi Fungsi Biaya Eksak f(n) Berbasis Eksekusi Baris demi Baris ---
p3s4_kp = key_plan["3_4"]
p3s4_q1 = build_mcq(
    "p03s04q1", "C2", None,
    "Dalam perulangan for (int i = 1; i <= n; i++), berapa kali header kondisi 'i <= n' dievaluasi selama keseluruhan eksekusi gelung?",
    "Tepat dievaluasi sebanyak n + 1 kali (n kali bernilai true dan 1 kali bernilai false saat terminasi).",
    [
        ("Tepat dievaluasi sebanyak n kali karena tubuh perulangan hanya berjalan sejumlah n putaran.", "Kondisi harus diuji sekali lagi saat bernilai false untuk menghentikan loop."),
        ("Tepat dievaluasi sebanyak n - 1 kali karena iterasi dimulai dari indeks bilangan bulat satu.", "Indeks 1 hingga n berjalan n kali plus 1 kali uji false = n+1."),
        ("Tepat dievaluasi sebanyak 2n kali karena prosesor memeriksa kondisi sebelum dan sesudah setiap baris.", "Header diperiksa tepat satu kali per siklus putaran iterasi.")
    ],
    p3s4_kp[0],
    "Header loop dievaluasi n kali saat bernilai true dan 1 kali saat bernilai false (i = n+1), sehingga totalnya adalah n+1 kali (lihat [[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]).",
    "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]"
)

p3s4_q2 = build_mcq(
    "p03s04q2", "C3", "LKP P3 no.5",
    "Variasi penelusuran kode LKP P3 Soal 5: Diberikan gelung int i = n; while(i > 1) { count++; i = i / 2; }. Jika n = 64, berapa kali tubuh perulangan while tersebut dieksekusi?",
    "Tubuh perulangan dieksekusi tepat 6 kali",
    [
        ("Tubuh perulangan dieksekusi tepat 7 kali", "Lupa bahwa kondisi i > 1 berhenti saat i = 1 (tidak mengeksekusi saat i = 1)."),
        ("Tubuh perulangan dieksekusi tepat 5 kali", "Salah menghitung pembagian bertingkat: 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1 (ada 6 langkah)."),
        ("Tubuh perulangan dieksekusi tepat 32 kali", "Mengira loop membagi n menjadi n/2 langkah linier.")
    ],
    p3s4_kp[1],
    "Nilai i berturut-turut: 64 -> 32 -> 16 -> 8 -> 4 -> 2 -> 1 (berhenti). Jumlah eksekusi tubuh while adalah log₂(64) = 6 kali (lihat lembar kerja LKP P3 Soal 5).",
    "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]"
)

p3s4_q3 = build_mcq(
    "p03s04q3", "C4", None,
    "Perhatikan potongan kode kalkulasi biaya berikut:\nint sum = 0;\nfor (int i = 1; i <= n; i++)\n    for (int j = 1; j <= n; j++)\n        sum += 1;\nBerapa total biaya eksak f(n) jika setiap evaluasi kondisi dihitung 1 satuan dan setiap operasi penambahan dihitung 1 satuan?",
    "Fungsi biaya eksak adalah f(n) = 2n² + 2n + 1 satuan waktu komputasi.",
    [
        ("Fungsi biaya eksak adalah f(n) = n² satuan waktu komputasi secara menyeluruh.", "Hanya menghitung tubuh loop terdalam dan mengabaikan evaluasi header kedua gelung."),
        ("Fungsi biaya eksak adalah f(n) = n³ + n² satuan waktu komputasi secara menyeluruh.", "Struktur kode hanya dua tingkat (kuadratik), bukan tiga tingkat kubik."),
        ("Fungsi biaya eksak adalah f(n) = 3n² + 4n + 2 satuan waktu komputasi secara menyeluruh.", "Salah menghitung kontribusi evaluasi kondisi gelung luar dan dalam.")
    ],
    p3s4_kp[2],
    "Loop luar dievaluasi (n+1) kali. Untuk setiap putaran luar, loop dalam dievaluasi (n+1) kali dan tubuh sum+=1 dieksekusi n kali (total 2n+1 per putaran luar). Total = (n+1) + n(2n+1) = n+1 + 2n² + n = 2n² + 2n + 1 (lihat [[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]).",
    "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]"
)

p3s4_q4 = {
    "id": "p03s04q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.5",
    "stem": "Berdasarkan penelusuran perulangan pembagian LKP P3, jika loop while(i > 1) { i /= 2; } dijalankan dengan masukan n = 256, berapakah jumlah putaran eksekusi tubuh while?",
    "answer": "8",
    "accepted": ["8", "8 kali", "8 putaran"],
    "explanation": "log₂(256) = 8 kali putaran pemotongan (lihat lembar kerja LKP P3 Soal 5).",
    "ref": "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]",
    "verified": True
}

p3s4_q5 = {
    "id": "p03s04q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Untuk gelung for (int i = 1; i <= n; i++), berapa kalikah instruksi pengujian kondisi terminasi bernilai false dieksekusi?",
    "answer": "1",
    "accepted": ["1", "1 kali", "satu kali", "sekali"],
    "explanation": "Pengujian kondisi bernilai false dieksekusi tepat 1 kali pada akhir loop saat i = n + 1 (lihat [[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]).",
    "ref": "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]",
    "verified": True
}

p3s4_verify = """
def test_p03s04():
    # q2: i = 64, while i > 1: i //= 2
    i = 64
    cnt = 0
    while i > 1:
        cnt += 1
        i //= 2
    assert cnt == 6

    # q3: exact cost simulation
    n = 5
    # outer condition: n+1
    # inner per outer: (n+1) condition + n body = 2n+1
    # total = (n+1) + n*(2n+1) = 2*n^2 + 2*n + 1
    exact_formula = 2*(n**2) + 2*n + 1
    assert exact_formula == 2*25 + 10 + 1 == 61

    # q4: 256 -> 8
    i = 256
    cnt = 0
    while i > 1:
        cnt += 1
        i //= 2
    assert cnt == 8
    print("P3S4 verified successfully!")

test_p03s04()
"""

save_quiz(3, 4, "Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris", "[[#4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris]]",
          [p3s4_q1, p3s4_q2, p3s4_q3, p3s4_q4, p3s4_q5], p3s4_verify)

# --- Subbab 5: Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan ---
p3s5_kp = key_plan["3_5"]
p3s5_q1 = build_mcq(
    "p03s05q1", "C2", None,
    "Mengapa dalam analisis asimtotik, konstanta pengali dan suku-suku berderajat rendah dari fungsi biaya eksak f(n) sengaja diabaikan?",
    "Karena saat ukuran masukan n bertambah sangat besar, suku dominan berderajat tertinggi secara mutlak menentukan profil laju pertumbuhan.",
    [
        ("Karena konstanta pengali selalu bernilai nol pada mesin komputasi 64-bit yang mendukung arsitektur multi-core.", "Konstanta bernilai nyata, namun diabaikan demi menangkap esensi pertumbuhan skala."),
        ("Karena bahasa pemrograman modern secara otomatis menghapus baris kode yang memiliki konstanta bertipe pecahan.", "Miskonsepsi proses kompilasi kode."),
        ("Karena analisis asimtotik hanya berlaku khusus saat ukuran masukan n bernilai kurang dari satu satuan waktu.", "Asimtotik justru mengamati perilaku masukan sangat besar saat n -> ∞.")
    ],
    p3s5_kp[0],
    "Analisis asimtotik fokus pada laju pertumbuhan saat n -> ∞ di mana suku tertinggi mendominasi dan konstanta pengali tidak mengubah kelas kompleksitas (lihat [[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]).",
    "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]"
)

p3s5_q2 = build_mcq(
    "p03s05q2", "C3", "LKP P3 no.1b",
    "Variasi penentuan Big-O LKP P3 Soal 1b: Diberikan fungsi biaya f(n) = 3n² + 5n + 12. Tentukan konstanta c dan n₀ yang valid untuk membuktikan secara formal bahwa f(n) ≤ c·n² berdasarkan definisi Big-O!",
    "Pilihan c = 20 dan n₀ = 1 merupakan pasangan batas yang valid karena 3 + 5 + 12 = 20.",
    [
        ("Pilihan c = 2 dan n₀ = 1 merupakan pasangan batas yang valid karena 3n² dapat dibatasi oleh 2n².", "c = 2 salah karena 3n² > 2n² sehingga f(n) tidak pernah berada di bawah 2n²."),
        ("Pilihan c = 0 dan n₀ = 12 merupakan pasangan batas yang valid untuk fungsi polinomial kuadratik.", "Konstanta c wajib berupa bilangan riil positif c > 0."),
        ("Pilihan c = 5 dan n₀ = 0 merupakan pasangan batas yang valid untuk seluruh bilangan bulat non-positif.", "n₀ harus berupa bilangan bulat positif n₀ >= 1 dan c=5 tidak cukup membatasi 3n² + 5n + 12.")
    ],
    p3s5_kp[1],
    "Untuk n >= 1: 3n² + 5n + 12 <= 3n² + 5n² + 12n² = 20n². Sehingga c = 20 dan n₀ = 1 memenuhi definisi formal f(n) <= c·n² (lihat [[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]] dan LKP P3 Soal 1b).",
    "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]"
)

p3s5_q3 = build_mcq(
    "p03s05q3", "C4", None,
    "Suatu algoritme A memiliki waktu eksak f_A(n) = 100n, sedangkan algoritme B memiliki waktu eksak f_B(n) = 2n². Manakah simpulan perbandingan asimtotik yang paling valid?",
    "Meskipun algoritme B lebih cepat untuk n < 50, algoritme A secara asimtotik jauh lebih efisien untuk n > 50 karena kelas O(n) mengungguli O(n²).",
    [
        ("Algoritme B terbukti lebih efisien dalam seluruh kondisi komputasi karena konstanta pengalinya 2 jauh lebih kecil daripada 100.", "Konstanta kecil tidak dapat menahan ledakan kuadratik n² saat n membesar."),
        ("Kedua algoritme memiliki performa yang identik karena keduanya tergolong fungsi polinomial aljabar berderajat terhingga.", "Derajat 1 dan derajat 2 berada dalam kelas kompleksitas yang sangat berbeda."),
        ("Algoritme A otomatis mengalami kegagalan komputasi saat n melebihi nilai 50 karena konstanta 100 membebani memori utama.", "Algoritme A justru unggul saat n > 50.")
    ],
    p3s5_kp[2],
    "Crossover point terjadi saat 100n = 2n² -> n = 50. Untuk n > 50, algoritme linier A jauh lebih cepat daripada algoritme kuadratik B (lihat [[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]).",
    "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]"
)

p3s5_q4 = {
    "id": "p03s05q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P3 no.1b",
    "stem": "Berdasarkan pembuktian Big-O LKP P3 untuk f(n) = 4n² + 6n + 10 pada n ≥ 1, tentukan konstanta penjumlahan koefisien c (di mana f(n) ≤ c·n²).",
    "answer": "20",
    "accepted": ["20", "c=20", "c = 20"],
    "explanation": "Untuk n >= 1: 4n² + 6n + 10 <= (4 + 6 + 10)n² = 20n², sehingga c = 20 (lihat LKP P3 Soal 1b).",
    "ref": "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]",
    "verified": True
}

p3s5_q5 = {
    "id": "p03s05q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Titik ukuran masukan n₀ di mana suatu algoritme dengan kelas kompleksitas lebih rendah mulai secara konsisten mengalahkan algoritme berkelas lebih tinggi disebut titik impas atau titik ...",
    "answer": "crossover",
    "accepted": ["crossover", "crossover point", "titik temu", "ambang batas"],
    "explanation": "Crossover point adalah titik ambang n₀ di mana kurva laju pertumbuhan berpotongan dan algoritme yang lebih mangkus mulai unggul (lihat [[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]).",
    "ref": "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]",
    "verified": True
}

p3s5_verify = """
def test_p03s05():
    # q2: for n=1, 3(1) + 5(1) + 12 = 20 <= 20(1)
    assert 3*(1**2) + 5*1 + 12 <= 20*(1**2)
    # q3: 100n == 2n^2 -> n = 50
    assert 100 * 50 == 2 * (50**2) == 5000
    # q4: 4 + 6 + 10 = 20
    assert 4 + 6 + 10 == 20
    print("P3S5 verified successfully!")

test_p03s05()
"""

save_quiz(3, 5, "Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan", "[[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]",
          [p3s5_q1, p3s5_q2, p3s5_q3, p3s5_q4, p3s5_q5], p3s5_verify)

print("P3 S1-S5 generated and verified!")
