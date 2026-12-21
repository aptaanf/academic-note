import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 6: Gelung Bersarang dengan Batas Multivariat: Kompleksitas Θ(nm)
# Key Plan: 4_6 -> [3, 0, 1]
# ==============================================================================
p4_s6_questions = [
    {
        "id": "p04s06q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa dalam analisis algoritme dengan masukan multivariat berukuran n × m (misalnya matriks atau citra digital), analis tidak boleh langsung mengasumsikan kompleksitasnya sebagai Θ(n²)?",
        "options": [
            {
                "text": "Karena bahasa pemrograman modern seperti C dan Python selalu mewajibkan matriks dialokasikan sebagai larik satu dimensi flat.",
                "correct": False,
                "misconception": "Mengaitkan representasi memori linier dengan batasan matematika asimtotik multivariat."
            },
            {
                "text": "Karena indeks kolom m selalu bernilai eksponensial terhadap baris n pada seluruh struktur data tabel hash memori komputer.",
                "correct": False,
                "misconception": "Mengasumsikan relasi eksponensial tanpa dasar pada dimensi matriks."
            },
            {
                "text": "Karena perkalian dua variabel independen n dan m melanggar kaidah penulisan notasi Big-O menurut standar IEEE komputasi.",
                "correct": False,
                "misconception": "Notasi multivariat Big-O(nm) sepenuhnya sah dan standar dalam ilmu komputer."
            },
            {
                "text": "Karena n dan m dapat bertumbuh dengan laju berbeda secara independen (misalnya m bernilai konstan atau m jauh lebih besar dari n).",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Pada masukan multivariat, n dan m adalah dua parameter independen. Jika m bernilai konstan k, kompleksitasnya menjadi Θ(n); jika m = Θ(n²), kompleksitasnya menjadi Θ(n³). Oleh karena itu, kita tidak boleh mengasumsikan n = m tanpa keterangan spesifik (lihat [[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]).",
        "ref": "[[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]",
        "verified": True
    },
    {
        "id": "p04s06q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.10",
        "stem": "Variasi LKP P4: Tinjau algoritme pemfilteran citra berikut:\nfor (int i = 0; i < 2*n; i++) {\n    for (int j = 0; j < 3*m; j++) {\n        filter(i, j); // Operasi O(1)\n    }\n}\nBerapakah total frekuensi operasi 'filter(i, j)' dan kelas kompleksitas asimtotiknya?",
        "options": [
            {
                "text": "T(n, m) = 6nm kali eksekusi, dengan kelas kompleksitas asimtotik Θ(nm) secara multivariat.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "T(n, m) = 5nm kali eksekusi, dengan kelas kompleksitas asimtotik Θ(n + m) berdasarkan aturan penjumlahan.",
                "correct": False,
                "misconception": "Menjumlahkan koefisien 2+3=5 dan menerapkan aturan ADD padahal gelung bersarang MULTIPLY."
            },
            {
                "text": "T(n, m) = 6n² kali eksekusi, dengan kelas kompleksitas asimtotik Θ(n²) karena menganggap dimensi m sama dengan n.",
                "correct": False,
                "misconception": "Mengabaikan variabel independen m dan menyamaratakannya menjadi n."
            },
            {
                "text": "T(n, m) = 6m² kali eksekusi, dengan kelas kompleksitas asimtotik Θ(m²) akibat dominasi parameter kolom citra.",
                "correct": False,
                "misconception": "Mengabaikan variabel independen n."
            }
        ],
        "explanation": "Gelung luar berulang 2n kali dan gelung dalam berulang 3m kali secara independen. Berdasarkan aturan perkalian (MULTIPLY), total eksekusi adalah 2n * 3m = 6nm kali. Karena konstanta 6 diabaikan dalam batas ketat, kompleksitasnya adalah Θ(nm) (lihat [[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]).",
        "ref": "[[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]",
        "verified": True
    },
    {
        "id": "p04s06q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebuah algoritme memiliki kompleksitas awal Θ(nm). Jika diketahui bahwa masukan matriks selalu memiliki relasi dimensi kolom m = Θ(n²), manakah pernyataan yang paling tepat?",
        "options": [
            {
                "text": "Kompleksitas algoritme tetap mutlak ditulis Θ(nm) dan tidak boleh diubah menjadi notasi variabel tunggal dalam kondisi apa pun.",
                "correct": False,
                "misconception": "Jika relasi m terhadap n diketahui, kita dapat dan harus mensubstitusikannya menjadi fungsi satu variabel."
            },
            {
                "text": "Kompleksitas algoritme dapat disederhanakan menjadi fungsi variabel tunggal Θ(n³) setelah mensubstitusikan m = Θ(n²).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas algoritme berubah menjadi Θ(n² log n) karena perbedaan rasio pertambahan antar dimensi matriks.",
                "correct": False,
                "misconception": "Menduga munculnya faktor logaritma tanpa ada pembagian biner."
            },
            {
                "text": "Kompleksitas algoritme turun menjadi linear Θ(n) karena dominasi baris membatalkan pertumbuhan kolom pada arsitektur GPU.",
                "correct": False,
                "misconception": "Substitusi m=n^2 meningkatkan kompleksitas, bukan menurunkannya."
            }
        ],
        "explanation": "Ketika relasi antara dua variabel masukan diketahui secara definitif (misalnya m = Θ(n²)), analis dapat mensubstitusikan m ke dalam fungsi multivariat: Θ(n * m) = Θ(n * n²) = Θ(n³) (lihat [[#6.2 Transisi ke Variabel Tunggal: Kapan $\\Theta(nm) = \\Theta(n^2)$?]]).",
        "ref": "[[#6.2 Transisi ke Variabel Tunggal: Kapan $\\Theta(nm) = \\Theta(n^2)$?]]",
        "verified": True
    },
    {
        "id": "p04s06q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.10",
        "stem": "Variasi LKP P4: Tinjau potongan kode berikut:\nint ops = 0;\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= m; j++) {\n        ops += 2;\n    }\n}\nJika diberikan n = 50 dan m = 80, berapakah nilai akhir dari variabel 'ops'?",
        "answer": "8000",
        "accepted": ["8000", "delapan ribu"],
        "explanation": "Gelung luar berulang 50 kali dan gelung dalam berulang 80 kali. Total iterasi badan perulangan adalah 50 * 80 = 4000 kali. Karena setiap iterasi menambah ops sebesar 2, nilai akhir ops adalah 4000 * 2 = 8000.",
        "ref": "[[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]",
        "verified": True
    },
    {
        "id": "p04s06q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tentukan kelas kompleksitas Big-Theta dari struktur gelung multivariat:\nfor (int i = 0; i < n; i++) {\n    for (int j = 1; j <= m; j *= 2) {\n        process(); // O(1)\n    }\n}",
        "answer": "Θ(n log m)",
        "accepted": [
            "Θ(n log m)",
            "O(n log m)",
            "theta(n log m)",
            "n log m",
            "Θ(nlogm)",
            "O(nlogm)",
            "theta(nlogm)",
            "nlogm"
        ],
        "explanation": "Gelung luar berulang n kali secara linier. Gelung dalam memperbarui j dengan perkalian j *= 2 hingga batas m sehingga berulang sebanyak ⌊log₂ m⌋ + 1 = Θ(log m) kali. Berdasarkan aturan perkalian, total kompleksitasnya adalah Θ(n log m) (lihat [[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]).",
        "ref": "[[#6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom]]",
        "verified": True
    }
]

p4_s6_verify = """# Verification for P04S06
# Q2: 2n * 3m = 6nm
n, m = 10, 15
steps = 0
for i in range(2*n):
    for j in range(3*m):
        steps += 1
assert steps == 6 * n * m, f"Q2 steps expected {6*n*m}, got {steps}"

# Q4: ops for n=50, m=80
ops = 0
for i in range(1, 51):
    for j in range(1, 81):
        ops += 2
assert ops == 8000, f"Q4 ops expected 8000, got {ops}"

# Q5: n log m
n, m = 10, 64
steps_log = 0
for i in range(n):
    j = 1
    while j <= m:
        steps_log += 1
        j *= 2
# j takes values 1, 2, 4, 8, 16, 32, 64 -> 7 steps per outer iteration. Total 70.
assert steps_log == n * 7, f"Q5 steps expected {n*7}, got {steps_log}"

print("P04S06 verification passed 100%!")
"""

save_quiz(4, 6, "Gelung Bersarang dengan Batas Multivariat: Kompleksitas $\\Theta(nm)$",
          "[[#6. Gelung Bersarang dengan Batas Multivariat: Kompleksitas $\\Theta(nm)$]]",
          p4_s6_questions, p4_s6_verify)

# ==============================================================================
# SUBBAB 7: Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial
# Key Plan: 4_7 -> [2, 0, 1]
# ==============================================================================
p4_s7_questions = [
    {
        "id": "p04s07q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa gelung dengan pembaruan multiplikatif 'i = i * 2' (dimulai dari i = 1 hingga i < n) menghasilkan kelas kompleksitas logaritmik Θ(log n)?",
        "options": [
            {
                "text": "Karena pembaruan perkalian memicu pembagian floating-point otomatis pada memori register unit aritmetika prosesor.",
                "correct": False,
                "misconception": "Mengaitkan komputasi logaritma dengan operasi floating point hardware."
            },
            {
                "text": "Karena batas atas n secara otomatis dikonversi oleh sistem operasi menjadi nilai logaritmik saat kompilasi dijalankan.",
                "correct": False,
                "misconception": "Batas n tidak dikonversi oleh compiler."
            },
            {
                "text": "Karena nilai i pada langkah ke-k adalah 2^k, sehingga jumlah langkah k untuk mencapai batas n berbanding lurus dengan log₂ n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena kompiler mendeteksi loop tak hingga dan memotong iterasi menggunakan algoritme pencarian biner heuristik.",
                "correct": False,
                "misconception": "Menganggap kompiler memotong loop tak hingga."
            }
        ],
        "explanation": "Pada pembaruan i = i * 2, nilai i membentuk barisan geometri: 1, 2, 4, 8, ..., 2^k. Gelung berhenti saat 2^k >= n, yang memberikan k = ⌈log₂ n⌉ iterasi. Maka kompleksitas waktunya adalah Θ(log n) (lihat [[#7.2 Pembaruan Multiplikatif: Kompleksitas Waktu Logaritmik $\\Theta(\\log n)$]]).",
        "ref": "[[#7.2 Pembaruan Multiplikatif: Kompleksitas Waktu Logaritmik $\\Theta(\\log n)$]]",
        "verified": True
    },
    {
        "id": "p04s07q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.5",
        "stem": "Variasi LKP P4: Tinjau potongan kode pemangkatan berulang berikut:\nint count = 0;\nfor (int i = 2; i < n; i = i * i) {\n    count++;\n}\nManakah kelas kompleksitas waktu asimtotik yang tepat untuk potongan kode di atas?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(log log n) karena variabel i bertumbuh sangat cepat dengan pemangkatan ganda 2^(2^k).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log n) karena operasi perkalian selalu menghasilkan fungsi logaritmik satu tingkat.",
                "correct": False,
                "misconception": "Menyamakan pemangkatan i = i*i dengan perkalian konstan i = i*2."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(√n) karena pemangkatan kuadrat berlawanan langsung dengan operasi akar kuadrat.",
                "correct": False,
                "misconception": "Mengacaukan arah operasi akar dan pemangkatan berulang."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(1) karena perulangan selalu berhenti setelah maksimal dua putaran untuk semua bilangan bulat.",
                "correct": False,
                "misconception": "Meskipun sangat cepat, perulangan tetap bertumbuh seiring pertumbuhan n."
            }
        ],
        "explanation": "Pada langkah ke-k, nilai i adalah 2^(2^k). Gelung berhenti saat 2^(2^k) >= n. Dengan menerapkan logaritma dua kali, diperoleh 2^k >= log₂ n sehingga k >= log₂(log₂ n). Oleh karena itu, kompleksitasnya adalah Θ(log log n) (lihat [[#7.3 Pembaruan Eksponensial: Kompleksitas Waktu Doubly Logarithmic $\\Theta(\\log \\log n)$]]).",
        "ref": "[[#7.3 Pembaruan Eksponensial: Kompleksitas Waktu Doubly Logarithmic $\\Theta(\\log \\log n)$]]",
        "verified": True
    },
    {
        "id": "p04s07q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Seorang mahasiswa menyimpulkan bahwa gelung 'for (int i = 1; i < n; i += 5)' memiliki kompleksitas Θ(log n) karena 'indeks melompati 5 elemen setiap putaran'. Mengapa kesimpulan tersebut keliru?",
        "options": [
            {
                "text": "Karena gelung tersebut sebenarnya memiliki kompleksitas kuadratik Θ(n²) akibat lompatan indeks yang besar.",
                "correct": False,
                "misconception": "Lompatan +5 tidak menghasilkan kompleksitas kuadratik."
            },
            {
                "text": "Karena penambahan konstan (+5) adalah deret aritmetika yang membutuhkan n/5 langkah sehingga tetap linier Θ(n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena perulangan for dengan pertambahan lima dilarang dalam spesifikasi standar bahasa pemrograman C modern.",
                "correct": False,
                "misconception": "Sintaks loop i += 5 sepenuhnya valid."
            },
            {
                "text": "Karena kompleksitas logaritmik hanya dapat dicapai apabila nilai awal variabel perulangan diinisialisasi dengan angka nol.",
                "correct": False,
                "misconception": "Inisialisasi 0 pada perkalian justru menyebabkan infinite loop."
            }
        ],
        "explanation": "Lompatan penambahan (i += 5) adalah pertumbuhan aritmetika, menghasilkan jumlah langkah n/5 = Θ(n). Kompleksitas logaritmik hanya terjadi pada pertumbuhan geometris/multiplikatif di mana i dikalikan atau dibagi dengan konstanta (lihat [[#7.1 Pembaruan Aritmetika Tambah Konstanta: $i = i + 1$ vs $i = i + 2$]]).",
        "ref": "[[#7.1 Pembaruan Aritmetika Tambah Konstanta: $i = i + 1$ vs $i = i + 2$]]",
        "verified": True
    },
    {
        "id": "p04s07q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.2",
        "stem": "Variasi LKP P4: Tinjau gelung multiplikatif berikut:\nint iter = 0;\nfor (int i = 1; i < n; i *= 4) {\n    iter++;\n}\nJika masukan yang diberikan adalah n = 1024, berapakah jumlah tepat eksekusi 'iter++'?",
        "answer": "5",
        "accepted": ["5", "lima"],
        "explanation": "Nilai i adalah 1, 4, 16, 64, 256. Saat i = 1024, kondisi i < 1024 bernilai false sehingga gelung berhenti. Pernyataan iter++ dieksekusi tepat 5 kali.",
        "ref": "[[#7.2 Pembaruan Multiplikatif: Kompleksitas Waktu Logaritmik $\\Theta(\\log n)$]]",
        "verified": True
    },
    {
        "id": "p04s07q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tentukan kelas kompleksitas Big-Theta dari gelung bersarang di mana kedua tingkatannya diperbarui secara multiplikatif:\nfor (int i = 1; i <= n; i *= 2) {\n    for (int j = 1; j <= n; j *= 2) {\n        op(); // O(1)\n    }\n}",
        "answer": "Θ(log² n)",
        "accepted": [
            "Θ(log² n)",
            "Θ(log^2 n)",
            "O(log² n)",
            "O(log^2 n)",
            "theta(log² n)",
            "theta(log^2 n)",
            "log² n",
            "log^2 n",
            "Θ((log n)^2)",
            "O((log n)^2)"
        ],
        "explanation": "Gelung luar berulang sebanyak Θ(log n) kali dan gelung dalam berulang sebanyak Θ(log n) kali secara independen. Berdasarkan prinsip MULTIPLY, total kompleksitasnya adalah Θ(log n) * Θ(log n) = Θ(log² n) (lihat [[#7.2 Pembaruan Multiplikatif: Kompleksitas Waktu Logaritmik $\\Theta(\\log n)$]]).",
        "ref": "[[#7.2 Pembaruan Multiplikatif: Kompleksitas Waktu Logaritmik $\\Theta(\\log n)$]]",
        "verified": True
    }
]

p4_s7_verify = """# Verification for P04S07
# Q2: repeated squaring steps for n = 65536
n = 65536
steps = 0
i = 2
while i < n:
    steps += 1
    i = i * i
# i: 2 (step 1, i->4), 4 (step 2, i->16), 16 (step 3, i->256), 256 (step 4, i->65536)
# log2(log2(65536)) = log2(16) = 4
assert steps == 4, f"Q2 steps expected 4, got {steps}"

# Q4: i = 1; i < 1024; i *= 4
n = 1024
iter_count = 0
i = 1
while i < n:
    iter_count += 1
    i *= 4
assert iter_count == 5, f"Q4 iter expected 5, got {iter_count}"

print("P04S07 verification passed 100%!")
"""

save_quiz(4, 7, "Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial",
          "[[#7. Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial]]",
          p4_s7_questions, p4_s7_verify)

# ==============================================================================
# SUBBAB 8: Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)
# Key Plan: 4_8 -> [3, 1, 2]
# ==============================================================================
p4_s8_questions = [
    {
        "id": "p04s08q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Berdasarkan Teorema Aturan Penjumlahan Asimtotik (Rule of Sum), jika suatu algoritme mengeksekusi dua blok berurutan dengan durasi T₁(n) ∈ Θ(n) dan T₂(n) ∈ Θ(n²), berapakah kompleksitas total program tersebut?",
        "options": [
            {
                "text": "Kompleksitas total adalah Θ(n³) karena waktu eksekusi kedua blok program otomatis dikalikan berdasarkan aturan perkalian deret instruksi majemuk.",
                "correct": False,
                "misconception": "Mencampur aturan penjumlahan (sekuensial) dengan aturan perkalian (bersarang)."
            },
            {
                "text": "Kompleksitas total adalah Θ(n) karena blok pertama yang berjalan lebih cepat menentukan batas bawah kecepatan program.",
                "correct": False,
                "misconception": "Mengira blok terkecil mendominasi kompleksitas."
            },
            {
                "text": "Kompleksitas total adalah Θ(n log n) yang merupakan nilai rata-rata geometris antara kedua blok program.",
                "correct": False,
                "misconception": "Membuat estimasi rata-rata geometris tanpa dasar matematis."
            },
            {
                "text": "Kompleksitas total adalah Θ(n²) karena dalam aturan penjumlahan asimtotik, suku dengan laju pertumbuhan tertinggilah yang mendominasi.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Pada blok sekuensial, total waktu adalah T(n) = T₁(n) + T₂(n) = c₁n + c₂n². Menurut aturan penjumlahan asimtotik (Rule of Sum), suku dengan derajat tertinggi mendominasi seluruh suku lainnya untuk n menuju tak hingga sehingga T(n) ∈ Θ(n²) (lihat [[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]).",
        "ref": "[[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]",
        "verified": True
    },
    {
        "id": "p04s08q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.7",
        "stem": "Variasi LKP P4: Tinjau struktur perulangan bertingkat tiga berikut:\nfor (int i = 0; i < n; i++) {\n    for (int j = 0; j < n; j++) {\n        for (int k = 1; k < n; k *= 3) {\n            total++;\n        }\n    }\n}\nManakah kelas kompleksitas Big-Theta yang tepat untuk potongan program di atas?",
        "options": [
            {
                "text": "Kelas kompleksitasnya adalah Θ(n³) karena terdapat tiga tingkatan lapisan gelung for bersarang yang masing-masing berjalan linier n kali.",
                "correct": False,
                "misconception": "Mengabaikan bahwa gelung terdalam berjalan logaritmik (k *= 3), bukan linier."
            },
            {
                "text": "Kelas kompleksitasnya adalah Θ(n² log n) karena dua gelung luar berulang linier n sedangkan gelung terdalam berulang logaritmik.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kelas kompleksitasnya adalah Θ(n log² n) karena lompatan perkalian tiga mendominasi dua gelung terluar program.",
                "correct": False,
                "misconception": "Salah menduga dua gelung logaritmik padahal gelung i dan j berulang n kali."
            },
            {
                "text": "Kelas kompleksitasnya adalah Θ(3n²) karena faktor pengali tiga pada variabel k diubah menjadi konstanta pengali luar.",
                "correct": False,
                "misconception": "Mengeluarkan faktor 3 dari gelung menjadi konstanta linier."
            }
        ],
        "explanation": "Gelung i berulang n kali, gelung j berulang n kali, dan gelung k berulang ⌈log₃ n⌉ kali. Berdasarkan aturan MULTIPLY untuk gelung bersarang independen: T(n) = n * n * log₃ n = Θ(n² log n) (lihat [[#8.2 Komposisi Bersarang dan Sekuensial Campuran]]).",
        "ref": "[[#8.2 Komposisi Bersarang dan Sekuensial Campuran]]",
        "verified": True
    },
    {
        "id": "p04s08q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P4 Bagian B no.3",
        "stem": "Perhatikan jebakan variabel tanpa reset pada variasi LKP P4 berikut:\nint c = 0;\nfor (int i = 0; i < n; i++) {\n    while (c < n) {\n        sum += c;\n        c++;\n    }\n}\nBerapakah total frekuensi operasi 'c++' dieksekusi selama seluruh algoritme berjalan?",
        "options": [
            {
                "text": "Operasi dieksekusi tepat n² kali karena while berada di dalam gelung for yang berulang n kali.",
                "correct": False,
                "misconception": "Mengira while dieksekusi n kali di setiap putaran for, padahal c tidak di-reset."
            },
            {
                "text": "Operasi dieksekusi sebanyak n(n+1)/2 kali mengikuti pola deret aritmetika gelung dependen.",
                "correct": False,
                "misconception": "Mengira while bergantung pada i padahal kondisinya c < n."
            },
            {
                "text": "Operasi dieksekusi tepat n kali karena variabel c tidak pernah di-reset sehingga while hanya aktif pada iterasi i = 0.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Operasi dieksekusi tak hingga kali karena gelung while memicu kondisi kebuntuan logika (deadlock).",
                "correct": False,
                "misconception": "Variabel c bertambah terus hingga n lalu berhenti, tidak ada loop tak hingga."
            }
        ],
        "explanation": "Variabel c diinisialisasi 0 di luar gelung for dan TIDAK di-reset di dalam gelung for. Pada iterasi pertama (i = 0), while berjalan dari c = 0 hingga c = n (n kali eksekusi). Setelah itu c bernilai n, sehingga pada iterasi i = 1, 2, ..., n-1 kondisi c < n langsung false! Jadi total eksekusi c++ adalah tepat n kali dan kompleksitasnya adalah Θ(n) (lihat [[#8.3 Jebakan Variabel Kontrol Bersama Tanpa Reset]]).",
        "ref": "[[#8.3 Jebakan Variabel Kontrol Bersama Tanpa Reset]]",
        "verified": True
    },
    {
        "id": "p04s08q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.7",
        "stem": "Variasi LKP P4: Tinjau kode campuran berikut:\nint total = 0;\n// Blok A\nfor (int i = 0; i < 3*n; i++) total++;\n// Blok B\nfor (int i = 0; i < n; i++) {\n    for (int j = 0; j < 2*n; j++) {\n        total++;\n    }\n}\nJika masukan yang diberikan adalah n = 10, berapakah nilai akhir dari variabel 'total'?",
        "answer": "230",
        "accepted": ["230", "dua ratus tiga puluh"],
        "explanation": "Blok A mengeksekusi 3*10 = 30 kali penambahan. Blok B mengeksekusi 10 * (2*10) = 10 * 20 = 200 kali penambahan. Total nilai akhir adalah 30 + 200 = 230.",
        "ref": "[[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]",
        "verified": True
    },
    {
        "id": "p04s08q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebuah program terdiri dari tiga fungsi berurutan (sekuensial): fungsi F₁ berwaktu Θ(n²), fungsi F₂ berwaktu Θ(n log n), dan fungsi F₃ berwaktu Θ(n³). Tentukan kelas kompleksitas Big-Theta total dari program tersebut!",
        "answer": "Θ(n^3)",
        "accepted": [
            "Θ(n^3)",
            "Θ(n³)",
            "O(n^3)",
            "O(n³)",
            "theta(n^3)",
            "theta(n³)",
            "n^3",
            "n³"
        ],
        "explanation": "Berdasarkan aturan penjumlahan (Rule of Sum), total waktu adalah T(n) = Θ(n²) + Θ(n log n) + Θ(n³). Suku dominan dengan derajat pertumbuhan tertinggi adalah n³, sehingga kompleksitas totalnya adalah Θ(n³) (lihat [[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]).",
        "ref": "[[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]",
        "verified": True
    }
]

p4_s8_verify = """# Verification for P04S08
# Q3: while loop unreset trap
n = 100
c = 0
sum_val = 0
c_inc = 0
for i in range(n):
    while c < n:
        sum_val += c
        c += 1
        c_inc += 1
assert c_inc == n, f"Q3 c_inc expected {n}, got {c_inc}"

# Q4: total for n = 10
n = 10
total = 0
for i in range(3*n):
    total += 1
for i in range(n):
    for j in range(2*n):
        total += 1
assert total == 230, f"Q4 total expected 230, got {total}"

print("P04S08 verification passed 100%!")
"""

save_quiz(4, 8, "Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)",
          "[[#8. Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)]]",
          p4_s8_questions, p4_s8_verify)

# ==============================================================================
# SUBBAB 9: Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas
# Key Plan: 4_9 -> [0, 3, 2]
# ==============================================================================
p4_s9_questions = [
    {
        "id": "p04s09q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P4 Bagian A no.7",
        "stem": "Variasi LKP P4: Tinjau gelung berikut:\nfor (int i = n/4; i <= n; i++) {\n    op(); // Operasi konstan O(1)\n}\nBerapakah jumlah iterasi eksak dan kelas kompleksitas Big-Theta dari gelung tersebut?",
        "options": [
            {
                "text": "Jumlah iterasi adalah (3/4)n + 1 kali eksekusi, dengan kelas kompleksitas waktu tetap linier Θ(n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Jumlah iterasi adalah (1/4)n kali eksekusi, dengan kelas kompleksitas waktu berkurang menjadi Θ(log n).",
                "correct": False,
                "misconception": "Mengira pembagian n/4 menghasilkan kompleksitas logaritmik dan salah menghitung rentang iterasi."
            },
            {
                "text": "Jumlah iterasi adalah 4n kali eksekusi, dengan kelas kompleksitas waktu kuadratik Θ(n²) akibat perkalian pembagi.",
                "correct": False,
                "misconception": "Mengalikan dengan 4 alih-alih mengurangkan batas atas dengan batas bawah."
            },
            {
                "text": "Jumlah iterasi adalah n/4 kali eksekusi, dengan kelas kompleksitas waktu konstan Θ(1) secara mutlak.",
                "correct": False,
                "misconception": "Menganggap fraksi linier sebagai kompleksitas konstan."
            }
        ],
        "explanation": "Batas bawah adalah n/4 dan batas atas adalah n. Rentang iterasi inklusif adalah n - n/4 + 1 = (3/4)n + 1 kali eksekusi. Karena koefisien 3/4 adalah pengali konstan, laju pertumbuhannya tetap linier Θ(n) (lihat [[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]).",
        "ref": "[[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]",
        "verified": True
    },
    {
        "id": "p04s09q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.9",
        "stem": "Variasi LKP P4: Algoritme Kadane menelusuri array berukuran M elemen untuk mencari contiguous subarray dengan jumlah maksimum menggunakan satu perulangan linier. Bagaimanakah kompleksitas waktu dan efisiensi ruang ekstra dari algoritme tersebut?",
        "options": [
            {
                "text": "Waktu eksekusinya adalah Θ(M²) dan membutuhkan alokasi ruang memori matriks berukuran Θ(M²).",
                "correct": False,
                "misconception": "Menyamakan Kadane dengan pendekatan brute force dua gelung bersarang."
            },
            {
                "text": "Waktu eksekusinya adalah Θ(M log M) dengan memanfaatkan struktur pohon segmen memori berukuran Θ(M).",
                "correct": False,
                "misconception": "Kadane adalah dynamic programming 1D linier, bukan divide and conquer logaritmik."
            },
            {
                "text": "Waktu eksekusinya adalah Θ(M³) karena harus memeriksa seluruh kombinasi pasangan indeks awal dan akhir.",
                "correct": False,
                "misconception": "Menyamakan dengan pendekatan naive tanpa akumulasi penjumlahan."
            },
            {
                "text": "Waktu eksekusinya adalah Θ(M) dan efisiensi ruang ekstranya adalah Θ(1) karena hanya menyimpan variabel penampung sementara.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Algoritme Kadane hanya melakukan satu kali penelusuran linier dari indeks 0 hingga M-1 (kompleksitas waktu Θ(M)) dan hanya memperbarui dua variabel skalar (current_sum dan max_sum) sehingga efisiensi ruang tambahannya adalah konstan Θ(1) (lihat [[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]).",
        "ref": "[[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]",
        "verified": True
    },
    {
        "id": "p04s09q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P4 Bagian B no.5",
        "stem": "Variasi LKP P4: Perhatikan potongan kode di mana batas akhir dimodifikasi di dalam perulangan:\nint i = 0;\nwhile (i < n) {\n    n = n / 2;\n    i++;\n}\nManakah kelas kompleksitas waktu asimtotik yang tepat untuk potongan kode tersebut?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(n) karena variabel i bertambah satu secara bertahap pada setiap iterasi.",
                "correct": False,
                "misconception": "Mengabaikan bahwa batas atas n mengecil secara eksponensial di setiap putaran."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(1) karena perulangan langsung berhenti pada saat n bernilai bilangan ganjil pertama.",
                "correct": False,
                "misconception": "Pembagian bulat n/2 tidak langsung membuat loop berhenti di angka ganjil."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log n) karena nilai n dipotong separuh pada setiap langkah sehingga i dan n bertemu dalam batas logaritmik.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(√n) karena pemotongan separuh batas setara dengan penarikan akar kuadrat pada model RAM.",
                "correct": False,
                "misconception": "Pembagian berulang menghasilkan logaritma, bukan akar kuadrat."
            }
        ],
        "explanation": "Di setiap langkah, n mengecil secara eksponensial menjadi n/2, n/4, ..., n/2^k, sementara i naik menjadi 0, 1, 2, ..., k. Mereka saling mendekat dan berpotongan saat k ≈ log₂ n. Dengan demikian jumlah iterasi berorde Θ(log n) (lihat [[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]).",
        "ref": "[[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]",
        "verified": True
    },
    {
        "id": "p04s09q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.1",
        "stem": "Variasi LKP P4: Tinjau algoritme Bubble Sort yang dioptimasi berikut:\nint perbandingan = 0;\nfor (int i = 0; i < n - 1; i++) {\n    for (int j = 0; j < n - 1 - i; j++) {\n        perbandingan++;\n    }\n}\nJika ukuran array masukan adalah n = 20, berapakah total nilai akhir dari variabel 'perbandingan'?",
        "answer": "190",
        "accepted": ["190", "seratus sembilan puluh"],
        "explanation": "Saat i=0, j berjalan 0..(19-1)=18 (19 kali). Saat i=1 berjalan 18 kali, ..., hingga i=18 berjalan 1 kali. Totalnya adalah deret 19 + 18 + ... + 1 = 19 * 20 / 2 = 190 kali perbandingan.",
        "ref": "[[#9.1 Latihan 1: Analisis Bubble Sort Sederhana]]",
        "verified": True
    },
    {
        "id": "p04s09q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P4 Bagian B no.8",
        "stem": "Variasi LKP P4: Tentukan kelas kompleksitas Big-Theta dari struktur perulangan bertingkat tiga berikut:\nfor (int i = 0; i < n; i++) {\n    for (int j = 1; j <= n; j *= 2) {\n        for (int k = 0; k < 5; k++) {\n            counter++;\n        }\n    }\n}",
        "answer": "Θ(n log n)",
        "accepted": [
            "Θ(n log n)",
            "O(n log n)",
            "theta(n log n)",
            "n log n",
            "Θ(nlogn)",
            "O(nlogn)",
            "theta(nlogn)",
            "nlogn"
        ],
        "explanation": "Gelung terluar berulang n kali. Gelung tengah berulang log₂ n kali. Gelung terdalam selalu berulang 5 kali konstan (Θ(1)). Berdasarkan aturan MULTIPLY, total kompleksitasnya adalah n * log₂ n * 5 = Θ(n log n) (lihat [[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]).",
        "ref": "[[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]",
        "verified": True
    }
]

p4_s9_verify = """# Verification for P04S09
# Q1: n/4 to n inclusive
n = 100
steps = len(range(n // 4, n + 1))
expected = (3 * n) // 4 + 1
assert steps == expected, f"Q1 mismatch: {steps} vs {expected}"

# Q3: while i < n with n = n // 2
import math
n = 1024
i = 0
steps_while = 0
while i < n:
    n = n // 2
    i += 1
    steps_while += 1
# 1024: (i=0, n->512), (i=1, n->256), (i=2, n->128), (i=3, n->64), (i=4, n->32), (i=5, n->16), (i=6, n->8), (i=7, n->4) -> stops at step 8
assert steps_while == 8, f"Q3 steps expected 8, got {steps_while}"

# Q4: bubble sort comparisons for n=20
n = 20
comps = 0
for i in range(n - 1):
    for j in range(n - 1 - i):
        comps += 1
assert comps == 190, f"Q4 comps expected 190, got {comps}"

print("P04S09 verification passed 100%!")
"""

save_quiz(4, 9, "Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas",
          "[[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]",
          p4_s9_questions, p4_s9_verify)

print("Pertemuan 4 Part 2 generated successfully! Pertemuan 4 Complete!")
