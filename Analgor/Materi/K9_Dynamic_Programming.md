---
title: "Dynamic Programming"
course: "Analisis Algoritme"
meeting: "K9"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-14
---

# K9 Dynamic Programming

> [!navigasi] Navigasi Materi
> **Sebelumnya** [[K8_Divide_and_Conquer|K8 Divide and Conquer]] · **Indeks mata kuliah** [[Sesi UTS_Analgor|Analisis Algoritme]] · **Selanjutnya** [[Analgor/Materi/Pertemuan 10 - Pengenalan_Greedy_Algorithm.pptx|K10 Algoritme Greedy (slide)]]

> [!abstract] Ringkasan Eksekutif
> *Dynamic programming* (pemrograman dinamis) menyimpan solusi upa-masalah agar dapat digunakan kembali. Rancangan dimulai dengan mendefinisikan *state*, kasus dasar, transisi, dan urutan penghitungan. Memoisasi dan tabulasi menghitung rekurensi yang sama dengan urutan berbeda. Pada persoalan optimasi, nilai terbaik dapat dihitung dari solusi optimal untuk upa-masalah yang tepat. Keputusan yang disimpan saat mengisi tabel memungkinkan kita merekonstruksi jalur, potongan, pengelompokan tanda kurung, item, atau subsekuensi yang mencapai nilai itu.

**Sumber materi.** [[Analgor/Materi/Pertemuan 9 - Pengenalan_Dynamic_Programming.pptx|Slide kuliah Pertemuan 9]], [[Analgor/Materi/P09 Analgor DynamicProgramming  IPB.ppt|Slide Dynamic Programming IPB]] dan versi PDF-nya, serta `Rangkuman K9 - Dynamic Programming.pdf`. Contoh *rod cutting* dan *0/1 knapsack* mengikuti data di arsip UAS.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Dynamic Programming|1. Fondasi Dynamic Programming]]
>   - [[#1.1 State, transisi, dan dua sifat utama|1.1 State, transisi, dan dua sifat utama]]
>   - [[#1.2 Fibonacci dan kombinasi|1.2 Fibonacci dan kombinasi]]
>   - [[#1.3 Menghitung biaya|1.3 Menghitung biaya]]
> - [[#2. Maximum Path Sum pada Grid|2. Maximum Path Sum pada Grid]]
>   - [[#2.1 Membentuk rekurensi|2.1 Membentuk rekurensi]]
>   - [[#2.2 Penelusuran tabel dari slide|2.2 Penelusuran tabel dari slide]]
>   - [[#2.3 Kompleksitas dan penghalang|2.3 Kompleksitas dan penghalang]]
>   - [[#2.4 Minimum Path Sum dengan Penghalang|2.4 Minimum Path Sum dengan Penghalang]]
> - [[#3. Coin Change, Rod Cutting, dan Knapsack|3. Coin Change, Rod Cutting, dan Knapsack]]
>   - [[#3.1 Minimum Coin Change|3.1 Minimum Coin Change]]
>   - [[#3.2 Rod Cutting|3.2 Rod Cutting]]
>   - [[#3.3 0/1 Knapsack|3.3 0/1 Knapsack]]
> - [[#4. Matrix Chain Multiplication|4. Matrix Chain Multiplication]]
>   - [[#4.1 Dimensi dan biaya perkalian|4.1 Dimensi dan biaya perkalian]]
>   - [[#4.2 State, pemisah, dan urutan diagonal|4.2 State, pemisah, dan urutan diagonal]]
>   - [[#4.3 Contoh tabel dan rekonstruksi|4.3 Contoh tabel dan rekonstruksi]]
> - [[#5. Longest Common Subsequence|5. Longest Common Subsequence]]
>   - [[#5.1 Definisi dan rekurensi|5.1 Definisi dan rekurensi]]
>   - [[#5.2 Mengisi dan menelusuri tabel|5.2 Mengisi dan menelusuri tabel]]
>   - [[#5.3 Kompleksitas dan indeks dalam soal UAS|5.3 Kompleksitas dan indeks dalam soal UAS]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fondasi Dynamic Programming

### 1.1 State, transisi, dan dua sifat utama

**State** menyatakan satu pertanyaan yang jawabannya dapat digunakan kembali, misalnya nilai Fibonacci untuk indeks tertentu, biaya rantai matriks dari indeks $i$ sampai $j$, atau panjang LCS dari dua prefiks. Dua riwayat yang menghasilkan state sama harus memberi pilihan masa depan yang sama. Jika pemakaian item berubah menurut jumlah atau indeks item sebelumnya, informasi itu harus tercakup di state.

- **Overlapping subproblems (upa-masalah tumpang tindih).** Beberapa cabang membutuhkan jawaban untuk state yang sama. Menyimpan jawaban pertama mencegah penghitungan ulang.
- **Optimal substructure (substruktur optimal).** Untuk persoalan optimasi, pilihan optimal membentuk solusi dari jawaban optimal bagi upa-masalah yang relevan. Pembuktian lazimnya memakai pertukaran. Jika suatu bagian dari solusi terbaik masih dapat diperbaiki tanpa mengubah kelayakan, penggantian itu memperbaiki solusi keseluruhan.
- **Kasus dasar, transisi, dan urutan.** Tetapkan nilai yang sudah diketahui. Turunkan hubungan dari pilihan yang sah dan hitung dependensi sebelum state yang memakainya.
- **Nilai versus solusi.** Tabel nilai mencatat berapa baik hasilnya. Untuk mengetahui cara mencapainya, simpan keputusan atau baca kembali hubungan antarnilai dalam tabel.

```mermaid
flowchart TD
    A["Definisikan state"] --> B["Tentukan basis dan pilihan"]
    B --> C["Turunkan transisi"]
    C --> D{"Cara evaluasi"}
    D --> E["Memoisasi dari state target"]
    D --> F["Tabulasi dari kasus dasar"]
    E --> G["Ambil nilai target"]
    F --> G
    G --> H["Telusuri keputusan bila diperlukan"]
```

### 1.2 Fibonacci dan kombinasi

$$
F(0)=0,\qquad F(1)=1,\qquad F(n)=F(n-1)+F(n-2)\quad(n\ge2).
$$

$F(n)$ adalah bilangan Fibonacci pada indeks $n$, yaitu bilangan bulat nonnegatif. Dalam rekursi naif, $F(5)$ memanggil $F(4)$ dan $F(3)$, sedangkan $F(4)$ juga memerlukan $F(3)$. Tabel untuk indeks 0–5 berisi $[0,1,1,2,3,5]$. Dengan tabulasi hemat ruang, sebelum iterasi $i$ dua variabel menyimpan $F(i-2)$ dan $F(i-1)$. Pembaruan serentak `a, b = b, a + b` menjaga invarian itu.

| Evaluasi Fibonacci | Urutan | Waktu | Ruang tambahan |
|---|---|---|---|
| Rekursi naif | Susuri pohon panggilan | Eksponensial | $\Theta(n)$ untuk tumpukan |
| Memoisasi (*top-down*) | Mulai dari target, cache hasil saat dibutuhkan | $\Theta(n)$ | $\Theta(n)$ |
| Tabulasi (*bottom-up*) | Isi indeks dari kecil ke besar | $\Theta(n)$ | $\Theta(n)$ |
| Tabulasi dua variabel | Pertahankan dua nilai terakhir | $\Theta(n)$ | $\Theta(1)$ penyimpanan nilai |

Tabel menggunakan model biaya konstan per operasi bilangan. Untuk bilangan bulat sangat besar, biaya penjumlahan dan penyimpanan mengikuti panjang representasinya.

$$
B(n,k)=B(n-1,k-1)+B(n-1,k),\qquad B(n,0)=B(n,n)=1.
$$

$B(n,k)=\binom nk$ adalah jumlah cara memilih $k$ objek dari $n$, dengan $0\le k\le n$. Transisi berlaku ketika $0<k<n$. Suku pertama menghitung pilihan yang memuat objek terakhir, dan suku kedua menghitung pilihan yang melewatkannya.

![[analgor-k9-kombinasi-rekursi-01.png]]

Pada pohon kombinasi di PDF halaman 3, simpul menyatakan satu pasangan ukuran $(n,k)$. Dua cabangnya mengurangi $n$ dan masing-masing mewakili keputusan menyertakan atau melewatkan objek. Simpul $B(4,3)$ muncul melalui lebih dari satu jalur dari $B(6,4)$. Memoisasi dapat menyimpan hasil tersebut satu kali, lalu mengembalikannya pada panggilan berikutnya. Daun menunjukkan state yang dapat dijawab langsung.

### 1.3 Menghitung biaya

Jika state $s$ harus memeriksa $k_s$ pilihan, waktu algoritme adalah jumlah kerja semua state yang dievaluasi. Rumus “jumlah state × biaya per state” memberi batas atas saat jumlah pilihan berbeda antar-state. Tabulasi mengikuti urutan dependensi yang eksplisit dan cocok untuk kompresi ruang. Memoisasi hanya membuka state yang diperlukan dari target, sehingga dapat menguntungkan jika sebagian besar tabel tidak terjangkau.

Sebagai contoh penerapan pada graf, Floyd–Warshall mendefinisikan state jarak terpendek dari $i$ ke $j$ dengan simpul perantara terbatas pada $\{1,\ldots,k\}$. Pada tahap $k$, bandingkan jarak dari tahap sebelumnya dengan gabungan jalur $i\to k$ dan $k\to j$. Ini adalah pemrograman dinamis dengan tiga indeks. Detail algoritme graf dibahas pada pertemuan berikutnya.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Maximum Path Sum pada Grid|Selanjutnya ke 2. Maximum Path Sum pada Grid]]

---

## 2. Maximum Path Sum pada Grid

### 2.1 Membentuk rekurensi

Dari kiri atas ke kanan bawah, setiap langkah hanya boleh ke kanan atau ke bawah. Pada grid $N\times M$, semua jalur memiliki $N-1$ langkah ke bawah dan $M-1$ langkah ke kanan. Jumlah kemungkinan jalur ialah $\binom{N+M-2}{N-1}$, yaitu 20 untuk grid $4\times4$.

$$
D(i,j)=
\begin{cases}
A_{0,0},&i=j=0,\\
A_{0,j}+D(0,j-1),&i=0,\ j>0,\\
A_{i,0}+D(i-1,0),&j=0,\ i>0,\\
A_{i,j}+\max\{D(i-1,j),D(i,j-1)\},&i>0,\ j>0.
\end{cases}
$$

$A_{i,j}$ adalah nilai sel baris $i$, kolom $j$, dan $D(i,j)$ adalah total maksimum dari $(0,0)$ sampai $(i,j)$ termasuk kedua ujung. Untuk sel interior, langkah terakhir hanya dapat datang dari atas atau kiri. Jika sebuah jalur optimal memakai prefiks yang lebih buruk daripada nilai state pendahulunya, gantilah prefiks itu dengan jalur terbaik menuju pendahulu yang sama. Total meningkat dan jalurnya tetap sah, sehingga prefiks semula tidak mungkin optimal.

### 2.2 Penelusuran tabel dari slide

| Baris $i$ | Nilai $A$ dari kiri ke kanan | Nilai $D$ dari kiri ke kanan |
|---|---|---|
| $0$ | $5,\ 1,\ 4,\ 2$ | $5,\ 6,\ 10,\ 12$ |
| $1$ | $3,\ 9,\ 1,\ 6$ | $8,\ 17,\ 18,\ 24$ |
| $2$ | $2,\ 4,\ 7,\ 3$ | $10,\ 21,\ 28,\ 31$ |
| $3$ | $1,\ 2,\ 8,\ 5$ | $11,\ 23,\ 36,\ 41$ |

Pada $D(1,1)$, pendahulu atas bernilai $6$ dan kiri bernilai $8$. Maka $D(1,1)=9+\max(6,8)=17$. Pada tujuan, $D(3,3)=5+\max(31,36)=41$.

Untuk merekonstruksi jalur, mulai di tujuan dan bergerak ke pendahulu yang memenuhi transisi. Balik urutan koordinatnya. Pada contoh, langkah maju adalah **bawah, kanan, bawah, kanan, bawah, kanan** dan nilai yang dijumlahkan $5+3+9+4+7+8+5=41$. Jika kedua pendahulu sama baik, keduanya dapat menghasilkan jalur optimal yang berbeda.

### 2.3 Kompleksitas dan penghalang

Ada $NM$ state. Masing-masing memilih paling banyak dua kandidat, sehingga waktu dan ruang tabel penuh berorde $\Theta(NM)$. Jika hanya mencari nilainya, satu baris berukuran $M$ cukup. Saat bergerak ke kanan, entri pada kolom saat ini masih menyimpan nilai atas, sedangkan entri di kirinya sudah diperbarui. Untuk rekonstruksi jalur standar, simpan tabel lengkap atau informasi pendahulu.

Sel yang terhalang diberi nilai $-\infty$ (untuk maksimasi) atau $+\infty$ (untuk minimasi). Terapkan aturan yang sama jika semua pendahulu tidak terjangkau. Jika penghalang berada di antara dua sel, keluarkan transisi melalui sisi tersebut. Nilai $\pm\infty$ juga menghindari anggapan bahwa jalur belum terjangkau memiliki nilai awal nol, yang dapat merusak perhitungan.

### 2.4 Minimum Path Sum dengan Penghalang

Untuk versi **biaya minimum** (*Minimum Path Sum*) dari $(0,0)$ ke $(N-1, M-1)$ dengan gerak hanya **ke kanan** atau **ke bawah** serta keberadaan **sel penghalang** (ditandai `X`), relasi rekurensinya menggunakan operator $\min$ dan nilai $+\infty$ untuk sel penghalang atau sel yang tidak terjangkau:

$$
D(i,j)=
\begin{cases}
+\infty,&\text{jika }(i,j)\text{ penghalang},\\
A_{0,0},&i=j=0\text{ dan bukan penghalang},\\
A_{0,j}+D(0,j-1),&i=0,\ j>0\text{ (dengan }A_{0,j}+\infty=+\infty\text{)},\\
A_{i,0}+D(i-1,0),&j=0,\ i>0\text{ (dengan }A_{i,0}+\infty=+\infty\text{)},\\
A_{i,j}+\min\{D(i-1,j),\,D(i,j-1)\},&i>0,\ j>0.
\end{cases}
$$

$A_{i,j}$ adalah biaya sel pada baris $i$, kolom $j$, sedangkan $D(i,j)$ adalah biaya minimum dari $(0,0)$ ke $(i,j)$. Dua konsekuensi penting dari penghalang pada versi minimum:
1. **Propagasi di baris pertama atau kolom pertama:** jika $(0,2)$ penghalang (`X`), maka semua sel di kanannya pada baris $0$, yaitu $(0,3), (0,4), \dots$, otomatis bernilai $+\infty$ karena pada baris $0$ satu-satunya pendahulu berasal dari kiri. Hal serupa berlaku di kolom $0$ ke arah bawah.
2. **Sel terkunci (*unreachable*):** sel interior yang bukan penghalang tetap bernilai $+\infty$ bila pendahulu atas maupun kirinya sama-sama $+\infty$. Jika $D(N-1, M-1) = +\infty$, artinya tidak ada jalur yang sah menuju tujuan.

#### Contoh penelusuran grid $4\times4$ dengan penghalang

Misalkan grid biaya $A$ memiliki penghalang `X` di $(0,2)$ dan $(2,1)$:

| Baris $i$ | Nilai $A$ (kolom $0, 1, 2, 3$) | Tabel $D$ (kolom $0, 1, 2, 3$) |
|---|---|---|
| $0$ | $2,\ 5,\ \text{X},\ 3$ | $2,\ 7,\ +\infty,\ +\infty$ |
| $1$ | $4,\ 1,\ 6,\ 2$ | $6,\ 7,\ 13,\ 15$ |
| $2$ | $3,\ \text{X},\ 2,\ 4$ | $9,\ +\infty,\ 15,\ 19$ |
| $3$ | $7,\ 5,\ 1,\ 3$ | $16,\ 21,\ 16,\ \mathbf{19}$ |

- Pada baris $0$, penghalang di $(0,2)$ membuat $D(0,2)=+\infty$ dan menyebar ke $D(0,3)=+\infty$.
- Pada $D(1,1)=1+\min(D(0,1),D(1,0))=1+\min(7,6)=7$ (memilih jalur dari kiri).
- Pada $D(1,2)=6+\min(+\infty,7)=13$ dan $D(2,2)=2+\min(13,+\infty)=15$.
- Di tujuan, $D(3,3)=3+\min(19,16)=\mathbf{19}$. Rekonstruksi balik menghasilkan jalur $(0,0)\to(1,0)\to(1,1)\to(1,2)\to(2,2)\to(3,2)\to(3,3)$ (langkah: **Bawah, Kanan, Kanan, Bawah, Bawah, Kanan**) dengan total $2+4+1+6+2+1+3=19$.
- Sebagai pembanding, strategi *greedy* lokal (selalu pilih tetangga kanan/bawah terkecil) dari $(1,2)$ akan memilih $(1,3)=2$ alih-alih $(2,2)=2$ lalu terjebak melewati $(2,3)=4$ sehingga totalnya $22$ (suboptimal).

> [!navigasi] Navigasi Subbab
> [[#1. Fondasi Dynamic Programming|Sebelumnya ke 1. Fondasi Dynamic Programming]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Coin Change, Rod Cutting, dan Knapsack|Selanjutnya ke 3. Coin Change, Rod Cutting, dan Knapsack]]

---

## 3. Coin Change, Rod Cutting, dan Knapsack

### 3.1 Minimum Coin Change

$$
C(0)=0,\qquad C(x)=\min_{c\in S,\ c\le x}\{1+C(x-c)\}.
$$

$S$ adalah himpunan denominasi positif yang bisa diambil berulang, $x$ adalah target sementara, dan $C(x)$ ialah jumlah koin minimum untuk membentuk $x$ secara tepat. Jika tidak ada pilihan yang bisa membentuk $x$, gunakan $+\infty$. Di setiap kandidat, $c$ adalah nilai satu koin yang dipilih dan $x-c$ adalah sisa target.

| $x$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| $C(x)$ untuk $S=\{1,3,4\}$ | 0 | 1 | 2 | 1 | 1 | 2 | 2 |

Pada $x=6$, memilih koin terakhir $1$, $3$, atau $4$ menghasilkan kandidat $3$, $2$, dan $3$. Pilih $3$ dan telusuri kembali $C(3)=1$, sehingga hasilnya $3+3$. Memilih koin terbesar terlebih dahulu menghasilkan $4+1+1$. Jika target maksimum $T$ dan ada $K$ jenis koin, tabel menggunakan waktu $O(TK)$ dan ruang $O(T)$. Simpan denominasi yang menang pada setiap state jika komposisi koin diminta.

### 3.2 Rod Cutting

$$
R(0)=0,\qquad R(\ell)=\max_{1\le t\le \ell}\{p_t+R(\ell-t)\}.
$$

$R(\ell)$ adalah pendapatan maksimum untuk batang sepanjang $\ell$, dan $p_t$ adalah harga satu potong dengan panjang $t$. Kandidat $t=\ell$ berarti menjual batang utuh. Transisi mencakup seluruh pilihan potongan pertama.

Pada UAS 2021, harga panjang 1–6 meter adalah $[20,30,70,75,80,100]$ ribu rupiah. Tabel $R(0),\ldots,R(6)$ memuat $[0,20,40,70,90,110,140]$. Untuk panjang 6, potongan pertama sepanjang 3 meter memberi $70+R(3)=140$. Untuk panjang 5, salah satu susunan optimal adalah $1+1+3$ dengan pendapatan $110$. Perhitungan seluruh panjang sampai $L$ memerlukan waktu $\Theta(L^2)$ jika semua panjang potongan tersedia, dan ruang $\Theta(L)$.

### 3.3 0/1 Knapsack

$$
V(i,w)=
\begin{cases}
0,&i=0,\\
V(i-1,w),&w_i>w,\\
\max\{V(i-1,w),\,v_i+V(i-1,w-w_i)\},&w_i\le w.
\end{cases}
$$

$V(i,w)$ ialah profit maksimum dengan mempertimbangkan $i$ item pertama dan kapasitas paling banyak $w$. Item ke-$i$ memiliki bobot $w_i$ dan profit $v_i$. Kedua kandidat membaca baris $i-1$ sehingga satu item hanya dapat dipilih sekali. Jika kapasitas berupa bilangan bulat $W$ dan ada $n$ item, tabulasi memakai $O(nW)$ waktu dan $O(nW)$ ruang. Biaya ini pseudopolinomial karena ukuran numerik kapasitas $W$ dapat lebih besar daripada jumlah bit yang diperlukan untuk menuliskannya.

Pada tabel satu dimensi, iterasikan kapasitas **menurun** untuk setiap item agar nilai yang dibaca masih berasal dari tahap sebelum item saat ini. Pada *coin change* yang mengizinkan pemakaian ulang, state sisa yang sudah terisi boleh digunakan kembali pada tahap yang sama.

> [!navigasi] Navigasi Subbab
> [[#2. Maximum Path Sum pada Grid|Sebelumnya ke 2. Maximum Path Sum pada Grid]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Matrix Chain Multiplication|Selanjutnya ke 4. Matrix Chain Multiplication]]

---

## 4. Matrix Chain Multiplication

### 4.1 Dimensi dan biaya perkalian

Jika $A$ berukuran $r\times s$ dan $B$ berukuran $s\times t$, maka $AB$ berukuran $r\times t$. Setiap elemen hasil adalah hasil kali titik antara satu baris dan satu kolom.

$$
(AB)_{ij}=\sum_{h=1}^{s}A_{ih}B_{hj},\qquad \text{biaya perkalian skalar}=rst.
$$

$i$ dan $j$ adalah indeks baris dan kolom hasil, $h$ menjelajahi dimensi bersama sebesar $s$, dan $rst$ menghitung $rt$ elemen hasil yang masing-masing memerlukan $s$ perkalian.

![[analgor-k9-perkalian-matriks-02.png]]

Bagian yang diarsir menunjukkan satu baris matriks $A$ dan satu kolom matriks $B$. Indeks bersama menghubungkan setiap pasangan elemen yang dikalikan. Hasil penjumlahan mengisi sel pada perpotongan baris dan kolom di $C$. Panjang bersama menentukan biaya per sel, sedangkan dimensi luar menentukan jumlah sel hasil.

Urutan matriks pada rantai tetap. Asosiativitas memungkinkan pengelompokan ulang, dan dimensi antara dapat mengubah biaya. Untuk $A_1(10\times100), A_2(100\times5), A_3(5\times50)$, pengelompokan $(A_1A_2)A_3$ membutuhkan $5\,000+2\,500=7\,500$ perkalian. Pengelompokan $A_1(A_2A_3)$ membutuhkan $25\,000+50\,000=75\,000$. Jumlah pengelompokan tanda kurung penuh untuk $n$ matriks adalah bilangan Catalan ke-$(n-1)$, yang tumbuh eksponensial.

### 4.2 State, pemisah, dan urutan diagonal

$$
m[i,j]=
\begin{cases}
0,&i=j,\\
\displaystyle\min_{i\le k<j}
\left(m[i,k]+m[k+1,j]+p_{i-1}p_kp_j\right),&i<j.
\end{cases}
$$

$m[i,j]$ adalah jumlah perkalian skalar minimum untuk $A_i\cdots A_j$. Matriks $A_i$ memiliki ukuran $p_{i-1}\times p_i$. Pemisah $k$ menempatkan $A_k$ di sisi kiri dan $A_{k+1}$ di sisi kanan. Kedua blok hasil berdimensi $p_{i-1}\times p_k$ dan $p_k\times p_j$, sehingga biaya perkalian terakhir adalah $p_{i-1}p_kp_j$. Jika salah satu blok belum optimal, ganti pengelompokannya dengan yang lebih murah. Dimensi blok tetap sama dan biaya akhir turun.

![[analgor-k9-mcm-dependensi-03.png]]

Pada ilustrasi dependensi PDF halaman 20, sumbu horizontal adalah indeks awal $i$ dan sumbu vertikal indeks akhir $j$. Sel berwarna menunjukkan pasangan interval kiri dan kanan untuk kandidat $k$ yang berbeda saat menghitung $m[2,5]$. Kedua interval selalu lebih pendek. Karena itu, isi diagonal panjang 1, lalu panjang 2, dan seterusnya sampai panjang $n$.

### 4.3 Contoh tabel dan rekonstruksi

| $i\backslash j$ | 1 | 2 | 3 |
|---|---:|---:|---:|
| 1 | 0 | 5.000 | 7.500 |
| 2 | — | 0 | 25.000 |
| 3 | — | — | 0 |

Untuk $m[1,3]$, kandidat $k=1$ bernilai $0+25\,000+50\,000=75\,000$. Kandidat $k=2$ bernilai $5\,000+0+2\,500=7\,500$. Simpan $s[1,3]=2$ karena pemisah itu menghasilkan biaya minimum. Jika beberapa kandidat seri, salah satu pemisah termurah cukup untuk membentuk satu jawaban optimal.

![[analgor-k9-mcm-tabel-pemisah-04.png]]

Tabel $s$ dari PDF halaman 25 menampilkan contoh rantai enam matriks. Kolom mendatar menandai $i$ dan baris vertikal menandai $j$. Tiga sel yang dilingkari menyimpan $s[1,6]=3$, $s[1,3]=1$, dan $s[4,6]=5$. Nilai pertama memisahkan rantai penuh menjadi dua. Dua nilai berikutnya memecah masing-masing cabang hingga interval tinggal satu matriks. Entri tabel menyimpan pemisah, sedangkan biaya optimum tinggal di tabel $m$.

```mermaid
flowchart TD
    A["Ambil interval i sampai j"] --> B{"Satu matriks?"}
    B -- Ya --> C["Kembalikan nama matriks"]
    B -- Belum --> D["Baca pemisah dari tabel s"]
    D --> E["Bangun ekspresi interval kiri"]
    D --> F["Bangun ekspresi interval kanan"]
    E --> G["Gabungkan dengan tanda kurung"]
    F --> G
```

Terdapat $n(n+1)/2$ interval, dan setiap interval panjang $q$ menguji $q-1$ pemisah. Total kandidat yang diperiksa adalah $\sum_{q=2}^{n}(n-q+1)(q-1)=\binom{n+1}{3}$, sehingga waktunya $\Theta(n^3)$ dan ruangnya $\Theta(n^2)$. Rekonstruksi dengan tabel $s$ mengunjungi $n$ daun dan $n-1$ simpul internal. Memoisasi dapat mengerjakan rumus yang sama dari target $m[1,n]$ dengan cache.

Sebagai contoh tambahan dari rangkuman, untuk dimensi $p=(4,10,3,12,20,7)$, kandidat pemisah terakhir berturut-turut bernilai $1\,630$, $1\,344$, $2\,280$, dan $1\,608$. Maka $s[1,5]=2$ dan hasilnya $(A_1A_2)((A_3A_4)A_5)$ dengan $1\,344$ perkalian skalar.

> [!navigasi] Navigasi Subbab
> [[#3. Coin Change, Rod Cutting, dan Knapsack|Sebelumnya ke 3. Coin Change, Rod Cutting, dan Knapsack]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Longest Common Subsequence|Selanjutnya ke 5. Longest Common Subsequence]]

---

## 5. Longest Common Subsequence

### 5.1 Definisi dan rekurensi

*Subsequence* (subsekuensi) mempertahankan urutan karakter asli, dengan kemungkinan melewatkan karakter di antaranya. Dari `ABCD`, `ACD` adalah subsekuensi. *Substring* mensyaratkan karakter yang bersebelahan. LCS mencari subsekuensi bersama terpanjang pada dua string.

$$
c[i,j]=
\begin{cases}
0,&i=0\text{ atau }j=0,\\
c[i-1,j-1]+1,&x_i=y_j,\\
\max\{c[i-1,j],c[i,j-1]\},&x_i\ne y_j.
\end{cases}
$$

$c[i,j]$ ialah panjang LCS bagi prefiks $X$ sepanjang $i$ dan prefiks $Y$ sepanjang $j$. $x_i$ dan $y_j$ adalah karakter terakhir dari masing-masing prefiks yang tidak kosong. Baris dan kolom nol mewakili prefiks kosong. Jika huruf terakhir cocok, tambahkan huruf itu pada salah satu LCS dari dua prefiks yang lebih pendek. Jika berbeda, setidaknya salah satu huruf terakhir tidak dipakai, sehingga ambil maksimum dari membuang satu karakter di salah satu prefiks.

### 5.2 Mengisi dan menelusuri tabel

| $X\backslash Y$ | $\varnothing$ | A | C | B | D |
|---|---:|---:|---:|---:|---:|
| $\varnothing$ | 0 | 0 | 0 | 0 | 0 |
| A | 0 | 1 | 1 | 1 | 1 |
| B | 0 | 1 | 1 | 2 | 2 |
| C | 0 | 1 | 2 | 2 | 2 |
| D | 0 | 1 | 2 | 2 | 3 |

Untuk $X=$ `ABCD` dan $Y=$ `ACBD`, nilai $c[4,4]=c[3,3]+1=3$ karena keduanya berakhir dengan D. Dari $(3,3)$, C dibandingkan dengan B. Nilai atas dan kiri sama-sama 2. Bergerak ke atas memungkinkan mengambil B, lalu A, sehingga hasil `ABD`. Bergerak ke kiri pada seri itu memungkinkan hasil `ACD`.

![[analgor-k9-lcs-rekonstruksi-05.png]]

Diagram rekonstruksi PDF halaman 47 memakai $X=$ `ABCBDAB` pada baris dan $Y=$ `BDCABA` pada kolom. Indeks baris dan kolom menyatakan panjang prefiks. Panah diagonal pada jalur penelusuran menandai karakter yang ditambahkan. Panah atas atau kiri membuang satu karakter dari salah satu prefiks. Dari pojok kanan bawah, karakter yang ditemukan melalui diagonal terbaca terbalik. Setelah dibalik, salah satu hasilnya `BCBA` dengan panjang 4.

### 5.3 Kompleksitas dan indeks dalam soal UAS

Untuk panjang string $m$ dan $n$, ada $(m+1)(n+1)$ sel termasuk kasus dasar. Sebanyak $mn$ sel interior masing-masing memerlukan kerja konstan, sehingga waktu $\Theta(mn)$ untuk input nonkosong. Jika hanya perlu panjang LCS, dua baris cukup dan string yang lebih pendek dapat dijadikan kolom untuk ruang $O(\min(m,n))$. Rekonstruksi dari tabel penuh menelusuri paling banyak $m+n$ langkah.

Pada UAS 2021, baris dan kolom menggunakan indeks karakter mulai dari 0. Indeks $-1$ berarti prefiks kosong. Konversi ke notasi catatan dilakukan dengan menambah 1 pada kedua indeks. Untuk `ATGCTGTC` dan `AAGGTC`, bujur sangkar kanan bawah berisi $4,4,4,5$ dalam urutan $a,b,c,d$, dan salah satu LCS adalah `AGGTC`.

> [!navigasi] Navigasi Subbab
> [[#4. Matrix Chain Multiplication|Sebelumnya ke 4. Matrix Chain Multiplication]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> **46 soal** mencakup 10 pilihan ganda dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]], 3 esai dari [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]], **3 esai simulasi *Minimum Path Sum* pada Grid dengan Penghalang**, dan 30 pilihan ganda dari [[Analgor/Soal/Latihan Soal K9 - Dynamic Programming.pdf|PDF Latihan Soal K9]]. Pilihan ganda langsung dikoreksi. Buka kunci untuk melihat pembahasan bertahap dan rubrik esai. Opsi kelima pada soal UAS 2021 nomor 5 terpotong di arsip.

![[Analgor/Soal/K9_Dynamic_Programming_Soal.html]]

> [!tip] Buka di Browser
> [Buka bank soal K9](../Soal/K9_Dynamic_Programming_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Longest Common Subsequence|Sebelumnya ke 5. Longest Common Subsequence]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    R["`**K9 Dynamic Programming**`"]
    R --> A["`**Fondasi DP**`"]
    R --> B["`**Jalur maksimum**`"]
    R --> C["`**Target dan kapasitas**`"]
    R --> D["`**Rantai matriks**`"]
    R --> E["`**LCS**`"]

    A --> A1["`**Upa-masalah**
    Satu state merangkum satu pertanyaan.
    Pakai kembali hasil yang sama.`"]
    A --> A2["`**Evaluasi**
    Memoisasi dari target.
    Tabulasi dari kasus dasar.`"]
    B --> B1["`**Pendahulu**
    Bandingkan sel atas dan kiri.
    Tambahkan nilai sel sekarang.`"]
    B --> B2["`**Rekonstruksi**
    Pilih pendahulu dengan total optimal.
    Balik urutan sel menuju tujuan.`"]
    C --> C1["`**Coin change dan rod cutting**
    Coba satu pilihan.
    Gunakan nilai optimal untuk sisa target.`"]
    C --> C2["`**0/1 Knapsack**
    Bandingkan ambil dan lewati.
    Kedua cabang memakai item sebelumnya.`"]
    D --> D1["`**Biaya per interval**
    Coba semua titik pemisah.
    Tambah biaya dua blok dan hasil kalinya.`"]
    D --> D2["`**Tabel m dan s**
    Isi menurut panjang interval.
    Baca s untuk membentuk tanda kurung.`"]
    E --> E1["`**Pasangan prefiks**
    Cocok berarti diagonal tambah satu.
    Jika berbeda, ambil maksimum atas dan kiri.`"]
    E --> E2["`**Urutan karakter**
    Telusuri dari pojok kanan bawah.
    Baca karakter diagonal secara terbalik.`"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
