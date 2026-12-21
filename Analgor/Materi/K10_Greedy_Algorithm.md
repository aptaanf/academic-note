---
title: "Greedy Algorithm"
course: "Analisis Algoritme"
meeting: "K10"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-14
---

# K10 Greedy Algorithm

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K9_Dynamic_Programming|K9 Dynamic Programming]] | **Index Matkul:** [[Sesi UTS_Analgor|Analisis Algoritme]] | **Selanjutnya:** [[Analgor/Materi/Pertemuan 11 - Pengenalan_Complete_Search_dan_Backtracking-ok.pptx|K11 Complete Search & Backtracking (slide)]]

> [!abstract] Ringkasan Eksekutif
> **Algoritme *Greedy*** (rakus/tamak) merancang solusi optimasi secara bertahap dengan selalu mengambil keputusan yang tampak terbaik secara lokal pada saat ini (*greedy choice*) tanpa meninjau ulang keputusan sebelumnya. Berbeda dengan *Dynamic Programming* yang mengevaluasi berbagai submasalah relevan lalu menyimpan hasilnya, strategi *Greedy* langsung berkomitmen pada satu jalur keputusan. Karena itu, suatu aturan pemilihan (*selection rule*) yang tampak masuk akal dapat gagal menghasilkan optimum global, seperti yang ditunjukkan oleh *counterexample* pada *Coin Change* non-kanonik dan *0/1 Knapsack*. Agar strategi *Greedy* dijamin optimal secara universal, persoalan harus memenuhi ***greedy-choice property*** dan ***optimal substructure***, yang umumnya dibuktikan secara formal menggunakan ***exchange argument*** (argumen pertukaran) sebagaimana diterapkan pada *Activity Selection*, *Fractional Knapsack*, *Minimum Refueling Stops*, dan *Minimum Cost to Connect Ropes*.

**Sumber materi.** [[Analgor/Materi/Pertemuan 10 - Pengenalan_Greedy_Algorithm.pptx|Slide kuliah Pertemuan 10 (Pengenalan Greedy Algorithm)]] (30 slide), disertai suplemen konsep *Interval Partitioning* dan *Huffman Coding* untuk menjembatani seluruh cakupan [[Analgor/Soal/Latihan Soal K10 - Greedy.pdf|Latihan Soal K10 - Greedy]]. Contoh soal ujian merujuk pada [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] dan [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Algoritme Greedy & Mengapa Pilihan Lokal Bisa Gagal|1. Paradigma Algoritme Greedy & Mengapa Pilihan Lokal Bisa Gagal]]
>   - [[#1.1 Karakteristik Utama & Perbandingan dengan Dynamic Programming|1.1 Karakteristik Utama & Perbandingan dengan Dynamic Programming]]
>   - [[#1.2 Studi Kasus Pembuka: Coin Change & Counterexample|1.2 Studi Kasus Pembuka: Coin Change & Counterexample]]
>   - [[#1.3 Struktur Umum & Dua Sifat Pembuktian Optimalitas|1.3 Struktur Umum & Dua Sifat Pembuktian Optimalitas]]
> - [[#2. Activity Selection Problem & Teknik Exchange Argument|2. Activity Selection Problem & Teknik Exchange Argument]]
>   - [[#2.1 Formulasi Masalah & Uji Kandidat Selection Rule|2.1 Formulasi Masalah & Uji Kandidat Selection Rule]]
>   - [[#2.2 Strategi Earliest Finish Time & Implementasi|2.2 Strategi Earliest Finish Time & Implementasi]]
>   - [[#2.3 Intuisi & Pembuktian Formal Exchange Argument|2.3 Intuisi & Pembuktian Formal Exchange Argument]]
> - [[#3. Fractional Knapsack vs. 0/1 Knapsack|3. Fractional Knapsack vs. 0/1 Knapsack]]
>   - [[#3.1 Formulasi Matematis & Aturan Rasio Nilai/Bobot|3.1 Formulasi Matematis & Aturan Rasio Nilai/Bobot]]
>   - [[#3.2 Pembuktian Exchange Argument untuk Fractional Knapsack|3.2 Pembuktian Exchange Argument untuk Fractional Knapsack]]
>   - [[#3.3 Mengapa Strategi Rasio Gagal pada 0/1 Knapsack|3.3 Mengapa Strategi Rasio Gagal pada 0/1 Knapsack]]
> - [[#4. Studi Kasus Terapan & Implementasi Berbasis Heap|4. Studi Kasus Terapan & Implementasi Berbasis Heap]]
>   - [[#4.1 Latihan 1: Minimum Refueling Stops|4.1 Latihan 1: Minimum Refueling Stops]]
>   - [[#4.2 Latihan 2: Minimum Cost to Connect Ropes (Min-Heap)|4.2 Latihan 2: Minimum Cost to Connect Ropes (Min-Heap)]]
>   - [[#4.3 Suplemen Terkait: Interval Partitioning & Huffman Coding|4.3 Suplemen Terkait: Interval Partitioning & Huffman Coding]]
> - [[#5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy|5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy]]
>   - [[#5.1 Kerangka Evaluasi Enam Langkah|5.1 Kerangka Evaluasi Enam Langkah]]
>   - [[#5.2 Profil Kompleksitas Berdasarkan Struktur Data|5.2 Profil Kompleksitas Berdasarkan Struktur Data]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Paradigma Algoritme Greedy & Mengapa Pilihan Lokal Bisa Gagal

### 1.1 Karakteristik Utama & Perbandingan dengan Dynamic Programming

Dalam menyelesaikan persoalan optimasi (memaksimumkan keuntungan atau meminimumkan biaya di bawah kendala tertentu), terdapat pertanyaan fundamental yang menjadi poros utama kuliah ini: **kapan keputusan terbaik secara lokal (*local optimum*) dapat dijamin menghasilkan solusi optimal secara global (*global optimum*)?**

Paradigma **Greedy Algorithm** (algoritme rakus) membangun solusi langkah demi langkah. Pada setiap tahap, algoritme memilih kandidat yang terlihat paling menguntungkan saat itu berdasarkan suatu kriteria tetap (*selection rule* / aturan pemilihan), memeriksa kelayakannya (*feasibility*), lalu mengunci keputusan tersebut tanpa pernah mundur (*backtrack*) atau mengubah pilihan yang telah dibuat.

| Dimensi Perbandingan | Dynamic Programming (DP) | Greedy Algorithm |
|---|---|---|
| **Mekanisme Keputusan** | Mendefinisikan *state* dan *transition*; mempertimbangkan seluruh alternatif cabang yang relevan sebelum memilih | Menentukan satu *selection rule* lokal terbaik dan langsung membuat keputusan bertahap |
| **Ketergantungan Submasalah** | Menyimpan hasil submasalah tumpang tindih (*overlapping subproblems*) melalui memoisasi atau tabulasi | Menyelesaikan hanya satu submasalah sisa setelah pilihan lokal dibuat (umumnya tidak mengubah keputusan) |
| **Urutan Evaluasi** | *Bottom-up* (tabulasi) atau *top-down* dengan cache (memoisasi) | *Top-down* iteratif satu arah (sering diawali satu kali pengurutan atau pemakaian *priority queue*) |
| **Syarat Kebenaran** | Cukup memiliki *optimal substructure* | Wajib memiliki *optimal substructure* **dan** *greedy-choice property* (perlu pembuktian pilihan aman) |
| **Contoh Kasus Tipikal** | *Minimum Coin Change* umum, *0/1 Knapsack*, *Matrix Chain Multiplication*, *LCS* | *Activity Selection*, *Fractional Knapsack*, *Minimum Refueling Stops*, *Connect Ropes* |

> [!important] Catatan Kritis DP vs. Greedy
> Keduanya sama-sama memanfaatkan sifat *optimal substructure*, tetapi memiliki *optimal substructure* **saja tidak cukup** untuk membenarkan strategi *Greedy*. Jika pilihan lokal dapat mengorbankan kelayakan atau struktur solusi pada langkah berikutnya, pendekatan DP tetap diperlukan untuk membandingkan semua kemungkinan yang relevan.

### 1.2 Studi Kasus Pembuka: Coin Change & Counterexample

Misalkan kita ingin membayar suatu target nilai $T \in \mathbb{Z}_{\ge 0}$ menggunakan himpunan denominasi koin positif $D = \{d_1, d_2, \dots, d_k\}$ dengan jumlah koin sesedikit mungkin:

$$
\min \sum_{i=1}^{k} x_i \quad \text{dengan kendala} \quad \sum_{i=1}^{k} d_i x_i = T, \quad x_i \in \mathbb{Z}_{\ge 0}
$$

*Keterangan:*
- $k$: Banyaknya jenis denominasi koin yang tersedia.
- $d_i$: Nilai nominal dari jenis koin ke-$i$ ($d_i > 0$).
- $x_i$: Banyaknya koin berdenominasi $d_i$ yang dipilih dalam solusi.
- $T$: Target total nilai pembayaran yang harus dipenuhi secara tepat.

Aturan *Greedy* yang paling intuitif berbunyi: ***"Ambil koin terbesar yang nilainya tidak melebihi sisa target saat ini."*** Meskipun aturan ini terasa masuk akal dan berhasil pada sistem mata uang standar (seperti $\{1, 5, 10, 25\}$ sen atau sistem $\{1, 29, 493\}$ Knut pada *Galleon-Sickle-Knut*), aturan ini **tidak selalu optimal** untuk himpunan denominasi sembarang.

![[analgor-p10-coin-change-greedy-failure-01.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-coin-change-greedy-failure-01.png`):
- **Parameter Masalah:** Ilustrasi memvisualisasikan denominasi koin yang dimiliki $D = \{1, 3, 4\}$ (direpresentasikan oleh token-token abu-abu di bagian atas) dengan batasan (*constraint*) total target $T = 6$ dan sasaran objektif meminimalkan jumlah koin.
- **Alur Keputusan Greedy (Sisi Kiri — Merah/Kuning):** Pada sisa nilai $6$, koin terbesar yang $\le 6$ adalah $4$. Sisa target menjadi $6 - 4 = 2$. Karena $4 > 2$ dan $3 > 2$, satu-satunya pilihan layak yang tersisa adalah mengambil dua koin $1$. Hasil akhirnya adalah $4 + 1 + 1 = 6$, membutuhkan **3 koin**.
- **Alur Solusi Optimal (Sisi Kanan — Hijau):** Solusi optimal justru melewatkan koin $4$ dan memilih dua koin $3$ sehingga menghasilkan $3 + 3 = 6$ hanya dengan **2 koin**.
- **Kesimpulan Teknis:** Satu kasus tunggal seperti $(D=\{1,3,4\}, T=6)$ sudah berfungsi sebagai ***counterexample*** (contoh penyangkal) yang sah untuk menggugurkan klaim optimalitas universal dari suatu aturan *Greedy*. Dalam praktik desain algoritme, strategi *Greedy* pada *Coin Change* hanya dijamin optimal jika struktur denominasi bersifat kanonik (misalnya setiap denominasi lebih besar merupakan kelipatan bulat dari denominasi di bawahnya seperti $d_{i+1} = m_i \cdot d_i$ untuk $m_i \in \mathbb{Z}^+$, atau sistem mata uang tertentu yang dapat dibuktikan dengan argumen pertukaran). Untuk sistem koin sembarang, gunakan **Dynamic Programming** ($C(x) = 1 + \min_{c \le x} C(x-c)$).

### 1.3 Struktur Umum & Dua Sifat Pembuktian Optimalitas

Secara umum, kerangka kerja algoritme *Greedy* mengikuti skema iteratif yang membangun himpunan solusi dari himpunan kandidat yang tersisa.

![[analgor-p10-struktur-umum-greedy-02.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-struktur-umum-greedy-02.png`):
- **Blok Kiri (Skema Pseudocode):** Memperlihatkan loop `while candidates remain`: pada setiap iterasi, fungsi `select_best(candidates)` mengambil satu kandidat terbaik secara lokal (`choice`), fungsi `feasible(choice, solution)` memverifikasi apakah penambahan kandidat tersebut tetap memenuhi batasan masalah, dan jika layak, kandidat dimasukkan ke `solution` lalu dikeluarkan dari `candidates`.
- **Blok Kanan (Tiga Pertanyaan Kritis Perancangan):**
  1. *Apa definisi "best"?* Menentukan *selection rule* yang spesifik bagi domain masalah.
  2. *Bagaimana menjaga feasibility?* Menjaga agar solusi parsial tidak pernah melanggar batasan (misalnya tidak melebihi kapasitas atau tidak saling tumpang tindih).
  3. *Mengapa keputusan aman?* Pertanyaan pembuktian (*correctness*) yang memastikan pilihan saat ini tidak memblokir jalan menuju solusi optimal global.
- **Catatan Implementasi:** Pseudocode tersebut bersifat skematis; dalam implementasi nyata, banyak algoritme *Greedy* tidak melakukan pencarian berulang pada himpunan kandidat, melainkan cukup melakukan **satu kali pengurutan (*sorting*)** lalu **pemindaian linear (*scanning*)**, atau memanfaatkan struktur data **min-heap / priority queue**.

```mermaid
flowchart TD
    A["Inisialisasi solution = [] dan himpunan candidates"] --> B{"Masih ada kandidat?"}
    B -- Tidak --> G["Kembalikan solution"]
    B -- Ya --> C["choice = select_best(candidates)"]
    C --> D{"feasible(choice, solution)?"}
    D -- Ya --> E["Tambahkan choice ke solution"]
    D -- Tidak --> F["Keluarkan choice dari candidates"]
    E --> F
    F --> B
```

Agar suatu strategi *Greedy* terbukti benar (*correctness*), masalah harus memenuhi dua sifat formal berikut:

1. ***Greedy-Choice Property* (Sifat Pilihan Rakus):**
   Terdapat setidaknya satu solusi optimal global yang dapat diawali (atau memuat) pilihan *Greedy* saat ini. Artinya, kita tidak perlu menunggu hasil submasalah lain terlebih dahulu untuk mengetahui pilihan pertama mana yang aman diambil.
2. ***Optimal Substructure* (Substruktur Optimal):**
   Setelah pilihan *Greedy* dipilih dan digabungkan ke dalam solusi, persoalan sisa (*remaining subproblem*) memiliki bentuk yang sama dengan persoalan asal, dan solusi optimal global terbentuk dari pilihan *Greedy* tersebut digabung dengan solusi optimal dari persoalan sisanya.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Activity Selection Problem & Teknik Exchange Argument|Selanjutnya: 2. Activity Selection Problem & Teknik Exchange Argument]]

---

## 2. Activity Selection Problem & Teknik Exchange Argument

### 2.1 Formulasi Masalah & Uji Kandidat Selection Rule

**Activity Selection Problem** (masalah pemilihan aktivitas) merupakan studi kasus klasik penjadwalan sumber daya tunggal (misalnya satu ruang seminar atau satu mesin pemroses). Diberikan himpunan $n$ kegiatan $A = \{a_1, a_2, \dots, a_n\}$, di mana setiap kegiatan $a_i$ memiliki waktu mulai $s_i$ dan waktu selesai $f_i$ dengan $0 \le s_i < f_i$.

Dua kegiatan $a_i$ dan $a_j$ dikatakan **kompatibel** (tidak saling tumpang tindih / *non-overlapping*) apabila:

$$
f_i \le s_j \quad \text{atau} \quad f_j \le s_i
$$

*Keterangan:*
- $s_i, s_j$: Waktu mulai (*start time*) kegiatan ke-$i$ dan ke-$j$.
- $f_i, f_j$: Waktu selesai (*finish time*) kegiatan ke-$i$ dan ke-$j$.
- Kondisi $f_i \le s_j$ mengikuti konvensi selang setengah terbuka $[s_i, f_i)$ pada slide kuliah: kegiatan yang selesai tepat pada waktu $t$ boleh langsung diikuti oleh kegiatan lain yang mulai pada waktu $t$. *(Catatan variasi ujian: jika soal memakai definisi selang tertutup penuh $[s_i, f_i]$ yang melarang titik ujung bersentuhan, syarat kompatibilitas berubah menjadi $f_i < s_j$.)*

Tujuan optimasi adalah memilih himpunan bagian $S \subseteq A$ dengan kardinalitas $|S|$ maksimum sedemikian hingga seluruh pasangan kegiatan dalam $S$ saling kompatibel.

![[analgor-p10-activity-selection-intervals-03.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-activity-selection-intervals-03.png`):
- **Sumbu dan Representasi:** Sumbu horizontal merepresentasikan garis waktu diskret dari $t = 0$ hingga $t = 10$, sedangkan sumbu vertikal mencantumkan tujuh kandidat aktivitas berlabel $A$ sampai $G$: $A=[1,3]$, $B=[2,5]$, $C=[3,5]$, $D=[4,7]$, $E=[5,8]$, $F=[7,9]$, dan $G=[8,10]$.
- **Kode Warna:** Batang hijau menandai satu solusi optimal yang terpilih ($A, C, E, G$), sedangkan batang biru muda menandai aktivitas yang berkonflik dengan solusi terpilih ($B, D, F$).
- **Mekanisme Batas Waktu:** Aktivitas $A$ berakhir pada $t=3$ dan aktivitas $C$ langsung dimulai pada $t=3$; keduanya tidak saling bertumpuk karena batas akhir berimpit dengan batas awal diperbolehkan. Total aktivitas maksimal yang dapat dijalankan adalah $4$ kegiatan.

Sebelum menetapkan aturan pemilihan yang benar, mari menguji tiga kandidat *selection rule* yang sering diusulkan:

| Kandidat *Selection Rule* | Apakah Selalu Optimal? | Contoh Penyangkal (*Counterexample*) |
|---|---|---|
| 1. **Earliest Start Time** (mulai paling awal) | **Tidak** | Misalkan $a_1=[0, 10]$, $a_2=[1, 3]$, $a_3=[4, 6]$. Memilih $a_1$ (mulai $0$) hanya menghasilkan $1$ kegiatan, padahal $\{a_2, a_3\}$ menghasilkan $2$ kegiatan. |
| 2. **Shortest Duration** (durasi terpendek $f_i - s_i$) | **Tidak** | Misalkan $a_1=[0, 5]$, $a_2=[4, 6]$ (durasi $2$), $a_3=[5, 10]$. Memilih $a_2$ terlebih dahulu menabrak $a_1$ dan $a_3$, menghasilkan $1$ kegiatan alih-alih $\{a_1, a_3\}$ ($2$ kegiatan). |
| 3. **Earliest Finish Time** (selesai paling awal $f_i$ minimum) | **Ya (Optimal)** | Tidak ada *counterexample*; dibuktikan optimal secara universal melalui *exchange argument*. |

### 2.2 Strategi Earliest Finish Time & Implementasi

Strategi *Greedy* yang benar untuk *Activity Selection* adalah selalu memilih aktivitas kompatibel dengan **waktu selesai paling awal (*earliest finish time*)**:

1. Urutkan seluruh aktivitas berdasarkan waktu selesai $f_i$ menaik (*ascending*).
2. Pilih aktivitas pertama pada urutan tersebut (yang selesai paling awal) dan catat waktu selesainya sebagai `last_finish`.
3. Lakukan pemindaian linear terhadap aktivitas berikutnya: jika `activity.start >= last_finish`, pilih aktivitas tersebut dan perbarui `last_finish = activity.finish`.

![[analgor-p10-activity-selection-optimal-solution-04.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-activity-selection-optimal-solution-04.png`):
- **Transformasi Jadwal:** Grafik memperlihatkan hasil eksekusi tiga langkah di atas terhadap dataset $A\text{--}G$. Setelah diurutkan berdasarkan waktu selesai menaik: $A(3), B(5), C(5), D(7), E(8), F(9), G(10)$.
- **Jejak Seleksi:**
  - $A=[1,3]$ dipilih pertama (`last_finish = 3`).
  - $B=[2,5]$ dilewati karena $s_B = 2 < 3$.
  - $C=[3,5]$ dipilih karena $s_C = 3 \ge 3$ (`last_finish = 5`).
  - $D=[4,7]$ dilewati karena $s_D = 4 < 5$.
  - $E=[5,8]$ dipilih karena $s_E = 5 \ge 5$ (`last_finish = 8`).
  - $F=[7,9]$ dilewati karena $s_F = 7 < 8$.
  - $G=[8,10]$ dipilih karena $s_G = 8 \ge 8$ (`last_finish = 10`).
- **Hasil Akhir:** Rantai aktivitas yang tidak bertumpang tindih $\{A, C, E, G\}$ dengan panjang maksimum $4$.

```python
activities.sort(key=lambda a: a.finish)
selected = []
last_finish = float('-inf')

for activity in activities:
    if activity.start >= last_finish:
        selected.append(activity)
        last_finish = activity.finish

return selected
```

#### Analisis Kompleksitas Waktu & Ruang:
Jika terdapat $n$ aktivitas:
- **Tahap Pengurutan (*Sorting*):** Mengurutkan $n$ aktivitas berdasarkan `finish_time` membutuhkan waktu $\Theta(n \log n)$ (menggunakan algoritme berbasis perbandingan seperti *Merge Sort* atau *Timsort*).
- **Tahap Pemindaian (*Scanning*):** Loop `for` memeriksa setiap aktivitas tepat satu kali dengan uji kompatibilitas $O(1)$, sehingga memakan waktu $\Theta(n)$.
- **Kompleksitas Total:**

$$
T(n) = \Theta(n \log n) + \Theta(n) = \Theta(n \log n)
$$

*Keterangan:*
- $n$: Jumlah total kandidat aktivitas masukan.
- Jika masukan sudah diberikan dalam keadaan terurut menurut waktu selesai menaik, tahap *sorting* tidak diperlukan sehingga kompleksitas turun menjadi $\Theta(n)$. Kompleksitas ruang tambahan (di luar output `selected`) adalah $O(1)$ jika pengurutan dilakukan *in-place*.

### 2.3 Intuisi & Pembuktian Formal Exchange Argument

Mengapa memilih waktu selesai paling awal selalu aman? Secara intuitif, aktivitas yang selesai paling cepat meninggalkan **ruang waktu tersisa yang paling besar** bagi aktivitas-aktivitas berikutnya.

![[analgor-p10-earliest-finish-time-intuition-05.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-earliest-finish-time-intuition-05.png`):
- **Komparasi Batas Kanan:** Dua batang horizontal sejajar membandingkan pilihan non-greedy (oranye, selesai lebih lambat) dengan pilihan greedy (hijau, selesai lebih awal).
- **Garis Panah Sisa Waktu:** Karena batang hijau berakhir lebih ke kiri, garis panah hijau menuju ujung kanan ("ruang waktu yang masih tersedia") selalu mencakup seluruh sisa waktu yang dimiliki pilihan lain (bahkan lebih lebar). Setiap aktivitas di masa depan yang kompatibel dengan pilihan oranye pasti juga kompatibel dengan pilihan hijau.

Intuisi ini diformalkan melalui **Exchange Argument** (*argumen pertukaran*) dalam dua langkah utama:

1. **Membuktikan *Greedy-Choice Property* (Langkah Pertama):**
   - Misalkan $g$ adalah aktivitas dengan waktu selesai paling awal dari seluruh himpunan $A$, yakni $f(g) = \min_{a \in A} f(a)$.
   - Ambil sembarang solusi optimal $O = \{o_1, o_2, \dots, o_m\}$ yang diurutkan menurut waktu selesai (dan waktu mulai) menaik, sehingga $o_1$ adalah aktivitas pertamanya.
   - Jika $o_1 = g$, maka $O$ sudah diawali oleh pilihan *Greedy*.
   - Jika $o_1 \ne g$, karena $g$ memiliki waktu selesai paling awal, berlaku ketaksamaan:
     $$f(g) \le f(o_1) \le s(o_2)$$
   - *Keterangan:* $f(g)$ waktu selesai pilihan *Greedy*, $f(o_1)$ waktu selesai aktivitas pertama pada solusi optimal $O$, dan $s(o_2)$ waktu mulai aktivitas kedua pada $O$.
   - Akibatnya, aktivitas $g$ **pasti kompatibel** dengan $o_2, o_3, \dots, o_m$. Bentuk himpunan baru $O' = (O \setminus \{o_1\}) \cup \{g\}$. Himpunan $O'$ tetap layak (tidak ada tumpang tindih) dan memiliki ukuran $|O'| = |O| = m$, sehingga $O'$ juga merupakan solusi optimal! Ini membuktikan bahwa **selalu ada solusi optimal yang memuat pilihan Greedy $g$**.

2. **Membuktikan *Optimal Substructure* (Menyelesaikan Pembuktian):**
   - Setelah memilih $g$, buang semua aktivitas yang bertabrakan dengannya untuk membentuk himpunan masalah sisa:
     $$A' = \{a \in A \mid s(a) \ge f(g)\}$$
   - Jika $O'$ adalah solusi optimal untuk $A$ yang memuat $g$, maka $O' \setminus \{g\}$ haruslah merupakan solusi optimal bagi masalah sisa $A'$. Andaikan ada solusi $B'$ untuk $A'$ dengan $|B'| > |O' \setminus \{g\}|$, maka $\{g\} \cup B'$ akan menjadi solusi sah untuk $A$ berukuran lebih besar dari $|O'|$, sebuah kontradiksi!
   - Karena $A'$ memiliki bentuk masalah yang identik dengan $A$, kita dapat mengulangi langkah *Greedy* secara induktif hingga himpunan sisa kosong. Dengan demikian, seluruh rantai pilihan *Greedy* dijamin menghasilkan jumlah aktivitas maksimum.

```mermaid
flowchart TD
    A["Ambil solusi optimal sembarang O dengan elemen pertama o_1"] --> B{"Apakah o_1 = g?"}
    B -- Ya --> C["O sudah memuat pilihan Greedy g"]
    B -- Tidak --> D["Karena finish(g) <= finish(o_1), tukar o_1 dengan g menjadi O'"]
    D --> E["O' tetap layak dan berukuran sama dengan O (tetap optimal)"]
    C --> F["Reduksi ke submasalah sisa A' (aktivitas mulai >= finish(g))"]
    E --> F
    F --> G["Terapkan argumen sama secara induktif pada A' hingga selesai"]
```

> [!navigasi] Navigasi Subbab
> [[#1. Paradigma Algoritme Greedy & Mengapa Pilihan Lokal Bisa Gagal|Sebelumnya: 1. Paradigma Algoritme Greedy]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Fractional Knapsack vs. 0/1 Knapsack|Selanjutnya: 3. Fractional Knapsack vs. 0/1 Knapsack]]

---

## 3. Fractional Knapsack vs. 0/1 Knapsack

### 3.1 Formulasi Matematis & Aturan Rasio Nilai/Bobot

Pada **Fractional Knapsack Problem**, diberikan sebuah ransel berkapasitas maksimum $W > 0$ dan $n$ jenis barang, di mana barang ke-$i$ memiliki bobot $w_i > 0$ dan nilai (profit) $v_i \ge 0$. Setiap barang **boleh diambil sebagian (pecahan)** dalam proporsi $x_i \in [0, 1]$:

$$
\max \sum_{i=1}^{n} v_i x_i \quad \text{dengan kendala} \quad \sum_{i=1}^{n} w_i x_i \le W, \qquad 0 \le x_i \le 1
$$

*Keterangan:*
- $n$: Jumlah jenis barang yang tersedia.
- $W$: Kapasitas bobot maksimum ransel.
- $w_i, v_i$: Bobot total dan nilai total dari satu unit penuh barang ke-$i$.
- $x_i$: Fraksi (proporsi) barang ke-$i$ yang dimasukkan ke dalam ransel ($0 \le x_i \le 1$).

Berbeda dengan pengurutan nilai absolut atau bobot terkecil, **selection rule** yang optimal untuk *Fractional Knapsack* adalah mengurutkan barang berdasarkan **rasio nilai per satuan bobot** ($r_i = \frac{v_i}{w_i}$) secara **menurun (*descending*)**, lalu mengisi sisa kapasitas ransel secara bertahap dari barang berasio tertinggi:

- Jika $w_i \le W_{\text{sisa}}$, ambil barang ke-$i$ seluruhnya ($x_i = 1$) dan kurangi $W_{\text{sisa}} \leftarrow W_{\text{sisa}} - w_i$.
- Jika $w_i > W_{\text{sisa}}$ dan $W_{\text{sisa}} > 0$, ambil fraksi $x_i = \frac{W_{\text{sisa}}}{w_i}$ sehingga ransel penuh ($W_{\text{sisa}} = 0$), lalu hentikan iterasi.

#### Contoh Perhitungan Slide ($W = 50\text{ kg}$):

| Barang | Berat ($w_i$) | Nilai ($v_i$) | Rasio Nilai per kg ($v_i / w_i$) | Peringkat Greedy |
|---|---:|---:|---:|:---:|
| **A** | $10\text{ kg}$ | $60$ | $60 / 10 = \mathbf{6}$ | 1 |
| **B** | $20\text{ kg}$ | $100$ | $100 / 20 = \mathbf{5}$ | 2 |
| **C** | $30\text{ kg}$ | $120$ | $120 / 30 = \mathbf{4}$ | 3 |

![[analgor-p10-fractional-knapsack-filling-06.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-fractional-knapsack-filling-06.png`):
- **Skema Pengisian Kapasitas:** Diagram batang horizontal menggambarkan kapasitas ransel dari $0\text{ kg}$ hingga $50\text{ kg}$ yang diisi secara berurutan dari kiri ke kanan.
- **Alokasi Barang:**
  1. Barang **A** ($10\text{ kg}$, rasio $6$) dimasukkan utuh ($x_A = 1$), menyumbang nilai $+60$ dan menyisakan kapasitas $40\text{ kg}$.
  2. Barang **B** ($20\text{ kg}$, rasio $5$) dimasukkan utuh ($x_B = 1$), menyumbang nilai $+100$ dan menyisakan kapasitas $20\text{ kg}$.
  3. Barang **C** ($30\text{ kg}$, rasio $4$) melebihi sisa kapasitas $20\text{ kg}$, sehingga hanya diambil fraksi $x_C = \frac{20}{30} = \frac{2}{3}$, menyumbang nilai $\frac{2}{3} \times 120 = +80$.
- **Total Nilai Maksimum:** $60 + 100 + 80 = \mathbf{240}$. Karena tahap utamanya adalah pengurutan $n$ item berdasarkan rasio $v_i/w_i$ diikuti pemindaian linear, kompleksitas waktunya adalah $\Theta(n \log n)$ (dengan ruang $O(1)$ tambahan jika *in-place*).

### 3.2 Pembuktian Exchange Argument untuk Fractional Knapsack

Mengapa mengambil rasio $\frac{v_i}{w_i}$ tertinggi secara berurutan selalu menghasilkan nilai total maksimum? Kita kembali menggunakan **Exchange Argument**:

1. Andaikan terdapat suatu solusi layak $O$ yang belum mengikuti urutan rasio menurun penuh, yaitu pada solusi $O$ terdapat suatu barang $j$ dengan rasio lebih rendah ($\frac{v_j}{w_j}$) yang diambil sebanyak berat $\Delta > 0$, padahal masih ada barang $i$ dengan rasio lebih tinggi ($\frac{v_i}{w_i} > \frac{v_j}{w_j}$) yang belum diambil penuh (tersisa minimal $\delta > 0$ kg yang dapat ditambahkan).
2. Definisikan jumlah bobot yang dipertukarkan $\varepsilon = \min(\Delta, \delta) > 0$. Kurangi bobot barang $j$ dalam ransel sebesar $\varepsilon$ kg dan gantikan dengan $\varepsilon$ kg dari barang $i$.
3. Total bobot dalam ransel tidak berubah (tetap $\le W$, sehingga solusi baru $O'$ tetap **feasible**), sedangkan perubahan total nilai adalah:

$$
\Delta V = \varepsilon \cdot \left(\frac{v_i}{w_i} - \frac{v_j}{w_j}\right) > 0
$$

*Keterangan:*
- $\varepsilon$: Massa barang (dalam satuan berat) yang ditukar dari barang berasio rendah ke barang berasio tinggi ($\varepsilon > 0$).
- $\frac{v_i}{w_i}, \frac{v_j}{w_j}$: Densitas nilai per satuan bobot barang $i$ dan barang $j$.
- $\Delta V$: Kenaikan bersih nilai total dalam ransel akibat pertukaran.

Karena $\Delta V > 0$, solusi $O$ awal tidak mungkin optimal jika masih menyisakan ruang bagi barang berasio lebih tinggi (atau jika $r_i = r_j$, nilai tidak menurun). Dengan mengulangi pertukaran ini sampai tidak ada lagi barang berasio lebih tinggi yang tertinggal, kita sampai tepat pada solusi *Greedy*.

### 3.3 Mengapa Strategi Rasio Gagal pada 0/1 Knapsack

Pada **0/1 Knapsack Problem**, kendala fraksional diganti menjadi kendala biner $x_i \in \{0, 1\}$: setiap barang harus diambil **utuh** atau **ditinggalkan sama sekali**. Perubahan kecil pada kendala kelayakan ini meruntuhkan *greedy-choice property* karena pilihan rakus dapat meninggalkan **kapasitas sisa yang terbuang (*slack*)** yang tidak cukup untuk menampung barang berikutnya.

![[analgor-p10-fractional-vs-01-knapsack-comparison-07.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-fractional-vs-01-knapsack-comparison-07.png`):
- **Kartu Kiri (Fractional Knapsack):** Barang dapat dipecah, sehingga kapasitas sisa sekecil apa pun selalu dapat diisi oleh barang berasio tertinggi berikutnya. Pengurutan $\Theta(n \log n)$ menjamin solusi optimum global.
- **Kartu Kanan & *Counterexample* 0/1 Knapsack:** Menggunakan data yang persis sama dengan contoh sebelumnya ($A: 10\text{ kg}/60$, $B: 20\text{ kg}/100$, $C: 30\text{ kg}/120$) dan kapasitas $W = 50\text{ kg}$:
  - **Hasil Greedy (berdasarkan rasio):** Mengambil $A$ ($10\text{ kg}$, nilai $60$) lalu $B$ ($20\text{ kg}$, nilai $100$). Sisa kapasitas adalah $50 - 30 = 20\text{ kg}$. Karena $C$ berbobot $30\text{ kg} > 20\text{ kg}$ dan **tidak boleh dipecah**, $C$ ditolak. Total bobot terpakai hanya $30\text{ kg}$ dengan total nilai $60 + 100 = \mathbf{160}$.
  - **Solusi Optimal (Dynamic Programming):** Melewatkan $A$ dan memilih $B + C$ dengan total bobot $20 + 30 = 50\text{ kg}$ penuh dan total nilai $100 + 120 = \mathbf{220}$.
- **Kesimpulan Teknis:** Pada *0/1 Knapsack*, pertukaran parsial sebesar $\varepsilon$ tidak lagi valid secara fisik. Mengambil $A$ mencegah tercapainya pemanfaatan ruang penuh oleh pasangan $(B, C)$. Oleh karena itu, tidak ada aturan *Greedy* sederhana (baik menurut nilai terbesar, bobot terkecil, maupun rasio terbesar) yang selalu optimal untuk *0/1 Knapsack*, sehingga persoalan ini membutuhkan *Dynamic Programming* ($O(nW)$) atau *Backtracking/Branch-and-Bound*.

> [!navigasi] Navigasi Subbab
> [[#2. Activity Selection Problem & Teknik Exchange Argument|Sebelumnya: 2. Activity Selection Problem & Teknik Exchange Argument]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Studi Kasus Terapan & Implementasi Berbasis Heap|Selanjutnya: 4. Studi Kasus Terapan & Implementasi Berbasis Heap]]

---

## 4. Studi Kasus Terapan & Implementasi Berbasis Heap

### 4.1 Latihan 1: Minimum Refueling Stops

**Deskripsi Masalah:** Sebuah mobil berangkat dari posisi $0$ menuju tujuan akhir di kilometer $D$ dengan tangki bahan bakar penuh yang mampu menempuh jarak maksimum $K$ km per pengisian. Di sepanjang lintasan terdapat $n$ stasiun pengisian bahan bakar (SPBU) pada posisi $p_1, p_2, \dots, p_n$ dengan $0 < p_1 < p_2 < \dots < p_n < D$. Tentukan jumlah pemberhentian pengisian bahan bakar **minimum** agar mobil mencapai $D$.

![[analgor-p10-refueling-stops-timeline-08.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-refueling-stops-timeline-08.png`):
- **Parameter Lintasan:** Garis lintasan membentang dari titik `Mulai` ($0$) sampai `Selesai` ($D = 25\text{ km}$) dengan daya jelajah tangki penuh $K = 10\text{ km}$. Titik SPBU tersedia di km $6, 9, 14, 19,$ dan $22$.
- **Penanda Titik:** Titik hijau pada km $0, 9, 19, 25$ menandai titik awal, pemberhentian optimal, dan tujuan; titik jingga pada km $6, 14, 22$ adalah SPBU yang dilewati.
- **Pemilihan Aturan Greedy:**
  - *Ide 1 (SPBU terdekat yang terjangkau):* Berhenti di km $6$, lalu km $14$, lalu km $22 \rightarrow 3$ pemberhentian (tidak optimal).
  - *Ide 2 (Greedy Benar — SPBU **terjauh** yang masih terjangkau):* Dari km $0$ (jangkauan hingga $10$), SPBU terjauh adalah km **$9$** (pemberhentian ke-1). Dari km $9$ (jangkauan hingga $19$), SPBU terjauh adalah km **$19$** (pemberhentian ke-2). Dari km $19$ (jangkauan hingga $29 \ge 25$), mobil langsung mencapai tujuan di km $25$ tanpa mengisi lagi. Total hanya **2 pemberhentian**.

```mermaid
flowchart TD
    A["Posisi saat ini = stops[current] (mulai di 0)"] --> B{"current < last_index?"}
    B -- Tidak --> H["Selesai: kembalikan jumlah pemberhentian"]
    B -- Ya --> C["Majukan next selama stops[next+1] - stops[current] <= K"]
    C --> D{"next == current?"}
    D -- Ya --> E["Kembalikan IMPOSSIBLE (jarak ke SPBU berikut > K)"]
    D -- Tidak --> F{"next == last_index?"}
    F -- Ya --> H
    F -- Tidak --> G["Tambah answer += 1, set current = next"]
    G --> B
```

#### Implementasi & Analisis Kompleksitas:

```python
stops = [0] + sorted(stations) + [D]
current = 0
answer = 0
last_index = len(stops) - 1

while current < last_index:
    nxt = current
    while nxt + 1 <= last_index and stops[nxt + 1] - stops[current] <= K:
        nxt += 1
    if nxt == current:
        return "impossible"
    if nxt == last_index:
        return answer
    answer += 1
    current = nxt
```

- **Alasan Optimalitas (*Exchange Argument*):** Andaikan solusi optimal $O$ memilih pemberhentian pertama pada SPBU $o_1$ yang lebih dekat daripada SPBU terjauh yang terjangkau $g_1$ ($o_1 < g_1$). Karena setelah mengisi di $g_1$ tangki kembali penuh $K$, mobil dapat menjangkau sampai $g_1 + K > o_1 + K$, sehingga SPBU berikutnya di $O$ tetap dapat dicapai dari $g_1$. Menukar $o_1$ dengan $g_1$ mempertahankan kelayakan tanpa menambah jumlah pemberhentian.
- **Kompleksitas Waktu:** Walaupun terdapat kalang `while` bersarang, pointer `nxt` hanya bergerak maju secara monoton sepanjang array `stops` berukuran $n + 2$. Jika daftar SPBU sudah terurut, waktu pemindaian adalah **$O(n)$** dengan ruang tambahan **$O(1)$** (jika `stations` diakses langsung tanpa menyalin array baru). Jika daftar SPBU belum terurut, langkah `sorted(stations)` mendominasi biaya menjadi **$O(n \log n)$**.

### 4.2 Latihan 2: Minimum Cost to Connect Ropes (Min-Heap)

**Deskripsi Masalah:** Diberikan $n$ buah tali dengan panjang $\ell_1, \ell_2, \dots, \ell_n$. Biaya untuk menyambungkan dua tali berukuran $a$ dan $b$ adalah $a + b$, dan tali hasil gabungan tersebut (panjang $a + b$) dapat disambungkan kembali dengan tali lainnya hingga tersisa satu tali tunggal. Tentukan total biaya penyambungan **minimum**.

Untuk panjang awal $[4, 3, 2, 6]$, jika kita menggabungkan secara keliru dari yang terbesar dahulu ($(6+4) + (10+3) + (13+2) = 10 + 13 + 15 = 38$), tali panjang ikut dihitung berkali-kali di setiap langkah berikutnya. Sebaliknya, **selection rule** yang optimal adalah: **selalu gabungkan dua tali dengan panjang paling kecil terlebih dahulu**.

![[analgor-p10-connect-ropes-simulation-table-09.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p10-connect-ropes-simulation-table-09.png`):
- **Struktur Tabel Simulasi:** Tabel empat kolom melacak `Langkah`, operasi `Gabungkan`, `Biaya` lokal langkah tersebut, dan himpunan `Tali tersisa` setelah penggabungan.
- **Jejak Langkah ($[4, 3, 2, 6]$):**
  1. Langkah 1: Gabungkan dua terkecil $2 + 3 = 5$ (biaya $5$). Sisa tali: $\{4, 5, 6\}$.
  2. Langkah 2: Gabungkan dua terkecil $4 + 5 = 9$ (biaya $9$). Sisa tali: $\{6, 9\}$.
  3. Langkah 3: Gabungkan $6 + 9 = 15$ (biaya $15$). Sisa tali: $\{15\}$.
- **Total Biaya Minimum:** $5 + 9 + 15 = \mathbf{29}$.

Secara matematis, proses penggabungan membentuk pohon biner penuh (*full binary tree*) dengan $n$ daun, di mana setiap tali awal $\ell_i$ berkontribusi pada total biaya sebanyak kedalamannya $d_i$ (jumlah penggabungan yang melibatkannya):

$$
\text{Total Biaya} = \sum_{i=1}^{n} \ell_i \cdot d_i
$$

*Keterangan:*
- $\ell_i$: Panjang awal tali ke-$i$.
- $d_i$: Kedalaman daun tali ke-$i$ dalam pohon penggabungan (banyaknya kali panjang $\ell_i$ ikut dijumlahkan).

Melalui *exchange argument*, tali yang lebih pendek harus ditempatkan di kedalaman terbesar (daun paling bawah) agar pengali $d_i$ pada tali yang panjang sekecil mungkin. Karena setelah penggabungan muncul panjang baru $a + b$ yang harus dibandingkan kembali secara dinamis terhadap sisa tali, struktur data yang paling tepat adalah **min-heap (*priority queue*)** alih-alih pengurutan ulang setiap iterasi.

```python
import heapq

def min_cost_ropes(lengths):
    heapq.heapify(lengths)       # O(n)
    total = 0
    while len(lengths) > 1:      # n - 1 iterasi
        a = heapq.heappop(lengths)   # O(log n)
        b = heapq.heappop(lengths)   # O(log n)
        total += a + b
        heapq.heappush(lengths, a + b)  # O(log n)
    return total
```

#### Analisis Kompleksitas:
- Inisialisasi `heapify` pada $n$ elemen berlangsung dalam waktu **$O(n)$**.
- Loop `while` berjalan sebanyak $n - 1$ kali (karena tiap iterasi mengambil 2 elemen dan memasukkan 1 elemen, mengurangi ukuran heap sebanyak 1).
- Setiap iterasi melakukan 2 kali `heappop` dan 1 kali `heappush`, masing-masing berbiaya $O(\log n)$.
- Total kompleksitas waktu adalah:

$$
T(n) = O(n) + (n - 1) \cdot O(\log n) = \mathbf{O(n \log n)}
$$

*Keterangan:*
- $n$: Jumlah tali awal yang diberikan.
- Jika implementasi naif mengurutkan ulang larik pada setiap dari $n-1$ langkah ($O(n \log n)$ per langkah), biaya membengkak menjadi $O(n^2 \log n)$. Pemakaian *min-heap* menjaga efisiensi tetap $O(n \log n)$.

### 4.3 Suplemen Terkait: Interval Partitioning & Huffman Coding

Sebagai perluasan langsung dari konsep penjadwalan interval (*Activity Selection*) dan penggabungan pohon berbobot minimum (*Connect Ropes*)—yang juga diujikan pada paket latihan soal K10—berikut dua algoritme klasik *Greedy* yang bekerja dengan prinsip serupa:

1. **Interval Partitioning (Penjadwalan Banyak Ruangan):**
   - **Tujuan:** Menjadwalkan **semua** $n$ aktivitas yang diberikan menggunakan **jumlah ruangan minimum** sehingga tidak ada dua aktivitas yang tumpang tindih (*overlap*) di ruangan yang sama. Setiap ruangan merepresentasikan satu kelompok aktivitas yang saling kompatibel.
   - **Selection Rule (Berbeda dari Activity Selection!):** Urutkan aktivitas berdasarkan **waktu mulai paling awal (*earliest start time*)** menaik, bukan waktu selesai.
   - **Mekanisme Alokasi:** Pertahankan daftar ruangan (efisiennya dengan *min-heap* berdasarkan waktu selesai aktivitas terakhir di tiap ruangan). Jika aktivitas saat ini kompatibel dengan ruangan yang paling cepat selesai ($s_i \ge \text{finish}_{\text{min}}$), tugaskan ke ruangan itu dan perbarui waktu selesainya; jika tidak ada ruangan yang kosong, buka **ruangan baru**.
   - **Batas Optimal & Kompleksitas:** Jumlah ruangan minimum sama persis dengan **kedalaman (*depth*)** jadwal, yaitu jumlah maksimum aktivitas yang saling tumpang tindih pada satu titik waktu yang sama. Waktu eksekusi dengan *sorting* + *min-heap* adalah $O(n \log n)$.

2. **Huffman Coding (Kompresi Kode Panjang Bervariasi):**
   - **Kaitan dengan Connect Ropes:** Algoritme Huffman menggunakan logika **persis sama** dengan *Minimum Cost to Connect Ropes*: menggabungkan dua simpul berfrekuensi **terkecil** secara berulang menggunakan *min-heap* hingga terbentuk satu pohon biner penuh.
   - **Karakteristik Kode:**
     - **Variable-length code:** Karakter dengan frekuensi kemunculan tertinggi berada dekat akar sehingga mendapat kode bit **terpendek**, sedangkan karakter berfrekuensi terendah mendapat kode bit **terpanjang**.
     - **Prefix-free (sifat bebas prefiks):** Karena seluruh karakter ditempatkan di **daun** pohon biner, tidak ada satu kode karakter pun yang menjadi prefiks (awalan) dari kode karakter lain, sehingga bit stream dapat didekode secara unik tanpa pemisah.
   - **Kompleksitas:** $O(n \log n)$ untuk $n$ simbol alfabet unik (atau $O(n)$ jika frekuensi sudah terurut memakai dua antrean).

> [!navigasi] Navigasi Subbab
> [[#3. Fractional Knapsack vs. 0/1 Knapsack|Sebelumnya: 3. Fractional Knapsack vs. 0/1 Knapsack]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy|Selanjutnya: 5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy]]

---

## 5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy

### 5.1 Kerangka Evaluasi Enam Langkah

Dalam merancang atau menguji suatu algoritme *Greedy*, **tidak ditemukannya *counterexample* bukanlah bukti bahwa algoritme tersebut benar**. Pembuktian formal tetap wajib dilakukan mengikuti alur enam langkah sistematis berikut:

1. **Definisikan tujuan (*objective*) dan batasan (*feasibility*):** Nyatakan secara tegas fungsi yang dimaksimumkan/diminimumkan serta syarat sah sebuah solusi.
2. **Usulkan *selection rule* lokal:** Rumuskan kriteria deterministik untuk memilih kandidat terbaik di setiap langkah.
3. **Uji pada contoh kecil & cari *counterexample*:** Uji beberapa skenario ekstrem untuk menggugurkan aturan yang keliru sejak dini.
4. **Buktikan pilihan aman:** Gunakan *exchange argument* atau *loop invariant* untuk membuktikan *greedy-choice property* dan *optimal substructure*.
5. **Tentukan struktur data yang tepat:** Pilih antara *sorting* satu kali (*presorting*) atau *priority queue / min-heap* bila himpunan kandidat berubah dinamis.
6. **Analisis kompleksitas waktu dan ruang:** Hitung biaya dari pra-pemrosesan, uji kelayakan, dan pemindaian.

```mermaid
flowchart LR
    S1["1. Tujuan & Feasibility"] --> S2["2. Selection Rule Lokal"]
    S2 --> S3["3. Uji & Cari Counterexample"]
    S3 -- Gagal --> S2
    S3 -- Lolos Uji --> S4["4. Bukti Exchange Argument"]
    S4 --> S5["5. Struktur Data (Sort / Heap)"]
    S5 --> S6["6. Analisis Kompleksitas"]
```

### 5.2 Profil Kompleksitas Berdasarkan Struktur Data

Kompleksitas total algoritme *Greedy* sangat ditentukan oleh cara kita mengimplementasikan `select_best` dan `feasible`:

| Komponen Kerja | Contoh Operasi | Biaya Khas |
|---|---|---|
| **Pemilihan kandidat statis** | Mengurutkan seluruh masukan satu kali di awal (*sorting*) | $O(n \log n)$ |
| **Pemilihan kandidat dinamis** | Mengambil minimum & menyisipkan elemen baru pada *priority queue / min-heap* | $O(\log n)$ per operasi |
| **Uji kelayakan (*feasibility*)** | Membandingkan `start >= last_finish` atau sisa kapasitas | $O(1)$ per kandidat |
| **Pemindaian (*scanning*)** | Memproses seluruh kandidat yang sudah terurut dalam satu lintasan | $O(n)$ |

Sebagai sintesis akhir dari kelima studi kasus utama pada Pertemuan 10, perhatikan perbedaan aturan pemilihan dan pelajaran kunci di setiap persoalan:

| Persoalan (*Problem*) | *Selection Rule* / Pelajaran Utama | Status Greedy | Kompleksitas Khas |
|---|---|---|---|
| **Coin Change** | Ambil koin terbesar $\le$ sisa; **bisa gagal** pada denominasi non-kanonik ($\{1,3,4\}$, target $6$) | Kondisional (bergantung sistem koin) | $O(k)$ jika kanonik; $O(Tk)$ via DP umum |
| **Activity Selection** | Pilih waktu selesai paling awal (*earliest finish time*); dibuktikan via *exchange argument* | **Optimal** | $O(n \log n)$ (atau $O(n)$ jika terurut) |
| **Fractional Knapsack** | Prioritaskan rasio nilai per bobot tertinggi ($v_i / w_i$); item boleh dipecah | **Optimal** (gagal di 0/1 Knapsack) | $O(n \log n)$ |
| **Refueling Stops** | Pilih SPBU **terjauh** yang masih dalam jangkauan tangki $K$ | **Optimal** | $O(n)$ jika terurut; $O(n \log n)$ jika belum |
| **Connect Ropes** | Selalu gabungkan **dua tali terpendek** terlebih dahulu memakai *min-heap* | **Optimal** | $O(n \log n)$ |

> [!tip] Pertanyaan Refleksi Ujian
> *Mengapa Greedy berhasil pada Fractional Knapsack, tetapi aturan rasio yang sama gagal pada 0/1 Knapsack?*
> Pada *Fractional Knapsack*, setiap unit massa sisa dapat dimanfaatkan 100% sehingga pertukaran massa $\varepsilon > 0$ dari barang berasio rendah ke barang berasio tinggi selalu menjaga kelayakan dan menaikkan nilai. Pada *0/1 Knapsack*, barang tidak dapat dipecah sehingga memilih barang berasio tinggi dapat meninggalkan ruang kosong (*slack*) yang gagal diisi oleh kombinasi barang utuh berprofit total lebih besar.

> [!navigasi] Navigasi Subbab
> [[#4. Studi Kasus Terapan & Implementasi Berbasis Heap|Sebelumnya: 4. Studi Kasus Terapan & Implementasi Berbasis Heap]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> **38 soal** mencakup 4 pilihan ganda dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] (nomor 13, 14, 15, dan 19), 1 esai dari [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]] (nomor 3), **3 esai simulasi *Fractional Knapsack* (Greedy)**, serta 30 pilihan ganda dari [[Analgor/Soal/Latihan Soal K10 - Greedy.pdf|Latihan Soal K10 - Greedy]]. Pilihan ganda langsung dikoreksi otomatis, sementara esai menyediakan kolom draf jawaban beserta kunci dan rubrik penilaian.

![[Analgor/Soal/K10_Greedy_Algorithm_Soal.html]]

> [!tip] Buka di Browser
> [Buka bank soal K10](../Soal/K10_Greedy_Algorithm_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy|Sebelumnya: 5. Metodologi Evaluasi, Perancangan, & Analisis Kompleksitas Greedy]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K10: Algoritme Greedy</b>"]

    Root --> B1["<b>1. Paradigma & Syarat Optimalitas</b>"]
    Root --> B2["<b>2. Activity Selection & Exchange Argument</b>"]
    Root --> B3["<b>3. Fractional vs. 0/1 Knapsack</b>"]
    Root --> B4["<b>4. Kasus Terapan & Struktur Heap</b>"]
    Root --> B5["<b>5. Kerangka Evaluasi & Kompleksitas</b>"]

    B1 --> B1_1["<b>Keputusan Lokal vs. Global</b><br/>- Pilih terbaik saat ini tanpa backtracking<br/>- Gagal pada Coin Change {1,3,4} target 6<br/>- Satu counterexample menggugurkan klaim"]
    B1 --> B1_2["<b>Dua Pilar Kebenaran</b><br/>- Greedy-choice property: pilihan aman di awal<br/>- Optimal substructure: sisa masalah sebangun<br/>- Optimal substructure saja belum cukup"]

    B2 --> B2_1["<b>Selection Rule Optimal</b><br/>- Earliest finish time menyisakan waktu terbanyak<br/>- Earliest start & shortest duration punya penyangkal<br/>- Sorting + scan berjalan dalam O(n log n)"]
    B2 --> B2_2["<b>Bukti Exchange Argument</b><br/>- Tukar elemen pertama optimal O dengan g<br/>- finish(g) <= finish(o1) menjaga kompatibilitas<br/>- Lanjut induktif pada himpunan sisa A'"]

    B3 --> B3_1["<b>Fractional Knapsack</b><br/>- Urutkan berdasar rasio nilai/bobot (v/w)<br/>- Item terakhir dapat diambil sebagian (fraksi)<br/>- Tukar massa ke rasio lebih tinggi menaikkan nilai"]
    B3 --> B3_2["<b>Kegagalan di 0/1 Knapsack</b><br/>- Barang harus utuh (x in {0,1})<br/>- Pilihan rasio tinggi bisa menyisakan ruang terbuang<br/>- Contoh W=50: Greedy A+B=160 vs Optimal B+C=220"]

    B4 --> B4_1["<b>Refueling & Partitioning</b><br/>- Refueling: pilih SPBU terjauh dalam jarak K<br/>- Interval Partitioning: urut earliest start time<br/>- Minimum ruang = depth maksimum tumpang tindih"]
    B4 --> B4_2["<b>Connect Ropes & Huffman</b><br/>- Gabung dua elemen terkecil berulang via min-heap<br/>- Total biaya berbobot kedalaman, waktu O(n log n)<br/>- Huffman hasilkan kode variabel bebas prefiks"]

    B5 --> B5_1["<b>Enam Langkah Perancangan</b><br/>- Tentukan tujuan, rule, dan uji counterexample<br/>- Buktikan aman via exchange argument/invariant<br/>- Tidak adanya penyangkal belum berarti benar"]
    B5 --> B5_2["<b>Profil Kompleksitas Data</b><br/>- Presorting statis: O(n log n) + scan O(n)<br/>- Kandidat dinamis: min-heap O(log n) per op<br/>- Uji kelayakan lokal biasanya O(1)"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
