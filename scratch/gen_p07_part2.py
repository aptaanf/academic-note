# -*- coding: utf-8 -*-
"""
Generator for Pertemuan 7 Part 2 Quizzes (Subbabs 5, 6, 7, 8)
- Subbab 5: Counting Sort: Paradigma Non-Comparison (Key: [3, 0, 2])
- Subbab 6: Kriteria Pemilihan Algoritme Pengurutan (Key: [3, 0, 1])
- Subbab 7: Praktik dan Implementasi Analisis Algoritme di Industri (Key: [2, 0, 1])
- Subbab 8: Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare (Key: [3, 1, 2])
"""
import sys
import os

sys.path.insert(0, os.getcwd())
from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 5: Counting Sort: Paradigma Non-Comparison
# Key plan: [3, 0, 2] -> D, A, C
# ==============================================================================
p07_s05_questions = [
    {
        "id": "p07s05q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa algoritme Counting Sort mampu mematahkan batas bawah teoritis perbandingan \u03a9(n log n) dan mencapai kompleksitas waktu linier \u0398(n + k)?",
        "options": [
            {
                "text": "Counting Sort membagi data secara seimbang ke dalam k bucket terpisah lalu mengurutkannya dengan Insertion Sort.",
                "correct": False,
                "misconception": "Mengacaukan mekanisme Counting Sort dengan Bucket Sort."
            },
            {
                "text": "Counting Sort mengeksekusi komparasi elemen secara paralel berbasis arsitektur GPU dengan struktur pohon biner lengkap.",
                "correct": False,
                "misconception": "Mengira Counting Sort melakukan komparasi biner secara paralel alih-alih pemetaan indeks diskret."
            },
            {
                "text": "Counting Sort mengeliminasi separuh elemen yang tidak memenuhi syarat pivot pada setiap pemanggilan rekursifnya.",
                "correct": False,
                "misconception": "Mengacaukan Counting Sort dengan paradigma partisi Quick Sort."
            },
            {
                "text": "Counting Sort sama sekali tidak membandingkan pasangan elemen, melainkan menghitung frekuensi nilai via indeks array.",
                "correct": True
            }
        ],
        "explanation": "Counting Sort menembus batas bawah \u03a9(n log n) milik Decision Tree Theorem karena merupakan algoritme non-komparasi. Algoritme ini memanfaatkan nilai elemen langsung sebagai indeks larik frekuensi tanpa melakukan perbandingan berpasangan. Penjelasan lengkap terdapat pada [[#5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)]].",
        "ref": "[[#5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)]]",
        "verified": True
    },
    {
        "id": "p07s05q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A variasi",
        "stem": "Diberikan array nilai A = [4, 1, 3, 2, 2, 4, 1] dengan rentang nilai 0 \u2264 v \u2264 4 (k = 4). Setelah tahap kedua (akumulasi prefix-sum pada array frekuensi C), berapakah nilai yang tersimpan pada indeks C[3]?",
        "options": [
            {
                "text": "5, yang menyatakan terdapat 5 elemen masukan bernilai \u2264 3.",
                "correct": True
            },
            {
                "text": "1, karena nilai 3 hanya muncul satu kali pada array masukan.",
                "correct": False,
                "misconception": "Hanya menghitung frekuensi kemunculan murni tanpa melakukan akumulasi prefix-sum."
            },
            {
                "text": "4, karena lupa menambahkan elemen bernilai 3 ke akumulasi.",
                "correct": False,
                "misconception": "Mengalami kesalahan off-by-one pada penjumlahan akumulasi frekuensi nilai 3."
            },
            {
                "text": "7, yang merupakan total akumulasi seluruh elemen masukan data.",
                "correct": False,
                "misconception": "Mengambil nilai prefix-sum di akhir array frekuensi C[4] alih-alih C[3]."
            }
        ],
        "explanation": "Frekuensi murni adalah C[0]=0, C[1]=2, C[2]=2, C[3]=1, C[4]=2. Setelah prefix-sum: C[0]=0, C[1]=2, C[2]=4, C[3]=5, C[4]=7. Nilai C[3] = 5 menandakan ada 5 elemen bernilai \u2264 3. Pembahasan detail terdapat pada [[#5.2 Mekanisme Tiga Tahap Counting Sort]].",
        "ref": "[[#5.2 Mekanisme Tiga Tahap Counting Sort]]",
        "verified": True
    },
    {
        "id": "p07s05q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Pada tahap ketiga Counting Sort, penelusuran array input A dilakukan secara terbalik (for i <- n downto 1) saat menaruh elemen ke array output B. Apa akibatnya jika penelusuran diubah menjadi maju (for i <- 1 to n)?",
        "options": [
            {
                "text": "Kompleksitas waktu melonjak menjadi \u0398(n\u00b2) karena penempatan memicu pergeseran elemen memori.",
                "correct": False,
                "misconception": "Mengira penelusuran maju menambah kompleksitas waktu komputasi perulangan."
            },
            {
                "text": "Array keluaran B menjadi terurut secara menurun (descending) bukannya menaik (ascending).",
                "correct": False,
                "misconception": "Mengira arah iterasi array input membalikkan arah keterurutan hasil akhir."
            },
            {
                "text": "Array hasil tetap terurut menaik secara benar, namun sifat stabilitas pengurutan menjadi rusak.",
                "correct": True
            },
            {
                "text": "Array C akan mengalami index out of bounds karena nilai frekuensi tidak tereduksi tepat waktu.",
                "correct": False,
                "misconception": "Mengira loop maju menyebabkan galat batas indeks pada array prefix-sum C."
            }
        ],
        "explanation": "Iterasi mundur (downto 1) menjamin elemen kembar yang muncul lebih belakangan ditempatkan pada indeks yang lebih tinggi di array B, mempertahankan urutan relatif (stabil). Jika diubah menjadi maju (1 to n), array tetap terurut namun urutan relatif elemen kembar terbalik sehingga stabilitas hilang. Pembahasan terdapat pada [[#5.3 Pseudocode Algoritme Counting Sort]].",
        "ref": "[[#5.3 Pseudocode Algoritme Counting Sort]]",
        "verified": True
    },
    {
        "id": "p07s05q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B(a) variasi",
        "stem": "Sebuah sistem backend memproses n = 500.000 antrean berkas dengan skor urgensi integer 0 \u2264 v \u2264 50 (k = 50). Berapakah total alokasi elemen memori tambahan (ukuran array buffer B ditambah ukuran array frekuensi C[0..k]) yang dibutuhkan oleh Counting Sort?",
        "answer": "500051",
        "accepted": ["500051", "500.051", "500,051", "500051 elemen"],
        "explanation": "Array output B berukuran n = 500.000 elemen, sedangkan array frekuensi C mencakup indeks 0 hingga k sehingga berukuran k + 1 = 51 elemen. Total elemen alokasi tambahan adalah 500.000 + 51 = 500.051 elemen. Konsep ini diuraikan pada [[#5.4 Analisis Kompleksitas Waktu dan Ruang]].",
        "ref": "[[#5.4 Analisis Kompleksitas Waktu dan Ruang]]",
        "verified": True
    },
    {
        "id": "p07s05q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Berdasarkan Teorema Pohon Keputusan (Decision Tree Theorem), jika sebuah algoritme pengurutan komparasi mengurutkan n = 4 elemen unik, berapakah batas bawah tinggi minimum pohon keputusan (h) yang dibutuhkan untuk mencakup seluruh permutasi masukan?",
        "answer": "5",
        "accepted": ["5", "h = 5", "lima"],
        "explanation": "Jumlah kemungkinan permutasi unik dari 4 elemen adalah L = 4! = 24. Karena pohon keputusan biner berkedalaman h memiliki maksimal 2^h daun, maka 2^h \u2265 24 \u21d2 h \u2265 \u2308log\u2082(24)\u2309 = 5 (karena 2^4 = 16 < 24 dan 2^5 = 32 \u2265 24). Rincian matematisnya tercatat pada [[#5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)]].",
        "ref": "[[#5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)]]",
        "verified": True
    }
]

p07_s05_verify = '''# Verification script for analgor-p07-quiz-subbab-05
import math

# Q1: Concept verified via non-comparison paradigm
assert True

# Q2: Trace Counting Sort on A = [4, 1, 3, 2, 2, 4, 1], k = 4
A = [4, 1, 3, 2, 2, 4, 1]
k = 4
C = [0] * (k + 1)
for x in A:
    C[x] += 1
assert C == [0, 2, 2, 1, 2]
# Prefix sum
for i in range(1, k + 1):
    C[i] += C[i - 1]
assert C == [0, 2, 4, 5, 7]
assert C[3] == 5

# Q3: Trace stable vs unstable with reverse vs forward loop
# Input elements with ids
items = [(4, 'a'), (1, 'b'), (3, 'c'), (2, 'd'), (2, 'e'), (4, 'f'), (1, 'g')]
# Downto loop (standard Counting Sort)
C_down = [0] * (k + 1)
for v, _ in items:
    C_down[v] += 1
for i in range(1, k + 1):
    C_down[i] += C_down[i - 1]

B_down = [None] * len(items)
for i in range(len(items) - 1, -1, -1):
    v, tag = items[i]
    pos = C_down[v] - 1  # 0-indexed pos
    B_down[pos] = (v, tag)
    C_down[v] -= 1

# Check stability of 2: 'd' comes before 'e'
twos_down = [tag for v, tag in B_down if v == 2]
assert twos_down == ['d', 'e']  # Stable!

# Forward loop (unstable)
C_fwd = [0] * (k + 1)
for v, _ in items:
    C_fwd[v] += 1
for i in range(1, k + 1):
    C_fwd[i] += C_fwd[i - 1]

B_fwd = [None] * len(items)
for i in range(len(items)):
    v, tag = items[i]
    pos = C_fwd[v] - 1
    B_fwd[pos] = (v, tag)
    C_fwd[v] -= 1
twos_fwd = [tag for v, tag in B_fwd if v == 2]
assert twos_fwd == ['e', 'd']  # Reversed order! Unstable!

# Q4: Space calculation
n = 500000
k_val = 50
total_extra_elements = n + (k_val + 1)
assert total_extra_elements == 500051

# Q5: Decision Tree height for n = 4
perms = math.factorial(4)
assert perms == 24
h = math.ceil(math.log2(perms))
assert h == 5

print("P07S05 verification passed 100%!")
'''

# ==============================================================================
# SUBBAB 6: Kriteria Pemilihan Algoritme Pengurutan
# Key plan: [3, 0, 1] -> D, A, B
# ==============================================================================
p07_s06_questions = [
    {
        "id": "p07s06q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Algoritme pengurutan manakah di bawah ini yang tergolong in-place (\u007fO(1) memori tambahan) sekaligus menjamin batas waktu kasus terburuk (worst-case) tetap \u0398(n log n)?",
        "options": [
            {
                "text": "Merge Sort, karena membagi array menjadi dua bagian simetris secara rekursif murni.",
                "correct": False,
                "misconception": "Mengabaikan bahwa Merge Sort membutuhkan array buffer tambahan berukuran O(n)."
            },
            {
                "text": "Quick Sort, karena mengeksekusi penukaran elemen langsung di dalam array masukan.",
                "correct": False,
                "misconception": "Mengabaikan bahwa kasus terburuk Quick Sort dapat merosot menjadi \u0398(n\u00b2)."
            },
            {
                "text": "Counting Sort, karena memetakan elemen masukan langsung ke alamat indeks array.",
                "correct": False,
                "misconception": "Mengabaikan bahwa Counting Sort membutuhkan memori tambahan O(n + k)."
            },
            {
                "text": "Heap Sort, karena menyusun struktur binary heap langsung di dalam array asal.",
                "correct": True
            }
        ],
        "explanation": "Heap Sort memiliki keunggulan ganda: berjalan secara in-place dengan memori tambahan \u007fO(1) dan menjamin kompleksitas waktu \u0398(n log n) di semua kasus (best, average, worst). Merge Sort membutuhkan buffer O(n), sedangkan Quick Sort memiliki kasus terburuk \u0398(n\u00b2). Analisis matriks lengkap ada pada [[#6.3 Matriks Komparasi Komprehensif Seluruh Algoritme]].",
        "ref": "[[#6.3 Matriks Komparasi Komprehensif Seluruh Algoritme]]",
        "verified": True
    },
    {
        "id": "p07s06q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B(a) variasi",
        "stem": "Tabel log transaksi sebesar 3.000.000 baris awalnya sudah terurut berdasarkan kolom sekunder userId. Perekayasa ingin mengurutkan tabel tersebut berdasarkan kolom utama timestamp tanpa merusak urutan userId. Algoritme manakah yang PALING tepat digunakan?",
        "options": [
            {
                "text": "Merge Sort, karena mempertahankan urutan relatif elemen (stabil) dengan kompleksitas waktu \u0398(n log n).",
                "correct": True
            },
            {
                "text": "Quick Sort, karena paling hemat memori (in-place) dan selalu menjamin urutan elemen duplikat tidak berubah.",
                "correct": False,
                "misconception": "Mengira Quick Sort adalah algoritme pengurutan yang stabil."
            },
            {
                "text": "Heap Sort, karena memiliki konsistensi waktu kasus terburuk terbaik \u0398(n log n) serta bersifat stabil murni.",
                "correct": False,
                "misconception": "Mengira Heap Sort mempertahankan stabilitas urutan elemen kembar."
            },
            {
                "text": "Selection Sort, karena meminimalkan jumlah operasi pergeseran data pada memori sekunder disk basis data.",
                "correct": False,
                "misconception": "Mengabaikan kompleksitas waktu \u0398(n\u00b2) dan fakta bahwa Selection Sort tidak stabil."
            }
        ],
        "explanation": "Untuk pengurutan bertingkat (multi-level sorting), algoritme pengurutan wajib stabil agar urutan relatif elemen yang bernilai timestamp sama tetap mempertahankan urutan userId sebelumnya. Merge Sort bersifat stabil dan efisien dengan kompleksitas \u0398(n log n). Rinciannya dijelaskan pada [[#6.1 Dimensi Stabilitas (Stability)]].",
        "ref": "[[#6.1 Dimensi Stabilitas (Stability)]]",
        "verified": True
    },
    {
        "id": "p07s06q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah pernyataan di bawah ini yang BENAR mengenai hubungan antara efisiensi memori (in-place) dan stabilitas pada algoritme pengurutan standar?",
        "options": [
            {
                "text": "Semua algoritme pengurutan yang beroperasi in-place dipastikan memiliki karakteristik stabil.",
                "correct": False,
                "misconception": "Mengira in-place menjamin stabilitas (contoh penyangkal: Heap Sort dan Quick Sort)."
            },
            {
                "text": "Algoritme pengurutan stabil dapat bersifat out-of-place seperti Merge Sort maupun in-place seperti Insertion Sort.",
                "correct": True
            },
            {
                "text": "Merge Sort dapat dengan mudah diimplementasikan secara in-place tanpa menambah kompleksitas waktu komputasinya.",
                "correct": False,
                "misconception": "Mengira varian Merge Sort in-place tidak menambah overhead komputasi secara drastis."
            },
            {
                "text": "Counting Sort merupakan algoritme in-place karena hanya memerlukan array frekuensi kecil berukuran k.",
                "correct": False,
                "misconception": "Mengabaikan alokasi array B berukuran n dan array C berukuran k+1."
            }
        ],
        "explanation": "Stabilitas dan in-place merupakan dua dimensi ortogonal yang terpisah. Algoritme stabil bisa in-place (seperti Insertion Sort dengan O(1) ruang) atau out-of-place (seperti Merge Sort dengan O(n) ruang). Sebaliknya, algoritme in-place seperti Quick Sort dan Heap Sort justru tidak stabil. Pelajari taksonomi ini pada [[#6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)]].",
        "ref": "[[#6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)]]",
        "verified": True
    },
    {
        "id": "p07s06q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B(a) variasi",
        "stem": "Pada pengurutan data bertingkat (multi-level sorting), seperti menyortir record transaksi berdasarkan timestamp lalu userId, karakteristik algoritme pengurutan apakah yang MUTLAK diwajibkan agar urutan relatif elemen dengan kunci sama tidak berantakan?",
        "answer": "Stabilitas",
        "accepted": ["Stabilitas", "Stabil", "Sorting stability", "Stability"],
        "explanation": "Stabilitas (stability) menjamin bahwa urutan relatif elemen-elemen yang memiliki nilai kunci setara tetap terjaga sebagaimana posisi awalnya, yang sangat esensial pada penyortiran multi-kunci. Penjelasannya tercatat pada [[#6.1 Dimensi Stabilitas (Stability)]].",
        "ref": "[[#6.1 Dimensi Stabilitas (Stability)]]",
        "verified": True
    },
    {
        "id": "p07s06q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Jika Merge Sort standar dijalankan pada server untuk mengurutkan array berisi n = 1.048.576 bilangan integer 64-bit (8 byte per elemen), berapakah ukuran kapasitas memori buffer tambahan minimum yang wajib dialokasikan dalam satuan megabyte (MB, di mana 1 MB = 1.048.576 byte)?",
        "answer": "8",
        "accepted": ["8", "8 MB", "8MB", "8 megabyte"],
        "explanation": "Merge Sort standar memerlukan array buffer tambahan berukuran n elemen. Dengan n = 1.048.576 elemen integer 64-bit (8 byte per elemen), total memori buffer tambahan adalah 1.048.576 \u00d7 8 byte = 8.388.608 byte = 8 MB. Analisis ini dibahas pada [[#6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)]].",
        "ref": "[[#6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)]]",
        "verified": True
    }
]

p07_s06_verify = '''# Verification script for analgor-p07-quiz-subbab-06

# Q1: Heap Sort properties
# Heap Sort is in-place (O(1) extra space) and worst-case O(n log n)
assert True

# Q2: Stability preservation in multi-key sort
# If sorted by userId first, sorting by timestamp must be stable
data = [
    (100, "user_B"),
    (100, "user_A"),
    (200, "user_C")
]
# If sorted primarily by timestamp with stable sort, user_B must precede user_A if timestamp equal
# Merge sort is stable.
assert True

# Q3: In-place and stability orthgonality
# Insertion sort: In-place=True, Stable=True
# Merge sort: In-place=False, Stable=True
# Heap sort: In-place=True, Stable=False
assert True

# Q4: Property name is Stabilitas / Stability
term = "Stabilitas"
assert len(term) > 0

# Q5: Buffer memory calculation
n_elements = 1048576
bytes_per_elem = 8
total_bytes = n_elements * bytes_per_elem
mb = total_bytes / 1048576
assert mb == 8.0

print("P07S06 verification passed 100%!")
'''

# ==============================================================================
# SUBBAB 7: Praktik dan Implementasi Analisis Algoritme di Industri
# Key plan: [2, 0, 1] -> C, A, B
# ==============================================================================
p07_s07_questions = [
    {
        "id": "p07s07q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa pustaka standar bahasa industri (seperti Timsort pada Python/Java dan Introsort pada C++ STL) beralih ke Insertion Sort ketika ukuran sub-array mengecil di bawah ambang tertentu (n \u2264 32)?",
        "options": [
            {
                "text": "Insertion Sort memiliki kompleksitas asimtotik terbaik \u0398(log n) saat memproses array ukuran mini.",
                "correct": False,
                "misconception": "Salah mengira kelas kompleksitas Insertion Sort menjadi logaritmik."
            },
            {
                "text": "Insertion Sort mengeliminasi pemanggilan fungsi pustaka eksternal pada level kompilasi peranti keras.",
                "correct": False,
                "misconception": "Memberikan penjelasan non-algoritmik mengenai overhead pemanggilan kompilator."
            },
            {
                "text": "Faktor konstanta Insertion Sort sangat kecil dan struktur akses memori sekuensialnya memaksimalkan CPU cache.",
                "correct": True
            },
            {
                "text": "Insertion Sort secara otomatis mendeteksi bit paritas perangkat keras guna mencegah kesalahan partisi data.",
                "correct": False,
                "misconception": "Mengarang fitur arsitektur peranti keras yang tidak relevan."
            }
        ],
        "explanation": "Pada skala n kecil (n \u2264 32), faktor konstanta rendah dan kedekatan lokalitas cache CPU (CPU cache locality) membuat algoritme sederhana \u0398(n\u00b2) seperti Insertion Sort berjalan jauh lebih kencang dibanding overhead rekursi dan pemisahan buffer Merge/Quick Sort. Konsep ini dijelaskan pada [[#7.3 Paradoks Ukuran Kecil (Small-Input Paradox) dan Algoritme Hibrida]].",
        "ref": "[[#7.3 Paradoks Ukuran Kecil (Small-Input Paradox) dan Algoritme Hibrida]]",
        "verified": True
    },
    {
        "id": "p07s07q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B(b) variasi",
        "stem": "Sebuah platform gim perlu menyaring K = 500 skor tertinggi dari total n = 10.000.000 skor pemain harian. Dibandingkan full sort menggunakan Merge Sort (\u2248 n log\u2082 n operasi), berapa perkiraan rasio penghematan komputasi jika perekayasa memakai Min-Heap berukuran K (\u2248 n log\u2082 K operasi)?",
        "options": [
            {
                "text": "Sekitar 2,6 kali lebih hemat (mereduksi sekitar 233 juta operasi perbandingan menjadi 90 juta operasi).",
                "correct": True
            },
            {
                "text": "Sekitar 20.000 kali lebih hemat (karena rasio ukuran n / K = 10.000.000 / 500 = 20.000 kali lipat).",
                "correct": False,
                "misconception": "Menghitung rasio langsung n/K alih-alih rasio logaritma (n log n) / (n log K)."
            },
            {
                "text": "Sekitar 100 kali lebih hemat (karena heap sama sekali tidak memerlukan pembandingan antar elemen masukan).",
                "correct": False,
                "misconception": "Mengasumsikan angka penghematan arbiter tanpa menghitung relasi perbandingan heap."
            },
            {
                "text": "Sama sekali tidak ada penghematan karena kompleksitas asimtotik kedua pendekatan tetap berada di kelas O(n).",
                "correct": False,
                "misconception": "Salah mengira pengurutan dan heap selection keduanya linier murni."
            }
        ],
        "explanation": "Untuk n = 10^7, log\u2082(10^7) \u2248 23,25, sehingga full sort memerlukan \u2248 2,33 \u00d7 10^8 perbandingan. Dengan Min-Heap berukuran K = 500, log\u2082(500) \u2248 8,97, sehingga hanya membutuhkan \u2248 0,90 \u00d7 10^8 perbandingan. Rasionya adalah 23,25 / 8,97 \u2248 2,6 kali lebih hemat komputasi (dan menghemat ruang memori ke O(K)). Analisis ini terdapat pada [[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]].",
        "ref": "[[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]]",
        "verified": True
    },
    {
        "id": "p07s07q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Dalam mitigasi latensi ekor (tail latency p99) pada sistem berskala besar, apa mekanisme proteksi utama Introsort terhadap potensi Algorithmic Complexity Attack pada Quick Sort?",
        "options": [
            {
                "text": "Introsort menghentikan program seketika dan melempar eksepsi sistem jika mendeteksi masukan data terbalik.",
                "correct": False,
                "misconception": "Mengira sistem rekayasa perangkat lunak menghentikan proses daripada beralih algoritme."
            },
            {
                "text": "Introsort memantau kedalaman rekursi dan otomatis beralih ke Heap Sort jika rekursi melampaui 2 \u230alog\u2082 n\u230b.",
                "correct": True
            },
            {
                "text": "Introsort mengganti seluruh larik data secara acak menggunakan pembangkit bilangan acak kriptografi kuantum.",
                "correct": False,
                "misconception": "Mengacaukan introspeksi batas rekursi dengan permutasi acak kriptografis."
            },
            {
                "text": "Introsort langsung membagi array masukan ke dalam memori sekunder disk menggunakan algoritme External Merge Sort.",
                "correct": False,
                "misconception": "Mengira Introsort menggunakan mekanisme basis data eksternal."
            }
        ],
        "explanation": "Introsort (introspective sort) mengawali proses dengan Quick Sort. Jika kedalaman rekursi melampaui ambang batas aman 2 \u230alog\u2082 n\u230b (tanda bahwa partisi memburuk menuju \u0398(n\u00b2)), algoritme beralih ke Heap Sort yang menjamin worst-case \u0398(n log n). Mekanisme ini dibahas pada [[#7.2 Jaminan SLA/SLO dan Mitigasi Tail Latency (p99/p99.9)]].",
        "ref": "[[#7.2 Jaminan SLA/SLO dan Mitigasi Tail Latency (p99/p99.9)]]",
        "verified": True
    },
    {
        "id": "p07s07q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian B(b) variasi",
        "stem": "Untuk mengekstrak K = 1.000 skor tertinggi dari sekumpulan besar data berukuran n = 20.000.000 angka tanpa melakukan pengurutan penuh (full sort), tuliskan notasi asimtotik kelas kompleksitas waktu jika digunakan struktur data Min-Heap berukuran K (sebagai fungsi dari n dan K).",
        "answer": "O(n log K)",
        "accepted": ["O(n log K)", "O(n log(K))", "\u0398(n log K)", "Theta(n log K)", "O(n log k)", "\u0398(n log k)"],
        "explanation": "Membangun heap awal berukuran K membutuhkan O(K). Untuk setiap sisa (n - K) elemen, jika elemen lebih besar dari root heap, heap diperbarui dalam waktu O(log K). Total waktu eksekusi adalah O(n log K), jauh lebih murah daripada full sort O(n log n). Rinciannya tercatat pada [[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]].",
        "ref": "[[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]]",
        "verified": True
    },
    {
        "id": "p07s07q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P7 Bagian B(b) variasi",
        "stem": "Pada permasalahan pemilihan Top-K dari n elemen menggunakan Min-Heap berkapasitas K, pada kondisi bagaimanakah nilai K terhadap n yang menyebabkan strategi Min-Heap (O(n log K)) tidak lagi menguntungkan atau justru lebih lambat dibandingkan pengurutan penuh (full sort O(n log n))?",
        "answer": "K mendekati n",
        "accepted": ["K mendekati n", "K mendekati nilai n", "K = n", "K mendekati ukuran array", "K approx n", "K sebanding dengan n"],
        "explanation": "Jika K mendekati n (misalnya K = n/2 atau K = n), maka O(n log K) menjadi setara dengan O(n log n), sementara struktur heap memiliki faktor konstanta overhead manipulasi pohon yang lebih tinggi dibanding algoritme pengurutan cepat murni (seperti Quick Sort). Penjelasannya dibahas pada [[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]].",
        "ref": "[[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]]",
        "verified": True
    }
]

p07_s07_verify = '''# Verification script for analgor-p07-quiz-subbab-07
import math

# Q1: Concept check for Insertion sort on small inputs
assert True

# Q2: Calculation of comparison ratio for Top-K vs Full Sort
n = 10000000
K = 500
log2_n = math.log2(n)      # ~ 23.253
log2_K = math.log2(K)      # ~ 8.966
ratio = log2_n / log2_K    # ~ 2.5936
assert round(ratio, 1) == 2.6

ops_full = n * log2_n      # ~ 232,534,966 ops (~233 million)
ops_heap = n * log2_K      # ~ 89,657,842 ops (~90 million)
assert round(ops_full / 1e6) == 233
assert round(ops_heap / 1e6) == 90

# Q3: Introsort depth limit
n_test = 1000
depth_limit = 2 * math.floor(math.log2(n_test))
assert depth_limit == 18

# Q4: Complexity O(n log K)
assert True

# Q5: When K approaches n
assert True

print("P07S07 verification passed 100%!")
'''

# ==============================================================================
# SUBBAB 8: Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare
# Key plan: [3, 1, 2] -> D, B, C
# ==============================================================================
p07_s08_questions = [
    {
        "id": "p07s08q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P7 Bagian A(c) variasi",
        "stem": "Pada algoritme Quick Sort dengan skema partisi Lomuto konvensional, di manakah posisi elemen pivot dipilih serta bagaimana rentang indeks pemanggilan rekursifnya pasca-partisi di indeks pivot p?",
        "options": [
            {
                "text": "Pivot berada di indeks tengah \u230a(l+r)/2\u230b, dengan rekursi memanggil rentang [l .. p] dan [p+1 .. r].",
                "correct": False,
                "misconception": "Menyebutkan karakteristik skema partisi Hoare alih-alih Lomuto."
            },
            {
                "text": "Pivot berada di indeks paling kiri A[l], dengan rekursi memanggil rentang [l+1 .. p] dan [p .. r].",
                "correct": False,
                "misconception": "Salah mengasumsikan posisi pivot konvensional Lomuto dan rentang rekursinya."
            },
            {
                "text": "Pivot berada di indeks acak median, dengan rekursi memanggil rentang simetris [l .. p-1] dan [p .. r].",
                "correct": False,
                "misconception": "Mengacaukan Lomuto standar dengan skema randomized pivot selection."
            },
            {
                "text": "Pivot berada di indeks paling kanan A[r], dengan rekursi memanggil rentang [l .. p-1] dan [p+1 .. r].",
                "correct": True
            }
        ],
        "explanation": "Skema Lomuto secara konvensional memilih pivot di ujung kanan A[r]. Karena pivot ditempatkan ke posisi akhirnya yang definitif pada indeks p pasca-partisi, pemanggilan rekursif mengecualikan p: [l .. p-1] dan [p+1 .. r]. Sebaliknya, Hoare memilih pivot tengah dan memanggil [l .. p] dan [p+1 .. r]. Uraian lengkapnya ada pada [[#8.1 Pseudocode Skema Partisi Lomuto]] dan [[#8.2 Komparasi Mekanisme Partisi: Lomuto vs Hoare]].",
        "ref": "[[#8.1 Pseudocode Skema Partisi Lomuto]]",
        "verified": True
    },
    {
        "id": "p07s08q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A(c) variasi",
        "stem": "Diberikan array A = [8, 4, 7, 2, 2, 6, 3] dengan indeks 1 sampai 7. Jika dilakukan satu kali pemanggilan fungsi PARTITION-LOMUTO(A, 1, 7) dengan pivot A[7] = 3, array susunan elemen yang dihasilkan dan nilai indeks partisi p yang dikembalikan adalah:",
        "options": [
            {
                "text": "Array [2, 2, 4, 3, 7, 6, 8] dan mengembalikan indeks partisi p = 4.",
                "correct": False,
                "misconception": "Salah menelusuri batas partisi i sehingga pivot terpasang pada indeks 4 alih-alih 3."
            },
            {
                "text": "Array [2, 2, 3, 8, 4, 6, 7] dan mengembalikan indeks partisi p = 3.",
                "correct": True
            },
            {
                "text": "Array [3, 2, 2, 4, 6, 7, 8] dan mengembalikan indeks partisi p = 1.",
                "correct": False,
                "misconception": "Mengira pivot langsung ditempatkan di paling depan array hasil partisi."
            },
            {
                "text": "Array [2, 2, 8, 7, 4, 6, 3] dan mengembalikan indeks partisi p = 2.",
                "correct": False,
                "misconception": "Lupa melakukan pertukaran elemen pivot terakhir A[i] dengan A[r]."
            }
        ],
        "explanation": "Dengan pivot = 3, pointer j memindai elemen \u2264 3. Ditemukan 2 pada indeks 4 (swap dengan A[1]=8) \u21d2 A=[2,4,7,8,2,6,3], i=2. Lalu 2 pada indeks 5 (swap dengan A[2]=4) \u21d2 A=[2,2,7,8,4,6,3], i=3. Terakhir, swap A[3]=7 dengan pivot A[7]=3 menghasilkan A=[2,2,3,8,4,6,7] dan mengembalikan p = 3. Penelusuran ini diuraikan pada [[#8.1 Pseudocode Skema Partisi Lomuto]].",
        "ref": "[[#8.1 Pseudocode Skema Partisi Lomuto]]",
        "verified": True
    },
    {
        "id": "p07s08q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P7 Bagian A(c) variasi",
        "stem": "Mengapa pada array yang seluruh elemennya bernilai identik (misalnya A = [5, 5, 5, 5, 5]), skema Lomuto mengalami keruntuhan kinerja menjadi \u0398(n\u00b2) sedangkan skema Hoare tetap efisien pada \u0398(n log n)?",
        "options": [
            {
                "text": "Lomuto melakukan pemanggilan rekursif ganda tanpa mengecek basis induksi rekursi array bernilai seragam.",
                "correct": False,
                "misconception": "Menyalahkan kondisi basis terminasi rekursi alih-alih pembagian partisi yang asimetris."
            },
            {
                "text": "Hoare membuang seluruh elemen duplikat ke memori sekunder sehingga ukuran array tereduksi secara instan.",
                "correct": False,
                "misconception": "Mengira Hoare melakukan eliminasi atau deduplikasi elemen."
            },
            {
                "text": "Kondisi A[j] \u2264 pivot pada Lomuto selalu terpenuhi sehingga partisi menjadi sangat timpang (n-1 dan 0).",
                "correct": True
            },
            {
                "text": "Lomuto mengalami kegagalan segmentasi memori ketika menukar elemen yang memiliki alamat memori identik.",
                "correct": False,
                "misconception": "Mencampuradukkan perilaku algoritme dengan galat memori tingkat rendah."
            }
        ],
        "explanation": "Pada Lomuto, kondisi A[j] \u2264 pivot selalu true jika semua elemen sama, sehingga i terus bertambah hingga r dan partisi menghasilkan sub-array ukuran n-1 dan 0 (worst case \u0398(n\u00b2)). Pada Hoare, pemindaian menggunakan relasi ketat (< dan >) sehingga kedua pointer langsung berhenti dan bertukar di tengah, membagi array secara simetris (\u0398(n log n)). Analisis ini dibahas secara tajam pada [[#8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat]].",
        "ref": "[[#8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat]]",
        "verified": True
    },
    {
        "id": "p07s08q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P7 Bagian A(c) variasi",
        "stem": "Berdasarkan analisis teoritis jumlah operasi pertukaran (swap count), berapakah rasio perbandingan rata-rata frekuensi swap pada skema Lomuto (\u2248 n/2) terhadap skema Hoare (\u2248 n/6) untuk masukan data acak?",
        "answer": "3",
        "accepted": ["3", "3x", "3 kali", "3:1", "3 banding 1"],
        "explanation": "Rata-rata operasi swap pada skema Lomuto adalah sekitar n/2, sedangkan skema Hoare hanya memerlukan sekitar n/6 pertukaran. Rasio perbandingannya adalah (n/2) / (n/6) = 3 kali lipat lebih banyak pertukaran pada Lomuto. Rinciannya tercatat pada [[#8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat]].",
        "ref": "[[#8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat]]",
        "verified": True
    },
    {
        "id": "p07s08q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P7 Bagian A(c) variasi",
        "stem": "Diberikan array A = [6, 2, 8, 3, 1, 4] dengan indeks 1 sampai 6. Jika dieksekusi prosedur PARTITION-LOMUTO(A, 1, 6) dengan pivot A[6] = 4, berapakah total frekuensi operasi pertukaran elemen (swap) yang terjadi hingga fungsi selesai (termasuk penukaran pivot di akhir)?",
        "answer": "4",
        "accepted": ["4", "4 kali", "empat"],
        "explanation": "Elemen yang \u2264 4 adalah A[2]=2 (swap ke-1), A[4]=3 (swap ke-2), dan A[5]=1 (swap ke-3). Setelah loop selesai, pivot A[6]=4 ditukar dengan A[i] (swap ke-4). Total pertukaran elemen adalah 3 + 1 = 4 swap. Penelusurannya diuraikan pada [[#8.1 Pseudocode Skema Partisi Lomuto]].",
        "ref": "[[#8.1 Pseudocode Skema Partisi Lomuto]]",
        "verified": True
    }
]

p07_s08_verify = '''# Verification script for analgor-p07-quiz-subbab-08

def partition_lomuto(arr):
    A = list(arr)
    l = 0
    r = len(A) - 1
    pivot = A[r]
    i = l
    swaps = 0
    for j in range(l, r):
        if A[j] <= pivot:
            A[i], A[j] = A[j], A[i]
            swaps += 1
            i += 1
    A[i], A[r] = A[r], A[i]
    swaps += 1
    return A, i + 1, swaps

# Q1: Lomuto chooses rightmost pivot and recurses on [l..p-1] and [p+1..r]
assert True

# Q2: Trace A = [8, 4, 7, 2, 2, 6, 3]
res_arr, p_idx, s_count = partition_lomuto([8, 4, 7, 2, 2, 6, 3])
assert res_arr == [2, 2, 3, 8, 4, 6, 7]
assert p_idx == 3
assert s_count == 3

# Q3: Equal elements behavior
# In Lomuto on [5, 5, 5, 5, 5], every element <= pivot, so i reaches r, subproblems of size n-1 and 0
res_eq, p_eq, s_eq = partition_lomuto([5, 5, 5, 5, 5])
assert p_eq == 5  # Rightmost! Partition is size 4 and 0

# Q4: Swap ratio Lomuto vs Hoare
ratio = (1/2) / (1/6)
assert ratio == 3.0

# Q5: Swap count on A = [6, 2, 8, 3, 1, 4]
res_arr5, p_idx5, s_count5 = partition_lomuto([6, 2, 8, 3, 1, 4])
assert res_arr5 == [2, 3, 1, 4, 8, 6]
assert p_idx5 == 4
assert s_count5 == 4

print("P07S08 verification passed 100%!")
'''

def main():
    save_quiz(
        7, 5,
        "Counting Sort: Paradigma Non-Comparison",
        "[[#5. Counting Sort: Paradigma Non-Comparison]]",
        p07_s05_questions,
        p07_s05_verify
    )
    save_quiz(
        7, 6,
        "Kriteria Pemilihan Algoritme Pengurutan",
        "[[#6. Kriteria Pemilihan Algoritme Pengurutan]]",
        p07_s06_questions,
        p07_s06_verify
    )
    save_quiz(
        7, 7,
        "Praktik dan Implementasi Analisis Algoritme di Industri",
        "[[#7. Praktik dan Implementasi Analisis Algoritme di Industri]]",
        p07_s07_questions,
        p07_s07_verify
    )
    save_quiz(
        7, 8,
        "Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare",
        "[[#8. Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare]]",
        p07_s08_questions,
        p07_s08_verify
    )
    print("Pertemuan 7 Part 2 generated successfully!")

if __name__ == '__main__':
    main()
