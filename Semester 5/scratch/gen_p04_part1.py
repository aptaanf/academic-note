import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 1: Dari Batas Asimtotik Menuju Analisis Kode Riil
# Key Plan: 4_1 -> [1, 0, 3]
# ==============================================================================
p4_s1_questions = [
    {
        "id": "p04s01q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Dalam kerangka analisis algoritme, mengapa seorang perekayasa perangkat lunak perlu menurunkan fungsi matematis T(n) dari kode program riil sebelum menarik kesimpulan batas asimtotik?",
        "options": [
            {
                "text": "Untuk mengukur secara langsung durasi fisik prosesor dalam satuan mikrodetik pada arsitektur perangkat keras tertentu yang digunakan.",
                "correct": False,
                "misconception": "Mengira T(n) mengukur waktu fisik prosesor nyata alih-alih jumlah eksekusi operasi dasar secara matematis."
            },
            {
                "text": "Untuk menghitung frekuensi operasi dasar secara matematis independen dari faktor kompiler, bahasa pemrograman, dan spesifikasi mesin.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Untuk memverifikasi apakah alokasi memori heap sistem bebas dari kebocoran memori (memory leak) selama siklus runtime berlangsung.",
                "correct": False,
                "misconception": "Mencampuradukkan analisis kompleksitas waktu asimtotik dengan pengujian profil memori runtime perangkat lunak."
            },
            {
                "text": "Untuk memastikan bahwa kode program memenuhi kaidah sintaksis terstruktur tanpa adanya percabangan bersyarat yang berulang.",
                "correct": False,
                "misconception": "Mengira analisis algoritme bertujuan memvalidasi kebenaran gaya penulisan kode program."
            }
        ],
        "explanation": "Tujuan penurunan T(n) dari kode riil adalah menghitung frekuensi eksekusi instruksi dasar secara abstrak sehingga analisis performa tidak terdistorsi oleh perbedaan kecepatan CPU, optimasi kompiler, maupun bahasa pemrograman (lihat [[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]).",
        "ref": "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
        "verified": True
    },
    {
        "id": "p04s01q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.1",
        "stem": "Variasi LKP P4: Tinjau potongan kode berikut:\nint i = 1;\nwhile (i <= n) {\n    printf(\"%d\", i);\n    if (i == 7) break;\n    i++;\n}\nBerapakah kompleksitas waktu asimtotik algoritme jika diberikan masukan n = 1.000.000?",
        "options": [
            {
                "text": "Algoritme berjalan dalam kompleksitas Θ(1) karena gelung selalu berhenti tepat setelah 7 iterasi terlepas dari besarnya n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Algoritme berjalan dalam kompleksitas Θ(n) karena batas akhir pada kondisi pengujian perulangan while secara eksplisit tertulis n.",
                "correct": False,
                "misconception": "Hanya melihat batas simbolik n pada while tanpa menganalisis adanya instruksi break yang memutus perulangan lebih awal."
            },
            {
                "text": "Algoritme berjalan dalam kompleksitas Θ(log n) karena operasi break membagi ruang pencarian masukan menjadi dua bagian seimbang.",
                "correct": False,
                "misconception": "Mengklaim kompleksitas logaritmik tanpa dasar relasi pembagian iterasi."
            },
            {
                "text": "Algoritme berjalan dalam kompleksitas Θ(n/7) karena perulangan diputus pada kelipatan tujuh dari ukuran masukan data yang ada.",
                "correct": False,
                "misconception": "Mengira iterasi berjalan proporsional n/7 padahal berhenti mutlak pada i=7."
            }
        ],
        "explanation": "Instruksi break memutus gelung saat i mencapai nilai 7. Karena 7 adalah konstanta independen dari n, eksekusi selalu berhenti dalam tepat 7 langkah konstan terlepas dari apakah n = 1.000 atau n = 1.000.000, sehingga kompleksitasnya adalah Θ(1) (lihat [[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]).",
        "ref": "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
        "verified": True
    },
    {
        "id": "p04s01q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa penghitungan jumlah baris kode fisik (Lines of Code / LOC) merupakan metrik yang menyesatkan dan tidak valid dalam menentukan fungsi kompleksitas T(n)?",
        "options": [
            {
                "text": "Karena setiap baris kode fisik dalam bahasa tingkat tinggi selalu diterjemahkan menjadi tepat satu instruksi mesin assembly pada proses kompilasi.",
                "correct": False,
                "misconception": "Mengira terdapat pemetaan 1-to-1 antara baris kode sumber dengan instruksi assembly."
            },
            {
                "text": "Karena penghitungan LOC hanya berlaku pada paradigma pemrograman fungsional murni dan tidak mendukung model pemrograman berorientasi objek.",
                "correct": False,
                "misconception": "Mengira batasan LOC berkaitan dengan paradigma pemrograman."
            },
            {
                "text": "Karena sistem operasi modern secara otomatis mengeliminasi baris kode yang berulang menggunakan mekanisme alokasi cache thread prosesor.",
                "correct": False,
                "misconception": "Menghubungkan metrik LOC dengan fitur caching sistem operasi."
            },
            {
                "text": "Karena satu baris pernyataan di dalam gelung dapat dieksekusi jutaan kali, sedangkan ratusan baris deklarasi di luar gelung hanya dieksekusi satu kali.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "LOC mengabaikan frekuensi dinamik eksekusi. Satu baris instruksi di dalam gelung for dieksekusi berulang kali seiring pertumbuhan n, sementara banyak baris di luar gelung hanya berjalan konstan O(1) (lihat [[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]).",
        "ref": "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
        "verified": True
    },
    {
        "id": "p04s01q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.2",
        "stem": "Variasi LKP P4: Tinjau perulangan berikut:\nint count = 0;\nfor (int i = 1; i <= n; i *= 3) {\n    count++;\n}\nJika masukan yang diberikan adalah n = 243, berapa kalikah instruksi 'count++' dieksekusi tepatnya?",
        "answer": "6",
        "accepted": ["6", "enam"],
        "explanation": "Variabel i bernilai 1, 3, 9, 27, 81, 243. Karena kondisi adalah i <= n (inklusif), semua 6 nilai tersebut memenuhi syarat eksekusi. Jadi count++ dieksekusi tepat 6 kali (3^0 hingga 3^5 = 243).",
        "ref": "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
        "verified": True
    },
    {
        "id": "p04s01q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama model komputasi teoritis standar di mana memori dianggap larik sel tak hingga dan setiap operasi dasar (akses, hitung, penugasan) diasumsikan membutuhkan waktu konstan 1 unit!",
        "answer": "Model RAM",
        "accepted": ["Model RAM", "RAM", "Random Access Machine", "RAM model"],
        "explanation": "Model RAM (Random Access Machine) adalah model standar dalam analisis algoritme di mana setiap operasi primitif diasumsikan berbiaya waktu konstan dan pengaksesan sembarang lokasi memori membutuhkan waktu seragam (lihat [[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]).",
        "ref": "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
        "verified": True
    }
]

p4_s1_verify = """# Verification for P04S01
# Q2: while (i <= n) { if (i == 7) break; i++; }
steps = 0
n = 1_000_000
i = 1
while i <= n:
    steps += 1
    if i == 7:
        break
    i += 1
assert steps == 7, f"Q2 steps expected 7, got {steps}"

# Q4: i = 1; i <= 243; i *= 3
count = 0
i = 1
while i <= 243:
    count += 1
    i *= 3
assert count == 6, f"Q4 count expected 6, got {count}"

print("P04S01 verification passed 100%!")
"""

save_quiz(4, 1, "Dari Batas Asimtotik Menuju Analisis Kode Riil",
          "[[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]",
          p4_s1_questions, p4_s1_verify)

# ==============================================================================
# SUBBAB 2: Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)
# Key Plan: 4_2 -> [1, 2, 0]
# ==============================================================================
p4_s2_questions = [
    {
        "id": "p04s02q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah urutan empat pertanyaan analitis inti yang wajib dijawab seorang analis sebelum menyusun fungsi T(n) pada algoritme iteratif menurut catatan kuliah?",
        "options": [
            {
                "text": "Berapa baris kodenya, apakah kodenya rekursif, apakah ada pointer memori, dan berapa byte ukuran file binary hasil kompilasinya.",
                "correct": False,
                "misconception": "Fokus pada struktur kode fisik dan biner alih-alih parameter analitis algoritme."
            },
            {
                "text": "Apa parameter ukuran masukan n, apa operasi dasarnya, apakah operasi bergantung susunan input, dan bagaimana formula sigma deretnya.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Berapa thread prosesor yang aktif, apa sistem operasinya, berapa alokasi RAM-nya, dan berapa kecepatan clock CPU pengujiannya.",
                "correct": False,
                "misconception": "Menggunakan parameter arsitektur mesin fisik alih-alih analisis algoritme teoritis."
            },
            {
                "text": "Apakah loop memakai while atau for, apakah variabel bertipe integer, apakah ada fungsi rekursif, dan apakah array terurut menaik.",
                "correct": False,
                "misconception": "Fokus pada sintaks bahasa pemrograman spesifik alih-alih konsep analitis fundamental."
            }
        ],
        "explanation": "Empat pertanyaan analitis inti adalah: (1) Menentukan ukuran masukan n, (2) Mengidentifikasi operasi dasar (basic operation), (3) Memeriksa apakah frekuensi bergantung pada sifat input (kasus terbaik/terburuk/rata-rata), dan (4) Menyusun deret matematika atau sigma untuk menjumlahkan frekuensi eksekusi (lihat [[#2.1 Empat Pertanyaan Inti Analisis Algoritme]]).",
        "ref": "[[#2.1 Empat Pertanyaan Inti Analisis Algoritme]]",
        "verified": True
    },
    {
        "id": "p04s02q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.4",
        "stem": "Variasi LKP P4: Tinjau algoritme pemeriksaan bilangan prima berikut:\nfor (int i = 2; i <= sqrt(n); i++) {\n    if (n % i == 0) return false;\n}\nreturn true;\nBagaimanakah karakteristik ketergantungan operasi dasar algoritme ini terhadap susunan/nilai masukan n?",
        "options": [
            {
                "text": "Frekuensi operasi dasar sama persis untuk seluruh bilangan n karena batas perulangan selalu dihitung tetap hingga akar n tanpa pengecualian.",
                "correct": False,
                "misconception": "Mengabaikan adanya early exit return false saat faktor pembagi ditemukan."
            },
            {
                "text": "Kasus terbaik terjadi saat n adalah bilangan prima karena tidak ada operasi modulus yang menghasilkan nilai sisa bagi nol.",
                "correct": False,
                "misconception": "Terbalik menukar kasus terbaik dan kasus terburuk pada pengujian prima."
            },
            {
                "text": "Operasi dasar bergantung pada masukan: kasus terbaik adalah Θ(1) saat n genap, dan kasus terburuk adalah Θ(√n) saat n bilangan prima.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Operasi dasar selalu membutuhkan kompleksitas waktu Θ(n) pada kasus rata-rata akibat perhitungan fungsi akar kuadrat pada kondisi loop.",
                "correct": False,
                "misconception": "Salah mengira kompleksitas loop akar n menjadi linear n."
            }
        ],
        "explanation": "Jika n genap (misal 100), algoritme langsung berhenti pada iterasi pertama i=2 sehingga best-case Θ(1). Jika n prima, loop berjalan penuh hingga √n kali pemeriksaan sehingga worst-case Θ(√n) (lihat [[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]).",
        "ref": "[[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]",
        "verified": True
    },
    {
        "id": "p04s02q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah kesalahan paling fatal saat menentukan 'operasi dasar' (basic operation) dalam kerangka kerja 7 langkah analisis algoritme iteratif?",
        "options": [
            {
                "text": "Memilih operasi inisialisasi di luar gelung yang hanya dieksekusi satu kali alih-alih operasi di badan gelung yang frekuensinya tumbuh seiring n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Memilih operasi perbandingan elemen di dalam badan gelung terdalam karena operasi perbandingan tersebut berbiaya konstan Θ(1).",
                "correct": False,
                "misconception": "Operasi di gelung terdalam justru kandidat terbaik operasi dasar."
            },
            {
                "text": "Mengabaikan instruksi pencetakan printf pada akhir program yang hanya mencetak satu nilai ringkasan hasil kalkulasi akhir.",
                "correct": False,
                "misconception": "Mengabaikan output tunggal di akhir program adalah tindakan yang benar, bukan kesalahan."
            },
            {
                "text": "Menghitung operasi perkalian aritmetika di dalam perulangan bersarang alih-alih menghitung instruksi deklarasi tipe variabel lokal.",
                "correct": False,
                "misconception": "Menghitung perkalian di dalam gelung bersarang adalah langkah yang benar."
            }
        ],
        "explanation": "Operasi dasar haruslah instruksi yang memberikan kontribusi terbesar terhadap total waktu eksekusi, biasanya berada pada gelung terdalam. Memilih inisialisasi di luar gelung (yang hanya dieksekusi 1 kali konstan) akan menghasilkan analisis yang sama sekali tidak menggambarkan laju pertumbuhan algoritme (lihat [[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]).",
        "ref": "[[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]",
        "verified": True
    },
    {
        "id": "p04s02q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.4",
        "stem": "Variasi LKP P4: Tinjau gelung pencari pembagi berikut:\nint count = 0;\nfor (int i = 1; i <= sqrt(n); i++) {\n    count++;\n}\nJika masukan yang diberikan adalah n = 10.000, berapa kalikah instruksi 'count++' dieksekusi tepatnya?",
        "answer": "100",
        "accepted": ["100", "seratus"],
        "explanation": "sqrt(10000) = 100. Loop berjalan dari i = 1 hingga 100 inklusif (1, 2, ..., 100), sehingga count++ dieksekusi tepat 100 kali.",
        "ref": "[[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]",
        "verified": True
    },
    {
        "id": "p04s02q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama langkah ketujuh (langkah terakhir) dalam Seven-Step Framework analisis algoritme iteratif menurut catatan kuliah!",
        "answer": "Menentukan kelas efisiensi asimtotik",
        "accepted": [
            "Menentukan kelas efisiensi asimtotik",
            "Menentukan kelas efisiensi",
            "Menyimpulkan kompleksitas asimtotik",
            "Menentukan kelas asimtotik",
            "Menentukan ordo pertumbuhan",
            "Menentukan notasi asimtotik"
        ],
        "explanation": "Langkah ketujuh (terakhir) dalam Seven-Step Framework adalah menentukan kelas efisiensi asimtotik (Big-Theta, Big-O, atau Big-Omega) dari fungsi T(n) yang telah disederhanakan (lihat [[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]).",
        "ref": "[[#2.2 Tujuh Langkah Terstruktur Menganalisis Algoritme Non-Rekursif]]",
        "verified": True
    }
]

p4_s2_verify = """# Verification for P04S02
import math
# Q2: prime test best vs worst
def is_prime(n):
    steps = 0
    for i in range(2, int(math.isqrt(n)) + 1):
        steps += 1
        if n % i == 0:
            return False, steps
    return True, steps

# Best case n=100 (even)
_, steps_best = is_prime(100)
assert steps_best == 1, f"Best case expected 1, got {steps_best}"

# Worst case n=101 (prime, isqrt(101) = 10)
_, steps_worst = is_prime(101)
assert steps_worst == 9, f"Worst case expected 9 (from 2 to 10), got {steps_worst}"

# Q4: count steps for n = 10000
count = 0
n = 10000
for i in range(1, int(math.isqrt(n)) + 1):
    count += 1
assert count == 100, f"Q4 count expected 100, got {count}"

print("P04S02 verification passed 100%!")
"""

save_quiz(4, 2, "Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)",
          "[[#2. Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)]]",
          p4_s2_questions, p4_s2_verify)

# ==============================================================================
# SUBBAB 3: Analisis Struktur Gelung Tunggal (Single Loop Analysis)
# Key Plan: 4_3 -> [2, 3, 1]
# ==============================================================================
p4_s3_questions = [
    {
        "id": "p04s03q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Bagaimana karakteristik kompleksitas waktu dari sebuah algoritme yang sama sekali tidak memiliki struktur gelung (misal hanya operasi penugasan dan pertukaran variabel)?",
        "options": [
            {
                "text": "Kompleksitas waktunya selalu bernilai nol detik karena tidak ada instruksi perulangan yang diproses pada unit logika aritmetika prosesor.",
                "correct": False,
                "misconception": "Mengira algoritme tanpa gelung memiliki runtime nol."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(n) karena prosesor tetap harus membaca seluruh ukuran masukan n ke dalam register memori kerja.",
                "correct": False,
                "misconception": "Mencampuradukkan ukuran input dengan jumlah eksekusi instruksi."
            },
            {
                "text": "Kompleksitas waktunya adalah Θ(1) karena jumlah instruksi yang dieksekusi selalu konstan terlepas dari apakah n = 10 atau n = 10⁹.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kompleksitas waktunya adalah O(log n) karena eksekusi sekuensial memotong waktu proses menjadi fraksi logaritmik secara otomatis.",
                "correct": False,
                "misconception": "Mengaitkan struktur sekuensial dengan kompleksitas logaritmik tanpa dasar."
            }
        ],
        "explanation": "Algoritme tanpa gelung hanya mengeksekusi sejumlah instruksi tetap (primitif) yang biayanya konstan c, sehingga waktu eksekusinya tidak bertumbuh seiring n dan berada di kelas Θ(1) (lihat [[#3.1 Algoritme Tanpa Gelung: Kompleksitas Waktu Konstan $\\Theta(1)$]]).",
        "ref": "[[#3.1 Algoritme Tanpa Gelung: Kompleksitas Waktu Konstan $\\Theta(1)$]]",
        "verified": True
    },
    {
        "id": "p04s03q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.6",
        "stem": "Variasi LKP P4: Tinjau gelung tunggal berikut:\nfor (int i = 0; i < 6*n; i += 3) {\n    sum += A[i];\n}\nBerapakah total frekuensi eksekusi operasi 'sum += A[i]' dan kelas kompleksitasnya?",
        "options": [
            {
                "text": "T(n) = 6n kali eksekusi, dengan kelas kompleksitas Θ(n²) karena batas perulangan mengandung perkalian koefisien dengan masukan n.",
                "correct": False,
                "misconception": "Mengira faktor perkalian 6*n menghasilkan n^2 dan lupa membagi dengan langkah step 3."
            },
            {
                "text": "T(n) = 3n kali eksekusi, dengan kelas kompleksitas Θ(n log n) akibat efek lompatan indeks perulangan sebesar tiga langkah.",
                "correct": False,
                "misconception": "Mengira lompatan aritmetika += 3 menghasilkan kompleksitas n log n."
            },
            {
                "text": "T(n) = 18n kali eksekusi, dengan kelas kompleksitas Θ(n) karena mengalikan batas atas 6n dengan langkah pertambahan perulangan 3.",
                "correct": False,
                "misconception": "Mengalikan batas atas dengan step alih-alih membaginya."
            },
            {
                "text": "T(n) = 2n kali eksekusi, dengan kelas kompleksitas Θ(n) karena indeks melompat dengan langkah 3 konstan hingga batas 6n.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Iterasi berjalan dari 0 dengan pertambahan 3 hingga sebelum 6n. Jumlah iterasi adalah 6n / 3 = 2n kali. Karena laju pertumbuhannya linier terhadap n, kompleksitasnya adalah Θ(n) (lihat [[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]).",
        "ref": "[[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]",
        "verified": True
    },
    {
        "id": "p04s03q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tinjau gelung tunggal dengan decrement: 'for (int i = n; i > 0; i -= 4)'. Manakah miskonsepsi yang paling sering terjadi saat menganalisis kompleksitas gelung ini?",
        "options": [
            {
                "text": "Mahasiswa mengira batas i > 0 menyebabkan gelung menjadi tak hingga karena variabel i tidak pernah mencapai nilai negatif.",
                "correct": False,
                "misconception": "Kondisi loop berhenti saat i <= 0, bukan tak hingga."
            },
            {
                "text": "Mahasiswa mengira pengurangan i -= 4 menghasilkan kompleksitas logaritmik Θ(log n), padahal pengurangan aritmetika tetap menghasilkan Θ(n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Mahasiswa mengira gelung tersebut berjalan dalam waktu kuadratik Θ(n²) karena dimulai dari nilai tertinggi masukan n.",
                "correct": False,
                "misconception": "Memulai dari n tidak menyebabkan kompleksitas kuadratik."
            },
            {
                "text": "Mahasiswa mengira pembagian 4 membatalkan pengaruh n sehingga kompleksitasnya berubah menjadi konstan Θ(1) secara mutlak.",
                "correct": False,
                "misconception": "Langkah -4 tidak membatalkan n menjadi konstan."
            }
        ],
        "explanation": "Pemula sering menyamakan decrement i -= 4 dengan pembagian i /= 4. Pengurangan i -= 4 adalah deret aritmetika berjarak 4 yang membutuhkan n/4 iterasi (tetap linier Θ(n)). Hanya pembagian (misal i /= 4) yang menghasilkan kompleksitas logaritmik Θ(log n) (lihat [[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]).",
        "ref": "[[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]",
        "verified": True
    },
    {
        "id": "p04s03q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian A no.6",
        "stem": "Variasi LKP P4: Tinjau potongan kode berikut:\nint total = 0;\nfor (int i = 0; i < 4*n; i += 4) {\n    total += i;\n}\nJika diberikan ukuran masukan n = 45, berapakah jumlah tepat eksekusi pernyataan 'total += i'?",
        "answer": "45",
        "accepted": ["45", "empat puluh lima"],
        "explanation": "Batas atas adalah 4*n = 4*45 = 180. Indeks berjalan dari 0 dengan penambahan 4: 0, 4, 8, ..., 176. Jumlah eksekusi tepat adalah 180 / 4 = 45 kali.",
        "ref": "[[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]",
        "verified": True
    },
    {
        "id": "p04s03q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebuah gelung tunggal berulang n kali ('for i = 0 to n-1'). Di dalam setiap iterasinya, gelung tersebut memanggil algoritme Binary Search pada array berukuran n. Tentukan kelas kompleksitas Big-Theta total dari algoritme ini!",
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
        "explanation": "Gelung luar berjalan n kali dan setiap putarannya mengeksekusi operasi berbiaya Θ(log n). Berdasarkan aturan perkalian sederhana, total waktu eksekusi adalah n * Θ(log n) = Θ(n log n) (lihat [[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]).",
        "ref": "[[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu $\\Theta(n)$]]",
        "verified": True
    }
]

p4_s3_verify = """# Verification for P04S03
# Q2: 6n step 3 -> 2n
n = 50
steps = sum(1 for i in range(0, 6*n, 3))
assert steps == 2*n, f"Q2 steps expected {2*n}, got {steps}"

# Q4: 4n step 4 for n=45 -> 45
n = 45
steps = sum(1 for i in range(0, 4*n, 4))
assert steps == 45, f"Q4 steps expected 45, got {steps}"

print("P04S03 verification passed 100%!")
"""

save_quiz(4, 3, "Analisis Struktur Gelung Tunggal (Single Loop Analysis)",
          "[[#3. Analisis Struktur Gelung Tunggal (Single Loop Analysis)]]",
          p4_s3_questions, p4_s3_verify)

# ==============================================================================
# SUBBAB 5: Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)
# Key Plan: 4_5 -> [3, 0, 2]
# ==============================================================================
p4_s5_questions = [
    {
        "id": "p04s05q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa prinsip perkalian (MULTIPLY) gagal diterapkan secara langsung pada gelung bersarang dengan pola 'for i = 1 to n' dan 'for j = 1 to i'?",
        "options": [
            {
                "text": "Karena kedua gelung menggunakan variabel bertipe integer sehingga memori stack prosesor mengalami overflow pada indeks i.",
                "correct": False,
                "misconception": "Mengaitkan kegagalan analisis matematis dengan batas tipe data integer prosesor."
            },
            {
                "text": "Karena indeks gelung luar bertambah secara eksponensial sehingga membatalkan struktur pengulangan sekuensial yang ada.",
                "correct": False,
                "misconception": "Indeks luar bertambah secara aritmetika +1, bukan eksponensial."
            },
            {
                "text": "Karena kompiler secara otomatis mengubah gelung dependen menjadi gelung sekuensial melalui optimasi loop unrolling.",
                "correct": False,
                "misconception": "Optimasi loop unrolling kompiler tidak mengubah relasi matematika dasar antar-gelung."
            },
            {
                "text": "Karena batas iterasi gelung dalam berubah-ubah mengikuti nilai i, sehingga total frekuensi harus dihitung dengan deret sigma ∑ i.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Aturan perkalian menuntut batas gelung dalam konstan dan independen dari variabel gelung luar. Pada gelung dependen di mana j berjalan hingga i, banyaknya iterasi gelung dalam bertambah pada setiap putaran i (1, 2, ..., n) sehingga harus diakumulasikan sebagai deret sigma (lihat [[#5.1 Gelung Bersarang Dependen: Batas Iterasi Mengikuti Variabel Luar]]).",
        "ref": "[[#5.1 Gelung Bersarang Dependen: Batas Iterasi Mengikuti Variabel Luar]]",
        "verified": True
    },
    {
        "id": "p04s05q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.4",
        "stem": "Variasi LKP P4: Tinjau kode berikut:\nint sum = 0;\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i; j++) {\n        sum += j;\n    }\n}\nBerapakah total frekuensi eksekusi pernyataan 'sum += j' dinyatakan secara aljabar eksak T(n)?",
        "options": [
            {
                "text": "T(n) = n(n + 1)/2 = 0,5n² + 0,5n kali eksekusi instruksi dasar pada badan gelung.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "T(n) = n(n - 1)/2 = 0,5n² - 0,5n kali eksekusi instruksi dasar pada badan gelung.",
                "correct": False,
                "misconception": "Menggunakan batas atas n-1 alih-alih n (kesalahan off-by-one pada rumus deret)."
            },
            {
                "text": "T(n) = n² kali eksekusi instruksi dasar pada badan gelung akibat perkalian langsung batas luar dan dalam.",
                "correct": False,
                "misconception": "Salah menerapkan prinsip MULTIPLY langsung n * n tanpa menyadari ketergantungan gelung dalam pada i."
            },
            {
                "text": "T(n) = n(n + 1)(2n + 1)/6 kali eksekusi instruksi dasar pada badan gelung.",
                "correct": False,
                "misconception": "Menggunakan rumus jumlah kuadrat deret alih-alih deret aritmetika linier."
            }
        ],
        "explanation": "Untuk setiap i dari 1 hingga n, gelung dalam berulang i kali. Total frekuensinya adalah deret aritmetika: ∑_{i=1}^n i = 1 + 2 + ... + n = n(n+1)/2 = 0,5n² + 0,5n (lihat [[#5.2 Formulasi Deret Aritmetika (Notasi Sigma)]]).",
        "ref": "[[#5.2 Formulasi Deret Aritmetika (Notasi Sigma)]]",
        "verified": True
    },
    {
        "id": "p04s05q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Saat menghitung total frekuensi untuk gelung 'for i = 0 to n-1' dan 'for j = 0 to i-1', manakah kekeliruan off-by-one yang paling umum terjadi pada mahasiswa?",
        "options": [
            {
                "text": "Mengira bahwa gelung tersebut sama sekali tidak pernah mengeksekusi badan perulangan untuk semua nilai n positif.",
                "correct": False,
                "misconception": "Badan loop jelas dieksekusi mulai dari i=1."
            },
            {
                "text": "Menyimpulkan kompleksitas akhir menjadi Θ(n³) karena mengira deret sigma otomatis menaikkan derajat polinomial sebanyak dua.",
                "correct": False,
                "misconception": "Deret sigma berorde linier menghasilkan polinomial kuadratik n^2, bukan kubik n^3."
            },
            {
                "text": "Menggunakan rumus n(n+1)/2 alih-alih n(n-1)/2 karena lupa bahwa batas atas deretnya adalah n-1, bukan n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Mengasumsikan bahwa perulangan luar berhenti saat nilai i bernilai n/2 akibat pembagian bulat pada bahasa C.",
                "correct": False,
                "misconception": "Loop for tidak melakukan pembagian n/2."
            }
        ],
        "explanation": "Pada batas i dari 0 to n-1 dengan j dari 0 to i-1, saat i=0 badan perulangan berjalan 0 kali, saat i=1 berjalan 1 kali, ..., hingga i=n-1 berjalan n-1 kali. Totalnya adalah ∑_{k=0}^{n-1} k = (n-1)n/2 = (n² - n)/2. Mahasiswa sering lupa bahwa batas atasnya adalah n-1 dan keliru memakai n(n+1)/2 (lihat [[#5.3 Analisis Variasi Batas: Eksklusi Batas & Jebakan Off-by-One]]).",
        "ref": "[[#5.3 Analisis Variasi Batas: Eksklusi Batas & Jebakan Off-by-One]]",
        "verified": True
    },
    {
        "id": "p04s05q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P4 Bagian B no.4",
        "stem": "Variasi LKP P4: Tinjau potongan kode berikut:\nint count = 0;\nfor (int i = 1; i <= n; i++) {\n    for (int j = i; j <= n; j++) {\n        count++;\n    }\n}\nJika masukan yang diberikan bernilai n = 15, berapakah nilai akhir variabel 'count'?",
        "answer": "120",
        "accepted": ["120", "seratus dua puluh"],
        "explanation": "Saat i=1, j berjalan 1..15 (15 kali). Saat i=2, j berjalan 2..15 (14 kali). ..., Saat i=15, j berjalan 15..15 (1 kali). Total iterasi adalah 15 + 14 + ... + 1 = 15*(16)/2 = 120.",
        "ref": "[[#5.2 Formulasi Deret Aritmetika (Notasi Sigma)]]",
        "verified": True
    },
    {
        "id": "p04s05q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tentukan kelas kompleksitas Big-Theta dari gelung bersarang dependen dengan struktur:\nfor (int i = 1; i <= n; i++) {\n    for (int j = 1; j <= i*i; j++) {\n        op(); // O(1)\n    }\n}",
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
        "explanation": "Total frekuensi eksekusi adalah ∑_{i=1}^n i² = n(n+1)(2n+1)/6 = (2n³ + 3n² + n)/6. Suku dominannya adalah n³, sehingga kompleksitasnya adalah Θ(n³) (lihat [[#5.2 Formulasi Deret Aritmetika (Notasi Sigma)]]).",
        "ref": "[[#5.2 Formulasi Deret Aritmetika (Notasi Sigma)]]",
        "verified": True
    }
]

p4_s5_verify = """# Verification for P04S5
# Q2: sum for i=1..n, j=1..i
n = 20
total = sum(i for i in range(1, n + 1))
formula = n * (n + 1) // 2
assert total == formula, f"Q2 formula mismatch: {total} vs {formula}"

# Q4: for i=1..15, j=i..15
n = 15
count = 0
for i in range(1, n + 1):
    for j in range(i, n + 1):
        count += 1
assert count == 120, f"Q4 count expected 120, got {count}"

# Q5: sum of squares
n = 10
total_sq = sum(i**2 for i in range(1, n + 1))
formula_sq = n * (n + 1) * (2*n + 1) // 6
assert total_sq == formula_sq, f"Q5 formula mismatch: {total_sq} vs {formula_sq}"

print("P04S05 verification passed 100%!")
"""

save_quiz(4, 5, "Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)",
          "[[#5. Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)]]",
          p4_s5_questions, p4_s5_verify)

print("Pertemuan 4 Part 1 generated successfully!")
