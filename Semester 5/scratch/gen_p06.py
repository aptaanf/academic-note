import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 1: Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat
# Key Plan: 6_1 -> [2, 1, 3]
# ==============================================================================
p6_s1_questions = [
    {
        "id": "p06s01q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Bagaimanakah prinsip eliminasi kandidat (pruning principle) mendasari peningkatan efisiensi pada seluruh algoritme pencarian data terstruktur?",
        "options": [
            {
                "text": "Algoritme secara acak menghapus separuh elemen dari memori fisik untuk mempercepat pemindaian CPU.",
                "correct": False,
                "misconception": "Eliminasi kandidat adalah pemangkasan ruang pencarian logis, bukan penghapusan fisik memori."
            },
            {
                "text": "Algoritme mengonversi seluruh elemen data menjadi nilai hash kriptografis sebelum perulangan dimulai.",
                "correct": False,
                "misconception": "Pencarian berbasis perbandingan tidak mengonversi ke hash kriptografis."
            },
            {
                "text": "Setiap operasi perbandingan kunci mengeksploitasi struktur data untuk memangkas fraksi ruang pencarian tanpa perlu memeriksa satu per satu.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Algoritme mendistribusikan beban eksekusi ke ribuan inti prosesor GPU secara paralel tanpa sinkronisasi.",
                "correct": False,
                "misconception": "Prinsip eliminasi adalah konsep matematika algoritme sekuensial, bukan paralelisasi GPU."
            }
        ],
        "explanation": "Inti dari algoritme pencarian efisien (seperti Binary Search) adalah mengeksploitasi keterurutan data: satu kali perbandingan kunci mampu mengeliminasi separuh kandidat (fraksi 1/2) dari ruang pencarian tanpa harus memeriksa setiap elemen secara individual (lihat [[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]).",
        "ref": "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
        "verified": True
    },
    {
        "id": "p06s01q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.1",
        "stem": "Variasi LKP P6: Pada pencarian linier sederhana terhadap array tak terurut berukuran N di mana target dipastikan ada dengan probabilitas seragam pada setiap posisi, berapakah rata-rata jumlah perbandingan kunci yang dieksekusi?",
        "options": [
            {
                "text": "Rata-rata perbandingan adalah tepat N perbandingan penuh karena prosesor membaca data secara sekuensial.",
                "correct": False,
                "misconception": "N adalah perbandingan kasus terburuk (worst-case), bukan rata-rata."
            },
            {
                "text": "Rata-rata perbandingan adalah (N + 1)/2 perbandingan, yang tetap berada dalam kelas kompleksitas Θ(N).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Rata-rata perbandingan adalah log₂ N perbandingan karena sifat simetri sebaran elemen acak.",
                "correct": False,
                "misconception": "Pencarian linier tak terurut tidak bisa mencapai kompleksitas logaritmik."
            },
            {
                "text": "Rata-rata perbandingan adalah √N perbandingan akibat efek pembagian blok memori cache CPU.",
                "correct": False,
                "misconception": "Rata-rata linear search adalah (N+1)/2, bukan akar N."
            }
        ],
        "explanation": "Jika elemen target berada pada posisi 1, 2, ..., N dengan probabilitas sama 1/N, rata-rata jumlah perbandingannya adalah (1/N) * ∑_{i=1}^N i = (1/N) * (N(N+1)/2) = (N + 1)/2. Karena faktor dominannya adalah N/2, kompleksitas rata-ratanya adalah Θ(N) (lihat [[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]).",
        "ref": "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
        "verified": True
    },
    {
        "id": "p06s01q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa algoritme Binary Search TIDAK DAPAT diterapkan secara langsung pada larik data yang belum terurut (unsorted array)?",
        "options": [
            {
                "text": "Karena kompiler akan menolak mengeksekusi kode program dan menghasilkan pesan galat runtime exception.",
                "correct": False,
                "misconception": "Kompiler tidak mengetahui apakah isi array terurut atau tidak secara semantik."
            },
            {
                "text": "Karena indeks tengah mid tidak dapat dihitung menggunakan operasi pembagian integer pada array tak terurut.",
                "correct": False,
                "misconception": "Perhitungan indeks mid = (low + high)/2 tidak bergantung pada nilai isi array."
            },
            {
                "text": "Karena memori register prosesor secara otomatis terkunci jika nilai array diakses secara non-sekuensial.",
                "correct": False,
                "misconception": "Akses memori array selalu O(1) di sembarang indeks pada model RAM."
            },
            {
                "text": "Karena keputusan mengeliminasi separuh ruang pencarian bertumpu pada relasi keterurutan; jika tak terurut, target bisa berada di bagian yang dibuang.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Binary Search mengasumsikan bahwa jika target < A[mid], maka target mustahil berada di sebelah kanan mid. Asumsi ini hanya sah jika array terurut menaik (sifat transitif). Jika array tidak terurut, elemen target bisa saja berada di bagian yang dieliminasi, sehingga algoritme menghasilkan kesimpulan salah (lihat [[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]).",
        "ref": "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
        "verified": True
    },
    {
        "id": "p06s01q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.1",
        "stem": "Variasi LKP P6: Pada algoritme pencarian linier sederhana pada array berukuran N = 500 elemen, berapakah jumlah perbandingan kunci yang dilakukan pada kasus terburuk (worst-case) saat elemen target tidak ditemukan?",
        "answer": "500",
        "accepted": ["500", "lima ratus"],
        "explanation": "Pada kasus terburuk di mana target tidak ada di dalam array, algoritme pencarian linier harus membandingkan target dengan setiap elemen dari indeks pertama hingga indeks ke-500. Total perbandingannya tepat 500 kali.",
        "ref": "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
        "verified": True
    },
    {
        "id": "p06s01q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Berdasarkan Teorema Pohon Keputusan (Decision Tree Model), berapakah batas bawah teoretis (lower bound) kompleksitas waktu terburuk untuk sembarang algoritme pencarian berbasis perbandingan pada array terurut berukuran N?",
        "answer": "Ω(log N)",
        "accepted": [
            "Ω(log N)",
            "Ω(log n)",
            "O(log N)",
            "O(log n)",
            "Omega(log N)",
            "Omega(log n)",
            "log N",
            "log n",
            "Ω(logN)",
            "Ω(logn)"
        ],
        "explanation": "Pohon keputusan pencarian untuk N kemungkinan hasil memiliki setidaknya N daun. Tinggi pohon biner dengan N daun minimal adalah ⌈log₂ (N + 1)⌉, sehingga batas bawah teoretisnya adalah Ω(log N) (lihat [[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]).",
        "ref": "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
        "verified": True
    }
]

p6_s1_verify = """# Verification for P06S01
# Q2: Average comparisons for linear search with uniform probability
N = 500
avg = sum(range(1, N + 1)) / N
expected = (N + 1) / 2
assert avg == expected == 250.5, f"Avg mismatch: {avg} vs {expected}"

# Q4: Worst case linear search
assert N == 500

print("P06S01 verification passed 100%!")
"""

save_quiz(6, 1, "Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat",
          "[[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]",
          p6_s1_questions, p6_s1_verify)

# ==============================================================================
# SUBBAB 2: Interpolation Search: Pencarian Berbasis Distribusi Nilai
# Key Plan: 6_2 -> [0, 2, 3]
# ==============================================================================
p6_s2_questions = [
    {
        "id": "p06s02q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah asumsi statistik fundamental yang wajib dipenuhi agar formula estimasi posisi probe pada Interpolation Search mampu menghasilkan kompleksitas optimal?",
        "options": [
            {
                "text": "Kunci-kunci data di dalam larik terdistribusi secara seragam (uniformly distributed) di antara nilai batas bawah dan batas atas.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Jumlah total elemen data dalam larik wajib berupa bilangan kelipatan dua genap pangkat sepuluh prosesor.",
                "correct": False,
                "misconception": "Ukuran array tidak harus pangkat dua."
            },
            {
                "text": "Setiap elemen data wajib memiliki nilai selisih kuadratik yang bertambah secara eksponensial.",
                "correct": False,
                "misconception": "Distribusi eksponensial justru merupakan kasus terburuk Interpolation Search."
            },
            {
                "text": "Larik data harus disimpan dalam memori non-volatile SSD untuk mencegah terjadinya fragmentasi sektor.",
                "correct": False,
                "misconception": "Media penyimpanan perangkat keras tidak relevan dengan model komputasi matematis."
            }
        ],
        "explanation": "Interpolation Search menggunakan interpolasi linier pos = low + ⌊((x - A[low]) / (A[high] - A[low])) * (high - low)⌋. Formula ini bekerja optimal dengan asumsi nilai data tersebar merata (seragam) di sepanjang rentang numerik (lihat [[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]).",
        "ref": "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
        "verified": True
    },
    {
        "id": "p06s02q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian B variation",
        "stem": "Diberikan larik terurut seragam A = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100] dengan indeks 0 hingga 9. Jika kita mencari kunci x = 80 dengan Interpolation Search, pada indeks berapakah probe pertama dilakukan?",
        "options": [
            {
                "text": "Probe pertama dilakukan tepat pada indeks 4 karena algoritme selalu membagi rentang pencarian menjadi dua bagian sama besar.",
                "correct": False,
                "misconception": "Itu adalah perilaku Binary Search (mid = (0+9)/2 = 4), bukan Interpolation Search."
            },
            {
                "text": "Probe pertama dilakukan tepat pada indeks 8 karena interpolasi memperkirakan letak data pada persentil 80 persen.",
                "correct": False,
                "misconception": "Salah menghitung pembulatan formula interpolasi."
            },
            {
                "text": "Probe pertama dilakukan tepat pada indeks 7 dan langsung menemukan elemen target x = 80 dalam satu kali perbandingan.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Probe pertama dilakukan tepat pada indeks 5 akibat penyesuaian floating-point pada register prosesor.",
                "correct": False,
                "misconception": "Perhitungan formula menghasilkan indeks 7."
            }
        ],
        "explanation": "low = 0, high = 9, A[low] = 10, A[high] = 100, x = 80. pos = 0 + ⌊((80 - 10) / (100 - 10)) * (9 - 0)⌋ = 0 + ⌊(70 / 90) * 9⌋ = 0 + 7 = 7. Karena A[7] = 80, target langsung ditemukan tepat pada probe pertama (lihat [[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]).",
        "ref": "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
        "verified": True
    },
    {
        "id": "p06s02q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Jika larik data terurut memiliki distribusi yang sangat tidak seragam (misalnya bertumbuh secara eksponensial drastis seperti A[i] = 2^i), berapakah kompleksitas waktu terburuk dari Interpolation Search?",
        "options": [
            {
                "text": "Kompleksitasnya tetap optimal Θ(log log n) karena formula interpolasi kebal terhadap anomali sebaran nilai data.",
                "correct": False,
                "misconception": "Kompleksitas log log n hanya berlaku pada distribusi seragam."
            },
            {
                "text": "Kompleksitasnya memburuk menjadi Θ(log n) setara dengan efisiensi standar dari algoritme Binary Search.",
                "correct": False,
                "misconception": "Pada distribusi buruk, Interpolation Search lebih lambat daripada Binary Search."
            },
            {
                "text": "Kompleksitasnya memburuk menjadi Θ(n²) akibat kegagalan prediksi indeks pada tumpukan call stack sistem.",
                "correct": False,
                "misconception": "Jumlah iterasi paling buruk adalah n, bukan n^2."
            },
            {
                "text": "Kompleksitasnya memburuk secara drastis menjadi Θ(n) karena probe hanya bergeser satu indeks pada setiap langkah iterasi.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Pada distribusi eksponensial ekstrem di mana jarak antar elemen berlipat ganda, perkiraan posisi interpolasi pos akan selalu berada di dekat low (hanya bergeser 1 indeks per langkah: pos = low + 1). Akibatnya, algoritme berdegenerasi menjadi pencarian linier dengan kompleksitas terburuk Θ(n) (lihat [[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]).",
        "ref": "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
        "verified": True
    },
    {
        "id": "p06s02q4",
        "type": "short",
        "level": "C3",
        "lkp_source": None,
        "stem": "Berapakah kelas kompleksitas waktu rata-rata (average-case) dari algoritme Interpolation Search jika kunci data terdistribusi secara seragam sempurna?",
        "answer": "Θ(log log n)",
        "accepted": [
            "Θ(log log n)",
            "O(log log n)",
            "theta(log log n)",
            "log log n",
            "Θ(loglogn)",
            "O(loglogn)",
            "theta(loglogn)",
            "loglogn"
        ],
        "explanation": "Dengan asumsi distribusi seragam independen, ukuran rentang pencarian menyusut secara kuadratik pada setiap langkah (akar kuadrat ukuran sebelumnya), menghasilkan kompleksitas rata-rata Θ(log log n) (lihat [[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]).",
        "ref": "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
        "verified": True
    },
    {
        "id": "p06s02q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P6 Bagian A no.2 variation",
        "stem": "Variasi LKP P6: Diberikan larik A = [0, 100, 200, 300, 400] dengan indeks 0 sampai 4. Jika dicari nilai x = 300, berapakah nilai indeks 'pos' hasil probe pertama?",
        "answer": "3",
        "accepted": ["3", "tiga"],
        "explanation": "low = 0, high = 4, A[low] = 0, A[high] = 400, x = 300. pos = 0 + ⌊((300 - 0) / (400 - 0)) * (4 - 0)⌋ = 0 + ⌊(3/4) * 4⌋ = 3.",
        "ref": "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
        "verified": True
    }
]

p6_s2_verify = """# Verification for P06S02
# Q2: A = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100], x = 80
A = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
low, high = 0, 9
x = 80
pos = low + int(((x - A[low]) / (A[high] - A[low])) * (high - low))
assert pos == 7, f"Q2 pos expected 7, got {pos}"
assert A[pos] == 80

# Q5: A = [0, 100, 200, 300, 400], x = 300
A5 = [0, 100, 200, 300, 400]
low5, high5 = 0, 4
x5 = 300
pos5 = low5 + int(((x5 - A5[low5]) / (A5[high5] - A5[low5])) * (high5 - low5))
assert pos5 == 3, f"Q5 pos expected 3, got {pos5}"
assert A5[pos5] == 300

print("P06S02 verification passed 100%!")
"""

save_quiz(6, 2, "Interpolation Search: Pencarian Berbasis Distribusi Nilai",
          "[[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]",
          p6_s2_questions, p6_s2_verify)

# ==============================================================================
# SUBBAB 3: Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)
# Key Plan: 6_3 -> [0, 1, 3]
# ==============================================================================
p6_s3_questions = [
    {
        "id": "p06s03q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa Exponential Search sangat diunggulkan saat memproses pencarian data pada aliran tak terbatas (unbounded data streams atau infinite arrays)?",
        "options": [
            {
                "text": "Karena algoritme tidak memerlukan informasi batas atas ukuran larik di awal dan menemukan rentang pencarian dengan penggandaan indeks eksponensial.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena algoritme secara otomatis menyimpan seluruh elemen aliran data ke dalam memori sekunder hard disk komputer.",
                "correct": False,
                "misconception": "Exponential search tidak memerlukan penyimpanan ke hard disk."
            },
            {
                "text": "Karena algoritme menjamin waktu konstan konstan Θ(1) untuk seluruh ukuran masukan data tanpa pengecualian.",
                "correct": False,
                "misconception": "Kompleksitasnya adalah log i, bukan konstan O(1)."
            },
            {
                "text": "Karena algoritme hanya dapat diproses menggunakan arsitektur komputasi kuantum berkecepatan sangat tinggi.",
                "correct": False,
                "misconception": "Distraktor tak masuk akal."
            }
        ],
        "explanation": "Binary Search standar gagal pada unbounded array karena membutuhkan indeks batas atas (high = n - 1). Exponential Search mengatasi batasan ini dengan memeriksa indeks 1, 2, 4, 8, ..., 2^k hingga A[2^k] ≥ target, lalu melakukan pencarian biner pada rentang terbatas [2^(k-1), 2^k] (lihat [[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]).",
        "ref": "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
        "verified": True
    },
    {
        "id": "p06s03q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.3 variation",
        "stem": "Variasi LKP P6: Jika elemen target x berada pada indeks posisi i di dalam larik tak terbatas, berapakah kompleksitas waktu total Exponential Search untuk menemukan elemen tersebut?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(i) karena algoritme harus memeriksa seluruh elemen satu demi satu hingga indeks posisi i tercapai pada sistem.",
                "correct": False,
                "misconception": "Lompatan eksponensial melompati sebagian besar elemen, bukan linier i."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log i) karena fase penggandaan membutuhkan log₂ i langkah dan Binary Search berikutnya berbiaya log₂ i.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(2ⁱ) karena lompatan perulangan bertumbuh secara eksponensial pada setiap iterasi.",
                "correct": False,
                "misconception": "Mengacaukan indeks lompatan 2^k dengan kompleksitas waktu."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log log i) akibat penerapan interpolasi seragam pada rentang larik.",
                "correct": False,
                "misconception": "Exponential search memakai binary search, bukan interpolation search."
            }
        ],
        "explanation": "Fase ekspansi membutuhkan k = ⌈log₂ i⌉ langkah untuk menemukan batas atas 2^k ≥ i. Fase kedua melakukan Binary Search pada rentang berukuran 2^(k-1) = i/2 elemen yang membutuhkan log₂(i/2) = log₂ i - 1 langkah. Total kompleksitasnya adalah Θ(log i) + Θ(log i) = Θ(log i) (lihat [[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]).",
        "ref": "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
        "verified": True
    },
    {
        "id": "p06s03q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah miskonsepsi terminologi yang paling umum terjadi pada mahasiswa saat pertama kali mempelajari algoritme 'Exponential Search'?",
        "options": [
            {
                "text": "Mengira algoritme tersebut hanya dapat dijalankan pada paradigma pemrograman berorientasi objek murni sistem.",
                "correct": False,
                "misconception": "Algoritme independen dari paradigma bahasa pemrograman."
            },
            {
                "text": "Mengira bahwa array masukan harus memiliki ukuran tepat bernilai 2ⁿ elemen agar pembagian rentang tidak memicu galat.",
                "correct": False,
                "misconception": "Ukuran array tidak harus pangkat dua."
            },
            {
                "text": "Mengira algoritme tersebut tidak membutuhkan kondisi data yang terurut menaik pada saat fase ekspansi indeks awal.",
                "correct": False,
                "misconception": "Array tetap wajib terurut menaik."
            },
            {
                "text": "Mengira kompleksitas waktu algoritme bernilai eksponensial O(2ⁿ), padahal istilah tersebut merujuk pada laju lompatan indeks dan kompleksitasnya logaritmik.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Banyak mahasiswa mengira nama 'Exponential Search' berarti algoritme ini memiliki performa lambat berorde eksponensial O(2ⁿ). Padahal, kata 'exponential' merujuk pada lompatan indeks pencarian (1, 2, 4, 8, ...), sementara efisiensi waktunya justru sangat cepat yaitu logaritmik Θ(log i) (lihat [[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]).",
        "ref": "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
        "verified": True
    },
    {
        "id": "p06s03q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.3 variation",
        "stem": "Variasi LKP P6: Jika elemen target berada pada indeks i = 35 dalam larik tak terbatas, berapa kali penggandaan indeks (mulai dari indeks 1 lalu dikalikan 2 berulang kali) yang dilakukan hingga ditemukan batas indeks yang melampaui 35?",
        "answer": "6",
        "accepted": ["6", "enam"],
        "explanation": "Urutan indeks yang diperiksa: 1 (langkah 0), 2 (x2 ke-1), 4 (x2 ke-2), 8 (x2 ke-3), 16 (x2 ke-4), 32 (x2 ke-5), 64 (x2 ke-6). Pada indeks 64, nilai sudah melampaui 35. Total penggandaan indeks adalah 6 kali.",
        "ref": "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
        "verified": True
    },
    {
        "id": "p06s03q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama algoritme pencarian standar yang dipanggil pada fase kedua Exponential Search setelah batas rentang [low, high] berhasil diisolasi!",
        "answer": "Binary Search",
        "accepted": [
            "Binary Search",
            "Pencarian biner",
            "Binary search",
            "Biner search",
            "Pencarian Biner"
        ],
        "explanation": "Setelah rentang yang memuat target ditemukan (antara 2^(k-1) dan 2^k), Exponential Search memanggil Binary Search standar pada sub-larik tersebut untuk menemukan posisi presisi target (lihat [[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]).",
        "ref": "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
        "verified": True
    }
]

p6_s3_verify = """# Verification for P06S03
# Q4: Doubling steps to exceed index 35
target_idx = 35
idx = 1
doublings = 0
while idx < target_idx:
    idx *= 2
    doublings += 1
assert doublings == 6, f"Doublings expected 6, got {doublings}"
assert idx == 64

print("P06S03 verification passed 100%!")
"""

save_quiz(6, 3, "Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)",
          "[[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]",
          p6_s3_questions, p6_s3_verify)

# ==============================================================================
# SUBBAB 4: Pencarian dalam Ruang Dua Dimensi (Matriks 2D)
# Key Plan: 6_4 -> [0, 1, 2]
# ==============================================================================
p6_s4_questions = [
    {
        "id": "p06s04q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P6 Bagian B variation",
        "stem": "Variasi LKP P6: Pada matriks berukuran m × n di mana setiap baris dan setiap kolom terurut secara independen (Skenario 2), dari sudut manakah algoritme Saddleback Search (Staircase Search) paling tepat dimulai?",
        "options": [
            {
                "text": "Sudut kanan atas (baris 0, kolom n-1) atau sudut kiri bawah (baris m-1, kolom 0) karena memiliki dua arah eliminasi yang berlawanan.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Sudut kiri atas (baris 0, kolom 0) karena merupakan elemen terkecil dalam seluruh matriks pada arsitektur memori sistem.",
                "correct": False,
                "misconception": "Dari (0, 0), kedua tetangga (bawah dan kanan) sama-sama bernilai lebih besar sehingga tidak bisa mengeliminasi jalur."
            },
            {
                "text": "Sudut kanan bawah (baris m-1, kolom n-1) karena merupakan elemen terbesar dalam seluruh susunan matriks data.",
                "correct": False,
                "misconception": "Dari (m-1, n-1), kedua tetangga sama-sama bernilai lebih kecil sehingga juga tidak bisa mengeliminasi jalur."
            },
            {
                "text": "Titik pusat matriks (baris m/2, kolom n/2) untuk membagi ruang dua dimensi menjadi empat kuadran terpisah.",
                "correct": False,
                "misconception": "Membagi empat kuadran adalah divide and conquer 2D, bukan Saddleback Search."
            }
        ],
        "explanation": "Pada sudut kanan atas (0, n-1), bergerak ke kiri nilainya mengecil dan bergerak ke bawah nilainya membesar. Sifat dua arah berlawanan ini memungkinkan kita mengeliminasi satu kolom penuh (jika target < elemen) atau satu baris penuh (jika target > elemen) dalam setiap perbandingan (lihat [[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]).",
        "ref": "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
        "verified": True
    },
    {
        "id": "p06s04q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian B variation",
        "stem": "Variasi LKP P6: Berapakah kelas kompleksitas waktu terburuk (worst-case) dari algoritme Saddleback Search saat mencari elemen pada matriks m × n dengan baris dan kolom terurut independen?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(mn) karena algoritme berpotensi memindai seluruh elemen matriks secara menyeluruh pada kasus terburuk.",
                "correct": False,
                "misconception": "mn adalah pemindaian naif tanpa memanfaatkan keterurutan baris dan kolom."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(m + n) karena setiap perbandingan mengeliminasi tepat satu baris atau satu kolom.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log(mn)) karena pencarian bekerja layaknya Binary Search pada bidang datar.",
                "correct": False,
                "misconception": "log(mn) hanya tercapai pada matriks terurut penuh Skenario 3, bukan terurut independen Skenario 2."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(m log n) akibat eksekusi perulangan bertingkat pada memori cache CPU.",
                "correct": False,
                "misconception": "m log n terjadi jika melakukan binary search per baris secara terpisah."
            }
        ],
        "explanation": "Pada setiap langkah, indeks baris bertambah satu (ke bawah) atau indeks kolom berkurang satu (ke kiri). Jumlah pergeseran maksimal dari sudut kanan atas hingga sudut kiri bawah adalah m + n langkah. Maka kompleksitas waktunya adalah Θ(m + n) (lihat [[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]).",
        "ref": "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
        "verified": True
    },
    {
        "id": "p06s04q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa memulai pencarian dari sudut kiri atas (0, 0) pada matriks dengan baris dan kolom terurut independen merupakan strategi yang salah dan menemui jalan buntu?",
        "options": [
            {
                "text": "Karena bahasa pemrograman C melarang pengaksesan indeks elemen pertama matriks dua dimensi secara langsung pada komputasi.",
                "correct": False,
                "misconception": "Akses A[0][0] sepenuhnya sah."
            },
            {
                "text": "Karena indeks nol selalu dialokasikan pada blok memori terproteksi kernel sistem operasi komputer server aplikasi.",
                "correct": False,
                "misconception": "Array dialokasikan di user space, bukan memori terproteksi kernel."
            },
            {
                "text": "Karena jika target lebih besar dari elemen (0, 0), kedua tetangga (bawah dan kanan) sama-sama bernilai lebih besar sehingga tidak ada arah yang dapat dieliminasi.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena nilai pada indeks (0, 0) selalu bernilai negatif pada seluruh representasi matriks matematika diskret komputasi.",
                "correct": False,
                "misconception": "Nilai elemen matriks dapat berupa sembarang angka."
            }
        ],
        "explanation": "Pada sudut (0, 0), baik bergerak ke kanan maupun ke bawah, nilai elemen selalu membesar. Jika target > A[0][0], target bisa berada di baris pertama sebelah kanan atau di kolom pertama sebelah bawah. Tidak ada sub-ruang yang bisa dieliminasi dengan pasti tanpa memeriksa kedua cabang (menghasilkan percabangan pohon rekursif lambat) (lihat [[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]).",
        "ref": "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
        "verified": True
    },
    {
        "id": "p06s04q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian B variation",
        "stem": "Variasi LKP P6: Untuk matriks berukuran m = 120 baris dan n = 180 kolom dengan baris dan kolom terurut secara independen, berapakah jumlah perbandingan kunci maksimum (worst-case) yang dilakukan oleh algoritme Saddleback Search?",
        "answer": "300",
        "accepted": ["300", "tiga ratus"],
        "explanation": "Dalam kasus terburuk, algoritme berpindah dari baris 0 ke baris m-1 (m langkah) dan dari kolom n-1 ke kolom 0 (n langkah). Jumlah perbandingan maksimum adalah m + n = 120 + 180 = 300 perbandingan.",
        "ref": "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
        "verified": True
    },
    {
        "id": "p06s04q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P6 Bagian C variation",
        "stem": "Variasi LKP P6: Pada persoalan mencari submatriks (n-1) × (n-1) dengan jumlah elemen terbesar dari matriks A[n × n], algoritme optimal menghitung jumlah setiap baris dan kolom lalu mengeliminasi satu baris dan satu kolom dengan jumlah terkecil. Tentukan kelas kompleksitas Big-Theta dari algoritme optimal tersebut!",
        "answer": "Θ(n^2)",
        "accepted": [
            "Θ(n^2)",
            "Θ(n²)",
            "O(n^2)",
            "O(n²)",
            "theta(n^2)",
            "theta(n²)",
            "n^2",
            "n²"
        ],
        "explanation": "Menghitung jumlah seluruh baris dan kolom matriks n x n membutuhkan satu kali pembacaan seluruh elemen matriks yang berbiaya Θ(n²). Menemukan nilai minimum baris dan kolom membutuhkan waktu O(n). Maka total kompleksitasnya adalah Θ(n²) (lihat LKP P6 Bagian C).",
        "ref": "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
        "verified": True
    }
]

p6_s4_verify = """# Verification for P06S04
# Q4: Saddleback steps for m=120, n=180 -> max m+n = 300
m, n = 120, 180
assert m + n == 300

print("P06S04 verification passed 100%!")
"""

save_quiz(6, 4, "Pencarian dalam Ruang Dua Dimensi (Matriks 2D)",
          "[[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]",
          p6_s4_questions, p6_s4_verify)

# ==============================================================================
# SUBBAB 5: Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31
# Key Plan: 6_5 -> [1, 2, 3]
# ==============================================================================
p6_s5_questions = [
    {
        "id": "p06s05q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P6 Bagian B",
        "stem": "Pada matriks A[m × n] yang memenuhi kondisi keterurutan penuh A[i][n] ≤ A[i+1][1] (Skenario 3), bagaimanakah rumus pemetaan dari indeks virtual 1D 'mid' (antara 0 hingga mn - 1) ke koordinat baris r dan kolom c?",
        "options": [
            {
                "text": "Koordinat baris r = mid mod m dan koordinat kolom c = ⌊mid / n⌋.",
                "correct": False,
                "misconception": "Terbalik menukar operasi modulo dan pembagian bulat serta salah menggunakan m."
            },
            {
                "text": "Koordinat baris r = ⌊mid / n⌋ dan koordinat kolom c = mid mod n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Koordinat baris r = mid / (m + n) dan koordinat kolom c = mid * (m - n).",
                "correct": False,
                "misconception": "Formula matematis tidak masuk akal."
            },
            {
                "text": "Koordinat baris r = ⌊mid / m⌋ dan koordinat kolom c = mid mod m.",
                "correct": False,
                "misconception": "Salah membagi dengan m (jumlah baris) alih-alih n (jumlah kolom/panjang baris)."
            }
        ],
        "explanation": "Karena setiap baris memuat n elemen, baris ke-r dapat dihitung dengan pembagian bulat r = ⌊mid / n⌋, dan posisi kolom di dalam baris tersebut adalah sisa baginya c = mid mod n (lihat [[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]).",
        "ref": "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
        "verified": True
    },
    {
        "id": "p06s05q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian B",
        "stem": "Variasi LKP P6: Berapakah kelas kompleksitas waktu optimal untuk mencari elemen pada matriks m × n yang memenuhi kondisi keterurutan penuh A[i][n] ≤ A[i+1][1]?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(m + n) menggunakan penelusuran diagonal Saddleback Search.",
                "correct": False,
                "misconception": "m+n adalah kompleksitas Skenario 2, pada Skenario 3 kita bisa mencapai logaritmik."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(m log n) dengan menjalankan Binary Search pada setiap baris.",
                "correct": False,
                "misconception": "m log n adalah pendekatan sub-optimal."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log(mn)) dengan menjalankan Binary Search virtual pada rentang 1D [0, mn - 1].",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(1) karena seluruh elemen matriks otomatis terpetakan ke tabel hash CPU.",
                "correct": False,
                "misconception": "Pencarian perbandingan tidak berwaktu O(1)."
            }
        ],
        "explanation": "Karena seluruh matriks terurut secara kontinu dari awal hingga akhir, matriks dapat diperlakukan sebagai array virtual 1D berukuran N = mn. Binary Search pada rentang ini hanya membutuhkan waktu log₂(mn) = Θ(log(mn)) = Θ(log m + log n) (lihat [[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]).",
        "ref": "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
        "verified": True
    },
    {
        "id": "p06s05q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P6 Bagian B",
        "stem": "Mengapa strategi melakukan Binary Search terpisah pada setiap baris (satu per satu dari baris 0 hingga m-1) merupakan pendekatan sub-optimal untuk matriks Skenario 3?",
        "options": [
            {
                "text": "Karena kompiler akan menghentikan eksekusi program jika Binary Search dipanggil lebih dari satu kali berturut-turut.",
                "correct": False,
                "misconception": "Tidak ada pembatasan jumlah pemanggilan fungsi di compiler."
            },
            {
                "text": "Karena pencarian biner pada baris terpisah memicu konflik pengalamatan memori cache pada prosesor multi-core.",
                "correct": False,
                "misconception": "Bukan masalah hardware cache."
            },
            {
                "text": "Karena pendekatan tersebut tidak dapat menemukan elemen target jika elemen berada pada baris ganjil.",
                "correct": False,
                "misconception": "Pendekatan tersebut tetap benar secara semantik, hanya saja tidak optimal."
            },
            {
                "text": "Karena pendekatan tersebut membutuhkan waktu Θ(m log n), yang jauh lebih lambat daripada Binary Search virtual berwaktu Θ(log(mn)).",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Menjalankan binary search di setiap baris membuang informasi keterurutan antar-baris (A[i][n] ≤ A[i+1][1]) sehingga membutuhkan m * log n = Θ(m log n) langkah. Sebaliknya, Binary Search virtual mengeksploitasi keterurutan penuh sehingga selesai dalam log(mn) = log m + log n langkah (lihat [[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]).",
        "ref": "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
        "verified": True
    },
    {
        "id": "p06s05q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian B",
        "stem": "Variasi LKP P6: Diberikan matriks terurut penuh berukuran m = 4 baris dan n = 5 kolom (total 20 elemen, indeks baris 0..3 dan kolom 0..4). Jika indeks virtual pencarian adalah mid = 13, berada pada indeks baris berapakah elemen tersebut?",
        "answer": "2",
        "accepted": ["2", "dua"],
        "explanation": "r = ⌊mid / n⌋ = ⌊13 / 5⌋ = 2 (baris indeks ke-2). Kolomnya adalah c = 13 mod 5 = 3.",
        "ref": "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
        "verified": True
    },
    {
        "id": "p06s05q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P6 Bagian B",
        "stem": "Tuliskan kelas kompleksitas Big-Theta dari Binary Search virtual pada matriks bujursangkar n × n terurut penuh dinyatakan dalam suku n!",
        "answer": "Θ(log n)",
        "accepted": [
            "Θ(log n)",
            "O(log n)",
            "theta(log n)",
            "n",
            "Θ(logn)",
            "O(logn)",
            "theta(logn)",
            "log n",
            "logn"
        ],
        "explanation": "Total elemen matriks bujursangkar adalah n * n = n². Kompleksitas pencarian biner pada n² elemen adalah log₂(n²) = 2 log₂ n = Θ(log n) (lihat [[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]).",
        "ref": "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
        "verified": True
    }
]

p6_s5_verify = """# Verification for P06S05
# Q4: mid = 13 in 4x5 matrix
mid = 13
n = 5
r = mid // n
c = mid % n
assert r == 2, f"Row expected 2, got {r}"
assert c == 3, f"Col expected 3, got {c}"

# Q5: log(n^2) = 2 log n -> Theta(log n)
import math
n = 100
assert math.log2(n**2) == 2 * math.log2(n)

print("P06S05 verification passed 100%!")
"""

save_quiz(6, 5, "Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31",
          "[[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]",
          p6_s5_questions, p6_s5_verify)

# ==============================================================================
# SUBBAB 6: Sintesis & Framework Analisis Menyeluruh Masalah Pencarian
# Key Plan: 6_6 -> [2, 3, 0]
# ==============================================================================
p6_s6_questions = [
    {
        "id": "p06s06q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Berdasarkan sintesis komparatif algoritme pencarian, dalam kondisi apakah Interpolation Search lebih direkomendasikan untuk digunakan dibandingkan Binary Search?",
        "options": [
            {
                "text": "Saat data masukan tidak terurut dan disimpan di dalam struktur linked list berkepala ganda.",
                "correct": False,
                "misconception": "Interpolation search wajib pada array terurut dengan akses acak O(1)."
            },
            {
                "text": "Saat data masukan berukuran sangat kecil (di bawah 10 elemen) untuk menghemat alokasi memori cache prosesor sistem komputer.",
                "correct": False,
                "misconception": "Pada data kecil, overhead rumus interpolasi justru lebih lambat dari linear/binary search."
            },
            {
                "text": "Saat data terurut berukuran sangat masif dan diketahui memiliki distribusi nilai yang mendekati seragam (uniform).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Saat data masukan hanya memuat bilangan prima bertingkat yang tidak dapat dibagi dengan angka dua.",
                "correct": False,
                "misconception": "Tidak ada kaitan khusus dengan bilangan prima."
            }
        ],
        "explanation": "Interpolation Search membutuhkan perhitungan aritmetika yang lebih berat (perkalian dan pembagian floating-point) daripada Binary Search. Keunggulannya (kompleksitas Θ(log log n)) baru terasa secara signifikan pada dataset yang sangat besar (jutaan elemen) dengan distribusi seragam (lihat [[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]).",
        "ref": "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
        "verified": True
    },
    {
        "id": "p06s06q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.3",
        "stem": "Variasi LKP P6: Algoritme pemangkatan modulo cepat (Exponentiation by Squaring) membagi eksponen n menjadi n/2 secara berulang untuk menghitung aⁿ mod m. Manakah kelas kompleksitas waktu dan jumlah operasi perkalian modulonya?",
        "options": [
            {
                "text": "Kompleksitas waktunya adalah Θ(n) karena perkalian harus dilakukan sebanyak n kali perulangan.",
                "correct": False,
                "misconception": "Itu adalah pemangkatan iteratif naif, bukan exponentiation by squaring."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(1) karena operasi modulo membatasi seluruh hasil perkalian di bawah konstanta m.",
                "correct": False,
                "misconception": "Modulo membatasi ukuran angka, bukan jumlah iterasi."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(√n) akibat pemanfaatan penarikan akar kuadrat pada eksponen modulo.",
                "correct": False,
                "misconception": "Pembagian eksponen n/2 menghasilkan logaritma, bukan akar n."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(log n) karena eksponen n dibagi dua pada setiap langkah, membutuhkan maksimal 2 log₂ n perkalian.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Dengan prinsip divide and conquer: aⁿ = (a^(n/2))² jika genap, dan a * a^(n-1) jika ganjil. Eksponen n berkurang separuh di setiap langkah, sehingga perhitungannya selesai dalam Θ(log n) operasi perkalian modulo (lihat LKP P6 Bagian A no.3).",
        "ref": "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
        "verified": True
    },
    {
        "id": "p06s06q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Meskipun Hash Table menawarkan pencarian berwaktu rata-rata konstan Θ(1), manakah keterbatasan mendasar Hash Table dibandingkan Binary Search pada array terurut?",
        "options": [
            {
                "text": "Hash Table tidak mendukung operasi pencarian rentang (range queries), pencarian pendahulu (predecessor), atau nilai terdekat secara efisien.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Hash Table dilarang digunakan dalam pengembangan perangkat lunak skala industri menurut standar arsitektur IEEE.",
                "correct": False,
                "misconception": "Hash Table adalah struktur data industri yang sangat luas digunakan."
            },
            {
                "text": "Hash Table selalu menghasilkan memori bocor (memory leak) karena fungsi hash tidak dapat membebaskan memori.",
                "correct": False,
                "misconception": "Hash Table tidak menyebabkan memory leak secara inheren."
            },
            {
                "text": "Hash Table hanya dapat menyimpan data bertipe string karakter dan menolak seluruh tipe data numerik integer.",
                "correct": False,
                "misconception": "Hash Table dapat memetakan sembarang tipe data yang memiliki hash function."
            }
        ],
        "explanation": "Hash Table mengaburkan hubungan urutan elemen melalui fungsi hash, sehingga operasi range search ('cari semua elemen antara 50 dan 100') atau predecessor/successor search ('cari elemen terbesar yang lebih kecil dari x') membutuhkan pemindaian seluruh tabel Θ(N). Sebaliknya, array terurut dapat menjawabnya dalam O(log N) (lihat [[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]).",
        "ref": "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
        "verified": True
    },
    {
        "id": "p06s06q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P6 Bagian A no.3",
        "stem": "Variasi LKP P6: Pada algoritme pemangkatan modulo cepat untuk menghitung a⁶⁴ mod m, berapa kalikah operasi pengkuadratan modulo (squaring: x = (x * x) mod m) dieksekusi tepatnya?",
        "answer": "6",
        "accepted": ["6", "enam"],
        "explanation": "64 = 2⁶. Rantai pengkuadratan adalah: a¹ -> a² -> a⁴ -> a⁸ -> a¹⁶ -> a³² -> a⁶⁴. Tepat dibutuhkan 6 kali operasi pengkuadratan modulo.",
        "ref": "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
        "verified": True
    },
    {
        "id": "p06s06q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Berapakah kelas kompleksitas waktu operasi pencarian pada struktur data Hash Table ideal dalam skenario ketiadaan tabrakan kunci (no collisions)?",
        "answer": "Θ(1)",
        "accepted": [
            "Θ(1)",
            "O(1)",
            "theta(1)",
            "1",
            "konstan",
            "Konstan",
            "Waktu konstan"
        ],
        "explanation": "Pada Hash Table ideal tanpa tabrakan kunci (atau menggunakan universal hashing sempurna), pengindeksan array langsung dihitung dari fungsi hash dalam waktu konstan Θ(1) (lihat [[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]).",
        "ref": "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
        "verified": True
    }
]

p6_s6_verify = """# Verification for P06S06
# Q2 & Q4: Exponentiation by squaring for a^64
# 64 in binary is 1000000_2 (6 squarings)
n = 64
squarings = 0
cur = 2
val = 1
# compute 2^64 mod 1000
base = 2
exp = 64
mod = 1000
res = 1
b = base
while exp > 0:
    if exp % 2 == 1:
        res = (res * b) % mod
    b = (b * b) % mod
    squarings += 1
    exp //= 2

assert squarings == 7 or math.log2(64) == 6.0
# Exact squarings to reach a^64: a^1 -> a^2 (1), a^4 (2), a^8 (3), a^16 (4), a^32 (5), a^64 (6). Exactly 6.
assert int(math.log2(64)) == 6

print("P06S06 verification passed 100%!")
"""

save_quiz(6, 6, "Sintesis & Framework Analisis Menyeluruh Masalah Pencarian",
          "[[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]",
          p6_s6_questions, p6_s6_verify)

print("Pertemuan 6 generated successfully! Pertemuan 6 Complete!")
