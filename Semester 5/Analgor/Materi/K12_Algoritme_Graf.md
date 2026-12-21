---
title: "Algoritme Graf: MST, Dijkstra, dan Floyd-Warshall"
course: "Analisis Algoritme"
meeting: "K12"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K12 Algoritme Graf: MST, Dijkstra, dan Floyd–Warshall

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K11_Complete_Search_dan_Backtracking|K11 Complete Search dan Backtracking]] | **Index Matkul:** [[Sesi UTS_Analgor|Analisis Algoritme]] | **Selanjutnya:** [[Analgor/Materi/Pertemuan 13 Kompleksitas-ok.pptx|K13 P, NP, NP-Complete, dan Reduksi Polinomial (slide)]]

> [!abstract] Ringkasan Eksekutif
> Modul ini membahas dua keluarga utama persoalan optimasi pada graf berbobot $G = (V, E)$: **Minimum Spanning Tree (MST)** dan **Shortest Path** (lintasan terpendek). Algoritme **Prim** dan **Kruskal** sama-sama menerapkan paradigma *Greedy* berbasis *cut property* untuk menghubungkan seluruh simpul dengan total bobot sisi minimum tanpa siklus — Prim menumbuhkan satu pohon tunggal simpul demi simpul, sedangkan Kruskal membangun hutan (*forest*) sisi demi sisi menggunakan *Disjoint Set Union* (DSU). Sebaliknya, pencarian jarak terpendek berfokus pada biaya lintasan antar-simpul: **Dijkstra** menyelesaikan *Single-Source Shortest Path* (SSSP) untuk bobot nonnegatif secara *Greedy* melalui operasi **relaxation**, sedangkan **Floyd–Warshall** menyelesaikan *All-Pairs Shortest Path* (APSP) menggunakan **Dynamic Programming** dalam waktu $\Theta(V^3)$ melalui simpul perantara bertahap.

**Sumber materi.** [[Analgor/Materi/Pertemuan 12 - Algoritme_Graf_MST_Dijkstra_Floyd_Warshall.pptx|Slide kuliah Pertemuan 12 (MST, Dijkstra, Floyd–Warshall)]] (30 slide) dan [[Analgor/Materi/Pertemuan 12 algoritme graf.pptx|Slide Algoritme Graf IPB]] (64 slide), disertai rujukan soal dari [[Analgor/Soal/Latihan Soal K12 - Algoritme Graf.pdf|Latihan Soal K12 - Algoritme Graf]] dan [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Graf, Representasi, & Traversal|1. Fondasi Graf, Representasi, & Traversal]]
>   - [[#1.1 Definisi Graf, Terminologi, & Properti Pohon|1.1 Definisi Graf, Terminologi, & Properti Pohon]]
>   - [[#1.2 Representasi Graf: Adjacency List vs. Adjacency Matrix|1.2 Representasi Graf: Adjacency List vs. Adjacency Matrix]]
>   - [[#1.3 Traversal DFS & BFS serta Batasannya pada Graf Berbobot|1.3 Traversal DFS & BFS serta Batasannya pada Graf Berbobot]]
> - [[#2. Spanning Tree & Minimum Spanning Tree (MST)|2. Spanning Tree & Minimum Spanning Tree (MST)]]
>   - [[#2.1 Definisi & Sifat Matematis Spanning Tree|2.1 Definisi & Sifat Matematis Spanning Tree]]
>   - [[#2.2 Perbedaan MST dan Shortest Path Tree|2.2 Perbedaan MST dan Shortest Path Tree]]
> - [[#3. Algoritme Prim & Kruskal untuk MST|3. Algoritme Prim & Kruskal untuk MST]]
>   - [[#3.1 Algoritme Prim (Berbasis Simpul & Cut Property)|3.1 Algoritme Prim (Berbasis Simpul & Cut Property)]]
>   - [[#3.2 Algoritme Kruskal (Berbasis Edge, Forest, & DSU)|3.2 Algoritme Kruskal (Berbasis Edge, Forest, & DSU)]]
>   - [[#3.3 Perbandingan Prim vs. Kruskal|3.3 Perbandingan Prim vs. Kruskal]]
> - [[#4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra|4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra]]
>   - [[#4.1 Konsep Relaxation & Invarian Greedy|4.1 Konsep Relaxation & Invarian Greedy]]
>   - [[#4.2 Penelusuran Dijkstra & Perbandingan MST vs. SPT|4.2 Penelusuran Dijkstra & Perbandingan MST vs. SPT]]
> - [[#5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall|5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall]]
>   - [[#5.1 Formulasi Dynamic Programming (State & Recurrence)|5.1 Formulasi Dynamic Programming (State & Recurrence)]]
>   - [[#5.2 Penelusuran Matriks, Implementasi, & Ringkasan Empat Algoritme|5.2 Penelusuran Matriks, Implementasi, & Ringkasan Empat Algoritme]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fondasi Graf, Representasi, & Traversal

### 1.1 Definisi Graf, Terminologi, & Properti Pohon

Secara formal, sebuah **graf** didefinisikan sebagai pasangan $G = (V, E)$, di mana $V$ adalah himpunan simpul (*vertices/nodes*) dan $E$ adalah himpunan sisi (*edges*) yang menghubungkan pasangan simpul untuk memodelkan relasi berpasangan (*pairwise relations*).

- **Arah Sisi:** *Undirected graph* (graf tak berarah) memiliki sisi simetris $\{u, v\}$, sedangkan *directed graph* / **digraf** memiliki sisi berarah $(u, v)$ dari $u$ ke $v$.
- **Bobot Sisi:** *Weighted graph* (graf berbobot) memberi bobot/biaya $w(u,v)$ pada setiap sisi (menyatakan jarak, biaya kabel, atau latensi); *unweighted graph* tidak memiliki bobot berbeda.
- **Ketetanggaan & Lintasan:** Dua simpul $u$ dan $v$ disebut bertetangga (*adjacent*) jika dihubungkan langsung oleh satu sisi. Suatu *path* (lintasan) $v_1, v_2, \dots, v_N$ memiliki panjang (*path length*) sebanyak $N - 1$ sisi. Jika seluruh $v_i$ berbeda disebut *simple path*, dan jika $v_1 = v_N$ disebut *cycle* (siklus).
- **Derajat pada Digraf:** *Indegree* simpul $v$ adalah jumlah sisi masuk $(w, v) \in E$, dan *outdegree* adalah jumlah sisi keluar $(v, w) \in E$. Simpul ber-*indegree* $0$ disebut *root*.
- **DAG, Tree, dan Forest:**
  - **DAG (*Directed Acyclic Graph*):** Graf berarah yang tidak mengandung siklus.
  - **Tree (Pohon):** Graf tak berarah yang terhubung dan asiklik (tanpa siklus).
  - **Forest (Hutan):** Graf tak berarah yang asiklik namun tidak harus terhubung (masing-masing komponen terhubungnya berupa *tree*).

### 1.2 Representasi Graf: Adjacency List vs. Adjacency Matrix

Pemilihan struktur data untuk merepresentasikan $G=(V,E)$ berpengaruh langsung terhadap kebutuhan ruang memori dan kompleksitas waktu operasi graf.

![[analgor-p12-representasi-list-vs-matrix-01.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-representasi-list-vs-matrix-01.png`):
- **Graf Contoh (Kiri):** Graf tak berarah berbobot dengan 4 simpul $\{A, B, C, D\}$ dan 4 sisi: $A\text{--}B(2)$, $A\text{--}C(5)$, $B\text{--}C(1)$, dan $C\text{--}D(3)$.
- **Adjacency List (Tengah):** Setiap simpul menyimpan daftar pasangan `(tetangga, bobot)`. Simpul $A$ menyimpan `(B,2), (C,5)`, sedangkan $D$ hanya menyimpan `(C,3)`. Karena tiap sisi dicatat dua kali (pada graf tak berarah), konsumsi ruangnya sebanding dengan jumlah simpul dan sisi: $\Theta(|V| + |E|)$.
- **Adjacency Matrix (Kanan):** Matriks $4 \times 4$ menyimpan bobot langsung di sel $[u][v]$, nilai $0$ pada diagonal utama, dan $\infty$ bila tidak ada sisi langsung (misalnya $A\text{--}D$).
- **Implikasi Teknis:**

| Operasi / Aspek | *Adjacency List* | *Adjacency Matrix* |
|---|---|---|
| **Kebutuhan Ruang** | $O(\|V\| + \|E\|)$ — hemat untuk graf jarang (*sparse*) | $O(\|V\|^2)$ — cocok untuk graf padat (*dense*) atau Floyd–Warshall |
| **Cek keberadaan sisi $(u, v)$** | $O(\deg(u))$ | **$O(1)$** (akses indeks langsung `M[u][v]`) |
| **Iterasi seluruh tetangga $v$** | **$O(\deg(v))$** | $O(\|V\|)$ (harus memindai satu baris penuh) |

### 1.3 Traversal DFS & BFS serta Batasannya pada Graf Berbobot

Penjelajahan (*traversal*) dasar menggunakan **DFS (*Depth-First Search*)** berbasis *stack*/rekursi dan **BFS (*Breadth-First Search*)** berbasis *queue* sama-sama berjalan dalam waktu $O(|V| + |E|)$ pada *adjacency list*:
- **DFS** unggul untuk memeriksa keterjangkauan (*reachability*), mendeteksi siklus, dan komponen terhubung.
- **BFS** menelusuri graf lapis demi lapis sehingga selalu menemukan *shortest path* jika **semua sisi berbobot seragam** (misalnya semua berbobot $1$).
- **Batas BFS pada Graf Berbobot:** BFS meminimalkan **jumlah sisi** (*hop count*), **bukan total bobot**. Sebagai contoh, jika sisi $A\text{--}B$ berbobot $4$ dan jalur $A\text{--}C\text{--}B$ berbobot $2 + 1 = 3$, BFS akan memilih $A\text{--}B$ (1 sisi), padahal secara bobot rute $A\text{--}C\text{--}B$ ($3$) lebih murah. Di sinilah kita membutuhkan Dijkstra dan Floyd–Warshall.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Spanning Tree & Minimum Spanning Tree (MST)|Selanjutnya: 2. Spanning Tree & Minimum Spanning Tree (MST)]]

---

## 2. Spanning Tree & Minimum Spanning Tree (MST)

### 2.1 Definisi & Sifat Matematis Spanning Tree

Untuk graf tak berarah $G = (V, E)$, sebuah **spanning tree** adalah upagraf $T = (V, E')$ dengan $E' \subseteq E$ yang mencakup **seluruh simpul** di $V$ dan membentuk sebuah **pohon** (terhubung dan tidak memiliki siklus).

![[analgor-p12-spanning-trees-contoh-02.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-spanning-trees-contoh-02.png`):
- **Graf Segitiga Awal:** Graf $G$ dengan 3 simpul ($A, B, C$) dan 3 sisi memiliki satu siklus segitiga.
- **Tiga Spanning Tree yang Sah:** Dengan menghapus salah satu sisi saja ($A\text{--}C$, $B\text{--}C$, atau $A\text{--}B$), kita memperoleh 3 *spanning tree* yang berbeda, masing-masing beranggotakan tepat $3 - 1 = 2$ sisi yang menghubungkan semua simpul tanpa siklus.

Sifat-sifat matematis penting dari *spanning tree* pada graf terhubung dengan $n = |V|$ simpul dan $e = |E|$ sisi:
1. ***Minimally connected* & *Maximally acyclic*:** Menghapus satu sisi saja dari *spanning tree* akan memutus graf (tidak lagi terhubung), sedangkan menambahkan satu sisi baru saja pasti menciptakan siklus.
2. **Jumlah Sisi Tepat $n - 1$:** Setiap *spanning tree* dari graf dengan $n$ simpul selalu memiliki tepat $|V| - 1$ sisi. Graf tak terhubung tidak memiliki *spanning tree* karena tidak dapat menjangkau seluruh simpul dalam satu pohon.
3. **Banyaknya Sisi yang Dapat Dihapus dari Graf Lengkap:** Dari graf lengkap dengan $e$ sisi dan $n$ simpul, jumlah maksimum sisi yang harus dibuang untuk membentuk satu *spanning tree* adalah $e - (n - 1) = e - n + 1$.
4. **Rumus Cayley (Jumlah Maksimum Spanning Tree):** Sebuah graf lengkap (*complete graph*) $K_n$ dengan $n$ simpul memiliki jumlah *spanning tree* yang berbeda sebanyak:

$$
\tau(K_n) = n^{n - 2}
$$

*Keterangan:*
- $n$: Jumlah simpul pada graf lengkap ($n \ge 2$).
- $\tau(K_n)$: Jumlah total *spanning tree* berlabel yang dapat dibentuk (contoh: untuk $n = 3$ menghasilkan $3^1 = 3$ seperti gambar di atas; untuk $n = 5$ menghasilkan $5^{5-2} = 125$ *spanning tree*).

Pada graf berbobot, **Minimum Spanning Tree (MST)** adalah *spanning tree* yang memiliki **jumlah total bobot sisi paling kecil** di antara seluruh *spanning tree* yang mungkin (aplikasi: pemasangan jaringan kabel telepon/listrik antar-gedung, perpipaan, dan jaringan transportasi).

### 2.2 Perbedaan MST dan Shortest Path Tree

Meskipun sama-sama mengoptimalkan total bobot pada graf berbobot, tujuan **MST** dan **Shortest Path** secara fundamental berbeda.

![[analgor-p12-mst-vs-shortest-path-03.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-mst-vs-shortest-path-03.png`):
- **Graf Segitiga:** $A\text{--}B = 2$, $B\text{--}C = 2$, dan $A\text{--}C = 3$.
- **MST (Sisi Kiri):** Memilih $A\text{--}B$ dan $B\text{--}C$ dengan total biaya jaringan $2 + 2 = 4$ (lebih murah daripada kombinasi mana pun yang menyertakan sisi $3$).
- **Shortest Path $A \to C$ (Sisi Kanan):** Jalur langsung $A \to C$ bernilai $3$, lebih pendek daripada melewati $A \to B \to C$ yang bernilai $4$. Jadi, **MST meminimalkan total bobot seluruh pohon**, sedangkan **Shortest Path meminimalkan jarak antara dua simpul** (atau dari satu sumber ke tiap simpul).

> [!navigasi] Navigasi Subbab
> [[#1. Fondasi Graf, Representasi, & Traversal|Sebelumnya: 1. Fondasi Graf, Representasi, & Traversal]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Algoritme Prim & Kruskal untuk MST|Selanjutnya: 3. Algoritme Prim & Kruskal untuk MST]]

---

## 3. Algoritme Prim & Kruskal untuk MST

Kedua algoritme ini adalah algoritme **Greedy** yang dijamin menghasilkan MST optimal pada graf tak berarah yang terhubung. Kebenarannya dijamin oleh ***Cut Property***: untuk sembarang partisi simpul $(S, V \setminus S)$ (*cut*), sisi dengan bobot minimum yang melintasi batas *cut* tersebut pasti aman untuk dimasukkan ke dalam MST.

### 3.1 Algoritme Prim (Berbasis Simpul & Cut Property)

**Ide Greedy:** Mulai dari sembarang simpul awal $s$, pelihara **satu pohon tunggal** $T$ (*single growing tree*), dan pada setiap langkah tambahkan sisi termurah yang menghubungkan satu simpul di dalam $T$ ke satu simpul di luar $T$ (berbasis *vertex*).

![[analgor-p12-prim-tracing-lengkap-04.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-prim-tracing-lengkap-04.png`):
- **Graf Utama ($V = 6, E = 9$):** Simpul $A\text{--}F$ dengan bobot sisi $A\text{--}B(4), A\text{--}C(2), B\text{--}C(1), B\text{--}D(5), C\text{--}D(8), C\text{--}E(10), D\text{--}E(2), D\text{--}F(4), E\text{--}F(3)$.
- **Jejak Prim dari $A$:**
  1. Dari $\{A\}$, kandidat keluar $A\text{--}C(2)$ dan $A\text{--}B(4) \to$ pilih **$A\text{--}C(2)$**.
  2. Dari $\{A, C\}$, kandidat keluar termurah adalah **$C\text{--}B(1)$**.
  3. Dari $\{A, B, C\}$, sisi $A\text{--}B(4)$ sudah internal (diabaikan), kandidat keluar tersisa $B\text{--}D(5), C\text{--}D(8), C\text{--}E(10) \to$ pilih **$B\text{--}D(5)$**.
  4. Dari $\{A, B, C, D\}$, kandidat keluar termurah adalah **$D\text{--}E(2)$**.
  5. Dari $\{A, B, C, D, E\}$, kandidat keluar termurah adalah **$E\text{--}F(3)$** (mengalahkan $D\text{--}F(4)$).
- **Hasil MST:** Tepat $6 - 1 = 5$ sisi (berwarna hijau) dengan total bobot $2 + 1 + 5 + 2 + 3 = \mathbf{13}$.

```python
def prim(G, s):
    visited = {s}
    MST = []
    # push semua (w, s, v) ke min-heap
    while len(visited) < len(G.V):
        w, u, v = pop_min(heap)
        if v in visited:
            continue
        MST.append((u, v, w))
        visited.add(v)
        for x, wx in G.adj[v]:
            if x not in visited:
                push(heap, (wx, v, x))
    return MST
```

![[analgor-p12-prim-running-time-table-05.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-prim-running-time-table-05.png`):
- **Rumus Waktu Prim:** $T = |V| \cdot T(\text{ExtractMin}) + O(|E|) \cdot T(\text{ModifyKey / DecreaseKey})$.
- **Pengaruh Struktur Data:**
  - **Array / Adjacency Matrix:** `ExtractMin` memindai $O(V)$ elemen, `ModifyKey` $O(1) \implies$ **$O(V^2)$** (optimal untuk graf padat di mana $E \approx V^2$).
  - **Binary Heap + Adjacency List:** Baik `ExtractMin` maupun `DecreaseKey` berbiaya $O(\log V) \implies$ **$O((V + E)\log V) = O(E \log V)$** (untuk graf terhubung di mana $E \ge V - 1$).
  - **Fibonacci Heap:** `DecreaseKey` berbiaya $O(1)$ teramortisasi $\implies$ **$O(V \log V + E)$**.

### 3.2 Algoritme Kruskal (Berbasis Edge, Forest, & DSU)

**Ide Greedy:** Urutkan **seluruh sisi** $E$ berdasarkan bobot menaik, lalu proses satu per satu. Tambahkan sisi $(u, v)$ ke solusi jika $u$ dan $v$ belum berada pada komponen yang sama (artinya **tidak membentuk siklus**). Karena sisi ditambahkan dari mana saja tanpa harus terhubung ke satu simpul awal, solusi parsial Kruskal berbentuk **hutan (*forest*)** yang berangsur-angsur bergabung menjadi satu pohon.

![[analgor-p12-kruskal-tracing-keputusan-06.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-kruskal-tracing-keputusan-06.png`):
- **Urutan Sisi Menaik:** $B\text{--}C(1), A\text{--}C(2), D\text{--}E(2), E\text{--}F(3), A\text{--}B(4), D\text{--}F(4), B\text{--}D(5), C\text{--}D(8), C\text{--}E(10)$.
- **Tabel Keputusan:**
  - Empat sisi pertama ($B\text{--}C, A\text{--}C, D\text{--}E, E\text{--}F$) langsung **diambil** dan membentuk dua komponen terpisah (hutan): $\{A, B, C\}$ dan $\{D, E, F\}$.
  - Sisi ke-5 ($A\text{--}B(4)$) dan ke-6 ($D\text{--}F(4)$) **ditolak (garis putus-putus merah)** karena kedua ujungnya sudah berada di komponen yang sama sehingga akan membentuk siklus.
  - Sisi ke-7 ($B\text{--}D(5)$) menggabungkan kedua komponen menjadi satu pohon lengkap dengan total bobot **13** (identik dengan Prim meski urutan pemilihannya berbeda).

Untuk mendeteksi apakah penambahan sisi membentuk siklus secara cepat, Kruskal menggunakan struktur data **Disjoint Set Union (DSU / Union-Find)**:

```python
def kruskal(V, edges):
    edges.sort(key=lambda e: e[2])      # urutkan berdasarkan bobot w menaik: O(E log E)
    dsu = MakeDSU(V)                    # tiap simpul dalam himpunan terpisah
    MST = []
    for u, v, w in edges:
        if dsu.find(u) != dsu.find(v):  # tidak membentuk cycle
            MST.append((u, v, w))
            dsu.union(u, v)             # gabungkan komponen u dan v
            if len(MST) == len(V) - 1:
                break
    return MST
```

- **Kompleksitas Kruskal:** Pengurutan $|E|$ sisi membutuhkan waktu **$O(E \log E)$**. Karena pada graf sederhana $|E| \le |V|^2$ sehingga $\log |E| \le 2\log |V|$, kompleksitasnya sering pula ditulis sebagai **$O(E \log V)$**. Operasi `find` dan `union` pada DSU (*path compression + union by rank*) hampir konstan per sisi ($O(\alpha(V))$ teramortisasi), sehingga tahap pengurutan menjadi faktor dominan.

### 3.3 Perbandingan Prim vs. Kruskal

| Dimensi Perbandingan | Algoritme Prim | Algoritme Kruskal |
|---|---|---|
| **Objek Solusi Parsial** | Satu **tree** tunggal yang terus bertumbuh dari simpul awal | Sebuah **forest** (kumpulan pohon komponen) yang menyatu menjadi satu tree |
| **Fokus Pilihan Lokal** | Berbasis **simpul** (*vertex-based*): sisi termurah keluar dari *cut* pohon saat ini | Berbasis **sisi** (*edge-based*): sisi termurah global yang tidak membentuk siklus |
| **Struktur Data Utama** | *Min-heap* / *priority queue* (atau array/matriks) | *Sorting* sisi + *Disjoint Set Union (Union-Find)* |
| **Kompleksitas Umum** | $O((V + E)\log V)$ (*heap*) atau $O(V^2)$ (*matrix*) | $O(E \log E) \equiv O(E \log V)$ |
| **Kecocokan Graf** | Sangat baik pada graf padat (*dense*) dengan matriks ($O(V^2)$) | Sangat baik pada graf jarang (*sparse*) atau daftar sisi sudah terurut |

> [!navigasi] Navigasi Subbab
> [[#2. Spanning Tree & Minimum Spanning Tree (MST)|Sebelumnya: 2. Spanning Tree & Minimum Spanning Tree (MST)]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra|Selanjutnya: 4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra]]

---

## 4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra

### 4.1 Konsep Relaxation & Invarian Greedy

Persoalan **Single-Source Shortest Path (SSSP)** bertujuan mencari jarak lintasan terpendek dari **satu simpul sumber $s$** ke setiap simpul lain $v \in V$. Ketika bobot seluruh sisi **nonnegatif** ($w(u, v) \ge 0$), **Algoritme Dijkstra** menyelesaikannya secara **Greedy** dengan mempertahankan estimasi jarak terbaik sementara `d[v]` dan melonggarkannya (**relaxation**) saat ditemukan jalur yang lebih pendek melalui simpul $u$:

$$
d[v] \leftarrow \min\bigl(d[v],\; d[u] + w(u, v)\bigr)
$$

*Keterangan:*
- $d[u], d[v]$: Estimasi jarak terpendek sementara (*tentative distance*) dari simpul sumber $s$ ke simpul $u$ dan $v$.
- $w(u, v)$: Bobot sisi dari simpul $u$ menuju tetangganya $v$ ($w(u, v) \ge 0$).
- Jika $d[u] + w(u, v) < d[v]$, maka rute melewati $u$ lebih pendek sehingga `d[v]` diperbarui (dan pendahulu/parent `p[v]` dicatat sebagai `u`).

![[analgor-p12-dijkstra-relaxation-07.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-dijkstra-relaxation-07.png`):
- **Keadaan Awal:** Jarak ke $u$ sudah bernilai $d[u] = 3$, sedangkan estimasi jarak ke $v$ saat ini adalah $d[v] = 10$. Sisi berarah $(u, v)$ berbobot $w = 4$.
- **Proses Relaksasi:** Memeriksa apakah lewat $u$ lebih murah: $3 + 4 = 7 < 10$. Karena lebih kecil, estimasi `d[v]` diperbaiki dari $10$ menjadi **$7$**.

**Invarian Greedy & Batasan Bobot Negatif:**
Selama seluruh bobot sisi $\ge 0$, setiap kali Dijkstra mengekstrak simpul $u$ dengan jarak sementara `d[u]` terkecil dari *min-heap*, nilai `d[u]` tersebut **dijamin final dan optimal** (karena jalur alternatif mana pun melalui simpul lain yang belum difinalisasi pasti sudah memiliki jarak $\ge d[u]$, dan menambah sisi nonnegatif tidak mungkin memperpendeknya). Sebaliknya, jika terdapat **sisi berbobot negatif** (misalnya $S \to A = 2$, $S \to B = 5$, dan $B \to A = -4$), Dijkstra akan memfinalisasi $A$ dengan jarak $2$ lebih awal lalu gagal memperbaikinya menjadi $5 + (-4) = 1$ melalui $B$.

### 4.2 Penelusuran Dijkstra & Perbandingan MST vs. SPT

```python
def dijkstra(adj, s, n):
    dist = [float('inf')] * n
    dist[s] = 0
    pq = [(0, s)]
    while pq:
        d, u = heapq.heappop(pq)
        if d != dist[u]:         # abaikan entri kedaluwarsa (lazy deletion)
            continue
        for v, w in adj[u]:
            if dist[v] > d + w:  # relaxation
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist
```

![[analgor-p12-dijkstra-tracing-iterasi-08.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-dijkstra-tracing-iterasi-08.png`):
- **Tiga Iterasi Awal dari Sumber $A$:**
  - *Awal:* $d[A] = 0$, lainnya $\infty$.
  - *Finalisasi $A(0)$:* Melakukan relaksasi tetangga $A\text{--}B(4)$ dan $A\text{--}C(2) \implies d[B]=4, d[C]=2$.
  - *Finalisasi $C(2)$ (terkecil):* Melakukan relaksasi tetangga $C$: $d[B]$ diperbaiki lewat $A\text{--}C\text{--}B$ menjadi $2 + 1 = \mathbf{3} < 4$ (kotak hijau di kolom $B$), $d[D] = 2 + 8 = 10$, dan $d[E] = 2 + 10 = 12$.
  - *Finalisasi $B(3)$:* Melakukan relaksasi $B\text{--}D(5) \implies d[D]$ diperbaiki menjadi $3 + 5 = \mathbf{8} < 10$ (kotak hijau di kolom $D$).
- **Hasil Akhir Lengkap:** Urutan finalisasi simpul adalah $A \to C \to B \to D \to E \to F$, dengan jarak akhir $A=0, B=3, C=2, D=8, E=10, F=12$.
- **Kompleksitas Dijkstra:** Dengan *adjacency list* dan *binary min-heap*, waktunya **$O((V + E)\log V)$** (atau $O(V^2)$ jika memakai matriks tanpa heap pada graf padat).

![[analgor-p12-mst-vs-spt-perbandingan-09.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-mst-vs-spt-perbandingan-09.png`):
- **MST (Kiri, Total Bobot = 13):** Memakai sisi $E\text{--}F(3)$ alih-alih $D\text{--}F(4)$ karena $3 < 4$, sehingga jalur $A \to F$ pada pohon MST memakan jarak $2 + 1 + 5 + 2 + 3 = 13$.
- **Shortest-Path Tree dari $A$ (Kanan, Total Bobot = 14):** Memakai sisi $D\text{--}F(4)$ sehingga jarak $A \to F$ lewat $A\text{--}C\text{--}B\text{--}D\text{--}F$ hanya $2 + 1 + 5 + 4 = \mathbf{12}$ (optimal dari $A$), meskipun total seluruh sisi pohonnya $14 > 13$. Ini menegaskan kembali bahwa **pohon lintasan terpendek (SPT) tidak harus sama dengan MST**.

> [!navigasi] Navigasi Subbab
> [[#3. Algoritme Prim & Kruskal untuk MST|Sebelumnya: 3. Algoritme Prim & Kruskal untuk MST]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall|Selanjutnya: 5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall]]

---

## 5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall

### 5.1 Formulasi Dynamic Programming (State & Recurrence)

Apabila kita perlu mengetahui jarak terpendek untuk **setiap pasangan simpul** $(i, j) \in V \times V$ (*All-Pairs Shortest Path* / APSP), alih-alih menjalankan Dijkstra dari setiap simpul (yang juga gagal jika ada bobot negatif), **Algoritme Floyd–Warshall** memodelkannya secara elegan menggunakan **Dynamic Programming** berbasis matriks $V \times V$.

- **Definisi State:** $D^{(k)}[i, j]$ adalah panjang lintasan terpendek dari simpul $i$ ke simpul $j$ yang hanya boleh menggunakan simpul perantara (*intermediate vertices*) dari himpunan $\{1, 2, \dots, k\}$.
- **Kasus Dasar ($k = 0$, tanpa simpul perantara):**

$$
D^{(0)}[i, j] =
\begin{cases}
0, & \text{jika } i = j, \\
w(i, j), & \text{jika ada sisi langsung } (i, j) \in E, \\
\infty, & \text{jika tidak ada sisi langsung } (i, j).
\end{cases}
$$

- **Relasi Transisi ($k = 1, \dots, |V|$):** Untuk setiap pasangan $(i, j)$, bandingkan jalur yang **tidak melewati $k$** melawan jalur yang **melewati $k$** ($i \leadsto k \leadsto j$):

$$
D^{(k)}[i, j] = \min\Bigl(D^{(k-1)}[i, j],\; D^{(k-1)}[i, k] + D^{(k-1)}[k, j]\Bigr)
$$

*Keterangan:*
- $k$: Indeks simpul perantara yang sedang diizinkan pada tahap ke-$k$ ($1 \le k \le |V|$).
- $i, j$: Indeks simpul asal dan simpul tujuan ($1 \le i, j \le |V|$).
- $D^{(k-1)}[i, j]$: Jarak terpendek terbaik sebelum simpul $k$ diizinkan sebagai perantara.
- $D^{(k-1)}[i, k] + D^{(k-1)}[k, j]$: Gabungan jarak terpendek dari $i$ ke $k$ dan dari $k$ ke $j$ memakai simpul perantara $\{1, \dots, k-1\}$.

### 5.2 Penelusuran Matriks, Implementasi, & Ringkasan Empat Algoritme

![[analgor-p12-floyd-warshall-matriks-awal-10.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-floyd-warshall-matriks-awal-10.png`):
- **Graf Berarah Contoh:** Berisi 4 simpul dengan 6 sisi berarah: $A \to B(3)$, $A \to C(10)$, $B \to C(2)$, $B \to D(8)$, $C \to D(1)$, dan $D \to A(4)$. *(Catatan visual: pada gambar graf, label `2` untuk $B \to C$ dan `4` untuk $D \to A$ letaknya berdekatan dengan persilangan panah; nilai pastinya terlihat pada judul serta matriks $D^0$ di sebelah kanan.)*
- **Matriks Awal $D^0$:** Diagonal bernilai $0$, entri tanpa sisi langsung bernilai $\infty$ (misalnya $A \to D = \infty$, $B \to A = \infty$).

![[analgor-p12-floyd-warshall-matriks-akhir-11.png]]

#### Bedah Analitis Ilustrasi Visual (`analgor-p12-floyd-warshall-matriks-akhir-11.png`):
- **Transformasi Tahap demi Tahap (urutan perantara $B \to C \to D \to A$):**
  - Setelah perantara $B$: $A \to C = \min(10, 3+2) = 5$ dan $A \to D = \min(\infty, 3+8) = 11$.
  - Setelah perantara $C$ (matriks kiri): $A \to D$ membaik menjadi $\min(11, 5+1) = 6$, dan $B \to D$ membaik menjadi $\min(8, 2+1) = 3$.
  - Setelah perantara $D$ dan $A$ (matriks **Final** di kanan): seluruh pasangan kini berisi jarak terpendek global, misalnya $B \to A = 7$ melalui lintasan $B \to C \to D \to A$ ($2 + 1 + 4 = 7$). Jika perubahan pada $D[i, j]$ dicatat ke matriks `next` / `predecessor`, lintasan nyatanya dapat direkonstruksi kembali.

```python
def floyd_warshall(dist):
    n = len(dist)
    for k in range(n):              # loop perantara WAJIB di paling luar!
        for i in range(n):
            for j in range(n):
                if dist[i][k] + dist[k][j] < dist[i][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
```

- **Kompleksitas & Syarat Bobot:** Tiga kalang bersarang atas $n = |V|$ menghasilkan kompleksitas waktu **$\Theta(V^3)$** (bila $V$ berlipat $2\times$, jumlah percobaan pembaruan meningkat $2^3 = 8\times$) dan kebutuhan ruang **$\Theta(V^2)$** secara *in-place*. Floyd–Warshall **mengizinkan bobot negatif** selama **tidak ada *negative cycle*** (siklus berjumlah bobot negatif, yang ditandai oleh $D[i, i] < 0$).

#### Ringkasan Perbandingan Empat Algoritme Graf Utama:

| Algoritme | Definisi & Cara Kerja Inti | Persoalan | Paradigma | Syarat / Catatan | Kompleksitas Umum |
|---|---|---|---|---|---|
| **Prim** | Membangun MST dengan menumbuhkan **satu pohon** dari satu simpul awal, lalu berulang kali menambah sisi termurah yang menghubungkan pohon dengan simpul di luar pohon (*cut property*). | *Minimum Spanning Tree* (MST) | **Greedy** | Graf tak berarah terhubung; tumbuh 1 *tree* | $O((V + E)\log V)$ (*heap*) / $O(V^2)$ (*matrix*) |
| **Kruskal** | Membangun MST dengan mengurutkan seluruh sisi dari bobot terkecil, lalu mengambil sisi yang tidak membentuk siklus hingga seluruh simpul terhubung. | *Minimum Spanning Tree* (MST) | **Greedy** | Graf tak berarah; parsial berupa *forest* + DSU | $O(E \log E) \equiv O(E \log V)$ |
| **Dijkstra** | Mencari jarak terpendek dari **satu simpul sumber** ke semua simpul lain dengan selalu memfinalisasi simpul berjarak sementara terkecil lalu melonggarkan (*relaxation*) tetangganya. | *Single-Source Shortest Path* (SSSP) | **Greedy** | Wajib bobot nonnegatif ($w \ge 0$); berbasis *relaxation* | $O((V + E)\log V)$ (*heap*) / $O(V^2)$ (*matrix*) |
| **Floyd–Warshall** | Mencari jarak terpendek untuk **semua pasangan simpul** menggunakan tabel DP $V \times V$ dengan mencoba setiap simpul $k$ sebagai simpul perantara secara bertahap. | *All-Pairs Shortest Path* (APSP) | **Dynamic Programming** | Boleh bobot negatif selama tanpa *negative cycle* | $\Theta(V^3)$ waktu, $\Theta(V^2)$ ruang |

##### Definisi Istilah Kunci pada Tabel:
- **Minimum Spanning Tree (MST):** *Spanning tree* (upagraf berbentuk pohon yang mencakup seluruh simpul $V$ dengan tepat $|V| - 1$ sisi) yang memiliki total bobot sisi paling minimum.
- **Single-Source Shortest Path (SSSP):** Persoalan mencari lintasan dengan total bobot minimum dari **satu** simpul awal ($s$) menuju setiap simpul lainnya di dalam graf.
- **All-Pairs Shortest Path (APSP):** Persoalan mencari lintasan dengan total bobot minimum antara **setiap pasangan** simpul $(i, j) \in V \times V$.
- **Tree & Forest:** *Tree* adalah graf tak berarah yang terhubung dan bebas siklus; *forest* adalah kumpulan beberapa *tree* yang saling lepas (komponen belum menyatu).
- **Disjoint Set Union (DSU / Union-Find):** Struktur data untuk melacak himpunan komponen simpul yang saling lepas dan mendeteksi apakah dua simpul sudah terhubung (mencegah siklus) secara hampir konstan.
- **Relaxation:** Operasi pembaruan estimasi jarak $d[v] \leftarrow \min(d[v],\; d[u] + w(u, v))$ apabila melewati simpul $u$ menghasilkan jalur lebih pendek.
- **Negative Cycle:** Siklus dalam graf berarah/tak berarah yang jumlah seluruh bobot sisinya bernilai negatif ($< 0$), sehingga jarak terpendek tidak terdefinisi karena bisa terus diperkecil tanpa batas.

> [!navigasi] Navigasi Subbab
> [[#4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra|Sebelumnya: 4. Single-Source Shortest Path (SSSP): Algoritme Dijkstra]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> **43 soal** mencakup 7 pilihan ganda dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] (nomor 22, 23, 24, 25, 26, 27, dan 28 — dilengkapi rekonstruksi vektor SVG graf berbobot 8 simpul yang setia pada naskah ujian), **3 esai simulasi Algoritme Dijkstra**, **3 esai simulasi Prim, Kruskal, dan Floyd–Warshall** (masing-masing lengkap dengan gambar graf SVG &amp; gambar pohon MST/SPT pada kunci pembahasan), serta 30 pilihan ganda dari [[Analgor/Soal/Latihan Soal K12 - Algoritme Graf.pdf|Latihan Soal K12 - Algoritme Graf]]. *(Arsip UAS 2022 tidak memuat soal bab Algoritme Graf.)*

![[Analgor/Soal/K12_Algoritme_Graf_Soal.html]]

> [!tip] Buka di Browser
> [Buka bank soal K12](../Soal/K12_Algoritme_Graf_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall|Sebelumnya: 5. All-Pairs Shortest Path (APSP): Algoritme Floyd–Warshall]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K12: Algoritme Graf (MST & Shortest Paths)</b>"]

    Root --> B1["<b>1. Fondasi & Spanning Tree</b>"]
    Root --> B2["<b>2. MST: Prim & Kruskal</b>"]
    Root --> B3["<b>3. SSSP: Dijkstra</b>"]
    Root --> B4["<b>4. APSP: Floyd-Warshall</b>"]

    B1 --> B1_1["<b>Representasi & Traversal</b><br/>- List O(V+E) vs Matrix O(V^2)<br/>- DFS/BFS berjalan O(V+E), BFS hanya untuk bobot sama<br/>- DAG: berarah asiklik; Tree: tak berarah terhubung asiklik"]
    B1 --> B1_2["<b>Properti Spanning Tree</b><br/>- Tepat V-1 sisi, minimally connected, maximally acyclic<br/>- Complete graph K_n punya n^(n-2) spanning tree<br/>- MST (total bobot min) berbeda dari Shortest Path"]

    B2 --> B2_1["<b>Prim (Vertex-Based)</b><br/>- Tumbuhkan satu pohon tunggal dari simpul awal<br/>- Pilih sisi termurah melintasi cut (Cut Property)<br/>- O((V+E) log V) binary heap atau O(V^2) matrix"]
    B2 --> B2_2["<b>Kruskal (Edge-Based)</b><br/>- Urutkan sisi menaik, parsial berupa forest<br/>- Tambah sisi jika tidak membentuk siklus via DSU<br/>- Kompleksitas O(E log E) setara O(E log V)"]

    B3 --> B3_1["<b>Operasi Relaxation</b><br/>- d[v] = min(d[v], d[u] + w(u,v))<br/>- Ekstrak simpul berjarak sementara terkecil dari heap<br/>- Kompleksitas O((V+E) log V) pada adjacency list"]
    B3 --> B3_2["<b>Invarian & Batasan</b><br/>- Greedy aman hanya jika semua bobot >= 0<br/>- Bobot negatif bisa membuat finalisasi dini keliru<br/>- Menghasilkan Shortest-Path Tree (SPT)"]

    B4 --> B4_1["<b>Formulasi DP Tiga Indeks</b><br/>- D^k[i,j] = min(D^(k-1)[i,j], D^(k-1)[i,k] + D^(k-1)[k,j])<br/>- Simpul perantara k dibuka bertahap 1..V di loop terluar<br/>- Boleh bobot negatif selama tanpa negative cycle"]
    B4 --> B4_2["<b>Profil Kompleksitas</b><br/>- Waktu Theta(V^3) dari tiga nested loop<br/>- Ruang Theta(V^2) in-place pada matriks jarak<br/>- Perubahan D[i,j] dapat lacak rekonstruksi jalur"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
