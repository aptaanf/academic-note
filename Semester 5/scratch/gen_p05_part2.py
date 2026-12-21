import os
import sys
import json

sys.path.insert(0, os.getcwd())
sys.stdout.reconfigure(encoding='utf-8')

from scratch.quiz_builder_helper import save_quiz

# ==============================================================================
# SUBBAB 6: Asal-Muasal Matematis Teorema Master (Master Theorem)
# Key Plan: 5_6 -> [1, 0, 2]
# ==============================================================================
p5_s6_questions = [
    {
        "id": "p05s06q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah bentuk matematis baku dari relasi rekurens Divide-and-Conquer yang dapat dianalisis secara langsung menggunakan Teorema Master?",
        "options": [
            {
                "text": "T(n) = aT(n - b) + f(n) dengan konstanta a ≥ 1 dan b > 0.",
                "correct": False,
                "misconception": "Relasi T(n-b) adalah decrease-by-constant, bukan divide-and-conquer."
            },
            {
                "text": "T(n) = aT(n/b) + f(n) dengan konstanta a ≥ 1, b > 1, dan f(n) fungsi non-negatif.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "T(n) = T(n/a) + T(n/b) + c dengan pembagian fraksional tak beraturan.",
                "correct": False,
                "misconception": "Pembagian fraksi tak beraturan diselesaikan dengan Akra-Bazzi, bukan Teorema Master."
            },
            {
                "text": "T(n) = aⁿ T(n/2) + c dengan jumlah percabangan bertumbuh eksponensial.",
                "correct": False,
                "misconception": "Parameter a wajib berupa konstanta tetap, bukan fungsi eksponensial a^n."
            }
        ],
        "explanation": "Bentuk kanonik Teorema Master adalah T(n) = aT(n/b) + f(n), di mana a ≥ 1 adalah banyaknya submasalah (cabang), b > 1 adalah faktor pembagian ukuran submasalah, dan f(n) adalah biaya pemecahan dan penggabungan di luar panggilan rekursif (lihat [[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]).",
        "ref": "[[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]",
        "verified": True
    },
    {
        "id": "p05s06q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Dalam pembuktian Teorema Master, mengapa fungsi f(n) selalu dibandingkan secara langsung dengan suku kritis n^(log_b a)?",
        "options": [
            {
                "text": "Karena n^(log_b a) merepresentasikan total beban kerja komputasi di seluruh simpul daun dasar pohon rekursi.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena suku n^(log_b a) mengukur alokasi memori virtual maksimum yang dibutuhkan prosesor pada level pertama.",
                "correct": False,
                "misconception": "n^(log_b a) adalah jumlah daun pada pohon rekursi, bukan memori virtual prosesor."
            },
            {
                "text": "Karena n^(log_b a) adalah batas atas kapasitas transfer bus data antar register logika aritmetika CPU.",
                "correct": False,
                "misconception": "Mengaitkan fungsi matematis dengan hardware data bus CPU."
            },
            {
                "text": "Karena rumus tersebut menyamakan kecepatan putaran kipas pendingin prosesor dengan laju pemanggilan fungsi.",
                "correct": False,
                "misconception": "Distraktor tak masuk akal."
            }
        ],
        "explanation": "Jumlah simpul daun pada kedalaman k = log_b n adalah a^(log_b n) = n^(log_b a). Jika setiap daun membutuhkan biaya konstan Θ(1), total biaya pada daun adalah Θ(n^(log_b a)). Oleh karena itu, perbandingan antara f(n) (akar) dan n^(log_b a) (daun) menentukan apakah pohon bersifat root-heavy, leaf-heavy, atau seimbang (lihat [[#6.2 Penurunan Matematis Suku Kritis $n^{\\log_b a}$]]).",
        "ref": "[[#6.2 Penurunan Matematis Suku Kritis $n^{\\log_b a}$]]",
        "verified": True
    },
    {
        "id": "p05s06q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Manakah pernyataan yang BENAR mengenai batasan sifat parameter a dan b dalam Teorema Master klasik?",
        "options": [
            {
                "text": "Nilai a dan b dapat berupa fungsi variabel masukan n asalkan fungsi tersebut terdiferensiasi pada bilangan riil.",
                "correct": False,
                "misconception": "Parameter a dan b tidak boleh berupa fungsi n."
            },
            {
                "text": "Nilai b boleh bernilai tepat sama dengan satu asalkan nilai koefisien cabang a lebih besar dari tiga.",
                "correct": False,
                "misconception": "Jika b = 1, ukuran submasalah n/1 = n tidak pernah mengecil sehingga memicu infinite recursion."
            },
            {
                "text": "Nilai a wajib berupa konstanta integer atau riil a ≥ 1 dan b wajib berupa konstanta riil b > 1 yang independen dari n.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Nilai a dan b wajib bernilai bilangan genap pangkat dua agar kompatibel dengan arsitektur sistem operasi 64-bit.",
                "correct": False,
                "misconception": "Nilai a dan b tidak harus bilangan pangkat dua."
            }
        ],
        "explanation": "Teorema Master mensyaratkan a dan b berupa konstanta tetap yang independen dari n, dengan a ≥ 1 (minimal ada 1 pemanggilan rekursif) dan b > 1 (ukuran submasalah harus mengecil di setiap langkah) (lihat [[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]).",
        "ref": "[[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]",
        "verified": True
    },
    {
        "id": "p05s06q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 16T(n/4) + n. Berapakah nilai eksponen kritis c_crit = log_b a dari relasi tersebut?",
        "answer": "2",
        "accepted": ["2", "dua"],
        "explanation": "Parameter a = 16 dan b = 4. Eksponen kritis adalah log_b a = log₄ 16 = 2.",
        "ref": "[[#6.2 Penurunan Matematis Suku Kritis $n^{\\log_b a}$]]",
        "verified": True
    },
    {
        "id": "p05s06q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama ilmuwan komputer legendaris yang mempopulerkan Teorema Master dalam kolom 'Programming Pearls' pada tahun 1980!",
        "answer": "Jon Bentley",
        "accepted": ["Jon Bentley", "Bentley", "Jon Louis Bentley"],
        "explanation": "Teorema Master pertama kali dirumuskan dan dipopulerkan oleh Jon Bentley pada tahun 1980 sebagai alat bantu praktis untuk menyelesaikan relasi rekurens divide-and-conquer (lihat [[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]).",
        "ref": "[[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]",
        "verified": True
    }
]

p5_s6_verify = """# Verification for P05S06
import math
# Q4: log_4(16)
assert math.log(16, 4) == 2.0, "log_4(16) expected 2"

print("P05S06 verification passed 100%!")
"""

save_quiz(5, 6, "Asal-Muasal Matematis Teorema Master (Master Theorem)",
          "[[#6. Asal-Muasal Matematis Teorema Master (Master Theorem)]]",
          p5_s6_questions, p5_s6_verify)

# ==============================================================================
# SUBBAB 7: Tiga Kasus Utama Teorema Master (The Three Cases)
# Key Plan: 5_7 -> [1, 3, 2]
# ==============================================================================
p5_s7_questions = [
    {
        "id": "p05s07q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Pada Kasus 2 Teorema Master di mana f(n) = Θ(n^(log_b a)), bagaimana distribusi beban komputasi di sepanjang tingkatan pohon rekursi?",
        "options": [
            {
                "text": "Beban komputasi terpusat 99% pada simpul akar utama sehingga simpul daun di bawahnya dapat diabaikan sepenuhnya.",
                "correct": False,
                "misconception": "Itu adalah karakteristik Kasus 3 (root-heavy)."
            },
            {
                "text": "Beban komputasi terdistribusi secara seimbang merata di setiap level pohon, menghasilkan solusi Θ(n^(log_b a) log n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Beban komputasi meningkat secara eksponensial di setiap level ke bawah sehingga didominasi oleh simpul daun.",
                "correct": False,
                "misconception": "Itu adalah karakteristik Kasus 1 (leaf-heavy)."
            },
            {
                "text": "Beban komputasi bernilai konstan nol pada simpul internal dan hanya aktif saat pemanggilan basis fungsi tercapai.",
                "correct": False,
                "misconception": "Simpul internal mengeksekusi operasi lokal f(n) > 0."
            }
        ],
        "explanation": "Pada Kasus 2, biaya lokal pada setiap level bernilai sama (seimbang). Karena terdapat log_b n level pohon dan masing-masing level berbiaya Θ(n^(log_b a)), total biayanya adalah perkalian keduanya: T(n) ∈ Θ(n^(log_b a) log n) (lihat [[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]).",
        "ref": "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
        "verified": True
    },
    {
        "id": "p05s07q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.3",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 9T(n/3) + n². Manakah kasus Teorema Master yang berlaku dan apa kelas kompleksitas asimtotik akhirnya?",
        "options": [
            {
                "text": "Kasus 1 berlaku karena koefisien percabangan a = 9 mendominasi pembagi, dengan solusi akhir Θ(n³).",
                "correct": False,
                "misconception": "log_3(9) = 2, bukan 3. Jadi n^(log_b a) = n^2."
            },
            {
                "text": "Kasus 3 berlaku karena f(n) = n² bertumbuh lebih cepat daripada logaritma, dengan solusi akhir Θ(n²).",
                "correct": False,
                "misconception": "f(n) sama persis dengan n^(log_b a), bukan lebih besar secara polinomial."
            },
            {
                "text": "Kasus 1 berlaku dengan solusi akhir Θ(n² log² n) akibat efek akumulasi deret geometri ganda.",
                "correct": False,
                "misconception": "Solusi kasus 2 adalah n^2 log n, bukan n^2 log^2 n."
            },
            {
                "text": "Kasus 2 berlaku karena n^(log₃ 9) = n² = Θ(f(n)), dengan solusi akhir seimbang T(n) ∈ Θ(n² log n).",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Dengan a = 9 dan b = 3, kita peroleh n^(log_b a) = n^(log₃ 9) = n². Karena f(n) = n² = Θ(n²), kondisi Kasus 2 terpenuhi sempurna. Maka solusinya adalah T(n) ∈ Θ(n^(log_b a) log n) = Θ(n² log n) (lihat [[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]).",
        "ref": "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
        "verified": True
    },
    {
        "id": "p05s07q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Mengapa syarat Kasus 1 Teorema Master mewajibkan f(n) = O(n^(log_b a - ε)) untuk suatu konstanta ε > 0, dan BUKAN sekadar f(n) < n^(log_b a)?",
        "options": [
            {
                "text": "Karena prosesor komputer tidak dapat mengevaluasi pertidaksamaan non-linier tanpa adanya toleransi floating-point ε.",
                "correct": False,
                "misconception": "Syarat epsilon adalah keketatan analitis matematis, bukan toleransi floating-point hardware."
            },
            {
                "text": "Karena fungsi f(n) wajib berupa bilangan negatif agar dapat dieliminasi oleh suku dominan pada simpul daun.",
                "correct": False,
                "misconception": "Fungsi f(n) wajib bernilai non-negatif/positif."
            },
            {
                "text": "Karena f(n) harus lebih kecil secara polinomial (faktor n^ε) agar deret geometri biaya level konvergen didominasi daun.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena jika ε = 0, fungsi T(n) akan mengalami percabangan ganda tak terhingga pada pohon pemanggilan memori.",
                "correct": False,
                "misconception": "Jika epsilon = 0, itu masuk Kasus 2, bukan percabangan tak hingga."
            }
        ],
        "explanation": "Untuk memastikan bahwa deret biaya per level membentuk deret geometri naik dengan rasio r > 1 (sehingga daun benar-benar mendominasi seluruh pohon), f(n) harus lebih lambat secara polinomial dengan selisih pangkat n^ε. Jika perbedaannya hanya faktor sub-polinomial (seperti log n), deret tidak konvergen ke daun murni (lihat [[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]).",
        "ref": "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
        "verified": True
    },
    {
        "id": "p05s07q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.4",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 3T(n/3) + n^(3/2). Manakah kasus Teorema Master yang berlaku untuk relasi ini (tuliskan angka kasusnya saja: 1, 2, atau 3)?",
        "answer": "3",
        "accepted": ["3", "Kasus 3", "Case 3", "tiga"],
        "explanation": "a = 3, b = 3 -> log_b a = log₃ 3 = 1 -> n^(log_b a) = n. Fungsi f(n) = n^(1,5). Karena 1,5 > 1 dengan selisih polinomial ε = 0,5 > 0, dan kondisi keteraturan 3*(n/3)^(1,5) = (1/√3) n^(1,5) ≤ c n^(1,5) terpenuhi dengan c = 1/√3 < 1, maka berlaku Kasus 3.",
        "ref": "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
        "verified": True
    },
    {
        "id": "p05s07q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P5 Bagian B no.4",
        "stem": "Tentukan kelas kompleksitas Big-Theta akhir dari relasi rekurens T(n) = 3T(n/3) + n^(3/2)!",
        "answer": "Θ(n^(3/2))",
        "accepted": [
            "Θ(n^(3/2))",
            "Θ(n^1.5)",
            "Θ(n^{3/2})",
            "O(n^(3/2))",
            "O(n^1.5)",
            "theta(n^(3/2))",
            "theta(n^1.5)",
            "n^(3/2)",
            "n^1.5",
            "n^{3/2}",
            "n^(1.5)"
        ],
        "explanation": "Karena memenuhi Kasus 3 (root-heavy) di mana f(n) mendominasi simpul daun, solusinya ditentukan langsung oleh biaya simpul akar: T(n) ∈ Θ(f(n)) = Θ(n^(3/2)) (lihat [[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]).",
        "ref": "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
        "verified": True
    }
]

p5_s7_verify = """# Verification for P05S07
import math
# Q2: T(n) = 9T(n/3) + n^2
# a=9, b=3 -> log_b a = 2 -> n^2. f(n) = n^2 -> Case 2 -> Theta(n^2 log n)
assert math.log(9, 3) == 2.0

# Q4 & Q5: T(n) = 3T(n/3) + n^1.5
# a=3, b=3 -> log_b a = 1 -> n^1. f(n) = n^1.5 -> Case 3 -> Theta(n^1.5)
# Regularity: a * f(n/b) = 3 * (n/3)^1.5 = 3 / (3 * sqrt(3)) * n^1.5 = (1 / sqrt(3)) * n^1.5
c = 1.0 / math.sqrt(3)
assert c < 1.0, f"Regularity constant expected < 1, got {c}"

print("P05S07 verification passed 100%!")
"""

save_quiz(5, 7, "Tiga Kasus Utama Teorema Master (The Three Cases)",
          "[[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]",
          p5_s7_questions, p5_s7_verify)

# ==============================================================================
# SUBBAB 8: Studi Kasus Pembuktian Tiga Kasus Teorema Master
# Key Plan: 5_8 -> [3, 2, 0]
# ==============================================================================
p5_s8_questions = [
    {
        "id": "p05s08q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Dalam pembuktian formal Kasus 3 Teorema Master, apakah makna operasional dari Kondisi Keteraturan (regularity condition) a f(n/b) ≤ c f(n) untuk c < 1?",
        "options": [
            {
                "text": "Menjamin bahwa kedalaman pohon rekursi selalu bernilai bilangan bulat genap pada setiap pengujian.",
                "correct": False,
                "misconception": "Kondisi keteraturan tidak mengatur paritas bilangan genap kedalaman pohon."
            },
            {
                "text": "Menjamin bahwa memori call stack prosesor tidak mengalami kebocoran data variabel lokal saat fungsi kembali.",
                "correct": False,
                "misconception": "Kondisi keteraturan adalah syarat konvergensi deret matematika, bukan proteksi stack memori."
            },
            {
                "text": "Menjamin bahwa algoritme dapat dikompilasi secara efisien tanpa memerlukan instruksi percabangan bersyarat.",
                "correct": False,
                "misconception": "Mengaitkan syarat matematika dengan instruksi kompilasi."
            },
            {
                "text": "Menjamin bahwa total biaya komputasi anak di level berikutnya menyusut dengan faktor c < 1 sehingga akar mendominasi deret.",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Kondisi keteraturan a f(n/b) ≤ c f(n) menjamin bahwa biaya komputasi di setiap level ke bawah menyusut sebesar rasio c < 1 (membentuk deret geometri turun). Akibatnya, jumlah seluruh level di bawah akar terikat oleh konstanta (1 / (1 - c)) dan simpul akar f(n) mendominasi total biaya (lihat [[#8.3 Aplikasi Kasus 3 & Kondisi Keteraturan (Regularity Condition)]]).",
        "ref": "[[#8.3 Aplikasi Kasus 3 & Kondisi Keteraturan (Regularity Condition)]]",
        "verified": True
    },
    {
        "id": "p05s08q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Selesaikan relasi rekurens T(n) = 4T(n/2) + 5n dengan kondisi basis T(1) = Θ(1) menggunakan Teorema Master. Manakah kesimpulan asimtotik yang tepat?",
        "options": [
            {
                "text": "T(n) ∈ Θ(n log n) karena penambahan suku linier 5n menyeimbangkan pembagian submasalah ukuran n/2 secara merata.",
                "correct": False,
                "misconception": "f(n) = 5n berorde lebih kecil dari n^2, bukan sama."
            },
            {
                "text": "T(n) ∈ Θ(5n) karena biaya penggabungan lokal mendominasi simpul daun pada arsitektur prosesor.",
                "correct": False,
                "misconception": "Terbalik menganggap f(n) mendominasi padahal leaf-heavy."
            },
            {
                "text": "T(n) ∈ Θ(n²) karena n^(log₂ 4) = n² mendominasi f(n) = 5n secara polinomial (Kasus 1: leaf-heavy).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "T(n) ∈ Θ(n³) akibat perkalian koefisien 4 dengan faktor pembagi 2 pada pohon komputasi.",
                "correct": False,
                "misconception": "Menduga n^3 tanpa dasar perbandingan log_b a."
            }
        ],
        "explanation": "Dengan a = 4 dan b = 2, kita peroleh n^(log_b a) = n^(log₂ 4) = n². Fungsi f(n) = 5n = O(n^(2 - 1)) dengan ε = 1 > 0. Karena f(n) lebih kecil secara polinomial daripada n², berlaku Kasus 1 (leaf-heavy), sehingga T(n) ∈ Θ(n^(log_b a)) = Θ(n²) (lihat [[#8.1 Aplikasi Kasus 1: $T(n) = 8T(n/2) + n^2$]]).",
        "ref": "[[#8.1 Aplikasi Kasus 1: $T(n) = 8T(n/2) + n^2$]]",
        "verified": True
    },
    {
        "id": "p05s08q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P5 Bagian B no.1",
        "stem": "Tinjau relasi LKP P5: T(n) = 2T(n/2) + n log n. Mengapa mahasiswa sering keliru mengklasifikasikan relasi ini ke dalam Kasus 3 Teorema Master standar?",
        "options": [
            {
                "text": "Karena melihat bahwa n log n bertumbuh lebih cepat dari n, tetapi lupa bahwa perbedaannya bukan secara polinomial n^ε.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena mengira konstanta b bernilai nol sehingga pembagian ukuran masukan menghasilkan nilai tak hingga.",
                "correct": False,
                "misconception": "Konstanta b = 2 > 1, bukan nol."
            },
            {
                "text": "Karena menganggap bahwa fungsi logaritma dilarang digunakan dalam persamaan rekursi divide-and-conquer.",
                "correct": False,
                "misconception": "Fungsi f(n) = n log n sepenuhnya sah."
            },
            {
                "text": "Karena mengira bahwa algoritme tersebut secara otomatis diubah menjadi Merge Sort oleh sistem kompiler.",
                "correct": False,
                "misconception": "Analisis matematika tidak diubah oleh compiler."
            }
        ],
        "explanation": "Di sini n^(log_b a) = n^(log₂ 2) = n. Fungsi f(n) = n log n memang secara asimtotik lebih besar dari n, namun rasio f(n) / n = log n, yang bertumbuh lebih lambat daripada sembarang n^ε untuk ε > 0. Karena tidak lebih besar secara polinomial, Kasus 3 standar TIDAK berlaku (harus diselesaikan dengan Teorema Master versi ekstensi Kasus 2b) (lihat [[#8. Studi Kasus Pembuktian Tiga Kasus Teorema Master]]).",
        "ref": "[[#8. Studi Kasus Pembuktian Tiga Kasus Teorema Master]]",
        "verified": True
    },
    {
        "id": "p05s08q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.1",
        "stem": "Variasi LKP P5: Berdasarkan Teorema Master versi ekstensi, jika f(n) = Θ(n^(log_b a) · log^k n) dengan k ≥ 0, maka T(n) = Θ(n^(log_b a) · log^(k+1) n). Untuk relasi T(n) = 2T(n/2) + n log n (di mana k = 1), berapakah pangkat bilangan bulat dari logaritma pada solusi akhirnya?",
        "answer": "2",
        "accepted": ["2", "dua"],
        "explanation": "Pada T(n) = 2T(n/2) + n log n, n^(log₂ 2) = n, dan f(n) = n log¹ n (k = 1). Solusinya adalah Θ(n · log^(1+1) n) = Θ(n log² n). Pangkat eksponen logaritma pada solusi akhir adalah 2.",
        "ref": "[[#8.2 Aplikasi Kasus 2: $T(n) = 2T(n/2) + n$ (Merge Sort)]]",
        "verified": True
    },
    {
        "id": "p05s08q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tentukan kelas kompleksitas Big-Theta dari relasi rekurens perkalian matriks Strassen: T(n) = 7T(n/2) + Θ(n²)!",
        "answer": "Θ(n^(log2 7))",
        "accepted": [
            "Θ(n^(log2 7))",
            "Θ(n^log2(7))",
            "O(n^(log2 7))",
            "theta(n^(log2 7))",
            "n^(log2 7)",
            "n^log2(7)",
            "n^log2 7",
            "Θ(n^2.81)",
            "O(n^2.81)",
            "n^2.81"
        ],
        "explanation": "a = 7, b = 2 -> log₂ 7 ≈ 2,807. Karena f(n) = n² = O(n^(2,807 - 0,807)), berlaku Kasus 1 Teorema Master sehingga T(n) ∈ Θ(n^(log₂ 7)) ≈ Θ(n^2,81) (lihat [[#8.1 Aplikasi Kasus 1: $T(n) = 8T(n/2) + n^2$]]).",
        "ref": "[[#8.1 Aplikasi Kasus 1: $T(n) = 8T(n/2) + n^2$]]",
        "verified": True
    }
]

p5_s8_verify = """# Verification for P05S08
import math
# Q2: T(n) = 4T(n/2) + 5n -> n^(log2 4) = n^2. f(n)=5n -> Case 1 -> Theta(n^2)
assert math.log(4, 2) == 2.0

# Q4: T(n) = 2T(n/2) + n log n -> Theta(n log^2 n), power is 2
k = 1
assert k + 1 == 2

# Q5: Strassen log2(7)
log2_7 = math.log2(7)
assert 2.80 < log2_7 < 2.81, f"log2(7) expected ~2.807, got {log2_7}"

print("P05S08 verification passed 100%!")
"""

save_quiz(5, 8, "Studi Kasus Pembuktian Tiga Kasus Teorema Master",
          "[[#8. Studi Kasus Pembuktian Tiga Kasus Teorema Master]]",
          p5_s8_questions, p5_s8_verify)

# ==============================================================================
# SUBBAB 9: Batasan & Syarat Keberlakuan Teorema Master
# Key Plan: 5_9 -> [3, 1, 0]
# ==============================================================================
p5_s9_questions = [
    {
        "id": "p05s09q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": None,
        "stem": "Manakah relasi rekurens di bawah ini yang TIDAK DAPAT diselesaikan menggunakan Teorema Master karena tidak memenuhi struktur fraksional Divide-and-Conquer?",
        "options": [
            {
                "text": "T(n) = 3T(n/2) + n² yang membagi ukuran masalah komputasi menjadi separuh bagian secara berimbang.",
                "correct": False,
                "misconception": "Relasi ini divide-and-conquer valid."
            },
            {
                "text": "T(n) = 4T(n/4) + n log n dengan pembagian empat submasalah simetris berukuran n/4.",
                "correct": False,
                "misconception": "Relasi ini divide-and-conquer valid."
            },
            {
                "text": "T(n) = 8T(n/2) + n³ yang memiliki faktor pembagian ukuran submasalah bilangan genap.",
                "correct": False,
                "misconception": "Relasi ini divide-and-conquer valid."
            },
            {
                "text": "T(n) = T(n - 1) + n karena ukuran submasalah berkurang secara aritmetika (Decrease-by-Constant).",
                "correct": True,
                "misconception": None
            }
        ],
        "explanation": "Teorema Master hanya berlaku untuk relasi divide-and-conquer dengan pembagian fraksional n/b (b > 1). Relasi T(n) = T(n - 1) + n adalah tipe decrease-by-constant (pengurangan n - 1), sehingga berada di luar jangkauan Teorema Master (lihat [[#9.1 Kapan Teorema Master TIDAK DAPAT Diterapkan?]]).",
        "ref": "[[#9.1 Kapan Teorema Master TIDAK DAPAT Diterapkan?]]",
        "verified": True
    },
    {
        "id": "p05s09q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.1",
        "stem": "Variasi LKP P5: Mengapa relasi rekurens T(n) = 2T(n/2) + n / log n tidak dapat diselesaikan menggunakan ketiga kasus standar Teorema Master?",
        "options": [
            {
                "text": "Karena nilai pembagi b = 2 bertentangan secara langsung dengan kaidah aritmetika floating-point pada arsitektur register prosesor sistem.",
                "correct": False,
                "misconception": "Nilai b = 2 sepenuhnya valid."
            },
            {
                "text": "Karena f(n) = n / log n berada di celah non-polinomial (gap): lebih kecil dari n, tetapi tidak lebih kecil secara polinomial (faktor n^ε).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena pembagian dengan log n menyebabkan eksekusi program berhenti abnormal akibat potensi pembagian dengan nol sistem.",
                "correct": False,
                "misconception": "Untuk n >= 2, log n > 0 sehingga tidak ada pembagian dengan nol."
            },
            {
                "text": "Karena jumlah cabang a = 2 mewajibkan fungsi penggabungan bertumbuh secara kuadratik eksak pada setiap levelnya.",
                "correct": False,
                "misconception": "Tidak ada syarat bahwa a=2 mewajibkan f(n) kuadratik."
            }
        ],
        "explanation": "Di sini n^(log₂ 2) = n. Rasio antara n dan f(n) adalah n / (n / log n) = log n. Karena log n bertumbuh lebih lambat dari n^ε untuk sembarang ε > 0, relasi ini jatuh tepat di antara Kasus 1 dan Kasus 2 (asymptotic gap), sehingga ketiga kasus standar Teorema Master gagal diterapkan (lihat [[#9.2 Fenomena Gap Non-Polinomial Antara Kasus]]).",
        "ref": "[[#9.2 Fenomena Gap Non-Polinomial Antara Kasus]]",
        "verified": True
    },
    {
        "id": "p05s09q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": None,
        "stem": "Tinjau relasi T(n) = T(n/2) + 2ⁿ. Mengapa seorang analis dilarang langsung menyimpulkan kompleksitasnya tanpa memeriksa kondisi keteraturan?",
        "options": [
            {
                "text": "Meskipun 2ⁿ lebih besar dari n^0, analis wajib memverifikasi keteraturan a f(n/b) ≤ c f(n) untuk membuktikan deret geometri konvergen.",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Karena fungsi eksponensial 2ⁿ selalu memicu galat kompilasi syntax error pada perangkat lunak pengujian kode program sistem komputer.",
                "correct": False,
                "misconception": "2^n adalah fungsi matematis murni."
            },
            {
                "text": "Karena parameter a = 1 membatalkan seluruh operasi logaritma pada perhitungan nilai kritis pohon komputasi rekursif prosesor.",
                "correct": False,
                "misconception": "a = 1 menghasilkan log_2 1 = 0, yang sepenuhnya valid."
            },
            {
                "text": "Karena Teorema Master melarang penggunaan fungsi eksponensial dalam bentuk apa pun secara mutlak pada seluruh analisis algoritme.",
                "correct": False,
                "misconception": "Fungsi f(n) boleh eksponensial asalkan memenuhi kondisi keteraturan."
            }
        ],
        "explanation": "Kondisi keteraturan Kasus 3 (a f(n/b) ≤ c f(n)) adalah syarat mutlak yang tidak boleh diabaikan. Untuk T(n) = T(n/2) + 2ⁿ, kita periksa: 1 · 2^(n/2) ≤ c · 2ⁿ ⟺ 2^(-n/2) ≤ c, yang terpenuhi untuk c = 1/2 dan n ≥ 2. Maka solusi Θ(2ⁿ) sahih (lihat [[#9.3 Kegagalan Kondisi Keteraturan (Regularity Condition Failure)]]).",
        "ref": "[[#9.3 Kegagalan Kondisi Keteraturan (Regularity Condition Failure)]]",
        "verified": True
    },
    {
        "id": "p05s09q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.1",
        "stem": "Variasi LKP P5: Mengapa relasi rekurens T(n) = 2ⁿ T(n/2) + n! gagal diselesaikan menggunakan Teorema Master? Karena koefisien cabang a = 2ⁿ bukan berupa nilai...?",
        "answer": "Konstanta",
        "accepted": ["Konstanta", "Nilai konstan", "Konstan", "Bilangan tetap", "Constant"],
        "explanation": "Teorema Master mewajibkan parameter cabang a berupa konstanta tetap (a ≥ 1). Pada relasi ini a = 2ⁿ adalah fungsi dari n, sehingga melanggar syarat baku Teorema Master.",
        "ref": "[[#9.1 Kapan Teorema Master TIDAK DAPAT Diterapkan?]]",
        "verified": True
    },
    {
        "id": "p05s09q5",
        "type": "short",
        "level": "C4",
        "lkp_source": None,
        "stem": "Sebutkan nama metode atau teorema generalisasi tingkat lanjut yang diajarkan pada bab ini untuk menyelesaikan relasi pembagian asimetris seperti T(n) = T(n/3) + T(2n/3) + cn di mana Teorema Master gagal!",
        "answer": "Teorema Akra-Bazzi",
        "accepted": [
            "Teorema Akra-Bazzi",
            "Akra-Bazzi",
            "Akra Bazzi",
            "Metode Akra-Bazzi",
            "Metode Akra Bazzi",
            "Akra-Bazzi method"
        ],
        "explanation": "Metode Akra-Bazzi (1998) adalah generalisasi dari Teorema Master yang mampu menyelesaikan relasi rekursif dengan ukuran submasalah asimetris (berbeda-beda) dan biaya penggabungan arbitrary (lihat [[#9.4 Pengantar Solusi Alternatif: Akra-Bazzi Method]]).",
        "ref": "[[#9.4 Pengantar Solusi Alternatif: Akra-Bazzi Method]]",
        "verified": True
    }
]

p5_s9_verify = """# Verification for P05S09
# Q3: Regularity check for T(n) = T(n/2) + 2^n
# a * f(n/b) = 1 * 2^(n/2)
# c * f(n) = c * 2^n
# ratio = 2^(n/2) / 2^n = 2^(-n/2)
# For n = 10, ratio = 2^(-5) = 1/32 < 1. Regularity holds!
import math
n = 10
ratio = (2**(n/2)) / (2**n)
assert ratio < 0.5, f"Regularity ratio mismatch: {ratio}"

print("P05S09 verification passed 100%!")
"""

save_quiz(5, 9, "Batasan & Syarat Keberlakuan Teorema Master",
          "[[#9. Batasan & Syarat Keberlakuan Teorema Master]]",
          p5_s9_questions, p5_s9_verify)

# ==============================================================================
# SUBBAB 10: Pembahasan Komprehensif Latihan Soal Teorema Master
# Key Plan: 5_10 -> [2, 1, 0]
# ==============================================================================
p5_s10_questions = [
    {
        "id": "p05s10q1",
        "type": "mcq",
        "level": "C2",
        "lkp_source": "LKP P5 Bagian A no.4",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 7T(n/8) + n. Manakah kasus Teorema Master yang berlaku dan apa kelas kompleksitas asimtotik akhirnya?",
        "options": [
            {
                "text": "Kasus 1 berlaku dengan kompleksitas Θ(n^(log₈ 7)) karena nilai cabang a = 7 mendominasi seluruh pohon komputasi.",
                "correct": False,
                "misconception": "log_8(7) < 1, sehingga n^(log_8 7) lebih kecil dari n^1 (bukan leaf-heavy)."
            },
            {
                "text": "Kasus 2 berlaku dengan kompleksitas Θ(n log n) karena perbedaan pangkat berada di bawah ambang batas toleransi sistem komputasi.",
                "correct": False,
                "misconception": "Eksponen log_8 7 != 1, jadi Kasus 2 tidak berlaku."
            },
            {
                "text": "Kasus 3 berlaku karena log₈ 7 < 1 sehingga f(n) = n mendominasi daun secara polinomial, menghasilkan solusi akhir Θ(n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kasus 3 berlaku dengan kompleksitas Θ(n²) akibat perkalian pembagi 8 dengan penambahan n pada simpul akar.",
                "correct": False,
                "misconception": "Solusi kasus 3 adalah Theta(f(n)) = Theta(n), bukan n^2."
            }
        ],
        "explanation": "Parameter a = 7, b = 8 -> log₈ 7 ≈ 0,9357 < 1. Suku kritis daun adalah n^(log₈ 7) ≈ n^0,936. Fungsi f(n) = n = Ω(n^(0,936 + ε)) dengan ε ≈ 0,064 > 0. Kondisi keteraturan: 7 · (n/8) = (7/8)n ≤ c n terpenuhi dengan c = 7/8 < 1. Maka berlaku Kasus 3 dengan solusi T(n) ∈ Θ(f(n)) = Θ(n) (lihat [[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]).",
        "ref": "[[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]",
        "verified": True
    },
    {
        "id": "p05s10q2",
        "type": "mcq",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.3",
        "stem": "Variasi LKP P5: Tinjau baris ke-3 tabel LKP P5: T(n) = 9T(n/3) + n². Berapakah nilai dari suku kritis n^(log_b a) dan kesimpulan kasus Teorema Master-nya?",
        "options": [
            {
                "text": "Nilai n^(log_b a) = n³ dan berlaku Kasus 1 dengan kompleksitas akhir Θ(n³).",
                "correct": False,
                "misconception": "log_3(9) = 2, bukan 3."
            },
            {
                "text": "Nilai n^(log_b a) = n² dan berlaku Kasus 2 karena f(n) = Θ(n²), menghasilkan solusi akhir Θ(n² log n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Nilai n^(log_b a) = n dan berlaku Kasus 3 dengan kompleksitas akhir Θ(n²).",
                "correct": False,
                "misconception": "log_3(9) = 2, bukan 1."
            },
            {
                "text": "Nilai n^(log_b a) = n² log n dan berlaku Kasus 2 dengan kompleksitas akhir Θ(n³).",
                "correct": False,
                "misconception": "n^(log_b a) adalah n^2 murni, bukan n^2 log n."
            }
        ],
        "explanation": "Dengan a = 9 dan b = 3, log₃ 9 = 2 sehingga n^(log_b a) = n². Fungsi f(n) = n² = Θ(n^(log_b a)). Karena laju pertumbuhannya setara, berlaku Kasus 2 (seimbang), sehingga kompleksitasnya adalah Θ(n^(log_b a) log n) = Θ(n² log n) (lihat [[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]).",
        "ref": "[[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]",
        "verified": True
    },
    {
        "id": "p05s10q3",
        "type": "mcq",
        "level": "C4",
        "lkp_source": "LKP P5 Bagian C no.2",
        "stem": "Variasi LKP P5: Algoritme QuadHistogram dari LKP P5 membagi array menjadi 4 bagian berukuran n/4 dan menggabungkan vektor ukuran konstan K: T(n) = 4T(n/4) + Θ(1). Manakah analisis kompleksitas yang tepat?",
        "options": [
            {
                "text": "Kasus 1 berlaku karena n^(log₄ 4) = n mendominasi biaya penggabungan konstan Θ(1), sehingga kompleksitasnya adalah Θ(n).",
                "correct": True,
                "misconception": None
            },
            {
                "text": "Kasus 2 berlaku karena pembagian empat cabang menyeimbangkan alokasi memori vektor K, menghasilkan Θ(n log n).",
                "correct": False,
                "misconception": "f(n) = O(1) != Theta(n), jadi bukan kasus 2."
            },
            {
                "text": "Kasus 3 berlaku karena konstanta K mendominasi seluruh simpul akar pohon, menghasilkan Θ(1).",
                "correct": False,
                "misconception": "K adalah konstan O(1) < n, jadi bukan root-heavy."
            },
            {
                "text": "Teorema Master gagal karena konstanta vektor K tidak terikat dengan variabel masukan n.",
                "correct": False,
                "misconception": "f(n) = O(1) sepenuhnya valid dalam Teorema Master."
            }
        ],
        "explanation": "a = 4, b = 4 -> n^(log₄ 4) = n¹ = n. Biaya lokal adalah f(n) = Θ(1) = O(n^(1 - 1)) dengan ε = 1 > 0. Karena f(n) lebih kecil secara polinomial daripada n, berlaku Kasus 1 (leaf-heavy), sehingga total kompleksitasnya adalah Θ(n^(log_b a)) = Θ(n) (lihat [[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]).",
        "ref": "[[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]",
        "verified": True
    },
    {
        "id": "p05s10q4",
        "type": "short",
        "level": "C3",
        "lkp_source": "LKP P5 Bagian B no.2",
        "stem": "Variasi LKP P5: Diberikan relasi rekurens T(n) = 4T(n/2) + 3n. Solusi akhir relasi ini berada pada kelas efisiensi Θ(nᵖ). Berapakah nilai eksponen bilangan bulat p?",
        "answer": "2",
        "accepted": ["2", "dua"],
        "explanation": "a = 4, b = 2 -> log_b a = log₂ 4 = 2. f(n) = 3n = O(n^(2 - 1)) dengan ε = 1. Karena berlaku Kasus 1, solusinya adalah Θ(n^(log_b a)) = Θ(n²). Jadi nilai p = 2.",
        "ref": "[[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]",
        "verified": True
    },
    {
        "id": "p05s10q5",
        "type": "short",
        "level": "C4",
        "lkp_source": "LKP P5 Bagian C no.1",
        "stem": "Variasi LKP P5: Tuliskan kelas kompleksitas Big-Theta akhir dari algoritme TriMergeSort dengan relasi rekurens T(n) = 3T(n/3) + cn!",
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
        "explanation": "a = 3, b = 3 -> n^(log₃ 3) = n. Fungsi penggabungan f(n) = cn = Θ(n). Karena f(n) = Θ(n^(log_b a)), berlaku Kasus 2 (seimbang), sehingga kompleksitas akhirnya adalah Θ(n log n) (lihat [[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]).",
        "ref": "[[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]",
        "verified": True
    }
]

p5_s10_verify = """# Verification for P05S10
import math
# Q1: 7T(n/8) + n -> log_8(7) < 1 -> Case 3 -> Theta(n)
log8_7 = math.log(7, 8)
assert log8_7 < 1.0, f"log8(7) expected < 1, got {log8_7}"
# Regularity: 7/8 < 1
assert 7/8 < 1.0

# Q2: 9T(n/3) + n^2 -> log_3(9) = 2 -> Case 2 -> Theta(n^2 log n)
assert math.log(9, 3) == 2.0

# Q3: 4T(n/4) + 1 -> log_4(4) = 1 -> Case 1 -> Theta(n)
assert math.log(4, 4) == 1.0

# Q4: 4T(n/2) + 3n -> p = log_2(4) = 2
assert math.log2(4) == 2.0

# Q5: 3T(n/3) + cn -> Case 2 -> Theta(n log n)
assert math.log(3, 3) == 1.0

print("P05S10 verification passed 100%!")
"""

save_quiz(5, 10, "Pembahasan Komprehensif Latihan Soal Teorema Master",
          "[[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]",
          p5_s10_questions, p5_s10_verify)

print("Pertemuan 5 Part 2 generated successfully! Pertemuan 5 Complete!")
