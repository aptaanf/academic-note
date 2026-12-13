# ⚡ Rangkuman Kilat Analisis Algoritme (Bab 5 – 7)

Catatan intisari cepat, rumus kunci, dan tabel komparasi untuk menghadapi ujian/responsi mata kuliah Analisis Algoritme.

---

## 📑 Daftar Isi
- [Bab 5: Algoritme Rekursif & Teorema Master](#-bab-5-algoritme-rekursif--teorema-master)
  - [5.1 Anatomi Relasi Rekurens](#51-anatomi-relasi-rekurens)
  - [5.2 Tiga Metode Penyelesaian Rekurens](#52-tiga-metode-penyelesaian-rekurens)
  - [5.3 Teorema Master (Master Theorem) — Formula Utama](#53-teorema-master-master-theorem--formula-utama)
  - [5.4 Tabel Contekan Cepat Teorema Master](#54-tabel-contekan-cepat-teorema-master)
  - [5.5 Kapan Teorema Master GAGAL Digunakan?](#55-kapan-teorema-master-gagal-digunakan)
- [Bab 6: Algoritma Pencarian (Searching)](#-bab-6-algoritma-pencarian-searching)
  - [6.1 Matriks Komparasi Algoritme Pencarian](#61-matriks-komparasi-algoritme-pencarian)
  - [6.2 Interpolation Search (Pencarian Berbasis Distribusi)](#62-interpolation-search-pencarian-berbasis-distribusi)
  - [6.3 Exponential Search (Rentang Tak Terbatas / Unbounded)](#63-exponential-search-rentang-tak-terbatas--unbounded)
  - [6.4 Pencarian pada Matriks Dua Dimensi (2D Matrix Search)](#64-pencarian-pada-matriks-dua-dimensi-2d-matrix-search)
  - [6.5 Pemangkatan Cepat (Exponentiation by Squaring)](#65-pemangkatan-cepat-exponentiation-by-squaring)
- [Bab 7: Algoritme Pengurutan (Sorting)](#-bab-7-algoritme-pengurutan-sorting)
  - [7.1 Batas Bawah Teoretis (Decision Tree Theorem)](#71-batas-bawah-teoretis-decision-tree-theorem)
  - [7.2 Matriks Komparasi Komprehensif Algoritme Pengurutan](#72-matriks-komparasi-komprehensif-algoritme-pengurutan)
  - [7.3 Karakteristik Inti Algoritme Komparasi](#73-karakteristik-inti-algoritme-komparasi)
  - [7.4 Bedah Kasus: Quicksort Lomuto vs Hoare](#74-bedah-kasus-quicksort-lomuto-vs-hoare)
  - [7.5 Counting Sort (Paradigma Non-Comparison)](#75-counting-sort-paradigma-non-comparison)
  - [7.6 Realitas Industri: Top-K Selection & Algoritme Hibrida](#76-realitas-industri-top-k-selection--algoritme-hibrida)

---

# 🌲 Bab 5: Algoritme Rekursif & Teorema Master

## 5.1 Anatomi Relasi Rekurens
Bentuk umum Divide-and-Conquer:
$$T(n) = a T\left(\frac{n}{b}\right) + f(n)$$
- $a \ge 1$: Jumlah sub-masalah (*branching factor*).
- $b > 1$: Faktor pembagian ukuran masalah (*sub-problem scale factor*).
- $f(n)$: Biaya komputasi pemecahan (*divide*) dan penggabungan (*combine*) di luar panggilan rekursif.
- $n^{\log_b a}$: Jumlah daun pada pohon rekursi (faktor kritis penentu dominansi).

---

## 5.2 Tiga Metode Penyelesaian Rekurens

1. **Metode Substitusi (Tebak & Buktikan):**
   - Tebak bentuk asimtotiknya (misal $T(n) \le c n \log n$).
   - Buktikan menggunakan Induksi Matematika untuk membuktikan konstanta $c$ dan basis induksi $n_0$.
2. **Metode Pohon Rekursi (Recursion Tree):**
   - Gambar biaya per level $\to$ hitung biaya setiap level.
   - Kedalaman pohon: $h = \log_b n$.
   - Jumlah daun di level terbawah: $a^h = a^{\log_b n} = n^{\log_b a}$.
   - Jumlahkan biaya dari level $0$ hingga daun.
3. **Teorema Master:**
   - Jalan pintas instan untuk relasi berbentuk standar $T(n) = a T(n/b) + f(n)$.

---

## 5.3 Teorema Master (Master Theorem) — Formula Utama

Bandingkan fungsi biaya $f(n)$ terhadap **faktor kritis $n^{\log_b a}$**:

```
           Bandingkan f(n) vs n^(log_b a)
                     |
    +----------------+----------------+
    |                                 |
f(n) < n^(log_b a)               f(n) = n^(log_b a)               f(n) > n^(log_b a)
 (Polinomial lebih kecil)         (Satu kelas / seimbang)          (Polinomial lebih besar)
    |                                 |                                 |
[KASUS 1]                         [KASUS 2]                         [KASUS 3]
Daun mendominasi                  Seimbang tiap level               Akar mendominasi
T(n) = Θ(n^(log_b a))             T(n) = Θ(n^(log_b a) * log n)     T(n) = Θ(f(n))
                                                                    *wajib cek syarat
                                                                     keteraturan (regularity)
```

### Rincian Tiga Kasus:
1. **Kasus 1 (Daun Mendominasi):**
   $$f(n) = \mathcal{O}(n^{\log_b a - \epsilon}) \implies T(n) = \Theta(n^{\log_b a})$$
   *Contoh:* $T(n) = 8T(n/2) + 1000n^2 \implies \log_2 8 = 3 \implies n^3$. Karena $n^2$ kalah polinomial dari $n^3$, maka $T(n) = \Theta(n^3)$.

2. **Kasus 2 (Seimbang di Setiap Level):**
   $$f(n) = \Theta(n^{\log_b a}) \implies T(n) = \Theta(n^{\log_b a} \log n)$$
   *Perluasan Kasus 2 (Extended Case 2):*  
   Jika $f(n) = \Theta(n^{\log_b a} \log^k n)$ dengan $k \ge 0$:
   $$T(n) = \Theta(n^{\log_b a} \log^{k+1} n)$$
   *Contoh:* Merge Sort $T(n) = 2T(n/2) + n \implies \log_2 2 = 1 \implies n^1 = f(n) \implies T(n) = \Theta(n \log n)$.

3. **Kasus 3 (Akar / Non-Rekursif Mendominasi):**
   $$f(n) = \Omega(n^{\log_b a + \epsilon}) \quad \text{dan memenuhi} \quad a f\left(\frac{n}{b}\right) \le c f(n) \quad (c < 1)$$
   $$\implies T(n) = \Theta(f(n))$$
   *Contoh:* $T(n) = 2T(n/2) + n^2 \implies \log_2 2 = 1 \implies n^1$. Karena $n^2$ mendominasi $n^1$, maka $T(n) = \Theta(n^2)$.

---

## 5.4 Tabel Contekan Cepat Teorema Master

| Relasi Rekurens $T(n)$ | $a$ | $b$ | $n^{\log_b a}$ | $f(n)$ | Kasus | Solusi Asimtotik |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| $T(n) = 4T(n/2) + n$ | $4$ | $2$ | $n^2$ | $n$ | Kasus 1 | $\Theta(n^2)$ |
| $T(n) = 4T(n/2) + n^2$ | $4$ | $2$ | $n^2$ | $n^2$ | Kasus 2 | $\Theta(n^2 \log n)$ |
| $T(n) = 4T(n/2) + n^3$ | $4$ | $2$ | $n^2$ | $n^3$ | Kasus 3 | $\Theta(n^3)$ |
| $T(n) = 2T(n/2) + n \log n$ | $2$ | $2$ | $n^1$ | $n \log n$ | Kasus 2 Extended ($k=1$) | $\Theta(n \log^2 n)$ |
| $T(n) = 3T(n/4) + n^2$ | $3$ | $4$ | $n^{0,793}$ | $n^2$ | Kasus 3 | $\Theta(n^2)$ |
| $T(n) = 8T(n/2) + n^2$ | $8$ | $2$ | $n^3$ | $n^2$ | Kasus 1 | $\Theta(n^3)$ |

---

## 5.5 Kapan Teorema Master GAGAL Digunakan?
Teorema Master **TIDAK BISA** diterapkan jika:
1. $a$ bukan konstan (misal $T(n) = n T(n/2) + n$).
2. Pembagian non-konstan (misal $T(n) = T(n - 1) + n \implies$ gunakan deret teleskopik, hasil $\Theta(n^2)$).
3. Perbedaan antara $f(n)$ dan $n^{\log_b a}$ **bukan polinomial** (misal $T(n) = 2T(n/2) + \frac{n}{\log n}$, selisihnya hanya faktor logaritma $\frac{1}{\log n}$, bukan $n^\epsilon$).
4. Gagal syarat keteraturan pada Kasus 3 (misal fungsi berosilasi seperti $f(n) = n(2 - \cos n)$).

---

# 🔍 Bab 6: Algoritma Pencarian (Searching)

## 6.1 Matriks Komparasi Algoritme Pencarian

| Algoritme | Syarat Masukan | Best Case | Average Case | Worst Case | Space | Keterangan Inti |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **Linear Search** | Bebas (Acak / Tidak terurut) | $\mathcal{O}(1)$ | $\Theta(n)$ | $\Theta(n)$ | $\mathcal{O}(1)$ | Memindai sekuensial satu per satu |
| **Binary Search** | **Wajib Terurut** | $\mathcal{O}(1)$ | $\Theta(\log n)$ | $\Theta(\log n)$ | $\mathcal{O}(1)$ | Membagi 2 di indeks tengah $\lfloor (l+r)/2 \rfloor$ |
| **Interpolation Search** | Terurut + **Distribusi Seragam** | $\mathcal{O}(1)$ | $\Theta(\log \log n)$ | $\Theta(n)$ | $\mathcal{O}(1)$ | Estimasi posisi seperti membuka buku telepon |
| **Exponential Search** | Terurut + **Ukuran Tak Terbatas** | $\mathcal{O}(1)$ | $\Theta(\log i)$ | $\Theta(\log i)$ | $\mathcal{O}(1)$ | Melompat eksponensial lalu biner ($i$ = posisi kunci) |
| **Saddleback Search (2D)**| Matriks terurut baris & kolom | $\mathcal{O}(1)$ | $\Theta(N + M)$ | $\Theta(N + M)$ | $\mathcal{O}(1)$ | Melangkah dari sudut kanan-atas matriks |

---

## 6.2 Interpolation Search (Pencarian Berbasis Distribusi)
Memprediksi indeks sasaran (*probe position*) berdasarkan nilai relatif kunci:

$$\text{pos} = \text{low} + \left\lfloor \frac{\text{key} - A[\text{low}]}{A[\text{high}] - A[\text{low}]} \times (\text{high} - \text{low}) \right\rfloor$$

> [!important] ⚠️ Jebakan Kasus Terburuk $\Theta(n)$
> - **Kapan Optimal $\Theta(\log \log n)$?** Jika data terdistribusi secara **seragam (*uniform*)**, misal $[10, 20, 30, 40, \dots, 1000]$.
> - **Kapan Hancur ke $\Theta(n)$?** Jika data terdistribusi **eksponensial / sangat timpang**, misal $[1, 2, 4, 8, 16, 32, \dots, 2^{30}]$. Nilai ekstrem di ujung kanan membuat perkiraan probe selalu meleset hanya 1 indeks per langkah.

---

## 6.3 Exponential Search (Rentang Tak Terbatas / Unbounded)
Digunakan saat panjang array $n$ tidak diketahui di muka (aliran data streaming, file log tak berujung).

1. **Tahap 1 (Eksponensial):** Cari rentang yang memuat kunci dengan melipatgandakan indeks:
   $$i = 1 \to 2 \to 4 \to 8 \to 16 \to \dots \to 2^k \quad \text{hingga } A[i] \ge \text{key}$$
   Langkah yang dibutuhkan: $\mathcal{O}(\log i)$ langkah.
2. **Tahap 2 (Biner):** Jalankan Binary Search pada interval terbatas $[i/2, \min(i, n-1)]$.
   Langkah yang dibutuhkan: $\mathcal{O}(\log i)$ langkah.
3. **Total Kompleksitas:** $\mathcal{O}(\log i)$, di mana $i$ adalah posisi indeks elemen yang dicari.

---

## 6.4 Pencarian pada Matriks Dua Dimensi (2D Matrix Search)

### Kasus A: Matriks Terurut Sebagian (Baris dan Kolom Terurut Mandiri)
- Setiap baris terurut menaik ke kanan, setiap kolom terurut menaik ke bawah.
- **Strategi Saddleback:** Mulai dari **sudut kanan atas** $(0, M-1)$ atau sudut kiri bawah $(N-1, 0)$:
  - Jika elemen saat ini $> \text{key} \implies$ geser ke kiri (eliminasi seluruh kolom).
  - Jika elemen saat ini $< \text{key} \implies$ geser ke bawah (eliminasi seluruh baris).
- **Kompleksitas Waktu:** $\mathbf{\Theta(N + M)}$.

### Kasus B: Matriks Terurut Penuh (Strictly Sorted Matrix)
- Elemen awal baris berikutnya selalu lebih besar dari elemen akhir baris sebelumnya.
- Anggap matriks sebagai larik 1D virtual berukuran $N \times M$.
  - Konversi indeks virtual $k \implies \text{baris} = \lfloor k / M \rfloor, \text{kolom} = k \pmod M$.
- Jalankan Binary Search standar $\implies$ **Kompleksitas Waktu: $\mathbf{\Theta(\log(NM))}$**.

---

## 6.5 Pemangkatan Cepat (Exponentiation by Squaring)
Menghitung $a^n$ dalam waktu logaritmik:

$$a^n = \begin{cases} 
1 & \text{jika } n = 0 \\
(a^2)^{n/2} & \text{jika } n \text{ genap} \\
a \times (a^2)^{(n-1)/2} & \text{jika } n \text{ ganjil}
\end{cases}$$

- Jumlah perkalian: $\approx \lfloor \log_2 n \rfloor$ perkalian kuadrat.
- Kompleksitas waktu: $\mathbf{\Theta(\log n)}$ alih-alih $\Theta(n)$ perkalian linier naif.

---

# 📊 Bab 7: Algoritme Pengurutan (Sorting)

## 7.1 Batas Bawah Teoretis (Decision Tree Theorem)
Setiap algoritme pengurutan berbasis **komparasi (perbandingan elemen)** dapat dimodelkan sebagai pohon keputusan biner (*binary decision tree*).
- $n$ elemen input memiliki $n!$ kemungkinan susunan permutasi $\implies$ pohon wajib memiliki minimal $L = n!$ daun (*leaves*).
- Pohon biner dengan kedalaman $h$ memiliki maksimal $2^h$ daun:
  $$2^h \ge n! \implies h \ge \log_2(n!)$$
- Menggunakan Aproksimasi Stirling ($\ln(n!) \approx n \ln n - n$):
  $$h = \mathbf{\Omega(n \log n)}$$

> [!note] 💡 Implikasi Krusial
> Tidak ada algoritme pengurutan berbasis komparasi yang bisa mengalahkan $\Omega(n \log n)$ pada kasus terburuk! Algoritme yang bisa lebih cepat (seperti Counting Sort $\Theta(n)$) adalah **non-komparasi**.

---

## 7.2 Matriks Komparasi Komprehensif Algoritme Pengurutan

| Algoritme | Desain Paradigma | Best Case | Average Case | Worst Case | Space | In-Place? | Stabil? |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Bubble Sort** | Brute Force / Swap | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\mathcal{O}(1)$ | **Ya** | **Ya** |
| **Insertion Sort** | Inkremental | $\Theta(n)$ | $\Theta(n^2)$ | $\Theta(n^2)$ | $\mathcal{O}(1)$ | **Ya** | **Ya** |
| **Merge Sort** | Divide & Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\mathcal{O}(n)$ | Tidak | **Ya** |
| **Quick Sort (Hoare)** | Divide & Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\mathcal{O}(\log n)$ stack | **Ya** | Tidak |
| **Quick Sort (Lomuto)**| Divide & Conquer | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n^2)$ | $\mathcal{O}(\log n)$ stack | **Ya** | Tidak |
| **Heap Sort** | Selection / Binary Tree | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\Theta(n \log n)$ | $\mathcal{O}(1)$ | **Ya** | Tidak |
| **Counting Sort** | Non-Comparison / Indeks| $\Theta(n + k)$ | $\Theta(n + k)$ | $\Theta(n + k)$ | $\mathcal{O}(n + k)$ | Tidak | **Ya** |

---

## 7.3 Karakteristik Inti Algoritme Komparasi

### 1. Insertion Sort
- **Karakter:** Menyisipkan elemen ke bagian kiri yang sudah terurut (seperti menata kartu remi).
- **Kelebihan:** Best-case $\Theta(n)$ jika data sudah terurut/hampir terurut (hanya 1 perbandingan per elemen, 0 pergeseran). Sangat cepat pada $n \le 32$ berkat faktor konstanta kecil dan *CPU cache locality*.
- **Kelemahan:** Worst-case $\Theta(n^2)$ pada array terbalik (jumlah pergeseran = jumlah inversi $= n(n-1)/2$).

### 2. Merge Sort
- **Karakter:** Membagi array di tengah simetris, urutkan rekursif, lalu gabungkan dengan prosedur `MERGE`.
- **Kelebihan:** Waktu deterministik $\Theta(n \log n)$ di SEMUA kasus (Best, Average, Worst). Bersifat **stabil**.
- **Kelemahan:** Membutuhkan alokasi array buffer tambahan sebesar $\mathcal{O}(n)$ (bukan in-place), berisiko memicu crash *Out-of-Memory* pada dataset besar.

### 3. Quick Sort
- **Karakter:** Memilih pivot, partisi elemen ($< pivot$ di kiri, $> pivot$ di kanan), urutkan rekursif.
- **Kelebihan:** Rata-rata sangat cepat $\Theta(n \log n)$ dan beroperasi secara in-place (hanya butuh $\mathcal{O}(\log n)$ stack rekursi).
- **Kelemahan:** Worst-case merosot ke $\Theta(n^2)$ jika pivot selalu menghasilkan partisi timpang ($0$ dan $n-1$). Tidak stabil.

---

## 7.4 Bedah Kasus: Quicksort Lomuto vs Hoare

| Parameter Pembanding | Skema Partisi Lomuto | Skema Partisi Hoare (Klasik) |
| :--- | :--- | :--- |
| **Posisi Pivot** | Selalu di ujung kanan $A[r]$ | Di posisi tengah $\lfloor (l+r)/2 \rfloor$ |
| **Arah Penunjuk (Pointer)**| Searah (pointer $j$ memindai dari kiri ke kanan) | Berlawanan arah ($i$ dari kiri, $j$ dari kanan bertemu) |
| **Frekuensi Swap** | Boros swap ($\approx n/2$ kali pertukaran) | **Hemat swap** ($\approx n/6$ kali, 3x lebih sedikit) |
| **Rentang Rekursi** | Asimetris: $[l \dots p-1]$ dan $[p+1 \dots r]$ | Simetris: $[l \dots p]$ dan $[p+1 \dots r]$ |
| **Uji Array Identik (`All-Equal`)** | **RUNTUH ke $\Theta(n^2)$** karena `A[j] <= pivot` selalu true | **TETAP OPTIMAL $\Theta(n \log n)$** (operator $<$ dan $>$ berhenti di tengah) |

---

## 7.5 Counting Sort (Paradigma Non-Comparison)

Counting Sort mengasumsikan elemen masukan adalah integer diskret non-negatif dalam rentang $0 \dots k$:

### Tiga Tahap Eksekusi:
1. **Hitung Frekuensi:** Baca $A[1 \dots n] \implies$ isi array kemunculan $C[0 \dots k]$. (Waktu $\Theta(n + k)$).
2. **Prefix-Sum (Akumulasi):** $C[v] = C[v] + C[v-1]$. Nilai $C[v]$ menyatakan banyaknya elemen yang bernilai $\le v$. (Waktu $\Theta(k)$).
3. **Penempatan Stabil ke Output $B$:** Telusuri array input $A$ **secara mundur** (`for i <- n downto 1`):
   $$B[C[A[i]]] = A[i]; \quad C[A[i]] = C[A[i]] - 1$$
   (Waktu $\Theta(n)$).

> [!important] 💡 Mengapa Loop Tahap 3 Wajib Mundur (`downto 1`)?
> Loop mundur menjamin **stabilitas**. Elemen kembar yang muncul lebih belakang di array input akan mendapatkan posisi indeks yang lebih tinggi di array output $B$. Jika dibalik menjadi loop maju (`1 to n`), array tetap terurut tetapi urutan relatif elemen kembar terbalik (menjadi tidak stabil).

- **Kompleksitas Waktu:** $\Theta(n + k) \implies$ menjadi linier murni **$\Theta(n)$** jika $k = \mathcal{O}(n)$.
- **Kompleksitas Ruang:** $\Theta(n + k)$ (bukan in-place).
- **Data Desimal/Pecahan Kontinu:** Gunakan **Bucket Sort** (interval seragam $[0, 1)$) atau **Radix Sort**.

---

## 7.6 Realitas Industri: Top-K Selection & Algoritme Hibrida

### 1. Masalah Top-K Selection (Misal: 1000 Skor Teratas dari 20 Juta Data)
- **Pendekatan Naif (Full Sort):** Urutkan seluruh 20 juta data dengan Merge/Quick Sort $\implies \Theta(n \log n)$ waktu dan $\mathcal{O}(n)$ memori.
- **Pendekatan Industri (Min-Heap Berukuran $K$):**
  1. Buat Min-Heap berkapasitas $K = 1000$.
  2. Masukkan $K$ elemen pertama ke heap ($\mathcal{O}(K)$).
  3. Untuk sisa $n - K$ elemen: jika elemen lebih besar dari root heap, gantikan root lalu `heapify` ($\mathcal{O}(\log K)$).
  4. **Kompleksitas Waktu:** $\mathbf{\mathcal{O}(n \log K)}$.
  5. **Kompleksitas Ruang:** $\mathbf{\mathcal{O}(K)}$ (sangat hemat memori RAM).
  - *Catatan:* Jika $K \approx n$, barulah *Full Sort* menjadi lebih masuk akal.

### 2. Standar Algoritme Hibrida di Bahasa Pemrograman Modern
Bahasa pemrograman industri tidak memakai algoritme teoritis murni, melainkan hibrida adaptif:
- **Timsort (Python `list.sort()`, Java `Arrays.sort()` objek):**
  - Gabungan **Merge Sort + Insertion Sort**.
  - Mencari segmen yang sudah terurut alami (*runs*). Jika sub-array berukuran kecil ($n \le 32$ atau $64$), beralih ke Insertion Sort. Menjamin waktu $\mathcal{O}(n \log n)$ dan stabil.
- **Introsort (C++ `std::sort`):**
  - Gabungan **Quick Sort + Heap Sort + Insertion Sort**.
  - Mengawali dengan Quick Sort.
  - Memantau kedalaman rekursi: jika melebihi batas $2 \lfloor \log_2 n \rfloor$ (terindikasi serangan *worst-case* $\Theta(n^2)$), otomatis beralih ke **Heap Sort** ($\Theta(n \log n)$ garansi mutlak).
  - Jika ukuran partisi mengecil ($n \le 16$), beralih ke **Insertion Sort**.

---

# 🧠 Cheatsheet Super Kilat (Hafalan 1 Menit)

```
[Bab 5: Teorema Master]
T(n) = a T(n/b) + f(n)  ==>  Bandingkan f(n) vs n^(log_b a)
1. f(n) lebih kecil  ==> Θ(n^(log_b a))
2. f(n) sama         ==> Θ(n^(log_b a) * log n)
3. f(n) lebih besar  ==> Θ(f(n))

[Bab 6: Searching]
- Linear Search      : O(n), data acak.
- Binary Search      : O(log n), data wajib terurut.
- Interpolation      : O(log log n) avg, O(n) worst, data terurut + seragam.
- Exponential Search : O(log i), data terurut + ukuran tak terbatas (unbounded).
- 2D Matrix (N x M)  : Saddleback O(N + M) mulai pojok kanan atas.
- a^n                : Exponentiation by squaring O(log n).

[Bab 7: Sorting]
- Batas Bawah        : Decision tree Ω(n log n) untuk comparison sort.
- Insertion Sort     : In-place, Stabil, Best O(n), Worst O(n²), raja data kecil (n <= 32).
- Merge Sort         : Out-of-place O(n), Stabil, konsisten O(n log n) di SEMUA kasus.
- Quick Sort         : In-place O(log n stack), TIDAK stabil, Avg O(n log n), Worst O(n²).
- Lomuto vs Hoare    : Hoare 3x lebih hemat swap, tahan array identik; Lomuto hancur ke O(n²).
- Counting Sort      : Non-comparison, O(n + k), Stabil jika loop penempatan MUNDUR.
- Top-K dari n data  : Pakai Min-Heap ukuran K ==> Waktu O(n log K), Memori O(K).
- Standar Industri   : Timsort (Merge + Insertion), Introsort (Quick + Heap + Insertion).
```
