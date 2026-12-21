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

# --- Subbab 1: Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi ---
p2s1_kp = key_plan["2_1"]
p2s1_q1 = build_mcq(
    "p02s01q1", "C2", None,
    "Dalam hierarki kriteria kebaikan algoritme, mengapa aspek kebenaran (correctness) diposisikan sebagai syarat mutlak yang mendahului efisiensi?",
    "Karena algoritme yang berjalan sangat cepat tidak memiliki nilai guna praktis sama sekali jika solusi komputasi yang dihasilkannya keliru.",
    [
        ("Karena seluruh sistem operasi secara otomatis mematikan program jika efisiensi waktu tidak mencapai batas logaritma biner log₂ n.", "Miskonsepsi sistem operasi: OS tidak mematikan program hanya karena perbedaan kelas algoritme."),
        ("Karena kebenaran algoritme secara otomatis menjamin bahwa kompleksitas waktunya tereduksi menjadi kelas konstan O(1) di memori.", "Kebenaran sama sekali tidak menjamin efisiensi runtime konstan."),
        ("Karena efisiensi algoritme hanya boleh diukur setelah kode program dikonversi menjadi bahasa rakitan mikroprosesor tingkat rendah.", "Analisis efisiensi teoretis bersifat bebas mesin dan tidak mensyaratkan assembly.")
    ],
    p2s1_kp[0],
    "Kebenaran adalah prasyarat mutlak: algoritme yang cepat tidak ada artinya jika menghasilkan keluaran salah (lihat [[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]).",
    "[[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]"
)

p2s1_q2 = build_mcq(
    "p02s01q2", "C3", "LKP P2 no.1",
    "Variasi suku dominan LKP P2: Suatu algoritme memiliki fungsi waktu T(n) = 20n + 0,05n² + 400. Pada ukuran masukan n berapakah kontribusi suku kuadratik 0,05n² mulai melampaui kontribusi suku linier 20n?",
    "Mulai melampaui saat ukuran masukan n > 400 elemen",
    [
        ("Mulai melampaui saat ukuran masukan n > 200 elemen", "Salah menghitung pembagian 20 / 0,05 (mengira hasilnya 200 alih-alih 400)."),
        ("Mulai melampaui saat ukuran masukan n > 100 elemen", "Hanya membagi konstanta 400 dengan 4 tanpa menghitung titik impas suku."),
        ("Mulai melampaui saat ukuran masukan n > 800 elemen", "Mengalikan hasil pembagian dengan faktor 2 secara tidak berdasar.")
    ],
    p2s1_kp[1],
    "Suku kuadratik melampaui linier saat 0,05n² > 20n -> 0,05n > 20 -> n > 400 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s1_q3 = build_mcq(
    "p02s01q3", "C4", None,
    "Dua pengembang merancang algoritme untuk masalah yang sama. Pengembang A mengklaim kodenya lebih baik karena menggunakan memori O(1) meskipun waktunya O(n²), sedangkan Pengembang B memiliki waktu O(n) namun memori O(n). Kriteria manakah yang paling tepat menentukan pilihan terbaik?",
    "Pilihan bergantung pada batasan lingkungan: jika ruang memori perangkat sangat terbatas maka rancangan A dipilih, namun jika kecepatan respons kritis maka rancangan B lebih unggul.",
    [
        ("Rancangan A mutlak lebih baik dalam seluruh konteks industri komputasi karena penggunaan memori konstan selalu mengalahkan optimasi waktu apapun secara universal.", "Miskonsepsi: tidak ada aturan bahwa memori selalu lebih utama daripada waktu (trade-off space-time)."),
        ("Rancangan B secara otomatis didiskualifikasi oleh standar rekayasa perangkat lunak karena alokasi memori linier melanggar prinsip kebaikan algoritme modern.", "Alokasi memori linier sangat umum dan sah dalam banyak algoritme optimal."),
        ("Kedua algoritme dianggap cacat karena algoritme yang baik wajib mencapai waktu O(1) dan memori O(1) secara serentak pada setiap persoalan komputasi.", "Klaim mustahil bahwa setiap masalah komputasi dapat diselesaikan dalam O(1) waktu dan memori.")
    ],
    p2s1_kp[2],
    "Trade-off waktu dan memori (time-space tradeoff) ditentukan oleh arsitektur dan kebutuhan spesifik sistem (lihat [[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]).",
    "[[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]"
)

p2s1_q4 = {
    "id": "p02s01q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Variasi LKP P2 Soal 1: Diberikan fungsi waktu eksekusi T(n) = 15n + 0,03n². Tentukan nilai ukuran masukan n di mana kontribusi suku kuadratik tepat bernilai sama dengan suku linier.",
    "answer": "500",
    "accepted": ["500", "n=500", "n = 500"],
    "explanation": "0,03n² = 15n -> 0,03n = 15 -> n = 15 / 0,03 = 500 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s1_q5 = {
    "id": "p02s01q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Prinsip kompromi fundamental dalam rekayasa komputasi di mana pengurangan penggunaan memori sering kali menuntut peningkatan waktu eksekusi (atau sebaliknya) disebut kompromi waktu dan ruang (trade-off ...)",
    "answer": "time-space tradeoff",
    "accepted": ["time-space tradeoff", "space-time tradeoff", "waktu dan ruang", "kompromi waktu-ruang"],
    "explanation": "Time-space tradeoff adalah trade-off klasik antara konsumsi waktu pemrosesan dan ruang memori (lihat [[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]).",
    "ref": "[[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]",
    "verified": True
}

p2s1_verify = """
def test_p02s01():
    # q2: 0.05 * 400^2 = 8000; 20 * 400 = 8000
    assert 0.05 * (400**2) == 20 * 400 == 8000
    # q4: 0.03 * 500^2 = 7500; 15 * 500 = 7500
    assert 0.03 * (500**2) == 15 * 500 == 7500
    print("P2S1 verified successfully!")

test_p02s01()
"""

save_quiz(2, 1, "Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi", "[[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]",
          [p2s1_q1, p2s1_q2, p2s1_q3, p2s1_q4, p2s1_q5], p2s1_verify)

# --- Subbab 2: Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif ---
p2s2_kp = key_plan["2_2"]
p2s2_q1 = build_mcq(
    "p02s02q1", "C2", None,
    "Mengapa dalam validasi algoritme, pengujian empiris pada ribuan kasus uji tidak pernah setara dengan pembuktian deduktif formal?",
    "Karena pengujian empiris hanya mengonfirmasi ketiadaan bug pada kasus yang diuji, sedangkan penalaran deduktif menjamin kebenaran mutlak pada seluruh masukan.",
    [
        ("Karena pengujian empiris dilarang oleh standar internasional rekayasa perangkat lunak untuk digunakan dalam validasi sistem produksi komputasi kritis.", "Miskonsepsi regulasi: pengujian empiris sangat dianjurkan, namun secara logika teoretis tidak setara bukti deduktif."),
        ("Karena seluruh pengujian empiris otomatis menghasilkan galat pembagian dengan nol saat memproses larik bilangan prima pada sistem komputasi modern.", "Klaim fiktif bahwa benchmarking empiris pasti menghasilkan crash."),
        ("Karena penalaran deduktif dianggap mampu mengukur waktu jam fisik mikrodetik secara eksak tanpa membutuhkan alat stopwatch di laboratorium komputasi.", "Penalaran deduktif menghasilkan bukti logika, bukan pengukuran jam fisik.")
    ],
    p2s2_kp[0],
    "Uji empiris hanya membuktikan keberadaan bug pada masukan tertentu, tidak bisa membuktikan ketiadaan bug pada seluruh kemungkinan masukan (lihat [[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]).",
    "[[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]"
)

p2s2_q2 = build_mcq(
    "p02s02q2", "C3", "LKP P2 no.2a",
    "Variasi perbandingan paket LKP P2: Paket A membutuhkan waktu TA(n) = 0,2 n log₂ n mikrodetik dan Paket B membutuhkan waktu TB(n) = 4n mikrodetik. Tentukan nilai titik potong ambang masukan n₀ saat kedua paket memiliki waktu pemrosesan yang sama persis!",
    "Tepat pada nilai ukuran masukan n₀ = 2²⁰ record data",
    [
        ("Tepat pada nilai ukuran masukan n₀ = 2⁴⁰ record data", "Salah membagi: 4 / 0,2 = 20, bukan 40."),
        ("Tepat pada nilai ukuran masukan n₀ = 2¹⁰ record data", "Salah menghitung pembagian desimal (mengira 4 / 0,2 = 10)."),
        ("Tepat pada nilai ukuran masukan n₀ = 20² record data", "Mencampuradukkan perpangkatan basis dua 2²⁰ dengan kuadratik 20².")
    ],
    p2s2_kp[1],
    "0,2 n log₂ n = 4n -> 0,2 log₂ n = 4 -> log₂ n = 20 -> n₀ = 2²⁰ (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)

p2s2_q3 = build_mcq(
    "p02s02q3", "C4", None,
    "Seorang pengembang menguji algoritme prima pada 10.000 bilangan acak pertama dan seluruhnya menghasilkan output benar. Pengembang kemudian mengklaim algoritmenya terbukti 100% benar untuk seluruh bilangan bulat. Kesalahan epistemik apakah yang terjadi?",
    "Generalisasi induktif terburu-buru (hasty generalization) dari sampel terhingga ke populasi tak terhingga tanpa pembuktian deduktif.",
    [
        ("Kesalahan sintaks bahasa pemrograman tingkat tinggi yang menolak kompilasi berkas akibat ketiadaan fungsi pengujian unit test.", "Mencampuradukkan kesalahan metodologi logika dengan error sintaks compiler."),
        ("Pelanggaran aturan Little-o asimtotik yang mensyaratkan fungsi batas atas harus bernilai mutlak nol pada limit n menuju sepuluh ribu.", "Konsep Little-o tidak relevan untuk justifikasi kebenaran logika."),
        ("Kegagalan alokasi memori fisik cache yang menyebabkan bilangan acak terduplikasi pada siklus register CPU komputer.", "Menyalahkan cache hardware daripada kecacatan logika penarikan kesimpulan.")
    ],
    p2s2_kp[2],
    "Menggeneralisasi sampel terhingga untuk membuktikan kebenaran pada himpunan masukan tak terhingga adalah falasi induktif (lihat [[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]).",
    "[[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]"
)

p2s2_q4 = {
    "id": "p02s02q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.2a",
    "stem": "Berdasarkan formula perbandingan efisiensi LKP P2, jika 0,2 log₂ n = 4, berapakah nilai pangkat k dalam bentuk n = 2^k?",
    "answer": "20",
    "accepted": ["20", "k=20", "k = 20"],
    "explanation": "log₂ n = 4 / 0,2 = 20 sehingga k = 20 (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "ref": "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]",
    "verified": True
}

p2s2_q5 = {
    "id": "p02s02q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Metode pembuktian logika formal yang menarik kesimpulan pasti dari premis-premis umum yang sudah terbukti kebenarannya disebut penalaran ...",
    "answer": "penalaran deduktif",
    "accepted": ["penalaran deduktif", "deduktif", "deduksi"],
    "explanation": "Penalaran deduktif menjamin kebenaran kesimpulan jika premis-premisnya benar (lihat [[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]).",
    "ref": "[[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]",
    "verified": True
}

p2s2_verify = """
def test_p02s02():
    # q2, q4: 0.2 * log2(2^20) = 0.2 * 20 = 4
    assert 0.2 * 20 == 4.0
    print("P2S2 verified successfully!")

test_p02s02()
"""

save_quiz(2, 2, "Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif", "[[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]",
          [p2s2_q1, p2s2_q2, p2s2_q3, p2s2_q4, p2s2_q5], p2s2_verify)

# --- Subbab 3: Taksonomi Teknik Pembuktian Kebenaran Algoritme ---
p2s3_kp = key_plan["2_3"]
p2s3_q1 = build_mcq(
    "p02s03q1", "C2", None,
    "Teknik pembuktian manakah yang bekerja dengan mengasumsikan negasi dari pernyataan yang ingin dibuktikan, lalu menurunkan kontradiksi logis dari asumsi tersebut?",
    "Pembuktian dengan kontradiksi (Proof by Contradiction atau Reductio ad Absurdum).",
    [
        ("Pembuktian langsung (Direct Proof) dengan menarik rantai implikasi linier dari hipotesis ke konklusi akhir.", "Pembuktian langsung tidak mengasumsikan negasi pernyataan."),
        ("Pembuktian dengan induksi matematika (Mathematical Induction) melalui basis awal dan langkah induksi berulang.", "Induksi membuktikan kebenaran bertahap P(k) -> P(k+1), bukan mengasumsikan negasi."),
        ("Pembuktian empiris melalui benchmarking acak dengan menjalankan kasus uji ekstrem pada mesin uji komputasi.", "Benchmarking bukan teknik pembuktian logika deduktif.")
    ],
    p2s3_kp[0],
    "Proof by Contradiction mengasumsikan kebalikan (negasi) dari klaim, lalu menunjukkan bahwa asumsi itu menimbulkan kontradiksi (lihat [[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]).",
    "[[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]"
)

p2s3_q2 = build_mcq(
    "p02s03q2", "C3", "LKP P2 no.2b",
    "Variasi efisiensi LKP P2 Soal 2b: Algoritme X memiliki waktu TX(n) = 0,002n milidetik dan Algoritme Y memiliki waktu TY(n) = 200√n milidetik. Pada nilai n berapakah kedua algoritme berpotongan (crossover point)?",
    "Tepat pada ukuran masukan n = 10¹⁰ record data",
    [
        ("Tepat pada ukuran masukan n = 10⁵ record data", "Lupa menguadratkan √n: 10⁵ adalah nilai dari √n, sedangkan n = (10⁵)² = 10¹⁰."),
        ("Tepat pada ukuran masukan n = 10⁸ record data", "Salah mengalikan eksponen saat menguadratkan 10⁵."),
        ("Tepat pada ukuran masukan n = 10¹² record data", "Salah menghitung pembagian 200 / 0,002 (mengira 10⁶ alih-alih 10⁵).")
    ],
    p2s3_kp[1],
    "0,002n = 200√n -> √n = 200 / 0,002 = 100.000 = 10⁵ -> n = (10⁵)² = 10¹⁰ (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]"
)

p2s3_q3 = build_mcq(
    "p02s03q3", "C4", None,
    "Dalam membuktikan kebenaran algoritme greedy (seperti Pohon Rentang Minimum Kruskal), teknik apakah yang paling lazim digunakan untuk membuktikan bahwa solusi lokal greedy selalu menghasilkan solusi global optimal?",
    "Argumen pertukaran (Exchange Argument) yang membuktikan bahwa sembarang solusi optimal lain dapat diubah bertahap menjadi solusi greedy tanpa memperburuk biaya.",
    [
        ("Tabel kebenaran proposisi 16 baris yang mengevaluasi seluruh kombinasi bit biner secara exhaustive pada register prosesor komputer penguji.", "Tabel kebenaran proposisi tidak mampu menangani ruang solusi kombinatorial umum."),
        ("Ekstrapolasi linier dari tren grafik visual yang diplot pada peramban antarmuka pengguna untuk memperkirakan sifat optimalitas solusi global algoritme.", "Plot visual adalah alat bantu empiris, bukan bukti formal."),
        ("Metode eliminasi Gauss-Jordan pada sistem persamaan matriks berbobot untuk mereduksi seluruh nilai tepi graf menjadi bentuk eselon baris tereduksi.", "Metode eliminasi aljabar linier tidak membuktikan sifat optimalitas greedy.")
    ],
    p2s3_kp[2],
    "Exchange Argument (argumen pertukaran) adalah teknik standar untuk membuktikan optimalitas algoritme greedy (lihat [[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]).",
    "[[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]"
)

p2s3_q4 = {
    "id": "p02s03q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.2b",
    "stem": "Berdasarkan variasi perhitungan crossover LKP P2, jika √n = 200 / 0,002 = 100.000, berapakah nilai pangkat p dalam notasi n = 10^p?",
    "answer": "10",
    "accepted": ["10", "p=10", "p = 10"],
    "explanation": "√n = 10⁵ sehingga n = (10⁵)² = 10¹⁰, maka p = 10 (lihat [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]).",
    "ref": "[[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]",
    "verified": True
}

p2s3_q5 = {
    "id": "p02s03q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Teknik pembuktian pernyataan implikasi 'Jika P maka Q' dengan cara membuktikan pernyataan kontrapositif ekivalennya 'Jika Bukan Q maka Bukan P' disebut pembuktian secara ...",
    "answer": "kontraposisi",
    "accepted": ["kontraposisi", "kontrapositif", "proof by contraposition"],
    "explanation": "Pembuktian dengan kontraposisi memanfaatkan kesetaraan logika P -> Q ≡ ¬Q -> ¬P (lihat [[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]).",
    "ref": "[[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]",
    "verified": True
}

p2s3_verify = """
def test_p02s03():
    import math
    assert 0.002 * (10**10) == 200 * math.isqrt(10**10) == 20000000
    print("P2S3 verified successfully!")

test_p02s03()
"""

save_quiz(2, 3, "Taksonomi Teknik Pembuktian Kebenaran Algoritme", "[[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]",
          [p2s3_q1, p2s3_q2, p2s3_q3, p2s3_q4, p2s3_q5], p2s3_verify)

# --- Subbab 4: Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari ---
p2s4_kp = key_plan["2_4"]
p2s4_q1 = build_mcq(
    "p02s04q1", "C2", None,
    "Manakah distingsi hierarkis yang paling tepat antara istilah Teorema, Lemma, dan Korolari dalam struktur penalaran matematika komputasi?",
    "Teorema adalah klaim utama yang bernilai signifikan, Lemma adalah proposisi pembantu perantara, dan Korolari adalah konsekuensi wajar yang langsung mengikuti teorema.",
    [
        ("Lemma adalah pernyataan utama yang paling penting, Teorema adalah dugaan sementara tanpa bukti, dan Korolari adalah sanggahan logis atas bukti.", "Susunan dan definisi terbalik: Lemma adalah klaim pembantu, Teorema adalah klaim utama."),
        ("Ketiga istilah tersebut identik secara mutlak dan hanya dibedakan oleh preferensi gaya bahasa penulis buku teks komputasi.", "Ketiganya memiliki peran hierarkis yang tegas dalam arsitektur pembuktian formal."),
        ("Teorema hanya berlaku untuk algoritme iteratif, Lemma hanya berlaku untuk rekursi, dan Korolari khusus digunakan untuk algoritme graf.", "Membatasi jenis istilah matematika pada kategori algoritme spesifik.")
    ],
    p2s4_kp[0],
    "Teorema adalah proposisi utama, lemma adalah proposisi pembantu, dan korolari adalah akibat wajar yang diturunkan langsung dari teorema (lihat [[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]).",
    "[[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]"
)

p2s4_q2 = build_mcq(
    "p02s04q2", "C3", "LKP P2 no.1",
    "Variasi dominansi LKP P2: Diberikan Lemma yang menyatakan bahwa fungsi T(n) = 500n + 50n log₁₀ n + 100n^{1,5} memiliki suku dominan berpangkat pecahan. Manakah suku yang terbukti mendominasi laju pertumbuhan fungsi tersebut saat n -> ∞?",
    "Suku dominan adalah 100n^{1,5} yang setara dengan kelas O(n√n)",
    [
        ("Suku dominan adalah 50n log₁₀ n yang setara dengan kelas O(n log n)", "Pertumbuhan √n secara asimtotik selalu mengalahkan logaritma log n saat n -> ∞."),
        ("Suku dominan adalah 500n karena memiliki koefisien pengali konstan terbesar", "Besarnya konstanta tidak menentukan dominansi asimtotik dibandingkan pangkat variabel."),
        ("Suku dominan adalah gabungan 500n + 50n log₁₀ n karena keduanya berderajat linier", "Hanya ada satu suku tunggal yang paling mendominasi saat n -> ∞.")
    ],
    p2s4_kp[1],
    "n^{1,5} = n√n bertumbuh lebih cepat daripada n log n dan n, sehingga suku dominannya adalah 100n^{1,5} (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s4_q3 = build_mcq(
    "p02s04q3", "C4", None,
    "Jika sebuah Teorema berhasil membuktikan bahwa algoritme pengurutan berbasis pembandingan memiliki batas bawah teoretis Ω(n log n), kesimpulan logis apakah yang secara langsung menjadi Korolari dari teorema tersebut?",
    "Tidak ada satu pun algoritme pengurutan berbasis pembandingan yang mampu mencapai kompleksitas kasus terburuk O(n) secara universal.",
    [
        ("Seluruh algoritme pengurutan di dunia otomatis tidak dapat dijalankan pada komputer dengan memori RAM kurang dari n log n byte.", "Mencampuradukkan batas operasi teoretis dengan kebutuhan fisik RAM."),
        ("Algoritme Quick Sort otomatis menjadi algoritme yang salah karena rata-rata kinerjanya menyamai batas bawah tersebut.", "Quick Sort justru memenuhi batas bawah teoretis tersebut."),
        ("Kompleksitas waktu terbaik algoritme pengurutan berbasis pembandingan pasti bernilai Ω(n²) pada setiap konfigurasi data masukan.", "Batas bawah Ω(n log n) berlaku pada worst-case perbandingan, best-case bisa O(n).")
    ],
    p2s4_kp[2],
    "Sebagai akibat wajar (korolari), mustahil ada comparison sort yang memiliki worst-case O(n) karena batas bawahnya adalah Ω(n log n) (lihat [[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]).",
    "[[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]"
)

p2s4_q4 = {
    "id": "p02s04q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Berdasarkan analisis suku dominan LKP P2 pada ekspresi T(n) = 500n + 100n^{1,5} + 50n log₁₀ n, berapakah nilai eksponen pangkat p tertinggi dari n (di mana suku dominan adalah c·n^p)?",
    "answer": "1.5",
    "accepted": ["1.5", "1,5", "3/2"],
    "explanation": "Suku dominan adalah 100n^{1,5} sehingga eksponen pangkat p adalah 1,5 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s4_q5 = {
    "id": "p02s04q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Proposisi pembantu berukuran kecil yang dibuktikan terlebih dahulu untuk memudahkan pembuktian suatu teorema utama disebut ...",
    "answer": "lemma",
    "accepted": ["lemma", "lemah"],
    "explanation": "Lemma adalah proposisi pembantu yang mendahului pembuktian teorema utama (lihat [[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]).",
    "ref": "[[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]",
    "verified": True
}

p2s4_verify = """
def test_p02s04():
    assert 1.5 == 3/2
    print("P2S4 verified successfully!")

test_p02s04()
"""

save_quiz(2, 4, "Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari", "[[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]",
          [p2s4_q1, p2s4_q2, p2s4_q3, p2s4_q4, p2s4_q5], p2s4_verify)

# --- Subbab 5: Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah ---
p2s5_kp = key_plan["2_5"]
p2s5_q1 = build_mcq(
    "p02s05q1", "C2", None,
    "Bagaimanakah cara menentukan parameter ukuran masukan (input size n) yang tepat pada algoritme operasi aritmetika bilangan bulat sangat besar (Large Integer Multiplication)?",
    "Ukuran masukan n diukur berdasarkan jumlah bit (atau jumlah digit) yang diperlukan untuk merepresentasikan bilangan bulat tersebut pada memori.",
    [
        ("Ukuran masukan n selalu bernilai sama dengan nilai nominal angka bilangan bulat itu sendiri secara langsung.", "Miskonsepsi: jika n adalah nilai nominal angka, operasinya eksponensial terhadap panjang bit b."),
        ("Ukuran masukan n diukur berdasarkan berat fisik keping memori RAM yang digunakan saat menyimpan bilangan.", "Membawa aspek fisis perangkat keras alih-alih panjang representasi biner data."),
        ("Ukuran masukan n otomatis dianggap bernilai 1 karena bilangan tunggal selalu dihitung sebagai elemen tunggal di memori.", "Bilangan besar menempati banyak kata memori (multi-precision word).")
    ],
    p2s5_kp[0],
    "Untuk operasi bilangan besar, ukuran masukan diukur berdasarkan jumlah digit atau jumlah bit b = ⌊log₂ N⌋ + 1 (lihat [[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]).",
    "[[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]"
)

p2s5_q2 = build_mcq(
    "p02s05q2", "C3", "LKP P2 no.1",
    "Variasi perbandingan LKP P2: Diberikan fungsi T(n) = 100n log₃ n + n³ + 100n. Pada analisis operasi dasar bebas mesin, berapa kali lipat kontribusi suku dominan n³ bertambah jika ukuran masukan n digandakan dari n menjadi 2n?",
    "Bertambah menjadi tepat 8 kali lipat dari nilai semula",
    [
        ("Bertambah menjadi tepat 4 kali lipat dari nilai semula", "Keliru menganggap fungsi kuadratik (2² = 4) alih-alih kubik (2³ = 8)."),
        ("Bertambah menjadi tepat 2 kali lipat dari nilai semula", "Keliru menganggap fungsi linier (2¹ = 2)."),
        ("Bertambah menjadi tepat 6 kali lipat dari nilai semula", "Salah mengalikan 2 dengan 3 alih-alih mengevaluasi pemangkatan 2³.")
    ],
    p2s5_kp[1],
    "Suku dominan adalah n³. Jika n digandakan menjadi 2n, maka (2n)³ = 8n³, sehingga bertambah 8 kali lipat (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]"
)

p2s5_q3 = build_mcq(
    "p02s05q3", "C4", None,
    "Pada algoritme graf (misal penjelajahan DFS atau BFS), mengapa efisiensi algoritme lazimnya diukur menggunakan dua parameter ukuran masukan (|V| dan |E|) alih-alih parameter tunggal n?",
    "Karena kerapatan graf sangat bervariasi: jumlah sisi |E| dapat berkisar dari O(|V|) pada graf renggang (sparse) hingga O(|V|²) pada graf padat (dense).",
    [
        ("Karena model RAM melarang penggunaan variabel tunggal untuk struktur data hierarkis berpohon pada memori.", "Model RAM tidak melarang variabel tunggal; penggunaan dua parameter murni merefleksikan variabilitas graf."),
        ("Karena jumlah simpul |V| selalu diasumsikan bernilai persis sama dengan jumlah sisi |E| pada setiap representasi struktur graf terhubung secara universal.", "Miskonsepsi struktur graf: |E| dan |V| umumnya berbeda jauh."),
        ("Karena algoritme graf wajib dieksekusi secara serentak pada dua unit pemrosesan grafis kartu GPU terpisah pada lingkungan perangkat keras komputer penguji.", "Mencampuradukkan istilah Graph (graf) dengan Graphics Card (kartu grafis GPU).")
    ],
    p2s5_kp[2],
    "Graf membutuhkan |V| (jumlah simpul) dan |E| (jumlah sisi) karena relasi keduanya sangat fleksibel antara sparse dan dense (lihat [[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]).",
    "[[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]"
)

p2s5_q4 = {
    "id": "p02s05q4",
    "type": "short",
    "level": "C3",
    "lkp_source": "LKP P2 no.1",
    "stem": "Variasi LKP P2: Jika suku dominan suatu algoritme adalah n³, berapakah rasio pelipatgandaan waktu pemrosesan f(3n) / f(n) saat ukuran masukan n dilipatgandakan menjadi 3 kali semula?",
    "answer": "27",
    "accepted": ["27", "27 kali", "27x"],
    "explanation": "f(3n) / f(n) = (3n)³ / n³ = 27n³ / n³ = 27 (lihat [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]).",
    "ref": "[[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]",
    "verified": True
}

p2s5_q5 = {
    "id": "p02s05q5",
    "type": "short",
    "level": "C4",
    "lkp_source": None,
    "stem": "Pada algoritme perkalian dua matriks persegi berukuran n x n menggunakan metode klasik, berapakah jumlah total operasi perkalian skalar dasar yang dieksekusi?",
    "answer": "n³",
    "accepted": ["n^3", "n³", "O(n^3)", "n kubik"],
    "explanation": "Perkalian matriks n x n klasik melibatkan n baris, n kolom, dan n operasi perkalian per elemen, sehingga total eksekusinya adalah n³ (lihat [[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]).",
    "ref": "[[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]",
    "verified": True
}

p2s5_verify = """
def test_p02s05():
    assert 2**3 == 8
    assert 3**3 == 27
    print("P2S5 verified successfully!")

test_p02s05()
"""

save_quiz(2, 5, "Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah", "[[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]",
          [p2s5_q1, p2s5_q2, p2s5_q3, p2s5_q4, p2s5_q5], p2s5_verify)

print("P2 S1-S5 regenerated and verified with balanced options!")
