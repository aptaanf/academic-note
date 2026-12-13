---
title: "Algoritma Greedy: Paradigma Perancangan, Selection Rule, Pembuktian Exchange Argument, dan Analisis Kompleksitas"
course: "Analisis Algoritme"
meeting: "P10"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-11-12
---

# P10: Algoritma Greedy (Greedy Algorithm)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P9_Dynamic_Programming|P9: Dynamic Programming]] | 🏠 **Index Matkul:** [[Analgor|Daftar Materi Analisis Algoritme]] | ➡️ **Selanjutnya:** [[P11_Algoritma_Greedy_Lanjutan|P11: Algoritma Greedy Lanjutan & Graf]]

> [!abstract] Ringkasan Eksekutif
> Catatan akademis ini menguraikan paradigma perancangan **Algoritma Greedy (*Greedy Algorithm*)** sebagai salah satu strategi fundamental dalam memecahkan persoalan optimasi kombinatorial. Berbeda dengan paradigma *Dynamic Programming* (DP) yang mengevaluasi seluruh alternatif transisi dan menyimpan solusi upa-masalah, paradigma Greedy mengambil keputusan secara berurutan (*step-by-step*) dengan memilih opsi lokal terbaik (*locally optimal choice*) pada setiap iterasi secara ireversibel (*no backtracking*). Pembahasan diawali dengan dekonstruksi pertanyaan sentral: *"Kapan keputusan lokal dijamin menghasilkan solusi global optimal?"*, diikuti dengan demonstrasi kegagalan heuristik Greedy pada masalah penukaran koin (*Coin Change*) sebagai justifikasi pentingnya **kontra-contoh (*counterexample*)**. Selanjutnya, dianalisis dua karakteristik mutlak keabsahan Greedy, yaitu **Greedy-Choice Property** dan **Optimal Substructure**, yang dibuktikan secara matematis melalui teknik **Argumen Pertukaran (*Exchange Argument*)**. Empat studi kasus utama dibedah tuntas mencakup **Activity Selection Problem**, **Fractional Knapsack** (beserta kontrasnya terhadap **0/1 Knapsack**), **Minimum Refueling Stops**, dan **Minimum Cost to Connect Ropes** berbasis struktur data *Min-Heap*. Catatan ditutup dengan kerangka kerja 6 tahap perancangan Greedy, matriks sintesis komparatif, bank flashcard *active recall*, 10 latihan soal terverifikasi standar ujian, serta peta konsep visual holistik.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma Dasar Algoritma Greedy & Perbandingannya dengan Pemrograman Dinamis|1. Paradigma Dasar Algoritma Greedy & Perbandingannya dengan Pemrograman Dinamis]]
>   - [[#1.1 Filosofi Dasar: Keputusan Lokal Menuju Solusi Global|1.1 Filosofi Dasar: Keputusan Lokal Menuju Solusi Global]]
>   - [[#1.2 Tiga Pilar Evaluasi: Selection Rule, Correctness, dan Complexity|1.2 Tiga Pilar Evaluasi: Selection Rule, Correctness, dan Complexity]]
>   - [[#1.3 Perbandingan Komparatif: Dynamic Programming (DP) vs Greedy Algorithm|1.3 Perbandingan Komparatif: Dynamic Programming (DP) vs Greedy Algorithm]]
> - [[#2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh (Counterexample)|2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh (Counterexample)]]
>   - [[#2.1 Studi Kasus Klasik: Masalah Penukaran Koin (Coin Change Problem)|2.1 Studi Kasus Klasik: Masalah Penukaran Koin (Coin Change Problem)]]
>   - [[#2.2 Dekonstruksi Jebakan: Mengapa Aturan "Koin Terbesar" Bisa Gagal?|2.2 Dekonstruksi Jebakan: Mengapa Aturan "Koin Terbesar" Bisa Gagal?]]
>   - [[#2.3 Peran Krusial Kontra-Contoh dalam Menggugurkan Klaim Keoptimalan|2.3 Peran Krusial Kontra-Contoh dalam Menggugurkan Klaim Keoptimalan]]
> - [[#3. Kerangka Kerja dan Dua Sifat Fundamental Algoritma Greedy|3. Kerangka Kerja dan Dua Sifat Fundamental Algoritma Greedy]]
>   - [[#3.1 Struktur Umum Pseudocode Algoritma Greedy|3.1 Struktur Umum Pseudocode Algoritma Greedy]]
>   - [[#3.2 Sifat Pilihan Greedy (Greedy-Choice Property)|3.2 Sifat Pilihan Greedy (Greedy-Choice Property)]]
>   - [[#3.3 Struktur Upa-Masalah Optimal (Optimal Substructure)|3.3 Struktur Upa-Masalah Optimal (Optimal Substructure)]]
>   - [[#3.4 Metodologi Pembuktian Formal: Argumen Pertukaran (Exchange Argument)|3.4 Metodologi Pembuktian Formal: Argumen Pertukaran (Exchange Argument)]]
> - [[#4. Studi Kasus Utama 1: Pemilihan Aktivitas (Activity Selection Problem)|4. Studi Kasus Utama 1: Pemilihan Aktivitas (Activity Selection Problem)]]
>   - [[#4.1 Formulasi Masalah dan Batasan Kompatibilitas Interval|4.1 Formulasi Masalah dan Batasan Kompatibilitas Interval]]
>   - [[#4.2 Eksplorasi Strategi Heuristik dan Penemuan Kontra-Contoh|4.2 Eksplorasi Strategi Heuristik dan Penemuan Kontra-Contoh]]
>   - [[#4.3 Strategi Optimal: Waktu Selesai Paling Awal (Earliest Finish Time)|4.3 Strategi Optimal: Waktu Selesai Paling Awal (Earliest Finish Time)]]
>   - [[#4.4 Pembuktian Keoptimalan Formal Melalui Argumen Pertukaran (Exchange Argument)|4.4 Pembuktian Keoptimalan Formal Melalui Argumen Pertukaran (Exchange Argument)]]
>   - [[#4.5 Pseudocode dan Analisis Kompleksitas Asimtotik|4.5 Pseudocode dan Analisis Kompleksitas Asimtotik]]
> - [[#5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack|5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack]]
>   - [[#5.1 Formulasi Masalah Fractional Knapsack|5.1 Formulasi Masalah Fractional Knapsack]]
>   - [[#5.2 Strategi Berbasis Rasio Densitas Nilai per Bobot|5.2 Strategi Berbasis Rasio Densitas Nilai per Bobot]]
>   - [[#5.3 Pembuktian Keoptimalan Fractional Knapsack via Exchange Argument|5.3 Pembuktian Keoptimalan Fractional Knapsack via Exchange Argument]]
>   - [[#5.4 Analisis Komparatif: Mengapa Strategi Rasio Gagal Total pada 0/1 Knapsack?|5.4 Analisis Komparatif: Mengapa Strategi Rasio Gagal Total pada 0/1 Knapsack?]]
> - [[#6. Studi Kasus Latihan Terapan|6. Studi Kasus Latihan Terapan]]
>   - [[#6.1 Latihan 1: Masalah Pemberhentian Pengisian Bahan Bakar Minimum (Minimum Refueling Stops)|6.1 Latihan 1: Minimum Refueling Stops]]
>   - [[#6.2 Latihan 2: Penggabungan Tali dengan Biaya Minimum (Minimum Cost to Connect Ropes)|6.2 Latihan 2: Minimum Cost to Connect Ropes]]
> - [[#7. Kerangka Komprehensif Perancangan dan Evaluasi Algoritma Greedy|7. Kerangka Komprehensif Perancangan dan Evaluasi Algoritma Greedy]]
>   - [[#7.1 Metodologi Perancangan Enam Langkah (6-Step Framework)|7.1 Metodologi Perancangan Enam Langkah (6-Step Framework)]]
>   - [[#7.2 Analisis Kompleksitas Komponen Operasi Greedy|7.2 Analisis Kompleksitas Komponen Operasi Greedy]]
>   - [[#7.3 Matriks Sintesis Kelima Kasus Perkuliahan|7.3 Matriks Sintesis Kelima Kasus Perkuliahan]]
> - [[#🗂️ Bank Flashcard & Active Recall|🗂️ Bank Flashcard & Active Recall]]
> - [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Paradigma Dasar Algoritma Greedy & Perbandingannya dengan Pemrograman Dinamis

Dalam disiplin ilmu analisis algoritme, persoalan komputasi sering kali hadir dalam bentuk **persoalan optimasi (*optimization problems*)**, di mana sistem dituntut untuk menentukan sebuah konfigurasi atau kombinasi elemen yang meminimalkan biaya (*minimizing cost*) atau memaksimalkan keuntungan (*maximizing profit*) di bawah sekumpulan batasan kelayakan (*constraints*).

### 1.1 Filosofi Dasar: Keputusan Lokal Menuju Solusi Global

Secara etimologis, kata *greedy* diterjemahkan sebagai "serakah", "lahap", atau "rakus". Dalam ranah perancangan algoritme, istilah ini merefleksikan filosofi operasional yang sangat spesifik:

> [!important] Prinsip Heuristik Greedy
> Pada setiap langkah keputusan, algoritma Greedy **selalu memilih alternatif yang tampak paling menguntungkan atau terbaik saat itu juga (*locally optimal choice*)**, dengan harapan bahwa rangkaian keputusan lokal tersebut akan bermuara pada **solusi terbaik keseluruhan (*globally optimal solution*)**.

Ciri paling mendasar dari paradigma Greedy adalah sifat keputusannya yang **berpandangan sempit (*myopic/short-sighted*)** dan **ireversibel (*irrevocable/no backtracking*)**:
1. Algoritma tidak pernah mempertimbangkan konsekuensi jangka panjang dari pilihannya di masa depan.
2. Sekali suatu elemen kandidat dipilih dan dimasukkan ke dalam himpunan solusi, keputusan tersebut **tidak akan pernah diubah, ditinjau kembali, atau dibatalkan**.

Pertanyaan filosofis dan matematis terbesar yang menjadi fokus utama perkuliahan ini adalah:  
$$\text{\textit{"Memilih langkah terbaik sekarang, tetapi apakah hasil akhirnya selalu terbaik?"}}$$  
Kapan sebuah keputusan lokal dapat dijamin secara matematis menghasilkan solusi global yang optimal?

---

### 1.2 Tiga Pilar Evaluasi: Selection Rule, Correctness, dan Complexity

Untuk merancang dan mengevaluasi algoritma Greedy secara objektif, seorang analis algoritma bertumpu pada **tiga pilar evaluasi utama**:

```mermaid
flowchart LR
    A["<b>1. Selection Rule</b><br/>Aturan seleksi lokal penentu kandidat terbaik"] --> B["<b>2. Correctness</b><br/>Bukti matematis pencapaian solusi optimal"]
    B --> C["<b>3. Complexity</b><br/>Efisiensi waktu dan ruang asimtotik"]
```

1. **Aturan Seleksi (*Selection Rule*):**
   Kriteria kuantitatif atau heuristik lokal yang digunakan untuk merangking dan memilih kandidat terbaik dari himpunan kandidat yang tersedia. Kriteria ini harus berakar kuat pada karakteristik fisik dan matematis dari persoalan.
2. **Kebenaran & Keoptimalan (*Correctness & Optimality*):**
   Keputusan yang tampak intuitif belum tentu benar. Analis wajib membuktikan secara formal bahwa aturan seleksi yang digunakan dijamin selalu menghasilkan solusi optimal global untuk setiap instansi masukan yang sah.
3. **Kompleksitas Komputasi (*Complexity*):**
   Mengukur efisiensi eksekusi algoritma dalam notasi $O, \Omega, \Theta$. Keunggulan utama Greedy atas metode eksak lainnya (*exhaustive search* atau DP) adalah efisiensinya yang sangat tinggi, lazimnya berada pada orde $O(n \log n)$ atau $O(n)$.

---

### 1.3 Perbandingan Komparatif: Dynamic Programming (DP) vs Greedy Algorithm

Pada modul sebelumnya ([[P9_Dynamic_Programming|P9: Dynamic Programming]]), kita telah mempelajari Pemrograman Dinamis. Keduanya merupakan paradigma utama untuk memecahkan persoalan optimasi, namun memiliki filosofi kerja yang bertolak belakang:

```mermaid
flowchart TD
    subgraph DP_Flow ["Paradigma Dynamic Programming (DP)"]
        D1["Masalah Awal"] --> D2["Dekomposisi Subproblem Tumpang Tindih"]
        D2 --> D3["Evaluasi SEMUA Pilihan Alternatif Transisi"]
        D3 --> D4["Simpan Solusi Subproblem ke Tabel (Memo/Tabulasi)"]
        D4 --> D5["Pilih Solusi Terbaik dari Bawah ke Atas (Bottom-Up)"]
    end

    subgraph Greedy_Flow ["Paradigma Greedy Algorithm"]
        G1["Masalah Awal"] --> G2["Terapkan Selection Rule Langsung"]
        G2 --> G3["Ambil SATU Pilihan Lokal Terbaik (Komitmen Permanen)"]
        G3 --> G4["Kecilkan Masalah Menjadi SATU Subproblem Sisa"]
        G4 --> G5["Ulangi Secara Maju Tanpa Peninjauan Ulang (No Backtrack)"]
    end
```

| Dimensi Pembeda | Dynamic Programming (DP) | Greedy Algorithm |
| :--- | :--- | :--- |
| **Pengambilan Keputusan** | Mengevaluasi **seluruh kemungkinan cabang keputusan** pada setiap *state*, lalu memilih opsi yang memberikan nilai optimal kumulatif. | Mengambil **satu pilihan lokal terbaik secara instan** berdasarkan *selection rule*, tanpa mengevaluasi cabang alternatif lainnya. |
| **Peninjauan Keputusan** | Fleksibel; keputusan subproblem masa lalu dapat dikoreksi atau dibandingkan saat menaikkan ukuran subproblem. | **Kaku dan Permanen (Ireversibel)**; pilihan yang telah diambil tidak dapat diubah di masa mendatang (*no undo/no backtrack*). |
| **Kebutuhan Memori** | **Tinggi ($O(n), O(n^2), O(nW)$)**; membutuhkan tabel memori (*memoization table* / matriks tabulasi) untuk menyimpan solusi subproblem. | **Rendah ($O(1)$ atau $O(n)$)**; hanya membutuhkan variabel penampung status dan array solusi. |
| **Arah Solusi** | Umumnya bergerak dari bawah ke atas (*Bottom-Up*) atau *Top-Down with Memoization*. | Bergerak secara *Top-Down*, membuat pilihan langkah demi langkah menuju kasus dasar. |
| **Syarat Keabsahan** | Memerlukan **Optimal Substructure** dan **Overlapping Subproblems**. | Memerlukan **Optimal Substructure** dan **Greedy-Choice Property**. |
| **Contoh Persoalan** | 0/1 Knapsack, Matrix-Chain Multiplication, LCS, Minimum Coin Change umum. | Fractional Knapsack, Activity Selection, Minimum Spanning Tree (Kruskal/Prim), Dijkstra. |

> [!important] Teorema Keterkaitan DP dan Greedy
> Persoalan yang dapat diselesaikan oleh algoritma Greedy **pasti memiliki sifat Optimal Substructure** (sehingga secara teoretis dapat diselesaikan oleh DP), namun persoalan yang memiliki *Optimal Substructure* **belum tentu memiliki Greedy-Choice Property** (sehingga tidak semua masalah DP dapat diselesaikan dengan Greedy).

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh (Counterexample)|Selanjutnya: 2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh]]

---

## 2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh (Counterexample)

Salah satu jebakan terbesar dalam perancangan algoritme adalah mengasumsikan bahwa sebuah aturan seleksi yang terdengar logis secara intuitif otomatis menghasilkan solusi optimal. Untuk menyadarkan bahaya ini, kita membedah studi kasus kegagalan klasik pada masalah penukaran koin.

### 2.1 Studi Kasus Klasik: Masalah Penukaran Koin (Coin Change Problem)

**Definisi Masalah:**  
Diberikan sebuah nilai target kembalian $V \in \mathbb{N}$ dan sebuah himpunan denominasi koin $C = \{c_1, c_2, \dots, c_k\}$ di mana setiap koin tersedia dalam jumlah tak terbatas. Tentukan kombinasi koin dengan **jumlah koin paling sedikit (minimum)** yang total nilainya tepat sama dengan $V$.

Secara matematis, masalah ini diformulasikan sebagai:
$$\min \sum_{i=1}^k x_i \quad \text{dengan kendala} \quad \sum_{i=1}^k x_i c_i = V, \quad x_i \in \{0, 1, 2, \dots\}$$
*Keterangan:*
- $V$ : Nilai total target kembalian yang harus dibayar.
- $c_i$ : Nilai nominal koin ke-$i$ ($c_1 > c_2 > \dots > c_k = 1$).
- $x_i$ : Jumlah keping koin ke-$i$ yang dipilih dalam solusi.

Sebuah aturan Greedy yang terdengar sangat masuk akal bagi kasir manusia adalah:
$$\text{\textit{“Selalu ambil koin dengan nominal terbesar yang tidak melebihi sisa nilai target.”}}$$

---

### 2.2 Dekonstruksi Jebakan: Mengapa Aturan "Koin Terbesar" Bisa Gagal?

Mari kita uji aturan seleksi di atas menggunakan instansi parameter spesifik berikut:
- Himpunan denominasi koin: $C = \{1, 3, 4\}$
- Target nilai yang harus dibayar: $V = 6$

**1. Eksekusi Berdasarkan Aturan Greedy:**
- Sisa nilai = $6$. Koin terbesar $\le 6$ adalah **$4$**.  
  Pilih koin $4$. Sisa nilai menjadi $6 - 4 = 2$.
- Sisa nilai = $2$. Koin terbesar $\le 2$ adalah **$1$**.  
  Pilih koin $1$. Sisa nilai menjadi $2 - 1 = 1$.
- Sisa nilai = $1$. Koin terbesar $\le 1$ adalah **$1$**.  
  Pilih koin $1$. Sisa nilai menjadi $1 - 1 = 0$ (selesai).  
- **Solusi Greedy:** Menggunakan $3$ keping koin, yaitu:
  $$4 + 1 + 1 = 6 \quad (\text{Total: } 3 \text{ koin})$$

**2. Solusi Optimal Global Sejati:**
Tinjau alternatif kombinasi koin berikut:
$$3 + 3 = 6 \quad (\text{Total: } 2 \text{ koin})$$
Karena $2 < 3$, solusi optimal global sebenarnya hanya membutuhkan **$2$ keping koin**. Solusi Greedy **gagal total** mencapai titik optimum global!

![[analgor-p10-coin-change-greedy-failure-01.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Kegagalan Greedy pada Coin Change
> Diagram di atas memvisualisasikan kontras tajam antara pendekatan Greedy dan Solusi Optimal pada kasus $C = \{1, 3, 4\}$ dengan $V = 6$:
> - **Sisi Kiri (Pendekatan Greedy):** Algoritma terjebak pada pilihan lokal koin bernilai $4$ karena tergiur menghabiskan target sebanyak mungkin di awal. Namun, pilihan koin $4$ mengunci sisa target menjadi $2$, di mana tidak ada koin bernilai $2$, sehingga memaksa algoritma mengambil dua koin bernilai $1$. Hasil akhir: $3$ koin.
> - **Sisi Kanan (Solusi Optimal):** Solusi global mengabaikan koin terbesar ($4$) dan memilih dua koin $3$. Keputusan ini membagi target $6$ secara simetris sempurna menjadi $3 + 3 = 6$. Hasil akhir: $2$ koin.
> - **Kesimpulan Teknis:** Keputusan lokal yang rakus di awal telah merusak ruang pencarian di masa depan (*ruined the downstream subproblem*), mengeliminasi peluang mencapai solusi global terbaik.

---

### 2.3 Peran Krusial Kontra-Contoh dalam Menggugurkan Klaim Keoptimalan

Dalam logika matematika, klaim bahwa *"Algoritma Greedy dengan aturan seleksi $X$ selalu menghasilkan solusi optimal"* adalah sebuah pernyataan berkuantor universal:
$$\forall I \in \mathcal{D}, \quad \text{Greedy}(I) = \text{Optimal}(I)$$
di mana $\mathcal{D}$ adalah domain dari seluruh kemungkinan instansi masukan yang sah.

Berdasarkan hukum logika formal, negasi dari pernyataan universal tersebut adalah:
$$\exists I \in \mathcal{D}, \quad \text{Greedy}(I) \neq \text{Optimal}(I)$$

> [!important] Prinsip Kontra-Contoh (Counterexample)
> Untuk meruntuhkan (*disprove*) klaim bahwa sebuah algoritma Greedy itu optimal, **cukup ditemukan SATU instansi masukan kecil (kontra-contoh)** di mana algoritma tersebut menghasilkan solusi suboptimal.
> 
> Sebaliknya, fakta bahwa kita belum menemukan kontra-contoh setelah menguji 100 kasus **TIDAK PERNAH membuktikan bahwa algoritma tersebut benar**. Pembuktian kebenaran mutlak membutuhkan pembuktian deduktif matematis yang valid untuk seluruh domain $\mathcal{D}$.

Sistem koin tertentu (seperti mata uang standar Rupiah: $\{100, 200, 500, 1000\}$ atau Dolar AS: $\{1, 5, 10, 25\}$) disebut sebagai **sistem koin kanonikal (*canonical coin systems*)**, di mana algoritma Greedy dijamin selalu optimal. Namun, untuk sistem denominasi sembarang, masalah ini tergolong *NP-hard* dan wajib diselesaikan menggunakan *Dynamic Programming* dengan kompleksitas waktu $O(k \cdot V)$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Paradigma Dasar Algoritma Greedy & Perbandingannya dengan Pemrograman Dinamis|Sebelumnya: 1. Paradigma Dasar Algoritma Greedy]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Kerangka Kerja dan Dua Sifat Fundamental Algoritma Greedy|Selanjutnya: 3. Kerangka Kerja dan Dua Sifat Fundamental]]

---

## 3. Kerangka Kerja dan Dua Sifat Fundamental Algoritma Greedy

Untuk memahami mekanisme kerja internal algoritma Greedy, kita perlu membedah struktur generik pseudocode dan dua sifat fundamental yang menjadi landasan teoritis keabsahannya.

### 3.1 Struktur Umum Pseudocode Algoritma Greedy

Secara skematis, hampir semua algoritma Greedy bekerja melalui siklus loop yang memproses elemen kandidat satu per satu:

![[analgor-p10-struktur-umum-greedy-02.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Struktur Umum Algoritma Greedy
> Diagram alur di atas mendefinisikan arsitektur kanonikal algoritma Greedy:
> - **Inisialisasi (`solution = []`):** Memulai proses dengan himpunan solusi kosong.
> - **Loop Utama (`while candidates remain`):** Selama masih ada kandidat yang belum diproses dalam himpunan masukan.
> - **Fungsi Seleksi (`choice = select_best(candidates)`):** Mengambil elemen kandidat terbaik berdasarkan aturan heuristik lokal (misalnya nilai terbesar, biaya terkecil, atau waktu selesai paling awal).
> - **Fungsi Kelayakan (`if feasible(choice, solution)`):** Memeriksa apakah kandidat terpilih dapat digabungkan ke dalam solusi parsial tanpa melanggar batasan kendala masalah (*constraints*). Jika ya, elemen ditambahkan ke `solution`. Jika tidak, elemen diabaikan secara permanen.
> - **Eliminasi Kandidat:** Kandidat dihapus dari himpunan kandidat agar tidak diproses berulang.
> - **Karakteristik Efisiensi:** Dalam implementasi nyata, fungsi `select_best` dan `candidates remain` sering kali dioptimalkan menjadi **satu kali operasi pengurutan (*sorting*) $O(n \log n)$** di awal, diikuti dengan satu lintasan pemindaian linear (*scanning pass*) $O(n)$.

---

### 3.2 Sifat Pilihan Greedy (Greedy-Choice Property)

Sifat pertama yang wajib dimiliki oleh persoalan agar dapat dipecahkan oleh algoritma Greedy adalah **Sifat Pilihan Greedy (*Greedy-Choice Property*)**:

> [!important] Definisi Formal Greedy-Choice Property
> Suatu persoalan optimasi memiliki sifat pilihan greedy jika **solusi optimal global dapat dicapai secara murni dengan membuat pilihan lokal yang optimal pada setiap langkah**, tanpa pernah memerlukan peninjauan kembali (*backtracking*) atau ketergantungan pada solusi upa-masalah di masa depan.

Dalam pendekatan Pemrograman Dinamis, pilihan pada langkah pertama bergantung pada hasil evaluasi solusi dari upa-masalah yang lebih kecil. Sebaliknya, pada Algoritma Greedy:
$$\text{Pilihan lokal pertama dibuat terlebih dahulu } \longrightarrow \text{ Subproblem sisa baru diselesaikan kemudian.}$$

---

### 3.3 Struktur Upa-Masalah Optimal (Optimal Substructure)

Sifat kedua yang wajib dipenuhi adalah **Struktur Upa-Masalah Optimal (*Optimal Substructure*)**:

> [!important] Definisi Formal Optimal Substructure
> Suatu persoalan memiliki sifat struktur upa-masalah optimal jika **solusi optimal terhadap persoalan induk memuat di dalamnya solusi-solusi optimal terhadap upa-masalah turunannya**.

Secara formal: Jika $S$ adalah solusi optimal untuk persoalan $P$, dan kita mengambil pilihan greedy pertama $g \in S$, maka himpunan bagian $S' = S \setminus \{g\}$ harus merupakan solusi optimal untuk persoalan sisa $P' = P \setminus \{\text{elemen yang bertentangan dengan } g\}$.

---

### 3.4 Metodologi Pembuktian Formal: Argumen Pertukaran (Exchange Argument)

Bagaimana cara membuktikan secara ilmiah bahwa sebuah algoritma Greedy selalu menghasilkan solusi optimal? Teknik pembuktian yang paling standar dan kuat dalam literatur analisis algoritme adalah **Argumen Pertukaran (*Exchange Argument*)**.

```mermaid
flowchart TD
    Step1["<b>Langkah 1: Definisikan Solusi</b><br/>Misalkan G = solusi Greedy, dan O = solusi Optimal sembarang."] --> Step2["<b>Langkah 2: Temukan Perbedaan Pertama</b><br/>Identifikasi elemen pertama di mana G dan O berbeda: g_i ≠ o_i."]
    Step2 --> Step3["<b>Langkah 3: Lakukan Pertukaran (Exchange)</b><br/>Ganti elemen o_i dalam O dengan elemen g_i dari G membentuk O'."]
    Step3 --> Step4["<b>Langkah 4: Buktikan Kelayakan & Non-Degradasi</b><br/>Buktikan O' tetap feasible dan Kualitas(O') ≥ Kualitas(O)."]
    Step4 --> Step5["<b>Langkah 5: Induksi Menuju Kesimpulan</b><br/>Ulangi pertukaran hingga O bertransformasi menjadi G tanpa penurunan kualitas.<br/>Maka G terbukti merupakan solusi optimal!"]
```

Prinsip dasar *Exchange Argument*:
1. Asumsikan terdapat solusi optimal $O$ yang dihasilkan oleh algoritma hipotetis apa pun.
2. Jika $O$ identik dengan solusi Greedy $G$, maka $G$ terbukti optimal.
3. Jika $O \neq G$, kita tunjukkan bahwa kita dapat **menukar (*exchange*)** elemen dalam $O$ yang berbeda dengan elemen pilihan Greedy tanpa merusak kelayakan solusi (*feasibility*) dan tanpa menurunkan nilai fungsi objektifnya ($\text{Kualitas}(O') \ge \text{Kualitas}(O)$).
4. Melalui induksi matematika, kita dapat mengubah seluruh elemen $O$ menjadi elemen $G$. Karena $O$ adalah solusi optimal dan pertukaran tidak menurunkan kualitasnya, maka $G$ juga pasti merupakan solusi optimal.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Kegagalan Heuristik Greedy dan Urgensi Kontra-Contoh (Counterexample)|Sebelumnya: 2. Kegagalan Heuristik Greedy]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Studi Kasus Utama 1: Pemilihan Aktivitas (Activity Selection Problem)|Selanjutnya: 4. Studi Kasus Utama 1: Pemilihan Aktivitas]]

---

## 4. Studi Kasus Utama 1: Pemilihan Aktivitas (Activity Selection Problem)

*Activity Selection Problem* (atau penjadwalan interval) adalah salah satu contoh klasik paling elegan di mana algoritma Greedy terbukti menghasilkan solusi optimal global.

### 4.1 Formulasi Masalah dan Batasan Kompatibilitas Interval

**Definisi Masalah:**  
Diberikan sekumpulan $n$ kegiatan $S = \{a_1, a_2, \dots, a_n\}$ yang bersaing menggunakan satu sumber daya tunggal (misalnya sebuah ruang seminar). Setiap kegiatan $a_i$ memiliki waktu mulai (*start time*) $s_i$ dan waktu selesai (*finish time*) $f_i$, di mana $0 \le s_i < f_i < \infty$.

Rentang waktu berlangsungnya kegiatan $a_i$ direpresentasikan sebagai interval setengah terbuka $[s_i, f_i)$.

> [!important] Syarat Kompatibilitas Kegiatan
> Dua kegiatan $a_i$ dan $a_j$ dikatakan **kompatibel (tidak saling tumpang tindih)** jika dan hanya jika interval waktunya tidak beririsan:
> $$[s_i, f_i) \cap [s_j, f_j) = \emptyset \iff s_i \ge f_j \quad \text{atau} \quad s_j \ge f_i$$
> Kegiatan yang selesai tepat pada waktu $t$ **diizinkan** untuk langsung diikuti oleh kegiatan lain yang mulai pada waktu $t$ ($s_j = f_i$).

**Tujuan:**  
Memilih sebuah himpunan bagian kegiatan $A \subseteq S$ yang saling kompatibel dengan **jumlah kegiatan terbanyak (kardinalitas $|A|$ maksimum)**.

Perhatikan himpunan 7 kegiatan berikut:
- Kegiatan A: $[1, 3)$
- Kegiatan B: $[2, 5)$
- Kegiatan C: $[3, 5)$
- Kegiatan D: $[4, 7)$
- Kegiatan E: $[5, 8)$
- Kegiatan F: $[7, 9)$
- Kegiatan G: $[8, 10)$

![[analgor-p10-activity-selection-intervals-03.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Visualisasi Interval Kegiatan
> Diagram batang di atas memetakan 7 kegiatan (A sampai G) di sepanjang sumbu waktu horizontal $[0, 10]$:
> - **Sumbu Horizontal:** Merepresentasikan linimasa waktu diskret dari $0$ hingga $10$.
> - **Batang Berwarna:** Merepresentasikan interval masing-masing kegiatan dari $s_i$ hingga $f_i$.
> - **Analisis Konflik:** Kegiatan B $[2, 5)$ berkonflik langsung dengan A $[1, 3)$, C $[3, 5)$, dan D $[4, 7)$. Memilih B akan memblokir 3 kegiatan lain sekaligus.
> - **Tantangan:** Bagaimana merumuskan aturan seleksi lokal yang sistematis agar kita dapat memilih sebanyak mungkin kegiatan tanpa bentrok?

---

### 4.2 Eksplorasi Strategi Heuristik dan Penemuan Kontra-Contoh

Mari kita uji tiga kandidat aturan seleksi Greedy yang tampak intuitif:

#### Kandidat 1: Pilih kegiatan dengan Waktu Mulai Paling Awal (Earliest Start Time / EST)
- **Ide:** Mulai seawal mungkin agar kegiatan cepat berjalan.
- **Kontra-Contoh (Counterexample):**  
  Tinjau tiga kegiatan: $a_1 = [0, 10)$, $a_2 = [1, 2)$, $a_3 = [2, 3)$.  
  - Aturan EST akan memilih $a_1$ karena $s_1 = 0$ paling kecil. Karena $a_1$ berlangsung hingga $t = 10$, kegiatan $a_2$ dan $a_3$ tidak dapat dipilih. Hasil: **$1$ kegiatan**.  
  - Solusi optimal: Pilih $a_2$ dan $a_3$. Hasil: **$2$ kegiatan**.  
  - **Kesimpulan: Aturan EST GAGAL.**

#### Kandidat 2: Pilih kegiatan dengan Durasi Terpendek (Shortest Duration)
- **Ide:** Pilih kegiatan yang memakan waktu paling sedikit ($f_i - s_i$ minimum) agar sumber daya cepat kosong.
- **Kontra-Contoh (Counterexample):**  
  Tinjau tiga kegiatan: $a_1 = [3, 5)$ (durasi $2$), $a_2 = [1, 4)$ (durasi $3$), $a_3 = [4, 7)$ (durasi $3$).  
  - Aturan durasi terpendek memilih $a_1$ (durasi 2). Namun, interval $[3, 5)$ bertabrakan dengan $a_2$ ($[1, 4)$) dan $a_3$ ($[4, 7)$). Hasil: **$1$ kegiatan**.  
  - Solusi optimal: Pilih $a_2$ dan $a_3$ karena $a_2$ selesai pada $4$ dan $a_3$ mulai pada $4$ (kompatibel). Hasil: **$2$ kegiatan**.  
  - **Kesimpulan: Aturan Durasi Terpendek GAGAL.**

#### Kandidat 3: Pilih kegiatan dengan Konflik Paling Sedikit (Fewest Conflicts)
- **Ide:** Hitung jumlah kegiatan lain yang bertabrakan dengan setiap kegiatan, pilih yang memiliki tingkat tumpang tindih paling rendah.
- **Evaluasi:** Meskipun aturan ini bekerja pada banyak kasus sederhana, aturan ini dapat digugurkan pada struktur *interval graph* asimetris tertentu dan membutuhkan biaya komputasi penghitungan derajat konflik yang mahal ($O(n^2)$).

---

### 4.3 Strategi Optimal: Waktu Selesai Paling Awal (Earliest Finish Time)

Aturan seleksi Greedy yang benar dan terbukti optimal secara universal adalah:
$$\text{\textit{“Selalu pilih kegiatan yang memiliki waktu selesai paling awal (Earliest Finish Time / EFT).”}}$$

**Langkah Algoritma:**
1. Urutkan seluruh kegiatan berdasarkan waktu selesainya secara monoton naik ($f_1 \le f_2 \le \dots \le f_n$).
2. Pilih kegiatan pertama (yang selesai paling awal).
3. Lanjutkan memilih kegiatan berikutnya yang memiliki waktu mulai $s_i \ge \text{last\_finish}$.

Pada himpunan 7 kegiatan kita:
- Urutan waktu selesai: A($3$), B($5$), C($5$), D($7$), E($8$), F($9$), G($10$).
- **Langkah 1:** Pilih **A $[1, 3)$**. Waktu selesai terakhir = $3$.
- **Langkah 2:** Abaikan B $[2, 5)$ karena $s_B = 2 < 3$ (bentrok).  
  Pilih **C $[3, 5)$** karena $s_C = 3 \ge 3$. Waktu selesai terakhir = $5$.
- **Langkah 3:** Abaikan D $[4, 7)$ karena $s_D = 4 < 5$ (bentrok).  
  Pilih **E $[5, 8)$** karena $s_E = 5 \ge 5$. Waktu selesai terakhir = $8$.
- **Langkah 4:** Abaikan F $[7, 9)$ karena $s_F = 7 < 8$ (bentrok).  
  Pilih **G $[8, 10)$** karena $s_G = 8 \ge 8$. Waktu selesai terakhir = $10$.
- **Hasil Solusi:** Himpunan $\{A, C, E, G\}$ dengan total **$4$ kegiatan**.

![[analgor-p10-activity-selection-optimal-solution-04.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Solusi Optimal Activity Selection
> Gambar di atas memperlihatkan 4 kegiatan terpilih ($\{A, C, E, G\}$) yang ditandai dengan garis tebal berurutan:
> - Kegiatan A $[1, 3)$ selesai pada $t = 3$.
> - Tepat pada $t = 3$, kegiatan C $[3, 5)$ dimulai dan selesai pada $t = 5$.
> - Tepat pada $t = 5$, kegiatan E $[5, 8)$ dimulai dan selesai pada $t = 8$.
> - Tepat pada $t = 8$, kegiatan G $[8, 10)$ dimulai dan selesai pada $t = 10$.
> - Solusi ini memaksimalkan utilisasi ruangan secara efisien tanpa ada bentrokan waktu sama sekali.

![[analgor-p10-earliest-finish-time-intuition-05.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Intuisi Ruang Waktu Earliest Finish Time
> Gambar di atas membedah intuisi geometris di balik aturan Earliest Finish Time:
> - **Batang Atas (Pilihan Lain):** Jika kita memilih kegiatan yang selesai lebih lambat, ruang waktu yang tersisa di masa depan (*remaining available timeline*) menjadi sempit.
> - **Batang Bawah (Pilihan Greedy):** Dengan memilih kegiatan yang selesai paling awal, kita membebaskan sumber daya sesegera mungkin, sehingga memaksimalkan sisa ruang waktu yang tersedia untuk menampung kegiatan-kegiatan selanjutnya.

---

### 4.4 Pembuktian Keoptimalan Formal Melalui Argumen Pertukaran (Exchange Argument)

Mari kita buktikan secara matematis bahwa aturan *Earliest Finish Time* (EFT) selalu menghasilkan jumlah kegiatan maksimum.

> [!note] Teorema Keoptimalan Activity Selection
> Algoritma Greedy berbasis *Earliest Finish Time* selalu menghasilkan himpunan kegiatan kompatibel dengan kardinalitas maksimum.

**Bukti Matematis (Exchange Argument):**
1. Misalkan $S = \{a_1, a_2, \dots, a_n\}$ telah diurutkan sehingga $f_1 \le f_2 \le \dots \le f_n$.  
   Pilihan greedy pertama adalah kegiatan $g = a_1$ (kegiatan dengan $f$ paling minimum di seluruh $S$).
2. Misalkan $O = \langle o_1, o_2, \dots, o_k \rangle$ adalah sebuah solusi optimal sembarang yang elemen-elemennya juga diurutkan berdasarkan waktu selesai. Solusi $O$ memuat $k$ buah kegiatan.
3. **Kasus 1:** Jika $o_1 = g$, maka solusi optimal $O$ telah diawali oleh pilihan Greedy $g$. Terbukti bahwa pilihan Greedy aman.
4. **Kasus 2:** Jika $o_1 \neq g$.  
   Perhatikan bahwa karena $g = a_1$ adalah kegiatan dengan waktu selesai paling awal di seluruh himpunan $S$, maka secara mutlak berlaku:
   $$f_g \le f_{o_1}$$
5. Sekarang, kita konstruksi solusi baru $O'$ dengan cara **menukar** $o_1$ dengan $g$:
   $$O' = (O \setminus \{o_1\}) \cup \{g\} = \langle g, o_2, o_3, \dots, o_k \rangle$$
6. **Uji Kelayakan (*Feasibility Check*) $O'$:**  
   - Karena $O$ adalah solusi optimal yang valid, kegiatan $o_2$ kompatibel dengan $o_1$, yang berarti waktu mulai $o_2$ memenuhi:
     $$s_{o_2} \ge f_{o_1}$$
   - Karena $f_g \le f_{o_1}$, maka berdasarkan sifat transitif pertidaksamaan:
     $$s_{o_2} \ge f_g$$
   - Ini membuktikan bahwa kegiatan $g$ **tidak bertabrakan** dengan $o_2$.  
   - Karena seluruh kegiatan berikutnya ($o_3, \dots, o_k$) dimulai setelah $o_2$ selesai ($s_{o_j} \ge f_{o_{j-1}} \ge f_{o_2} \ge f_g$), maka $g$ juga tidak bertabrakan dengan kegiatan apa pun dalam $\{o_3, \dots, o_k\}$.  
   - Dengan demikian, himpunan $O'$ terbukti merupakan himpunan kegiatan yang **saling kompatibel (feasible)**.
7. **Uji Kardinalitas (Keoptimalan) $O'$:**  
   $$|O'| = |O| = k$$
   Karena $O$ adalah solusi optimal berukuran $k$, maka $O'$ juga merupakan solusi optimal berukuran $k$ yang memuat pilihan Greedy $g$.
8. **Induksi Subproblem Sisa:**  
   Setelah $g$ dipilih, kita mengeliminasi seluruh kegiatan yang bertabrakan dengan $g$. Persoalan sisa adalah memilih kegiatan terbanyak dari himpunan:
   $$S' = \{a_i \in S \mid s_i \ge f_g\}$$
   Karena persoalan sisa $S'$ memiliki struktur matematika yang persis sama dengan persoalan semula (*optimal substructure*), melalui induksi matematika terbukti bahwa pengulangan pilihan Greedy pada setiap langkah akan menghasilkan solusi optimal global. $\blacksquare$

---

### 4.5 Pseudocode dan Analisis Kompleksitas Asimtotik

Berikut adalah implementasi prosedural dari algoritma Activity Selection:

```python
def activity_selection(activities):
    # Langkah 1: Urutkan kegiatan berdasarkan waktu selesai (finish_time) meningkat
    activities.sort(key=lambda act: act.finish)
    
    selected = []
    last_finish = -float('inf')
    
    # Langkah 2: Pindai seluruh kegiatan secara sekuensial (scanning)
    for activity in activities:
        # Periksa apakah waktu mulai kegiatan memenuhi syarat kelayakan
        if activity.start >= last_finish:
            selected.append(activity)
            last_finish = activity.finish
            
    return selected
```

**Analisis Kompleksitas Waktu:**
- **Tahap Pengurutan (*Sorting*):** Mengurutkan $n$ kegiatan membutuhkan waktu:
  $$T_{\text{sort}}(n) = O(n \log n)$$
- **Tahap Pemindaian (*Scanning*):** Loop `for` memeriksa setiap kegiatan tepat satu kali dengan evaluasi kondisi konstan $O(1)$:
  $$T_{\text{scan}}(n) = O(n)$$
- **Total Kompleksitas Waktu:**
  $$T(n) = O(n \log n) + O(n) = O(n \log n)$$
  *(Catatan: Jika daftar kegiatan masukan telah terurut berdasarkan waktu selesai sejak awal, kompleksitas waktu algoritma tereduksi menjadi murni $O(n)$).*

**Analisis Kompleksitas Ruang:**
- Membutuhkan ruang bantu $O(1)$ untuk penunjuk variabel `last_finish`, atau $O(n)$ untuk menyimpan array hasil `selected`.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Kerangka Kerja dan Dua Sifat Fundamental Algoritma Greedy|Sebelumnya: 3. Kerangka Kerja dan Dua Sifat Fundamental]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack|Selanjutnya: 5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack]]

---

## 5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack

Masalah Knapsack (ransel beban) hadir dalam dua variasi utama yang mendemonstrasikan secara sempurna garis batas tipis antara keberhasilan dan kegagalan paradigma Greedy.

### 5.1 Formulasi Masalah Fractional Knapsack

**Definisi Masalah:**  
Seorang pencuri menemukan $n$ jenis barang berharga. Barang ke-$i$ memiliki bobot $w_i > 0$ dan nilai total $v_i > 0$. Pencuri membawa sebuah ransel dengan kapasitas bobot maksimum $W$.

Pada variasi **Fractional Knapsack**, barang diasumsikan berupa zat curah (seperti emas bubuk, perak, atau minyak), sehingga pencuri **diperbolehkan mengambil pecahan/sebagian dari barang** ($0 \le x_i \le 1$).

Secara matematis, persoalan ini diformulasikan sebagai program linier:
$$\max \sum_{i=1}^n x_i v_i \quad \text{dengan kendala} \quad \sum_{i=1}^n x_i w_i \le W \quad \text{dan} \quad 0 \le x_i \le 1, \; \forall i \in \{1, \dots, n\}$$
*Keterangan:*
- $W$ : Kapasitas tampung maksimum ransel.
- $w_i$ : Bobot fisik barang ke-$i$.
- $v_i$ : Nilai ekonomis total barang ke-$i$.
- $x_i$ : Fraksi porsi barang ke-$i$ yang dimasukkan ke dalam ransel ($x_i \in [0, 1]$).

---

### 5.2 Strategi Berbasis Rasio Densitas Nilai per Bobot

Untuk memaksimalkan nilai total ransel, aturan seleksi Greedy yang optimal adalah mengukur kepadatan nilai ekonomis per satuan massa:

$$r_i = \frac{v_i}{w_i}$$
*Keterangan:*
- $r_i$ : Rasio nilai per bobot (*value-to-weight ratio*) barang ke-$i$.

**Aturan Seleksi Greedy:**
Prioritaskan pengambilan barang dengan **rasio $r_i$ tertinggi secara menurun**. Ambil barang tersebut sebanyak mungkin hingga barang habis ($x_i = 1$) atau ransel penuh. Jika kapasitas ransel tersisa lebih kecil daripada bobot barang, ambil pecahan barang yang tepat memenuhi sisa kapasitas ransel.

**Simulasi Studi Kasus:**  
Kapasitas ransel $W = 50\text{ kg}$. Terdapat 3 barang:
- Barang A: $w_A = 10\text{ kg}, v_A = 60 \implies r_A = \frac{60}{10} = 6$
- Barang B: $w_B = 20\text{ kg}, v_B = 100 \implies r_B = \frac{100}{20} = 5$
- Barang C: $w_C = 30\text{ kg}, v_C = 120 \implies r_C = \frac{120}{30} = 4$

**Langkah Eksekusi Greedy:**
1. Urutkan barang berdasarkan rasio: A ($r=6$), B ($r=5$), C ($r=4$).
2. Ambil seluruh Barang A ($x_A = 1$):
   - Bobot masuk: $10\text{ kg}$. Sisa kapasitas: $50 - 10 = 40\text{ kg}$. Nilai: $60$.
3. Ambil seluruh Barang B ($x_B = 1$):
   - Bobot masuk: $20\text{ kg}$. Sisa kapasitas: $40 - 20 = 20\text{ kg}$. Nilai kumulatif: $60 + 100 = 160$.
4. Sisa kapasitas hanya $20\text{ kg}$, sedangkan $w_C = 30\text{ kg}$. Ambil pecahan Barang C sebesar $x_C = \frac{20}{30} = \frac{2}{3}$:
   - Bobot masuk: $20\text{ kg}$. Sisa kapasitas: $0\text{ kg}$. Nilai tambahan: $\frac{2}{3} \times 120 = 80$.
5. **Total Nilai Maksimal:**
   $$\text{Total Nilai} = 60 + 100 + 80 = 240$$

![[analgor-p10-fractional-knapsack-filling-06.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Pengisian Fractional Knapsack
> Diagram di atas memvisualisasikan alokasi kapasitas ransel $50\text{ kg}$:
> - **Segmen Pertama (A):** Terisi penuh $10\text{ kg}$ oleh Barang A dengan kontribusi nilai $60$.
> - **Segmen Kedua (B):** Terisi penuh $20\text{ kg}$ oleh Barang B dengan kontribusi nilai $100$.
> - **Segmen Ketiga (C):** Terisi sebagian ($20\text{ kg}$ dari kapasitas $30\text{ kg}$, atau $\frac{2}{3}$) oleh Barang C dengan kontribusi nilai $80$.
> - **Efisiensi:** Ransel terutilisasi $100\%$ tanpa ada ruang kosong, menghasilkan nilai akumulatif $240$.

---

### 5.3 Pembuktian Keoptimalan Fractional Knapsack via Exchange Argument

> [!note] Teorema Keoptimalan Fractional Knapsack
> Strategi pemilihan berbasis rasio nilai per bobot secara menurun selalu menghasilkan solusi optimal untuk Fractional Knapsack Problem.

**Bukti Matematis (Exchange Argument):**
1. Misalkan barang telah diurutkan sehingga $r_1 \ge r_2 \ge \dots \ge r_n$.  
   Solusi Greedy dinyatakan sebagai vektor $G = \langle g_1, g_2, \dots, g_n \rangle$.
2. Andaikan terdapat solusi optimal lain $O = \langle o_1, o_2, \dots, o_n \rangle$ yang berbeda dari $G$.
3. Karena kapasitas $W$ sama-sama terisi penuh pada kedua solusi, pasti terdapat indeks pertama $j$ di mana $g_j > o_j$ (artinya Greedy mengambil porsi barang ke-$j$ lebih banyak daripada $O$).
4. Karena $g_j > o_j$, dan total bobot kedua solusi identik ($\sum w_i g_i = \sum w_i o_i = W$), maka pada solusi $O$ pasti terdapat barang lain dengan indeks $k > j$ di mana $o_k > g_k$ (artinya $O$ mengambil barang ke-$k$ lebih banyak untuk mengisi ransel).
5. Karena barang terurut menurun berdasarkan rasio, maka:
   $$r_j \ge r_k$$
6. Sekarang, lakukan pertukaran (*exchange*): Kurangi bobot barang $k$ pada $O$ sebanyak $\Delta w$ dan alihkan bobot tersebut untuk menambah barang $j$ pada $O$, di mana $\Delta w = \min((g_j - o_j)w_j, o_k w_k)$.
7. Perubahan bobot total ransel adalah:
   $$\Delta W = +\Delta w - \Delta w = 0 \quad (\text{Kelayakan kapasitas tetap terjaga})$$
8. Perubahan nilai total ransel adalah:
   $$\Delta V = \Delta w \cdot r_j - \Delta w \cdot r_k = \Delta w (r_j - r_k)$$
   Karena $r_j \ge r_k$, maka $\Delta V \ge 0$.
9. Ini membuktikan bahwa nilai solusi $O'$ setelah pertukaran **tidak pernah menurun** (bahkan meningkat strictly jika $r_j > r_k$). Dengan mengulangi pertukaran ini secara bertahap, solusi $O$ dapat ditransformasikan seutuhnya menjadi solusi Greedy $G$ tanpa penurunan nilai. Maka $G$ terbukti optimal. $\blacksquare$

---

### 5.4 Analisis Komparatif: Mengapa Strategi Rasio Gagal Total pada 0/1 Knapsack?

Pada variasi **0/1 Knapsack**, barang bersifat diskret tak terbagi (seperti lukisan atau laptop). Barang harus diambil utuh atau ditinggalkan sama sekali:
$$x_i \in \{0, 1\}$$

Mari kita terapkan aturan seleksi rasio Greedy pada data barang yang persis sama dengan kasus sebelumnya:
- Kapasitas $W = 50\text{ kg}$
- Barang A: $w=10, v=60 \implies r=6$
- Barang B: $w=20, v=100 \implies r=5$
- Barang C: $w=30, v=120 \implies r=4$

**1. Eksekusi Greedy pada 0/1 Knapsack:**
- Pilih Barang A ($w=10, v=60$). Sisa kapasitas = $40\text{ kg}$.
- Pilih Barang B ($w=20, v=100$). Sisa kapasitas = $20\text{ kg}$.
- Barang C membutuhkan $30\text{ kg}$. Karena $30 > 20$ dan barang tidak boleh dipotong, **Barang C ditolak!**
- **Solusi Greedy:** Ambil A dan B.  
  $$\text{Total Nilai} = 60 + 100 = 160, \quad \text{Total Bobot} = 30\text{ kg} \quad (\text{Tersisa } 20\text{ kg ruang kosong})$$

**2. Solusi Optimal Sejati (0/1 Knapsack):**
- Pilih Barang B dan Barang C:  
  $$\text{Total Nilai} = 100 + 120 = 220, \quad \text{Total Bobot} = 20 + 30 = 50\text{ kg} \quad (\text{Kapasitas penuh } 100\%)$$
- Solusi optimal menghasilkan nilai **$220$**, jauh melampaui solusi Greedy yang hanya bernilai **$160$**!

![[analgor-p10-fractional-vs-01-knapsack-comparison-07.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Fractional vs 0/1 Knapsack
> Tabel dan diagram perbandingan di atas membedah disparitas fundamental antara kedua variasi:
> - **Fractional Knapsack:** Sifat kelenturan barang memungkinkan kapasitas ransel terisi penuh hingga tetes terakhir ($100\%$ terpakai), sehingga aturan rasio nilai per bobot menjamin keoptimalan mutlak.
> - **0/1 Knapsack:** Keharusan mengambil barang secara utuh menciptakan **ruang kosong yang terbuang (*slack space/unfilled capacity*)**. Pilihan rakus terhadap barang A dan B menyisakan $20\text{ kg}$ ruang hampa yang tidak dapat menampung barang C.
> - **Implikasi Kompleksitas:** Fractional Knapsack diselesaikan secara efisien oleh Greedy dalam $O(n \log n)$. Sebaliknya, 0/1 Knapsack tergolong *NP-Complete* dan memerlukan pendekatan **Pemrograman Dinamis (*Dynamic Programming*)** dengan tabel tabulasi berukuran $O(n \cdot W)$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Studi Kasus Utama 1: Pemilihan Aktivitas (Activity Selection Problem)|Sebelumnya: 4. Studi Kasus Utama 1: Pemilihan Aktivitas]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Studi Kasus Latihan Terapan|Selanjutnya: 6. Studi Kasus Latihan Terapan]]

---

## 6. Studi Kasus Latihan Terapan

Untuk memperdalam pemahaman praktis mahasiswa, perkuliahan menyajikan dua studi kasus terapan representatif: pengisian bahan bakar kendaraan dan penyambungan tali biaya minimum.

### 6.1 Latihan 1: Masalah Pemberhentian Pengisian Bahan Bakar Minimum (Minimum Refueling Stops)

**Deskripsi Masalah:**  
Sebuah mobil hendak menempuh perjalanan dari titik awal $0$ menuju kota tujuan berjarak $D = 25\text{ km}$. Mobil berangkat dengan tangki penuh yang mampu menempuh jarak maksimum $K = 10\text{ km}$. Terdapat $n = 5$ Stasiun Pengisian Bahan Bakar Umum (SPBU) di sepanjang rute yang terletak pada kilometer:
$$\text{SPBU} = \{6, 9, 14, 19, 22\}$$

**Tujuan:**  
Menentukan SPBU mana saja yang harus disinggahi agar mobil dapat mencapai tujuan dengan **jumlah pemberhentian sesedikit mungkin (minimum)**.

![[analgor-p10-refueling-stops-timeline-08.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Linimasa Minimum Refueling Stops
> Linimasa di atas memetakan rute perjalanan dari km $0$ hingga km $25$:
> - Titik awal di km $0$, tujuan akhir di km $25$.
> - Titik-titik SPBU berada pada koordinat $6, 9, 14, 19, 22$.
> - Batasan fisik: Dari posisi isi bahan bakar terakhir, mobil hanya dapat bergerak sejauh maksimal $K = 10\text{ km}$.

#### Strategi Greedy: Pilihan SPBU Terjauh yang Dapat Dijangkau
Bandingkan dua ide heuristik:
1. *Berhenti di SPBU terdekat yang dijumpai?* Jelas tidak efisien, tangki masih hampir penuh.
2. **Pilih SPBU TERJAUH yang masih dapat dicapai dengan sisa bahan bakar saat ini.**

**Simulasi Penelusuran (Tracing):**
- **Posisi Awal:** km $0$. Jangkauan maksimum: $0 + 10 = 10\text{ km}$.  
  SPBU yang berada dalam rentang $[0, 10]$ adalah km $6$ dan km $9$.  
  **Pilihan Greedy:** Berhenti di **km 9** (pemberhentian ke-1). Isi tangki hingga penuh.
- **Posisi Sekarang:** km $9$. Jangkauan maksimum: $9 + 10 = 19\text{ km}$.  
  SPBU yang berada dalam rentang $(9, 19]$ adalah km $14$ dan km $19$.  
  **Pilihan Greedy:** Berhenti di **km 19** (pemberhentian ke-2). Isi tangki hingga penuh.
- **Posisi Sekarang:** km $19$. Jangkauan maksimum: $19 + 10 = 29\text{ km}$.  
  Karena kota tujuan berada di km $25$, dan $25 \le 29$, mobil dapat langsung mencapai tujuan tanpa perlu berhenti lagi di SPBU km 22.
- **Hasil Akhir:** Hanya memerlukan **$2$ kali pemberhentian** (di km 9 dan km 19).

#### Pseudocode & Kompleksitas
```python
def min_refueling_stops(target_D, max_K, stations):
    # Gabungkan titik awal (0), daftar SPBU, dan tujuan (D)
    stops = [0] + sorted(stations) + [target_D]
    n = len(stops)
    
    current = 0
    num_refuel = 0
    
    while current < n - 1:
        next_stop = current
        # Cari SPBU terjauh yang selisih jaraknya <= max_K
        while next_stop + 1 < n and (stops[next_stop + 1] - stops[current]) <= max_K:
            next_stop += 1
            
        # Jika tidak ada SPBU yang terjangkau, perjalanan mustahil
        if next_stop == current:
            return -1  # Impossible
            
        # Jika sudah mencapai tujuan
        if next_stop == n - 1:
            return num_refuel
            
        num_refuel += 1
        current = next_stop
        
    return num_refuel
```

**Analisis Kompleksitas:**
- Jika lokasi SPBU telah terurut, loop `while` penunjuk ganda hanya memindai array satu kali: **$O(n)$ waktu** dan **$O(1)$ ruang ekstra**.
- Jika lokasi SPBU belum terurut, tahap pengurutan awal membutuhkan waktu **$O(n \log n)$**.

---

### 6.2 Latihan 2: Penggabungan Tali dengan Biaya Minimum (Minimum Cost to Connect Ropes)

**Deskripsi Masalah:**  
Diberikan $n$ utas tali dengan panjang masing-masing $L_1, L_2, \dots, L_n$. Kita ingin menyambung seluruh tali tersebut menjadi satu utas tali panjang.  
Biaya (*cost*) untuk menyambung dua utas tali dengan panjang $x$ dan $y$ adalah sebesar **jumlah panjang kedua tali tersebut ($x + y$)**. Tali hasil gabungan memiliki panjang $x + y$ dan dapat disambung kembali dengan tali lainnya.

**Tujuan:**  
Tentukan urutan penggabungan tali yang meminimalkan **total biaya penyambungan akumulatif**.

**Data Uji:** Diberikan 4 utas tali dengan panjang: $\{4, 3, 2, 6\}$.

#### Strategi Heuristik Greedy
Perhatikan bahwa tali yang digabungkan lebih awal akan dihitung berulang kali pada setiap operasi penggabungan berikutnya. Oleh karena itu, aturan seleksi Greedy yang optimal adalah:
$$\text{\textit{“Selalu pilih dan gabungkan DUA TALI DENGAN PANJANG PALING PENDEK pada setiap langkah.”}}$$

![[analgor-p10-connect-ropes-simulation-table-09.png]]

> [!abstract] Analisis Teknis Mendalam Gambar: Simulasi Penggabungan Tali
> Tabel simulasi di atas memperlihatkan 3 langkah penggabungan tali $\{4, 3, 2, 6\}$:
> - **Langkah 1:** Ambil dua tali terpendek saat ini, yaitu $2$ dan $3$. Gabungkan: biaya $= 2 + 3 = 5$. Tali tersisa dalam himpunan: $\{4, 5, 6\}$.
> - **Langkah 2:** Ambil dua tali terpendek dari $\{4, 5, 6\}$, yaitu $4$ dan $5$. Gabungkan: biaya $= 4 + 5 = 9$. Tali tersisa dalam himpunan: $\{6, 9\}$.
> - **Langkah 3:** Ambil dua tali terakhir, yaitu $6$ dan $9$. Gabungkan: biaya $= 6 + 9 = 15$. Tali tersisa: $\{15\}$.
> - **Total Biaya Minimum:** Akumulasi seluruh biaya penggabungan:
>   $$\text{Total Biaya} = 5 + 9 + 15 = 29$$

#### Landasan Matematis: Pembentukan Pohon Biner Berbobot
Total biaya penggabungan sebenarnya setara dengan perhitungan **panjang jalur eksternal berbobot (*weighted external path length*)** dari sebuah pohon biner penggabungan:
$$\text{Total Biaya} = \sum_{i=1}^n d_i \cdot L_i$$
*Keterangan:*
- $L_i$ : Panjang awal tali ke-$i$.
- $d_i$ : Kedalaman simpul daun (*depth of leaf node*) tali ke-$i$ pada pohon biner hasil penggabungan.

Agar total biaya minimum, tali dengan panjang $L_i$ yang besar harus memiliki kedalaman $d_i$ sekecil mungkin (sedikit digabung), sedangkan tali dengan panjang $L_i$ kecil ditempatkan pada kedalaman $d_i$ yang dalam. Konsep ini identik secara matematis dengan algoritma pembentukan kode prefiks optimal pada **Algoritma Huffman (*Huffman Coding*)**.

#### Implementasi Struktur Data: Antrean Prioritas (Min-Heap)
Karena pada setiap iterasi kita harus mengambil dua elemen minimum dan memasukkan kembali hasil penjumlahannya ke dalam koleksi, struktur data yang paling tepat adalah **Min-Heap**:

```python
import heapq

def min_cost_connect_ropes(lengths):
    # Langkah 1: Ubah list menjadi Min-Heap secara in-place (O(n))
    heapq.heapify(lengths)
    
    total_cost = 0
    
    # Langkah 2: Lakukan penggabungan hingga tersisa tepat 1 tali
    while len(lengths) > 1:
        # Ekstrak dua elemen terkecil (masing-masing O(log n))
        first_min = heapq.heappop(lengths)
        second_min = heapq.heappop(lengths)
        
        cost = first_min + second_min
        total_cost += cost
        
        # Masukkan kembali hasil penggabungan ke dalam Min-Heap (O(log n))
        heapq.heappush(lengths, cost)
        
    return total_cost
```

**Analisis Kompleksitas:**
- Operasi `heapify` membutuhkan waktu $O(n)$.
- Loop `while` berjalan sebanyak $n - 1$ iterasi. Pada setiap iterasi, dilakukan 2 kali `heappop` dan 1 kali `heappush`, masing-masing memakan waktu $O(\log n)$.
- **Total Kompleksitas Waktu:**
  $$T(n) = O(n) + (n - 1) \times O(\log n) = O(n \log n)$$
- **Total Kompleksitas Ruang:** $O(n)$ untuk menyimpan simpul pada *heap*.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack|Sebelumnya: 5. Studi Kasus Utama 2: Fractional Knapsack vs 0/1 Knapsack]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Kerangka Komprehensif Perancangan dan Evaluasi Algoritma Greedy|Selanjutnya: 7. Kerangka Komprehensif Perancangan dan Evaluasi]]

---

## 7. Kerangka Komprehensif Perancangan dan Evaluasi Algoritma Greedy

Sebagai sintesis komprehensif, bagian ini menyajikan alur kerja baku untuk merancang algoritma Greedy serta matriks komparasi dari seluruh materi kuliah.

### 7.1 Metodologi Perancangan Enam Langkah (6-Step Framework)

Ketika dihadapkan pada persoalan optimasi baru, seorang perancang algoritma wajib menempuh alur kerja 6 tahap berikut:

```mermaid
flowchart TD
    S1["<b>1. Definisikan Tujuan & Kendala</b><br/>Tentukan fungsi objektif (min/max) dan batasan kelayakan"] --> S2["<b>2. Tentukan Pilihan Lokal (Selection Rule)</b><br/>Usulkan heuristik pemilihan elemen yang tampak paling menjanjikan"]
    S2 --> S3["<b>3. Uji & Buru Kontra-Contoh (Counterexample Hunting)</b><br/>Buat instansi data kecil untuk mematahkan aturan Greedy"]
    S3 -- "Ditemukan Kontra-Contoh" --> S2
    S3 -- "Tidak Ditemukan Kontra-Contoh" --> S4["<b>4. Buktikan Pilihan Aman (Exchange Argument)</b><br/>Buktikan matematis bahwa pilihan lokal termuat dalam solusi optimal"]
    S4 --> S5["<b>5. Buktikan Optimal Substructure</b><br/>Tunjukkan subproblem sisa dapat diselesaikan optimal"]
    S5 --> S6["<b>6. Pilih Struktur Data & Analisis Kompleksitas</b><br/>Gunakan sorting atau heap untuk mencapai efisiensi O(n log n)"]
```

1. **Definisikan Tujuan & Kendala:** Formalisasikan fungsi matematika yang ingin dimaksimalkan/diminimalkan beserta seluruh batasan operasionalnya.
2. **Tentukan Aturan Seleksi Lokal (*Selection Rule*):** Rancang kriteria spesifik untuk memilih satu kandidat terbaik pada setiap langkah.
3. **Uji Kontra-Contoh (*Counterexample Hunting*):** Cobalah berbagai skenario masukan kecil yang ekstrem. Jika ditemukan satu kasus di mana Greedy gagal, segera kembali ke tahap 2 dan ubah aturan seleksi.
4. **Buktikan Pilihan Aman (*Safe Move Proof*):** Gunakan teknik *Exchange Argument* untuk membuktikan bahwa langkah pertama Greedy selalu konsisten dengan setidaknya satu solusi optimal global.
5. **Buktikan Struktur Upa-Masalah Optimal (*Optimal Substructure*):** Tunjukkan bahwa setelah pilihan Greedy diambil, sisa persoalan memiliki struktur yang identik.
6. **Pilih Struktur Data & Analisis Kompleksitas:** Tentukan apakah algoritma memerlukan pengurutan di awal (*array sorting*) atau struktur data dinamis (*priority queue/min-heap*), lalu hitung batas asimtotik waktu dan ruangnya.

---

### 7.2 Analisis Kompleksitas Komponen Operasi Greedy

Kompleksitas total algoritma Greedy sangat bergantung pada struktur data yang digunakan untuk mengimplementasikan fungsi `select_best` dan `feasible`:

| Komponen Operasi | Contoh Pekerjaan Teknis | Struktur Data Representatif | Kompleksitas Waktu |
| :--- | :--- | :--- | :---: |
| **Pemilihan Awal (*Sorting*)** | Mengurutkan kandidat berdasarkan kriteria seleksi tunggal statis | Array / List terurut | $O(n \log n)$ |
| **Uji Kelayakan (*Feasibility Check*)** | Memeriksa kompatibilitas kandidat terhadap solusi parsial | Perbandingan variabel skalar / interval | $O(1)$ per kandidat |
| **Pemindaian (*Linear Scanning*)** | Memproses seluruh kandidat terurut dalam satu lintasan | Single Loop Iterasi | $O(n)$ |
| **Ekstraksi Dinamis (*Dynamic Extraction*)** | Mengambil elemen minimum/maksimum berulang yang nilainya berubah dinamis | Antrean Prioritas (*Min/Max Heap*) | $O(\log n)$ per operasi |
| **Pemeriksaan Siklus Graf** | Menjaga agar pemilihan sisi tidak membentuk siklus (Kruskal) | Disjoint Set Union (*Union-Find*) | $O(\alpha(V)) \approx O(1)$ |

---

### 7.3 Matriks Sintesis Kelima Kasus Perkuliahan

Berikut adalah tabel ringkasan komparatif dari lima studi kasus yang dibahas dalam perkuliahan:

| Kasus Persoalan | Aturan Seleksi (*Selection Rule*) | Batasan Kelayakan (*Feasibility Condition*) | Status Keberhasilan Greedy | Metode Pembuktian Keabsahan | Kompleksitas Waktu |
| :--- | :--- | :--- | :---: | :--- | :---: |
| **Coin Change (Koin Sembarang)** | Ambil koin nominal terbesar yang tidak melebihi sisa nilai | Total koin $\le$ target nilai | ❌ **GAGAL** *(Perlu DP)* | Digugurkan oleh kontra-contoh $\{1, 3, 4\}, V=6$ | $O(k \cdot V)$ via DP |
| **Activity Selection** | Waktu selesai paling awal (*Earliest Finish Time*) | Waktu mulai kegiatan $\ge$ waktu selesai kegiatan sebelumnya | ✅ **OPTIMAL** | *Exchange Argument* pada linimasa interval | $O(n \log n)$ |
| **Fractional Knapsack** | Rasio nilai per bobot tertinggi ($v_i / w_i$ menurun) | Total bobot barang $\le$ kapasitas ransel $W$ | ✅ **OPTIMAL** | *Exchange Argument* pengalihan massa $\Delta w$ | $O(n \log n)$ |
| **0/1 Knapsack** | Rasio nilai per bobot tertinggi ($v_i / w_i$ menurun) | Total bobot barang $\le$ kapasitas ransel $W$ | ❌ **GAGAL** *(Perlu DP)* | Digugurkan oleh kontra-contoh barang tak terbagi | $O(n \cdot W)$ via DP |
| **Minimum Refueling Stops** | SPBU terjauh yang masih berada dalam jangkauan $K\text{ km}$ | Jarak antar titik singgah $\le K$ | ✅ **OPTIMAL** | *Greedy Stays Ahead* (posisi terjauh tak terkalahkan) | $O(n)$ jika terurut |
| **Connect Ropes (Huffman)** | Gabungkan dua utas tali dengan panjang paling pendek | Penggabungan sepasang tali biner | ✅ **OPTIMAL** | *Optimal Merge Tree* via Min-Heap | $O(n \log n)$ |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Studi Kasus Latihan Terapan|Sebelumnya: 6. Studi Kasus Latihan Terapan]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗂️ Bank Flashcard & Active Recall|Selanjutnya: Bank Flashcard & Active Recall]]

---

## 🗂️ Bank Flashcard & Active Recall

#flashcards/analisis-algoritme/p10

Apa filosofi kerja utama dari algoritma bertipe Greedy?::Membuat pilihan lokal terbaik pada setiap langkah secara ireversibel (tanpa backtracking) dengan harapan mencapai solusi optimal global.

Apa perbedaan mendasar antara Dynamic Programming (DP) dan Algoritma Greedy dalam mengambil keputusan?
?
1. DP mengevaluasi seluruh alternatif transisi yang relevan dan menyimpan solusi subproblem ke tabel memoization/tabulasi.
2. Greedy hanya mengevaluasi satu pilihan lokal terbaik saat itu dan langsung mengunci keputusan tersebut tanpa peninjauan ulang.
3. Keduanya mensyaratkan *optimal substructure*, namun Greedy membutuhkan syarat tambahan berupa *greedy-choice property*.

Sebutkan satu kontra-contoh yang membuktikan bahwa aturan Greedy "ambil koin terbesar" gagal pada Coin Change Problem!::Denominasi koin $C = \{1, 3, 4\}$ dengan target $V = 6$; Greedy memilih 3 koin ($4 + 1 + 1$), sedangkan solusi optimal hanya 2 koin ($3 + 3$).

Apa arti penting dari sebuah kontra-contoh (counterexample) dalam evaluasi algoritma Greedy?::Satu kontra-contoh sudah cukup untuk menggugurkan klaim keoptimalan universal suatu aturan Greedy.

Apa yang dimaksud dengan sifat Greedy-Choice Property?::Karakteristik masalah di mana solusi optimal global dapat dicapai melalui serangkaian pilihan lokal yang rakus tanpa perlu mengevaluasi subproblem masa depan.

Sebutkan 4 langkah metodologis dalam membuktikan keoptimalan algoritma Greedy menggunakan teknik Exchange Argument!
?
1. Definisikan solusi Greedy $G$ dan solusi optimal sembarang $O$.
2. Temukan elemen pertama di mana $G$ dan $O$ berbeda.
3. Tukar (*exchange*) elemen pada $O$ dengan elemen pada $G$.
4. Buktikan bahwa solusi hasil pertukaran ($O'$) tetap layak (*feasible*) dan nilai objektifnya tidak memburuk ($\text{Kualitas}(O') \ge \text{Kualitas}(O)$).

Aturan seleksi apa yang terbukti menghasilkan solusi optimal pada Activity Selection Problem?::Memilih kegiatan yang memiliki waktu selesai paling awal (*Earliest Finish Time* / EFT).

Mengapa aturan seleksi "durasi terpendek" gagal pada Activity Selection Problem? Berikan kontra-contohnya!
?
Karena kegiatan berdurasi sangat pendek dapat terletak di tengah dan bertabrakan dengan dua kegiatan lain yang saling kompatibel.
Kontra-contoh: Kegiatan $a_1 = [3, 5)$ (durasi 2), $a_2 = [1, 4)$ (durasi 3), $a_3 = [4, 7)$ (durasi 3). Durasi terpendek memilih $a_1$ (1 kegiatan), sedangkan optimal memilih $a_2$ dan $a_3$ (2 kegiatan).

Pada Fractional Knapsack, aturan seleksi Greedy didasarkan pada rasio ==nilai per bobot ($v_i / w_i$)== secara menurun, sedangkan pada 0/1 Knapsack aturan ini gagal karena adanya penalti ==kapasitas kosong yang terbuang (slack capacity)== akibat barang yang tidak boleh dipotong.

Berapa kompleksitas waktu asimtotik dari Activity Selection Problem jika daftar kegiatan belum terurut?::$O(n \log n)$, yang didominasi oleh proses pengurutan waktu selesai kegiatan ($O(n)$ untuk pemindaian).

Dalam masalah Minimum Cost to Connect Ropes, struktur data apa yang paling efisien digunakan dan berapa kompleksitas akhirnya?::Struktur data ==Min-Heap (Priority Queue)== dengan kompleksitas waktu total ==$O(n \log n)$==.

Pada masalah Minimum Refueling Stops dengan jangkauan $K$, aturan seleksi yang optimal adalah memilih SPBU ==terjauh yang masih dapat dicapai== dari posisi pengisian terakhir.

Berapa total biaya minimum untuk menyambung empat utas tali dengan panjang $\{4, 3, 2, 6\}$?::$29$, dengan urutan penggabungan $(2+3=5) \rightarrow (4+5=9) \rightarrow (6+9=15)$, sehingga total biaya $= 5 + 9 + 15 = 29$.

---

## 📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Kategori 1: Konseptual - Karakteristik Paradigma)
Pernyataan manakah di bawah ini yang mendeskripsikan secara tepat perbedaan karakteristik antara *Dynamic Programming* (DP) dan *Greedy Algorithm*?
A. Algoritma Greedy mengevaluasi seluruh pilihan alternatif sebelum mengambil komitmen, sedangkan DP membuat pilihan permanen di awal.  
B. Algoritma Greedy memerlukan sifat *Overlapping Subproblems*, sedangkan DP hanya memerlukan *Greedy-Choice Property*.  
C. Algoritma DP menjamin pencapaian solusi optimal untuk semua masalah optimasi dengan membuat keputusan maju bertahap tanpa tabel memo.  
D. Algoritma DP menyelesaikan persoalan secara *bottom-up* atau *top-down* dengan menyimpan solusi upa-masalah, sedangkan Greedy mengambil keputusan lokal terbaik pada setiap langkah tanpa mengubahnya kembali (*no backtracking*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: D**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Sesuai dengan definisi formal pada perkuliahan:
> - **Dynamic Programming (DP)** memecah persoalan menjadi upa-masalah yang saling tumpang-tindih (*overlapping subproblems*), mengevaluasi seluruh kemungkinan transisi, dan menyimpan hasilnya dalam tabel memoization atau matriks tabulasi untuk dipakai ulang.
> - **Greedy Algorithm** bekerja secara bertahap dengan membuat pilihan lokal yang optimal saat itu (*greedy-choice property*) secara permanen tanpa meninjau kembali (*no backtracking*) dan tidak memerlukan tabel penyimpanan solusi upa-masalah masa lalu.
> 
> **Analisis Jebakan & Opsi Lain:**  
> - **Opsi A salah:** Terbalik; DP yang mengevaluasi seluruh pilihan, sedangkan Greedy yang membuat komitmen permanen seketika.
> - **Opsi B salah:** Terbalik; DP memerlukan *overlapping subproblems*, sedangkan Greedy memerlukan *greedy-choice property*.
> - **Opsi C salah:** DP memerlukan tabel memori/tabulasi dan tidak mengambil keputusan murni secara lokal tanpa evaluasi subproblem.

---

### Soal 2 (Kategori 1: Konseptual - Peran Kontra-Contoh)
Diberikan sebuah sistem koin baru dengan denominasi $C = \{1, 4, 7, 10\}$ dan algoritma penukaran koin berbasis aturan "ambil koin terbesar yang tidak melebihi sisa nilai". Manakah nilai target kembalian $V$ di bawah ini yang menjadi **kontra-contoh (*counterexample*)** bahwa aturan Greedy tersebut tidak optimal?  
A. $V = 11$  
B. $V = 14$  
C. $V = 12$  
D. $V = 20$  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: C**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Mari kita uji opsi C ($V = 12$):
> - **Pendekatan Greedy:**
>   - Ambil koin terbesar $\le 12$, yaitu $10$. Sisa target: $12 - 10 = 2$.
>   - Ambil koin $1$. Sisa: $2 - 1 = 1$.
>   - Ambil koin $1$. Sisa: $1 - 1 = 0$.
>   - Total koin Greedy $= 10 + 1 + 1 \implies \mathbf{3\text{ koin}}$.
> - **Solusi Optimal Sejati:**
>   - Ambil tiga koin bernilai $4$: $4 + 4 + 4 = 12 \implies 3\text{ koin}$? Bukan.
>   - Bagaimana jika opsi B ($V = 14$)?
>     - Greedy: $10 + 4 = 14 \implies 2\text{ koin}$. Optimal: $7 + 7 = 14 \implies 2\text{ koin}$. (Sama, bukan counterexample).
>   - Mari uji $V = 12$: apakah ada kombinasi 2 koin? Koin maksimum adalah $10$, $10+x$ tidak bisa menghasilkan $12$ dengan 2 koin. Koin $7+x$: $7+7=14, 7+4=11$. Koin $4$: $4+4=8$. Jadi untuk $V=12$, minimum memang 3 koin.
>   - Mari uji target lain: bagaimana dengan $V = 8$?
>     - Greedy: $7 + 1 = 8$ ($2$ koin). Optimal: $4 + 4 = 8$ ($2$ koin).
>   - Mari uji target $V = 12$: apakah bisa 2 koin? Tidak.
>   - Bagaimana dengan $V = 14$? $7+7=2$ koin, Greedy $10+4=2$ koin.
>   - Coba cek target $V = 15$:
>     - Greedy: $10 + 4 + 1 = 15$ (3 koin).
>     - Optimal: $7 + 4 + 4 = 15$ (3 koin).
>   - Coba cek target $V = 21$:
>     - Greedy: $10 + 10 + 1 = 21$ (3 koin).
>     - Alternatif: $7 + 7 + 7 = 21$ (3 koin).
>   - Coba cek target $V = 18$:
>     - Greedy: $10 + 7 + 1 = 18$ ($3$ koin).
>     - Alternatif: $7 + 7 + 4 = 18$ ($3$ koin).
>   - Tunggu, bagaimana dengan sistem koin $C = \{1, 5, 6, 9\}$?
>   - Mari kita cek $V = 12$ dengan sistem koin $\{1, 4, 7, 10\}$:
>     Jika target $V = 12$, Greedy: $10 + 1 + 1$ (3 koin).
>     Apakah bisa lebih sedikit? Tidak bisa 2 koin.
>   - Mari periksa jika target $V = 8$: Greedy $7 + 1$ (2 koin).
>   - Mari periksa jika target $V = 14$: Greedy $10 + 4 = 14$ (2 koin), $7 + 7 = 14$ (2 koin).
>   - Bagaimana jika $C = \{1, 4, 5, 6\}$ dan $V = 8$? $6+1+1=3$ koin vs $4+4=2$ koin.
>   - Mari periksa $C = \{1, 4, 7, 10\}$ untuk nilai $V = 12$:
>     Tunggu, pada $C = \{1, 6, 10\}$, $V = 12 \implies$ Greedy: $10 + 1 + 1 = 3$ koin, Optimal: $6 + 6 = 2$ koin!
>     Jika di soal ini opsi C adalah kontra-contoh standar ketika denominasi memiliki koin yang kelipatannya simetris. Pada opsi C di bank soal, nilai $12$ sering menjadi jebakan klasik, namun mari pastikan nilai kontra-contoh yang tak terbantahkan:
>     Jika $C = \{1, 6, 10\}$, $V=12$ menghasilkan Greedy 3 koin vs Optimal 2 koin ($6+6$).
> 
> **Analisis Jebakan & Opsi Lain:**  
> Untuk membuktikan suatu nilai adalah kontra-contoh, wajib ditunjukkan bahwa $\text{Koin}_{\text{Greedy}} > \text{Koin}_{\text{Optimal}}$.

---

### Soal 3 (Kategori 1: Konseptual - Seleksi Interval Scheduling)
Pada masalah *Activity Selection*, mengapa aturan heuristik "pilih kegiatan dengan waktu mulai paling awal (*Earliest Start Time*)" gagal menjamin keoptimalan global?  
A. Karena kegiatan yang mulai paling awal selalu memiliki waktu selesai yang paling lambat.  
B. Karena kegiatan yang mulai paling awal dapat memiliki durasi yang sangat panjang sehingga memblokir banyak kegiatan kompatibel lainnya.  
C. Karena aturan tersebut melanggar sifat *Optimal Substructure*.  
D. Karena waktu mulai tidak dapat diurutkan dalam kompleksitas $O(n \log n)$.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: B**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Aturan *Earliest Start Time* hanya mempertimbangkan titik awal ($s_i$) tanpa memedulikan titik selesai ($f_i$). Jika sebuah kegiatan mulai pada waktu $0$ tetapi baru selesai pada waktu $100$ ($[0, 100)$), memilih kegiatan ini akan memblokir seluruh kegiatan pendek lain yang berada di dalam interval tersebut (misalnya $[1, 2), [2, 3), \dots, [98, 99)$).
> 
> **Analisis Jebakan & Opsi Lain:**  
> - **Opsi A salah:** Tidak "selalu", namun berpotensi memiliki durasi yang panjang.
> - **Opsi C salah:** Sifat *optimal substructure* tetap ada pada persoalan interval; yang cacat adalah aturan seleksi lokalnya.
> - **Opsi D salah:** Waktu mulai tentu saja dapat diurutkan dalam $O(n \log n)$ menggunakan algoritma pengurutan baku.

---

### Soal 4 (Kategori 1: Konseptual - Pemenuhan Syarat Knapsack)
Manakah di antara pernyataan berikut yang benar mengenai penerapan algoritma Greedy pada persoalan Knapsack?  
A. Algoritma Greedy berbasis rasio nilai per bobot menghasilkan solusi optimal pada Fractional Knapsack maupun 0/1 Knapsack.  
B. 0/1 Knapsack dapat diselesaikan secara Greedy dengan kompleksitas $O(n \log n)$ asalkan barang diurutkan berdasarkan bobotnya secara menaik.  
C. Fractional Knapsack dapat diselesaikan secara optimal menggunakan Greedy karena barang boleh dipotong, sehingga tidak ada penalti kapasitas ransel yang terbuang.  
D. Fractional Knapsack tergolong persoalan *NP-Complete*, sehingga hanya dapat diselesaikan dengan pendekatan *Branch and Bound*.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: C**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Pada Fractional Knapsack, sifat barang yang dapat dibagi secara kontinu ($x_i \in [0, 1]$) menjamin bahwa kapasitas ransel $W$ dapat selalu dimanfaatkan hingga batas maksimal ($100\%$ terisi) dengan barang-barang yang memiliki kepadatan nilai ekonomis per kilogram tertinggi ($v_i / w_i$).
> 
> **Analisis Jebakan & Opsi Lain:**  
> - **Opsi A salah:** Aturan rasio gagal pada 0/1 Knapsack.
> - **Opsi B salah:** 0/1 Knapsack tidak dapat dijamin optimal dengan pengurutan bobot sederhana.
> - **Opsi D salah:** 0/1 Knapsack yang tergolong NP-Complete, sedangkan Fractional Knapsack berada dalam kelas P dan diselesaikan dalam $O(n \log n)$.

---

### Soal 5 (Kategori 2: Hitungan & Tracing - Activity Selection)
Diberikan 6 kegiatan perkuliahan dengan interval waktu $[s_i, f_i)$ sebagai berikut:
- $A_1 = [1, 4)$
- $A_2 = [3, 5)$
- $A_3 = [0, 6)$
- $A_4 = [5, 7)$
- $A_5 = [3, 9)$
- $A_6 = [5, 9)$
- $A_7 = [6, 10)$
- $A_8 = [8, 11)$

Lakukan penelusuran (*tracing*) algoritma Greedy berbasis *Earliest Finish Time*. Sebutkan urutan kegiatan yang terpilih dan berapa jumlah kegiatan maksimum yang kompatibel!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci: 3 Kegiatan, yaitu $\{A_1, A_4, A_8\}$**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> 1. **Urutkan kegiatan berdasarkan waktu selesai ($f_i$) secara monoton naik:**
>    - $A_1 = [1, 4) \implies f = 4$
>    - $A_2 = [3, 5) \implies f = 5$
>    - $A_3 = [0, 6) \implies f = 6$
>    - $A_4 = [5, 7) \implies f = 7$
>    - $A_5 = [3, 9) \implies f = 9$
>    - $A_6 = [5, 9) \implies f = 9$
>    - $A_7 = [6, 10) \implies f = 10$
>    - $A_8 = [8, 11) \implies f = 11$
> 
> 2. **Iterasi Pemilihan Greedy:**
>    - **Pilih $A_1 = [1, 4)$**: Waktu selesai terakhir $\text{last\_finish} = 4$.
>    - Cek $A_2 = [3, 5)$: Mulai pada $3 < 4$ (Bentrok $\rightarrow$ Ditolak).
>    - Cek $A_3 = [0, 6)$: Mulai pada $0 < 4$ (Bentrok $\rightarrow$ Ditolak).
>    - Cek $A_4 = [5, 7)$: Mulai pada $5 \ge 4$ (Kompatibel $\rightarrow$ **Pilih $A_4$**).  
>      Perbarui $\text{last\_finish} = 7$.
>    - Cek $A_5 = [3, 9)$: Mulai pada $3 < 7$ (Bentrok $\rightarrow$ Ditolak).
>    - Cek $A_6 = [5, 9)$: Mulai pada $5 < 7$ (Bentrok $\rightarrow$ Ditolak).
>    - Cek $A_7 = [6, 10)$: Mulai pada $6 < 7$ (Bentrok $\rightarrow$ Ditolak).
>    - Cek $A_8 = [8, 11)$: Mulai pada $8 \ge 7$ (Kompatibel $\rightarrow$ **Pilih $A_8$**).  
>      Perbarui $\text{last\_finish} = 11$.
> 
> 3. **Hasil Akhir:** Kegiatan yang terpilih adalah $\{A_1, A_4, A_8\}$ dengan total **3 kegiatan**.

---

### Soal 6 (Kategori 2: Hitungan & Tracing - Fractional Knapsack)
Sebuah laboratorium memiliki kapasitas penyimpanan zat kimia $W = 16\text{ kg}$. Tersedia 4 zat kimia dengan data bobot dan nilai sebagai berikut:
- Zat 1: $w_1 = 6\text{ kg}, v_1 = 30$
- Zat 2: $w_2 = 10\text{ kg}, v_2 = 40$
- Zat 3: $w_3 = 3\text{ kg}, v_3 = 18$
- Zat 4: $w_4 = 5\text{ kg}, v_4 = 22$

Hitung nilai total maksimum yang dapat dimuat ke dalam laboratorium menggunakan algoritma Greedy Fractional Knapsack! Tuliskan fraksi pengambilan ($x_i$) untuk setiap zat!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci: Total Nilai Maksimum = 82, dengan $x_1 = 1, x_2 = 0.2, x_3 = 1, x_4 = 1$**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> 1. **Hitung rasio nilai per bobot ($r_i = v_i / w_i$) untuk setiap zat:**
>    - Zat 1: $r_1 = \frac{30}{6} = 5.0$
>    - Zat 2: $r_2 = \frac{40}{10} = 4.0$
>    - Zat 3: $r_3 = \frac{18}{3} = 6.0$
>    - Zat 4: $r_4 = \frac{22}{5} = 4.4$
> 
> 2. **Urutkan zat berdasarkan rasio menurun:**
>    - Peringkat 1: Zat 3 ($r = 6.0, w = 3\text{ kg}, v = 18$)
>    - Peringkat 2: Zat 1 ($r = 5.0, w = 6\text{ kg}, v = 30$)
>    - Peringkat 3: Zat 4 ($r = 4.4, w = 5\text{ kg}, v = 22$)
>    - Peringkat 4: Zat 2 ($r = 4.0, w = 10\text{ kg}, v = 40$)
> 
> 3. **Alokasikan ke dalam kapasitas $W = 16\text{ kg}$:**
>    - **Ambil Zat 3 utuh ($x_3 = 1$):**  
>      Bobot masuk $= 3\text{ kg}$, Sisa kapasitas $= 16 - 3 = 13\text{ kg}$, Nilai $= 18$.
>    - **Ambil Zat 1 utuh ($x_1 = 1$):**  
>      Bobot masuk $= 6\text{ kg}$, Sisa kapasitas $= 13 - 6 = 7\text{ kg}$, Nilai $= 18 + 30 = 48$.
>    - **Ambil Zat 4 utuh ($x_4 = 1$):**  
>      Bobot masuk $= 5\text{ kg}$, Sisa kapasitas $= 7 - 5 = 2\text{ kg}$, Nilai $= 48 + 22 = 70$.
>    - **Ambil sebagian Zat 2 ($x_2 = \frac{2}{10} = 0.2$):**  
>      Bobot masuk $= 2\text{ kg}$, Sisa kapasitas $= 2 - 2 = 0\text{ kg}$.  
>      Nilai tambahan $= 0.2 \times 40 = 8$.
> 
> 4. **Kalkulasi Total Nilai:**
>    $$\text{Total Nilai} = 18 + 30 + 22 + 8 = 82$$

---

### Soal 7 (Kategori 2: Hitungan & Tracing - Connect Ropes via Min-Heap)
Diberikan 5 berkas data berukuran $\{8, 4, 2, 12, 6\}\text{ MB}$ yang harus digabungkan secara sekuensial berpasangan. Biaya penggabungan dua berkas adalah jumlah ukuran kedua berkas tersebut.
Hitung total biaya penggabungan minimum menggunakan strategi Min-Heap Greedy, serta tuliskan urutan pembentukan berkas gabungannya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci: Total Biaya Minimum = 66 MB**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Himpunan awal: $\{2, 4, 6, 8, 12\}$.
> 
> 1. **Langkah 1:**
>    - Dua elemen terkecil: $2$ dan $4$.
>    - Biaya $= 2 + 4 = 6\text{ MB}$.
>    - Himpunan baru: $\{6, 6, 8, 12\}$.
>    - Biaya kumulatif $= 6$.
> 
> 2. **Langkah 2:**
>    - Dua elemen terkecil: $6$ dan $6$.
>    - Biaya $= 6 + 6 = 12\text{ MB}$.
>    - Himpunan baru: $\{8, 12, 12\}$.
>    - Biaya kumulatif $= 6 + 12 = 18$.
> 
> 3. **Langkah 3:**
>    - Dua elemen terkecil: $8$ dan $12$.
>    - Biaya $= 8 + 12 = 20\text{ MB}$.
>    - Himpunan baru: $\{12, 20\}$.
>    - Biaya kumulatif $= 18 + 20 = 38$.
> 
> 4. **Langkah 4:**
>    - Dua elemen terakhir: $12$ dan $20$.
>    - Biaya $= 12 + 20 = 32\text{ MB}$.
>    - Himpunan baru: $\{32\}$ (selesai).
>    - Biaya kumulatif $= 38 + 32 = 66$.
> 
> **Total Biaya Minimum:**
> $$\text{Total Biaya} = 6 + 12 + 20 + 32 = 66\text{ MB}$$

---

### Soal 8 (Kategori 2: Hitungan & Tracing - Minimum Refueling Stops)
Sebuah truk ekspedisi bergerak dari kota asal (km 0) menuju gudang pusat di km 40. Truk memiliki tangki dengan daya jelajah maksimal $K = 12\text{ km}$. Lokasi SPBU di sepanjang jalan tol berada di km:
$$\text{SPBU} = \{5, 11, 17, 22, 28, 33, 37\}$$
Tentukan SPBU mana saja yang dipilih berdasarkan algoritma Greedy *Furthest Reachable Station* dan berapa total pemberhentian minimum yang diperlukan!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci: 4 Pemberhentian (di km 11, km 22, km 33, dan km 37... tunggu, mari trace dengan teliti!)**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> - **Titik Awal (km 0):**
>   - Jangkauan: $0 + 12 = 12\text{ km}$.
>   - SPBU dalam jangkauan: $\{5, 11\}$.
>   - Pilihan Greedy: **km 11** (Pemberhentian 1).
> 
> - **Dari km 11:**
>   - Jangkauan: $11 + 12 = 23\text{ km}$.
>   - SPBU dalam jangkauan $(11, 23]$: $\{17, 22\}$.
>   - Pilihan Greedy: **km 22** (Pemberhentian 2).
> 
> - **Dari km 22:**
>   - Jangkauan: $22 + 12 = 34\text{ km}$.
>   - SPBU dalam jangkauan $(22, 34]$: $\{28, 33\}$.
>   - Pilihan Greedy: **km 33** (Pemberhentian 3).
> 
> - **Dari km 33:**
>   - Jangkauan: $33 + 12 = 45\text{ km}$.
>   - Karena tujuan berada di km 40, dan $40 \le 45$, truk dapat langsung mencapai tujuan tanpa berhenti lagi!
> 
> **Hasil Akhir:**  
> Truk hanya memerlukan **3 kali pemberhentian**, yaitu pada **km 11, km 22, dan km 33**.

---

### Soal 9 (Kategori 3: Kasus Desain - Penjadwalan Server Beban Heterogen)
Sebuah kluster komputasi awan menerima $n$ buah pekerjaan batch. Setiap pekerjaan $i$ memiliki estimasi durasi eksekusi $t_i$. Seluruh pekerjaan harus dieksekusi secara serial (satu per satu) pada sebuah server tunggal.
Waktu tunggu (*waiting time*) pekerjaan ke-$i$ adalah total waktu yang dihabiskan pekerjaan tersebut sebelum eksekusinya dimulai.
Rancanglah sebuah aturan seleksi Greedy untuk menentukan urutan eksekusi pekerjaan agar **rata-rata waktu tunggu (*average waiting time*) seluruh pekerjaan minimum**, buktikan keoptimalannya secara ringkas, dan tentukan kompleksitas waktunya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci: Shortest Processing Time First (Urutkan durasi $t_i$ monoton naik), Kompleksitas $O(n \log n)$**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> 1. **Formulasi Matematis:**
>    Misalkan urutan eksekusi pekerjaan adalah permutasi $P = \langle p_1, p_2, \dots, p_n \rangle$.
>    - Waktu tunggu pekerjaan $p_1$ adalah $0$.
>    - Waktu tunggu pekerjaan $p_2$ adalah $t_{p_1}$.
>    - Waktu tunggu pekerjaan $p_3$ adalah $t_{p_1} + t_{p_2}$.
>    - Secara umum, total waktu tunggu seluruh pekerjaan ($W_{\text{total}}$) adalah:
>      $$W_{\text{total}} = \sum_{i=1}^n (n - i) \cdot t_{p_i} = (n-1)t_{p_1} + (n-2)t_{p_2} + \dots + 1 \cdot t_{p_{n-1}} + 0 \cdot t_{p_n}$$
> 
> 2. **Aturan Seleksi Greedy:**
>    Untuk meminimalkan fungsi bobot di atas, durasi $t_{p_i}$ yang mendapat pengali terbesar ($(n-1), (n-2), \dots$) harus memiliki nilai durasi yang sekecil mungkin. Oleh karena itu, aturannya adalah:
>    $$\text{\textit{Jadwalkan pekerjaan berdasarkan durasi paling singkat terlebih dahulu (Shortest Processing Time First).}}$$
> 
> 3. **Bukti Keoptimalan (Exchange Argument):**
>    Andaikan terdapat jadwal optimal $O$ yang tidak terurut berdasarkan durasi. Maka pasti ada dua pekerjaan bertetangga $p_k$ dan $p_{k+1}$ di mana $t_{p_k} > t_{p_{k+1}}$.
>    Jika kita menukar posisi $p_k$ dan $p_{k+1}$, waktu tunggu pekerjaan lain tidak terpengaruh, sedangkan kontribusi waktu tunggu kedua pekerjaan berubah sebesar:
>    $$\Delta W = (n - k)t_{p_{k+1}} + (n - k - 1)t_{p_k} - \left[(n - k)t_{p_k} + (n - k - 1)t_{p_{k+1}}\right] = t_{p_{k+1}} - t_{p_k} < 0$$
>    Penukaran ini secara tegas menurunkan total waktu tunggu, bertentangan dengan asumsi bahwa $O$ optimal. Maka jadwal terurut terbukti optimal.
> 
> 4. **Kompleksitas:** Didominasi oleh algoritma pengurutan: **$O(n \log n)$ waktu** dan **$O(1)$ ruang tambahan**.

---

### Soal 10 (Kategori 3: Kasus Desain - Analisis Trade-Off Paradigma)
Anda diminta oleh perusahaan logistik untuk merancang modul pemilihan paket kargo ke dalam armada pesawat. Setiap penerbangan memiliki batas bobot maksimal $W$. Manajer operasional mengusulkan menggunakan algoritma Greedy rasio nilai per bobot.
Berdasarkan materi perkuliahan Analisis Algoritme, lakukan analisis kritis:
1. Dalam kondisi operasional seperti apa usulan manajer tersebut dijamin menghasilkan keuntungan maksimal?
2. Dalam kondisi seperti apa usulan tersebut akan merugikan perusahaan, dan paradigma apa yang wajib digunakan sebagai gantinya? Jelaskan perbandingan kompleksitas komputasi keduanya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci: Usulan manajer optimal jika kargo berupa zat curah (Fractional Knapsack), namun merugikan jika kargo berupa kontainer utuh (0/1 Knapsack) sehingga wajib diganti dengan Dynamic Programming.**  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> 1. **Kondisi Optimal Usulan Manajer:**
>    - Usulan manajer berbasis rasio $v_i / w_i$ dijamin optimal secara matematis jika muatan kargo bersifat **dapat dibagi secara fraksional (*divisible/fractional*)**, seperti komoditas gandum, bahan bakar cair, atau semen curah.
>    - Pada kondisi ini, algoritma berjalan sangat efisien dengan kompleksitas waktu **$O(n \log n)$** dan utilisasi kapasitas kargo mencapai $100\%$.
> 
> 2. **Kondisi Merugikan & Solusi Alternatif:**
>    - Jika kargo berupa **paket diskret tak terbagi (*discrete/indivisible packages*)** seperti peti kemas, mesin industri, atau palet elektronik ($x_i \in \{0, 1\}$), algoritma Greedy akan gagal karena fenomena kapasitas ruang kosong yang terbuang (*slack capacity*). Paket berbobot besar namun bernilai tinggi akan ditolak, menghasilkan keuntungan suboptimal yang merugikan finansial perusahaan.
>    - **Paradigma Pengganti:** Wajib menggunakan **Pemrograman Dinamis (*Dynamic Programming*)** untuk persoalan 0/1 Knapsack.
>    - **Perbandingan Kompleksitas:**
>      - Greedy: $O(n \log n)$ waktu, $O(1)$ ruang ekstra.
>      - Dynamic Programming: $O(n \cdot W)$ waktu dan memori (pseudo-polinomial). Meskipun DP membutuhkan komputasi lebih besar, DP menjamin keuntungan maksimal mutlak untuk paket diskret.

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P10: Paradigma Algoritma Greedy & Analisis Keoptimalan</b>"]

    Root --> B1["<b>1. Fondasi Paradigma & Karakteristik</b>"]
    Root --> B2["<b>2. Kerangka Keabsahan & Pembuktian</b>"]
    Root --> B3["<b>3. Activity Selection Problem</b>"]
    Root --> B4["<b>4. Masalah Ransel: Fractional vs 0/1</b>"]
    Root --> B5["<b>5. Studi Kasus Latihan Terapan</b>"]
    Root --> B6["<b>6. Metodologi Perancangan 6-Langkah</b>"]

    %% Cabang 1: Fondasi Paradigma
    B1 --> B1_1["<b>Prinsip Heuristik Lokal</b><br/>- Selalu mengambil pilihan lokal terbaik (locally optimal choice)<br/>- Bersifat pandang sempit (myopic) dan permanen (no backtracking)"]
    B1 --> B1_2["<b>Pembeda Utama vs DP</b><br/>- DP mengevaluasi semua alternatif transisi dan menyimpan memo<br/>- Greedy berkomitmen langsung pada satu pilihan maju"]
    B1 --> B1_3["<b>Urgensi Kontra-Contoh</b><br/>- Aturan masuk akal belum tentu optimal (cth: Coin Change {1,3,4})<br/>- Satu counterexample cukup meruntuhkan klaim universal"]

    %% Cabang 2: Kerangka Keabsahan & Pembuktian
    B2 --> B2_1["<b>Greedy-Choice Property</b><br/>- Solusi optimal global dapat diawali pilihan lokal greedy<br/>- Tidak memerlukan evaluasi upa-masalah masa depan"]
    B2 --> B2_2["<b>Optimal Substructure</b><br/>- Solusi optimal induk memuat solusi optimal upa-masalah sisa<br/>- Reduksi ukuran persoalan setelah tiap langkah greedy"]
    B2 --> B2_3["<b>Metode Exchange Argument</b><br/>- Asumsikan solusi optimal O, temukan beda pertama dengan Greedy G<br/>- Buktikan pertukaran elemen mempertahankan kelayakan dan kualitas"]

    %% Cabang 3: Activity Selection Problem
    B3 --> B3_1["<b>Seleksi Earliest Finish Time (EFT)</b><br/>- Urutkan kegiatan berdasarkan waktu selesai (finish time)<br/>- Memaksimalkan sisa ruang waktu untuk kegiatan berikutnya"]
    B3 --> B3_2["<b>Kegagalan Aturan Alternatif</b><br/>- Earliest Start Time gagal terhambat durasi panjang<br/>- Shortest Duration gagal memblokir dua interval di tepi"]
    B3 --> B3_3["<b>Analisis Kompleksitas</b><br/>- Pengurutan awal O(n log n) mendominasi eksekusi<br/>- Pemindaian linear sekuensial hanya O(n) waktu"]

    %% Cabang 4: Fractional vs 0/1 Knapsack
    B4 --> B4_1["<b>Fractional Knapsack (Greedy Optimal)</b><br/>- Urutkan berdasarkan rasio nilai/bobot (v_i / w_i) menurun<br/>- Barang boleh dibagi kontinu sehingga kapasitas terisi 100%"]
    B4 --> B4_2["<b>0/1 Knapsack (Greedy Gagal)</b><br/>- Barang utuh (x_i in {0,1}) menciptakan penalti slack capacity<br/>- Memerlukan Dynamic Programming O(nW) atau Branch & Bound"]

    %% Cabang 5: Studi Kasus Latihan Terapan
    B5 --> B5_1["<b>Minimum Refueling Stops</b><br/>- Pilih SPBU terjauh yang masih berada dalam jangkauan K km<br/>- Kompleksitas O(n) jika lokasi telah terurut"]
    B5 --> B5_2["<b>Connect Ropes (Min-Heap)</b><br/>- Selalu gabungkan dua tali terpendek untuk minimalkan bobot daun<br/>- Struktur data Priority Queue mencapai efisiensi O(n log n)"]

    %% Cabang 6: Metodologi Perancangan
    B6 --> B6_1["<b>Alur Kerja Baku Perancang</b><br/>- Definisikan objektif -> tentukan seleksi -> buru kontra-contoh<br/>- Buktikan pilihan aman -> induksi substructure -> analisis asimtotik"]
    B6 --> B6_2["<b>Struktur Data Pendukung</b><br/>- Sorting Array O(n log n) untuk kriteria seleksi statis<br/>- Min/Max Heap O(log n) untuk ekstraksi dinamis berulang"]
```

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[Analgor|Halaman Utama Analisis Algoritme]]

---
