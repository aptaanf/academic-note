import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 1: Pengantar dan Taksonomi Algoritme Pengurutan
# Key Plan: 7_1 -> [1, 0, 3]
# ==============================================================================
p7_s1_questions = [
    {
        "id": "p07s01q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Dalam taksonomi algoritme pengurutan, apakah definisi yang tepat dari kriteria algoritme pengurutan 'in-place'?",
        "options": [
            {
                "text": "Algoritme yang sama sekali tidak membutuhkan instruksi percabangan bersyarat dan hanya berjalan eksklusif pada register CPU.",
                "correct": False,
                "misconception": "In-place mengukur alokasi memori tambahan, bukan struktur percabangan."
            },
            {
                "text": "Algoritme yang hanya membutuhkan alokasi memori tambahan konstan O(1) di luar array penyimpanan data masukan aslinya.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Algoritme yang memodifikasi tipe data elemen masukan secara permanen menjadi format biner terkompresi hemat ruang.",
                "correct": False,
                "misconception": "In-place tidak mengubah tipe data elemen."
            },
            {
                "text": "Algoritme yang mengeksekusi operasi pengurutan langsung di dalam chip memori storage tanpa melalui CPU komputer.",
                "correct": False,
                "misconception": "Distraktor tak masuk akal."
            }
        ],
        "explanation": "Algoritme pengurutan dikatakan in-place jika kebutuhan memori tambahannya (auxiliary space) adalah konstan O(1), yaitu hanya membutuhkan beberapa variabel sementara untuk pertukaran elemen tanpa membuat salinan larik baru (lihat [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]).",
        "ref": "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
        "verified": True
    },
    {
        "id": "p07s01q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B no.1a",
        "stem": "Variasi LKP P7: Anda memiliki 3 juta record transaksi berisi (timestamp, userId, amount) yang harus diurutkan primer berdasarkan timestamp naik, lalu sekunder berdasarkan userId naik. Mengapa stabilitas algoritme menjadi syarat mutlak?",
        "options": [
            {
                "text": "Karena algoritme stabil mempertahankan urutan relatif kunci sekunder (userId) saat diurutkan ulang pada kunci primer.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena algoritme stabil menjamin proses kompilasi kode bebas dari galat deadlock pada arsitektur prosesor multi-core.",
                "correct": False,
                "misconception": "Stabilitas algoritme adalah sifat matematika pengurutan, bukan proteksi deadlock CPU."
            },
            {
                "text": "Karena algoritme stabil secara otomatis memotong kebutuhan memori RAM menjadi setengah dari kapasitas semula sistem.",
                "correct": False,
                "misconception": "Stabilitas tidak memotong alokasi RAM menjadi separuh."
            },
            {
                "text": "Karena algoritme tidak stabil akan memicu korupsi data permanen pada tipe data timestamp sistem operasi komputer.",
                "correct": False,
                "misconception": "Algoritme tidak stabil tidak merusak data, hanya mengacak urutan elemen yang berbobot sama."
            }
        ],
        "explanation": "Dalam multi-key sorting, kita mengurutkan kunci sekunder (userId) terlebih dahulu, kemudian mengurutkan kunci primer (timestamp). Algoritme stabil menjamin bahwa transaksi dengan timestamp yang sama akan tetap mempertahankan keterurutan userId yang sudah diurutkan sebelumnya (lihat LKP P7 Bagian B no.1a dan [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]).",
        "ref": "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
        "verified": True
    },
    {
        "id": "p07s01q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah miskonsepsi paling umum mengenai pemahaman istilah 'ruang memori in-place' pada analisis algoritme pengurutan?",
        "options": [
            {
                "text": "Mengira algoritme in-place hanya dapat diimplementasikan menggunakan fungsi rekursif bertingkat dua.",
                "correct": False,
                "misconception": "Sebagian besar algoritme in-place justru bersifat iteratif (misal Insertion Sort)."
            },
            {
                "text": "Mengira memori in-place melarang penggunaan variabel penampung sementara (seperti variabel temp swap).",
                "correct": False,
                "misconception": "Variabel temp O(1) sepenuhnya diperbolehkan dalam in-place."
            },
            {
                "text": "Mengira seluruh algoritme yang bersifat in-place secara otomatis memiliki stabilitas pengurutan sempurna.",
                "correct": False,
                "misconception": "Banyak algoritme in-place tidak stabil, seperti Quick Sort dan Selection Sort."
            },
            {
                "text": "Mengira bahwa total penggunaan memori program adalah O(1), padahal yang bernilai O(1) adalah memori kerja tambahannya di luar array masukan.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Banyak pemula salah mengira bahwa algoritme in-place hanya memakai O(1) total memori. Padahal, array masukan sendiri sudah berukuran Θ(n). Yang bernilai O(1) adalah auxiliary space (memori kerja tambahan di luar array masukan) (lihat [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]).",
        "ref": "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
        "verified": True
    },
    {
        "id": "p07s01q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B no.1a",
        "stem": "Variasi LKP P7: Berapakah kebutuhan memori ruang ekstra (auxiliary space) dalam notasi Big-O dari algoritme Merge Sort standar untuk mengurutkan larik berukuran n?",
        "answer": "O(n)",
        "accepted": ["O(n)", "Θ(n)", "theta(n)", "linear", "O(N)", "Θ(N)"],
        "explanation": "Merge Sort standar memerlukan larik sementara berukuran n untuk menggabungkan dua sub-larik yang telah terurut, sehingga kebutuhan memori ekstranya adalah O(n) (bukan in-place) (lihat [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]).",
        "ref": "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
        "verified": True
    },
    {
        "id": "p07s01q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Berdasarkan Teorema Batas Bawah Komparasi (Decision Tree Theorem), berapakah batas bawah teoretis (lower bound) kompleksitas waktu terburuk untuk SEMBARANG algoritme pengurutan berbasis perbandingan kunci?",
        "answer": "Ω(n log n)",
        "accepted": [
            "Ω(n log n)",
            "Ω(nlogn)",
            "O(n log n)",
            "n log n",
            "Omega(n log n)",
            "Omega(nlogn)",
            "Ω(n logn)"
        ],
        "explanation": "Pohon keputusan untuk mengurutkan n elemen harus memiliki minimal n! daun (karena terdapat n! kemungkinan permutasi). Ketinggian pohon minimal adalah log₂(n!) = Θ(n log n), sehingga batas bawahnya adalah Ω(n log n) (lihat [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]).",
        "ref": "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
        "verified": True
    }
]

p7_s1_verify = """# Verification for P07S01
# Stirling approximation: log2(n!) = Theta(n log n)
import math
n = 100
log2_fact = math.log2(math.factorial(n))
approx = n * math.log2(n)
assert 0.7 < log2_fact / approx < 1.3, f"Ratio mismatch: {log2_fact / approx}"

print("P07S01 verification passed 100%!")
"""

save_quiz(7, 1, "Pengantar dan Taksonomi Algoritme Pengurutan",
          "[[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]",
          p7_s1_questions, p7_s1_verify)

# ==============================================================================
# SUBBAB 2: Insertion Sort: Pendekatan Inkremental
# Key Plan: 7_2 -> [1, 2, 0]
# ==============================================================================
p7_s2_questions = [
    {
        "id": "p07s02q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P7 Bagian A no.1a",
        "stem": "Kapan algoritme Insertion Sort mampu mencapai efisiensi terbaiknya (best-case) yaitu kompleksitas waktu linier Θ(n)?",
        "options": [
            {
                "text": "Ketika array masukan terurut secara menurun terbalik (reverse sorted order) dari elemen terbesar ke terkecil.",
                "correct": False,
                "misconception": "Itu adalah kasus terburuk Insertion Sort (Theta(n^2))."
            },
            {
                "text": "Ketika array masukan sudah terurut menaik (atau hampir terurut) sehingga setiap elemen hanya butuh satu kali perbandingan tanpa pergeseran.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Ketika array masukan hanya memuat elemen-elemen bernilai bilangan bulat nol pada seluruh indeksnya.",
                "correct": False,
                "misconception": "Bukan harus nol, yang penting terurut."
            },
            {
                "text": "Ketika ukuran array masukan merupakan bilangan prima genap pangkat dua yang kompatibel dengan cache sistem.",
                "correct": False,
                "misconception": "Distraktor tak masuk akal."
            }
        ],
        "explanation": "Pada array yang sudah terurut menaik, kondisi while (j >= 0 and A[j] > key) langsung bernilai false pada perbandingan pertama untuk setiap elemen ke-i. Hanya terjadi 1 perbandingan per iterasi dan 0 pergeseran, menghasilkan total perbandingan n - 1 = Θ(n) (lihat [[#2. Insertion Sort: Pendekatan Inkremental]]).",
        "ref": "[[#2. Insertion Sort: Pendekatan Inkremental]]",
        "verified": True
    },
    {
        "id": "p07s02q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A no.1a",
        "stem": "Variasi LKP P7: Diberikan array A = [9, 5, 6, 3, 3, 8, 1]. Jalankan dua iterasi pertama Insertion Sort (iterasi 1 menyisipkan elemen ke-2 bernilai 5, lalu iterasi 2 menyisipkan elemen ke-3 bernilai 6). Bagaimanakah susunan array setelah iterasi kedua selesai?",
        "options": [
            {
                "text": "Susunan array menjadi [5, 9, 6, 3, 3, 8, 1] dengan elemen kunci 9 berada di posisi indeks pertama.",
                "correct": False,
                "misconception": "Itu adalah hasil setelah iterasi 1 saja, belum menjalankan iterasi 2."
            },
            {
                "text": "Susunan array menjadi [3, 3, 5, 6, 8, 9, 1] akibat pemindahan langsung seluruh elemen bernilai minimum ke paling awal.",
                "correct": False,
                "misconception": "Menyamakan dengan Selection Sort yang langsung mencari minimum global."
            },
            {
                "text": "Susunan array menjadi [5, 6, 9, 3, 3, 8, 1] dengan sub-array kiri berukuran tiga elemen telah terurut menaik.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Susunan array menjadi [9, 6, 5, 3, 3, 8, 1] karena urutan penyisipan terbalik arah pembandingannya.",
                "correct": False,
                "misconception": "Salah arah pengurutan (menjadi menurun)."
            }
        ],
        "explanation": "Awal: [9, 5, 6, 3, 3, 8, 1]. Iterasi 1 (kunci 5): 5 < 9 -> geser 9 -> [5, 9, 6, 3, 3, 8, 1]. Iterasi 2 (kunci 6): 6 < 9 -> geser 9; 6 > 5 -> berhenti di indeks 1 -> [5, 6, 9, 3, 3, 8, 1] (lihat LKP P7 Bagian A no.1a dan [[#2. Insertion Sort: Pendekatan Inkremental]]).",
        "ref": "[[#2. Insertion Sort: Pendekatan Inkremental]]",
        "verified": True
    },
    {
        "id": "p07s02q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa Insertion Sort mengalami kasus terburuk dengan kompleksitas waktu kuadratik Θ(n²) saat diberikan array yang terurut menurun terbalik (reverse order)?",
        "options": [
            {
                "text": "Karena setiap elemen ke-i lebih kecil dari seluruh i-1 elemen di sebelah kirinya sehingga harus digeser penuh ke indeks paling depan.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena prosesor komputer mengalami kegagalan prediksi cabang (branch misprediction) pada setiap siklus eksekusi instruksi CPU.",
                "correct": False,
                "misconception": "Penyebab utamanya adalah jumlah pergeseran matematis i, bukan branch misprediction prosesor."
            },
            {
                "text": "Karena algoritme secara otomatis beralih memanggil fungsi rekursif Quick Sort saat mendeteksi array terbalik.",
                "correct": False,
                "misconception": "Insertion Sort murni tidak beralih ke Quick Sort."
            },
            {
                "text": "Karena array terbalik membatalkan sifat in-place sehingga membutuhkan alokasi memori heap baru.",
                "correct": False,
                "misconception": "Insertion Sort tetap in-place O(1) pada kasus terburuk."
            }
        ],
        "explanation": "Pada array reverse-sorted, saat memproses elemen ke-i, elemen tersebut lebih kecil dari semua i-1 elemen di kirinya. Terjadi i pergeseran untuk setiap i dari 1 hingga n-1. Total pergeserannya adalah ∑_{i=1}^{n-1} i = n(n-1)/2 = Θ(n²) (lihat [[#2. Insertion Sort: Pendekatan Inkremental]]).",
        "ref": "[[#2. Insertion Sort: Pendekatan Inkremental]]",
        "verified": True
    },
    {
        "id": "p07s02q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A no.1a",
        "stem": "Variasi LKP P7: Diberikan array terbalik A = [8, 4, 2, 1]. Berapakah jumlah total perbandingan kunci yang dilakukan Insertion Sort untuk mengurutkan array tersebut secara lengkap?",
        "answer": "6",
        "accepted": ["6", "enam"],
        "explanation": "Elemen 4 (i=1): 1 perbandingan (4 < 8). Elemen 2 (i=2): 2 perbandingan (2 < 8, 2 < 4). Elemen 1 (i=3): 3 perbandingan (1 < 8, 1 < 4, 1 < 2). Total perbandingan = 1 + 2 + 3 = 6 kali.",
        "ref": "[[#2. Insertion Sort: Pendekatan Inkremental]]",
        "verified": True
    },
    {
        "id": "p07s02q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan istilah matematis untuk pasangan indeks (i, j) di mana i < j tetapi A[i] > A[j], yang secara langsung menentukan jumlah langkah pergeseran elemen pada Insertion Sort!",
        "answer": "Inversi",
        "accepted": ["Inversi", "Inversion", "Jumlah inversi", "Inversions", "Pasangan inversi"],
        "explanation": "Jumlah pergeseran elemen pada Insertion Sort sama persis dengan jumlah inversi di dalam array masukan. Jika array memiliki I buah inversi, Insertion Sort berjalan dalam waktu Θ(n + I) (lihat [[#2. Insertion Sort: Pendekatan Inkremental]]).",
        "ref": "[[#2. Insertion Sort: Pendekatan Inkremental]]",
        "verified": True
    }
]

p7_s2_verify = """# Verification for P07S02
# Q2: A = [9, 5, 6, 3, 3, 8, 1] after 2 iterations of Insertion Sort
A = [9, 5, 6, 3, 3, 8, 1]
# Iteration 1 (i=1, key=5)
key = A[1]
j = 0
while j >= 0 and A[j] > key:
    A[j + 1] = A[j]
    j -= 1
A[j + 1] = key
assert A == [5, 9, 6, 3, 3, 8, 1]

# Iteration 2 (i=2, key=6)
key = A[2]
j = 1
while j >= 0 and A[j] > key:
    A[j + 1] = A[j]
    j -= 1
A[j + 1] = key
assert A == [5, 6, 9, 3, 3, 8, 1], f"Mismatch after iter 2: {A}"

# Q4: comparisons for [8, 4, 2, 1]
A_rev = [8, 4, 2, 1]
comps = 0
for i in range(1, len(A_rev)):
    key = A_rev[i]
    j = i - 1
    while j >= 0:
        comps += 1
        if A_rev[j] > key:
            A_rev[j + 1] = A_rev[j]
            j -= 1
        else:
            break
    A_rev[j + 1] = key
assert comps == 6, f"Comps expected 6, got {comps}"

print("P07S02 verification passed 100%!")
"""

save_quiz(7, 2, "Insertion Sort: Pendekatan Inkremental",
          "[[#2. Insertion Sort: Pendekatan Inkremental]]",
          p7_s2_questions, p7_s2_verify)

# ==============================================================================
# SUBBAB 4: Quick Sort: Partisi Berbasis Pivot
# Key Plan: 7_4 -> [2, 3, 1]
# ==============================================================================
p7_s4_questions = [
    {
        "id": "p07s04q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah perbedaan mendasar antara Merge Sort dan Quick Sort dalam penerapan paradigma Divide and Conquer?",
        "options": [
            {
                "text": "Merge Sort bekerja secara iteratif murni sedangkan Quick Sort wajib menggunakan struktur antrean prioritas heap.",
                "correct": False,
                "misconception": "Keduanya adalah algoritme rekursif divide and conquer."
            },
            {
                "text": "Merge Sort tidak memerlukan basis rekursi sedangkan Quick Sort mewajibkan basis rekursi multi-level.",
                "correct": False,
                "misconception": "Kedua algoritme mewajibkan basis rekursi."
            },
            {
                "text": "Merge Sort melakukan kerja utama pada fase penggabungan (Combine), sedangkan Quick Sort melakukan kerja utama pada fase pemecahan (Partition).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Merge Sort hanya dapat mengurutkan bilangan bulat positif sedangkan Quick Sort dapat mengurutkan karakter string.",
                "correct": False,
                "misconception": "Kedua algoritme dapat mengurutkan sembarang tipe data yang terdefinisi operator perbandingannya."
            }
        ],
        "explanation": "Pada Merge Sort, tahap pemecahan (Divide) sangat murah (hanya membagi indeks di tengah O(1)), sedangkan kerja berat pengurutan terjadi saat menggabungkan kembali (Combine: O(n)). Sebaliknya, pada Quick Sort kerja berat terjadi saat partisi (Divide: O(n)), sedangkan tahap Combine tidak memerlukan pekerjaan apa pun (O(1)) (lihat [[#4. Quick Sort: Partisi Berbasis Pivot]]).",
        "ref": "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
        "verified": True
    },
    {
        "id": "p07s04q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A no.1c",
        "stem": "Variasi LKP P7: Kapan kasus terburuk (worst-case) berwaktu kuadratik Θ(n²) terjadi pada algoritme Quick Sort standar dengan pemilihan pivot elemen terakhir (Lomuto partition)?",
        "options": [
            {
                "text": "Ketika array masukan memuat nilai-nilai yang terdistribusi secara acak seragam di sepanjang rentang indeks.",
                "correct": False,
                "misconception": "Distribusi acak justru menghasilkan kasus rata-rata optimal O(n log n)."
            },
            {
                "text": "Ketika nilai pivot yang terpilih selalu membagi array menjadi dua sub-bagian yang sama persis ukurannya.",
                "correct": False,
                "misconception": "Pembagian seimbang menghasilkan kasus terbaik O(n log n)."
            },
            {
                "text": "Ketika prosesor komputer membatasi eksekusi rekursif maksimal hingga kedalaman logaritma biner.",
                "correct": False,
                "misconception": "Pembatasan kedalaman rekursi adalah teknik introsort, bukan pemicu kasus terburuk."
            },
            {
                "text": "Ketika array masukan sudah terurut (atau terurut terbalik) sehingga partisi selalu menghasilkan satu sub-larik kosong dan satu berukuran n-1.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Jika array sudah terurut, pivot elemen terakhir selalu merupakan elemen terbesar. Akibatnya, partisi menghasilkan satu sub-larik berukuran n - 1 dan satu sub-larik berukuran 0. Pohon rekursi berdegenerasi menjadi rantai linier berkedalaman n, menghasilkan T(n) = T(n - 1) + Θ(n) = Θ(n²) (lihat [[#4. Quick Sort: Partisi Berbasis Pivot]]).",
        "ref": "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
        "verified": True
    },
    {
        "id": "p07s04q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa algoritme Quick Sort standar dengan skema partisi in-place (Lomuto maupun Hoare) diklasifikasikan sebagai algoritme TIDAK stabil (unstable)?",
        "options": [
            {
                "text": "Karena pemanggilan fungsi rekursif secara acak dapat menghapus alokasi variabel lokal penampung dari call stack memori sistem operasi.",
                "correct": False,
                "misconception": "Call stack tidak menghapus variabel lokal secara acak."
            },
            {
                "text": "Karena operasi pertukaran elemen (swap) pada fase partisi dapat melompati elemen-elemen lain yang memiliki nilai kunci identik.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena nilai pivot selalu diubah menjadi angka pecahan floating-point saat dievaluasi oleh unit logika CPU.",
                "correct": False,
                "misconception": "Pivot tetap bertipe integer."
            },
            {
                "text": "Karena algoritme Quick Sort menolak memproses array yang memuat elemen duplikat pada pengujian sistem.",
                "correct": False,
                "misconception": "Quick Sort memproses elemen duplikat dengan benar, hanya saja urutan relatifnya dapat berubah."
            }
        ],
        "explanation": "Pada prosedur partisi, elemen yang lebih kecil atau lebih besar dari pivot ditukar melompati jarak indeks yang jauh. Pertukaran jarak jauh ini dapat menempatkan elemen identik mendahului pasangannya yang semula berada lebih depan, sehingga stabilitas urutan relatif rusak (lihat [[#4. Quick Sort: Partisi Berbasis Pivot]]).",
        "ref": "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
        "verified": True
    },
    {
        "id": "p07s04q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A no.1c",
        "stem": "Variasi LKP P7: Diberikan array A = [9, 5, 6, 3, 3, 8, 1] dengan indeks 0 hingga 6. Jika pivot dipilih tepat sebagai elemen tengah pada indeks ⌊(0 + 6) / 2⌋ = 3, berapakah nilai dari elemen pivot tersebut?",
        "answer": "3",
        "accepted": ["3", "tiga"],
        "explanation": "Indeks tengah adalah 3. Elemen pada indeks 3 dari array [9, 5, 6, 3, 3, 8, 1] adalah 3.",
        "ref": "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
        "verified": True
    },
    {
        "id": "p07s04q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Strategi pemilihan pivot acak (Randomized Quick Sort) atau Median-of-Three dirancang untuk mencegah Quick Sort jatuh ke dalam kasus terburuk dengan kelas kompleksitas...?",
        "answer": "Θ(n^2)",
        "accepted": [
            "Θ(n^2)",
            "Θ(n²)",
            "O(n^2)",
            "O(n²)",
            "theta(n^2)",
            "theta(n²)",
            "n^2",
            "n²",
            "kuadratik"
        ],
        "explanation": "Pemilihan pivot acak atau median dari tiga elemen memastikan bahwa probabilitas terjadinya partisi paling timpang (0 vs n-1) sangat mendekati nol, sehingga menjamin performa waktu ekspektasi Θ(n log n) dan mencegah kasus terburuk Θ(n²) (lihat [[#4. Quick Sort: Partisi Berbasis Pivot]]).",
        "ref": "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
        "verified": True
    }
]

p7_s4_verify = """# Verification for P07S04
# Q4: middle element of [9, 5, 6, 3, 3, 8, 1]
A = [9, 5, 6, 3, 3, 8, 1]
mid_idx = (0 + 6) // 2
assert mid_idx == 3
assert A[mid_idx] == 3

print("P07S04 verification passed 100%!")
"""

save_quiz(7, 4, "Quick Sort: Partisi Berbasis Pivot",
          "[[#4. Quick Sort: Partisi Berbasis Pivot]]",
          p7_s4_questions, p7_s4_verify)

print("Pertemuan 7 Part 1 generated successfully!")
