---
title: "Complete Search dan Backtracking"
course: "Analisis Algoritme"
meeting: "K11"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K11 Complete Search dan Backtracking

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K10_Greedy_Algorithm|K10 Greedy Algorithm]] | **Index Matkul:** [[Sesi UTS_Analgor|Analisis Algoritme]] | **Selanjutnya:** [[Analgor/Materi/Pertemuan 12 - Algoritme_Graf_MST_Dijkstra_Floyd_Warshall.pptx|K12 Algoritme Graf (slide)]]

> [!abstract] Ringkasan Eksekutif
> **Complete Search** (pencarian lengkap / *brute force* terstruktur) menjelajahi seluruh ruang kandidat secara sistematis untuk menjamin tidak ada solusi yang terlewat. Karena ruang pencarian umumnya tumbuh secara eksponensial ($2^N$, $N!$, atau $K^V$), pendekatan **Backtracking** (runut balik) menyusun solusi secara bertahap pada **pohon ruang status** (*state space tree*) menggunakan pola rekursif ***choose $\to$ explore $\to$ undo*** secara *Depth-First Search* (DFS). Ketika suatu solusi parsial sudah melanggar batasan (*constraint*) atau tidak mungkin menghasilkan nilai yang lebih baik daripada solusi terbaik sementara (*bounding function* pada *Branch and Bound*), seluruh upapohon (*subtree*) di bawahnya langsung dipangkas (**pruning**). Selama pemangkasan bersifat aman (*soundness of pruning*), algoritme tetap lengkap dan jauh lebih efisien pada kasus praktis untuk menyelesaikan *Subset Sum*, *Labirin*, *Sudoku*, *N-Queens*, *Graph Coloring*, dan *0/1 Knapsack*.

**Sumber materi.** [[Analgor/Materi/Pertemuan 11 - Pengenalan_Complete_Search_dan_Backtracking-ok.pptx|Slide kuliah Pertemuan 11 (Pengenalan Complete Search dan Backtracking)]] (40 slide) dan [[Analgor/Materi/Pertemuan 11 Backtracking.pptx|Slide Backtracking IPB]] (48 slide), dilengkapi terminologi runut balik klasik dari [[Analgor/Soal/Latihan Soal K11 - Backtracking.pdf|Latihan Soal K11 - Backtracking]] serta soal ujian pada [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] dan [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Complete Search & Search Tree|1. Fondasi Complete Search & Search Tree]]
>   - [[#1.1 Empat Jenis Tujuan Pencarian|1.1 Empat Jenis Tujuan Pencarian]]
>   - [[#1.2 Complete Search via Bitmask (Studi Kasus 0/1 Knapsack)|1.2 Complete Search via Bitmask (Studi Kasus 0/1 Knapsack)]]
>   - [[#1.3 Memodelkan Ruang Solusi ke dalam Search Tree|1.3 Memodelkan Ruang Solusi ke dalam Search Tree]]
> - [[#2. Paradigma Backtracking & Penelusuran Labirin/Sudoku|2. Paradigma Backtracking & Penelusuran Labirin/Sudoku]]
>   - [[#2.1 Prinsip Dasar, Pola Choose-Explore-Undo, & Skema Klasik|2.1 Prinsip Dasar, Pola Choose-Explore-Undo, & Skema Klasik]]
>   - [[#2.2 Studi Kasus Labirin (Maze) & Pemodelan Pohon DFS|2.2 Studi Kasus Labirin (Maze) & Pemodelan Pohon DFS]]
>   - [[#2.3 Studi Kasus Sudoku sebagai Constraint Satisfaction|2.3 Studi Kasus Sudoku sebagai Constraint Satisfaction]]
> - [[#3. Subset Sum & Prinsip Pruning yang Aman|3. Subset Sum & Prinsip Pruning yang Aman]]
>   - [[#3.1 Dari Complete Search ke Backtracking + Pruning|3.1 Dari Complete Search ke Backtracking + Pruning]]
>   - [[#3.2 Analisis Subset Sum, Aturan Pruning, & Variasi Output|3.2 Analisis Subset Sum, Aturan Pruning, & Variasi Output]]
> - [[#4. N-Queens Problem & Implementasi Efisien|4. N-Queens Problem & Implementasi Efisien]]
>   - [[#4.1 Representasi State, Pilihan, dan Batasan Konflik|4.1 Representasi State, Pilihan, dan Batasan Konflik]]
>   - [[#4.2 Penelusuran 4-Queens & Mekanisme Backtrack|4.2 Penelusuran 4-Queens & Mekanisme Backtrack]]
>   - [[#4.3 Implementasi O(1) Constraint Check & Versi Klasik Tempat(k, i)|4.3 Implementasi O(1) Constraint Check & Versi Klasik Tempat(k, i)]]
> - [[#5. Graph Coloring & 0/1 Knapsack dengan Bounding Function|5. Graph Coloring & 0/1 Knapsack dengan Bounding Function]]
>   - [[#5.1 Graph Coloring (K-Coloring) & Contoh Pruning|5.1 Graph Coloring (K-Coloring) & Contoh Pruning]]
>   - [[#5.2 Backtracking & Pruning Kelayakan pada 0/1 Knapsack|5.2 Backtracking & Pruning Kelayakan pada 0/1 Knapsack]]
>   - [[#5.3 Bounding Function & Branch and Bound pada 0/1 Knapsack|5.3 Bounding Function & Branch and Bound pada 0/1 Knapsack]]
> - [[#6. Kompleksitas, Soundness of Pruning, & NP-Completeness|6. Kompleksitas, Soundness of Pruning, & NP-Completeness]]
>   - [[#6.1 Ringkasan Desain & Kompleksitas Kasus Terburuk|6.1 Ringkasan Desain & Kompleksitas Kasus Terburuk]]
>   - [[#6.2 Posisi Complete Search/Backtracking terhadap NP-Complete|6.2 Posisi Complete Search/Backtracking terhadap NP-Complete]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fondasi Complete Search & Search Tree

### 1.1 Empat Jenis Tujuan Pencarian

Ketika suatu persoalan tidak memiliki aturan lokal yang aman (sehingga *Greedy* gagal) dan tidak memiliki pengelompokan upa-masalah tumpang tindih yang efisien (atau kita membutuhkan himpunan solusi eksak), kita dapat memodelkan seluruh kemungkinan konfigurasi sebagai **ruang kandidat** (*candidate space*). Pada ruang kandidat yang sama, tujuan algoritme terbagi menjadi empat kategori:

| Kategori Tujuan | Pertanyaan Kunci | Keluaran & Kondisi Berhenti |
|---|---|---|
| **Decision** (Keputusan) | *Apakah ada solusi yang valid?* | Mengembalikan nilai boolean (`True`/`False`); dapat langsung berhenti (*early stopping*) begitu satu solusi ditemukan |
| **Counting** (Pencacahan) | *Berapa banyak solusi valid yang ada?* | Mengembalikan bilangan bulat `count`; wajib menelusuri seluruh cabang yang belum dipangkas |
| **Enumeration** (Enumerasi) | *Apa saja seluruh solusi validnya?* | Mencetak atau mengumpulkan daftar seluruh konfigurasi valid setelah semua cabang relevan diperiksa |
| **Optimization** (Optimasi) | *Mana solusi valid yang terbaik?* | Mengembalikan nilai minimum atau maksimum dari fungsi objektif beserta konfigurasinya |

### 1.2 Complete Search via Bitmask (Studi Kasus 0/1 Knapsack)

**Complete Search** bekerja dengan pola tiga tahap: **Generate $\to$ Evaluate $\to$ Select**. Seluruh kandidat dibangkitkan terlebih dahulu, dievaluasi kelayakan serta nilai objektifnya, lalu dipilih hasil terbaik.

Sebagai motivasi, tinjau persoalan **0/1 Knapsack** berkapasitas $W = 7\text{ kg}$ dengan empat barang: $A(2\text{ kg}, 6)$, $B(3\text{ kg}, 10)$, $C(4\text{ kg}, 12)$, dan $D(5\text{ kg}, 13)$. Setiap barang memiliki dua status: $1$ (diambil) atau $0$ (tidak diambil), sehingga seluruh $2^4 = 16$ subset dapat direpresentasikan dengan **bitmask** $0$ sampai $2^n - 1$:

| Mask (`ABCD`) | Berat (kg) | Nilai | Valid ($\le 7$)? | Mask (`ABCD`) | Berat (kg) | Nilai | Valid ($\le 7$)? |
|:---:|---:|---:|:---:|:---:|---:|---:|:---:|
| `0000` | 0 | 0 | $\checkmark$ | `0001` | 5 | 13 | $\checkmark$ |
| `1000` | 2 | 6 | $\checkmark$ | `1001` | 7 | 19 | $\checkmark$ |
| `0100` | 3 | 10 | $\checkmark$ | `0101` | 8 | 23 | $\times$ |
| `1100` | 5 | 16 | $\checkmark$ | `1101` | 10 | 29 | $\times$ |
| `0010` | 4 | 12 | $\checkmark$ | `0011` | 9 | 25 | $\times$ |
| `1010` | 6 | 18 | $\checkmark$ | `1011` | 11 | 31 | $\times$ |
| **`0110`** | **7** | **22** | **$\checkmark$ (Optimum)** | `0111` | 12 | 35 | $\times$ |
| `1110` | 9 | 28 | $\times$ | `1111` | 14 | 41 | $\times$ |

```python
def knapsack(weights, values, W):
    n = len(weights)
    best_value, best_mask = 0, 0
    for mask in range(1 << n):        # 0 sampai 2^n - 1
        weight = value = 0
        for i in range(n):            # evaluasi tiap bit ke-i
            if mask & (1 << i):
                weight += weights[i]
                value += values[i]
        if weight <= W and value > best_value:
            best_value, best_mask = value, mask
    return best_value, best_mask
```

#### Kompleksitas Complete Search:
Untuk $N$ barang, terdapat $2^N$ subset dan setiap subset memeriksa paling banyak $N$ bit barang:

$$
T(N) = \Theta(N \cdot 2^N)
$$

*Keterangan:*
- $N$: Jumlah barang masukan (kedalaman keputusan).
- $2^N$: Jumlah total subset biner yang dibangkitkan (`1 << n`).
- Untuk $N = 10$ terdapat $1.024$ subset, $N = 20$ mencapai $1.048.576$ subset, dan $N = 30$ melonjak hingga $1.073.741.824$ subset. Complete search menjamin optimum, tetapi cepat menjadi tidak praktis saat $N$ membesar.

### 1.3 Memodelkan Ruang Solusi ke dalam Search Tree

Alih-alih membangkitkan bitmask secara datar, keputusan berurutan dapat dimodelkan sebagai **pohon ruang status** (*state space tree* / *search tree*). Setiap tingkat pohon mewakili satu variabel keputusan, setiap cabang mewakili pilihan nilai (*choices*), dan setiap lintasan dari akar (*root*) ke daun (*leaf*) mewakili satu kandidat solusi lengkap.

![[analgor-p11-search-tree-keputusan-biner-01.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-search-tree-keputusan-biner-01.png`):
- **Struktur Tingkat Pohon:** Simpul akar `Start` bercabang dua pada tingkat barang pertama (`A`): kiri `0` (tidak ambil) dan kanan `1` (ambil). Tingkat kedua (`B`) menggandakan menjadi `00`, `01`, `10`, `11`, dan tingkat ketiga menghasilkan $2^3 = 8$ simpul daun (`000` hingga `111`).
- **Efisiensi Memori:** Catatan penting di bagian bawah diagram menegaskan bahwa *search tree* menggambarkan struktur konseptual keputusan; seluruh $2^N$ simpul **tidak perlu** disimpan sekaligus di memori karena penelusuran *Depth-First Search* (DFS) cukup menyimpan satu lintasan aktif pada tumpukan rekursi (*call stack*) berukuran $O(N)$.
- **Taksonomi Simpul pada Pohon Ruang Status (Terminologi Klasik):**
  - ***Live node* (simpul hidup):** Simpul yang telah dibangkitkan tetapi belum seluruh anaknya dieksplorasi.
  - ***Expand node* (simpul-$E$):** Simpul hidup yang saat ini sedang diperluas (dibangkitkan anak-anaknya).
  - ***Dead node* (simpul mati):** Simpul yang tidak akan diperluas lagi, baik karena sudah mencapai daun, seluruh anaknya sudah selesai dievaluasi, maupun karena dibuang/dipangkas oleh fungsi pembatas (*bounding function*).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Paradigma Backtracking & Penelusuran Labirin/Sudoku|Selanjutnya: 2. Paradigma Backtracking & Penelusuran Labirin/Sudoku]]

---

## 2. Paradigma Backtracking & Penelusuran Labirin/Sudoku

### 2.1 Prinsip Dasar, Pola Choose-Explore-Undo, & Skema Klasik

**Backtracking** (runut balik — istilah yang diperkenalkan oleh **D. H. Lehmer** dan diformalkan algoritmanya oleh **R. J. Walker** pada era 1950-an–1960) adalah versi lebih cepat dari *brute force* yang menelusuri pohon ruang status secara **Depth-First Search (DFS)** sambil memangkas simpul atau subpohon yang pasti tidak mengarah ke solusi valid.

Kapan *Backtracking* tepat diterapkan?
> *"Ketika dihadapkan pada serangkaian keputusan di antara banyak pilihan, namun kita **tidak memiliki informasi yang cukup** untuk menentukan pilihan mana yang tepat di awal; setiap keputusan membuka rangkaian pilihan baru, dan beberapa rangkaian mengarah pada solusi."*

Pola rekursif modernnya selalu mengikuti tiga fase inti (**Choose $\to$ Explore $\to$ Undo**):

```python
def search(state):
    if complete(state):
        process_solution(state)
        return
    for choice in available_choices(state):
        apply(choice, state)     # 1. Choose (ubah state)
        search(state)            # 2. Explore (rekursi DFS)
        undo(choice, state)      # 3. Undo (pulihkan state semula)
```

> [!note] Kapan `undo` dibutuhkan?
> Langkah `undo` (mengembalikan keadaan ke posisi sebelum cabang dicoba) **wajib** dilakukan apabila struktur data `state` dimodifikasi secara bersama (*mutable/in-place*, seperti array `chosen`, `pos`, atau papan matriks). Jika setiap pemanggilan rekursif menerima salinan `state` baru, `undo` terjadi secara otomatis saat kembali dari fungsi.

#### Skema Umum `solve(Node n)` (Sering Diujikan pada UAS):

```text
boolean solve(Node n) {
    if n is a leaf node {
        if the leaf is a goal node, return true    // (a)
        else return false
    } else {
        for each child c of n {
            if solve(c) succeeds, return true      // (b)
        }
        return false
    }
}
```

- **Instruksi `(a)`:** Ketika pencarian mencapai simpul daun (*base case*), instruksi ini memeriksa apakah simpul daun tersebut merupakan simpul tujuan (*goal node*) / solusi yang dicari; jika ya, kembalikan `true`.
- **Instruksi `(b)`:** Pada simpul internal, lakukan pemanggilan **rekursif** `solve(c)` untuk menelusuri setiap anak `c` hingga ditemukan satu lintasan menuju solusi; jika salah satu anak mengembalikan `true`, teruskan `true` ke pemanggil di atasnya (*early stopping*). Jika seluruh anak gagal (`false`), simpul `n` mengembalikan `false` sehingga algoritme melakukan *backtrack* ke induk `n`.

#### Terminologi Klasik Skema Runut Balik (R. J. Walker):
Dalam buku teks klasik Indonesia (yang diujikan pada bank soal K11), vektor solusi $X = (x_1, x_2, \dots, x_n)$ dibangun menggunakan dua fungsi utama:
1. **Fungsi pembangkit nilai $T(k)$:** Menghasilkan himpunan nilai kandidat yang mungkin untuk komponen $x_k$ pada tingkat ke-$k$ setelah $(x_1, \dots, x_{k-1})$ ditetapkan.
2. **Fungsi pembatas (*bounding function*) $B_k(x_1, x_2, \dots, x_k)$:** Mengembalikan nilai `true` apabila solusi parsial $(x_1, \dots, x_k)$ masih memenuhi kendala dan berpeluang menuju solusi valid, atau `false` jika melanggar kendala sehingga lintasan langsung **dibuang** (*pruning*).
3. **Skema Rekursif (`RunutBalikR(k)`) vs. Iteratif (`RunutBalikI(n)`):** Pada versi rekursif, jika $B(x_1,\dots,x_k)$ bernilai `false`, rekursi ke $k+1$ tidak dilakukan (lintasan dibuang) dan loop langsung beralih ke kandidat $x_k$ berikutnya. Pada versi iteratif tanpa tumpukan rekursi, indeks tingkat $k$ dinaikkan (`k = k + 1`) saat maju dan **dikurangi** (`k = k - 1`, mundur/backtrack) ketika seluruh kandidat $x_k$ dari $T(k)$ telah habis diuji.

```mermaid
flowchart TD
    A["Mulai pada simpul/tingkat k"] --> B{"Sudah lengkap / leaf node?"}
    B -- Ya --> C{"Memenuhi goal / solusi?"}
    C -- Ya --> D["Laporkan / proses solusi"]
    C -- Tidak --> E["Kembalikan gagal (backtrack)"]
    B -- Tidak --> F["Pilih kandidat berikutnya dari T(k)"]
    F --> G{"Masih ada kandidat?"}
    G -- Tidak --> E
    G -- Ya --> H{"Lulus fungsi pembatas B(x1..xk)?"}
    H -- Tidak --> F
    H -- Ya --> I["Choose: tetapkan x_k"]
    I --> J["Explore: panggil rekursif k + 1"]
    J --> K["Undo: pulihkan state sebelum x_k"]
    K --> F
```

### 2.2 Studi Kasus Labirin (Maze) & Pemodelan Pohon DFS

Persoalan mencari jalan keluar dari sebuah labirin (*maze*) dari titik `start` menuju pintu keluar adalah ilustrasi paling alami dari *backtracking*. Setiap pertigaan atau perempatan di dalam labirin berperan sebagai simpul percabangan pada **search tree**, dan penelusuran dilakukan menggunakan **Depth-First Search (DFS)**.

![[analgor-p11-labirin-search-tree-02.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-labirin-search-tree-02.png`):
- **Pemetaan Peta 2D ke Pohon Pencarian:** Gambar kanan menunjukkan peta labirin dengan persimpangan berlabel `A` sampai `G`, sedangkan gambar kiri menunjukkan representasi pohon pencariannya.
- **Mekanisme Percabangan:** Dari `start`, penjelajah tiba di persimpangan `A` (anak pertama) dengan dua cabang pilihan. Cabang kanan menuju `B`, yang bercabang ke `C` dan `D`. Dari `D` tersedia tiga pilihan (`E`, `F`, dan satu jalan buntu kiri), dan dari `F` bercabang menuju `G`. Representasi **search tree dengan DFS** memungkinkan pencatatan posisi percabangan secara teratur agar tidak tersesat.

![[analgor-p11-backtracking-dead-end-tree-03.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-backtracking-dead-end-tree-03.png`):
- **Alur Maju dan Mundur:** Panah searah ke kanan melambangkan langkah eksplorasi menuju simpul `?` berikutnya, sedangkan panah berbalik arah dari label `dead end` melambangkan proses **backtrack** kembali ke persimpangan terakhir setelah jalur terbukti buntu.
- **Pencapaian Tujuan:** Setelah cabang atas (`dead end`, `dead end`) dan cabang tengah gagal, pencarian kembali ke titik percabangan relevan dan menelusuri cabang bawah hingga menemukan `success!`.

Pada grid labirin 2D dengan 4 arah mata angin (`[north, east, south, west]`), pseudocode algoritme *backtracking* wajib menandai petak yang sedang dilewati agar tidak berputar dalam siklus (*cycle*), lalu menghapus tanda (`Unmark`) saat mundur:

```text
boolean solveMaze(square) {
    if (square is outside) return TRUE          // solusi ditemukan
    if (square is marked) return FALSE          // hindari siklus / sudah dikunjungi
    Mark(square)                                // Choose: tandai jejak aktif
    for each direction in [north, east, south, west] {
        if (direction is not blocked by a wall) {
            next = step(square, direction)
            if (solveMaze(next) == TRUE) return TRUE   // Explore
        }
    }
    Unmark(square)                              // Undo: hapus tanda saat mundur
    return FALSE
}
```

### 2.3 Studi Kasus Sudoku sebagai Constraint Satisfaction

Permainan **Sudoku** berbentuk matriks $9 \times 9$ yang diisi angka $1$ sampai $9$ dengan tiga kendala (*constraints*): setiap baris, setiap kolom, dan setiap kotak $3 \times 3$ (*nonet*) tidak boleh memuat angka yang berulang.

- **Mekanisme Backtracking Sudoku:** Cari kotak kosong berikutnya (misalnya urutan baris demi baris), coba isi dengan angka $d \in \{1, \dots, 9\}$, lalu periksa apakah kendala baris, kolom, dan nonet terpenuhi. Jika pada kotak berikutnya tidak ada angka valid tersisa (**jalan buntu**), algoritme mundur ke kotak sebelumnya (misalnya mengganti angka `8` menjadi `9`), sambil mengingat kandidat angka yang belum dicoba pada tiap kotak.
- **Hubungan Sudoku dengan Graph Coloring:** Sudoku dapat dimodelkan tepat sebagai masalah **Graph Coloring** (*pewarnaan graf* dengan $K = 9$ warna):
  - **Simpul (*vertex*):** Setiap sel/kotak pada papan $9 \times 9$ (total $81$ simpul).
  - **Sisi (*edge*):** Ketetanggaan antarsel yang berada pada baris, kolom, atau blok $3 \times 3$ yang sama.
  - **Warna (*color*):** **Angka** $1$ sampai $9$ yang diisikan ke dalam sel. Dua sel bertetangga tidak boleh memiliki warna (angka) yang sama.

> [!navigasi] Navigasi Subbab
> [[#1. Fondasi Complete Search & Search Tree|Sebelumnya: 1. Fondasi Complete Search & Search Tree]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Subset Sum & Prinsip Pruning yang Aman|Selanjutnya: 3. Subset Sum & Prinsip Pruning yang Aman]]

---

## 3. Subset Sum & Prinsip Pruning yang Aman

### 3.1 Dari Complete Search ke Backtracking + Pruning

Pada *Complete Search*, seluruh $2^N$ daun pohon dibentuk sampai selesai baru diperiksa. Sebaliknya, **Backtracking + Pruning** menguji kelayakan di **simpul internal** (solusi parsial). Jika solusi parsial sudah mustahil menghasilkan jawaban sah, seluruh subpohon di bawahnya tidak perlu ditelusuri.

> [!important] Syarat Mutlak: Soundness of Pruning
> Pemangkasan (*pruning*) hanya sah (*sound*) apabila **tidak ada satu pun solusi valid yang ikut terbuang**. Jika sebuah cabang masih berpeluang melahirkan solusi sah, cabang tersebut tidak boleh dipangkas.

### 3.2 Analisis Subset Sum, Aturan Pruning, & Variasi Output

Diberikan larik bilangan bulat positif $A = [a_0, a_1, \dots, a_{n-1}]$ dan target $T > 0$. Contoh pada slide kuliah: $A = [2, 3, 5, 7]$ dan $T = 10$. Solusi validnya adalah $\{2, 3, 5\}$ dan $\{3, 7\}$.

![[analgor-p11-subset-sum-pruning-tree-04.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-subset-sum-pruning-tree-04.png`):
- **Makna Simpul:** Setiap simpul menyimpan total sementara (`sum`) setelah memutuskan untuk mengambil atau melewati elemen ke-$i$. Akar dimulai dengan `sum = 0`.
- **Pencapaian Solusi:** Jalur kiri penuh (`ambil 2` $\to$ `ambil 3` $\to$ `ambil 5`) mencapai `sum = 10` (kotak hijau `Solusi 10`).
- **Pemangkasan (*Pruning*):** Pada cabang `ambil 2` $\to$ `lewati 3` $\to$ `ambil 5`, nilai sementara mencapai `sum = 7`. Jika cabang tersebut mengambil elemen terakhir `7`, jumlahnya menjadi $7 + 7 = 14 > 10$. Karena seluruh elemen sisa bernilai **positif**, penjumlahan tidak pernah bisa turun kembali ke $10$, sehingga cabang berjumlah $> 10$ dapat langsung dihentikan.

#### Dua Aturan Pruning Aman pada Subset Sum ($A_i > 0$):
Misalkan `total` adalah jumlah elemen yang sudah dipilih sampai indeks $i$, dan `rem_sum` adalah jumlah seluruh elemen tersisa $\sum_{j=i}^{n-1} A[j]$:

1. **Aturan 1 (Batas Atas — *Upper Bound*):** Jika $\text{total} > T$, hentikan cabang. *Alasan aman:* Semua elemen sisa positif ($\ge 0$), sehingga total akhir pasti tetap $> T$. *(Peringatan: jika masukan mengizinkan bilangan negatif, aturan ini **tidak aman** karena elemen negatif di sisa larik dapat menurunkan jumlah kembali ke $T$!)*
2. **Aturan 2 (Batas Bawah Opsional — *Lower Bound*):** Jika $\text{total} + \text{rem\_sum} < T$, hentikan cabang. *Alasan aman:* Meskipun seluruh elemen sisa diambil semua, total maksimum tetap kurang dari $T$.

```python
def find_subsets(A, target):
    chosen = []
    def dfs(i, total):
        if total > target:          # pruning aman (asumsi semua A[j] > 0)
            return
        if i == len(A):
            if total == target:
                print(chosen.copy())
            return
        dfs(i + 1, total)           # cabang 1: tidak ambil A[i]
        chosen.append(A[i])         # choose A[i]
        dfs(i + 1, total + A[i])    # cabang 2: ambil A[i]
        chosen.pop()                # undo A[i]
    dfs(0, 0)
```

#### Mengubah Tujuan Pencarian pada Search Tree yang Sama:
Dengan struktur *search tree* yang identik, kita cukup mengubah *base case* dan mekanisme penghentiannya:
- **Enumeration:** Seperti kode di atas, cetak `chosen.copy()` saat `i == len(A)` dan `total == target`, lalu lanjutkan seluruh cabang relevan.
- **Counting:** Kembalikan `1` jika `total == target` (dan `0` jika tidak), lalu jumlahkan hasil kedua cabang: `return dfs(i + 1, total) + dfs(i + 1, total + A[i])`.
- **Decision (dengan *early stopping*):** Kembalikan boolean `True` segera saat `total == target` (bahkan bisa lebih awal sebelum `i == len(A)` bila seluruh sisa boleh dilewati), dan hentikan cabang kedua bila cabang pertama sudah mengembalikan `True`.
- **Kompleksitas Worst-Case:** Meskipun *pruning* sangat mempercepat eksekusi pada banyak kasus, secara teoretis skenario terburuk tetap eksponensial, yakni $O(2^N)$ pemanggilan (atau $O(N \cdot 2^N)$ jika menyalin subset).

> [!navigasi] Navigasi Subbab
> [[#2. Paradigma Backtracking & Penelusuran Labirin/Sudoku|Sebelumnya: 2. Paradigma Backtracking & Labirin/Sudoku]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. N-Queens Problem & Implementasi Efisien|Selanjutnya: 4. N-Queens Problem & Implementasi Efisien]]

---

## 4. N-Queens Problem & Implementasi Efisien

### 4.1 Representasi State, Pilihan, dan Batasan Konflik

Pada persoalan **N-Queens**, kita diminta menempatkan $N$ buah ratu pada papan catur $N \times N$ sehingga tidak ada dua ratu yang saling menyerang pada **baris**, **kolom**, maupun **kedua diagonal** (diagonal utama $\searrow$ dan diagonal minor $\swarrow$).

![[analgor-p11-4queens-constraints-05.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-4queens-constraints-05.png`):
- **Representasi State (`pos[r]`):** Karena setiap baris wajib tepat memiliki satu ratu, kita tidak perlu menyimpan matriks $N \times N$. Cukup gunakan larik 1 dimensi `pos[r]` yang mencatat nomor kolom tempat ratu pada baris `r` diletakkan. Pada contoh gambar, ratu berada di `(1, 2)` dan `(2, 4)` (indeks 1-based), ditulis `pos = [2, 4]`.
- **Zona Serangan (Lingkaran Merah):** Pada baris ke-3, kolom `2` diserang vertikal oleh ratu `(1, 2)`, kolom `4` diserang vertikal oleh ratu `(2, 4)`, dan kolom `3` diserang diagonal oleh ratu `(2, 4)`. Akibatnya hanya kolom `1` yang aman untuk baris ke-3.
- **Rumus Konflik Matematis:** Dua ratu pada koordinat $(r_1, c_1)$ dan $(r_2, c_2)$ dengan $r_1 \ne r_2$ saling menyerang jika dan hanya jika:

$$
c_1 = c_2 \quad \text{(kolom sama)} \qquad \text{atau} \qquad |r_1 - r_2| = |c_1 - c_2| \quad \text{(diagonal sama)}
$$

*Keterangan:*
- $r_1, r_2$: Indeks baris dari ratu pertama dan kedua.
- $c_1, c_2$: Indeks kolom dari ratu pertama dan kedua.
- Pada diagonal utama ($\searrow$), selisih $r - c$ selalu konstan ($r_1 - c_1 = r_2 - c_2$). Pada diagonal minor ($\swarrow$), jumlah $r + c$ selalu konstan ($r_1 + c_1 = r_2 + c_2$). Keduanya ekuivalen dengan $|r_1 - r_2| = |c_1 - c_2|$.

#### Perbandingan Ukuran Ruang Pencarian N-Queens:
| Strategi Eksplorasi | Ruang Kandidat ($N$ Umum) | Nilai untuk $N = 8$ | Keterangan |
|---|---|---|---|
| **Brute Force 1 (Pilih sembarang $N$ petak dari $N^2$)** | $\binom{N^2}{N}$ | $\binom{64}{8} = 4.426.165.368$ | Mengabaikan kendala 1 ratu per baris |
| **Brute Force 2 (1 ratu per baris, bebas pilih kolom)** | $N^N$ | $8^8 = 16.777.216$ | Menggunakan vektor `pos[r]` |
| **Brute Force 3 (1 ratu per baris & kolom berbeda)** | $N!$ | $8! = 40.320$ | Vektor permutasi kolom |
| **Backtracking + Pruning Kolom & Diagonal** | $\le N!$ (jauh lebih kecil) | Jauh di bawah $40.320$ | Memangkas simpul konflik secara dini |

### 4.2 Penelusuran 4-Queens & Mekanisme Backtrack

Untuk $N = 4$, algoritme mencoba mengisi baris demi baris mulai dari baris 1. Mari amati kapan jalan buntu terjadi dan bagaimana pohon pencarian memangkasnya.

![[analgor-p11-4queens-backtrack-deadend-06.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-4queens-backtrack-deadend-06.png`):
- **Jebakan di Cabang `[1, 3]`:** Ratu baris 1 ditaruh di `(1, 1)` dan ratu baris 2 ditaruh di `(2, 3)`. Keduanya tidak saling menyerang.
- **Jalan Buntu di Baris 3:** Seluruh empat kolom pada baris 3 terkena tanda silang merah: kolom `1` diserang `(1, 1)`, kolom `3` diserang `(2, 3)`, sedangkan kolom `2` dan `4` diserang secara diagonal oleh `(2, 3)`.
- **Aksi Backtrack:** Karena tidak ada kolom valid di baris 3, algoritme mundur ke baris 2, membatalkan (`undo`) penempatan `pos[2] = 3` (mengangkat ratu kedua), lalu mencoba pilihan berikutnya yaitu kolom `4` (`pos = [1, 4]`), yang juga buntu pada baris berikutnya.

![[analgor-p11-4queens-search-tree-pruning-07.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-4queens-search-tree-pruning-07.png`):
- **Pohon Pencarian 2 Tingkat:** Dari akar `[]`, tingkat 1 memiliki 4 cabang kolom `[1], [2], [3], [4]`. Tingkat 2 hanya mempertahankan kandidat yang lolos konflik baris 1 dan 2: `[1,3], [1,4], [2,4], [3,1], [4,1], [4,2]`.
- **Hasil Akhir 4-Queens:** Cabang merah (`[1,3], [1,4], [4,1], [4,2]`) gagal sebelum mencapai baris 4, sedangkan hanya dua cabang hijau (`[2,4]` dan `[3,1]`) yang berhasil dilengkapi hingga 4 ratu, menghasilkan tepat **2 solusi valid**: `pos = [2, 4, 1, 3]` dan `pos = [3, 1, 4, 2]`.

### 4.3 Implementasi O(1) Constraint Check & Versi Klasik Tempat(k, i)

Alih-alih melakukan loop memeriksa seluruh ratu baris $0 \dots r-1$ (yang memakan waktu $O(N)$ per kandidat), kita dapat menggunakan tiga larik penanda boolean (`col`, `d1`, `d2`) sehingga uji keamanan tiap petak $(r, c)$ berlangsung dalam waktu **$O(1)$**:

```python
def nqueens(n):
    pos = [-1] * n
    col = [False] * n
    d1 = [False] * (2 * n - 1)   # diagonal utama: indeks r - c + (n - 1)
    d2 = [False] * (2 * n - 1)   # diagonal minor: indeks r + c

    def dfs(r):
        if r == n:
            print([c + 1 for c in pos])   # konversi ke 1-based [1..n]
            return
        for c in range(n):
            a, b = r - c + n - 1, r + c
            if col[c] or d1[a] or d2[b]:  # pruning O(1)
                continue
            pos[r] = c
            col[c] = d1[a] = d2[b] = True   # choose
            dfs(r + 1)                      # explore
            col[c] = d1[a] = d2[b] = False  # undo penanda konflik
            pos[r] = -1                     # undo posisi ratu

    dfs(0)
```

> [!note] Kaitan dengan Implementasi Klasik (`Tempat(k, i)` & `Nratu_R`)
> Pada formulasi algoritme klasik di latihan soal (misalnya C++/Pascal):
> - Fungsi pembatas `Tempat(k, i)` mengembalikan `true` jika ratu ke-$k$ dapat diletakkan di kolom $i$ tanpa konflik kolom ($x[j] = i$) maupun diagonal ($|x[j] - i| = |j - k|$) terhadap seluruh ratu sebelumnya $j \in \{1, \dots, k-1\}$.
> - Prosedur rekursif `Nratu_R(k)` berhenti dan mencetak/menambah penghitung solusi `sol` ketika `k == N` (atau `k > N` tergantung indeksasi 1-based), menandakan seluruh $N$ ratu telah ditempatkan secara valid. Perbedaan antara versi rekursif (`Nratu_R`) dan iteratif (`Nratu_I`) terletak pada pengelolaan indeks baris `k` dan variabel kandidat kolom `i` secara manual pada loop iteratif.

> [!navigasi] Navigasi Subbab
> [[#3. Subset Sum & Prinsip Pruning yang Aman|Sebelumnya: 3. Subset Sum & Prinsip Pruning yang Aman]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Graph Coloring & 0/1 Knapsack dengan Bounding Function|Selanjutnya: 5. Graph Coloring & 0/1 Knapsack dengan Bounding Function]]

---

## 5. Graph Coloring & 0/1 Knapsack dengan Bounding Function

### 5.1 Graph Coloring (K-Coloring) & Contoh Pruning

Diberikan graf tak berarah $G = (V, E)$ dan $K$ buah warna. Persoalan **Graph Coloring** (*Constraint Satisfaction Problem*) bertujuan mewarnai seluruh simpul $v \in V$ menggunakan warna $c \in \{0, 1, \dots, K-1\}$ sehingga tidak ada dua simpul bertetangga $(u, v) \in E$ yang memiliki warna sama.

- **State:** `color[v] = warna simpul v` (atau `-1` jika belum diwarnai).
- **Choices:** Untuk simpul ke-$v$, coba warna `0, 1, ..., K - 1`.
- **Pruning:** Tolak warna $c$ secara langsung apabila ada tetangga $u \in \text{adj}[v]$ yang sudah memiliki `color[u] == c`.

![[analgor-p11-graph-coloring-pruning-08.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-graph-coloring-pruning-08.png`):
- **Topologi Graf & State Parsial:** Graf memiliki 6 simpul ($A, B, C, D, E, F$) dan tersedia $K = 3$ warna (Merah, Biru, Hijau). Simpul $A$ telah diwarnai Merah dan simpul $B$ telah diwarnai Biru.
- **Evaluasi Simpul $E$:** Karena $E$ bertetangga dengan $A$ dan $B$:
  - Mencoba $E =$ Merah $\to$ konflik dengan $A$ (cabang dipangkas seketika).
  - Mencoba $E =$ Biru $\to$ konflik dengan $B$ (cabang dipangkas seketika).
  - Mencoba $E =$ Hijau $\to$ tidak bentrok dengan tetangga manapun yang sudah diwarnai $\to$ valid, pencarian berlanjut ke simpul berikutnya.
- **Implikasi Efisiensi:** Konflik parsial dapat langsung dideteksi pada tingkat menengah sehingga kita tidak perlu menunggu hingga seluruh $3^6 = 729$ kombinasi lengkap terbentuk.

```python
color = [-1] * n
def dfs(v):
    if v == n:
        print(color.copy())   # atau return True untuk versi decision
        return
    for c in range(k):
        ok = True
        for u in adj[v]:
            if color[u] == c:
                ok = False
                break
        if not ok:
            continue          # prune
        color[v] = c          # choose
        dfs(v + 1)            # explore
        color[v] = -1         # undo
dfs(0)
```

Pada kasus terburuk tanpa pemangkasan yang efektif, jumlah assignment mencapai $K^{|V|}$ (dengan pemeriksaan tetangga sebesar $\deg(v)$ per langkah).

> [!tip] Pola Soal Cerita Penjadwalan / Saluran (Graph Coloring)
> Pada soal cerita (misalnya 5 tim $A, B, C, D, E$ berbagi peralatan olahraga dengan $K = 3$ jadwal/saluran $\{1, 2, 3\}$):
> - Setiap pasangan tim yang **tidak boleh berbagi peralatan bersamaan** langsung dimodelkan sebagai **sisi graf konflik** $(u, v) \in E$, artinya kedua tim tidak boleh mendapat nomor saluran yang sama.
> - Tuliskan terlebih dahulu daftar tetangga konflik `adj[v]` untuk tiap tim agar pengecekan cepat dan tidak terlewat.
> - Lakukan *trace* berurutan $A \to B \to C \to D \to E$ dengan selalu mencoba saluran dari nomor terkecil ($1 \to 2 \to 3$). Bila suatu tim (misalnya $E$) bentrok dengan semua saluran $\{1, 2, 3\}$, algoritme **wajib *backtrack*** ke tim sebelumnya ($D$) untuk mencoba saluran berikutnya, lalu kembali menguji $E$.

### 5.2 Backtracking & Pruning Kelayakan pada 0/1 Knapsack

Pada slide *Pertemuan 11 Backtracking*, persoalan **0/1 Knapsack** diformulasikan secara formal untuk instance $P = (p_1, p_2, \dots, p_n)$, $W = (w_1, w_2, \dots, w_n)$, dan kapasitas maksimum $M$:

$$
\max \sum_{i=1}^{n} p_i x_i \qquad \text{dengan kendala} \qquad \sum_{i=1}^{n} w_i x_i \le M, \qquad x_i \in \{0, 1\}
$$

*Keterangan:*
- $n$: Jumlah barang yang tersedia.
- $p_i, w_i$: Keuntungan (*profit*) dan bobot (*weight*) barang ke-$i$.
- $M$: Kapasitas bobot maksimum ransel.
- $x_i$: Variabel biner ($1$ jika barang ke-$i$ dipilih, $0$ jika tidak). Vektor $X = (x_1, \dots, x_n)$ disebut **solusi fisibel** (*feasible solution*) bila memenuhi kendala $\sum w_i x_i \le M$.

Dengan **pruning kelayakan sederhana** (*feasibility test* pada simpul internal), bila pada suatu solusi parsial $(x_1, \dots, x_k)$ jumlah bobot saat ini sudah melebihi $M$, seluruh cabang di bawahnya langsung dipangkas.

![[analgor-p11-knapsack-state-space-pruning-09.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-knapsack-state-space-pruning-09.png`):
- **Dataset Contoh:** $n = 5$, kapasitas $M = 26$, bobot $W = [11, 12, 8, 7, 9]$, dan profit $P = [23, 24, 15, 13, 16]$.
- **Penandaan Simpul Merah:** Pada cabang kiri paling luar, `11- - -` sudah menghabiskan bobot $11 + 12 = 23$. Setiap kali mencoba mengambil barang ke-3 ($+8 \to 31 > 26$), barang ke-4 ($+7 \to 30 > 26$), atau barang ke-5 ($+9 \to 32 > 26$), simpul langsung berubah merah (tidak fisibel) dan dipangkas di tempat sebelum mencapai daun.
- **Daun Valid yang Diperiksa:** Cabang `(1,0,1,1,0)` memberi bobot $11 + 8 + 7 = 26 \le 26$ dengan profit maksimum **$51$** (mengalahkan `(1,1,0,0,0)` = $47$, `(1,0,1,0,0)` = $38$, `(1,0,0,1,0)` = $36$, dan `(1,0,0,0,1)` = $39$).

### 5.3 Bounding Function & Branch and Bound pada 0/1 Knapsack

Meskipun pengujian bobot pada simpul internal sudah memangkas cabang yang kelebihan muatan, cabang yang **fisibel** namun berprofit rendah masih tetap ditelusuri sampai ke daun. Untuk memangkas cabang yang kalah potensial sebelum mencapai daun, digunakan **Bounding Function** (*fungsi batas atas*) — teknik ini dikenal sebagai **Branch and Bound**:

1. Misalkan sebuah simpul pada pohon ruang status mewakili solusi parsial $X = (x_1, \dots, x_l, -, \dots, -)$ dengan $0 \le l \le n$.
2. Definisikan $C(X)$ sebagai profit maksimum sejati dari seluruh solusi fisibel 0/1 yang merupakan turunan simpul $X$.
3. Definisikan fungsi batas atas $B(X)$ sedemikian sehingga:
   - Jika $X$ solusi fisibel lengkap, $B(X) = C(X)$.
   - Untuk setiap solusi parsial $X$, selalu berlaku **$B(X) \ge C(X)$**.
4. **Aturan Pemangkasan (*Pruning*)**: Misalkan $\text{OPT\_P}$ adalah profit dari solusi fisibel lengkap terbaik yang sudah ditemukan sejauh ini. Apabila pada suatu simpul berlaku:

$$
B(X) \le \text{OPT\_P}
$$

*Keterangan:*
- $B(X)$: Nilai batas atas (*upper bound*) profit dari subpohon di bawah simpul parsial $X$.
- $\text{OPT\_P}$: Nilai profit optimal sementara yang sudah dikantongi algoritme.
- Karena $C(X) \le B(X) \le \text{OPT\_P}$, **tidak mungkin ada satu pun turunan $X$ yang menghasilkan profit lebih besar daripada $\text{OPT\_P}$**, sehingga seluruh subpohon di bawah $X$ dapat langsung dibuang!

Pada 0/1 Knapsack, cara standar menghitung $B(X)$ adalah menjumlahkan:
- Profit pasti dari barang $1 \dots l$ yang sudah ditetapkan ($\text{Curr\_P}$), **ditambah**
- Profit maksimum dari barang tersisa $l+1 \dots n$ menggunakan sisa kapasitas $(M - \text{Curr\_W})$ yang dihitung dengan **Fractional Knapsack (Greedy)** setelah barang diurutkan menurut rasio $p_i / w_i$ menurun! (Karena relaksasi fraksional selalu memberi hasil $\ge$ versi 0/1, maka dijamin $B(X) \ge C(X)$.)

![[analgor-p11-knapsack-branch-and-bound-10.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p11-knapsack-branch-and-bound-10.png`):
- **Legenda Warna Simpul:**
  - **Biru Muda:** Simpul solusi parsial aktif.
  - **Hijau:** Solusi fisibel lengkap terbaik saat ini (`OPT_P`).
  - **Merah:** Cabang dipangkas karena **tidak fisibel** ($\text{Curr\_W} > M$).
  - **Ungu:** Cabang dipangkas oleh *bounding function* karena **profit tidak mungkin naik** ($B(X) \le \text{OPT\_P}$).
- **Jejak Perhitungan Bound pada Data $W=[11,12,8,7,9], P=[23,24,15,13,16], M=26$:**
  - Rasio $p_i / w_i$ sudah terurut menurun: $23/11 \approx 2{,}09$, $24/12 = 2{,}00$, $15/8 = 1{,}875$, $13/7 \approx 1{,}86$, $16/9 \approx 1{,}78$.
  - Pada akar $X = (-,-,-,-,-)$, ambil item 1 ($11$), item 2 ($12$), dan fraksi $3/8$ dari item 3 $\to B = 23 + 24 + \frac{3}{8}(15) = 52{,}625$.
  - Penelusuran DFS ke kiri pertama kali mencapai daun hijau $X = (1,1,0,0,0)$ dengan $\text{OPT\_P} = 47$ (berbagai cabang yang mengambil item 3/4/5 merah karena melebihi $26$).
  - Selanjutnya pada cabang $X = (1,0,1,1,0)$ (bobot $11 + 8 + 7 = 26$), ditemukan daun hijau kedua dengan **$\text{OPT\_P} = 51$**.
  - Sekarang, ketika algoritme meninjau simpul kanan akar $X = (0,-,-,-,-)$ (meninggalkan item 1): sisa kapasitas $26$ diisi item 2 ($12$), item 3 ($8$), dan fraksi $6/7$ item 4 $\to B = 24 + 15 + \frac{6}{7}(13) \approx 50{,}14 < 51 = \text{OPT\_P}$! Seluruh subpohon kanan langsung dipangkas (simpul ungu) tanpa perlu memeriksa $16$ kombinasi di bawahnya!

> [!navigasi] Navigasi Subbab
> [[#4. N-Queens Problem & Implementasi Efisien|Sebelumnya: 4. N-Queens Problem & Implementasi Efisien]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#6. Kompleksitas, Soundness of Pruning, & NP-Completeness|Selanjutnya: 6. Kompleksitas, Soundness of Pruning, & NP-Completeness]]

---

## 6. Kompleksitas, Soundness of Pruning, & NP-Completeness

### 6.1 Ringkasan Desain & Kompleksitas Kasus Terburuk

Setiap rancangan *Complete Search* atau *Backtracking* wajib mendefinisikan lima komponen kunci: **State** (apa yang sudah dipilih), **Choices** (pilihan langkah berikut), **Constraint** (syarat sah langkah), **Pruning** (cabang mana yang pasti bisa dibuang dengan aman), dan **Output** (decision, counting, enumeration, atau optimization).

| Masalah | Ruang Kandidat (*Worst-Case*) | Kondisi Pruning Utama | Keterangan Efisiensi |
|---|---|---|---|
| **0/1 Knapsack** | $2^N$ subset; $O(N \cdot 2^N)$ naif | Batas bobot ($\text{Curr\_W} > M$) & *Bounding Function* $B(X) \le \text{OPT\_P}$ | *Branch & Bound* memangkas cabang non-optimal secara masif |
| **Subset Sum** | $2^N$ subset; $O(2^N)$ atau $O(N \cdot 2^N)$ | $\text{sum} > \text{target}$ (bila $A_i > 0$) dan $\text{sum} + \text{sisa} < \text{target}$ | Tidak berlaku langsung bila ada elemen negatif |
| **N-Queens** | $\le N!$ (kolom unik per baris) | Konflik `col[c]`, diagonal `d1` ($r-c+n-1$), `d2` ($r+c$) | Uji validitas per kandidat $O(1)$ |
| **Graph Coloring** | $K^{\|V\|}$ pewarnaan simpul | Warna sama dengan tetangga yang sudah diwarnai | Konflik parsial memotong cabang dini |

### 6.2 Posisi Complete Search/Backtracking terhadap NP-Complete

- **3-Coloring** (Graph Coloring untuk $K = 3$) dan **Subset Sum** (versi keputusan) adalah contoh klasik persoalan **NP-Complete**, sedangkan **0/1 Knapsack** versi optimasi tergolong **NP-Hard**.
- **N-Queens** standar digunakan pada perkuliahan terutama karena visualisasi *state*, *constraints*, dan *backtracking*-nya sangat intuitif, bukan sebagai contoh masalah NP-Complete.
- **Batas Teoretis Pruning:** *Backtracking* menghasilkan solusi **eksak** (pasti benar/optimal). Meskipun *pruning* membuat kinerja di dunia nyata jauh lebih cepat daripada enumerasi *brute force*, pemangkasan **tidak menghilangkan kompleksitas *worst-case* eksponensial** secara asimtotik ($O(p(n) \cdot 2^n)$ atau $O(q(n) \cdot n!)$). Intinya: *lengkap tidak harus berarti memeriksa setiap kandidat sampai daun*.

> [!navigasi] Navigasi Subbab
> [[#5. Graph Coloring & 0/1 Knapsack dengan Bounding Function|Sebelumnya: 5. Graph Coloring & 0/1 Knapsack dengan Bounding Function]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> **40 soal** mencakup 6 pilihan ganda dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] (nomor 16, 17, 18, 19, 20, dan 21 — opsi keempat pada nomor 20 terpotong pada halaman pindai arsip), 1 esai dari [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]] (nomor 5 mengenai pseudocode `solve(Node n)`), **3 esai simulasi *Graph Coloring Backtracking* (penjadwalan 5 tim & 3 saluran)**, serta 30 pilihan ganda dari [[Analgor/Soal/Latihan Soal K11 - Backtracking.pdf|Latihan Soal K11 - Backtracking]]. Pilihan ganda langsung dikoreksi otomatis, sementara esai menyediakan kolom draf dan rubrik penilaian.

![[Analgor/Soal/K11_Complete_Search_dan_Backtracking_Soal.html]]

> [!tip] Buka di Browser
> [Buka bank soal K11](../Soal/K11_Complete_Search_dan_Backtracking_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#6. Kompleksitas, Soundness of Pruning, & NP-Completeness|Sebelumnya: 6. Kompleksitas, Soundness of Pruning, & NP-Completeness]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K11: Complete Search & Backtracking</b>"]

    Root --> B1["<b>1. Complete Search & Search Tree</b>"]
    Root --> B2["<b>2. Mekanisme Backtracking</b>"]
    Root --> B3["<b>3. Pruning & Kasus Klasik</b>"]
    Root --> B4["<b>4. Branch & Bound + Kompleksitas</b>"]

    B1 --> B1_1["<b>Empat Tujuan Pencarian</b><br/>- Decision (ya/tidak) dan Counting (jumlah)<br/>- Enumeration (semua) dan Optimization (terbaik)<br/>- Bitmask 0..2^N-1 memeriksa semua subset"]
    B1 --> B1_2["<b>Pohon Ruang Status</b><br/>- Akar ke daun wakilkan satu kandidat lengkap<br/>- Live node, Expand node (simpul-E), Dead node<br/>- DFS hanya simpan lintasan aktif di memori O(N)"]

    B2 --> B2_1["<b>Pola Choose - Explore - Undo</b><br/>- Diterapkan saat pilihan banyak tanpa info cukup<br/>- solve(n): cek goal di leaf, rekursi DFS di child<br/>- Wajib undo state mutable saat mundur (dead end)"]
    B2 --> B2_2["<b>Labirin & Sudoku</b><br/>- Labirin: pohon DFS + mark/unmark anti-siklus<br/>- Sudoku: baris, kolom, nonet 3x3 bebas duplikat<br/>- Analogi Graph Coloring: sel=simpul, angka=warna"]

    B3 --> B3_1["<b>Subset Sum & Soundness</b><br/>- Prune sum > target aman jika semua elemen positif<br/>- Soundness: dilarang membuang cabang solusi sah<br/>- Skema Lehmer/Walker: pembangkit T(k) & pembatas B()"]
    B3 --> B3_2["<b>N-Queens & Graph Coloring</b><br/>- N-Queens: konflik kolom & |r1-r2| = |c1-c2| dalam O(1)<br/>- 4-Queens hasilkan 2 solusi: [2,4,1,3] & [3,1,4,2]<br/>- Graph Coloring pangkas warna sama dengan tetangga"]

    B4 --> B4_1["<b>0/1 Knapsack Branch & Bound</b><br/>- Uji bobot internal pangkas cabang tidak fisibel<br/>- Upper bound B(X) pakai relaksasi fractional greedy<br/>- Pangkas cabang bila B(X) <= OPT_P saat ini"]
    B4 --> B4_2["<b>Kompleksitas & NP-Hardness</b><br/>- 3-Coloring & Subset Sum tergolong NP-Complete<br/>- Pruning percepat praktik, worst-case tetap eksponensial<br/>- Orde terburuk: O(p(n) * 2^n) atau O(q(n) * n!)"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
