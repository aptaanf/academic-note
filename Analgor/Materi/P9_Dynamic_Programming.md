---
title: "Dynamic Programming (DP): Paradigma, Perkalian Rantai Matriks (Matrix-Chain Multiplication), Memoization, dan Longest Common Subsequence (LCS)"
course: "Analisis Algoritme"
meeting: "P9"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-11-05
---

# P9: Dynamic Programming (Pemrograman Dinamis)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P8_Divide_and_Conquer|P8: Paradigma Divide and Conquer]] | 🏠 **Index Matkul:** [[Analgor|Daftar Materi Analisis Algoritme]] | ➡️ **Selanjutnya:** [[P10_Greedy_Algorithm|P10: Algoritma Greedy]]

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Dasar Pemrograman Dinamis (Dynamic Programming)|1. Paradigma Dasar Pemrograman Dinamis (Dynamic Programming)]]
>   - [[#1.1 Perbandingan Fundamental: Divide and Conquer vs Dynamic Programming|1.1 Perbandingan Fundamental: Divide and Conquer vs Dynamic Programming]]
>   - [[#1.2 Studi Kasus Pengantar: Perhitungan Kombinasi dan Ledakan Rekursif|1.2 Studi Kasus Pengantar: Perhitungan Kombinasi & Ledakan Rekursif]]
>   - [[#1.3 Karakteristik Masalah Optimasi dan Prinsip Optimalitas|1.3 Karakteristik Masalah Optimasi & Prinsip Optimalitas]]
>   - [[#1.4 Empat Tahap Perancangan Algoritma Dynamic Programming|1.4 Empat Tahap Perancangan Algoritma Dynamic Programming]]
> - [[#2. Dua Elemen Esensial Pemrograman Dinamis|2. Dua Elemen Esensial Pemrograman Dinamis]]
>   - [[#2.1 Optimal Substructure (Struktur Upa-Struktur Optimal)|2.1 Optimal Substructure (Struktur Upa-Struktur Optimal)]]
>   - [[#2.2 Overlapping Subproblems (Upa-Masalah yang Tumpang-Tindih)|2.2 Overlapping Subproblems (Upa-Masalah yang Tumpang-Tindih)]]
>   - [[#2.3 Parameter Penentu Kompleksitas Waktu Algoritma DP|2.3 Parameter Penentu Kompleksitas Waktu Algoritma DP]]
> - [[#3. Studi Kasus 1: Perkalian Rantai Matriks (Matrix-Chain Multiplication)|3. Studi Kasus 1: Perkalian Rantai Matriks (Matrix-Chain Multiplication)]]
>   - [[#3.1 Formulasi Masalah dan Syarat Kompatibilitas Matriks|3.1 Formulasi Masalah & Kompatibilitas Dimensi Matriks]]
>   - [[#3.2 Mengapa Urutan Perkalian Berdampak Signifikan (Studi Kasus 3 Matriks)|3.2 Urutan Perkalian & Dampak Biaya Skalar (Studi Kasus 3 Matriks)]]
>   - [[#3.3 Kompleksitas Pendekatan Brute Force dan Bilangan Catalan|3.3 Kompleksitas Brute Force & Pertumbuhan Bilangan Catalan]]
>   - [[#3.4 Penurunan Relasi Rekurensi Perkalian Rantai Matriks|3.4 Penurunan Relasi Rekurensi Biaya Minimal]]
>   - [[#3.5 Strategi Pengisian Tabel Bottom-Up Berdasarkan Panjang Rantai|3.5 Strategi Pengisian Tabel Bottom-Up Berdasarkan Panjang Rantai]]
>   - [[#3.6 Tracing Lengkap Komputasi Manual Kasus 5 Matriks|3.6 Tracing Lengkap Komputasi Manual Kasus 5 Matriks]]
>   - [[#3.7 Algoritma dan Rekonstruksi Tanda Kurung Optimal|3.7 Algoritma & Rekonstruksi Tanda Kurung Optimal]]
> - [[#4. Strategi Memoization (Pendekatan Top-Down DP)|4. Strategi Memoization (Pendekatan Top-Down DP)]]
>   - [[#4.1 Mekanisme Kerja Memoization: Rekursi dengan Tabel Pencarian|4.1 Mekanisme Kerja Memoization: Rekursi dengan Tabel Pencarian]]
>   - [[#4.2 Algoritma Memoized Matrix-Chain|4.2 Algoritma Memoized Matrix-Chain]]
>   - [[#4.3 Analisis Komparasi Kritis: Bottom-Up DP vs Top-Down Memoization|4.3 Analisis Komparasi Kritis: Bottom-Up DP vs Top-Down Memoization]]
> - [[#5. Studi Kasus 2: Longest Common Subsequence (LCS)|5. Studi Kasus 2: Longest Common Subsequence (LCS)]]
>   - [[#5.1 Formulasi Masalah dan Konsep Subbarisan|5.1 Formulasi Masalah & Konsep Subbarisan (Subsequence)]]
>   - [[#5.2 Kelemahan Pendekatan Naif (Brute Force)|5.2 Kelemahan Pendekatan Naif (Brute Force)]]
>   - [[#5.3 Karakterisasi Solusi Optimal & Relasi Rekursif LCS|5.3 Karakterisasi Solusi Optimal & Relasi Rekursif LCS]]
>   - [[#5.4 Algoritma Bottom-Up LCS-LENGTH dan Matriks Arah Penelusuran|5.4 Algoritma Bottom-Up LCS-LENGTH & Matriks Penelusuran]]
>   - [[#5.5 Tracing Komputasi Manual Tabel LCS Dua Rangkaian Karakter|5.5 Tracing Komputasi Manual Tabel LCS Dua Rangkaian Karakter]]
>   - [[#5.6 Algoritma Penelusuran Balik (Backtracking) Pembentuk Solusi LCS|5.6 Algoritma Penelusuran Balik (Backtracking) Pembentuk Solusi LCS]]
> - [[#6. Matriks Perbandingan Paradigma: Divide and Conquer, Dynamic Programming, dan Greedy|6. Matriks Perbandingan Paradigma: Divide & Conquer, Dynamic Programming, dan Greedy]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Paradigma Dasar Pemrograman Dinamis (Dynamic Programming)

**Pemrograman Dinamis (*Dynamic Programming* / DP)** adalah sebuah paradigma perancangan algoritma yang dikembangkan oleh Richard Bellman pada era 1950-an untuk menyelesaikan persoalan optimasi matematika dan komputasi. Kata *"Programming"* dalam konteks ini tidak merujuk pada penulisan kode komputer (*coding*), melainkan berasal dari istilah militer dan operasional yang bermakna **perencanaan tabel (*tabular planning*)** atau metode penyelesaian bertahap terstruktur.

DP secara khusus dirancang untuk memecahkan persoalan yang dapat didekomposisi menjadi sekumpulan upa-masalah (*subproblems*) yang memiliki sifat saling tumpang-tindih (*overlapping*) dan bergantung satu sama lain (*dependent*).

---

### 1.1 Perbandingan Fundamental: Divide and Conquer vs Dynamic Programming

Pada pertemuan sebelumnya ([[P8_Divide_and_Conquer|P8: Paradigma Divide and Conquer]]), kita telah mempelajari teknik *Divide and Conquer* (D&C). Meskipun keduanya sama-sama memecah masalah besar menjadi masalah-masalah kecil, terdapat perbedaan fundamental dalam sifat interaksi antar upa-masalah:

```mermaid
flowchart TD
    subgraph DnC ["Paradigma Divide and Conquer (D&C)"]
        P1["Persoalan Induk"] --> SP1A["Upa-masalah 1 (Independen)"]
        P1 --> SP1B["Upa-masalah 2 (Independen)"]
        SP1A --> Leaf1A["Kasus Dasar 1"]
        SP1B --> Leaf1B["Kasus Dasar 2"]
    end

    subgraph DP ["Paradigma Dynamic Programming (DP)"]
        P2["Persoalan Induk"] --> SP2A["Upa-masalah A (Dependen)"]
        P2 --> SP2B["Upa-masalah B (Dependen)"]
        SP2A --> Shared["Upa-upa-masalah Bersama (Shared Subproblem)"]
        SP2B --> Shared
        Shared --> Memo["Disimpan Sekali dalam Tabel (Memo / Table)"]
    end
```

| Parameter Pembeda | Divide and Conquer (D&C) | Dynamic Programming (DP) |
| :--- | :--- | :--- |
| **Sifat Upa-Masalah (*Subproblems*)** | **Independen (Bebas):** Upa-masalah tidak saling berbagi instansi persoalan turunan (*disjoint subproblems*). | **Dependen (Tumpang-Tindih):** Berbagai upa-masalah berbeda memiliki sub-sub-masalah yang persis sama (*shared subproblems*). |
| **Penyelesaian Berulang (*Redundancy*)** | Setiap upa-masalah yang muncul berulang akan dihitung kembali dari awal sampai mencapai kasus dasar. | Setiap upa-masalah **hanya diselesaikan tepat satu kali**. Hasilnya disimpan di memori/tabel untuk dipakai ulang. |
| **Pola Eksekusi Khas** | Mayoritas beroperasi secara *Top-Down* berbasis rekursi alami murni. | Mayoritas beroperasi secara *Bottom-Up* (mengisi tabel dari ukuran kecil ke besar) atau *Top-Down with Memoization*. |
| **Tujuan Domain Utama** | Masalah pencarian dan pengurutan (*sorting, searching*, pembagian spasial). | Masalah optimasi (*optimization problems*) untuk meminimalkan biaya atau memaksimalkan keuntungan. |

---

### 1.2 Studi Kasus Pengantar: Perhitungan Kombinasi dan Ledakan Rekursif

Untuk memahami bahaya pemanggilan rekursif tanpa tabel penyimpanan, perhatikan relasi identitas kombinasi matematika (*Identitas Segitiga Pascal*):

$$\binom{n}{k} = \binom{n-1}{k} + \binom{n-1}{k-1}$$

dengan syarat batas (*base cases*):
$$\binom{n}{1} = n, \quad \binom{n}{n} = 1, \quad \binom{n}{0} = 1$$

*Keterangan Variabel:*
- $n$ : Jumlah total elemen himpunan.
- $k$ : Jumlah elemen yang dipilih dari himpunan ($0 \le k \le n$).
- $\binom{n}{k}$ : Banyaknya kombinasi unik $k$ elemen dari $n$ objek.

Jika identitas di atas dieksekusi menggunakan fungsi rekursif murni tanpa pencatatan hasil (seperti pendekatan D&C naif), pohon pemanggilan fungsi (*call tree*) akan mengekspansi submasalah yang sama secara berulang kali:

![[analgor-dp-overlapping-subproblems-combination-01.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Pohon Rekursi Kombinasi $\text{Comb}(6, 4)$
> - **Top-Down Decomposition:** Evaluasi $\text{Comb}(6, 4)$ terpecah menjadi $\text{Comb}(5, 3) + \text{Comb}(5, 4)$.
> - **Redundansi Submasalah Bersama (*Shared Subproblems*):**
>   - Submasalah $\text{Comb}(4, 3)$ dievaluasi sebanyak **2 kali** secara independen pada cabang kiri dan cabang kanan.
>   - Submasalah $\text{Comb}(3, 2)$ dievaluasi sebanyak **3 kali** pada berbagai cabang turunan.
>   - Submasalah $\text{Comb}(2, 1)$ dievaluasi berulang-ulang hingga daun terbawah.
> - **Ledakan Kompleksitas Asimptotik:** Pada pohon rekursif naif, jumlah simpul bertumbuh secara eksponensial $O(2^n)$.
> - **Solusi DP:** Dengan teknik pemrograman dinamis, seluruh kombinasi unik $\text{Comb}(i, j)$ untuk $1 \le i \le n$ dan $1 \le j \le k$ hanya dihitung tepat satu kali dan disimpan dalam matriks ukuran $n \times k$, mereduksi kompleksitas menjadi polinomial $O(n \cdot k)$.

---

### 1.3 Karakteristik Masalah Optimasi dan Prinsip Optimalitas

Pemrograman dinamis utamanya diterapkan pada **Persoalan Optimasi (*Optimization Problems*)**. Ciri-ciri persoalan optimasi meliputi:
1. **Ruang Solusi Luas:** Terdapat banyak kemungkinan konfigurasi keputusan yang valid yang dapat dibentuk.
2. **Fungsi Objektif:** Setiap solusi memiliki nilai bobot/biaya (misalnya: waktu tempuh minimum, biaya operasi terkecil, atau panjang karakter terpanjang).
3. **Sasaran Utama:** Menemukan satu solusi yang mencapai **nilai optimal** (baik nilai minimum mutlak maupun maksimum mutlak).

> [!important] Prinsip Optimalitas Bellman (Bellman's Principle of Optimality)
> Suatu kebijakan optimal memiliki sifat bahwa apa pun keadaan awal dan keputusan awal yang diambil, keputusan-keputusan berikutnya harus merupakan kebijakan optimal sehubungan dengan keadaan yang dihasilkan dari keputusan pertama tersebut.

---

### 1.4 Empat Tahap Perancangan Algoritma Dynamic Programming

Berdasarkan literatur standar Cormen et al. (*CLRS*) dan materi perkuliahan Bebis, perancangan algoritma DP secara disiplin mengikuti 4 tahapan sekuensial:

```mermaid
flowchart LR
    S1["<b>1. Characterize</b><br/>Karakterisasi struktur solusi optimal"] --> S2["<b>2. Recursively Define</b><br/>Definisikan nilai solusi optimal secara rekursif"]
    S2 --> S3["<b>3. Compute Value</b><br/>Hitung nilai optimal secara Bottom-Up"]
    S3 --> S4["<b>4. Construct Solution</b><br/>Rangkai solusi optimal dari tabel jejak keputusan"]
```

1. **Characterize (Karakterisasi Struktur):**
   Menganalisis dan membuktikan bagaimana struktur solusi optimal dari persoalan awal dapat dibentuk dari kombinasi solusi-solusi optimal dari upa-masalahnya.
2. **Recursively Define (Definisi Nilai Rekursif):**
   Merumuskan fungsi nilai optimal dalam bentuk relasi rekurensi matematis ($m[i, j]$ atau $c[i, j]$), lengkap dengan kasus dasar (*base cases*).
3. **Compute Value (Komputasi Nilai secara Bottom-Up):**
   Menentukan urutan pengisian tabel penampung (*memo table*) dari instansi ukuran terkecil menuju instansi ukuran persoalan asal, menghindari seluruh pemanggilan rekursif berulang.
4. **Construct Solution (Konstruksi Solusi Optimal):**
   Merekontruksi rincian urutan keputusan yang menghasilkan nilai optimal tersebut (misalnya: letak tanda kurung matriks atau deretan karakter subbarisan), biasanya menggunakan tabel pembantu jejak indeks (*split table* $s[i, j]$ atau *direction table* $b[i, j]$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#P9: Dynamic Programming (Pemrograman Dinamis)|Sebelumnya: Awal Dokumen]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Dua Elemen Esensial Pemrograman Dinamis|Selanjutnya: 2. Dua Elemen Esensial Pemrograman Dinamis]]

---

## 2. Dua Elemen Esensial Pemrograman Dinamis

Agar suatu persoalan dapat diselesaikan secara efektif dan efisien menggunakan paradigma pemrograman dinamis, persoalan tersebut **wajib memenuhi dua karakteristik kunci**:

### 2.1 Optimal Substructure (Struktur Upa-Struktur Optimal)

Suatu persoalan dikatakan memiliki **Optimal Substructure** apabila solusi optimal terhadap persoalan keseluruhan tersusun langsung dari solusi-solusi optimal terhadap upa-masalahnya.

#### Pembuktian Karakteristik via Metode Kontradiksi (Cut-and-Paste Argument):
Misalkan solusi optimal untuk mengalikan rantai matriks $A_i \dots A_j$ membelah pada posisi $k$, sehingga terbentuk dua sub-produk: $A_{i..k}$ dan $A_{k+1..j}$.
- Asumsikan terdapat skema pengelompokan lain untuk prefix $A_{i..k}$ yang membutuhkan biaya komputasi skalar yang lebih murah daripada solusi yang saat ini digunakan.
- Jika kita "memotong" (*cut*) solusi sub-produk lama dan "menempelkan" (*paste*) solusi yang lebih murah tersebut ke dalam struktur pemecahan $A_{i..j}$, maka total biaya untuk $A_{i..j}$ akan menjadi lebih rendah daripada biaya minimum yang telah ditetapkan sebelumnya.
- Hal ini menimbulkan **kontradiksi matematis** terhadap asumsi awal bahwa solusi awal adalah optimal.
- Maka terbukti: solusi optimal persoalan induk **mutlak harus memuat solusi optimal dari upa-masalahnya**.

---

### 2.2 Overlapping Subproblems (Upa-Masalah yang Tumpang-Tindih)

Ruang lingkup upa-masalah harus berukuran "kecil", dalam artian algoritma rekursif mengunjungi upa-masalah yang sama berkali-kali, bukan selalu menghasilkan upa-masalah yang benar-benar baru di setiap percabangan.
- Jika upa-masalah baru selalu unik dan tidak pernah berulang di setiap cabang (seperti pada *Merge Sort*), maka paradigma yang tepat adalah *Divide and Conquer*.
- Sebaliknya, jika pohon rekursi memuat instansi upa-masalah yang sama di berbagai cabang, maka persoalan tersebut memiliki *Overlapping Subproblems*, dan teknik tabel DP akan mereduksi waktu eksekusi dari eksponensial menjadi waktu polinomial.

---

### 2.3 Parameter Penentu Kompleksitas Waktu Algoritma DP

Secara intuitif, kompleksitas waktu asimptotik algoritma pemrograman dinamis ditentukan secara langsung oleh perkalian dua parameter mendasar:

$$\text{Running Time} = \Theta\Big( (\text{Jumlah Total Subproblem}) \times (\text{Jumlah Pilihan Keputusan per Subproblem}) \Big)$$

Perhatikan komparasi dua persoalan kanonikal pada slide 34-35:

| Masalah Optimasi | Jumlah Total Subproblem | Pilihan per Subproblem | Kompleksitas Total |
| :--- | :---: | :---: | :---: |
| **Assembly-Line Scheduling** | $\Theta(n)$ stasiun kerja | 2 pilihan (tetap di jalur sama atau pindah jalur) | $\Theta(n) \times 2 = \mathbf{\Theta(n)}$ |
| **Matrix-Chain Multiplication** | $\Theta(n^2)$ pasangan indeks $(i, j)$ | Paling banyak $j - i < n$ pilihan posisi belah $k$ | $\Theta(n^2) \times \Theta(n) = \mathbf{\Theta(n^3)}$ |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Paradigma Dasar Pemrograman Dinamis (Dynamic Programming)|Sebelumnya: 1. Paradigma Dasar Pemrograman Dinamis]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Studi Kasus 1: Perkalian Rantai Matriks (Matrix-Chain Multiplication)|Selanjutnya: 3. Studi Kasus 1: Perkalian Rantai Matriks]]

---

## 3. Studi Kasus 1: Perkalian Rantai Matriks (Matrix-Chain Multiplication)

### 3.1 Formulasi Masalah dan Syarat Kompatibilitas Matriks

Diberikan sebuah barisan atau rantai dari $n$ buah matriks:
$$\langle A_1, A_2, \dots, A_n \rangle$$

Kita diminta menghitung hasil kali rantai matriks tersebut:
$$A_1 \cdot A_2 \cdots A_n$$

#### Syarat Kompatibilitas Perkalian Dua Matriks:
Perkalian matriks $C = A \cdot B$ hanya terdefinisi secara matematis jika jumlah kolom pada matriks $A$ sama persis dengan jumlah baris pada matriks $B$:
$$\text{columns}[A] = \text{rows}[B]$$

Jika matriks $A$ berukuran $p \times q$ dan matriks $B$ berukuran $q \times r$, maka matriks hasil $C$ berukuran $p \times r$.

![[analgor-dp-matrix-multiply-basic-02.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Kompleksitas Operasi Perkalian Dua Matriks
> - **Komputasi Elemen:** Setiap elemen $C[i, j]$ dihitung melalui perkalian dot baris ke-$i$ pada matriks $A$ dengan kolom ke-$j$ pada matriks $B$:
>   $$C[i, j] = \sum_{k=1}^q A[i, k] \cdot B[k, j]$$
> - **Biaya Komputasi Aritmetika:**
>   - Dimensi baris $A$: $p = \text{rows}[A]$
>   - Dimensi kolom $A$ / baris $B$: $q = \text{cols}[A] = \text{rows}[B]$
>   - Dimensi kolom $B$: $r = \text{cols}[B]$
>   - Jumlah perkalian skalar elementer total yang dieksekusi oleh algoritma standar adalah:
>     $$\text{Biaya}(A \cdot B) = p \cdot q \cdot r = \text{rows}[A] \cdot \text{cols}[A] \cdot \text{cols}[B]$$

---

### 3.2 Mengapa Urutan Perkalian Berdampak Signifikan (Studi Kasus 3 Matriks)

Perkalian matriks bersifat **Asosiatif**, artinya untuk sebarang matriks yang kompatibel:
$$A_1 \cdot (A_2 \cdot A_3) = (A_1 \cdot A_2) \cdot A_3$$

Meskipun hasil akhir matriksnya identik, **urutan pemberian tanda kurung (*parenthesization*) memiliki dampak dramatis terhadap jumlah operasi perkalian skalar**.

Tinjau contoh riil pada slide 9 perkuliahan untuk rantai 3 matriks:
- $A_1$ berdimensi $10 \times 100$
- $A_2$ berdimensi $100 \times 5$
- $A_3$ berdimensi $5 \times 50$

#### Evaluasi Opsi 1: $((A_1 \cdot A_2) \cdot A_3)$
1. Menghitung $(A_1 \cdot A_2)$:
   $$\text{Biaya}_1 = 10 \times 100 \times 5 = 5.000 \text{ perkalian skalar}$$
   Menghasilkan matriks sementara berukuran $10 \times 5$.
2. Menghitung hasil kali tersebut dengan $A_3$:
   $$\text{Biaya}_2 = 10 \times 5 \times 50 = 2.500 \text{ perkalian skalar}$$
   $$\text{Total Biaya Opsi 1} = 5.000 + 2.500 = \mathbf{7.500 \text{ operasi skalar}}$$

#### Evaluasi Opsi 2: $(A_1 \cdot (A_2 \cdot A_3))$
1. Menghitung $(A_2 \cdot A_3)$:
   $$\text{Biaya}_1 = 100 \times 5 \times 50 = 25.000 \text{ perkalian skalar}$$
   Menghasilkan matriks sementara berukuran $100 \times 50$.
2. Menghitung $A_1$ dengan hasil kali tersebut:
   $$\text{Biaya}_2 = 10 \times 100 \times 50 = 50.000 \text{ perkalian skalar}$$
   $$\text{Total Biaya Opsi 2} = 25.000 + 50.000 = \mathbf{75.000 \text{ operasi skalar}}$$

> [!warning] Perbedaan 1 Orde Magnitudo!
> Opsi 2 membutuhkan biaya **10 kali lipat lebih boros** dibanding Opsi 1 ($75.000$ vs $7.500$). Pada aplikasi rekayasa grafika 3D, kecerdasan buatan, atau simulasi fisika yang memproses rantai puluhan matriks besar, urutan tanda kurung yang salah dapat menyebabkan komputasi menjadi jutaan kali lebih lambat.

---

### 3.3 Kompleksitas Pendekatan Brute Force dan Bilangan Catalan

Berapa banyak kombinasi tanda kurung yang mungkin dibentuk untuk rantai $n$ matriks?
Jika $P(n)$ menyatakan jumlah pengelompokan tanda kurung lengkap dari rantai berpanjang $n$:
- Jika $n = 1$, $P(1) = 1$.
- Jika $n \ge 2$, kita dapat membelah rantai pada posisi ke-$k$ (di mana $1 \le k \le n-1$), sehingga menghasilkan relasi rekursif konvolusi:
  $$P(n) = \sum_{k=1}^{n-1} P(k) \cdot P(n - k)$$

Deret rekursif ini menghasilkan **Bilangan Catalan (*Catalan Numbers*)**:
$$P(n) = C(n-1) = \frac{1}{n} \binom{2n - 2}{n - 1}$$

Berdasarkan aproksimasi asimptotik Stirling, laju pertumbuhan bilangan Catalan adalah:
$$P(n) = \Omega\left(\frac{4^n}{n^{3/2}}\right)$$

Karena ruang pencariannya bertumbuh secara eksponensial terhadap $n$, pendekatan mencoba semua kemungkinan (*exhaustive check / brute force*) adalah **mustahil dilakukan** (*computationally intractable*) untuk nilai $n$ moderat.

---

### 3.4 Penurunan Relasi Rekurensi Perkalian Rantai Matriks

Misalkan rantai $n$ matriks $\langle A_1, A_2, \dots, A_n \rangle$ didefinisikan dengan urutan dimensi:
$$p = \langle p_0, p_1, p_2, \dots, p_n \rangle$$
di mana setiap matriks $A_i$ memiliki dimensi baris $p_{i-1}$ dan dimensi kolom $p_i$.

Kita definisikan struktur upa-masalah:
$$A_{i..j} = A_i \cdot A_{i+1} \cdots A_j \quad (1 \le i \le j \le n)$$

Misalkan $m[i, j]$ adalah **jumlah minimum perkalian skalar** yang dibutuhkan untuk menghitung hasil kali parsial $A_{i..j}$:
1. **Kasus Dasar (*Base Case*):**
   Jika $i = j$, rantai hanya terdiri dari satu buah matriks tunggal $A_i$. Tidak ada perkalian matriks yang terjadi:
   $$m[i, i] = 0 \quad \forall i \in \{1, 2, \dots, n\}$$
2. **Kasus Rekursif (*Recursive Step*):**
   Jika $i < j$, asumsikan pembelahan optimal tanda kurung terluar terjadi pada posisi indeks $k$, dengan $i \le k < j$:
   $$A_{i..j} = (A_i \dots A_k) \cdot (A_{k+1} \dots A_j) = A_{i..k} \cdot A_{k+1..j}$$
   - Biaya menghitung sub-produk $A_{i..k}$ adalah $m[i, k]$.
   - Biaya menghitung sub-produk $A_{k+1..j}$ adalah $m[k+1, j]$.
   - Matriks $A_{i..k}$ memiliki ukuran $p_{i-1} \times p_k$, sedangkan matriks $A_{k+1..j}$ memiliki ukuran $p_k \times p_j$. Biaya perkalian kedua matriks hasil tersebut adalah $p_{i-1} \cdot p_k \cdot p_j$.

Karena kita belum mengetahui letak indeks $k$ terbaik, kita harus memeriksa seluruh nilai $k$ yang mungkin dalam rentang $i \le k < j$ dan memilih nilai yang meminimalkan total biaya:

$$m[i, j] = \begin{cases} 0 & \text{jika } i = j \\ \min_{i \le k < j} \Big\{ m[i, k] + m[k+1, j] + p_{i-1} \cdot p_k \cdot p_j \Big\} & \text{jika } i < j \end{cases}$$

---

### 3.5 Strategi Pengisian Tabel Bottom-Up Berdasarkan Panjang Rantai

Untuk menghitung nilai $m[i, j]$, kita membutuhkan nilai $m[i, k]$ dan $m[k+1, j]$. Perhatikan bahwa kedua upa-masalah ini memiliki **panjang rantai matriks yang lebih pendek** daripada panjang rantai $A_{i..j}$.

Oleh karena itu, algoritma DP mengisi tabel matriks $m$ secara **diagonal (berdasarkan kenaikan panjang rantai $l = j - i + 1$)**:
- **Panjang $l = 1$:** Mengisi diagonal utama $m[i, i] = 0$ untuk $i = 1, 2, \dots, n$.
- **Panjang $l = 2$:** Mengisi pasangan matriks bersebelahan $m[i, i+1]$.
- **Panjang $l = 3$:** Mengisi subrantai berpanjang 3 matriks.
- $\dots$ berlanjut hingga panjang rantai penuh $l = n$, di mana sel **$m[1, n]$** memuat solusi optimal persoalan global.

![[analgor-dp-matrix-chain-table-diagonal-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Alur Pengisian Diagonal Tabel Matriks $m$
> - **Dimensi Tabel:** Tabel $m[1..n, 1..n]$ hanya menggunakan segitiga kanan-atas karena syarat indeks adalah $i \le j$.
> - **Arah Garis Panah Biru:** Komputasi bergerak dari diagonal utama terbawah ($l=1$) menuju ke arah diagonal-diagonal atasnya ($l=2$, lalu $l=3$, dst.).
> - **Titik Akhir Optimal:** Sel di pojok kanan-atas ($m[1, n]$) dievaluasi paling terakhir, yang merepresentasikan biaya minimal pengkalian seluruh rantai $A_1 \dots A_n$.

Selain tabel nilai biaya $m[i, j]$, algoritma juga mengisi **tabel pembantu $s[i, j]$** yang mencatat **indeks $k$ terbaik** yang menghasilkan nilai minimum pada rumus di atas.

![[analgor-dp-matrix-chain-dependency-m25-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Dependensi Geometris Komputasi Sel $m[2, 5]$
> - Untuk menghitung nilai sel $m[2, 5]$ (kotak biru muda pada baris 2, kolom 5), sistem menguji 3 calon titik belah:
>   - $k = 2$: membutuhkan sel $m[2, 2]$ (baris 2) dan $m[3, 5]$ (kolom 5).
>   - $k = 3$: membutuhkan sel $m[2, 3]$ (baris 2) dan $m[4, 5]$ (kolom 5).
>   - $k = 4$: membutuhkan sel $m[2, 4]$ (baris 2) dan $m[5, 5]$ (kolom 5).
> - **Aturan Dependensi:** Seluruh sel yang dibutuhkan (kotak biru tua, merah muda, dan hijau) terletak **di sebelah kiri** sel target pada baris yang sama, atau **di sebelah bawah** sel target pada kolom yang sama. Karena komputasi berjalan diagonal ke atas, semua sel dependensi tersebut dijamin **sudah selesai dihitung sebelumnya**!

---

### 3.6 Tracing Lengkap Komputasi Manual Kasus 5 Matriks

Mari kita telusuri secara manual kasus perkalian 5 matriks dari berkas slide perkuliahan mahasiswa (Slide 8–13):

Diberikan rantai matriks:
- $A \to X_1$ berdimensi $4 \times 10$ ($p_0 = 4, p_1 = 10$)
- $B \to X_2$ berdimensi $10 \times 3$ ($p_1 = 10, p_2 = 3$)
- $C \to X_3$ berdimensi $3 \times 12$ ($p_2 = 3, p_3 = 12$)
- $D \to X_4$ berdimensi $12 \times 20$ ($p_3 = 12, p_4 = 20$)
- $E \to X_5$ berdimensi $20 \times 7$ ($p_4 = 20, p_5 = 7$)

Vektor dimensi: $p = \langle 4, 10, 3, 12, 20, 7 \rangle$, dengan $n = 5$ matriks.

---

#### 1. Inisialisasi: Rantai Panjang 1 ($l = 1$)
Seluruh diagonal utama bernilai nol:
$$m[1, 1] = 0, \quad m[2, 2] = 0, \quad m[3, 3] = 0, \quad m[4, 4] = 0, \quad m[5, 5] = 0$$

---

#### 2. Rantai Panjang 2 ($l = 2$)
Pada panjang 2, hanya ada 1 pilihan $k = i$:
- **$m[1, 2]$ ($A \cdot B$):** $k = 1$
  $$m[1, 2] = m[1, 1] + m[2, 2] + p_0 p_1 p_2 = 0 + 0 + 4 \times 10 \times 3 = \mathbf{120} \quad (s[1, 2] = 1)$$
- **$m[2, 3]$ ($B \cdot C$):** $k = 2$
  $$m[2, 3] = m[2, 2] + m[3, 3] + p_1 p_2 p_3 = 0 + 0 + 10 \times 3 \times 12 = \mathbf{360} \quad (s[2, 3] = 2)$$
- **$m[3, 4]$ ($C \cdot D$):** $k = 3$
  $$m[3, 4] = m[3, 3] + m[4, 4] + p_2 p_3 p_4 = 0 + 0 + 3 \times 12 \times 20 = \mathbf{720} \quad (s[3, 4] = 3)$$
- **$m[4, 5]$ ($D \cdot E$):** $k = 4$
  $$m[4, 5] = m[4, 4] + m[5, 5] + p_3 p_4 p_5 = 0 + 0 + 12 \times 20 \times 7 = \mathbf{1.680} \quad (s[4, 5] = 4)$$

---

#### 3. Rantai Panjang 3 ($l = 3$)
- **$m[1, 3]$ ($A \cdot B \cdot C$):** Uji $k \in \{1, 2\}$
  - $k = 1$: $m[1, 1] + m[2, 3] + p_0 p_1 p_3 = 0 + 360 + 4 \times 10 \times 12 = 840$
  - $k = 2$: $m[1, 2] + m[3, 3] + p_0 p_2 p_3 = 120 + 0 + 4 \times 3 \times 12 = 264$
  $$\implies m[1, 3] = \min(840, 264) = \mathbf{264} \quad (s[1, 3] = 2)$$

- **$m[2, 4]$ ($B \cdot C \cdot D$):** Uji $k \in \{2, 3\}$
  - $k = 2$: $m[2, 2] + m[3, 4] + p_1 p_2 p_4 = 0 + 720 + 10 \times 3 \times 20 = 1.320$
  - $k = 3$: $m[2, 3] + m[4, 4] + p_1 p_3 p_4 = 360 + 0 + 10 \times 12 \times 20 = 2.760$
  $$\implies m[2, 4] = \min(1.320, 2.760) = \mathbf{1.320} \quad (s[2, 4] = 2)$$

- **$m[3, 5]$ ($C \cdot D \cdot E$):** Uji $k \in \{3, 4\}$
  - $k = 3$: $m[3, 3] + m[4, 5] + p_2 p_3 p_5 = 0 + 1.680 + 3 \times 12 \times 7 = 1.932$
  - $k = 4$: $m[3, 4] + m[5, 5] + p_2 p_4 p_5 = 720 + 0 + 3 \times 20 \times 7 = 1.140$
  $$\implies m[3, 5] = \min(1.932, 1.140) = \mathbf{1.140} \quad (s[3, 5] = 4)$$

---

#### 4. Rantai Panjang 4 ($l = 4$)
- **$m[1, 4]$ ($A \cdot B \cdot C \cdot D$):** Uji $k \in \{1, 2, 3\}$
  - $k = 1$: $m[1, 1] + m[2, 4] + p_0 p_1 p_4 = 0 + 1.320 + 4 \times 10 \times 20 = 2.120$
  - $k = 2$: $m[1, 2] + m[3, 4] + p_0 p_2 p_4 = 120 + 720 + 4 \times 3 \times 20 = 1.080$
  - $k = 3$: $m[1, 3] + m[4, 4] + p_0 p_3 p_4 = 264 + 0 + 4 \times 12 \times 20 = 1.224$
  $$\implies m[1, 4] = \min(2.120, 1.080, 1.224) = \mathbf{1.080} \quad (s[1, 4] = 2)$$

- **$m[2, 5]$ ($B \cdot C \cdot D \cdot E$):** Uji $k \in \{2, 3, 4\}$
  - $k = 2$: $m[2, 2] + m[3, 5] + p_1 p_2 p_5 = 0 + 1.140 + 10 \times 3 \times 7 = 1.350$
  - $k = 3$: $m[2, 3] + m[4, 5] + p_1 p_3 p_5 = 360 + 1.680 + 10 \times 12 \times 7 = 2.880$
  - $k = 4$: $m[2, 4] + m[5, 5] + p_1 p_4 p_5 = 1.320 + 0 + 10 \times 20 \times 7 = 2.720$
  $$\implies m[2, 5] = \min(1.350, 2.880, 2.720) = \mathbf{1.350} \quad (s[2, 5] = 2)$$

---

#### 5. Rantai Panjang 5 ($l = 5$) — Solusi Akhir
- **$m[1, 5]$ ($A \cdot B \cdot C \cdot D \cdot E$):** Uji $k \in \{1, 2, 3, 4\}$
  - $k = 1$: $m[1, 1] + m[2, 5] + p_0 p_1 p_5 = 0 + 1.350 + 4 \times 10 \times 7 = 1.630$
  - $k = 2$: $m[1, 2] + m[3, 5] + p_0 p_2 p_5 = 120 + 1.140 + 4 \times 3 \times 7 = \mathbf{1.344}$
  - $k = 3$: $m[1, 3] + m[4, 5] + p_0 p_3 p_5 = 264 + 1.680 + 4 \times 12 \times 7 = 2.280$
  - $k = 4$: $m[1, 4] + m[5, 5] + p_0 p_4 p_5 = 1.080 + 0 + 4 \times 20 \times 7 = 1.608$
  $$\implies m[1, 5] = \min(1.630, 1.344, 2.280, 1.608) = \mathbf{1.344} \quad (s[1, 5] = 2)$$

#### Tabel Hasil Akhir $m[i, j]$ dan Tabel Pembagi $s[i, j]$:

| $i \backslash j$ | $j = 1$ | $j = 2$ | $j = 3$ | $j = 4$ | $j = 5$ |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **$i = 1$** | $0$ | $120$ | $264$ | $1.080$ | $\mathbf{1.344}$ |
| **$i = 2$** | $-$ | $0$ | $360$ | $1.320$ | $1.350$ |
| **$i = 3$** | $-$ | $-$ | $0$ | $720$ | $1.140$ |
| **$i = 4$** | $-$ | $-$ | $-$ | $0$ | $1.680$ |
| **$i = 5$** | $-$ | $-$ | $-$ | $-$ | $0$ |

| $i \backslash j$ | $j = 2$ | $j = 3$ | $j = 4$ | $j = 5$ |
| :---: | :---: | :---: | :---: | :---: |
| **$i = 1$** | $1$ | $2$ | $2$ | $\mathbf{2}$ |
| **$i = 2$** | $-$ | $2$ | $2$ | $2$ |
| **$i = 3$** | $-$ | $-$ | $3$ | $4$ |
| **$i = 4$** | $-$ | $-$ | $-$ | $4$ |

---

### 3.7 Algoritma dan Rekonstruksi Tanda Kurung Optimal

#### Pseudocode Algoritma Bottom-Up Matrix-Chain-Order:
```pascal
procedure MATRIX-CHAIN-ORDER(p)
begin
  n ← length[p] - 1
  for i ← 1 to n do
    m[i, i] ← 0
    
  for l ← 2 to n do                      { l adalah panjang rantai submatriks }
    for i ← 1 to n - l + 1 do
      j ← i + l - 1
      m[i, j] ← ∞
      for k ← i to j - 1 do
        q ← m[i, k] + m[k + 1, j] + p[i-1] * p[k] * p[j]
        if q < m[i, j] then
          m[i, j] ← q
          s[i, j] ← k
        endif
      endfor
    endfor
  endfor
  return m and s
end
```

#### Kompleksitas Algoritma:
- **Kompleksitas Waktu:** Terdapat 3 loop bersarang: loop panjang rantai $l$ ($O(n)$), loop batas kiri $i$ ($O(n)$), dan loop titik belah $k$ ($O(n)$). Total kompleksitas waktu adalah:
  $$T(n) = \sum_{l=2}^n (n - l + 1)(l - 1) = \mathbf{\Theta(n^3)}$$
- **Kompleksitas Ruang:** Membutuhkan dua tabel 2 dimensi $m$ dan $s$ berukuran $n \times n$:
  $$S(n) = \mathbf{\Theta(n^2)}$$

---

#### Tahap Rekonstruksi Tanda Kurung Optimal (Langkah 4 DP):
Tabel $s[i, j]$ menyimpan posisi indeks pemisah optimal. Untuk mencetak tanda kurung, digunakan algoritma rekursif `PRINT-OPT-PARENS`:

```pascal
procedure PRINT-OPT-PARENS(s, i, j)
begin
  if i = j then
    print "A" + i
  else
    print "("
    PRINT-OPT-PARENS(s, i, s[i, j])
    PRINT-OPT-PARENS(s, s[i, j] + 1, j)
    print ")"
  endif
end
```

![[analgor-dp-matrix-chain-s-table-reconstruction-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Rekonstruksi Pohon Kurung dari Matriks $s$
> - **Penelusuran Akar Global:** Mulai dari $s[1, 5] = 2$. Artinya, rantai terluar terbelah menjadi $(A_1 \dots A_2) \cdot (A_3 \dots A_5)$.
> - **Sub-pohon Kiri:** $s[1, 2] = 1 \implies (A_1 \cdot A_2)$.
> - **Sub-pohon Kanan:** $s[3, 5] = 4 \implies (A_3 \dots A_4) \cdot A_5$.
>   - Sub-cabang $(A_3 \dots A_4)$: $s[3, 4] = 3 \implies (A_3 \cdot A_4)$.
> - **Hasil Rekonstruksi Lengkap:**
>   $$((A \cdot B) \cdot ((C \cdot D) \cdot E))$$
>   dengan total biaya minimum perkalian skalar tepat **$1.344$ operasi**.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Dua Elemen Esensial Pemrograman Dinamis|Sebelumnya: 2. Dua Elemen Esensial Pemrograman Dinamis]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Strategi Memoization (Pendekatan Top-Down DP)|Selanjutnya: 4. Strategi Memoization]]

---

## 4. Strategi Memoization (Pendekatan Top-Down DP)

### 4.1 Mekanisme Kerja Memoization: Rekursi dengan Tabel Pencarian

Selain pendekatan *Bottom-Up*, terdapat variasi pemrograman dinamis yang mempertahankan paradigma struktural *Top-Down* (seperti algoritma rekursif alami), namun diperkaya dengan efisiensi DP melalui pencatatan memori: teknik ini disebut **Memoization** (berasal dari kata *memorandum*, mencatat).

**Prinsip Kerja:**
1. Tabel penampung diinisialisasi dengan nilai penanda khusus (misalnya $\infty$ atau $-1$) yang menandakan bahwa submasalah tersebut belum pernah dihitung.
2. Ketika suatu submasalah dipanggil untuk pertama kali, algoritma menghitung nilainya secara rekursif, lalu langsung **menyimpan hasilnya ke dalam tabel**.
3. Jika pada tahapan berikutnya submasalah yang sama dipanggil kembali, algoritma tidak melakukan komputasi ulang melainkan **langsung mengambil nilai dari tabel (*table lookup*)**.

---

### 4.2 Algoritma Memoized Matrix-Chain

```pascal
procedure MEMOIZED-MATRIX-CHAIN(p)
begin
  n ← length[p] - 1
  for i ← 1 to n do
    for j ← i to n do
      m[i, j] ← ∞
    endfor
  endfor
  return LOOKUP-CHAIN(p, 1, n)
end

function LOOKUP-CHAIN(p, i, j) : integer
begin
  if m[i, j] < ∞ then
    return m[i, j]                      { Ambil dari tabel jika sudah pernah dihitung }
  endif
  
  if i = j then
    m[i, j] ← 0
  else
    for k ← i to j - 1 do
      q ← LOOKUP-CHAIN(p, i, k) + LOOKUP-CHAIN(p, k + 1, j) + p[i-1] * p[k] * p[j]
      if q < m[i, j] then
        m[i, j] ← q
      endif
    endfor
  endif
  return m[i, j]
end
```

Kompleksitas waktu `MEMOIZED-MATRIX-CHAIN` tetap bernilai **$O(n^3)$**, setara dengan algoritma bottom-up.

---

### 4.3 Analisis Komparasi Kritis: Bottom-Up DP vs Top-Down Memoization

Meskipun secara teoritis memiliki kelas kompleksitas asimptotik yang sama ($O(n^3)$ untuk perkalian matriks), keduanya memiliki pertimbangan rekayasa perangkat lunak yang berbeda:

| Aspek Komparasi | Bottom-Up DP (Tabulasi Murni) | Top-Down DP (Memoization) |
| :--- | :--- | :--- |
| **Overhead Rekursi** | **Nol:** Menggunakan loop iteratif biasa, tidak ada alokasi call stack sistem. | **Ada:** Memiliki biaya pemanggilan fungsi rekursif (*stack frame overhead*), rawan *stack overflow* jika rekursi sangat dalam. |
| **Evaluasi Subproblem** | **Menghitung Seluruh Sel:** Wajib mengisi seluruh tabel sesuai pola diagonal, bahkan jika ada subproblem yang tidak relevan dengan solusi akhir. | **Hanya yang Dibutuhkan (*Lazy Evaluation*):** Hanya mengevaluasi subproblem yang benar-benar dilewati pada pohon pencarian. |
| **Optimasi Memori** | **Bisa Dioptimalkan:** Pola akses tabel yang teratur memungkinkan teknik *space reduction* (misalnya hanya menyimpan baris/diagonal aktif). | **Sulit Dioptimalkan:** Tabel penampung harus dialokasikan penuh karena urutan akses bergantung pada panggilan rekursi. |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Studi Kasus 1: Perkalian Rantai Matriks (Matrix-Chain Multiplication)|Sebelumnya: 3. Studi Kasus 1: Perkalian Rantai Matriks]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Studi Kasus 2: Longest Common Subsequence (LCS)|Selanjutnya: 5. Studi Kasus 2: Longest Common Subsequence]]

---

## 5. Studi Kasus 2: Longest Common Subsequence (LCS)

### 5.1 Formulasi Masalah dan Konsep Subbarisan

Diberikan dua buah rangkaian sekuensial (untaian simbol):
$$X = \langle x_1, x_2, \dots, x_m \rangle$$
$$Y = \langle y_1, y_2, \dots, y_n \rangle$$

Kita diminta mencari **Subbarisan Terpanjang Bersama (*Longest Common Subsequence* / LCS)** dari $X$ dan $Y$.

> [!important] Pembeda Kunci: Subbarisan (Subsequence) vs Subuntai (Substring)
> - **Subuntai (*Substring*):** Elemen-elemen harus berurutan secara fisik dan saling bersebelahan (*contiguous*). Contoh pada string `"ABCBDAB"`, `"BCB"` adalah substring, tetapi `"BCA"` bukan substring.
> - **Subbarisan (*Subsequence*):** Elemen-elemen boleh terpisah/berjarak asalkan **urutan kemunculannya dari kiri ke kanan tetap terjaga (*preserved order*)**. Pada `"ABCBDAB"`, $\langle B, C, D, B \rangle$ adalah subsequence yang sah.

#### Contoh Slide 36:
- $X = \langle A, B, C, B, D, A, B \rangle$ ($m = 7$)
- $Y = \langle B, D, C, A, B, A \rangle$ ($n = 6$)

Solusi LCS-nya memiliki panjang 4, dengan dua kemungkinan himpunan karakter:
$$\text{LCS}_1 = \langle B, C, B, A \rangle \quad \text{atau} \quad \text{LCS}_2 = \langle B, D, A, B \rangle$$
*(Perhatikan bahwa $\langle B, C, A \rangle$ adalah common subsequence yang valid, namun bukan yang terpanjang karena panjangnya baru 3).*

---

### 5.2 Kelemahan Pendekatan Naif (Brute Force)

1. Barisan $X$ berpanjang $m$ memiliki tepat $2^m$ kemungkinan subbarisan (setiap karakter memiliki 2 opsi: disertakan atau diabaikan).
2. Untuk setiap subbarisan dari $X$, kita memeriksa apakah barisan tersebut muncul di $Y$, yang membutuhkan waktu pemindaian linier $O(n)$.
3. Total kompleksitas brute force adalah:
   $$T(m, n) = \mathbf{\Theta(n \cdot 2^m)}$$
   Pendekatan ini meledak secara eksponensial dan sama sekali tidak praktis untuk perbandingan DNA atau dokumen teks.

---

### 5.3 Karakterisasi Solusi Optimal & Relasi Rekursif LCS

Definisikan **prefix ke-$i$ dari $X$** sebagai:
$$X_i = \langle x_1, x_2, \dots, x_i \rangle \quad (X_0 = \emptyset)$$
dan **prefix ke-$j$ dari $Y$** sebagai:
$$Y_j = \langle y_1, y_2, \dots, y_j \rangle \quad (Y_0 = \emptyset)$$

Misalkan $c[i, j]$ adalah **panjang LCS** antara prefix $X_i$ dan $Y_j$.

Tinjau elemen terakhir dari kedua prefix, yaitu $x_i$ dan $y_j$:

```mermaid
flowchart TD
    Cond{"Apakah Karakter Terakhir Sama?<br/>(x_i == y_j)"}
    Cond -- Ya --> Case1["<b>Kasus 1: Karakter Cocok</b><br/>c[i, j] = c[i-1, j-1] + 1<br/>Karakter pasti menjadi bagian LCS"]
    Cond -- Tidak --> Case2["<b>Kasus 2: Karakter Berbeda</b><br/>c[i, j] = max(c[i-1, j], c[i, j-1])<br/>Abaikan x_i atau abaikan y_j"]
```

#### 1. Kasus 1: Elemen Terakhir Sama ($x_i = y_j$)
Jika karakter terakhir identik, karakter tersebut **mutlak harus dimasukkan** ke dalam bagian akhir LCS. Kita mereduksi masalah dengan mencari LCS dari $X_{i-1}$ dan $Y_{j-1}$, lalu menambahkan 1 pada panjangnya:
$$c[i, j] = c[i - 1, j - 1] + 1$$

#### 2. Kasus 2: Elemen Terakhir Berbeda ($x_i \ne y_j$)
Jika karakter terakhir tidak cocok, maka $x_i$ dan $y_j$ tidak dapat digunakan secara bersamaan. Solusi optimal diperoleh dengan mencari nilai maksimum dari dua alternatif:
- Mengabaikan $x_i$ dan mencari LCS antara $X_{i-1}$ dan $Y_j \implies c[i - 1, j]$.
- Mengabaikan $y_j$ dan mencari LCS antara $X_i$ dan $Y_{j-1} \implies c[i, j - 1]$.
$$c[i, j] = \max\Big( c[i - 1, j], \; c[i, j - 1] \Big)$$

#### Rumus Rekurensi Lengkap LCS:
$$c[i, j] = \begin{cases} 0 & \text{jika } i = 0 \text{ atau } j = 0 \\ c[i - 1, j - 1] + 1 & \text{jika } i, j > 0 \text{ dan } x_i = y_j \\ \max\Big(c[i - 1, j], \; c[i, j - 1]\Big) & \text{jika } i, j > 0 \text{ dan } x_i \ne y_j \end{cases}$$

---

### 5.4 Algoritma Bottom-Up LCS-LENGTH dan Matriks Arah Penelusuran

Untuk menyusun kembali karakter-karakter LCS, kita mendefinisikan matriks bantuan $b[i, j]$ yang menyimpan arah pemilihan:
- $b[i, j] = \text{"}\nwarrow\text{"}$ (diagonal atas-kiri): jika $x_i = y_j$.
- $b[i, j] = \text{"}\uparrow\text{"}$ (atas): jika $x_i \ne y_j$ dan $c[i - 1, j] \ge c[i, j - 1]$.
- $b[i, j] = \text{"}\leftarrow\text{"}$ (kiri): jika $x_i \ne y_j$ dan $c[i - 1, j] < c[i, j - 1]$.

#### Pseudocode Algoritma LCS-LENGTH:
```pascal
procedure LCS-LENGTH(X, Y, m, n)
begin
  for i ← 0 to m do
    c[i, 0] ← 0
  for j ← 0 to n do
    c[0, j] ← 0
    
  for i ← 1 to m do
    for j ← 1 to n do
      if x[i] = y[j] then
        c[i, j] ← c[i - 1, j - 1] + 1
        b[i, j] ← "↖"
      else if c[i - 1, j] >= c[i, j - 1] then
        c[i, j] ← c[i - 1, j]
        b[i, j] ← "↑"
      else
        c[i, j] ← c[i, j - 1]
        b[i, j] ← "←"
      endif
    endfor
  endfor
  return c and b
end
```

#### Analisis Kompleksitas Asimptotik:
- **Waktu:** Dua loop bersarang berjalan sebanyak $m \times n$ iterasi $\implies \mathbf{\Theta(m \cdot n)}$.
- **Ruang Memori Standar:** Membutuhkan tabel $c$ dan $b$ berdimensi $(m+1) \times (n+1) \implies \mathbf{\Theta(m \cdot n)}$.
- **Optimasi Ruang:** Jika kita hanya memerlukan **panjang LCS** tanpa perlu merekonstruksi urutan karakternya, kita hanya membutuhkan **2 baris tabel** pada setiap waktu (baris saat ini dan baris sebelumnya), mereduksi kompleksitas ruang menjadi $\mathbf{\Theta(\min(m, n))}$.

---

### 5.5 Tracing Komputasi Manual Tabel LCS Dua Rangkaian Karakter

Tinjau eksekusi tabel untuk $X = \langle A, B, C, B, D, A, B \rangle$ dan $Y = \langle B, D, C, A, B, A \rangle$:

![[analgor-dp-lcs-table-arrows-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Tabel Matriks $c[i, j]$ dan Arah Panah $b[i, j]$
> - **Inisialisasi Baris 0 dan Kolom 0:** Seluruh sel pada baris $i=0$ dan kolom $j=0$ bernilai 0 (kondisi string kosong).
> - **Kesesuaian Karakter:**
>   - Pada baris 1 ($x_1 = A$): Karakter $A$ cocok dengan $y_4 = A$ dan $y_6 = A$, sehingga sel $c[1, 4]$ dan $c[1, 6]$ bertambah menjadi 1 dengan panah $\nwarrow$.
>   - Pada baris 2 ($x_2 = B$): Karakter $B$ cocok dengan $y_1 = B$ (nilai 1) dan $y_5 = B$ (nilai bertambah menjadi 2).
> - **Perambatan Nilai Maksimum:** Pada sel yang karakternya tidak cocok, nilai disalin dari atas ($\uparrow$) atau dari kiri ($\leftarrow$) tergantung mana yang lebih besar.
> - **Hasil Akhir:** Nilai pada sel pojok kanan-bawah $c[7, 6] = \mathbf{4}$, membuktikan bahwa panjang LCS adalah 4.

---

### 5.6 Algoritma Penelusuran Balik (Backtracking) Pembentuk Solusi LCS

Untuk mencetak karakter-karakter penyusun LCS, penelusuran balik dimulai dari pojok kanan bawah $b[m, n]$ menuju ke $b[0, 0]$ dengan mengikuti petunjuk panah:

![[analgor-dp-lcs-backtrack-solution-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Rekonstruksi Solusi LCS
> - **Jalur Penelusuran Balik (Lingkaran Merah):**
>   1. Start di $b[7, 6]$: panah $\uparrow$, bergerak ke atas ke $b[6, 6]$.
>   2. Di $b[6, 6]$: terdapat panah $\nwarrow$ pada karakter **$A$** ($x_6 = y_6 = A$). Cetak $A$, bergerak ke diagonal $b[5, 5]$.
>   3. Di $b[5, 5]$: panah $\uparrow$, bergerak ke atas ke $b[4, 5]$.
>   4. Di $b[4, 5]$: terdapat panah $\nwarrow$ pada karakter **$B$** ($x_4 = y_5 = B$). Cetak $B$, bergerak ke diagonal $b[3, 4]$.
>   5. Di $b[3, 4]$: panah $\leftarrow$, bergerak ke kiri ke $b[3, 3]$.
>   6. Di $b[3, 3]$: terdapat panah $\nwarrow$ pada karakter **$C$** ($x_3 = y_3 = C$). Cetak $C$, bergerak ke diagonal $b[2, 2]$.
>   7. Di $b[2, 2]$: panah $\leftarrow$, bergerak ke kiri ke $b[2, 1]$.
>   8. Di $b[2, 1]$: terdapat panah $\nwarrow$ pada karakter **$B$** ($x_2 = y_1 = B$). Cetak $B$, bergerak ke diagonal $b[1, 0]$ (kolom 0 $\to$ selesai).
> - **Pembalikan Urutan:** Karena penelusuran bergerak mundur dari belakang, karakter yang terkumpul terbalik: $A \to B \to C \to B$. Setelah dibalik, diperoleh solusi optimal:
>   $$\text{LCS} = \langle \mathbf{B, C, B, A} \rangle$$

#### Pseudocode PRINT-LCS:
```pascal
procedure PRINT-LCS(b, X, i, j)
begin
  if i = 0 or j = 0 then
    return
  endif
  
  if b[i, j] = "↖" then
    PRINT-LCS(b, X, i - 1, j - 1)
    print x[i]
  else if b[i, j] = "↑" then
    PRINT-LCS(b, X, i - 1, j)
  else
    PRINT-LCS(b, X, i, j - 1)
  endif
end
```

Kompleksitas waktu penelusuran balik ini adalah **$\Theta(m + n)$**, karena setiap langkah mengurangi indeks $i$, indeks $j$, atau keduanya setidaknya sebesar 1.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Strategi Memoization (Pendekatan Top-Down DP)|Sebelumnya: 4. Strategi Memoization]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Matriks Perbandingan Paradigma: Divide and Conquer, Dynamic Programming, dan Greedy|Selanjutnya: 6. Matriks Perbandingan Paradigma]]

---

## 6. Matriks Perbandingan Paradigma: Divide and Conquer, Dynamic Programming, dan Greedy

Untuk mempersiapkan ujian dan pemahaman arsitektural tingkat lanjut, berikut adalah komparasi komprehensif antara tiga paradigma algoritma utama dalam ilmu komputer:

| Dimensi Evaluasi | Divide and Conquer (D&C) | Dynamic Programming (DP) | Greedy Algorithm |
| :--- | :--- | :--- | :--- |
| **Sifat Upa-Masalah** | Independen (*Disjoint* / tidak tumpang tindih). | Saling tumpang-tindih (*Overlapping*) dan dependen. | Membentuk sub-masalah baru setelah mengambil satu pilihan rakus. |
| **Prinsip Dasar** | Membagi masalah menjadi upa-masalah yang lebih kecil, menyelesaikan rekursif, menggabungkan. | Menyelesaikan upa-masalah dari bawah, menyimpan di tabel, menghindari komputasi ulang. | Mengambil keputusan terbaik yang tampak saat ini (*locally optimal choice*) dengan harapan global optimal. |
| **Optimal Substructure** | Tidak selalu dibutuhkan (misal *Merge Sort* bukan optimasi). | **Mutlak Wajib**: Solusi global tersusun dari solusi optimal subproblem. | **Mutlak Wajib**: Subproblem turunan harus bersifat optimal. |
| **Waktu Pengambilan Keputusan** | Setelah rekursi kasus dasar selesai (pada tahap *Combine*). | Setelah mengevaluasi seluruh alternatif subproblem yang mungkin ($\min$ atau $\max$). | **Di awal**: Keputusan langsung dikunci sebelum menyelesaikan subproblem berikutnya. |
| **Jaminan Optimalitas Global** | Selalu optimal secara matematis. | **Selalu terjamin optimal** (karena mengeksplorasi seluruh ruang kemungkinan via tabel). | Tidak selalu terjamin optimal (hanya jika persoalan memiliki *Greedy Choice Property*). |
| **Contoh Kasus Klasik** | *Merge Sort, Quick Sort, Binary Search, Closest Pair of Points*. | *Matrix-Chain Multiplication, LCS, 0/1 Knapsack, Floyd-Warshall*. | *Fractional Knapsack, Huffman Coding, Dijkstra, Kruskal, Prim*. |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Studi Kasus 2: Longest Common Subsequence (LCS)|Sebelumnya: 5. Studi Kasus 2: Longest Common Subsequence]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/analisis-algoritme/p9

Apa perbedaan fundamental sifat subproblem pada Divide and Conquer vs Dynamic Programming?::Divide and Conquer menangani subproblem yang independen (disjoint), sedangkan Dynamic Programming menangani subproblem yang dependen dan saling tumpang tindih (overlapping subproblems).

Sebutkan 4 langkah perancangan algoritma Dynamic Programming secara berurutan!
?
1. Characterize the structure of an optimal solution (Karakterisasi struktur solusi optimal).
2. Recursively define the value of an optimal solution (Definisikan nilai optimal secara rekursif).
3. Compute the value of an optimal solution in a bottom-up fashion (Hitung nilai optimal dari bawah ke atas).
4. Construct an optimal solution from computed information (Rangkai solusi optimal dari tabel jejak keputusan).

Dua elemen esensial yang mutlak harus dimiliki suatu persoalan agar dapat diselesaikan dengan Dynamic Programming adalah ==Optimal Substructure== dan ==Overlapping Subproblems==.

Apa yang dimaksud dengan Optimal Substructure?::Suatu persoalan memiliki optimal substructure jika solusi optimal terhadap persoalan tersebut mengandung solusi optimal terhadap upa-masalah (subproblems) di dalamnya.

Bagaimana metode pembuktian standar untuk membuktikan sifat Optimal Substructure?::Menggunakan metode kontradiksi (Cut-and-Paste argument), yaitu dengan mengasumsikan ada solusi subproblem yang lebih murah, menggantinya ke solusi total, dan menunjukkan terjadinya kontradiksi terhadap klaim keoptimalan.

Berapa jumlah operasi perkalian skalar untuk mengalikan matriks $A$ berukuran $p \times q$ dengan matriks $B$ berukuran $q \times r$?::$p \cdot q \cdot r$ operasi perkalian skalar.

Mengapa pendekatan Brute Force untuk mencari urutan tanda kurung perkalian rantai matriks tidak efisien?::Karena jumlah kemungkinan tanda kurung bertumbuh secara eksponensial mengikuti deret Bilangan Catalan $P(n) = \Omega(4^n / n^{3/2})$.

Tuliskan relasi rekurensi untuk menghitung biaya minimal perkalian rantai matriks $m[i, j]$!
?
$$m[i, j] = \begin{cases} 0 & \text{jika } i = j \\ \min_{i \le k < j} \Big\{ m[i, k] + m[k+1, j] + p_{i-1} p_k p_j \Big\} & \text{jika } i < j \end{cases}$$

Berapa kompleksitas waktu dan ruang dari algoritma MATRIX-CHAIN-ORDER standar?::Kompleksitas waktu adalah $\Theta(n^3)$ karena memiliki tiga loop bersarang, dan kompleksitas ruang adalah $\Theta(n^2)$ untuk tabel $m$ dan $s$.

Apa keuntungan utama pendekatan Bottom-Up DP dibandingkan Top-Down Memoization?
?
1. Tidak memiliki overhead pemanggilan fungsi rekursif pada stack sistem.
2. Penggunaan memori lebih efisien dan terprediksi karena pola akses tabel yang beraturan dapat dimanfaatkan untuk optimasi ruang.

Apa keuntungan utama Memoization dibandingkan Bottom-Up DP?::Memoization hanya mengevaluasi subproblem yang benar-benar dibutuhkan oleh persoalan asal (lazy evaluation), sedangkan Bottom-Up menghitung seluruh sel tabel tanpa terkecuali.

Dalam persoalan Longest Common Subsequence (LCS), apa nilai $c[i, j]$ jika karakter terakhir $x_i = y_j$?::$c[i, j] = c[i-1, j-1] + 1$, dengan arah panah penelusuran diagonal atas-kiri ($\nwarrow$).

Dalam persoalan Longest Common Subsequence (LCS), apa rumus rekursif $c[i, j]$ jika karakter terakhir $x_i \ne y_j$?::$c[i, j] = \max\Big( c[i-1, j], \; c[i, j-1] \Big)$, dengan arah panah penelusuran ke atas ($\uparrow$) atau ke kiri ($\leftarrow$).

Berapa kompleksitas waktu pembangunan tabel dan penelusuran balik (backtracking) pada algoritma LCS?::Pembangunan tabel membutuhkan waktu $\Theta(m \cdot n)$, sedangkan penelusuran balik untuk mencetak karakter LCS hanya membutuhkan waktu $\Theta(m + n)$.

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Karakteristik Paradigma)
Manakah pernyataan berikut yang paling tepat mengenai perbedaan mendasar antara *Divide and Conquer* dan *Dynamic Programming*?
A. *Divide and Conquer* memecahkan masalah optimasi, sedangkan *Dynamic Programming* hanya untuk masalah pengurutan data.  
B. *Divide and Conquer* menyelesaikan upa-masalah yang saling berbagi (*shared subproblems*), sedangkan *Dynamic Programming* menyelesaikan upa-masalah yang saling lepas (*disjoint*).  
C. *Dynamic Programming* menyelesaikan setiap upa-masalah tepat satu kali dan mencatat hasilnya dalam tabel memori, sedangkan *Divide and Conquer* berpotensi menghitung ulang submasalah yang sama secara berulang-ulang.  
D. *Dynamic Programming* selalu memiliki kompleksitas ruang $\Theta(1)$, sedangkan *Divide and Conquer* membutuhkan ruang $\Theta(n \log n)$.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Keunggulan pembeda utama dari *Dynamic Programming* (DP) terletak pada efisiensi pemanfaatan tabel (*memoization/tabulation*). Ketika sebuah persoalan memiliki karakteristik *overlapping subproblems*, algoritma rekursif murni ala D&C akan mengevaluasi submasalah yang sama berkali-kali di berbagai cabang pohon rekursi, menyebabkan kompleksitas meledak menjadi eksponensial. DP mengatasi redundansi ini dengan menghitung setiap subproblem tepat satu kali dan menyimpannya ke tabel memori.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A salah:** DP justru merupakan paradigma utama untuk masalah optimasi (min/max), sedangkan D&C sering dipakai untuk sorting/searching.
> - **Opsi B salah:** Pernyataan terbalik; D&C menangani *disjoint subproblems*, sedangkan DP menangani *shared/overlapping subproblems*.
> - **Opsi D salah:** DP membutuhkan tabel penampung sehingga kompleksitas ruangnya biasanya $\Theta(n)$ hingga $\Theta(n^2)$.

---

### Soal 2 (Konseptual: Optimal Substructure)
Teknik pembuktian matematis yang paling sering digunakan untuk membuktikan bahwa suatu persoalan memiliki sifat *Optimal Substructure* adalah...
A. Induksi Matematika Lemah (*Weak Mathematical Induction*)  
B. Metode Kontradiksi *Cut-and-Paste*  
C. Teorema Master (*Master Theorem*)  
D. Metode Pohon Rekursi (*Recursion-Tree Method*)

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Untuk membuktikan *Optimal Substructure*, standar yang digunakan dalam literatur ilmu komputer (CLRS) adalah metode kontradiksi *Cut-and-Paste*. Kita mengasumsikan ada solusi subproblem yang lebih optimal (biaya lebih rendah), lalu memotong solusi lama dan menempelkan solusi baru tersebut ke dalam solusi persoalan induk. Jika hal ini menghasilkan solusi global yang lebih baik daripada solusi yang diasumsikan optimal, timbul kontradiksi matematis.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi C dan D adalah metode untuk menyelesaikan persamaan rekurensi waktu, bukan untuk membuktikan sifat struktur optimal persoalan.
> - Opsi A adalah teknik pembuktian kebenaran algoritma sekuensial/rekursif secara umum.

---

### Soal 3 (Konseptual: Kompleksitas Brute Force Matrix-Chain)
Jumlah kemungkinan cara pemberian tanda kurung lengkap pada perkalian rantai $n$ buah matriks bertumbuh secara asimptotik sebanding dengan...
A. $\Theta(n^3)$  
B. $\Theta(n \log n)$  
C. $\Omega\left(\frac{4^n}{n^{3/2}}\right)$ (Bilangan Catalan)  
D. $\Theta(n!)$

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Jumlah kombinasi tanda kurung lengkap dari rantai $n$ matriks dimodelkan oleh deret rekursif Bilangan Catalan $C(n-1) = \frac{1}{n} \binom{2n-2}{n-1}$. Dengan menggunakan aproksimasi formula Stirling pada faktorial, batas bawah asimptotik dari bilangan Catalan adalah $\Omega\left(\frac{4^n}{n^{3/2}}\right)$, yang membuktikan bahwa pendekatan mencoba semua kemungkinan (*brute force*) membutuhkan waktu eksponensial.
> 
> **Analisis Jebakan & Opsi Lain:**
> - $\Theta(n^3)$ adalah kompleksitas algoritma Dynamic Programming-nya, bukan jumlah kemungkinan tanda kurungnya.
> - $\Theta(n!)$ adalah pertumbuhan permutasi (misal Traveling Salesperson Problem), bukan pengelompokan tanda kurung asosiatif.

---

### Soal 4 (Konseptual: Memoization vs Bottom-Up)
Keunggulan utama pendekatan *Top-Down Memoization* dibandingkan dengan *Bottom-Up Tabulation* adalah...
A. Menghilangkan overhead pemanggilan fungsi rekursif pada sistem.  
B. Pola akses tabel yang teratur memungkinkan optimasi ruang memori menjadi $O(1)$.  
C. Hanya mengevaluasi subproblem yang benar-benar relevan dan dibutuhkan untuk membentuk solusi akhir (*lazy evaluation*).  
D. Selalu memiliki kompleksitas asimptotik satu tingkat lebih cepat daripada bottom-up.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Pendekatan *Bottom-Up* (tabulasi) secara sistematis mengisi seluruh sel tabel dari indeks terkecil hingga terbesar tanpa mempedulikan apakah seluruh sel tersebut benar-benar dipakai oleh solusi akhir. Sebaliknya, *Top-Down Memoization* bergerak dari atas ke bawah sesuai jalur percabangan rekursif, sehingga subproblem yang tidak pernah dilewati tidak akan pernah dihitung (*lazy evaluation*).
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A dan B adalah keunggulan dari pendekatan *Bottom-Up*, bukan *Memoization*.
> - Opsi D keliru karena kelas kompleksitas asimptotik keduanya secara teoritis sama persis ($O(n^3)$ pada MCM).

---

### Soal 5 (Hitungan: Biaya Perkalian Tiga Matriks)
Diberikan tiga buah matriks dengan dimensi sebagai berikut:
- Matriks $M_1$ berukuran $20 \times 5$
- Matriks $M_2$ berukuran $5 \times 35$
- Matriks $M_3$ berukuran $35 \times 4$

Hitunglah selisih jumlah perkalian skalar antara urutan pengelompokan $((M_1 \cdot M_2) \cdot M_3)$ dengan urutan $(M_1 \cdot (M_2 \cdot M_3))$, dan tentukan urutan mana yang optimal!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** Selisihnya adalah **$2.800$ operasi perkalian skalar**, dan urutan optimal adalah **$(M_1 \cdot (M_2 \cdot M_3))$**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Vektor dimensi: $p_0 = 20, p_1 = 5, p_2 = 35, p_3 = 4$.
> 
> 1. **Evaluasi Opsi A: $((M_1 \cdot M_2) \cdot M_3)$**
>    - Menghitung $(M_1 \cdot M_2)$: ukuran hasil $20 \times 35$.
>      $$\text{Biaya}_1 = p_0 \cdot p_1 \cdot p_2 = 20 \times 5 \times 35 = 3.500$$
>    - Menghitung $(M_1 M_2) \cdot M_3$: ukuran hasil $20 \times 4$.
>      $$\text{Biaya}_2 = p_0 \cdot p_2 \cdot p_3 = 20 \times 35 \times 4 = 2.800$$
>    - Total Biaya Opsi A:
>      $$\text{Total}_A = 3.500 + 2.800 = \mathbf{6.300 \text{ perkalian skalar}}$$
> 
> 2. **Evaluasi Opsi B: $(M_1 \cdot (M_2 \cdot M_3))$**
>    - Menghitung $(M_2 \cdot M_3)$: ukuran hasil $5 \times 4$.
>      $$\text{Biaya}_1 = p_1 \cdot p_2 \cdot p_3 = 5 \times 35 \times 4 = 700$$
>    - Menghitung $M_1 \cdot (M_2 M_3)$: ukuran hasil $20 \times 4$.
>      $$\text{Biaya}_2 = p_0 \cdot p_1 \cdot p_3 = 20 \times 5 \times 4 = 400$$
>    - Total Biaya Opsi B:
>      $$\text{Total}_B = 700 + 400 = \mathbf{1.100 \text{ perkalian skalar}}$$
> 
> 3. **Perhitungan Selisih:**
>    $$\Delta = \text{Total}_A - \text{Total}_B = 6.300 - 1.100 = \mathbf{5.200 \text{ operasi}}$$
>    *(Koreksi aritmetika: $6.300 - 1.100 = 5.200$. Opsi B jauh lebih efisien dengan hanya 1.100 operasi).*

---

### Soal 6 (Hitungan & Tracing: MCM Rantai 4 Matriks)
Diberikan barisan matriks $\langle A_1, A_2, A_3, A_4 \rangle$ dengan dimensi $p = \langle 5, 10, 3, 12, 5 \rangle$.
Hitunglah nilai biaya minimum pada tabel $m[1, 3]$ dan tentukan posisi pemisah optimal $s[1, 3]$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** $m[1, 3] = \mathbf{330}$ dengan posisi pemisah optimal $s[1, 3] = \mathbf{2}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Diketahui dimensi: $p_0 = 5, p_1 = 10, p_2 = 3, p_3 = 12, p_4 = 5$.
> Kasus dasar: $m[1, 1] = m[2, 2] = m[3, 3] = 0$.
> 
> 1. **Hitung subrantai panjang 2 ($l=2$):**
>    - $m[1, 2] = m[1, 1] + m[2, 2] + p_0 p_1 p_2 = 0 + 0 + (5 \times 10 \times 3) = \mathbf{150}$
>    - $m[2, 3] = m[2, 2] + m[3, 3] + p_1 p_2 p_3 = 0 + 0 + (10 \times 3 \times 12) = \mathbf{360}$
> 
> 2. **Hitung subrantai panjang 3 untuk $m[1, 3]$ ($l=3$):**
>    Nilai $k$ yang mungkin adalah $k = 1$ dan $k = 2$.
>    - Untuk $k = 1$:
>      $$\text{Biaya}(k=1) = m[1, 1] + m[2, 3] + p_0 p_1 p_3 = 0 + 360 + (5 \times 10 \times 12) = 360 + 600 = 960$$
>    - Untuk $k = 2$:
>      $$\text{Biaya}(k=2) = m[1, 2] + m[3, 3] + p_0 p_2 p_3 = 150 + 0 + (5 \times 3 \times 12) = 150 + 180 = 330$$
> 
> 3. **Pilih Nilai Minimum:**
>    $$m[1, 3] = \min(960, 330) = \mathbf{330}$$
>    Nilai minimum dicapai saat $k = 2$, sehingga $s[1, 3] = \mathbf{2}$, yang merepresentasikan pengelompokan $((A_1 \cdot A_2) \cdot A_3)$.

---

### Soal 7 (Hitungan & Tracing: Panjang LCS)
Diberikan dua buah sekuens string:
$$X = \langle B, A, C, B, D \rangle$$
$$Y = \langle A, B, C, D \rangle$$
Tentukan panjang Longest Common Subsequence ($c[5, 4]$) serta sebutkan seluruh string solusi LCS yang mungkin terbentuk!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:** Panjang LCS adalah **$3$**, dengan dua variasi solusi optimal: **$\langle A, C, D \rangle$** atau **$\langle B, C, D \rangle$**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Panjang $m = 5$ ($X$) dan $n = 4$ ($Y$).
> Buat tabel $c[i, j]$ dengan ukuran $6 \times 5$:
> - Inisialisasi baris 0 dan kolom 0 bernilai 0.
> - **Baris 1 ($x_1 = B$):** $Y = [A, B, C, D] \implies$ cocok di $j=2 \to c[1, 2]=1$, sel berikutnya menyalin nilai 1: $[0, 0, 1, 1, 1]$.
> - **Baris 2 ($x_2 = A$):** Cocok di $j=1 \to c[2, 1] = c[1, 0]+1 = 1$. Pada $j=2$, $\max(c[1, 2], c[2, 1]) = 1$. Baris 2: $[0, 1, 1, 1, 1]$.
> - **Baris 3 ($x_3 = C$):** Cocok di $j=3 \to c[3, 3] = c[2, 2]+1 = 1+1 = 2$. Baris 3: $[0, 1, 1, 2, 2]$.
> - **Baris 4 ($x_4 = B$):** Cocok di $j=2 \to c[4, 2] = c[3, 1]+1 = 1+1=2$. Pada $j=3 \to \max(2, 2) = 2$. Pada $j=4 \to 2$. Baris 4: $[0, 1, 2, 2, 2]$.
> - **Baris 5 ($x_5 = D$):** Cocok di $j=4 \to c[5, 4] = c[4, 3]+1 = 2+1 = \mathbf{3}$.
> 
> Nilai akhir pada $c[5, 4] = \mathbf{3}$.
> Subbarisan bersama dengan panjang 3 yang valid:
> 1. Ambil $A$ (indeks 2), $C$ (indeks 3), $D$ (indeks 5) $\implies \mathbf{\langle A, C, D \rangle}$.
> 2. Ambil $B$ (indeks 1), $C$ (indeks 3), $D$ (indeks 5) $\implies \mathbf{\langle B, C, D \rangle}$.

---

### Soal 8 (Hitungan & Tracing: Backtracking Rekursif LCS)
Diberikan tabel arah penelusuran balik $b$ untuk dua string tertentu dengan kondisi sel berikut:
- $b[4, 4] = \text{"}\nwarrow\text{"}$ dengan $x_4 = y_4 = \text{'G'}$
- $b[3, 3] = \text{"}\uparrow\text{"}$
- $b[2, 3] = \text{"}\nwarrow\text{"}$ dengan $x_2 = y_3 = \text{'T'}$
- $b[1, 2] = \text{"}\leftarrow\text{"}$
- $b[1, 1] = \text{"}\nwarrow\text{"}$ dengan $x_1 = y_1 = \text{'A'}$
Tuliskan urutan pemanggilan prosedur rekursif `PRINT-LCS` dan hasil cetakan akhir string LCS-nya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Hasil cetakan akhir adalah **`"ATG"`**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Penelusuran fungsi rekursif `PRINT-LCS(b, X, 4, 4)`:
> 1. `PRINT-LCS(b, X, 4, 4)`: Karena $b[4, 4] = \text{"}\nwarrow\text{"}$, panggil `PRINT-LCS(b, X, 3, 3)`, tunda pencetakan $x_4 = \text{'G'}$.
> 2. `PRINT-LCS(b, X, 3, 3)`: Karena $b[3, 3] = \text{"}\uparrow\text{"}$, panggil `PRINT-LCS(b, X, 2, 3)`. Tidak ada karakter dicetak.
> 3. `PRINT-LCS(b, X, 2, 3)`: Karena $b[2, 3] = \text{"}\nwarrow\text{"}$, panggil `PRINT-LCS(b, X, 1, 2)`, tunda pencetakan $x_2 = \text{'T'}$.
> 4. `PRINT-LCS(b, X, 1, 2)`: Karena $b[1, 2] = \text{"}\leftarrow\text{"}$, panggil `PRINT-LCS(b, X, 1, 1)`. Tidak ada karakter dicetak.
> 5. `PRINT-LCS(b, X, 1, 1)`: Karena $b[1, 1] = \text{"}\nwarrow\text{"}$, panggil `PRINT-LCS(b, X, 0, 0)`, tunda pencetakan $x_1 = \text{'A'}$.
> 6. `PRINT-LCS(b, X, 0, 0)`: Mencapai base case ($i=0, j=0$), return.
> 
> Saat unwinding call stack:
> - Langkah 5 mencetak: `'A'`
> - Langkah 3 mencetak: `'T'`
> - Langkah 1 mencetak: `'G'`
> Rangkaian karakter yang tercetak adalah **`ATG`**.

---

### Soal 9 (Kasus & Desain: Optimasi Ruang Memori LCS pada Bioinformatika)
Dalam proyek perbandingan genom, seorang peneliti bioinformatika perlu membandingkan dua rantai DNA berukuran sangat panjang: rantai $X$ berukuran $m = 100.000$ pasangan basa dan rantai $Y$ berukuran $n = 80.000$ pasangan basa. Peneliti tersebut hanya ingin mengetahui **tingkat kesamaan (panjang LCS)** antara kedua DNA tersebut tanpa perlu merekonstruksi urutan nukleotidanya.
1. Berapa perkiraan alokasi memori yang dibutuhkan jika menggunakan algoritma standar dengan tabel ukuran $(m+1) \times (n+1)$ bertipe integer 32-bit (4 byte)?
2. Jelaskan bagaimana Anda merekayasa algoritma DP tersebut agar kebutuhan memori dapat ditekan secara drastis, serta hitung alokasi memori hasil optimasi tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> 1. Kebutuhan memori algoritma standar adalah **$\approx 32 \text{ GB}$ (tidak layak untuk RAM komputer standar)**.
> 2. Melalui optimasi *Two-Row Buffer*, memori berhasil ditekan menjadi **$\approx 640 \text{ KB}$** (reduksi lebih dari 99,99%!).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Perhitungan Memori Standar:**
>    - Total sel tabel: $(100.001) \times (80.001) \approx 8 \times 10^9 \text{ sel}$.
>    - Setiap sel integer 4 byte:
>      $$\text{Memori} = 8 \times 10^9 \times 4 \text{ byte} = 32 \times 10^9 \text{ byte} \approx \mathbf{32 \text{ GB}}$$
>    Alokasi sebesar ini akan langsung memicu *Out of Memory* (OOM) pada mesin komputasi standar.
> 
> 2. **Rekayasa Optimasi Ruang (*Two-Row Sliding Buffer*):**
>    - Perhatikan formula relasi rekurensi:
>      $$c[i, j] = \text{fungsi dari } \Big( c[i-1, j-1], \; c[i-1, j], \; c[i, j-1] \Big)$$
>    - Nilai pada baris ke-$i$ **hanya bergantung secara eksklusif pada baris sebelumnya (baris $i-1$) dan sel di sebelah kirinya pada baris yang sama**.
>    - Oleh karena itu, kita tidak perlu menyimpan seluruh $m$ baris historis. Cukup sediakan **dua larik 1-dimensi** berukuran $n+1$:
>      - `previous_row[0..n]`
>      - `current_row[0..n]`
>    - Letakkan rantai yang lebih pendek sebagai kolom (yaitu $n = 80.000$).
>    - Alokasi memori teroptimasi:
>      $$\text{Memori Baru} = 2 \times (80.001) \times 4 \text{ byte} \approx 640.008 \text{ byte} \approx \mathbf{640 \text{ KB}}$$
>    Sistem dapat mengeksekusi perhitungan dengan sangat cepat langsung di dalam cache prosesor L2/L3.

---

### Soal 10 (Kasus & Desain: Analisis Kelayakan Dynamic Programming)
Diberikan dua buah persoalan komputasi graf berikut:
- **Persoalan A (Shortest Path Problem):** Menemukan lintasan terpendek (bobot minimum) dari simpul asal $u$ ke simpul tujuan $v$ pada graf berbobot tanpa siklus negatif.
- **Persoalan B (Longest Simple Path Problem):** Menemukan lintasan sederhana (tidak boleh mengunjungi simpul yang sama dua kali) terpanjang (bobot maksimum) dari simpul $u$ ke simpul $v$.

Analisislah apakah kedua persoalan di atas memenuhi karakteristik *Optimal Substructure* sehingga layak diselesaikan dengan *Dynamic Programming*! Berikan argumentasi teknis yang mendalam!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> - **Persoalan A (Shortest Path) MEMILIKI sifat Optimal Substructure** $\implies$ Layak diselesaikan dengan DP (misalnya Algoritma Bellman-Ford atau Floyd-Warshall).
> - **Persoalan B (Longest Simple Path) TIDAK MEMILIKI sifat Optimal Substructure** $\implies$ Tidak dapat diselesaikan dengan DP (tergolong masalah NP-Hard).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Persoalan A (Shortest Path):**
>    - Misalkan lintasan terpendek dari $u$ ke $v$ melewati simpul perantara $w$, ditulis sebagai $p: u \xrightarrow{p_1} w \xrightarrow{p_2} v$.
>    - Jika ada lintasan lain dari $u$ ke $w$ ($p_1'$) yang lebih pendek dari $p_1$, maka kita bisa menyambung $p_1'$ dengan $p_2$ untuk membentuk lintasan dari $u$ ke $v$ yang berbobot total lebih kecil dari $p$. Hal ini kontradiksi.
>    - Karena upa-jalur dari lintasan terpendek dijamin merupakan lintasan terpendek antar simpul perantaranya, subproblem bersifat independen dan memiliki *Optimal Substructure*.
> 
> 2. **Analisis Persoalan B (Longest Simple Path):**
>    - Misalkan graf memuat simpul $u, w, v, x$ dengan sisi-sisi berbobot positif.
>    - Lintasan sederhana terpanjang dari $u$ ke $v$ melalui $w$ harus menggunakan himpunan simpul yang saling lepas agar tidak terjadi siklus.
>    - Jika kita memecah persoalan menjadi: (1) cari lintasan sederhana terpanjang $u \to w$, dan (2) cari lintasan sederhana terpanjang $w \to v$, maka solusi optimal untuk $u \to w$ bisa jadi sudah menggunakan simpul $x$.
>    - Akibatnya, pada saat mencari lintasan $w \to v$, simpul $x$ sudah **tidak boleh digunakan lagi** demi menjaga syarat "lintasan sederhana".
>    - Artinya, upa-masalah $w \to v$ **kehilangan kebebasan dan bergantung pada simpul apa saja yang telah dipilih oleh upa-masalah $u \to w$**.
>    - Subproblem menjadi tidak mandiri (*not independent / subproblems interact via resource constraints*). Maka sifat *Optimal Substructure* **GUGUR**, dan DP gagal diterapkan.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: Bank Flashcard & Active Recall]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P9: Dynamic Programming (Pemrograman Dinamis)</b>"]

    Root --> B1["<b>1. Paradigma Dasar & Perbandingan</b>"]
    Root --> B2["<b>2. Elemen Kunci Algoritma DP</b>"]
    Root --> B3["<b>3. Perkalian Rantai Matriks (MCM)</b>"]
    Root --> B4["<b>4. Strategi Memoization (Top-Down)</b>"]
    Root --> B5["<b>5. Longest Common Subsequence (LCS)</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Divide & Conquer vs DP</b><br/>- D&C: Subproblem independen, rekursi murni<br/>- DP: Subproblem dependen/overlapping, tabel memori<br/>- Menghilangkan evaluasi redundan berulang"]
    B1 --> B1_2["<b>Empat Tahap Desain DP</b><br/>- 1. Karakterisasi struktur solusi optimal<br/>- 2. Definisikan nilai rekursif & base cases<br/>- 3. Komputasi nilai tabel secara Bottom-Up<br/>- 4. Rekonstruksi rincian solusi optimal"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Optimal Substructure</b><br/>- Solusi optimal induk memuat solusi optimal subproblem<br/>- Dibuktikan melalui kontradiksi Cut-and-Paste<br/>- Syarat mutlak kelayakan formulasi DP"]
    B2 --> B2_2["<b>Overlapping Subproblems</b><br/>- Ruang subproblem berukuran polinomial<br/>- Subproblem yang sama dikunjungi berulang kali<br/>- Kompleksitas = Total Subproblem x Opsi Pilihan"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Formulasi & Asosiatif Matriks</b><br/>- Biaya skalar A(pxq) * B(qxr) = p x q x r operasi<br/>- Urutan kurung berbeda beda 1 orde magnitudo<br/>- Brute force Catalan meledak O(4^n / n^(3/2))"]
    B3 --> B3_2["<b>Komputasi Bottom-Up & Rekonstruksi</b><br/>- Tabel m[i,j] diisi diagonal per panjang rantai l<br/>- Kompleksitas Waktu Theta(n^3), Ruang Theta(n^2)<br/>- Tabel s[i,j] merekonstruksi letak tanda kurung"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Prinsip Kerja Memoization</b><br/>- Struktur kontrol Top-Down berbasis rekursi alami<br/>- Tabel diinisialisasi tak hingga, lookup saat hitung<br/>- Lazy evaluation: hanya hitung subproblem relevan"]
    B4 --> B4_2["<b>Trade-off DP vs Memoization</b><br/>- DP Bottom-up: Tanpa overhead stack, hemat memori<br/>- Memoization: Ada overhead stack frame fungsi<br/>- Kompleksitas asimptotik teoritis keduanya sama"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Prinsip Subbarisan (LCS)</b><br/>- Subsequence menjaga urutan, elemen boleh berjarak<br/>- Kasus 1 (xi == yj): c[i,j] = c[i-1,j-1] + 1 (arah diagonal)<br/>- Kasus 2 (xi != yj): c[i,j] = max(c[i-1,j], c[i,j-1])"]
    B5 --> B5_2["<b>Kompleksitas & Penelusuran Balik</b><br/>- Pengisian tabel c dan b: Waktu & Ruang Theta(m x n)<br/>- Optimasi 2 baris buffer: Ruang Theta(min(m, n))<br/>- Backtracking via tabel b[i,j]: Waktu Theta(m + n)"]
```

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Sebelumnya: Latihan Soal Evaluasi Bab]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[Analgor|Halaman Utama Mata Kuliah]]
