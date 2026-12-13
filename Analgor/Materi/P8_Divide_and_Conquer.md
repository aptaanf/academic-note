---
title: "Divide and Conquer (D&C): Paradigma, Pemasangan Ubin, dan Pasangan Titik Terdekat (Closest Pair)"
course: "Analisis Algoritme"
meeting: "P8"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-10-26
---

# P8: Paradigma Divide and Conquer

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P7_Analisis_Sorting|P7: Analisis Sorting]] | 🏠 **Index Matkul:** [[Analgor|Daftar Materi Analisis Algoritme]] | ➡️ **Selanjutnya:** [[P9_Dynamic_Programming|P9: Dynamic Programming]]

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Definisi dan Paradigma Dasar Divide and Conquer|1. Definisi dan Paradigma Dasar Divide and Conquer]]
>   - [[#1.1 Tiga Langkah Operasional Divide and Conquer|1.1 Tiga Langkah Operasional (Divide, Conquer, Combine)]]
>   - [[#1.2 Karakteristik Persoalan dan Representasi Pohon Rekursi|1.2 Karakteristik Persoalan & Pohon Rekursi]]
>   - [[#1.3 Skema Pseudocode Umum dan Relasi Rekurensi|1.3 Skema Pseudocode & Relasi Rekurensi]]
> - [[#2. Studi Kasus 1: Persoalan Pemasangan Ubin (Tiling Problem / Tromino Tiling)|2. Studi Kasus 1: Pemasangan Ubin (Tromino Tiling)]]
>   - [[#2.1 Formulasi Masalah|2.1 Formulasi Masalah & Pembuktian Matematis]]
>   - [[#2.2 Strategi Penyelesaian Berbasis Divide and Conquer|2.2 Strategi Partisi Kuadran & Kompleksitas]]
> - [[#3. Studi Kasus 2: Pasangan Titik Terdekat (Closest Pair of Points)|3. Studi Kasus 2: Pasangan Titik Terdekat (Closest Pair)]]
>   - [[#3.1 Formulasi Masalah|3.1 Formulasi Masalah Spasial 2-D]]
>   - [[#3.2 Pendekatan Naif (Brute Force)|3.2 Pendekatan Naif (Brute Force $\Theta(n^2)$)]]
>   - [[#3.3 Pendekatan Divide and Conquer|3.3 Pendekatan Divide and Conquer]]
>   - [[#3.4 Optimasi Pemindaian Wilayah Jalur (Strip)|3.4 Optimasi Pemindaian Strip $2d$]]
>   - [[#3.5 Teorema Optimasi Geometris: Maksimal 6 Titik|3.5 Teorema Geometris: Maksimal 6 Titik]]
>   - [[#3.6 Analisis Kompleksitas Asimptotik Algoritma|3.6 Analisis Kompleksitas via Teorema Master]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

Algoritma *Divide and Conquer* (D&C) merupakan salah satu strategi perancangan algoritma fundamental dalam ilmu komputer. Paradigma ini memecahkan masalah berskala besar dengan cara mereduksi ukurannya menjadi upa-masalah (*subproblems*) yang lebih kecil namun memiliki karakteristik yang identik, menyelesaikan upa-masalah tersebut secara independen (umumnya melalui pemanggilan rekursif), lalu menggabungkan solusi parsialnya kembali untuk membentuk solusi persoalan awal secara utuh.

---

## 1. Definisi dan Paradigma Dasar Divide and Conquer

Pendekatan *Divide and Conquer* beroperasi berdasarkan tiga pilar utama yang dieksekusi secara sekuensial pada setiap level rekursi:

```mermaid
flowchart LR
    A["<b>1. DIVIDE</b><br/>Membagi persoalan berukuran $n$ menjadi $r$ upa-masalah berukuran $n/k$"] --> B["<b>2. CONQUER</b><br/>Menyelesaikan upa-masalah secara rekursif (atau langsung jika $n \le n_0$)"]
    B --> C["<b>3. COMBINE</b><br/>Menggabungkan solusi upa-masalah menjadi solusi persoalan semula"]
```

### 1.1 Tiga Langkah Operasional Divide and Conquer
1. **Divide (Membagi):**  
   Membagi persoalan utama berukuran $n$ menjadi dua atau lebih upa-masalah yang memiliki karakteristik dan tipe persoalan yang sama (*the same type*) dengan persoalan asal, namun berukuran lebih kecil ($n/k$). Idealnya, ukuran masing-masing upa-masalah dibuat hampir seimbang untuk menjamin efisiensi asimptotik yang optimal.
2. **Conquer / Solve (Memecahkan):**  
   Menyelesaikan masing-masing upa-masalah secara rekursif. Apabila ukuran upa-masalah sudah mencapai batas dasar (*base case* atau ukuran ambang batas $n \le n_0$), pemecahan masalah dilakukan secara langsung (*direct solve*) tanpa rekursi lebih lanjut.
3. **Combine (Menggabungkan):**  
   Menggabungkan kembali (*merging*) solusi-solusi dari masing-masing upa-masalah menjadi satu kesatuan solusi persoalan asal. Tahap penggabungan ini memegang peranan krusial dan sering kali menjadi penentu utama kompleksitas waktu keseluruhan algoritma.

---

### 1.2 Karakteristik Persoalan dan Representasi Pohon Rekursi

Objek masukan (*input instances*) yang umumnya dipecah dalam metode D&C meliputi:
- **Tabel / Larik (*Array*):** Dibagi menjadi dua atau lebih sub-larik (contoh: *Merge Sort*, *Binary Search*, *Quick Sort*).
- **Matriks:** Dibagi menjadi blok-blok submatriks kuadran (contoh: Algoritma Perkalian Matriks Strassen).
- **Eksponen / Polinomial:** Dibagi pangkatnya secara modular (contoh: *Fast Exponentiation* $a^n = a^{n/2} \times a^{n/2}$).
- **Himpunan Geometris:** Dibagi berdasarkan partisi koordinat ruang (contoh: *Closest Pair of Points*, *Convex Hull*).

Karakteristik penting dari upa-masalah adalah **kesamaan struktur (*self-similarity*)**, sehingga pendekatan ini paling alami diimplementasikan menggunakan skema rekursif.

![[analgor-dnc-skema-alur-01.png]]

> [!NOTE] Analisis Teknis Gambar 1: Hirarki Dekomposisi dan Rekombinasi Divide and Conquer
> - **Alur Penurunan (*Top-Down Partitioning*):** Persoalan awal berlabel $P$ didekomposisi pada level pertama menjadi dua upa-masalah $P_1$ dan $P_2$. Proses pembagian (*Divide*) ini berlanjut secara bertingkat hingga membentuk pohon rekursi lengkap sampai mencapai upa-masalah berukuran elementer ($P_{111}, P_{112}, \dots, P_{222}$).
> - **Titik Balik Kasus Dasar (*Conquer & Solve*):** Pada daun-daun terbawah, masalah diselesaikan secara langsung tanpa rekursi lebih lanjut, menghasilkan solusi-solusi elementer $S(P_{111}), S(P_{112}), \dots, S(P_{222})$.
> - **Alur Penggabungan (*Bottom-Up Aggregation*):** Solusi elementer digabungkan (*Combine*) secara berjenjang ke arah atas: $S(P_{11})$ dan $S(P_{12})$ digabung menjadi $S(P_1)$, demikian pula pada cabang kanan membentuk $S(P_2)$. Pada tahap akhir, $S(P_1)$ dan $S(P_2)$ dikombinasikan menjadi solusi global akhir $S(P)$.

---

### 1.3 Skema Pseudocode Umum dan Relasi Rekurensi

Secara formal, algoritma D&C dapat dinyatakan dalam pseudocode imperatif berikut:

```pascal
procedure DIVIDE_and_CONQUER(input n : integer)
{
  Menyelesaikan masalah berukuran n menggunakan paradigma Divide and Conquer.
  Masukan: n (ukuran masukan masalah)
  Keluaran: solusi dari masalah semula
}
Deklarasi:
  r, k : integer
Algoritma:
  if n <= n0 then
    { Kasus dasar: ukuran masalah sudah cukup kecil untuk diselesaikan langsung }
    SOLVE upa-masalah yang berukuran n ini
  else
    { Bagi masalah menjadi r upa-masalah, masing-masing berukuran n/k }
    for masing-masing dari r upa-masalah do
      DIVIDE_and_CONQUER(n/k)
    endfor
    { Gabungkan solusi upa-masalah menjadi solusi masalah semula }
    COMBINE solusi dari r upa-masalah menjadi solusi masalah semula
  endif
```

#### Persamaan Relasi Rekurensi Umum
Waktu komputasi algoritma D&C diekspresikan dalam relasi rekurensi:

$$T(n) = \begin{cases} c, & n \le n_0 \\ r \cdot T\left(\frac{n}{k}\right) + f(n), & n > n_0 \end{cases}$$

*Keterangan Variabel:*
- $T(n)$ : Total waktu eksekusi untuk menyelesaikan masalah berukuran $n$.
- $c$ : Waktu konstan yang dibutuhkan untuk menyelesaikan kasus dasar ($n \le n_0$) secara langsung.
- $r$ : Banyaknya upa-masalah yang dibangkitkan pada setiap langkah *divide* ($r \ge 1$).
- $k$ : Faktor pembagi ukuran masukan pada setiap upa-masalah ($k > 1$).
- $f(n)$ : Total biaya waktu yang diperlukan untuk melakukan operasi pembagian masukan (*divide*) dan penggabungan solusi (*combine*).

> [!navigasi] Navigasi Subbab
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Studi Kasus 1: Persoalan Pemasangan Ubin (Tiling Problem / Tromino Tiling)|Selanjutnya: 2. Pemasangan Ubin (Tiling)]]

---

## 2. Studi Kasus 1: Persoalan Pemasangan Ubin (Tiling Problem / Tromino Tiling)

Persoalan pemasangan ubin (dikenal juga sebagai *Defective Chessboard Problem* atau *Tromino Tiling*) adalah salah satu contoh klasik penerapan rekursi D&C pada bidang spasial.

### 2.1 Formulasi Masalah
Diberikan sebuah papan catur berukuran $2^k \times 2^k$ petak satuan ($k \ge 1$). Pada papan tersebut terdapat tepat **satu petak cacat / ubin tunggal** berukuran $1 \times 1$ yang posisinya dapat berada di koordinat mana saja. Tersedia ubin berbentuk huruf **L** (disebut *L-tromino*, masing-masing menutupi tepat 3 petak satuan).

Tugas kita adalah memasang ubin-ubin berbentuk L tersebut sehingga **seluruh petak kosong pada papan tertutup sempurna tanpa ada ubin yang saling bertumpuk (tumpang tindih) dan tidak menutupi ubin tunggal $1 \times 1$**.

![[analgor-dnc-tiling-bentuk-ubin-02.png]]

> [!NOTE] Analisis Teknis Gambar 2: Komponen Ubin Masalah Tiling
> - **Ubin Tunggal (Kiri):** Berukuran $1 \times 1$ petak satuan, merepresentasikan petak cacat (*defective cell*) atau kondisi batas awal yang sudah terisi.
> - **Ubin Berbentuk L (Kanan):** Tromino berukuran 3 petak satuan yang terbentuk dari persegi $2 \times 2$ yang dihilangkan salah satu sudutnya. Ubin ini dapat diputar (*rotated*) ke empat orientasi: $\llcorner, \lrcorner, \ulcorner, \urcorner$.

#### Pembuktian Kelayakan Matematis (Divisibility Proof)
Total petak pada papan catur adalah $(2^k)^2 = 2^{2k}$. Karena 1 petak telah ditempati oleh ubin tunggal, sisa petak yang harus ditutupi adalah:

$$\text{Banyak Petak Kosong} = 2^{2k} - 1$$

Melalui induksi matematika, ekspresi $2^{2k} - 1 = 4^k - 1$ selalu habis dibagi oleh $3$ untuk setiap bilangan bulat $k \ge 1$, karena:
$$4 \equiv 1 \pmod{3} \implies 4^k \equiv 1^k \equiv 1 \pmod{3} \implies 4^k - 1 \equiv 0 \pmod{3}$$
Jumlah ubin berbentuk L yang dibutuhkan tepat sebanyak:
$$\text{Jumlah Ubin L} = \frac{2^{2k} - 1}{3}$$

---

### 2.2 Strategi Penyelesaian Berbasis Divide and Conquer

Algoritma D&C menyelesaikan persoalan ini melalui langkah-langkah geometris berikut:

1. **Divide:**  
   Bagi papan $2^k \times 2^k$ menjadi 4 kuadran identik, masing-masing berukuran $2^{k-1} \times 2^{k-1}$:
   - Kuadran Kiri-Atas (*Top-Left*)
   - Kuadran Kanan-Atas (*Top-Right*)
   - Kuadran Kiri-Bawah (*Bottom-Left*)
   - Kuadran Kanan-Bawah (*Bottom-Right*)
2. **Penempatan Ubin L Kunci (The Clever Trick):**  
   - Petak cacat ($1 \times 1$) dipastikan berada di **salah satu dari 4 kuadran** tersebut.
   - Untuk 3 kuadran lainnya yang **tidak memiliki petak cacat**, tempatkan tepat **satu buah ubin berbentuk L di pusat pertemuan keempat kuadran**, sedemikian rupa sehingga masing-masing dari ketiga sudut ubin L tersebut menempati tepat satu sudut petak dari 3 kuadran yang kosong tersebut.
   - *Dampak Cerdas:* Sekarang, **keempat kuadran masing-masing memiliki tepat satu petak yang telah tertutup** (satu kuadran memiliki petak cacat asli, tiga kuadran lainnya memiliki satu petak dari ubin L pusat).
3. **Conquer (Rekursi):**  
   Kondisi tiap-tiap dari 4 kuadran kini identik dengan persoalan semula dengan ukuran yang lebih kecil, yaitu papan $2^{k-1} \times 2^{k-1}$ dengan 1 petak cacat. Panggil algoritma D&C secara rekursif untuk masing-masing kuadran.
4. **Base Case:**  
   Rekursi berhenti ketika ukuran papan mencapai $2^1 \times 2^1 = 2 \times 2$. Pada ukuran ini, papan memiliki 4 petak, di mana 1 petak sudah tertutup (cacat) dan 3 petak sisanya langsung ditutupi oleh tepat satu ubin L.

![[analgor-dnc-tiling-kuadran-langkah-03.png]]

> [!NOTE] Analisis Teknis Gambar 3: Langkah Partisi Spasial dan Rekursi Pemasangan Ubin
> - **Kuadran Kiri Atas (Tahap Awal):** Menampilkan papan kosong berukuran $2^k \times 2^k$.
> - **Kuadran Kanan Atas (Penempatan Cacat):** Satu petak hitam merepresentasikan ubin tunggal $1 \times 1$ pada posisi sembarang.
> - **Kuadran Kiri Bawah (Partisi Level 1):** Papan dibagi 4 menjadi kuadran $2^{k-1} \times 2^{k-1}$. Ubin L berwarna abu-abu ditempatkan tepat di pusat pertemuan, menciptakan "titik cacat buatan" pada ketiga kuadran yang tadinya bersih.
> - **Kuadran Kanan Bawah (Rekursi Penuh Level 2):** Masing-masing dari 4 kuadran kembali dipartisi menjadi 4 sub-kuadran yang lebih kecil ($2^{k-2} \times 2^{k-2}$), di mana ubin L hijau ditempatkan pada masing-masing pusat lokal. Proses ini membuktikan sifat invarian rekursif dari solusi D&C.

#### Analisis Kompleksitas Algoritma Tiling
Pada setiap langkah rekursi, papan berukuran $N \times N$ (dengan $N = 2^k$) dibagi menjadi 4 upa-masalah berukuran $N/2 \times N/2$, dengan biaya penempatan ubin L pusat bernilai konstan $O(1)$:

$$T(N) = 4T\left(\frac{N}{2}\right) + O(1), \quad \text{dengan } T(2) = O(1)$$

Menggunakan Teorema Master ($a = 4, b = 2, f(n) = O(1) = O(N^0)$):
$$N^{\log_b a} = N^{\log_2 4} = N^2$$
Karena $f(N) = O(N^{2 - \epsilon})$ untuk $\epsilon = 2$, maka berlaku Kasus 1 Teorema Master:
$$T(N) = \Theta(N^2) = \Theta(2^{2k})$$
*Interpretasi Kompleksitas:* Algoritma ini berjalan dalam kompleksitas linear terhadap luas papan ($\Theta(\text{area})$), yang merupakan batas bawah optimal secara teoretis karena setiap petak harus dikunjungi minimal satu kali.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Definisi dan Paradigma Dasar Divide and Conquer|Sebelumnya: 1. Definisi & Paradigma D&C]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Studi Kasus 2: Pasangan Titik Terdekat (Closest Pair of Points)|Selanjutnya: 3. Pasangan Titik Terdekat (Closest Pair)]]

---

## 3. Studi Kasus 2: Pasangan Titik Terdekat (Closest Pair of Points)

Persoalan *Closest Pair of Points* merupakan salah satu tonggak penting dalam bidang Geometri Komputasional (*Computational Geometry*).

### 3.1 Formulasi Masalah
Diberikan sebuah himpunan $P$ yang terdiri dari $n$ buah titik pada bidang kartesius dua dimensi (2-D):
$$P = \{p_1, p_2, \dots, p_n\}, \quad \text{di mana } p_i = (x_i, y_i)$$
Tujuannya adalah menemukan sepasang titik $p_i, p_j \in P$ ($i \ne j$) sedemikian rupa sehingga jarak Euclidean antara keduanya bernilai minimum:

$$d(p_1, p_2) = \sqrt{(x_1 - x_2)^2 + (y_1 - y_2)^2}$$

*Definisi Jarak Minimum:*
$$d_{\min} = \min_{\substack{p_i, p_j \in P \\ i \ne j}} d(p_i, p_j)$$

---

### 3.2 Pendekatan Naif (Brute Force)
Pendekatan naif menghitung jarak antara seluruh kemungkinan kombinasi pasangan titik yang ada di dalam himpunan $P$, lalu memilih pasangan dengan jarak terkecil.

Banyaknya pasangan titik yang harus dihitung adalah kombinasi 2 dari $n$:
$$C(n, 2) = \frac{n(n - 1)}{2} = \frac{1}{2}n^2 - \frac{1}{2}n$$

Menghitung jarak satu pasang titik membutuhkan waktu $O(1)$. Oleh karena itu, total kompleksitas waktu algoritma brute force adalah:
$$T_{\text{BruteForce}}(n) = \Theta(n^2)$$

Untuk masukan $n$ berskala besar (misalnya $n = 10^6$ titik dalam pemrosesan grafika komputer atau data GIS), pendekatan $\Theta(n^2)$ membutuhkan $\approx 5 \times 10^{11}$ operasi, yang sangat lambat dan tidak efisien.

---

### 3.3 Pendekatan Divide and Conquer

Pendekatan D&C mampu menurunkan kompleksitas waktu dari $O(n^2)$ menjadi $O(n \log n)$.

#### Asumsi dan Tahap Pra-pemrosesan (*Preprocessing*)
- Diasumsikan jumlah titik $n = 2^k$ (dapat digeneralisasi untuk sembarang $n$).
- Himpunan titik $P$ diurutkan berdasarkan absis ($x$) menghasilkan larik $P_x$, dan diurutkan berdasarkan ordinat ($y$) menghasilkan larik $P_y$.
- Biaya pengurutan awal ini menggunakan algoritma *Merge Sort* adalah $O(n \log n)$ dan hanya dilakukan **satu kali** di awal.

---

#### Langkah-Langkah Algoritma D&C

1. **Kasus Dasar (Solve):**  
   Jika jumlah titik $n \le 3$, hitung jarak seluruh pasangan titik secara langsung menggunakan rumus Euclidean (*brute force* lokal) dan kembalikan jarak terpendek. Biayanya adalah $O(1)$.

2. **Divide (Partisi Ruang):**  
   - Tarik sebuah garis vertikal imajiner $L$ yang melewati titik median absis $x_{n/2}$.
   - Garis $L$ membagi himpunan titik $P$ menjadi dua subhimpunan seimbang:
     - $S_1$ (sisi kiri garis $L$): memuat $n/2$ titik dengan absis $x \le x_{\text{median}}$.
     - $S_2$ (sisi kanan garis $L$): memuat $n/2$ titik dengan absis $x \ge x_{\text{median}}$.

![[analgor-dnc-closest-pair-partisi-garis-l-04.png]]

> [!NOTE] Analisis Teknis Gambar 4: Partisi Spasial Himpunan Titik oleh Garis $L$
> - **Sumbu Koordinat:** Garis vertikal hitam tegas merepresentasikan garis pemisah $L$ pada absis median $x$.
> - **Subhimpunan Titik:** Himpunan titik sebelah kiri diberi label $S_1$ (terdiri dari $\{p_1, p_2, p_3, p_4\}$) dan himpunan titik sebelah kanan diberi label $S_2$ (terdiri dari $\{p_5, p_6, p_7, p_8\}$).
> - **Keseimbangan Masukan:** Kedua subhimpunan memiliki kardinalitas yang sama persis ($|S_1| = |S_2| = n/2$), menjamin struktur pohon pembagian yang seimbang dengan kedalaman $\log_2 n$.

3. **Conquer (Penyelesaian Rekursif):**  
   - Secara rekursif, cari jarak terdekat pada subhimpunan kiri $S_1$, simpan sebagai $d_1$.
   - Secara rekursif, cari jarak terdekat pada subhimpunan kanan $S_2$, simpan sebagai $d_2$.
   - Tentukan jarak minimum lokal:
     $$d = \min(d_1, d_2)$$

4. **Combine (Penanganan Pasangan Lintas Batas / Cross-Boundary Pair):**  
   Terdapat tiga kemungkinan lokasi pasangan titik terdekat global:
   - **Kasus (a):** Kedua titik berada di dalam $S_1$ $\implies$ jarak terdekatnya adalah $d_1$.
   - **Kasus (b):** Kedua titik berada di dalam $S_2$ $\implies$ jarak terdekatnya adalah $d_2$.
   - **Kasus (c):** Pasangan titik terdekat terpisah oleh garis batas $L$, yaitu satu titik $p_l \in S_1$ dan satu titik $p_r \in S_2$.

Jika kasus (c) terjadi, maka jarak antara $p_l$ dan $p_r$ harus **lebih kecil dari $d$** ($d(p_l, p_r) < d$). Dari ketidaksamaan ini diperoleh dua batasan geometris mutlak:
1. Absis $x$ dari $p_l$ dan $p_r$ berbeda paling banyak sebesar $d$:
   $$|x_l - x_r| < d$$
2. Ordinat $y$ dari $p_l$ dan $p_r$ berbeda paling banyak sebesar $d$:
   $$|y_l - y_r| < d$$

---

### 3.4 Optimasi Pemindaian Wilayah Jalur (Strip)

Batasan $|x_l - x_r| < d$ mengimplikasikan bahwa kita **hanya perlu memeriksa titik-titik yang terletak di dalam area jalur vertikal (*strip*) selebar $2d$** di sekitar garis $L$, yaitu rentang absis:

$$\text{Area Strip} = [x_{\text{median}} - d, \; x_{\text{median}} + d]$$

![[analgor-dnc-closest-pair-strip-selebar-2d-05.png]]

> [!NOTE] Analisis Teknis Gambar 5: Pembatasan Daerah Jalur Kritis Selebar $2d$
> - **Garis Batas $L$ dan Koridor Strip:** Garis putus-putus merah di kiri dan kanan garis $L$ membatasi daerah selebar $d$ ke arah kiri dan $d$ ke arah kanan, membentuk koridor total selebar $2d$.
> - **Eliminasi Titik Luar:** Seluruh titik di luar koridor $2d$ diabaikan secara absolut karena secara matematis mustahil memiliki jarak Euclidean $< d$ dengan titik di seberang garis $L$.
> - **Himpunan Titik Kritis ($S_{strip}$):** Hanya titik-titik di dalam jalur abu-abu/merah ini yang dimasukkan ke dalam himpunan $S_{strip}$ untuk dianalisis lebih lanjut pada tahap *combine*.

#### Pseudocode Pemindaian Strip $S_{strip}$
Titik-titik di dalam strip dikumpulkan dan diurutkan berdasarkan ordinat $y$ menaik: $q_1, q_2, \dots, q_s$.

```pascal
for i := 1 to s do
  for j := i + 1 to s do
    if (q[j].y - q[i].y) >= d then
      break { Berhenti: titik-titik selanjutnya pasti memiliki jarak vertikal >= d }
    else
      d3 := EUCLIDEAN(q[i], q[j])
      if d3 < d then
        d := d3
      endif
    endif
  endfor
endfor
```

---

### 3.5 Teorema Optimasi Geometris: Maksimal 6 Titik

Pertanyaan mendasar: *Apakah perulangan bersarang di atas dapat menyebabkan kompleksitas kembali membengkak menjadi $O(n^2)$ pada kasus terburuk?*

**Jawabannya: TIDAK.** Terdapat jaminan geometris ketat bahwa untuk setiap titik $P \in S_1$ di dalam strip, kita **hanya perlu memeriksa paling banyak 6 buah titik** di subhimpunan $S_2$.

![[analgor-dnc-closest-pair-optimasi-enam-titik-06.png]]

> [!NOTE] Analisis Teknis Gambar 6: Pembuktian Kepadatan Geometris Persegi $d \times d$
> - **Dimensi Geometris:** Daerah pencarian di sebelah kanan garis $L$ dibatasi oleh persegi panjang berukuran $d \times 2d$ (lebar $d$ secara horizontal dari garis $L$, dan membentang sejauh $d$ ke atas serta $d$ ke bawah dari posisi ordinat titik $P$).
> - **Prinsip *Pigeonhole* dan Jarak Minimum:** Daerah ini dapat dipartisi menjadi dua persegi berukuran $d \times d$. Karena seluruh titik di sisi kanan berasal dari $S_2$, dan jarak minimum antara dua titik mana pun di dalam $S_2$ sudah diketahui minimal bernilai $d$, maka **di dalam satu persegi $d \times d$ maksimal hanya dapat memuat 4 titik** (satu di setiap sudut).
> - **Batasan Maksimal Titik:** Untuk separuh area persegi panjang yang relevan di seberang garis $L$, titik-titik yang mungkin berjarak $< d$ dari $P$ terbukti secara geometris berjumlah **paling banyak 6 buah titik** (pada beberapa literatur seperti Cormen et al. dibuktikan maksimal 7 atau 8 titik tergantung inklusi garis batas). Dengan demikian, *inner loop* dieksekusi maksimal sebanyak tetapan konstan $c \le 6$ kali!

---

### 3.6 Analisis Kompleksitas Asimptotik Algoritma

1. **Tahap Pre-sorting:**  
   Pengurutan awal array berdasarkan $x$ dan $y$ membutuhkan waktu:
   $$T_{\text{sort}}(n) = O(n \log n)$$
2. **Tahap Rekursi D&C:**  
   - Pembagian titik menjadi dua himpunan seimbang: $O(1)$.
   - Pemanggilan rekursif dua kali pada masukan berukuran $n/2$: $2T(n/2)$.
   - Pembentukan himpunan $S_{strip}$ dan pemindaian 6 titik: karena titik dalam strip sudah terurut berdasarkan $y$, pemindaian hanya membutuhkan waktu linear $O(n)$.
   
   Persamaan rekurensi:
   $$T(n) = \begin{cases} a, & n \le 3 \\ 2T\left(\frac{n}{2}\right) + cn, & n > 3 \end{cases}$$

#### Penyelesaian dengan Teorema Master
Pada persamaan $T(n) = 2T(n/2) + cn$:
- $a = 2$ (banyaknya pemanggilan rekursif)
- $b = 2$ (faktor pembagi ukuran masukan)
- $f(n) = cn = \Theta(n^1)$

Hitung nilai batas:
$$n^{\log_b a} = n^{\log_2 2} = n^1$$
Karena $f(n) = \Theta(n^{\log_b a}) = \Theta(n^1)$, maka persamaan ini memenuhi **Kasus 2 Teorema Master**:

$$T(n) = \Theta\left(n^{\log_b a} \log n\right) = \Theta(n \log n)$$

#### Perbandingan Efisiensi Brute Force vs Divide and Conquer

| Karakteristik | Brute Force | Divide and Conquer |
| :--- | :---: | :---: |
| **Kompleksitas Waktu Kasus Terburuk** | $\Theta(n^2)$ | $\Theta(n \log n)$ |
| **Kompleksitas Ruang (*Memory Space*)** | $O(1)$ | $O(n)$ (untuk larik terurut & rekursi) |
| **Skalabilitas untuk $n = 10^6$ titik** | $\approx 5 \times 10^{11}$ operasi (Sangat Lambat) | $\approx 2 \times 10^7$ operasi (Hitungan Detik) |
| **Kebutuhan Preprocessing** | Tidak ada | Memerlukan *presorting* $x$ dan $y$ |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Studi Kasus 1: Persoalan Pemasangan Ubin (Tiling Problem / Tromino Tiling)|Sebelumnya: 2. Pemasangan Ubin (Tiling)]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/analisis-algoritme/p8

Apa tiga tahapan utama dalam paradigma Divide and Conquer?::Divide (membagi masalah jadi upa-masalah serupa yang lebih kecil), Conquer (menyelesaikan upa-masalah secara rekursif), dan Combine (menggabungkan solusi upa-masalah menjadi solusi awal).

Mengapa upa-masalah dalam Divide and Conquer harus memiliki karakteristik yang sama (*the same type*) dengan masalah asal?::Agar upa-masalah dapat diselesaikan menggunakan prosedur algoritma dan skema pemanggilan rekursif yang sama secara berulang.

Berapa jumlah ubin L (3-ubin) yang dibutuhkan untuk menutup sempurna papan $2^k \times 2^k$ dengan satu petak cacat?::Tepat $\frac{2^{2k} - 1}{3}$ buah ubin L.

Pada persoalan Tiling, bagaimana cara memperlakukan 3 kuadran yang tidak memiliki ubin cacat saat partisi level pertama?::Menempatkan tepat satu ubin L di pusat pertemuan keempat kuadran, sehingga ketiga sudut ubin L tersebut menjadi ubin cacat buatan bagi masing-masing kuadran.

Berapa kompleksitas waktu algoritma Pemasangan Ubin berukuran $N \times N$ ($N = 2^k$)?::$\Theta(N^2) = \Theta(2^{2k})$, yang linear terhadap luas total petak papan.

Berapa kompleksitas waktu algoritma Closest Pair of Points jika diselesaikan menggunakan pendekatan Brute Force?::$\Theta(n^2)$, karena harus membandingkan semua $C(n, 2) = \frac{n(n-1)}{2}$ kemungkinan pasangan titik.

Pada algoritma Closest Pair D&C, bagaimana cara menentukan garis batas $L$ pada tahap Divide?::Memilih garis vertikal yang melewati koordinat absis median ($x_{\text{median}}$ atau $x_{n/2}$), membagi himpunan menjadi dua bagian yang masing-masing berisi $n/2$ titik.

Berapakah lebar total daerah jalur kritis (*strip*) di sekitar garis $L$ pada tahap Combine algoritma Closest Pair?::Selebar $2d$, yaitu rentang interval $[x_{\text{median}} - d, \; x_{\text{median}} + d]$, di mana $d = \min(d_1, d_2)$.

Mengapa pada algoritma Closest Pair titik-titik dengan $|x_i - x_j| \ge d$ tidak perlu dihitung jaraknya pada tahap Combine?::Karena jika selisih absis horizontalnya saja sudah $\ge d$, maka jarak Euclidean antartitik tersebut dipastikan $\ge d$, sehingga mustahil menjadi pasangan yang lebih dekat dari $d$.

Berdasarkan sifat geometris, paling banyak berapa titik di sisi seberang garis $L$ yang perlu diperiksa untuk setiap titik $P$ di dalam strip?::Paling banyak 6 titik (atau maksimal 7–8 titik tergantung inklusi garis batas), karena dalam persegi $d \times 2d$ tidak mungkin memuat lebih dari itu dengan jarak antartitik $\ge d$.

Apa bentuk relasi rekurensi untuk algoritma Closest Pair of Points berbasis Divide and Conquer?::$T(n) = 2T(n/2) + O(n)$, dengan kasus dasar $T(n) = O(1)$ untuk $n \le 3$.

Menurut Teorema Master, kasus berapakah yang berlaku pada relasi rekurensi Closest Pair $T(n) = 2T(n/2) + O(n)$ dan apa hasil akhirnya?::Kasus 2 ($a = 2, b = 2, f(n) = \Theta(n^{\log_2 2}) = \Theta(n)$), menghasilkan solusi kompleksitas akhir $\Theta(n \log n)$.

Pada algoritma Closest Pair, operasi ==presorting berdasarkan koordinat $x$ dan $y$== dilakukan di awal dengan kompleksitas $O(n \log n)$ agar pada setiap pemanggilan rekursif tahap combine dapat berjalan dalam waktu linear $O(n)$.

Dalam persoalan Tiling papan $2^k \times 2^k$, ekspresi matematis $4^k - 1$ selalu habis dibagi oleh ==3== untuk setiap bilangan bulat $k \ge 1$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Studi Kasus 2: Pasangan Titik Terdekat (Closest Pair of Points)|Sebelumnya: 3. Pasangan Titik Terdekat]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual - Tiga Pilar D&C)
Pada algoritma berbasis paradigma *Divide and Conquer*, manakah pernyataan berikut yang paling tepat mengenai karakteristik dari tahap *Conquer*?
A. Membagi data masukan menjadi dua bagian berukuran tepat seimbang.  
B. Menyelesaikan masing-masing upa-masalah secara rekursif hingga mencapai kasus dasar.  
C. Menggabungkan solusi-solusi dari upa-masalah menjadi solusi masalah semula.  
D. Mengurutkan data masukan menggunakan memori sekunder sebelum proses partisi.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** B. Menyelesaikan masing-masing upa-masalah secara rekursif hingga mencapai kasus dasar.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Sesuai definisi formal D&C:
> 1. *Divide:* Memecah persoalan menjadi beberapa upa-masalah yang berukuran lebih kecil.
> 2. *Conquer:* Memecahkan (menyelesaikan) masing-masing upa-masalah secara rekursif. Jika ukuran upa-masalah sudah cukup kecil ($n \le n_0$), masalah diselesaikan secara langsung (*direct solve*).
> 3. *Combine:* Menggabungkan solusi upa-masalah menjadi solusi persoalan semula.
> 
> **Analisis Jebakan & Opsi Lain:**  
> - Opsi A keliru karena merupakan definisi tahap *Divide*.
> - Opsi C keliru karena merupakan definisi tahap *Combine*.
> - Opsi D keliru karena pengurutan data masukan adalah tahap pra-pemrosesan (*preprocessing*), bukan inti mekanisme *Conquer*.

---

### Soal 2 (Konseptual - Karakteristik Upa-masalah)
Mengapa metode *Divide and Conquer* paling alami dan ideal diungkapkan dalam bentuk skema fungsi rekursif?
A. Karena masukan selalu berukuran kelipatan bilangan genap ($2^k$).  
B. Karena proses penggabungan solusi selalu memerlukan waktu konstan $O(1)$.  
C. Karena tiap-tiap upa-masalah memiliki tipe dan karakteristik persoalan yang sama (*the same type*) dengan persoalan asal.  
D. Karena algoritma rekursif selalu menggunakan memori yang lebih sedikit dibandingkan algoritma iteratif.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** C. Karena tiap-tiap upa-masalah memiliki tipe dan karakteristik persoalan yang sama (*the same type*) dengan persoalan asal.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Karakteristik fundamental dari D&C adalah *self-similarity*. Masalah besar didekomposisi menjadi instans-instans persoalan yang strukturnya identik namun berdimensi masukan lebih kecil ($n/k$). Karena karakteristiknya sama, algoritma yang sama dapat dipanggil kembali untuk memecahkan upa-masalah tersebut, yang secara komputasi direpresentasikan melalui pemanggilan fungsi rekursif (*recursive call*).
> 
> **Analisis Jebakan & Opsi Lain:**  
> - Opsi A salah karena D&C dapat diterapkan pada ukuran masukan ganjil (misal partisi $\lceil n/2 \rceil$ dan $\lfloor n/2 \rfloor$).
> - Opsi B salah karena tahap *combine* sering kali membutuhkan waktu linear $O(n)$ seperti pada *Merge Sort* dan *Closest Pair*.
> - Opsi D salah karena pemanggilan rekursif justru menambah overhead memori pada *call stack* ($O(\log n)$ hingga $O(n)$).

---

### Soal 3 (Konseptual - Tiling Problem)
Diberikan papan berukuran $2^3 \times 2^3$ dengan 1 petak cacat pada posisi $(2, 4)$. Berapakah jumlah ubin berbentuk L (masing-masing 3 petak) yang diperlukan untuk menutup seluruh petak kosong yang tersisa pada papan tersebut?
A. 7 buah ubin L  
B. 21 buah ubin L  
C. 63 buah ubin L  
D. 64 buah ubin L

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** B. 21 buah ubin L  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Diketahui ukuran papan $N \times N$ dengan $N = 2^k = 2^3 = 8$.
> 1. Total petak papan:
>    $$\text{Total Petak} = 2^3 \times 2^3 = 8 \times 8 = 64 \text{ petak}$$
> 2. Dikurangi 1 petak cacat:
>    $$\text{Petak Kosong} = 64 - 1 = 63 \text{ petak}$$
> 3. Setiap ubin L berukuran 3 petak satuan, maka banyak ubin L yang diperlukan adalah:
>    $$\text{Jumlah Ubin L} = \frac{2^{2k} - 1}{3} = \frac{63}{3} = 21 \text{ buah ubin L}$$
> 
> **Analisis Jebakan & Opsi Lain:**  
> - Opsi A ($7$) diperoleh jika keliru menghitung untuk papan $2^2 \times 2^2$ ($(16 - 1)/3 = 5$) atau salah rumus.
> - Opsi C ($63$) adalah jumlah petak kosong, bukan jumlah ubin L.
> - Opsi D ($64$) adalah total seluruh petak papan tanpa memperhitungkan petak cacat.

---

### Soal 4 (Konseptual - Geometri Jalur Strip)
Pada algoritma *Closest Pair* berbasis D&C, setelah diperoleh $d = \min(d_1, d_2)$, pemeriksaan pasangan titik lintas batas dibatasi hanya pada titik-titik yang berada di dalam *strip* selebar $2d$. Landasan matematis paling tepat yang mendasari batasan ini adalah...
A. Titik di luar strip memiliki ordinat $y$ yang bernilai negatif.  
B. Titik-titik di luar strip memiliki selisih absis horizontal $|x_i - x_j| \ge d$, sehingga jarak Euclideannya mustahil $< d$.  
C. Garis batas $L$ memantulkan titik-titik di luar strip ke kuadran berlawanan.  
D. Algoritma mengabaikan titik di luar strip untuk mengurangi jumlah perkalian matriks.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. Titik-titik di luar strip memiliki selisih absis horizontal $|x_i - x_j| \ge d$, sehingga jarak Euclideannya mustahil $< d$.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Rumus jarak Euclidean adalah $d(p_i, p_j) = \sqrt{(x_i - x_j)^2 + (y_i - y_j)^2}$.  
> Karena kuadrat ordinat $(y_i - y_j)^2 \ge 0$, maka:
> $$d(p_i, p_j) \ge \sqrt{(x_i - x_j)^2} = |x_i - x_j|$$
> Jika sebuah titik berada di luar strip, maka selisih absisnya terhadap titik mana pun di seberang garis batas dipastikan $|x_i - x_j| \ge d$. Akibatnya, jarak Euclidean titik tersebut pasti memenuhi $d(p_i, p_j) \ge d$. Oleh karena itu, titik-titik di luar strip tidak mungkin menghasilkan jarak yang lebih kecil dari $d$ dan aman untuk diabaikan.
> 
> **Analisis Jebakan & Opsi Lain:**  
> Opsi A, C, dan D memuat konsep yang mengada-ada dan tidak memiliki kaitan logis dengan prinsip geometri Euclidean.

---

### Soal 5 (Hitungan - Kompleksitas Relasi Rekurensi D&C)
Sebuah algoritma pemrosesan citra berbasis *Divide and Conquer* membagi matriks citra berukuran $n \times n$ menjadi $4$ sub-matriks berukuran $\frac{n}{2} \times \frac{n}{2}$. Tahap pembagian dan penggabungan membutuhkan waktu $f(n) = 8n^2$. Jika relasi rekurensinya dinyatakan sebagai:
$$T(n) = 4T\left(\frac{n}{2}\right) + 8n^2$$
Gunakan Teorema Master untuk menentukan kompleksitas asimptotik $T(n)$ dalam notasi Big-$\Theta$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** $\Theta(n^2 \log n)$  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Persamaan relasi rekurensi: $T(n) = aT(n/b) + f(n)$
> 1. Identifikasi parameter:
>    - $a = 4$
>    - $b = 2$
>    - $f(n) = 8n^2 = \Theta(n^2)$
> 2. Hitung nilai kritis eksponen $n^{\log_b a}$:
>    $$n^{\log_b a} = n^{\log_2 4} = n^2$$
> 3. Bandingkan $f(n)$ dengan $n^{\log_b a}$:
>    $$f(n) = \Theta(n^2) \quad \text{dan} \quad n^{\log_b a} = n^2 \implies f(n) = \Theta(n^{\log_b a})$$
> 4. Karena $f(n)$ bertumbuh pada laju yang sama persis dengan $n^{\log_b a}$, maka berlaku **Kasus 2 Teorema Master**:
>    $$T(n) = \Theta\left(n^{\log_b a} \log n\right) = \Theta(n^2 \log n)$$

---

### Soal 6 (Hitungan - Jarak Euclidean dan Eliminasi Strip)
Diberikan garis batas vertikal $L$ pada $x = 10$. Nilai jarak minimum sementara adalah $d = 4.0$. Diketahui beberapa titik koordinat sebagai berikut:
- $p_1 = (7, 5) \in S_1$
- $p_2 = (5, 8) \in S_1$
- $p_3 = (12, 6) \in S_2$
- $p_4 = (15, 2) \in S_2$

Tentukan pasangan titik lintas batas manakah yang memenuhi syarat untuk dihitung jaraknya pada tahap *combine*, dan hitung jarak Euclidean pasangan tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** Pasangan yang memenuhi syarat adalah $(p_1, p_3)$ dengan jarak Euclidean $d(p_1, p_3) = \sqrt{26} \approx 5.099$.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> 1. Tentukan batas daerah strip selebar $2d = 2(4.0) = 8.0$ di sekitar garis $L$ ($x = 10$):
>    $$\text{Rentang Strip} = [x_L - d, \; x_L + d] = [10 - 4, \; 10 + 4] = [6, \; 14]$$
> 2. Uji keberadaan titik di dalam rentang strip $[6, 14]$:
>    - $p_1 = (7, 5) \implies x = 7 \in [6, 14]$ $\rightarrow$ **VALID (Masuk Strip)**
>    - $p_2 = (5, 8) \implies x = 5 < 6$ $\rightarrow$ **TIDAK VALID (Di luar Strip, dieliminasi)**
>    - $p_3 = (12, 6) \implies x = 12 \in [6, 14]$ $\rightarrow$ **VALID (Masuk Strip)**
>    - $p_4 = (15, 2) \implies x = 15 > 14$ $\rightarrow$ **TIDAK VALID (Di luar Strip, dieliminasi)**
> 3. Pasangan titik lintas batas yang valid adalah $p_1 \in S_1$ dan $p_3 \in S_2$.
> 4. Periksa selisih ordinat vertikal:
>    $$|y_1 - y_3| = |5 - 6| = 1 \le d = 4.0 \quad (\text{Memenuhi syarat})$$
> 5. Hitung jarak Euclidean $d(p_1, p_3)$:
>    $$d(p_1, p_3) = \sqrt{(7 - 12)^2 + (5 - 6)^2} = \sqrt{(-5)^2 + (-1)^2} = \sqrt{25 + 1} = \sqrt{26} \approx 5.099$$
>    *(Catatan: Karena $\sqrt{26} \approx 5.10 > d = 4.0$, nilai jarak minimum global tetap $d = 4.0$).*

---

### Soal 7 (Tracing Algoritma - Scanning 6 Titik pada Strip)
Dalam pemindaian strip algoritma Closest Pair, himpunan titik dalam strip $S_{strip}$ telah diurutkan berdasarkan ordinat $y$ sebagai berikut:
- $q_1 = (9.5, 2.0)$
- $q_2 = (10.2, 3.5)$
- $q_3 = (9.8, 4.0)$
- $q_4 = (10.5, 8.5)$
- $q_5 = (9.2, 9.0)$

Jika nilai $d = 3.0$, telusuri (*trace*) iterasi untuk $i = 1$ ($q_1$)! Titik $q_j$ mana sajakah yang dihitung jarak Euclideannya, dan pada titik mana iterasi *inner loop* dihentikan (*break*)?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:** Titik yang dihitung jaraknya adalah $q_2$ dan $q_3$. *Inner loop* berhenti (*break*) saat memeriksa titik $q_4$.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Titik acuan $i = 1 \implies q_1 = (9.5, 2.0)$. Nilai ambang jarak $d = 3.0$.
> 1. **Iterasi $j = 2$ ($q_2 = (10.2, 3.5)$):**
>    - Selisih ordinat: $q_2.y - q_1.y = 3.5 - 2.0 = 1.5$.
>    - Evaluasi: $1.5 < 3.0 \implies$ **Hitung Jarak Euclidean:**
>      $$d(q_1, q_2) = \sqrt{(9.5 - 10.2)^2 + (2.0 - 3.5)^2} = \sqrt{(-0.7)^2 + (-1.5)^2} = \sqrt{0.49 + 2.25} = \sqrt{2.74} \approx 1.655$$
>    - Karena $1.655 < 3.0$, perbarui nilai minimum $d \leftarrow 1.655$.
> 2. **Iterasi $j = 3$ ($q_3 = (9.8, 4.0)$):**
>    - Selisih ordinat: $q_3.y - q_1.y = 4.0 - 2.0 = 2.0$.
>    - Evaluasi: $2.0 < 3.0 \implies$ **Hitung Jarak Euclidean:**
>      $$d(q_1, q_3) = \sqrt{(9.5 - 9.8)^2 + (2.0 - 4.0)^2} = \sqrt{(-0.3)^2 + (-2.0)^2} = \sqrt{0.09 + 4.0} = \sqrt{4.09} \approx 2.022$$
> 3. **Iterasi $j = 4$ ($q_4 = (10.5, 8.5)$):**
>    - Selisih ordinat: $q_4.y - q_1.y = 8.5 - 2.0 = 6.5$.
>    - Evaluasi: $6.5 \ge d \implies$ **Kondisi Penghentian Terpenuhi!**  
>    - Perintah `break` dieksekusi. Titik $q_4$ dan $q_5$ tidak perlu diperiksa lebih lanjut karena tersusun menaik berdasarkan $y$, sehingga titik selanjutnya pasti memiliki selisih $y > 6.5$.

---

### Soal 8 (Hitungan - Penghematan Operasi Komputasi)
Sebuah sistem radar pertahanan udara memantau $n = 16.384 = 2^{14}$ objek terbang pada koordinat 2-D untuk mendeteksi potensi tabrakan (*closest pair*).
1. Hitung banyaknya perbandingan jarak jika menggunakan algoritma *Brute Force*!
2. Jika algoritma D&C membutuhkan waktu $C \cdot n \log_2 n$ operasi (dengan konstanta $C \approx 1$), hitung rasio efisiensi perbandingan operasi Brute Force terhadap Divide and Conquer!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Brute Force memerlukan $134.209.536$ operasi. Rasio efisiensi $\approx 585$ kali lebih cepat menggunakan Divide and Conquer.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Diketahui $n = 16.384 = 2^{14}$.
> 1. **Perhitungan Operasi Brute Force:**
>    $$N_{\text{BF}} = \frac{n(n - 1)}{2} = \frac{16.384 \times 16.383}{2} = 8.192 \times 16.383 = 134.209.536 \text{ perbandingan}$$
> 2. **Perhitungan Operasi Divide and Conquer:**
>    $$N_{\text{D&C}} = n \log_2 n = 16.384 \times \log_2(2^{14}) = 16.384 \times 14 = 229.376 \text{ operasi}$$
> 3. **Rasio Kecepatan / Penghematan Operasi:**
>    $$\text{Rasio} = \frac{N_{\text{BF}}}{N_{\text{D&C}}} = \frac{134.209.536}{229.376} \approx 585.09$$
>    *Kesimpulan:* Pendekatan D&C mereduksi beban komputasi sebesar $\approx 99.83\%$, bekerja $\approx 585$ kali lebih cepat daripada brute force.

---

### Soal 9 (Evaluasi Desain - Pemilihan Algoritma Pemasangan Ubin)
Sebuah pabrik perakitan mikroprosesor ingin mendesain algoritma untuk memasang modul sirkuit berbentuk L pada wafer semikonduktor berukuran $2^k \times 2^k$. Terdapat usulan dua arsitektur algoritma:
- **Arsitektur A (Brute Force Backtracking):** Mencoba menempatkan ubin L secara sekuensial dari kiri ke kanan; jika terjadi tabrakan, lakukan *backtrack*.
- **Arsitektur B (Divide and Conquer Tiling):** Membagi wafer menjadi 4 kuadran, memasang ubin L di pusat, lalu melakukan rekursi pada keempat kuadran.

Lakukan evaluasi teknis terhadap kedua arsitektur tersebut berdasarkan kompleksitas waktu, jaminan solusi, dan kelayakannya untuk wafer berukuran besar ($k \ge 10$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:** Arsitektur B (Divide and Conquer) mutlak dipilih karena deterministik $\Theta(N^2)$ dan bebas backtracking.  
> 
> **Langkah Pengerjaan & Analisis Trade-off:**  
> 1. **Kompleksitas Waktu:**  
>    - *Arsitektur A:* Pendekatan backtracking memiliki kompleksitas waktu eksponensial dalam kasus terburuk ($O(3^{N^2})$) karena banyaknya kemungkinan permutasi orientasi ubin L yang salah dan harus dicoba ulang.
>    - *Arsitektur B:* Pendekatan D&C memiliki kompleksitas waktu polinomial linear terhadap luas wafer $\Theta(N^2) = \Theta(2^{2k})$. Untuk $k = 10$ ($N = 1.024$, luas $1.048.576$ petak), algoritma D&C selesai dalam $\approx 10^6$ operasi (hitungan milidetik).
> 2. **Jaminan Penemuan Solusi (*Completeness & Determinism*):**  
>    - *Arsitektur A:* Tidak menjamin waktu penyelesaian deterministik; berisiko tinggi mengalami *infinite loop* atau timeout pada wafer besar akibat terjebak di cabang pohon pencarian yang buntu.
>    - *Arsitektur B:* Terbukti secara matematis selalu menghasilkan solusi yang valid tanpa pernah mengalami kebuntuan (*no dead-end*), karena setiap partisi kuadran dijamin selalu memiliki tepat satu petak cacat.
> 3. **Kesimpulan Desain:** Arsitektur B merupakan satu-satunya solusi yang layak secara industri (*production-ready*) untuk $k \ge 10$.

---

### Soal 10 (Evaluasi Desain - Presorting vs Sorting On-the-Fly)
Dalam implementasi algoritma *Closest Pair of Points*, seorang mahasiswa tidak melakukan *presorting* koordinat $y$ di awal program. Sebaliknya, ia memanggil fungsi `std::sort()` atau `Array.sort()` untuk mengurutkan titik-titik di dalam himpunan $S_{strip}$ berdasarkan koordinat $y$ pada setiap pemanggilan rekursif.
Evaluasi dampak keputusan perancangan ini terhadap relasi rekurensi dan kompleksitas akhir algoritma!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:** Kompleksitas membengkak dari $O(n \log n)$ menjadi $O(n \log^2 n)$.  
> 
> **Langkah Pengerjaan & Analisis Trade-off:**  
> 1. **Analisis Biaya Tahap Combine On-the-Fly:**  
>    Pada setiap level rekursi, himpunan $S_{strip}$ pada kasus terburuk dapat memuat hingga $m \le n$ titik. Mengurutkan $m$ titik berdasarkan koordinat $y$ menggunakan algoritma perbandingan membutuhkan waktu $O(m \log m) = O(n \log n)$.
> 2. **Relasi Rekurensi Baru:**  
>    Karena tahap combine sekarang membutuhkan waktu $O(n \log n)$ dan bukan $O(n)$, persamaan rekurensinya berubah menjadi:
>    $$T(n) = 2T\left(\frac{n}{2}\right) + O(n \log n)$$
> 3. **Evaluasi Kompleksitas:**  
>    Pohon rekursi memiliki kedalaman $\log_2 n$ level. Pada setiap level $i$, total pekerjaan pada tahap combine adalah:
>    $$\sum_{\text{level}} O(n \log n) = O(n \log n) \times \log_2 n = O(n \log^2 n)$$
> 4. **Solusi Desain yang Benar:**  
>    Lakukan *presorting* koordinat $y$ satu kali di awal ($O(n \log n)$), lalu pada setiap langkah *divide*, lakukan partisi linear $O(n)$ menggunakan teknik mirip *merge* pada *Merge Sort* untuk mempertahankan keterurutan ordinat $y$ tanpa melakukan sorting ulang.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P8: Paradigma Divide and Conquer (D&C)</b>"]

    Root --> B1["<b>1. Paradigma & Karakteristik Dasar</b>"]
    Root --> B2["<b>2. Studi Kasus: Pemasangan Ubin (Tiling)</b>"]
    Root --> B3["<b>3. Studi Kasus: Pasangan Titik Terdekat (Closest Pair)</b>"]
    Root --> B4["<b>4. Evaluasi & Kompleksitas Asimptotik</b>"]

    %% Cabang 1: Paradigma
    B1 --> B1_1["<b>Tiga Pilar D&C</b><br/>- Divide: Memecah masalah $n$ jadi $r$ upa-masalah berukuran $n/k$<br/>- Conquer: Selesaikan upa-masalah secara rekursif atau langsung jika $n \le n_0$<br/>- Combine: Gabungkan solusi upa-masalah jadi solusi global"]
    B1 --> B1_2["<b>Karakteristik Masukan</b><br/>- Bersifat self-similar: tipe upa-masalah identik dengan masalah asal<br/>- Objek masukan: larik, matriks kuadran, pangkat eksponen, koordinat spasial"]

    %% Cabang 2: Pemasangan Ubin
    B2 --> B2_1["<b>Formulasi & Teorema Keterbagian</b><br/>- Papan berukuran $2^k \times 2^k$ dengan 1 petak cacat<br/>- Menggunakan ubin tromino berbentuk L berukuran 3 petak<br/>- Syarat eksistensi: $2^{2k} - 1$ selalu habis dibagi 3"]
    B2 --> B2_2["<b>Mekanisme Partisi Spasial</b><br/>- Bagi papan jadi 4 kuadran $2^{k-1} \times 2^{k-1}$<br/>- Letakkan 1 ubin L di pusat untuk 3 kuadran tanpa cacat<br/>- Rekursi 4 kuadran menghasilkan kompleksitas linear area $\Theta(N^2)$"]

    %% Cabang 3: Closest Pair
    B3 --> B3_1["<b>Partisi Median & Kasus Batas</b><br/>- Garis vertikal $L$ membagi titik seimbang: $S_1$ dan $S_2$<br/>- Jarak minimum lokal: $d = \min(d_1, d_2)$<br/>- Kasus lintas batas dibatasi koridor strip selebar $2d$"]
    B3 --> B3_2["<b>Teorema Optimasi 6 Titik</b><br/>- Persegi panjang $d \times 2d$ di seberang garis batas<br/>- Kepadatan Euclidean membatasi maksimal hanya 6 titik yang relevan<br/>- Tahap combine tereduksi dari $O(n^2)$ menjadi $O(n)$"]

    %% Cabang 4: Kompleksitas
    B4 --> B4_1["<b>Solusi Teorema Master</b><br/>- Relasi Closest Pair: $T(n) = 2T(n/2) + O(n)$<br/>- Memenuhi Kasus 2: $f(n) = \Theta(n^{\log_2 2}) = \Theta(n)$<br/>- Kompleksitas waktu optimal: $\Theta(n \log n)$"]
    B4 --> B4_2["<b>Trade-off vs Brute Force</b><br/>- Brute force $C(n, 2) = \Theta(n^2)$ tidak layak untuk $n$ besar<br/>- D&C mereduksi ratusan juta operasi menjadi puluhan ribu operasi<br/>- Mengharuskan presorting $O(n \log n)$ di awal eksekusi"]
```

> [!navigasi] Navigasi Bab Selesai
> ⬅️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Sebelumnya: 🎯 Latihan Soal]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[Analgor|Halaman Utama Analgor]]
