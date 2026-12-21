import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 1: Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi
# Key Plan: 5_1 -> [0, 3, 1]
# ==============================================================================
p5_s1_questions = [
    {
        "id": "p05s01q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah dua komponen esensial yang wajib ada dalam setiap definisi fungsi rekursif yang benar menurut prinsip ilmu komputer?",
        "options": [
            {
                "text": "Basis rekursi untuk menghentikan pemanggilan berulang dan langkah rekursif yang mereduksi masalah ke ukuran lebih kecil.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Inisialisasi pointer larik dinamis pada memori heap dan alokasi gelung while untuk memproses pembagian data masukan.",
                "correct": False,
                "misconception": "Mengaitkan rekursi dengan alokasi memori heap manual dan gelung while."
            },
            {
                "text": "Klausa try-catch untuk menangani eksepsi runtime dan deklarasi variabel global untuk menyimpan akumulasi hasil akhir.",
                "correct": False,
                "misconception": "Variabel global dan try-catch bukan komponen fundamental algoritme rekursif."
            },
            {
                "text": "Tipe pengembalian fungsi bernilai floating-point dan kondisi terminasi berbasis thread paralel pada arsitektur prosesor.",
                "correct": False,
                "misconception": "Mengaitkan konsep dasar rekursi dengan floating point dan multithreading."
            }
        ],
        "explanation": "Dua komponen wajib dalam rekursi adalah: (1) Basis Rekursi (base case), yaitu kondisi di mana fungsi langsung mengembalikan nilai tanpa memanggil dirinya lagi, dan (2) Langkah Rekursif (recursive step), yaitu pemanggilan diri sendiri dengan argumen yang strictly lebih dekat ke basis (lihat [[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]).",
        "ref": "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
        "verified": True
    },
    {
        "id": "p05s01q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian C no.1",
        "stem": "Variasi LKP P5: Sebuah algoritme rekursif membagi array berukuran n menjadi 4 submasalah berukuran n/4, memanggil dirinya sendiri pada ke-4 bagian tersebut, lalu menggabungkannya dalam waktu linear cn. Manakah formulasi relasi rekurens T(n) yang tepat?",
        "options": [
            {
                "text": "T(n) = 2T(n/4) + cn² kali eksekusi instruksi dasar prosesor.",
                "correct": False,
                "misconception": "Salah jumlah submasalah (2 alih-alih 4) dan salah orde penggabungan."
            },
            {
                "text": "T(n) = T(n - 4) + cn kali eksekusi instruksi dasar prosesor.",
                "correct": False,
                "misconception": "Menyamakan pembagian n/4 dengan pengurangan n - 4 (decrease-by-constant)."
            },
            {
                "text": "T(n) = 4T(n - 1) + c log n kali eksekusi instruksi dasar.",
                "correct": False,
                "misconception": "Mengira ukuran berkurang 1 dan biaya penggabungan logaritmik."
            },
            {
                "text": "T(n) = 4T(n/4) + cn dengan kondisi basis T(1) = c₀ konstan.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Algoritme memecah masalah menjadi 4 bagian berukuran n/4 (menghasilkan 4T(n/4)) dan melakukan pekerjaan penggabungan sebesar cn. Maka relasi rekurensnya adalah T(n) = 4T(n/4) + cn (lihat [[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]).",
        "ref": "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
        "verified": True
    },
    {
        "id": "p05s01q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa sebuah algoritme rekursif tanpa basis rekursi (atau dengan basis yang tidak pernah tercapai) akan berhenti abnormal dengan galat Stack Overflow pada komputer fisik?",
        "options": [
            {
                "text": "Karena prosesor mendeteksi adanya pembagian dengan nol pada saat mengevaluasi kondisi terminasi yang tidak valid.",
                "correct": False,
                "misconception": "Ketiadaan basis bukan pembagian dengan nol."
            },
            {
                "text": "Karena setiap pemanggilan fungsi mengalokasikan stack frame baru di memori call stack hingga batas memori terlampaui.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena memori cache L1 prosesor secara otomatis terkunci untuk mencegah korupsi data pada variabel lokal sistem.",
                "correct": False,
                "misconception": "Cache L1 tidak terkunci otomatis; Stack Overflow terjadi pada call stack sistem operasi."
            },
            {
                "text": "Karena register akumulator CPU mengalami kejenuhan bit aritmetika akibat penambahan nilai variabel yang terus-menerus.",
                "correct": False,
                "misconception": "Masalahnya adalah kehabisan memori call stack, bukan overflow bit register."
            }
        ],
        "explanation": "Setiap kali fungsi dipanggil, sistem operasi mengalokasikan satu stack frame (berisi parameter, variabel lokal, dan return address) pada call stack. Tanpa basis rekursi, pemanggilan terjadi tanpa henti hingga batas alokasi memori stack terlampaui (Stack Overflow) (lihat [[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]).",
        "ref": "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
        "verified": True
    },
    {
        "id": "p05s01q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian C no.1",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 2T(n/2) + 2n dengan basis T(1) = 2. Untuk ukuran masukan n = 4, berapakah nilai eksak dari T(4)?",
        "answer": "24",
        "accepted": ["24", "dua puluh empat"],
        "explanation": "T(1) = 2. T(2) = 2*T(1) + 2(2) = 2(2) + 4 = 8. T(4) = 2*T(2) + 2(4) = 2(8) + 8 = 16 + 8 = 24.",
        "ref": "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
        "verified": True
    },
    {
        "id": "p05s01q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama struktur data memori internal pada sistem operasi yang digunakan untuk menyimpan alamat kembali (return address) dan variabel lokal pada setiap pemanggilan fungsi rekursif!",
        "answer": "Call Stack",
        "accepted": ["Call Stack", "Call stack", "Stack", "CallStack", "Execution stack", "Stack memori"],
        "explanation": "Call stack adalah struktur data tumpukan pada memori yang mengelola rekaman aktivasi (stack frame) setiap pemanggilan fungsi selama program berjalan (lihat [[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]).",
        "ref": "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
        "verified": True
    }
]

p5_s1_verify = """# Verification for P05S01
# Q4: T(n) = 2T(n/2) + 2n, T(1) = 2
def T(n):
    if n == 1:
        return 2
    return 2 * T(n // 2) + 2 * n

assert T(1) == 2
assert T(2) == 8
assert T(4) == 24, f"T(4) expected 24, got {T(4)}"

print("P05S01 verification passed 100%!")
"""

save_quiz(5, 1, "Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi",
          "[[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]",
          p5_s1_questions, p5_s1_verify)

# ==============================================================================
# SUBBAB 2: Tipologi Relasi Rekurens (Recurrence Relations)
# Key Plan: 5_2 -> [0, 2, 1]
# ==============================================================================
p5_s2_questions = [
    {
        "id": "p05s02q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah perbedaan konseptual paling mendasar antara relasi rekurens tipe Divide-and-Conquer dengan tipe Decrease-by-Constant?",
        "options": [
            {
                "text": "Divide-and-Conquer mereduksi ukuran masukan secara fraksional (n/b), sedangkan Decrease-by-Constant mereduksi ukuran dengan pengurangan tetap (n - c).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Divide-and-Conquer selalu membutuhkan alokasi matriks dua dimensi, sedangkan Decrease-by-Constant hanya berjalan pada larik satu dimensi.",
                "correct": False,
                "misconception": "Struktur data matriks tidak menentukan klasifikasi relasi rekurens."
            },
            {
                "text": "Divide-and-Conquer hanya dapat diselesaikan menggunakan loop while, sedangkan Decrease-by-Constant diselesaikan dengan loop for.",
                "correct": False,
                "misconception": "Keduanya adalah fungsi rekursif, bukan sintaks for/while."
            },
            {
                "text": "Divide-and-Conquer selalu menghasilkan kompleksitas faktorial, sedangkan Decrease-by-Constant menghasilkan kompleksitas kuadratik.",
                "correct": False,
                "misconception": "Divide-and-Conquer umumnya berorde polinomial atau n log n, bukan faktorial."
            }
        ],
        "explanation": "Pada Divide-and-Conquer, masalah dibagi menjadi submasalah berukuran n/b (fraksional/geometris). Pada Decrease-by-Constant, ukuran masukan berkurang sebesar nilai tetap konstan n - c (aritmetika) (lihat [[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]).",
        "ref": "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
        "verified": True
    },
    {
        "id": "p05s02q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.1",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 3T(n/2) + n². Manakah identifikasi parameter a, b, dan fungsi biaya lokal f(n) yang benar berdasarkan bentuk standar T(n) = aT(n/b) + f(n)?",
        "options": [
            {
                "text": "Nilai a = 2, nilai b = 3, dan f(n) = n² dengan pertumbuhan submasalah seimbang.",
                "correct": False,
                "misconception": "Terbalik menukar parameter a (jumlah cabang) dan b (faktor pembagi)."
            },
            {
                "text": "Nilai a = 3, nilai b = n², dan f(n) = 2 sebagai koefisien konstanta pembagi.",
                "correct": False,
                "misconception": "Mengacaukan b dengan f(n)."
            },
            {
                "text": "Nilai a = 3, nilai b = 2, dan f(n) = n² sebagai biaya penggabungan non-rekursif.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Nilai a = 1, nilai b = 2, dan f(n) = 3n² setelah mengalikan seluruh koefisien fungsi.",
                "correct": False,
                "misconception": "Mengalikan koefisien cabang ke dalam fungsi biaya f(n)."
            }
        ],
        "explanation": "Dalam relasi standar T(n) = aT(n/b) + f(n), koefisien cabang a adalah 3, pembagi ukuran b adalah 2, dan biaya lokal di luar pemanggilan rekursif adalah f(n) = n² (lihat [[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]).",
        "ref": "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
        "verified": True
    },
    {
        "id": "p05s02q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tinjau rekurensi perhitungan Fibonacci naif: T(n) = T(n - 1) + T(n - 2) + c. Mengapa rekurensi ini menghasilkan kompleksitas eksponensial Θ(2ⁿ) meskipun ukuran masukannya hanya berkurang dengan selisih konstan (Decrease-by-Constant)?",
        "options": [
            {
                "text": "Karena setiap pemanggilan memicu perhitungan bilangan prima yang menuntut iterasi akar kuadrat pada prosesor.",
                "correct": False,
                "misconception": "Fibonacci tidak melibatkan pengujian prima."
            },
            {
                "text": "Karena terjadi percabangan ganda pada setiap level sehingga jumlah pemanggilan berlipat dua secara geometris 2ⁿ.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena sistem operasi gagal mengalokasikan memori virtual sehingga program mengulang iterasi dari awal secara periodik.",
                "correct": False,
                "misconception": "Masalahnya ada pada struktur percabangan pohon rekursi, bukan kegagalan memori virtual OS."
            },
            {
                "text": "Karena konstanta penambahan c bertumbuh kuadratik seiring peningkatan kedalaman level rekurensi.",
                "correct": False,
                "misconception": "Konstanta c tetap bernilai konstan, bukan kuadratik."
            }
        ],
        "explanation": "Meskipun argumen berkurang konstan (n-1 dan n-2), setiap pemanggilan melahirkan dua pemanggilan anak baru. Pohon rekursi memiliki faktor percabangan 2 pada setiap kedalaman n, menghasilkan sekitar 2ⁿ total simpul pemanggilan (kompleksitas eksponensial) (lihat [[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]).",
        "ref": "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
        "verified": True
    },
    {
        "id": "p05s02q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.1",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens Decrease-by-Constant: T(n) = T(n - 1) + 5 dengan basis T(1) = 3. Berapakah nilai eksak dari T(20)?",
        "answer": "98",
        "accepted": ["98", "sembilan puluh delapan"],
        "explanation": "T(n) = T(1) + 5*(n - 1). Untuk n = 20: T(20) = 3 + 5*(19) = 3 + 95 = 98.",
        "ref": "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
        "verified": True
    },
    {
        "id": "p05s02q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tentukan kelas kompleksitas Big-Theta dari relasi rekurens Decrease-by-Factor linier: T(n) = T(n/2) + c dengan basis T(1) = c konstan (seperti pada Binary Search)!",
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
        "explanation": "Setiap langkah membagi n menjadi n/2 dengan biaya konstan c. Jumlah langkah hingga mencapai n = 1 adalah log₂ n. Total waktu adalah c * log₂ n = Θ(log n) (lihat [[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]).",
        "ref": "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
        "verified": True
    }
]

p5_s2_verify = """# Verification for P05S02
# Q4: T(n) = T(n-1) + 5, T(1) = 3
def T_dec(n):
    if n == 1:
        return 3
    return T_dec(n - 1) + 5

assert T_dec(20) == 98, f"T_dec(20) expected 98, got {T_dec(20)}"

print("P05S02 verification passed 100%!")
"""

save_quiz(5, 2, "Tipologi Relasi Rekurens (Recurrence Relations)",
          "[[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]",
          p5_s2_questions, p5_s2_verify)

# ==============================================================================
# SUBBAB 3: Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)
# Key Plan: 5_3 -> [3, 2, 1]
# ==============================================================================
p5_s3_questions = [
    {
        "id": "p05s03q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa penyajian kompleksitas dalam bentuk relasi rekurens seperti T(n) = 2T(n/2) + n belum dianggap sebagai kesimpulan akhir analisis algoritme?",
        "options": [
            {
                "text": "Karena relasi rekurens dilarang oleh aturan penulisan jurnal ilmiah internasional ACM dan IEEE komputer.",
                "correct": False,
                "misconception": "Relasi rekurens tidak dilarang; ini adalah model matematis perantara."
            },
            {
                "text": "Karena rumus rekursif tersebut hanya berlaku jika masukan n berupa bilangan prima yang habis dibagi oleh konstanta pembagi sistem.",
                "correct": False,
                "misconception": "Relasi rekurens berlaku untuk semua ukuran masukan n."
            },
            {
                "text": "Karena bentuk rekursif tidak dapat dijalankan secara langsung oleh kompiler tanpa library matematika tambahan.",
                "correct": False,
                "misconception": "Analisis asimtotik adalah analisis matematis teoritis, bukan eksekusi compiler."
            },
            {
                "text": "Karena T(n) masih didefinisikan secara rekursif terhadap dirinya sendiri, bukan sebagai bentuk tertutup (closed-form) fungsi n.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Relasi rekurens adalah definisi implisit karena T(n) didefinisikan memakai T(n/2). Analisis baru selesai ketika kita mendapatkan bentuk tertutup (closed-form), yaitu rumus eksplisit murni terhadap n yang bebas dari simbol T(...) (lihat [[#3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik]]).",
        "ref": "[[#3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik]]",
        "verified": True
    },
    {
        "id": "p05s03q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.2",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 3T(n/3) + n dengan kondisi basis T(1) = 1 untuk n = 3^k. Bagaimanakah bentuk tertutup eksplisit T(n) dan kelas kompleksitas asimtotiknya?",
        "options": [
            {
                "text": "Bentuk tertutupnya adalah T(n) = n² + n dengan kelas kompleksitas waktu kuadratik Θ(n²).",
                "correct": False,
                "misconception": "Salah menurunkan deret rekurensi menjadi n^2."
            },
            {
                "text": "Bentuk tertutupnya adalah T(n) = 3ⁿ + n dengan kelas kompleksitas waktu eksponensial Θ(3ⁿ).",
                "correct": False,
                "misconception": "Mengacaukan suku n log n dengan fungsi eksponensial 3^n."
            },
            {
                "text": "Bentuk tertutupnya adalah T(n) = n log₃ n + n dengan kelas kompleksitas waktu linieritmik Θ(n log n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Bentuk tertutupnya adalah T(n) = 3n - 2 dengan kelas kompleksitas waktu linier murni Θ(n).",
                "correct": False,
                "misconception": "Lupa mengalikan kedalaman pohon log3 n dengan biaya per level n."
            }
        ],
        "explanation": "Pada setiap level pohon rekursi, total biaya adalah 3^j * (n / 3^j) = n. Karena kedalaman pohon adalah k = log₃ n, total biaya rekursif adalah k * n = n log₃ n. Ditambah biaya daun n * T(1) = n, diperoleh bentuk tertutup T(n) = n log₃ n + n ∈ Θ(n log n) (lihat [[#3.2 Menuju Bentuk Tertutup (Closed-Form Expression)]]).",
        "ref": "[[#3.2 Menuju Bentuk Tertutup (Closed-Form Expression)]]",
        "verified": True
    },
    {
        "id": "p05s03q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah kekeliruan paling umum saat mahasiswa mencoba menyelesaikan relasi rekurens secara intuitif tanpa metode formal?",
        "options": [
            {
                "text": "Menghitung biaya penggabungan f(n) secara berulang-ulang hingga melampaui jumlah total simpul pada pohon komputasi.",
                "correct": False,
                "misconception": "Beban lokal dihitung per simpul, bukan dilipatgandakan sembarangan."
            },
            {
                "text": "Mengabaikan biaya penggabungan f(n) pada simpul internal dan hanya menghitung jumlah simpul daun pada basis rekursi saja.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Mengasumsikan bahwa pohon rekursi selalu memiliki kedalaman tak hingga untuk semua bilangan bulat positif.",
                "correct": False,
                "misconception": "Pohon rekursi selalu berhenti di basis n=1."
            },
            {
                "text": "Mengubah basis rekursi T(1) = 1 menjadi nilai negatif untuk mempermudah eliminasi suku konstanta aljabar.",
                "correct": False,
                "misconception": "T(1) ditentukan oleh algoritme, bukan diubah menjadi negatif."
            }
        ],
        "explanation": "Banyak pemula hanya fokus menghitung jumlah daun T(1) = n^(log_b a) dan lupa mengakumulasikan biaya operasi pemecahan/penggabungan f(n) di setiap level simpul internal. Padahal, pada banyak algoritme (seperti Merge Sort), biaya f(n) justru mendominasi atau setara dengan biaya daun (lihat [[#3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik]]).",
        "ref": "[[#3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik]]",
        "verified": True
    },
    {
        "id": "p05s03q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = T(n - 1) + 2n dengan kondisi basis T(0) = 0. Berapakah nilai eksak dari T(10)?",
        "answer": "110",
        "accepted": ["110", "seratus sepuluh"],
        "explanation": "T(n) = 2*(1 + 2 + ... + n) = 2 * n(n+1)/2 = n(n+1). Untuk n = 10, T(10) = 10 * 11 = 110.",
        "ref": "[[#3.2 Menuju Bentuk Tertutup (Closed-Form Expression)]]",
        "verified": True
    },
    {
        "id": "p05s03q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan istilah matematis untuk formula fungsi T(n) yang tidak lagi memuat ekspresi rekursif terhadap dirinya sendiri dan hanya diekspresikan dalam operasi aljabar variabel n!",
        "answer": "Bentuk tertutup",
        "accepted": [
            "Bentuk tertutup",
            "Closed-form",
            "Closed form",
            "Bentuk eksplisit",
            "Rumus tertutup",
            "Closed form expression"
        ],
        "explanation": "Bentuk tertutup (closed-form expression) adalah ekspresi matematis yang dapat dievaluasi dalam sejumlah operasi berhingga tanpa memerlukan definisi rekursif (lihat [[#3.2 Menuju Bentuk Tertutup (Closed-Form Expression)]]).",
        "ref": "[[#3.2 Menuju Bentuk Tertutup (Closed-Form Expression)]]",
        "verified": True
    }
]

p5_s3_verify = """# Verification for P05S03
# Q2: T(n) = 3T(n/3) + n, T(1) = 1
import math
def T_tri(n):
    if n == 1:
        return 1
    return 3 * T_tri(n // 3) + n

for k in range(1, 5):
    n = 3**k
    expected = n * k + n
    actual = T_tri(n)
    assert actual == expected, f"Q2 mismatch for n={n}: {actual} vs {expected}"

# Q4: T(n) = T(n-1) + 2n, T(0) = 0
def T_sq(n):
    if n == 0:
        return 0
    return T_sq(n - 1) + 2 * n

assert T_sq(10) == 110, f"Q4 expected 110, got {T_sq(10)}"

print("P05S03 verification passed 100%!")
"""

save_quiz(5, 3, "Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)",
          "[[#3. Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)]]",
          p5_s3_questions, p5_s3_verify)

# ==============================================================================
# SUBBAB 4: Metode Pohon Rekursi (Recursion Tree Method)
# Key Plan: 5_4 -> [2, 0, 3]
# ==============================================================================
p5_s4_questions = [
    {
        "id": "p05s04q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Bagaimana total beban komputasi dihitung pada metode pohon rekursi untuk sembarang tingkat kedalaman j?",
        "options": [
            {
                "text": "Membagi total ukuran masukan awal n dengan pangkat dua kedalaman pohon j pada memori register prosesor.",
                "correct": False,
                "misconception": "Beban per level bukan sekadar n dibagi 2^j."
            },
            {
                "text": "Menjumlahkan secara acak biaya simpul daun pada dasar pohon tanpa mempertimbangkan simpul perantara.",
                "correct": False,
                "misconception": "Metode pohon rekursi menjumlahkan biaya level per level secara terstruktur."
            },
            {
                "text": "Mengalikan jumlah simpul pada level j (yaitu aʲ) dengan biaya operasi lokal pada masing-masing simpul (f(n/bʲ)).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Mengalikan kedalaman logaritma j dengan konstanta alokasi stack memori sistem operasi komputer.",
                "correct": False,
                "misconception": "Mengaitkan biaya level pohon rekursi dengan alokasi stack OS."
            }
        ],
        "explanation": "Pada kedalaman j, terdapat aʲ buah simpul anak, dan masing-masing simpul memproses submasalah berukuran n/bʲ sehingga berbiaya f(n/bʲ). Total biaya pada level j adalah aʲ * f(n/bʲ) (lihat [[#4.1 Mekanisme Ekspansi Pohon Rekursi]]).",
        "ref": "[[#4.1 Mekanisme Ekspansi Pohon Rekursi]]",
        "verified": True
    },
    {
        "id": "p05s04q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.3",
        "stem": "Variasi LKP P5: Tinjau relasi rekurens T(n) = 4T(n/2) + n. Pada pohon rekursi, biaya level 0 adalah n, level 1 adalah 2n, dan level j adalah 2ʲn. Di manakah beban komputasi terbesar terakumulasi?",
        "options": [
            {
                "text": "Beban komputasi terbesar terkonsentrasi pada level daun terbawah (leaf-heavy) sehingga kompleksitasnya adalah Θ(n²).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Beban komputasi terbesar terkonsentrasi pada simpul akar teratas (root-heavy) sehingga kompleksitas totalnya adalah Θ(n).",
                "correct": False,
                "misconception": "Karena biaya level bertambah (n, 2n, 4n, ...), pohon ini leaf-heavy, bukan root-heavy."
            },
            {
                "text": "Beban komputasi terdistribusi secara seimbang merata pada setiap level sehingga kompleksitasnya adalah Θ(n log n).",
                "correct": False,
                "misconception": "Distribusi merata hanya terjadi jika biaya tiap level konstan sama."
            },
            {
                "text": "Beban komputasi terakumulasi tepat di tingkat tengah pohon akibat fenomena bottleneck memori cache CPU.",
                "correct": False,
                "misconception": "Menduga akumulasi di tengah pohon tanpa dasar barisan deret."
            }
        ],
        "explanation": "Biaya per level adalah n, 2n, 4n, ..., 2^k * n, yang membentuk deret geometri naik dengan rasio r = 2 > 1. Suku terakhir (level daun) mendominasi seluruh jumlah deret: total simpul daun adalah 4^(log₂ n) = n^(log₂ 4) = n², sehingga T(n) ∈ Θ(n²) (lihat [[#4.3 Tiga Tipologi Distribusi Beban Komputasi]]).",
        "ref": "[[#4.3 Tiga Tipologi Distribusi Beban Komputasi]]",
        "verified": True
    },
    {
        "id": "p05s04q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Dalam pohon rekursi untuk relasi standar T(n) = aT(n/b) + f(n), manakah faktor yang menentukan secara mutlak kedalaman (tinggi) pohon dari akar hingga daun?",
        "options": [
            {
                "text": "Banyaknya cabang pemanggilan anak a, sehingga tinggi pohon selalu sama dengan log_a n.",
                "correct": False,
                "misconception": "Jumlah cabang a menentukan jumlah simpul per level (a^j), bukan kedalaman pohon."
            },
            {
                "text": "Konstanta perkalian biaya f(n) yang dieksekusi pada simpul akar pohon komputasi.",
                "correct": False,
                "misconception": "Fungsi f(n) menentukan biaya per simpul, bukan tinggi pohon."
            },
            {
                "text": "Kapasitas alokasi register 64-bit pada unit logika aritmetika prosesor yang menjalankan program.",
                "correct": False,
                "misconception": "Mengaitkan tinggi pohon rekursi dengan arsitektur register CPU."
            },
            {
                "text": "Faktor pembagi ukuran masukan b, karena pohon berhenti saat n / bʲ = 1 sehingga tingginya adalah log_b n.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Tinggi pohon ditentukan oleh seberapa cepat ukuran masukan n tereduksi hingga mencapai basis n = 1. Pada level j, ukuran masukan adalah n / bʲ. Kondisi basis tercapai saat n / bʲ = 1 ⟺ bʲ = n ⟺ j = log_b n (lihat [[#4.2 Menghitung Tinggi Pohon & Jumlah Daun]]).",
        "ref": "[[#4.2 Menghitung Tinggi Pohon & Jumlah Daun]]",
        "verified": True
    },
    {
        "id": "p05s04q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.1",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 2T(n/4) + n. Jika ukuran masukan awal adalah n = 64, berapakah total biaya penggabungan f(n) pada level 1 dari pohon rekursi tersebut?",
        "answer": "32",
        "accepted": ["32", "tiga puluh dua"],
        "explanation": "Pada level 1, terdapat 2 simpul anak. Masing-masing simpul memproses masukan berukuran n/4 = 64/4 = 16. Total biaya penggabungan pada level 1 adalah 2 * 16 = 32.",
        "ref": "[[#4.1 Mekanisme Ekspansi Pohon Rekursi]]",
        "verified": True
    },
    {
        "id": "p05s04q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Untuk relasi rekurens T(n) = 8T(n/2) + n², berapakah jumlah simpul daun pada dasar pohon rekursi dinyatakan dalam suku n?",
        "answer": "n^3",
        "accepted": ["n^3", "n³", "Θ(n^3)", "Θ(n³)", "n kubik"],
        "explanation": "Jumlah daun pada dasar pohon adalah a^(log_b n) = n^(log_b a). Dengan a = 8 dan b = 2, jumlah daun adalah n^(log₂ 8) = n³ (lihat [[#4.2 Menghitung Tinggi Pohon & Jumlah Daun]]).",
        "ref": "[[#4.2 Menghitung Tinggi Pohon & Jumlah Daun]]",
        "verified": True
    }
]

p5_s4_verify = """# Verification for P05S04
# Q2: T(n) = 4T(n/2) + n -> level j cost is 4^j * (n / 2^j) = 2^j * n
n = 64
c0 = n
c1 = 4 * (n // 2) # 2n
assert c1 == 2 * n, f"Level 1 mismatch: {c1} vs {2*n}"

# Q4: T(n) = 2T(n/4) + n, for n=64, level 1 cost = 2 * (64 / 4) = 32
cost_lvl1 = 2 * (64 // 4)
assert cost_lvl1 == 32, f"Q4 cost expected 32, got {cost_lvl1}"

# Q5: leaves = 8^(log2 n) = n^3
import math
n = 16
leaves = 8 ** int(math.log2(n))
assert leaves == n**3, f"Q5 leaves expected {n**3}, got {leaves}"

print("P05S04 verification passed 100%!")
"""

save_quiz(5, 4, "Metode Pohon Rekursi (Recursion Tree Method)",
          "[[#4. Metode Pohon Rekursi (Recursion Tree Method)]]",
          p5_s4_questions, p5_s4_verify)

# ==============================================================================
# SUBBAB 5: Metode Substitusi & Pembuktian Induksi Matematika
# Key Plan: 5_5 -> [1, 3, 0]
# ==============================================================================
p5_s5_questions = [
    {
        "id": "p05s05q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Mengapa langkah 'menebak bentuk solusi' (guess the solution) menjadi prasyarat mutlak yang tidak dapat dilewati dalam Metode Substitusi?",
        "options": [
            {
                "text": "Karena prosesor komputer tidak dapat menjalankan induksi matematika tanpa adanya inisialisasi tebakan pada memori stack.",
                "correct": False,
                "misconception": "Metode substitusi adalah pembuktian matematis manual, bukan instruksi CPU."
            },
            {
                "text": "Karena induksi matematika hanya berfungsi membuktikan kebenaran suatu hipotesis yang sudah ada, bukan menemukan formula dari awal.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena tebakan tersebut wajib dikonfirmasi melalui eksekusi simulasi Monte Carlo sebelum pembuktian dimulai.",
                "correct": False,
                "misconception": "Simulasi Monte Carlo tidak diperlukan dalam pembuktian induksi formal."
            },
            {
                "text": "Karena notasi Big-O hanya berlaku pada fungsi yang bentuk aljabarnya telah ditebak terlebih dahulu oleh analis.",
                "correct": False,
                "misconception": "Bukan definisi Big-O yang menuntut tebakan, melainkan mekanisme induksi."
            }
        ],
        "explanation": "Induksi matematika adalah perkakas verifikasi hipotesis. Induksi tidak memiliki mekanisme generatif untuk menemukan rumus; analis harus menebak bentuk solusi (misal T(n) ≤ c n log n) lalu menggunakan induksi untuk membuktikan bahwa tebakan tersebut valid untuk semua n (lihat [[#5.1 Empat Langkah Formal Metode Substitusi]]).",
        "ref": "[[#5.1 Empat Langkah Formal Metode Substitusi]]",
        "verified": True
    },
    {
        "id": "p05s05q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Saat membuktikan T(n) = 4T(n/2) + n ≤ c n² dengan substitusi, langkah induksi menghasilkan c n² + n yang gagal membuktikan ≤ c n² karena kelebihan suku +n. Bagaimana teknik penyelesaian standar yang diajarkan di catatan kuliah?",
        "options": [
            {
                "text": "Mengabaikan suku +n karena nilainya mendekati nol saat n menuju tak hingga pada model asimtotik.",
                "correct": False,
                "misconception": "Dalam induksi matematika formal yang ketat, suku +n tidak boleh diabaikan begitu saja."
            },
            {
                "text": "Mengubah relasi rekurens asli dengan membagi semua suku dengan konstanta empat sebelum induksi dilakukan.",
                "correct": False,
                "misconception": "Kita tidak boleh mengubah persamaan rekursif algoritme asli."
            },
            {
                "text": "Menaikkan tebakan batas kompleksitas menjadi fungsi faktorial c n! agar seluruh pertidaksamaannya terpenuhi secara mutlak.",
                "correct": False,
                "misconception": "Menaikkan tebakan menjadi n! menghasilkan batas yang terlalu longgar dan tidak berguna."
            },
            {
                "text": "Memperkuat hipotesis induksi dengan mengurangkan suku berorde lebih rendah pada tebakan: T(n) ≤ c₁ n² - c₂ n.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Teknik memperkuat hipotesis induksi (strengthening the induction hypothesis) dilakukan dengan mengurangkan suku berorde lebih rendah: tebak T(n) ≤ c₁ n² - c₂ n. Saat disubstitusikan, suku negatif akan menyerap suku +n sehingga pertidaksamaan formal terbukti (lihat [[#5.3 Menangani Kegagalan Induksi: Trik Memperkuat Hipotesis]]).",
        "ref": "[[#5.3 Menangani Kegagalan Induksi: Trik Memperkuat Hipotesis]]",
        "verified": True
    },
    {
        "id": "p05s05q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah kesalahan logika paling fatal yang sering dilakukan mahasiswa saat melakukan pembuktian langkah induktif pada Metode Substitusi?",
        "options": [
            {
                "text": "Mengasumsikan bahwa konstanta c boleh bergantung pada ukuran masukan n pada langkah induktif, padahal c wajib konstan tetap.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Memilih konstanta c yang nilainya lebih besar daripada konstanta dasar c₀ pada pengujian basis rekursi program.",
                "correct": False,
                "misconception": "Memilih c yang cukup besar adalah langkah standar dan benar dalam pembuktian batas atas."
            },
            {
                "text": "Membuktikan basis induksi pada beberapa nilai awal n = 2 dan n = 3 selain n = 1 untuk menghindari anomali logaritma.",
                "correct": False,
                "misconception": "Memperluas basis induksi ke n=2 atau n=3 adalah teknik yang valid."
            },
            {
                "text": "Mengganti variabel n menjadi 2^k untuk mempermudah perhitungan pembagian pangkat dua pada pohon komputasi.",
                "correct": False,
                "misconception": "Substitusi variabel n=2^k adalah teknik standar penyederhanaan pembuktian."
            }
        ],
        "explanation": "Dalam definisi Big-O, konstanta c harus bernilai tetap dan independen dari n. Jika dalam langkah pembuktian mahasiswa menyatakan 'pertidaksamaan terpenuhi asalkan c ≥ n', maka pembuktian gugur karena c bukan lagi konstanta melainkan fungsi variabel (lihat [[#5.2 Jebakan Fatal: Mengira Suku Pengurang Boleh Diabaikan]]).",
        "ref": "[[#5.2 Jebakan Fatal: Mengira Suku Pengurang Boleh Diabaikan]]",
        "verified": True
    },
    {
        "id": "p05s05q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian A no.1",
        "stem": "Variasi LKP P5: Pada pembuktian T(n) = 2T(n/2) + 1 ≤ cn - d dengan T(1) = 1, substitusi menghasilkan: 2(c(n/2) - d) + 1 = cn - 2d + 1. Agar bentuk ini ≤ cn - d, pertidaksamaan menuntut -2d + 1 ≤ -d. Berapakah nilai bilangan bulat positif minimum untuk konstanta d?",
        "answer": "1",
        "accepted": ["1", "satu"],
        "explanation": "-2d + 1 ≤ -d ⟺ 1 ≤ d ⟺ d ≥ 1. Jadi nilai bilangan bulat positif minimum untuk d adalah 1.",
        "ref": "[[#5.3 Menangani Kegagalan Induksi: Trik Memperkuat Hipotesis]]",
        "verified": True
    },
    {
        "id": "p05s05q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan dua tahap utama yang wajib dibuktikan dalam struktur formal Induksi Matematika pada Metode Substitusi!",
        "answer": "Basis induksi dan langkah induktif",
        "accepted": [
            "Basis induksi dan langkah induktif",
            "Basis dan langkah induksi",
            "Basis induksi dan hipotesis induksi",
            "Basis dan induksi",
            "Base case dan inductive step"
        ],
        "explanation": "Dua tahap utama induksi matematika adalah: (1) Basis Induksi (membuktikan kebenaran untuk nilai awal n terkecil) dan (2) Langkah Induktif (membuktikan bahwa jika benar untuk ukuran lebih kecil, maka benar untuk ukuran n) (lihat [[#5.1 Empat Langkah Formal Metode Substitusi]]).",
        "ref": "[[#5.1 Empat Langkah Formal Metode Substitusi]]",
        "verified": True
    }
]

p5_s5_verify = """# Verification for P05S05
# Q4: -2d + 1 <= -d <=> d >= 1
d_min = 1
assert -2 * d_min + 1 <= -d_min, "Pertidaksamaan d=1 gagal"

# Check induction for T(n) = 2T(n/2) + 1, T(1) = 1
# T(1) = 1
# T(2) = 3
# T(4) = 7
# T(8) = 15
# T(n) = 2n - 1. If we guess cn - d with c=2, d=1: cn - d = 2n - 1 exact match!
def T_exact(n):
    if n == 1:
        return 1
    return 2 * T_exact(n // 2) + 1

for k in range(1, 6):
    n = 2**k
    assert T_exact(n) == 2*n - 1, f"Mismatch at n={n}"

print("P05S05 verification passed 100%!")
"""

save_quiz(5, 5, "Metode Substitusi & Pembuktian Induksi Matematika",
          "[[#5. Metode Substitusi & Pembuktian Induksi Matematika]]",
          p5_s5_questions, p5_s5_verify)

print("Pertemuan 5 Part 1 generated successfully!")
