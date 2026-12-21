# Bab 8: Analisis Komponen Utama (AKU / PCA)

> [!summary] Fase 0 — PETA PRIORITAS Bab ini membahas teknik **Kompresi Data**. Kita belajar bagaimana mereduksi dimensi data yang berukuran raksasa menjadi sangat kecil, tanpa menghilangkan informasi penting di dalamnya.
> 
> |Topik|Tingkat Kepentingan|Alasan Singkat|
> |---|---|---|
> |**Motivasi & Ide Dasar**|🔴 WAJIB PAHAM|Fondasi logika mengapa PCA diciptakan (mengatasi masalah _high-dimensionality_).|
> |**Formulasi & Lagrange**|🟡 PENTING|Menerjemahkan logika variasi maksimal ke dalam persamaan matriks (Kovarians).|
> |**SOP Perhitungan PCA**|🔴 WAJIB PAHAM|4 langkah mutlak mengeksekusi PCA dan cara menentukan jumlah dimensi (proporsi Eigenvalue).|

---

## Fase 1 — PENJELASAN PER BAGIAN

### 1. Motivasi Analisis Komponen Utama [1, 2]

**🌱 Latar Belakang**

Di era modern, komputer sering berhadapan dengan data berdimensi sangat besar. Contoh nyata: Sistem **Face Recognition** (Pengenalan Wajah) [1].

Sebuah citra wajah berukuran 150x100 piksel bagi komputer adalah sebuah matriks data dengan **15.000 dimensi** (ditulis $x = [x_1, x_2, \dots, x_{15000}]$) [1].

> [!danger] Problem Memproses data 15.000 dimensi untuk ribuan wajah akan membuat **waktu operasi sangat lambat** dan **memori penyimpanan membengkak** [2].

**💡 Solusi PCA:**

Vektor input raksasa tersebut harus **ditransformasi ke ruang dimensi yang jauh lebih kecil**, tetapi informasi penting (ciri wajah) tetap harus dipertahankan [1, 2].

**🖼️ Bedah Visual (Grafik 3D PCA):**

Pada slide awal, terdapat grafik 3D di mana titik-titik data melayang di ruang 3 dimensi [1]. PCA menciptakan sebuah "papan datar" (Bidang 2D) bernama `PC 1` dan `PC 2`, lalu menangkap bayangan titik-titik tersebut ke atas papan datar tersebut [1]. Titik-titik menjadi 2D, tapi kelompok warnanya tidak saling menabrak!

_(Koneksi: Bagaimana cara komputer tahu sudut mana yang paling bagus untuk meletakkan papan datar tersebut? Kita gunakan analogi di bagian berikutnya.)_

---

### 2. Aturan Emas PCA: Variansi Maksimal [2, 3]

**📖 Penjelasan Utama**

Untuk mereduksi dimensi tanpa menghilangkan informasi, aturan mutlaknya adalah: **Pilih sudut pandang transformasi yang menghasilkan sebaran/rentang data (Variansi) paling besar.**

**🖼️ Bedah Visual (Ilustrasi Scatter Plot 2D ke 1D):**

Terdapat 6 objek (titik) yang tersebar miring pada sumbu X1 dan X2 [2]. Kita ingin mereduksinya menjadi 1 nilai saja. Diberikan 3 rumus transformasi:

- **Transformasi Q:** Menghasilkan nilai `0.0` untuk semua objek [2]. _(BURUK: Informasi hilang, kita tidak bisa membedakan objek 1 dan objek 6)._
- **Transformasi P:** Menghasilkan nilai rentang dari `3.6` hingga `27.0` [2]. _(BAIK: Jarak antar objek sangat lebar, ciri khas masing-masing objek selamat)._

_(Koneksi: Logika "mencari rentang terbesar" ini sekarang harus kita terjemahkan ke dalam bahasa matriks agar bisa dihitung oleh komputer.)_

---

### 3. Formulasi Matematis & Solusi Lagrange [3-5]

**🔢 Bedah Rumus**

Data awal kita adalah vektor $x$ berdimensi $p$. Kita ingin mentransformasikannya menjadi data baru $y$ menggunakan vektor bobot $a$ [3]:

$$y = a^T x$$

Karena kita ingin variansi yang maksimal, maka tujuan optimisasinya adalah:

**Maksimumkan:** $Var(y) = a^T \Sigma a$

**Kendala:** $a^T a - 1 = 0$ (panjang vektor bobot harus dibatasi agar adil) [4]

_(Keterangan: $\Sigma$ adalah Matriks Kovarians dari data asli [3])_

**Solusi Teorema Pengganda Lagrange [5]:**

Dengan menggunakan kalkulus (menurunkan fungsi dan menyamakannya dengan nol), ditemukan rumus sakti:

$$\Sigma a = \lambda a$$

- **$a$ (Eigenvector):** Arah/bobot transformasi yang kita cari [5].
- **$\lambda$ (Eigenvalue):** Nilai Ragam/Variansi ($Var(y) = \lambda$). Karena kita mencari variansi terbesar, maka kita **wajib memilih Eigenvalue yang paling besar** [5].

_(Koneksi: Berbekal rumus sakti ini, kita bisa menyusun SOP untuk menghitung PCA di dunia nyata.)_

---

### 4. Mekanisme Perhitungan (SOP PCA) [6, 7]

**📖 Penjelasan Utama**

Jika diminta melakukan koding PCA, ikuti 4 tahap ini secara berurutan [6, 7]:

1. **Tahap 1:** Hitung Matriks Kovarians ($C$) dari data mentah $X$ [6].
2. **Tahap 2:** Hitung **Eigenvector** dan **Eigenvalue** dari matriks $C$ [6].
3. **Tahap 3:** Urutkan Eigenvalue dari terbesar ke terkecil. Pilih $q$ buah vektor yang bersesuaian dengan $q$ Eigenvalue terbesar [7].
4. **Tahap 4:** Pastikan $q$ yang dipilih memenuhi target **Proporsi Keragaman** [7].

> [!tip] Rumus Proporsi Keragaman
> 
> $$\frac{\lambda_1 + \lambda_2 + \dots + \lambda_q}{\text{Total Seluruh } \lambda} \times 100% > \text{Target (misal 80% atau 95%)}$$

---

### 5. Contoh Kasus & Evaluasi [7, 8]

**🌍 Studi Kasus Data**

Diketahui sebuah data berdimensi 4 menghasilkan 4 Eigenvalue [7]:

- $\lambda_1 = 2.5991$
- $\lambda_2 = 1.0949$
- $\lambda_3 = 0.2160$
- $\lambda_4 = 0.0900$

_(Total seluruh Eigenvalue = 4.0000)_

**Pertanyaan:** Berapa komponen yang diambil jika target informasinya adalah 95%? [7]

**Penyelesaian:** Kita jumlahkan Eigenvalue dari yang terbesar:

$$\frac{2.5991 + 1.0949 + 0.2160}{4.0000} \times 100% = \frac{3.91}{4.0000} = 97.75%$$

Karena $97.75%$ sudah melebihi batas $95%$, maka kita memutuskan untuk mempertahankan **3 komponen (dimensi) saja** [7].

---

## Fase 2 — PENUTUP BAB

> [!example] 🗺️ Benang Merah Alur Logika
> 
> `Masalah Dimensi Raksasa` $\rightarrow$ `Ide: Cari Variansi/Sebaran Terbesar` $\rightarrow$ `Solusi Kalkulus (Lagrange)` $\rightarrow$ `Mendapatkan Eigenvalue & Eigenvector` $\rightarrow$ `Pilih Eigenvalue Terbesar Sesuai Proporsi` $\rightarrow$ `Data Berhasil Dikompresi!`

---

**🧠 3 Konsep yang Wajib Diingat:**

1. **PCA Tidak Membuang Variabel:** PCA _melebur_ variabel lama menjadi dimensi baru (kombinasi linear). Kolom "Tinggi" dan "Berat" tidak dibuang, tapi disatukan menjadi komponen "Ukuran Tubuh".
2. **Kekuatan Matriks Kovarians:** Seluruh rahasia PCA terletak pada Matriks Kovarians ($\Sigma$). Matriks inilah yang merekam hubungan antar data sebelum dibongkar.
3. **Makna $\lambda$ (Eigenvalue):** Bertindak sebagai "baterai informasi". Semakin besar angkanya, semakin banyak ciri khas data asli yang berhasil diselamatkan oleh dimensi tersebut.

---

**⚠️ Kesalahan Umum (Hati-hati!):**

- **Kesalahan:** Mengurutkan Eigenvalue secara acak.
- **Perbaikan:** Eigenvalue mutlak harus diurutkan dari nilai yang paling besar ke yang paling kecil. Memilih angka yang kecil sama saja dengan mempertahankan data sampah (noise).


# Bab 10: Penguraian Nilai Singular (SVD) untuk Kompresi Citra

> [!summary] Fase 0 — PETA PRIORITAS
> Bab ini secara keseluruhan membahas penerapan **SVD (Singular Value Decomposition)** di dunia nyata, yaitu untuk **mengompresi/mengecilkan ukuran foto digital**. Tujuannya adalah menghemat kapasitas memori tanpa merusak bentuk asli objek di dalam gambar.
> 
> | Topik | Tingkat Kepentingan | Alasan Singkat |
> |---|---|---|
> | **Motivasi & Bukti Visual** | 🟡 PENTING | Membuktikan bahwa membuang data tidak selalu menghancurkan gambar (Citra Lena & Mobil Polisi). |
> | **Formulasi & Dekompresi** | 🔴 WAJIB PAHAM | Rumus cara komputer membongkar matriks piksel dan merakitnya kembali. |
> | **Metrik Evaluasi (MSE & PSNR)** | 🔴 WAJIB PAHAM | Alat ukur mutlak untuk menilai tingkat error dan kejernihan gambar hasil kompresi. |

---

## Fase 1 — PENJELASAN PER BAGIAN

### 1. Motivasi dan Ide Dasar Kompresi Citra
**🌱 Latar Belakang:**
Bagi komputer, sebuah citra (foto) beresolusi $m \times n$ mutlak dibaca sebagai sebuah **tabel matriks raksasa** yang berisi angka-angka tingkat kecerahan warna (0 hingga 255). Karena ukurannya sangat besar, kita perlu membuang sebagian angka tersebut agar memori (MB) yang digunakan menjadi jauh lebih kecil.

**🖼️ Bukti Visual (Citra Lena & Mobil Polisi):**
SVD membongkar gambar menjadi ratusan lapisan. Kita tidak perlu menyimpan 100% lapisan tersebut. Kita cukup menggunakan sebagian kecil lapisan terpenting saja (disebut parameter *rank* atau $k$ atau $r$).
- Jika *rank* terlalu kecil ($r=5$), gambar hancur berkotak-kotak (*pixelated*).
- Namun jika *rank* dinaikkan ke level optimal (misal $r=128$), gambar kembali terlihat jernih dan detailnya sangat bisa dikenali mata manusia.

---

### 2. Formulasi Matematis SVD & Dekompresi
**📖 Teorema Dekomposisi:**
Matriks gambar mentah $X$ (ukuran $m \times n$) dibongkar menjadi 3 komponen penyusun:
$$X = U \cdot L \cdot A^T$$

**Standar Operasional Prosedur (SOP):**
1. Hitung matriks hubungan antar piksel: $C = X^T \cdot X$.
2. Cari **Eigenvalue** ($\lambda$) dan **Eigenvector** dari $C$. 
   - **Krusial:** Selalu urutkan dari **Eigenvalue yang paling raksasa** (karena ia menyimpan bentuk utama gambar). Eigenvalue kecil hanya menyimpan *noise* atau detail tak penting.
   - Eigenvalue diakar-kuadratkan lalu masuk ke **Matriks $L$**.
   - Eigenvector masuk ke **Matriks $A$**.
3. Hitung koordinat **Matriks $U$** dengan rumus $u_i = \frac{1}{\sqrt{\lambda_i}} X \cdot a_i$.

> [!info] Rumus Penghematan Data
> Jika kita hanya menggunakan jumlah *rank* sebanyak $r$, maka total data yang disimpan di memori menyusut drastis menjadi:
> **$\text{Data Tersimpan} = r \times (m + n + 1)$**

---

### 3. Alat Ukur Evaluasi: MSE dan PSNR
Saat gambar dirakit ulang (dekompresi), kita wajib menilai kualitasnya menggunakan 2 rumus metrik mutlak:

> [!danger] MSE (Mean Squared Error) — Mengukur Kerusakan
> Mengukur rata-rata selisih kesalahan warna antara piksel asli dan hasil kompresi.
> $$ MSE = \frac{\sum \sum [X(x,y) - X'(x,y)]^2}{m \times n} $$
> **Aturan:** Semakin **KECIL** angka MSE (mendekati 0), gambar semakin **BAGUS**.

> [!success] PSNR (Peak Signal to Noise Ratio) — Mengukur Kejernihan
> Membandingkan kekuatan sinyal gambar terhadap derau/kerusakannya (dalam satuan Desibel).
> $$ PSNR = 10 \times \log_{10} \left[ \frac{255}{\sqrt{MSE}} \right] $$
> **Aturan:** Semakin **BESAR** angka PSNR, gambar semakin **JERNIH/KINCLONG**.

---

### 4. Studi Kasus Kompresi Citra "Pria di Sawah"
Dosen mempraktikkan kompresi pada gambar beresolusi raksasa $576 \times 1280$ (Total $= 737.280$ piksel).

**Skenario A (Kompresi Terlalu Ekstrem, $r=20$):**
- Data tersimpan: $20 \times (576 + 1280 + 1) = 37.140$
- **Rasio Hemat:** $737.280 / 37.140 = \mathbf{19.9 \text{ kali lipat}}$.
- *Hasil Visual:* Kapasitas sangat kecil, tapi gambar **hancur/buram**.

**Skenario B (Titik Optimal / Sweet Spot, $r=160$):**
- Data tersimpan: $160 \times (576 + 1280 + 1) = 297.120$
- **Rasio Hemat:** $737.280 / 297.120 = \mathbf{2.5 \text{ kali lipat}}$.
- *Hasil Visual:* Ukuran file berkurang lebih dari separuh, namun kualitas gambar **tetap setajam aslinya**.

---

## Fase 2 — PENUTUP BAB

> [!example] 🗺️ Benang Merah Alur Logika
> `Gambar Digital` $\rightarrow$ `Dibongkar jadi Matriks U, L, A` $\rightarrow$ `Buang Eigenvalue Terkecil (Pilih Rank r)` $\rightarrow$ `Simpan Data Lebih Sedikit` $\rightarrow$ `Dekompresi` $\rightarrow$ `Evaluasi Kejernihan dengan MSE & PSNR`.

**🧠 3 Konsep yang Wajib Diingat:**
1. **Gambar adalah Matriks:** Mengubah gambar berarti memanipulasi rentetan angka.
2. **Peran Eigenvalue:** Eigenvalue terbesar menyimpan kerangka utama gambar (seperti bentuk wajah), sedangkan Eigenvalue terkecil menyimpan derau (*noise*). Ini alasan mengapa membuang Eigenvalue kecil tidak mengubah bentuk objek.
3. **Syarat Batas Aman Kompresi:** Pastikan akumulasi Proporsi Informasi dari Eigenvalue yang dipilih melebihi target minimal (misal $\Sigma \lambda_r / \Sigma \lambda_{total} > 0.8$ atau 80%).

**⚠️ Kesalahan Umum (Hati-hati!):**
- *Kesalahan:* Mengartikan MSE semakin besar semakin bagus.
  *Perbaikan:* Huruf **E** pada MSE berarti **Error** (Kesalahan). Error mutlak harus sekecil mungkin.
- *Kesalahan:* Mengira kompresi mengubah ukuran bingkai foto (piksel).
  *Perbaikan:* Saat didekompresi, resolusi gambar **tetap** $m \times n$. Yang mengecil hanyalah beban memori (*kilobytes/megabytes*) di Harddisk, bukan bingkai panjang x lebar fotonya.


