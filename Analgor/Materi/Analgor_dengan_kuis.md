# **📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi**

> [!abstract] Ringkasan Eksekutif
> Catatan akademis ini menguraikan paradigma fundamental **analisis algoritme (*analysis of algorithms*)** sebagai disiplin ilmu untuk mengevaluasi efisiensi dan kebenaran solusi komputasi secara objektif dan bebas dari ketergantungan mesin (*machine-independent*). Pembahasan diawali dengan dekonstruksi trade-off antara **kebenaran (*correctness*)** dan **efisiensi (*efficiency*)** di bawah batasan sumber daya fisik (*bounded resources*), membuktikan secara kuantitatif mengapa keunggulan perangkat keras mutakhir tidak berdaya melawan keburukan kompleksitas algoritme. Selanjutnya, dipaparkan model estimasi waktu berbasis biaya operasi primitif serta **enam perkakas matematika utama (*The 6 Mathematical Toolboxes*)**—mencakup aljabar suku dominan, deret dan notasi sigma, kombinatorika, teori peluang kasus rata-rata, logika proposisi, dan taksonomi teknik pembuktian formal—yang berpuncak pada pembuktian kebenaran program melalui metode **invarian gelung (*loop invariant*)** dan induksi matematika.

---

## **📑 Daftar Isi**

- [[#1. Pengantar Analisis Algoritme dan Urgensi Efisiensi]]
  - [[#1.1 Definisi Formal dan Karakteristik Esensial Algoritme]]
  - [[#1.2 Paradoks Kebenaran vs Efisiensi (Correctness vs Efficiency)]]
  - [[#1.3 Sumber Daya Terbatas (Bounded Resources)]]
  - [[#1.4 Studi Kasus: Mengapa Spesifikasi Tinggi Tidak Selalu Lebih Cepat?]]
  - [[#Kuis Interaktif Subbab 1: Pengantar Analisis Algoritme dan Urgensi Efisiensi]]
- [[#2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]
  - [[#2.1 Kelemahan Pendekatan Naif (Naïve Benchmarking Approach)]]
  - [[#2.2 Prinsip Laju Pertumbuhan Beban Kerja (Amount of Work as Input Grows)]]
  - [[#2.3 Lima Kriteria Utama Evaluasi Algoritme]]
  - [[#Kuis Interaktif Subbab 2: Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)]]
- [[#3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]
  - [[#3.1 Operasi Sekuensial Sederhana]]
  - [[#3.2 Struktur Percabangan Sederhana (Simple If-Statement)]]
  - [[#3.3 Struktur Perulangan Tunggal (Simple Loop)]]
  - [[#3.4 Struktur Perulangan Bersarang Simetris (Nested Loop)]]
  - [[#3.5 Masalah Perulangan Dependen (Triangular Loop Problem)]]
  - [[#3.6 Urgensi Matematika sebagai Alat Bantu Analisis (Mathematical Toolbox)]]
  - [[#Kuis Interaktif Subbab 3: Model Waktu Eksekusi Teoretis (Cost and Frequency Model)]]
- [[#4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]
  - [[#4.1 Toolbox 1: Aljabar dan Suku Dominan (Dominant Term Analysis)]]
  - [[#4.2 Toolbox 2: Barisan, Deret, dan Notasi Sigma]]
  - [[#4.3 Toolbox 3: Kombinatorika dan Ukuran Ruang Pencarian]]
  - [[#4.4 Toolbox 4: Teori Probabilitas dan Analisis Kasus Rata-rata]]
  - [[#4.5 Toolbox 5: Logika Matematika dan Struktur Argumen]]
  - [[#4.6 Toolbox 6: Taksonomi Teknik Pembuktian Matematis]]
  - [[#Kuis Interaktif Subbab 4: Enam Perangkat Matematika (The 6 Mathematical Toolboxes)]]
- [[#5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]
  - [[#5.1 Landasan Teoretis Metode Loop Invariant]]
  - [[#5.2 Tiga Pilar Invariant: Inisialisasi, Pemeliharaan, dan Terminasi]]
  - [[#5.3 Studi Kasus 1: Algoritme Penjumlahan Elemen Array]]
  - [[#5.4 Studi Kasus 2: Algoritme Pencarian Nilai Maksimum (Find Maximum)]]
  - [[#5.5 Studi Kasus 3: Algoritme Binary Search]]
  - [[#5.6 Studi Kasus 4: Dekrementasi Variabel dan Invariant Jumlah Tetap]]
  - [[#5.7 Studi Kasus 5: Fungsi Kuadrat Akumulatif (SQ Function)]]
  - [[#5.8 Studi Kasus 6: Fungsi Faktorial Iteratif (FAC Function)]]
  - [[#Kuis Interaktif Subbab 5: Pembuktian Kebenaran Algoritme Berbasis Loop Invariant]]
- [[#6. Suplemen Landasan Matematika Komputasi Lanjutan]]
  - [[#6.1 Notasi Selang / Interval]]
  - [[#6.2 Aljabar Eksponen dan Logaritma]]
  - [[#6.3 Formulasi Barisan dan Deret Khusus]]
  - [[#6.4 Analisis Perpotongan Dua Fungsi Linear]]
  - [[#6.5 Logika Proposisi, Tabel Kebenaran, dan Dalil Kesetaraan Lengkap]]
  - [[#6.6 Kaidah Inferensi Deduktif]]
  - [[#6.7 Ragam Teknik Pembuktian Formal (Direct, Contrapositive, Contradiction, Counterexample)]]
  - [[#Kuis Interaktif Subbab 6: Suplemen Landasan Matematika Komputasi Lanjutan]]
- [[#7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]
  - [[#Kuis Interaktif Subbab 7: Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika]]
- [[#8. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1]]
  - [[#8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)]]
  - [[#8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek]]
  - [[#8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan]]
  - [[#8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi]]
  - [[#8.5 Soal 5: Metode dan Ragam Teknik Pembuktian Matematis]]
- [[#9. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]

---

## **1. Pengantar Analisis Algoritme dan Urgensi Efisiensi**

### **1.1 Definisi Formal dan Karakteristik Esensial Algoritme**

> [!info] Definisi Formal Algoritme
> Berdasarkan buku teks klasik *Introduction to Algorithms* (Cormen, Leiserson, Rivest, Stein / CLRS), **algoritme** adalah suatu prosedur komputasi langkah-demi-langkah yang didefinisikan secara presisi (*well-defined computational procedure*), yang mengambil suatu nilai atau himpunan nilai sebagai **masukan (*input*)**, dan menghasilkan suatu nilai atau himpunan nilai sebagai **keluaran (*output*)** dalam jumlah waktu yang terbatas (*finite amount of time*).

Tiga pilar esensial dalam definisi algoritme meliputi:
1. **Step-by-step procedure:** Setiap tahapan instruksi harus bersifat mekanistis, tidak ambigu (*unambiguous*), dan dapat dieksekusi secara deterministik oleh mesin komputasi.
2. **Problem solving:** Algoritme dirancang dengan sasaran spesifik untuk mentransformasikan keadaan awal (*initial state*) menjadi keadaan akhir (*goal state*) yang diinginkan.
3. **Finite amount of time:** Algoritme **wajib berhenti** (*halting/termination guarantee*). Rangkaian instruksi yang mengalami loop tak hingga (*infinite loop*) bukanlah sebuah algoritme yang valid.

```mermaid
flowchart LR
    In["<b>Input Data</b><br/>Himpunan Masukan Valid"] --> Engine["<b>Algoritme Komputasi</b><br/>Prosedur Langkah-demi-Langkah Terbatas"]
    Engine --> Out["<b>Output Data</b><br/>Hasil Solusi yang Tepat"]
    style In fill:#ffebee,stroke:#c62828
    style Engine fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style Out fill:#e8f5e9,stroke:#2e7d32
```

---

### **1.2 Paradoks Kebenaran vs Efisiensi (Correctness vs Efficiency)**

Ketika suatu permasalahan komputasi memiliki berbagai alternatif solusi algoritme ($\text{Algoritme}_1, \text{Algoritme}_2, \dots, \text{Algoritme}_n$), bagaimana seorang arsitek perangkat lunak menentukan pilihan terbaik?

Terdapat dua dimensi evaluasi mendasar:
1. **Kebenaran (*Correctness*):** Apakah algoritme menghasilkan keluaran yang selalu benar untuk setiap konfigurasi masukan yang valid?
2. **Efisiensi (*Efficiency*):** Berapa banyak sumber daya komputasi yang dihabiskan untuk menyelesaikan masalah tersebut seiring bertambahnya skala masukan?

![[analgor-intro-correctness-vs-efficiency-01.png]]

#### Bedah Analitis Ilustrasi Visual:
- **Analogi Jalur Terpendek (*Shortest Path Problem*):**
  - **Masalah yang Sama (*Same Problem*):** Mencari rute optimal dari titik awal (*start*) ke titik tujuan (*finish*).
  - **Algoritme A (*Little Work*):** Menggunakan strategi cerdas (misalnya heuristik atau pemrograman dinamis) sehingga memecahkan masalah hanya dalam beberapa langkah langsung (*a few steps*).
  - **Algoritme B (*Enormous Work*):** Menggunakan pencarian buta (*brute force search*) yang mengeksplorasi seluruh kemungkinan kombinasi percabangan graf yang sangat rumit sebelum menemukan rute akhir.
- **Keluaran Identik (*Same Correct Output*):** Kedua algoritme sama-sama berhasil mencapai piala (*trophy*), yaitu menemukan jalur terpendek yang sah.
- **Kesimpulan Teknis:**
  - *Correctness* menjawab pertanyaan: *"Apakah algoritme ini bekerja dan menghasilkan jawaban yang benar?"*
  - *Efficiency* menjawab pertanyaan: *"Apakah algoritme ini tetap layak dan praktis digunakan saat ukuran masalah membengkak ($n \to \infty$)?"*
  - **A correct algorithm may still be a bad algorithm!** Algoritme yang benar secara matematis dapat menjadi tidak berguna di industri jika membutuhkan waktu komputasi ribuan tahun.

---

### **1.3 Sumber Daya Terbatas (Bounded Resources)**

Dalam dunia nyata, komputer tidak beroperasi dalam ruang hampa tanpa batas. Komputasi selalu terikat oleh hukum fisika dan batasan ekonomi:

> [!warning] Aksioma Sumber Daya Terbatas (*Bounded Resources*)
> Dua sumber daya komputasi paling krusial adalah **Waktu Komputasi (*Computing Time*)** dan **Ruang Memori (*Memory Space*)**:
> - *Computers may be fast, but they are not infinitely fast.* (Komputer mungkin cepat, tetapi kecepatannya tidak tak terbatas).
> - *Memory may be cheap, but it is not free.* (Memori RAM/SSD mungkin murah, tetapi kapasitasnya tidak pernah gratis).

Tugas utama analisis algoritme adalah memastikan bahwa pemanfaatan kedua sumber daya terbatas tersebut dilakukan secara bijaksana (*use them wisely*).

---

### **1.4 Studi Kasus: Mengapa Spesifikasi Tinggi Tidak Selalu Lebih Cepat?**

Asumsi awam yang sering keliru adalah: *"Jika program lambat, cukup beli komputer yang lebih canggih dengan prosesor yang lebih cepat."* Mari kita patahkan asumsi ini melalui studi kasus analitis kuantitatif berikut:

#### Konfigurasi Skenario Pengujian:
- **Komputer A (Super Komputer / High Specs):**
  - Laju Eksekusi Hardware ($R_A$): $1\text{ Miliar } (10^9)\text{ instruksi per detik}$.
  - Algoritme: [[Insertion Sort]] dengan perkiraan fungsi kerja $T_A(n) = 2n^2$ operasi.
- **Komputer B (Komputer Jadul / Low Specs):**
  - Laju Eksekusi Hardware ($R_B$): $10\text{ Juta } (10^7)\text{ instruksi per detik}$ ($100\times$ lebih lambat secara fisik dibanding Komputer A).
  - Algoritme: [[Merge Sort]] dengan perkiraan fungsi kerja $T_B(n) = 50n \log_2 n$ operasi.

---

#### Penurunan Rumus Waktu Eksekusi Riil:

Waktu eksekusi fisik $t(n)$ dirumuskan sebagai rasio total instruksi terhadap laju clock prosesor:

$$t(n) = \frac{T(n)}{R}$$

di mana:
- $t(n)$: Waktu eksekusi dalam satuan detik ($\text{seconds}$).
- $T(n)$: Jumlah total instruksi primitif yang dieksekusi algoritme untuk input berukuran $n$.
- $R$: Laju clock prosesor dalam satuan instruksi per detik ($\text{instructions/second}$).

##### 1. Pengujian untuk $n = 1.000.000$ ($10^6$ angka):
- **Waktu Komputer A (Insertion Sort):**
  $$T_A(10^6) = 2 \cdot (10^6)^2 = 2 \cdot 10^{12}\text{ instruksi}$$
  $$t_A(10^6) = \frac{2 \cdot 10^{12}\text{ instruksi}}{10^9\text{ instruksi/detik}} = 2.000\text{ detik} \approx \mathbf{33,33\text{ menit}}$$

- **Waktu Komputer B (Merge Sort):**
  Diketahui $\log_2(10^6) \approx 19,93 \approx 20$:
  $$T_B(10^6) = 50 \cdot 10^6 \cdot \log_2(10^6) \approx 50 \cdot 10^6 \cdot 20 = 10^9\text{ instruksi}$$
  $$t_B(10^6) = \frac{10^9\text{ instruksi}}{10^7\text{ instruksi/detik}} = 100\text{ detik} \approx \mathbf{1,67\text{ menit}}$$

> **Hasil:** Komputer B yang perangkat kerasnya $100\times$ lebih lambat justru berjalan **$20\times$ lebih cepat** daripada Super Komputer A!

##### 2. Pengujian untuk $n = 10.000.000$ ($10^7$ angka):
- **Waktu Komputer A (Insertion Sort):**
  $$T_A(10^7) = 2 \cdot (10^7)^2 = 2 \cdot 10^{14}\text{ instruksi}$$
  $$t_A(10^7) = \frac{2 \cdot 10^{14}}{10^9} = 200.000\text{ detik} \approx \mathbf{2,31\text{ hari}}$$

- **Waktu Komputer B (Merge Sort):**
  Diketahui $\log_2(10^7) \approx 23,25$:
  $$T_B(10^7) = 50 \cdot 10^7 \cdot 23,25 \approx 1,1625 \cdot 10^{10}\text{ instruksi}$$
  $$t_B(10^7) = \frac{1,1625 \cdot 10^{10}}{10^7} = 1.162,5\text{ detik} \approx \mathbf{19,38\text{ menit}}$$

---

#### Tabel Komparasi Kinerja Nyata:

| Ukuran Masukan ($n$) | Super Komputer A ($2n^2 \text{ pada } 10^9 \text{ ops/s}$) | Komputer Jadul B ($50n \log n \text{ pada } 10^7 \text{ ops/s}$) | Rasio Keunggulan Komputer B |
| :--- | :---: | :---: | :---: |
| **$1$ Juta Angka ($10^6$)** | $2.000\text{ detik } (\approx 33,3\text{ menit})$ | $100\text{ detik } (\approx 1,67\text{ menit})$ | **$20\times$ Lebih Cepat** |
| **$10$ Juta Angka ($10^7$)** | $200.000\text{ detik } (\approx 2,31\text{ hari})$ | $1.162,5\text{ detik } (< 20\text{ menit})$ | **$\approx 172\times$ Lebih Cepat** |

> [!important] Teorema Kritis Desain Komputasi
> Peningkatan performa perangkat keras (*hardware upgrades*) bersifat linear, sedangkan peningkatan efisiensi kelas kompleksitas algoritme bersifat kuadratik/eksponensial. **Algoritme yang superior pada mesin yang lambat akan selalu mengalahkan algoritme yang buruk pada mesin tercepat di dunia ketika ukuran data bertambah besar!**

---

### Kuis Interaktif Subbab 1: Pengantar Analisis Algoritme dan Urgensi Efisiensi

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-01.html]]

---

## **2. Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)**

### **2.1 Kelemahan Pendekatan Naif (Naïve Benchmarking Approach)**

Bagaimana cara membandingkan dua algoritme yang menyelesaikan masalah yang sama?

Pendekatan paling sederhana yang sering dipikirkan pemula adalah **Pendekatan Naif (*Naïve Approach*)**:
1. Implementasikan kedua algoritme ke dalam kode program fisik (misalnya C++ atau Java).
2. Jalankan program di komputer menggunakan dataset uji.
3. Ukur waktu eksekusi menggunakan stopwatch (*wall-clock time* dalam detik/milidetik).

![[analgor-intro-merge-vs-bubble-curve-02.png]]

#### Bedah Analitis Kurva Eksperimen:
- **Sumbu Horizontal (Size of List):** Ukuran array masukan dari $n=5$ hingga $n=105$.
- **Sumbu Vertikal (Time to Sort):** Waktu eksekusi yang dibutuhkan untuk menyelesaikan pengurutan.
- **Divergensi Kurva:**
  - Garis biru (Merge Sort) mendatar mendekati nol pada skala kecil karena efisiensi log-linear.
  - Garis oranye (Bubble Sort) melesat ke atas secara parabolik mengikuti tren kuadratik $n^2$.
- **Mengapa Pendekatan Benchmark Fisik Ini Tidak Cukup Valid Secara Ilmiah?**
  Waktu eksekusi fisik sangat rentan bias (*heavily biased*) karena dipengaruhi oleh banyak variabel pengganggu di luar algoritme:
  - Gaya pemrograman dan kepiawaian programmer mengoptimasi sintaksis.
  - Arsitektur mikro prosesor (lebar bus data, pipeline, cache L1/L2/L3).
  - Optimasi kompiler (flag `-O2`, `-O3`, vectorization).
  - Sistem Operasi dan algoritme penjadwalan proses (*process scheduling*).
  - Beban proses lain (*background daemons*) yang sedang berjalan di RAM.
  - Karakteristik spesifik dari data masukan tertentu.

---

### **2.2 Prinsip Laju Pertumbuhan Beban Kerja (Amount of Work as Input Grows)**

Untuk memperoleh pengukuran yang objektif, kita memerlukan metodologi analisis yang **bebas dari pengaruh mesin (*machine-independent*)**:

![[analgor-intro-machine-independent-analysis-03.png]]

#### Bedah Analitis Diagram Konseptual:
- **Bukan Satuan Detik (*Not: Seconds*):** Waktu detik fisik stopwatch bergantung pada mesin, compiler, OS, dan beban sistem.
- **Melainkan Jumlah Kerja (*Amount of Work as Input Grows*):** Mengukur bagaimana jumlah operasi dasar komputasi bertambah seiring membesarnya ukuran masukan ($n$).
- **Karakteristik Analisis Asimtotik:**
  - Bebas dari spesifikasi mesin fisik (*independent of machine*).
  - Bebas dari trik implementasi bahasa pemrograman (*independent of code details*).
  - Bebas dari fluktuasi nilai input individual (*independent of input values*).
  - Berfokus murni pada **laju pertumbuhan fungsi (*growth rate*)**.

> [!important] Prinsip Inti
> *"We analyze the algorithm, not a particular execution of the program."* (Kita menganalisis algoritmenya, bukan satu kali peristiwa eksekusi fisik dari program tersebut).

---

### **2.3 Lima Kriteria Utama Evaluasi Algoritme**

![[analgor-intro-evaluation-criteria-04.png]]

#### Dekonstruksi 5 Kriteria Evaluasi:
1. **Kebenaran (*Correctness*):**
   Algoritme wajib menghasilkan keluaran yang benar secara deterministik untuk seluruh masukan yang memenuhi spesifikasi prasyarat.
2. **Kompleksitas Waktu (*Time Complexity / Amount of Work Done*):**
   Bagaimana jumlah operasi primitif bertambah ketika ukuran input $n$ membesar menuju tak hingga ($n \to \infty$).
3. **Kompleksitas Ruang (*Space Complexity / Amount of Space Used*):**
   Bagaimana alokasi memori tambahan bertambah seiring membesarnya ukuran masalah.
4. **Kesederhanaan & Kejelasan (*Simplicity / Clarity*):**
   Algoritme harus mudah dipahami, mudah diverifikasi secara formal, mudah diimplementasikan, dan mudah dipelihara (*maintainable*).
5. **Optimalitas (*Optimality*):**
   Di antara seluruh algoritme yang terbukti benar, pilihlah alternatif yang paling efisien berdasarkan kriteria batas bawah matematika masalah tersebut.

---

### Kuis Interaktif Subbab 2: Metodologi Analisis Bebas Mesin (Machine-Independent Analysis)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-02.html]]

---

## **3. Model Waktu Eksekusi Teoretis (Cost and Frequency Model)**

Untuk mengukur efisiensi secara teoritis tanpa bergantung pada mesin fisik, kita mengasumsikan bahwa **setiap operasi dasar komputasi membutuhkan sejumlah biaya waktu konstan $c$**:

### **3.1 Operasi Sekuensial Sederhana**

Setiap penugasan nilai (*assignment*) dan operasi aritmetika membutuhkan waktu konstan:

```text
count = count + 1;  // Biaya (Cost): c1, Frekuensi (Times): 1
sum = sum + count;  // Biaya (Cost): c2, Frekuensi (Times): 1
```

Fungsi total biaya:
$$T(n) = c_1 + c_2 = \Theta(1)$$

---

### **3.2 Struktur Percabangan Sederhana (Simple If-Statement)**

Pada struktur percabangan, kita mengambil pendekatan kasus terburuk (*worst-case*) dengan memperhitungkan cabang yang memiliki biaya terbesar:

```text
if (n < 0)          // Cost: c1, Times: 1
    absval = -n;    // Cost: c2, Times: 1 (jika terpenuhi)
else
    absval = n;     // Cost: c3, Times: 1 (jika else)
```

Fungsi total biaya kasus terburuk:
$$T(n) = c_1 + \max(c_2, c_3) = \Theta(1)$$

---

### **3.3 Struktur Perulangan Tunggal (Simple Loop)**

Tinjau algoritme perulangan tunggal berikut:

```text
i = 1;              // Cost: c1, Times: 1
sum = 0;            // Cost: c2, Times: 1
while (i <= n) {    // Cost: c3, Times: n + 1 (pengujian kondisi henti)
    i = i + 1;      // Cost: c4, Times: n
    sum = sum + i;  // Cost: c5, Times: n
}
```

#### Penurunan Fungsi Biaya:
$$T(n) = c_1(1) + c_2(1) + c_3(n + 1) + c_4(n) + c_5(n)$$
$$T(n) = (c_3 + c_4 + c_5)n + (c_1 + c_2 + c_3)$$

di mana:
- $n$: Ukuran input batas perulangan.
- $(c_3 + c_4 + c_5)$: Konstanta pengali linier.
- $(c_1 + c_2 + c_3)$: Konstanta inisialisasi awal.

Karena suku dengan pangkat tertinggi adalah $n^1$, waktu eksekusi berbanding lurus secara linier terhadap $n$:
$$T(n) = \Theta(n)$$

---

### **3.4 Struktur Perulangan Bersarang Simetris (Nested Loop)**

Tinjau algoritme dengan perulangan bersarang berukuran tetap:

```text
i = 1;              // Cost: c1, Times: 1
sum = 0;            // Cost: c2, Times: 1
while (i <= n) {    // Cost: c3, Times: n + 1
    j = 1;          // Cost: c4, Times: n
    while (j <= n) {// Cost: c5, Times: n * (n + 1)
        sum = sum + i; // Cost: c6, Times: n * n
        j = j + 1;  // Cost: c7, Times: n * n
    }
    i = i + 1;      // Cost: c8, Times: n
}
```

#### Penurunan Fungsi Biaya Kuadratik:
$$T(n) = c_1 + c_2 + c_3(n + 1) + c_4 n + c_5 n(n + 1) + c_6 n^2 + c_7 n^2 + c_8 n$$
$$T(n) = (c_5 + c_6 + c_7)n^2 + (c_3 + c_4 + c_5 + c_8)n + (c_1 + c_2 + c_3)$$

Karena suku tertinggi berpangkat dua, waktu eksekusi berbanding lurus terhadap $n^2$:
$$T(n) = \Theta(n^2)$$

---

### **3.5 Masalah Perulangan Dependen (Triangular Loop Problem)**

Tidak semua algoritme dapat dianalisis hanya dengan mengalikan batas loop secara langsung. Tinjau algoritme di mana batas perulangan dalam bergantung pada indeks perulangan luar:

![[analgor-intro-triangular-loop-execution-05.png]]

```pseudocode
for i = 1 to n:
    for j = 1 to i:
        x = x + 1
```

#### Bedah Analitis Ilustrasi Visual:
- **Pertanyaan Masalah:** Berapa kali operasi primitif `x = x + 1` dieksekusi?
  - Bukan sekadar $n$ kali.
  - Bukan langsung $n^2$ secara naif.
- **Tabel Jejak Eksekusi Baris-demi-Baris:**
  - Saat $i = 1 \implies j \text{ berjalan } 1 \implies \text{dieksekusi } 1 \text{ kali}$.
  - Saat $i = 2 \implies j \text{ berjalan } 1, 2 \implies \text{dieksekusi } 2 \text{ kali}$.
  - Saat $i = 3 \implies j \text{ berjalan } 1, 2, 3 \implies \text{dieksekusi } 3 \text{ kali}$.
  - Saat $i = 4 \implies j \text{ berjalan } 1, 2, 3, 4 \implies \text{dieksekusi } 4 \text{ kali}$.
  - $\dots$
  - Saat $i = n \implies j \text{ berjalan } 1, 2, 3, \dots, n \implies \text{dieksekusi } n \text{ kali}$.
- **Jumlah Total Eksekusi:**
  $$\text{Total Eksekusi} = 1 + 2 + 3 + 4 + \dots + n$$
- **Kesimpulan Teknis:** Kita menghadapi deret bilangan asli segitiga (*triangular numbers*). Menghitung struktur perulangan yang saling bergantung seperti ini menuntut penggunaan perkakas matematika formal.

---

### **3.6 Urgensi Matematika sebagai Alat Bantu Analisis (Mathematical Toolbox)**

![[analgor-intro-math-toolbox-workflow-06.png]]

#### Alur Kerja Rekayasa Analisis Algoritme:
```mermaid
flowchart TD
    A["<b>1. Algoritme Komputasi</b><br/>Kode program / pseudocode"] --> B["<b>2. Hitung Operasi Dasar</b><br/>Petakan pola eksekusi instruksi"]
    B --> C["<b>3. Ekspresi Matematika</b><br/>1 + 2 + ... + n &rarr; Deret / Notasi Sigma"]
    C --> D["<b>4. Bentuk Tertutup Aljabar</b><br/>n(n + 1) / 2"]
    D --> E["<b>5. Analisis Laju Pertumbuhan</b><br/>Penentuan kelas asimtotik &Theta;(n&sup2;)"]

    style A fill:#e1f5fe,stroke:#0288d1
    style B fill:#fff3e0,stroke:#e65100
    style C fill:#f3e5f5,stroke:#7b1fa2
    style D fill:#fffde7,stroke:#fbc02d
    style E fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

> [!important] Posisi Matematika dalam Analisis Algoritme
> *"Mathematics is not the goal of this course. Mathematics is the toolbox for analyzing algorithms."*
> (Matematika bukanlah tujuan akhir dari mata kuliah ini, melainkan kotak perkakas (*toolbox*) yang kita gunakan untuk mengukur performa dan membuktikan kebenaran algoritme secara ilmiah).

---

### Kuis Interaktif Subbab 3: Model Waktu Eksekusi Teoretis (Cost and Frequency Model)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-03.html]]

---

## **4. Enam Perangkat Matematika (The 6 Mathematical Toolboxes)**

### **4.1 Toolbox 1: Aljabar dan Suku Dominan (Dominant Term Analysis)**

Aljabar berfungsi menyederhanakan fungsi biaya yang rumit menjadi bentuk pertumbuhan yang mudah dipahami.

![[analgor-intro-toolbox1-algebra-dominant-term-07.png]]

#### Tahapan Analisis Suku Dominan:
Misalkan perhitungan operasi sebuah algoritme menghasilkan fungsi biaya:
$$T(n) = 3n^2 + 5n + 2$$

1. **Faktorkan fungsi dengan suku berpangkat tertinggi ($n^2$):**
   $$T(n) = n^2 \left(3 + \frac{5}{n} + \frac{2}{n^2}\right)$$

2. **Amati perilaku limit saat $n$ membesar menuju tak hingga ($n \to \infty$):**
   $$\lim_{n \to \infty} \frac{5}{n} = 0 \quad \text{dan} \quad \lim_{n \to \infty} \frac{2}{n^2} = 0$$

3. **Isolasi Suku Dominan:**
   Untuk nilai $n$ yang sangat besar, nilai di dalam kurung mendekati konstanta $3$:
   $$T(n) \approx 3n^2$$

4. **Klasifikasi Notasi Asimtotik:**
   Dalam notasi asimtotik Big-Theta, koefisien konstan diabaikan:
   $$T(n) = \Theta(n^2)$$

---

### **4.2 Toolbox 2: Barisan, Deret, dan Notasi Sigma**

![[analgor-intro-toolbox2-sequence-summation-08.png]]

#### Definisi Konseptual:
- **Barisan (*Sequence*):** Daftar elemen terurut yang memiliki pola tertentu, misalnya barisan bilangan asli $\langle 1, 2, 3, \dots, n \rangle$.
- **Deret (*Series / Summation*):** Hasil penjumlahan dari seluruh elemen barisan: $1 + 2 + 3 + \dots + n$.
- **Notasi Sigma ($\sum$):** Cara ringkas dan formal untuk menuliskan deret penjumlahan:
  $$\sum_{i=1}^n a_i = a_1 + a_2 + a_3 + \dots + a_n$$
  di mana:
  - $i$: Indeks pencacah (*counter*).
  - $1$: Batas bawah (*lower bound*).
  - $n$: Batas atas (*upper bound*).
  - $a_i$: Suku ekspresi yang dijumlahkan.

#### Rumus Deret Penjumlahan Bilangan Asli:
$$\sum_{i=1}^n i = \frac{n(n + 1)}{2} = \frac{1}{2}n^2 + \frac{1}{2}n = \Theta(n^2)$$

---

### **4.3 Toolbox 3: Kombinatorika dan Ukuran Ruang Pencarian**

Kombinatorika digunakan untuk menghitung banyaknya kemungkinan solusi atau ukuran ruang pencarian (*search space*), terutama pada analisis algoritme pencarian menyeluruh (*brute-force search*).

![[analgor-intro-toolbox3-combinatorics-search-space-09.png]]

#### Prinsip Kunci Kombinatorika:
1. **Prinsip Perkalian (*Multiplication Principle*):**
   Jika suatu tugas terdiri dari $k$ tahap independen di mana tahap ke-$i$ memiliki $m_i$ pilihan, maka total kemungkinan cara penyelesaian adalah:
   $$\text{Total Cara} = m_1 \times m_2 \times \dots \times m_k$$

2. **Prinsip Penjumlahan (*Addition Principle*):**
   Jika suatu tugas dapat diselesaikan melalui cara himpunan $A$ (sebanyak $m$ cara) atau himpunan $B$ (sebanyak $n$ cara) yang saling lepas, maka:
   $$\text{Total Cara} = m + n$$

3. **Faktorial ($n!$):**
   Jumlah susunan permutasi dari $n$ objek berbeda:
   $$n! = n \times (n - 1) \times (n - 2) \times \dots \times 2 \times 1, \quad 0! = 1$$

4. **Permutasi ($P_{n, r}$ - Urutan Diperhatikan):**
   Memilih $r$ objek dari $n$ objek dengan memperhatikan urutan posisi:
   $$P(n, r) = \frac{n!}{(n - r)!}$$

5. **Kombinasi ($C_{n, r}$ - Urutan Tidak Diperhatikan):**
   Memilih $r$ objek dari $n$ objek tanpa memperhatikan urutan susunan:
   $$C(n, r) = \binom{n}{r} = \frac{n!}{r!(n - r)!}$$

> [!important] Relevansi pada Analisis Algoritme
> Banyak algoritme brute force (seperti Traveling Salesperson Problem atau Knapsack Problem) mengevaluasi seluruh permutasi susunan. Mengetahui bahwa ruang pencarian berukuran $n!$ langsung memberitahu kita bahwa algoritme tersebut memiliki kompleksitas faktorial $\mathcal{O}(n!)$ yang mustahil berjalan pada $n \ge 30$.

---

### **4.4 Toolbox 4: Teori Probabilitas dan Analisis Kasus Rata-rata**

Probabilitas digunakan ketika kinerja atau perilaku algoritme bergantung pada masukan acak (*randomized algorithms*) atau distribusi masukan tak pasti.

![[analgor-intro-toolbox4-probability-average-case-10.png]]

#### Studi Kasus: Pencarian Sekuensial (Sequential / Linear Search)
Mencari elemen target di dalam array berukuran $n$:
- **Asumsi:** Elemen target pasti berada di dalam array, dan probabilitas target berada di setiap indeks $1 \le i \le n$ adalah sama rata (*uniform distribution*):
  $$P(\text{target di posisi } i) = \frac{1}{n}$$
- **Jumlah Perbandingan pada Posisi $i$:** Memeriksa elemen ke-$i$ membutuhkan tepat $i$ kali perbandingan.

#### Penurunan Nilai Harapan (*Expected Value*):
$$E[\text{comparisons}] = \sum_{i=1}^n i \cdot P(\text{target di posisi } i)$$
$$E[\text{comparisons}] = \sum_{i=1}^n i \cdot \frac{1}{n} = \frac{1}{n} \sum_{i=1}^n i$$
$$E[\text{comparisons}] = \frac{1}{n} \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2}$$

> [!important] Kesimpulan Probabilistik
> Secara rata-rata (*average case*), pencarian sekuensial akan menemukan target setelah memeriksa sekitar **setengah dari total elemen array** ($\approx n/2$). Kompleksitas waktu rata-ratanya adalah $\Theta(n)$.

---

### **4.5 Toolbox 5: Logika Matematika dan Struktur Argumen**

Logika matematika menyediakan bahasa, notasi, dan kaidah inferensi untuk menyusun klaim formal mengenai status algoritme dan membuktikan kebenarannya secara sahih.

![[analgor-intro-toolbox5-logic-proof-structure-12.png]]

#### Empat Komponen Logika Pembuktian Program:
1. **Proposisi ($P$):** Kalimat deklaratif yang bernilai mutlak Benar (*True*) atau Salah (*False*), misalnya predikat invarian: *"Variabel max selalu menyimpan nilai terbesar dari sub-array yang telah diperiksa."*
2. **Implikasi ($P \implies Q$):** Menghubungkan transisi antar status eksekusi: *"Jika invarian benar pada awal iterasi, maka invarian tetap benar setelah satu langkah perulangan dieksekusi."*
3. **Tabel Kebenaran (*Truth Table*):** Menilai keabsahan hubungan logika komposit.
4. **Kaidah Inferensi (*Inference Rules*):** Aturan penarikan kesimpulan deduktif (seperti Modus Ponens) untuk membuktikan bahwa ketika loop berhenti, keluaran algoritme dijamin benar.

---

### **4.6 Toolbox 6: Taksonomi Teknik Pembuktian Matematis**

![[analgor-intro-toolbox6-proof-techniques-mapping-13.png]]

#### Matriks Pemetaan Tujuan vs Teknik Pembuktian:

| Tujuan Pembuktian | Teknik Pembuktian yang Tepat | Mekanisme Formal |
| :--- | :--- | :--- |
| **Membuktikan suatu klaim benar secara umum** | **Direct Proof (Pembuktian Langsung)** | Asumsikan premis $P$ benar $\to$ gunakan definisi matematika $\to$ deduksikan $Q$ benar. |
| **Membuktikan klaim pada barisan cacah $n \ge 1$** | **Mathematical Induction (Induksi)** | Buktikan basis $P(1)$ benar $\to$ asumsikan $P(k)$ benar $\to$ buktikan $P(k+1)$ benar. |
| **Membuktikan suatu klaim universal bernilai SALAH** | **Counterexample (Contoh Penyangkal)** | Cukup temukan **satu kasus tunggal** di mana premis terpenuhi tetapi konklusi salah. |
| **Membuktikan ketika pembuktian langsung terlalu sulit** | **Contrapositive (Kontraposisi)** | Buktikan ekuivalensi implikasi kontrapositif: $\neg Q \implies \neg P$. |
| **Membuktikan ketidakmungkinan logis** | **Contradiction (Kontradiksi)** | Asumsikan negasi pernyataan bernilai benar $\to$ turunkan hingga menemukan kontradiksi absurd ($C \land \neg C$). |

---

### Kuis Interaktif Subbab 4: Enam Perangkat Matematika (The 6 Mathematical Toolboxes)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-04.html]]

---

## **5. Pembuktian Kebenaran Algoritme Berbasis Loop Invariant**

### **5.1 Landasan Teoretis Metode Loop Invariant**

> [!info] Definisi Invarian Gelung (*Loop Invariant*)
> **Loop Invariant** adalah suatu properti atau predikat logika matematis yang nilainya **selalu bernilai Benar (*True*)** sebelum perulangan dimulai, selama perulangan berjalan di setiap iterasi, hingga sesaat setelah perulangan tersebut berhenti (*terminates*).

Metode ini merupakan aplikasi langsung dari **Induksi Matematika** ke dalam struktur kontrol perulangan program komputer.

---

### **5.2 Tiga Pilar Invariant: Inisialisasi, Pemeliharaan, dan Terminasi**

Untuk membuktikan kebenaran sebuah algoritme menggunakan loop invariant, kita wajib membuktikan tiga tahapan formal berikut:

```mermaid
flowchart TD
    Init["<b>1. Inisialisasi (Initialization / Base Case)</b><br/>Buktikan invariant bernilai BENAR sebelum iterasi pertama loop dimulai."] --> Maint["<b>2. Pemeliharaan (Maintenance / Inductive Step)</b><br/>Buktikan: JIKA invariant benar sebelum suatu iterasi,<br/>MAKA invariant tetap BENAR sebelum iterasi berikutnya."]
    Maint --> Term["<b>3. Terminasi (Termination / Conclusion)</b><br/>Saat loop berhenti, gunakan properti invariant bersamaan dengan kondisi henti loop<br/>untuk menunjukkan bahwa algoritme menghasilkan output yang BENAR."]

    style Init fill:#e1f5fe,stroke:#0288d1
    style Maint fill:#fffde7,stroke:#fbc02d
    style Term fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

---

### **5.3 Studi Kasus 1: Algoritme Penjumlahan Elemen Array**

Tinjau algoritme untuk menjumlahkan seluruh elemen dalam array $A[0 \dots n-1]$:

```pseudocode
sum = 0
for i = 0 to n-1:
    sum = sum + A[i]
return sum
```

#### Pembuktian Kebenaran Formal:
1. **Formulasi Invarian:**
   Pada awal setiap iterasi ke-$i$, variabel `sum` menyimpan jumlah dari $i$ elemen pertama:
   $$\text{Inv}(i): \quad sum = \sum_{j=0}^{i-1} A[j]$$
2. **Inisialisasi ($i = 0$):**
   Sebelum perulangan dimulai, $i = 0$. Nilai $sum = 0$. Jumlah dari himpunan kosong elemen adalah $0$. Invarian terbukti **BENAR**.
3. **Pemeliharaan ($i \to i + 1$):**
   Asumsikan $\text{Inv}(i)$ benar pada awal iterasi, sehingga $sum = \sum_{j=0}^{i-1} A[j]$.
   Di dalam tubuh loop, program mengeksekusi $sum \leftarrow sum + A[i]$.
   Maka nilai baru $sum'$ menjadi:
   $$sum' = \left(\sum_{j=0}^{i-1} A[j]\right) + A[i] = \sum_{j=0}^{i} A[j]$$
   Ketika indeks mencacah maju $i \leftarrow i + 1$, invarian $\text{Inv}(i+1)$ terpenuhi. Terbukti **BENAR**.
4. **Terminasi ($i = n$):**
   Loop berhenti ketika $i = n$. Dari properti invarian, nilai $sum$ saat terminasi adalah:
   $$sum = \sum_{j=0}^{n-1} A[j] = A[0] + A[1] + \dots + A[n-1]$$
   Nilai yang dikembalikan tepat sama dengan jumlah seluruh elemen array. Algoritme terbukti **BENAR secara formal**.

---

### **5.4 Studi Kasus 2: Algoritme Pencarian Nilai Maksimum (Find Maximum)**

![[analgor-intro-loop-invariant-max-algorithm-14.png]]

```pseudocode
max = A[1]
for i = 2 to n:
    if A[i] > max:
        max = A[i]
```

#### Bedah Analitis Pembuktian Invarian:
- **Klaim Invarian $\text{Inv}(i)$:**
  Setelah pemrosesan elemen ke-$i$ ($i \ge 1$), variabel `max` menyimpan nilai terbesar di antara sub-array $A[1 \dots i]$.
- **1. Inisialisasi ($i = 1$):**
  Sebelum loop dieksekusi, $max = A[1]$. Sub-array yang diperiksa hanya berisi satu elemen $\{A[1]\}$. Elemen terbesar dari himpunan beranggotakan satu adalah elemen itu sendiri. Invarian **BENAR**.
- **2. Pemeliharaan ($i \to i + 1$):**
  Asumsikan `max` menyimpan nilai terbesar dari $A[1 \dots i]$.
  Elemen berikutnya $A[i+1]$ dibandingkan dengan `max`:
  - Jika $A[i+1] > max$, nilai `max` diperbarui menjadi $A[i+1]$, yang kini merupakan nilai terbesar di $A[1 \dots i+1]$.
  - Jika $A[i+1] \le max$, nilai `max` tidak berubah, dan tetap merupakan nilai terbesar di $A[1 \dots i+1]$.
  Dengan demikian, invarian tetap terpelihara untuk iterasi berikutnya. Invarian **BENAR**.
- **3. Terminasi ($i = n$):**
  Perulangan berhenti ketika seluruh elemen hingga indeks ke-$n$ selesai diperiksa ($i = n$). Berdasarkan invarian, variabel `max` dipastikan menyimpan nilai terbesar dari seluruh elemen array $A[1 \dots n]$. Algoritme terbukti **KORREK**.

---

### **5.5 Studi Kasus 3: Algoritme Binary Search**

![[analgor-intro-correctness-binary-search-invariant-11.png]]

```pseudocode
while left <= right:
    mid = floor((left + right) / 2)
    if A[mid] == x:
        return mid
    else if A[mid] < x:
        left = mid + 1
    else:
        right = mid - 1
return -1
```

#### Bedah Analitis Pembuktian Kebenaran Binary Search:
- **Klaim Invarian:**
  Jika nilai target $x$ terdapat di dalam array terurut $A[1 \dots n]$, maka $x$ **pasti berada di dalam rentang indeks rentang $[left \dots right]$**.
- **Inisialisasi:** Awalnya $left = 1$ dan $right = n$. Jika $x$ ada di dalam array, $x$ pasti berada di rentang indeks $1$ hingga $n$. Invarian awal **BENAR**.
- **Pemeliharaan:** Pada setiap iterasi, algoritme membandingkan $A[mid]$ dengan $x$:
  - Jika $A[mid] < x$, karena array terurut, seluruh elemen pada indeks $\le mid$ pasti lebih kecil dari $x$. Maka pencarian aman dipersempit ke $[mid + 1 \dots right]$.
  - Jika $A[mid] > x$, seluruh elemen pada indeks $\ge mid$ pasti lebih besar dari $x$. Maka pencarian dipersempit ke $[left \dots mid - 1]$.
  Rentang pencarian menyusut, namun invarian bahwa $x \in A[left \dots right]$ tetap terjaga.
- **Terminasi:**
  - Jika elemen ditemukan saat $A[mid] == x$, indeks yang dikembalikan terbukti tepat.
  - Jika loop berhenti karena $left > right$, rentang pencarian menjadi kosong ($\emptyset$). Berdasarkan invarian, disimpulkan secara sahih bahwa $x$ memang tidak ada dalam array, dan nilai `-1` dikembalikan.

---

### **5.6 Studi Kasus 4: Dekrementasi Variabel dan Invariant Jumlah Tetap**

Tinjau algoritme sederhana berikut (Slide 54 & 57–59):

```pseudocode
x = c
y = 0
while (x > 0):
    x--
    y++
```

Properti yang ingin dibuktikan: Saat perulangan berhenti, **$y$ bernilai tepat sama dengan konstanta $c$** ($y = c$).

#### Pembuktian Induktif Invarian:
- **Konstruksi Hipotesis Induktif / Invarian:**
  Perhatikan pola perubahan variabel pada setiap langkah:
  - Masuk loop: $x = c, y = 0 \implies x + y = c$.
  - Iterasi 1: $x = c - 1, y = 1 \implies (c - 1) + 1 = c$.
  - Iterasi 2: $x = c - 2, y = 2 \implies (c - 2) + 2 = c$.
  - Rumusan Invarian: Predikat **$x + y = c$ selalu bernilai BENAR**.
- **Langkah 1 (Base Case):**
  Saat masuk ke loop pertama kali, $x = c$ dan $y = 0$.
  Maka $x + y = c + 0 = c$. Terbukti **BENAR**.
- **Langkah 2 (Inductive Step):**
  Asumsikan invarian berlaku setelah $k$ iterasi: $x_k + y_k = c$.
  Pada iterasi ke-$(k+1)$, tubuh loop mengeksekusi $x_{k+1} = x_k - 1$ dan $y_{k+1} = y_k + 1$.
  Jumlah barunya:
  $$x_{k+1} + y_{k+1} = (x_k - 1) + (y_k + 1) = x_k + y_k = c$$
  Invarian tetap terjaga! Terbukti **BENAR**.
- **Langkah 3 (Termination):**
  Perulangan berhenti ketika kondisi $x > 0$ tidak lagi terpenuhi. Karena $x$ didekremen sebesar 1 setiap langkah, titik henti tercapai tepat saat:
  $$x = 0$$
  Substitusikan nilai $x = 0$ ke dalam invarian $x + y = c$:
  $$0 + y = c \implies \mathbf{y = c}$$
  Terbukti secara mutlak bahwa nilai akhir $y$ sama dengan $c$.

---

### **5.7 Studi Kasus 5: Fungsi Kuadrat Akumulatif (SQ Function)**

Tinjau fungsi untuk menghitung kuadrat $n^2$ melalui penjumlahan berulang (Slide 55 & 61–63):

```pseudocode
SQUARE(n):
  S <- 0
  i <- 0
  while i < n:
    S <- S + n
    i <- i + 1
  return S
```

Properti yang ingin dibuktikan: Saat algoritme berhenti, nilai yang dikembalikan adalah **$S = n^2$**.

#### Pembuktian Formal:
- **Tabel Jejak Eksekusi (Contoh $n = 3$):**
  - Iterasi $k=1$: $S = 0 + 3 = 3$, $i = 1$.
  - Iterasi $k=2$: $S = 3 + 3 = 6$, $i = 2$.
  - Iterasi $k=3$: $S = 6 + 3 = 9$, $i = 3$.
  - Saat $i=3$, loop berhenti, mengembalikan $S = 9 = 3^2$.
- **Rumusan Loop Invariant:**
  Setelah perulangan dieksekusi sebanyak $k$ kali, berlaku:
  $$\text{Inv}(k): \quad S = k \cdot n \quad \land \quad i = k$$
- **1. Base Case ($k = 0$):**
  Sebelum loop dimasuki, $S = 0$ dan $i = 0$.
  Maka $S = 0 \cdot n = 0$ dan $i = 0$. Terbukti **BENAR**.
- **2. Inductive Step ($m \to m + 1$):**
  Asumsikan pada iterasi ke-$m$, berlaku $S = m \cdot n$ dan $i = m$.
  Ketika loop dijalankan sekali lagi (iterasi ke-$m+1$):
  $$S' = S + n = (m \cdot n) + n = (m + 1)n$$
  $$i' = i + 1 = m + 1$$
  Maka $S = (m+1)n$ dan $i = m+1$. Invarian terbukti **BENAR**.
- **3. Termination ($i = n$):**
  Loop berhenti tepat saat kondisi $i < n$ gagal, yaitu ketika $i = n$.
  Karena $i = k$, maka saat terminasi jumlah iterasi adalah $k = n$.
  Substitusikan $k = n$ ke dalam invarian $S = k \cdot n$:
  $$S = n \cdot n = \mathbf{n^2}$$
  Algoritme terbukti **KORREK**.

---

### **5.8 Studi Kasus 6: Fungsi Faktorial Iteratif (FAC Function)**

Tinjau algoritme untuk menghitung faktorial $n!$ (Slide 55 & 65–67):

```pseudocode
FACTORIAL(n):
  i <- 1
  F <- 1
  while i <= n:
    F <- F * i
    i <- i + 1
  return F
```

Properti yang ingin dibuktikan: Saat algoritme berhenti, nilai yang dikembalikan adalah **$F = n!$**.

#### Pembuktian Formal:
- **Tabel Jejak Eksekusi (Contoh $n = 3$):**
  - Iterasi $k=1$: $F = 1 \times 1 = 1$, $i = 2$.
  - Iterasi $k=2$: $F = 1 \times 2 = 2$, $i = 3$.
  - Iterasi $k=3$: $F = 2 \times 3 = 6$, $i = 4$.
  - Saat $i=4$, loop berhenti ($4 \le 3$ False), mengembalikan $F = 6 = 3!$.
- **Rumusan Loop Invariant:**
  Setelah perulangan dieksekusi sebanyak $k$ kali, berlaku:
  $$\text{Inv}(k): \quad F = k! \quad \land \quad i = k + 1$$
- **1. Base Case ($k = 1$):**
  Setelah iterasi pertama selesai ($k = 1$), nilai $F = 1 \times 1 = 1 = 1!$, dan $i = 1 + 1 = 2 = 1 + 1$. Invarian awal **BENAR**.
- **2. Inductive Step ($m \to m + 1$):**
  Asumsikan invarian berlaku untuk $k = m$, yaitu $F = m!$ dan $i = m + 1$.
  Pada iterasi ke-$(m+1)$, tubuh loop mengeksekusi:
  $$F' = F \times i = m! \times (m + 1) = (m + 1)!$$
  $$i' = i + 1 = (m + 1) + 1$$
  Maka invarian $F = (m+1)!$ dan $i = (m+1)+1$ terpenuhi. Terbukti **BENAR**.
- **3. Termination ($i = n + 1$):**
  Loop berhenti ketika $i \le n$ bernilai False, yaitu tepat ketika $i = n + 1$.
  Berdasarkan invarian, $i = k + 1 \implies n + 1 = k + 1 \implies k = n$.
  Substitusikan $k = n$ ke dalam properti $F = k!$:
  $$F = \mathbf{n!}$$
  Algoritme terbukti **KORREK**.

---

### Kuis Interaktif Subbab 5: Pembuktian Kebenaran Algoritme Berbasis Loop Invariant

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-05.html]]

---

## **6. Suplemen Landasan Matematika Komputasi Lanjutan**

### **6.1 Notasi Selang / Interval**

Interval menandakan himpunan seluruh bilangan riil yang berada di antara dua titik batas $a$ dan $b$:

| Bentuk Notasi | Nama Selang | Definisi Pertidaksamaan | Keterangan Batas |
| :--- | :--- | :--- | :--- |
| **$(a, b)$** | Selang Terbuka | $\{x \in \mathbb{R} \mid a < x < b\}$ | Titik $a$ dan $b$ **tidak termasuk** dalam himpunan. |
| **$[a, b]$** | Selang Tertutup | $\{x \in \mathbb{R} \mid a \le x \le b\}$ | Titik $a$ dan $b$ **termasuk** dalam himpunan. |
| **$[a, b)$** | Setengah Terbuka Kanan | $\{x \in \mathbb{R} \mid a \le x < b\}$ | Titik $a$ termasuk, titik $b$ tidak termasuk. |
| **$(a, b]$** | Setengah Terbuka Kiri | $\{x \in \mathbb{R} \mid a < x \le b\}$ | Titik $a$ tidak termasuk, titik $b$ termasuk. |

#### Contoh Soal Slide 29:
1. Pertidaksamaan $3 \le x < 8$ dapat dituliskan sebagai selang: **$[3, 8)$**.
2. Selang $(-6, 5]$ dapat dituliskan sebagai pertidaksamaan: **$-6 < x \le 5$**.

---

### **6.2 Aljabar Eksponen dan Logaritma**

#### 7 Sifat Dasar Eksponen dan Logaritma:
1. $x^a \cdot x^b = x^{a+b}$
2. $\frac{x^a}{x^b} = x^{a-b}$
3. $(x^a)^b = x^{ab}$
4. $x^a + x^a = 2x^a \ne x^{2a}$
5. $\log_k(ab) = \log_k a + \log_k b$
6. $\log_a b = \frac{\log_k b}{\log_k a}$ (Sifat Perubahan Basis)
7. $\log_k(a^n) = n \log_k a$

---

#### Pembahasan Contoh Soal Aljabar Slide:

##### Soal 1: Sederhanakan $\frac{x^7 \cdot x^3}{x^4}$
- Perkalian pembilang: $x^7 \cdot x^3 = x^{7+3} = x^{10}$.
- Pembagian eksponen: $\frac{x^{10}}{x^4} = x^{10-4} = \mathbf{x^6}$.

##### Soal 2: Sederhanakan $(x^2)^3 \cdot (x^4)^2$
- Pangkat dari pangkat: $(x^2)^3 = x^{2 \cdot 3} = x^6$, dan $(x^4)^2 = x^{4 \cdot 2} = x^8$.
- Perkalian eksponen: $x^6 \cdot x^8 = x^{6+8} = \mathbf{x^{14}}$.

##### Soal 3: Hitung nilai $\log_9(243)$ jika diketahui $\log_3(81) = 4$ dan $\log_3(27) = 3$
- Gunakan sifat perubahan basis dengan basis $k = 3$:
  $$\log_9(243) = \frac{\log_3(243)}{\log_3(9)}$$
- Diketahui $9 = 3^2 \implies \log_3(9) = 2$.
- Faktorkan $243 = 3^5 \implies \log_3(243) = 5$.
- Maka:
  $$\log_9(243) = \mathbf{\frac{5}{2} = 2,5}$$

---

### **6.3 Formulasi Barisan dan Deret Khusus**

#### 1. Barisan dan Deret Aritmatika:
- Suku ke-$n$: $a_n = a + (n - 1)d$
- Jumlah $n$ suku pertama ($S_n$):
  $$S_n = \frac{n}{2} [2a + (n - 1)d] = \frac{n(a_1 + a_n)}{2}$$

#### 2. Barisan dan Deret Geometri:
- Suku ke-$n$: $a_n = a \cdot r^{n-1}$
- Jumlah $n$ suku pertama ($S_n$):
  $$S_n = \frac{a(r^n - 1)}{r - 1} \quad (r \ne 1)$$

#### 3. Deret Derajat Khusus dalam Analisis Kompleksitas:
- Deret Pangkat Satu (Deret Segitiga):
  $$\sum_{i=1}^n i = \frac{n(n + 1)}{2} \approx \frac{1}{2}n^2$$
- Deret Pangkat Dua (Jumlah Kuadrat):
  $$\sum_{i=1}^n i^2 = \frac{n(n + 1)(2n + 1)}{6} \approx \frac{1}{3}n^3$$
- Deret Pangkat Tiga (Jumlah Kubik):
  $$\sum_{i=1}^n i^3 = \left(\frac{n(n + 1)}{2}\right)^2 \approx \frac{1}{4}n^4$$

---

### **6.4 Analisis Perpotongan Dua Fungsi Linear**

Mencari titik potong dua fungsi linear penting dalam menentukan ambang batas ukuran data (*crossover point*) di mana satu algoritme mulai mengungguli algoritme lainnya.

![[analgor-intro-linear-functions-intersection-17.png]]

#### Diberikan Dua Fungsi:
$$y_1 = 2x + 3$$
$$y_2 = -0.5x + 7$$

#### Metode Penyelesaian Substitusi:
1. Samakan kedua persamaan:
   $$2x + 3 = -0,5x + 7$$
2. Pindahkan suku bervariabel ke ruas kiri:
   $$2x + 0,5x = 7 - 3$$
   $$2,5x = 4 \implies x = \frac{4}{2,5} = \mathbf{1,6}$$
3. Substitusikan nilai $x = 1,6$ ke salah satu persamaan:
   $$y = 2(1,6) + 3 = 3,2 + 3 = \mathbf{6,2}$$

Titik potong geometris berada tepat pada koordinat **$(1.6, \; 6.2)$**.

---

### **6.5 Logika Proposisi, Tabel Kebenaran, dan Dalil Kesetaraan Lengkap**

#### Tabel Kebenaran 5 Perangkai Logika Dasar:

| $P$ | $q$ | $\sim p$ | $\sim q$ | $p \land q$ (Konjungsi) | $p \lor q$ (Disjungsi) | $p \implies q$ (Implikasi) | $p \iff q$ (Biimplikasi) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **B** | **B** | S | S | **B** | **B** | **B** | **B** |
| **B** | **S** | S | B | **S** | **B** | **S** | **S** |
| **S** | **B** | B | S | **S** | **B** | **B** | **S** |
| **S** | **S** | B | B | **S** | **S** | **B** | **B** |

---

#### Dalil-Dalil Kesetaraan Logika (*Laws of Equivalence*):
1. **Dalil Identitas:**
   - $p \lor 0 \equiv p$
   - $p \lor 1 \equiv 1$
   - $p \land 0 \equiv 0$
   - $p \land 1 \equiv p$
2. **Dalil Idempoten:**
   - $p \lor p \equiv p$
   - $p \land p \equiv p$
3. **Dalil Komplemen:**
   - $p \lor \sim p \equiv 1$
   - $p \land \sim p \equiv 0$
4. **Dalil Ingkaran Ganda:**
   - $\sim(\sim p) \equiv p$
5. **Dalil Komutatif:**
   - $p \lor q \equiv q \lor p$
   - $p \land q \equiv q \land p$
6. **Dalil Asosiatif:**
   - $(p \lor q) \lor r \equiv p \lor (q \lor r)$
   - $(p \land q) \land r \equiv p \land (q \land r)$
7. **Dalil Distributif:**
   - $p \lor (q \land r) \equiv (p \lor q) \land (p \lor r)$
   - $p \land (q \lor r) \equiv (p \land q) \lor (p \land r)$
8. **Dalil De Morgan:**
   - $\sim(p \lor q) \equiv \sim p \land \sim q$
   - $\sim(p \land q) \equiv \sim p \lor \sim q$
9. **Dalil Penghapusan (Absorpsi):**
   - $(p \lor q) \land p \equiv p$
   - $(p \land q) \lor p \equiv p$
10. **Kesetaraan Implikasi & Biimplikasi Krusial:**
   - $p \implies q \equiv \sim q \implies \sim p$ (Hukum Kontraposisi)
   - $p \implies q \equiv \sim p \lor q$ (Transformasi Disjungtif)
   - $\sim(p \implies q) \equiv p \land \sim q$ (Negasi Implikasi)
   - $p \iff q \equiv (p \implies q) \land (q \implies p) \equiv (\sim p \lor q) \land (\sim q \lor p)$

---

### **6.6 Kaidah Inferensi Deduktif**

Tiga aturan penarikan kesimpulan valid yang paling sering digunakan dalam verifikasi algoritme:

#### 1. Modus Ponens:
$$\begin{array}{cl}
p \implies q & \text{(Premis 1)} \\
p & \text{(Premis 2)} \\
\hline
\therefore q & \text{(Konklusi)}
\end{array}$$

#### 2. Modus Tollens:
$$\begin{array}{cl}
p \implies q & \text{(Premis 1)} \\
\sim q & \text{(Premis 2)} \\
\hline
\therefore \sim p & \text{(Konklusi)}
\end{array}$$

#### 3. Silogisme Hipotetis (*Hypothetical Syllogism*):
$$\begin{array}{cl}
p \implies q & \text{(Premis 1)} \\
q \implies r & \text{(Premis 2)} \\
\hline
\therefore p \implies r & \text{(Konklusi)}
\end{array}$$

---

### **6.7 Ragam Teknik Pembuktian Formal**

#### 1. Pembuktian Langsung (*Direct Proof*):
- **Klaim:** Jika $n$ adalah bilangan genap, maka $n^2$ adalah bilangan genap.
- **Bukti:**
  1. Asumsikan $n$ genap. Berdasarkan definisi, $n = 2a$ untuk suatu bilangan bulat $a \in \mathbb{Z}$.
  2. Hitung kuadratnya:
     $$n^2 = (2a)^2 = 4a^2 = 2(2a^2)$$
  3. Misalkan $w = 2a^2 \in \mathbb{Z}$. Maka $n^2 = 2w$.
  4. Berdasarkan definisi bilangan genap, terbukti bahwa **$n^2$ adalah bilangan genap**. $\blacksquare$

#### 2. Pembuktian Kontraposisi (*Contrapositive Proof*):
- **Klaim:** Jika $n^2$ adalah bilangan genap, maka $n$ adalah bilangan genap ($P \implies Q$).
- **Bentuk Kontraposisi ($\sim Q \implies \sim P$):** Jika $n$ ganjil, maka $n^2$ ganjil.
- **Bukti:**
  1. Asumsikan $n$ ganjil. Berdasarkan definisi, $n = 2a + 1$ untuk suatu $a \in \mathbb{Z}$.
  2. Hitung kuadratnya:
     $$n^2 = (2a + 1)^2 = 4a^2 + 4a + 1 = 2(2a^2 + 2a) + 1$$
  3. Misalkan $w = (2a^2 + 2a) \in \mathbb{Z}$. Maka $n^2 = 2w + 1$.
  4. Bentuk $2w + 1$ adalah definisi formal dari bilangan ganjil.
  5. Karena kontraposisi $\sim Q \implies \sim P$ terbukti benar, maka implikasi asli $P \implies Q$ terbukti **BENAR**. $\blacksquare$

#### 3. Pembuktian Kontradiksi (*Proof by Contradiction*):
- **Klaim:** Buktikan $\sqrt{2}$ adalah bilangan irasional.
- **Bukti:**
  1. Asumsikan kebalikannya: $\sqrt{2}$ adalah rasional. Maka $\sqrt{2} = \frac{p}{q}$ dengan $p, q \in \mathbb{Z}, q \ne 0$, di mana $p$ dan $q$ tidak memiliki faktor persekutuan selain 1 (*coprime* / pecahan paling sederhana).
  2. Kuadratkan kedua ruas:
     $$2 = \frac{p^2}{q^2} \implies p^2 = 2q^2$$
  3. Ini berarti $p^2$ genap, sehingga $p$ harus genap ($p = 2k$).
  4. Substitusi $p = 2k$:
     $$(2k)^2 = 2q^2 \implies 4k^2 = 2q^2 \implies q^2 = 2k^2$$
  5. Ini berarti $q^2$ genap, sehingga $q$ juga harus genap.
  6. **Kontradiksi:** Jika $p$ dan $q$ keduanya genap, keduanya memiliki faktor persekutuan $2$. Hal ini bertentangan secara absurd dengan asumsi awal bahwa pecahan $\frac{p}{q}$ sudah paling sederhana.
  7. Maka asumsi harus salah: **$\sqrt{2}$ terbukti irasional**. $\blacksquare$

#### 4. Pembuktian Contoh Penyangkal (*Counterexample*):
- **Klaim Universal:** *"Untuk setiap bilangan prima $p$, bilangan Mersenne $M_p = 2^p - 1$ selalu merupakan bilangan prima."*
- **Penyangkal:**
  - $p=2 \implies M_2 = 2^2 - 1 = 3$ (prima).
  - $p=3 \implies M_3 = 2^3 - 1 = 7$ (prima).
  - $p=5 \implies M_5 = 2^5 - 1 = 31$ (prima).
  - $p=7 \implies M_7 = 2^7 - 1 = 127$ (prima).
  - Uji untuk $p = 11$:
    $$M_{11} = 2^{11} - 1 = 2048 - 1 = 2047$$
    Faktorisasi: $2047 = 23 \times 89$.
  - Angka $2047$ adalah bilangan komposit, bukan prima!
- **Kesimpulan:** Ditemukan satu *counterexample* pada $p=11$, sehingga klaim universal **terbukti SALAH**.

---

### Kuis Interaktif Subbab 6: Suplemen Landasan Matematika Komputasi Lanjutan

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-06.html]]

---

## **7. Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika**

Berikut adalah peta jalan komprehensif yang menghubungkan masalah analisis algoritme dengan alat matematika yang tepat:

![[analgor-intro-problem-to-math-tool-mapping-15.png]]

| Masalah Analisis Algoritme | Kapan Masalah Ini Muncul? | Perkakas Matematika yang Digunakan |
| :--- | :--- | :--- |
| **1. Menghitung Operasi Berulang** | Berapa kali suatu baris perintah atau loop dieksekusi? | **Toolbox 2: Barisan & Deret ($\sum$)** |
| **2. Menyederhanakan Fungsi Biaya** | Bagaimana menyederhanakan ekspresi waktu menjadi suku dominan? | **Toolbox 1: Aljabar Asimtotik** |
| **3. Menghitung Solusi Kombinatorial** | Berapa banyak permutasi atau kombinasi ruang pencarian brute force? | **Toolbox 3: Kombinatorika ($n!, P_{n,r}, C_{n,r}$)** |
| **4. Menganalisis Kasus Rata-rata** | Berapa nilai harapan biaya (*expected cost*) pada input acak? | **Toolbox 4: Teori Peluang ($E[X]$)** |
| **5. Merumuskan Klaim Logika Presisi** | Bagaimana menyatakan invarian atau kondisi batas secara formal? | **Toolbox 5: Logika Proposisi & Implikasi** |
| **6. Membuktikan Kebenaran Algoritme** | Bagaimana membuktikan algoritme selalu bekerja untuk semua input? | **Toolbox 6: Loop Invariant & Induksi** |
| **7. Mematahkan Klaim Algoritme Universal** | Bagaimana membuktikan suatu algoritme tidak selalu optimal/benar? | **Toolbox 6: Counterexample** |

---

### **Mindmap Rangkuman Arsitektur Kuliah 1**

![[analgor-intro-summary-analysis-mindmap-16.png]]

```mermaid
flowchart TD
    Prob["Masalah Komputasi (Problem)"] --> Alg["Algoritme Solusi (Algorithm)"]
    Alg --> Corr{"Apakah Benar?<br/>(Is it correct?)"}
    Alg --> Eff{"Berapa Biayanya?<br/>(How much work?)"}

    Corr --> Proof["<b>Metode Pembuktian Formal</b><br/>Loop Invariant & Induksi Matematika"]
    Eff --> Count["<b>Hitung Operasi Dasar</b><br/>Sequence, If, Loop, Nested Loop"]
    Count --> Math["<b>Penyederhanaan Matematika</b><br/>Aljabar, Notasi Sigma, Deret"]
    Math --> Growth["<b>Laju Pertumbuhan Asimtotik</b><br/>Bebas Mesin: &Theta;(1), &Theta;(n), &Theta;(n&sup2;)"]

    style Prob fill:#e1f5fe,stroke:#0288d1
    style Alg fill:#fff3e0,stroke:#e65100,stroke-width:2px
    style Corr fill:#e8f5e9,stroke:#2e7d32
    style Eff fill:#fce4ec,stroke:#c2185b
```

---

### Kuis Interaktif Subbab 7: Pemetaan Kebutuhan Analisis Algoritme ke Perangkat Matematika

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-07.html]]

---

## **8. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1**

> [!info] 📋 **Konfirmasi Lembar Kerja Mahasiswa**
> Bagian ini menyajikan dekonstruksi analitis, penjabaran langkah demi langkah, serta solusi matematis lengkap untuk seluruh permasalahan pada **Lembar Kerja Responsi (LKP) Pertemuan 1: Landasan Matematika Komputasi**, Semester Ganjil 2026/2027. Solusi disusun dengan notasi formal dan disertai relevansi komputasinya terhadap analisis algoritme.

---

### **8.1 Soal 1: Analisis Titik Potong Dua Fungsi (Persamaan Simultan)**

> [!question] 📝 **Teks Soal 1**
> Carilah titik potong antara dua fungsi berikut dengan menggunakan metode substitusi, eliminasi, atau determinan (salah satu saja):
> 
> | $f(x)$ | $g(x)$ | Titik Potong |
> | :--- | :--- | :--- |
> | $2x + 3$ | $-x + 5$ | ... |
> | $3x - 4$ | $2x + 1$ | ... |
> | $x^2 - 4x + 3$ | $x + 1$ | ... |
> | $\frac{1}{2}x + 2$ | $-\frac{1}{4}x + \frac{7}{4}$ | ... |

#### **Penjabaran dan Langkah Penyelesaian:**

Pada analisis algoritme, pencarian titik potong antara dua fungsi laju pertumbuhan $f(n)$ dan $g(n)$ adalah esensial untuk menentukan **titik ambang pergantian efisiensi (*threshold / crossover point*)** $n_0$, di mana satu algoritme mulai mengungguli algoritme lainnya.

##### **1. Pasangan Pertama: $f(x) = 2x + 3$ dan $g(x) = -x + 5$**
Gunakan metode **substitusi** dengan menyamakan kedua fungsi pada titik perpotongan $f(x) = g(x)$:
$$2x + 3 = -x + 5$$
Pindahkan seluruh suku yang memuat variabel $x$ ke ruas kiri:
$$2x + x = 5 - 3 \implies 3x = 2 \implies x = \frac{2}{3}$$
Substitusikan nilai $x = \frac{2}{3}$ ke dalam persamaan fungsi $f(x)$:
$$y = 2\left(\frac{2}{3}\right) + 3 = \frac{4}{3} + \frac{9}{3} = \frac{13}{3}$$
*Uji konsistensi pada $g(x)$:* $y = -\left(\frac{2}{3}\right) + 5 = -\frac{2}{3} + \frac{15}{3} = \frac{13}{3}$ (Identik).
$$\mathbf{\text{Titik Potong: } \left(\frac{2}{3}, \frac{13}{3}\right)}$$

---

##### **2. Pasangan Kedua: $f(x) = 3x - 4$ dan $g(x) = 2x + 1$**
Samakan kedua persamaan linear $f(x) = g(x)$:
$$3x - 4 = 2x + 1$$
$$3x - 2x = 1 + 4 \implies x = 5$$
Substitusikan nilai $x = 5$ ke dalam salah satu persamaan:
$$y = 2(5) + 1 = 10 + 1 = 11$$
$$\mathbf{\text{Titik Potong: } (5, 11)}$$

> [!note] 💡 **Interpretasi Komputasi:**
> Untuk ukuran input $n < 5$, algoritme dengan kompleksitas $f(n) = 3n - 4$ membutuhkan operasi lebih sedikit dibandingkan $g(n) = 2n + 1$. Namun pada $n > 5$, algoritme dengan kemiringan gradien lebih kecil ($g(n)$) secara konsisten menjadi lebih efisien.

---

##### **3. Pasangan Ketiga: $f(x) = x^2 - 4x + 3$ dan $g(x) = x + 1$**
Persamaan ini merepresentasikan perpotongan fungsi kuadratik (misal: *Nested Loop*) dengan fungsi linear (misal: *Single Loop*):
$$x^2 - 4x + 3 = x + 1$$
Pindahkan seluruh suku ke ruas kiri untuk membentuk persamaan kuadrat standar $ax^2 + bx + c = 0$:
$$x^2 - 5x + 2 = 0$$
Identifikasi koefisien: $a = 1, b = -5, c = 2$.
Hitung nilai Diskriminan ($D$):
$$D = b^2 - 4ac = (-5)^2 - 4(1)(2) = 25 - 8 = 17 > 0$$
Karena $D > 0$, kurva memotong garis linear pada dua titik riil berbeda. Gunakan rumus kuadratik (rumus abc):
$$x = \frac{-b \pm \sqrt{D}}{2a} = \frac{-(-5) \pm \sqrt{17}}{2(1)} = \frac{5 \pm \sqrt{17}}{2}$$
Maka terdapat dua absis perpotongan:
$$x_1 = \frac{5 - \sqrt{17}}{2} \approx 0{,}4384, \quad x_2 = \frac{5 + \sqrt{17}}{2} \approx 4{,}5616$$
Substitusikan ke persamaan garis $y = x + 1$:
$$y_1 = \frac{5 - \sqrt{17}}{2} + 1 = \frac{7 - \sqrt{17}}{2} \approx 1{,}4384$$
$$y_2 = \frac{5 + \sqrt{17}}{2} + 1 = \frac{7 + \sqrt{17}}{2} \approx 5{,}5616$$
$$\mathbf{\text{Titik Potong: } \left(\frac{5 - \sqrt{17}}{2}, \frac{7 - \sqrt{17}}{2}\right) \text{ dan } \left(\frac{5 + \sqrt{17}}{2}, \frac{7 + \sqrt{17}}{2}\right)}$$

---

##### **4. Pasangan Keempat: $f(x) = \frac{1}{2}x + 2$ dan $g(x) = -\frac{1}{4}x + \frac{7}{4}$**
Samakan kedua fungsi:
$$\frac{1}{2}x + 2 = -\frac{1}{4}x + \frac{7}{4}$$
Kalikan kedua ruas dengan KPK penyebut ($4$) untuk mengeliminasi pecahan:
$$4\left(\frac{1}{2}x + 2\right) = 4\left(-\frac{1}{4}x + \frac{7}{4}\right)$$
$$2x + 8 = -x + 7$$
$$2x + x = 7 - 8 \implies 3x = -1 \implies x = -\frac{1}{3}$$
Substitusikan nilai $x = -\frac{1}{3}$ ke dalam persamaan fungsi $f(x)$:
$$y = \frac{1}{2}\left(-\frac{1}{3}\right) + 2 = -\frac{1}{6} + \frac{12}{6} = \frac{11}{6}$$
$$\mathbf{\text{Titik Potong: } \left(-\frac{1}{3}, \frac{11}{6}\right)}$$

#### **Tabel Rekapitulasi Jawaban Soal 1:**

| $f(x)$ | $g(x)$ | Titik Potong $(x, y)$ | Bentuk Desimal Pendekatan |
| :--- | :--- | :--- | :--- |
| $2x + 3$ | $-x + 5$ | $\left(\frac{2}{3}, \frac{13}{3}\right)$ | $(0{,}67; 4{,}33)$ |
| $3x - 4$ | $2x + 1$ | $(5, 11)$ | $(5{,}00; 11{,}00)$ |
| $x^2 - 4x + 3$ | $x + 1$ | $\left(\frac{5 - \sqrt{17}}{2}, \frac{7 - \sqrt{17}}{2}\right)$ dan $\left(\frac{5 + \sqrt{17}}{2}, \frac{7 + \sqrt{17}}{2}\right)$ | $(0{,}44; 1{,}44)$ dan $(4{,}56; 5{,}56)$ |
| $\frac{1}{2}x + 2$ | $-\frac{1}{4}x + \frac{7}{4}$ | $\left(-\frac{1}{3}, \frac{11}{6}\right)$ | $(-0{,}33; 1{,}83)$ |

---

### **8.2 Soal 2: Teori Kombinatorika dan Pencacahan Proyek**

> [!question] 📝 **Teks Soal 2**
> Di sebuah perusahaan, ada beberapa proyek yang berbeda yang harus dikelola oleh tim manajer:
> a. Berapa banyak cara yang dapat dilakukan oleh manajer untuk memilih 4 proyek dari 10 proyek yang tersedia?
> b. Suatu hari, manajer memutuskan bahwa mereka tidak ingin memilih proyek sama sekali untuk ditangani. Berapa banyak cara yang dapat dilakukan oleh manajer untuk memilih 0 proyek dari 10 proyek yang tersedia?
> c. Di sebuah proyek, ada 5 anggota tim dan mereka ingin membentuk sub-tim kecil dari 2 orang untuk sebuah tugas spesial. Jelaskan bagaimana menghitung banyaknya cara membentuk sub-tim ini?

#### **Penjabaran dan Langkah Penyelesaian:**

Kombinatorika dalam komputasi digunakan untuk menghitung **ukuran ruang pencarian (*search space size*)** pada algoritme *brute force*, pembuatan subset, serta analisis kompleksitas permasalahan kombinatorial (misal: TSP, Knapsack, Subset Sum).

##### **Bagian a: Memilih 4 dari 10 Proyek**
- **Analisis Masalah:** Pemilihan proyek tidak memperhitungkan urutan pengerjaan (memilih proyek $\{A, B, C, D\}$ identik dengan $\{D, B, A, C\}$). Oleh karena itu, digunakan rumus **Kombinasi** $C(n, r) = \binom{n}{r}$.
- **Perhitungan Formal:**
  $$\binom{10}{4} = \frac{10!}{4!(10 - 4)!} = \frac{10!}{4! \times 6!}$$
  Jabarkan faktorial dengan menyederhanakan terhadap $6!$:
  $$\binom{10}{4} = \frac{10 \times 9 \times 8 \times 7}{4 \times 3 \times 2 \times 1}$$
  Lakukan penyederhanaan suku:
  - $\frac{8}{4 \times 2} = 1$
  - $\frac{9}{3} = 3$
  $$\binom{10}{4} = 10 \times 3 \times 1 \times 7 = 210$$
  $$\mathbf{\text{Jawaban 2a: } 210 \text{ cara}}$$

---

##### **Bagian b: Memilih 0 dari 10 Proyek**
- **Analisis Masalah:** Memilih $0$ elemen dari populasi berukuran $n$ setara dengan memilih himpunan kosong ($\emptyset$).
- **Perhitungan Formal:**
  $$\binom{10}{0} = \frac{10!}{0!(10 - 0)!} = \frac{10!}{0! \times 10!}$$
  Berdasarkan konvensi matematis baku $0! = 1$:
  $$\binom{10}{0} = \frac{1}{1 \times 1} = 1$$
  $$\mathbf{\text{Jawaban 2b: } 1 \text{ cara}}$$
- **Penjelasan Fisis / Algoritmik:** Hanya ada tepat **satu keputusan tunggal**, yaitu keputusan pasif untuk tidak mengambil proyek apa pun sama sekali.

---

##### **Bagian c: Membentuk Sub-Tim 2 Orang dari 5 Anggota**
- **Penjelasan Konseptual Prosedur Perhitungan:**
  1. **Prinsip Perkalian Bersyarat (Permutasi Awal):** Untuk memilih anggota pertama dari sub-tim, manajer memiliki $5$ pilihan kandidat. Setelah anggota pertama terpilih, tersisa $4$ pilihan untuk anggota kedua. Jumlah susunan berurutan adalah $5 \times 4 = 20$ cara.
  2. **Koreksi Urutan (*Overcounting Correction*):** Karena sub-tim dibentuk tanpa hirarki (pasangan $\{\text{Alice}, \text{Bob}\}$ memiliki makna yang sama persis dengan $\{\text{Bob}, \text{Alice}\}$), setiap pasangan terhitung ganda sebanyak $2! = 2 \times 1 = 2$ kali.
  3. **Formulasi Kombinasi:** Untuk meniadakan faktor urutan, hasil perkalian harus dibagi dengan permutasi internal $2!$:
     $$C(5, 2) = \binom{5}{2} = \frac{5 \times 4}{2 \times 1} = \frac{20}{2} = 10$$
  $$\mathbf{\text{Jawaban 2c: Terbentuk } 10 \text{ kombinasi sub-tim unik}}$$

---

### **8.3 Soal 3: Pohon Keputusan Kombinatorial dan Analisis Percabangan**

> [!question] 📝 **Teks Soal 3**
> Di sebuah perusahaan perangkat lunak, Anda diminta untuk mengembangkan algoritme pencarian yang efisien. Algoritme tersebut harus memeriksa berbagai kemungkinan konfigurasi dari suatu masalah kombinatorial. Anda memutuskan untuk menggunakan pohon kombinatorial untuk menganalisis kompleksitas algoritme:
> a. Misalkan Anda memiliki sebuah pohon kombinatorial dengan kedalaman $d$, di mana setiap node memiliki $b$ cabang. Hitunglah jumlah total node dalam pohon tersebut jika kedalaman $d = 3$ dan setiap node memiliki $b = 2$ cabang.
> b. Dalam pohon kombinatorial yang dibangun, setiap cabang mewakili keputusan yang diambil. Jika pohon memiliki 4 level, dan setiap level memiliki 3 cabang, berapa banyak node yang ada pada level ke-2 dari pohon tersebut?

#### **Penjabaran dan Langkah Penyelesaian:**

Struktur pohon kombinatorial (*combinatorial search tree*) memodelkan pohon rekursi pada algoritme *Divide-and-Conquer* atau pohon ruang status (*state-space tree*) pada algoritme *Backtracking* dan *Branch-and-Bound*.

##### **Bagian a: Jumlah Total Node Pohon ($d = 3, b = 2$)**
- **Struktur Tingkatan Pohon (Konvensi Kedalaman Komputasi Standard):**
  Kedalaman $d$ menyatakan panjang lintasan terpanjang dari simpul akar (*root*) ke daun (*leaf*). Simpul akar berada pada kedalaman $0$.
  - Kedalaman $0$ (Root): $b^0 = 2^0 = 1$ node
  - Kedalaman $1$: $b^1 = 2^1 = 2$ node
  - Kedalaman $2$: $b^2 = 2^2 = 4$ node
  - Kedalaman $3$: $b^3 = 2^3 = 8$ node
- **Perhitungan Total Node Melalui Deret Geometri Hingga:**
  $$N_{\text{total}} = \sum_{i=0}^{d} b^i = \sum_{i=0}^{3} 2^i = 2^0 + 2^1 + 2^2 + 2^3 = 1 + 2 + 4 + 8 = 15$$
  Secara analitis menggunakan rumus deret geometri $S_n = \frac{a(r^n - 1)}{r - 1}$:
  $$N_{\text{total}} = \frac{b^{d+1} - 1}{b - 1} = \frac{2^{3+1} - 1}{2 - 1} = \frac{2^4 - 1}{1} = 16 - 1 = 15$$
  $$\mathbf{\text{Jawaban 3a: Total node adalah } 15 \text{ node}}$$

> [!tip] 📌 **Catatan Alternatif Indeks Kedalaman:**
> Jika kedalaman dihitung berdasar jumlah tingkat simpul (*depth as levels/height where root is at depth 1*), maka $d = 3$ menghasilkan $\sum_{i=0}^2 2^i = 1 + 2 + 4 = 7$ node. Namun dalam literatur sains komputasi standar (Cormen et al. / CLRS), kedalaman akar didefinisikan sebagai $0$, sehingga total node dengan kedalaman $3$ adalah **$15$ node**.

---

##### **Bagian b: Jumlah Node pada Level ke-2 ($b = 3$)**
- **Analisis Level Pohon:**
  - **Konvensi Standar Berakar Nol (Level $0$ = Root):**
    - Level $0$: $3^0 = 1$ node (Akar)
    - Level $1$: $3^1 = 3$ node (Anak langsung dari akar)
    - Level $2$: $3^2 = 9$ node
    - Level $3$: $3^3 = 27$ node
    $$N_{\text{level 2}} = 3^2 = 9 \text{ node}$$
  - **Konvensi Alternatif 1-Based (Level $1$ = Root):**
    - Level $1$: $3^0 = 1$ node
    - Level $2$: $3^1 = 3$ node
    - Level $3$: $3^2 = 9$ node
    - Level $4$: $3^3 = 27$ node
    $$N_{\text{level 2}} = 3^{2-1} = 3 \text{ node}$$
- **Kesimpulan Resmi:** Mengikuti konvensi baku struktur data hierarkis di mana level ke-$k$ memuat $b^k$ node, jumlah node pada level ke-2 adalah **$9$ node** (atau **$3$ node** jika naskah mengadopsi penomoran 1-based level 1 = akar).

---

### **8.4 Soal 4: Prinsip Inklusi-Eksklusi (PIE) dan Analisis Himpunan Solusi**

> [!question] 📝 **Teks Soal 4**
> Prinsip Inklusi-Eksklusi adalah sebuah metode dalam teori himpunan dan probabilitas yang digunakan untuk menghitung ukuran atau jumlah dari union (gabungan) beberapa himpunan yang saling tumpang tindih. Prinsip ini membantu dalam menghindari penghitungan ganda dengan memperhitungkan dan mengoreksi tumpang tindih antara himpunan-himpunan tersebut.
> 
> Misalkan, dalam sebuah proyek optimisasi, Anda harus menghitung jumlah solusi valid dari beberapa kondisi yang tumpang tindih. Anda memiliki 3 kondisi $A, B$, dan $C$, dengan masing-masing kondisi memiliki jumlah solusi yang memenuhi sebagai berikut:
> $$|A| = 50, \quad |B| = 30, \quad |C| = 20$$
> Selain itu, terdapat tumpang tindih antara kondisi:
> $$|A \cap B| = 15, \quad |A \cap C| = 10, \quad |B \cap C| = 5$$
> Jumlah solusi yang memenuhi ketiga kondisi bersamaan adalah:
> $$|A \cap B \cap C| = 2$$
> Hitung jumlah solusi yang memenuhi **setidaknya satu** dari kondisi $A, B$, atau $C$ menggunakan prinsip inklusi-eksklusi!

#### **Penjabaran dan Langkah Penyelesaian:**

Frasa *"memenuhi setidaknya satu dari kondisi $A, B$, atau $C$"* secara matematis ekuivalen dengan kardinalitas operasi gabungan (*union*) dari ketiga himpunan, yaitu $|A \cup B \cup C|$.

##### **1. Teorema Formal Prinsip Inklusi-Eksklusi untuk Tiga Himpunan:**
$$|A \cup B \cup C| = \underbrace{\sum |X_i|}_{\text{Inklusi Ordo 1}} - \underbrace{\sum |X_i \cap X_j|}_{\text{Eksklusi Ordo 2}} + \underbrace{|A \cap B \cap C|}_{\text{Inklusi Ordo 3}}$$
$$\begin{aligned}
|A \cup B \cup C| = & (|A| + |B| + |C|) \\
& - (|A \cap B| + |A \cap C| + |B \cap C|) \\
& + (|A \cap B \cap C|)
\end{aligned}$$

##### **2. Substitusi Nilai Numerik ke dalam Rumus:**
- **Langkah 1 (Inklusi Kardinalitas Tunggal):**
  $$|A| + |B| + |C| = 50 + 30 + 20 = 100$$
- **Langkah 2 (Eksklusi Irisan Berpasangan):**
  $$|A \cap B| + |A \cap C| + |B \cap C| = 15 + 10 + 5 = 30$$
- **Langkah 3 (Inklusi Irisan Tiga Himpunan):**
  $$|A \cap B \cap C| = 2$$

##### **3. Kalkulasi Akhir:**
$$|A \cup B \cup C| = 100 - 30 + 2 = 72$$
$$\mathbf{\text{Jawaban Soal 4: } 72 \text{ solusi valid}}$$

##### **4. Dekonstruksi Intuisi Koreksi Overcounting:**
1. **Penjumlahan Awal ($100$):** Elemen yang memenuhi tepat satu kondisi dihitung $1$ kali. Namun, elemen yang berada pada perpotongan dua himpunan terhitung $2$ kali, dan elemen pada perpotongan ketiga himpunan terhitung $3$ kali.
2. **Pengurangan Irisan Dua Himpunan ($-30$):** Elemen perpotongan dua himpunan dikurangi $1$ kali sehingga kini terhitung tepat $1$ kali. Namun, elemen perpotongan ketiga himpunan yang tadinya terhitung $3$ kali kini dikurangkan sebanyak $3 \times 1 = 3$ kali, menyebabkannya terhitung $3 - 3 = 0$ kali (*hilang sama sekali dari total*).
3. **Kompensasi Irisan Tiga Himpunan ($+2$):** Ditambahkan kembali $1$ kali agar terhitung secara adil dan tepat $1$ kali dalam gabungan akhir.

---

### **8.5 Soal 5: Metode dan Ragam Teknik Pembuktian Matematis**

> [!question] 📝 **Teks Soal 5**
> Lakukan pembuktian untuk mencari kebenaran dari pernyataan-pernyataan berikut:
> a. Jika sebuah bilangan bulat $n$ adalah genap, maka nilai $3n + 2$ pastilah genap.
> b. Untuk setiap bilangan bulat positif $n$, $n^2 + 2$ pasti bernilai ganjil.
> c. Jika $a, b$, dan $c$ adalah tiga bilangan genap berurutan, nilai rata-rata dari ketiga bilangan tersebut akan sama dengan $b$.
> d. Buktikan dengan kontradiksi bahwa untuk setiap bilangan bulat $a$ dan $b$, $a^2 - 4b - 1 \neq 0$ (sediakan pembuktian lengkap).
> e. Buktikan dengan induksi matematika bahwa untuk setiap bilangan bulat positif $n$, jumlah deret aritmetika $1 + 2 + 3 + \dots + n$ adalah $\frac{n(n + 1)}{2}$.

---

#### **Sub-soal 5.a: Pembuktian Paritas $3n + 2$**
- **Pernyataan:** $\forall n \in \mathbb{Z}$, jika $n$ genap, maka $3n + 2$ genap.
- **Metode:** **Pembuktian Langsung (*Direct Proof*)**.
- **Langkah Pembuktian:**
  1. *Premis:* Misalkan $n$ adalah sembarang bilangan bulat genap.
  2. Berdasarkan definisi bilangan genap, terdapat suatu bilangan bulat $k \in \mathbb{Z}$ sedemikian sehingga:
     $$n = 2k$$
  3. Substitusikan representasi $n = 2k$ ke dalam bentuk aljabar $3n + 2$:
     $$3n + 2 = 3(2k) + 2 = 6k + 2$$
  4. Faktorkan faktor persekutuan $2$ ke luar:
     $$3n + 2 = 2(3k + 1)$$
  5. Definisikan $m = 3k + 1$. Karena operasi perkalian dan penjumlahan bilangan bulat bersifat tertutup pada $\mathbb{Z}$, maka $m \in \mathbb{Z}$.
  6. Karena $3n + 2 = 2m$ dengan $m \in \mathbb{Z}$, berdasarkan definisi bilangan bulat genap, terbukti bahwa $3n + 2$ adalah bilangan genap.
  $$\mathbf{\text{Kesimpulan 5a: Terbukti BENAR } (\blacksquare)}$$

---

#### **Sub-soal 5.b: Evaluasi Paritas $n^2 + 2$**
- **Pernyataan:** Untuk setiap bilangan bulat positif $n$, $n^2 + 2$ pasti bernilai ganjil.
- **Klaim Predikat:** $\forall n \in \mathbb{Z}^+, \text{Ganjil}(n^2 + 2)$.
- **Metode:** **Penyangkalan dengan Contoh Penyangkal (*Disproof by Counterexample*)**.
- **Langkah Pembuktian:**
  1. Suatu pernyataan berkuantor universal bernilai salah jika dapat ditunjukkan setidaknya satu nilai $n \in \mathbb{Z}^+$ yang melanggar kesimpulan.
  2. Pilih contoh penyangkal bilangan bulat positif genap, misalnya $n = 2$:
     $$n^2 + 2 = (2)^2 + 2 = 4 + 2 = 6$$
  3. Angka $6$ merupakan bilangan **genap** ($6 = 2 \times 3$), yang berkontradiksi dengan klaim bahwa nilainya harus ganjil.
  4. Secara umum, jika $n$ genap ($n = 2k$), maka:
     $$n^2 + 2 = (2k)^2 + 2 = 4k^2 + 2 = 2(2k^2 + 1) \implies \text{pasti GENAP}$$
  $$\mathbf{\text{Kesimpulan 5b: Pernyataan SALAH / TIDAK VALID } (\blacksquare)}$$

---

#### **Sub-soal 5.c: Rata-rata Tiga Bilangan Genap Berurutan**
- **Pernyataan:** Jika $a, b$, dan $c$ adalah tiga bilangan genap berurutan, nilai rata-rata dari ketiga bilangan tersebut akan sama dengan $b$.
- **Metode:** **Pembuktian Langsung (*Direct Proof*)**.
- **Langkah Pembuktian:**
  1. Dua bilangan genap berurutan memiliki beda suku tetap sebesar $2$.
  2. Karena suku tengah adalah $b$ (dengan $b$ genap), maka bilangan sebelum dan sesudahnya dapat diekspresikan relatif terhadap $b$:
     $$a = b - 2, \quad c = b + 2$$
  3. Rumus rata-rata aritmetika $\bar{x}$ dari ketiga bilangan adalah:
     $$\bar{x} = \frac{a + b + c}{3}$$
  4. Substitusikan representasi $a$ dan $c$ ke dalam rumus rata-rata:
     $$\bar{x} = \frac{(b - 2) + b + (b + 2)}{3}$$
  5. Sederhanakan pembilang:
     $$\bar{x} = \frac{b - 2 + b + b + 2}{3} = \frac{3b + (-2 + 2)}{3} = \frac{3b}{3} = b$$
  6. Hasil perhitungan membuktikan secara aljabar bahwa rata-rata dari ketiga bilangan tersebut identik dengan nilai suku tengah $b$.
  $$\mathbf{\text{Kesimpulan 5c: Terbukti BENAR } (\blacksquare)}$$

---

#### **Sub-soal 5.d: Pembuktian dengan Kontradiksi ($a^2 - 4b - 1 \neq 0$)**

> [!warning] ⚠️ **Catatan Penting: Analisis Typo Naskah Asli vs Teorema Kanonikal**
> Teks tertulis di lembar soal LKP mencantumkan persamaan:
> $$a^2 - 4b - 1 \neq 0$$
> - **Uji Kasus Literal:** Jika diuji secara literal, untuk $a$ ganjil, $a^2 \equiv 1 \pmod 4$. Contoh: Ambil $a = 1, b = 0$, maka $1^2 - 4(0) - 1 = 0$. Atau ambil $a = 3, b = 2$, maka $3^2 - 4(2) - 1 = 9 - 8 - 1 = 0$. Jadi persamaan literal memiliki pasangan bilangan bulat yang memenuhi!
> - **Sumber Typo Standar:** Ini merupakan salah ketik umum dari teorema kanonikal pada buku teks acuan (*Kenneth H. Rosen, Discrete Mathematics and Its Applications*), di mana persamaan aslinya adalah:
> $$a^2 - 4b - 2 \neq 0 \quad \text{(atau } a^2 - 4b - 3 \neq 0\text{)}$$
> Berikut disajikan pembuktian kontradiksi formal untuk versi **Kanonikal ($a^2 - 4b - 2 \neq 0$)** yang dimaksud oleh silabus, serta catatan solusi untuk versi cetak literal.

##### **1. Pembuktian Kontradiksi untuk Versi Kanonikal: $\forall a, b \in \mathbb{Z}, \, a^2 - 4b - 2 \neq 0$**
- **Langkah 1 (Asumsi Pengandaian Negasi):**
  Andaikan ingkaran dari pernyataan bernilai benar. Yaitu, diasumsikan terdapat bilangan bulat $a, b \in \mathbb{Z}$ sedemikian sehingga:
  $$a^2 - 4b - 2 = 0$$
- **Langkah 2 (Manipulasi Aljabar):**
  Pindahkan suku-suku selain kuadrat ke ruas kanan:
  $$a^2 = 4b + 2$$
  Faktorkan konstanta $2$ pada ruas kanan:
  $$a^2 = 2(2b + 1)$$
- **Langkah 3 (Analisis Paritas $a$):**
  Karena $a^2 = 2k$ di mana $k = (2b + 1) \in \mathbb{Z}$, maka $a^2$ merupakan bilangan **genap**.
  *Lemma Paritas Kuadrat:* Jika kuadrat suatu bilangan bulat $a^2$ adalah genap, maka bilangan dasar $a$ haruslah bilangan **genap**.  
  *(Bukti Lemma secara Kontrapositif: Jika $a$ ganjil, $a = 2m+1 \implies a^2 = (2m+1)^2 = 4m^2+4m+1 = 2(2m^2+2m)+1$ yang bernilai ganjil).*
- **Langkah 4 (Substitusi Bentuk Genap):**
  Karena $a$ genap, maka dapat ditulis $a = 2p$ untuk suatu bilangan bulat $p \in \mathbb{Z}$.
  Substitusikan $a = 2p$ ke persamaan awal:
  $$(2p)^2 = 4b + 2 \implies 4p^2 = 4b + 2$$
- **Langkah 5 (Mencapai Kontradiksi Modular):**
  Bagi kedua ruas persamaan dengan $2$:
  $$2p^2 = 2b + 1$$
  Analisis sifat paritas dari kedua ruas:
  - Ruas kiri: $2p^2$ merupakan kelipatan $2$, sehingga pasti bilangan **GENAP** ($2p^2 \equiv 0 \pmod 2$).
  - Ruas kanan: $2b + 1$ merupakan bentuk dasar bilangan **GANJIL** ($2b + 1 \equiv 1 \pmod 2$).
  Sebuah bilangan bulat tidak mungkin bernilai genap dan ganjil pada saat yang bersamaan. Terjadi **KONTRADIKSI** logis:
  $$\text{Genap} = \text{Ganjil} \quad (\bot)$$
- **Langkah 6 (Kesimpulan):**
  Karena pengandaian menghasilkan kontradiksi, pengandaian tersebut haruslah **SALAH**. Maka pernyataan asli terbukti benar: untuk setiap bilangan bulat $a$ dan $b$, $a^2 - 4b - 2 \neq 0$ ($\blacksquare$).

##### **2. Catatan Analitis untuk Bentuk Cetak Literal ($a^2 - 4b - 1 \neq 0$):**
Jika dosen meminta pembuktian terhadap teks persis $a^2 - 4b - 1 \neq 0$:
$$a^2 - 4b - 1 = 0 \iff a^2 = 4b + 1$$
Karena kuadrat dari setiap bilangan ganjil $a = 2k + 1$ adalah:
$$(2k + 1)^2 = 4k^2 + 4k + 1 = 4(k^2 + k) + 1$$
Maka selalu dapat ditemukan pasangan bilangan bulat $a = 2k + 1$ dan $b = k^2 + k$ sedemikian sehingga $a^2 - 4b - 1 = 0$. Contoh konkrit penyangkal adalah $(a=1, b=0)$ dan $(a=3, b=2)$.

---

#### **Sub-soal 5.e: Pembuktian Induksi Matematika Deret Gauss**
- **Pernyataan:** Untuk setiap bilangan bulat positif $n \ge 1$, jumlah deret aritmetika:
  $$1 + 2 + 3 + \dots + n = \frac{n(n + 1)}{2}$$
- **Metode:** **Induksi Matematika (*Mathematical Induction*)**.
- **Formulasi Predikat:**
  Definisikan predikat $P(n)$ sebagai:
  $$P(n): \quad \sum_{i=1}^{n} i = \frac{n(n + 1)}{2}$$

##### **Langkah 1: Basis Induksi ($n = 1$)**
- Evaluasi Ruas Kiri (LHS) untuk $n = 1$:
  $$\text{LHS} = \sum_{i=1}^{1} i = 1$$
- Evaluasi Ruas Kanan (RHS) untuk $n = 1$:
  $$\text{RHS} = \frac{1(1 + 1)}{2} = \frac{1(2)}{2} = 1$$
- Karena $\text{LHS} = \text{RHS} = 1$, maka basis induksi $P(1)$ terbukti **BENAR**.

##### **Langkah 2: Hipotesis Induksi**
- Asumsikan bahwa $P(k)$ bernilai benar untuk suatu bilangan bulat positif sembarang $k \ge 1$. Yaitu:
  $$1 + 2 + 3 + \dots + k = \frac{k(k + 1)}{2}$$

##### **Langkah 3: Langkah Induksi (*Inductive Step*)**
- Harus dibuktikan bahwa berdasarkan asumsi $P(k)$, pernyataan $P(k + 1)$ juga bernilai benar, yaitu:
  $$1 + 2 + 3 + \dots + k + (k + 1) = \frac{(k + 1)((k + 1) + 1)}{2} = \frac{(k + 1)(k + 2)}{2}$$
- Mulai dari Ruas Kiri $P(k + 1)$:
  $$\text{LHS}_{k+1} = \underbrace{1 + 2 + 3 + \dots + k}_{\text{Gunakan Hipotesis Induksi } P(k)} + (k + 1)$$
- Substitusikan hipotesis induksi ke suku penjumlahan $1$ hingga $k$:
  $$\text{LHS}_{k+1} = \frac{k(k + 1)}{2} + (k + 1)$$
- Samakan penyebut kedua suku:
  $$\text{LHS}_{k+1} = \frac{k(k + 1)}{2} + \frac{2(k + 1)}{2} = \frac{k(k + 1) + 2(k + 1)}{2}$$
- Faktorkan keluar faktor persekutuan $(k + 1)$ pada pembilang:
  $$\text{LHS}_{k+1} = \frac{(k + 1)(k + 2)}{2}$$
- Perhatikan bahwa bentuk ini identik dengan target Ruas Kanan dari $P(k + 1)$:
  $$\text{LHS}_{k+1} = \text{RHS}_{k+1} = \frac{(k + 1)(k + 2)}{2}$$
- Maka langkah induksi terbukti benar: $P(k) \implies P(k + 1)$.

##### **Langkah 4: Kesimpulan**
Berdasarkan terbuktinya Basis Induksi dan Langkah Induksi, menurut **Prinsip Induksi Matematika**, proposisi $P(n)$ bernilai benar untuk seluruh bilangan bulat positif $n \in \mathbb{Z}^+$:
$$\forall n \in \mathbb{Z}^+, \quad \sum_{i=1}^n i = \frac{n(n + 1)}{2} \quad (\blacksquare)$$

---

### Kuis Interaktif Subbab 8: Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 1

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p01-quiz-subbab-08.html]]

---

## **9. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep berikut merangkum seluruh sintesis arsitektural dari **Kuliah 1**, mengintegrasikan landasan filosofis efisiensi bebas mesin, model perhitungan biaya operasi primitif, enam perkakas matematika (*toolboxes*), serta metodologi pembuktian program melalui *loop invariant*:

```mermaid
flowchart TD
    Root["<b>Kuliah 1: Analisis Algoritme & Landasan Matematika</b>"]

    %% Branch 1: Filosofi & Efisiensi
    Root --> B1["<b>1. Urgensi & Evaluasi Bebas Mesin</b>"]
    B1 --> B1_1["<b>Definisi Algoritme</b><br/>- Prosedur langkah-demi-langkah<br/>- Menyelesaikan masalah komputasi<br/>- Berhenti dalam waktu berhingga (terminasi)"]
    B1 --> B1_2["<b>Correctness vs Efficiency</b><br/>- Correctness: Menjamin jawaban benar<br/>- Efficiency: Menjamin kelayakan saat n bertambah"]
    B1 --> B1_3["<b>Bounded Resources</b><br/>- Computing Time & Memory Space terbatas"]
    B1 --> B1_4["<b>Studi Kasus Hardware</b><br/>Komputer B (50n log n) 20x lebih cepat<br/>dibanding Superkomputer A (2n^2) pada n=10^6"]
    B1 --> B1_5["<b>Machine-Independent Analysis</b><br/>Mengukur laju pertumbuhan jumlah operasi (growth rate),<br/>bebas dari bias stopwatch detik fisik"]

    %% Branch 2: Model Biaya
    Root --> B2["<b>2. Model Waktu Eksekusi Teoretis</b>"]
    B2 --> B2_1["<b>Operasi Sekuensial</b><br/>Tiap baris primitif berbiaya c konstan: c1 + c2"]
    B2 --> B2_2["<b>Percabangan (If-Else)</b><br/>Worst-case: c1 + max(c2, c3)"]
    B2 --> B2_3["<b>Perulangan Tunggal</b><br/>Pertumbuhan linier &Theta;(n)"]
    B2 --> B2_4["<b>Perulangan Bersarang Simetris</b><br/>Pertumbuhan kuadratik &Theta;(n^2)"]
    B2 --> B2_5["<b>Perulangan Dependen (Segitiga)</b><br/>1 + 2 + ... + n = n(n+1)/2 = &Theta;(n^2)"]

    %% Branch 3: 6 Mathematical Toolboxes
    Root --> B3["<b>3. Enam Perkakas Matematika (Toolboxes)</b>"]
    B3 --> T1["<b>Toolbox 1: Aljabar</b><br/>Faktorisasi & Suku Dominan<br/>3n^2 + 5n + 2 &rarr; &Theta;(n^2)"]
    B3 --> T2["<b>Toolbox 2: Barisan & Deret</b><br/>Notasi Sigma & Formulasi Deret<br/>&Sigma; i &approx; n^2/2, &Sigma; i^2 &approx; n^3/3"]
    B3 --> T3["<b>Toolbox 3: Kombinatorika</b><br/>Ukuran ruang pencarian brute force<br/>Prinsip Kali/Tambah, n!, Permutasi, Kombinasi"]
    B3 --> T4["<b>Toolbox 4: Teori Peluang</b><br/>Kasus Rata-rata & Nilai Harapan<br/>Sequential Search: E[C] = (n+1)/2"]
    B3 --> T5["<b>Toolbox 5: Logika Matematika</b><br/>Proposisi, Implikasi, Tabel Kebenaran,<br/>Kaidah Inferensi (Modus Ponens)"]
    B3 --> T6["<b>Toolbox 6: Teknik Pembuktian</b><br/>Direct, Contrapositive, Contradiction,<br/>Counterexample, Induksi Matematika"]

    %% Branch 4: Loop Invariant & Correctness
    Root --> B4["<b>4. Pembuktian Kebenaran (Loop Invariant)</b>"]
    B4 --> INV_Steps["<b>3 Pilar Invariant</b><br/>1. Inisialisasi (Base Case)<br/>2. Pemeliharaan (Inductive Step)<br/>3. Terminasi (Output Correct)"]
    B4 --> INV_Cases["<b>Studi Kasus Pembuktian</b><br/>- Penjumlahan Elemen Array<br/>- Pencarian Nilai Maksimum<br/>- Binary Search (Rentang [left..right])<br/>- Dekrementasi Variabel (x + y = c)<br/>- Fungsi Kuadrat SQ: S = k*n &rarr; S = n^2<br/>- Fungsi Faktorial FAC: F = k! &rarr; F = n!"]

    %% Styling
    style Root fill:#1e3a8a,stroke:#3b82f6,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
```

### **Struktur Taksonomi Konsep Kuliah 1**

- **I. Fondasi Analisis Asimtotik:**
  - *Filosofi Dasar:* Algoritme yang benar belum tentu efisien; batasan sumber daya menuntut minimalisasi laju pertumbuhan (*order of growth*).
  - *Objektivitas Analisis:* Mengabaikan faktor pengali konstan dan hardware spesifik, berfokus pada kelas pertumbuhan fungsi ($1 \prec \log n \prec n \prec n \log n \prec n^2 \prec n^3 \prec 2^n \prec n!$).
- **II. Model Waktu Komputasi:**
  - Evaluasi struktural kode: Sekuensial $\to$ Seleksi Kondisional $\to$ Iterasi Loop $\to$ Iterasi Bersarang Dependen/Independen.
- **III. Perkakas Matematika Analisis:**
  - *Aljabar Suku Dominan:* Menyaring suku berorde rendah saat $n \to \infty$.
  - *Kombinatorika & Peluang:* Mengukur kompleksitas ruang pencarian brute force dan mengevaluasi kinerja nilai ekspektasi pada input acak.
- **IV. Verifikasi Kebenaran Formal:**
  - *Loop Invariant:* Menjamin kebenaran semantik program melalui korespondensi langsung dengan tiga tahap Induksi Matematika (*Base Case $\to$ Induction Hypothesis $\to$ Inductive Conclusion*).

---

## **🏷️ Tag & Link Terkait**

- `#analisis-algoritme` `#landasan-matematika` `#loop-invariant` `#induksi-matematika` `#kompleksitas-asimtotik` `#aljabar` `#deret-sigma` `#kombinatorika` `#probabilitas` `#logika-matematika` `#teknik-pembuktian`
- Catatan terkait: [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---

# **📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini membedah kriteria evaluasi formal dalam menentukan kualitas suatu algoritme, bertransisi dari penjaminan **kebenaran semantik (*correctness*)** menuju optimasi **efisiensi komputasi (*computational efficiency*)**. Pembahasan membongkar lima pilar kebaikan algoritme (*Correctness*, *Time Efficiency*, *Space Efficiency*, *Simplicity*, dan *Optimality*), serta memetakan spektrum klaim ilmiah yang wajib dijustifikasi melalui penalaran deduktif alih-alih pengamatan empiris semata. Tiga teknik pembuktian kebenaran formal—**penalaran langsung (*direct proof*)**, **induksi matematika (*mathematical induction*)**, dan **invarian gelung (*loop invariant*)**—didekonstruksi secara matematis bersama arsitektur hierarki **lemma**, **teorema**, dan **bukti (*proof*)**. Selanjutnya, modul ini mengkritisi kelemahan pengukuran waktu berbasis stopwatch fisik (*runtime bias*), menetapkan metode perhitungan biaya operasi dasar ($f(n)$), membedah tiga skenario masukan (*Best*, *Average*, dan *Worst Case*), hingga merumuskan landasan **analisis asimtotik (*asymptotic analysis*)** melalui tiga notasi batas kurva pertumbuhan baku: $\mathcal{O}$ (*upper bound*), $\Omega$ (*lower bound*), dan $\Theta$ (*tight bound*).

---

## **📑 Daftar Isi**

- [[#1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]
  - [[#1.1 Lima Dimensi Kebaikan Algoritme]]
  - [[#1.2 Formulasi Formal Kebenaran Algoritme (Problem Specification)]]
  - [[#1.3 Spektrum Klaim Ilmiah Algoritme dalam Literatur Penelitian]]
  - [[#Kuis Interaktif Subbab 1: Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi]]
- [[#2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]
  - [[#2.1 Dikotomi Bukti Empiris vs Penalaran Matematis]]
  - [[#2.2 Keterbatasan Eksperimen ("What Happened") vs Kepastian Bukti ("What Must Hold")]]
  - [[#Kuis Interaktif Subbab 2: Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif]]
- [[#3. Taksonomi Teknik Pembuktian Kebenaran Algoritme]]
  - [[#3.1 Penalaran Langsung (Direct Reasoning) & Dekonstruksi Algoritme Maximum]]
  - [[#3.2 Induksi Matematika (Mathematical Induction) & Pembuktian Fungsi Faktorial]]
  - [[#3.3 Invarian Gelung (Loop Invariant) & Tiga Pilar Pembuktian Iteratif]]
  - [[#3.4 Pembuktian Komprehensif: Akumulasi Penjumlahan Elemen Array]]
  - [[#Kuis Interaktif Subbab 3: Taksonomi Teknik Pembuktian Kebenaran Algoritme]]
- [[#4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]
  - [[#4.1 Definisi dan Hierarki: Peran Lemma sebagai Penopang Teorema]]
  - [[#4.2 Alur Reduksi Klaim Kompleks melalui Dekomposisi Multi-Lemma]]
  - [[#4.3 Empat Kategori Fungsional Lemma]]
  - [[#Kuis Interaktif Subbab 4: Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari]]
- [[#5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]
  - [[#5.1 Mengapa Algoritme yang Benar Bisa Tetap Menjadi Algoritme yang Buruk?]]
  - [[#5.2 Kritik Pengukuran Runtime Stopwatch Empiris (Machine Dependency)]]
  - [[#5.3 Abstraksi Ukuran Input ($n$) dan Identifikasi Operasi Dasar (Basic Operations)]]
  - [[#5.4 Penurunan Model Fungsi Matematis $f(n)$]]
  - [[#Kuis Interaktif Subbab 5: Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah]]
- [[#6. Analisis Kasus Masukan: Best Case, Average Case, dan Worst Case]]
  - [[#6.1 Variabilitas Konfigurasi Masukan pada Ukuran Masalah yang Sama]]
  - [[#6.2 Studi Kasus Linear Search (Pencarian Sekuensial)]]
  - [[#6.3 Analisis Komparatif Perhitungan $f(n)$ pada Kasus Rata-Rata, Terbaik, dan Terburuk]]
  - [[#6.4 Distingsi Kritis: Skenario Input (Cases) vs Batas Asimtotik (Bounds)]]
  - [[#Kuis Interaktif Subbab 6: Analisis Kasus Masukan: Best Case, Average Case, dan Worst Case]]
- [[#7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]
  - [[#7.1 Hierarki Pertumbuhan Enam Kelas Fungsi Populer]]
  - [[#7.2 Analisis Skala Kuantitatif: Pertumbuhan Eksponensial Nilai Komputasi]]
  - [[#7.3 Urgensi Laju Pertumbuhan: Fenomena Dominasi Linier vs Kuadratik]]
  - [[#7.4 Metodologi Reduksi: Dari Biaya Eksak Menuju Laju Pertumbuhan]]
  - [[#Kuis Interaktif Subbab 7: Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik]]
- [[#8. Tiga Notasi Asimtotik Utama: Big-O, Big-Omega, dan Big-Theta]]
  - [[#8.1 Notasi Big-O ($\mathcal{O}$): Batas Atas Asimtotik (Asymptotic Upper Bound)]]
  - [[#8.2 Notasi Big-Omega ($\Omega$): Batas Bawah Asimtotik (Asymptotic Lower Bound)]]
  - [[#8.3 Notasi Big-Theta ($\Theta$): Batas Ketat Asimtotik (Asymptotically Tight Bound)]]
  - [[#8.4 Panduan Pengambilan Keputusan Pemilihan Notasi]]
  - [[#Kuis Interaktif Subbab 8: Tiga Notasi Asimtotik Utama: Big-O, Big-Omega, dan Big-Theta]]
- [[#9. Pembahasan Latihan Soal & Estimasi Skalabilitas Waktu]]
  - [[#9.1 Matriks Pemetaan Ukuran Input dan Operasi Dasar Masalah Klasik]]
  - [[#9.2 Perhitungan Komparatif Algoritme Rata-1 vs Rata-2 dengan Bobot Operasi]]
  - [[#9.3 Analisis Laju Pertumbuhan Waktu: Proyeksi Skalabilitas $n=8 \to n=16$]]
- [[#10. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2]]
  - [[#10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh]]
  - [[#10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B]]
  - [[#10.3 Soal 3: Penurunan Fungsi Biaya F(n) & Kompleksitas Perulangan Majemuk]]
  - [[#10.4 Soal 4: Perhitungan F(n) Algoritme Rata-1 vs Rata-2 & Analisis Percabangan Kondisional]]
- [[#11. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci]]
  - [[#Tabel Perbandingan Komprehensif]]
  - [[#Kesimpulan Bab]]
- [[#12. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#13. Tag & Link Terkait]]

---

## **1. Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi**

Dalam disiplin [[Analisis Algoritme]], pertanyaan fundamental yang menjadi titik tolak evaluasi rekayasa perangkat lunak adalah: *"Bagaimana kita mengetahui bahwa suatu algoritme berkualitas baik?"* (*How do we know that an algorithm is good?*). Sering kali praktisi pemula berasumsi bahwa keberhasilan komputasi semata-mata diukur dari kemampuannya menghasilkan keluaran yang benar. Namun, dalam konteks sains komputasi di bawah batasan sumber daya fisik (*bounded physical resources*), **kebenaran hanyalah syarat mutlak awal (*necessary condition*)**, bukan syarat kecukupan (*sufficient condition*).

### **1.1 Lima Dimensi Kebaikan Algoritme**

Kualitas suatu algoritme dievaluasi melalui lima dimensi kriteria utama yang saling melengkapi:

![[analgor-kriteria-lima-dimensi-kebaikan-01.png]]
> **Gambar 2.1:** Taksonomi lima kriteria utama kebaikan algoritme (*What Makes an Algorithm Good?*), menekankan pergeseran fokus evaluasi dari kebenaran semantik (*Correctness*) menuju efisiensi sumber daya (*Time & Space Efficiency*).

1. **Kebenaran (*Correctness*):**
   Apakah algoritme menjamin penyerahan jawaban yang benar dan sah untuk setiap kemungkinan masukan yang memenuhi spesifikasi masalah?
2. **Efisiensi Waktu (*Efficiency – Time*):**
   Berapa banyak operasi komputasi (pekerjaan pemrosesan) yang wajib dieksekusi oleh prosesor untuk menuntaskan algoritme tersebut?
3. **Efisiensi Ruang (*Efficiency – Space*):**
   Berapa besar alokasi memori kerja (RAM, struktur data dinamis, stack frame) yang dikonsumsi algoritme selama masa eksekusinya?
4. **Kesederhanaan & Kejelasan (*Simplicity / Clarity*):**
   Apakah struktur kode algoritme mudah dipahami, diverifikasi kebenarannya, diuji, dan diimplementasikan oleh rekayasawan perangkat lunak tanpa memicu ambiguitas?
5. **Optimalitas (*Optimality*):**
   Apakah algoritme tersebut merupakan solusi dengan kompleksitas teoretis terbaik yang mungkin dicapai di bawah model komputasi yang diberikan (tidak ada algoritme lain yang mampu menyelesaikan masalah tersebut dengan batas asimtotik yang lebih rendah)?

> [!important] Prinsip Dikotomi Evaluasi
> Algoritme yang baik bukan hanya tentang mendapatkan jawaban yang benar. Pada perkuliahan ini, evaluasi difokuskan secara mendalam pada dua pilar utama:
> - **Kebenaran (*Correctness*):** Apakah jawabannya terbukti benar secara matematis?
> - **Efisiensi (*Efficiency*):** Berapa banyak pekerjaan komputasi yang dibutuhkan saat ukuran masukan bertambah besar?

---

### **1.2 Formulasi Formal Kebenaran Algoritme (Problem Specification)**

Konsep kebenaran (*correctness*) tidak dapat didefinisikan secara intuitif, melainkan harus diturunkan dari kontrak spesifikasi masalah (*problem specification*).

```mermaid
flowchart LR
    In["<b>Masukan Valid</b><br/>(Valid Input &isin; D)"] --> Alg["<b>Algoritme</b><br/>Prosedur Komputasi f"]
    Alg --> Out["<b>Keluaran</b><br/>(Output &isin; R)"]
    Spec["<b>Spesifikasi Masalah</b><br/>Prekondisi & Postkondisi"] -.-> Alg
    Spec -.-> Test{"Apakah Output Memenuhi<br/>Spesifikasi Masalah?"}
    Out --> Test
    Test -- "Ya" --> Correct["<b>VALID & CORRECT</b>"]
    Test -- "Tidak / Loop Tak Hingga" --> Incorrect["<b>INCORRECT</b>"]

    style In fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style Alg fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style Out fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style Spec fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style Correct fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style Incorrect fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
```

> [!info] Definisi Formal Algoritme Benar (*Correct Algorithm*)
> Suatu algoritme $\mathcal{A}$ dikatakan **benar (*correct*)** jika dan hanya jika, untuk **setiap masukan valid** $x \in \mathcal{D}$ yang memenuhi prekondisi spesifikasi:
> 1. $\mathcal{A}$ dijamin **selalu berhenti (*terminates*)** dalam sejumlah langkah berhingga, dan
> 2. Keluaran yang dihasilkan, $\mathcal{A}(x)$, memenuhi seluruh relasi relasional dan batasan postkondisi yang ditetapkan oleh spesifikasi masalah:
> 
> $$\forall x \in \mathcal{D}_{\text{valid}}, \quad \text{Terminates}(\mathcal{A}, x) \land \text{Satisfies}(\mathcal{A}(x), \text{Spec}(x))$$

Sebagai ilustrasi konkret, perhatikan algoritme klasik pencarian nilai maksimum dalam sebuah larik (*array*) $A$ berukuran $n$:

```pascal
Algoritme Maximum(A, n)
1  max = A[1]
2  for i = 2 to n do
3      if A[i] > max then
4          max = A[i]
5  return max
```

Secara intuitif, variabel `max` menyimpan nilai maksimum sementara dari sublarik yang telah diperiksa. Namun, pernyataan bahwa *"algoritme ini selalu mengembalikan nilai maksimum dalam array A"* merupakan sebuah **klaim matematis (*claim*)** yang menuntut pembuktian formal, bukan sekadar kepercayaan intuitif.

---

### **1.3 Spektrum Klaim Ilmiah Algoritme dalam Literatur Penelitian**

Ketika seorang peneliti atau ilmuwan komputer mengusulkan sebuah algoritme baru dalam publikasi ilmiah (*research paper*), perancang sebenarnya sedang mengajukan serangkaian **klaim teoretis (*claims*)**. 

![[analgor-kriteria-klaim-algoritme-paper-02.png]]
> **Gambar 2.2:** Serangkaian klaim fundamental yang menyertai usulan algoritme dalam publikasi ilmiah (*An Algorithm Comes With Claims*), mencakup kebenaran, terminasi, kelengkapan, optimalitas, dan efisiensi.

Setiap klaim tersebut menuntut justifikasi rigor:
1. **Kebenaran (*Correctness*):** Algoritme terbukti mengembalikan hasil yang sesuai dengan spesifikasi untuk setiap instans masukan.
2. **Terminasi (*Termination*):** Algoritme terbukti pada akhirnya selalu berhenti dan tidak pernah terjebak dalam perulangan tak hingga (*infinite loop*) atau kebuntuan (*deadlock*).
3. **Kelengkapan (*Completeness*):** Algoritme tidak pernah melewatkan solusi yang dicari jika solusi tersebut memang eksis di dalam ruang pencarian.
4. **Optimalitas (*Optimality*):** Solusi yang ditemukan terbukti memiliki kualitas terbaik (misalnya biaya terendah atau bobot maksimum) di antara seluruh kandidat solusi yang valid.
5. **Efisiensi (*Efficiency*):** Algoritme menyelesaikan komputasi dalam penggunaan waktu dan memori yang terbukti lebih hemat dibandingkan pendekatan yang sudah ada sebelumnya.

$$\text{Analisis Algoritme} \equiv \text{Aktivitas Membuat dan Menjustifikasi Klaim Formal tentang Algoritme}$$

### Kuis Interaktif Subbab 1: Paradigma Kebaikan Algoritme: Dari Kebenaran Menuju Efisiensi

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-01.html]]

---

## **2. Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif**

Untuk menyatakan secara sah bahwa suatu algoritme memiliki sifat tertentu, pengembang harus menyajikan justifikasi yang meyakinkan. Terdapat dua metodologi utama yang saling melengkapi namun memiliki derajat kepastian yang sangat berbeda:

![[analgor-kriteria-justifikasi-empiris-matematis-03.png]]
> **Gambar 2.3:** Perbandingan metodologis antara pembuktian empiris (*Empirical Evidence*) dan penalaran matematis (*Mathematical Reasoning*).

### **2.1 Dikotomi Bukti Empiris vs Penalaran Matematis**

| Parameter Evaluasi | Pendekatan Bukti Empiris (*Empirical Evidence*) | Pendekatan Penalaran Matematis (*Mathematical Reasoning*) |
| :--- | :--- | :--- |
| **Landasan Metode** | Pengamatan dan pengumpulan data eksekusi di dunia nyata. | Logika simbolik deduktif dan prinsip-prinsip matematika murni. |
| **Bentuk Aktivitas** | Pengujian kasus uji (*Testing*), Eksperimen profil (*Experiments*), Uji tolok ukur (*Benchmarking*). | Penulisan lema, teorema, pembuktian langsung, induksi, dan invarian gelung (*Formal Proof*). |
| **Cakupan Ruang Masukan** | Terbatas hanya pada subset data uji tertentu yang dipilih (sampel berhingga). | Universal; mencakup seluruh ruang masukan valid ($\forall x \in \mathcal{D}$), termasuk kasus terburuk tak terduga. |
| **Hasil yang Diperoleh** | Menunjukkan apa yang terjadi pada kasus-kasus yang diuji (*"What happened on tested cases"*). | Menetapkan apa yang **pasti berlaku** di bawah asumsi yang dinyatakan (*"What must hold under stated assumptions"*). |
| **Status Kepastian** | Induktif probabel; tidak menjamin ketiadaan bug tersembunyi pada masukan lain. | Deduktif mutlak; menjamin ketiadaan anomali logika selama premis terpenuhi. |

### **2.2 Keterbatasan Eksperimen ("What Happened") vs Kepastian Bukti ("What Must Hold")**

Sebagai pepatah terkenal dari Edsger W. Dijkstra:
> *"Program testing can be used to show the presence of bugs, but never to show their absence!"*
> *(Pengujian program dapat digunakan untuk membuktikan keberadaan bug, namun tidak akan pernah mampu membuktikan ketiadaan bug!)*

Eksperimen empiris sangat berharga untuk memvalidasi kinerja praktis pada mesin nyata dan membandingkan *cache performance*. Namun, untuk membuktikan kebenaran umum algoritme, **penalaran matematis deduktif adalah satu-satunya standar bukti yang diakui secara ilmiah**.

### Kuis Interaktif Subbab 2: Metodologi Justifikasi Klaim: Bukti Empiris vs Penalaran Deduktif

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-02.html]]

---

## **3. Taksonomi Teknik Pembuktian Kebenaran Algoritme**

Terdapat tiga teknik pembuktian matematis yang paling fundamental dalam analisis algoritme:

```mermaid
flowchart TD
    Tech["<b>Teknik Pembuktian Kebenaran Algoritme</b>"]
    Tech --> T1["<b>1. Penalaran Langsung (Direct Reasoning)</b><br/>Menelusuri semantik kode langkah demi langkah<br/>Kasus penggunaan: Algoritme sekuensial sederhana"]
    Tech --> T2["<b>2. Induksi Matematika (Induction)</b><br/>Basis induksi (n=1) & Langkah induksi (P(k) &rArr; P(k+1))<br/>Kasus penggunaan: Algoritme rekursif & parameter ukuran n"]
    Tech --> T3["<b>3. Invarian Gelung (Loop Invariant)</b><br/>Sifat predikat logis yang terjaga di setiap siklus loop<br/>Kasus penggunaan: Algoritme iteratif (While / For)"]

    style Tech fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style T1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style T2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style T3 fill:#ecfdf5,stroke:#059669,stroke-width:2px
```

---

### **3.1 Penalaran Langsung (Direct Reasoning) & Dekonstruksi Algoritme Maximum**

Penalaran langsung membuktikan kebenaran dengan mengikuti alur logika instruksi kode satu per satu secara runut dari kondisi awal hingga kondisi akhir.

**Masalah:** Buktikan bahwa algoritme pencarian nilai maksimum berikut selalu mengembalikan nilai terbesar dari larik $A[1..n]$:
```pascal
max = A[1]
for i = 2 to n do
    if A[i] > max then
        max = A[i]
return max
```

**Strategi Pembuktian Langsung:**
Definisikan proposisi $P(k)$: *"Setelah memproses elemen ke-$k$, variabel `max` berisi nilai terbesar di antara elemen-elemen subarray $A[1..k]$."*
1. **Inisialisasi ($i=1$):**
   Sebelum perulangan dimulai, `max` diinisialisasi dengan $A[1]$. Sublarik yang diproses adalah $A[1..1]$, dan nilai terbesarnya secara trivial adalah $A[1]$. Maka $P(1)$ benar.
2. **Pemeliharaan ($2 \le i \le n$):**
   Asumsikan $P(i-1)$ benar, yaitu `max` adalah $\max(A[1..i-1])$.
   Pada iterasi ke-$i$, algoritme membandingkan $A[i]$ dengan `max`:
   - Jika $A[i] \le max$, nilai `max` tidak berubah. Karena $A[i] \le \max(A[1..i-1])$, maka nilai `max` tetap merupakan nilai terbesar dari seluruh elemen $A[1..i]$.
   - Jika $A[i] > max$, instruksi baris 4 dieksekusi: $max \leftarrow A[i]$. Karena $A[i]$ lebih besar dari seluruh elemen di $A[1..i-1]$, maka $A[i]$ adalah elemen terbesar dari $A[1..i]$.
   Dalam kedua kondisi di atas, setelah iterasi ke-$i$, `max` selalu memegang nilai $\max(A[1..i])$. Maka $P(i)$ terbukti benar.
3. **Terminasi ($i = n$):**
   Perulangan berhenti setelah $i = n$. Dari langkah pemeliharaan, $P(n)$ bernilai benar, yaitu:
   
   $$max = \max(A[1..n])$$
   
   Karena nilai yang dikembalikan pada baris 5 adalah variabel `max`, maka algoritme terbukti benar untuk sembarang larik masukan $A[1..n]$. $\blacksquare$

---

### **3.2 Induksi Matematika (Mathematical Induction) & Pembuktian Fungsi Faktorial**

Induksi matematika digunakan untuk membuktikan bahwa suatu properti algoritme $P(n)$ berlaku untuk seluruh bilangan bulat $n \ge n_0$.

**Masalah:** Buktikan bahwa algoritme perhitungan faktorial berikut benar mengembalikan nilai $n!$ untuk setiap bilangan bulat $n \ge 1$:
```pascal
fact = 1
for i = 2 to n do
    fact = fact * i
return fact
```

**Pembuktian dengan Induksi Matematika:**
Definisikan predikat $P(n)$: *"Algoritme mengembalikan nilai $n!$ untuk masukan bilangan bulat $n \ge 1$."*

1. **Basis Induksi ($n = 1$):**
   Untuk masukan $n = 1$, variabel `fact` diinisialisasi bernilai $1$.
   Kondisi perulangan `for i = 2 to 1` bernilai salah sejak awal, sehingga perulangan diabaikan sama sekali (*loop does not execute*).
   Algoritme langsung mengeksekusi perintah `return fact`, mengembalikan nilai $1$.
   Karena definisi faktorial $1! = 1$, maka algoritme mengembalikan nilai yang tepat. $P(1)$ terbukti **BENAR**.

2. **Hipotesis Induksi:**
   Asumsikan pernyataan $P(k)$ bernilai benar untuk suatu bilangan bulat $k \ge 1$.
   Artinya, ketika algoritme dijalankan untuk masukan $n = k$, setelah iterasi loop ke-$k$ selesai, variabel `fact` bernilai $k!$.

3. **Langkah Induksi ($n = k + 1$):**
   Tinjau eksekusi algoritme untuk masukan $n = k + 1$.
   Perulangan berjalan dari $i = 2$ hingga $i = k + 1$.
   Berdasarkan hipotesis induksi, setelah menyelesaikan iterasi untuk $i = 2, 3, \dots, k$, nilai variabel `fact` adalah $k!$.
   Pada iterasi terakhir ($i = k + 1$), algoritme mengeksekusi operasi aritmetika:
   
   $$\text{fact}_{\text{baru}} = \text{fact}_{\text{lama}} \times (k + 1) = k! \times (k + 1)$$
   
   Berdasarkan definisi rekursif faktorial matematika, $k! \times (k + 1) = (k + 1)!$.
   Setelah iterasi ini, perulangan berhenti dan algoritme mengembalikan nilai $\text{fact} = (k + 1)!$.
   Maka $P(k + 1)$ terbukti **BENAR**.

**Kesimpulan:**
Berdasarkan Prinsip Induksi Matematika, $P(n)$ benar untuk seluruh bilangan bulat $n \ge 1$. Algoritme terbukti benar. $\blacksquare$

---

### **3.3 Invarian Gelung (Loop Invariant) & Tiga Pilar Pembuktian Iteratif**

Metode [[Invarian Gelung (Loop Invariant)]] adalah teknik pembuktian formal yang dirancang khusus untuk memverifikasi kebenaran algoritme iteratif. Konsep ini analog dengan induksi matematika, di mana invarian menyatakan suatu predikat kondisi logis yang dipertahankan kebenarannya sepanjang siklus hidup perulangan.

![[analgor-kriteria-alur-dari-lemma-ke-teorema-05.png]]
> **Gambar 2.4:** Tiga pilar metodologi pembuktian berbasis invarian gelung (*The Idea of a Loop Invariant*): Inisialisasi (*Initialization*), Pemeliharaan (*Maintenance*), dan Terminasi (*Termination*).

> [!important] Tiga Tahap Wajib Loop Invariant
> Untuk membuktikan kebenaran algoritme iteratif, sebuah invarian $\mathcal{I}$ harus memenuhi tiga kriteria ketat:
> 1. **Inisialisasi (*Initialization*):** Invarian $\mathcal{I}$ harus bernilai **benar sebelum iterasi pertama** dari perulangan dimulai (berkorespondensi dengan *Base Case* pada induksi).
> 2. **Pemeliharaan (*Maintenance*):** Jika invarian $\mathcal{I}$ bernilai **benar sebelum suatu iterasi**, maka $\mathcal{I}$ harus tetap bernilai **benar setelah iterasi tersebut selesai** dieksekusi (berkorespondensi dengan *Inductive Step*).
> 3. **Terminasi (*Termination*):** Ketika perulangan berhenti (*loop terminates*), invarian $\mathcal{I}$ memberikan properti matematis fundamental yang membuktikan bahwa algoritme menghasilkan keluaran yang benar sesuai spesifikasi masalah.

---

### **3.4 Pembuktian Komprehensif: Akumulasi Penjumlahan Elemen Array**

Tinjau algoritme iteratif untuk menjumlahkan seluruh elemen larik $A[1..n]$:
```pascal
sum = 0
i = 1
while i <= n do
    sum = sum + A[i]
    i = i + 1
return sum
```

**Tujuan Pembuktian:**
Buktikan bahwa algoritme selalu mengembalikan nilai:

$$\text{Nilai Akhir} = \sum_{j=1}^n A[j]$$

**Formulasi Invarian Gelung ($\mathcal{I}$):**
Pada awal setiap iterasi perulangan `while` (tepat sebelum evaluasi kondisi $i \le n$), berlaku:

$$\mathcal{I}: \quad sum = \sum_{j=1}^{i-1} A[j] \quad \land \quad 1 \le i \le n + 1$$

*Intuisi matematis:* Variabel `sum` selalu menyimpan akumulasi penjumlahan dari elemen-elemen yang indeksnya telah selesai diproses ($A[1], A[2], \dots, A[i-1]$).

```mermaid
sequenceDiagram
    autonumber
    participant Init as "1. Inisialisasi (Sebelum Loop)"
    participant Maint as "2. Pemeliharaan (Badan Loop)"
    participant Term as "3. Terminasi (Loop Berhenti)"

    Note over Init: sum = 0, i = 1<br/>sum = Σ_{j=1}^0 A[j] = 0 (Benar!)
    Init->>Maint: Masuk ke Iterasi i
    Note over Maint: Asumsi sum = Σ_{j=1}^{i-1} A[j]<br/>sum_baru = sum + A[i] = Σ_{j=1}^i A[j]<br/>i' = i + 1 → sum = Σ_{j=1}^{i'-1} A[j] (Benar!)
    Maint->>Term: Kondisi i ≤ n bernilai False (i = n + 1)
    Note over Term: Substitusi i = n + 1 ke Invarian:<br/>sum = Σ_{j=1}^{(n+1)-1} A[j] = Σ_{j=1}^n A[j] (TERBUKTI BENAR!)
```

**Langkah Pembuktian Formal:**
1. **Inisialisasi (*Initialization*):**
   Sebelum perulangan dijalankan untuk pertama kali:
   - `sum = 0`
   - `i = 1`
   Maka batas atas penjumlahan pada formula invarian adalah $i - 1 = 1 - 1 = 0$:
   
   $$\sum_{j=1}^0 A[j] = 0 \quad (\text{penjumlahan kosong / empty sum})$$
   
   Nilai variabel `sum` ($0$) persis sama dengan hasil evaluasi formula deret ($0$). Selain itu, $1 \le 1 \le n + 1$ terpenuhi. Dengan demikian, invarian $\mathcal{I}$ bernilai **BENAR** sebelum iterasi pertama.

2. **Pemeliharaan (*Maintenance*):**
   Asumsikan invarian $\mathcal{I}$ bernilai benar pada awal suatu iterasi untuk indeks $i \le n$, yaitu:
   
   $$sum_{\text{lama}} = \sum_{j=1}^{i-1} A[j]$$
   
   Badan perulangan kemudian mengeksekusi dua instruksi:
   - Baris 4: $sum_{\text{baru}} = sum_{\text{lama}} + A[i]$
     Substitusikan nilai $sum_{\text{lama}}$:
     
     $$sum_{\text{baru}} = \left(\sum_{j=1}^{i-1} A[j]\right) + A[i] = \sum_{j=1}^i A[j]$$
     
   - Baris 5: Indeks diperbarui: $i_{\text{baru}} = i + 1$.
   Nyatakan formula penjumlahan menggunakan variabel indeks baru $i_{\text{baru}}$:
   Karena $i = i_{\text{baru}} - 1$, maka:
   
   $$sum_{\text{baru}} = \sum_{j=1}^{i_{\text{baru}} - 1} A[j]$$
   
   Karena $i \le n$, maka $i_{\text{baru}} = i + 1 \le n + 1$, sehingga batasan $1 \le i_{\text{baru}} \le n + 1$ tetap terpenuhi.
   Dengan demikian, pada awal iterasi berikutnya (dengan indeks $i_{\text{baru}}$), invarian $\mathcal{I}$ terbukti **TETAP BENAR**.

3. **Terminasi (*Termination*):**
   Perulangan `while` berhenti saat kondisi $i \le n$ bernilai salah (*false*).
   Karena indeks $i$ bertambah sebesar $1$ pada setiap iterasi, perulangan berhenti tepat ketika:
   
   $$i = n + 1$$
   
   Substitusikan nilai terminasi $i = n + 1$ langsung ke dalam ekspresi invarian gelung $\mathcal{I}$:
   
   $$sum = \sum_{j=1}^{(n+1) - 1} A[j] = \sum_{j=1}^n A[j]$$
   
   Hasil ini membuktikan secara konklusif bahwa ketika algoritme berhenti, variabel `sum` memegang nilai akumulasi dari seluruh elemen array $A[1..n]$. Algoritme terbukti **BENAR**. $\blacksquare$

### Kuis Interaktif Subbab 3: Taksonomi Teknik Pembuktian Kebenaran Algoritme

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-03.html]]

---

## **4. Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari**

Ketika menganalisis algoritme yang kompleks, membuktikan klaim utama secara langsung sering kali sangat rumit dan rentan kesalahan. Matematika menyediakan kerangka kerja berstruktur hierarkis untuk memecah beban pembuktian tersebut:

![[analgor-kriteria-arsitektur-lemma-teorema-bukti-04.png]]
> **Gambar 2.5:** Arsitektur hierarki pembuktian formal (*Lemma, Theorem, and Proof*), menghubungkan klaim pendukung kecil (*Lemmas*) dengan klaim utama (*Theorem*).

### **4.1 Definisi dan Hierarki: Peran Lemma sebagai Penopang Teorema**

- **Lema (*Lemma*):**
  Pernyataan perantara (*supporting result*) yang dibuktikan terlebih dahulu untuk menjadi pijakan dalam membuktikan proposisi yang lebih besar:
  > *"A smaller result that helps us prove something bigger."*
- **Teorema (*Theorem*):**
  Pernyataan utama (*main result*) yang menjadi sasaran akhir klaim ilmiah yang ingin ditunjukkan kebenarannya:
  > *"The main claim we want to establish."*
- **Bukti (*Proof*):**
  Rangkaian penalaran deduktif yang terstruktur ketat (*the reasoning*) yang menunjukkan mengapa suatu lema atau teorema pasti bernilai benar:
  > *"The reasoning that shows why a claim must be true."*

---

### **4.2 Alur Reduksi Klaim Kompleks melalui Dekomposisi Multi-Lemma**

Dalam perancangan algoritme tingkat lanjut (seperti Dijkstra, Kruskal, atau Ford-Fulkerson), pembuktian kebenaran didekomposisi menjadi beberapa lema modular:

```mermaid
flowchart TD
    Algo["<b>Algoritme Kompleks</b>"] --> MainClaim["<b>Klaim Utama (Main Claim)</b><br/>Apa yang ingin kita buktikan?"]
    MainClaim --> Dec{"Dekomposisi Masalah"}
    Dec --> L1["<b>Lema 1</b><br/>Properti Pendukung A"]
    Dec --> L2["<b>Lema 2</b><br/>Properti Pendukung B"]
    L1 --> P1["Bukti Lema 1 &check;"]
    L2 --> P2["Bukti Lema 2 &check;"]
    P1 --> Th["<b>TEOREMA</b><br/>Klaim Utama Algoritme"]
    P2 --> Th
    Th --> PTh["Bukti Teorema menggunakan Lema 1 & Lema 2 &check;"]
    PTh --> Correct["<b>ALGORITME TERBUKTI BENAR & OPTIMAL &check;</b>"]

    style Algo fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#ffffff
    style MainClaim fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style L1 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style L2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style Th fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style Correct fill:#ecfdf5,stroke:#059669,stroke-width:2px
```

Sebagai contoh pada algoritme `Maximum(A, n)`:
- **Kandidat Teorema:** *"Algoritme ini selalu mengembalikan elemen terbesar dalam array $A$."*
- **Lema Pendukung:** *"Setelah memproses $i$ elemen pertama, variabel `max` berisi nilai terbesar di antara $i$ elemen tersebut."*
- **Eksekusi Bukti Teorema:**
  1. Dari lema, kita tahu bahwa setelah $i$ elemen diproses, `max` adalah nilai terbesar dari $i$ elemen tersebut.
  2. Ketika algoritme berhenti, kondisi terminasi menjamin $i = n$, yang berarti seluruh $n$ elemen telah selesai diproses.
  3. Dengan menyubstitusikan $i = n$ ke dalam lema, maka `max` pasti merupakan elemen terbesar dari seluruh elemen dalam array $A$. Teorema terbukti benar!

---

### **4.3 Empat Kategori Fungsional Lemma**

Penting untuk dicatat bahwa lema tidak semata-mata digunakan untuk membuktikan kebenaran (*correctness*). Dalam analisis algoritme modern, lema diklasifikasikan ke dalam empat fungsi strategis:

![[analgor-kriteria-empat-jenis-lemma-06.png]]
> **Gambar 2.6:** Empat varian lema yang sering digunakan dalam literatur sains komputer (*Lemma Does Not Always Mean Correctness*).

1. **Lema Kebenaran (*Correctness Lemma*):**
   Menjamin bahwa setiap solusi yang dihasilkan algoritme memenuhi seluruh konstrain spesifikasi masalah:
   $$\text{"Every solution returned is valid."}$$
2. **Lema Kelengkapan (*Completeness Lemma*):**
   Menjamin bahwa prosedur pemangkasan (*pruning*) tidak membuang kandidat yang berpotensi menjadi solusi valid:
   $$\text{"No valid candidate is incorrectly discarded."}$$
3. **Lema Optimalitas (*Optimality Lemma*):**
   Membuktikan bahwa solusi terpilih memiliki biaya minimum atau nilai utilitas maksimum di antara seluruh solusi yang mungkin:
   $$\text{"The selected solution has minimum cost."}$$
4. **Lema Kompleksitas (*Complexity Lemma*):**
   Membuktikan batas atas kebutuhan waktu atau memori pada suatu tahapan/fase komputasi tertentu:
   $$\text{"A particular step requires } \mathcal{O}(n) \text{ operations."}$$

### Kuis Interaktif Subbab 4: Arsitektur Teoretis Pembuktian: Lemma, Teorema, dan Korolari

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-04.html]]

---

## **5. Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah**

### **5.1 Mengapa Algoritme yang Benar Bisa Tetap Menjadi Algoritme yang Buruk?**

Dua algoritme dapat sama-sama menghasilkan jawaban yang benar, namun jumlah komputasi yang dibutuhkan bisa sangat berbeda:
- **Algoritme A:** Benar ($\checkmark$), membutuhkan sedikit pekerjaan (*little work*).
- **Algoritme B:** Benar ($\checkmark$), membutuhkan pekerjaan raksasa (*enormous work*).

> [!important] Inti Evaluasi Algoritme
> Sebuah algoritme yang benar belum tentu efisien.
> - **Kebenaran (*Correctness*)** memberi tahu kita *apakah algoritme berfungsi*.
> - **Efisiensi (*Efficiency*)** memberi tahu kita *apakah algoritme tetap praktis digunakan saat ukuran masalah membengkak masif*.

---

### **5.2 Kritik Pengukuran Runtime Stopwatch Empiris (Machine Dependency)**

Mengapa kita tidak cukup mengukur efisiensi dengan mencatat waktu eksekusi dalam detik menggunakan stopwatch (*runtime measurement*)?

![[analgor-kriteria-faktor-bias-runtime-empiris-07.png]]
> **Gambar 2.7:** Faktor-faktor luar yang membiaskan pengukuran waktu eksekusi empiris (*From Runtime to Amount of Work*), membuktikan bahwa mengukur detik fisik tidak adil dan tidak bersifat umum.

Pengukuran waktu eksekusi fisik (misalnya Laptop 1 menghasilkan $0{,}8$ detik, Laptop 2 menghasilkan $0{,}3$ detik) memiliki kelemahan fatal karena dipengaruhi oleh banyak faktor eksternal di luar algoritme itu sendiri:
1. **Perangkat Keras (*Hardware*):** Kecepatan clock CPU, arsitektur cache L1/L2/L3, bandwidth memori RAM, dan kecepatan disk.
2. **Bahasa Pemrograman (*Programming Language*):** Bahasa terkompilasi (C/C++, Rust) jauh lebih cepat daripada bahasa terinterpretasi (Python, JavaScript) untuk logika yang identik.
3. **Kompiler & Optimasi (*Compiler Optimization*):** Tingkat optimasi (`-O2`, `-O3`) dapat mengubah alur instruksi mesin secara drastis.
4. **Gaya Implementasi (*Implementation Details*):** Cara programmer menyusun struktur perulangan atau manipulasi pointer.
5. **Beban Sistem (*System Load / OS Scheduling*):** Proses aplikasi latar belakang lain yang sedang berjalan di sistem operasi dapat memperlambat eksekusi.

Oleh karena itu, ilmuwan komputer membutuhkan ukuran yang:
- **Tidak bergantung pada komputer tertentu (*machine-independent*).**
- **Tidak bergantung pada bahasa pemrograman atau kompiler tertentu.**
- **Mencerminkan jumlah pekerjaan inti (*basic operations*) yang dilakukan algoritme.**

---

### **5.3 Abstraksi Ukuran Input ($n$) dan Identifikasi Operasi Dasar (Basic Operations)**

Untuk menganalisis algoritme secara objektif, kita mengonstruksi fungsi matematika:

$$f(n)$$

di mana $f(n)$ merepresentasikan **jumlah pekerjaan (banyaknya operasi dasar)** sebagai fungsi dari **ukuran masukan ($n$)**.

Pipeline penetapan analisis efisiensi:
$$\text{Masalah Komputasi} \xrightarrow{\quad} \text{Tentukan Ukuran Input } n \xrightarrow{\quad} \text{Pilih Operasi Dasar} \xrightarrow{\quad} \text{Hitung Frekuensi Eksekusi} \xrightarrow{\quad} f(n)$$

#### Pemetaan Masalah terhadap Ukuran Masukan dan Operasi Dasar:
1. **Pencarian dalam List/Array (*Search in a list*):**
   - *Ukuran Input ($n$):* Jumlah elemen di dalam list ($n$ elemen).
   - *Operasi Dasar:* Operasi perbandingan (*comparison*) antara nilai target dan elemen list.
2. **Perkalian Dua Matriks (*Matrix Multiplication*):**
   - *Ukuran Input ($n$):* Dimensi matriks (matriks persegi berukuran $n \times n$).
   - *Operasi Dasar:* Operasi perkalian dua bilangan skalar (*multiplication*).
3. **Pengujian Bilangan Prima (*Primality Testing* untuk bilangan bulat $N$):**
   - *Ukuran Input ($n$):* Jumlah digit biner yang merepresentasikan $N$ ($n = \lfloor \log_2 N \rfloor + 1$ bit).
   - *Operasi Dasar:* Operasi pembagian bilangan bulat (*integer division / modulo*).
4. **Algoritme Graf (*Graph Algorithms*, misal BFS, DFS, Dijkstra):**
   - *Ukuran Input ($n$):* Jumlah simpul $|V|$ (*vertices*) dan jumlah sisi $|E|$ (*edges*).
   - *Operasi Dasar:* Mengunjungi simpul (*visiting vertex*) atau memeriksa sisi insiden (*edge relaxation*).

---

### **5.4 Penurunan Model Fungsi Matematis $f(n)$**

Perhatikan kode pencarian nilai maksimum berikut:
```c
int max = input[0];
for (int i = 1; i < n; i++) {
    if (input[i] > max)
        max = input[i];
}
```

Dalam model komputasi formal, setiap baris instruksi didekomposisi ke dalam jenis operasi dasar (penugasan, akses array, perbandingan, increment, aritmetika):

| No. | Operasi Baris Kode | Jenis Operasi Dasar | Biaya per Eksekusi | Frekuensi (Best Case) | Frekuensi (Worst Case) | Total Biaya Instruksi |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| **1** | `max = input[0]` | Assignment ($1$) + Akses Array ($1$) | $2$ | $1$ | $1$ | $2$ |
| **2** | `i = 1` | Assignment ($1$) | $1$ | $1$ | $1$ | $1$ |
| **3** | `i < n` | Perbandingan numerik ($1$) | $1$ | $n$ | $n$ | $n$ |
| **4** | `i++` | Penambahan nilai / Increment ($1$) | $1$ | $n - 1$ | $n - 1$ | $n - 1$ |
| **5** | `if (input[i] > max)` | Akses Array ($1$) + Perbandingan ($1$) | $2$ | $n - 1$ | $n - 1$ | $2(n - 1)$ |
| **6** | `max = input[i]` | Akses Array ($1$) + Assignment ($1$) | $2$ | $0$ | $n - 1$ | $0 \text{ s.d. } 2(n - 1)$ |

*Catatan penting perulangan:*
- Loop dimulai dari $i = 1$ karena elemen pertama `input[0]` sudah diinisialisasi ke `max`.
- Badan loop dijalankan sebanyak $n - 1$ kali (untuk $i = 1, 2, \dots, n-1$).
- Kondisi `i < n` dievaluasi sebanyak $n$ kali (ada 1 kali pemeriksaan terakhir bernilai *false* saat $i = n$).

#### Penurunan Formula Matematis:
Bagian instruksi yang **pasti selalu dieksekusi** (baris 1 s.d. 5):
$$f_{\text{pasti}}(n) = 2 + 1 + n + (n - 1) + 2(n - 1) = 4n$$

Eksekusi baris 6 bergantung sepenuhnya pada susunan data:
- **Kasus Terburuk (*Worst Case*):**
  Terjadi jika data terurut naik ketat (misal: $[1, 2, 3, \dots, n]$). Kondisi `input[i] > max` selalu bernilai *true*, sehingga baris 6 dieksekusi $n-1$ kali:
  
  $$f_{\text{worst}}(n) = 4n + 2(n - 1) = 6n - 2$$
  
- **Kasus Terbaik (*Best Case*):**
  Terjadi jika elemen pertama adalah nilai terbesar (misal data terurut turun: $[n, n-1, \dots, 1]$). Kondisi `input[i] > max` selalu bernilai *false*, sehingga baris 6 tidak pernah dieksekusi ($0$ kali):
  
  $$f_{\text{best}}(n) = 4n + 0 = 4n$$

### Kuis Interaktif Subbab 5: Pengukuran Efisiensi Bebas Mesin: Operasi Dasar & Ukuran Masalah

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-05.html]]

---

## **6. Analisis Kasus Masukan: Best Case, Average Case, dan Worst Case**

### **6.1 Variabilitas Konfigurasi Masukan pada Ukuran Masalah yang Sama**

Untuk ukuran input $n$ yang sama persis, data masukan yang berbeda dapat menuntut jumlah operasi komputasi yang sangat berbeda. Oleh karena itu, kita membagi analisis ke dalam tiga skenario kasus:

![[analgor-kriteria-skenario-best-average-worst-case-08.png]]
> **Gambar 2.8:** Dekonstruksi skenario masukan (*Best, Average, and Worst Case*) pada kasus pencarian sekuensial (*Linear Search*).

1. **Kasus Terbaik (*Best Case*):**
   Konfigurasi masukan berukuran $n$ yang menuntut **jumlah pekerjaan paling sedikit (*least amount of work*)**.
2. **Kasus Rata-rata (*Average Case*):**
   Ekspektasi matematis jumlah pekerjaan yang dihitung atas seluruh kemungkinan masukan di bawah distribusi probabilitas tertentu (*expected amount of work under an assumed input distribution*).
3. **Kasus Terburuk (*Worst Case*):**
   Konfigurasi masukan berukuran $n$ yang menuntut **jumlah pekerjaan paling banyak (*greatest amount of work*)**. Kasus ini memberikan jaminan batas atas performa (*guaranteed upper limit*).

---

### **6.2 Studi Kasus Linear Search (Pencarian Sekuensial)**

Diberikan algoritme Linear Search untuk mencari kunci `key` pada array berukuran $n$:
```pascal
for i = 1 to n do
    if A[i] == key then
        return i
return NOT_FOUND
```

Misalkan ukuran larik $n = 100$:
- **Kasus Terbaik (*Best Case*):**
  Elemen `key` berada tepat pada posisi pertama larik ($A[1]$).
  Algoritme hanya membutuhkan $1$ kali operasi perbandingan:
  
  $$T_{\text{best}}(n) = 1$$
  
- **Kasus Terburuk (*Worst Case*):**
  Elemen `key` berada pada posisi terakhir ($A[n]$) atau tidak ditemukan sama sekali di dalam larik.
  Algoritme harus memindai seluruh $n$ elemen:
  
  $$T_{\text{worst}}(n) = n$$
  
- **Kasus Rata-rata (*Average Case*):**
  Asumsikan `key` pasti ada di dalam larik dan memiliki probabilitas kemunculan yang sama di setiap posisi ($P(i) = 1/n$ untuk setiap indeks $1 \le i \le n$).
  Ekspektasi nilai perbandingan dihitung melalui rata-rata tertimbang:
  
  $$T_{\text{avg}}(n) = \sum_{i=1}^n i \cdot P(A[i] = key) = \sum_{i=1}^n i \cdot \frac{1}{n} = \frac{1}{n} \sum_{i=1}^n i = \frac{1}{n} \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2}$$
  
  Untuk $n = 100$, ekspektasi jumlah perbandingan adalah $\frac{101}{2} = 50{,}5$ perbandingan.

---

### **6.3 Analisis Komparatif Perhitungan $f(n)$ pada Kasus Rata-Rata, Terbaik, dan Terburuk**

Tinjau algoritme `Cari_Nilai_lk_x` untuk menghitung banyaknya elemen yang bernilai $< x$ pada array $A[1..n]$:
```pascal
1  i = 1
2  jml = 0
3  while i <= n do
4      if A[i] < x then
5          jml = jml + 1
6      i = i + 1
7  write(jml)
```

**Penetapan Biaya Operasi Primitif:**
Asumsikan setiap baris instruksi dasar bernilai $1$ satuan biaya:
- Baris 1: $1$
- Baris 2: $1$
- Baris 3: $n + 1$ (dieksekusi $n$ kali benar + $1$ kali salah saat keluar)
- Baris 4: $n$ (dieksekusi setiap iterasi)
- Baris 5: $T$ (dieksekusi sebanyak kondisi $A[i] < x$ bernilai TRUE)
- Baris 6: $n$ (dieksekusi setiap iterasi)
- Baris 7: $1$

Akumulasi fungsi biaya total:
$$f(n) = 1 + 1 + (n + 1) + n + T + n + 1 = 3n + T + 5$$

Evaluasi skenario nilai $T$:
1. **Best Case ($T = 0$):**
   Tidak ada elemen array yang bernilai $< x$ (seluruh $A[i] \ge x$). Baris 5 tidak pernah dieksekusi:
   $$f_{\text{best}}(n) = 3n + 0 + 5 = 3n + 5 \implies \mathcal{O}(n)$$
2. **Worst Case ($T = n$):**
   Semua elemen bernilai $< x$. Baris 5 dieksekusi pada setiap iterasi ($n$ kali):
   $$f_{\text{worst}}(n) = 3n + n + 5 = 4n + 5 \implies \mathcal{O}(n)$$
3. **Average Case ($T = n/2$):**
   Secara rata-rata, setengah dari total elemen bernilai $< x$:
   $$f_{\text{avg}}(n) = 3n + \frac{n}{2} + 5 = 3{,}5n + 5 \implies \mathcal{O}(n)$$

*Kesimpulan Analisis:*
Meskipun konstanta pengali berbeda ($3$, $3{,}5$, dan $4$), pada seluruh kasus masukan laju pertumbuhannya **tetap linier**, yaitu $\mathcal{O}(n)$.

---

### **6.4 Distingsi Kritis: Skenario Input (Cases) vs Batas Asimtotik (Bounds)**

> [!caution] Jebakan Konseptual Fatal Mahasiswa
> Notasi $\mathcal{O}$, $\Omega$, dan $\Theta$ **BUKAN** sinonim dari *worst case*, *best case*, dan *average case*!
> 
> - **Best, Average, dan Worst Case:** Menggambarkan **skenario konfigurasi input** mana yang sedang dianalisis (kondisi data di dunia nyata).
> - **$\mathcal{O}$, $\Omega$, dan $\Theta$:** Merupakan **notasi matematika kurva batas** yang menggambarkan bagaimana kurva pertumbuhan fungsi biaya tersebut tumbuh seiring $n \to \infty$.
> 
> *Fakta Ilmiah:*
> Kita dapat menyatakan batas atas dari kasus terbaik: $T_{\text{best}}(n) = \mathcal{O}(1)$.
> Kita dapat menyatakan batas ketat dari kasus terburuk: $T_{\text{worst}}(n) = \Theta(n)$.
> Kita dapat menyatakan batas bawah dari kasus terburuk: $T_{\text{worst}}(n) = \Omega(n)$.

### Kuis Interaktif Subbab 6: Analisis Kasus Masukan: Best Case, Average Case, dan Worst Case

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-06.html]]

---

## **7. Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik**

### **7.1 Hierarki Pertumbuhan Enam Kelas Fungsi Populer**

Ketika ukuran masalah $n$ bertumbuh menuju tak hingga ($n \to \infty$), perilaku efisiensi algoritme ditentukan sepenuhnya oleh **laju pertumbuhan (*order of growth*)** dari fungsi biayanya.

![[analgor-kriteria-laju-pertumbuhan-enam-fungsi-09.png]]
> **Gambar 2.9:** Kurva dan tabel perbandingan laju pertumbuhan dari enam kelas fungsi populer komputasi saat ukuran masukan $n$ bertambah dari $1$ hingga $1024$.

Tabel nilai pertumbuhan komputasi:

| $n$ | $\log_{10} n$ | $\log_2 n$ | $n$ | $n \log_2 n$ | $n^2$ | $n^3$ | $2^n$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $0$ | $0$ | $1$ | $0$ | $1$ | $1$ | $2$ |
| **2** | $0{,}30$ | $1$ | $2$ | $2$ | $4$ | $8$ | $4$ |
| **4** | $0{,}60$ | $2$ | $4$ | $8$ | $16$ | $64$ | $16$ |
| **8** | $0{,}90$ | $3$ | $8$ | $24$ | $64$ | $512$ | $256$ |
| **16** | $1{,}20$ | $4$ | $16$ | $64$ | $256$ | $4.096$ | $65.536$ |
| **32** | $1{,}51$ | $5$ | $32$ | $160$ | $1.024$ | $32.768$ | $4{,}29 \times 10^9$ |
| **64** | $1{,}81$ | $6$ | $64$ | $384$ | $4.096$ | $262.144$ | $1{,}84 \times 10^{19}$ |
| **128** | $2{,}11$ | $7$ | $128$ | $896$ | $16.384$ | $2.097.152$ | $3{,}40 \times 10^{38}$ |
| **256** | $2{,}41$ | $8$ | $256$ | $2.048$ | $65.536$ | $16.777.216$ | $1{,}16 \times 10^{77}$ |
| **512** | $2{,}71$ | $9$ | $512$ | $4.608$ | $262.144$ | $134.217.728$ | $1{,}34 \times 10^{154}$ |
| **1024** | $3{,}01$ | $10$ | $1.024$ | $10.240$ | $1.048.576$ | $1.073.741.824$ | $1{,}79 \times 10^{308}$ |

$$\text{Urutan Pertumbuhan (Terlambat } \to \text{ Tercepat):} \quad \log n \prec \log_2 n \prec n \prec n \log_2 n \prec n^2 \prec n^3 \prec 2^n$$

---

### **7.2 Analisis Skala Kuantitatif: Pertumbuhan Eksponensial Nilai Komputasi**

Perhatikan kontras luar biasa saat ukuran input bertambah dari $n = 16$ ke $n = 1024$:
- Fungsi logaritmik $\log_2 n$ hanya tumbuh dari $4$ menjadi $10$ ($2{,}5\times$).
- Fungsi linier $n$ tumbuh dari $16$ menjadi $1.024$ ($64\times$).
- Fungsi kuadratik $n^2$ tumbuh dari $256$ menjadi lebih dari $1$ juta ($4.096\times$).
- Fungsi kubik $n^3$ melompat menjadi lebih dari $1$ miliar ($262.144\times$).
- Fungsi eksponensial $2^n$ meledak dari $65.536$ menjadi $1{,}79 \times 10^{308}$, angka fantastis yang jauh melampaui estimasi total atom di seluruh alam semesta teramati ($\approx 10^{80}$ atom)!

---

### **7.3 Urgensi Laju Pertumbuhan: Fenomena Dominasi Linier vs Kuadratik**

Untuk memahami mengapa **laju pertumbuhan (*growth rate*)** jauh lebih krusial dibandingkan konstanta operasi eksak, bandingkan dua fungsi:

$$f(n) = 100n + 100 \quad (\text{linier}) \qquad \text{vs} \qquad g(n) = n^2 + 10 \quad (\text{kuadratik})$$

![[analgor-kriteria-perbandingan-linier-kuadratik-11.png]]
> **Gambar 2.10:** Grafik dan tabel perbandingan $f(n) = 100n + 100$ vs $g(n) = n^2 + 10$, membuktikan bahwa fungsi berorde tinggi selalu menyalip fungsi berorde rendah saat $n$ cukup besar.

Tabel evaluasi nilai:
- Untuk $n = 1$: $f(1) = 200$, sedangkan $g(1) = 11$. Algoritme kuadratik $g(n)$ tampak jauh lebih cepat!
- Untuk $n = 5$: $f(5) = 600$, sedangkan $g(5) = 35$. Algoritme $g(n)$ masih unggul.
- Untuk $n = 10$: $f(10) = 1.100$, sedangkan $g(10) = 110$. Algoritme $g(n)$ $10\times$ lebih cepat.
- Untuk $n = 100$: $f(100) = 10.100$, sedangkan $g(100) = 10.010$. Titik impas (*cross-over point*) terjadi!
- Untuk $n = 1.000$: $f(1.000) = 100.100$, sedangkan $g(1.000) = 1.000.010$. Algoritme linier $f(n)$ kini **$10\times$ lebih cepat** dibandingkan $g(n)$!

> [!important] Teorema Dominasi Asimtotik
> Untuk ukuran masukan yang besar ($n \to \infty$), suku berorde lebih tinggi pada akhirnya selalu mendominasi suku berorde lebih rendah secara mutlak, tidak peduli seberapa besar konstanta pengali awal dari suku berorde rendah tersebut.

---

### **7.4 Metodologi Reduksi: Dari Biaya Eksak Menuju Laju Pertumbuhan**

![[analgor-kriteria-tahapan-analisis-asimtotik-10.png]]
> **Gambar 2.11:** Alur abstraksi analisis asimtotik: Biaya Eksak (*Exact Cost*) $\to$ Suku Dominan (*Dominant Term*) $\to$ Notasi Asimtotik (*Asymptotic Notation*).

Dua aturan penyederhanaan aljabar asimtotik:
1. **Pertahankan suku dengan pertumbuhan tercepat (*Keep the fastest-growing term*):**
   Abaikan seluruh suku berorde lebih rendah (*lower-order terms*).
2. **Abaikan konstanta pengali (*Ignore constant multipliers*):**
   Konstanta mencerminkan efisiensi hardware, bukan karakteristik intrik algoritme.

Contoh reduksi formal:
- $6n + 4 \xrightarrow{\text{suku dominan}} 6n \xrightarrow{\text{abaikan konstanta}} n \implies \mathcal{O}(n) \quad (\text{Linier})$
- $3n^2 + 6n + 12 \xrightarrow{\text{suku dominan}} 3n^2 \xrightarrow{\text{abaikan konstanta}} n^2 \implies \mathcal{O}(n^2) \quad (\text{Kuadratik})$
- $5n^3 + 1999n \xrightarrow{\text{suku dominan}} 5n^3 \xrightarrow{\text{abaikan konstanta}} n^3 \implies \mathcal{O}(n^3) \quad (\text{Kubik})$

### Kuis Interaktif Subbab 7: Laju Pertumbuhan Fungsi & Landasan Analisis Asimtotik

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-07.html]]

---

## **8. Tiga Notasi Asimtotik Utama: Big-O, Big-Omega, dan Big-Theta**

Notasi asimtotik menggambarkan bagaimana kebutuhan sumber daya algoritme tumbuh saat ukuran masalah $n$ menjadi sangat besar menuju tak hingga ($n \to \infty$).

![[analgor-kriteria-tiga-notasi-asimtotik-grafik-12.png]]
> **Gambar 2.12:** Representasi visual geometris dari tiga notasi asimtotik utama: Batas Atas Big-O ($\mathcal{O}$), Batas Bawah Big-Omega ($\Omega$), dan Batas Ketat Big-Theta ($\Theta$).

---

### **8.1 Notasi Big-O ($\mathcal{O}$): Batas Atas Asimtotik (Asymptotic Upper Bound)**

Notasi Big-O digunakan untuk menyatakan batas atas laju pertumbuhan algoritme:
> *"The algorithm grows no faster than this bound."* (*Berapa laju pertumbuhan maksimum algoritme?*)

> [!info] Definisi Matematis Formal Notasi Big-O
> Diberikan fungsi $g(n)$. Notasi $\mathcal{O}(g(n))$ didefinisikan sebagai himpunan fungsi:
> 
> $$\mathcal{O}(g(n)) = \{f(n) \mid \exists c > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le f(n) \le c \cdot g(n), \; \forall n \ge n_0\}$$
> 
> Interpretasi: Untuk seluruh nilai $n$ yang cukup besar ($n \ge n_0$), nilai fungsi $f(n)$ selalu berada di bawah atau sama dengan kurva batas atas $c \cdot g(n)$.

**Contoh Pembuktian:**
Buktikan bahwa $T(n) = 3n + 4 = \mathcal{O}(n)$.
Pilih $c = 4$ dan $n_0 = 4$:
Untuk setiap $n \ge 4$:
$$3n + 4 \le 3n + n = 4n$$
Terbukti bahwa $3n + 4 \le 4n$ untuk $n \ge 4$. Maka $T(n) \in \mathcal{O}(n)$.

---

### **8.2 Notasi Big-Omega ($\Omega$): Batas Bawah Asimtotik (Asymptotic Lower Bound)**

Notasi Big-Omega digunakan untuk menyatakan batas bawah laju pertumbuhan:
> *"The algorithm requires at least this order of growth."* (*Berapa laju pertumbuhan minimum algoritme?*)

> [!info] Definisi Matematis Formal Notasi Big-Omega
> Diberikan fungsi $g(n)$. Notasi $\Omega(g(n))$ didefinisikan sebagai himpunan fungsi:
> 
> $$\Omega(g(n)) = \{f(n) \mid \exists c > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le c \cdot g(n) \le f(n), \; \forall n \ge n_0\}$$
> 
> Interpretasi: Untuk seluruh nilai $n$ yang cukup besar ($n \ge n_0$), nilai fungsi $f(n)$ selalu berada di atas atau sama dengan kurva batas bawah $c \cdot g(n)$.

**Contoh Pembuktian:**
Buktikan bahwa $T(n) = 3n + 4 = \Omega(n)$.
Pilih $c = 3$ dan $n_0 = 1$:
Untuk setiap $n \ge 1$:
$$3n \le 3n + 4$$
Terbukti bahwa $3 \cdot n \le 3n + 4$ untuk $n \ge 1$. Maka $T(n) \in \Omega(n)$.

---

### **8.3 Notasi Big-Theta ($\Theta$): Batas Ketat Asimtotik (Asymptotically Tight Bound)**

Notasi Big-Theta digunakan ketika batas atas dan batas bawah memiliki orde pertumbuhan yang persis sama:
> *"The algorithm grows at this exact order."* (*Berapa orde pertumbuhan asimtotik eksak dari algoritme?*)

> [!info] Definisi Matematis Formal Notasi Big-Theta
> Diberikan fungsi $g(n)$. Notasi $\Theta(g(n))$ didefinisikan sebagai himpunan fungsi:
> 
> $$\Theta(g(n)) = \{f(n) \mid \exists c_1 > 0, c_2 > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n), \; \forall n \ge n_0\}$$
> 
> Interpretasi: Untuk seluruh $n \ge n_0$, fungsi $f(n)$ terkurung (*sandwiched*) secara ketat di antara dua kurva pengali $c_1 \cdot g(n)$ dan $c_2 \cdot g(n)$.

> [!important] Teorema Hubungan Tiga Notasi Asimtotik
> Untuk sembarang dua fungsi $f(n)$ dan $g(n)$:
> 
> $$f(n) = \Theta(g(n)) \iff f(n) = \mathcal{O}(g(n)) \quad \land \quad f(n) = \Omega(g(n))$$

---

### **8.4 Panduan Pengambilan Keputusan Pemilihan Notasi**

![[analgor-kriteria-panduan-pemilihan-notasi-13.png]]
> **Gambar 2.13:** Panduan praktis kapan harus menggunakan notasi Big-O, Big-Omega, dan Big-Theta (*Which Notation Should We Use?*).

- **Gunakan $\mathcal{O}$ ketika:** Kita ingin menjamin batas maksimum komputasi (misalnya garansi bahwa algoritme tidak akan melampaui kompleksitas $\mathcal{O}(n^2)$).
- **Gunakan $\Omega$ ketika:** Kita ingin membuktikan batas bawah kesulitan suatu masalah komputasi (misalnya membuktikan bahwa masalah pengurutan berbasis perbandingan membutuhkan setidaknya $\Omega(n \log n)$ operasi).
- **Gunakan $\Theta$ ketika:** Kita telah mengetahui laju pertumbuhan eksak dari algoritme dan ingin memberikan deskripsi asimtotik yang paling presisi:
  $$T(n) = 3n + 4 \implies T(n) = \Theta(n)$$

### Kuis Interaktif Subbab 8: Tiga Notasi Asimtotik Utama: Big-O, Big-Omega, dan Big-Theta

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-08.html]]

---

## **9. Pembahasan Latihan Soal & Estimasi Skalabilitas Waktu**

### **9.1 Matriks Pemetaan Ukuran Input dan Operasi Dasar Masalah Klasik**

Berdasarkan lembar latihan perkuliahan (Slide 35 & 39), berikut adalah solusi pemetaan ukuran input dan operasi dasar:

| Problem Masalah | Ukuran Input ($n$) | Operasi Dasar (*Basic Operation*) | Justifikasi Pemilihan |
| :--- | :--- | :--- | :--- |
| **Mencari sebuah key di dalam list** | Banyaknya elemen yang disimpan dalam list ($n$) | **Perbandingan (*Comparison*)** | Operasi `A[i] == key` diulang pada setiap iterasi untuk menentukan kecocokan. |
| **Perkalian dua matriks persegi** | Dimensi matriks ($n \times n$) | **Perkalian dua bilangan skalar (*Multiplication*)** | Pada algoritme standar, perkalian baris-kolom mendominasi dengan $n^3$ kali perkalian. |
| **Mengecek keprimaan bilangan bulat $N$** | Jumlah digit biner dari $N$ ($k = \lfloor \log_2 N \rfloor + 1$) | **Pembagian / Modulo (*Division*)** | Menguji keterbagian $N \pmod d == 0$ untuk setiap kandidat pembagi $d$. |
| **Masalah graf umum (BFS / DFS / Shortest Path)** | Jumlah vertex $|V|$ dan edge $|E|$ | **Kunjungan vertex / Pemeriksaan edge** | Frekuensi penelusuran relasi simpul dan relaksasi bobot sisi menentukan kompleksitas total. |

---

### **9.2 Perhitungan Komparatif Algoritme Rata-1 vs Rata-2 dengan Bobot Operasi**

Berdasarkan Slide 36 dan 40, bandingkan dua algoritme penghitungan rata-rata larik:

#### Spesifikasi Bobot Satuan Waktu:
- Operasi Assignment & Boolean: $0{,}5$ satuan waktu
- Operasi Aritmetika (Tambah, Bagi): $1$ satuan waktu
- Operasi Looping (`for-next`, `while`, I/O): $2$ satuan waktu

#### Kode Algoritma Rata-1 (`For-Loop`):
```pascal
Begin
1  Jml = 0
2  For i = 1 to n do
3      Jml = Jml + A[i]
   End-for
4  Rata_1 = Jml / n
End-Alg1
```

#### Kode Algoritma Rata-2 (`While-Loop`):
```pascal
Begin
1  i = 1
2  Jml = 0
3  While i <= n do
4      Jml = Jml + A[i]
5      i = i + 1
   End-while
6  Rata_2 = Jml / n
End-Alg2
```

#### Evaluasi Komparatif Biaya Waktu:
1. **Algoritma Rata-1:**
   - Baris 1: Assignment = $0{,}5$
   - Baris 2: For-loop overhead ($n$ kali) = $2n$
   - Baris 3: Aritmetika ($+$) dan Assignment = $1 + 0{,}5 = 1{,}5$ dieksekusi $n$ kali = $1{,}5n$
   - Baris 4: Pembagian ($/$) dan Assignment = $1 + 0{,}5 = 1{,}5$
   - **Total Biaya $T_1(n)$:**
     $$T_1(n) = 0{,}5 + 2n + 1{,}5n + 1{,}5 = 3{,}5n + 2 \implies \Theta(n)$$
2. **Algoritma Rata-2:**
   - Baris 1 & 2: Dua penugasan awal = $0{,}5 + 0{,}5 = 1$
   - Baris 3: While loop check ($n+1$ kali) = $2(n+1) = 2n + 2$
   - Baris 4: Tambah dan simpan ($n$ kali) = $1{,}5n$
   - Baris 5: Increment indeks ($n$ kali) = $1{,}5n$
   - Baris 6: Pembagian akhir = $1{,}5$
   - **Total Biaya $T_2(n)$:**
     $$T_2(n) = 1 + (2n + 2) + 1{,}5n + 1{,}5n + 1{,}5 = 5n + 4{,}5 \implies \Theta(n)$$

*Kesimpulan:*
Meskipun kedua algoritme memiliki kelas kompleksitas asimtotik yang sama yaitu $\Theta(n)$, Algoritma Rata-1 memiliki konstanta pengali yang lebih ramping ($3{,}5n$ vs $5n$) karena konstruksi `for` mengelola inkrementasi indeks secara terpadu tanpa instruksi assignment terpisah.

---

### **9.3 Analisis Laju Pertumbuhan Waktu: Proyeksi Skalabilitas $n=8 \to n=16$**

Berdasarkan soal Slide 37 dan pembahasan Slide 41:
> *"Jika suatu algoritme membutuhkan waktu $1$ detik untuk menyelesaikan masalah berukuran $n = 8$, berapa estimasi waktu yang dibutuhkan ketika ukuran masalah dilipatgandakan menjadi $n = 16$ untuk berbagai kelas kompleksitas?"*

Formula proyeksi waktu penskalaan:
$$\frac{T(n_2)}{T(n_1)} \approx \frac{g(n_2)}{g(n_1)} \implies T(16) = T(8) \times \frac{g(16)}{g(8)}$$

Dengan $T(8) = 1\text{ detik}$, $n_1 = 8$, dan $n_2 = 16$:

1. **Kompleksitas Konstan $\mathcal{O}(1)$:**
   $$T(16) = 1 \times \frac{1}{1} = 1\text{ detik}$$
2. **Kompleksitas Logaritmik $\mathcal{O}(\log_2 n)$:**
   $$T(16) = 1 \times \frac{\log_2 16}{\log_2 8} = \frac{4}{3} \approx 1{,}33\text{ detik}$$
3. **Kompleksitas Linier $\mathcal{O}(n)$:**
   $$T(16) = 1 \times \frac{16}{8} = 2\text{ detik}$$
4. **Kompleksitas Linearitmik $\mathcal{O}(n \log_2 n)$:**
   $$T(16) = 1 \times \frac{16 \log_2 16}{8 \log_2 8} = \frac{16 \times 4}{8 \times 3} = \frac{64}{24} = \frac{8}{3} \approx 2{,}67\text{ detik}$$
5. **Kompleksitas Kuadratik $\mathcal{O}(n^2)$:**
   $$T(16) = 1 \times \frac{16^2}{8^2} = \left(\frac{16}{8}\right)^2 = 2^2 = 4\text{ detik}$$
6. **Kompleksitas Kubik $\mathcal{O}(n^3)$:**
   $$T(16) = 1 \times \frac{16^3}{8^3} = \left(\frac{16}{8}\right)^3 = 2^3 = 8\text{ detik}$$
7. **Kompleksitas Eksponensial $\mathcal{O}(2^n)$:**
   $$T(16) = 1 \times \frac{2^{16}}{2^8} = 2^{16 - 8} = 2^8 = 256\text{ detik} \quad (\approx 4\text{ menit } 16\text{ detik})$$

```mermaid
xychart-beta
    title "Proyeksi Waktu Eksekusi dari n=8 (1s) ke n=16"
    x-axis ["O(1)", "O(log n)", "O(n)", "O(n log n)", "O(n^2)", "O(n^3)", "O(2^n)"]
    y-axis "Waktu Eksekusi (detik)" 0 --> 260
    bar [1, 1.33, 2, 2.67, 4, 8, 256]
```

> [!important] Refleksi Penskalaan Komputasi
> Ketika ukuran input hanya digandakan $2\times$ (dari $8$ menjadi $16$):
> - Algoritme linier hanya membutuhkan waktu $2\times$ lebih lama ($2$ detik).
> - Algoritme kuadratik membutuhkan waktu $4\times$ lebih lama ($4$ detik).
> - Namun algoritme eksponensial meledak menjadi $256\times$ lebih lama ($256$ detik)!
> Inilah alasan mengapa perancangan algoritme efisien berfokus pada penghindaran kompleksitas eksponensial untuk masalah berskala industri.

---

### Kuis Interaktif Subbab 9: Pembahasan Latihan Soal & Estimasi Skalabilitas Waktu

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 9** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-09.html]]

---

## **10. Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2**

> [!info] 📋 **Konfirmasi Lembar Kerja Mahasiswa**
> Bagian ini menyajikan dekonstruksi analitis, penjabaran langkah demi langkah, serta solusi matematis lengkap untuk seluruh permasalahan pada **Lembar Kerja Responsi (LKP) Pertemuan 2: Laju Pertumbuhan Fungsi dan Kompleksitas Algoritme**, Semester Ganjil 2026/2027. Solusi disusun dengan notasi formal dan disertai relevansi komputasinya terhadap analisis algoritme.

---

### **10.1 Soal 1: Analisis Suku Dominan (Dominant Terms) & Kompleksitas Big-Oh**

> [!question] 📝 **Teks Soal 1**
> Anggap bahwa setiap ekspresi di bawah ini memberikan waktu pemrosesan $T(n)$ yang dihabiskan oleh suatu algoritma untuk menyelesaikan masalah dengan ukuran $n$. Tentukan *dominant terms* dan kompleksitas Big-Oh dari setiap algoritma!

#### **Tabel Solusi Lengkap Soal 1:**

| No | Ekspresi Waktu Pemrosesan $T(n)$ | Suku Dominan (*Dominant Term*) | Kompleksitas Asimtotik $\mathcal{O}(\dots)$ |
| :---: | :--- | :--- | :--- |
| **1** | $5 + 0{,}001n^3 + 0{,}025n$ | $0{,}001n^3$ | $\mathcal{O}(n^3)$ |
| **2** | $500n + 100n^{1{,}5} + 50n \log_{10} n$ | $100n^{1{,}5}$ | $\mathcal{O}(n^{1{,}5})$ atau $\mathcal{O}(n\sqrt{n})$ |
| **3** | $100n + 0{,}01n^2$ | $0{,}01n^2$ | $\mathcal{O}(n^2)$ |
| **4** | $0{,}01n + 100n^2$ | $100n^2$ | $\mathcal{O}(n^2)$ |
| **5** | $2n + n^{0{,}5} + 0{,}5n^{1{,}25}$ | $0{,}5n^{1{,}25}$ | $\mathcal{O}(n^{1{,}25})$ |
| **6** | $100n \log_3 n + n^3 + 100n$ | $n^3$ | $\mathcal{O}(n^3)$ |
| **7** | $0{,}003 \log_4 n + \log_2 \log_2 n$ *(Contoh)* | $0{,}003 \log_4 n$ | $\mathcal{O}(\log n)$ |

#### **Dekonstruksi Analitis dan Pembuktian Matematika Tiap Baris:**

1. **Baris 1: $T(n) = 5 + 0{,}001n^3 + 0{,}025n$**
   - *Analisis Derajat:* Terdapat tiga suku: $n^0$ (konstanta $5$), $n^1$ ($0{,}025n$), dan $n^3$ ($0{,}001n^3$).
   - *Evaluasi Limit:*
     $$\lim_{n \to \infty} \frac{0{,}025n}{0{,}001n^3} = \lim_{n \to \infty} \frac{25}{n^2} = 0, \quad \lim_{n \to \infty} \frac{5}{0{,}001n^3} = 0$$
   - *Kesimpulan:* Meskipun memiliki koefisien kecil ($0{,}001$), suku $n^3$ mengerdilkan suku-suku berderajat lebih rendah saat $n \to \infty$. Suku dominan adalah **$0{,}001n^3$** dengan kelas **$\mathcal{O}(n^3)$**.

2. **Baris 2: $T(n) = 500n + 100n^{1{,}5} + 50n \log_{10} n$**
   - *Analisis Derajat:* $n^{1{,}5} = n \cdot n^{0{,}5} = n\sqrt{n}$. Suku lainnya adalah $500n$ dan $50n\log_{10}n$.
   - *Evaluasi Limit Komparatif:*
     $$\lim_{n \to \infty} \frac{50n\log_{10}n}{100n^{1{,}5}} = \lim_{n \to \infty} \frac{\log_{10}n}{2\sqrt{n}} \overset{\text{L'Hôpital}}{=} \lim_{n \to \infty} \frac{\frac{1}{n\ln 10}}{n^{-0{,}5}} = \lim_{n \to \infty} \frac{1}{\sqrt{n}\ln 10} = 0$$
   - *Kesimpulan:* Pertumbuhan $\sqrt{n}$ secara mutlak mengalahkan pertumbuhan logaritmik $\log_{10}n$. Suku dominan adalah **$100n^{1{,}5}$** dengan kelas **$\mathcal{O}(n^{1{,}5})$** atau $\mathcal{O}(n\sqrt{n})$.

3. **Baris 3: $T(n) = 100n + 0{,}01n^2$**
   - *Analisis Dominansi:* Untuk ukuran kecil ($n < 10.000$), suku linear $100n$ bernilai lebih besar daripada $0{,}01n^2$. Namun analisis asimtotik mengamati perilaku $n \to \infty$.
   - Pada $n = 100.000$: $100n = 10^7$, sedangkan $0{,}01n^2 = 10^8$ ($10\times$ lebih besar).
   - *Kesimpulan:* Suku dominan adalah **$0{,}01n^2$** dengan kelas **$\mathcal{O}(n^2)$**.

4. **Baris 4: $T(n) = 0{,}01n + 100n^2$**
   - Suku kuadratik memiliki koefisien sangat besar ($100$) dan derajat tertinggi ($n^2$). Suku dominan adalah **$100n^2$** dengan kelas **$\mathcal{O}(n^2)$**.

5. **Baris 5: $T(n) = 2n + n^{0{,}5} + 0{,}5n^{1{,}25}$**
   - *Urutan Eksponen:* $n^{0{,}5}$ ($\sqrt{n}$) $<$ $n^1$ ($2n$) $<$ $n^{1{,}25}$ ($0{,}5n^{5/4}$).
   - Karena $1{,}25 > 1 > 0{,}5$, suku dengan pangkat tertinggi adalah **$0{,}5n^{1{,}25}$** dengan kelas **$\mathcal{O}(n^{1{,}25})$**.

6. **Baris 6: $T(n) = 100n \log_3 n + n^3 + 100n$**
   - Suku kubik $n^3$ mendominasi suku linier $100n$ dan suku linearitmik $100n\log_3 n$. Suku dominan adalah **$n^3$** dengan kelas **$\mathcal{O}(n^3)$**.

7. **Baris 7: $T(n) = 0{,}003 \log_4 n + \log_2 \log_2 n$**
   - Suku logaritmik $\log_4 n = \frac{\log_2 n}{2}$ mendominasi suku log-logaritmik $\log_2(\log_2 n)$ karena $\lim_{n \to \infty} \frac{\log\log n}{\log n} = 0$.
   - Suku dominan adalah **$0{,}003 \log_4 n$** dengan kelas **$\mathcal{O}(\log n)$**.

---

### **10.2 Soal 2: Komparasi Efisiensi Paket Perangkat Lunak A vs B**

> [!question] 📝 **Teks Soal 2**
> Salah satu dari dua paket perangkat lunak, A atau B, harus dipilih:
> a. Waktu pemrosesan rata-rata paket A adalah $T_A(n) = 0{,}1 n \log_2 n$ mikrodetik, dan waktu pemrosesan rata-rata paket B adalah $T_B(n) = 5n$ mikrodetik. Algoritme mana yang memiliki kinerja lebih baik untuk memproses basis data yang berisi hingga $10^{12}$ record?
> b. Waktu pemrosesan rata-rata paket A adalah $T_A(n) = 0{,}001n$ milidetik dan waktu pemrosesan rata-rata paket B adalah $T_B(n) = 500\sqrt{n}$ milidetik. Algoritme mana yang memiliki kinerja lebih baik untuk memproses basis data yang berisi hingga $10^9$ record?

#### **Penyelesaian Lengkap Sub-soal 2.a:**

1. **Evaluasi Nilai untuk $n = 10^{12}$ record:**
   - Hitung nilai logaritma basis 2 dari $10^{12}$:
     $$\log_2(10^{12}) = 12 \log_2(10) \approx 12 \times 3{,}32192809 = 39{,}863137$$
   - Waktu eksekusi Paket A:
     $$T_A(10^{12}) = 0{,}1 \times 10^{12} \times 39{,}863137 = 3{,}986314 \times 10^{12} \ \mu\text{s}$$
   - Waktu eksekusi Paket B:
     $$T_B(10^{12}) = 5 \times 10^{12} = 5{,}000000 \times 10^{12} \ \mu\text{s}$$

2. **Konversi ke Satuan Waktu Nyata:**
   $$T_A(10^{12}) \approx 3.986.314 \text{ detik} \approx 46{,}14 \text{ hari}$$
   $$T_B(10^{12}) = 5.000.000 \text{ detik} \approx 57{,}87 \text{ hari}$$
   Selisih penghematan waktu oleh Paket A:
   $$T_B - T_A = 1.013.686 \text{ detik} \approx 11{,}73 \text{ hari!}$$

3. **Analisis Titik Impas (*Crossover Point*):**
   $$T_A(n) = T_B(n) \iff 0{,}1 n \log_2 n = 5n$$
   Bagi kedua ruas dengan $n$ (karena $n > 0$):
   $$0{,}1 \log_2 n = 5 \iff \log_2 n = \frac{5}{0{,}1} = 50$$
   $$n_0 = 2^{50} \approx 1{,}1258999 \times 10^{15} \text{ record}$$

> [!important] 💡 **Kesimpulan 2.a:**
> Untuk seluruh rentang masukan $n < 2^{50}$ (termasuk kapasitas penuh basis data perusahaan hingga $10^{12}$ record), **Paket A memiliki kinerja lebih baik (sekitar 20,3% lebih cepat)** daripada Paket B. Paket B baru akan lebih unggul jika basis data melampaui $1{,}12 \times 10^{15}$ record.

---

#### **Penyelesaian Lengkap Sub-soal 2.b:**

1. **Evaluasi Nilai untuk $n = 10^9$ record:**
   - Hitung nilai akar kuadrat:
     $$\sqrt{10^9} = 10^{4{,}5} = 10.000\sqrt{10} \approx 31.622{,}7766$$
   - Waktu eksekusi Paket A:
     $$T_A(10^9) = 0{,}001 \times 10^9 \text{ ms} = 10^6 \text{ ms} = 1.000 \text{ detik} \approx 16{,}67 \text{ menit}$$
   - Waktu eksekusi Paket B:
     $$T_B(10^9) = 500 \times 31.622{,}7766 \text{ ms} \approx 15.811.388 \text{ ms} \approx 15.811{,}39 \text{ detik} \approx 4{,}39 \text{ jam}$$

2. **Rasio Keunggulan Kinerja:**
   $$\frac{T_B(10^9)}{T_A(10^9)} = \frac{15.811{,}39 \text{ detik}}{1.000 \text{ detik}} \approx 15{,}81 \times$$
   Paket A menyelesaikan pemrosesan dalam waktu kurang dari **17 menit**, sedangkan Paket B membutuhkan waktu hampir **4,5 jam**!

3. **Analisis Titik Impas (*Crossover Point*):**
   $$T_A(n) = T_B(n) \iff 0{,}001 n = 500 \sqrt{n}$$
   Bagi kedua ruas dengan $\sqrt{n}$:
   $$\sqrt{n} = \frac{500}{0{,}001} = 500.000 = 5 \times 10^5$$
   $$n_0 = (5 \times 10^5)^2 = 25 \times 10^{10} = 2{,}5 \times 10^{11} \text{ record}$$

> [!warning] ⚠️ **Refleksi Kritis Asimtotik vs Konstanta:**
> Secara teoretis asimtotik murni, fungsi sub-linier $\mathcal{O}(\sqrt{n})$ bertumbuh lebih lambat daripada fungsi linier $\mathcal{O}(n)$. Namun, karena koefisien pengali Paket B sangat besar ($500$) dan Paket A sangat kecil ($0{,}001$), Paket B baru akan lebih cepat jika data melampaui **250 miliar record** ($2{,}5 \times 10^{11}$). Untuk ukuran operasional hingga $10^9$ record, **Paket A jauh lebih unggul (15,8× lebih cepat)**.

---

### **10.3 Soal 3: Penurunan Fungsi Biaya $F(n)$ & Kompleksitas Perulangan Majemuk**

> [!question] 📝 **Teks Soal 3**
> Tentukan $F(n)$ dan kompleksitas dari potongan kode berikut:
> 
> **(a) Potongan program 1**
> ```c
> for( i = 0; i < n; i++ ){       
>      for( j = 0; j < n; j++ ){      
>           for( k = 0; k < n; k ++ ){     
>                ... // operasi yang jumlahnya konstan 
>           } 
>      } 
> } 
> ```
> 
> **(b) Potongan program 2**
> ```c
> for( i = n; i > 0; i /= 2){       
>      for( j = 1; j < n; j *=2 ){      
>           for( k = 0; k < n; k += 2){     
>                ... // operasi yang jumlahnya konstan 
>           } 
>      } 
> } 
> ```
> 
> **(c) Potongan program 3**
> ```c
> for( bound = 1; bound <= n; bound *= 2){   
>      for( j = 0; j < n; j += 2){     
>            ... // operasi yang jumlahnya konstan 
>      } 
>  
>      for( j = 1; j < n; j *= 2){     
>            ... // operasi yang jumlahnya konstan 
>      } 
> } 
> ```

#### **Penyelesaian Rinci Potongan Program 1:**
- **Analisis Gelung:**
  - Gelung luar ($i$): berjalan $n$ kali ($i = 0, 1, \dots, n-1$).
  - Gelung tengah ($j$): berjalan $n$ kali untuk setiap nilai $i$.
  - Gelung dalam ($k$): berjalan $n$ kali untuk setiap pasangan $(i, j)$.
- **Formulasi Sigma dan Fungsi Biaya $F(n)$:**
  $$F(n) = \sum_{i=0}^{n-1} \sum_{j=0}^{n-1} \sum_{k=0}^{n-1} c = c \sum_{i=0}^{n-1} \sum_{j=0}^{n-1} n = c \sum_{i=0}^{n-1} n^2 = c \cdot n^3$$
- **Kompleksitas Asimtotik:** $\mathbf{\Theta(n^3)}$ atau $\mathbf{\mathcal{O}(n^3)}$ (Kompleksitas Kubik).

---

#### **Penyelesaian Rinci Potongan Program 2:**
- **Analisis Setiap Gelung:**
  1. **Gelung Terluar ($i$):**
     Variabel kontrol $i$ dimulai dari $n$ dan dibagi 2 pada setiap iterasi (`i /= 2`).
     Nilai $i$: $n, \frac{n}{2}, \frac{n}{4}, \dots, 1$. Gelung berhenti saat $i = 0$.
     Banyaknya iterasi: $\lfloor \log_2 n \rfloor + 1 = \Theta(\log n)$.
  2. **Gelung Tengah ($j$):**
     Variabel kontrol $j$ dimulai dari $1$ dan dikali 2 pada setiap iterasi (`j *= 2`).
     Nilai $j$: $1, 2, 4, 8, \dots < n$.
     Banyaknya iterasi: $\lceil \log_2 n \rceil = \Theta(\log n)$.
  3. **Gelung Terdalam ($k$):**
     Variabel kontrol $k$ dimulai dari $0$ hingga $< n$ dengan penambahan konstan $+2$ (`k += 2`).
     Nilai $k$: $0, 2, 4, 6, \dots < n$.
     Banyaknya iterasi: $\lceil \frac{n}{2} \rceil = \Theta(n)$.
- **Fungsi Biaya $F(n)$:**
  Karena ketiga gelung bersifat independen (kondisi gelung dalam tidak dipengaruhi oleh nilai variabel luar):
  $$F(n) = (\log_2 n + 1) \cdot (\log_2 n) \cdot \left(\frac{n}{2}\right) \cdot c = \frac{c}{2} n (\log_2 n)^2 + \frac{c}{2} n \log_2 n$$
- **Suku Dominan:** $\frac{c}{2} n (\log_2 n)^2$.
- **Kompleksitas Asimtotik:** $\mathbf{\Theta(n \log^2 n)}$ atau $\mathbf{\mathcal{O}(n \log^2 n)}$.

---

#### **Penyelesaian Rinci Potongan Program 3:**
- **Analisis Gelung:**
  1. **Gelung Terluar (`bound`):**
     `bound` dimulai dari $1$ dan dikalikan 2 (`bound *= 2`) hingga melampaui $n$.
     Banyaknya iterasi: $\lfloor \log_2 n \rfloor + 1 = \Theta(\log n)$.
  2. **Dua Gelung Sekuensial di Dalam Iterasi `bound`:**
     - *Gelung pertama $j$:* `for(j = 0; j < n; j += 2)` $\implies \lceil \frac{n}{2} \rceil$ kali eksekusi dengan biaya per operasi $c_1$. Total biaya: $\frac{c_1}{2} n$.
     - *Gelung kedua $j$:* `for(j = 1; j < n; j *= 2)` $\implies \lceil \log_2 n \rceil$ kali eksekusi dengan biaya per operasi $c_2$. Total biaya: $c_2 \log_2 n$.
     - Total beban instruksi per satu putaran `bound`:
       $$W_{\text{inner}} = \frac{c_1}{2} n + c_2 \log_2 n$$
  3. **Fungsi Biaya Total $F(n)$:**
     $$F(n) = (\log_2 n + 1) \left( \frac{c_1}{2} n + c_2 \log_2 n \right) = \frac{c_1}{2} n \log_2 n + c_2 (\log_2 n)^2 + \frac{c_1}{2} n + c_2 \log_2 n$$
  4. **Identifikasi Suku Dominan:**
     Pada limit $n \to \infty$, suku $\frac{c_1}{2} n \log_2 n$ mendominasi suku kuadratik-logaritmik $(\log_2 n)^2$ dan suku linier/logaritmik lainnya.
- **Kompleksitas Asimtotik:** $\mathbf{\Theta(n \log n)}$ atau $\mathbf{\mathcal{O}(n \log n)}$ (Linearitmik).

---

### **10.4 Soal 4: Perhitungan $F(n)$ Algoritme Rata-1 vs Rata-2 & Analisis Percabangan Kondisional**

> [!question] 📝 **Teks Soal 4**
> Pelajari bagaimana cara menghitung $F(n)$ berikut ini, lalu hitunglah $F(n)$ dari masing-masing potongan kode berikut ini. Manakah algoritme yang lebih baik? Algoritme rata-1 atau rata-2?
> *(Hint: kali = diisi dengan berapa kali instruksi dijalankan, waktu = diisi dengan berapa satuan waktu yang dibutuhkan)*
> - (a) Perbandingan pertama (menggunakan pembobotan kelas instruksi)
> - (b) Perbandingan kedua (menggunakan model pukul rata 1 instruksi = 1 satuan waktu)

#### **1. Perbandingan Pertama: Model Asumsi Waktu Eksekusi Spesifik (Halaman 4 LKP)**

Spesifikasi Bobot Instruksi:
- Instruksi matematis / aritmetika: $1$ satuan waktu
- Instruksi logika, assign (penugasan): $0{,}5$ satuan waktu
- Instruksi I/O dan looping for-next / increment otomatis: $2$ satuan waktu

##### **Tabel Pengisian Algoritme Rata-1 (`For-Loop`):**
```pascal
Algoritma Rata-1 : real
Begin
  1  Jml <= 0
  2  For i <= 1 to n
  3    Do  jml <= jml + A[i]
     End-for
  4  Rata_1 <= jml/n
End-Alg1
```

| Baris | Instruksi | Kali (*Freq*) | Waktu (*Cost*) | Hasil Biaya (*Freq $\times$ Cost*) |
| :---: | :--- | :---: | :---: | :---: |
| 1 | `Jml <= 0` | $1$ | $0{,}5$ (assign) | $0{,}5$ |
| 2 | `For i <= 1 to n` | $n$ | $2$ (looping for-next) | $2n$ |
| 3 | `Do jml <= jml + A[i]` | $n$ | $1{,}5$ ($1$ tambah + $0{,}5$ assign) | $1{,}5n$ |
| 4 | `Rata_1 <= jml/n` | $1$ | $1{,}5$ ($1$ bagi + $0{,}5$ assign) | $1{,}5$ |
| **Total** | **$F_1(n)$** | | | **$3{,}5n + 2$** |

---

##### **Tabel Pengisian Algoritme Rata-2 (`While-Loop`):**
```pascal
Algoritma Rata-2 : real
Begin
  1  i <= 1
  2  Jml <= 0
  3  While i <= n
  4    Do  jml <= jml + A[i]
  5        i <= i + 1
     End-while
  6  Rata_2 <= jml/n
End-Alg2
```

| Baris | Instruksi | Kali (*Freq*) | Waktu (*Cost*) | Hasil Biaya (*Freq $\times$ Cost*) |
| :---: | :--- | :---: | :---: | :---: |
| 1 | `i <= 1` | $1$ | $0{,}5$ (assign) | $0{,}5$ |
| 2 | `Jml <= 0` | $1$ | $0{,}5$ (assign) | $0{,}5$ |
| 3 | `While i <= n` | $n + 1$ | $0{,}5$ (logika boolean) | $0{,}5(n+1) = 0{,}5n + 0{,}5$ |
| 4 | `Do jml <= jml + A[i]` | $n$ | $1{,}5$ ($1$ tambah + $0{,}5$ assign) | $1{,}5n$ |
| 5 | `i <= i + 1` | $n$ | $1{,}5$ ($1$ tambah + $0{,}5$ assign) | $1{,}5n$ |
| 6 | `Rata_2 <= jml/n` | $1$ | $1{,}5$ ($1$ bagi + $0{,}5$ assign) | $1{,}5$ |
| **Total** | **$F_2(n)$** | | | **$3{,}5n + 3$** |

*(Catatan: Jika pemeriksaan kondisi While dikategorikan sebagai operasi looping berbobot 2 satuan waktu, total $F_2(n) = 5n + 4{,}5$. Pada kedua metode kategorisasi bobot, $F_1(n)$ selalu lebih kecil).*

##### **Komparasi Hasil:**
$$F_1(n) = 3{,}5n + 2 < F_2(n) = 3{,}5n + 3 \quad (\forall n \ge 1)$$
**Algoritme Rata-1 lebih baik daripada Rata-2!**

---

#### **2. Perbandingan Kedua: Model Pukul Rata (1 Instruksi = 1 Satuan Waktu)**

Mengacu pada model tabel Halaman 3 LKP 2:
- **Algoritme Rata-1:**
  - Baris 1 (`Jml <= 0`): $1 \times 1 = 1$
  - Baris 2 (`For i <= 1 to n`): $n \times 1 = n$
  - Baris 3 (`jml <= jml + A[i]`): $n \times 1 = n$
  - Baris 4 (`Rata_1 <= jml/n`): $1 \times 1 = 1$
  - **Fungsi Biaya Total:** $f_1(n) = 2 + 2n$
- **Algoritme Rata-2:**
  - Baris 1 (`i <= 1`): $1 \times 1 = 1$
  - Baris 2 (`Jml <= 0`): $1 \times 1 = 1$
  - Baris 3 (`While i <= n`): $(n + 1) \times 1 = n + 1$
  - Baris 4 (`jml <= jml + A[i]`): $n \times 1 = n$
  - Baris 5 (`i <= i + 1`): $n \times 1 = n$
  - Baris 6 (`Rata_2 <= jml/n`): $1 \times 1 = 1$
  - **Fungsi Biaya Total:** $f_2(n) = 4 + 3n$

##### **Simulasi Numerik untuk $n = 4$:**
- $f_1(4) = 2 + 2(4) = 10 \text{ satuan waktu}$
- $f_2(4) = 4 + 3(4) = 16 \text{ satuan waktu}$

##### **Kesimpulan Evaluasi Model Pukul Rata:**
Karena gradien kemiringan Rata-1 ($2$) lebih landai daripada Rata-2 ($3$), **Algoritme Rata-1 secara signifikan lebih hemat eksekusi instruksi primitif**.

---

#### **3. Analisis Keadaan Masukan (*Input State Analysis*) pada Algoritme Cari Nilai $< x$**

Berdasarkan suplemen analitis pada Halaman 3 LKP 2:
```pascal
Algoritma Cari Nilai_lk_x
Begin
  1  i <= 1
  2  Jml <= 0
  3  While i <= n Do
  4      IF A[i] < x Then
  5          jml <= jml + 1
         End-if
  6      i <= i + 1
     End-while
  7  Write (jml)
End-Alg2
```

1. **Kasus Terbaik (*Best Case*):**
   - Terjadi jika **tidak ada satu pun elemen array yang bernilai $< x$**.
   - Kondisi IF selalu *FALSE*, sehingga instruksi baris 5 tidak pernah dikerjakan ($0\%$).
   - Fungsi Biaya:
     $$f_{\text{best}}(n) = \frac{1}{2} + \frac{1}{2} + \left(\frac{1}{2}n + \frac{1}{2}\right) + \frac{1}{2}n + 0 + 1\frac{1}{2}n + 2 = 2\frac{1}{2}n + 3\frac{1}{2}$$
2. **Kasus Rata-rata (*Average Case*):**
   - Kondisi IF diasumsikan memiliki peluang $50\%$ benar dan $50\%$ salah.
   - Instruksi baris 5 dieksekusi sebanyak $50\% \times n = \frac{1}{2}n$ kali dengan bobot $1{,}5$ ($1$ tambah + $0{,}5$ assign), memberikan kontribusi $\frac{3}{4}n$.
   - Fungsi Biaya:
     $$f_{\text{avg}}(n) = 3\frac{1}{4}n + 3\frac{1}{2}$$
3. **Kasus Terburuk (*Worst Case*):**
   - Terjadi jika **seluruh elemen array bernilai $< x$**.
   - Kondisi IF selalu *TRUE*, sehingga instruksi baris 5 dijalankan $100\%$ ($n$ kali penuh), memberikan kontribusi $1{,}5n$.
   - Fungsi Biaya:
     $$f_{\text{worst}}(n) = 4n + 3\frac{1}{2}$$

---

---

### Kuis Interaktif Subbab 10: Pembahasan Lengkap Lembar Kerja Responsi (LKP) Pertemuan 2

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 10** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p02-quiz-subbab-10.html]]

---

## **11. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul Pertemuan 2 ini menetapkan metodologi evaluasi performa algoritme secara objektif, menjembatani prinsip kebenaran formal (*correctness*) dengan efisiensi komputasi (*efficiency*). Ruang lingkup bahasan mencakup penetapan lima dimensi mutu algoritme, justifikasi klaim ilmiah melalui penalaran deduktif formal (penalaran langsung, induksi matematika, dan invarian gelung), dekonstruksi hierarki lema dan teorema, kritik terhadap bias pengukuran stopwatch empiris, penentuan fungsi biaya operasi dasar $f(n)$, pemetaan skenario masukan (*Best, Average, Worst Case*), hingga formalisasi matematis tiga notasi asimtotik ($\mathcal{O}, \Omega, \Theta$) dalam memprediksi skalabilitas sistem komputasi modern.

### **Ringkasan per Subbab**

#### Subbab 2.1: Kriteria Kebaikan Algoritme dan Spesifikasi Masalah
Subbab ini mendekonstruksi kualitas algoritme ke dalam lima pilar: *Correctness*, *Time Efficiency*, *Space Efficiency*, *Simplicity*, dan *Optimality*. Kebenaran algoritme dirumuskan secara formal sebagai jaminan bahwa untuk setiap masukan valid, algoritme selalu berhenti (*terminates*) dan menghasilkan luaran yang memenuhi spesifikasi masalah. Ditegaskan bahwa usulan algoritme dalam literatur ilmiah selalu membawa serangkaian klaim yang menuntut pembuktian formal.

#### Subbab 2.2: Metodologi Justifikasi Klaim Ilmiah
Subbab ini membandingkan pendekatan bukti empiris (*testing, experiments, benchmarking*) dengan penalaran matematis deduktif (*proof*). Eksperimen empiris hanya menginformasikan apa yang terjadi pada sampel data uji yang terbatas (*"what happened on tested cases"*), sedangkan pembuktian matematis menjamin keabsahan universal algoritme pada seluruh ruang masukan yang memenuhi asumsi (*"what must hold under stated assumptions"*).

#### Subbab 2.3: Tiga Teknik Pembuktian Kebenaran Algoritme
Subbab ini membedah tiga instrumen pembuktian: penalaran langsung (*direct reasoning*) untuk kode sekuensial, induksi matematika (*mathematical induction*) untuk algoritme dengan ukuran $n$ atau rekursif, serta invarian gelung (*loop invariant*) untuk algoritme iteratif. Metode invarian gelung diuraikan ke dalam tiga tahap ketat—Inisialisasi (*Base Case*), Pemeliharaan (*Inductive Step*), dan Terminasi—yang diilustrasikan melalui pembuktian formal algoritme pencarian nilai maksimum, faktorial, dan akumulasi penjumlahan larik.

#### Subbab 2.4: Arsitektur Lema, Teorema, dan Pembuktian
Subbab ini menyajikan struktur hierarkis pembuktian algoritme kompleks di mana lema (*supporting result*) berfungsi sebagai batu loncatan untuk menegakkan teorema (*main result*). Dipaparkan pula bahwa lema tidak hanya digunakan untuk klaim kebenaran (*correctness*), melainkan mencakup lema kelengkapan (*completeness*), optimalitas (*optimality*), dan kompleksitas (*complexity*).

#### Subbab 2.5: Pengukuran Efisiensi Bebas Mesin dan Model Biaya $f(n)$
Subbab ini mengkritisi pengukuran runtime berbasis detik jam fisik yang bias terhadap hardware, OS, bahasa, dan beban sistem. Efisiensi diukur secara bebas mesin melalui fungsi $f(n)$ yang menghitung frekuensi eksekusi operasi dasar (*basic operations*) terhadap ukuran masukan ($n$). Ditunjukkan teknik penurunan matematis fungsi biaya operasi baris demi baris pada algoritme pencarian nilai maksimum.

#### Subbab 2.6: Skenario Masukan: Kasus Terbaik, Rata-rata, dan Terburuk
Subbab ini membedah bagaimana variasi konfigurasi data masukan pada ukuran $n$ yang sama menghasilkan beban kerja berbeda. Melalui studi kasus Linear Search dan pencarian nilai di bawah ambang $x$, diturunkan formula biaya matematis untuk Kasus Terbaik ($T_{\text{best}}$), Kasus Rata-rata ($T_{\text{avg}}$), dan Kasus Terburuk ($T_{\text{worst}}$), serta ditegaskan distingsi tegas bahwa skenario kasus masukan bukanlah sinonim dari batas asimtotik.

#### Subbab 2.7: Laju Pertumbuhan Fungsi dan Fondasi Asimtotik
Subbab ini menganalisis hierarki pertumbuhan enam fungsi populer ($\log n \prec n \prec n\log n \prec n^2 \prec n^3 \prec 2^n$) dan membuktikan fenomena dominasi asimtotik, di mana suku berorde lebih tinggi selalu menyalip suku berorde rendah saat $n \to \infty$. Dirumuskan metodologi reduksi aljabar yang menyaring biaya eksak menjadi suku dominan tanpa konstanta pengali.

#### Subbab 2.8: Tiga Notasi Asimtotik Utama ($\mathcal{O}, \Omega, \Theta$)
Subbab ini memformulasikan definisi himpunan matematis formal untuk batas atas Big-O ($\mathcal{O}$), batas bawah Big-Omega ($\Omega$), dan batas ketat Big-Theta ($\Theta$). Disajikan panduan praktis pemilihan notasi dan teorema bahwa suatu fungsi berorde $\Theta(g(n))$ jika dan hanya jika fungsi tersebut memenuhi batas $\mathcal{O}(g(n))$ sekaligus $\Omega(g(n))$.

#### Subbab 2.9: Aplikasi Praktis Latihan dan Estimasi Skalabilitas
Subbab penutup ini menyajikan penyelesaian latihan pemetaan operasi dasar pada masalah pencarian, perkalian matriks, uji bilangan prima, dan graf; analisis komparatif biaya pembobotan waktu antara algoritme `For-loop` dan `While-loop`; serta kalkulasi proyeksi waktu eksekusi saat ukuran masalah digandakan dari $n = 8$ menjadi $n = 16$.

---

### **Poin Kunci**

> [!important] 8 Hal Pokok yang Wajib Dikuasai
> 1. **Kebenaran sebagai Prasyarat Mutlak:** Algoritme benar jika untuk setiap masukan valid, algoritme berhenti dan menghasilkan luaran sesuai spesifikasi masalah:
>    $$\forall x \in \mathcal{D}_{\text{valid}}, \quad \text{Terminates}(\mathcal{A}, x) \land \text{Satisfies}(\mathcal{A}(x), \text{Spec}(x))$$
> 2. **Superioritas Pembuktian Deduktif:** Pengujian empiris hanya menunjukkan apa yang terjadi pada kasus uji terpilih (*"what happened"*), sedangkan bukti deduktif menjamin kepastian mutlak pada seluruh domain (*"what must hold"*).
> 3. **Triad Invarian Gelung (*Loop Invariant*):** Pembuktian algoritme iteratif wajib memenuhi tiga tahapan: Inisialisasi (*Base Case*), Pemeliharaan (*Inductive Step*), dan Terminasi (*Goal State*).
> 4. **Abstraksi Bebas Mesin:** Efisiensi diukur dari jumlah eksekusi operasi dasar $f(n)$ sebagai fungsi dari ukuran masalah $n$, independen dari spesifikasi hardware dan bahasa pemrograman.
> 5. **Pemisahan Konseptual Kasus vs Batas:** *Best/Average/Worst Case* mendefinisikan skenario konfigurasi data masukan; sedangkan $\mathcal{O}/\Omega/\Theta$ mendefinisikan kurva batas pertumbuhan matematika.
> 6. **Batas Asimtotik Big-O ($\mathcal{O}$):** Menyatakan batas atas laju pertumbuhan maksimum:
>    $$f(n) \le c \cdot g(n) \quad \text{untuk seluruh } n \ge n_0$$
> 7. **Batas Asimtotik Big-Theta ($\Theta$):** Menyatakan batas laju pertumbuhan ketat dan eksak:
>    $$c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n) \quad \text{untuk seluruh } n \ge n_0$$
> 8. **Ledakan Skalabilitas Eksponensial:** Penggandaan ukuran masalah ($2\times$) pada algoritme linier hanya menaikkan waktu $2\times$, namun pada algoritme eksponensial $\mathcal{O}(2^n)$ menaikkan waktu eksekusi sebesar $2^n$ kali lipat secara katastropik.

---

### **Tabel Perbandingan Komprehensif**

#### 1. Perbandingan Tiga Teknik Pembuktian Kebenaran Algoritme
| Dimensi Evaluasi | Penalaran Langsung (*Direct Reasoning*) | Induksi Matematika (*Mathematical Induction*) | Invarian Gelung (*Loop Invariant*) |
| :--- | :--- | :--- | :--- |
| **Prinsip Utama** | Menelusuri semantik kode instruksi demi instruksi secara linier. | Membuktikan basis $P(n_0)$ lalu membuktikan implikasi $P(k) \implies P(k+1)$. | Menemukan properti predikat $\mathcal{I}$ yang benar sebelum, selama, dan setelah perulangan. |
| **Struktur Algoritme Sasaran** | Kode sekuensial atau percabangan sederhana tanpa loop kompleks. | Algoritme rekursif (*Divide and Conquer*) atau masalah terparameterisasi $n$. | Algoritme iteratif berbasis perulangan (`for`, `while`, `repeat-until`). |
| **Kelebihan** | Sederhana, intuitif, tidak membutuhkan formulasi predikat formal yang rumit. | Sangat kokoh untuk menangani struktur rekursif berulang hingga tak hingga. | Menjembatani kode imperatif dengan induksi matematika secara presisi pada setiap iterasi. |
| **Kelemahan** | Tidak mampu menangani perulangan yang jumlah iterasinya dinamis/besar. | Sulit diterapkan secara langsung pada perulangan yang memanipulasi banyak variabel mutabel. | Menemukan formula invarian yang tepat (*loop invariant discovery*) sering kali sangat menantang. |
| **Contoh Penggunaan Khas** | Algoritme `Find-Maximum`, pertukaran variabel `Swap`. | Pembuktian fungsi faktorial, Menara Hanoi, Merge Sort. | Linear Search, Binary Search, Insertion Sort, Akumulasi Penjumlahan. |

#### 2. Perbandingan Tiga Notasi Asimtotik Utama
| Parameter Evaluasi | Notasi Big-O ($\mathcal{O}$) | Notasi Big-Omega ($\Omega$) | Notasi Big-Theta ($\Theta$) |
| :--- | :--- | :--- | :--- |
| **Makna Geometris** | Batas Atas Asimtotik (*Asymptotic Upper Bound*) | Batas Bawah Asimtotik (*Asymptotic Lower Bound*) | Batas Ketat Asimtotik (*Asymptotically Tight Bound*) |
| **Pertanyaan Intuitif** | *"Seberapa cepat fungsi dapat tumbuh paling banyak?"* | *"Seberapa lambat fungsi dapat tumbuh paling sedikit?"* | *"Berapa orde pertumbuhan asimtotik eksaknya?"* |
| **Kondisi Matematis** | $f(n) \le c \cdot g(n)$ untuk $n \ge n_0$ | $f(n) \ge c \cdot g(n)$ untuk $n \ge n_0$ | $c_1 g(n) \le f(n) \le c_2 g(n)$ untuk $n \ge n_0$ |
| **Aplikasi dalam Analisis** | Garansi performa terburuk; algoritme tidak akan lebih lambat dari batas ini. | Batas teoretis kesulitan masalah; tidak ada algoritme yang bisa lebih cepat. | Karakterisasi laju pertumbuhan algoritme secara komprehensif dan presisi. |
| **Analog Relasional** | Mirip dengan relasi pertidaksamaan $\le$ | Mirip dengan relasi pertidaksamaan $\ge$ | Mirip dengan relasi kesetaraan orde $\approx$ atau $=$ |

---

### **Kesimpulan Bab**
Setelah menguasai materi Pertemuan 2, pembaca harus memahami bahwa kriteria kebaikan algoritme merupakan integrasi harmonis antara kebenaran logis dan efisiensi sumber daya bebas mesin. Mahasiswa harus mampu membuktikan kebenaran algoritme iteratif secara formal menggunakan tiga tahapan invarian gelung (*Initialization, Maintenance, Termination*), mengidentifikasi operasi dasar untuk menurunkan fungsi biaya $f(n)$ pada berbagai skenario masukan, serta mengekspresikan kelas kompleksitas algoritme secara presisi menggunakan notasi asimtotik Big-O, Big-Omega, dan Big-Theta demi merancang perangkat lunak yang tangguh dan berskala besar.

---

## **12. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep hierarkis berikut merangkum seluruh sintesis arsitektural dan landasan matematika dari **Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik**, memetakan relasi antara kriteria mutu algoritme, justifikasi deduktif lema-teorema, teknik pembuktian invarian gelung, evaluasi kasus input, hingga klasifikasi notasi asimtotik:

```mermaid
flowchart TD
    Root["<b>Kuliah 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik</b>"]

    %% Branch 1: Kriteria Mutu & Spesifikasi Masalah
    Root --> B1["<b>1. Kriteria Mutu & Spesifikasi Masalah</b>"]
    B1 --> B1_1["<b>Lima Dimensi Kebaikan Algoritme</b><br/>- Correctness: Menghasilkan jawaban benar<br/>- Efficiency Time: Penggunaan waktu pemrosesan<br/>- Efficiency Space: Penggunaan memori RAM<br/>- Simplicity: Kemudahan pemahaman kode<br/>- Optimality: Solusi terbaik kondisi batas"]
    B1 --> B1_2["<b>Formulasi Formal Kebenaran</b><br/>Input Valid &rarr; Algoritme &rarr; Output Sesuai Spesifikasi<br/>Syarat: Selalu terminasi & memenuhi postkondisi"]
    B1 --> B1_3["<b>Spektrum Klaim Ilmiah Algoritme</b><br/>Klaim paper: Correctness, Termination, Completeness,<br/>Optimality, & Efficiency menuntut justifikasi rigor"]

    %% Branch 2: Metodologi Justifikasi Klaim
    Root --> B2["<b>2. Metodologi Justifikasi Klaim</b>"]
    B2 --> B2_1["<b>Bukti Empiris (Empirical Evidence)</b><br/>- Testing, Experiments, & Benchmarking<br/>- Menunjukkan apa yang terjadi pada sampel uji<br/>- Keterbatasan: Tidak menjamin ketiadaan bug"]
    B2 --> B2_2["<b>Penalaran Matematis (Mathematical Proof)</b><br/>- Logika deduktif & prinsip matematika formal<br/>- Menetapkan apa yang pasti benar di bawah asumsi<br/>- Kepastian universal pada seluruh domain input"]

    %% Branch 3: Taksonomi Teknik Pembuktian
    Root --> B3["<b>3. Teknik Pembuktian Kebenaran</b>"]
    B3 --> B3_1["<b>Penalaran Langsung (Direct Proof)</b><br/>Menelusuri semantik kode sekuensial langkah demi langkah<br/>Contoh: Algoritme Maximum subarray A[1..i]"]
    B3 --> B3_2["<b>Induksi Matematika (Induction)</b><br/>- Basis Induksi: P(1) benar pada kasus dasar<br/>- Hipotesis Induksi: Asumsikan P(k) benar<br/>- Langkah Induksi: Buktikan P(k+1) benar (e.g. n!)"]
    B3 --> B3_3["<b>Invarian Gelung (Loop Invariant)</b><br/>1. Inisialisasi: Benar sebelum loop dimulai<br/>2. Pemeliharaan: Tetap benar setelah tiap iterasi<br/>3. Terminasi: Menghasilkan kesimpulan output benar"]

    %% Branch 4: Arsitektur Lemma, Teorema, & Bukti
    Root --> B4["<b>4. Arsitektur Lemma, Teorema, & Bukti</b>"]
    B4 --> B4_1["<b>Hierarki Pembuktian Ilmiah</b><br/>- Lemma: Pernyataan antara pendukung (supporting result)<br/>- Theorem: Pernyataan klaim utama (main result)<br/>- Proof: Penalaran deduktif logis yang mengikat keduanya"]
    B4 --> B4_2["<b>Dekomposisi Multi-Lemma</b><br/>Klaim kompleks dipecah menjadi lema-lema modular terpisah"]
    B4 --> B4_3["<b>Empat Ragam Fungsional Lemma</b><br/>1. Correctness Lemma &nbsp; 2. Completeness Lemma<br/>3. Optimality Lemma &nbsp; 4. Complexity Lemma"]

    %% Branch 5: Pengukuran Efisiensi Bebas Mesin
    Root --> B5["<b>5. Pengukuran Efisiensi Bebas Mesin</b>"]
    B5 --> B5_1["<b>Kritik Stopwatch Empiris</b><br/>Waktu detik dipengaruhi hardware, OS, bahasa, & compiler<br/>Dibutuhkan metrik objektif bebas mesin (machine-independent)"]
    B5 --> B5_2["<b>Ukuran Input (n) & Operasi Dasar</b><br/>- List: Jumlah elemen n vs Perbandingan<br/>- Matriks: Dimensi n vs Perkalian skalar<br/>- Integer N: Jumlah bit log2 N vs Pembagian<br/>- Graf: Simpul |V| & Sisi |E| vs Penelusuran edge"]
    B5 --> B5_3["<b>Model Fungsi Biaya f(n)</b><br/>Menghitung frekuensi eksekusi instruksi dasar:<br/>f_worst(n) = 6n - 2 &nbsp; | &nbsp; f_best(n) = 4n"]

    %% Branch 6: Skenario Kasus Masukan
    Root --> B6["<b>6. Skenario Kasus Masukan</b>"]
    B6 --> B6_1["<b>Best, Average, & Worst Case</b><br/>- Best Case: Pekerjaan paling sedikit (T_best = 1)<br/>- Average Case: Ekspektasi probabilitas (T_avg = (n+1)/2)<br/>- Worst Case: Pekerjaan paling banyak (T_worst = n)"]
    B6 --> B6_2["<b>Studi Kasus Linear Search & Nilai < x</b><br/>Akumulasi biaya: f(n) = 3n + T + 5<br/>Best: 3n + 5 | Average: 3.5n + 5 | Worst: 4n + 5 &rarr; O(n)"]
    B6 --> B6_3["<b>Pemisahan Skenario vs Batas</b><br/>Best/Avg/Worst menggambarkan kondisi data masukan,<br/>bukan sinonim dari notasi asimtotik O, Omega, Theta"]

    %% Branch 7: Laju Pertumbuhan & Teorema Dominasi
    Root --> B7["<b>7. Laju Pertumbuhan & Analisis Asimtotik</b>"]
    B7 --> B7_1["<b>Hierarki Enam Fungsi Populer</b><br/>log n < log2 n < n < n log2 n < n^2 < n^3 < 2^n<br/>Laju eksponensial meledak katastropik saat n besar"]
    B7 --> B7_2["<b>Fenomena Dominasi Orde</b><br/>100n + 100 vs n^2 + 10: Kuadratik menyalip linier saat n &ge; 100<br/>Laju pertumbuhan menentukan efisiensi saat n &rarr; &infin;"]
    B7 --> B7_3["<b>Aturan Reduksi Aljabar</b><br/>Pertahankan suku dominan tercepat & abaikan konstanta pengali:<br/>3n^2 + 6n + 12 &rarr; 3n^2 &rarr; n^2"]

    %% Branch 8: Tiga Notasi Asimtotik Utama
    Root --> B8["<b>8. Tiga Notasi Asimtotik Utama</b>"]
    B8 --> B8_1["<b>Notasi Big-O (Batas Atas)</b><br/>f(n) &le; c &times; g(n) untuk n &ge; n_0<br/>Menjamin algoritme tumbuh tidak lebih cepat dari batas ini"]
    B8 --> B8_2["<b>Notasi Big-Omega (Batas Bawah)</b><br/>f(n) &ge; c &times; g(n) untuk n &ge; n_0<br/>Menjamin algoritme membutuhkan setidaknya order ini"]
    B8 --> B8_3["<b>Notasi Big-Theta (Batas Ketat)</b><br/>c1 &times; g(n) &le; f(n) &le; c2 &times; g(n) untuk n &ge; n_0<br/>Teorema: f(n) = &Theta;(g(n)) &hArr; f(n) = O(g(n)) &and; f(n) = &Omega;(g(n))"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
    style B6 fill:#f0fdfa,stroke:#0891b2,stroke-width:2px
    style B7 fill:#eef2ff,stroke:#4f46e5,stroke-width:2px
    style B8 fill:#fff7ed,stroke:#ea580c,stroke-width:2px
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari cabang **Kriteria Mutu & Spesifikasi Masalah** dan **Metodologi Justifikasi Klaim** untuk memahami distingsi antara pembuktian empiris dan penjaminan matematis deduktif. Lanjutkan ke cabang **Teknik Pembuktian Kebenaran** guna menguasai tiga pilar *Loop Invariant* (*Initialization $\to$ Maintenance $\to$ Termination*) serta arsitektur hierarki pada cabang **Arsitektur Lemma, Teorema, & Bukti**. Selanjutnya, pelajari metodologi bebas mesin pada cabang **Pengukuran Efisiensi Bebas Mesin** dan pembedaan skenario pada **Skenario Kasus Masukan**. Akhiri pembelajaran dengan menelaah cabang **Laju Pertumbuhan & Analisis Asimtotik** dan **Tiga Notasi Asimtotik Utama** untuk menguasai formalisasi batas kurva $\mathcal{O}$, $\Omega$, dan $\Theta$.

---

## **13. Tag & Link Terkait**

- `#analisis-algoritme` `#kuliah-analgor` `#kom1303` `#ipb-university` `#kriteria-kebaikan-algoritme` `#correctness` `#efficiency` `#loop-invariant` `#direct-proof` `#mathematical-induction` `#lemma` `#theorem` `#basic-operations` `#best-case` `#worst-case` `#average-case` `#growth-rate` `#asymptotic-analysis` `#big-o` `#big-omega` `#big-theta`
- Catatan terkait di dalam vault: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul]], [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme]], [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---

# **📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini membedah arsitektur formal dan metodologi kalkulasi **notasi asimtotik (*asymptotic notation*)** sebagai perkakas utama dalam mengukur efisiensi komputasi bebas mesin (*machine-independent computational efficiency*). Pembahasan diawali dengan dekonstruksi dua dimensi evaluasi sumber daya (**waktu vs ruang**), perumusan ukuran masukan ($n$), dan identifikasi operasi dasar (*basic operation*) pada beragam ranah masalah. Selanjutnya, ditelaah variabilitas perilaku algoritme melalui **analisis kasus masukan (*Best, Average, dan Worst Case*)**, metode kalkulasi biaya baris per baris fungsi eksak $f(n)$ pada program pencarian nilai ekstrem dan kondisional, serta transisi konseptual dari biaya eksak menuju laju pertumbuhan (*growth rate*). Landasan teoretis diperkokoh dengan hierarki pertumbuhan enam kelas fungsi populer, dekonstruksi formal tiga notasi batas asimtotik utama ($\mathcal{O}, \Omega, \Theta$) berbasis kuantor logika matematis, hingga pemecahan studi kasus rekayasa sistem akademik (pengajuan KRS) yang membuktikan distingsi kritis antara batas atas yang longgar (*loose bound*) dan batas ketat yang informatif (*tight bound*). Seluruh materi dilengkapi visualisasi grafik, tabel komparatif, pembuktian langkah demi langkah, rangkuman bab, dan peta konsep hierarkis.

---

## **📑 Daftar Isi**

- [[#1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)]]
  - [[#1.1 Dua Dimensi Pengukuran Sumber Daya Komputasi]]
  - [[#1.2 Justifikasi Pemilihan Efisiensi Waktu sebagai Fokus Utama]]
- [[#2. Ukuran Masalah (n) dan Identifikasi Operasi Dasar (Basic Operation)]]
  - [[#2.1 Makna Kontekstual Ukuran Input (n) pada Berbagai Struktur Masalah]]
  - [[#2.2 Penentuan Operasi Dasar (Basic Operation)]]
  - [[#2.3 Pipeline Metodologis Analisis Efisiensi]]
- [[#3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case]]
  - [[#3.1 Urgensi Analisis Kasus Masukan: Mengapa Ukuran Masalah n Belum Cukup?]]
  - [[#3.2 Analogi Kehidupan Nyata: Waktu Tempuh Menuju Kampus]]
  - [[#3.3 Studi Kasus Algoritme Pencarian Linier (Linear Search)]]
  - [[#3.4 Distingsi Krusial: Skenario Kasus Masukan vs Batas Asimtotik]]
- [[#4. Kalkulasi Fungsi Biaya Eksak f(n) Berbasis Eksekusi Baris demi Baris]]
  - [[#4.1 Standarisasi Biaya Instruksi Primitif]]
  - [[#4.2 Studi Kasus 1: Algoritme Penentuan Elemen Maksimum Array]]
  - [[#4.3 Studi Kasus 2: Algoritme Penghitungan Elemen Array < x (Cari_Nilai_lk_x)]]
- [[#5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan]]
  - [[#5.1 Definisi dan Esensi Perilaku Asimtotik (Asymptotic Behavior)]]
  - [[#5.2 Mengapa Laju Pertumbuhan Menentukan Skalabilitas Komputasi?]]
  - [[#5.3 Aturan Reduksi Aljabar Asimtotik Menuju Suku Dominan]]
- [[#6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer]]
  - [[#6.1 Urutan Pertumbuhan Standar dalam Ilmu Komputer]]
  - [[#6.2 Evaluasi Kuantitatif Skala Komputasi (n = 1 hingga n = 1024)]]
  - [[#6.3 Teorema Dominasi: Menundukkan Suku Berorde Lebih Rendah]]
- [[#7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis]]
  - [[#7.1 Tiga Sudut Pandang Penaksiran Nilai: Upper, Lower, dan Tight Bound]]
  - [[#7.2 Taksonomi Tiga Notasi Asimtotik Standar]]
  - [[#7.3 Panduan Praktis Pemilihan Notasi Berdasarkan Tujuan Rekayasa]]
- [[#8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik]]
  - [[#8.1 Notasi Big-O (O): Batas Atas Asimtotik (Asymptotic Upper Bound)]]
  - [[#8.2 Prosedur Pembuktian Batas Atas: Studi Kasus f(n) = 4n + 5 in O(n)]]
  - [[#8.3 Notasi Big-Omega (Omega): Batas Bawah Asimtotik (Asymptotic Lower Bound)]]
  - [[#8.4 Prosedur Pembuktian Batas Bawah: Studi Kasus f(n) = 4n + 5 in Omega(n)]]
  - [[#8.5 Notasi Big-Theta (Theta): Batas Ketat Asimtotik (Asymptotically Tight Bound)]]
  - [[#8.6 Prosedur Pembuktian Batas Ketat: Studi Kasus f(n) = 4n + 5 in Theta(n)]]
- [[#9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa]]
  - [[#9.1 Deskripsi Masalah & Analisis Kebutuhan Pemangku Kepentingan (Stakeholders)]]
  - [[#9.2 Pembuktian Formal Batas Atas: T(n) = 2n^2 + 3n + 7 in O(n^2)]]
  - [[#9.3 Pembuktian Formal Batas Bawah: T(n) = 2n^2 + 3n + 7 in Omega(n^2)]]
  - [[#9.4 Pembuktian Formal Batas Ketat: T(n) = 2n^2 + 3n + 7 in Theta(n^2)]]
  - [[#9.5 Evaluasi Kritis Batas Longgar: Apakah T(n) in O(n^3) Benar?]]
- [[#10. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci]]
  - [[#Tabel Perbandingan Komprehensif]]
  - [[#Kesimpulan Bab]]
- [[#11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#12. Tag & Link Terkait]]

---

## **1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)**

Dalam paradigma rekayasa perangkat lunak dan sains komputasi teoritis, efisiensi suatu algoritme tidak dinilai berdasarkan persepsi estetika kode semata, melainkan dari konsumsi **sumber daya fisik (*physical resources*)** yang dialokasikan oleh sistem selama prosedur komputasi dieksekusi.

### **1.1 Dua Dimensi Pengukuran Sumber Daya Komputasi**

Secara fundamental, analisis algoritme mengkaji dua parameter sumber daya primer:

![[analgor-asimtotik-dimensi-waktu-ruang-01.png]]
> **Gambar 3.1:** Taksonomi dua dimensi efisiensi komputasi: Efisiensi Waktu (*Time Efficiency*) yang mengukur kuantitas operasi dasar dan Efisiensi Ruang (*Space Efficiency*) yang mengukur alokasi memori dinamis sistem.

1. **Efisiensi Waktu (*Time Efficiency*):**
   - **Pertanyaan Kunci:** *"How much work does the algorithm perform?"* (Berapa banyak beban kerja pemrosesan yang dijalankan oleh algoritme?).
   - **Parameter Pengukuran:** Dihitung bukan dalam satuan detik jam fisik, melainkan dalam akumulasi frekuensi eksekusi **operasi dasar (*basic operations*)**, seperti perbandingan nilai (*comparison*), operasi aritmetika dasar (*addition, multiplication*), serta manipulasi penunjuk (*pointer/array indexing*).
2. **Efisiensi Ruang (*Space Efficiency*):**
   - **Pertanyaan Kunci:** *"How much memory does the algorithm require?"* (Berapa besar memori kerja yang dialokasikan oleh algoritme selama siklus hidupnya?).
   - **Parameter Pengukuran:** Mengukur alokasi memori utama (RAM) yang meliputi variabel skalar lokal, buffer penyimpanan, serta struktur data pembantu (*auxiliary data structures*) seperti larik sementara (*temporary arrays*), tumpukan pemanggilan rekursif (*call stack*), antrean (*queue*), tabel cincang (*hash table*), atau struktur pohon (*tree*).

### **1.2 Justifikasi Pemilihan Efisiensi Waktu sebagai Fokus Utama**

> [!info] Mengapa Waktu Menjadi Titik Berat Utama Analisis?
> Dalam arsitektur perangkat keras modern, ekspansi memori sekunder dan RAM telah mengalami penurunan biaya yang sangat drastis (Hukum Moore dan komoditisasi memori). Sebaliknya, **waktu eksekusi komputasi adalah sumber daya tak tergantikan (*non-renewable resource*)**. Sebuah program yang memerlukan waktu eksekusi bertahun-tahun untuk memproses masukan berskala gigabita tidak dapat diselamatkan hanya dengan menambahkan keping RAM. Oleh karena itu, fokus primer dalam mata kuliah ini adalah **analisis efisiensi waktu (*time complexity*)**, yakni bagaimana laju beban kerja bertumbuh seiring pembesaran ukuran masukan $n$.

---

### Kuis Interaktif Subbab 1: Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang (Time vs Space)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-01.html]]

---

## **2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)**

Sebelum menurunkan fungsi beban kerja matematis $f(n)$, analis wajib mendefinisikan dua pilar fundamental secara presisi: ukuran masukan (*input size*) $n$ dan operasi dasar (*basic operation*).

### **2.1 Makna Kontekstual Ukuran Input ($n$) pada Berbagai Struktur Masalah**

Parameter $n$ adalah besaran formal yang merefleksikan dimensi kompleksitas instance masalah yang diumpankan ke dalam algoritme. Makna fisik $n$ sangat bergantung pada karakteristik domain masalah:

| Ranah Masalah (*Problem Domain*) | Makna Konseptual Ukuran Masukan ($n$) | Operasi Dasar Utama (*Basic Operation*) |
| :--- | :--- | :--- |
| **Pencarian dalam List/Array** (*Search in a list*) | Jumlah elemen larik (misal: $n$ elemen) | **Perbandingan (*Comparison*)** antara nilai kunci pencarian (*key*) dan elemen list. |
| **Perkalian Matriks** (*Matrix multiplication*) | Dimensi matriks bujur sangkar (misal: $n \times n$) | **Perkalian Skalar (*Multiplication*)** dua bilangan floating-point/integer. |
| **Algoritme Graf** (*Graph algorithms: BFS, DFS, Dijkstra*) | Jumlah simpul ($|V|$) dan jumlah sisi ($|E|$) | **Kunjungan simpul/penelusuran sisi (*Visiting vertex / exploring edge*)**. |
| **Aritmetika Bilangan Bulat Besar** (*Big Integer/Kriptografi*) | Jumlah bit biner: $k = \lfloor \log_2 N \rfloor + 1$ | **Operasi pergeseran bit (*bit shift*) atau pembagian biner**. |

### **2.2 Penentuan Operasi Dasar (Basic Operation)**

> [!info] Definisi Operasi Dasar (*Basic Operation*)
> Operasi dasar adalah instruksi komputasi yang berkontribusi paling dominan terhadap total waktu eksekusi algoritme. Operasi ini biasanya terletak pada **badan pengulangan terdalam (*innermost loop*)** dan dijalankan dengan frekuensi tertinggi.

Pemilihan operasi dasar yang tepat memungkinkan analis mengabaikan instruksi overhead (seperti inisialisasi variabel loop atau pemanggilan fungsi) tanpa kehilangan ketelitian mengenai laju pertumbuhan asimtotik algoritme.

### **2.3 Pipeline Metodologis Analisis Efisiensi**

Proses analisis kuantitatif efisiensi algoritme mengikuti alur pipa pemrosesan standar:

![[analgor-asimtotik-ukuran-input-operasi-dasar-02.png]]
> **Gambar 3.2:** Pipeline metodologis perumusan fungsi beban kerja algoritme: dari identifikasi masalah, formalisasi ukuran input $n$, penetapan operasi dasar, perhitungan frekuensi kemunculan, hingga pembentukan fungsi analitis $f(n)$.

1. **Identifikasi Masalah (*Problem Identification*):** Memahami spesifikasi input, proses transformasi, dan postkondisi output.
2. **Definisikan Ukuran Input ($n$):** Menentukan parameter diskret yang membatasi besarnya instance data masukan.
3. **Pilih Operasi Dasar (*Basic Operation Selection*):** Menetapkan instruksi primitif yang paling representatif mencerminkan proses inti.
4. **Hitung Frekuensi Eksekusi (*Count Frequency*):** Menghitung berapa kali operasi dasar dieksekusi sebagai fungsi dari $n$.
5. **Formulasikan $f(n)$:** Menyusun model matematis $f(n)$ yang menyatakan total beban kerja komputasi.

> [!important] Intisari Standarisasi Beban
> Makna $n$ dan operasi dasar sepenuhnya terikat pada masalah yang dianalisis. Melalui standarisasi cara penghitungan beban kerja ini, dua algoritme yang dirancang untuk menyelesaikan masalah yang sama dapat dibandingkan secara objektif, adil, dan bebas dari bias implementasi fisik.

---

### Kuis Interaktif Subbab 2: Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar (Basic Operation)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-02.html]]

---

## **3. Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case**

Dalam praktiknya, ukuran input $n$ saja tidak selalu cukup untuk menentukan secara pasti berapa banyak operasi yang akan dilakukan algoritme. Dua berkas masukan berbeda yang memiliki ukuran $n$ yang persis sama dapat menghasilkan jalur eksekusi (*execution path*) dan waktu tempuh yang sangat berbeda.

### **3.1 Urgensi Analisis Kasus Masukan: Mengapa Ukuran Masalah $n$ Belum Cukup?**

> [!important] Prinsip Variabilitas Masukan
> *For the same input size $n$, different inputs may require different amounts of work.*
> Fenomena ini terjadi akibat keberadaan percabangan logika (*branching conditional statements*) dan terminasi dini (*early return / break*) di dalam struktur gelung. Inilah alasan mengapa **analisis kasus (*case analysis*)** mutlak diperlukan.

### **3.2 Analogi Kehidupan Nyata: Waktu Tempuh Menuju Kampus**

Untuk membangun intuisi mengenai variabilitas kasus masukan, tinjau perjalanan seorang mahasiswa dari tempat tinggal menuju kampus:

![[analgor-asimtotik-analogi-perjalanan-kampus-03.png]]
> **Gambar 3.3:** Analogi empiris pemilihan kasus analisis berbasis waktu tempuh perjalanan menuju kampus: Kasus Terbaik (jalan kosong, 15 menit), Kasus Rata-rata (lalu lintas normal, 30 menit), dan Kasus Terburuk (kemacetan parah, 60 menit).

- **Kasus Terbaik (*Best Case*):** Terjadi ketika kondisi jalanan sepenuhnya kosong melompong (misalnya saat libur nasional dini hari). Waktu tempuh minimum adalah **15 menit**.
- **Kasus Rata-rata (*Average Case*):** Merefleksikan kondisi lalu lintas harian yang lazim dihadapi pada hari kerja standar. Waktu tempuh tipikal adalah **30 menit**.
- **Kasus Terburuk (*Worst Case*):** Terjadi ketika terjadi insiden kecelakaan atau rekayasa jalan yang menimbulkan kemacetan total. Waktu tempuh melambung hingga **60 menit**.

Pertanyaan fundamental: *"Apa yang sedang kita lakukan di sini?"*
Jawabannya: **Kita sedang memilih skenario kondisi lingkungan masukan yang hendak dianalisis secara matematis.**

### **3.3 Studi Kasus Algoritme Pencarian Linier (Linear Search)**

Tinjau implementasi standar algoritme Linear Search untuk mencari kunci elemen $key$ pada larik $A[1..n]$:

```python
def linear_search(A, n, key):
    for i in range(1, n + 1):
        if A[i] == key:
            return i
    return NOT_FOUND
```

![[analgor-asimtotik-skenario-linear-search-04.png]]
> **Gambar 3.4:** Dekonstruksi skenario masukan pada Linear Search berukuran $n=100$: identifikasi posisi kunci terhadap jumlah perbandingan yang dihasilkan pada kasus terbaik, rata-rata, dan terburuk.

Jika diberikan ukuran larik $n = 100$:
1. **Kasus Terbaik (*Best Case*):**
   - **Kondisi Masukan:** Elemen $key$ terletak tepat pada posisi pertama larik ($A[1] = key$).
   - **Kuantitas Perbandingan:** Tepat $1$ kali perbandingan.
   - **Fungsi Waktu:**
     $$T_{\text{best}}(n) = 1$$
   - **Definisi:** Masukan berukuran $n$ yang menuntut kuantitas beban kerja komputasi paling minimal (*least amount of work*).

2. **Kasus Rata-rata (*Average Case*):**
   - **Kondisi Masukan:** Elemen $key$ diasumsikan berada pada posisi sembarang dengan probabilitas seragam (*uniform distribution*), yakni setiap posisi $i \in \{1, 2, \dots, n\}$ memiliki peluang kemunculan yang sama: $P(pos = i) = \frac{1}{n}$.
   - **Kuantitas Perbandingan:** Rata-rata ekspektasi matematis perbandingan:
     $$T_{\text{avg}}(n) = \sum_{i=1}^n i \cdot P(pos = i) = \sum_{i=1}^n i \cdot \frac{1}{n} = \frac{1}{n} \cdot \frac{n(n + 1)}{2} = \frac{n + 1}{2}$$
   - Untuk $n = 100$, ekspektasi perbandingan adalah $\frac{101}{2} = 50.5 \approx 50$ operasi.
   - **Definisi:** Ekspektasi matematis dari kuantitas pekerjaan di atas seluruh kemungkinan masukan yang sah di bawah asumsi distribusi probabilitas tertentu.

3. **Kasus Terburuk (*Worst Case*):**
   - **Kondisi Masukan:** Elemen $key$ berada di posisi paling akhir ($A[n] = key$) atau elemen $key$ sama sekali tidak terdapat di dalam larik (*key not found*).
   - **Kuantitas Perbandingan:** Loop wajib mengiterasi seluruh elemen hingga tuntas, menghasilkan tepat $n$ kali perbandingan.
   - **Fungsi Waktu:**
     $$T_{\text{worst}}(n) = n$$
   - **Definisi:** Masukan berukuran $n$ yang memaksa algoritme mengeksekusi beban kerja komputasi paling maksimal (*greatest amount of work*).

### **3.4 Distingsi Krusial: Skenario Kasus Masukan vs Batas Asimtotik**

> [!important] Peringatan Konseptual Paling Fundamental
> **Best, Average, and Worst Case mendeskripsikan skenario data masukan yang berbeda — BUKAN notasi batas asimtotik!**
> - *Best Case*, *Average Case*, dan *Worst Case* merujuk pada **kondisi/konfigurasi data masukan** (*state of input instances*).
> - $\mathcal{O}$, $\Omega$, dan $\Theta$ merujuk pada **perilaku batas matematis fungsi laju pertumbuhan** (*asymptotic bounds of mathematical growth*).
> Sangat keliru menganggap bahwa $\mathcal{O}$ identik dengan Worst Case atau $\Omega$ identik dengan Best Case. Worst Case sendiri memiliki batas $\mathcal{O}$, $\Omega$, dan $\Theta$-nya masing-masing!

---

### Kuis Interaktif Subbab 3: Analisis Skenario Kasus Masukan: Best Case, Average Case, dan Worst Case

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-03.html]]

---

## **4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris**

Untuk menganalisis algoritme secara ilmiah, analis tidak boleh menebak-nebak kompleksitas. Kita wajib mampu membedah baris kode sumber, memetakan jenis instruksi primitif, dan menjumlahkan seluruh frekuensi eksekusi instruksi tersebut.

### **4.1 Standarisasi Biaya Instruksi Primitif**

Dalam model komputasi RAM (*Random Access Machine*), setiap instruksi primitif berikut diasumsikan memiliki biaya konstan (dihitung sebagai $1$ instruksi):
1. **Penugasan (*Assignment*):** $x = y$ (biaya = $1$).
2. **Akses Elemen Larik (*Array Access*):** $A[i]$ (biaya = $1$).
3. **Perbandingan Dua Nilai (*Comparison*):** $x > y$ atau $i < n$ (biaya = $1$).
4. **Penambahan Nilai (*Increment/Decrement*):** $i++$ atau $i = i + 1$ (biaya = $1$).
5. **Aritmetika Dasar (*Basic Arithmetic*):** Penjumlahan ($+$) dan perkalian ($\times$) (biaya = $1$).

### **4.2 Studi Kasus 1: Algoritme Penentuan Elemen Maksimum Array**

Tinjau implementasi program C/C++ untuk menemukan nilai maksimum dalam larik berukuran $n$:

```c
1  int max = input[0];
2  
3  for(int i = 1; i < n; i++) {
4      if(input[i] > max)
5          max = input[i];
6  }
```

![[analgor-asimtotik-kalkulasi-fn-maksimum-05.png]]
> **Gambar 3.5:** Analisis mikro instruksi program pencarian nilai maksimum: dekonstruksi biaya instruksi baris demi baris pada skenario Kasus Terbaik (*Best Case*) dan Kasus Terburuk (*Worst Case*).

#### **Mekanisme Eksekusi Gelung (*Loop Execution Dynamics*)**
- Mengapa loop dimulai dari $i = 1$? Karena variabel `max` telah diinisialisasi dengan elemen pertama `input[0]`, sehingga membandingkan elemen pertama dengan dirinya sendiri adalah pemborosan komputasi.
- **Badan Gelung (*Loop Body*):** Berjalan sebanyak $(n - 1)$ kali, yaitu untuk indeks $i = 1, 2, \dots, n - 1$.
- **Evaluasi Kondisi Gelung ($i < n$):** Diperiksa sebanyak $n$ kali. Rinciannya: $(n - 1)$ kali bernilai `true`, ditambah $1$ kali evaluasi terakhir bernilai `false` (saat $i = n$) yang memicu terminasi gelung.

#### **Tabel Dekonstruksi Biaya dan Frekuensi Eksekusi Baris demi Baris**

| No. | Baris / Operasi Kode | Jenis Instruksi Primitif | Biaya Unit | Frekuensi Best Case (Kondisi Selalu False) | Frekuensi Worst Case (Kondisi Selalu True) | Total Instruksi Komputasi |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: |
| **1** | `max = input[0]` | Assignment ($1$) + Akses array ($1$) | **2** | $1$ | $1$ | **2** |
| **2** | `int i = 1` | Assignment ($1$) | **1** | $1$ | $1$ | **1** |
| **3** | `i < n` | Perbandingan dua nilai ($1$) | **1** | $n$ | $n$ | **$n$** |
| **4** | `i++` | Increment nilai ($1$) | **1** | $n - 1$ | $n - 1$ | **$n - 1$** |
| **5** | `if(input[i] > max)` | Akses array ($1$) + Perbandingan ($1$) | **2** | $n - 1$ | $n - 1$ | **$2(n - 1)$** |
| **6** | `max = input[i]` | Akses array ($1$) + Assignment ($1$) | **2** | **$0$** | **$n - 1$** | Best: $0$, Worst: **$2(n - 1)$** |

#### **Penurunan Persamaan Matematis $f(n)$**
1. **Komponen yang Selalu Dieksekusi (*Invariable Core*):**
   $$\text{Biaya Tetap} = 2 + 1 + n + (n - 1) + 2(n - 1) = 2 + 1 + n + n - 1 + 2n - 2 = 4n$$
2. **Kasus Terburuk (*Worst Case*):**
   - Terjadi pada larik yang terurut naik secara ketat (*strictly increasing*), misalnya $[1, 2, 3, \dots, n]$. Setiap iterasi selalu menemukan nilai baru yang lebih besar dari nilai `max` sebelumnya, sehingga baris 5 selalu bernilai `true` dan baris 6 selalu dieksekusi sebanyak $(n - 1)$ kali.
   $$f_{\text{worst}}(n) = 4n + 2(n - 1) = 4n + 2n - 2 = 6n - 2$$
3. **Kasus Terbaik (*Best Case*):**
   - Terjadi pada larik yang terurut turun secara ketat (*strictly decreasing*), misalnya $[n, n - 1, \dots, 2, 1]$. Nilai maksimum sudah ditemukan pada elemen pertama `input[0]`. Kondisi percabangan baris 5 selalu bernilai `false`, sehingga penugasan baris 6 tidak pernah dijalankan sama sekali ($0$ kali).
   $$f_{\text{best}}(n) = 4n + 0 = 4n$$

### **4.3 Studi Kasus 2: Algoritme Penghitungan Elemen Array $< x$ (Cari_Nilai_lk_x)**

Tinjau algoritme untuk menghitung berapa banyak bilangan di dalam larik $A[1..n]$ yang nilainya lebih kecil dari ambang batas $x$:

```
Algoritma Cari_Nilai_lk_x
1  i <= 1                    // inisialisasi indeks i
2  jml <= 0                  // inisialisasi akumulator hitung
3  while i <= n              // selama belum mencapai akhir array
4    if A[i] < x             // periksa kondisi ambang batas
5      then jml <= jml + 1   // inkrementasi akumulator (kondisional)
6    i <= i + 1              // inkrementasi indeks penelusuran
7  write(jml)                // cetak keluaran akhir
```

![[analgor-asimtotik-kalkulasi-fn-kondisional-06.png]]
> **Gambar 3.6:** Kalkulasi analitis fungsi $f(n)$ pada algoritme kondisional `Cari_Nilai_lk_x`: identifikasi parameter frekuensi kondisional $T$ dan substitusi pada skenario Kasus Terbaik ($T=0$), Rata-rata ($T=n/2$), dan Terburuk ($T=n$).

#### **Tabel Rincian Biaya per Baris Instruksi**

| Baris | Instruksi Pseudocode | Biaya per Eksekusi | Frekuensi Eksekusi | Keterangan Operasional |
| :---: | :--- | :---: | :---: | :--- |
| **1** | `i <= 1` | 1 | 1 | Inisialisasi indeks awal |
| **2** | `jml <= 0` | 1 | 1 | Inisialisasi pencatat jumlah |
| **3** | `while i <= n` | 1 | $n + 1$ | Diperiksa $n$ kali `true` + $1$ kali `false` |
| **4** | `if A[i] < x` | 1 | $n$ | Dievaluasi pada setiap iterasi |
| **5** | `jml <= jml + 1` | 1 | **$T$** | Dieksekusi sebanyak $T$ kali kondisi bernilai `true` |
| **6** | `i <= i + 1` | 1 | $n$ | Inkrementasi indeks setiap iterasi |
| **7** | `write(jml)` | 1 | 1 | Penulisan hasil ke layar |

#### **Akumulasi Total Fungsi Biaya $f(n)$**
Total beban instruksi merupakan penjumlahan aljabar dari baris 1 hingga 7:
$$f(n) = 1 + 1 + (n + 1) + n + T + n + 1 = (n + 1) + n + n + T + (1 + 1 + 1) + 1 = 3n + T + 5$$

#### **Substitusi Parameter Dinamis $T$ pada Tiga Kasus Masukan**
Perbedaan biaya komputasi sepenuhnya ditentukan oleh frekuensi keterpenuhan syarat pada baris 5 yang bernilai $T$:
1. **Kasus Terbaik (*Best Case*):**
   - Tidak ada satu pun elemen array yang bernilai $< x$ (semua elemen $\ge x$).
   - Parameter: $T = 0$.
   $$f_{\text{best}}(n) = 3n + 0 + 5 = 3n + 5$$
2. **Kasus Rata-rata (*Average Case*):**
   - Diasumsikan separuh elemen array bernilai $< x$ dan separuh lainnya $\ge x$.
   - Parameter: $T = \frac{n}{2}$.
   $$f_{\text{avg}}(n) = 3n + \frac{n}{2} + 5 = \frac{7}{2}n + 5 = 3.5n + 5$$
3. **Kasus Terburuk (*Worst Case*):**
   - Seluruh elemen array bernilai $< x$, sehingga baris 5 selalu dieksekusi pada setiap iterasi.
   - Parameter: $T = n$.
   $$f_{\text{worst}}(n) = 3n + n + 5 = 4n + 5$$

> [!tip] Transformasi Menuju Notasi Asimtotik
> Perhatikan bahwa konstanta skalar $+5$ maupun koefisien pengali ($3$, $3.5$, $4$) mencerminkan detail mikroskopis instruksi. Saat kita melompat ke analisis asimtotik, seluruh fungsi di atas ($3n+5$, $3.5n+5$, $4n+5$) memiliki orde pertumbuhan yang setara, yaitu **$\mathcal{O}(n)$** (pertumbuhan linier murni).

---

### Kuis Interaktif Subbab 4: Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-04.html]]

---

## **5. Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan**

Menghitung biaya operasi eksak baris per baris seperti $f(n) = 6n + 4$ atau $f(n) = 6n - 2$ sangat melelahkan dan sering kali tidak praktis untuk program berukuran ribuan baris. Di samping itu, detail konstanta mikroskopis tersebut rentan berubah ketika program dikompilasi oleh compiler yang berbeda.

### **5.1 Definisi dan Esensi Perilaku Asimtotik (Asymptotic Behavior)**

> [!info] Definisi Perilaku Asimtotik (*Asymptotic Behavior*)
> Analisis asimtotik adalah metodologi matematis yang mendeskripsikan bagaimana kebutuhan sumber daya komputasi suatu algoritme bertumbuh ketika ukuran masukan $n$ bergerak menuju tak hingga ($n \to \infty$).

![[analgor-asimtotik-biaya-eksak-ke-laju-07.png]]
> **Gambar 3.7:** Transformasi konseptual tiga fase: (1) Biaya Eksak (*Exact Cost* $6n+4$), (2) Perilaku Pertumbuhan (*Growth Behavior* $\sim n$), dan (3) Notasi Asimtotik Formal ($\mathcal{O}(n)$). Grafik kanan memperlihatkan bahwa pada $n=1000$, kontribusi konstanta $+4$ menjadi sama sekali tidak signifikan terhadap suku dominan $6000$.

Transformasi analisis bergerak melalui tiga tahap berurutan:
1. **Biaya Eksak (*Exact Cost*):** Formula rinci hasil perhitungan instruksi, misal $6n + 4$.
2. **Perilaku Pertumbuhan (*Growth Behavior*):** Mengisolasi suku yang membesar secara proporsional terhadap $n$ (yaitu $\sim n$).
3. **Notasi Asimtotik (*Asymptotic Notation*):** Mengabstraksikan fungsi ke dalam kelas ekuivalensi formal $\mathcal{O}(n)$ dengan mengeliminasi konstanta pengali dan suku berderajat rendah.

**Intuisi Matematis:**
Untuk ukuran masukan yang kecil ($n$ bernilai kecil), suku konstanta $+4$ mungkin terasa berpengaruh. Namun, ketika $n$ membesar (misal $n = 1.000.000$), suku dominan $6n = 6.000.000$ menenggelamkan konstanta $+4$ hingga tidak lagi bermakna.

### **5.2 Mengapa Laju Pertumbuhan Menentukan Skalabilitas Komputasi?**

Untuk membuktikan mengapa laju pertumbuhan jauh lebih krusial daripada konstanta pengali eksak, mari bandingkan dua algoritme dengan fungsi biaya komputasi yang kontras:
- Algoritme A (Linier): $f(n) = 100n + 100$
- Algoritme B (Kuadratik): $g(n) = n^2 + 10$

![[analgor-asimtotik-dominasi-linier-kuadratik-08.png]]
> **Gambar 3.8:** Analisis komparatif laju pertumbuhan $f(n) = 100n + 100$ vs $g(n) = n^2 + 10$. Grafik memperlihatkan fenomena titik silang (*crossover point*) pada $n \approx 100$, di mana kurva kuadratik kemudian meledak secara dramatis melampaui kurva linier saat $n=1000$.

#### **Tabel Evaluasi Kuantitatif Skala Komputasi**

| Ukuran Masukan ($n$) | Fungsi Linier $f(n) = 100n + 100$ | Fungsi Kuadratik $g(n) = n^2 + 10$ | Analisis Perbandingan |
| :---: | :---: | :---: | :--- |
| **$n = 1$** | $200$ | $11$ | Kuadratik $18\times$ lebih cepat dari linier |
| **$n = 2$** | $300$ | $14$ | Kuadratik $21\times$ lebih cepat dari linier |
| **$n = 5$** | $600$ | $35$ | Kuadratik $17\times$ lebih cepat dari linier |
| **$n = 10$** | $1.100$ | $110$ | Kuadratik $10\times$ lebih cepat dari linier |
| **$n = 100$** | **$10.100$** | **$10.010$** | **Titik Silang (*Crossover Point*): Keduanya setara** |
| **$n = 1.000$** | **$100.100$** | **$1.000.010$** | **Kuadratik meledak $10\times$ lebih lambat dari linier!** |

> [!important] Hukum Dominasi Laju Pertumbuhan
> Pada masukan berukuran kecil ($n = 1, 2, 5$), konstanta pengali besar pada $f(n)$ ($100n$) membuat algoritme linier terlihat kalah efisien dibandingkan kuadratik. Namun, saat $n$ melampaui titik silang ($n > 100$), pertumbuhan kuadratik ($n^2$) menenggelamkan fungsi linier. Pada $n = 1000$, beban kuadratik mencapai satu juta operasi, sementara linier hanya seratus ribu operasi. **Untuk masukan berukuran besar, laju pertumbuhan fungsi (*rate of growth*) menentukan kinerja, bukan koefisien konstanta.**

### **5.3 Aturan Reduksi Aljabar Asimtotik Menuju Suku Dominan**

Ketika ukuran $n$ menuju tak hingga, suku dengan laju pertumbuhan tertinggi akan mendominasi seluruh fungsi $f(n)$. Reduksi matematis dilakukan melalui dua aturan baku:

![[analgor-asimtotik-reduksi-suku-dominan-09.png]]
> **Gambar 3.9:** Diagram alur reduksi aljabar dari biaya eksak menuju laju pertumbuhan: penerapan aturan pertahankan suku tercepat (*keep fastest-growing term*) dan abaikan konstanta pengali (*ignore constant multipliers*).

1. **Aturan 1 (Pertahankan Suku Dominan):** Pertahankan suku yang memiliki laju pertumbuhan tercepat saat $n \to \infty$. Abaikan suku-suku berorde lebih rendah (*lower-order terms*).
2. **Aturan 2 (Abaikan Konstanta Pengali):** Hilangkan koefisien pengali konstan pada suku dominan tersebut.

#### **Contoh Transformasi Aljabar Reduksi:**
- **Kasus Linier:**
  $$6n + 4 \xrightarrow{\text{Suku Dominan}} 6n \xrightarrow{\text{Abaikan Konstanta}} n \implies \mathcal{O}(n)$$
- **Kasus Kuadratik:**
  $$3n^2 + 6n + 12 \xrightarrow{\text{Suku Dominan}} 3n^2 \xrightarrow{\text{Abaikan Konstanta}} n^2 \implies \mathcal{O}(n^2)$$
- **Kasus Kubik:**
  $$5n^3 + 1999n \xrightarrow{\text{Suku Dominan}} 5n^3 \xrightarrow{\text{Abaikan Konstanta}} n^3 \implies \mathcal{O}(n^3)$$

Meskipun $1999n$ memiliki koefisien seribu kali lebih besar daripada $5n^3$, pada nilai $n$ yang sangat besar (misal $n = 10^6$), nilai $n^3 = 10^{18}$ jauh menundukkan $n = 10^6$.

---

### Kuis Interaktif Subbab 5: Landasan Analisis Asimtotik: Dari Biaya Eksak Menuju Laju Pertumbuhan

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-05.html]]

---

## **6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer**

Dalam disiplin sains komputasi, hampir seluruh algoritme praktis dapat diklasifikasikan ke dalam enam kelas fungsi pertumbuhan standar.

### **6.1 Urutan Pertumbuhan Standar dalam Ilmu Komputer**

Hierarki laju pertumbuhan dari yang paling lambat (paling efisien) hingga yang paling cepat meledak (paling tidak efisien) dirumuskan sebagai berikut:

$$\log n < \log_2 n < n < n \log_2 n < n^2 < n^3 < 2^n$$

Secara taksonomi:
1. **$\log n$ / $\log_2 n$ (Logaritmik):** Algoritme dengan eliminasi ruang pencarian secara eksponensial (misal: Binary Search).
2. **$n$ (Linier):** Algoritme dengan inspeksi elemen tunggal sekuensial (misal: Linear Search).
3. **$n \log_2 n$ (Linearitmik / Quasi-linier):** Algoritme pengurutan optimal berbasis komparasi (misal: Merge Sort, Heap Sort).
4. **$n^2$ (Kuadratik):** Algoritme dengan sepasang gelung bersarang (*nested loops*) (misal: Bubble Sort, Insertion Sort).
5. **$n^3$ (Kubik):** Algoritme dengan tiga lapis gelung bersarang (misal: Perkalian matriks standar).
6. **$2^n$ (Eksponensial):** Algoritme pencarian solusi kombinatorial secara menyeluruh (*brute force search*, Traveling Salesperson Problem).

### **6.2 Evaluasi Kuantitatif Skala Komputasi ($n = 1$ hingga $n = 1024$)**

![[analgor-asimtotik-laju-enam-fungsi-populer-10.png]]
> **Gambar 3.10:** Kurva logaritmik laju pertumbuhan enam kelas fungsi populer beserta tabel nilai kuantitatif dari $n=1$ hingga $n=1024$, mengilustrasikan divergensi drastis pada fungsi eksponensial $2^n$.

Berikut adalah tabel komparasi nilai eksak pertumbuhan operasi untuk ukuran masukan diskret:

| $n$ | $\log_2 n$ | $n$ | $n \log_2 n$ | $n^2$ | $n^3$ | $2^n$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $0$ | $1$ | $0$ | $1$ | $1$ | $2$ |
| **2** | $1$ | $2$ | $2$ | $4$ | $8$ | $4$ |
| **4** | $2$ | $4$ | $8$ | $16$ | $64$ | $16$ |
| **8** | $3$ | $8$ | $24$ | $64$ | $512$ | $256$ |
| **16** | $4$ | $16$ | $64$ | $256$ | $4.096$ | $65.536$ |
| **32** | $5$ | $32$ | $160$ | $1.024$ | $32.768$ | $4.29 \times 10^9$ |
| **64** | $6$ | $64$ | $384$ | $4.096$ | $262.144$ | $1.84 \times 10^{19}$ |
| **128** | $7$ | $128$ | $896$ | $16.384$ | $2.097.152$ | $3.40 \times 10^{38}$ |
| **256** | $8$ | $256$ | $2.048$ | $65.536$ | $16.777.216$ | $1.16 \times 10^{77}$ |
| **512** | $9$ | $512$ | $4.608$ | $262.144$ | $134.217.728$ | $1.34 \times 10^{154}$ |
| **1024** | **$10$** | **$1.024$** | **$10.240$** | **$1.048.576$** | **$1.073.741.824$** | **$1.79 \times 10^{308}$** |

### **6.3 Teorema Dominasi: Menundukkan Suku Berorde Lebih Rendah**

> [!important] Fenomena Ledakan Eksponensial (*Combinatorial Explosion*)
> Amati baris $n = 1024$:
> - Algoritme logaritmik $\log_2 n$ hanya membutuhkan **$10$ operasi**.
> - Algoritme linearitmik $n \log_2 n$ membutuhkan sekitar **$10.240$ operasi** (dapat diselesaikan dalam fraksi milidetik pada CPU modern).
> - Algoritme kuadratik $n^2$ membutuhkan **$1.048.576$ operasi** ($\sim 1\text{ juta}$ operasi).
> - Algoritme eksponensial $2^n$ membutuhkan **$1.79 \times 10^{308}$ operasi**. Angka ini melampaui estimasi jumlah total partikel atom di seluruh alam semesta teramati ($\approx 10^{80}$). Superkomputer tercepat di dunia tidak akan pernah mampu menyelesaikan algoritme $2^n$ untuk $n=1024$ bahkan hingga triliunan tahun mendatang.

**Prinsip Fundamental:**
Ketika ukuran input $n$ membesar, fungsi dengan orde lebih tinggi pada akhirnya pasti akan mendominasi dan mengerdilkan fungsi dengan orde lebih rendah (*higher-order functions eventually dominate lower-order ones*). Prinsip inilah yang menjadi batu penjuru analisis asimtotik.

---

### Kuis Interaktif Subbab 6: Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-06.html]]

---

## **7. Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis**

Banyak pemrogram pemula beranggapan bahwa setelah berhasil menentukan Kasus Terburuk (*Worst Case*), analisis selesai. Ini adalah miskonsepsi besar.

### **7.1 Tiga Sudut Pandang Penaksiran Nilai: Upper, Lower, dan Tight Bound**

Tinjau kembali analogi waktu tempuh menuju kampus. Bayangkan kita sangat khawatir terlambat menghadiri ujian penting di kampus. Skenario yang paling relevan untuk diantisipasi adalah **Worst Case**, di mana analisis historis menunjukkan bahwa kemacetan parah membutuhkan waktu:
$$T_{\text{worst}} = 60\text{ menit}$$

![[analgor-asimtotik-analogi-tiga-pernyataan-batas-11.png]]
> **Gambar 3.11:** Tiga jenis pernyataan batas terhadap waktu tempuh terburuk 60 menit: Batas Atas (tidak lebih dari 90 menit), Batas Bawah (tidak kurang dari 45 menit), dan Batas Ketat (berkisar sekitar 60 menit).

Sekarang, perhatikan tiga pernyataan estimasi berikut mengenai waktu tempuh tersebut:
1. **Pernyataan 1:** *"Waktu perjalanan tidak lebih dari 90 menit"* $\to$ **Batas Atas (*Upper Bound*)**. Memberikan jaminan plafon batas maksimum (*guarantee of maximum ceiling*).
2. **Pernyataan 2:** *"Waktu perjalanan tidak kurang dari 45 menit"* $\to$ **Batas Bawah (*Lower Bound*)**. Memberikan jaminan batas minimum (*guarantee of minimum floor*).
3. **Pernyataan 3:** *"Waktu perjalanan berada di sekitar 60 menit"* $\to$ **Batas Ketat (*Tight Bound*)**. Memberikan estimasi presisi yang berimpit dengan nilai sebenarnya.

**Pertanyaan Kritis:** *"Apakah ketiga pernyataan tersebut menyampaikan informasi yang sama?"*
**Jawabannya: TIDAK.** Ketiganya mengamati besaran yang sama dari derajat ketelitian dan sudut pandang jaminan matematis yang berbeda.

### **7.2 Taksonomi Tiga Notasi Asimtotik Standar**

Dalam sains komputasi formal, ketiga perspektif penaksiran batas pertumbuhan tersebut disimbolkan oleh tiga notasi baku:

![[analgor-asimtotik-tiga-notasi-geometris-12.png]]
> **Gambar 3.12:** Visualisasi geometris kurva tiga notasi asimtotik: Batas Atas dan Bawah (kurva $f(n)$ terjepit di antara batas bawah $\Omega(g(n))$ dan batas atas $\mathcal{O}(g(n))$) serta Batas Ketat ($\Theta(g(n))$ di mana batas atas dan bawah memiliki orde pertumbuhan yang sama persis).

| Notasi Asimtotik | Makna Formal (*Meaning*) | Pertanyaan Intuitif (*Intuitive Engineering Question*) |
| :---: | :---: | :--- |
| **$\mathcal{O}(g(n))$ (Big-O)** | **Batas Atas (*Upper Bound*)** | *"How fast can it grow at most?"* (Seberapa cepat paling banter fungsi ini bertumbuh?). |
| **$\Omega(g(n))$ (Big-Omega)** | **Batas Bawah (*Lower Bound*)** | *"How slowly can it grow at least?"* (Paling lambat, setidaknya seberapa cepat fungsi ini bertumbuh?). |
| **$\Theta(g(n))$ (Big-Theta)** | **Batas Ketat (*Tight Bound*)** | *"What is its actual order of growth?"* (Berapa laju pertumbuhan sebenarnya dari fungsi ini?). |

### **7.3 Panduan Praktis Pemilihan Notasi Berdasarkan Tujuan Rekayasa**

![[analgor-asimtotik-panduan-pemilihan-notasi-13.png]]
> **Gambar 3.13:** Panduan pengambilan keputusan pemilihan notasi asimtotik: penggunaan $\mathcal{O}$ untuk jaminan batas atas, $\Omega$ untuk batas bawah, dan $\Theta$ saat laju pertumbuhan eksak diketahui secara ketat.

1. **Gunakan Notasi $\mathcal{O}$ ketika:**
   - Kita ingin memberikan **jaminan batas atas performa**.
   - Pernyataan teknis: *"Algoritme ini tumbuh tidak lebih cepat dari batas ini"* (*"The algorithm grows no faster than this bound"*).
   - Contoh: $T(n) = \mathcal{O}(n^2)$ menjamin bahwa biaya komputasi tidak akan melebihi kelipatan konstan dari $n^2$.
2. **Gunakan Notasi $\Omega$ ketika:**
   - Kita ingin memberikan **jaminan batas bawah beban kerja minimum**.
   - Pernyataan teknis: *"Algoritme ini membutuhkan setidaknya orde pertumbuhan ini"* (*"The algorithm requires at least this order of growth"*).
   - Contoh: $T(n) = \Omega(n)$ menjamin bahwa algoritme tidak mungkin selesai lebih cepat dari orde linier.
3. **Gunakan Notasi $\Theta$ ketika:**
   - Kita mengetahui **orde pertumbuhan eksak yang ketat** (*tight / asymptotically exact growth rate*).
   - Pernyataan teknis: *"Algoritme ini bertumbuh tepat pada orde ini"* (*"The algorithm grows at this order"*).
   - Contoh: Jika $T(n) = 3n + 4$, maka $T(n) = \Theta(n)$.

> [!warning] Peringatan Tegas mengenai Pemilihan Kasus vs Notasi
> $\mathcal{O}$, $\Omega$, dan $\Theta$ **TIDAK SAMA DENGAN** *worst case*, *best case*, dan *average case*!
> Notasi asimtotik mendeskripsikan **bagaimana biaya algoritme bertumbuh (*how cost grows*)**, BUKAN **kasus masukan mana yang sedang kita bedah (*which input scenario we are analyzing*)**. Kita dapat menganalisis $\mathcal{O}$ dari worst-case, $\Theta$ dari worst-case, maupun $\Omega$ dari average-case.

---

### Kuis Interaktif Subbab 7: Konseptualisasi Batas Asimtotik: Mengetahui Kasus Terburuk Bukan Akhir Analisis

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-07.html]]

---

## **8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik**

Untuk membuktikan keabsahan batas asimtotik dalam publikasi ilmiah maupun ujian formal, analis wajib menggunakan definisi berbasis logika kuantor predikat dan teori himpunan.

### **8.1 Notasi Big-O ($\mathcal{O}$): Batas Atas Asimtotik (Asymptotic Upper Bound)**

> [!info] Definisi Formal Notasi Big-O
> Himpunan fungsi $\mathcal{O}(g(n))$ didefinisikan sebagai:
> $$\mathcal{O}(g(n)) = \left\{ f(n) : \exists c > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le f(n) \le c \cdot g(n), \forall n \ge n_0 \right\}$$

![[analgor-asimtotik-definisi-grafik-big-o-14.png]]
> **Gambar 3.14:** Definisi formal dan kurva geometris Notasi Big-O: kurva biaya algoritme $f(n)$ berada di bawah kurva pembatas $c \cdot g(n)$ untuk seluruh domain masukan setelah melewati ambang batas $n \ge n_0$.

**Penjelasan Semantik:**
- $f(n) = \mathcal{O}(g(n))$ atau secara matematis presisi $f(n) \in \mathcal{O}(g(n))$ menyatakan bahwa $f(n)$ bertumbuh **tidak lebih cepat** dibandingkan hasil kali konstanta $c$ dari $g(n)$ saat nilai $n$ cukup besar ($n \ge n_0$).
- Konstanta $c$ bertindak sebagai faktor skala vertikal, sedangkan $n_0$ adalah ambang batas horizontal di mana perilaku asimtotik mulai berlaku permanen.
- Menjamin plafon batas atas beban kerja komputasi.

### **8.2 Prosedur Pembuktian Batas Atas: Studi Kasus $f(n) = 4n + 5 \in \mathcal{O}(n)$**

Buktikan secara formal bahwa fungsi $f(n) = 4n + 5$ berada di dalam kelas $\mathcal{O}(n)$.

![[analgor-asimtotik-pembuktian-grafik-big-o-15.png]]
> **Gambar 3.15:** Prosedur lima langkah pembuktian batas atas $4n + 5 \in \mathcal{O}(n)$: pemilihan konstanta $c=9$ dan $n_0=1$, visualisasi garis $9n$ di atas $4n+5$, serta komparasi terhadap batas longgar $\mathcal{O}(n^2)$ dan $\mathcal{O}(n^3)$.

#### **Prosedur Pembuktian 5 Langkah:**
1. **Langkah 1: Tulis Definisi Formal**
   $$f(n) \in \mathcal{O}(g(n)) \iff \exists c > 0, n_0 > 0 \text{ s.t. } 0 \le f(n) \le c \cdot g(n), \forall n \ge n_0$$
2. **Langkah 2: Cari Konstanta $c$ dan $n_0$**
   Kita memilih fungsi acuan $g(n) = n$. Kita harus menemukan konstanta $c > 0$ dan $n_0 > 0$ sedemikian hingga:
   $$4n + 5 \le c \cdot n, \quad \forall n \ge n_0$$
   Perhatikan bahwa untuk semua $n \ge 1$, berlaku pertidaksamaan:
   $$5 \le 5n$$
   Oleh karena itu, kita dapat melakukan substitusi batas atas:
   $$4n + 5 \le 4n + 5n = 9n, \quad \forall n \ge 1$$
3. **Langkah 3: Tetapkan Nilai Konstanta**
   Dari pertidaksamaan di atas, kita dapat memilih pasangan konstanta:
   $$c = 9 \quad \text{dan} \quad n_0 = 1$$
4. **Langkah 4: Tarik Kesimpulan Formal**
   Karena terbukti bahwa $4n + 5 \le 9n$ untuk semua $n \ge 1$, maka berdasarkan definisi formal Big-O:
   $$4n + 5 \in \mathcal{O}(n) \quad \text{(Terbukti)}$$
5. **Langkah 5: Analisis Batas Atas Lainnya (*Alternative Upper Bounds*)**
   - Apakah $4n + 5 \in \mathcal{O}(n^2)$ benar? **Ya, BENAR**, karena untuk $n \ge 1$, $4n + 5 \le 9n \le 9n^2$.
   - Apakah $4n + 5 \in \mathcal{O}(n^3)$ benar? **Ya, BENAR**.
   - Secara umum, jika $f(n) \in \mathcal{O}(g(n))$ dan $g(n) \in \mathcal{O}(h(n))$, maka $f(n) \in \mathcal{O}(h(n))$ (sifat transitif).
   - Namun demikian, $\mathcal{O}(n)$ adalah batas atas yang **paling ketat dan paling informatif (*tighter and more informative upper bound*)**.

---

### **8.3 Notasi Big-Omega ($\Omega$): Batas Bawah Asimtotik (Asymptotic Lower Bound)**

> [!info] Definisi Formal Notasi Big-Omega
> Himpunan fungsi $\Omega(g(n))$ didefinisikan sebagai:
> $$\Omega(g(n)) = \left\{ f(n) : \exists c > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le c \cdot g(n) \le f(n), \forall n \ge n_0 \right\}$$

![[analgor-asimtotik-definisi-grafik-big-omega-16.png]]
> **Gambar 3.16:** Definisi formal dan kurva geometris Notasi Big-Omega: kurva biaya algoritme $f(n)$ berada di atas kurva pembatas lantai $c \cdot g(n)$ untuk seluruh domain masukan setelah $n \ge n_0$.

**Penjelasan Semantik:**
- $f(n) = \Omega(g(n))$ atau $f(n) \in \Omega(g(n))$ menyatakan bahwa $f(n)$ bertumbuh **tidak lebih lambat** dibandingkan hasil kali konstanta $c$ dari $g(n)$ saat $n$ cukup besar.
- Intuisinya, kurva $f(n)$ selalu berada di atas atau sama dengan kurva lantai $c \cdot g(n)$ untuk semua $n \ge n_0$.
- Menjamin batas bawah (*lower bound*) dari kuantitas pekerjaan komputasi minimum yang tidak dapat dihindari.

### **8.4 Prosedur Pembuktian Batas Bawah: Studi Kasus $f(n) = 4n + 5 \in \Omega(n)$**

Buktikan secara formal bahwa fungsi $f(n) = 4n + 5$ berada di dalam kelas $\Omega(n)$.

![[analgor-asimtotik-pembuktian-grafik-big-omega-17.png]]
> **Gambar 3.17:** Prosedur pembuktian batas bawah $4n + 5 \in \Omega(n)$: pemilihan konstanta $c=4$ dan $n_0=1$, visualisasi garis $4n$ yang berada di bawah garis $4n+5$, serta telaah terhadap batas bawah sepele $\Omega(1)$.

#### **Prosedur Pembuktian 5 Langkah:**
1. **Langkah 1: Tulis Definisi Formal**
   $$f(n) \in \Omega(g(n)) \iff \exists c > 0, n_0 > 0 \text{ s.t. } 0 \le c \cdot g(n) \le f(n), \forall n \ge n_0$$
2. **Langkah 2: Cari Konstanta $c$ dan $n_0$**
   Pilih $g(n) = n$. Kita harus menemukan konstanta $c > 0$ dan $n_0 > 0$ sedemikian hingga:
   $$c \cdot n \le 4n + 5, \quad \forall n \ge n_0$$
   Sebuah pilihan yang intuitif adalah menetapkan $c = 4$ dan $n_0 = 1$.
   Untuk semua $n \ge 1$, perhatikan bahwa:
   $$4n \le 4n + 5 \quad (\text{karena } 5 \ge 0)$$
   Sehingga pertidaksamaan berlaku:
   $$0 \le 4n \le 4n + 5, \quad \forall n \ge 1$$
3. **Langkah 3: Tetapkan Nilai Konstanta**
   Konstanta yang valid:
   $$c = 4 \quad \text{dan} \quad n_0 = 1$$
4. **Langkah 4: Tarik Kesimpulan Formal**
   Karena $4n \le 4n + 5$ berlaku untuk semua $n \ge 1$, maka terbukti:
   $$4n + 5 \in \Omega(n) \quad \text{(Terbukti)}$$
5. **Langkah 5: Analisis Batas Bawah Lainnya (*Alternative Lower Bounds*)**
   - Apakah $4n + 5 \in \Omega(1)$ benar? **Ya, BENAR**, karena fungsi selalu bernilai positif konstan $\ge 0$.
   - Namun, $\Omega(1)$ adalah batas bawah yang sepele (*trivial bound*). Batas bawah $\Omega(n)$ jauh lebih informatif karena merefleksikan laju pertumbuhan aktual algoritme yang bertambah linier terhadap $n$.

---

### **8.5 Notasi Big-Theta ($\Theta$): Batas Ketat Asimtotik (Asymptotically Tight Bound)**

> [!info] Definisi Formal Notasi Big-Theta
> Himpunan fungsi $\Theta(g(n))$ didefinisikan sebagai:
> $$\Theta(g(n)) = \left\{ f(n) : \exists c_1 > 0, c_2 > 0, n_0 > 0 \text{ sedemikian hingga } 0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n), \forall n \ge n_0 \right\}$$

![[analgor-asimtotik-definisi-grafik-big-theta-18.png]]
> **Gambar 3.18:** Definisi formal dan visualisasi kurva Notasi Big-Theta: kurva fungsi $f(n)$ terapit ketat (*sandwiched*) di antara kurva batas bawah $c_1 \cdot g(n)$ dan kurva batas atas $c_2 \cdot g(n)$ untuk $n \ge n_0$.

**Penjelasan Semantik:**
- $f(n) \in \Theta(g(n))$ menyatakan bahwa $f(n)$ dibatasi secara ketat dari bawah oleh $c_1 \cdot g(n)$ dan dari atas oleh $c_2 \cdot g(n)$.
- Ini berarti $f(n)$ dan $g(n)$ bertumbuh pada **laju yang sama persis (*grow at the same rate*)**, modulo faktor pengali konstanta.
- Notasi $\Theta$ memberikan informasi paling lengkap dan paling presisi mengenai perilaku asimtotik suatu algoritme.

> [!important] Teorema Fundamental Ekuivalensi Big-Theta
> Suatu fungsi $f(n)$ berada pada kelas $\Theta(g(n))$ jika dan hanya jika fungsi tersebut sekaligus berada pada kelas $\mathcal{O}(g(n))$ dan $\Omega(g(n))$:
> $$f(n) = \Theta(g(n)) \iff f(n) = \mathcal{O}(g(n)) \;\land\; f(n) = \Omega(g(n))$$

### **8.6 Prosedur Pembuktian Batas Ketat: Studi Kasus $f(n) = 4n + 5 \in \Theta(n)$**

Buktikan secara formal bahwa fungsi $f(n) = 4n + 5$ berada di dalam kelas $\Theta(n)$.

![[analgor-asimtotik-pembuktian-grafik-big-theta-19.png]]
> **Gambar 3.19:** Prosedur pembuktian batas ketat $4n + 5 \in \Theta(n)$: penggabungan batas atas $c_2=9$ dan batas bawah $c_1=4$ dengan $n_0=1$, kurva jepitan linear, dan verifikasi numerik pada $n=1$.

#### **Prosedur Pembuktian 5 Langkah:**
1. **Langkah 1: Tulis Definisi Formal**
   $$f(n) \in \Theta(g(n)) \iff \exists c_1 > 0, c_2 > 0, n_0 > 0 \text{ s.t. } 0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n), \forall n \ge n_0$$
2. **Langkah 2: Integrasikan Hasil Pembuktian Sebelumnya**
   Dari pembuktian Big-O pada Subbab 8.2:
   $$4n + 5 \le 9n, \quad \forall n \ge 1 \quad (c_2 = 9)$$
   Dari pembuktian Big-Omega pada Subbab 8.4:
   $$4n \le 4n + 5, \quad \forall n \ge 1 \quad (c_1 = 4)$$
3. **Langkah 3: Gabungkan Kedua Pertidaksamaan**
   Dengan menggabungkan batas bawah dan batas atas untuk semua $n \ge 1$:
   $$4n \le 4n + 5 \le 9n, \quad \forall n \ge 1$$
4. **Langkah 4: Tetapkan Nilai Konstanta dan Verifikasi**
   Pilih konstanta:
   $$c_1 = 4, \quad c_2 = 9, \quad n_0 = 1$$
   Lakukan verifikasi numerik pada titik batas $n = 1$:
   $$c_1(1) = 4(1) = 4$$
   $$f(1) = 4(1) + 5 = 9$$
   $$c_2(1) = 9(1) = 9$$
   Pertidaksamaan $4 \le 9 \le 9$ terpenuhi secara sah.
5. **Langkah 5: Kesimpulan Formal**
   Karena terdapat konstanta positif $c_1 = 4$, $c_2 = 9$, dan $n_0 = 1$, maka terbukti:
   $$4n + 5 \in \Theta(n) \quad \text{(Terbukti)}$$

---

### Kuis Interaktif Subbab 8: Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-08.html]]

---

## **9. Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa**

Untuk menguji penguasaan konsep notasi asimtotik dalam skenario industri nyata, tinjau studi kasus rekayasa sistem informasi akademik berikut:

### **9.1 Deskripsi Masalah & Analisis Kebutuhan Pemangku Kepentingan (Stakeholders)**

Sebuah sistem akademik memproses pengajuan Kartu Rencana Studi (KRS) mahasiswa. Tim pengembang perangkat lunak ingin memproyeksikan bagaimana waktu pemrosesan bertambah ketika jumlah mata kuliah yang diproses ($n$) semakin banyak. Dari analisis profil eksekusi program diperoleh model fungsi operasi:

$$T(n) = 2n^2 + 3n + 7$$

di mana $T(n)$ menyatakan banyaknya instruksi dasar yang dieksekusi sistem.

![[analgor-asimtotik-studi-kasus-krs-mahasiswa-20.png]]
> **Gambar 3.20:** Studi kasus sistem pemrosesan KRS mahasiswa ($T(n) = 2n^2 + 3n + 7$): pemetaan kebutuhan informasi komputasi bagi Manajer Infrastruktur, Tim Pengembang, dan Chief Technology Officer (CTO).

#### **Analisis Kebutuhan Informasi Berdasarkan Peran:**
1. **Pertanyaan 1 (Manajer Infrastruktur):**
   - *"Saya harus memastikan server memiliki kapasitas yang cukup. Seberapa besar pertumbuhan jumlah operasi yang paling perlu saya antisipasi?"*
   - **Informasi yang Dibutuhkan:** **Upper Bound ($\mathcal{O}$)**.
   - **Justifikasi Teknis:** Manajer infrastruktur bertanggung jawab terhadap *system availability* dan pencegahan *server crash*. Ia wajib mengetahui skenario terburuk batas atas beban operasi (*peak workload provisioning*) agar kapasitas CPU dan RAM yang disewa mencukupi saat terjadi lonjakan akses bersamaan.
2. **Pertanyaan 2 (Tim Pengembang):**
   - *"Saya ingin mengetahui apakah pekerjaan sistem bisa menjadi jauh lebih kecil ketika $n$ membesar. Berapa minimal orde pertumbuhan yang tetap harus dilakukan?"*
   - **Informasi yang Dibutuhkan:** **Lower Bound ($\Omega$)**.
   - **Justifikasi Teknis:** Pengembang perlu memahami batas bawah teoritis beban kerja intrinsik yang tidak dapat dihindari. Batas ini memberi tahu apakah optimasi kode masih memungkinkan atau apakah algoritme telah mencapai batas lantai komputasi esensialnya.
3. **Pertanyaan 3 (Chief Technology Officer / CTO):**
   - *"Saya tidak hanya ingin tahu batas atas atau batas bawah. Saya ingin tahu sebenarnya pertumbuhan algoritme ini berada pada orde apa ketika $n$ semakin besar."*
   - **Informasi yang Dibutuhkan:** **Tight Bound ($\Theta$)** / Batas Ketat.
   - **Justifikasi Teknis:** Pimpinan eksekutif teknologi membutuhkan kepastian laju pertumbuhan eksak dari sistem secara menyeluruh untuk perencanaan arsitektur jangka panjang dan estimasi biaya infrastruktur komputasi awan (*cloud infrastructure budgeting*).

---

### **9.2 Pembuktian Formal Batas Atas: $T(n) = 2n^2 + 3n + 7 \in \mathcal{O}(n^2)$**

Buktikan secara matematis bahwa $T(n) = 2n^2 + 3n + 7 \in \mathcal{O}(n^2)$.

![[analgor-asimtotik-bukti-krs-big-o-21.png]]
> **Gambar 3.21:** Prosedur pembuktian formal Big-O untuk sistem KRS $T(n) = 2n^2 + 3n + 7 \le 12n^2$ dengan pemilihan konstanta $c=12$ dan $n_0=1$.

#### **Langkah-Langkah Pembuktian:**
1. **Definisi Big-O:**
   Tunjukkan bahwa terdapat konstanta $c > 0$ dan $n_0 > 0$ sedemikian hingga:
   $$T(n) \le c \cdot n^2, \quad \forall n \ge n_0$$
2. **Gunakan Pertidaksamaan Suku Dominan:**
   Untuk setiap bilangan bulat $n \ge 1$, berlaku pertidaksamaan:
   $$n \le n^2 \quad \text{dan} \quad 1 \le n^2$$
3. **Estimasi Batas Atas $T(n)$:**
   Dengan mengalikan pertidaksamaan di atas dengan koefisien masing-masing suku:
   $$3n \le 3n^2 \quad \text{dan} \quad 7 \le 7n^2, \quad \forall n \ge 1$$
   Substitusikan ke dalam $T(n)$:
   $$T(n) = 2n^2 + 3n + 7 \le 2n^2 + 3n^2 + 7n^2 = 12n^2, \quad \forall n \ge 1$$
4. **Pilih Konstanta:**
   Pilih nilai konstanta:
   $$c = 12 \quad \text{dan} \quad n_0 = 1$$
5. **Kesimpulan:**
   Karena $T(n) \le 12n^2$ untuk semua $n \ge 1$, maka terbukti secara sah:
   $$T(n) \in \mathcal{O}(n^2) \quad \text{(Terbukti)}$$

---

### **9.3 Pembuktian Formal Batas Bawah: $T(n) = 2n^2 + 3n + 7 \in \Omega(n^2)$**

Buktikan secara matematis bahwa $T(n) = 2n^2 + 3n + 7 \in \Omega(n^2)$.

![[analgor-asimtotik-bukti-krs-big-omega-22.png]]
> **Gambar 3.22:** Prosedur pembuktian formal Big-Omega untuk sistem KRS $T(n) = 2n^2 + 3n + 7 \ge 2n^2$ dengan pemilihan konstanta $c=2$ dan $n_0=1$.

#### **Langkah-Langkah Pembuktian:**
1. **Definisi Big-Omega:**
   Tunjukkan bahwa terdapat konstanta $c > 0$ dan $n_0 > 0$ sedemikian hingga:
   $$T(n) \ge c \cdot n^2, \quad \forall n \ge n_0$$
2. **Analisis Suku Tambahan:**
   Tuliskan bentuk lengkap $T(n)$:
   $$T(n) = 2n^2 + (3n + 7)$$
   Untuk semua $n \ge 1$, suku tambahan bernilai positif:
   $$3n + 7 \ge 0$$
3. **Estimasi Batas Bawah $T(n)$:**
   Karena kita menambahkan bilangan positif ke $2n^2$, maka:
   $$T(n) = 2n^2 + 3n + 7 \ge 2n^2, \quad \forall n \ge 1$$
4. **Pilih Konstanta:**
   Pilih nilai konstanta:
   $$c = 2 \quad \text{dan} \quad n_0 = 1$$
5. **Kesimpulan:**
   Karena $T(n) \ge 2n^2$ untuk semua $n \ge 1$, maka terbukti secara sah:
   $$T(n) \in \Omega(n^2) \quad \text{(Terbukti)}$$

---

### **9.4 Pembuktian Formal Batas Ketat: $T(n) = 2n^2 + 3n + 7 \in \Theta(n^2)$**

Buktikan secara matematis bahwa $T(n) = 2n^2 + 3n + 7 \in \Theta(n^2)$.

![[analgor-asimtotik-bukti-krs-big-theta-23.png]]
> **Gambar 3.23:** Prosedur pembuktian formal Big-Theta untuk sistem KRS dengan menggabungkan batas bawah $c_1=2$ dan batas atas $c_2=12$, menghasilkan pertidaksamaan apit $2n^2 \le T(n) \le 12n^2$.

#### **Langkah-Langkah Pembuktian:**
1. **Definisi Big-Theta:**
   Tunjukkan bahwa terdapat konstanta $c_1 > 0, c_2 > 0$ dan $n_0 > 0$ sedemikian hingga:
   $$c_1 n^2 \le T(n) \le c_2 n^2, \quad \forall n \ge n_0$$
2. **Integrasikan Batas Atas dan Batas Bawah:**
   - Dari pembuktian Subbab 9.2: $T(n) \le 12n^2$ untuk semua $n \ge 1$.
   - Dari pembuktian Subbab 9.3: $T(n) \ge 2n^2$ untuk semua $n \ge 1$.
3. **Gabungkan Kedua Batas:**
   Untuk setiap $n \ge 1$, kita peroleh pertidaksamaan jepit ganda:
   $$2n^2 \le 2n^2 + 3n + 7 \le 12n^2$$
4. **Pilih Konstanta:**
   Pilih nilai konstanta:
   $$c_1 = 2, \quad c_2 = 12, \quad n_0 = 1$$
5. **Verifikasi dan Kesimpulan:**
   Kedua sisi batas terpenuhi secara konsisten untuk seluruh domain $n \ge 1$. Maka terbukti secara formal:
   $$T(n) \in \Theta(n^2) \quad \text{(Terbukti)}$$

---

### **9.5 Evaluasi Kritis Batas Longgar: Apakah $T(n) \in \mathcal{O}(n^3)$ Benar?**

Tinjau pertanyaan 5 pada latihan slide: *"Jika CTO hanya diberi informasi bahwa $T(n) \in \mathcal{O}(n^3)$, apakah informasi tersebut benar? Apakah cukup informatif? Jelaskan secara komprehensif!"*

![[analgor-asimtotik-analisis-batas-longgar-on3-24.png]]
> **Gambar 3.24:** Analisis batas atas longgar $T(n) \in \mathcal{O}(n^3)$ vs batas ketat $\Theta(n^2)$: kurva kubik $n^3$ melesat jauh di atas kurva kuadratik $n^2$, membuktikan bahwa $\mathcal{O}(n^3)$ benar secara matematis namun menyesatkan secara rekayasa.

#### **1. Pembuktian Kebenaran Matematis:**
Fungsi kubik bertumbuh jauh lebih cepat dibanding fungsi kuadratik. Untuk semua $n \ge 1$, berlaku relasi:
$$n^2 \le n^3, \quad n \le n^3, \quad \text{dan} \quad 1 \le n^3$$
Sehingga:
$$T(n) = 2n^2 + 3n + 7 \le 2n^3 + 3n^3 + 7n^3 = 12n^3, \quad \forall n \ge 1$$
Dengan memilih $c = 12$ dan $n_0 = 1$, pertidaksamaan $T(n) \le c \cdot n^3$ terpenuhi untuk semua $n \ge n_0$.
**Kesimpulan Pertama:** Pernyataan bahwa $T(n) \in \mathcal{O}(n^3)$ adalah **BENAR secara formal matematis**.

#### **2. Evaluasi Daya Informatif (*Informativeness*):**
Meskipun benar secara formal, informasi ini **SANGAT TIDAK CUKUP INFORMATIF** (terlalu longgar / *loose upper bound*):
- Menyatakan bahwa algoritme kuadratik berada dalam $\mathcal{O}(n^3)$ sama halnya dengan mengatakan: *"Waktu tempuh perjalanan ke kampus tidak lebih dari 10 jam"*. Pernyataan tersebut tidak salah secara fakta, namun tidak memiliki nilai praktis untuk pengambilan keputusan rekayasa.
- Batas kubik melebih-lebihkan beban kerja sistem. Jika manajer infrastruktur membeli kapasitas server berdasarkan estimasi $\mathcal{O}(n^3)$, perusahaan akan membuang anggaran secara masif untuk kapasitas yang tidak pernah dibutuhkan.
- Kita memiliki batas atas yang jauh lebih ketat, yaitu $T(n) \in \mathcal{O}(n^2)$, dan deskripsi paling akurat adalah batas ketat **$T(n) \in \Theta(n^2)$**.

> [!important] Pesan Pedagogis Kritis mengenai Big-O
> 1. $\mathcal{O}(n^3)$ tidak salah secara definisi, tetapi **terlalu longgar (*too loose*)**.
> 2. $\Theta(n^2)$ adalah notasi paling tepat dan jujur untuk mendeskripsikan laju pertumbuhan algoritme.
> 3. **Big-O hanya menyatakan batas atas (*upper bound*), bukan "kompleksitas sebenarnya" dari algoritme.** Suatu fungsi tunggal memiliki tak hingga banyaknya batas atas Big-O yang sah ($\mathcal{O}(n^2), \mathcal{O}(n^3), \mathcal{O}(n^4), \mathcal{O}(2^n)$), namun hanya memiliki satu kelas ekuivalensi Big-Theta ($\Theta(n^2)$) yang sejati.

---

### Kuis Interaktif Subbab 9: Latihan Terapan & Studi Kasus: Sistem Pengajuan KRS Mahasiswa

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 9** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p03-quiz-subbab-09.html]]

---

## **10. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul perkuliahan **Pertemuan 3: Notasi Asimtotik** ini bertujuan membekali mahasiswa dengan metodologi matematis formal dalam menganalisis dan memprediksi laju konsumsi sumber daya komputasi algoritme secara bebas mesin (*machine-independent*). Ruang lingkup bahasan mencakup pemilahan dimensi efisiensi waktu vs ruang, penetapan ukuran masukan ($n$) dan operasi dasar pada berbagai struktur data, dekonstruksi variabilitas masukan melalui skenario *Best, Average, dan Worst Case*, perhitungan analitis fungsi eksak $f(n)$ berbasis eksekusi baris per baris, isolasi suku dominan melalui aturan reduksi asimtotik, hierarki pertumbuhan enam fungsi standar, hingga formalisasi definisi dan prosedur pembuktian tiga notasi asimtotik utama ($\mathcal{O}, \Omega, \Theta$) beserta evaluasi informatif batas longgar.

### **Ringkasan per Subbab**

#### **1. Pengukuran Efisiensi Sumber Daya: Waktu vs Ruang**
Efisiensi algoritme diukur melalui dua pilar fisik: Efisiensi Waktu (kuantitas operasi dasar yang dieksekusi) dan Efisiensi Ruang (alokasi memori dinamis dan struktur data bantu). Analisis modern memprioritaskan efisiensi waktu karena waktu pemrosesan adalah sumber daya yang tak dapat diperbarui, sedangkan kapasitas memori dapat diekspansi dengan biaya relatif rendah.

#### **2. Ukuran Masalah ($n$) dan Identifikasi Operasi Dasar**
Ukuran masalah $n$ didefinisikan secara kontekstual sesuai domain data (jumlah elemen larik, dimensi matriks $n \times n$, atau jumlah simpul/sisi graf). Operasi dasar adalah instruksi primitif di dalam gelung terdalam yang paling sering diulang dan mencerminkan proses komputasi inti, yang frekuensinya dihitung untuk membentuk fungsi biaya $f(n)$.

#### **3. Analisis Skenario Kasus Masukan (Best, Average, Worst Case)**
Untuk ukuran masukan $n$ yang sama, konfigurasi data yang berbeda dapat menghasilkan jalur eksekusi yang berbeda. Analisis kasus masukan memetakan Kasus Terbaik (beban kerja paling sedikit), Kasus Rata-rata (ekspektasi matematis beban kerja di bawah asumsi distribusi probabilitas masukan), dan Kasus Terburuk (beban kerja maksimum yang mungkin dihadapi). Kasus-kasus ini mendeskripsikan skenario masukan, bukan notasi batas asimtotik.

#### **4. Kalkulasi Fungsi Biaya Eksak $f(n)$ Berbasis Eksekusi Baris demi Baris**
Penghitungan instruksi primitif (assignment, akses memori, perbandingan, increment) dijumlahkan secara aljabar baris demi baris. Pada algoritme nilai maksimum, beban komputasi berkisar antara $f_{\text{best}}(n) = 4n$ hingga $f_{\text{worst}}(n) = 6n - 2$. Pada algoritme pencarian kondisional elemen $< x$, biaya komputasi dimodelkan sebagai $f(n) = 3n + T + 5$, di mana variasi parameter kondisi terpenuhi $T$ menghasilkan $3n+5$ (Best Case), $3.5n+5$ (Average Case), dan $4n+5$ (Worst Case).

#### **5. Landasan Analisis Asimtotik: Biaya Eksak Menuju Laju Pertumbuhan**
Analisis asimtotik meneliti perilaku konsumsi sumber daya saat $n \to \infty$. Melalui pembuktian titik silang $f(n) = 100n + 100$ vs $g(n) = n^2 + 10$ pada $n=100$, terbukti bahwa laju pertumbuhan fungsi jauh lebih menentukan kinerja dibanding konstanta pengali eksak. Reduksi aljabar dilakukan dengan mempertahankan suku dengan laju pertumbuhan tertinggi dan mengabaikan koefisien pengali konstan.

#### **6. Hierarki Laju Pertumbuhan Enam Kelas Fungsi Populer**
Enam kelas fungsi komputasi membentuk rantai dominasi: $\log n < \log_2 n < n < n \log_2 n < n^2 < n^3 < 2^n$. Pada nilai masukan besar ($n=1024$), fungsi logaritmik hanya membutuhkan 10 operasi sementara fungsi eksponensial meledak hingga $1.79 \times 10^{308}$ operasi, menegaskan prinsip bahwa fungsi berorde lebih tinggi pasti menundukkan fungsi berorde lebih rendah.

#### **7. Konseptualisasi Batas Asimtotik**
Mengetahui Worst Case belum menuntaskan analisis; analis membutuhkan batas formal untuk mengekspresikan penaksiran nilai tersebut. Notasi $\mathcal{O}$ menyediakan jaminan plafon batas atas (*upper bound*), $\Omega$ menyediakan jaminan batas bawah (*lower bound*), dan $\Theta$ mencerminkan laju pertumbuhan eksak (*tight bound*). Notasi ini mencirikan pertumbuhan fungsi, bukan nama skenario kasus.

#### **8. Dekonstruksi Formal dan Prosedur Pembuktian Tiga Notasi Asimtotik**
Tiga notasi asimtotik didefinisikan secara ketat melalui kuantor logika: $\mathcal{O}(g(n))$ mensyaratkan $0 \le f(n) \le c \cdot g(n)$, $\Omega(g(n))$ mensyaratkan $0 \le c \cdot g(n) \le f(n)$, dan $\Theta(g(n))$ mensyaratkan $0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n)$ untuk seluruh $n \ge n_0$. Pembuktian fungsi linier $f(n) = 4n + 5$ menghasilkan $c=9, n_0=1$ untuk $\mathcal{O}(n)$, $c=4, n_0=1$ untuk $\Omega(n)$, serta penggabungan keduanya untuk membuktikan $4n+5 \in \Theta(n)$.

#### **9. Latihan Terapan & Studi Kasus Sistem KRS Mahasiswa**
Model komputasi pengajuan KRS $T(n) = 2n^2 + 3n + 7$ memetakan kebutuhan Manajer Infrastruktur ($\mathcal{O}$ untuk antisipasi lonjakan server), Tim Pengembang ($\Omega$ untuk beban minimum), dan CTO ($\Theta$ untuk arsitektur jangka panjang). Terbukti secara formal $T(n) \in \mathcal{O}(n^2)$, $\Omega(n^2)$, dan $\Theta(n^2)$ dengan $c_1=2, c_2=12, n_0=1$. Pernyataan $T(n) \in \mathcal{O}(n^3)$ terbukti benar secara matematis namun dinilai tidak informatif dan berisiko menyesatkan perencanaan rekayasa.

---

### **Poin Kunci**

> [!important] Poin Kunci & Formula Wajib Diingat
> 1. **Dua Dimensi Efisiensi:** Efisiensi Waktu (*Time*) mengukur banyaknya operasi komputasi; Efisiensi Ruang (*Space*) mengukur kebutuhan memori RAM. Waktu menjadi fokus utama karena tidak tergantikan.
> 2. **Variabilitas Masukan:** Untuk ukuran $n$ yang sama, konfigurasi data menentukan jalur eksekusi:
>    - *Best Case:* Beban kerja paling sedikit ($T_{\text{best}} = 1$ pada Linear Search).
>    - *Average Case:* Ekspektasi matematis probabilitas ($T_{\text{avg}} = \frac{n+1}{2}$ pada Linear Search).
>    - *Worst Case:* Beban kerja paling banyak ($T_{\text{worst}} = n$ pada Linear Search).
> 3. **Dominasi Asimtotik:** Pada ukuran $n \to \infty$, suku pertumbuhan tercepat menundukkan suku berorde rendah dan konstanta pengali. Suku dominan dari $a n^k + b n^{k-1} + \dots + c$ adalah $n^k$.
> 4. **Hierarki Enam Fungsi Baku:**
>    $$\log_2 n < n < n \log_2 n < n^2 < n^3 < 2^n$$
> 5. **Definisi Formal Notasi Big-O (Batas Atas):**
>    $$\mathcal{O}(g(n)) = \{ f(n) : \exists c > 0, n_0 > 0 \text{ s.t. } 0 \le f(n) \le c \cdot g(n), \forall n \ge n_0 \}$$
> 6. **Definisi Formal Notasi Big-Omega (Batas Bawah):**
>    $$\Omega(g(n)) = \{ f(n) : \exists c > 0, n_0 > 0 \text{ s.t. } 0 \le c \cdot g(n) \le f(n), \forall n \ge n_0 \}$$
> 7. **Definisi Formal Notasi Big-Theta (Batas Ketat):**
>    $$\Theta(g(n)) = \{ f(n) : \exists c_1 > 0, c_2 > 0, n_0 > 0 \text{ s.t. } 0 \le c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n), \forall n \ge n_0 \}$$
> 8. **Teorema Ekuivalensi Big-Theta:**
>    $$f(n) = \Theta(g(n)) \iff f(n) = \mathcal{O}(g(n)) \land f(n) = \Omega(g(n))$$
> 9. **Pemisahan Konseptual Skenario vs Batas:** *Best/Average/Worst Case* adalah kondisi data masukan; $\mathcal{O}/\Omega/\Theta$ adalah batas matematika laju pertumbuhan. Big-O bukan sinonim dari Worst Case.

---

### **Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Tiga Notasi Asimtotik Utama**

| Dimensi Karakteristik | Notasi Big-O ($\mathcal{O}$) | Notasi Big-Omega ($\Omega$) | Notasi Big-Theta ($\Theta$) |
| :--- | :--- | :--- | :--- |
| **Definisi Matematis** | $f(n) \le c \cdot g(n), \forall n \ge n_0$ | $f(n) \ge c \cdot g(n), \forall n \ge n_0$ | $c_1 \cdot g(n) \le f(n) \le c_2 \cdot g(n), \forall n \ge n_0$ |
| **Klasifikasi Batas** | **Batas Atas (*Upper Bound*)** | **Batas Bawah (*Lower Bound*)** | **Batas Ketat (*Tight Bound*)** |
| **Pertanyaan Intuitif** | *"Berapa laju paling cepatnya?"* | *"Berapa laju paling lambatnya?"* | *"Berapa laju sebenarnya?"* |
| **Sifat Jaminan** | Menjamin batas maksimum plafon | Menjamin beban kerja minimum lantai | Menjamin orde pertumbuhan eksak |
| **Kebutuhan Stakeholder** | Manajer Infrastruktur / SysAdmin | Tim Pengembang / Peneliti Algoritme | Chief Technology Officer (CTO) |
| **Toleransi Batas Longgar** | Menoleransi batas longgar ($\mathcal{O}(n^3)$ untuk $n^2$) | Menoleransi batas sepele ($\Omega(1)$ untuk $n^2$) | Tidak menoleransi ketidakakuratan orde |
| **Kekuatan Informasi** | Parsial (hanya plafon atas) | Parsial (hanya lantai bawah) | **Maksimal (mengapit fungsi dari dua sisi)** |

#### **Tabel 2: Perbandingan Tiga Skenario Kasus Masukan (*Case Analysis*)**

| Skenario Kasus | Definisi Konseptual | Kondisi Data Masukan | Contoh pada Linear Search | Contoh pada Program Maksimum |
| :--- | :--- | :--- | :--- | :--- |
| **Kasus Terbaik (*Best Case*)** | Masukan berukuran $n$ yang membutuhkan operasi komputasi paling minimal. | Kunci pencarian berada di posisi pertama; atau kondisi percabangan selalu bernilai false. | Target di indeks 1: $T_{\text{best}}(n) = 1$ | Data terurut turun: $f_{\text{best}}(n) = 4n$ |
| **Kasus Rata-rata (*Average Case*)** | Ekspektasi matematis beban kerja komputasi di bawah distribusi probabilitas masukan. | Kunci pencarian berpeluang seragam muncul di sembarang indeks $1 \dots n$. | Target acak seragam: $T_{\text{avg}}(n) = \frac{n+1}{2}$ | Sebagian kondisi terpenuhi: $f_{\text{avg}}(n) = 3.5n + 5$ |
| **Kasus Terburuk (*Worst Case*)** | Masukan berukuran $n$ yang memaksa algoritme mengeksekusi operasi maksimum. | Kunci pencarian di posisi terakhir atau tidak ada sama sekali; percabangan selalu true. | Target di akhir / tidak ada: $T_{\text{worst}}(n) = n$ | Data terurut naik: $f_{\text{worst}}(n) = 6n - 2$ |

---

### **Kesimpulan Bab**
Setelah menelaah modul Pertemuan 3 ini, pembaca diharapkan mampu melepaskan ketergantungan pada pengukuran waktu fisik berbasis stopwatch dan beralih sepenuhnya ke penalaran asimtotik analitis. Pembaca wajib menguasai keterampilan mengidentifikasi operasi dasar, menghitung biaya eksak baris per baris $f(n)$, membedakan secara tegas antara skenario masukan (*Best, Average, Worst Case*) dengan notasi batas asimtotik ($\mathcal{O}, \Omega, \Theta$), menyusun pembuktian formal berbasis kuantor konstanta $c$ dan $n_0$, serta menolak batas atas yang terlalu longgar demi menghasilkan evaluasi rekayasa perangkat lunak yang presisi dan akuntabel.

---

## **11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep hierarkis berikut merangkum seluruh sintesis arsitektural dan landasan matematika dari **Pertemuan 3: Notasi Asimtotik**, memetakan relasi antara pengukuran efisiensi sumber daya, dekonstruksi kasus masukan, kalkulasi biaya baris per baris, hukum laju pertumbuhan, hierarki fungsi, formulasi tiga notasi batas asimtotik, hingga pemecahan studi kasus sistem informasi akademik:

```mermaid
flowchart TD
    Root["<b>Kuliah 3: Asymptotic Notation (Notasi Asimtotik)</b>"]

    %% Branch 1: Pengukuran Efisiensi Sumber Daya
    Root --> B1["<b>1. Pengukuran Efisiensi Sumber Daya</b>"]
    B1 --> B1_1["<b>Dua Dimensi Efisiensi Komputasi</b><br/>- Time: Beban kerja operasi dasar<br/>- Space: Kebutuhan memori RAM & struktur data bantu"]
    B1 --> B1_2["<b>Fokus Utama pada Waktu (Time)</b><br/>Waktu adalah sumber daya tak tergantikan,<br/>sedangkan kapasitas RAM dapat diekspansi murah"]

    %% Branch 2: Ukuran Masalah & Operasi Dasar
    Root --> B2["<b>2. Ukuran Masalah (n) & Operasi Dasar</b>"]
    B2 --> B2_1["<b>Makna Kontekstual Input Size n</b><br/>- List: Jumlah elemen n<br/>- Matriks: Dimensi n &times; n<br/>- Graf: Jumlah simpul |V| & sisi |E|"]
    B2 --> B2_2["<b>Operasi Dasar (Basic Operation)</b><br/>Instruksi pada innermost loop paling sering diulang:<br/>Perbandingan, perkalian skalar, traversal edge"]
    B2 --> B2_3["<b>Pipeline Metodologi Analisis</b><br/>Problem &rarr; Tentukan n &rarr; Pilih Basic Op &rarr; Hitung Frekuensi &rarr; f(n)"]

    %% Branch 3: Taksonomi Analisis Kasus Masukan
    Root --> B3["<b>3. Analisis Skenario Kasus Masukan</b>"]
    B3 --> B3_1["<b>Urgensi Case Analysis</b><br/>Ukuran n yang sama dapat menghasilkan beban berbeda<br/>akibat percabangan if dan terminasi dini"]
    B3 --> B3_2["<b>Analogi Perjalanan Kampus</b><br/>- Best: Jalan kosong (15 menit)<br/>- Average: Arus normal (30 menit)<br/>- Worst: Macet parah (60 menit)"]
    B3 --> B3_3["<b>Studi Kasus Linear Search</b><br/>- Best Case: Target di awal &rarr; T_best = 1<br/>- Average Case: Peluang seragam &rarr; T_avg = (n+1)/2<br/>- Worst Case: Target di akhir/tidak ada &rarr; T_worst = n"]
    B3 --> B3_4["<b>Distingsi Skenario vs Batas</b><br/>Best/Avg/Worst adalah skenario data masukan,<br/>BUKAN sinonim dari notasi batas O, Omega, Theta"]

    %% Branch 4: Kalkulasi Biaya Eksak f(n)
    Root --> B4["<b>4. Kalkulasi Fungsi Biaya Eksak f(n)</b>"]
    B4 --> B4_1["<b>Standarisasi Biaya Instruksi Primitif</b><br/>Assignment (1), Akses array (1), Perbandingan (1),<br/>Increment (1), Aritmetika dasar (1)"]
    B4 --> B4_2["<b>Studi Kasus 1: Nilai Maksimum Array</b><br/>Loop n-1 kali, kondisi dicek n kali:<br/>- Best Case (turun ketat): f_best(n) = 4n<br/>- Worst Case (naik ketat): f_worst(n) = 6n - 2"]
    B4 --> B4_3["<b>Studi Kasus 2: Cari Nilai < x</b><br/>Akumulasi: f(n) = 3n + T + 5<br/>- Best (T=0): 3n + 5 &nbsp;|&nbsp; Avg (T=n/2): 3.5n + 5 &nbsp;|&nbsp; Worst (T=n): 4n + 5"]

    %% Branch 5: Landasan Laju Pertumbuhan
    Root --> B5["<b>5. Laju Pertumbuhan & Teorema Dominasi</b>"]
    B5 --> B5_1["<b>Transisi Biaya Menuju Laju</b><br/>Exact cost (6n+4) &rarr; Growth behavior (n) &rarr; Notasi O(n)<br/>Konstanta +4 diabaikan saat n besar"]
    B5 --> B5_2["<b>Titik Silang (Crossover Point)</b><br/>100n + 100 vs n^2 + 10: Kuadratik menyalip pada n &ge; 100<br/>Laju pertumbuhan menentukan efisiensi saat n &rarr; &infin;"]
    B5 --> B5_3["<b>Aturan Reduksi Asimtotik</b><br/>1. Pertahankan suku laju tercepat (suku dominan)<br/>2. Abaikan konstanta pengali skalar"]

    %% Branch 6: Hierarki Enam Kelas Fungsi
    Root --> B6["<b>6. Hierarki Enam Kelas Fungsi Standar</b>"]
    B6 --> B6_1["<b>Rantai Dominasi Laju Pertumbuhan</b><br/>log n < log2 n < n < n log2 n < n^2 < n^3 < 2^n<br/>Logaritmik paling lambat &rarr; Eksponensial meledak katastropik"]
    B6 --> B6_2["<b>Ledakan Komputasi pada n = 1024</b><br/>log2(1024) = 10 &nbsp;|&nbsp; 1024^2 = 1.05 juta<br/>2^1024 = 1.79 &times; 10^308 (melampaui atom di alam semesta)"]

    %% Branch 7: Tiga Notasi Asimtotik Utama
    Root --> B7["<b>7. Tiga Notasi Asimtotik Utama</b>"]
    B7 --> B7_1["<b>Notasi Big-O (Batas Atas)</b><br/>0 &le; f(n) &le; c &times; g(n), untuk n &ge; n_0<br/>Bukti 4n+5 in O(n): c = 9, n_0 = 1 (4n+5 &le; 9n)"]
    B7 --> B7_2["<b>Notasi Big-Omega (Batas Bawah)</b><br/>0 &le; c &times; g(n) &le; f(n), untuk n &ge; n_0<br/>Bukti 4n+5 in Omega(n): c = 4, n_0 = 1 (4n &le; 4n+5)"]
    B7 --> B7_3["<b>Notasi Big-Theta (Batas Ketat)</b><br/>c1 &times; g(n) &le; f(n) &le; c2 &times; g(n), untuk n &ge; n_0<br/>Teorema: f(n) = &Theta;(g(n)) &hArr; f(n) = O(g(n)) &and; f(n) = &Omega;(g(n))"]

    %% Branch 8: Latihan Terapan & Studi Kasus KRS
    Root --> B8["<b>8. Studi Kasus Sistem KRS Mahasiswa</b>"]
    B8 --> B8_1["<b>Analisis Kebutuhan Stakeholder T(n) = 2n^2 + 3n + 7</b><br/>- Manajer Infra: Upper bound O(n^2) antisipasi lonjakan<br/>- Tim Dev: Lower bound Omega(n^2) beban kerja minimum<br/>- CTO: Tight bound Theta(n^2) estimasi arsitektur eksak"]
    B8 --> B8_2["<b>Pembuktian Formal KRS</b><br/>- Big-O: 2n^2 + 3n + 7 &le; 12n^2 &rarr; c=12, n_0=1<br/>- Big-Omega: 2n^2 + 3n + 7 &ge; 2n^2 &rarr; c=2, n_0=1<br/>- Big-Theta: 2n^2 &le; T(n) &le; 12n^2 &rarr; c1=2, c2=12, n_0=1"]
    B8 --> B8_3["<b>Kritik Batas Longgar T(n) in O(n^3)</b><br/>Secara matematis BENAR, tetapi TIDAK INFORMATIF<br/>Big-O hanya batas atas plafon, bukan kompleksitas eksak"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
    style B6 fill:#f0fdfa,stroke:#0891b2,stroke-width:2px
    style B7 fill:#eef2ff,stroke:#4f46e5,stroke-width:2px
    style B8 fill:#fff7ed,stroke:#ea580c,stroke-width:2px
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari cabang **Pengukuran Efisiensi Sumber Daya** dan **Ukuran Masalah (n) & Operasi Dasar** untuk memahami mengapa analisis bebas mesin berpusat pada efisiensi waktu dan frekuensi operasi dasar. Lanjutkan ke cabang **Analisis Skenario Kasus Masukan** dan **Kalkulasi Biaya Eksak f(n)** guna menguasai pemisahan kasus (*Best/Average/Worst Case*) serta mekanisme penghitungan instruksi baris demi baris. Selanjutnya, telaah cabang **Laju Pertumbuhan & Teorema Dominasi** dan **Hierarki Enam Kelas Fungsi Standar** untuk memahami fenomena titik silang dan ledakan eksponensial. Akhiri pembelajaran dengan menelaah cabang **Tiga Notasi Asimtotik Utama** dan **Studi Kasus Sistem KRS Mahasiswa** guna menguasai pembuktian formal batas kurva $\mathcal{O}$, $\Omega$, dan $\Theta$, serta memahami mengapa batas atas yang longgar ($\mathcal{O}(n^3)$ untuk fungsi kuadratik) dinilai tidak informatif dalam praktik rekayasa perangkat lunak.

---

## **12. Tag & Link Terkait**

- `#analisis-algoritme` `#kuliah-analgor` `#kom1303` `#ipb-university` `#notasi-asimtotik` `#asymptotic-notation` `#big-o` `#big-omega` `#big-theta` `#upper-bound` `#lower-bound` `#tight-bound` `#time-efficiency` `#space-efficiency` `#input-size` `#basic-operations` `#best-case` `#worst-case` `#average-case` `#linear-search` `#growth-rate` `#dominance-rule` `#crossover-point`
- Catatan terkait di dalam vault: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul]], [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme]], [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif|Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif]], [[#📚 Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif|Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---

# **📚 Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini membedah metodologi operasional dan formulasi matematis dalam menganalisis **kompleksitas algoritme iteratif (*iterative algorithm complexity*)** secara langsung dari struktur kode sumber. Pembahasan menjembatani konsep batas asimtotik teoretis dengan dekonstruksi struktural program riil melalui kerangka kerja terstandarisasi tujuh langkah (*Seven-Step Analysis Framework*). Penyelidikan mencakup: (1) evaluasi gelung tunggal konstan $\Theta(1)$ dan linier $\Theta(n)$; (2) hukum komposisi gelung sekuensial (*ADD costs*) vs gelung bersarang independen (*MULTIPLY costs*); (3) formulasi deret aritmetika (notasi Sigma $\sum$) pada gelung bersarang dependen dengan batas variabel berubah; (4) anomali gelung tunggal berwaktu kuadratik $\Theta(n^2)$ dan multivariat $\Theta(nm)$; (5) dinamika pembaruan variabel kontrol non-linier mencakup deret geometris $\Theta(\log n)$ hingga pemangkatan eksponensial super-cepat $\Theta(\log \log n)$; serta (6) komposisi struktur kontrol campuran (*mixed control structures*). Modul diakhiri dengan pemecahan analitis enam studi kasus rekayasa klasik (Bubble Sort, String Matching, perkalian matriks 3D, serta perancangan algoritme efisien $\mathcal{O}(\sqrt{n})$ dan $\mathcal{O}(\log n)$ di bawah batasan waktu CPU dan sumber daya server riil), ditutup dengan rangkuman komprehensif dan peta konsep grafis.

---

## **📑 Daftar Isi**

- [[#1. Dari Batas Asimtotik Menuju Analisis Kode Riil]]
  - [[#1.1 Menjembatani Teori Batas Asimtotik dengan Kode Sumber]]
  - [[#1.2 Transformasi Algoritme Menjadi Fungsi Kompleksitas T(n)]]
  - [[#1.3 Peran Struktur Kontrol dalam Menentukan Frekuensi Eksekusi]]
- [[#2. Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)]]
  - [[#2.1 Empat Pertanyaan Inti Analisis Algoritme]]
  - [[#2.2 Kerangka Kerja Analisis Tujuh Langkah Terstandarisasi]]
  - [[#2.3 Aksioma Fundamental: Menghitung Pertumbuhan Kerja, Bukan Menghitung Gelung]]
- [[#3. Analisis Struktur Gelung Tunggal (Single Loop Analysis)]]
  - [[#3.1 Algoritme Tanpa Gelung: Kompleksitas Waktu Konstan Theta(1)]]
  - [[#3.2 Gelung Tunggal Linier: Kompleksitas Waktu Linier Theta(n)]]
- [[#4. Gelung Sekuensial vs Bersarang: Prinsip ADD vs MULTIPLY]]
  - [[#4.1 Dua Gelung: Apakah Selalu Menghasilkan n^2?]]
  - [[#4.2 Prinsip Penjumlahan: Gelung Sekuensial Menghasilkan ADD Costs]]
  - [[#4.3 Prinsip Perkalian: Gelung Bersarang Independen Menghasilkan MULTIPLY Costs]]
  - [[#4.4 Syarat Mutlak Independensi Iterasi (The Independence Constraint)]]
- [[#5. Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)]]
  - [[#5.1 Gelung Bersarang Dependen: Batas Iterasi Mengikuti Variabel Luar]]
  - [[#5.2 Gelung Bersarang dengan Indeks j = i + 1 hingga n]]
  - [[#5.3 Anomali Satu Gelung Berwaktu Kuadratik: Single Loop dengan Batas n^2]]
- [[#6. Gelung Bersarang dengan Batas Multivariat: Kompleksitas Theta(nm)]]
  - [[#6.1 Analisis Dimensi Masukan Berbeda: n Baris vs m Kolom]]
  - [[#6.2 Penurunan Matematis Beban Operasi Multivariat]]
- [[#7. Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial]]
  - [[#7.1 Pembaruan Aritmetika Tambah Konstanta: i = i + 1 vs i = i + 2]]
  - [[#7.2 Pembaruan Geometris: Perkalian dan Pembagian Menghasilkan Theta(log n)]]
  - [[#7.3 Pembaruan Eksponensial: Pemangkatan Berulang Menghasilkan Theta(log log n)]]
- [[#8. Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)]]
  - [[#8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)]]
  - [[#8.2 Dekonstruksi Program Campuran: Sekuensial, Nested Loop, dan Kondisional]]
- [[#9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas]]
  - [[#9.1 Latihan 1: Analisis Bubble Sort Sederhana]]
  - [[#9.2 Latihan 2: Pencocokan Pola String Naif (Naive String Matching)]]
  - [[#9.3 Latihan 3: Dekonstruksi Kode C Multi-Loop Majemuk]]
  - [[#9.4 Latihan 4: Perkalian Matriks Persegi Panjang (Tiga Gelung Bersarang)]]
  - [[#9.5 Latihan 5: Rekayasa Algoritme Jumlah Faktor Pembagi Bilangan (n <= 10^12)]]
  - [[#9.6 Latihan 6: Rekayasa Algoritme Menghitung 2^n di Bawah Batas Waktu 0.01 Detik]]
- [[#10. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci]]
  - [[#Tabel Perbandingan Komprehensif]]
  - [[#Kesimpulan Bab]]
- [[#11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#12. Tag & Link Terkait]]

---

## **1. Dari Batas Asimtotik Menuju Analisis Kode Riil**

Pada pembahasan sebelumnya mengenai [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Notasi Asimtotik]], kita telah mempelajari bagaimana memanipulasi fungsi matematis abstrak seperti $T(n) = 2n^2 + 3n + 7$ dan membuktikan batas ketatnya $T(n) \in \Theta(n^2)$. Namun, dalam rekayasa perangkat lunak praktis, sebuah pertanyaan fundamental muncul ke permukaan:

> [!important] Pertanyaan Fundamental Rekayasa
> *"Where does $T(n)$ come from?"* (Dari manakah fungsi kompleksitas $T(n)$ itu berasal?).
> Ketika seorang pemrogram menuliskan kode sumber riil, bagaimana prosedur formal untuk menurunkan fungsi matematika $T(n)$ langsung dari baris-baris algoritme tersebut?

### **1.1 Menjembatani Teori Batas Asimtotik dengan Kode Sumber**

Tinjau sebuah cuplikan kode sederhana berikut:

```python
for i in range(n):
    process(data[i])
```

Dapatkah kita menentukan kelas kompleksitas asimtotiknya secara langsung dari struktur program tersebut tanpa harus menjalankan benchmark stopwatch empiris? Jawabannya adalah **YA**. Analisis algoritme menyediakan metodologi analitis deduktif untuk membedah kode sumber menjadi fungsi matematis deterministik.

### **1.2 Transformasi Algoritme Menjadi Fungsi Kompleksitas $T(n)$**

Alur penalaran dari algoritme menuju kompleksitas asimtotik digambarkan dalam bagan berikut:

![[analgor-iteratif-alur-algoritme-ke-fungsi-01.png]]
> **Gambar 4.1:** Alur transformasi deduktif dari algoritme mentah menuju fungsi waktu $T(n)$ dan notasi asimtotik: penentuan operasi dasar, penghitungan frekuensi eksekusi, perumusan fungsi matematis, hingga abstraksi batas pertumbuhan.

Apa yang sesungguhnya terjadi pada kotak transisi tanda tanya (`???`) di antara kode program dan fungsi $T(n)$?
1. **Identifikasi Operasi Dasar (*Basic Operations*):** Kita menginspeksi kode untuk menemukan instruksi mana yang paling dominan menyumbang waktu pemrosesan.
2. **Hitung Frekuensi Eksekusi (*Execution Frequency*):** Kita menganalisis berapa kali operasi dasar tersebut dipanggil selama eksekusi program berlangsung.
3. **Ekspresikan sebagai Fungsi Ukuran Input ($T(n)$):** Kita merepresentasikan akumulasi total eksekusi operasi sebagai fungsi eksplisit dari parameter ukuran masukan $n$.

### **1.3 Peran Struktur Kontrol dalam Menentukan Frekuensi Eksekusi**

> [!info] Pesan Kunci Analisis Iteratif (*Key Message*)
> **We analyze how the control structure determines how often an operation is executed.**
> Struktur kontrol program—khususnya pengulangan (*loops* seperti `for`, `while`, `do-while`), percabangan kondisional (`if-else`), dan urutan sekuensial—adalah arsitektur yang mengendalikan frekuensi eksekusi instruksi dasar. Dengan memahami topologi struktur kontrol, kita dapat memprediksi laju pertumbuhan beban kerja komputasi secara presisi.

---

### Kuis Interaktif Subbab 1: Dari Batas Asimtotik Menuju Analisis Kode Riil

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-01.html]]

---

## **2. Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)**

Untuk memastikan analisis dilakukan secara objektif, konsisten, dan bebas dari ambiguitas, ilmuwan komputer menggunakan kerangka kerja terstandarisasi.

### **2.1 Empat Pertanyaan Inti Analisis Algoritme**

Tinjau algoritme akumulasi penjumlahan elemen array:

```python
sum = 0
for i in range(n):
    sum = sum + A[i]
```

Sebelum melompat pada kesimpulan kompleksitas, analis wajib menjawab empat pertanyaan analitis terstruktur:

![[analgor-iteratif-empat-pertanyaan-analisis-02.png]]
> **Gambar 4.2:** Empat parameter investigasi analitis sebelum menentukan kompleksitas: identifikasi tipe masukan, ukuran masukan $n$, operasi dasar yang merepresentasikan beban kerja, dan frekuensi eksekusinya.

1. **Pertanyaan 1: Apakah Masukannya? (*What is the input?*)**
   - Data apa yang diterima algoritme? Pada contoh di atas, masukannya adalah sebuah larik $A$ yang berisi elemen-elemen $A[0], A[1], \dots, A[n-1]$.
2. **Pertanyaan 2: Berapakah Ukuran Masukannya? (*What is the input size?*)**
   - Bagaimana kita mengukur besarnya masukan tersebut? Ukuran masukan dinotasikan dengan $n$, yakni kuantitas total elemen yang tersimpan di dalam array $A$.
3. **Pertanyaan 3: Operasi Manakah yang Merepresentasikan Beban Kerja? (*What operation represents the work?*)**
   - Instruksi mana yang dijalankan berulang-ulang dan menyumbang kontribusi terbesar terhadap total waktu komputasi? Pada kode di atas, instruksi `sum = sum + A[i]` (operasi penambahan aritmetika dan akses elemen) adalah operasi dominan.
4. **Pertanyaan 4: Berapa Kali Operasi Tersebut Dieksekusi? (*How many times is it executed?*)**
   - Gelung `for i in range(n)` mengiterasi indeks $i = 0, 1, 2, \dots, n-1$. Oleh karena itu, operasi dasar dijalankan sebanyak tepat $n$ kali.

**Penarikan Kesimpulan:**
Karena jumlah total operasi komputasi bertumbuh secara proporsional langsung terhadap $n$ ($T(n) \propto n$), maka fungsi waktu komputasinya berada pada kelas:
$$T(n) \in \Theta(n)$$

---

### **2.2 Kerangka Kerja Analisis Tujuh Langkah Terstandarisasi**

Prosedur lengkap dari teks kode sumber hingga perumusan notasi asimtotik dirangkum ke dalam metodologi **tujuh langkah terstandarisasi (*Seven-Step Analysis Framework*)**:

![[analgor-iteratif-kerangka-analisis-tujuh-langkah-03.png]]
> **Gambar 4.3:** Kerangka kerja analitis tujuh langkah terstandarisasi: dari identifikasi masukan, deteksi operasi dominan, evaluasi struktur kontrol, penghitungan frekuensi, perumusan $T(n)$, aproksimasi asimtotik, hingga penetapan kelas batas pertumbuhan.

```mermaid
flowchart TD
    Step1["<b>Langkah 1: Identifikasi Ukuran Masukan (n)</b><br/>Tentukan parameter skala data masukan"] --> Step2["<b>Langkah 2: Identifikasi Operasi Dominan</b><br/>Pilih operasi dasar pada innermost loop"]
    Step2 --> Step3["<b>Langkah 3: Periksa Struktur Kontrol</b><br/>Analisis alur sekuensial, seleksi if, dan loop"]
    Step3 --> Step4["<b>Langkah 4: Hitung Frekuensi Operasi</b><br/>Hitung frekuensi eksekusi sebagai fungsi dari n"]
    Step4 --> Step5["<b>Langkah 5: Rumuskan Fungsi T(n)</b><br/>Tuliskan persamaan matematis total waktu running time"]
    Step5 --> Step6["<b>Langkah 6: Lakukan Aproksimasi Asimtotik</b><br/>Abaikan konstanta skalar dan suku berorde rendah"]
    Step6 --> Step7["<b>Langkah 7: Tetapkan Notasi Asimtotik Formal</b><br/>Nyatakan hasil akhir dalam &Theta;(f(n)), O(f(n)), atau &Omega;(f(n))"]

    style Step1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style Step2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style Step3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style Step4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style Step5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
    style Step6 fill:#f0fdfa,stroke:#0891b2,stroke-width:2px
    style Step7 fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#ffffff
```

1. **Langkah 1: Identifikasi Ukuran Masukan (*Identify Input Size*):** Mengidentifikasi data masukan dan parameter ukuran $n$.
2. **Langkah 2: Identifikasi Operasi Dominan (*Identify Dominant Operation*):** Menemukan instruksi dasar yang menjadi beban kerja utama algoritme.
3. **Langkah 3: Periksa Struktur Kontrol (*Examine Control Structure*):** Membedah arsitektur percabangan, gelung berurutan, atau gelung bersarang.
4. **Langkah 4: Hitung Frekuensi Operasi (*Count Operation Frequency*):** Menghitung berapa kali operasi dominan dijalankan sebagai ekspresi dari $n$.
5. **Langkah 5: Rumuskan Fungsi Waktu $T(n)$ (*Obtain $T(n)$*):** Menyusun persamaan polinomial atau aljabar lengkap, misal $T(n) = 3n + 5$ atau $T(n) = 2n^2 + n$.
6. **Langkah 6: Aproksimasi Asimtotik (*Asymptotic Approximation*):** Mengeliminasi koefisien pengali konstan dan suku bernilai lebih kecil saat $n \to \infty$.
7. **Langkah 7: Tetapkan Kompleksitas Asimtotik (*State Asymptotic Complexity*):** Menuliskan hasil akhir menggunakan notasi baku $\Theta$, $\mathcal{O}$, atau $\Omega$ (misal $T(n) \in \Theta(n)$).

### **2.3 Aksioma Fundamental: Menghitung Pertumbuhan Kerja, Bukan Menghitung Gelung**

> [!important] Aksioma Emas Analisis Algoritme
> **Complexity does not come from counting loops. It comes from counting how the work grows with input size.**
> Banyak pemula melakukan kesalahan fatal dengan mengasumsikan bahwa 1 loop selalu $\mathcal{O}(n)$ dan 2 loop selalu $\mathcal{O}(n^2)$. Ini adalah kekeliruan besar. Kompleksitas ditentukan oleh **bagaimana jumlah akumulasi operasi bertumbuh seiring pembesaran ukuran masukan**, bukan sekadar menghitung berapa banyak kata kunci `for` atau `while` yang tertulis pada editor kode!

---

### Kuis Interaktif Subbab 2: Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-02.html]]

---

## **3. Analisis Struktur Gelung Tunggal (Single Loop Analysis)**

Untuk memahami mekanisme eksekusi, kita mulai dari kasus paling mendasar: ketiadaan gelung dan gelung tunggal linier.

### **3.1 Algoritme Tanpa Gelung: Kompleksitas Waktu Konstan $\Theta(1)$**

Bagaimana jika suatu algoritme sama sekali tidak memiliki struktur gelung (*What if there is no loop?*)?

Tinjau algoritme berikut:

```python
x = A[0]
y = A[n - 1]
result = x + y
```

![[analgor-iteratif-kasus-tanpa-loop-konstan-04.png]]
> **Gambar 4.4:** Evaluasi algoritme tanpa gelung: operasi akses elemen pertama $A[0]$, akses elemen terakhir $A[n-1]$, dan penjumlahan skalar. Tabel komputasi membuktikan bahwa jumlah operasi selalu bernilai konstan $3$ untuk sembarang skala masukan $n$.

#### **Dekonstruksi Operasi:**
- Baris 1: Akses elemen indeks pertama array $A[0]$ dan penugasan ke variabel $x$ ($1$ operasi).
- Baris 2: Akses elemen indeks terakhir array $A[n-1]$ dan penugasan ke variabel $y$ ($1$ operasi).
- Baris 3: Operasi penjumlahan aritmetika $x + y$ dan penugasan ke variabel `result` ($1$ operasi).
- Total operasi yang dieksekusi: tepat **$3$ operasi konstan**.

#### **Evaluasi Skalabilitas Beban Kerja:**

| Ukuran Masukan ($n$) | Jumlah Operasi Dasar yang Dieksekusi | Waktu Relatif |
| :---: | :---: | :---: |
| $n = 10$ | $3$ | Konstan |
| $n = 1.000$ | $3$ | Konstan |
| $n = 10^9$ ($1\text{ miliar}$) | $3$ | Konstan |

> [!info] Definisi Waktu Konstan (*Constant Time*)
> Tidak peduli seberapa masif nilai $n$ bertambah (bahkan hingga $n = 10^9$), kuantitas operasi komputasi tidak mengalami perubahan sama sekali. Fungsi waktu komputasi dimodelkan sebagai:
> $$T(n) = c \implies T(n) \in \Theta(1)$$
> **Pesan Kunci:** Jika beban kerja komputasi tetap konstan ketika ukuran input bertambah, maka kelas kompleksitasnya adalah **$\Theta(1)$**.

---

### **3.2 Gelung Tunggal Linier: Kompleksitas Waktu Linier $\Theta(n)$**

Bagaimana jika operasi komputasi berulang sebanyak $n$ kali (*What if work repeats $n$ times?*)?

Tinjau algoritme pencetakan seluruh elemen larik:

```python
for i in range(n):
    print(A[i])
```

![[analgor-iteratif-loop-tunggal-linier-05.png]]
> **Gambar 4.5:** Analisis gelung tunggal linier: instruksi `print(A[i])` berbiaya konstan diulang sebanyak $n$ kali, menghasilkan fungsi waktu $T(n) = n$ dan kelas kompleksitas $\Theta(n)$.

#### **Dekonstruksi Operasi:**
- Operasi dasar yang sama (mencetak satu elemen larik) dijalankan pada setiap iterasi.
- Gelung berjalan untuk nilai indeks $i = 0, 1, 2, \dots, n - 1$ (tepat $n$ kali iterasi).
- Setiap iterasi melakukan beban kerja berbiaya konstan ($1$ satuan kerja).
- Akumulasi total kerja komputasi:
  $$T(n) = \underbrace{1 + 1 + 1 + \dots + 1}_{n\text{ kali}} = n$$

#### **Karakteristik Laju Pertumbuhan Linier:**
- Waktu eksekusi bertumbuh secara linier proporsional terhadap ukuran masukan $n$.
- Jika ukuran masukan digandakan ($2n$), maka kuantitas pekerjaan komputasi juga berlipat ganda persis dua kali lipat ($2 \times T(n)$).
- Kompleksitas waktu asimtotik:
  $$T(n) \in \Theta(n)$$

> [!important] Prinsip Gelung Tunggal Linier
> Ketika suatu operasi konstan berulang sebanyak $n$ kali dan setiap pengulangan membutuhkan waktu konstan $\mathcal{O}(1)$, maka total beban kerja komputasi bertumbuh proporsional terhadap $n$, yaitu **$\Theta(n)$**.

---

### Kuis Interaktif Subbab 3: Analisis Struktur Gelung Tunggal (Single Loop Analysis)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-03.html]]

---

## **4. Gelung Sekuensial vs Bersarang: Prinsip ADD vs MULTIPLY**

Sebuah algoritme sering kali mengandung lebih dari satu struktur gelung. Pertanyaan kritis yang sering membingungkan analis pemula adalah: *"Bagaimana cara menggabungkan biaya beberapa gelung tersebut?"*

### **4.1 Dua Gelung: Apakah Selalu Menghasilkan $n^2$?**

Tinjau dua potongan kode berikut yang sama-sama memiliki dua konstruksi gelung:

```python
# Program A: Gelung Berurutan (Sequential)
for i in range(n):
    process(A[i])

for j in range(n):
    process(A[j])
```

```python
# Program B: Gelung Bersarang (Nested)
for i in range(n):
    for j in range(n):
        process(A[i], A[j])
```

![[analgor-iteratif-komparasi-add-vs-multiply-08.png]]
> **Gambar 4.6:** Perbandingan paradigmatik antara Gelung Sekuensial (*ADD principle*) dan Gelung Bersarang (*MULTIPLY principle*), menyoroti syarat mutlak independensi jumlah iterasi.

Apakah kedua program di atas sama-sama memiliki kompleksitas $n^2$ karena memiliki dua gelung? **TIDAK.** Keduanya memiliki struktur topologi kontrol yang bertolak belakang.

---

### **4.2 Prinsip Penjumlahan: Gelung Sekuensial Menghasilkan ADD Costs**

![[analgor-iteratif-sequential-loops-add-06.png]]
> **Gambar 4.7:** Prinsip Penjumlahan (*Principle of Addition*): dua gelung yang dieksekusi secara berurutan menghasilkan penjumlahan biaya $T(n) = n + n = 2n \implies \Theta(n)$.

Pada Program A:
1. Kedua gelung dieksekusi **satu demi satu secara berurutan (*sequentially*)**. Gelung kedua baru mulai berjalan setelah gelung pertama selesai sepenuhnya.
2. Kita menganalisis masing-masing gelung secara terpisah:
   - Gelung 1: Pernyataan `process(A[i])` dieksekusi sebanyak $n$ kali $\implies T_1(n) = n$.
   - Gelung 2: Pernyataan `process(A[j])` dieksekusi sebanyak $n$ kali $\implies T_2(n) = n$.
3. **Prinsip 1 (Struktur Sekuensial):** Jumlahkan biaya masing-masing komponen:
   $$T(n) = T_1(n) + T_2(n) = n + n = 2n$$
4. **Kompleksitas Asimtotik:** Mengabaikan koefisien pengali konstan $2$:
   $$T(n) \in \Theta(n)$$

> [!important] Kesimpulan Gelung Sekuensial
> Untuk struktur kontrol yang berjalan berurutan, kita **MENJUMLAHKAN (*ADD*)** biaya masing-masing bagian. Dua gelung sekuensial berukuran $n$ menghasilkan beban $2n$, yang berada pada kelas waktu linier **$\Theta(n)$**, BUKAN kuadratik!

---

### **4.3 Prinsip Perkalian: Gelung Bersarang Independen Menghasilkan MULTIPLY Costs**

![[analgor-iteratif-nested-loops-multiply-07.png]]
> **Gambar 4.8:** Prinsip Perkalian (*Principle of Multiplication*): gelung bersarang independen melipatgandakan beban kerja komputasi $T(n) = n \times n = n^2 \implies \Theta(n^2)$.

Pada Program B:
1. Gelung kedua diletakkan di dalam badan gelung pertama (*nested loop*).
2. **Visualisasi Grid Iterasi:**
   - Saat $i = 0$, gelung dalam mengiterasi $j = 0, 1, \dots, n-1$ ($n$ kali eksekusi).
   - Saat $i = 1$, gelung dalam mengiterasi $j = 0, 1, \dots, n-1$ ($n$ kali eksekusi).
   - $\dots$
   - Saat $i = n - 1$, gelung dalam mengiterasi $j = 0, 1, \dots, n-1$ ($n$ kali eksekusi).
3. Gelung luar berjalan $n$ kali. Untuk setiap iterasi gelung luar, gelung dalam dieksekusi sebanyak $n$ kali secara penuh.
4. **Prinsip 2 (Gelung Bersarang):** Kalikan jumlah iterasi gelung luar dengan gelung dalam:
   $$T(n) = n \times n = n^2$$
5. **Kompleksitas Asimtotik:**
   $$T(n) \in \Theta(n^2)$$

---

### **4.4 Syarat Mutlak Independensi Iterasi (The Independence Constraint)**

> [!warning] Peringatan Kritis Mengenai Aturan Perkalian
> Prinsip perkalian $n \times n = n^2$ **HANYA BERLAKU JIKA JUMLAH ITERASI GELUNG DALAM BERSIFAT INDEPENDEN TERHADAP GELUNG LUAR!**
> 
> - **Independen (*Independent*):** Jumlah iterasi gelung dalam tidak bergantung pada variabel gelung luar.
>   *Contoh:* `for i in range(n): for j in range(n):` $\implies$ gelung dalam selalu berputar $n$ kali tanpa mempedulikan nilai $i$. Di sini perkalian $n \times n$ sah digunakan.
> - **Tidak Independen / Dependen (*Dependent*):** Batas iterasi gelung dalam berubah-ubah mengikuti nilai variabel gelung luar.
>   *Contoh:* `for i in range(n): for j in range(i):` $\implies$ gelung dalam berputar $i$ kali (bukan $n$ kali!). Di sini rumus perkalian sederhana $n \times n$ **TIDAK DAPAT DIGUNAKAN**!

---

### Kuis Interaktif Subbab 4: Gelung Sekuensial vs Bersarang: Prinsip ADD vs MULTIPLY

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-04.html]]

---

## **5. Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)**

Ketika batas iterasi gelung dalam (*inner loop*) bergantung pada variabel iterasi gelung luar (*outer loop*), kita wajib menggunakan perkakas matematika diskret: **Notasi Sigma ($\sum$) dan Deret Aritmetika**.

### **5.1 Gelung Bersarang Dependen: Batas Iterasi Mengikuti Variabel Luar**

Tinjau algoritme berikut:

```python
for i in range(n):
    for j in range(i):
        process(i, j)
```

![[analgor-iteratif-nested-loop-dependen-09.png]]
> **Gambar 4.9:** Analisis gelung bersarang dependen: jumlah iterasi inner loop bertambah secara dinamis mengikuti nilai $i$ ($0, 1, 2, \dots, n-1$), menghasilkan deret penjumlahan bilangan bulat dengan total $\frac{n(n-1)}{2}$.

#### **Tabel Penelusuran Iterasi Gelung Dalam:**

| Nilai Variabel Luar ($i$) | Batas Range Inner Loop (`range(i)`) | Kuantitas Iterasi Gelung Dalam |
| :---: | :---: | :---: |
| $i = 0$ | `range(0)` (kosong) | **$0$ kali** |
| $i = 1$ | `range(1)` $\to [0]$ | **$1$ kali** |
| $i = 2$ | `range(2)` $\to [0, 1]$ | **$2$ kali** |
| $i = 3$ | `range(3)` $\to [0, 1, 2]$ | **$3$ kali** |
| $\dots$ | $\dots$ | $\dots$ |
| $i = n - 1$ | `range(n - 1)` $\to [0, 1, \dots, n - 2]$ | **$n - 1$ kali** |

#### **Formulasi Deret Aritmetika:**
Total pemanggilan fungsi `process(i, j)` adalah akumulasi penjumlahan dari seluruh baris:
$$T(n) = 0 + 1 + 2 + 3 + \dots + (n - 1)$$

Menggunakan rumus penjumlahan deret bilangan bulat Gauss:
$$\sum_{k=1}^{m} k = \frac{m(m + 1)}{2}$$

Dengan mensubstitusikan $m = n - 1$:
$$T(n) = \frac{(n - 1)((n - 1) + 1)}{2} = \frac{n(n - 1)}{2} = \frac{n^2 - n}{2} = \frac{1}{2}n^2 - \frac{1}{2}n$$

#### **Aproksimasi Asimtotik:**
Suku dengan pertumbuhan tercepat (*dominant term*) adalah $\frac{1}{2}n^2$. Mengabaikan koefisien konstan $\frac{1}{2}$ dan suku linier $\frac{1}{2}n$:
$$T(n) \in \Theta(n^2)$$

Meskipun operasinya hanya sekitar separuh dari $n \times n$ ($\approx \frac{1}{2}n^2$), laju pertumbuhannya tetap berada pada kelas kuadratik murni $\Theta(n^2)$.

---

### **5.2 Gelung Bersarang dengan Indeks $j = i + 1$ hingga $n$**

Dalam banyak algoritme pemrosesan pasangan elemen (seperti pemeriksaan duplikasi atau algoritme pengurutan Selection Sort), pola gelung berikut sering dijumpai:

```c
for (int i = 1; i <= n; i++) {
    for (int j = i + 1; j <= n; j++) {
        // basic operation O(1)
    }
}
```

![[analgor-iteratif-nested-loop-inner-berubah-10.png]]
> **Gambar 4.10:** Analisis gelung bersarang dengan indeks $j = i + 1 \dots n$: pemetaan jumlah iterasi mundur $(n-1, n-2, \dots, 1, 0)$ dan penyelesaian analitis formal menggunakan Notasi Sigma ganda.

#### **Penelusuran Iterasi:**
- Gelung luar berjalan untuk $i = 1, 2, 3, \dots, n$ ($n$ iterasi).
- Gelung dalam dimulai dari $j = i + 1$ hingga $n$:
  - Untuk $i = 1$: $j \in \{2, 3, \dots, n\} \implies$ berjalan **$n - 1$ kali**.
  - Untuk $i = 2$: $j \in \{3, 4, \dots, n\} \implies$ berjalan **$n - 2$ kali**.
  - Untuk $i = 3$: $j \in \{4, 5, \dots, n\} \implies$ berjalan **$n - 3$ kali**.
  - $\dots$
  - Untuk $i = n - 1$: $j \in \{n\} \implies$ berjalan **$1$ kali**.
  - Untuk $i = n$: $j \in \emptyset \implies$ berjalan **$0$ kali**.

#### **Penyelesaian Melalui Notasi Sigma Formal:**
Total eksekusi operasi dasar dinyatakan sebagai:
$$T(n) = \sum_{i=1}^n \sum_{j=i+1}^n 1$$

Karena jangkauan gelung dalam memiliki batas atas $n$ dan batas bawah $i + 1$, banyaknya suku adalah $n - (i + 1) + 1 = n - i$:
$$T(n) = \sum_{i=1}^n (n - i)$$

Ekspansi suku demi suku:
$$T(n) = (n - 1) + (n - 2) + \dots + 2 + 1 + 0 = \sum_{k=1}^{n-1} k$$

Menggunakan rumus deret aritmetika:
$$T(n) = \frac{(n - 1)n}{2} = \frac{n^2 - n}{2}$$

Dominan term adalah $n^2$, sehingga kompleksitas waktunya adalah:
$$T(n) \in \Theta(n^2)$$

---

### **5.3 Anomali Satu Gelung Berwaktu Kuadratik: Single Loop dengan Batas $n^2$**

Sebagai pembuktian pamungkas bahwa *jumlah gelung tidak menentukan kompleksitas*, perhatikan algoritme dengan satu gelung tunggal berikut:

```c
for (int i = 0; i < n * n; i++) {
    // constant statement O(1)
}
```

![[analgor-iteratif-single-loop-kuadratik-11.png]]
> **Gambar 4.11:** Perbandingan anomali satu gelung dengan batas $n^2$ vs gelung bersarang dependen: keduanya menghasilkan kelas kompleksitas yang identik $\Theta(n^2)$ meskipun memiliki jumlah gelung yang berbeda.

#### **Tabel Analisis Frekuensi:**

| No. | Baris Operasi | Biaya Satuan | Frekuensi Eksekusi | Total Biaya Komputasi |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Header Gelung (`int i = 0; i < n*n; i++`) | $c_1$ | $n^2$ | $c_1 n^2$ |
| **2** | Pernyataan di dalam badan loop | $c_2$ | $n^2$ | $c_2 n^2$ |

Total fungsi waktu:
$$T(n) = (c_1 + c_2)n^2 \implies T(n) \in \Theta(n^2)$$

#### **Tabel Perbandingan Reflektif:**

| Aspek Komparasi | Gelung Bersarang Dependen (`j = i+1`) | Gelung Tunggal Batas Kuadratik (`i < n*n`) |
| :--- | :---: | :---: |
| **Jumlah Gelung Fisik** | **2 Gelung** | **1 Gelung** |
| **Jumlah Eksekusi Instruksi Eksak** | $\frac{n(n - 1)}{2} = \frac{1}{2}n^2 - \frac{1}{2}n$ | $n^2$ |
| **Kompleksitas Waktu Asimtotik** | **$\Theta(n^2)$** | **$\Theta(n^2)$** |

> [!important] Intisari Penting (*Takeaway*)
> Kedua program di atas berada pada kelas kompleksitas pertumbuhan yang persis sama, yaitu **$\Theta(n^2)$**! Jangan pernah menentukan kompleksitas hanya dari menghitung banyaknya gelung. Hitunglah berapa kali operasi komputasi tersebut benar-benar dieksekusi secara nyata!

---

### Kuis Interaktif Subbab 5: Gelung Bersarang Dependen & Formulasi Deret Aritmetika (Notasi Sigma)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-05.html]]

---

## **6. Gelung Bersarang dengan Batas Multivariat: Kompleksitas $\Theta(nm)$**

Dalam banyak masalah komputasi terapan, algoritme beroperasi pada masukan dua dimensi dengan ukuran yang berbeda pada setiap dimensinya (misalnya pemrosesan citra berukuran $n \times m$ piksel atau matriks berordo $n \times m$).

### **6.1 Analisis Dimensi Masukan Berbeda: $n$ Baris vs $m$ Kolom**

Tinjau algoritme berikut:

```c
for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= m; j++) {
        // basic operation O(1)
    }
}
```

![[analgor-iteratif-nested-loop-batas-onm-12.png]]
> **Gambar 4.12:** Analisis gelung bersarang dengan batas multivariat: gelung luar berukuran $n$ dan gelung dalam berukuran $m$, menghasilkan perkalian frekuensi eksekusi $n \times m$ dan kompleksitas waktu $\Theta(nm)$.

#### **Penjelasan Alur Kontrol:**
- Gelung luar (*outer loop*) berjalan untuk $i = 1, 2, 3, \dots, n \implies$ tepat $n$ iterasi.
- Gelung dalam (*inner loop*) berjalan untuk $j = 1, 2, 3, \dots, m \implies$ tepat $m$ iterasi untuk setiap iterasi gelung luar.
- Karena batas $m$ bersifat independen terhadap variabel $i$, maka untuk setiap nilai $i$, pernyataan di dalam gelung dalam selalu dieksekusi sebanyak $m$ kali.

### **6.2 Penurunan Matematis Beban Operasi Multivariat**

Akumulasi frekuensi eksekusi melalui notasi Sigma:
$$T(n, m) = \sum_{i=1}^n \sum_{j=1}^m 1 = \sum_{i=1}^n m = \underbrace{m + m + \dots + m}_{n\text{ kali}} = n \times m$$

#### **Tabel Rincian Biaya Instruksi Komputasi:**

| No. | Komponen Program | Biaya Satuan | Frekuensi Eksekusi | Total Biaya Instruksi |
| :---: | :--- | :---: | :---: | :---: |
| **1** | Evaluasi Gelung Luar (`for i = 1 to n`) | $c_1$ | $n$ | $c_1 n$ |
| **2** | Evaluasi Gelung Dalam (`for j = 1 to m`) | $c_2$ | $n \times m$ | $c_2 nm$ |
| **3** | Pernyataan Operasi Dasar $\mathcal{O}(1)$ | $c_3$ | $n \times m$ | $c_3 nm$ |

Model fungsi waktu multivariat:
$$T(n, m) = c_1 n + c_2 nm + c_3 nm = c_1 n + (c_2 + c_3)nm$$

Karena suku $nm$ tumbuh lebih cepat dibandingkan suku linier tunggal $n$ (dengan asumsi $m \ge 1$), maka suku dominannya adalah $nm$:
$$T(n, m) \in \Theta(nm)$$

> [!tip] Kaidah Gelung Multivariat
> Ketika gelung luar dan gelung dalam memiliki batas akhir perulangan yang berbeda (misal $n$ dan $m$), total eksekusi adalah hasil kali dari kedua batas iterasi tersebut, menghasilkan kompleksitas **$\Theta(nm)$** atau **$\mathcal{O}(nm)$**.

---

### Kuis Interaktif Subbab 6: Gelung Bersarang dengan Batas Multivariat: Kompleksitas $\Theta(nm)$

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-06.html]]

---

## **7. Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial**

Kompleksitas waktu suatu gelung sangat dipengaruhi oleh **bagaimana variabel kontrol iterasi diperbarui (*how the control variable changes*)** pada setiap langkah.

### **7.1 Pembaruan Aritmetika Tambah Konstanta: $i = i + 1$ vs $i = i + 2$**

#### **1. Pola Penambahan Satu ($i = i + 1$):**
```python
i = 1
while i < n:
    process(i)
    i = i + 1
```

![[analgor-iteratif-perubahan-variabel-i-plus-1-15.png]]
> **Gambar 4.13:** Dinamika iterasi pembaruan linier $i = i + 1$: nilai variabel bergerak melalui deret bilangan bulat $1, 2, \dots, n-1$, menghasilkan tepat $n-1$ iterasi dan kompleksitas waktu $\Theta(n)$.

- Variabel $i$ mengambil barisan nilai: $1, 2, 3, \dots, n - 1$.
- Gelung berhenti saat $i = n$.
- Untuk sembarang $n$, gelung dijalankan sebanyak $n - 1$ kali.
- Kompleksitas waktu:
  $$T(n) = \Theta(n)$$

#### **2. Pola Penambahan Dua ($i = i + 2$):**
```python
i = 1
while i < n:
    process(i)
    i = i + 2
```

![[analgor-iteratif-perubahan-variabel-i-plus-2-16.png]]
> **Gambar 4.14:** Dinamika iterasi pembaruan loncat $i = i + 2$: variabel menghasilkan barisan bilangan ganjil dengan frekuensi eksekusi $\lceil n/2 \rceil$ dan kompleksitas waktu linier $\Theta(n)$.

- Variabel $i$ mengambil barisan nilai ganjil: $1, 3, 5, 7, \dots, < n$.
- Untuk $n = 10$, nilai $i$ yang dieksekusi adalah $\{1, 3, 5, 7, 9\}$ (tepat $5$ kali eksekusi).
- Secara umum untuk sembarang $n$, gelung dijalankan sebanyak $\left\lceil \frac{n}{2} \right\rceil$ kali.
- Kompleksitas waktu:
  $$T(n) = \frac{1}{2}n \implies T(n) \in \Theta(n)$$

> [!important] Aturan Penambahan Konstanta
> Menambahkan konstanta skalar berapapun pada setiap iterasi (misal $+1, +2, +5, +100$) **tetap menghasilkan pertumbuhan linier $\Theta(n)$**. Konstanta pembagi hanya mempengaruhi koefisien skalar, bukan orde pertumbuhan.

---

### **7.2 Pembaruan Geometris: Perkalian dan Pembagian Menghasilkan $\Theta(\log n)$**

Ketika variabel kontrol diperbarui dengan perkalian atau pembagian terhadap konstanta $c > 1$, laju pertumbuhan iterasi berubah drastis dari linier menjadi logaritmik.

![[analgor-iteratif-increment-geometris-logaritmik-13.png]]
> **Gambar 4.15:** Dekonstruksi matematis gelung dengan increment geometris: Kasus Perkalian ($i = i \times c$) dan Kasus Pembagian ($i = i / c$) beserta pembuktian penurunan jumlah iterasi berbasis logaritma.

#### **1. Pola Perkalian Geometris ($i = i \times c$):**
Tinjau implementasi untuk $c = 2$:

```c
for (int i = 1; i <= n; i *= 2) {
    // O(1) operations
}
```

![[analgor-iteratif-perubahan-variabel-i-kali-2-17.png]]
> **Gambar 4.16:** Dinamika pembaruan $i = i \times 2$: nilai $i$ membentuk barisan eksponensial $1, 2, 4, 8, \dots$, sehingga gelung hanya berputar sebanyak $\lceil \log_2 n \rceil$ kali.

- Nilai variabel $i$ pada setiap langkah iterasi ke-$k$:
  $$\text{Iterasi 1:} \quad i = 1 = 2^0$$
  $$\text{Iterasi 2:} \quad i = 2 = 2^1$$
  $$\text{Iterasi 3:} \quad i = 4 = 2^2$$
  $$\dots$$
  $$\text{Iterasi } k: \quad i = 2^{k-1}$$
- Gelung terus berputar selama kondisi $i \le n$ terpenuhi:
  $$2^{k-1} \le n$$
- Mengambil logaritma basis 2 pada kedua ruas:
  $$\log_2(2^{k-1}) \le \log_2 n \iff k - 1 \le \log_2 n \iff k \le \log_2 n + 1$$
- Total iterasi adalah $k = \lfloor \log_2 n \rfloor + 1$.
- Kompleksitas waktu:
  $$T(n) \in \Theta(\log_2 n) = \Theta(\log n)$$

#### **2. Pola Pembagian Geometris ($i = i / c$):**
Tinjau implementasi untuk $c = 2$:

```c
for (int i = n; i > 0; i /= 2) {
    // O(1) operations
}
```

![[analgor-iteratif-perubahan-variabel-i-bagi-2-18.png]]
> **Gambar 4.17:** Dinamika pembaruan $i = i / 2$: nilai $i$ terbagi dua berulang kali $n, n/2, n/4, \dots$, menghasilkan pemotongan ruang pencarian secara logaritmik $\Theta(\log n)$.

- Nilai variabel $i$ pada setiap langkah iterasi ke-$k$:
  $$\text{Iterasi 1:} \quad i = n$$
  $$\text{Iterasi 2:} \quad i = \frac{n}{2}$$
  $$\text{Iterasi 3:} \quad i = \frac{n}{4} = \frac{n}{2^2}$$
  $$\dots$$
  $$\text{Iterasi } k: \quad i = \frac{n}{2^{k-1}}$$
- Gelung berhenti ketika $i \le 0$ (atau $i = 1$ pada pembagian integer):
  $$\frac{n}{2^{k-1}} \ge 1 \iff 2^{k-1} \le n \iff k \le \log_2 n + 1$$
- Kompleksitas waktu:
  $$T(n) \in \Theta(\log n)$$

#### **Dampak Konstanta Basis $c$:**
Berdasarkan sifat perubahan basis logaritma:
$$\log_c n = \frac{\log_2 n}{\log_2 c} = \left( \frac{1}{\log_2 c} \right) \cdot \log_2 n$$
Karena $\frac{1}{\log_2 c}$ adalah bilangan konstanta skalar tetap, maka konstanta basis tidak mempengaruhi kelas asimtotik. Seluruh gelung perkalian/pembagian geometris selalu berada pada kelas **$\Theta(\log n)$**.

---

### **7.3 Pembaruan Eksponensial: Pemangkatan Berulang Menghasilkan $\Theta(\log \log n)$**

Bagaimana jika variabel kontrol tidak sekadar dikalikan, melainkan **dipangkatkan secara berulang (*repeated exponentiation*)**?

```c
for (int i = 2; i <= n; i = pow(i, c)) {
    // O(1) operations
}
```

![[analgor-iteratif-increment-eksponensial-loglogn-14.png]]
> **Gambar 4.18:** Analisis gelung dengan pembaruan eksponensial $i = \text{pow}(i, c)$: nilai variabel kontrol meledak secara bertingkat $2 \to 4 \to 16 \to 256 \to 65536$, menghasilkan kompleksitas super-cepat $\mathcal{O}(\log \log n)$.

#### **Penelusuran Nilai $i$ untuk Konstanta $c = 2$:**
- **Iterasi 1:** $i = 2 = 2^1 = 2^{2^0}$
- **Iterasi 2:** $i = 2^2 = 4 = 2^{2^1}$
- **Iterasi 3:** $i = 4^2 = 16 = 2^4 = 2^{2^2}$
- **Iterasi 4:** $i = 16^2 = 256 = 2^8 = 2^{2^3}$
- **Iterasi 5:** $i = 256^2 = 65.536 = 2^{16} = 2^{2^4}$
- $\dots$
- **Iterasi ke-$k$:**
  $$i = 2^{2^{k-1}}$$

Secara umum untuk sembarang konstanta $c > 1$:
$$i = 2^{c^{k-1}}$$

#### **Penurunan Jumlah Iterasi $k$:**
Gelung akan berhenti ketika nilai $i$ melampaui $n$:
$$2^{c^{k-1}} > n$$

Terapkan logaritma basis 2 pada kedua ruas:
$$c^{k-1} > \log_2 n$$

Terapkan logaritma basis $c$ pada kedua ruas:
$$k - 1 > \log_c(\log_2 n) \iff k > \log_c(\log_2 n) + 1$$

Oleh karena itu, kuantitas iterasi $k$ berbanding lurus dengan logaritma ganda:
$$k = \Theta(\log_c(\log_2 n)) \implies T(n) \in \Theta(\log \log n)$$

#### **Tabel Komparasi Pembaruan Variabel Kontrol:**

| Jenis Pembaruan (*Update Rule*) | Contoh Operasi | Barisan Nilai $i$ setelah $k$ Iterasi | Kelas Kompleksitas Waktu |
| :--- | :--- | :--- | :---: |
| **Aritmetika Tunggal** | $i = i + 1$ | $1, 2, 3, \dots, k$ | **$\Theta(n)$** |
| **Aritmetika Skalar** | $i = i + c$ | $1, 1+c, 1+2c, \dots$ | **$\Theta(n)$** |
| **Geometris (Perkalian)** | $i = i \times c$ | $1, c, c^2, c^3, \dots, c^{k-1}$ | **$\Theta(\log n)$** |
| **Eksponensial (Pemangkatan)** | $i = \text{pow}(i, c)$ | $2, 2^c, 2^{c^2}, \dots, 2^{c^{k-1}}$ | **$\Theta(\log \log n)$** |

> [!tip] Intisari Pertumbuhan Variabel Kontrol
> Semakin agresif pembaruan nilai variabel kontrol $i$, semakin sedikit iterasi yang diperlukan untuk mencapai batas $n$, dan semakin kecil (semakin efisien) kompleksitas waktunya. Pertumbuhan nilai $i$ yang eksponensial menghasilkan jumlah iterasi yang logaritmik ganda ($\log \log n$).

---

### Kuis Interaktif Subbab 7: Pola Pembaruan Variabel Kontrol Non-Linier: Logaritmik & Eksponensial

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-07.html]]

---

## **8. Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)**

Program dunia nyata jarang sekali hanya terdiri dari satu gelung murni. Algoritme riil adalah perpaduan antara pernyataan sekuensial, percabangan kondisional (`if`), dan beberapa lapis gelung.

### **8.1 Teorema Aturan Penjumlahan Asimtotik (Rule of Sum)**

Ketika suatu algoritme memiliki beberapa blok kode yang dieksekusi secara berurutan, kompleksitas waktu keseluruhannya **ditentukan oleh blok yang memiliki laju pertumbuhan paling tinggi (suku dominan)**.

![[analgor-iteratif-loop-majemuk-suku-dominan-19.png]]
> **Gambar 4.19:** Analisis program majemuk multi-gelung: penggabungan gelung sekuensial dan bersarang menghasilkan fungsi polinomial, di mana suku kuadratik $n^2$ menundukkan suku-suku linier berorde lebih rendah.

Tinjau algoritme berikut:

```c
// Blok 1: Loop pertama (linier)
for (int i = 1; i <= n; i++) {
    // code O(1)
}

// Blok 2: Loop kedua (nested loop)
for (int i = 1; i <= n; i++) {
    for (int j = 1; j <= n; j++) {
        // code O(1)
    }
}

// Blok 3: Loop ketiga (linier)
for (int i = 1; i <= n; i++) {
    // code O(1)
}
```

#### **Tabel Dekonstruksi Waktu Eksekusi:**

| No. | Bagian Program | Biaya Satuan | Frekuensi Eksekusi | Total Biaya | Kelas Kompleksitas |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **1** | Loop pertama | $c_1$ | $n$ | $c_1 n$ | $\mathcal{O}(n)$ |
| **2** | Loop kedua (luar) | $c_2$ | $n$ | $c_2 n$ | $\mathcal{O}(n)$ |
| **3** | Loop kedua (dalam) | $c_3$ | $n \times n$ | $c_3 n^2$ | $\mathcal{O}(n^2)$ |
| **4** | Statement loop kedua | $c_4$ | $n \times n$ | $c_4 n^2$ | $\mathcal{O}(n^2)$ |
| **5** | Loop ketiga | $c_5$ | $n$ | $c_5 n$ | $\mathcal{O}(n)$ |

Total waktu eksekusi adalah penjumlahan seluruh bagian:
$$T(n) = c_1 n + c_2 n + c_3 n^2 + c_4 n^2 + c_5 n = (c_3 + c_4)n^2 + (c_1 + c_2 + c_5)n$$

Suku $n^2$ bertumbuh jauh lebih cepat dibanding $n$. Dalam analisis asimtotik, suku berorde lebih rendah diabaikan:
$$\max(\mathcal{O}(n), \mathcal{O}(n^2), \mathcal{O}(n)) = \mathcal{O}(n^2) \implies T(n) \in \Theta(n^2)$$

#### **Teorema Generalisasi Suku Dominan:**
Jika suatu algoritme terdiri dari $k$ bagian program yang dieksekusi berurutan dengan kompleksitas masing-masing $\mathcal{O}(f_1(n)), \mathcal{O}(f_2(n)), \dots, \mathcal{O}(f_k(n))$, maka:
$$T(n) \in \mathcal{O}\Big(\max\{f_1(n), f_2(n), \dots, f_k(n)\}\Big)$$

---

### **8.2 Dekonstruksi Program Campuran: Sekuensial, Nested Loop, dan Kondisional**

Tinjau program kompleks berikut yang menggabungkan seluruh variasi struktur kontrol:

```python
1  sum = 0
2  for i in range(n):                    # Outer loop (n kali)
3      sum = sum + A[i]                  # Sequential statement O(1)
4      for j in range(i):                # Inner loop (i kali)
5          if A[j] > A[i]:               # Conditional statement O(1)
6              process(A[j])             # Inner statement O(1)
```

![[analgor-iteratif-algoritme-campuran-solusi-20.png]]
> **Gambar 4.20:** Dekonstruksi analitis program campuran: pemisahan pernyataan sekuensial $\mathcal{O}(n)$ dan gelung bersarang dependen dengan percabangan kondisional $\mathcal{O}(n^2)$, menghasilkan kesimpulan akhir $\Theta(n^2)$.

#### **Analisis Empat Komponen Program:**
1. **Komponen 1: Operasi Mana yang Mewakili Beban Kerja Utama?**
   - Pekerjaan utama diwakili oleh pemanggilan fungsi `process(A[j])` yang dieksekusi saat kondisi $A[j] > A[i]$ bernilai `true`. Operasi ini berbiaya konstan $\mathcal{O}(1)$.
2. **Komponen 2: Berapa Kali Setiap Pernyataan Dieksekusi?**
   - Baris 1 (`sum = 0`): $1$ kali eksekusi $\implies \mathcal{O}(1)$.
   - Baris 2 (`for i in range(n)`): diulang sebanyak $n$ kali.
   - Baris 3 (`sum = sum + A[i]`): dieksekusi $n$ kali di dalam gelung luar $\implies n \times \mathcal{O}(1) = \mathcal{O}(n)$.
   - Baris 4 (`for j in range(i)`): untuk setiap $i$, gelung dalam berjalan sebanyak $i$ kali. Total iterasi seluruh siklus adalah:
     $$\sum_{i=0}^{n-1} i = \frac{n(n - 1)}{2} \implies \mathcal{O}(n^2)$$
   - Baris 5 (`if A[j] > A[i]`): dievaluasi sebanyak $\frac{n(n - 1)}{2}$ kali $\implies \mathcal{O}(n^2)$.
   - Baris 6 (`process(A[j])`): dieksekusi paling banyak $\frac{n(n - 1)}{2}$ kali (pada skenario terburuk saat kondisi selalu terpenuhi) $\implies \mathcal{O}(n^2)$.
3. **Komponen 3: Biaya Mana yang Harus Dijumlahkan?**
   - Karena inisialisasi, pernyataan sekuensial, dan gelung bersarang dieksekusi berurutan:
     $$T(n) = \mathcal{O}(1) + \mathcal{O}(n) + \mathcal{O}(n^2) = \mathcal{O}(n^2)$$
4. **Komponen 4: Ketergantungan Antar-Gelung:**
   - Gelung dalam `for j in range(i)` sepenuhnya bergantung pada variabel gelung luar $i$. Totalnya adalah deret aritmetika yang berujung pada suku kuadratik dominan $n^2$.

**Kesimpulan Akhir:**
Kompleksitas waktu program campuran tersebut adalah **$\Theta(n^2)$**.

---

### Kuis Interaktif Subbab 8: Komposisi Gelung Majemuk & Program Campuran (Mixed Structures)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-08.html]]

---

## **9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas**

Bagian ini membedah enam latihan soal analitis dan studi kasus rekayasa kelayakan algoritme (*algorithm feasibility analysis*) di bawah batasan perangkat keras nyata.

### **9.1 Latihan 1: Analisis Bubble Sort Sederhana**

Tinjau algoritme pengurutan Bubble Sort dalam bentuk pseudocode:

```
procedure f(list : array of items)
  loop = list.count;
  for i = 0 to loop - 1 do:
    for j = 0 to loop - 1 do:
      if list[j] > list[j + 1] then
        swap(list[j], list[j + 1])
        swapped = true
      end if
    end for
  end for
end procedure
```

![[analgor-iteratif-latihan-bubble-sort-solusi-21.png]]
> **Gambar 4.21:** Analisis kompleksitas waktu Bubble Sort sederhana: identifikasi operasi perbandingan dan pertukaran elemen, dekonstruksi dua gelung independen $n \times n$, dan penarikan kesimpulan $\Theta(n^2)$.

#### **Langkah-Langkah Analisis:**
1. **Operasi Dominan:**
   Operasi yang dominan adalah perbandingan elemen `list[j] > list[j+1]` serta operasi pertukaran `swap()`, yang keduanya berbiaya konstan $\mathcal{O}(1)$.
2. **Frekuensi Eksekusi Masing-Masing Pernyataan:**
   - `loop = list.count` $\implies 1$ kali $\implies \mathcal{O}(1)$.
   - Gelung luar (`for i = 0 to loop - 1`) $\implies n$ kali iterasi.
   - Gelung dalam (`for j = 0 to loop - 1`) $\implies n$ kali iterasi untuk setiap nilai $i$.
   - Total iterasi gelung dalam: $n \times n = n^2$ kali eksekusi.
   - Evaluasi percabangan `if list[j] > list[j+1]` $\implies n^2$ kali eksekusi.
   - Operasi `swap(...)` dan `swapped = true` $\implies \le n^2$ kali (tergantung keterurutan data masukan).
3. **Akumulasi Total Biaya:**
   $$T(n) = \mathcal{O}(1) + \mathcal{O}(n) + \mathcal{O}(n^2) + \mathcal{O}(n^2) + \mathcal{O}(n^2) = \mathcal{O}(n^2)$$
4. **Kesimpulan Asimtotik:**
   Suku dengan laju pertumbuhan tertinggi adalah $n^2$. Maka kompleksitas waktu algoritme adalah:
   $$T(n) \in \Theta(n^2)$$

---

### **9.2 Latihan 2: Pencocokan Pola String Naif (Naive String Matching)**

Diberikan program C++ untuk mencari indeks kemunculan pertama kali dari pola string $M$ di dalam teks string $N$ ($N \ge M$):

```cpp
void search(char* pat, char* txt) {
    int M = strlen(pat);
    int N = strlen(txt);
    
    for (int i = 0; i <= N - M; i++) {
        int j;
        for (j = 0; j < M; j++) {
            if (txt[i + j] != pat[j])
                break;
        }
        if (j == M)
            cout << "Pattern found at index " << i << endl;
    }
}
```

![[analgor-iteratif-latihan-string-matching-solusi-22.png]]
> **Gambar 4.22:** Analisis algoritme pencocokan pola string naif: perumusan batas iterasi luar $(N - M + 1)$ dan batas dalam $M$, menghasilkan kompleksitas kasus terburuk $\mathcal{O}((N - M + 1) \times M) \approx \mathcal{O}(NM)$.

#### **Langkah-Langkah Analisis:**
1. **Operasi Dominan:**
   Operasi perbandingan karakter `txt[i + j] != pat[j]` di dalam gelung dalam (*inner loop*). Operasi `strlen(pat)` berbiaya $\mathcal{O}(M)$ dan `strlen(txt)` berbiaya $\mathcal{O}(N)$ hanya dieksekusi satu kali di awal.
2. **Batas Iterasi Gelung:**
   - Gelung Luar: Berjalan dari $i = 0$ hingga $i = N - M \implies$ total **$N - M + 1$ iterasi**.
   - Gelung Dalam: Berjalan dari $j = 0$ hingga $j < M \implies$ maksimal **$M$ iterasi** untuk setiap nilai $i$ (dapat berhenti lebih awal jika terjadi ketidakcocokan karakter via `break`).
3. **Analisis Skenario Kasus Terburuk (*Worst Case*):**
   - Kasus terburuk terjadi ketika hampir semua karakter cocok hingga karakter terakhir dari pola (misalnya teks `txt = "AAAAAAAAAAAAAAAAAB"` dan pola `pat = "AAB"`).
   - Pada skenario ini, gelung dalam selalu mengeksekusi perbandingan sebanyak $M$ kali untuk setiap indeks $i$.
4. **Total Kompleksitas Waktu:**
   Total perbandingan karakter dalam kasus terburuk adalah:
   $$T(N, M) = (N - M + 1) \times M = NM - M^2 + M$$
   Dalam notasi Big-O yang disederhanakan:
   $$T(N, M) \in \mathcal{O}((N - M + 1) \times M) = \mathcal{O}(N \times M)$$

---

### **9.3 Latihan 3: Dekonstruksi Kode C Multi-Loop Majemuk**

Tinjau program C dengan struktur kontrol bertingkat berikut:

```c
for (int i = 0; i < n * n; i++) {
    for (int j = 1; j < m; j *= 2)
        printf("A");
    for (int j = 0; j < 2 * m; j += 2)
        printf("B");
}

for (int i = 0; i < n * m; i++)
    printf("C");
```

![[analgor-iteratif-latihan-kode-c-multiloop-23.png]]
> **Gambar 4.23:** Analisis kode C majemuk multi-loop: evaluasi gelung outer berbatas $n^2$, gelung inner geometris $\log m$, gelung inner sekuensial linier $m$, dan gelung sekuensial terpisah $nm$.

#### **Dekonstruksi Komponen demi Komponen:**
1. **Analisis Gelung Pertama (Outer Loop):**
   - Header: `for (int i = 0; i < n * n; i++)` $\implies$ berjalan sebanyak **$n^2$ kali**.
   - **Inner Loop 1:** `for (int j = 1; j < m; j *= 2)`
     Variabel $j$ diperbarui secara geometris dengan dikalikan 2. Banyaknya iterasi adalah $\lceil \log_2 m \rceil \implies \Theta(\log m)$.
   - **Inner Loop 2:** `for (int j = 0; j < 2 * m; j += 2)`
     Variabel $j$ bertambah 2 pada setiap iterasi dari $0$ hingga $< 2m$. Banyaknya iterasi adalah $\frac{2m}{2} = m \implies \Theta(m)$.
   - Karena Inner Loop 1 dan Inner Loop 2 berada secara sekuensial di dalam badan outer loop, jumlah beban kerja per iterasi outer loop adalah:
     $$\Theta(\log m) + \Theta(m) = \Theta(m)$$
     (karena fungsi linier $m$ mendominasi fungsi logaritmik $\log m$).
   - Total beban kerja Gelung Pertama:
     $$T_{\text{loop1}}(n, m) = n^2 \times (\log m + m) = \Theta(n^2 m)$$
2. **Analisis Gelung Kedua (Sequential Loop Terpisah):**
   - Header: `for (int i = 0; i < n * m; i++)`
   - Berjalan secara sekuensial terpisah sebanyak $n \times m$ kali $\implies T_{\text{loop2}}(n, m) = \Theta(nm)$.
3. **Total Kompleksitas Keseluruhan Program:**
   $$T(n, m) = T_{\text{loop1}}(n, m) + T_{\text{loop2}}(n, m) = \Theta(n^2 m) + \Theta(nm)$$
   Suku $n^2 m$ mendominasi suku $nm$, sehingga:
   $$T(n, m) \in \Theta(n^2 m)$$

---

### **9.4 Latihan 4: Perkalian Matriks Persegi Panjang (Tiga Gelung Bersarang)**

Diberikan algoritme perkalian dua matriks $A$ berukuran $n \times m$ dan $B$ berukuran $m \times p$ menghasilkan matriks $C$ berukuran $n \times p$:

```
Input: matrices A (n x m) and B (m x p)
C <- new matrix of size n x p
for i = 1 to n do
  for j = 1 to p do
    sum <- 0
    for k = 1 to m do
      sum <- sum + A[i][k] * B[k][j]
    end for
    C[i][j] <- sum
  end for
end for
Return C
```

![[analgor-iteratif-latihan-perkalian-matriks-24.png]]
> **Gambar 4.24:** Analisis algoritme perkalian matriks tiga gelung bersarang: penelusuran indeks $i$ ($n$), $j$ ($p$), dan $k$ ($m$), menghasilkan total perkalian skalar $n \cdot m \cdot p$ dan kompleksitas waktu $\Theta(nmp)$.

#### **Langkah-Langkah Analisis:**
1. **Topologi Struktur Kontrol:**
   Algoritme terdiri dari **tiga lapis gelung bersarang (*triple nested loops*)**:
   - Gelung terluar ($i$): berjalan dari $1$ sampai $n$ ($n$ iterasi baris matriks $A$).
   - Gelung menengah ($j$): berjalan dari $1$ sampai $p$ ($p$ iterasi kolom matriks $B$).
   - Gelung terdalam ($k$): berjalan dari $1$ sampai $m$ ($m$ iterasi akumulasi perkalian skalar).
2. **Identifikasi Operasi Dasar:**
   Operasi dasar adalah perkalian skalar dua bilangan $A[i][k] \times B[k][j]$ dan penambahan aritmetika `sum + ...` yang terletak pada gelung terdalam.
3. **Akumulasi Notasi Sigma:**
   $$T(n, m, p) = \sum_{i=1}^n \sum_{j=1}^p \sum_{k=1}^m 1 = \sum_{i=1}^n \sum_{j=1}^p m = \sum_{i=1}^n (p \times m) = n \times p \times m$$
4. **Kompleksitas Waktu Asimtotik:**
   $$T(n, m, p) \in \Theta(n \cdot m \cdot p)$$
   **Kasus Khusus Matriks Persegi ($n \times n$):**
   Jika matriks adalah bujur sangkar dengan $n = m = p$, maka:
   $$T(n) = n \times n \times n = \Theta(n^3)$$

---

### **9.5 Latihan 5: Rekayasa Algoritme Jumlah Faktor Pembagi Bilangan ($n \le 10^{12}$)**

Tinjau masalah rekayasa berikut:
> Rancanglah sebuah algoritme untuk menentukan jumlah faktor pembagi dari suatu bilangan bulat positif $n$.
> - **Contoh Masukan:** $n = 10 \implies$ Faktor pembagi: $\{1, 2, 5, 10\} \implies$ Keluaran: $4$.
> - **Batasan Masukan (*Input Constraint*):** $n \le 10^{12}$.
> - **Kapasitas Pemrosesan Server:** $10^8$ instruksi per detik.
> - **Batas Waktu (*Time Limit*):** $1$ detik.

![[analgor-iteratif-latihan-rancang-faktor-pembagi-25.png]]
> **Gambar 4.25:** Evaluasi kelayakan rekayasa penentuan faktor pembagi bilangan: komparasi kegagalan fatal pendekatan naif $\mathcal{O}(n)$ ($2.78$ jam) vs keberhasilan pendekatan optimal $\mathcal{O}(\sqrt{n})$ ($0.01$ detik).

#### **1. Evaluasi Pendekatan Naif (Brute Force):**
- **Logika Algoritme:** Melakukan iterasi dari $1$ sampai $n$ dan memeriksa apakah $n \pmod i == 0$.
  ```python
  count = 0
  for i in range(1, n + 1):
      if n % i == 0:
          count += 1
  ```
- **Kompleksitas Waktu:** $T(n) = \Theta(n)$.
- **Estimasi Waktu Eksekusi pada Batasan Puncak ($n = 10^{12}$):**
  $$\text{Jumlah Operasi} = 10^{12}$$
  $$\text{Waktu Eksekusi} = \frac{10^{12}\text{ operasi}}{10^8\text{ operasi/detik}} = 10^4\text{ detik} = \frac{10.000}{3.600} \approx 2.78\text{ jam}!$$
- **Evaluasi Kelayakan:** **GAGAL TOTAL (*Time Limit Exceeded / TLE*)**. Program melampaui batas waktu 1 detik sebesar hampir $10.000\times$ lipat.

#### **2. Perancangan Pendekatan Optimal ($\mathcal{O}(\sqrt{n})$):**
- **Wawasan Matematis:**
  Faktor pembagi selalu muncul berpasangan. Jika $d$ adalah pembagi dari $n$, maka $\frac{n}{d}$ pasti juga merupakan pembagi dari $n$. Titik balik simetri pasangan ini berada tepat pada nilai $\sqrt{n}$. Oleh karena itu, kita **hanya perlu memeriksa pembagi hingga $\lfloor \sqrt{n} \rfloor$**.
- **Logika Algoritme:**
  ```python
  count = 0
  i = 1
  while i * i <= n:
      if n % i == 0:
          if i * i == n:
              count += 1      # faktor kuadrat sempurna tunggal
          else:
              count += 2      # sepasang faktor: i dan n // i
      i += 1
  ```
- **Kompleksitas Waktu:** $T(n) = \Theta(\sqrt{n})$.
- **Estimasi Waktu Eksekusi pada Batasan Puncak ($n = 10^{12}$):**
  $$\text{Jumlah Operasi} = \sqrt{10^{12}} = 10^6\text{ operasi}$$
  $$\text{Waktu Eksekusi} = \frac{10^6\text{ operasi}}{10^8\text{ operasi/detik}} = 0.01\text{ detik}$$
- **Evaluasi Kelayakan:** **SUKSES PENUH**. Waktu eksekusi $0.01\text{ detik} \ll 1\text{ detik}$, program berjalan dengan sangat aman di bawah batas waktu server!

---

### **9.6 Latihan 6: Rekayasa Algoritme Menghitung $2^n$ di Bawah Batas Waktu 0.01 Detik**

Tinjau masalah rekayasa pemangkatan:
> Rancanglah sebuah algoritme untuk menghitung nilai $2^n$ tanpa menggunakan fungsi pemangkatan bawaan bahasa pemrograman (`pow()`).
> - **Contoh Masukan:** $n = 5 \implies$ Keluaran: $32$.
> - **Batasan Masukan:** $n \le 10^7$.
> - **Kapasitas Server:** $10^8$ instruksi per detik.
> - **Batas Waktu Super Ketat (*Strict Time Limit*):** **$0.01$ detik**.

![[analgor-iteratif-latihan-rancang-hitung-pangkat-26.png]]
> **Gambar 4.26:** Evaluasi rekayasa algoritme pemangkatan $2^n$: kegagalan perkalian berulang linier $\mathcal{O}(n)$ vs keunggulan mutlak algoritme Binary Exponentiation $\mathcal{O}(\log n)$ yang hanya membutuhkan $24$ operasi.

#### **Analisis Batas Operasi Maksimum yang Diizinkan:**
$$\text{Maksimum Operasi yang Boleh Dilakukan} = 0.01\text{ detik} \times 10^8\text{ ops/detik} = 10^6\text{ operasi}$$
Algoritme apapun yang membutuhkan lebih dari $10^6$ operasi dipastikan akan mengalami TLE (*Time Limit Exceeded*).

#### **1. Evaluasi Pendekatan Linier Iteratif ($\mathcal{O}(n)$):**
- **Logika Algoritme:** Mengalikan angka 1 dengan 2 sebanyak $n$ kali di dalam gelung.
  ```python
  res = 1
  for i in range(n):
      res = res * 2
  ```
- **Kompleksitas Waktu:** $T(n) = \Theta(n)$.
- **Estimasi Waktu pada $n = 10^7$:**
  $$\text{Jumlah Operasi} = 10^7$$
  $$\text{Waktu Eksekusi} = \frac{10^7}{10^8} = 0.1\text{ detik}$$
- **Evaluasi:** **GAGAL (*Time Limit Exceeded*)**. Waktu $0.1\text{ detik}$ melampaui batas $0.01\text{ detik}$ sebanyak $10\times$ lipat.

#### **2. Perancangan Pendekatan Optimal: Binary Exponentiation ($\mathcal{O}(\log n)$):**
- **Wawasan Matematis:**
  Kita dapat memanfaatkan representasi biner dari eksponen atau sifat pemangkatan berulang (*Square-and-Multiply*):
  $$2^n = \begin{cases} (2^{n/2})^2, & \text{jika } n \text{ genap} \\ 2 \times (2^{(n-1)/2})^2, & \text{jika } n \text{ ganjil} \end{cases}$$
- **Logika Algoritme Iteratif:**
  ```python
  def fast_power_two(n):
      base = 2
      result = 1
      while n > 0:
          if n % 2 == 1:
              result = result * base
          base = base * base
          n = n // 2
      return result
  ```
- **Kompleksitas Waktu:** Gelung membagi eksponen $n$ dengan 2 pada setiap iterasi $\implies T(n) = \Theta(\log_2 n)$.
- **Estimasi Waktu pada $n = 10^7$:**
  $$\log_2(10^7) = \log_2(10) \times 7 \approx 3.3219 \times 7 \approx 23.25 \implies \approx 24\text{ operasi!}$$
  $$\text{Waktu Eksekusi} = \frac{24\text{ operasi}}{10^8\text{ operasi/detik}} = 2.4 \times 10^{-7}\text{ detik} = 0.00000024\text{ detik}$$
- **Alternatif Manipulasi Bit (*Bitwise Shift*):**
  Untuk basis 2 murni dalam arsitektur komputer: `result = 1 << n` (dieksekusi dalam $\mathcal{O}(1)$ operasi instruksi CPU).
- **Evaluasi Kelayakan:** **LOLOS SEMPURNA**. Waktu $0.00000024\text{ detik}$ beribu-ribu kali lebih cepat daripada batas toleransi $0.01\text{ detik}$.

---

### Kuis Interaktif Subbab 9: Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 9** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p04-quiz-subbab-09.html]]

---

## **10. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul perkuliahan **Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif** ini bertujuan mentranslasikan konsep batas asimtotik teoretis ke dalam praktik pembacaan dan perhitungan performa kode program nyata. Ruang lingkup bahasan mencakup penetapan kerangka kerja analisis tujuh langkah (*Seven-Step Analysis Framework*), evaluasi gelung tunggal konstan $\Theta(1)$ dan linier $\Theta(n)$, kaidah penggabungan gelung sekuensial (*ADD costs*) vs bersarang (*MULTIPLY costs*), penyelesaian gelung bersarang dependen melalui Notasi Sigma dan deret aritmetika, anomali gelung tunggal kuadratik $\Theta(n^2)$ dan multivariat $\Theta(nm)$, pengaruh pembaruan variabel kontrol geometris $\Theta(\log n)$ dan eksponensial $\Theta(\log \log n)$, aturan suku dominan pada program campuran, serta evaluasi kelayakan komputasi algoritme di bawah batasan waktu CPU dan sumber daya server nyata.

### **Ringkasan per Subbab**

#### **1. Dari Batas Asimtotik Menuju Analisis Kode Riil**
Menjawab pertanyaan asal muasal fungsi $T(n)$ melalui dekonstruksi langsung baris kode program. Struktur kontrol algoritme mengendalikan seberapa sering suatu operasi dasar dieksekusi, yang kemudian ditransformasikan menjadi fungsi beban kerja matematis $T(n)$.

#### **2. Kerangka Kerja Analisis Algoritme Iteratif (Seven-Step Framework)**
Menetapkan metodologi baku empat pertanyaan analitis dan tujuh langkah terstandarisasi untuk mengekstrak kompleksitas dari kode sumber. Menegaskan aksioma bahwa kompleksitas dihitung dari laju pertumbuhan kerja terhadap ukuran input $n$, bukan semata menghitung banyaknya gelung fisik.

#### **3. Analisis Struktur Gelung Tunggal**
Menunjukkan bahwa ketiadaan gelung pada algoritme menghasilkan waktu konstan $\Theta(1)$ di mana beban kerja independen terhadap besarnya $n$. Sebaliknya, gelung tunggal dengan penambahan konstan menghasilkan pertumbuhan linier $\Theta(n)$ di mana waktu eksekusi berlipat ganda saat masukan digandakan.

#### **4. Gelung Sekuensial vs Bersarang: Prinsip ADD vs MULTIPLY**
Membedakan topologi gelung berurutan yang biayanya dijumlahkan ($T(n) = n + n = 2n \implies \Theta(n)$) dengan gelung bersarang independen yang biayanya dikalikan ($T(n) = n \times n = n^2 \implies \Theta(n^2)$). Menekankan syarat independensi di mana iterasi gelung dalam tidak boleh terikat pada variabel gelung luar.

#### **5. Gelung Bersarang Dependen & Formulasi Deret Aritmetika**
Menelaah gelung bersarang di mana batas iterasi inner loop berubah mengikuti variabel outer loop (seperti $j < i$ atau $j = i+1 \dots n$). Menggunakan Notasi Sigma dan rumus deret Gauss untuk membuktikan akumulasi beban $\frac{n(n-1)}{2} = \Theta(n^2)$. Mengungkap anomali bahwa satu gelung dengan batas $n^2$ memiliki kelas kompleksitas yang sama persis dengan gelung bersarang.

#### **6. Gelung Bersarang dengan Batas Multivariat**
Menganalisis algoritme dengan dimensi masukan berbeda pada baris ($n$) dan kolom ($m$), menurunkan formulasi total operasi $n \times m$ yang menghasilkan kelas kompleksitas waktu multivariat $\Theta(nm)$.

#### **7. Pola Pembaruan Variabel Kontrol Non-Linier**
Membuktikan bahwa pembaruan variabel kontrol $i = i + c$ tetap mempertahankan kelas linier $\Theta(n)$. Sebaliknya, perkalian ($i *= c$) dan pembagian ($i /= c$) menghasilkan laju logaritmik $\Theta(\log n)$, sedangkan pemangkatan berulang ($i = \text{pow}(i, c)$) menghasilkan pemotongan langkah super-cepat bertaraf logaritma ganda $\Theta(\log \log n)$.

#### **8. Komposisi Gelung Majemuk & Program Campuran**
Merumuskan Teorema Aturan Penjumlahan Asimtotik di mana total kompleksitas blok sekuensial ditentukan oleh nilai maksimum suku dominannya. Menerapkannya pada program campuran yang menyatukan pernyataan sekuensial, gelung bersarang dependen, dan percabangan kondisional.

#### **9. Pembahasan Latihan Komprehensif & Rekayasa Skalabilitas**
Memecahkan enam studi kasus terapan: Bubble Sort ($\Theta(n^2)$), Naive String Matching ($\mathcal{O}(NM)$), kode multi-loop bertingkat ($\Theta(n^2 m)$), perkalian matriks 3D ($\Theta(nmp)$), perancangan algoritme faktor pembagi bilangan optimal $\mathcal{O}(\sqrt{n})$ untuk meloloskan batas $n \le 10^{12}$, serta perancangan Binary Exponentiation $\mathcal{O}(\log n)$ untuk menembus batas waktu super ketat $0.01$ detik pada $n = 10^7$.

---

### **Poin Kunci**

> [!important] Poin Kunci & Formula Wajib Diingat
> 1. **Aksioma Beban Kerja:** Kompleksitas asimtotik ditentukan oleh **bagaimana frekuensi eksekusi operasi dasar tumbuh terhadap ukuran masukan $n$**, bukan sekadar menghitung kuantitas kata kunci gelung pada kode.
> 2. **Kaidah Gelung Sekuensial (*ADD Costs*):**
>    $$T(n) = T_1(n) + T_2(n) \implies \mathcal{O}(f(n)) + \mathcal{O}(g(n)) = \mathcal{O}(\max\{f(n), g(n)\})$$
> 3. **Kaidah Gelung Bersarang Independen (*MULTIPLY Costs*):**
>    $$T(n) = T_{\text{outer}}(n) \times T_{\text{inner}}(n) = n \times n = \Theta(n^2)$$
> 4. **Formula Deret Aritmetika Gelung Dependen:**
>    $$T(n) = \sum_{i=1}^n (n - i) = \sum_{k=1}^{n-1} k = \frac{n(n - 1)}{2} = \frac{n^2 - n}{2} \implies \Theta(n^2)$$
> 5. **Pembaruan Aritmetika:** $i = i + c$ atau $i = i - c \implies \Theta(n)$.
> 6. **Pembaruan Geometris:** $i = i \times c$ atau $i = i / c \implies \Theta(\log_c n) = \Theta(\log n)$.
> 7. **Pembaruan Eksponensial:** $i = \text{pow}(i, c) \implies \Theta(\log_c(\log n)) = \Theta(\log \log n)$.
> 8. **Skalabilitas & Batasan Server:** Jumlah operasi maksimum per detik pada server modern berkisar $10^8$ instruksi/detik. Algoritme $\mathcal{O}(n)$ gagal pada $n = 10^{12}$ ($2.78\text{ jam}$), namun algoritme $\mathcal{O}(\sqrt{n})$ sukses dalam $0.01\text{ detik}$ ($10^6\text{ ops}$).

---

### **Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Karakteristik Pola Struktur Kontrol Gelung**

| Pola Gelung | Struktur Pembaruan Variabel | Formulasi Matematis $T(n)$ | Kompleksitas Asimtotik | Contoh Kode / Kasus |
| :--- | :--- | :--- | :---: | :--- |
| **Tanpa Gelung** | Sekuensial lurus | $T(n) = c$ | **$\Theta(1)$** | Akses elemen larik $A[0] + A[n-1]$ |
| **Gelung Tunggal** | $i = i + 1$ atau $i = i + c$ | $T(n) = c \cdot n$ | **$\Theta(n)$** | Linear Search, traversal cetak array |
| **Gelung Sekuensial** | Berurutan terpisah | $T(n) = n + n = 2n$ | **$\Theta(n)$** | Dua loop `for` yang diletakkan berdampingan |
| **Gelung Bersarang Independen** | Gelung dalam berbatas tetap $n$ | $T(n) = n \times n = n^2$ | **$\Theta(n^2)$** | Pemrosesan grid matriks bujur sangkar |
| **Gelung Bersarang Dependen** | Gelung dalam berbatas $i$ | $T(n) = \frac{n(n-1)}{2}$ | **$\Theta(n^2)$** | Bubble Sort, Selection Sort, cek pasangan |
| **Single Loop Kuadratik** | Batas loop $n \times n$ | $T(n) = n^2$ | **$\Theta(n^2)$** | `for (int i = 0; i < n*n; i++)` |
| **Gelung Bersarang Multivariat** | Batas dimensi $n$ dan $m$ | $T(n, m) = n \times m$ | **$\Theta(nm)$** | Traversal matriks persegi panjang $n \times m$ |
| **Gelung Geometris** | $i = i \times c$ atau $i = i / c$ | $T(n) = \log_c n$ | **$\Theta(\log n)$** | Binary Search, pembagian interval |
| **Gelung Eksponensial** | $i = \text{pow}(i, c)$ | $T(n) = \log_c(\log n)$ | **$\Theta(\log \log n)$** | Pemangkatan variabel kontrol berulang |

#### **Tabel 2: Evaluasi Kelayakan Algoritme terhadap Kapasitas Server ($10^8$ ops/s)**

| Masalah Rekayasa | Batasan Masukan ($n$) | Batas Waktu | Pendekatan Naif & Estimasi Waktu | Pendekatan Optimal & Estimasi Waktu | Status Kelayakan |
| :--- | :---: | :---: | :--- | :--- | :---: |
| **Jumlah Faktor Pembagi** | $n \le 10^{12}$ | $1.0\text{ detik}$ | $\mathcal{O}(n) \implies 10^{12}\text{ ops} \approx 2.78\text{ jam}$ | $\mathcal{O}(\sqrt{n}) \implies 10^6\text{ ops} = 0.01\text{ detik}$ | **Optimal Lolos Mutlak** |
| **Pemangkatan $2^n$** | $n \le 10^7$ | $0.01\text{ detik}$ | $\mathcal{O}(n) \implies 10^7\text{ ops} = 0.1\text{ detik}$ | $\mathcal{O}(\log n) \implies 24\text{ ops} \approx 0.24\ \mu\text{s}$ | **Binary Exponentiation Lolos** |

---

### **Kesimpulan Bab**
Setelah mempelajari modul Pertemuan 4 ini, pembaca diharapkan mampu melakukan transisi penuh dari pemahaman teoretis batas fungsi menuju kemampuan analitis membedah kode program nyata. Pembaca wajib menguasai identifikasi operasi dominan, menerapkan prinsip penjumlahan (*ADD*) pada struktur sekuensial dan prinsip perkalian (*MULTIPLY*) pada struktur bersarang, menyelesaikan batas dependen menggunakan notasi Sigma deret aritmetika, mengenali pola pembaruan non-linier logaritmik dan log-logaritmik, serta mampu merancang arsitektur algoritme efisien ($\mathcal{O}(\sqrt{n})$ dan $\mathcal{O}(\log n)$) yang terbukti andal memenuhi batas waktu komputasi perangkat keras modern.

---

## **11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep hierarkis berikut merangkum seluruh sintesis arsitektural dan landasan matematika dari **Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif**, memetakan relasi antara kerangka kerja tujuh langkah, analisis struktur gelung tunggal dan bertingkat, formulasi deret Sigma, dinamika pembaruan variabel kontrol, komposisi struktur majemuk, hingga perancangan algoritme berkinerja tinggi di bawah batasan server nyata:

```mermaid
flowchart TD
    Root["<b>Kuliah 4: Analisis Kompleksitas Algoritme Iteratif</b>"]

    %% Branch 1: Kerangka Kerja Analisis Terstandarisasi
    Root --> B1["<b>1. Kerangka Kerja Analisis (7 Langkah)</b>"]
    B1 --> B1_1["<b>Empat Pertanyaan Penyelidikan</b><br/>Input &rarr; Input size n &rarr; Operasi dominan &rarr; Frekuensi eksekusi"]
    B1 --> B1_2["<b>Tujuh Langkah Analisis Terstandarisasi</b><br/>Ukuran n &rarr; Operasi dasar &rarr; Struktur kontrol &rarr; Hitung frekuensi &rarr;<br/>Rumuskan T(n) &rarr; Aproksimasi asimtotik &rarr; Tetapkan notasi formal"]
    B1 --> B1_3["<b>Aksioma Emas Analisis</b><br/>Kompleksitas dihitung dari pertumbuhan beban kerja terhadap n,<br/>BUKAN semata-mata menghitung banyaknya gelung fisik"]

    %% Branch 2: Struktur Gelung Tunggal
    Root --> B2["<b>2. Analisis Gelung Tunggal</b>"]
    B2 --> B2_1["<b>Kasus Tanpa Gelung (No Loop)</b><br/>Operasi independen terhadap besarnya n &rarr; T(n) = c &rarr; Theta(1)"]
    B2 --> B2_2["<b>Gelung Tunggal Linier</b><br/>Operasi konstan diulang n kali &rarr; T(n) = n &rarr; Theta(n)<br/>Ukuran masukan dua kali lipat melipatgandakan waktu"]

    %% Branch 3: Gelung Sekuensial vs Bersarang
    Root --> B3["<b>3. Gelung Sekuensial vs Bersarang</b>"]
    B3 --> B3_1["<b>Gelung Sekuensial (ADD Costs)</b><br/>Loop berurutan dijumlahkan: n + n = 2n &rarr; Theta(n)"]
    B3 --> B3_2["<b>Gelung Bersarang Independen (MULTIPLY Costs)</b><br/>Inner loop n kali untuk tiap outer loop: n &times; n &rarr; Theta(n^2)"]
    B3 --> B3_3["<b>Syarat Mutlak Independensi</b><br/>Aturan perkalian hanya sah jika iterasi inner tidak bergantung pada outer"]

    %% Branch 4: Gelung Bersarang Dependen & Notasi Sigma
    Root --> B4["<b>4. Gelung Bersarang Dependen & Sigma</b>"]
    B4 --> B4_1["<b>Batas Inner Loop Bergantung pada Outer</b><br/>Pola iterasi j < i: 0 + 1 + 2 + ... + (n-1) &rarr; n(n-1)/2 &rarr; Theta(n^2)"]
    B4 --> B4_2["<b>Formulasi Notasi Sigma Deret Gauss</b><br/>Sigma (n - i) dari i=1 ke n &rarr; Sigma k dari k=1 ke n-1 &rarr; (n^2 - n)/2"]
    B4 --> B4_3["<b>Anomali Single Loop Batas n^2</b><br/>for i < n*n: tepat satu gelung fisik tetapi berwaktu Theta(n^2)"]

    %% Branch 5: Gelung Multivariat & Pembaruan Non-Linier
    Root --> B5["<b>5. Gelung Multivariat & Dinamika Variabel</b>"]
    B5 --> B5_1["<b>Gelung Multivariat Batas n dan m</b><br/>Outer n kali &times; Inner m kali &rarr; T(n,m) = nm &rarr; Theta(nm)"]
    B5 --> B5_2["<b>Pembaruan Aritmetika: i = i + c</b><br/>Penambahan konstanta tetap menghasilkan linier Theta(n)"]
    B5 --> B5_3["<b>Pembaruan Geometris: i *= c atau i /= c</b><br/>Pemotongan eksponensial deret &rarr; k &le; log_c n + 1 &rarr; Theta(log n)"]
    B5 --> B5_4["<b>Pembaruan Eksponensial: i = pow(i, c)</b><br/>Pemangkatan bertingkat 2^(c^(k-1)) &rarr; Super-cepat Theta(log log n)"]

    %% Branch 6: Komposisi Majemuk & Aturan Penjumlahan
    Root --> B6["<b>6. Program Campuran & Suku Dominan</b>"]
    B6 --> B6_1["<b>Teorema Aturan Penjumlahan Asimtotik</b><br/>Blok sekuensial: max(O(f1), O(f2), ...) &rarr; Suku dominan tertinggi"]
    B6 --> B6_2["<b>Program Campuran (Mixed Structures)</b><br/>Inisialisasi O(1) + Sekuensial O(n) + Bersarang Dependen O(n^2) &rarr; Theta(n^2)"]

    %% Branch 7: Rekayasa Algoritme & Batasan Server
    Root --> B7["<b>7. Evaluasi Kelayakan & Batasan Server</b>"]
    B7 --> B7_1["<b>Kapasitas Server 10^8 Instruksi/Detik</b><br/>Batas waktu 1 detik: maks 10^8 ops | Batas 0.01 detik: maks 10^6 ops"]
    B7 --> B7_2["<b>Studi Kasus Faktor Pembagi (n &le; 10^12)</b><br/>Brute-force O(n) butuh 2.78 jam (GAGAL) &rarr; Optimal O(sqrt(n)) hanya 0.01 detik (SUKSES)"]
    B7 --> B7_3["<b>Studi Kasus Menghitung 2^n (n &le; 10^7)</b><br/>Iteratif linier O(n) butuh 0.1 detik (GAGAL) &rarr; Binary Exponentiation O(log n) butuh 0.24 &mu;s (SUKSES)"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
    style B6 fill:#f0fdfa,stroke:#0891b2,stroke-width:2px
    style B7 fill:#eef2ff,stroke:#4f46e5,stroke-width:2px
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari cabang **Kerangka Kerja Analisis (7 Langkah)** untuk memahami fondasi dekonstruksi algoritme dan aksioma bahwa kompleksitas dihitung dari pertumbuhan beban kerja terhadap $n$. Lanjutkan ke cabang **Analisis Gelung Tunggal** dan **Gelung Sekuensial vs Bersarang** untuk menguasai pembedaan fundamental antara prinsip penjumlahan (*ADD*) dan perkalian (*MULTIPLY*). Telusuri cabang **Gelung Bersarang Dependen & Sigma** untuk memahami perumusan deret aritmetika $\frac{n(n-1)}{2}$ dan anomali satu gelung batas $n^2$. Selanjutnya, pelajari cabang **Gelung Multivariat & Dinamika Variabel** guna menguasai pembaruan variabel non-linier logaritmik $\Theta(\log n)$ dan log-logaritmik $\Theta(\log \log n)$. Akhiri pembelajaran pada cabang **Program Campuran & Suku Dominan** dan **Evaluasi Kelayakan & Batasan Server** untuk melihat bagaimana konsep-konsep ini diintegrasikan ke dalam penyelesaian masalah rekayasa berkinerja tinggi ($\mathcal{O}(\sqrt{n})$ dan $\mathcal{O}(\log n)$) yang mampu beroperasi di bawah batasan waktu CPU riil.

---

## **12. Tag & Link Terkait**

- `#analisis-algoritme` `#kuliah-analgor` `#kom1303` `#ipb-university` `#kompleksitas-iteratif` `#iterative-algorithms` `#control-structure` `#basic-operations` `#single-loop` `#sequential-loops` `#nested-loops` `#add-principle` `#multiply-principle` `#dependent-loops` `#notasi-sigma` `#deret-aritmetika` `#multivariate-complexity` `#geometric-increment` `#exponential-increment` `#logarithmic-growth` `#binary-exponentiation` `#feasibility-analysis`
- Catatan terkait di dalam vault: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul]], [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme]], [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)]], [[#📚 Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif|Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---

# **📚 Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini membedah arsitektur analitis dan formalisasi matematika dalam menganalisis **kompleksitas algoritme rekursif (*recursive algorithm complexity*)**. Penyelidikan dimulai dari dekonstruksi dua pilar rekursi (*base case* dan *recursive case*), pemodelan siklus eksekusi tumpukan pemanggilan (*call stack*), hingga transformasi struktur rekursif menjadi **persamaan relasi rekurens (*recurrence relation*)** $T(n) = aT(n/b) + f(n)$. Pembahasan membandingkan secara komparatif paradigma Binary Search ($T(n) = T(n/2) + c$) dan Merge Sort ($T(n) = 2T(n/2) + n$). Selanjutnya, dikaji secara mendalam tiga metodologi penyelesaian relasi rekurens menuju bentuk tertutup (*closed-form*): (1) **Metode Pohon Rekursi (*Recursion Tree*)** untuk memvisualisasikan akumulasi biaya per level; (2) **Metode Substitusi (*Substitution Method*)** berbasis pembuktian induksi matematika; serta (3) **Teorema Master (*Master Theorem*)** sebagai jalan pintas analitis divide-and-conquer yang membandingkan laju pertumbuhan kerja percabangan rekursif ($n^{\log_b a}$) terhadap kerja pemrosesan di luar rekursi ($f(n)$). Modul dilengkapi dengan telaah syarat regularitas (*regularity condition*), analisis batas kegagalan Teorema Master, dekonstruksi 5 variasi soal rekurens klasik, rangkuman komprehensif, dan peta konsep visual hierarkis.

---

## **📑 Daftar Isi**

- [[#1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi]]
  - [[#1.1 Anatomi Esensial Algoritme Rekursif: Base Case vs Recursive Case]]
  - [[#1.2 Penelusuran Siklus Hidup Eksekusi Call Stack: Kasus sum(4)]]
  - [[#1.3 Transformasi Struktur Rekursif Menjadi Persamaan Waktu Eksekusi]]
- [[#2. Tipologi Relasi Rekurens (Recurrence Relations)]]
  - [[#2.1 Faktor Penentu Pembentukan Relasi Rekurens]]
  - [[#2.2 Studi Kasus 1: Algoritme Pencarian Biner (Binary Search)]]
  - [[#2.3 Studi Kasus 2: Algoritme Pengurutan Merge Sort]]
  - [[#2.4 Komparasi Analitis: Pembagian Sama, Rekurens Berbeda]]
  - [[#2.5 Generalisasi Bentuk Baku Divide-and-Conquer: T(n) = aT(n/b) + f(n)]]
- [[#3. Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)]]
  - [[#3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik]]
  - [[#3.2 Tiga Paradigma Utama Penyelesaian Rekurens]]
- [[#4. Metode Pohon Rekursi (Recursion Tree Method)]]
  - [[#4.1 Mekanisme Ekspansi Pohon Rekursi]]
  - [[#4.2 Studi Kasus Terperinci: T(n) = 2T(n/2) + c]]
  - [[#4.3 Generalisasi Beban Daun vs Beban Internal]]
- [[#5. Metode Substitusi & Pembuktian Induksi Matematika]]
  - [[#5.1 Empat Langkah Formal Metode Substitusi]]
  - [[#5.2 Studi Kasus Pembuktian: T(n) = 4T(n/2) + n in O(n^3)]]
- [[#6. Asal-Muasal Matematis Teorema Master (Master Theorem)]]
  - [[#6.1 Urgensi Teorema Master sebagai Shortcut Analitis]]
  - [[#6.2 Dari Mana Datangnya Suku n^{log_b a}?]]
  - [[#6.3 Komparasi Kunci Dua Sumber Beban Kerja: n^{log_b a} vs f(n)]]
- [[#7. Tiga Kasus Utama Teorema Master (The Three Cases)]]
  - [[#7.1 Taksonomi Tiga Kasus Teorema Master]]
  - [[#7.2 Makna Fisis Konstanta Epsilon (Polynomial Gap)]]
- [[#8. Studi Kasus Pembuktian Tiga Kasus Teorema Master]]
  - [[#8.1 Aplikasi Kasus 1: T(n) = 8T(n/2) + n^2 in Theta(n^3)]]
  - [[#8.2 Aplikasi Kasus 2: T(n) = 2T(n/2) + n in Theta(n log n)]]
  - [[#8.3 Aplikasi Kasus 3: T(n) = 2T(n/2) + n^2 in Theta(n^2)]]
- [[#9. Batasan & Syarat Keberlakuan Teorema Master]]
  - [[#9.1 Kriteria Rekurens yang Memenuhi Syarat]]
  - [[#9.2 Kasus-Kasus yang Tidak Dapat Diselesaikan dengan Teorema Master]]
- [[#10. Pembahasan Komprehensif Latihan Soal Teorema Master]]
  - [[#10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik]]
  - [[#10.2 Pembahasan Terperinci Soal 1 hingga 5]]
- [[#11. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci]]
  - [[#Tabel Perbandingan Komprehensif]]
  - [[#Kesimpulan Bab]]
- [[#12. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#13. Tag & Link Terkait]]

---

## **1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi**

Berbeda dengan paradigma komputasi iteratif yang bertumpu pada pengulangan gelung sekuensial (seperti `for` dan `while`), paradigma **rekursi (*recursion*)** memecahkan masalah komputasi berskala besar dengan cara mereduksi masalah tersebut menjadi satu atau beberapa submasalah yang bertipe sama tetapi berukuran lebih kecil, lalu memanggil fungsi dirinya sendiri secara berulang.

### **1.1 Anatomi Esensial Algoritme Rekursif: Base Case vs Recursive Case**

Setiap fungsi rekursif yang sah secara semantik wajib memiliki dua blok logika mutlak:

![[analgor-rekursif-anatomi-base-recursive-case-01.png]]
> **Gambar 5.1:** Anatomi fundamental algoritme rekursif: pemisahan tegas antara Kasus Dasar (*Base Case*) sebagai kondisi terminasi dan Kasus Rekursif (*Recursive Case*) yang memanggil fungsi dirinya sendiri pada ukuran masukan yang lebih kecil.

Tinjau algoritme penjumlahan bilangan bulat dari $1$ hingga $n$:

```python
def sum(n):
    if n == 0:
        return 0
    return n + sum(n - 1)
```

1. **Kasus Dasar (*Base Case*):**
   - **Kondisi:** `if n == 0: return 0`
   - **Fungsi:** Menetapkan kondisi henti (*stopping condition*) dari rekursi. Tanpa *base case*, program akan terjerumus ke dalam pemanggilan rekursif tanpa batas (*infinite recursion*) yang berujung pada kegagalan memori *stack overflow*.
2. **Kasus Rekursif (*Recursive Case*):**
   - **Instruksi:** `return n + sum(n - 1)`
   - **Fungsi:** Memanggil kembali fungsi yang sama dengan argumen masukan yang telah tereduksi ($n - 1$), lalu mengombinasikan hasilnya dengan nilai saat ini.

> [!info] Definisi Algoritme Rekursif
> *A recursive algorithm solves a problem by solving smaller instances of the same problem.*
> Algoritme rekursif menyelesaikan suatu masalah komputasi global dengan mengorkestrasikan penyelesaian instance-instance lokal yang lebih kecil dari masalah yang sama.

---

### **1.2 Penelusuran Siklus Hidup Eksekusi Call Stack: Kasus $\text{sum}(4)$**

Untuk memahami bagaimana beban komputasi diakumulasikan, mari kita telusuri apa yang sesungguhnya terjadi pada memori komputer ketika fungsi `sum(4)` dijalankan:

![[analgor-rekursif-rantai-pemanggilan-sum4-02.png]]
> **Gambar 5.2:** Rantai pemanggilan fungsi rekursif untuk $n = 4$: urutan pemanggilan tumpukan (*forward phase*) dari `sum(4)` hingga mencapai `sum(0)` (base case) dan alur perambatan balik (*unwinding phase*).

#### **Alur Eksekusi Fase Maju (*Forward Unfolding*):**
- $\text{sum}(4)$: karena $4 \ne 0$, ia melakukan operasi `return 4 + sum(3)`. Eksekusi tertahan menunggu hasil $\text{sum}(3)$.
- $\text{sum}(3)$: karena $3 \ne 0$, ia melakukan operasi `return 3 + sum(2)`. Eksekusi tertahan menunggu hasil $\text{sum}(2)$.
- $\text{sum}(2)$: karena $2 \ne 0$, ia melakukan operasi `return 2 + sum(1)`. Eksekusi tertahan menunggu hasil $\text{sum}(1)$.
- $\text{sum}(1)$: karena $1 \ne 0$, ia melakukan operasi `return 1 + sum(0)`. Eksekusi tertahan menunggu hasil $\text{sum}(0)$.
- $\text{sum}(0)$: evaluasi kondisi $0 == 0$ bernilai `true` $\implies$ **Base Case tercapai!** Mengembalikan nilai $0$ tanpa melakukan pemanggilan baru.

#### **Alur Perambatan Balik (*Backward Unwinding*):**
- $\text{sum}(1) = 1 + 0 = 1$
- $\text{sum}(2) = 2 + 1 = 3$
- $\text{sum}(3) = 3 + 3 = 6$
- $\text{sum}(4) = 4 + 6 = 10$ (Hasil akhir diserahkan ke pemanggil utama).

> [!important] Prinsip Perhitungan Beban Rekursif
> **Pada algoritme rekursif, kita wajib memperhitungkan dua komponen beban kerja secara simultan:**
> $$\text{Total Kerja} = \text{Pekerjaan pada Current Call} + \text{Pekerjaan pada Recursive Call}$$

---

### **1.3 Transformasi Struktur Rekursif Menjadi Persamaan Waktu Eksekusi**

Bagaimana cara mengubah rantai pemanggilan fungsi di atas menjadi sebuah model matematika deterministik? Kita memecah fungsi rekursif menjadi dua komponen aljabar:

![[analgor-rekursif-pemecahan-running-time-03.png]]
> **Gambar 5.3:** Dekonstruksi aljabar waktu eksekusi rekursif: pemisahan pekerjaan pemanggilan saat ini (*work in current call* bernilai konstan $c$) dan pekerjaan delegasi rekursif (*recursive work* $T(n-1)$) membentuk persamaan rekurens $T(n) = T(n-1) + c$.

1. **Pekerjaan pada Pemanggilan Saat Ini (*Current Call Work*):**
   - Melakukan evaluasi percabangan `if n == 0` dan satu operasi penambahan aritmetika $n + \dots$. Operasi ini berbiaya konstan, kita notasikan sebagai **$c$** (atau $\mathcal{O}(1)$).
2. **Pekerjaan pada Pemanggilan Rekursif (*Recursive Call Work*):**
   - Memanggil fungsi yang sama dengan ukuran masukan $n - 1$. Waktu eksekusi dari submasalah ini dinyatakan sebagai **$T(n - 1)$**.

Dengan menjumlahkan kedua komponen tersebut, kita memperoleh **Persamaan Relasi Rekurens (*Recurrence Relation*)**:
$$T(n) = T(n - 1) + c, \quad \text{untuk } n > 0$$
dengan kondisi batas (*base case*):
$$T(0) = c_0 = \Theta(1)$$

> [!info] Definisi Relasi Rekurens
> **A recurrence describes the running time of a recursive algorithm in terms of smaller inputs.**
> Relasi rekurens adalah persamaan atau pertidaksamaan matematis yang mendeskripsikan fungsi waktu eksekusi $T(n)$ suatu algoritme dalam bentuk nilai fungsi dirinya sendiri pada masukan berukuran lebih kecil.

---

### Kuis Interaktif Subbab 1: Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-01.html]]

---

## **2. Tipologi Relasi Rekurens (Recurrence Relations)**

Bentuk topologi pemanggilan rekursif secara langsung mengendalikan struktur persamaan matematis waktu eksekusi $T(n)$.

### **2.1 Faktor Penentu Pembentukan Relasi Rekurens**

![[analgor-rekursif-variasi-bentuk-rekurensi-04.png]]
> **Gambar 5.4:** Tipologi pembentukan relasi rekurens: tiga variasi arsitektur rekursi (satu pemanggilan subtraktif $n-1$, satu pemanggilan pembagian $n/2$, dan dua pemanggilan pembagian $n/2$) beserta faktor penentu persamaannya.

Secara formal, bentuk persamaan $T(n)$ ditentukan oleh tiga parameter fundamental:
1. **Kuantitas Pemanggilan Rekursif ($a$):** Berapa banyak cabang pemanggilan rekursif (*recursive calls*) yang dieksekusi pada setiap langkah?
2. **Skala Submasalah ($b$ atau reduksi):** Berapa ukuran data masukan yang diumpankan ke masing-masing submasalah? Apakah tereduksi secara subtraktif ($n - 1$) atau terbagi secara fraksional ($n / b$)?
3. **Pekerjaan di Luar Rekursi ($f(n)$):** Berapa banyak instruksi komputasi non-rekursif yang dijalankan pada level saat ini (seperti inisialisasi, partisi, perbandingan, dan penggabungan/merge)?

#### **Tiga Variasi Arsitektur Dasar:**
- **Variasi 1 (Satu pemanggilan subtraktif $n - 1$):**
  $$T(n) = T(n - 1) + c$$
- **Variasi 2 (Satu pemanggilan pembagian $n / 2$):**
  $$T(n) = T(n / 2) + c$$
- **Variasi 3 (Dua pemanggilan pembagian $n / 2$):**
  $$T(n) = 2T(n / 2) + c$$

---

### **2.2 Studi Kasus 1: Algoritme Pencarian Biner (Binary Search)**

Tinjau implementasi rekursif dari algoritme Binary Search:

```c
int binarySearch(int[] A, int left, int right, int x) {
    if (left > right) 
        return -1;
    
    int mid = (left + right) / 2;
    
    if (A[mid] == x) 
        return mid;
    else if (x < A[mid]) 
        return binarySearch(A, left, mid - 1, x);
    else 
        return binarySearch(A, mid + 1, right, x);
}
```

![[analgor-rekursif-studi-kasus-binary-search-05.png]]
> **Gambar 5.5:** Analisis pembentukan relasi rekurens pada Binary Search rekursif: identifikasi satu pemanggilan rekursif cabang aktif, pemotongan ukuran submasalah menjadi $n/2$, dan pekerjaan non-rekursif konstan.

Mari kita jawab tiga pertanyaan analitis terstandarisasi:
1. **Berapa banyak pemanggilan rekursif yang dieksekusi?**
   Meskipun terdapat dua baris pemanggilan rekursif pada blok `if-else`, struktur percabangan bersifat eksklusif mutual. Pada setiap pemanggilan, **hanya SATU (*one*)** cabang rekursif yang dieksekusi (antara sub-larik kiri ATAU sub-larik kanan). Jadi, $a = 1$.
2. **Berapa ukuran masing-masing submasalah?**
   Indeks tengah `mid` membelah ruang pencarian menjadi dua bagian yang sama besar, sehingga ukuran submasalah adalah **$n / 2$** (faktor pembagi $b = 2$).
3. **Berapa banyak pekerjaan di luar rekursi?**
   Menghitung `mid`, mengevaluasi kondisi `left > right`, dan membandingkan `A[mid] == x` adalah operasi skalar berbiaya **konstan $c$** ($\mathcal{O}(1)$).

**Relasi Rekurens Binary Search:**
$$T(n) = T(n / 2) + c$$

---

### **2.3 Studi Kasus 2: Algoritme Pengurutan Merge Sort**

Tinjau implementasi rekursif dari algoritme Merge Sort:

```c
void mergeSort(int[] A, int left, int right) {
    if (left >= right) 
        return;
    
    int mid = (left + right) / 2;
    
    mergeSort(A, left, mid);          // urutkan paruh kiri
    mergeSort(A, mid + 1, right);      // urutkan paruh kanan
    
    merge(A, left, mid, right);        // gabungkan kedua paruh
}
```

![[analgor-rekursif-studi-kasus-merge-sort-06.png]]
> **Gambar 5.6:** Analisis pembentukan relasi rekurens pada Merge Sort: pemanggilan dua cabang rekursif independen berukuran $n/2$ dan biaya penggabungan linear $\Theta(n)$ pada fungsi `merge`.

Mari kita terapkan tiga pertanyaan yang sama:
1. **Berapa banyak pemanggilan rekursif yang dieksekusi?**
   Algoritme mengeksekusi pemanggilan `mergeSort` untuk paruh kiri DAN paruh kanan secara berurutan. Keduanya selalu dipanggil. Jadi, **$a = 2$**.
2. **Berapa ukuran masing-masing submasalah?**
   Masing-masing submasalah memproses separuh dari larik masukan, yaitu berukuran **$n / 2$** ($b = 2$).
3. **Berapa banyak pekerjaan di luar rekursi?**
   Operasi di luar rekursi didominasi oleh prosedur `merge(A, left, mid, right)`. Prosedur ini membandingkan dan menyalin elemen dari kedua paruh larik secara sekuensial, yang membutuhkan waktu linier proporsional terhadap ukuran larik, yaitu **$\Theta(n)$**.

**Relasi Rekurens Merge Sort:**
$$T(n) = 2T(n / 2) + n$$

---

### **2.4 Komparasi Analitis: Pembagian Sama, Rekurens Berbeda**

Kedua algoritme di atas sama-sama membagi masukan menjadi dua bagian sama besar ($n/2$), namun menghasilkan struktur relasi rekurens yang sangat kontras:

![[analgor-rekursif-komparasi-binary-vs-merge-07.png]]
> **Gambar 5.7:** Tabel komparasi struktural Binary Search vs Merge Sort: meskipun sama-sama membagi data sebesar $n/2$, perbedaan kuantitas cabang rekursif dan biaya non-rekursif menghasilkan relasi rekurens yang sepenuhnya berbeda.

| Parameter Karakteristik | Binary Search (Pencarian Biner) | Merge Sort (Pengurutan Gabung) |
| :--- | :---: | :---: |
| **Teknik Algoritme** | Eliminasi ruang pencarian | Divide and Conquer murni |
| **Jumlah Cabang Rekursif ($a$)** | **$1$** (hanya mengejar cabang sasaran) | **$2$** (kedua cabang wajib diproses) |
| **Ukuran Masing-Masing Submasalah** | $n / 2$ | $n / 2$ |
| **Pekerjaan di Luar Rekursi ($f(n)$)** | **$1$** (konstan: hitung mid & komparasi) | **$n$** (linier: prosedur merge dua array) |
| **Formula Relasi Rekurens** | **$T(n) = T(n / 2) + 1$** | **$T(n) = 2T(n / 2) + n$** |

> [!important] Intisari Relasi Rekurens
> **The recurrence captures the structure of the recursive algorithm.**
> Bentuk fungsi $T(n)$ mencerminkan topologi arsitektural dari algoritme rekursif secara sempurna. Nilai kuantitas pemanggilan cabang rekursif ($a$), faktor reduksi ukuran submasalah ($b$), dan kuantitas pekerjaan di luar rekursi ($f(n)$) secara bersama-sama mengunci perilaku pertumbuhan algoritme.

---

### **2.5 Generalisasi Bentuk Baku Divide-and-Conquer: $T(n) = aT(n/b) + f(n)$**

Dari dekonstruksi kasus-kasus di atas, sains komputasi menetapkan bentuk kanonikal baku (*standard canonical form*) untuk algoritme bertipe Divide-and-Conquer:

![[analgor-rekursif-bentuk-umum-rekurensi-08.png]]
> **Gambar 5.8:** Generalisasi bentuk baku relasi rekurens divide-and-conquer $T(n) = aT(n/b) + f(n)$: dekonstruksi parameter $a$ (jumlah submasalah), $n/b$ (skala submasalah), dan $f(n)$ (pekerjaan non-rekursif).

$$T(n) = a \, T\left(\frac{n}{b}\right) + f(n)$$

di mana parameter pembentuknya didefinisikan sebagai:
- **$a \ge 1$:** Kuantitas submasalah rekursif (*number of recursive calls*) yang dibangkitkan pada setiap langkah pemisahan.
- **$b > 1$:** Faktor pembagian skala masukan (*subproblem shrinkage factor*), di mana setiap submasalah berukuran $n / b$.
- **$f(n)$:** Biaya kerja komputasi non-rekursif (*outside work*) yang dialokasikan untuk membagi masalah (*divide step*) dan menyatukan kembali solusi submasalah (*combine step*).

---

### Kuis Interaktif Subbab 2: Tipologi Relasi Rekurens (Recurrence Relations)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-02.html]]

---

## **3. Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)**

Setelah berhasil merumuskan relasi rekurens seperti $T(n) = 2T(n/2) + n$, muncul tantangan matematis berikutnya: apakah analisis sudah selesai?

### **3.1 Relasi Rekurens Belum Menjawab Kompleksitas Asimtotik**

> [!warning] Relasi Rekurens Bukan Jawaban Akhir (*A Recurrence Is Not Yet the Complexity*)
> Persamaan $T(n) = 2T(n/2) + n$ mendeskripsikan waktu eksekusi secara sirkular (rekursif) dalam bentuk dirinya sendiri. Bentuk ini **TIDAK SECARA LANGSUNG MEMBERITAHU KITA** bagaimana laju pertumbuhan waktu eksekusi ketika $n$ melesat menuju tak hingga ($n \to \infty$).

![[analgor-rekursif-rekurens-bukan-kompleksitas-09.png]]
> **Gambar 5.9:** Urgensi transformasi dari relasi rekurens menuju bentuk tertutup (*closed-form*): relasi rekurens $T(n) = 2T(n/2)+n$ wajib diselesaikan secara matematis untuk mengungkap kurva pertumbuhan asimtotik sebenarnya $\Theta(n \log n)$.

Tujuan akhir dari analisis algoritme rekursif adalah **menyelesaikan (*solve*) relasi rekurens** tersebut untuk memperoleh **bentuk tertutup (*closed-form solution*)**, yakni formula matematika murni tanpa suku rekursif $T(\cdot)$, yang kemudian diabstraksikan ke dalam notasi asimtotik baku seperti:
$$T(n) = \Theta(n \log n)$$

---

### **3.2 Tiga Paradigma Utama Penyelesaian Rekurens**

Terdapat tiga metode matematis standar yang digunakan dalam literatur ilmu komputer untuk menyelesaikan relasi rekurens:

![[analgor-rekursif-tiga-metode-penyelesaian-10.png]]
> **Gambar 5.10:** Tiga paradigma penyelesaian relasi rekurens: Pohon Rekursi (*Recursion Tree* untuk melihat pola), Metode Substitusi (*Substitution* untuk membuktikan pola via induksi), dan Teorema Master (*Master Theorem* sebagai rumus jalan pintas).

```mermaid
flowchart TD
    Rec["<b>Relasi Rekurens</b><br/>T(n) = a T(n/b) + f(n)"] --> M1["<b>1. Recursion Tree</b><br/><i>See the pattern</i><br/>Visualisasi grafis beban per level"]
    Rec --> M2["<b>2. Substitution Method</b><br/><i>Prove the pattern</i><br/>Tebak solusi & buktikan via induksi"]
    Rec --> M3["<b>3. Master Theorem</b><br/><i>Recognize known pattern</i><br/>Shortcut matematis baku"]

    M1 --> Sol["<b>Kompleksitas Asimtotik</b><br/>&Theta;(g(n)) atau O(g(n))"]
    M2 --> Sol
    M3 --> Sol

    style Rec fill:#0f172a,stroke:#38bdf8,stroke-width:2px,color:#ffffff
    style M1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style M2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style M3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style Sol fill:#ecfdf5,stroke:#059669,stroke-width:2px
```

1. **Metode Pohon Rekursi (*Recursion Tree Method*):**
   - **Filosofi:** *"See the pattern"* (Melihat dan mengamati pola secara visual).
   - **Mekanisme:** Mengekspansi pemanggilan rekursif ke dalam struktur pohon bercabang, menghitung biaya pada setiap level secara horizontal, lalu menjumlahkan biaya seluruh level secara vertikal.
2. **Metode Substitusi (*Substitution Method*):**
   - **Filosofi:** *"Prove the pattern"* (Membuktikan kebenaran hipotesis pola secara rigor).
   - **Mekanisme:** Menebak bentuk solusi batas atas/bawah, mengasumsikan hipotesis induksi berlaku untuk submasalah lebih kecil, lalu membuktikan keabsahan konstanta menggunakan induksi matematika formal.
3. **Teorema Master (*Master Theorem*):**
   - **Filosofi:** *"Recognize a known pattern"* (Mengenali pola kanonikal baku divide-and-conquer).
   - **Mekanisme:** Menggunakan teorema jalan pintas (*cookbook recipe*) dengan membandingkan orde suku rekursif $n^{\log_b a}$ terhadap fungsi kerja eksternal $f(n)$.

---

### Kuis Interaktif Subbab 3: Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup (Closed-Form)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-03.html]]

---

## **4. Metode Pohon Rekursi (Recursion Tree Method)**

Metode pohon rekursi adalah pendekatan intuitif terbaik untuk memahami bagaimana beban komputasi terdistribusi di antara simpul-simpul pemanggilan fungsi.

### **4.1 Mekanisme Ekspansi Pohon Rekursi**

Tinjau relasi rekurens:
$$T(n) = 2T(n / 2) + c$$
di mana setiap pemanggilan rekursif membagi masalah menjadi dua submasalah berukuran $n/2$ dan mengeksekusi beban kerja konstan $c$ di luar rekursi.

![[analgor-rekursif-pohon-rekursi-ekspansi-11.png]]
> **Gambar 5.11:** Mekanisme ekspansi bertingkat pohon rekursi untuk $T(n) = 2T(n/2) + c$: dari simpul akar $T(n)$ berbiaya $c$ di Level 0, bercabang menjadi dua simpul $T(n/2)$ di Level 1, hingga empat simpul $T(n/4)$ di Level 2.

- **Level 0 (Akar / Root):** Ukuran masalah $= n$. Memiliki 1 simpul dengan biaya komputasi mandiri $= c$.
- **Level 1:** Ukuran masalah $= n/2$. Bercabang menjadi 2 simpul anak, masing-masing menanggung biaya $c$. Total biaya Level 1 $= c + c = 2c$.
- **Level 2:** Ukuran masalah $= n/4$. Masing-masing simpul Level 1 membelah menjadi 2 anak, menghasilkan $2^2 = 4$ simpul. Total biaya Level 2 $= 4 \times c = 4c$.
- $\dots$
- **Level $\ell$:** Menghasilkan $2^\ell$ simpul, masing-masing berukuran $n / 2^\ell$ dengan total biaya level $= 2^\ell \cdot c$.

---

### **4.2 Studi Kasus Terperinci: $T(n) = 2T(n/2) + c$**

Mari kita selidiki contoh konkret untuk ukuran awal $n = 8$:

![[analgor-rekursif-pohon-rekursi-solusi-n8-12.png]]
> **Gambar 5.12:** Perhitungan analitis lengkap pohon rekursi untuk $n = 8$: tabel jumlah node dan beban kerja per level, kedalaman pohon $\ell = \log_2 n$, serta generalisasi deret geometri $c(2n-1) = \Theta(n)$.

#### **Tabel Penelusuran Level untuk $n = 8$:**

| Level ($\ell$) | Ukuran Masalah per Node | Kuantitas Node di Level Ini | Beban Kerja per Node | Total Beban Kerja di Level Ini |
| :---: | :---: | :---: | :---: | :---: |
| **0** | $8$ | $1 = 2^0$ | $c$ | $c$ |
| **1** | $4$ | $2 = 2^1$ | $c$ | $2c$ |
| **2** | $2$ | $4 = 2^2$ | $c$ | $4c$ |
| **3** | $1$ (*Base Case*) | $8 = 2^3$ | $c$ | $8c$ |

Total pekerjaan untuk $n = 8$:
$$T(8) = c + 2c + 4c + 8c = (1 + 2 + 4 + 8)c = 15c$$

Perhatikan bahwa angka $15$ mencerminkan **jumlah seluruh simpul (*total number of nodes*)** di dalam pohon rekursi.

#### **Generalisasi Matematis untuk Sembarang $n$:**
1. **Kedalaman Pohon Rekursi ($\ell$):**
   Ekspansi pohon berhenti saat ukuran submasalah tereduksi menjadi $1$ (*base case*):
   $$\frac{n}{2^\ell} = 1 \iff 2^\ell = n \iff \ell = \log_2 n$$
2. **Kuantitas Simpul pada Level Daun Paling Bawah (*Leaves*):**
   Jumlah simpul pada level terakhir ($\ell = \log_2 n$) adalah:
   $$\text{Jumlah Daun} = 2^\ell = 2^{\log_2 n} = n$$
3. **Akumulasi Penjumlahan Beban Seluruh Level:**
   $$T(n) = c + 2c + 4c + \dots + n c = c \cdot \sum_{i=0}^{\log_2 n} 2^i$$
   Menggunakan rumus jumlah deret geometri berhingga $\sum_{i=0}^k r^i = \frac{r^{k+1} - 1}{r - 1}$ dengan rasio $r = 2$:
   $$\sum_{i=0}^{\log_2 n} 2^i = 2^{\log_2 n + 1} - 1 = 2 \cdot 2^{\log_2 n} - 1 = 2n - 1$$
   Maka total waktu eksekusi eksak adalah:
   $$T(n) = c(2n - 1) = 2cn - c$$

#### **Penetapan Kompleksitas Asimtotik:**
Mengabaikan faktor konstanta $2c$ dan $-c$:
$$T(n) \in \Theta(n)$$

---

### **4.3 Generalisasi Beban Daun vs Beban Internal**

> [!important] Wawasan Krusial (*Key Takeaway*)
> Mengapa kompleksitas $T(n) = 2T(n/2) + c$ menghasilkan **$\Theta(n)$** dan **BUKAN $\Theta(n \log n)$**?
> Amati distribusi bebannya:
> - Di level akar (Level 0), beban kerja hanya $c$.
> - Di level daun (Level 3), beban kerja melonjak menjadi $8c$ ($n \cdot c$).
> Beban kerja per level bertambah secara geometris ($c \to 2c \to 4c \to \dots \to n c$). Sebagian besar beban komputasi terkonsentrasi pada **simpul-simpul daun paling bawah (*leaves dominate the work*)**. Jumlah total simpul pada pohon biner penuh berdaun $n$ adalah $2n - 1$, sehingga total pekerjaan berbanding lurus linier dengan $n$.

---

### Kuis Interaktif Subbab 4: Metode Pohon Rekursi (Recursion Tree Method)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-04.html]]

---

## **5. Metode Substitusi & Pembuktian Induksi Matematika**

Metode pohon rekursi sangat baik untuk menerka pola, namun sering kali kurang rigor dalam pembuktian formal. Untuk memastikan batas asimtotik sahih secara matematis, digunakan **Metode Substitusi (*Substitution Method*)**.

### **5.1 Empat Langkah Formal Metode Substitusi**

Metode substitusi beroperasi melalui empat tahap terstruktur:
1. **Langkah 1: Tebak Bentuk Solusi (*Guess the form of the solution*):** Mengamati pola (misalnya dari sketsa pohon rekursi) dan mengajukan tebakan batas asimtotik, misal $T(n) \in \mathcal{O}(g(n))$.
2. **Langkah 2: Susun Hipotesis Induksi (*Assume the induction hypothesis*):** Mengasumsikan bahwa ketaksamaan berlaku untuk seluruh ukuran yang lebih kecil dari $n$ (misal untuk $n/2$ atau $n-1$).
3. **Langkah 3: Substitusikan ke Persamaan Rekurens (*Substitute into the recurrence*):** Mengganti suku rekursif pada relasi dengan hipotesis induksi.
4. **Langkah 4: Buktikan Ketaksamaan Matematis (*Show the inequality*):** Memanipulasi aljabar untuk membuktikan bahwa ketaksamaan tebakan semula terpenuhi untuk konstanta $c > 0$ dan ambang batas $n \ge n_0$.

---

### **5.2 Studi Kasus Pembuktian: $T(n) = 4T(n/2) + n \in \mathcal{O}(n^3)$**

Diberikan relasi rekurens:
$$T(n) = 4T\left(\frac{n}{2}\right) + n, \quad \text{dengan } T(1) = \Theta(1)$$

Buktikan secara formal menggunakan metode substitusi bahwa $T(n) \in \mathcal{O}(n^3)$.

![[analgor-rekursif-metode-substitusi-induksi-13.png]]
> **Gambar 5.13:** Prosedur pembuktian metode substitusi untuk $T(n) = 4T(n/2) + n$: tebakan solusi $\mathcal{O}(n^3)$, substitusi hipotesis induksi, derivasi pertidaksamaan aljabar, dan pemilihan konstanta $c=1, n_0=2$.

#### **Prosedur Pembuktian Langkah demi Langkah:**

1. **Langkah 1: Tebakan Solusi (*Guess*)**
   Kita menduga bahwa $T(n) \in \mathcal{O}(n^3)$. Berdasarkan definisi formal Big-O, ini berarti kita wajib membuktikan bahwa terdapat konstanta $c > 0$ sedemikian hingga:
   $$T(n) \le c n^3, \quad \forall n \ge n_0$$

2. **Langkah 2: Hipotesis Induksi (*Induction Hypothesis*)**
   Asumsikan bahwa ketaksamaan tersebut berlaku untuk ukuran masukan yang lebih kecil, secara khusus untuk nilai $n / 2$:
   $$T\left(\frac{n}{2}\right) \le c \left(\frac{n}{2}\right)^3, \quad \text{untuk suatu konstanta } c > 0 \text{ dan } n \ge n_0 \ge 2$$

3. **Langkah 3: Substitusi ke Relasi Rekurens**
   Substitusikan hipotesis induksi ke dalam persamaan $T(n)$:
   $$T(n) = 4 T\left(\frac{n}{2}\right) + n \le 4 \cdot \left[ c \left(\frac{n}{2}\right)^3 \right] + n$$
   Sederhanakan suku aljabar:
   $$T(n) \le 4 \cdot c \cdot \frac{n^3}{8} + n = \frac{4}{8} c n^3 + n = \frac{1}{2} c n^3 + n$$

4. **Langkah 4: Buktikan Ketaksamaan Sasaran**
   Tujuan akhir kita adalah membuktikan bahwa ekspresi di atas tidak melampaui $c n^3$:
   $$\frac{1}{2} c n^3 + n \le c n^3$$
   Kurangkan kedua ruas dengan $\frac{1}{2} c n^3$:
   $$n \le c n^3 - \frac{1}{2} c n^3 \iff n \le \frac{1}{2} c n^3$$
   Bagi kedua ruas dengan $n$ (karena $n > 0$):
   $$1 \le \frac{1}{2} c n^2$$

5. **Penetapan Konstanta Valid:**
   Pilih konstanta $c = 1$ dan ambang batas $n_0 = 2$.
   Mari kita verifikasi untuk semua $n \ge 2$:
   $$\frac{1}{2} \cdot (1) \cdot n^2 \ge \frac{1}{2} \cdot 1 \cdot (2^2) = \frac{1}{2} \cdot 4 = 2$$
   Karena $2 \ge 1$, maka ketaksamaan $1 \le \frac{1}{2} c n^2$ terbukti **BENAR** untuk seluruh $n \ge 2$.

**Kesimpulan Formal:**
Dengan menetapkan $c = 1$ dan $n_0 = 2$, ketaksamaan $T(n) \le c n^3$ berlaku untuk seluruh $n \ge n_0$. Terbukti secara sah bahwa:
$$T(n) \in \mathcal{O}(n^3)$$

---

### Kuis Interaktif Subbab 5: Metode Substitusi & Pembuktian Induksi Matematika

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-05.html]]

---

## **6. Asal-Muasal Matematis Teorema Master (Master Theorem)**

Meskipun metode substitusi sangat tangguh, kita tetap harus menebak bentuk solusi terlebih dahulu. Apakah ada metode analitis langsung yang dapat menyelesaikan relasi rekurens tanpa perlu menebak atau menggambar pohon rekursi berulang kali?

### **6.1 Urgensi Teorema Master sebagai Shortcut Analitis**

![[analgor-rekursif-urgensi-teorema-master-14.png]]
> **Gambar 5.14:** Urgensi Teorema Master (*Master Theorem*) sebagai rumus pintas analitis untuk bentuk baku divide-and-conquer $T(n) = aT(n/b) + f(n)$: menentukan kompleksitas asimtotik langsung dari parameter $a, b,$ dan $f(n)$.

> [!info] Definisi Teorema Master
> **Master Theorem provides a cookbook shortcut for analyzing common forms of divide-and-conquer recurrences.**
> Teorema Master adalah instrumen matematis yang memungkinkan penentuan batas asimtotik secara instan untuk relasi rekurens bertipe $T(n) = aT(n/b) + f(n)$ melalui perbandingan analitis antara dua sumber beban komputasi.

---

### **6.2 Dari Mana Datangnya Suku $n^{\log_b a}$?**

Dalam seluruh literatur Teorema Master, suku mistis **$n^{\log_b a}$** selalu menjadi poros pembanding utama. Dari manakah asal muasal rumus ini?

![[analgor-rekursif-asal-muasal-n-log-b-a-15.png]]
> **Gambar 5.15:** Penurunan matematis suku $n^{\log_b a}$: penelusuran kedalaman pohon $k = \log_b n$ dan akumulasi jumlah daun $a^k = a^{\log_b n} = n^{\log_b a}$ melalui sifat identitas logaritma.

Mari kita bedah pohon rekursi umum untuk $T(n) = a T(n/b) + f(n)$:
1. **Kedalaman Pohon Rekursi ($k$):**
   Ukuran submasalah pada level $k$ adalah $\frac{n}{b^k}$. Pohon berhenti ketika ukuran submasalah mencapai basis $1$:
   $$\frac{n}{b^k} = 1 \iff b^k = n \iff k = \log_b n$$
2. **Kuantitas Simpul Daun pada Level Terakhir ($a^k$):**
   Setiap simpul selalu membelah menjadi $a$ anak. Maka pada level terdalam ($k = \log_b n$), jumlah daun total adalah:
   $$\text{Jumlah Daun} = a^k = a^{\log_b n}$$
3. **Penerapan Sifat Identitas Logaritma:**
   Berdasarkan teorema aljabar logaritma klasik:
   $$x^{\log_y z} = z^{\log_y x}$$
   Dengan menetapkan $x = a, y = b, z = n$, kita peroleh kesetaraan mutlak:
   $$a^{\log_b n} = n^{\log_b a}$$

> [!important] Arti Fisis Suku $n^{\log_b a}$
> Suku $n^{\log_b a}$ merepresentasikan **kuantitas submasalah dasar (*leaves*) yang dihasilkan oleh percabangan rekursif sampai mencapai base case**. Suku ini mencerminkan total beban kerja intrinsik yang disumbangkan murni oleh struktur rekursi!

---

### **6.3 Komparasi Kunci Dua Sumber Beban Kerja: $n^{\log_b a}$ vs $f(n)$**

Dalam persamaan $T(n) = a T(n/b) + f(n)$, terdapat kompetisi antara **dua kutub beban kerja**:

![[analgor-rekursif-komparasi-dua-sumber-kerja-16.png]]
> **Gambar 5.16:** Pertarungan dua sumber beban kerja komputasi: Beban Kerja Rekursif ($n^{\log_b a}$ pada daun) vs Beban Kerja di Luar Rekursi ($f(n)$ pada akar dan simpul internal).

1. **Beban Kerja Rekursif (*Recursive Work*):**
   - Diwakili oleh suku **$n^{\log_b a}$**.
   - Berasal dari struktur percabangan fungsi rekursif (akumulasi seluruh daun di level terbawah).
2. **Beban Kerja di Luar Rekursi (*Outside Work / Non-recursive Work*):**
   - Diwakili oleh fungsi **$f(n)$**.
   - Berasal dari pekerjaan partisi dan penggabungan (*divide and combine*) yang dilakukan pada setiap simpul internal pohon.

#### **Pertanyaan Kunci Teorema Master (*The Key Comparison*):**
$$\text{\textbf{Which grows faster: recursive work }} (n^{\log_b a}) \text{ \textbf{or outside work }} (f(n)) \text{\textbf{?}}$$
Jawaban atas pertarungan laju pertumbuhan inilah yang melahirkan **Tiga Kasus Teorema Master**.

---

### Kuis Interaktif Subbab 6: Asal-Muasal Matematis Teorema Master (Master Theorem)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-06.html]]

---

## **7. Tiga Kasus Utama Teorema Master (The Three Cases)**

Berdasarkan perbandingan laju pertumbuhan antara $n^{\log_b a}$ dan $f(n)$, Teorema Master mengklasifikasikan perilaku asimtotik ke dalam tiga kasus:

![[analgor-rekursif-tiga-kasus-teorema-master-17.png]]
> **Gambar 5.17:** Taksonomi visual Tiga Kasus Teorema Master: Kasus 1 (Beban Rekursif Mendominasi di Daun), Kasus 2 (Beban Seimbang di Seluruh Level), dan Kasus 3 (Beban di Luar Rekursi Mendominasi di Akar).

---

### **7.1 Taksonomi Tiga Kasus Teorema Master**

#### **Kasus 1: Beban Rekursif Mendominasi (*Recursive Work Dominates*)**
- **Kondisi Perbandingan:**
  $$n^{\log_b a} > f(n)$$
- **Syarat Formal Matematis:**
  $$f(n) = \mathcal{O}(n^{\log_b a - \epsilon}), \quad \text{untuk suatu konstanta } \epsilon > 0$$
- **Interpretasi Geometris:**
  Pohon rekursi melebar sangat cepat ke samping. Kuantitas daun di level bawah meledak begitu masif sehingga pekerjaan di daun mendominasi seluruh total pekerjaan sistem. Kontribusi pekerjaan di level atas menjadi tidak signifikan.
- **Hasil Solusi Asimtotik:**
  $$T(n) = \Theta(n^{\log_b a})$$

---

#### **Kasus 2: Beban Seimbang (*Balanced Work Across Levels*)**
- **Kondisi Perbandingan:**
  $$n^{\log_b a} \approx f(n)$$
- **Syarat Formal Matematis:**
  $$f(n) = \Theta(n^{\log_b a})$$
- **Interpretasi Geometris:**
  Laju percabangan rekursif dan pekerjaan di luar rekursi bertumbuh pada orde yang persis sama. Setiap level dari pohon rekursi memberikan kontribusi beban kerja yang relatif seragam. Karena terdapat tepat $\log_b n$ level horizontal, total beban kerja adalah hasil kali biaya per level dengan kedalaman pohon.
- **Hasil Solusi Asimtotik:**
  $$T(n) = \Theta(n^{\log_b a} \cdot \log n)$$

---

#### **Kasus 3: Beban di Luar Rekursi Mendominasi (*Outside Work Dominates*)**
- **Kondisi Perbandingan:**
  $$n^{\log_b a} < f(n)$$
- **Syarat Formal Matematis:**
  $$f(n) = \Omega(n^{\log_b a + \epsilon}), \quad \text{untuk suatu konstanta } \epsilon > 0$$
  **DITAMBAH Syarat Regularitas (*Regularity Condition*):**
  $$a \cdot f\left(\frac{n}{b}\right) \le c \cdot f(n), \quad \text{untuk suatu konstanta } c < 1 \text{ dan seluruh } n \text{ cukup besar}$$
- **Interpretasi Geometris:**
  Pekerjaan di luar rekursi ($f(n)$) tumbuh sangat masif. Beban terbesar terkonsentrasi tepat pada simpul akar (*root*) di Level 0. Beban kerja pada level-level di bawahnya menyusut secara geometris, sehingga total beban didominasi oleh akar.
- **Hasil Solusi Asimtotik:**
  $$T(n) = \Theta(f(n))$$

---

### **7.2 Makna Fisis Konstanta Epsilon ($\epsilon > 0$)**

> [!important] Syarat Kesenjangan Polinomial (*Polynomial Difference Gap*)
> Perhatikan keberadaan konstanta $\epsilon > 0$ pada Kasus 1 ($n^{\log_b a - \epsilon}$) dan Kasus 3 ($n^{\log_b a + \epsilon}$).
> Mengapa kita tidak cukup menyatakan $f(n) < n^{\log_b a}$ saja?
> Karena Teorema Master mensyaratkan adanya **kesenjangan polinomial yang ketat (*polynomial gap*)** antara kedua fungsi. Perbedaan laju pertumbuhan tidak boleh hanya sekadar faktor logaritmik $\log n$, melainkan harus sebesar faktor pangkat polinomial $n^\epsilon$ agar dominasi level daun atau akar dapat dijamin secara matematis.

---

### Kuis Interaktif Subbab 7: Tiga Kasus Utama Teorema Master (The Three Cases)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-07.html]]

---

## **8. Studi Kasus Pembuktian Tiga Kasus Teorema Master**

Mari kita bedah aplikasi praktis Teorema Master melalui tiga contoh representatif untuk masing-masing kasus.

### **8.1 Aplikasi Kasus 1: $T(n) = 8T(n/2) + n^2$**

Selesaikan relasi rekurens:
$$T(n) = 8 T\left(\frac{n}{2}\right) + n^2$$

![[analgor-rekursif-teorema-master-kasus-1-18.png]]
> **Gambar 5.18:** Penyelesaian Teorema Master Kasus 1 pada $T(n) = 8T(n/2) + n^2$: ekstraksi parameter, penghitungan $n^{\log_2 8} = n^3$, komparasi terhadap $f(n) = n^2$, dan kesimpulan akhir $\Theta(n^3)$.

#### **Prosedur Eksekusi 5 Langkah:**
1. **Langkah 1: Identifikasi Parameter**
   - $a = 8$ (jumlah submasalah)
   - $b = 2$ (faktor reduksi)
   - $f(n) = n^2$ (pekerjaan luar rekursi)
2. **Langkah 2: Hitung Suku Batas $n^{\log_b a}$**
   $$\log_b a = \log_2 8 = 3 \implies n^{\log_b a} = n^3$$
3. **Langkah 3: Bandingkan $f(n)$ dengan $n^{\log_b a}$**
   Bandingkan $n^3$ terhadap $f(n) = n^2$:
   $$n^2 = \mathcal{O}(n^{3 - \epsilon})$$
   Dengan memilih $\epsilon = 1 > 0$, syarat $n^2 = \mathcal{O}(n^{3 - 1}) = \mathcal{O}(n^2)$ terpenuhi secara sah. Fungsi $f(n)$ bertumbuh secara polinomial lebih lambat dibanding $n^3$.
4. **Langkah 4: Identifikasi Kasus**
   Sesuai dengan **Kasus 1: Beban Rekursif Mendominasi (*Recursive Work Dominates*)**.
5. **Langkah 5: Kesimpulan**
   $$T(n) = \Theta(n^{\log_b a}) = \Theta(n^3)$$

---

### **8.2 Aplikasi Kasus 2: $T(n) = 2T(n/2) + n$ (Kasus Merge Sort)**

Selesaikan relasi rekurens Merge Sort:
$$T(n) = 2 T\left(\frac{n}{2}\right) + n$$

![[analgor-rekursif-teorema-master-kasus-2-19.png]]
> **Gambar 5.19:** Penyelesaian Teorema Master Kasus 2 pada relasi Merge Sort $T(n) = 2T(n/2) + n$: parameter $a=2, b=2$ menghasilkan $n^{\log_2 2} = n$, yang seimbang terhadap $f(n) = n$, memunculkan faktor pengali logaritmik $\Theta(n \log n)$.

#### **Prosedur Eksekusi 5 Langkah:**
1. **Langkah 1: Identifikasi Parameter**
   - $a = 2$
   - $b = 2$
   - $f(n) = n$
2. **Langkah 2: Hitung Suku Batas $n^{\log_b a}$**
   $$\log_b a = \log_2 2 = 1 \implies n^{\log_b a} = n^1 = n$$
3. **Langkah 3: Bandingkan $f(n)$ dengan $n^{\log_b a}$**
   Bandingkan $n^{\log_b a} = n$ terhadap $f(n) = n$:
   $$f(n) = \Theta(n^{\log_b a}) = \Theta(n)$$
   Kedua fungsi memiliki laju pertumbuhan yang persis sama (seimbang).
4. **Langkah 4: Identifikasi Kasus**
   Sesuai dengan **Kasus 2: Beban Seimbang (*Balanced*)**.
5. **Langkah 5: Kesimpulan**
   $$T(n) = \Theta(n^{\log_b a} \cdot \log n) = \Theta(n \log n)$$

---

### **8.3 Aplikasi Kasus 3: $T(n) = 2T(n/2) + n^2$**

Selesaikan relasi rekurens:
$$T(n) = 2 T\left(\frac{n}{2}\right) + n^2$$

![[analgor-rekursif-teorema-master-kasus-3-20.png]]
> **Gambar 5.20:** Penyelesaian Teorema Master Kasus 3 pada $T(n) = 2T(n/2) + n^2$: pembuktian dominasi $f(n) = n^2$ atas $n^{\log_2 2} = n$, verifikasi syarat regularitas dengan konstanta $c = 1/2 < 1$, dan kesimpulan akhir $\Theta(n^2)$.

#### **Prosedur Eksekusi 6 Langkah:**
1. **Langkah 1: Identifikasi Parameter**
   - $a = 2$
   - $b = 2$
   - $f(n) = n^2$
2. **Langkah 2: Hitung Suku Batas $n^{\log_b a}$**
   $$\log_b a = \log_2 2 = 1 \implies n^{\log_b a} = n^1 = n$$
3. **Langkah 3: Bandingkan $f(n)$ dengan $n^{\log_b a}$**
   Bandingkan $n$ terhadap $f(n) = n^2$:
   $$f(n) = n^2 = \Omega(n^{1 + \epsilon})$$
   Dengan memilih $\epsilon = 1 > 0$, syarat $n^2 = \Omega(n^{1 + 1}) = \Omega(n^2)$ terpenuhi. Fungsi $f(n)$ bertumbuh secara polinomial lebih cepat dibanding $n$. Ini adalah kandidat kuat Kasus 3.
4. **Langkah 4: Uji Syarat Regularitas (*Check Regularity Condition*)**
   Kita wajib memeriksa apakah terdapat konstanta $c < 1$ sedemikian hingga:
   $$a \cdot f\left(\frac{n}{b}\right) \le c \cdot f(n)$$
   Mari kita hitung ruas kiri:
   $$a \cdot f\left(\frac{n}{b}\right) = 2 \cdot \left(\frac{n}{2}\right)^2 = 2 \cdot \frac{n^2}{4} = \frac{n^2}{2} = \frac{1}{2} n^2 = \frac{1}{2} f(n)$$
   Dengan memilih $c = \frac{1}{2}$, jelas bahwa $c < 1$, sehingga:
   $$2 \cdot f\left(\frac{n}{2}\right) \le \frac{1}{2} \cdot f(n)$$
   **Syarat regularitas terbukti terpenuhi!**
5. **Langkah 5: Identifikasi Kasus**
   Sesuai dengan **Kasus 3: Beban di Luar Rekursi Mendominasi (*Outside Work Dominates*)**.
6. **Langkah 6: Kesimpulan**
   $$T(n) = \Theta(f(n)) = \Theta(n^2)$$

---

### Kuis Interaktif Subbab 8: Studi Kasus Pembuktian Tiga Kasus Teorema Master

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-08.html]]

---

## **9. Batasan & Syarat Keberlakuan Teorema Master**

Meskipun Teorema Master adalah perkakas yang sangat elegan dan cepat, analis wajib memahami bahwa **Teorema Master TIDAK DAPAT MENYELESAIKAN SEMUA RELASI REKURENS**.

![[analgor-rekursif-batasan-teorema-master-21.png]]
> **Gambar 5.21:** Batasan penerapan Teorema Master: kriteria bentuk baku yang didukung vs contoh-contoh rekurens yang gagal memenuhi syarat (reduksi subtraktif $n-1$, ukuran submasalah akar $\sqrt{n}$, dan parameter non-konstan).

### **9.1 Kriteria Rekurens yang Memenuhi Syarat**

Teorema Master hanya sah digunakan jika relasi rekurens memenuhi seluruh kriteria berikut:
1. Bentuk persamaan harus presisi: $T(n) = aT(n/b) + f(n)$.
2. Nilai $a \ge 1$ harus berupa **konstanta skalar tetap** (tidak boleh bergantung pada variabel $n$).
3. Nilai $b > 1$ harus berupa **konstanta skalar tetap** (tidak boleh bergantung pada $n$).
4. Seluruh submasalah harus memiliki ukuran fraksional yang seragam ($n/b$).
5. Fungsi $f(n)$ harus bernilai asimtotik positif dan independen dari fungsi $T(\cdot)$.

---

### **9.2 Kasus-Kasus yang Tidak Dapat Diselesaikan dengan Teorema Master**

Berikut adalah contoh-contoh relasi rekurens yang **TIDAK BISA LANGSUNG** diselesaikan menggunakan Teorema Master:

| Contoh Relasi Rekurens | Alasan Kegagalan / Pelanggaran Syarat | Metode Alternatif yang Wajib Digunakan |
| :--- | :--- | :--- |
| **$T(n) = T(n - 1) + n$** | **Bukan pembagian fraksional:** Submasalah berukuran subtraktif $n - 1$, bukan $n / b$. | Metode Iterasi Terbalik (*Back-substitution*) atau Penjumlahan Deret Gauss $\implies \Theta(n^2)$. |
| **$T(n) = T(\sqrt{n}) + n$** | **Faktor pembagi tidak konstan:** Submasalah berukuran $\sqrt{n} = n^{1/2}$, bukan $n/b$ dengan $b > 1$ konstan. | Substitusi variabel $m = \log n$ atau Pohon Rekursi Khusus. |
| **$T(n) = 2T(n/2) + n \log n$** | **Kegagalan Celah Polinomial (*Polynomial Gap Failure*):** Rasio $f(n) / n^{\log_b a} = \log n$ bukan pangkat polinomial $n^\epsilon$. | Teorema Master Diperluas (*Extended Master Theorem*) $\implies \Theta(n \log^2 n)$. |
| **$T(n) = 2^n T(n/2) + n^n$** | **Parameter $a$ bukan konstanta:** Nilai $a = 2^n$ adalah fungsi eksponensial terhadap $n$. | Analisis Asimtotik Hirarkis / Metode Substitusi Khusus. |
| **$T(n) = 2T(n/2) + n(2 - \cos n)$** | **Pelanggaran Syarat Regularitas:** Fungsi $f(n)$ berosilasi liar sehingga tidak ada konstanta $c < 1$ yang memenuhi $af(n/b) \le cf(n)$. | Analisis Batas Atas dan Bawah Terpisah via Substitusi. |

> [!important] Kaidah Verifikasi
> *Master Theorem is powerful, but it does not solve every recurrence.*
> Selalu periksa nilai $a$, $b$, dan keberadaan celah polinomial $\epsilon > 0$ sebelum menerapkan Teorema Master.

---

### Kuis Interaktif Subbab 9: Batasan & Syarat Keberlakuan Teorema Master

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 9** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-09.html]]

---

## **10. Pembahasan Komprehensif Latihan Soal Teorema Master**

Bagian ini menyajikan dekonstruksi analitis menyeluruh terhadap lima soal latihan Teorema Master yang tercantum pada materi kuliah.

### **10.1 Tabel Matriks Penyelesaian 5 Masalah Rekurens Klasik**

![[analgor-rekursif-latihan-teorema-master-soal-22.png]]
> **Gambar 5.22:** Lembar soal latihan Teorema Master: lima relasi rekurens representatif yang menguji pemahaman seluruh kasus dan batasan teorema.

![[analgor-rekursif-latihan-teorema-master-jawaban-23.png]]
> **Gambar 5.23:** Matriks kunci jawaban resmi latihan Teorema Master: pemetaan parameter $a, b, f(n), n^{\log_b a}$, relasi batas, klasifikasi kasus, dan hasil akhir kompleksitas asimtotik.

Berikut adalah transkripsi tabel lengkap dalam format matematis presisi:

| No. | Relasi Rekurensi | $a$ | $b$ | $f(n)$ | $n^{\log_b a}$ | Relasi $f(n)$ thd $n^{\log_b a}$ | Kasus Teorema | Kompleksitas Asimtotik Akhir |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $T(n) = 3T(n/2) + n^2$ | $3$ | $2$ | $n^2$ | $n^{\log_2 3} \approx n^{1.585}$ | $\Omega(n^{\log_2 3 + \epsilon})$ | **Kasus 3** | **$\Theta(n^2)$** |
| **2** | $T(n) = 4T(n/2) + n^2$ | $4$ | $2$ | $n^2$ | $n^{\log_2 4} = n^2$ | $\Theta(n^2)$ | **Kasus 2** | **$\Theta(n^2 \log n)$** |
| **3** | $T(n) = T(n/2) + 2^n$ | $1$ | $2$ | $2^n$ | $n^{\log_2 1} = n^0 = 1$ | $\Omega(n^{0 + \epsilon})$ | **Kasus 3** | **$\Theta(2^n)$** |
| **4** | $T(n) = 2^n T(n/2) + n^n$ | $2^n$ | $2$ | $n^n$ | *Tidak Terdefinisi* | *Bukan Konstanta* | **Tidak Berlaku** | **Tidak Dapat Menggunakan TM** |
| **5** | $T(n) = 16T(n/4) + n$ | $16$ | $4$ | $n$ | $n^{\log_4 16} = n^2$ | $\mathcal{O}(n^{2 - \epsilon})$ | **Kasus 1** | **$\Theta(n^2)$** |

---

### **10.2 Pembahasan Terperinci Soal 1 hingga 5**

#### **Soal 1: $T(n) = 3T(n/2) + n^2$**
1. **Ekstraksi Parameter:** $a = 3$, $b = 2$, $f(n) = n^2$.
2. **Hitung $n^{\log_b a}$:**
   $$\log_2 3 \approx 1.58496 \implies n^{\log_b a} = n^{\log_2 3} \approx n^{1.585}$$
3. **Komparasi:** Bandingkan $f(n) = n^2$ terhadap $n^{1.585}$.
   Karena $2 > 1.585$, maka $f(n)$ bertumbuh secara polinomial lebih cepat daripada $n^{\log_2 3}$:
   $$f(n) = n^2 = \Omega(n^{\log_2 3 + \epsilon}), \quad \text{dengan } \epsilon = 2 - 1.585 = 0.415 > 0$$
4. **Uji Regularitas (Kasus 3):**
   $$a \cdot f\left(\frac{n}{b}\right) = 3 \cdot \left(\frac{n}{2}\right)^2 = \frac{3}{4} n^2 = \frac{3}{4} f(n)$$
   Dengan memilih $c = \frac{3}{4} < 1$, kondisi regularitas terpenuhi sempurna.
5. **Hasil:** Masuk ke dalam **Kasus 3** $\implies T(n) \in \Theta(n^2)$.

---

#### **Soal 2: $T(n) = 4T(n/2) + n^2$**
1. **Ekstraksi Parameter:** $a = 4$, $b = 2$, $f(n) = n^2$.
2. **Hitung $n^{\log_b a}$:**
   $$\log_2 4 = 2 \implies n^{\log_b a} = n^2$$
3. **Komparasi:** Bandingkan $f(n) = n^2$ terhadap $n^{\log_b a} = n^2$.
   Kedua fungsi memiliki orde pertumbuhan yang persis sama:
   $$f(n) = \Theta(n^{\log_b a}) = \Theta(n^2)$$
4. **Hasil:** Masuk ke dalam **Kasus 2** $\implies T(n) \in \Theta(n^2 \log n)$.

---

#### **Soal 3: $T(n) = T(n/2) + 2^n$**
1. **Ekstraksi Parameter:** $a = 1$, $b = 2$, $f(n) = 2^n$.
2. **Hitung $n^{\log_b a}$:**
   $$\log_2 1 = 0 \implies n^{\log_b a} = n^0 = 1$$
3. **Komparasi:** Bandingkan $f(n) = 2^n$ terhadap konstanta $1$.
   Fungsi eksponensial $2^n$ bertumbuh jauh melampaui sembarang fungsi polinomial:
   $$2^n = \Omega(n^{0 + \epsilon})$$
4. **Uji Regularitas (Kasus 3):**
   $$a \cdot f\left(\frac{n}{b}\right) = 1 \cdot 2^{n/2}$$
   Kita periksa apakah $2^{n/2} \le c \cdot 2^n$:
   $$\frac{2^{n/2}}{2^n} = 2^{-n/2} = \left(\frac{1}{\sqrt{2}}\right)^n$$
   Untuk $n \ge 2$, rasio ini $\le \frac{1}{2}$. Memilih $c = \frac{1}{2} < 1$ membuktikan bahwa syarat regularitas terpenuhi.
5. **Hasil:** Masuk ke dalam **Kasus 3** $\implies T(n) \in \Theta(2^n)$.

---

#### **Soal 4: $T(n) = 2^n T(n/2) + n^n$**
1. **Pemeriksaan Parameter:**
   - Parameter $a = 2^n$.
   - Parameter $b = 2$.
   - Parameter $f(n) = n^n$.
2. **Evaluasi Keberlakuan Teorema:**
   Syarat mutlak Teorema Master menetapkan bahwa **$a$ harus berupa konstanta tetap $\ge 1$**.
   Pada relasi ini, $a = 2^n$ adalah fungsi variabel yang terus membesar terhadap $n$.
3. **Hasil:** **Teorema Master TIDAK DAPAT DIGUNAKAN (*Not Applicable*)**.

---

#### **Soal 5: $T(n) = 16T(n/4) + n$**
1. **Ekstraksi Parameter:** $a = 16$, $b = 4$, $f(n) = n$.
2. **Hitung $n^{\log_b a}$:**
   $$\log_4 16 = 2 \implies n^{\log_b a} = n^2$$
3. **Komparasi:** Bandingkan $f(n) = n$ terhadap $n^2$.
   Fungsi linier $n$ bertumbuh secara polinomial lebih lambat dari fungsi kuadratik $n^2$:
   $$f(n) = n = \mathcal{O}(n^{2 - \epsilon}), \quad \text{dengan } \epsilon = 2 - 1 = 1 > 0$$
4. **Hasil:** Masuk ke dalam **Kasus 1** $\implies T(n) \in \Theta(n^{\log_b a}) = \Theta(n^2)$.

---

### Kuis Interaktif Subbab 10: Pembahasan Komprehensif Latihan Soal Teorema Master

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 10** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p05-quiz-subbab-10.html]]

---

## **11. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul perkuliahan **Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif** ini bertujuan membekali mahasiswa dengan penguasaan menyeluruh terhadap pemodelan matematika dan teknik penyelesaian relasi rekurens yang muncul pada algoritme berbasis rekursi. Ruang lingkup bahasan mencakup dekonstruksi anatomi rekursi (*base case* dan *recursive case*), pemodelan waktu komputasi tumpukan pemanggilan (*call stack*), pembentukan persamaan rekurens standar $T(n) = aT(n/b) + f(n)$, komparasi relasi rekurens Binary Search vs Merge Sort, visualisasi penyelesaian via Pohon Rekursi (*Recursion Tree*), formalisasi pembuktian via Metode Substitusi induksi matematika, penurunan asal muasal suku $n^{\log_b a}$, formulasi Tiga Kasus Teorema Master, pengujian syarat regularitas, hingga penegasan batasan kapan Teorema Master tidak dapat diterapkan.

### **Ringkasan per Subbab**

#### **1. Fondasi Algoritme Rekursif & Dinamika Pemanggilan Fungsi**
Algoritme rekursif memecahkan masalah melalui delegasi ke submasalah serupa yang lebih kecil, yang wajib ditopang oleh *base case* (kondisi henti) dan *recursive case*. Penelusuran tumpukan pemanggilan membuktikan bahwa waktu eksekusi total adalah akumulasi dari pekerjaan pada pemanggilan saat ini (*work in current call* berbiaya $c$) ditambah pekerjaan delegasi rekursif ($T(n-1)$), menghasilkan persamaan rekurens $T(n) = T(n-1) + c$.

#### **2. Tipologi Relasi Rekurens**
Bentuk relasi rekurens dikendalikan oleh tiga variabel: kuantitas cabang rekursif ($a$), ukuran submasalah ($n/b$), dan biaya di luar rekursi ($f(n)$). Komparasi mendalam antara Binary Search ($T(n) = T(n/2) + 1$) dan Merge Sort ($T(n) = 2T(n/2) + n$) membuktikan bahwa meskipun membagi masukan sama besar ($n/2$), struktur rekursi yang berbeda menghasilkan perilaku kompleksitas yang sepenuhnya berbeda. Seluruh algoritme Divide-and-Conquer digeneralisasikan ke dalam bentuk kanonikal $T(n) = aT(n/b) + f(n)$.

#### **3. Esensi Penyelesaian Rekurens Menuju Bentuk Tertutup**
Relasi rekurens belum menjawab laju pertumbuhan asimtotik karena masih berbentuk implisit-rekursif. Analis membutuhkan metode penyelesaian untuk memperoleh bentuk tertutup (*closed-form*). Tiga pendekatan standar yang digunakan adalah Pohon Rekursi (*melihat pola*), Metode Substitusi (*membuktikan pola*), dan Teorema Master (*mengenali pola baku*).

#### **4. Metode Pohon Rekursi**
Pohon rekursi mengekspansi pemanggilan fungsi menjadi struktur pohon bertingkat. Pada studi kasus $T(n) = 2T(n/2) + c$, kedalaman pohon terbukti $\log_2 n$ dan jumlah daun adalah $n$. Akumulasi total simpul menghasilkan deret geometri $c(2n-1) = \Theta(n)$, membuktikan bahwa ketika beban eksternal konstan, level daun paling bawah mendominasi total beban kerja.

#### **5. Metode Substitusi & Pembuktian Induksi Matematika**
Menyajikan metodologi rigor empat tahap: menebak bentuk solusi, menyusun hipotesis induksi, melakukan substitusi aljabar, dan menentukan konstanta pembatas. Diterapkan secara sukses untuk membuktikan bahwa relasi $T(n) = 4T(n/2) + n$ berada pada kelas $\mathcal{O}(n^3)$ dengan konstanta valid $c=1, n_0=2$.

#### **6. Asal-Muasal Matematis Teorema Master**
Membongkar rahasia suku pembanding $n^{\log_b a}$ sebagai kuantitas total simpul daun pada level terbawah pohon rekursi ($a^{\log_b n} = n^{\log_b a}$). Menetapkan bahwa Teorema Master pada hakikatnya adalah perbandingan laju pertumbuhan antara beban kerja percabangan rekursif di daun ($n^{\log_b a}$) melawan beban kerja non-rekursif di simpul atas ($f(n)$).

#### **7. Tiga Kasus Utama Teorema Master**
Merumuskan secara formal tiga skenario: Kasus 1 (beban rekursif mendominasi $\implies \Theta(n^{\log_b a})$), Kasus 2 (beban seimbang di seluruh level $\implies \Theta(n^{\log_b a} \log n)$), dan Kasus 3 (beban eksternal mendominasi $\implies \Theta(f(n))$). Menjelaskan bahwa konstanta $\epsilon > 0$ merepresentasikan kesenjangan polinomial yang wajib ada.

#### **8. Studi Kasus Pembuktian Tiga Kasus Teorema Master**
Menerapkan Teorema Master pada tiga contoh nyata: $8T(n/2) + n^2 \implies \Theta(n^3)$ (Kasus 1), $2T(n/2) + n \implies \Theta(n \log n)$ (Kasus 2), dan $2T(n/2) + n^2 \implies \Theta(n^2)$ (Kasus 3 lengkap dengan verifikasi syarat regularitas $c = 1/2 < 1$).

#### **9. Batasan & Syarat Keberlakuan Teorema Master**
Menegaskan kondisi batas di mana Teorema Master gagal: ukuran submasalah subtraktif ($n-1$), reduksi akar ($\sqrt{n}$), parameter cabang variabel ($a = 2^n$), ketiadaan celah polinomial ($n \log n$), serta pelanggaran syarat regularitas.

#### **10. Pembahasan Komprehensif Latihan Soal Teorema Master**
Menganalisis matriks solusi 5 soal klasik, termasuk pembuktian Kasus 3 pada fungsi eksponensial $T(n/2) + 2^n \implies \Theta(2^n)$ dan identifikasi kegagalan penerapan Teorema Master pada $2^n T(n/2) + n^n$.

---

### **Poin Kunci**

> [!important] Poin Kunci & Formula Wajib Diingat
> 1. **Bentuk Baku Divide-and-Conquer:**
>    $$T(n) = a \, T\left(\frac{n}{b}\right) + f(n), \quad (a \ge 1, b > 1)$$
> 2. **Identitas Daun Pohon Rekursi:**
>    $$\text{Jumlah Daun} = a^{\log_b n} = n^{\log_b a}$$
> 3. **Kasus 1 Teorema Master (Daun Mendominasi):**
>    $$\text{Jika } f(n) = \mathcal{O}(n^{\log_b a - \epsilon}) \implies T(n) = \Theta(n^{\log_b a})$$
> 4. **Kasus 2 Teorema Master (Beban Seimbang):**
>    $$\text{Jika } f(n) = \Theta(n^{\log_b a}) \implies T(n) = \Theta(n^{\log_b a} \cdot \log n)$$
> 5. **Kasus 3 Teorema Master (Akar Mendominasi):**
>    $$\text{Jika } f(n) = \Omega(n^{\log_b a + \epsilon}) \quad \text{dan} \quad a f\left(\frac{n}{b}\right) \le c f(n) \; (c < 1) \implies T(n) = \Theta(f(n))$$
> 6. **Relasi Binary Search vs Merge Sort:**
>    - Binary Search: $T(n) = T(n/2) + 1 \implies \Theta(\log n)$ (Kasus 2 dengan $n^{\log_2 1} = 1$).
>    - Merge Sort: $T(n) = 2T(n/2) + n \implies \Theta(n \log n)$ (Kasus 2 dengan $n^{\log_2 2} = n$).
> 7. **Kesenjangan Polinomial:** Perbedaan antara $f(n)$ dan $n^{\log_b a}$ harus berupa kelipatan faktor $n^\epsilon$ ($\epsilon > 0$), bukan semata faktor logaritmik $\log n$.

---

### **Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Tiga Metode Penyelesaian Relasi Rekurens**

| Dimensi Parameter | Pohon Rekursi (*Recursion Tree*) | Metode Substitusi (*Substitution*) | Teorema Master (*Master Theorem*) |
| :--- | :--- | :--- | :--- |
| **Ide Utama** | Visualisasi percabangan beban kerja level demi level. | Tebak bentuk solusi batas, lalu buktikan via induksi. | Rumus pintas (*shortcut*) analitis berbasis perbandingan orde. |
| **Kelebihan** | Sangat intuitif; memperlihatkan distribusi beban secara visual. | Sangat presisi, rigor, dan dapat menangani bentuk rekurens tak baku. | Sangat cepat; langsung menghasilkan batas ketat $\Theta$ dalam hitungan detik. |
| **Kekurangan** | Penjumlahan deret bisa menjadi sangat rumit secara aljabar. | Membutuhkan tebakan awal yang tepat; rawan salah di manipulasi aljabar. | Ruang lingkup terbatas; tidak bisa dipakai untuk relasi di luar bentuk baku. |
| **Kasus Penggunaan Terbaik** | Eksplorasi awal untuk menemukan pola tebakan solusi. | Membuktikan batas atas/bawah secara formal dalam publikasi/ujian. | Analisis cepat algoritme divide-and-conquer standar di industri dan kompetisi. |

#### **Tabel 2: Perbandingan Tiga Kasus Teorema Master**

| Dimensi Kasus | Relasi Matematis Pertumbuhan | Lokasi Dominasi Beban Kerja | Syarat Tambahan | Hasil Asimtotik $T(n)$ | Contoh Representatif |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Kasus 1** | $f(n)$ tumbuh polinomial lebih lambat dari $n^{\log_b a}$ | **Level Daun Terbawah (*Leaves*)** | Ada celah $\epsilon > 0$ | **$\Theta(n^{\log_b a})$** | $T(n) = 8T(n/2) + n^2 \implies \Theta(n^3)$ |
| **Kasus 2** | $f(n)$ tumbuh seimbang dengan $n^{\log_b a}$ | **Tersebar Merata di Seluruh Level** | Tidak ada | **$\Theta(n^{\log_b a} \log n)$** | $T(n) = 2T(n/2) + n \implies \Theta(n \log n)$ |
| **Kasus 3** | $f(n)$ tumbuh polinomial lebih cepat dari $n^{\log_b a}$ | **Level Akar Teratas (*Root*)** | Syarat Regularitas ($c < 1$) | **$\Theta(f(n))$** | $T(n) = 2T(n/2) + n^2 \implies \Theta(n^2)$ |

---

### **Kesimpulan Bab**
Setelah mempelajari modul Pertemuan 5 ini, pembaca diharapkan mampu mengubah kode fungsi rekursif apa pun menjadi persamaan relasi rekurens deterministik dengan mengekstrak parameter $a, b,$ dan $f(n)$. Pembaca wajib menguasai visualisasi ekspansi pohon rekursi untuk mengidentifikasi level dominan, menyusun pembuktian formal via metode substitusi induktif, mengoperasikan Teorema Master dengan membandingkan $n^{\log_b a}$ terhadap $f(n)$, serta memiliki ketajaman kritis dalam mengenali batas-batas di mana Teorema Master tidak dapat diterapkan sehingga harus beralih ke metode alternatif.

---

## **12. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep hierarkis berikut merangkum seluruh sintesis arsitektural dan landasan matematika dari **Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif**, memetakan relasi antara anatomi rekursi, pembentukan relasi rekurens, metode pohon rekursi, metode substitusi, penurunan suku $n^{\log_b a}$, Tiga Kasus Teorema Master, hingga batasan dan latihan terapan:

```mermaid
flowchart TD
    Root["<b>Kuliah 5: Analisis Kompleksitas Algoritme Rekursif</b>"]

    %% Branch 1: Fondasi Algoritme Rekursif
    Root --> B1["<b>1. Fondasi Algoritme Rekursif</b>"]
    B1 --> B1_1["<b>Dua Komponen Mutlak</b><br/>- Base Case: Kondisi henti terminasi n == 0<br/>- Recursive Case: Panggilan submasalah lebih kecil"]
    B1 --> B1_2["<b>Dinamika Call Stack sum(4)</b><br/>Fase maju pendorongan stack &rarr; Base case sum(0) &rarr; Fase unwinding"]
    B1 --> B1_3["<b>Pembentukan Relasi Waktu</b><br/>Total kerja = Current call (c) + Recursive call T(n-1)<br/>Persamaan: T(n) = T(n-1) + c"]

    %% Branch 2: Tipologi Relasi Rekurens
    Root --> B2["<b>2. Tipologi Relasi Rekurens</b>"]
    B2 --> B2_1["<b>Tiga Parameter Penentu</b><br/>- a: Jumlah cabang panggilan rekursif<br/>- b: Faktor reduksi ukuran submasalah<br/>- f(n): Beban non-rekursif luar"]
    B2 --> B2_2["<b>Binary Search vs Merge Sort</b><br/>- Binary: a=1, b=2, f(n)=1 &rarr; T(n) = T(n/2) + 1<br/>- Merge: a=2, b=2, f(n)=n &rarr; T(n) = 2T(n/2) + n"]
    B2 --> B2_3["<b>Bentuk Baku Divide-and-Conquer</b><br/>T(n) = a T(n/b) + f(n), dengan a &ge; 1, b > 1"]

    %% Branch 3: Tiga Metode Penyelesaian
    Root --> B3["<b>3. Tiga Metode Penyelesaian</b>"]
    B3 --> B3_1["<b>Tujuan Bentuk Tertutup (Closed-Form)</b><br/>Mengubah relasi rekursif implisit menjadi notasi asimtotik eksplisit"]
    B3 --> B3_2["<b>Tiga Paradigma Solusi</b><br/>1. Recursion Tree: Visualisasi beban level (See pattern)<br/>2. Substitution: Pembuktian induksi matematika (Prove pattern)<br/>3. Master Theorem: Rumus pintas kanonikal (Recognize pattern)"]

    %% Branch 4: Metode Pohon Rekursi
    Root --> B4["<b>4. Metode Pohon Rekursi</b>"]
    B4 --> B4_1["<b>Studi Kasus T(n) = 2T(n/2) + c</b><br/>Level 0: c | Level 1: 2c | Level 2: 4c | Level k: 2^k c"]
    B4 --> B4_2["<b>Analisis Kedalaman & Daun</b><br/>Kedalaman k = log2 n &nbsp;|&nbsp; Jumlah daun = 2^(log2 n) = n"]
    B4 --> B4_3["<b>Dominasi Beban Daun</b><br/>Total simpul deret geometri c(2n-1) &rarr; Theta(n), bukan Theta(n log n)"]

    %% Branch 5: Metode Substitusi Induktif
    Root --> B5["<b>5. Metode Substitusi Induktif</b>"]
    B5 --> B5_1["<b>Empat Langkah Rigor</b><br/>Tebak O(g(n)) &rarr; Asumsikan T(n/2) &le; c(n/2)^k &rarr; Substitusi aljabar &rarr; Buktikan konstanta"]
    B5 --> B5_2["<b>Pembuktian 4T(n/2) + n in O(n^3)</b><br/>Tebak cn^3 &rarr; 4c(n/2)^3 + n = 1/2 cn^3 + n &le; cn^3 &rarr; c=1, n0=2 (Terbukti)"]

    %% Branch 6: Teorema Master & Suku Pembanding
    Root --> B6["<b>6. Teorema Master & Poros Pembanding</b>"]
    B6 --> B6_1["<b>Asal Usul Suku n^(log_b a)</b><br/>Berasal dari total daun: a^(log_b n) = n^(log_b a)<br/>Mewakili kerja murni percabangan rekursif"]
    B6 --> B6_2["<b>Pertarungan Dua Sumber Beban</b><br/>Bandingkan kerja rekursif n^(log_b a) vs kerja luar f(n)"]

    %% Branch 7: Tiga Kasus Teorema Master
    Root --> B7["<b>7. Tiga Kasus Teorema Master</b>"]
    B7 --> B7_1["<b>Kasus 1: Daun Mendominasi</b><br/>f(n) = O(n^(log_b a - &epsilon;)) &rarr; T(n) = &Theta;(n^(log_b a))<br/>Contoh: 8T(n/2) + n^2 &rarr; n^3 dominan &rarr; &Theta;(n^3)"]
    B7 --> B7_2["<b>Kasus 2: Beban Seimbang</b><br/>f(n) = &Theta;(n^(log_b a)) &rarr; T(n) = &Theta;(n^(log_b a) log n)<br/>Contoh: 2T(n/2) + n &rarr; n seimbang &rarr; &Theta;(n log n)"]
    B7 --> B7_3["<b>Kasus 3: Akar Mendominasi</b><br/>f(n) = &Omega;(n^(log_b a + &epsilon;)) & Syarat Regularitas &rarr; T(n) = &Theta;(f(n))<br/>Contoh: 2T(n/2) + n^2 &rarr; n^2 dominan (c=1/2) &rarr; &Theta;(n^2)"]

    %% Branch 8: Batasan & Latihan Klasik
    Root --> B8["<b>8. Batasan Teorema & Latihan</b>"]
    B8 --> B8_1["<b>Kondisi Teorema Tidak Berlaku</b><br/>- Reduksi subtraktif T(n-1)<br/>- Reduksi non-linier T(sqrt(n))<br/>- Parameter cabang non-konstan a = 2^n<br/>- Celah logaritmik tanpa gap polinomial"]
    B8 --> B8_2["<b>Latihan Klasik</b><br/>- 3T(n/2) + n^2 &rarr; Kasus 3 &rarr; &Theta;(n^2)<br/>- 4T(n/2) + n^2 &rarr; Kasus 2 &rarr; &Theta;(n^2 log n)<br/>- T(n/2) + 2^n &rarr; Kasus 3 &rarr; &Theta;(2^n)<br/>- 16T(n/4) + n &rarr; Kasus 1 &rarr; &Theta;(n^2)"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
    style B4 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B5 fill:#ffe4e6,stroke:#e11d48,stroke-width:2px
    style B6 fill:#f0fdfa,stroke:#0891b2,stroke-width:2px
    style B7 fill:#eef2ff,stroke:#4f46e5,stroke-width:2px
    style B8 fill:#fff7ed,stroke:#ea580c,stroke-width:2px
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari cabang **Fondasi Algoritme Rekursif** dan **Tipologi Relasi Rekurens** untuk memahami bagaimana struktur kode rekursif ditransformasikan menjadi bentuk kanonikal $T(n) = aT(n/b) + f(n)$. Lanjutkan ke cabang **Tiga Metode Penyelesaian**, **Metode Pohon Rekursi**, dan **Metode Substitusi Induktif** untuk menguasai mekanisme ekspansi grafik dan pembuktian formal. Selanjutnya, telaah cabang **Teorema Master & Poros Pembanding** guna memahami asal muasal suku daun $n^{\log_b a}$ sebelum mendalami cabang **Tiga Kasus Teorema Master**. Akhiri pembelajaran pada cabang **Batasan Teorema & Latihan** untuk menguasai kriteria batas kegagalan teorema serta penyelesaian variasi relasi rekurens klasik di ranah sains komputasi.

---

## **13. Tag & Link Terkait**

- `#analisis-algoritme` `#kuliah-analgor` `#kom1303` `#ipb-university` `#kompleksitas-rekursif` `#recursive-algorithms` `#recurrence-relation` `#base-case` `#recursive-case` `#call-stack` `#divide-and-conquer` `#binary-search` `#merge-sort` `#recursion-tree` `#substitution-method` `#mathematical-induction` `#master-theorem` `#polynomial-gap` `#regularity-condition`
- Catatan terkait di dalam vault: [[#📑 Navigasi Modul Perkuliahan|Navigasi Utama Modul]], [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme]], [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)]], [[#📚 Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif|Pertemuan 4: Analisis Kompleksitas Algoritme Iteratif]], [[#📚 Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif|Pertemuan 5: Analisis Kompleksitas Algoritme Rekursif]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---

# **📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)**

> [!abstract] Ringkasan Eksekutif
> Catatan akademis ini membedah arsitektur fundamental dan kalkulus efisiensi dari **algoritme pencarian (*searching algorithms*)** dalam ruang diskret satu dimensi (1D) dan dua dimensi (2D). Paradigma pencarian didekonstruksi bukan sekadar sebagai prosedur inspeksi elemen, melainkan sebagai proses **eliminasi kandidat (*candidate elimination*)** berbasis entropi informasi struktur data. Pembahasan menelaah bagaimana mengeksploitasi empat dimensi data—**keterurutan (*data order*)**, **distribusi nilai (*value distribution*)**, **rentang pencarian (*search range*)**, dan **dimensi ruang (*spatial dimensions*)**. Topik inti mencakup: (1) evaluasi komparatif Linear Search vs Binary Search; (2) **Interpolation Search** berbasis formula garis potong geometris dengan kompleksitas rata-rata $\Theta(\log \log n)$ serta mitigasi *division by zero* pada duplikasi data; (3) **Exponential Search (Galloping Search)** pada *unbounded arrays* dengan kompleksitas $\mathcal{O}(\log p)$; (4) taksonomi pencarian matriks 2D hingga **Staircase Search (Saddleback Search)** berwaktu linier $\mathcal{O}(m + n)$; serta (5) penyelesaian analitis matriks terurut ketat (*strictly sorted matrix*) berwaktu logaritmik $\mathcal{O}(\log(mn))$. Seluruh analisis dilengkapi dengan visualisasi kurva, perumusan LaTeX formal, pembuktian batas asimtotik, dan ditutup dengan peta konsep *mind mapping* hierarkis.

---

## **📑 Daftar Isi**

- [[#1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat]]
  - [[#1.1 Formulasi Formal Masalah Pencarian (Searching Problem)]]
  - [[#1.2 Prinsip Inti Eliminasi Kandidat (Candidate Elimination Principle)]]
  - [[#1.3 Evaluasi Komparatif Dasar: Linear Search vs Binary Search]]
  - [[#1.4 Melampaui Keterurutan: Empat Dimensi Eksploitasi Informasi Data]]
  - [[#1.5 Studi Kasus Batasan Binary Search: Distribusi Seragam vs Asimetris (Skewed)]]
- [[#2. Interpolation Search: Pencarian Berbasis Distribusi Nilai]]
  - [[#2.1 Intuisi Geometris dan Estimasi Posisi]]
  - [[#2.2 Penurunan Matematis Formula Interpolasi Linier (Linear Interpolation Formula)]]
  - [[#2.3 Evaluasi Empiris Langkah Pencarian: Kasus Seragam vs Non-Uniform]]
  - [[#2.4 Corner Case Kritis: Masalah Division by Zero pada Duplikasi Nilai]]
  - [[#2.5 Analisis Kompleksitas Matematika Formal: Pembuktian Theta(log log n)]]
- [[#3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)]]
  - [[#3.1 Motivasi Masalah: Unbounded Arrays dan Unknown Search Bounds]]
  - [[#3.2 Fase 1: Ekspansi Rentang Eksponensial (Doubling Strategy)]]
  - [[#3.3 Fase 2: Penentuan Kurungan Rentang dan Aplikasi Binary Search]]
  - [[#3.4 Pseudocode Lengkap Algoritme Exponential Search]]
  - [[#3.5 Analisis Kompleksitas Matematika Formal: Keunggulan O(log p)]]
- [[#4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)]]
  - [[#4.1 Taksonomi Tiga Skenario Struktur Matriks 2D]]
  - [[#4.2 Kondisi 1: Matriks Acak (Unsorted Matrix) -> Brute Force Linear Search]]
  - [[#4.3 Kondisi 2: Matriks Terurut Baris Saja (Row-Sorted Matrix) -> Row-by-Row Binary Search]]
  - [[#4.4 Kondisi 3: Matriks Terurut Monoton 2D (Row and Column Sorted Matrix)]]
    - [[#4.4.1 Analisis Titik Awal: Mengapa Wajib Sudut Kanan Atas atau Kiri Bawah?]]
    - [[#4.4.2 Algoritme Staircase Search (Saddleback Search) & Pseudocode]]
    - [[#4.4.3 Pembuktian Matematis Kompleksitas Waktu Maksimal O(m + n)]]
- [[#5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31]]
  - [[#5.1 Dekonstruksi Karakteristik Matriks Terurut Ketat (Strictly Sorted Matrix)]]
  - [[#5.2 Strategi Solusi 1: Virtual 2D Binary Search (Flattened Index Mapping)]]
  - [[#5.3 Strategi Solusi 2: Two-Phase Binary Search (Row-Selection + Element-Lookup)]]
  - [[#5.4 Komparasi Kinerja Kuantitatif: Staircase Search O(m+n) vs Virtual Binary Search O(log mn)]]
- [[#6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian]]
  - [[#6.1 Tabel Komparasi Menyeluruh Algoritme Pencarian]]
  - [[#6.2 Pohon Keputusan Desain Algoritme Pencarian (Decision Tree)]]
  - [[#6.3 Framework 7 Tahapan Analisis Komprehensif]]
  - [[#6.4 Filosofi Desain: "What do we know that allows us not to search?"]]
- [[#7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]

---

## **1. Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat**

### **1.1 Formulasi Formal Masalah Pencarian (Searching Problem)**

> [!info] Definisi Formal Masalah Pencarian
> Diberikan suatu struktur koleksi data diskret $\mathcal{D}$ yang memuat $N$ elemen $\mathcal{D} = \{e_1, e_2, \dots, e_N\}$ di mana setiap elemen memiliki kunci identifikasi (*key*) $\kappa(e_i)$, serta sebuah nilai target $x$ dalam semesta kunci $\mathcal{U}$. **Masalah pencarian (*searching problem*)** adalah fungsi pemetaan deterministik:
> $$\mathcal{S}: (\mathcal{D}, x) \to \mathcal{I} \cup \{\text{NOT-FOUND}\}$$
> sedemikian rupa sehingga:
> $$\mathcal{S}(\mathcal{D}, x) = \begin{cases} i, & \text{jika } \exists i \in \mathcal{I} \text{ sedemikian hingga } \kappa(e_i) = x \\ \text{NOT-FOUND}, & \text{jika } \forall i \in \mathcal{I}, \kappa(e_i) \neq x \end{cases}$$
> di mana $\mathcal{I}$ merupakan himpunan indeks yang valid (misalnya $\{0, 1, \dots, N-1\}$ untuk ruang 1D, atau $\{(i, j) \mid 1 \le i \le m, 1 \le j \le n\}$ untuk ruang matriks 2D).

### **1.2 Prinsip Inti Eliminasi Kandidat (Candidate Elimination Principle)**

Dalam perspektif teori informasi dan perancangan algoritme tingkat lanjut, pertanyaan mendasar dalam pencarian bukanlah sekadar:
$$\text{"Bagaimana cara kita memeriksa data?"}$$
melainkan:
$$\text{"Informasi apriori apa yang kita miliki tentang data yang memungkinkan kita untuk TIDAK memeriksa sebagian besar elemen?"}$$

Kecepatan suatu algoritme pencarian berbanding lurus dengan kemampuannya memangkas ruang pencarian (*search space pruning*) tanpa harus menyentuh kandidat-kandidat yang berada di dalam ruang yang dipangkas tersebut.

![[searching-binary-candidate-elimination-01.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Prinsip Eliminasi Kandidat Berbasis Keterurutan
> Gambar di atas mendemonstrasikan kontras fundamental antara data tidak terurut (*unsorted*) dan data terurut (*sorted*):
> 1. **Kasus Unsorted Data (Kiri):**
>    - Diberikan array acak: `[17, 3, 42, 8, 25, 11, 31]` dengan nilai target $x = 25$.
>    - Tidak ada korelasi spasial antara indeks array dan magnitude nilai elemen. Jika kita memeriksa elemen tengah (misal indeks 3 bernilai 8), fakta bahwa $8 < 25$ sama sekali tidak memberikan informasi apakah $25$ berada di sisi kiri atau sisi kanan. Akibatnya, **nol kandidat** yang dapat dieliminasi. Setiap elemen harus tetap dipertahankan sebagai kandidat potensial.
> 2. **Kasus Sorted Data (Kanan):**
>    - Diberikan array terurut: `[3, 8, 11, 17, 25, 31, 42]` dengan target $x = 25$.
>    - Keterurutan (*sortedness*) menyuntikkan invarian monotonik: $\forall i < j \implies A[i] \le A[j]$.
>    - Saat elemen tengah diuji (misal $A[3] = 17$), fakta bahwa $17 < 25$ secara matematis menjamin bahwa $\forall k \le 3, A[k] \le 17 < 25$. Seluruh sub-array kiri `[3, 8, 11, 17]` dieliminasi seketika tanpa perlu dibaca satu per satu!
> 3. **Kesimpulan Teknis:** Keterurutan adalah sumber informasi (*entropy reducer*) yang mengubah laju eliminasi kandidat dari nol menjadi fraksional konstan ($50\%$ per langkah).

---

### **1.3 Evaluasi Komparatif Dasar: Linear Search vs Binary Search**

| Parameter Evaluasi | Linear Search (Sequential) | Binary Search (Bisection) |
| :--- | :--- | :--- |
| **Prasyarat Struktur Data** | Tidak memerlukan urutan (*Unsorted / Sorted*) | Wajib terurut (*Strictly Sorted*) |
| **Akses Memori** | Sekuensial ($A[0], A[1], \dots$) atau *Linked List* | Akses acak (*Random Access*) $\Theta(1)$ (Array/Vektor) |
| **Mekanisme Utama** | Inspeksi satu per satu secara berurutan | Eliminasi separuh ruang pencarian (*Divide and Conquer*) |
| **Best-Case Time** | $\mathcal{O}(1)$ (Target berada di elemen pertama) | $\mathcal{O}(1)$ (Target berada tepat di titik tengah *mid*) |
| **Average-Case Time** | $\Theta(n)$ ($E[C] = \frac{n+1}{2}$ perbandingan) | $\Theta(\log n)$ |
| **Worst-Case Time** | $\mathcal{O}(n)$ (Target di akhir atau tidak ada) | $\mathcal{O}(\log n)$ |
| **Kompleksitas Ruang** | $\mathcal{O}(1)$ memori tambahan | $\mathcal{O}(1)$ iteratif / $\mathcal{O}(\log n)$ rekursif |

Secara formal, relasi rekursi dari Binary Search dinyatakan sebagai:
$$T(n) = T\left(\left\lfloor \frac{n}{2} \right\rfloor\right) + \Theta(1)$$

Berdasarkan [[Teorema Master]] Kasus 2 ($a = 1, b = 2, f(n) = \Theta(1) \implies n^{\log_b a} = n^0 = 1 = \Theta(f(n))$):
$$T(n) = \Theta(1 \cdot \log n) = \Theta(\log n)$$

$$
\begin{aligned}
\text{di mana:} & \\
T(n) & : \text{Waktu komputasi untuk menyelesaikan pencarian pada array berukuran } n. \\
a = 1 & : \text{Jumlah sub-masalah rekursif yang dieksekusi pada setiap langkah.} \\
b = 2 & : \text{Faktor penyusutan ukuran masukan pada setiap pemanggilan rekursi.} \\
\Theta(1) & : \text{Biaya komputasi untuk menghitung indeks tengah } mid \text{ dan melakukan satu operasi perbandingan.}
\end{aligned}
$$

---

### **1.4 Melampaui Keterurutan: Empat Dimensi Eksploitasi Informasi Data**

Binary Search memanfaatkan keterurutan data (*data order*). Namun, dalam rekayasa komputasi performa tinggi, keterurutan bukanlah satu-satunya sifat data yang dapat dieksploitasi. Terdapat **empat dimensi informasi struktural data**:

```mermaid
flowchart TD
    Data["<b>Karakteristik & Informasi Data Apriori</b>"]
    
    Data --> D1["<b>1. Data Order (Keterurutan)</b><br/>Apakah elemen terurut menaik/menurun?<br/><i>Eksploitasi: Binary Search (Eliminasi 50%)</i>"]
    Data --> D2["<b>2. Value Distribution (Distribusi Nilai)</b><br/>Bagaimana kerapatan nilai di sepanjang rentang?<br/><i>Eksploitasi: Interpolation Search (Theta(log log n))</i>"]
    Data --> D3["<b>3. Search Range (Rentang Ruang)</b><br/>Apakah ukuran n terhingga atau tak terbatas (unbounded)?<br/><i>Eksploitasi: Exponential Search (O(log p))</i>"]
    Data --> D4["<b>4. Spatial Dimensions (Dimensi Ruang)</b><br/>Apakah data berdimensi 1D, matriks 2D, atau k-D?<br/><i>Eksploitasi: Staircase Search (O(m + n))</i>"]
    
    style Data fill:#1e293b,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style D1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style D2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style D3 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style D4 fill:#fdf2f8,stroke:#db2777,stroke-width:2px
```

1. **Keterurutan Data (*Data Order*):** Menjamin monotonisitas, memungkinkan biseksi ruang pencarian.
2. **Distribusi Nilai (*Value Distribution*):** Memberikan informasi probabilitas posisi target berdasarkan nilai numeriknya.
3. **Batas Rentang Pencarian (*Search Range*):** Apakah batas atas indeks $hi$ diketahui di awal atau tidak diketahui (*infinite stream / unbounded array*).
4. **Dimensi Ruang (*Dimensions*):** Struktur linear 1D vs kisi matriks 2D vs ruang metrik multi-dimensi.

---

### **1.5 Studi Kasus Batasan Binary Search: Distribusi Seragam vs Asimetris (Skewed)**

Untuk memahami mengapa Binary Search belum optimal pada kondisi tertentu, perhatikan dua daftar data terurut berikut yang memiliki ukuran sama ($n = 11$) dan mencari target yang sama ($x = 50$):

$$\text{List 1: } [0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500]$$
$$\text{List 2: } [1, 2, 3, 10, 50, 120, 300, 450, 1200, 2000, 3700]$$

![[searching-binary-search-steps-comparison-02.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Jejak Eksekusi Binary Search pada List 1 dan List 2
> Gambar di atas menelusuri eksekusi Binary Search pada kedua daftar dengan target $x = 50$:
> 1. **Eksekusi pada List 1 (Terdistribusi Seragam):**
>    - **Langkah 1:** $lo = 0, hi = 10 \implies mid = \lfloor (0+10)/2 \rfloor = 5$. Elemen $A[5] = 250$. Karena $250 > 50$, eliminasi paruh kanan $\implies hi = 4$.
>    - **Langkah 2:** $lo = 0, hi = 4 \implies mid = 2$. Elemen $A[2] = 100$. Karena $100 > 50$, eliminasi paruh kanan $\implies hi = 1$.
>    - **Langkah 3:** $lo = 0, hi = 1 \implies mid = 0$. Elemen $A[0] = 0$. Karena $0 < 50$, eliminasi paruh kiri $\implies lo = 1$.
>    - **Langkah 4:** $lo = 1, hi = 1 \implies mid = 1$. Elemen $A[1] = 50$. Ditemukan ($50 = 50$).
>    - **Total Operasi Perbandingan:** Tepat **4 langkah**.
> 2. **Eksekusi pada List 2 (Terdistribusi Asimetris / Skewed):**
>    - **Langkah 1:** $lo = 0, hi = 10 \implies mid = 5$. Elemen $A[5] = 120$. Karena $120 > 50$, eliminasi paruh kanan $\implies hi = 4$.
>    - **Langkah 2:** $lo = 0, hi = 4 \implies mid = 2$. Elemen $A[2] = 3$. Karena $3 < 50$, eliminasi paruh kiri $\implies lo = 3$.
>    - **Langkah 3:** $lo = 3, hi = 4 \implies mid = 3$. Elemen $A[3] = 10$. Karena $10 < 50$, eliminasi paruh kiri $\implies lo = 4$.
>    - **Langkah 4:** $lo = 4, hi = 4 \implies mid = 4$. Elemen $A[4] = 50$. Ditemukan ($50 = 50$).
>    - **Total Operasi Perbandingan:** Tepat **4 langkah**.
> 3. **Kesimpulan Teknis:** Binary Search bersifat **buta distribusi (*distribution-agnostic*)**. Algoritme ini memperlakukan data yang terdistribusi seragam dan data yang sangat timpang dengan cara yang persis sama: selalu membelah tepat di indeks tengah matematis ($mid = \lfloor (lo+hi)/2 \rfloor$).

![[searching-value-distribution-curve-03.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Kurva Hubungan Indeks vs Nilai pada List 1 dan List 2
> Gambar di atas menyajikan plot kartesius dengan sumbu-X merepresentasikan Indeks ($0$ hingga $10$) dan sumbu-Y merepresentasikan Nilai Elemen ($0$ hingga $3700$):
> 1. **Dinamika Kurva List 1 (Garis Oranye - Uniform Distribution):**
>    - Membentuk garis lurus linier sempurna dengan gradien tetap: $A[i] = 50 \times i$.
>    - Kenaikan antar elemen konstan sebesar $\Delta = 50$.
>    - Nilai target $50$ terletak persis pada rasio fraksional awal dari rentang nilai total $[0, 500]$.
> 2. **Dinamika Kurva List 2 (Garis Putus-putus Biru - Non-Uniform / Exponential Growth):**
>    - Nilai menumpuk pada orde rendah di awal ($1, 2, 3, 10, 50$), lalu mengalami lonjakan eksponensial di akhir ($120 \to 300 \to 450 \to 1200 \to 2000 \to 3700$).
>    - Nilai target $50$ bernilai sangat kecil secara absolut dibandingkan nilai maksimum ($3700$), namun menempati indeks ke-4 ($40\%$ dari total array).
> 3. **Pertanyaan Kritis Perancangan:** *"Jika nilai target 50 diketahui berada sangat dekat dengan batas bawah minimum (0 atau 1), mengapa kita harus membuang operasi dengan memeriksa titik tengah 250 atau 120 terlebih dahulu?"*

---

### Kuis Interaktif Subbab 1: Paradigma Masalah Pencarian & Prinsip Eliminasi Kandidat

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-01.html]]

---

## **2. Interpolation Search: Pencarian Berbasis Distribusi Nilai**

### **2.1 Intuisi Geometris dan Estimasi Posisi**

> [!info] Intuisi Analogi Dunia Nyata
> Ketika Anda mencari nama **"Budiman"** di dalam buku telepon fisik atau kamus tebal, Anda secara intuitif **tidak akan pernah** membuka halaman tepat di tengah buku (karena tengah buku biasanya memuat huruf M atau N). Anda akan langsung membuka bagian depan (sekitar $5\%-10\%$ dari tebal buku). Sebaliknya, jika mencari nama **"Wahyudi"**, Anda langsung membuka halaman mendekati sampul belakang. Tindakan kognitif manusia ini adalah **Interpolation Search**.

Interpolation Search memperbaiki efisiensi Binary Search dengan memanfaatkan dua parameter sekaligus:
1. **Keterurutan data** ($A[lo] \le A[lo+1] \le \dots \le A[hi]$).
2. **Distribusi probabilitas nilai elemen** (mengasumsikan nilai tersebar secara merata/linier di antara $A[lo]$ dan $A[hi]$).

---

### **2.2 Penurunan Matematis Formula Interpolasi Linier (Linear Interpolation Formula)**

Untuk menurunkan rumus posisi estimasi secara analitis, kita modelkan pemetaan antara **domain nilai (*value domain*)** pada sumbu horizontal dan **domain indeks (*index domain*)** pada sumbu vertikal.

Diberikan dua titik koordinat batas ruang pencarian saat ini:
$$(x_1, y_1) = (A[lo], lo)$$
$$(x_2, y_2) = (A[hi], hi)$$

Serta titik sasaran yang ingin diestimasi indeks posisinya:
$$(x, y) = (target, pos)$$

![[searching-interpolation-geometry-04.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Geometri Garis Sekan Interpolasi Linier
> Grafik di atas mengilustrasikan pendekatan garis lurus (interpolasi linier) antara titik $(x_1, y_1)$ dan $(x_2, y_2)$:
> - Garis putus-putus merepresentasikan garis potong sekan yang menghubungkan nilai batas bawah dan batas atas.
> - Gradien (kemiringan) garis tersebut konstan: $m = \frac{y_2 - y_1}{x_2 - x_1} = \frac{hi - lo}{A[hi] - A[lo]}$.
> - Untuk sembarang nilai target $x$ di antara $A[lo]$ dan $A[hi]$, proyeksi linier menghasilkan estimasi indeks $pos$.

Persamaan garis lurus yang melalui dua titik $(x_1, y_1)$ dan $(x_2, y_2)$ dinyatakan dalam kalkulus dasar sebagai:
$$\frac{y - y_1}{y_2 - y_1} = \frac{x - x_1}{x_2 - x_1}$$

Substitusikan variabel ruang pencarian array ke dalam persamaan tersebut:
$$\frac{pos - lo}{hi - lo} = \frac{target - A[lo]}{A[hi] - A[lo]}$$

Kalikan kedua ruas dengan $(hi - lo)$:
$$pos - lo = \frac{target - A[lo]}{A[hi] - A[lo]} \times (hi - lo)$$

Tambahkan $lo$ pada kedua ruas dan terapkan fungsi lantai (*floor function*) untuk menjamin bilangan bulat diskret:

$$pos = lo + \left\lfloor \frac{target - A[lo]}{A[hi] - A[lo]} \times (hi - lo) \right\rfloor$$

$$
\begin{aligned}
\text{di mana:} & \\
pos & : \text{Indeks estimasi posisi target dalam array } (\text{elemen integer } \in [lo, hi]). \\
lo & : \text{Batas indeks terbawah (*lower bound*) dari ruang pencarian aktif saat ini.} \\
hi & : \text{Batas indeks teratas (*upper bound*) dari ruang pencarian aktif saat ini.} \\
target & : \text{Nilai kunci yang sedang dicari dalam koleksi data.} \\
A[lo] & : \text{Nilai elemen data pada indeks batas bawah.} \\
A[hi] & : \text{Nilai elemen data pada indeks batas atas } (A[hi] > A[lo]). \\
\frac{target - A[lo]}{A[hi] - A[lo]} & : \text{Fraksi proporsi relatif target dalam interval nilai } [A[lo], A[hi]] \text{ (bernilai riil } \in [0, 1]\text{)}. \\
(hi - lo) & : \text{Lebar rentang spasial indeks pencarian saat ini.}
\end{aligned}
$$

---

### **2.3 Evaluasi Empiris Langkah Pencarian: Kasus Seragam vs Non-Uniform**

#### **Kasus 1: Eksekusi pada Distribusi Seragam (Linear Distribution)**

Diberikan `List 1`: $[0, 50, 100, 150, 200, 250, 300, 350, 400, 450, 500]$, mencari $target = 50$.

![[searching-interpolation-linear-example-05.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Pencarian 1 Langkah pada Distribusi Seragam
> 1. **Inisialisasi Parameter:** $lo = 0, hi = 10, A[lo] = 0, A[hi] = 500, target = 50$.
> 2. **Kalkulasi Rumus Posisi:**
>    $$pos = 0 + \left\lfloor \frac{50 - 0}{500 - 0} \times (10 - 0) \right\rfloor = 0 + \left\lfloor \frac{50}{500} \times 10 \right\rfloor = 0 + \lfloor 1.0 \rfloor = 1$$
> 3. **Evaluasi Elemen:** Periksa $A[1]$. Nilai $A[1] = 50$. Ditemukan seketika!
> 4. **Kesimpulan Teknis:** Pada data yang terdistribusi secara seragam (*uniform/linear*), Interpolation Search menemukan target hanya dalam **1 langkah ($\mathcal{O}(1)$)**, mengungguli Binary Search yang membutuhkan 4 langkah.

---

#### **Kasus 2: Eksekusi pada Distribusi Asimetris / Skewed (Non-Uniform Distribution)**

Diberikan `List 2`: $[1, 2, 3, 10, 50, 120, 300, 450, 1200, 2000, 3700]$, mencari $target = 50$.

![[searching-interpolation-skewed-example-06.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Degradasi Performa pada Distribusi Tidak Merata
> Pada data dengan lonjakan nilai yang ekstrem, posisi estimasi meleset berulang kali:
> - **Langkah 1:** $lo = 0, hi = 10, A[0] = 1, A[10] = 3700$.
>   $$pos = 0 + \left\lfloor \frac{50 - 1}{3700 - 1} \times 10 \right\rfloor = \left\lfloor \frac{49 \times 10}{3699} \right\rfloor = \lfloor 0.132 \rfloor = 0$$
>   $A[0] = 1 \neq 50$. Karena $50 > 1$, geser batas bawah: $lo = 0 + 1 = 1$.
> - **Langkah 2:** $lo = 1, hi = 10, A[1] = 2, A[10] = 3700$.
>   $$pos = 1 + \left\lfloor \frac{50 - 2}{3700 - 2} \times 9 \right\rfloor = 1 + \left\lfloor \frac{48 \times 9}{3698} \right\rfloor = 1 + \lfloor 1.168 \rfloor = 1$$
>   $A[1] = 2 \neq 50$. Karena $50 > 2$, geser batas bawah: $lo = 1 + 1 = 2$.
> - **Langkah 3:** $lo = 2, hi = 10, A[2] = 3, A[10] = 3700$.
>   $$pos = 2 + \left\lfloor \frac{50 - 3}{3700 - 3} \times 8 \right\rfloor = 2 + \left\lfloor \frac{47 \times 8}{3697} \right\rfloor = 2 + \lfloor 1.017 \rfloor = 2$$
>   $A[2] = 3 \neq 50$. Karena $50 > 3$, geser batas bawah: $lo = 2 + 1 = 3$.
> - **Langkah 4:** $lo = 3, hi = 10, A[3] = 10, A[10] = 3700$.
>   $$pos = 3 + \left\lfloor \frac{50 - 10}{3700 - 10} \times 7 \right\rfloor = 3 + \left\lfloor \frac{40 \times 7}{3690} \right\rfloor = 3 + \lfloor 0.076 \rfloor = 3$$
>   $A[3] = 10 \neq 50$. Karena $50 > 10$, geser batas bawah: $lo = 3 + 1 = 4$.
> - **Langkah 5:** $lo = 4, hi = 10, A[4] = 50, A[10] = 3700$.
>   $$pos = 4 + \left\lfloor \frac{50 - 50}{3700 - 50} \times 6 \right\rfloor = 4 + 0 = 4$$
>   $A[4] = 50$. Target ditemukan!
> - **Perbandingan Komparatif:** Interpolation Search membutuhkan **5 langkah**, sedangkan Binary Search hanya membutuhkan **4 langkah**.
> - **Kesimpulan Teknis:** Jika data menyimpang jauh dari distribusi seragam, formula interpolasi menghasilkan estimasi yang sangat bias ke salah satu ujung, memangkas kandidat hanya 1 elemen per langkah (berdegradasi mendekati sifat Linear Search).

---

### **2.4 Corner Case Kritis: Masalah Division by Zero pada Duplikasi Nilai**

> [!caution] Perangkap Implementasi Naif: Zero Division Exception
> Perhatikan algoritme naif berikut:
> ```text
> while L <= R and x >= A[L] and x <= A[R]:
>     pos = L + floor((x - A[L]) * (R - L) / (A[R] - A[L]))
> ```
> Ujilah kode di atas pada array berisi elemen bernilai sama: $A = [5, 5, 5, 5]$ untuk target $x = 5$ dan $x = 8$:
> 1. Saat inisialisasi: $L = 1, R = 4$.
> 2. Nilai batas bawah $A[L] = 5$ dan batas atas $A[R] = 5$.
> 3. Penyebut pada rumus posisi bernilai:
>    $$A[R] - A[L] = 5 - 5 = 0$$
> 4. Komputasi mengalami **Division by Zero Exception**, menyebabkan *crash* sistem pada waktu eksekusi (*runtime fatal error*).

#### **Solusi & Pembuktian Teoretis Penanganan Duplikasi:**

Karena array dijamin terurut ($A[L] \le A[L+1] \le \dots \le A[R]$), jika kondisi batas memenuhi:
$$A[L] = A[R]$$
maka menurut teorema transitivitas relasi keterurutan:
$$\forall k \in [L, R], \quad A[k] = A[L] = A[R]$$

Dengan kata lain, **seluruh elemen di dalam rentang $[L, R]$ bernilai identik!**
Oleh karena itu, proses pencarian dapat diputuskan secara langsung dalam $\mathcal{O}(1)$ tanpa pembagian:
- Jika $A[L] == x$, maka target ditemukan pada indeks $L$.
- Jika $A[L] \neq x$, maka target **mustahil ada** di dalam rentang $[L, R]$, kembalikan `NOT-FOUND`.

```python
def interpolation_search_safe(A, x):
    """
    Algoritme Interpolation Search yang diperbaiki (Safe against Division by Zero)
    Kompleksitas:
      Best-Case: O(1)
      Average-Case (Uniform): O(log log n)
      Worst-Case: O(n)
      Space: O(1)
    """
    L = 0
    R = len(A) - 1
    
    # Boundary Guard: x harus berada di dalam rentang nilai A[L] dan A[R]
    while L <= R and x >= A[L] and x <= A[R]:
        # Penanganan Kasus Khusus: Seluruh elemen dalam rentang bernilai identik
        if A[L] == A[R]:
            if A[L] == x:
                return L  # Target ditemukan
            else:
                return -1  # Target mustahil ada
                
        # Perhitungan posisi estimasi aman (penyebut terjamin > 0)
        pos = L + int(((x - A[L]) * (R - L)) // (A[R] - A[L]))
        
        if A[pos] == x:
            return pos
        elif A[pos] < x:
            L = pos + 1
        else:
            R = pos - 1
            
    return -1
```

---

### **2.5 Analisis Kompleksitas Matematika Formal: Pembuktian Theta(log log n)**

![[searching-interpolation-shrinking-rate-07.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Laju Penyusutan Rentang Pencarian Berorde Akar
> Gambar di atas memperlihatkan fenomena dinamis penyusutan ukuran rentang pencarian ($r_k$) pada data terdistribusi seragam:
> - Pada Binary Search, ukuran rentang menyusut secara geometris linier: $n \to \frac{n}{2} \to \frac{n}{4} \to \dots \to \frac{n}{2^k}$.
> - Pada Interpolation Search, estimasi posisi yang presisi menyebabkan ukuran rentang menyusut secara kuadratik (berpangkat pecahan):
>   $$n \to n^{1/2} \to n^{1/4} \to n^{1/8} \to \dots \to n^{(1/2)^k}$$
> - Sebagai ilustrasi: dari $n = 16 \implies \sqrt{16} = 4 \implies \sqrt{4} = 2 \implies \text{Konstan!}$ Hanya butuh 2-3 langkah untuk menyelesaikan pencarian pada array seragam.

#### **Penurunan Formal Kompleksitas Kasus Rata-rata:**

Asumsikan elemen array $A[0 \dots n-1]$ merupakan variabel acak berdistribusi seragam kontinu pada interval $[a, b]$.
Pada setiap langkah ke-$k$, ukuran rentang sisa $r_k$ memenuhi ekspektasi:
$$r_k \approx n^{(1/2)^k}$$

Proses pencarian berhenti ketika ukuran rentang yang tersisa mencapai nilai konstan kecil (misalnya $r_k \approx 2$):
$$n^{(1/2)^k} \approx 2$$

Ambil logaritma basis 2 pada kedua ruas:
$$\log_2\left(n^{(1/2)^k}\right) \approx \log_2(2)$$

Gunakan sifat logaritma perpangkatan $\log(u^v) = v \log(u)$:
$$\left(\frac{1}{2}\right)^k \log_2 n \approx 1$$

Kalikan kedua ruas dengan $2^k$:
$$2^k \approx \log_2 n$$

Ambil logaritma basis 2 kembali pada kedua ruas untuk mengisolasi variabel jumlah langkah $k$:
$$k \approx \log_2(\log_2 n)$$

Sehingga diperoleh kompleksitas asimtotik waktu rata-rata:
$$T_{\text{avg}}(n) = \Theta(\log \log n)$$

$$
\begin{aligned}
\text{di mana:} & \\
n & : \text{Ukuran total elemen data dalam array.} \\
k & : \text{Jumlah iterasi perbandingan yang dibutuhkan hingga rentang tereliminasi sempurna.} \\
r_k & : \text{Ekspektasi ukuran sub-array aktif setelah langkah ke-} k. \\
\log_2(\log_2 n) & : \text{Fungsi pertumbuhan logaritma ganda yang bertumbuh luar biasa lambat.}
\end{aligned}
$$

> [!tip] Skala Perbandingan Kuantitatif: $\log n$ vs $\log \log n$
> Untuk sistem basis data berskala raksasa dengan $n = 4.294.967.296$ ($2^{32} \approx 4,3$ miliar record):
> - **Binary Search:** $\log_2(2^{32}) = 32$ operasi perbandingan.
> - **Interpolation Search (Uniform):** $\log_2(\log_2(2^{32})) = \log_2(32) = 5$ operasi perbandingan!
> Penghematan operasi mencapai lebih dari $84\%$.

#### **Rangkuman Kasus Kompleksitas Interpolation Search:**
1. **Best Case: $\mathcal{O}(1)$**
   Terjadi ketika rumus interpolasi pada langkah pertama langsung menghasilkan $pos$ yang memuat target ($A[pos] == x$).
2. **Average Case: $\Theta(\log \log n)$**
   Berlaku pada array terurut yang terdistribusi secara seragam (*uniformly distributed*).
3. **Worst Case: $\mathcal{O}(n)$**
   Terjadi jika data terdistribusi secara sangat tidak merata (misalnya barisan eksponensial $A[i] = 2^i$ atau data yang mengelompok di satu sisi dengan *outlier* ekstrem di sisi lain). Rentang hanya menyusut sebesar $1$ elemen tiap langkah:
   $$r_k = n - k \implies k = \Theta(n)$$

---

### Kuis Interaktif Subbab 2: Interpolation Search: Pencarian Berbasis Distribusi Nilai

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-02.html]]

---

## **3. Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)**

### **3.1 Motivasi Masalah: Unbounded Arrays dan Unknown Search Bounds**

> [!important] Batasan Binary Search pada Ukuran Data Dinamis
> Algoritme Binary Search standar memiliki ketergantungan mutlak pada keberadaan **indeks batas atas ($hi = n-1$)**. Dalam skenario rekayasa sistem dunia nyata:
> 1. Data dialirkan secara *real-time* (*continuous unbounded data stream*).
> 2. Array dialokasikan dalam memori virtual berukuran tak terbatas tanpa metadata panjang eksplisit.
> 3. Menghitung ukuran array $n$ terlebih dahulu membutuhkan pemindaian berwaktu $\mathcal{O}(n)$, yang akan membatalkan keuntungan logaritmik Binary Search.
> 
> Pertanyaan Rekayasa: *"Bagaimana cara menemukan target secara logaritmik jika kita TIDAK mengetahui seberapa jauh kita harus mencari?"*

Solusinya adalah **Exponential Search** (dikenal juga sebagai *Galloping Search* atau *Stradivarius Search*), yang dirancang oleh Jon Bentley dan Andrew Chi-Chih Yao pada tahun 1976.

---

### **3.2 Fase 1: Ekspansi Rentang Eksponensial (Doubling Strategy)**

Algoritme bekerja dalam dua fase terkoordinasi:

![[searching-exponential-search-doubling-08.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Mekanisme Doubling Menentukan Rentang
> Gambar di atas menelusuri langkah penggandaan eksponensial untuk menemukan rentang pada data terurut tak terbatas dengan mencari target $x = 70$:
> 1. **Pemeriksaan Awal:** Periksa indeks pertama $i = 1$. Nilai $A[1] = 10$. Karena $10 < 70$, target berada di indeks yang lebih besar. Lanjutkan penggandaan indeks ($i \leftarrow i \times 2$).
> 2. **Langkah $i = 2$:** Nilai $A[2] = 20$. Karena $20 < 70$, gandakan: $i = 4$.
> 3. **Langkah $i = 4$:** Nilai $A[4] = 40$. Karena $40 < 70$, gandakan: $i = 8$.
> 4. **Langkah $i = 8$:** Nilai $A[8] = 80$. Karena $80 \ge 70$, **BERHENTI!**
> 5. **Penetapan Kurungan (*Bracket*):** Karena $A[4] < 70 \le A[8]$, maka target **pasti terkurung** di dalam interval indeks:
>    $$\text{Rentang Aktif} = \left(\frac{i}{2}, i\right] = (4, 8] \implies \text{indeks } \{5, 6, 7, 8\}$$

---

### **3.3 Fase 2: Penentuan Kurungan Rentang dan Aplikasi Binary Search**

![[searching-exponential-search-binary-stage-09.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Integrasi Doubling + Binary Search
> Gambar di atas menyatukan arsitektur dua fase Exponential Search:
> - **Fase 1 (Doubling):** Menemukan rentang sempit yang menjamin keberadaan target ($A[4] < target \le A[8]$).
> - **Fase 2 (Binary Search inside range):** Menjalankan algoritme Binary Search standar secara lokal terbatas pada rentang $[4, 8]$.
> - **Sinergi Algoritma:** $\text{Exponential Search} = \text{Range Finding (Doubling)} + \text{Local Binary Search}$.

---

### **3.4 Pseudocode Lengkap Algoritme Exponential Search**

```python
def binary_search_range(A, x, lo, hi):
    """Sub-rutin Binary Search standar pada rentang tertutup [lo, hi]"""
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if A[mid] == x:
            return mid
        elif A[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1

def exponential_search(A, x):
    """
    Algoritme Exponential Search untuk Unbounded / Large Array
    Kompleksitas Waktu: O(log p), di mana p adalah indeks posisi target
    """
    n = len(A)
    if n == 0:
        return -1
        
    # Kasus khusus: Target berada di elemen paling awal
    if A[0] == x:
        return 0
        
    # Fase 1: Temukan rentang kurungan dengan strategi doubling (1, 2, 4, 8, ...)
    i = 1
    while i < n and A[i] <= x:
        i = i * 2
        
    # Fase 2: Eksekusi Binary Search pada rentang [i/2, min(i, n-1)]
    lower_bound = i // 2
    upper_bound = min(i, n - 1)
    
    return binary_search_range(A, x, lower_bound, upper_bound)
```

---

### **3.5 Analisis Kompleksitas Matematika Formal: Keunggulan O(log p)**

Misalkan target $x$ berada pada posisi indeks riil $p$ ($p \ge 1$).

#### **1. Analisis Fase 1 (Doubling):**
Pemeriksaan dilakukan pada indeks-indeks perpangkatan dua:
$$1, 2, 4, 8, \dots, 2^k$$
Proses berhenti pada iterasi ke-$k$ saat:
$$2^{k-1} < p \le 2^k$$

Dengan menerapkan logaritma basis 2:
$$k - 1 < \log_2 p \le k \implies k = \lceil \log_2 p \rceil$$

Jumlah operasi perbandingan pada Fase 1 adalah:
$$T_1 = \mathcal{O}(\log p)$$

#### **2. Analisis Fase 2 (Binary Search):**
Panjang rentang pencarian yang terbentuk adalah:
$$m = 2^k - 2^{k-1} = 2^{k-1} \le p$$

Binary Search pada interval berukuran $m$ membutuhkan waktu:
$$T_2 = \mathcal{O}(\log_2 m) \le \mathcal{O}(\log_2 p)$$

#### **3. Kompleksitas Waktu Total:**
$$T_{\text{total}}(p) = T_1 + T_2 = \mathcal{O}(\log p) + \mathcal{O}(\log p) = \mathcal{O}(\log p)$$

$$
\begin{aligned}
\text{di mana:} & \\
p & : \text{Indeks posisi di mana target } x \text{ berada dalam array } (1 \le p \le n). \\
\mathcal{O}(\log p) & : \text{Kompleksitas waktu yang proporsional terhadap jarak target dari awal array, BUKAN total ukuran } n.
\end{aligned}
$$

> [!important] Signifikansi Rekayasa Algoritme: Keunggulan $O(\log p)$ vs $O(\log n)$
> Jika kita mencari elemen pada larik raksasa berukuran $n = 1.000.000.000$ ($1$ miliar elemen), dan target ternyata berada pada indeks $p = 64$:
> - **Binary Search Klasik:** Wajib mengetahui batas akhir $n$, melakukan perbandingan dari titik tengah $500.000.000$, membutuhkan $\lceil \log_2(10^9) \rceil \approx 30$ perbandingan.
> - **Exponential Search:**
>   - Doubling: $i = 1, 2, 4, 8, 16, 32, 64$ ($7$ langkah).
>   - Binary Search pada rentang $[32, 64]$ yang berukuran $32$: $\log_2(32) = 5$ langkah.
>   - Total: $7 + 5 = 12$ perbandingan! Lebih dari $2,5\times$ lebih cepat dan tidak memerlukan informasi panjang total array.

---

### Kuis Interaktif Subbab 3: Exponential Search: Pencarian pada Rentang Tak Terbatas (Unbounded Sequences)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-03.html]]

---

## **4. Pencarian dalam Ruang Dua Dimensi (Matriks 2D)**

### **4.1 Taksonomi Tiga Skenario Struktur Matriks 2D**

Ketika domain pencarian diperluas dari vektor 1D berukuran $n$ ke matriks 2D $A[m \times n]$ dengan $m$ baris dan $n$ kolom, strategi eliminasi kandidat sangat ditentukan oleh derajat keterurutan elemen pada kedua sumbu.

![[searching-2d-matrix-distributions-10.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Tiga Kondisi Distribusi Data Matriks 2D
> Gambar di atas mengklasifikasikan ruang pencarian 2D ke dalam tiga kategori struktural:
> 1. **Kondisi 1: Tidak Ada Urutan pada Data (Acak / Unsorted):**
>    - Elemen tersebar acak tanpa korelasi nilai antar tetangga baris maupun kolom.
>    - *Algoritme Optimal:* Linear Search (Brute Force). Kompleksitas: $\mathcal{O}(mn)$.
> 2. **Kondisi 2: Tiap Baris Terurut, Antarbaris Tidak Terurut:**
>    - $\forall i, \forall j_1 < j_2 \implies A[i][j_1] \le A[i][j_2]$. Namun, tidak ada aturan keterurutan antara baris $i$ dan baris $i+1$.
>    - *Algoritme Optimal:* Binary Search independen pada setiap baris. Kompleksitas: $\mathcal{O}(m \log n)$.
> 3. **Kondisi 3: Baris DAN Kolom Terurut (Monoton 2D / 2D Monotonic Matrix):**
>    - Baris terurut menaik dari kiri ke kanan DAN kolom terurut menaik dari atas ke bawah.
>    - *Algoritme Optimal:* **Staircase Search (Saddleback Search)**. Kompleksitas: $\mathcal{O}(m + n)$.

---

### **4.2 Kondisi 1: Matriks Acak (Unsorted Matrix) -> Brute Force Linear Search**

Jika matriks tidak memiliki struktur keterurutan sama sekali, tidak ada kandidat yang dapat dieliminasi secara deduktif. Setiap sel matriks harus diperiksa secara berurutan (*nested loop*):

```python
def search_2d_unsorted(M, x):
    m = len(M)
    n = len(M[0])
    for i in range(m):
        for j in range(n):
            if M[i][j] == x:
                return (i, j)
    return (-1, -1)
```

Kompleksitas waktu terburuk (*worst-case*) adalah memeriksa seluruh sel:
$$T(m, n) = \mathcal{O}(m \cdot n)$$

---

### **4.3 Kondisi 2: Matriks Terurut Baris Saja (Row-Sorted Matrix) -> Row-by-Row Binary Search**

Jika setiap baris terurut menaik secara horizontal, namun tidak ada kepastian relasi antar baris (misalnya baris 1 bernilai `[2, 5, 8, 12]` dan baris 2 bernilai `[7, 9, 14, 20]`), kita dapat mengeksploitasi keterurutan internal pada masing-masing baris menggunakan Binary Search:

```python
def search_2d_row_sorted(M, x):
    m = len(M)
    n = len(M[0])
    for i in range(m):
        # Jalankan binary search pada baris ke-i yang berukuran n
        j = binary_search_range(M[i], x, 0, n - 1)
        if j != -1:
            return (i, j)
    return (-1, -1)
```

#### **Analisis Kompleksitas Waktu:**
- Panjang tiap baris adalah $n$ kolom $\implies$ satu Binary Search membutuhkan $\mathcal{O}(\log n)$.
- Karena tidak ada keterurutan vertikal, kita tidak dapat mengeliminasi baris mana pun tanpa memeriksanya $\implies$ kita harus mengulang pencarian untuk seluruh $m$ baris.
- Total Kompleksitas Waktu:
  $$T(m, n) = m \times \mathcal{O}(\log n) = \mathcal{O}(m \log n)$$

---

### **4.4 Kondisi 3: Matriks Terurut Monoton 2D (Row and Column Sorted Matrix)**

Struktur ini mendefinisikan matriks di mana:
$$\text{Baris terurut: } A[i, 1] \le A[i, 2] \le \dots \le A[i, n], \quad \forall i \in [1, m]$$
$$\text{Kolom terurut: } A[1, j] \le A[2, j] \le \dots \le A[m, j], \quad \forall j \in [1, n]$$

Struktur ini ekuivalen secara konseptual dengan *Young Tableau* parsial.

#### **4.4.1 Analisis Titik Awal: Mengapa Wajib Sudut Kanan Atas atau Kiri Bawah?**

> [!important] Dilema Titik Awal (The Starting Corner Dilemma)
> Sebuah matriks berdimensi dua memiliki 4 sudut:
> 1. **Sudut Kiri Atas $(1, 1)$:** Nilai terkecil dari seluruh matriks. Bergerak ke kanan nilainya membesar ($\ge$), bergerak ke bawah nilainya juga membesar ($\ge$). Jika target $x > A[1, 1]$, kita **tidak memiliki dasar deterministik** untuk memilih apakah harus bergerak ke kanan atau ke bawah! Kedua jalur sama-sama mungkin memuat target. Terjadi percabangan eksponensial (*branching*).
> 2. **Sudut Kanan Bawah $(m, n)$:** Nilai terbesar dari seluruh matriks. Bergerak ke kiri mengecil ($\le$), bergerak ke atas juga mengecil ($\le$). Mengalami ambiguitas percabangan yang simetris dengan sudut kiri atas.
> 3. **Sudut Kanan Atas $(1, n)$ (atau Sudut Kiri Bawah $(m, 1)$):**
>    - Bergerak ke **Kiri** $\implies$ nilai **mengecil** ($A[i][j-1] \le A[i][j]$).
>    - Bergerak ke **Bawah** $\implies$ nilai **membesar** ($A[i+1][j] \ge A[i][j]$).
>    - **Gradien nilai berada pada dua arah yang berlawanan secara ortogonal!** Hal ini memberikan sifat *decision tree* biner sempurna: setiap perbandingan mengeliminasi satu baris penuh ATAU satu kolom penuh secara deterministik!

---

#### **4.4.2 Algoritme Staircase Search (Saddleback Search) & Pseudocode**

![[searching-staircase-search-trace-11.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Jejak Eksekusi Staircase Search (Target = 9)
> Gambar di atas menelusuri pencarian target $x = 9$ pada matriks $4 \times 4$ terurut baris dan kolom:
> - **Titik Awal:** Mulai dari sudut kanan atas $(1, 4)$ dengan nilai elemen $11$.
> - **Langkah 1 (Sel $(1, 4) = 11$):**
>   - Bandingkan: $11 > 9$. Karena kolom 4 terurut dari atas ke bawah, semua elemen di bawah $11$ pada kolom 4 pasti $\ge 11 > 9$.
>   - **Aksi:** Eliminasi seluruh kolom 4! Bergerak ke **Kiri** $\implies (1, 3)$.
> - **Langkah 2 (Sel $(1, 3) = 7$):**
>   - Bandingkan: $7 < 9$. Karena baris 1 terurut dari kiri ke kanan, semua elemen di sebelah kiri $7$ pada baris 1 pasti $\le 7 < 9$.
>   - **Aksi:** Eliminasi seluruh baris 1! Bergerak ke **Bawah** $\implies (2, 3)$.
> - **Langkah 3 (Sel $(2, 3) = 8$):**
>   - Bandingkan: $8 < 9$. Semua elemen di kiri $8$ pada baris 2 pasti $< 9$.
>   - **Aksi:** Eliminasi seluruh baris 2! Bergerak ke **Bawah** $\implies (3, 3)$.
> - **Langkah 4 (Sel $(3, 3) = 9$):**
>   - Bandingkan: $9 == 9$. Target ditemukan! Kembalikan indeks $(3, 3)$.
> - **Total Langkah:** Hanya **4 langkah**, memangkas ruang matriks 16 elemen dengan sangat cepat.

```python
def staircase_search(M, x):
    """
    Algoritme Staircase Search (Saddleback Search)
    Prasyarat: Matriks M[m x n] terurut pada setiap baris dan setiap kolom
    Kompleksitas Waktu: O(m + n)
    Kompleksitas Ruang: O(1)
    """
    m = len(M)
    if m == 0:
        return (-1, -1)
    n = len(M[0])
    if n == 0:
        return (-1, -1)
        
    # Inisialisasi posisi pada sudut kanan atas
    i = 0      # Baris pertama (0-indexed)
    j = n - 1  # Kolom terakhir (0-indexed)
    
    while i < m and j >= 0:
        current = M[i][j]
        if current == x:
            return (i, j)  # Target ditemukan
        elif current > x:
            # Eliminasi seluruh kolom j (semua elemen di bawahnya pasti lebih besar)
            j -= 1         # Geser ke kiri
        else:
            # Eliminasi seluruh baris i (semua elemen di kirinya pasti lebih kecil)
            i += 1         # Geser ke bawah
            
    return (-1, -1)  # Target tidak ditemukan
```

---

#### **4.4.3 Pembuktian Matematis Kompleksitas Waktu Maksimal O(m + n)**

![[searching-staircase-search-path-12.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Lintasan Tangga Terburuk (Worst-Case Staircase Path)
> Gambar di atas membuktikan batas atas lintasan pencarian:
> 1. Setiap operasi perbandingan hanya menghasilkan satu dari tiga kemungkinan:
>    - Menemukan target (pencarian langsung selesai).
>    - Dekrementasi indeks kolom ($j \leftarrow j - 1$), bergerak ke kiri, mengeliminasi satu kolom.
>    - Inkrementasi indeks baris ($i \leftarrow i + 1$), bergerak ke bawah, mengeliminasi satu baris.
> 2. **Batas Maksimal Pergeseran Kolom:** Karena kolom berawal di $n-1$ dan paling jauh bergeser ke $0$, pergeseran ke kiri dapat terjadi paling banyak $n - 1$ kali.
> 3. **Batas Maksimal Pergeseran Baris:** Karena baris berawal di $0$ dan paling jauh bergeser ke $m-1$, pergeseran ke bawah dapat terjadi paling banyak $m - 1$ kali.
> 4. **Total Langkah Maksimum:** Lintasan membentuk pola anak tangga menurun (*staircase*). Jumlah total perbandingan paling banyak adalah:
>    $$\text{Langkah Maksimal} = (n - 1) + (m - 1) + 1 = m + n - 1$$

Secara formal, kompleksitas asimtotik waktu terburuk (*worst-case*) adalah:
$$T(m, n) = \mathcal{O}(m + n)$$

Untuk matriks persegi berukuran $n \times n$ ($m = n$):
$$T(n) = \mathcal{O}(2n - 1) = \Theta(n)$$

Pencarian berjalan dalam **waktu linier terhadap dimensi sisi matriks**, melompat jauh lebih cepat dibandingkan pendekatan per baris $\mathcal{O}(n \log n)$ dan pendekatan brute-force $\mathcal{O}(n^2)$.

---

### Kuis Interaktif Subbab 4: Pencarian dalam Ruang Dua Dimensi (Matriks 2D)

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-04.html]]

---

## **5. Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31**

> [!important] Soal Latihan Slide 31 Perkuliahan
> **Pertanyaan:**
> Tentukan algoritme apa yang terbaik untuk melakukan pencarian dalam sebuah matriks $A[m \times n]$ di mana berlaku kondisi:
> $$A[i][n] \le A[i+1][1], \quad \forall i \in \{1, 2, \dots, m-1\}$$
> dan setiap baris terurut secara monotonik menaik.
> Tentukan pula kompleksitas waktu dari algoritme tersebut!

---

### **5.1 Dekonstruksi Karakteristik Matriks Terurut Ketat (Strictly Sorted Matrix)**

Kondisi matematika yang diberikan pada soal:
$$A[i][n] \le A[i+1][1]$$
memiliki konsekuensi teoretis yang sangat mendalam:
1. Elemen **terakhir** pada baris ke-$i$ bernilai lebih kecil atau sama dengan elemen **pertama** pada baris berikutnya ($i+1$).
2. Karena setiap baris sudah terurut menaik secara internal:
   $$A[i][1] \le A[i][2] \le \dots \le A[i][n] \le A[i+1][1] \le A[i+1][2] \le \dots \le A[i+1][n]$$
3. **Konsekuensi Fundamental:** Seluruh elemen di dalam matriks $A[m \times n]$ membentuk **satu kesatuan barisan terurut total linier tunggal (*strictly total ordered sequence*)** dari elemen $A[1][1]$ hingga $A[m][n]$!
4. Matriks ini tidak lain adalah sebuah array satu dimensi (1D) berukuran $N = m \times n$ yang "dilipat" (*flattened*) ke dalam grid dua dimensi.

---

### **5.2 Strategi Solusi 1: Virtual 2D Binary Search (Flattened Index Mapping)**

Karena matriks ini setara dengan array 1D terurut berukuran $N = m \cdot n$, kita **tidak perlu** menggunakan Staircase Search berwaktu $\mathcal{O}(m+n)$. Kita dapat menerapkan **Binary Search 2D Virtual** penuh dengan kompleksitas **logaritmik**!

#### **Formulasi Pemetaan Indeks 1D ke 2D:**
Misalkan kita membentangkan matriks ke dalam indeks virtual linier $k \in [0, m \cdot n - 1]$. Setiap indeks linier $k$ dapat dipetakan secara bijektif ke koordinat baris $i$ dan kolom $j$ matriks (0-indexed) menggunakan pembagian bilangan bulat (*div*) dan modulus (*mod*):

$$\text{row}(k) = \left\lfloor \frac{k}{n} \right\rfloor$$
$$\text{col}(k) = k \bmod n$$

$$
\begin{aligned}
\text{di mana:} & \\
k & : \text{Indeks linier virtual } (0 \le k < m \cdot n). \\
n & : \text{Jumlah kolom dalam matriks.} \\
\lfloor k / n \rfloor & : \text{Operasi pembagian integer yang menghasilkan nomor baris matriks.} \\
k \bmod n & : \text{Operasi sisa pembagian yang menghasilkan nomor kolom matriks.}
\end{aligned}
$$

```python
def binary_search_strictly_sorted_matrix(M, x):
    """
    Solusi Terbaik Soal Latihan Slide 31: Virtual 2D Binary Search
    Kondisi: A[i][n] <= A[i+1][1]
    Kompleksitas Waktu: O(log(m * n)) = O(log m + log n)
    Kompleksitas Ruang: O(1)
    """
    m = len(M)
    if m == 0:
        return (-1, -1)
    n = len(M[0])
    if n == 0:
        return (-1, -1)
        
    low = 0
    high = (m * n) - 1
    
    while low <= high:
        mid = low + (high - low) // 2
        # Pemetaan koordinat virtual 1D -> 2D
        row = mid // n
        col = mid % n
        mid_val = M[row][col]
        
        if mid_val == x:
            return (row, col)
        elif mid_val < x:
            low = mid + 1
        else:
            high = mid - 1
            
    return (-1, -1)
```

#### **Analisis Kompleksitas Waktu Strategi 1:**
Ruang pencarian awal berukuran $N = m \cdot n$. Pada setiap langkah biseksi, ruang pencarian dipangkas separuh:
$$T(m, n) = \mathcal{O}(\log_2(m \cdot n)) = \mathcal{O}(\log_2 m + \log_2 n)$$

---

### **5.3 Strategi Solusi 2: Two-Phase Binary Search (Row-Selection + Element-Lookup)**

Sebagai pendekatan alternatif yang menghasilkan kompleksitas asimtotik yang identik, kita dapat memecah pencarian menjadi dua fase berurutan:
1. **Fase 1 (Pencarian Baris Kandidat):** Lakukan Binary Search pada kolom pertama matriks ($A[0][0], A[1][0], \dots, A[m-1][0]$) untuk menemukan indeks baris tunggal $r$ yang memenuhi:
   $$A[r][0] \le x \le A[r][n-1]$$
   Waktu komputasi Fase 1: $\mathcal{O}(\log m)$.
2. **Fase 2 (Pencarian Elemen pada Baris Terpilih):** Jalankan Binary Search biasa pada baris $r$ yang berukuran $n$:
   Waktu komputasi Fase 2: $\mathcal{O}(\log n)$.
3. **Total Kompleksitas Waktu:**
   $$T(m, n) = \mathcal{O}(\log m) + \mathcal{O}(\log n) = \mathcal{O}(\log(m \cdot n))$$

---

### **5.4 Komparasi Kinerja Kuantitatif: Staircase Search O(m+n) vs Virtual Binary Search O(log mn)**

Untuk melihat mengapa **Virtual 2D Binary Search** jauh lebih unggul pada kondisi matriks terurut ketat dibanding Staircase Search, perhatikan tabel perbandingan di bawah untuk berbagai ukuran matriks:

| Ukuran Matriks ($m \times n$) | Total Elemen ($m \cdot n$) | Staircase Search ($\approx m + n$) | Virtual Binary Search ($\approx \log_2(mn)$) | Rasio Efisiensi |
| :--- | :--- | :--- | :--- | :--- |
| **$100 \times 100$** | $10.000$ | $\approx 200$ langkah | $\approx 14$ langkah | **$14\times$ lebih cepat** |
| **$1.000 \times 1.000$** | $1.000.000$ | $\approx 2.000$ langkah | $\approx 20$ langkah | **$100\times$ lebih cepat** |
| **$10.000 \times 10.000$** | $100.000.000$ | $\approx 20.000$ langkah | $\approx 27$ langkah | **$740\times$ lebih cepat** |

> [!important] Jawaban Final Latihan Slide 31
> - **Algoritme Terbaik:** **Virtual 2D Binary Search (Flattened Index Binary Search)** atau **Two-Phase Binary Search**.
> - **Kompleksitas Waktu:** $\mathcal{O}(\log(m \cdot n))$ atau $\mathcal{O}(\log m + \log n)$ pada kasus terburuk dan rata-rata, serta $\mathcal{O}(1)$ pada kasus terbaik.

---

### Kuis Interaktif Subbab 5: Diskusi Lanjutan & Penyelesaian Soal Latihan Slide 31

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-05.html]]

---

## **6. Sintesis & Framework Analisis Menyeluruh Masalah Pencarian**

### **6.1 Tabel Komparasi Menyeluruh Algoritme Pencarian**

![[searching-algorithms-exploitation-summary-13.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Sifat Informasi yang Dieksploitasi oleh Setiap Algoritme
> Gambar di atas menyajikan sintesis tingkat tinggi dari korelasi antara sifat data dan strategi eliminasi kandidat:
> - **Linear Search:** Tidak mengeksploitasi keterurutan apa pun $\implies$ tidak ada eliminasi.
> - **Binary Search:** Mengeksploitasi keterurutan barisan $\implies$ eliminasi separuh kandidat ($50\%$).
> - **Interpolation Search:** Mengeksploitasi keterurutan + distribusi nilai $\implies$ lompat ke estimasi posisi sekan.
> - **Exponential Search:** Mengeksploitasi keterurutan + rentang dinamis $\implies$ doubling interval lalu biseksi.
> - **Staircase Search:** Mengeksploitasi keterurutan monoton 2D $\implies$ eliminasi satu baris atau satu kolom penuh per perbandingan.

Berikut adalah tabel komparasi teknis komprehensif seluruh algoritme yang dibahas dalam perkuliahan:

| Algoritme Pencarian | Prasyarat Struktur Data | Informasi yang Dieksploitasi | Best Case | Average Case | Worst Case | Kompleksitas Ruang | Rekomendasi Kasus Penggunaan |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Linear Search** | Sembarang (*Unsorted/Sorted*) | Tidak ada | $\mathcal{O}(1)$ | $\Theta(n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(1)$ | Koleksi kecil ($n < 20$), data tidak terurut, atau *linked list*. |
| **Binary Search** | 1D Terurut (*Random Access*) | Keterurutan (*Order*) | $\mathcal{O}(1)$ | $\Theta(\log n)$ | $\mathcal{O}(\log n)$ | $\mathcal{O}(1)$ iteratif | Standar baku untuk data terurut statis dalam array diskret. |
| **Interpolation Search** | 1D Terurut (*Uniform Distribution*) | Keterurutan + Distribusi Nilai | $\mathcal{O}(1)$ | $\Theta(\log \log n)$ | $\mathcal{O}(n)$ | $\mathcal{O}(1)$ | Dataset terurut sangat besar dengan nilai terdistribusi merata (misal: ID berurutan, timestamp sensor seragam). |
| **Exponential Search** | 1D Terurut (*Unbounded / Unknown Size*) | Keterurutan + Ekspansi Rentang | $\mathcal{O}(1)$ | $\Theta(\log p)$ | $\mathcal{O}(\log p)$ | $\mathcal{O}(1)$ | *Data stream*, file tanpa batas akhir yang pasti, atau target dicurigai berada di dekat awal array ($p \ll n$). |
| **2D Linear Search** | Matriks 2D Acak | Tidak ada | $\mathcal{O}(1)$ | $\Theta(mn)$ | $\mathcal{O}(mn)$ | $\mathcal{O}(1)$ | Matriks tanpa pola keterurutan apa pun. |
| **2D Row Binary Search**| Matriks Terurut Baris Saja | Keterurutan Baris | $\mathcal{O}(1)$ | $\Theta(m \log n)$ | $\mathcal{O}(m \log n)$ | $\mathcal{O}(1)$ | Matriks di mana data hanya terurut per baris secara independen. |
| **Staircase Search** | Matriks Terurut Monoton 2D | Keterurutan Baris dan Kolom | $\mathcal{O}(1)$ | $\Theta(m + n)$ | $\mathcal{O}(m + n)$ | $\mathcal{O}(1)$ | Matriks Young Tableau, tabel perkalian, grid koordinat spasial monoton. |
| **Virtual 2D Binary** | Matriks Terurut Ketat ($A[i][n] \le A[i+1][1]$) | Keterurutan Total Linier 1D | $\mathcal{O}(1)$ | $\Theta(\log mn)$ | $\mathcal{O}(\log mn)$ | $\mathcal{O}(1)$ | Matriks yang merupakan hasil pembungkusan (*wrapping*) dari array 1D terurut. |

---

### **6.2 Pohon Keputusan Desain Algoritme Pencarian (Decision Tree)**

![[searching-strategy-decision-tree-14.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Pohon Keputusan dari Karakteristik Data ke Strategi Pencarian
> Bagan alur di atas memandu pemilihan algoritme berdasarkan pengetahuan apriori data:
> 1. Evaluasi dimensi struktur: Apakah data berdimensi 1D atau Matriks 2D?
> 2. Jika 1D:
>    - Tidak terurut $\implies$ **Linear Search**.
>    - Terurut:
>      - Jika ukuran tidak terbatas / target di awal $\implies$ **Exponential Search**.
>      - Jika distribusi seragam $\implies$ **Interpolation Search**.
>      - Jika distribusi umum $\implies$ **Binary Search**.
> 3. Jika 2D (Matriks):
>    - Acak $\implies$ **Linear Search 2D**.
>    - Terurut baris saja $\implies$ **Binary Search per Baris**.
>    - Terurut baris dan kolom $\implies$ **Staircase Search**.
>    - Terurut ketat ($A[i][n] \le A[i+1][1]$) $\implies$ **Virtual 2D Binary Search**.

---

### **6.3 Framework 7 Tahapan Analisis Komprehensif**

![[searching-complete-analysis-process-15.png]]

> [!abstract] Dekonstruksi Analitis Gambar: Tujuh Tahapan Rekayasa Analisis Pencarian
> Gambar di atas menyajikan metodologi terstruktur 7 langkah (*The Complete Analysis Process*) dalam menganalisis setiap masalah pencarian komputasi:
> 1. **Step 1 - Searching Problem Formulation:** Definisikan koleksi data dan target $x$ yang ingin diverifikasi keberadaannya atau ditentukan posisinya.
> 2. **Step 2 - Identify Data Structure:** Identifikasi topologi data (Unsorted, Sorted 1D, Matrix 2D, Bounded vs Unbounded).
> 3. **Step 3 - Identify What Can Be Eliminated:** Tentukan kemampuan eliminasi kandidat (Apakah separuh elemen? Suatu rentang kontinu? Atau satu baris/kolom penuh?).
> 4. **Step 4 - Choose / Design Search Strategy:** Pilih strategi yang sesuai (Linear, Binary, Interpolation, Exponential, atau Staircase Search).
> 5. **Step 5 - Analyze Operation Count:** Hitung jumlah operasi perbandingan pada *Best Case*, *Worst Case*, dan *Average Case*.
> 6. **Step 6 - Time Complexity Derivation:** Nyatakan batas asimtotik pertumbuhan menggunakan notasi Big-O, Omega, dan Theta ($\mathcal{O}(1), \mathcal{O}(\log \log n), \mathcal{O}(\log n), \mathcal{O}(m+n), \mathcal{O}(mn)$).
> 7. **Step 7 - Check Assumptions & Edge Cases:** Verifikasi seluruh asumsi prasyarat (apakah data duplikat tertangani, mitigasi pembagian nol, penanganan array kosong, dan target di ujung ekstrem).

---

### **6.4 Filosofi Desain: "What do we know that allows us not to search?"**

Rangkuman filosofis terpenting dari seluruh materi perkuliahan ke-6 Analisis Algoritme diungkapkan dalam aksioma berikut:

$$\boxed{\text{Struktur Data yang Lebih Berguna} \implies \text{Lebih Banyak Kandidat yang Dieliminasi} \implies \text{Pencarian Jauh Lebih Cepat}}$$

Pertanyaan kunci bagi seorang *software engineer* dan *algorithm designer* dalam merancang solusi berkinerja tinggi bukanlah sekadar:
$$\mathbf{"How\ do\ we\ search?"}$$
melainkan:
$$\mathbf{"What\ do\ we\ know\ about\ the\ data\ that\ allows\ us\ NOT\ to\ search?"}$$

---

### Kuis Interaktif Subbab 6: Sintesis & Framework Analisis Menyeluruh Masalah Pencarian

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p06-quiz-subbab-06.html]]

---

## **7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

```mermaid
flowchart TD
    Root["<b>Kuliah 6: Algoritma Searching</b>"]

    %% Branch 1: Paradigma Eliminasi Kandidat
    Root --> B1["<b>1. Paradigma Eliminasi Kandidat</b>"]
    B1 --> B1_1["<b>Prinsip Reduksi Entropi</b><br/>Kecepatan ditentukan oleh kemampuan mengeliminasi<br/>kandidat tanpa menginspeksi mereka secara eksplisit"]
    B1 --> B1_2["<b>Linear vs Binary Search</b><br/>- Linear: Unsorted, inspeksi sekuensial, O(n)<br/>- Binary: Sorted, eliminasi biseksi 50%, O(log n)"]
    B1 --> B1_3["<b>4 Dimensi Informasi Data</b><br/>1. Data Order (Keterurutan)<br/>2. Value Distribution (Kerapatan Nilai)<br/>3. Search Range (Terbatas vs Unbounded)<br/>4. Spatial Dimensions (1D vs 2D Matriks)"]
    B1 --> B1_4["<b>Limitasi Binary Search</b><br/>Bersifat buta distribusi (distribution-agnostic),<br/>tetap 4 langkah pada uniform maupun skewed data"]

    %% Branch 2: Interpolation Search
    Root --> B2["<b>2. Interpolation Search</b>"]
    B2 --> B2_1["<b>Konsep Geometris Garis Sekan</b><br/>Estimasi posisi dari nilai target:<br/>pos = lo + floor([(x - A[lo])/(A[hi] - A[lo])] * (hi - lo))"]
    B2 --> B2_2["<b>Kinerja Empiris Komparatif</b><br/>- Linear Distribution: Langsung tepat 1 langkah O(1)<br/>- Skewed Distribution: Meleset berulang, 5 langkah (kalah dari binary)"]
    B2 --> B2_3["<b>Edge Case: Division by Zero</b><br/>Jika A[L] == A[R], penyebut = 0 (Fatal Crash!)<br/>Solusi: Uji A[L] == x dalam O(1), return L atau NOT-FOUND"]
    B2 --> B2_4["<b>Kompleksitas Asimtotik</b><br/>- Best: Theta(1)<br/>- Average (Uniform): r_k = n^(1/2)^k ==> Theta(log log n)<br/>- Worst (Skewed): Degradasi linier Theta(n)"]

    %% Branch 3: Exponential Search
    Root --> B3["<b>3. Exponential Search</b>"]
    B3 --> B3_1["<b>Masalah Unbounded Arrays</b><br/>Array dinamis / infinite stream tanpa batas atas n diketahui"]
    B3 --> B3_2["<b>Fase 1: Doubling (Galloping)</b><br/>Periksa indeks i = 1, 2, 4, 8, ..., 2^k hingga A[i] >= x<br/>Menemukan kurungan rentang (i/2, i] dalam O(log p)"]
    B3 --> B3_3["<b>Fase 2: Local Binary Search</b><br/>Biseksi pada interval tertutup [i/2, min(i, n-1)]<br/>Kompleksitas: O(log p)"]
    B3 --> B3_4["<b>Keunggulan Rekayasa Sistem</b><br/>Sangat unggul saat target di awal (p << n),<br/>menghindari scan panjang array di awal"]

    %% Branch 4: Pencarian Ruang 2D (Matriks)
    Root --> B4["<b>4. Pencarian Ruang 2D (Matriks)</b>"]
    B4 --> B4_1["<b>Kondisi 1: Matriks Acak</b><br/>Tidak ada struktur ==> Brute force nested loop O(mn)"]
    B4 --> B4_2["<b>Kondisi 2: Terurut Baris Saja</b><br/>Binary search per baris ==> O(m log n)"]
    B4 --> B4_3["<b>Kondisi 3: Monoton 2D (Baris & Kolom Terurut)</b><br/>- Staircase Search mulai dari sudut kanan atas (1, n)<br/>- current > target ==> Move Left (eliminasi kolom)<br/>- current < target ==> Move Down (eliminasi baris)<br/>- Lintasan tangga maksimal m + n - 1 ==> O(m + n)"]
    B4 --> B4_4["<b>Kasus Khusus Latihan: Terurut Ketat</b><br/>A[i][n] <= A[i+1][1] ==> Flattened 1D array<br/>Solusi: Virtual 2D Binary Search row=k/n, col=k%n ==> O(log mn)"]

    %% Branch 5: Framework Analisis & Filosofi
    Root --> B5["<b>5. Metodologi Analisis & Filosofi Desain</b>"]
    B5 --> B5_1["<b>Framework 7 Tahapan</b><br/>Problem -> Structure -> Elimination -> Algorithm -> Counting -> Complexity -> Edge Cases"]
    B5 --> B5_2["<b>Aksioma Utama Desain Algoritme</b><br/>More Structure ==> More Elimination ==> Faster Searching<br/>'What do we know that allows us NOT to search?'"]

    %% Styling
    style Root fill:#0f172a,stroke:#38bdf8,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B3 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B4 fill:#fdf2f8,stroke:#db2777,stroke-width:2px
    style B5 fill:#f3e8ff,stroke:#9333ea,stroke-width:2px
```

### **Struktur Taksonomi Konsep Pertemuan 6**

- **I. Fondasi Eliminasi Ruang Pencarian:**
  - *Filosofi Eliminasi:* Kinerja algoritme ditentukan oleh fraksi kandidat yang disingkirkan tanpa inspeksi eksplisit.
  - *Keterurutan sebagai Pengurang Entropi:* Mentransformasikan pencarian linear tak terarah $\mathcal{O}(n)$ menjadi pemotongan ruang biner $\mathcal{O}(\log n)$.
  - *Empat Dimensi Informasi:* Eksploitasi data melampaui keterurutan sederhana, merambah ke densitas distribusi nilai, keterbatasan rentang indeks, dan topologi dimensional.
- **II. Pencarian Berbasis Distribusi Nilai (Interpolation Search):**
  - *Model Garis Sekan Geometris:* Menghitung estimasi posisi proporsional $pos = lo + \lfloor \frac{target - A[lo]}{A[hi] - A[lo]} \times (hi - lo) \rfloor$.
  - *Skalabilitas Asimtotik:* Mencapai $\Theta(\log \log n)$ pada distribusi seragam kontinu melalui penyusutan ukuran berorde akar ($n \to n^{1/2} \to n^{1/4} \dots$).
  - *Kerentanan Rekayasa & Mitigasi:* Degradasi ke $\mathcal{O}(n)$ pada distribusi eksponensial/skewed, serta penanganan fatal exception *division by zero* pada duplikasi nilai ($A[L] == A[R]$) dalam waktu $\mathcal{O}(1)$.
- **III. Pencarian Dinamis pada Rentang Tak Terbatas (Exponential Search):**
  - *Strategi Doubling Eksponensial:* Menggandakan indeks pencarian ($1, 2, 4, 8, \dots, 2^k$) untuk mengurung target pada rentang $(2^{k-1}, 2^k]$.
  - *Kompleksitas Posisi Relatif:* Waktu eksekusi $\mathcal{O}(\log p)$ yang proporsional terhadap jarak target dari awal array, ideal untuk struktur *infinite streaming* atau pencarian lokal di awal array.
- **IV. Topologi Pencarian Dua Dimensi (Matriks 2D):**
  - *Matriks Acak:* Brute-force inspeksi penuh $\mathcal{O}(mn)$.
  - *Matriks Terurut Baris:* Binary search per baris $\mathcal{O}(m \log n)$.
  - *Matriks Monoton 2D (Young Tableau-like):* Staircase Search dari sudut kanan atas $(1, n)$ yang menjamin gradien nilai berlawanan, menghasilkan eliminasi ortogonal baris/kolom dengan total langkah $m + n - 1 \implies \mathcal{O}(m + n)$.
  - *Matriks Terurut Ketat ($A[i][n] \le A[i+1][1]$):* Pemetaan indeks virtual $1D \leftrightarrow 2D$ melalui $(\lfloor k/n \rfloor, k \bmod n)$, memangkas kompleksitas hingga $\mathcal{O}(\log(mn)) = \mathcal{O}(\log m + \log n)$.
- **V. Metodologi Rekayasa Algoritme Komprehensif:**
  - Penerapan framework 7 tahapan analisis sistematis untuk menjamin kebenaran batas tepi (*edge cases*) dan optimalitas asimtotik.

---

## **🏷️ Tag & Link Terkait**

- `#analisis-algoritme` `#searching-algorithms` `#linear-search` `#binary-search` `#interpolation-search` `#exponential-search` `#staircase-search` `#saddleback-search` `#matrix-search` `#candidate-elimination` `#kompleksitas-asimtotik`
- Catatan terkait: [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi]], [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)]], [[#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|Pertemuan 7: Algoritme Pengurutan (Sorting)]]

---


# **📚 Pertemuan 7: Algoritme Pengurutan (Sorting)**

> [!abstract] Ringkasan Eksekutif
> Catatan akademis ini membedah arsitektur fundamental dan landasan matematika dari **algoritme pengurutan (*sorting algorithms*)**, merentang dari paradigma berbasis perbandingan (*comparison-based sorts*) seperti [[Insertion Sort]], [[Merge Sort]], dan [[Quick Sort]], hingga paradigma non-komparasi berwaktu linier yaitu [[Counting Sort]]. Analisis dilakukan secara formal melalui kalkulus asimtotik waktu dan ruang ($O, \Omega, \Theta$), perumusan relasi rekursi serta penyelesaiannya menggunakan [[Teorema Master]] dan analisis nilai harapan (*probabilistic expected value*). Selain aspek teoretis, catatan ini mengevaluasi dimensi kritis pemilihan algoritme—seperti **stabilitas (*stability*)** dan sifat **in-place**—serta menelaah implementasi hibrida dunia nyata (seperti Timsort dan Introsort) dalam memenuhi ambang batas *Service Level Agreement* (SLA) dan efisiensi memori pada sistem rekayasa perangkat lunak berskala masif.

---

## **📑 Daftar Isi**

- [[#1. Pengantar dan Taksonomi Algoritme Pengurutan]]
  - [[#1.1 Definisi Formal Masalah Pengurutan]]
  - [[#1.2 Taksonomi Paradigma Desain Algoritme]]
- [[#2. Insertion Sort: Pendekatan Inkremental]]
  - [[#2.1 Intuisi dan Analogi Pengurutan Kartu]]
  - [[#2.2 Pseudocode dan Penjelasan Baris-demi-Baris]]
  - [[#2.3 Analisis Kompleksitas Matematika Formal]]
    - [[#2.3.1 Analisis Best Case dan Klarifikasi Notasi]]
    - [[#2.3.2 Analisis Worst Case (Kasus Terburuk)]]
    - [[#2.3.3 Analisis Average Case (Kasus Rata-rata)]]
  - [[#2.4 Analisis Stabilitas dan Ruang Memori]]
- [[#3. Merge Sort: Paradigma Divide and Conquer]]
  - [[#3.1 Prinsip Fundamental Divide and Conquer]]
  - [[#3.2 Visualisasi Pohon Rekursi Divide and Conquer]]
  - [[#3.3 Pseudocode Algoritme Utama dan Subrutin MERGE]]
  - [[#3.4 Pembuktian Relasi Rekursi Menggunakan Teorema Master]]
  - [[#3.5 Analisis Sifat Invariansi Best, Worst, dan Average Case]]
  - [[#3.6 Evaluasi Memori Tambahan dan Preservasi Stabilitas]]
- [[#4. Quick Sort: Partisi Berbasis Pivot]]
  - [[#4.1 Prinsip Partisi dan Pemilihan Pivot]]
  - [[#4.2 Pseudocode Skema Partisi Hoare]]
  - [[#4.3 Formulasi Relasi Rekursi Umum]]
  - [[#4.4 Analisis Kasus Ekstrem: Best Case vs Worst Case]]
  - [[#4.5 Penurunan Matematis Kasus Rata-rata (Nilai Ekspektasi)]]
- [[#5. Counting Sort: Paradigma Non-Comparison]]
  - [[#5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)]]
  - [[#5.2 Mekanisme Tiga Tahap Counting Sort]]
  - [[#5.3 Pseudocode Counting Sort]]
  - [[#5.4 Analisis Kompleksitas Waktu dan Ruang]]
  - [[#5.5 Pembahasan Bilangan Desimal, Pecahan, dan Rentang Nilai Ekstrem]]
- [[#6. Kriteria Pemilihan Algoritme Pengurutan]]
  - [[#6.1 Dimensi Stabilitas (Stability)]]
  - [[#6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)]]
  - [[#6.3 Matriks Komparasi Komprehensif Seluruh Algoritme]]
  - [[#6.4 Diagram Alir Pengambilan Keputusan Algoritme]]
- [[#7. Praktik dan Implementasi Analisis Algoritme di Industri]]
  - [[#7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud]]
  - [[#7.2 Jaminan SLA/SLO dan Mitigasi Tail Latency (p99/p99.9)]]
  - [[#7.3 Paradoks Ukuran Data Kecil dan Algoritme Hibrida Modern]]
  - [[#7.4 Kompleksitas Memori dan Pencegahan Out-of-Memory (OOM) Crash]]
- [[#8. Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare]]
  - [[#8.1 Pseudocode Skema Partisi Lomuto]]
  - [[#8.2 Komparasi Mekanisme Partisi: Lomuto vs Hoare]]
  - [[#8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat]]
- [[#9. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]

---

## **1. Pengantar dan Taksonomi Algoritme Pengurutan**

### **1.1 Definisi Formal Masalah Pengurutan**

> [!info] Definisi Formal Masalah Pengurutan (*Sorting Problem*)
> Diberikan sebuah barisan (*sequence*) dari $n$ buah elemen input:
> $$\langle a_1, a_2, a_3, \dots, a_n \rangle$$
> Masalah pengurutan bertujuan untuk menghasilkan permutasi baru:
> $$\langle a'_1, a'_2, a'_3, \dots, a'_n \rangle$$
> sedemikian rupa sehingga memenuhi relasi urutan total monotonik naik (*monotonically non-decreasing order*):
> $$a'_1 \le a'_2 \le a'_3 \le \dots \le a'_n$$
> atau terurut monotonik turun (*monotonically non-increasing order*) jika disyaratkan sebaliknya.

Secara formal, elemen-elemen yang diurutkan dapat berupa tipe data primitif sederhana (seperti integer atau floating-point) maupun rekaman data komposit (*composite records*). Dalam konteks rekaman komposit, nilai yang dijadikan acuan pembandingan disebut sebagai **kunci pengurutan (*sorting key*)**, sedangkan data lain yang melekat pada rekaman tersebut disebut sebagai **data satelit (*satellite data*)**.

```mermaid
flowchart LR
    A["Array Acak Input<br/><code>[A[1], A[2], ..., A[n]]</code>"] --> B["Mesin Pengurutan<br/>(Sorting Engine)"]
    B --> C["Array Terurut Output<br/><code>[A'[1] &le; A'[2] &le; ... &le; A'[n]]</code>"]
    style A fill:#ffebee,stroke:#c62828
    style B fill:#e3f2fd,stroke:#1565c0,stroke-width:2px
    style C fill:#e8f5e9,stroke:#2e7d32
```

---

### **1.2 Taksonomi Paradigma Desain Algoritme**

Algoritme pengurutan diklasifikasikan ke dalam beberapa paradigma perancangan:

1. **Algoritme Berbasis Perbandingan (*Comparison-Based Sorts*):**
   - Menentukan urutan elemen murni melalui operasi perbandingan biner ($a_i \le a_j$ atau $a_i > a_j$).
   - Contoh klasik: [[Bubble Sort]], [[Insertion Sort]], [[Selection Sort]], [[Merge Sort]], [[Quick Sort]], dan [[Heap Sort]].
   - Secara matematis dibatasi oleh batas bawah teoretis (*theoretical lower bound*) $\Omega(n \log n)$ pada kasus terburuk (*worst-case*).
2. **Algoritme Non-Komparasi (*Non-Comparison Sorts*):**
   - Tidak membandingkan elemen satu sama lain secara berpasangan. Menggunakan properti intrinsik data, seperti pemetaan nilai diskret ke indeks memori (*direct addressing*) atau dekomposisi representasi digit biner/desimal.
   - Contoh: [[Counting Sort]], [[Radix Sort]], dan [[Bucket Sort]].
   - Mampu mencapai kompleksitas waktu linier $\Theta(n)$ di bawah asumsi distribusi nilai input tertentu.

---

### Kuis Interaktif Subbab 1: Pengantar dan Taksonomi Algoritme Pengurutan

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 1** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-01.html]]

---

## **2. Insertion Sort: Pendekatan Inkremental**

### **2.1 Intuisi dan Analogi Pengurutan Kartu**

[[Insertion Sort]] menerapkan strategi desain inkremental (*incremental approach*). Cara kerja algoritme ini identik dengan kebiasaan manusia saat menyusun kartu remi di tangan:

![[sorting-insertion-sort-playing-cards-01.png]]

#### Bedah Analitis Ilustrasi Visual:
- **Komponen Kartu Terurut (Tangan Kiri):** Kartu $\{2, 4, 6, 10\}$ berada dalam posisi sudah terurut di tangan kiri, merepresentasikan sub-array terurut $A[1 \dots i-1]$.
- **Elemen yang Disisipkan (*Key*):** Kartu $\{3\}$ diambil dari atas meja, merepresentasikan elemen baru $A[i]$ yang belum diproses.
- **Mekanisme Perbandingan dan Pergeseran:** Nilai kartu $\{3\}$ dibandingkan dari kanan ke kiri:
  1. $3 < 10 \implies 10$ digeser ke kanan.
  2. $3 < 6 \implies 6$ digeser ke kanan.
  3. $3 < 4 \implies 4$ digeser ke kanan.
  4. $3 \ge 2 \implies$ titik henti ditemukan! Kartu $\{3\}$ disisipkan tepat di antara kartu $\{2\}$ dan $\{4\}$.
- **Kesimpulan Teknis:** Pada setiap langkah ke-$i$, sub-array $A[1 \dots i-1]$ dijamin selalu terurut, dan elemen $A[i]$ disisipkan ke posisi relatif yang tepat dengan menggeser elemen-elemen yang lebih besar satu posisi ke kanan.

---

### **2.2 Pseudocode dan Penjelasan Baris-demi-Baris**

Berikut adalah implementasi formal dari algoritme Insertion Sort:

![[sorting-insertion-sort-pseudocode-02.png]]

```pseudocode
INSERTION-SORT(A[1..n]):
  for i <- 2 to n:
    key <- A[i]
    j <- i - 1
    while j >= 1 and A[j] > key:
      A[j+1] <- A[j]
      j <- j - 1
    A[j+1] <- key
```

#### Dekonstruksi Mekanisme Instruksi:
- **Baris 2 (`for i <- 2 to n`):** Iterasi dimulai dari elemen kedua hingga akhir array. Elemen pertama $A[1]$ secara trivial dianggap sebagai sub-array terurut berukuran 1.
- **Baris 3 (`key <- A[i]`):** Menyimpan nilai elemen yang sedang diproses ke dalam variabel temporer $key$ agar nilainya tidak tertimpa saat operasi pergeseran berlangsung.
- **Baris 4 (`j <- i - 1`):** Menginisialisasi indeks penunjuk $j$ ke elemen tepat di sebelah kiri $key$.
- **Baris 5 (`while j >= 1 and A[j] > key`):** Mengevaluasi dua kondisi: memastikan indeks tidak keluar dari batas bawah array ($j \ge 1$), dan nilai elemen pembanding lebih besar dari nilai kunci ($A[j] > key$).
- **Baris 6–7 (`A[j+1] <- A[j]`; `j <- j - 1`):** Menggeser elemen $A[j]$ ke posisi $A[j+1]$, lalu memundurkan pointer $j$ ke kiri untuk memeriksa elemen berikutnya.
- **Baris 8 (`A[j+1] <- key`):** Menempatkan nilai $key$ ke dalam celah kosong yang telah diciptakan.

> [!info] Invarian Loop (*Loop Invariant*) Insertion Sort
> Pada setiap awal iterasi loop luar `for` (baris 2), sub-array $A[1 \dots i-1]$ selalu terdiri dari elemen-elemen yang semula berada di $A[1 \dots i-1]$, tetapi kini berada dalam kondisi **terurut monotonik naik**.

---

### **2.3 Analisis Kompleksitas Matematika Formal**

Untuk menganalisis waktu komputasi secara presisi, kita menetapkan konstanta biaya $c_k$ untuk mengeksekusi baris kode ke-$k$, dan $t_i$ sebagai frekuensi pengujian kondisi loop `while` pada iterasi ke-$i$:

$$T(n) = c_1 n + c_2(n-1) + c_3(n-1) + c_4 \sum_{i=2}^n t_i + c_5 \sum_{i=2}^n (t_i - 1) + c_6 \sum_{i=2}^n (t_i - 1) + c_7(n-1)$$

di mana:
- $n$: Jumlah elemen dalam array $A$.
- $c_1, c_2, \dots, c_7$: Konstanta waktu eksekusi instruksi primitif per baris pada prosesor.
- $t_i$: Jumlah berapa kali kondisi `while` (baris 5) diuji untuk setiap nilai $i$.

---

#### **2.3.1 Analisis Best Case dan Klarifikasi Notasi**

> [!important] Kasus Terbaik (*Best-Case*)
> Kasus terbaik tercapai ketika array input **sudah terurut secara sempurna** ($A[1] \le A[2] \le \dots \le A[n]$).

- **Evaluasi Frekuensi:**
  Untuk setiap $i$, pada evaluasi pertama $j = i-1$, kondisi $A[j] > key$ langsung menghasilkan nilai **FALSE** ($A[i-1] \le A[i]$). Loop `while` tidak pernah mengeksekusi baris 6 dan 7.
  Maka, nilai pengujian kondisi loop adalah konstan:
  $$t_i = 1 \quad \forall i \in \{2, 3, \dots, n\}$$
  Akibatnya, $\sum_{i=2}^n (t_i - 1) = \sum_{i=2}^n (1 - 1) = 0$.

- **Substitusi Waktu:**
  $$T_{best}(n) = c_1 n + c_2(n-1) + c_3(n-1) + c_4(n-1) + c_7(n-1)$$
  $$T_{best}(n) = (c_1 + c_2 + c_3 + c_4 + c_7)n - (c_2 + c_3 + c_4 + c_7) = \Theta(n)$$

> [!warning] Klarifikasi Notasi $O(1)$ pada Slide Presentasi
> Pada Slide 6 tercantum pertanyaan: *"Best case: O(1) • Kapan?"*. Terdapat dua perspektif analitis untuk menjawab pertanyaan ini:
> 1. **Perspektif Per-Elemen / Operasi Tunggal:** Untuk menyisipkan satu elemen baru ke dalam array yang sudah terurut pada posisi akhir, pengujian kondisi hanya membutuhkan $1$ kali komparasi sehingga berbiaya $\mathcal{O}(1)$.
> 2. **Kasus Batas Trivial (*Trivial Boundary Case*):** Jika ukuran input adalah array dengan elemen tunggal ($n \le 1$), algoritme langsung berhenti tanpa eksekusi loop sehingga membutuhkan waktu $\mathcal{O}(1)$.
> 3. **Perspektif Total Array Berukuran $n$:** Untuk memverifikasi bahwa array berukuran $n$ sudah terurut, algoritme wajib mengeksekusi $n-1$ kali perbandingan pada loop luar. Oleh karena itu, waktu pengurutan array utuh pada kasus terbaik secara matematis adalah **$\Theta(n)$** (linier).

---

#### **2.3.2 Analisis Worst Case (Kasus Terburuk)**

> [!important] Kasus Terburuk (*Worst-Case*)
> Kasus terburuk tercapai ketika array input berada dalam kondisi **terurut terbalik secara monotonik turun** ($A[1] > A[2] > \dots > A[n]$).

- **Evaluasi Frekuensi:**
  Setiap elemen $key = A[i]$ harus dibandingkan dengan seluruh elemen pada sub-array $A[1 \dots i-1]$ dan digeser hingga mencapai indeks paling awal ($j=0$).
  Maka, kondisi `while` dievaluasi sebanyak $i$ kali:
  $$t_i = i \quad \forall i \in \{2, 3, \dots, n\}$$

- **Penjumlahan Deret Aritmetika:**
  $$\sum_{i=2}^n t_i = \sum_{i=2}^n i = \left(\sum_{i=1}^n i\right) - 1 = \frac{n(n+1)}{2} - 1$$
  $$\sum_{i=2}^n (t_i - 1) = \sum_{i=2}^n (i - 1) = \sum_{k=1}^{n-1} k = \frac{n(n-1)}{2}$$

- **Substitusi Waktu:**
  $$T_{worst}(n) = c_4 \left(\frac{n(n+1)}{2} - 1\right) + (c_5 + c_6)\left(\frac{n(n-1)}{2}\right) + \mathcal{O}(n)$$
  $$T_{worst}(n) = \left(\frac{c_4 + c_5 + c_6}{2}\right)n^2 + \left(c_1 + c_2 + c_3 + \frac{c_4 - c_5 - c_6}{2} + c_7\right)n - \text{konstanta}$$
  $$T_{worst}(n) = \Theta(n^2)$$

---

#### **2.3.3 Analisis Average Case (Kasus Rata-rata)**

- **Evaluasi Probabilistik:**
  Diasumsikan seluruh permutasi susunan array memiliki peluang kemunculan yang seragam ($1/n!$). Secara rata-rata, separuh elemen pada sub-array $A[1 \dots i-1]$ bernilai lebih kecil dari $key$, dan separuh lainnya bernilai lebih besar.
  Maka, frekuensi perbandingan rata-rata adalah:
  $$t_i \approx \frac{i}{2}$$

- **Penjumlahan Deret Rata-rata:**
  $$\sum_{i=2}^n t_i \approx \frac{1}{2} \sum_{i=2}^n i = \frac{1}{2} \left(\frac{n^2 + n}{2} - 1\right) = \frac{n^2 + n - 2}{4} = \Theta(n^2)$$
  $$T_{avg}(n) = \Theta(n^2)$$

---

### **2.4 Analisis Stabilitas dan Ruang Memori**

- **Stabilitas (Stabil):**
  Insertion Sort bersifat **stabil**. Hal ini dijamin oleh operator pembanding ketat `A[j] > key` pada baris 5 pseudocode. Jika terdapat dua elemen identik dengan $A[j] == key$, perulangan `while` segera berhenti. Elemen $key$ ditempatkan tepat di sebelah kanan elemen kembarannya, sehingga urutan relatif aslinya tidak berubah.
- **Ruang Memori (In-Place):**
  Algoritme ini bersifat **in-place** karena hanya menggunakan sejumlah variabel skalar pembantu ($i, j, key$) tanpa memerlukan alokasi array tambahan. Kompleksitas ruang bantuannya adalah $\mathcal{O}(1)$.

---

### Kuis Interaktif Subbab 2: Insertion Sort: Pendekatan Inkremental

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 2** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-02.html]]

---

## **3. Merge Sort: Paradigma Divide and Conquer**

### **3.1 Prinsip Fundamental Divide and Conquer**

[[Merge Sort]] dirancang oleh John von Neumann pada tahun 1945 menggunakan paradigma pemecahan masalah rekursif **Divide and Conquer**:

1. **Divide (Bagi):** Membagi array berukuran $n$ menjadi dua sub-array simetris berukuran $\lfloor n/2 \rfloor$ dan $\lceil n/2 \rceil$. Biaya waktu: $\Theta(1)$.
2. **Conquer (Taklukkan):** Mengurutkan kedua sub-array secara rekursif hingga mencapai basis berukuran $n \le 1$.
3. **Combine / Merge (Gabung):** Menggabungkan dua sub-array yang sudah terurut menjadi satu array terurut utuh. Seluruh inti komputasi dan perbandingan terjadi pada tahap ini dengan biaya $\Theta(n)$.

---

### **3.2 Visualisasi Pohon Rekursi Divide and Conquer**

```mermaid
flowchart TD
    subgraph Fase_Divide ["Fase 1: Dekomposisi Rekursif (Divide)"]
        L0["A[1..8]: [38, 27, 43, 3, 9, 82, 10, 19]"] --> L1A["A[1..4]: [38, 27, 43, 3]"]
        L0 --> L1B["A[5..8]: [9, 82, 10, 19]"]
        L1A --> L2A["[38, 27]"]
        L1A --> L2B["[43, 3]"]
        L1B --> L2C["[9, 82]"]
        L1B --> L2D["[10, 19]"]
        L2A --> L3A["[38]"]
        L2A --> L3B["[27]"]
        L2B --> L3C["[43]"]
        L2B --> L3D["[3]"]
        L2C --> L3E["[9]"]
        L2C --> L3F["[82]"]
        L2D --> L3G["[10]"]
        L2D --> L3H["[19]"]
    end

    subgraph Fase_Combine ["Fase 2: Penggabungan Bertingkat (Combine / MERGE)"]
        L3A & L3B --> M2A["[27, 38]"]
        L3C & L3D --> M2B["[3, 43]"]
        L3E & L3F --> M2C["[9, 82]"]
        L3G & L3H --> M2D["[10, 19]"]
        M2A & M2B --> M1A["[3, 27, 38, 43]"]
        M2C & M2D --> M1B["[9, 10, 19, 82]"]
        M1A & M1B --> M0["Output Terurut: [3, 9, 10, 19, 27, 38, 43, 82]"]
    end

    style L0 fill:#e1f5fe,stroke:#0288d1
    style M0 fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

---

### **3.3 Pseudocode Algoritme Utama dan Subrutin MERGE**

Berikut adalah implementasi formal dari algoritme Merge Sort beserta subrutin penggabungan (`MERGE`):

![[sorting-merge-sort-pseudocode-03.png]]

```pseudocode
MERGE-SORT(A[1..n]):
  if n <= 1: return
  mid <- floor(n/2)
  // sort Left half A[1..mid] and right half A[mid+1..n]
  MERGE-SORT(A[1..mid])
  MERGE-SORT(A[mid+1..n])
  MERGE(A, 1, mid, n)
```

![[sorting-merge-subroutine-pseudocode-04.png]]

```pseudocode
MERGE(A, l, m, r):           // merges A[l..m] and A[m+1..r] (both sorted)
  nL <- m - l + 1
  nR <- r - m
  L <- new array[1..nL]
  R <- new array[1..nR]
  for i <- 1..nL: L[i] <- A[l + i - 1]
  for j <- 1..nR: R[j] <- A[m + j]

  i <- 1; j <- 1; k <- l
  while i <= nL and j <= nR:
    if L[i] <= R[j]:         // <= keeps stability
      A[k] <- L[i]; i <- i + 1
    else:
      A[k] <- R[j]; j <- j + 1
    k <- k + 1

  while i <= nL: A[k] <- L[i]; i <- i + 1; k <- k + 1
  while j <= nR: A[k] <- R[j]; j <- j + 1; k <- k + 1
```

#### Bedah Subrutin `MERGE`:
1. **Alokasi Buffer:** Baris 3–4 membuat array pembantu $L$ berukuran $n_L = m - l + 1$ dan $R$ berukuran $n_R = r - m$.
2. **Penyalinan Data:** Baris 5–6 menyalin elemen sub-array kiri dan kanan ke memori $L$ dan $R$.
3. **Penggabungan Terurut:** Baris 9–15 membandingkan elemen terkecil yang belum terpakai dari $L$ dan $R$. Perhatikan catatan kritis pada baris 11: pembanding `L[i] <= R[j]` sengaja menggunakan relasi $\le$ agar elemen dari sub-array kiri didahulukan ketika terdapat elemen kembar, sehingga **menjamin stabilitas algoritme**.
4. **Pembersihan Sisa Elemen:** Baris 17–18 menyalin sisa elemen dari $L$ atau $R$ yang belum habis dipindahkan.

---

### **3.4 Pembuktian Relasi Rekursi Menggunakan Teorema Master**

Formulasi relasi rekursi untuk Merge Sort adalah:

$$T(n) = \begin{cases} \Theta(1) & \text{jika } n = 1 \\ 2T\left(\frac{n}{2}\right) + \Theta(n) & \text{jika } n > 1 \end{cases}$$

di mana:
- $T(n)$: Waktu eksekusi total untuk array berukuran $n$.
- $2T(n/2)$: Biaya rekursif untuk menyelesaikan 2 sub-masalah berukuran $n/2$.
- $\Theta(n)$: Biaya eksekusi prosedur `MERGE` untuk menggabungkan $n$ total elemen.

```mermaid
flowchart TD
    subgraph Analisis_Pohon_Biaya ["Pohon Rekursi Biaya Merge Sort"]
        R0["Level 0: Biaya cn &nbsp; (1 node berukuran n)"]
        R0 --> R1A["Level 1: cn/2"]
        R0 --> R1B["Level 1: cn/2"]
        R1A --> R2A["Level 2: cn/4"]
        R1A --> R2B["Level 2: cn/4"]
        R1B --> R2C["Level 2: cn/4"]
        R1B --> R2D["Level 2: cn/4"]
    end
    Tot0["Total Biaya Level 0 = cn"]
    Tot1["Total Biaya Level 1 = 2 &times; (cn/2) = cn"]
    Tot2["Total Biaya Level 2 = 4 &times; (cn/4) = cn"]
    TotK["Total Tingkat Kedalaman = log&sub2; n + 1"]
```

#### Pembuktian Formal dengan [[Teorema Master]]:
Bentuk umum relasi rekursi Teorema Master:
$$T(n) = a T\left(\frac{n}{b}\right) + f(n)$$

1. **Identifikasi Parameter:**
   - $a = 2$ (jumlah cabang sub-masalah rekursif).
   - $b = 2$ (faktor penyusutan ukuran sub-masalah).
   - $f(n) = \Theta(n) = \Theta(n^1)$ (biaya kombinasi di luar rekursi).

2. **Kalkulasi Nilai Kritis Asimtotik:**
   $$\log_b a = \log_2 2 = 1 \implies n^{\log_b a} = n^1 = n$$

3. **Perbandingan Relatif:**
   Bandingkan $f(n)$ dengan $n^{\log_b a}$:
   $$f(n) = \Theta(n) = \Theta(n^{\log_b a})$$

4. **Aplikasi Kasus 2 Teorema Master:**
   Karena laju pertumbuhan $f(n)$ setara dengan $n^{\log_b a}$, maka berlaku **Kasus 2 Teorema Master**:
   $$T(n) = \Theta(n^{\log_b a} \log n) = \Theta(n^1 \log n) = \Theta(n \log n)$$

---

### **3.5 Analisis Sifat Invariansi Best, Worst, dan Average Case**

> [!important] Apakah Worst-Case dan Best-Case pada Merge Sort Bernilai Sama?
> **Ya, sepenuhnya identik.**
> Berbeda dengan Insertion Sort yang memiliki mekanisme terminasi dini (*early break*) pada loop `while`, algoritme Merge Sort **selalu membagi array tepat di tengah** dan subrutin `MERGE` selalu memindai kedua belahan array hingga habis tanpa memedulikan apakah data masukan sudah terurut rapi, terurut terbalik, ataupun acak.
> 
> Dengan demikian, pada seluruh kondisi input:
> $$T_{best}(n) = T_{worst}(n) = T_{avg}(n) = \Theta(n \log n)$$

---

### **3.6 Evaluasi Memori Tambahan dan Preservasi Stabilitas**

- **Kompleksitas Ruang (Not In-Place):**
  Merge Sort membutuhkan alokasi memori dinamis untuk array temporer $L$ dan $R$ pada setiap pemanggilan `MERGE`. Jumlah elemen yang disalin pada level penggabungan terdalam adalah sebesar $n$, sehingga kompleksitas memori bantuannya adalah:
  $$\text{Auxiliary Space} = \mathcal{O}(n)$$
  Selain itu, tumpukan panggilan rekursi (*recursion call stack*) membutuhkan memori sebesar $\mathcal{O}(\log n)$. Karena membutuhkan memori tambahan yang sebanding dengan ukuran data, Merge Sort **bukan merupakan algoritme in-place**.
- **Stabilitas (Stabil):**
  Merge Sort mempertahankan sifat **stabil** secara sempurna karena kondisi `if L[i] <= R[j]` memastikan elemen dari belahan kiri array selalu diutamakan saat terjadi kesamaan nilai kunci.

---

### Kuis Interaktif Subbab 3: Merge Sort: Paradigma Divide and Conquer

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 3** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-03.html]]

---

## **4. Quick Sort: Partisi Berbasis Pivot**

### **4.1 Prinsip Partisi dan Pemilihan Pivot**

[[Quick Sort]] diciptakan oleh Tony Hoare pada tahun 1959. Sama seperti Merge Sort, algoritme ini berbasis *Divide and Conquer*, namun memiliki perbedaan filosofi perancangan yang sangat mendasar:
- **Merge Sort:** Tahap *Divide* trivial ($\Theta(1)$), seluruh kerja berat berada di tahap *Combine* ($\Theta(n)$).
- **Quick Sort:** Seluruh kerja komputasi berat dilakukan di tahap *Divide* melalui proses **partisi** ($\Theta(n)$), sedangkan tahap *Combine* tidak memerlukan operasi komputasi apa pun ($\Theta(1)$ / trivial).

Array dipartisi menggunakan sebuah elemen pembanding yang disebut **pivot**:
- Sub-array kiri: Seluruh elemen bernilai $\le \text{pivot}$.
- Sub-array kanan: Seluruh elemen bernilai $\ge \text{pivot}$.

---

### **4.2 Pseudocode Skema Partisi Hoare**

Berikut adalah implementasi Quick Sort standar menggunakan skema partisi asli dari Tony Hoare (*Hoare Partition Scheme*):

![[sorting-quicksort-hoare-pseudocode-05.png]]

```pseudocode
QUICKSORT(A, l, r):
  if l >= r: return
  p <- PARTITION(A, l, r)
  QUICKSORT(A, l, p)
  QUICKSORT(A, p+1, r)

PARTITION(A, l, r):         // returns index p such that all in [l..p] <= pivot <= all in [p+1..r]
  pivot <- A[floor((l + r)/2)]
  i <- l
  j <- r
  while true:
    while A[i] < pivot: i <- i + 1
    while A[j] > pivot: j <- j - 1
    if i >= j: return j
    swap A[i], A[j]
    i <- i + 1
    j <- j - 1
```

#### Analisis Mekanisme Partisi Hoare:
- **Pemilihan Pivot:** Baris 8 memilih elemen pivot di posisi tengah: $pivot = A[\lfloor(l+r)/2\rfloor]$.
- **Dua Penunjuk Bidireksional (*Two Pointers*):**
  - Penunjuk $i$ bergerak dari batas kiri ke kanan mencari elemen yang melanggar kondisi ($A[i] \ge pivot$).
  - Penunjuk $j$ bergerak dari batas kanan ke kiri mencari elemen yang melanggar kondisi ($A[j] \le pivot$).
- **Pertukaran Elemen (*Swap*):** Jika $i < j$, kedua elemen yang salah posisi tersebut ditukar tempat pada baris 15.
- **Titik Temu (*Meeting Point*):** Ketika $i \ge j$, partisi selesai dan indeks $j$ dikembalikan sebagai titik potong rekursif. Perhatikan bahwa elemen pivot tidak harus berada pada posisi finalnya, melainkan membagi array menjadi belahan $[l \dots p]$ dan $[p+1 \dots r]$.

---

### **4.3 Formulasi Relasi Rekursi Umum**

Misalkan prosedur partisi membagi array berukuran $n$ menjadi sisi kiri berukuran $i$ dan sisi kanan berukuran $n - i - 1$ (atau $n - i$ pada skema Hoare):

$$T(n) = T(i) + T(n - i - 1) + cn$$

di mana:
- $n$: Ukuran sub-array yang sedang diurutkan.
- $i$: Ukuran sub-array partisi sisi kiri ($0 \le i \le n-1$).
- $n - i - 1$: Ukuran sub-array partisi sisi kanan.
- $cn = \Theta(n)$: Biaya waktu linier untuk memindai seluruh elemen array selama prosedur partisi.

---

### **4.4 Analisis Kasus Ekstrem: Best Case vs Worst Case**

#### **4.4.1 Kasus Terburuk (Worst Case) – Partisi Asimetris Maksimal**

> [!warning] Kondisi Kasus Terburuk
> Terjadi ketika pemilihan pivot selalu menghasilkan pembagian paling tidak seimbang, yaitu satu sisi partisi berukuran $0$ dan sisi lainnya berukuran $n-1$. Hal ini dapat terjadi jika pivot selalu merupakan elemen minimum atau maksimum (misal pada array yang sudah terurut jika pivot diambil dari elemen ujung).

Relasi rekursi terburuk:
$$T(n) = T(n - 1) + T(0) + cn = T(n - 1) + cn$$

Ekspansi substitusi berulang:
$$T(n) = cn + c(n-1) + c(n-2) + \dots + c(1) + T(0)$$
$$T(n) = c \sum_{k=1}^n k = c \frac{n(n+1)}{2} = \Theta(n^2)$$

#### **4.4.2 Kasus Terbaik (Best Case) – Partisi Simetris Sempurna**

> [!important] Kondisi Kasus Terbaik
> Terjadi ketika pivot selalu jatuh tepat di nilai median sehingga membagi array menjadi dua sub-array yang seimbang sempurna dengan ukuran masing-masing tidak lebih dari $\lfloor n/2 \rfloor$.

Relasi rekursi terbaik:
$$T(n) = 2T\left(\frac{n}{2}\right) + cn$$

Menggunakan Teorema Master (Kasus 2 dengan $a=2, b=2, f(n)=cn$):
$$T(n) = \Theta(n \log n)$$

---

### **4.5 Penurunan Matematis Kasus Rata-rata (Nilai Ekspektasi)**

Pada kasus rata-rata, kita mengasumsikan bahwa setiap elemen memiliki probabilitas yang sama untuk terpilih sebagai pemotong partisi ke-$i$ dengan peluang seragam $1/n$ untuk setiap $i \in \{0, 1, \dots, n-1\}$.

$$E[T(n)] = \frac{1}{n} \sum_{i=0}^{n-1} (E[T(i)] + E[T(n - 1 - i)]) + cn$$

Karena $\sum_{i=0}^{n-1} E[T(n - 1 - i)] = \sum_{k=0}^{n-1} E[T(k)]$, maka kedua suku penjumlahan tersebut adalah identik:

$$E[T(n)] = \frac{2}{n} \sum_{k=0}^{n-1} E[T(k)] + cn$$

#### Penurunan Solusi Menggunakan Metode Teleskoping:

1. **Kalikan kedua ruas dengan $n$:**
   $$n E[T(n)] = 2 \sum_{k=0}^{n-1} E[T(k)] + cn^2 \quad \text{--- (Persamaan 1)}$$

2. **Tuliskan relasi yang sama untuk ukuran input $n-1$:**
   $$(n-1) E[T(n-1)] = 2 \sum_{k=0}^{n-2} E[T(k)] + c(n-1)^2 \quad \text{--- (Persamaan 2)}$$

3. **Kurangkan Persamaan 1 dengan Persamaan 2:**
   $$n E[T(n)] - (n-1) E[T(n-1)] = 2 E[T(n-1)] + c[n^2 - (n-1)^2]$$
   $$n E[T(n)] - (n-1) E[T(n-1)] = 2 E[T(n-1)] + c(2n - 1)$$
   $$n E[T(n)] = (n+1) E[T(n-1)] + c(2n - 1)$$

4. **Bagi kedua ruas dengan $n(n+1)$:**
   $$\frac{E[T(n)]}{n+1} = \frac{E[T(n-1)]}{n} + \frac{c(2n - 1)}{n(n+1)}$$

5. **Aproksimasi batas atas suku non-rekursif:**
   Karena $\frac{2n - 1}{n(n+1)} \le \frac{2n}{n(n+1)} = \frac{2}{n+1}$, kita lakukan substitusi berulang (teleskoping):
   $$\frac{E[T(n)]}{n+1} = \frac{E[T(1)]}{2} + 2c \sum_{k=2}^n \frac{1}{k+1}$$

6. **Evaluasi Deret Harmonik:**
   Deret harmonik $\sum_{k=1}^n \frac{1}{k} = \ln n + \mathcal{O}(1)$. Oleh karena itu:
   $$\frac{E[T(n)]}{n+1} = \mathcal{O}(\ln n)$$
   $$E[T(n)] = \mathcal{O}(n \ln n) = \Theta(n \log n)$$

> [!important] Kesimpulan Ekspektasi Quick Sort
> Meskipun dalam skenario kasus terburuk Quick Sort memiliki kompleksitas $\Theta(n^2)$, nilai ekspektasi pada permutasi masukan acak terbukti secara matematis adalah **$\Theta(n \log n)$**. Karena konstanta pengali persembunyiannya sangat kecil, Quick Sort di dunia nyata umumnya berjalan $2\times$ hingga $3\times$ lebih cepat daripada Merge Sort dan Heap Sort.

---

### Kuis Interaktif Subbab 4: Quick Sort: Partisi Berbasis Pivot

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 4** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-04.html]]

---

## **5. Counting Sort: Paradigma Non-Comparison**

### **5.1 Batasan Teoretis Algoritme Komparasi (Decision Tree Theorem)**

> [!info] Teorema Batas Bawah Komparasi (*Decision Tree Theorem*)
> Setiap algoritme pengurutan berbasis perbandingan dapat direpresentasikan sebagai sebuah pohon keputusan biner (*binary decision tree*).
> - Daun (*leaves*) dari pohon tersebut harus merepresentasikan seluruh kemungkinan susunan permutasi dari $n$ elemen input, yaitu sebanyak $n!$ kemungkinan.
> - Kedalaman pohon terpanjang melambangkan jumlah perbandingan maksimum pada kasus terburuk.
> 
> Menurut sifat pohon biner berkedalaman $h$ dengan $L$ daun:
> $$n! \le L \le 2^h \implies h \ge \log_2(n!)$$
> Menggunakan Aproksimasi Stirling ($\ln(n!) \approx n \ln n - n$):
> $$h \ge \sum_{i=1}^n \log_2 i \ge \sum_{i=\lfloor n/2 \rfloor}^n \log_2\left(\frac{n}{2}\right) \ge \frac{n}{2} \log_2\left(\frac{n}{2}\right) = \Omega(n \log n)$$

[[Counting Sort]] mampu menembus batas bawah $\Omega(n \log n)$ ini karena **tidak melakukan operasi pembandingan antarelemen secara berpasangan**, melainkan mengkalkulasi frekuensi kemunculan nilai menggunakan indeks array langsung.

---

### **5.2 Mekanisme Tiga Tahap Counting Sort**

Counting Sort mengasumsikan setiap elemen masukan merupakan bilangan bulat dalam rentang diskret $0$ hingga $k$:

```mermaid
flowchart TD
    S1["<b>Tahap 1: Penghitungan Frekuensi</b><br/>Iterasi A[1..n] &rarr; Hitung frekuensi tiap nilai ke dalam array C[0..k]"] --> S2["<b>Tahap 2: Akumulasi Prefix-Sum</b><br/>Transformasi C[v] = C[v] + C[v-1]<br/>C[v] kini menyimpan jumlah elemen dengan nilai &le; v"]
    S2 --> S3["<b>Tahap 3: Penempatan Mundur Stabil</b><br/>Iterasi mundur dari n ke 1:<br/>Ambil v = A[i] &rarr; Tempatkan ke B[C[v]] &rarr; Dekremen C[v]"]
    
    style S1 fill:#fff3e0,stroke:#e65100
    style S2 fill:#e1f5fe,stroke:#0288d1
    style S3 fill:#e8f5e9,stroke:#2e7d32,stroke-width:2px
```

---

### **5.3 Pseudocode Counting Sort**

Berikut adalah implementasi formal Counting Sort:

![[sorting-counting-sort-pseudocode-06.png]]

```pseudocode
COUNTING-SORT(A[1..n], k):
  // 1) Hitung frekuensi setiap nilai
  C <- new array[0..k] filled with 0
  for i <- 1 to n:
    C[A[i]] <- C[A[i]] + 1

  // 2) Prefix-sum: C[v] = banyak elemen <= v
  for v <- 1 to k:
    C[v] <- C[v] + C[v-1]

  // 3) Tempatkan elemen ke array output B
  B <- new array[1..n]
  for i <- n downto 1:
    v <- A[i]
    pos <- C[v]
    B[pos] <- A[i]
    C[v] <- C[v] - 1

  return B
```

#### Bedah Analitis Pseudocode:
- **Baris 2–5 (Frekuensi):** Menginisialisasi array $C$ berukuran $k+1$ dengan nol, lalu menghitung kemunculan setiap nilai $A[i]$. Waktu: $\Theta(n + k)$.
- **Baris 7–9 (Prefix-Sum):** Mengakumulasi jumlah elemen secara bertahap. Jika $C[3] = 7$, berarti terdapat tepat 7 elemen dalam array masukan yang bernilai $\le 3$. Waktu: $\Theta(k)$.
- **Baris 11–16 (Penempatan Stabil):** Mengisi array output $B$. Perhatikan **arah loop `for i <- n downto 1`**: penelusuran secara terbalik (*reverse order*) menjamin bahwa jika terdapat elemen dengan nilai yang sama, elemen yang muncul paling akhir pada array input akan menempati posisi tertinggi yang tersedia pada array output $B$. Hal ini mempertahankan urutan aslinya, sehingga **Counting Sort terbukti stabil**. Waktu: $\Theta(n)$.

---

### **5.4 Analisis Kompleksitas Waktu dan Ruang**

- **Kompleksitas Waktu:**
  $$T(n, k) = \Theta(k) + \Theta(n) + \Theta(k) + \Theta(n) = \Theta(n + k)$$
  - Jika rentang nilai $k$ proporsional linier terhadap jumlah data ($k = \mathcal{O}(n)$), maka kompleksitas waktu menjadi **$\Theta(n)$** (waktu linier murni).
  - Namun jika rentang nilai $k$ sangat besar relatif terhadap $n$ (misalnya $k = n^2$ atau $k = 10^9$), kompleksitas waktu menjadi didominasi oleh $\Theta(k)$ yang menjadikannya sangat tidak efisien.
- **Kompleksitas Ruang:**
  $$\text{Space}(n, k) = \Theta(n + k)$$
  Algoritme memerlukan alokasi memori tambahan untuk array $C$ berukuran $k+1$ dan array $B$ berukuran $n$. Counting Sort **bukan algoritme in-place**.

---

### **5.5 Pembahasan Bilangan Desimal, Pecahan, dan Rentang Nilai Ekstrem**

> [!question] Apakah Counting Sort Dapat Diterapkan pada Data Pecahan / Desimal?
> Pertanyaan pada Slide 18 ini dijawab secara analitis sebagai berikut:
> 1. **Keterbatasan Struktural:** Counting Sort secara langsung **tidak dapat diterapkan** pada bilangan riil/pecahan kontinu. Array frekuensi $C$ membutuhkan indeks integer diskret non-negatif. Bilangan pecahan memiliki rentang kontinu tak hingga di antara dua bilangan bulat, sehingga tidak mungkin dipetakan secara satu-ke-satu ke dalam indeks array memori berhingga.
> 2. **Metode Skalasi Presisi Tetap (*Fixed-Point Scaling*):** Jika bilangan desimal memiliki jumlah angka di belakang koma yang tetap (misal 2 digit desimal untuk mata uang), data dapat dikalikan dengan faktor pengali $10^d$ (misal $100$) lalu dibulatkan ke integer.
> 3. **Solusi Alternatif yang Tepat:**
>    - **[[Bucket Sort]]:** Dirancang khusus untuk data kontinu desimal yang terdistribusi seragam dalam interval $[0, 1)$. Interval dibagi menjadi $n$ ember (*buckets*), masing-masing diurutkan dengan Insertion Sort, lalu digabungkan dengan ekspektasi waktu linier $\mathcal{O}(n)$.
>    - **[[Radix Sort]]:** Mengurutkan bilangan floating-point dengan memperlakukan representasi bit biner IEEE 754 sebagai kunci multikolom.

---

### Kuis Interaktif Subbab 5: Counting Sort: Paradigma Non-Comparison

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 5** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-05.html]]

---

## **6. Kriteria Pemilihan Algoritme Pengurutan**

### **6.1 Dimensi Stabilitas (Stability)**

> [!info] Definisi Stabilitas Pengurutan (*Sorting Stability*)
> Sebuah algoritme pengurutan dikatakan **stabil** jika mempertahankan urutan relatif dari elemen-elemen yang memiliki nilai kunci (*key*) yang setara.
> Secara formal, jika $A[i] = A[j]$ dan indeks awal $i < j$, maka pada array terurut hasil permutasi, posisi akhir $i'$ dan $j'$ wajib memenuhi $i' < j'$.

```mermaid
flowchart LR
    subgraph Data_Awal ["Array Masukan Awal"]
        E1["Objek A: Nilai 4 (Warna Biru)"]
        E2["Objek B: Nilai 2 (Warna Merah)"]
        E3["Objek C: Nilai 4 (Warna Hijau)"]
    end

    subgraph Hasil_Stabil ["Pengurutan Stabil (Urutan 4 Biru tetap mendahului 4 Hijau)"]
        S1["Objek B: Nilai 2 (Merah)"] --> S2["Objek A: Nilai 4 (Biru)"] --> S3["Objek C: Nilai 4 (Hijau)"]
    end

    subgraph Hasil_Tidak_Stabil ["Pengurutan Tidak Stabil (Posisi Elemen Kembar Tertukar)"]
        U1["Objek B: Nilai 2 (Merah)"] --> U2["Objek C: Nilai 4 (Hijau)"] --> U3["Objek A: Nilai 4 (Biru)"]
    end
    
    Data_Awal --> Hasil_Stabil
    Data_Awal --> Hasil_Tidak_Stabil
```

- **Algoritme Stabil:** [[Insertion Sort]], [[Merge Sort]], [[Counting Sort]], [[Bubble Sort]], [[Timsort]].
- **Algoritme Tidak Stabil:** [[Quick Sort]], [[Heap Sort]], [[Selection Sort]].

Urgensi stabilitas sangat krusial pada penyortiran multi-kunci (*multi-level sorting*), misalnya menyortir daftar mahasiswa berdasarkan "Jurusan", setelah sebelumnya sudah disortir berdasarkan "Nama". Jika algoritme kedua stabil, urutan alfabetis nama di dalam jurusan yang sama tidak akan berantakan.

---

### **6.2 Dimensi Efisiensi Memori (In-Place vs Out-of-Place)**

> [!info] Definisi Karakteristik In-Place
> Algoritme pengurutan dikategorikan sebagai **in-place** apabila kebutuhan memori tambahan di luar array input adalah konstan ($\mathcal{O}(1)$), atau paling banyak $\mathcal{O}(\log n)$ semata-mata untuk frame tumpukan rekursi (*call stack*).

- **In-Place:** Insertion Sort ($\mathcal{O}(1)$), Quick Sort ($\mathcal{O}(\log n)$ stack rekursi), Heap Sort ($\mathcal{O}(1)$).
- **Out-of-Place:** Merge Sort ($\mathcal{O}(n)$ alokasi buffer), Counting Sort ($\mathcal{O}(n + k)$ untuk array $B$ dan $C$).

---

### **6.3 Matriks Komparasi Komprehensif Seluruh Algoritme**

| Algoritme Pengurutan | Paradigma Desain | Best-Case Time | Average-Case Time | Worst-Case Time | Space Complexity | In-Place? | Stabil? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bubble Sort** | Brute Force / Exchange | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\mathcal{O}(1)$ | **Ya** | **Ya** |
| **Insertion Sort** | Inkremental / Pergeseran | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\mathcal{O}(1)$ | **Ya** | **Ya** |
| **Merge Sort** | Divide and Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\mathcal{O}(n)$ | Tidak | **Ya** |
| **Quick Sort (Hoare)** | Divide & Conquer / Pivot | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\mathcal{O}(\log n)$ | **Ya** | Tidak |
| **Quick Sort (Lomuto)**| Divide & Conquer / Pivot | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\mathcal{O}(\log n)$ | **Ya** | Tidak |
| **Counting Sort** | Non-Comparison / Index | $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | $\mathcal{O}(n + k)$ | Tidak | **Ya** |
| **Heap Sort** | Selection / Binary Heap | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\mathcal{O}(1)$ | **Ya** | Tidak |

---

### **6.4 Diagram Alir Pengambilan Keputusan Algoritme**

```mermaid
flowchart TD
    Start(["Mulai: Pemilihan Algoritme"]) --> Q1{"Apakah tipe data adalah integer<br/>diskret dengan rentang nilai k kecil (k &approx; n)?"}
    Q1 -- Ya --> CS["Gunakan <b>Counting Sort</b><br/>(Waktu Linier &Theta;(n+k))"]
    Q1 -- Tidak --> Q2{"Apakah stabilitas urutan relatif<br/>elemen kembar mutlak diwajibkan?"}
    
    Q2 -- Ya --> Q3{"Apakah memori tambahan &Theta;(n)<br/>tersedia melimpah di RAM?"}
    Q3 -- Ya --> MS["Gunakan <b>Merge Sort</b> atau <b>Timsort</b><br/>(Stabil, &Theta;(n log n))"]
    Q3 -- Tidak --> Q4{"Apakah ukuran data kecil (n &le; 32)?"}
    Q4 -- Ya --> IS["Gunakan <b>Insertion Sort</b><br/>(Stabil, In-Place &Theta;(1) memori)"]
    Q4 -- Tidak --> Fallback["Gunakan <b>Block Sort</b> / Merge Sort In-Place"]

    Q2 -- Tidak --> Q5{"Apakah batas terburuk &Theta;(n log n)<br/>wajib dijamin secara mutlak (SLA ketat)?"}
    Q5 -- Ya --> HS["Gunakan <b>Heap Sort</b> atau <b>Introsort</b><br/>(Worst-case &Theta;(n log n), In-place)"]
    Q5 -- Tidak --> QS["Gunakan <b>Quick Sort</b> teroptimasi<br/>(Sangat cepat pada rata-rata kasus)"]

    style CS fill:#e8f5e9,stroke:#2e7d32
    style MS fill:#e1f5fe,stroke:#0288d1
    style IS fill:#fffde7,stroke:#fbc02d
    style HS fill:#f3e5f5,stroke:#7b1fa2
    style QS fill:#fff3e0,stroke:#e65100
```

---

### Kuis Interaktif Subbab 6: Kriteria Pemilihan Algoritme Pengurutan

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 6** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-06.html]]

---

## **7. Praktik dan Implementasi Analisis Algoritme di Industri**

### **7.1 Skalabilitas Sistem dan Biaya Infrastruktur Cloud**

Dalam komputasi awan (*cloud infrastructure*), kompleksitas asimtotik berkorelasi langsung dengan tagihan finansial (*financial billing*) operasional:
- Misalkan sebuah layanan mikro e-commerce memproses $n = 10^7$ transaksi.
- Algoritme $\Theta(n^2)$ membutuhkan sekitar $10^{14}$ operasi komputasi. Pada prosesor standar berkemampuan $10^9$ instruksi/detik, dibutuhkan waktu eksekusi sekitar **$100.000$ detik ($27,7$ jam)** pada satu core CPU.
- Algoritme $\Theta(n \log n)$ hanya membutuhkan sekitar $10^7 \times 24 \approx 2,4 \times 10^8$ operasi, yang tuntas hanya dalam waktu **$0,24$ detik**!
- Menggunakan algoritme yang salah pada skala industri berarti perusahaan harus membayar ribuan instans server komputasi tambahan di AWS/GCP hanya untuk menutupi ketidakefisienan perangkat lunak.

---

### **7.2 Jaminan SLA/SLO dan Mitigasi Tail Latency (p99/p99.9)**

Dalam perjanjian tingkat layanan (*Service Level Agreement* / SLA), insinyur tidak hanya mengukur waktu rata-rata (*mean latency*), melainkan berfokus pada **latensi ekor (*tail latency*)** persentil ke-99 ($p99$) dan ke-99.9 ($p99.9$):
- Jika Quick Sort standar digunakan pada sistem backend tanpa mitigasi, penyerang siber dapat mengirimkan susunan data berbahaya yang memicu partisi terburuk $\Theta(n^2)$ secara sengaja (*Algorithmic Complexity Attack* / Denial of Service).
- Hal ini akan memicu latensi $p99$ melonjak drastis, antrean request macet (*thread pool starvation*), dan melanggar batas SLA kontrak bisnis.

---

### **7.3 Paradoks Ukuran Data Kecil dan Algoritme Hibrida Modern**

> [!important] Paradoks Kinerja Data Kecil
> Teori asimtotik Big-O mengabaikan faktor konstanta $c$ dan suku berorde rendah. Namun, pada ukuran data kecil ($n \le 16$ hingga $n \le 64$), algoritme kuadratik seperti **Insertion Sort terbukti lebih cepat daripada Quick Sort dan Merge Sort**!

Penyebab fenomena data kecil ini meliputi:
1. **Faktor Konstanta Rendah:** Insertion Sort memiliki baris instruksi perulangan dalam yang sangat ringkas dan sederhana.
2. **Nol Overhead Rekursi:** Tidak memerlukan alokasi bingkai tumpukan fungsi (*stack frame push/pop*) dan pengalihan instruksi (*branch jump*).
3. **Lokalitas Cache Prosesor (*CPU Cache Locality*):** Seluruh elemen sub-array kecil muat dalam cache L1 CPU, meminimalkan latensi pembacaan memori (*cache misses*).
4. **Prediksi Percabangan Efisien (*Branch Predictor Friendly*):** Alur perulangan teratur mempermudah unit perangkat keras CPU melakukan eksekusi spekulatif.

#### Algoritme Standar Industri di Dunia Nyata:
- **[[Timsort]] (Python `sort()`, Java `Arrays.sort` untuk Objek):**
  Algoritme hibrida adaptif yang membagi data menjadi blok-blok terurut (*natural runs*). Jika ukuran blok lebih kecil dari $32$ atau $64$, Timsort beralih menggunakan Insertion Sort (*Binary Insertion Sort*), lalu menggabungkan seluruh run menggunakan teknik Merge Sort yang dioptimasi.
- **[[Introsort]] (C++ STL `std::sort`):**
  Mengawali proses dengan Quick Sort. Algoritme memantau kedalaman rekursi: jika kedalaman melampaui ambang batas $2 \lfloor \log_2 n \rfloor$ (indikasi degradasi ke arah kasus terburuk), Introsort secara otomatis beralih (*fallback*) ke **Heap Sort** demi menjamin batas atas $\mathcal{O}(n \log n)$. Ketika ukuran sub-array menyusut menjadi $n \le 16$, eksekusi dialihkan ke **Insertion Sort**.

---

### **7.4 Kompleksitas Memori dan Pencegahan Out-of-Memory (OOM) Crash**

Pada aplikasi berskala data masif (*Big Data*) atau perangkat tertanam (*embedded systems* / IoT):
- Kompleksitas memori Merge Sort yang membutuhkan alokasi $\mathcal{O}(n)$ menjadi batasan yang tidak dapat diterima. Jika kita mengurutkan array berukuran $64\text{ GB}$ pada sistem dengan RAM $64\text{ GB}$, Merge Sort akan langsung menyebabkan sistem kehabisan memori (*Out-of-Memory*), memicu mekanisme OS *OOM Killer* yang mematikan proses (*server crash*).
- Pada skenario dengan keterbatasan memori fisik yang ketat, arsitek sistem wajib memprioritaskan algoritme *in-place* seperti Quick Sort atau Heap Sort.

---

### Kuis Interaktif Subbab 7: Praktik dan Implementasi Analisis Algoritme di Industri

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 7** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-07.html]]

---

## **8. Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare**

### **8.1 Pseudocode Skema Partisi Lomuto**

Berikut adalah implementasi Quick Sort dengan skema partisi Lomuto (*Lomuto Partition Scheme*):

![[sorting-quicksort-lomuto-pseudocode-07.png]]

```pseudocode
QUICKSORT-LOMUTO(A, l, r):
  if l >= r: return
  p <- PARTITION-LOMUTO(A, l, r)
  QUICKSORT-LOMUTO(A, l, p-1)
  QUICKSORT-LOMUTO(A, p+1, r)

PARTITION-LOMUTO(A, l, r):
  pivot <- A[r]
  i <- l
  for j <- l to r-1:
    if A[j] <= pivot:
      swap A[i], A[j]
      i <- i + 1
  swap A[i], A[r]
  return i
```

---

### **8.2 Komparasi Mekanisme Partisi: Lomuto vs Hoare**

```mermaid
flowchart TD
    subgraph Skema_Lomuto ["Skema Partisi Lomuto"]
        L_Piv["Pivot selalu di ujung kanan: A[r]"]
        L_Ptr["Pointer searah: j memindai dari l ke r-1,<br/>i menjaga batas partisi elemen &le; pivot"]
        L_Swap["Banyak Swap: Melakukan swap setiap kali A[j] &le; pivot"]
        L_Rec["Rekursi Asimetris:<br/>Memanggil [l..p-1] dan [p+1..r]<br/>(Pivot sudah terkunci di indeks p)"]
        L_Piv --> L_Ptr --> L_Swap --> L_Rec
    end

    subgraph Skema_Hoare ["Skema Partisi Hoare (Standar)"]
        H_Piv["Pivot di elemen tengah: A[floor((l+r)/2)]"]
        H_Ptr["Dua pointer berlawanan arah: i dari l ke kanan,<br/>j dari r ke kiri hingga saling bertemu"]
        H_Swap["Hemat Swap: Hanya menukar saat kedua pointer menemukan pelanggaran"]
        H_Rec["Rekursi Simetris:<br/>Memanggil [l..p] dan [p+1..r]<br/>(Pivot belum tentu di indeks p)"]
        H_Piv --> H_Ptr --> H_Swap --> H_Rec
    end

    style Skema_Lomuto fill:#fff8e1,stroke:#ffa000
    style Skema_Hoare fill:#e1f5fe,stroke:#0288d1
```

---

### **8.3 Analisis Kinerja: Jumlah Swap dan Kerentanan Elemen Duplikat**

Menjawab dua pertanyaan evaluasi pada Slide 21:

#### 1. Perbedaan Mendasar dengan Quick Sort Standar (Hoare):
- **Posisi Pivot Pasca-Partisi:**
  - Lomuto menjamin bahwa pivot ($A[r]$) ditukar ke posisi akhir yang definitif pada indeks $i$. Akibatnya, pemanggilan rekursif mengecualikan indeks pivot: `QUICKSORT(A, l, p-1)` dan `QUICKSORT(A, p+1, r)`.
  - Hoare mengembalikan indeks $j$ yang membagi array menjadi dua himpunan $A[l \dots j] \le pivot \le A[j+1 \dots r]$. Pivot belum tentu berada pada indeks $j$, sehingga pemanggilan rekursif menyertakan indeks partisi: `QUICKSORT(A, l, p)` dan `QUICKSORT(A, p+1, r)`.
- **Frekuensi Operasi Penukaran (*Swap Count*):**
  - Lomuto melakukan swap setiap kali menemukan elemen yang bernilai $\le pivot$. Secara rata-rata, Lomuto melakukan sekitar $\frac{n}{2}$ hingga $n$ operasi pertukaran elemen.
  - Hoare hanya melakukan pertukaran ketika penunjuk kiri $i$ dan penunjuk kanan $j$ sama-sama terhenti akibat menemukan elemen yang salah tempat. Rata-rata operasi swap pada skema Hoare adalah $\frac{n}{6}$, yaitu **$3\times$ lebih sedikit dibandingkan Lomuto**.

#### 2. Kompleksitas Kinerja dan Kerentanan Kasus Duplikat (*All-Equal Elements*):
- **Kompleksitas Asimtotik Umum Lomuto:**
  - **Best Case:** $\Theta(n \log n)$ (terjadi ketika partisi membagi array secara seimbang).
  - **Average Case:** $\Theta(n \log n)$.
  - **Worst Case:** $\Theta(n^2)$ (terjadi saat array sudah terurut naik atau turun).
- **Kerentanan Fatal Terhadap Elemen Duplikat Identik:**
  Misalkan array berisi elemen yang seluruhnya bernilai sama: $A = [7, 7, 7, 7, 7]$.
  - **Pada Skema Lomuto:** Kondisi `if A[j] <= pivot` akan selalu bernilai **TRUE** untuk setiap iterasi $j$. Akibatnya, seluruh elemen ditukar dengan dirinya sendiri, indeks $i$ terus bertambah hingga mencapai $r$, dan partisi menghasilkan sub-array berukuran $n-1$ dan $0$. Kinerja Lomuto **langsung runtuh menjadi $\Theta(n^2)$**!
  - **Pada Skema Hoare:** Loop `while A[i] < pivot` dan `while A[j] > pivot` segera berhenti pada elemen pertama di kedua sisi karena menggunakan operator ketat ($<$ dan $>$ alih-alih $\le$). Kedua pointer saling menukar elemen dan bergerak maju, sehingga partisi berhasil membagi array secara simetris tepat di tengah. Kinerja Hoare **tetap optimal pada $\Theta(n \log n)$**.

---

### Kuis Interaktif Subbab 8: Latihan dan Bedah Kasus: Quicksort Lomuto vs Hoare

> [!tip] 💡 Simulator Kuis Interaktif (3 Pilihan Ganda + 2 Isian Singkat)
> Uji penguasaan materi **Subbab 8** melalui simulator interaktif di bawah ini dengan umpan balik dan penskoran instan.

![[analgor-p07-quiz-subbab-08.html]]

---

## **9. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep berikut merangkum seluruh sintesis arsitektural dari **Pertemuan 7**, mengintegrasikan taksonomi algoritme pengurutan komparasi vs non-komparasi, analisis asimtotik formal, kriteria seleksi, realitas rekayasa industri, serta perbandingan partisi Lomuto vs Hoare:

```mermaid
flowchart TD
    Root["<b>Pertemuan 7: Algoritme Pengurutan (Sorting)</b>"]

    %% Branch 1: Comparison Sorts
    Root --> B1["<b>1. Algoritme Berbasis Komparasi</b>"]
    B1 --> B1_Bound["<b>Batas Bawah Teoretis</b><br/>Pohon Keputusan: &Omega;(n log n)"]
    B1 --> B1_IS["<b>Insertion Sort</b><br/>- Pendekatan inkremental (kartu remi)<br/>- Best: &Theta;(n), Worst/Avg: &Theta;(n^2)<br/>- In-Place & Stabil"]
    B1 --> B1_MS["<b>Merge Sort</b><br/>- Divide and Conquer simetris<br/>- Rekursi: T(n) = 2T(n/2) + &Theta;(n)<br/>- Teorema Master: &Theta;(n log n) di SEMUA kasus<br/>- Out-of-Place O(n) & Stabil"]
    B1 --> B1_QS["<b>Quick Sort (Hoare)</b><br/>- Divide and Conquer berbasis pivot<br/>- Best: &Theta;(n log n), Worst: &Theta;(n^2)<br/>- Avg: &Theta;(n log n) via teleskoping deret harmonik<br/>- In-Place O(log n stack) & Tidak Stabil"]

    %% Branch 2: Non-Comparison Sorts
    Root --> B2["<b>2. Algoritme Non-Komparasi</b>"]
    B2 --> B2_CS["<b>Counting Sort</b><br/>- Menembus batas &Omega;(n log n) ke waktu linier<br/>- Kompleksitas: Waktu &Theta;(n + k), Ruang &Theta;(n + k)<br/>- Efisien saat k = O(n)<br/>- Bersifat Stabil berkat iterasi mundur (downto)"]
    B2 --> B2_Steps["<b>3 Tahap Mekanisme</b><br/>1. Hitung frekuensi nilai ke C[0..k]<br/>2. Prefix-Sum C[v] = C[v] + C[v-1]<br/>3. Tempatkan elemen mundur ke B[pos]"]
    B2 --> B2_Alt["<b>Data Desimal & Kontinu</b><br/>- Bucket Sort (interval kontinu [0, 1))<br/>- Radix Sort (representasi bit IEEE 754)"]

    %% Branch 3: Pemilihan & Industri
    Root --> B3["<b>3. Kriteria Seleksi & Realitas Industri</b>"]
    B3 --> B3_Dim["<b>Dua Dimensi Esensial</b><br/>- Stabilitas: Preservasi urutan multi-key<br/>- In-Place: Mencegah OOM crash pada Big Data"]
    B3 --> B3_SLA["<b>SLA/SLO & Tail Latency</b><br/>Mitigasi lonjakan p99 akibat serangan worst-case"]
    B3 --> B3_Small["<b>Paradoks Data Kecil (n &le; 16-64)</b><br/>Insertion sort kalahkan O(n log n) karena<br/>faktor konstanta rendah & CPU cache locality"]
    B3 --> B3_Hyb["<b>Algoritme Hibrida Standar</b><br/>- Timsort: Merge Sort + Insertion Sort (Python/Java)<br/>- Introsort: Quick + Heap + Insertion (C++ STL)"]

    %% Branch 4: Lomuto vs Hoare
    Root --> B4["<b>4. Bedah Kasus: Quicksort Lomuto vs Hoare</b>"]
    B4 --> B4_Lom["<b>Skema Lomuto</b><br/>- Pivot selalu di ujung kanan A[r]<br/>- Pointer searah: j memindai, i menjaga partisi<br/>- Rekursi: [l..p-1] dan [p+1..r]<br/>- Swap count &approx; n/2 (3x lebih boros)"]
    B4 --> B4_Hoare["<b>Skema Hoare (Standar)</b><br/>- Pivot di posisi tengah<br/>- Pointer berlawanan: i ke kanan, j ke kiri<br/>- Rekursi: [l..p] dan [p+1..r]<br/>- Swap count &approx; n/6 (jauh lebih hemat)"]
    B4 --> B4_Dup["<b>Uji Kasus Duplikat (All-Equal Array)</b><br/>- Lomuto runtuh ke &Theta;(n^2)<br/>- Hoare tetap tangguh di &Theta;(n log n)"]

    %% Styling
    style Root fill:#7c2d12,stroke:#ea580c,stroke-width:3px,color:#ffffff
    style B1 fill:#eff6ff,stroke:#2563eb,stroke-width:2px
    style B2 fill:#ecfdf5,stroke:#059669,stroke-width:2px
    style B3 fill:#fef3c7,stroke:#d97706,stroke-width:2px
    style B4 fill:#fdf2f8,stroke:#db2777,stroke-width:2px
```

### **Struktur Taksonomi Konsep Pertemuan 7**

- **I. Klasifikasi Paradigma Pengurutan:**
  - *Comparison Sorts:* Dibatasi oleh $\Omega(n \log n)$; mencakup Insertion Sort ($\Theta(n^2)$), Merge Sort ($\Theta(n \log n)$ deterministik), dan Quick Sort ($\Theta(n \log n)$ rata-rata).
  - *Non-Comparison Sorts:* Melampaui batas perbandingan dengan pengalamatan indeks nilai diskret; Counting Sort mencapai waktu linier $\Theta(n + k)$.
- **II. Kriteria Trade-off Rekayasa:**
  - *Stabilitas:* Kebutuhan esensial pada sorting bertingkat (*multi-column*); dipertahankan oleh Insertion, Merge, dan Counting Sort.
  - *Efisiensi Memori (In-Place):* Menghindari alokasi buffer $\mathcal{O}(n)$ milik Merge Sort untuk mencegah *Out-of-Memory (OOM)* pada kapasitas RAM terbatas.
- **III. Paradigma Sistem Industri Modern:**
  - Menghindari risiko worst-case tail latency ($p99$) melalui arsitektur hibrida adaptif: **Timsort** (adaptasi run data terurut parsial) dan **Introsort** (pemantauan kedalaman rekursi dengan fallback ke Heap Sort dan Insertion Sort).

---

## **🏷️ Tag & Link Terkait**

- `#analisis-algoritme` `#sorting` `#kompleksitas-asimtotik` `#divide-and-conquer` `#insertion-sort` `#merge-sort` `#quick-sort` `#counting-sort` `#teorema-master` `#stabilitas` `#in-place` `#timsort` `#introsort`
- Catatan terkait: [[#📚 Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi|Pertemuan 1: Pengenalan Analisis Algoritme & Landasan Matematika Komputasi]], [[#📚 Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik|Pertemuan 2: Kriteria Kebaikan Algoritma & Notasi Asimtotik]], [[#📚 Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)|Pertemuan 3: Notasi Asimtotik (Asymptotic Notation)]], [[#📚 Pertemuan 6: Algoritma Pencarian (Searching Algorithms)|Pertemuan 6: Algoritma Pencarian (Searching Algorithms)]]
