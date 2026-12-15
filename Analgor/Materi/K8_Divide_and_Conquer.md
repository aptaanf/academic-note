---
title: "Divide and Conquer"
course: "Analisis Algoritme"
meeting: "K8"
tags:
  - course/analisis-algoritme
  - type/lecture-notes
  - semester-5
date_created: 2026-12-14
---

# K8 Divide and Conquer

> [!navigasi] Navigasi Materi
> **Sebelumnya** [[Sesi UTS_Analgor#📚 Pertemuan 7: Algoritme Pengurutan (Sorting)|K7 Algoritme Pengurutan]] · **Indeks mata kuliah** [[Sesi UTS_Analgor|Analisis Algoritme]] · **Selanjutnya** [[Analgor/Materi/Pertemuan 9 - Pengenalan_Dynamic_Programming.pptx|K9 Dynamic Programming (slide)]]

> [!abstract] Ringkasan Eksekutif
> *Divide and conquer* (bagi dan taklukkan) menyelesaikan persoalan dengan memecahnya menjadi upa-masalah sejenis, menyelesaikan kasus dasar atau melakukan rekursi, lalu menggabungkan hasilnya. MinMaks mengurangi jumlah perbandingan meskipun waktu tetap linear. *Merge Sort* dan *Quick Sort* sama-sama mengurutkan dua bagian, dengan biaya utama masing-masing pada penggabungan dan partisi. Pada pemasangan tromino, satu ubin tengah menjaga syarat rekursi di empat kuadran. Pada *Closest Pair*, strip di sekitar garis pemisah membatasi kandidat lintas sisi sehingga tahap penggabungan dapat berjalan dalam waktu linear.

**Sumber materi.** [[Analgor/Soal/pertemuan ke-8 divide and conquer.pptx|Slide kuliah Pertemuan 08]] (slide 7–51), [[Analgor/Materi/Responsi P8 Analgor Algoritma-Divide-and-Conquer (1).ppt|Slide responsi Pertemuan 08]] (slide 2–22), dan modul `08 Algoritma-Divide-and-Conquer.pdf` di folder materi Analisis Algoritme.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Paradigma dan Relasi Rekurensi|1. Paradigma dan Relasi Rekurensi]]
>   - [[#1.1 Divide, Conquer, dan Combine|1.1 Divide, Conquer, dan Combine]]
>   - [[#1.2 Teorema Master|1.2 Teorema Master]]
> - [[#2. Pencarian Minimum dan Maksimum|2. Pencarian Minimum dan Maksimum]]
>   - [[#2.1 Langkah MinMaks|2.1 Langkah MinMaks]]
>   - [[#2.2 Jumlah Perbandingan|2.2 Jumlah Perbandingan]]
> - [[#3. Merge Sort dan Quick Sort|3. Merge Sort dan Quick Sort]]
>   - [[#3.1 Merge Sort|3.1 Merge Sort]]
>   - [[#3.2 Quick Sort|3.2 Quick Sort]]
>   - [[#3.3 Perbandingan Pengurutan|3.3 Perbandingan Pengurutan]]
> - [[#4. Pemasangan Ubin Tromino|4. Pemasangan Ubin Tromino]]
>   - [[#4.1 Invarian Satu Petak Terisi|4.1 Invarian Satu Petak Terisi]]
>   - [[#4.2 Pembuktian dan Kompleksitas|4.2 Pembuktian dan Kompleksitas]]
> - [[#5. Pasangan Titik Terdekat|5. Pasangan Titik Terdekat]]
>   - [[#5.1 Jarak dan Pembagian Titik|5.1 Jarak dan Pembagian Titik]]
>   - [[#5.2 Strip dan Pemindaian Kandidat|5.2 Strip dan Pemindaian Kandidat]]
>   - [[#5.3 Contoh dan Kompleksitas|5.3 Contoh dan Kompleksitas]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Paradigma dan Relasi Rekurensi

### 1.1 Divide, Conquer, dan Combine

1. **Divide (membagi).** Bentuk upa-masalah sejenis dengan ukuran lebih kecil. Larik dapat dibagi berdasarkan indeks, papan berdasarkan kuadran, dan himpunan titik berdasarkan posisi.
2. **Conquer (menyelesaikan).** Selesaikan setiap upa-masalah secara rekursif. Pada kasus dasar, kerjakan langsung. Setiap pemanggilan harus memperkecil ukuran masukan agar rekursi berhenti.
3. **Combine (menggabungkan).** Gunakan solusi upa-masalah beserta informasi tambahan yang diperlukan untuk memperoleh solusi global. Contohnya, pemeriksaan pasangan lintas batas pada *Closest Pair* melengkapi dua solusi lokal.

![[analgor-k8-skema-rekursi-01.png]]

Diagram pada slide kuliah 8 menempatkan persoalan awal di puncak. Cabang ke bawah menyatakan pembagian menjadi dua persoalan sejenis yang lebih kecil. Di tingkat terbawah setiap persoalan dapat diselesaikan langsung. Cabang yang kembali ke atas mengalirkan hasil anak ke induknya. Penggabungan berlangsung setelah hasil yang diperlukan tersedia.

```mermaid
flowchart TD
    A["Terima persoalan"] --> B{"Kasus dasar?"}
    B -- Ya --> C["Selesaikan langsung"]
    B -- Belum --> D["Bagi menjadi upa-masalah"]
    D --> E["Selesaikan tiap upa-masalah"]
    E --> F["Gabungkan hasil"]
    C --> G["Kembalikan solusi"]
    F --> G
```

### 1.2 Teorema Master

Untuk pemanggilan rekursif yang jumlahnya tetap dan ukurannya seimbang, biaya dapat dimodelkan sebagai berikut.

$$
T(n)=aT(n/b)+f(n),\qquad T(n)=\Theta(1)\text{ untuk }n\le n_0.
$$

$T(n)$ adalah biaya untuk masukan ukuran $n$. $a\ge 1$ adalah jumlah upa-masalah, $b>1$ faktor pengecil ukuran, $f(n)$ biaya pembagian dan penggabungan di luar rekursi, dan $n_0$ ambang kasus dasar. Bentuk ini menyederhanakan pembulatan ukuran ke bawah atau ke atas.

Jika $f(n)=\Theta(n^d)$ untuk konstanta $d\ge 0$, bandingkan $d$ dengan $\log_b a$.

| Kondisi | Biaya total | Bagian yang menentukan |
|---|---|---|
| $d<\log_b a$ | $\Theta(n^{\log_b a})$ | Tingkat dekat daun |
| $d=\log_b a$ | $\Theta(n^d\log n)$ | Tiap tingkat menyumbang biaya seorde |
| $d>\log_b a$ | $\Theta(n^d)$ | Tingkat dekat akar |

Pada tingkat $i$ tersedia $a^i$ simpul berukuran sekitar $n/b^i$. Jika kerja lokal berbentuk polinomial, biaya tingkat $i$ sebanding dengan $n^d(a/b^d)^i$. Ini menjelaskan mengapa rasio $a/b^d$ menentukan tingkat mana yang menyumbang biaya terbesar. Rekurensi yang mengurangi ukuran sebesar satu tiap langkah, seperti kasus terburuk *Quick Sort*, dapat dijumlahkan langsung.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Pencarian Minimum dan Maksimum|Selanjutnya ke Pencarian Minimum dan Maksimum]]

---

## 2. Pencarian Minimum dan Maksimum

### 2.1 Langkah MinMaks

Diberikan larik tak terurut berisi $n\ge 1$ bilangan. Kembalikan nilai minimum dan maksimum sekaligus. Dua pemindaian terpisah memakai $n-1$ perbandingan untuk minimum dan $n-1$ untuk maksimum.

Pada versi rekursif, satu elemen sekaligus menjadi minimum dan maksimum. Dua elemen cukup dibandingkan sekali untuk menentukan keduanya. Untuk ukuran lebih besar, bagi rentang indeks menjadi dua. Hasil minimum dari kedua bagian dibandingkan satu kali dan hasil maksimum juga dibandingkan satu kali.

![[analgor-k8-minmaks-02.png]]

Diagram pada slide kuliah 14 membagi sembilan elemen menjadi empat elemen di kiri dan lima di kanan. Kedua bagian mengembalikan pasangan $(4,23)$ dan $(1,35)$. Di tahap *combine*, nilai minimum kiri hanya perlu dibandingkan dengan minimum kanan dan maksimum kiri dengan maksimum kanan. Setiap kandidat dari satu bagian sudah mewakili seluruh bagian tersebut.

```text
MinMaks(A, lo, hi):
    jika lo = hi:
        kembalikan (A[lo], A[lo])
    jika hi = lo + 1:
        jika A[lo] ≤ A[hi]:
            kembalikan (A[lo], A[hi])
        kembalikan (A[hi], A[lo])

    mid ← floor((lo + hi) / 2)
    (minKiri, maksKiri) ← MinMaks(A, lo, mid)
    (minKanan, maksKanan) ← MinMaks(A, mid + 1, hi)
    kembalikan (min(minKiri, minKanan), max(maksKiri, maksKanan))
```

Untuk $A=[7,2,9,4]$, pasangan kiri $[7,2]$ memberi $(2,7)$ dan pasangan kanan $[9,4]$ memberi $(4,9)$. Penggabungannya menghasilkan $(2,9)$. Pembuktian mengikuti induksi pada ukuran larik. Kasus dasar benar dengan inspeksi atau satu perbandingan. Apabila kedua pemanggilan rekursif benar, nilai ekstrem larik awal pasti merupakan salah satu ekstrem kedua bagiannya.

### 2.2 Jumlah Perbandingan

Untuk $n=2^k$ dengan $k\ge 1$, rekurensi jumlah perbandingan berupa

$$
C(1)=0,\qquad C(2)=1,\qquad C(n)=2C(n/2)+2\text{ untuk }n>2.
$$

$C(n)$ menghitung perbandingan antarelemen pada larik berukuran $n$. Faktor $2$ di depan rekursi menyatakan dua bagian. Suku $+2$ menghitung dua perbandingan ketika hasil kedua bagian digabung.

Pohon dengan $n/2$ daun berukuran dua memiliki $n/2-1$ simpul internal. Dengan demikian,

$$
C(n)=\frac n2+2\left(\frac n2-1\right)=\frac{3n}{2}-2.
$$

Suku $n/2$ menghitung satu perbandingan per daun, sedangkan suku kedua menghitung dua perbandingan per simpul internal. Pada contoh empat elemen, MinMaks memakai $4$ perbandingan dan dua pemindaian memakai $6$. Untuk panjang lain, gunakan ukuran anak $\lfloor n/2\rfloor$ dan $\lceil n/2\rceil$ pada rekurensi. Teorema Master memberi $\Theta(n)$ untuk model seimbang karena biaya gabung konstan dan $\log_2 2=1$. Jadi, keuntungan MinMaks ada pada jumlah perbandingan.

> [!navigasi] Navigasi Subbab
> [[#1. Paradigma dan Relasi Rekurensi|Sebelumnya ke Paradigma dan Relasi Rekurensi]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Merge Sort dan Quick Sort|Selanjutnya ke Merge Sort dan Quick Sort]]

---

## 3. Merge Sort dan Quick Sort

### 3.1 Merge Sort

*Merge Sort* membagi larik di tengah indeks. Larik kosong atau berukuran satu sudah terurut. Setelah kedua bagian diurutkan secara rekursif, *merge* (penggabungan) membandingkan elemen terdepan dari tiap bagian, memindahkan elemen lebih kecil ke hasil, dan melanjutkan dari posisi berikutnya. Apabila satu bagian habis, tambahkan sisa bagian lainnya. Ambil elemen kiri saat seri untuk mempertahankan urutan relatif elemen bernilai sama (*stability*).

![[analgor-k8-merge-sort-03.png]]

Diagram pada slide kuliah 24 memperlihatkan bahwa posisi tengah membatasi dua bagian sebelum keduanya terurut. Hasil kiri dan kanan kemudian masuk ke operasi *merge*. Karena tiap bagian telah terurut, kandidat minimum berikutnya selalu berada di salah satu dari dua posisi terdepan.

Contohnya, pada penggabungan $[2,7]$ dan $[4,9]$, hasil berturut-turut menerima $2$, $4$, dan $7$. Bagian kiri habis, lalu $9$ disalin sehingga hasilnya $[2,4,7,9]$.

$$
T_{\mathrm{merge}}(n)=2T_{\mathrm{merge}}(n/2)+\Theta(n)
=\Theta(n\log n).
$$

$T_{\mathrm{merge}}(n)$ adalah waktu *Merge Sort* untuk $n$ elemen pada model pembagian seimbang. $\Theta(n)$ menyatakan biaya penggabungan ketika seluruh elemen dibaca atau disalin. Implementasi larik dengan penyangga bersama memakai penyimpanan tambahan $\Theta(n)$.

### 3.2 Quick Sort

*Quick Sort* menggunakan nilai acuan (*pivot*) untuk mempartisi larik. Dengan pemindaian dua arah dari slide kuliah 36, gerakkan penunjuk kiri sampai bertemu elemen $\ge p$, dan penunjuk kanan sampai bertemu elemen $\le p$. Selama posisi penunjuk belum bersilangan, tukarkan kedua elemen, lalu geser keduanya. Geser kedua penunjuk juga ketika nilainya sama agar proses selalu maju. Sesudah partisi, urutkan kedua rentang secara rekursif. Pemindaian dua arah ini cukup menjamin relasi nilai antarbagiannya, sehingga tidak perlu mencari posisi final pivot untuk menggabungkan hasil.

![[analgor-k8-quicksort-partisi-04.png]]

Diagram pada slide kuliah 35 melingkari pivot $9$. Sesudah partisi, nilai yang lebih kecil berada di kiri pivot dan $220$ serta $10$ berada di kanan. Partisi membangun batas nilai antara dua bagian. Setelah rekursi menyelesaikan keterurutan di dalam tiap bagian, batas nilai tersebut membuat keseluruhan rentang terurut tanpa operasi *merge*.

Misalnya, $A=[7,2,5,9,1]$ dengan pivot $p=5$. Penunjuk kiri berhenti pada $7$ dan kanan pada $1$. Setelah pertukaran, larik menjadi $[1,2,5,9,7]$. Kedua penunjuk selanjutnya bertemu pada $5$ lalu melampauinya. Pengurutan rekursif hanya perlu menyelesaikan rentang $[1,2]$ dan $[9,7]$, sehingga hasil akhir $[1,2,5,7,9]$.

$$
\begin{aligned}
T_{\mathrm{seimbang}}(n)
  &=2T_{\mathrm{seimbang}}(n/2)+\Theta(n)=\Theta(n\log n),\\
T_{\mathrm{terburuk}}(n)
  &=T_{\mathrm{terburuk}}(n-1)+\Theta(n)=\Theta(n^2).
\end{aligned}
$$

$T_{\mathrm{seimbang}}(n)$ adalah waktu yang merepresentasikan pembagian seimbang dan $T_{\mathrm{terburuk}}(n)$ waktu ketika satu cabang menyusut satu elemen per langkah. Suku $\Theta(n)$ menyatakan kerja partisi. Pada pembagian seimbang, ada sekitar $\log_2 n$ tingkat dengan kerja total linear per tingkat. Pada pembagian ekstrem, biaya partisi dijumlahkan dari ukuran $n$ sampai ukuran dasar. Pivot pertama atau terakhir pada larik yang sudah terurut dapat menghasilkan pembagian ekstrem. Pada elemen berbeda dengan pivot yang dipilih seragam acak, ekspektasi waktunya $\Theta(n\log n)$.

### 3.3 Perbandingan Pengurutan

| Aspek | Merge Sort (larik) | Quick Sort (partisi langsung di larik) |
|---|---|---|
| Pembagian | Tengah indeks | Hasil partisi terhadap pivot |
| Tahap dengan kerja linear | *Combine* | *Divide* |
| Waktu terburuk | $\Theta(n\log n)$ | $\Theta(n^2)$ |
| Stabilitas | Stabil jika mendahulukan bagian kiri saat seri | Pertukaran standar dapat mengubah urutan elemen setara |

> [!navigasi] Navigasi Subbab
> [[#2. Pencarian Minimum dan Maksimum|Sebelumnya ke Pencarian Minimum dan Maksimum]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Pemasangan Ubin Tromino|Selanjutnya ke Pemasangan Ubin Tromino]]

---

## 4. Pemasangan Ubin Tromino

### 4.1 Invarian Satu Petak Terisi

Papan berukuran $2^k\times 2^k$ memiliki satu petak yang sudah terisi ubin tunggal. Tutup seluruh petak lainnya dengan tromino berbentuk L. Setiap tromino mencakup tiga petak dari satu blok $2\times 2$. Ubin dapat diputar sesuai posisi petak yang harus dibiarkan kosong untuk tahap rekursif.

![[analgor-k8-tromino-kuadran-05.png]]

Garis tengah pada diagram modul halaman 8 membagi papan menjadi empat kuadran. Petak hitam menunjukkan ubin tunggal awal dan tiga petak abu-abu menunjukkan tromino pusat. Empat petak terdalam, masing-masing dari satu kuadran, membentuk satu blok $2\times 2$. Letakkan tromino pusat pada tiga petak yang berasal dari kuadran tanpa ubin tunggal. Setelah itu tiap kuadran memiliki tepat satu petak terisi, baik dari ubin tunggal awal maupun dari tromino pusat. Keempat kuadran kini memenuhi prasyarat yang sama seperti papan awal.

```mermaid
flowchart TD
    A["Papan dengan satu petak terisi"] --> B{"Sisi papan satu?"}
    B -- Ya --> C["Papan selesai"]
    B -- Belum --> D["Temukan kuadran petak terisi"]
    D --> E["Tempatkan tromino di tiga petak pusat lain"]
    E --> F["Terapkan rekursi pada empat kuadran"]
```

### 4.2 Pembuktian dan Kompleksitas

Basis $k=0$ berupa papan $1\times 1$ yang sudah tertutup. Untuk $k>0$, tromino pusat menjaga invarian satu petak terisi pada setiap kuadran. Hipotesis induksi menutup sisa petak di masing-masing kuadran. Karena kuadrannya saling lepas dan setiap subpapan mempertahankan petak yang sudah terisi, seluruh papan tertutup tanpa tumpang tindih. Sebagai contoh, pada papan $4\times4$, satu tromino menutup pusat dan empat lainnya menutup empat subpapan $2\times2$, sehingga totalnya lima.

$$
M(k)=\frac{4^k-1}{3},\qquad
T_{\mathrm{ubin}}(s)=4T_{\mathrm{ubin}}(s/2)+\Theta(1)=\Theta(s^2).
$$

$M(k)$ adalah jumlah tromino karena papan memuat $4^k$ petak dan satu di antaranya sudah terisi. $s=2^k$ adalah panjang sisi. $T_{\mathrm{ubin}}(s)$ adalah waktu untuk menghasilkan seluruh posisi ubin. Dengan merepresentasikan kuadran lewat batas koordinat, satu pemanggilan cukup melakukan kerja konstan di luar rekursi. Waktunya setara linear terhadap jumlah petak papan.

> [!navigasi] Navigasi Subbab
> [[#3. Merge Sort dan Quick Sort|Sebelumnya ke Merge Sort dan Quick Sort]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Pasangan Titik Terdekat|Selanjutnya ke Pasangan Titik Terdekat]]

---

## 5. Pasangan Titik Terdekat

### 5.1 Jarak dan Pembagian Titik

Masukan *Closest Pair* berupa $n\ge 2$ titik pada bidang. Cari dua titik yang meminimalkan jarak Euclidean.

$$
\operatorname{dist}(p,q)=\sqrt{(x_p-x_q)^2+(y_p-y_q)^2}.
$$

$p=(x_p,y_p)$ dan $q=(x_q,y_q)$ adalah dua titik. $x$ merepresentasikan absis, $y$ ordinat, dan $\operatorname{dist}(p,q)$ jarak lurus antar titik. Jika hanya perlu membandingkan jarak, kuadrat jaraknya memberikan urutan yang sama.

Enumerasi semua pasangan memeriksa $\binom n2=n(n-1)/2$ kandidat sehingga waktunya $\Theta(n^2)$. Dengan *divide and conquer*, urutkan titik berdasarkan $x$, lalu belah menurut peringkat menjadi dua kelompok yang hampir sama besar. Pertahankan juga urutan $y$ dalam tiap kelompok. Untuk dua atau tiga titik, periksa semua pasangan secara langsung. Jika beberapa titik memiliki $x$ yang sama, tetapkan keanggotaan berdasarkan identitas atau peringkat agar pembagian urutan $x$ dan $y$ konsisten.

### 5.2 Strip dan Pemindaian Kandidat

Gabungkan hasil minimum dari kedua sisi menjadi batas awal $\delta$.

$$
\delta=\min(d_L,d_R),\qquad
S_{\mathrm{strip}}=\{p:\lvert x_p-x_m\rvert<\delta\}.
$$

$d_L$ dan $d_R$ adalah jarak minimum di bagian kiri dan kanan. $x_m$ adalah absis garis pemisah vertikal. $S_{\mathrm{strip}}$ memuat titik dengan jarak horizontal dari garis kurang dari $\delta$. $\delta$ sekaligus merupakan jarak terbaik yang sudah ditemukan. Jika sudah bernilai nol, hasilnya optimal.

![[analgor-k8-closest-pair-strip-06.png]]

Pada diagram modul halaman 19, arah mendatar menyatakan absis $x$ dan arah tegak menyatakan ordinat $y$. Garis utuh adalah pemisah $L$. Panah $d_1$ dan $d_2$ menunjukkan jarak minimum lokal. Dua garis putus-putus membatasi strip selebar $2\delta$, yaitu zona selebar $\delta$ di masing-masing sisi $L$. Bila salah satu titik berada di luar strip, selisih absis pasangan lintas sisi sudah mencapai setidaknya $\delta$. Di dalam strip, syarat $\lvert y_p-y_q\rvert<\delta$ juga harus terpenuhi untuk memperbaiki solusi lokal. Memeriksa pasangan dalam strip memungkinkan algoritme menemukan jarak minimum yang terlewat oleh kedua pemanggilan rekursif.

Dalam daftar strip yang sudah terurut menurut $y$, bandingkan satu titik dengan titik berikutnya selama selisih ordinatnya masih di bawah batas. Batas aman yang umum adalah tujuh penerus. Pada pita setinggi $\delta$ di atas sebuah titik, setiap sisi membentuk wilayah $\delta\times\delta$. Bagilah masing-masing sisi menjadi empat sel berukuran $\delta/2\times\delta/2$. Di satu sisi, dua titik dalam sel yang sama akan berjarak kurang dari $\delta$, bertentangan dengan hasil rekursi. Ada paling banyak delapan titik termasuk titik awal di kedua wilayah itu.

Slide responsi membahas pemeriksaan dari satu titik ke **sisi seberang** dalam rentang $y_p\pm\delta$. Persegi panjang kandidat berukuran $\delta\times2\delta$ dapat dibagi menjadi enam sel berukuran $\delta/2\times2\delta/3$. Diagonal tiap sel $5\delta/6$, sehingga satu sel berisi maksimal satu titik sisi seberang. Ini memberi batas enam kandidat pada cara perhitungan tersebut.

### 5.3 Contoh dan Kompleksitas

Misalkan titik kiri $\{(0,0),(2,2),(3,0)\}$ dan kanan $\{(4,0),(6,2),(8,0)\}$, dengan $x_m=3{,}5$. Jarak minimum kiri adalah $\sqrt5$ dan minimum kanan $\sqrt8$, sehingga $\delta=\sqrt5$. Titik $(3,0)$ dan $(4,0)$ berada dalam strip dan berjarak $1$. Jadi, pasangan terdekat justru melintasi garis pemisah.

$$
T_{\mathrm{pair}}(n)=2T_{\mathrm{pair}}(n/2)+\Theta(n)
=\Theta(n\log n).
$$

$T_{\mathrm{pair}}(n)$ adalah biaya rekursi untuk $n$ titik dengan daftar terurut yang telah tersedia. $\Theta(n)$ meliputi pemisahan daftar $y$, seleksi strip, serta pemeriksaan kandidat dengan banyak perbandingan terbatas per titik. Pengurutan awal memerlukan $\Theta(n\log n)$, sehingga orde waktunya tetap sama. Apabila strip diurutkan ulang pada setiap pemanggilan, biaya gabung terburuk bisa menjadi $\Theta(n\log n)$ per simpul berukuran $n$, dan total terburuk naik menjadi $\Theta(n\log^2 n)$.

> [!navigasi] Navigasi Subbab
> [[#4. Pemasangan Ubin Tromino|Sebelumnya ke Pemasangan Ubin Tromino]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> Latihan memuat lima soal pilihan ganda (nomor 1–5) dari [[Analgor/Soal/UAS Analisis Algoritme 2021.pdf|UAS Analisis Algoritme 2021]] dan satu esai MinMaks (nomor 1) dari [[Analgor/Soal/UAS Analisis Algoritme 2022.pdf|UAS Analisis Algoritme 2022]]. Pilihan kelima pada soal nomor 5 terpotong dalam arsip. Pilihan ganda dikoreksi saat opsi dipilih. Pembahasan tersedia per soal, beserta rubrik untuk esai.
> Latihan tambahan memuat 30 soal pilihan ganda dari [[Analgor/Soal/Latihan Soal K8 - Divide & Conquer.pdf|PDF Latihan Soal K8]], dengan kunci dan pembahasan di HTML.

![[Analgor/Soal/K8_Divide_and_Conquer_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal K8](../Soal/K8_Divide_and_Conquer_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Pasangan Titik Terdekat|Sebelumnya ke Pasangan Titik Terdekat]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    K["`**K8 Divide and Conquer**`"]
    K --> A["`**Paradigma dan rekurensi**`"]
    K --> B["`**MinMaks**`"]
    K --> C["`**Pengurutan**`"]
    K --> D["`**Pemasangan tromino**`"]
    K --> E["`**Pasangan titik terdekat**`"]

    A --> A1["`**Rekursi**
    Bagi hingga kasus dasar.
    Gabungkan solusi anak.`"]
    A --> A2["`**Teorema Master**
    Bandingkan eksponen kerja lokal
    dengan logaritma jumlah cabang.`"]

    B --> B1["`**Kasus dasar**
    Satu elemen tanpa perbandingan.
    Dua elemen cukup sekali.`"]
    B --> B2["`**Gabungkan ekstrem**
    Dua perbandingan per simpul internal.
    Untuk n pangkat dua, total 3n/2 − 2.`"]

    C --> C1["`**Merge Sort**
    Bagi pada tengah indeks.
    Gabungkan dua larik terurut.`"]
    C --> C2["`**Quick Sort**
    Partisi menurut pivot.
    Pembagian timpang bisa kuadratik.`"]

    D --> D1["`**Tromino pusat**
    Isi tiga petak pusat dari
    kuadran tanpa petak terisi.`"]
    D --> D2["`**Invarian**
    Tiap kuadran punya satu petak terisi.
    Rekursi berhenti pada sisi satu.`"]

    E --> E1["`**Solusi lokal**
    Ambil jarak minimum dari dua sisi.
    Gunakan nilai itu sebagai batas strip.`"]
    E --> E2["`**Solusi lintas sisi**
    Pindai strip dengan urutan y.
    Cek sejumlah tetap kandidat per titik.`"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sesi UTS_Analgor|Halaman Utama Analisis Algoritme]]
