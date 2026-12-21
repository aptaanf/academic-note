
# Bab 9: Aritmatika Komputer (Computer Arithmetic)
*Tags: #OrganisasiKomputer #Arsitektur #ALU #AritmatikaKomputer #Bab9*

---
## 1. ALU (Arithmetic & Logic Unit)
**ALU** adalah "Kalkulator Raksasa" atau pekerja utama di dalam otak komputer (Prosesor) yang benar-benar melakukan operasi hitung-hitungan matematika dan logika.
- **Input ALU:** Menerima data mentah (*Operand*) dan sinyal perintah (Misal: "Tambahkan!").
- **Output ALU:** Mengeluarkan hasil hitungan dan **Flags** (Bendera/lampu alarm yang menyala jika hitungan melampaui batas memori atau *Overflow*).

---

## 2. Cara Komputer Mengenali Angka Minus (Integer Representation)
Komputer itu buta huruf; ia **tidak punya simbol minus (-)**, ia hanya tahu angka `0` dan `1`. Lalu bagaimana cara menulis angka negatif?

### A. Sign-Magnitude (Metode Kuno - Gagal)
- **Aturan:** 1 bit paling ujung kiri dijadikan tanda (`0` = Positif, `1` = Negatif).
- **Kelemahan Fatal:** Menghasilkan **DUA wujud angka nol** (+0 dan -0). Ini membuat sirkuit komputer rusak dan kebingungan.

### B. Twos Complement (Metode Modern - Standar Dunia)
Metode ini adalah solusi mutlak yang dipakai semua komputer saat ini karena hanya memiliki **satu wujud angka nol**.
> [!note] Rumus Mengubah Positif ke Negatif (Negation)
> **Rumus: Balik Semua Bit + 1**
> *Contoh:* Ubah angka +5 (`0101`) menjadi -5.
> 1. Balik semua bit: `1010`
> 2. Tambahkan 1: `1010 + 1 = 1011`. 
> *(Jadi, `1011` dibaca komputer sebagai -5).*

> [!warning] Aturan Ekstensi Memori (Sign Extension)
> Jika memori 4-bit dipindahkan ke 8-bit, **JANGAN** isi ruang kosong di depan dengan angka nol! Anda wajib **menyalin (mengkloning) bit penanda ujung kirinya**. 
> - Angka Positif: Isi ruang kosong dengan `0`.
> - Angka Negatif: Isi ruang kosong dengan `1` agar identitas negatifnya tidak hancur.

---

## 3. Rahasia Operasi Matematika ALU (Trik Geser)
Karena ALU adalah sirkuit sederhana, ia mengakali perkalian dan pembagian menggunakan pergeseran laci memori (*Bit Shifting*).
- **Geser Kiri (Shift Left):** Sama dengan **Dikali 2**.
- **Geser Kanan (Shift Right):** Sama dengan **Dibagi 2**.

### A. Algoritma Booth (Perkalian Angka Positif & Negatif)
Perkalian biner biasa gagal jika dipakai menghitung angka minus. Algoritma Booth menyelamatkannya dengan menambahkan **Mata Ekstra / Kotak Masa Lalu** bernama **$Q_{-1}$** di ujung paling kanan laci pengali (Q). $Q_{-1}$ selalu berawal dari `0`.

> [!info] 3 Aturan Mutlak Algoritma Booth
> Komputer melihat pasangan angka ujung Q dan $Q_{-1}$:
> 1. Jika **`00`** atau **`11`**: Langsung Geser Kanan!
> 2. Jika **`10`**: Kurangi Laci A dengan M ($A = A - M$), lalu Geser Kanan.
> 3. Jika **`01`**: Tambah Laci A dengan M ($A = A + M$), lalu Geser Kanan.

**PENTING (Arithmetic Shift Right):** 
Saat bergeser ke kanan, Laci A dan Q tersambung layaknya gerbong kereta. Ruang yang kosong di ujung paling kiri Laci A **WAJIB** diisi dengan "mesin kloning" (menyalin angka yang menempatinya sebelumnya) agar tanda negatif/positif tidak rusak.

 **==Contoh Soal: $7 \times 3$**==
*   **M** = `0111` (Angka 7)
*   **-M** = `1001` (Angka -7, dipakai saat butuh pengurangan)
*   **Q** = `0011` (Angka 3)
*   **A** = `0000`
*   **$Q_{-1}$** = `0`

**Langkah-Langkah (Siklus diulang 4 kali karena memori 4-bit):**

1. **Kondisi Awal:** A = `0000`, Q = `0011`, $Q_{-1}$ = `0`
2. **Siklus 1:**
   - Cek ujung Q dan $Q_{-1}$: Dapat pasangan **`10`**.
   - Aturan `10`: $A = A - M$ *(Aktivasi Penjumlahan dengan -M)*
     $A = 0000 + 1001 = \mathbf{1001}$.
   - **Geser Kanan (Ingat Mesin Kloning!):** 
     A(`1001`) Q(`0011`) $Q_{-1}$(`0`) bergeser menjadi $\rightarrow$ **A=`1100`, Q=`1001`, $Q_{-1}$=`1`**.
3. **Siklus 2:**
   - Cek pasangan: Dapat **`11`**.
   - Aturan `11`: Hanya **Geser Kanan!**
   - A(`1100`) Q(`1001`) $Q_{-1}$(`1`) bergeser menjadi $\rightarrow$ **A=`1110`, Q=`0100`, $Q_{-1}$=`1`**.
4. **Siklus 3:**
   - Cek pasangan: Dapat **`01`**.
   - Aturan `01`: $A = A + M$ 
     $A = 1110 + 0111 = \mathbf{0101}$ *(Abaikan luberan/overflow).*
   - **Geser Kanan:** 
     A(`0101`) Q(`0100`) $Q_{-1}$(`1`) bergeser menjadi $\rightarrow$ **A=`0010`, Q=`1010`, $Q_{-1}$=`0`**.
5. **Siklus 4 (Terakhir):**
   - Cek pasangan: Dapat **`00`**.
   - Aturan `00`: Hanya **Geser Kanan!**
   - A(`0010`) Q(`1010`) $Q_{-1}$(`0`) bergeser menjadi $\rightarrow$ **A=`0001`, Q=`0101`, $Q_{-1}$=`0`**.

**Hasil Akhir:** Gabungan Laci A dan Q adalah **`0001 0101`**. Dalam desimal, ini adalah **21**! Pembuktian selesai.

---

### B. Pembagian Biner (Restoring Division)
Bekerja persis seperti pembagian bersusun panjang (*Porogapit*).

> [!example] Aturan Main Pembagian (Tebak & Pulihkan)
> Setiap siklus, wajib lakukan ini berurutan:
> 1. **Geser Kiri (Shift Left):** Rantai laci A dan Q bergeser ke Kiri 1 langkah.
> 2. **Kurangi:** $A = A - M$.
> 3. **Cek Laci A:**
>    - Jika **Positif/Nol ($A \ge 0$)**: Tebakan Muat! Tulis `1` di ujung laci Q ($Q_0 = 1$). Selesai.
>    - Jika **Negatif ($A < 0$)**: Tebakan Meluber! Tulis `0` di ujung laci Q ($Q_0 = 0$). **PULIHKAN (RESTORE)** laci A ke angka sebelum dikurangi dengan cara $A = A + M$.

Persiapan "Laci Memori"
- **Laci M (Divisor):** Pembagi.
- **Laci Q (Dividend):** Angka yang mau dibagi.
- **Laci A (Remainder):** Kertas buram, tempat menaruh sisa bagi. Awalnya `0000`.

 ==**Contoh Soal: $7 \div 3$==**
*   **M** = `0011` (Angka 3)
*   **-M** = `1101` (Angka -3, untuk pengurangan)
*   **Q** = `0111` (Angka 7)
*   **A** = `0000`

**Langkah-Langkah (4 Siklus):**

1. **Kondisi Awal:** A = `0000`, Q = `0111`
2. **Siklus 1:**
   - **Geser Kiri:** A=`0000`, Q=`1110` *(Satu angka 0 dari Q masuk ke A).*
   - **Kurangi:** $A = 0000 + 1101 = \mathbf{1101}$.
   - **Cek:** Hasilnya Negatif! Tebakan salah. Tulis $Q_0 = 0$ (Q jadi `1110`). **PULIHKAN** $A = 1101 + 0011 = \mathbf{0000}$.
   - *Akhir Siklus 1:* A=`0000`, Q=`1110`.
3. **Siklus 2:**
   - **Geser Kiri:** A=`0001`, Q=`1100`.
   - **Kurangi:** $A = 0001 + 1101 = \mathbf{1110}$.
   - **Cek:** Hasilnya Negatif! Tulis $Q_0 = 0$ (Q jadi `1100`). **PULIHKAN** A kembali ke $\mathbf{0001}$.
   - *Akhir Siklus 2:* A=`0001`, Q=`1100`.
4. **Siklus 3:**
   - **Geser Kiri:** A=`0011`, Q=`1000`.
   - **Kurangi:** $A = 0011 + 1101 = \mathbf{0000}$ *(Abaikan Luberan).*
   - **Cek:** Hasilnya Positif/Nol! Tebakan Benar! Tulis $Q_0 = 1$ (Q jadi `1001`). Tidak perlu dipulihkan.
   - *Akhir Siklus 3:* A=`0000`, Q=`1001`.
5. **Siklus 4 (Terakhir):**
   - **Geser Kiri:** A=`0001`, Q=`0010`.
   - **Kurangi:** $A = 0001 + 1101 = \mathbf{1110}$.
   - **Cek:** Hasilnya Negatif! Tulis $Q_0 = 0$ (Q jadi `0010`). **PULIHKAN** A kembali ke $\mathbf{0001}$.
   - *Akhir Siklus 4:* A=`0001`, Q=`0010`.

**Hasil Akhir:**
- **Laci Q (Hasil Bagi):** `0010` (Desimal: **2**)
- **Laci A (Sisa Bagi):** `0001` (Desimal: **1**)
Terbukti bahwa $7 \div 3 = 2$ dengan sisa $1$.

---

## 4. Floating-Point (Pecahan Melayang untuk Sains)
Memori bilangan bulat (Fixed-point) akan kehabisan bit jika dipakai menulis ukuran galaksi atau virus yang butuh banyak angka nol. Solusinya adalah memecah angka menjadi Format Notasi Ilmiah ($Angka \times Basis^{Pangkat}$).

### Anatomi IEEE Standard 754 (32-bit)
1. **Sign (1 bit):** Penanda positif/negatif.
2. **Biased Exponent (8 bit):** Menyimpan nilai Pangkat pengalinya.
3. **Significand (23 bit):** Menyimpan Angka Dasarnya. Harus di-**Normalisasi** (angka terdepan tidak boleh nol, harus berbentuk `1.xxxxx`).

> [!warning] Aturan Emas Aritmatika Floating-Point
> Komputer **TIDAK BOLEH** langsung menjumlahkan atau mengurangkan angka *Floating-Point* jika nilai Pangkat (*Exponent*)-nya berbeda! 
> ALU harus menahan diri dalam *looping* untuk menggeser koma dan menyamakan pangkat yang kecil agar sama dengan pangkat yang besar terlebih dahulu.

---
## SOAL KUIS
![[Screenshot 2026-05-03 112035.png]]

### Representasi 2's Complement: -16390 (16-bit)

> [!question] Soal
> Tentukan representasi **-16390** dalam bentuk **2's complement** untuk integer bertanda **16 bit**.
> (Perhatian: jawaban bisa berupa rangkaian bit-bit 0 dan 1 tanpa mengandung spasi, atau tulisan OVERFLOW atau UNDERFLOW)

### Langkah Penyelesaian

### 1. Cek Batas (Range)
Integer bertanda 16-bit memiliki rentang kapasitas:
$$[-2^{15}, 2^{15} - 1] \rightarrow [-32.768, 32.767]$$

Karena `-16.390` berada di dalam rentang kapasitas ini, maka operasi ini aman dan **TIDAK** menyebabkan *OVERFLOW* atau *UNDERFLOW*.

### 2. Konversi Nilai Positif ke Biner (16-bit)
Pertama, cari nilai biner dari nilai mutlak (positif), yaitu `16390`.
Dekomposisi nilainya ke dalam perpangkatan 2:
$$16390 = 16384 + 4 + 2$$
$$16390 = 2^{14} + 2^2 + 2^1$$

Maka, representasi biner 16-bit untuk angka 16390 adalah:
`0100000000000110`

### 3. Ubah ke 1's Complement
Balikkan semua bit (*inversi*), bit `0` diubah menjadi `1`, dan bit `1` diubah menjadi `0`:
`1011111111111001`

### 4. Ubah ke 2's Complement
Tambahkan nilai `1` pada hasil 1's complement di langkah sebelumnya:

  1011111111111001
                 1 +
  ----------------
  1011111111111010

---

![[Screenshot 2026-05-03 111250.png]]

### Langkah Penyelesaian

### 1. Konversi nilai mutlak (+41) ke biner (8-bit)

$$
41 = 32 + 8 + 1 \rightarrow 00101001_2
$$


### 2. Ubah ke format 2's complement (-41) dalam 8-bit

- Invert semua bit (1's complement):

  ```
  00101001
  ↓
  11010110
  ```

- Tambahkan 1:

  ```
  11010110
+ 00000001
  --------
  11010111
  ```

- Jadi, **-41** dalam biner 8-bit adalah:

  ```
  11010111
  ```

### 3. Ekstensi ke 16-bit (*Sign Extension*)

Karena nilai tersebut adalah bilangan negatif (bit pertama bernilai `1`), maka saat disalin ke register 16-bit, kita cukup memperpanjang **bit sign** (`1`) ke sebelah kiri hingga mencapai 16 bit.

- Bentuk 8-bit:

  ```
  11010111
  ```

- Setelah sign extension ke 16-bit:

  ```
  11111111 11010111
  ```

### Hasil Akhir

$$
-41_{10} = 1111111111010111_2
$$


atau dalam format yang lebih mudah dibaca:

```text
11111111 11010111
```


# Bab 10: Set Instruksi (Karakteristik dan Fungsi)
*Tags: #OrganisasiKomputer #Arsitektur #SetInstruksi #ALU #Bab10*

---
## 1. Apa itu Set Instruksi?
**Set Instruksi (Instruction Set)** adalah daftar lengkap "resep" atau perintah dasar yang dimengerti dan dapat dijalankan oleh prosesor (otak komputer). 

Setiap instruksi mesin wajib memiliki 4 elemen informasi agar prosesor tidak kebingungan:
1. **Opcode (Operation Code):** Kode biner penentu tindakan (Contoh: Tambah, Kurang).
2. **Source Operand:** Alamat data bahan baku.
3. **Result Operand:** Alamat laci untuk menaruh hasil perhitungan.
4. **Next Instruction Ref:** Alamat baris instruksi selanjutnya yang harus dibaca.

> [!info] Lokasi Bahan Baku (Operand)
> Prosesor bisa mengambil data bahan baku dari 4 tempat:
> - **Memori (RAM)**
> - **Perangkat I/O** (Keyboard, Mouse)
> - **Register Internal** (Laci super cepat di dalam prosesor)
> - **Immediate** (Angkanya langsung diselipkan di dalam baris kode itu sendiri)

---

## 2. Mnemonics dan Jumlah Alamat
Membaca biner `0010 0010` sangat sulit. Maka diciptakan **Mnemonics** (singkatan simbolik untuk manusia) seperti `ADD` (Tambah), `SUB` (Kurang), `LOAD` (Ambil data), `STOR` (Simpan data).

> [!note] Desain Jumlah Alamat (Addresses)
> Desain prosesor menentukan berapa banyak alamat yang muat dalam 1 perintah:
> - **3 Alamat:** `SUB Y, A, B` *(Kurangi A dengan B, taruh di Y)*.
> - **2 Alamat:** `SUB Y, B` *(Kurangi Y dengan B, timpa hasilnya ke Y)*.
> - **1 Alamat:** `ADD A` *(Otomatis ditambahkan ke laci bawaan bernama **Accumulator/AC**)*.
> - **0 Alamat:** Bekerja murni menggunakan tumpukan memori (*Stack*).

---

## 3. Tipe Data Mesin
Meskipun wujud aslinya hanya biner `0` dan `1`, komputer membedakan maknanya menjadi:
1. **Numbers:** *Integer* (bulat), *Floating-point* (pecahan untuk sains), *Packed Decimal*.
2. **Characters:** Teks yang diterjemahkan lewat kamus **ASCII** atau **EBCDIC** (sistem IBM).
3. **Logical Data:** Memandang bit murni sebagai kebenaran (`1` = TRUE, `0` = FALSE).


> [!abstract] Definisi Ukuran Tipe Data (Intel x86 vs ARM)
> Prosesor menggunakan istilah khusus untuk menyebut ukuran laci data. Anda harus berhati-hati karena **Intel** dan **ARM** memiliki arti kata "Word" yang berbeda!
> 
> **Keluarga Intel x86 (Prosesor PC/Laptop):**
> - **Byte:** 8 bit
> - **Word:** 16 bit
> - **Doubleword:** 32 bit
> - **Quadword:** 64 bit
> 
> **Keluarga ARM (Prosesor Smartphone/Tablet):**
> - **Byte:** 8 bit
> - **Halfword:** 16 bit
> - **Word:** 32 bit *(Perhatikan: Word di ARM adalah 32-bit, sedangkan di Intel 16-bit!)*


> [!example] Keunikan Tipe Data Prosesor Nyata
> - **Intel x86 (SIMD/MMX):** Bisa menelan data raksasa berisi banyak angka kecil, lalu menghitungnya secara **Serentak (Paralel)**. Sangat krusial untuk *render* warna video/Game 3D agar tidak patah-patah. MMX juga punya **Saturation** (mencegah warna rusak/glitch akibat meluber).
> - **ARM (Prosesor HP):** Mendukung penukaran **Endian** (sakelar untuk mengatur cara baca byte dari kiri-ke-kanan atau kanan-ke-kiri) agar cocok dengan semua format data internet.

---

## 4. Tipe Operasi (Operation Types)
Seluruh aplikasi dunia dibangun dari kombinasi instruksi ini:
- **Data Transfer:** Memindahkan data `MOVE`, `LOAD`, `STORE`.
- **Arithmetic:** Matematika dasar (+, -, x, :).
- **Logical:** `AND`, `OR`, `NOT`, dan **`SHIFT`** *(Catatan: Geser Kiri = Dikali 2, Geser Kanan = Dibagi 2)*.
- **System Control:** Hak istimewa untuk Sistem Operasi (Windows/Linux) mengatur proteksi.
- **Transfer of Control:** `BRANCH` (Lompat) dan `CALL/RETURN` (Panggil fungsi).

---

## 5. Transfer of Control & Sistem Stack
Normalnya, komputer mengeksekusi instruksi lurus ke bawah. Namun program butuh kecerdasan buatan (*Branch/Jump*) untuk melompat bersyarat jika kondisi tertentu terpenuhi. 

> [!warning] Cara Komputer Ingat Jalan Pulang (Stack)
> Saat program utama memanggil sub-program (fungsi) menggunakan instruksi `CALL`, komputer harus ingat jalan pulang. 
> Solusinya: Komputer menggunakan memori **Stack (Tumpukan)**.
> 1. Alamat "Jalan Pulang" ditaruh di tumpukan paling atas (seperti menumpuk piring).
> 2. Saat sub-program selesai (`RETURN`), komputer mengambil alamat di piring paling atas, melompat pulang, lalu membuang piring tersebut.
> Sistem LIFO (*Last In, First Out*) ini menjamin CPU tidak tersesat meski fungsinya berlapis-lapis.

---

## 6. Lampu Indikator Intel x86 vs Kejeniusan ARM
Bagaimana komputer mengeksekusi "Lompatan Bersyarat" (*Conditional Jump*)?

### A. Intel x86 (Mengandalkan Status Flags)
Setiap selesai berhitung, ALU menyalakan lampu indikator bendera (*Flags*):
- **ZF (Zero Flag):** Menyala jika hasilnya NOL.
- **SF (Sign Flag):** Menyala jika hasilnya NEGATIF.
- **CF (Carry) & OF (Overflow):** Menyala jika hitungan meluber/kapasitas jebol.
*Penerapan:* Perintah `JE` (Jump if Equal) akan melompat **HANYA JIKA** lampu ZF sedang menyala.

### B. ARM (Eksekusi Bersyarat Ekstrem)
Di x86, hanya perintah lompat yang bisa diberi syarat. **Di ARM, SELURUH instruksi bisa diberi syarat!**
*Penerapan:* Perintah `ADD_EQ` (Tambahkan jika Equal). Instruksi hitungan ini hanya akan dikerjakan JIKA lampu *Zero* menyala. Jika lampu mati, instruksi diabaikan. Ini sangat mengurangi lompatan memori sehingga baterai HP menjadi jauh lebih hemat dan efisien!

# Bab 11: Mode Pengalamatan dan Format Instruksi
*Tags: #OrganisasiKomputer #Arsitektur #ModePengalamatan #FormatInstruksi #Bab11*

---
## 1. Apa itu Mode Pengalamatan (Addressing Modes)?
Bayangkan prosesor (CPU) adalah seorang kurir yang disuruh menjemput paket (bahan baku/data). **Mode Pengalamatan** adalah berbagai macam cara atau sistem kodepos yang digunakan kurir tersebut untuk menemukan lokasi paketnya.

> [!info] Rumus Universal Pengalamatan
> - **A (Address):** Angka alamat mentah yang tertulis di kertas instruksi.
> - **R (Register):** Laci penyimpanan super cepat di dalam CPU.
> - **EA (Effective Address):** Alamat asli/final di memori (RAM) tempat data itu *benar-benar* berada.
> - **( )**: Tanda kurung artinya "Lihat isi di dalamnya". Misal `(A)` berarti "Lihat isi di dalam alamat A".

---

## 2. 7 Mode Pengalamatan Utama
Berikut adalah 7 cara kurir CPU mencari paket datanya:

### 1. Immediate (Seketika)
- **Rumus:** `Operand = A`
- **Konsep:** Datanya langsung diselipkan di dalam baris instruksi itu sendiri. Kurir tidak perlu pergi mencari ke luar.
- **Kelebihan/Kelemahan:** Sangat cepat! Tapi angkanya dibatasi oleh sisa ukuran instruksi (hanya muat untuk angka kecil).

### 2. Direct (Langsung)
- **Rumus:** `EA = A`
- **Konsep:** Instruksi memberikan alamat rumah yang pasti. Kurir langsung berangkat 1 kali ke memori (RAM).
- **Kelemahan:** Ruang jangkauan alamatnya terbatas pada ketersediaan bit di baris instruksi.

### 3. Indirect (Tidak Langsung / Peta Harta Karun)
- **Rumus:** `EA = (A)`
- **Konsep:** Kurir pergi ke alamat A, tapi di sana ia hanya menemukan kertas petunjuk menuju alamat lain tempat data disembunyikan.
- **Kelebihan/Kelemahan:** Jangkauan alamat memori sangat luas (tak terbatas), tapi **Sangat Lambat** karena kurir CPU harus 2 kali bolak-balik ke memori.

### 4. Register
- **Rumus:** `EA = R`
- **Konsep:** Datanya disimpan di dalam laci Register internal CPU sendiri.
- **Kelebihan/Kelemahan:** Kecepatan super kilat karena tidak perlu keluar ke RAM. Namun, jumlah laci register di komputer sangat sedikit.

### 5. Register Indirect
- **Rumus:** `EA = (R)`
- **Konsep:** Laci Register di CPU tidak berisi data, melainkan berisi alamat panjang menuju RAM. (Menghemat 1 kali perjalanan memori dibanding *Indirect* biasa).

### 6. Displacement (Perpindahan Matematis)
- **Rumus:** `EA = A + (R)`
- **Konsep:** Menggabungkan jarak langkah/offset (A) dengan titik patokan dasar di laci (R). 
- **3 Jenis Utama:** 
  1. *Relative* (Patokannya adalah laci *Program Counter*/posisi program saat ini).
  2. *Base-register* (Patokannya adalah pintu gerbang memori per-aplikasi).
  3. *Indexing* (Dipakai untuk pekerjaan berulang/looping, indeksnya selalu bertambah).

### 7. Stack (Tumpukan)
- **Konsep:** Alamatnya tidak ditulis sama sekali (*Implied*). Instruksi otomatis akan mengambil paket data yang berada di posisi *paling atas* dari tumpukan memori (Sistem LIFO: *Last In First Out*).

---

## 3. Pengalamatan di Prosesor Nyata

### Bedah Mode Pengalamatan Intel x86
Prosesor keluarga Intel x86 memiliki sistem pencarian alamat yang **sangat rumit dan fleksibel** karena harus mendukung keamanan partisi memori (*Segmentation*). Di x86, alamat asli disebut **LA (Linear Address)**.

**Kamus Laci Ekstra x86:**
- `(SR)` = **Segment Register:** Pagar wilayah aplikasi (Setiap pencarian RAM di x86 wajib ditambahkan `SR`!).
- `(B)` = **Base Register:** Titik gerbang utama.
- `(I)` = **Index Register:** Laci penghitung urutan/iterasi.
- `S` = **Scaling Factor:** Angka pengali (1, 2, 4, atau 8) agar lompatan alamat cocok dengan ukuran besar data.

> [!abstract] 9 Rumus Mode Pengalamatan x86 (Table 13.2)
> 1. **Immediate:** `Operand = A`
> 2. **Register Operand:** `LA = R`
> 3. **Displacement:** `LA = (SR) + A`
> 4. **Base:** `LA = (SR) + (B)`
> 5. **Base with Displacement:** `LA = (SR) + (B) + A` *(Patokan Gerbang + Jarak Ekstra)*.
> 6. **Scaled Index with Displacement:** `LA = (SR) + (I)*S + A` *(Indeks dikalikan pengali ukuran data, cocok untuk membaca tabel array).*
> 7. **Base with Index and Displacement:** `LA = (SR) + (B) + (I) + A`
> 8. **Base with Scaled Index and Displacement:** `LA = (SR) + (I)*S + (B) + A` *(Ini adalah RUMUS MONSTER paling canggih di x86. Menggabungkan gerbang awal `B`, urutan memori yang diperlebar `I*S`, dan langkah ekstra `A` sekaligus!)*.


> [!example] Perbedaan Karakteristik Intel x86 vs ARM
> - **Intel x86:** Sangat rumit. Ia mencampur rumus register Basis, Indeks yang dikalikan (*Scaled*), dan *Displacement* ke dalam satu formula raksasa secara sekaligus.
> - **ARM (Prosesor HP):** Lebih ringkas. ARM punya keajaiban **Autoindexing**. Ia bisa otomatis memperbarui/menambah nilai laci register *sebelum* (Preindex) atau *sesudah* (Postindex) memori dibaca. ARM juga sanggup menelan banyak register sekaligus lewat operasi *Load/Store Multiple*.

---

## 4. Format Instruksi (Membungkus Biner)
Prosesor harus membungkus kode `Opcode` (Perintah) dan `Alamat` ke dalam sebuah kotak bit biner. Insinyur selalu menghadapi perang tarik-ulur (*Trade-off*): *Jika ingin memperbanyak jumlah perintah, ruang untuk menulis alamat memori akan semakin sempit.*

> [!warning] Isu Panjang Instruksi (Instruction Length)
> - **PDP-8 Kuno:** Sangat sempit (12-bit). Hanya muat 8 jenis perintah.
> - **Variable-Length (Panjang Bervariasi):** Dipakai oleh **Intel x86**. Panjang instruksinya bisa molor seperti karet, dari 1 Byte hingga belasan Byte. Ini menghemat ruang tapi membuat sirkuit CPU bekerja ekstra keras menebak batas akhir instruksinya.
> - **Inovasi Thumb-2 (ARM):** ARM menciptakan revolusi dengan mencampur kode instruksi 16-bit dan 32-bit ke dalam baris program yang sama. Ini memberikan performa tinggi khas 32-bit namun tetap sehemat memori 16-bit!

---

## 5. Menyatukan Semuanya: Assembly
Pada puncaknya, seluruh kerumitan biner mesin yang berbentuk seperti `0010 0010 0000 0201` akan diringkas menjadi kode desimal/hexadecimal, lalu diterjemahkan menjadi bahasa **Assembly** oleh *programmer*. 

Contoh menghitung `N = I + J + K`:
1. `LDA I` *(Load: Ambil data variabel I ke prosesor)*
2. `ADD J` *(Tambahkan dengan data J)*
3. `ADD K` *(Tambahkan dengan data K)*
4. `STA N` *(Store: Simpan hasil totalnya kembali ke memori N)*




# Bab 12: Struktur dan Fungsi Prosesor
*Tags: #OrganisasiKomputer #Arsitektur #CPU #Register #SiklusInstruksi #DataFlow #Pipelining #x86 #ARM #Bab12*

---
## 1. Organisasi Operasional dan Struktur Internal CPU
CPU memiliki lima fungsi operasional utama yang dieksekusi secara berulang:
1. **Fetch instruction:** Membaca instruksi dari memori.
2. **Interpret instruction:** Mendekode instruksi untuk menentukan aktivasi jalur sirkuit.
3. **Fetch data:** Mengakses memori atau modul I/O untuk menarik operan sumber.
4. **Process data:** Melakukan komputasi aritmatika atau manipulasi logika Boolean.
5. **Write data:** Menulis data hasil komputasi kembali ke memori atau port I/O.

**Struktur Internal CPU** terdiri dari komponen fungsional berikut:
- **ALU (Arithmetic and Logic Unit):** Mengeksekusi komputasi, mencakup sirkuit penambah, *shifter*, *complementer*, dan *status flags*.
- **Registers:** Modul memori internal akses-tingkat-atas dengan penundaan sangat rendah.
- **Control Unit:** Mengendalikan dan menyinkronkan perpindahan data serta eksekusi instruksi.
- **Internal CPU Bus:** Saluran koneksi interkoneksi antarkomponen di dalam batas fisik CPU.

---

## 2. Organisasi Register Terpadu
Register prosesor secara fungsional diklasifikasikan menjadi dua:

### A. User-Visible Registers
Register ini dialokasikan untuk diakses langsung oleh instruksi tingkat mesin/assembly.
- **General purpose:** Penggunaan serbaguna untuk data dan penunjuk alamat.
- **Data:** Dialokasikan mutlak untuk komputasi operan, tidak dapat digunakan untuk kalkulasi alamat.
- **Address:** Mengandung alamat memori, seperti *segment pointer*, *index registers*, atau *stack pointer*.
- **Condition Codes (Flags):** Bit tunggal yang statusnya dikonfigurasi otomatis oleh perangkat keras CPU berdasarkan hasil kalkulasi matematis sebelumnya (mengevaluasi status nol, tanda, atau peluberan).

### B. Control and Status Registers
Empat register operasional yang mengendalikan eksekusi siklus dasar instruksi:
- **PC (Program Counter):** Menampung alamat instruksi sekuensial selanjutnya.
- **IR (Instruction Register):** Menampung instruksi aktual yang telah ditarik dari memori.
- **MAR (Memory Address Register):** Menampung alamat fisik yang sedang ditransmisikan ke bus alamat.
- **MBR (Memory Buffer Register):** Membaca/menulis data mentah untuk dikomunikasikan secara langsung ke bus data.

> [!info] Program Status Word (PSW)
> Register struktural yang mendefinisikan kondisi sistem CPU. Meliputi bit status kalkulasi (**Sign, Zero, Carry, Equal, Overflow**) dan bit otoritas sistem (**Interrupt Enable, Supervisor mode**).

---

## 3. Siklus Instruksi dan Aliran Data (Instruction Cycle & Data Flow)
Eksekusi sebuah program oleh prosesor dilakukan melalui perulangan fase. Proses ini membutuhkan transmisi sinyal listrik yang memindahkan alamat dan instruksi antara modul memori dan register kendali (PC, MAR, MBR, IR).

### A. Fase Dasar Siklus Instruksi
1. **Fetch:** Membaca instruksi berikutnya dari memori fisik ke dalam register prosesor.
2. **Execute:** Menerjemahkan *opcode* instruksi dan mengaktifkan jalur sirkuit operasi.
3. **Interrupt:** Mengevaluasi status sinyal interupsi perangkat keras. Jika aktif, prosesor menyimpan status *Program Counter* saat ini dan mengeksekusi rutin penanganan interupsi.
4. **Indirect:** Fase sekunder opsional yang memerlukan akses baca memori tambahan untuk mendapatkan alamat absolut operan jika menggunakan mode *indirect addressing*.

### B. Diagram Aliran Data Aktual (Register Transfer)
Prosesor mengatur pergerakan data melalui transmisi register berikut:
- **Fetch Cycle:** Alamat dari **PC** ditransfer ke **MAR** $\rightarrow$ **MAR** menempatkan alamat ke *Address Bus* $\rightarrow$ Sinyal BACA dikirim $\rightarrow$ Data instruksi dari memori mengalir via *Data Bus* ke **MBR** $\rightarrow$ Salinan data masuk ke **IR** $\rightarrow$ Nilai **PC** diinkrementasi.
- **Indirect Cycle:** Alamat referensi sekunder dari **MBR** dikirim ke **MAR** $\rightarrow$ Sinyal BACA dikirim $\rightarrow$ Memori mentransmisikan alamat absolut final ke dalam **MBR**.
- **Interrupt Cycle:** Isi **PC** dipindahkan ke **MBR** $\rightarrow$ **MAR** diisi dengan lokasi memori khusus pencadangan $\rightarrow$ Sinyal TULIS dikirim untuk menyimpan isi **MBR** ke memori $\rightarrow$ **PC** diperbarui dengan alamat rutin eksepsi (*Interrupt Handler*).

---

## 4. Instruction Pipelining
**Pipelining** adalah teknik arsitektur perangkat keras untuk meningkatkan *Speedup Factor* melalui paralelisasi tahap eksekusi instruksi (*overlapping*). Secara operasional, input instruksi baru diterima pada satu ujung sirkuit sebelum instruksi sebelumnya memunculkan output di ujung akhir.

Untuk mengimplementasikan metode ini, eksekusi instruksi dipecah ke dalam tahap-tahap fungsional yang independen. Pipelining modern tipikal membagi eksekusi ke dalam 6 sirkuit tahap (*6-Stage Pipeline*):
1. **FI (Fetch Instruction):** Menarik instruksi sekuensial selanjutnya dari memori ke dalam register *buffer*.
2. **DI (Decode Instruction):** Menginterpretasikan *opcode* dan spesifikator operan untuk penentuan sirkuit eksekusi.
3. **CO (Calculate Operands):** Mengkalkulasi alamat efektif absolut dari setiap operan sumber berdasarkan mode pengalamatan (*displacement*, *register indirect*, dll).
4. **FO (Fetch Operands):** Menarik setiap operan dari ruang memori (operan yang telah berada di dalam laci register internal CPU tidak perlu ditarik).
5. **EI (Execute Instruction):** Melakukan operasi komputasi di ALU dan menyimpan nilai komputasi secara temporer di lokasi operan destinasi.
6. **WO (Write Operand):** Melakukan transmisi penyimpanan hasil komputasi secara final ke memori utama.

> [!abstract] Karakteristik Pewaktuan dan Kinerja Pipelining
> - **Overlapping Execution:** Pada pemetaan diagram pewaktuan (*Timing Diagram*), keenam tahap perangkat keras dapat beroperasi secara simultan (*overlapping*) pada satu *clock cycle* yang sama untuk memproses instruksi yang berbeda-beda.
> - **Speedup Factor:** Percepatan keseluruhan waktu komputasi akan meroket secara proporsional. Penambahan jumlah tahap pipelining ($k$) akan meningkatkan *Speedup Factor* secara signifikan saat jumlah instruksi ($n$) membesar secara logaritmik.
> - **Branch Penalty:** Anomali kinerja terjadi jika instruksi *conditional branch* dieksekusi. Jika target memori yang diarahkan melompat ke sekuens yang tidak linear, instruksi-instruksi sekuensial yang telah terlebih dahulu ditarik secara spekulatif ke dalam pipeline (fase FI, DI, atau CO) harus dibatalkan dan dibuang (*discarded*).

---

## 5. Pipeline Hazards
Gangguan fisik dan logikal yang menghentikan atau menunda fungsionalitas pipa (menghasilkan siklus instruksi yang menganggur/*idle*, disebut juga *Pipeline Bubble*).
1. **Resource Hazard:** Kompetisi struktural di mana dua instruksi memerlukan akses ke modul fisik yang sama secara serentak (misal: akses memori untuk tahap FI dan tahap FO di waktu yang bersamaan).
2. **Data Hazard:** Dependensi data instruksional. Terbagi menjadi:
   - *RAW (Read After Write):* Upaya instruksi sekunder membaca data dari lokasi yang belum selesai ditulis oleh instruksi primer.
   - *WAR (Write After Read):* Upaya menimpa data pada alamat yang belum ditarik pelepasannya oleh instruksi sebelumnya.
   - *WAW (Write After Write):* Operasi penulisan oleh instruksi berturut-turut yang terjadi dengan urutan penyelesaian terbalik.
3. **Control Hazard:** Terjadi akibat instruksi percabangan yang memaksa pipeline membatalkan eksekusi operasional karena kegagalan prediksi jalur referensi alamat program.

> [!note] Branch Prediction
> Mitigasi sirkuit untuk memecahkan *Control hazard*. Algoritma perangkat keras dinamis menganalisis probabilitas masa lalu dari eksekusi perangkat lunak (melalui arsitektur *State Diagram*) untuk memprediksi arah percabangan sebelum komputasi berakhir, mereduksi kuantitas tindakan pembilasan instruksi (*pipeline flushing*).

---

## 6. Implementasi Arsitektural: x86 vs ARM

### A. Intel x86 (Arsitektur CISC)
- Menggunakan *5-stage pipeline* yang memisahkan proses dekode menjadi dua tahap (*Decode Stage 1 & 2*) untuk mengevaluasi variasi panjang instruksi secara dinamis.
- Evolusi register *general-purpose* ke arsitektur 32-bit (EAX, dll) dengan presisi sirkuit *Numeric* ekstensif 80-bit khusus kalkulasi referensi *Floating-point*.
- Mengimplementasikan Register **MMX** yang dipetakan secara fisik (*mapping*) bertumpuk merangkap di atas blok *mantissa* Register *Floating-point* 79-bit.
- Status diatur terpusat melalui **EFLAGS Register** 32-bit.
- Eksepsi dikendalikan melalui tabel vektor interupsi statis yang diposisikan di ruang memori terendah.

### B. Prosesor ARM (Arsitektur RISC)
- Mengimplementasikan metode pemrosesan *Load/store*, di mana seluruh modul kalkulasi instruksional memanipulasi operan secara murni di dalam register internal tanpa modifikasi data di alamat memori eksternal secara langsung.
- Mengintegrasikan **Barrel Shifter** sebelum titik terminal input *Arithmetic and Logic Unit (ALU)*, memampukan modifikasi geser (*bitwise shift*) dan operasi aritmatika dieksekusi terintegrasi pada satu interval kalkulasi transmisi *clock signal*.
- Menjalankan **Eksekusi Kondisional** langsung yang dipetakan pada 4-bit pertama struktur spesifik setiap *Opcode* instruksi, meminimalisir secara drastis pembatalan operasional pipeline.
- Menunjang parameter spesifisitas penanganan interupsi melalui pengaplikasian tujuh mode eksekusi perangkat keras independen.
- Mengaktifkan metode substitusi arsitektural instan melalui ketersediaan perangkat keras **Shadow Registers** (*R8_fiq* hingga *R14_fiq*) yang langsung memutus dan menggantikan register generalis saat transmisi interupsi prioritas tinggi (*Fast Interrupt/FIQ*) terdeteksi, sehingga mengeliminasi total penundaan *overhead* operasi perpindahan konteks register ke dalam sistem memori *stack*.


# Bab 13: Reduced Instruction Set Computers (RISC)
*Tags: #OrganisasiKomputer #Arsitektur #RISC #CISC #Pipelining #Register #Bab13*

---
## 1. Latar Belakang: CISC vs RISC dan Kesenjangan Semantik
Secara historis, terdapat kesenjangan semantik (*Semantic Gap*) antara operasi rumit pada Bahasa Pemrograman Tingkat Tinggi (HLL seperti C atau Pascal) dengan sirkuit dasar pada arsitektur komputer [1].

Pendekatan **CISC (Complex Instruction Set Computer)** mencoba menutup kesenjangan ini dengan menciptakan ratusan instruksi perangkat keras yang sangat rumit dan panjang format yang bervariasi (hingga 57 byte per instruksi pada VAX) [2], [3]. Tujuannya adalah untuk menyederhanakan kerja kompilator dan memperkecil ukuran *file* program di memori [4].

Namun, penelitian statistik terhadap eksekusi program HLL menunjukkan fakta sebaliknya:
- **Operasi Dominan:** Instruksi pemindahan nilai sederhana (seperti `ASSIGN`) mendominasi 38% hingga 45% dari seluruh operasi, bukan perhitungan matematika rumit [5].
- **Operan Dominan:** 55% data yang diproses adalah variabel skalar lokal (variabel tunggal), bukan *array* atau struktur matriks [6].
- **Prosedur:** Mayoritas pemanggilan fungsi (prosedur) menggunakan kurang dari 3 argumen parameter [6], [7].

> [!important] Implikasi Desain RISC
> Berdasarkan fakta di atas, arsitektur **RISC (Reduced Instruction Set Computer)** diciptakan dengan filosofi baru: Perangkat keras harus dioptimalkan untuk memindahkan variabel lokal secara kilat dan mengeksekusi fungsi sederhana secara cepat, bukan mengeksekusi instruksi rumit [7]. Hal ini melahirkan tiga pilar RISC: Register berjumlah masif, optimasi pipelining, dan biaya eksekusi sirkuit yang dapat diprediksi [7].

---

## 2. Manajemen Variabel: Solusi Perangkat Keras vs Perangkat Lunak
Karena pemanggilan prosedur dan variabel lokal adalah operasi yang paling sering terjadi, RISC harus meminimalkan akses ke memori utama (RAM) yang lambat [8].

### A. Solusi Hardware: Overlapping Register Windows (Jendela Register Tumpang-Tindih)
RISC (seperti pada prosesor SPARC) membangun ratusan register fisik di dalam CPU. Laci-laci ini dibagi menjadi "Jendela" yang dialokasikan untuk setiap prosedur [9].
Setiap jendela memiliki 3 bagian:
1. **Parameter Registers:** Untuk menerima argumen masuk.
2. **Local Registers:** Untuk variabel lokal prosedur tersebut.
3. **Temporary Registers:** Untuk mengirim argumen ke prosedur selanjutnya.

**Algoritma Tumpang-Tindih:** Saat Prosedur J memanggil Prosedur J+1, *Temporary Registers* dari J secara fisik ditumpang-tindih (dijadikan sirkuit yang sama) dengan *Parameter Registers* milik J+1 [9]. Transmisi argumen terjadi secara instan tanpa perlu memindahkan data ke memori [9].
Untuk menghindari kehabisan sirkuit, jendela-jendela ini disusun dalam arsitektur **Circular-Buffer** (Tumpukan Melingkar). Jika tumpukan penuh, jendela tertua akan dibuang ke memori eksternal [9], [8].

### B. Solusi Software: Graph Coloring (Pewarnaan Graf)
Jika prosesor tidak memiliki banyak register fisik, beban optimasi diserahkan kepada kompilator perangkat lunak.
Kompilator menggunakan algoritma **Graph Coloring**:
1. Kompilator menganalisis waktu aktif (*time sequence*) dari setiap variabel [10].
2. Variabel yang waktu aktifnya bertabrakan dihubungkan dengan garis pada sebuah graf interferensi [10].
3. Kompilator menugaskan "Warna" (mewakili Register Fisik) ke setiap simpul variabel. Aturan mutlaknya: Simpul yang saling terhubung tidak boleh memiliki warna yang sama [10]. Ini menjamin alokasi register yang aman dan bebas konflik [10].

---

## 3. Karakteristik Mutlak Arsitektur RISC
Prosesor RISC murni didefinisikan oleh karakteristik sirkuit berikut [11], [12]:
1. **Satu Instruksi Per Siklus Mesin:** Seluruh sirkuit pengambilan operan, kalkulasi ALU, dan penyimpanan harus selesai dalam satu *clock cycle* mesin secara konsisten [11].
2. **Operasi Register-ke-Register:** Seluruh perhitungan matematika murni dilakukan di dalam register internal. Akses ke memori RAM eksternal dibatasi mutlak HANYA untuk instruksi `LOAD` (Tarik) dan `STORE` (Simpan) [12].
3. **Mode Pengalamatan Sederhana:** Mode pencarian alamat dibatasi (umumnya hanya 1 atau 2 mode) untuk menyederhanakan Unit Kendali (*Control Unit*) [2], [12].
4. **Format Instruksi Sederhana:** Ukuran instruksi dikunci secara absolut pada satu ukuran (misalnya 4 byte konstan), memungkinkan dekode *opcode* dan akses register terjadi secara serentak (*simultaneously*) [2], [12].

> [!example] Bukti Efisiensi Transmisi RISC
> Pada operasi `A = B + C`, arsitektur Memory-to-Memory (CISC) akan menghasilkan lalu lintas memori total sebesar **152 bytes** [13]. Sebaliknya, arsitektur Register-to-Register (RISC) memangkas lalu lintas memori turun drastis menjadi hanya **60 bytes** karena data dikalkulasi berulang di dalam register internal tanpa perlu terus ditulis ke luar [13].

---

## 4. Optimasi Pipelining di RISC
Keseragaman instruksi RISC sangat ideal untuk sistem *Pipelining*. Namun, instruksi percabangan (*Branch*) dapat menghentikan sirkuit. RISC mengatasi *Control Hazard* ini dengan:

### A. Delayed Branch (Percabangan Tertunda)
Eksekusi instruksi lompatan (*Jump*) ditunda efeknya hingga satu instruksi di bawahnya selesai dieksekusi [14]. 
**Mekanisme:** Kompilator akan memindahkan instruksi kalkulasi yang valid dari atas percabangan ke baris kosong tepat di bawah instruksi *Jump* (disebut *Delay Slot*) [14], [15]. Dengan demikian, sirkuit pipa tetap mengeksekusi instruksi yang berguna selagi menunggu prosesor menyelesaikan penarikan alamat lompatan, mengeliminasi siklus menganggur (*NOOP*) [15], [16].


### B. Definisi Delayed Load
**Delayed Load** adalah metode optimasi sirkuit *pipelining* pada arsitektur RISC (Reduced Instruction Set Computer) yang dirancang secara struktural untuk mereduksi latensi siklus operasional yang terjadi selama eksekusi instruksi penarikan data dari memori eksternal (*LOAD*) [1].

#### 1. Mekanisme Operasional Perangkat Keras
Secara fungsional, perangkat keras memproses instruksi ini melalui tahapan eksekusi berikut [1, 2]:
1. **Penguncian Register:** Ketika instruksi *LOAD* diinisiasi, prosesor secara teknis mengunci (*lock*) register destinasi/target yang akan menampung data dari memori utama.
2. **Kelanjutan Eksekusi Sekuensial:** Alih-alih membekukan sirkuit pipa (*pipeline stall*) untuk menunggu data tiba, prosesor secara paralel melanjutkan eksekusi aliran instruksi (*instruction stream*) yang berada pada baris selanjutnya.
3. **Kondisi Penundaan Sinkronisasi (Idle):** Sirkuit prosesor baru akan bertransisi ke status *idle* (menganggur) apabila instruksi selanjutnya secara absolut membutuhkan kalkulasi dari register target, namun operasi *LOAD* pada memori tersebut masih belum berstatus komplit.

> [!abstract] Optimasi Tingkat Kompilator (Software Intervention)
> Untuk menghindari transisi prosesor ke status *idle*, perangkat lunak kompilator mengeksekusi manipulasi urutan kode mesin melalui algoritma **Re-arranging instructions** (pengaturan ulang instruksi) [1, 2]. 
> 
> Kompilator secara sistematis akan menyisipkan instruksi-instruksi komputasi independen (instruksi yang tidak memiliki relasi referensi memori terhadap register yang sedang dikunci) ke dalam sekuens baris tepat di bawah instruksi *LOAD*. Manipulasi tata letak instruksi ini memungkinkan Unit Kendali (Control Unit) dan ALU untuk mengeksekusi pekerjaan fungsional yang valid (*useful work*) secara simultan, persis bersamaan dengan interval waktu saat memori sedang mentransmisikan operan muatannya [1, 2].

### C. Loop Unrolling (Penguraian Gelung)
Menggandakan (*replicate*) badan instruksi di dalam struktur perulangan (*loop*) secara statis di dalam kode [14]. 
**Mekanisme:** Alih-alih melakukan iterasi sebanyak 100 kali, kompilator menggabungkan dua operasi matematis di dalam satu blok iterasi, sehingga perulangan hanya dieksekusi 50 kali [16], [17]. Ini mengurangi frekuensi instruksi *branch* secara drastis dan meningkatkan paralelisme [14], [15].

---

## 5. Implementasi Fisik Prosesor RISC

### A. MIPS R4000
- **Format Instruksi:** Memiliki format 64-bit konstan yang dipecah menjadi 3 tipe: *I-Type* (Immediate), *J-Type* (Jump), dan *R-Type* (Register) [18].
- **Superpipelining:** R4000 mengekspansi sirkuit pipa tradisional 5-tahap menjadi **8 Tahap Fungsional Paralel**. Siklus *Instruction Fetch* dan *Data Cache* dibelah menjadi dua interval waktu sirkuit (*First half* dan *Second half*) sehingga jam internal berdetak dua kali lebih cepat dari siklus memori, memberikan *throughput* yang superior [19], [20].

### B. SPARC (Scalable Processor Architecture)
- Diciptakan oleh Sun Microsystems berbasis model Berkeley RISC [21].
- **Register Windows:** Memiliki hingga 136 register fisik. Namun, perangkat lunak hanya "melihat" 32 register logis dalam satu waktu [22]. Register ini berputar membentuk tumpukan sirkular yang diindikasikan oleh sirkuit *Current Window Pointer (CWP)* [22].
- **Minimalisme Pengalamatan:** Format dan mode pengalamatannya dirampingkan secara ekstrem, murni mensimulasikan pergerakan memori dengan komputasi register absolut (seperti menjumlahkan jarak dengan Register 0 yang nilainya terhubung ke *ground*/konstan nol) [23], [24].



# Bab 14: Paralelisme Tingkat Instruksi dan Prosesor Superscalar
*Tags: #OrganisasiKomputer #Arsitektur #Superscalar #Pipelining #Intelx86 #ARM #Bab14*

---
## 1. Definisi dan Konsep Dasar Superscalar
Prosesor **Superscalar** adalah mesin yang dirancang untuk meningkatkan kinerja eksekusi instruksi skalar dengan cara mengeksekusi instruksi secara independen dan serentak (*concurrently*) di dalam jalur-jalur pipa (*pipelines*) yang berbeda.

> [!info] Perbandingan Evolusi Desain CPU
> - **Scalar Biasa (4-stage pipeline):** Hanya bisa memproses maksimal 1 instruksi per siklus waktu (1 jalur pipa utama).
> - **Superpipelined:** Membelah tahapan instruksi menjadi lebih kecil (setengah siklus jam) sehingga instruksi bisa masuk susul-menyusul lebih cepat, namun tetap di 1 jalur utama.
> - **Superscalar:** Menggandakan perangkat keras (seperti *Integer Unit* dan *Floating-point Unit*). Bisa menarik dan memproses 2, 3, atau 4 instruksi di detik/siklus yang persis bersamaan. 
> *Catatan: Prosesor Superscalar terbukti dapat memberikan percepatan (Speedup) 1.58 hingga 8 kali lipat.*

---

## 2. Batasan Paralelisme (Constraints)
Kinerja mesin Superscalar dibatasi oleh seberapa independen instruksi di dalam sebuah program (disebut *Instruction-Level Parallelism / ILP*). Batasan ini disebut dependensi atau *hazards*:

1. **True Data Dependency (RAW - Read After Write):** Instruksi kedua tidak bisa dieksekusi karena harus menunggu hasil perhitungan dari instruksi pertama.
2. **Procedural Dependency:** Terjadi akibat instruksi percabangan (*Branch*). Prosesor harus menunggu kepastian arah cabang sebelum bisa menarik instruksi selanjutnya.
3. **Resource Conflict:** Dua instruksi butuh menggunakan perangkat keras yang sama (misal: ALU yang sama) di waktu yang bersamaan.
4. **Output Dependency (WAW - Write After Write):** Dua instruksi mencoba menulis ke laci register memori yang sama. Jika urutannya terbalik, data akhirnya akan salah.
5. **Antidependency (WAR - Write After Read):** Instruksi kedua menimpa laci register sebelum instruksi pertama sempat membacanya.

---

## 3. Kebijakan Penerbitan Instruksi (Instruction Issue Policy)
Ini adalah protokol "Mandor" CPU dalam mengatur urutan penarikan (*Fetch*), eksekusi (*Execute*), dan penulisan hasil (*Write*). Ada 3 tingkatan kecanggihan:

1. **In-order issue & In-order completion:** Kaku. Instruksi ditarik berurutan dan diselesaikan berurutan. Sangat lambat jika ada *hazard*.
2. **In-order issue & Out-of-order completion:** Instruksi ditarik berurutan, tapi yang selesai dihitung duluan boleh langsung menulis hasilnya. Membuka risiko *Output Dependency (WAW)*.
3. **Out-of-order issue & Out-of-order completion:** Mode paling mutakhir! Prosesor memasukkan instruksi ke "Ruang Tunggu" (*Window of Execution*). Jika instruksi No.1 macet, prosesor akan melompati antrean dan mengeksekusi instruksi No.5 yang datanya sudah siap. Di akhir tahap (*Commit*), urutan ini dirapikan kembali agar hasilnya tetap valid.

---

## 4. Register Renaming (Ganti Nama Laci Register)
> [!warning] Solusi Untuk Konflik Nama Register (WAW & WAR)
> Mode *Out-of-order* akan menyebabkan tabrakan penulisan jika banyak instruksi menggunakan laci register arsitektur yang sama (misalnya Register R1).
> 
> **Mekanisme Solusi:** Perangkat keras secara dinamis "meminjamkan" laci fisik rahasia/cadangan (*hardware registers*) kepada instruksi tersebut. Jadi, meskipun di kodingan tertulis "R1", sirkuit membelokkannya ke "R1-Palsu". Ini membebaskan CPU dari belenggu *Output Dependency* dan *Antidependency*, sehingga kecepatan (*Speedup*) prosesor bisa meroket.

---

## 5. Implementasi Fisik di Dunia Nyata

### A. Intel Core Microarchitecture (Superscalar Liar & Kompleks)
Prosesor Intel PC mengeksekusi instruksi CISC (x86) yang panjangnya tak menentu. 
- **Front End:** Unit ini mengambil instruksi x86 yang rumit, lalu menebak arah percabangannya (*Branch Prediction Unit*). Sirkuit *Dekoder* kemudian **memecah** instruksi x86 tersebut menjadi bagian-bagian kecil ala RISC yang disebut **Micro-ops** (118-bit).
- **Out-of-Order Execution Logic:** *Micro-ops* dikirim ke *Reorder Buffer (ROB)* yang berkapasitas 126 entri. Di tahap *Allocate*, 16 laci arsitektur x86 diubah namanya (*Register Renaming*) ke dalam **128 laci perangkat keras fisik**. Setelah itu, *Scheduler* menembakkan instruksi-instruksi ini secara acak/paralel (*Out-of-order*) ke unit ALU yang kosong.

### B. ARM Cortex-A8 (Superscalar Efisien & Berurutan)
ARM yang menenagai *Smartphone* memiliki filosofi berbeda demi menghemat baterai. Ia menggunakan arsitektur **Superscalar In-Order (Berurutan)** dengan **Dual Pipeline** (Pipa 0 dan Pipa 1).
- **Syarat Dual-Issue:** ARM bisa menjalankan 2 instruksi bersamaan, TAPI dengan syarat yang sangat ketat:
  - Hanya boleh 1 *Load/Store* per siklus.
  - Hanya boleh 1 instruksi *Multiply (Perkalian)* (wajib di pipa 0).
  - Hanya boleh 1 instruksi *Branch*.
  - Jika ada perebutan register (*Data Hazard*), pipa akan dinonaktifkan sebelah dan instruksi dijalankan sendirian (*Single Issue*).
- **Penalti Memori:** Karena tidak menggunakan *Out-of-order*, ARM sangat sensitif terhadap kecepatan memori. Jika terjadi *Load data miss* (gagal mencari di *Cache L1*), pipa prosesor bisa tertunda/macet hingga **8 siklus**, atau **24 siklus** jika terjadi *TLB miss*.



# Bab 15: Pemrosesan Paralel (Parallel Processing)
*Tags: #OrganisasiKomputer #Arsitektur #ParallelProcessing #SMP #NUMA #Clusters #CloudComputing #Bab15*

---
## 1. Taksonomi Organisasi Prosesor Multipel (Taksonomi Flynn)
Arsitektur komputasi diklasifikasikan berdasarkan jumlah aliran instruksi (*Instruction Stream*) dan aliran data (*Data Stream*):
1. **SISD (Single Instruction, Single Data):** Prosesor tunggal (*uniprocessor*) mengeksekusi satu instruksi pada satu data memori.
2. **SIMD (Single Instruction, Multiple Data):** Satu instruksi mesin mengendalikan banyak elemen pemrosesan untuk beroperasi secara sinkron (*lockstep*) pada aliran data yang berbeda. Contoh: Array/Vector Processor.
3. **MISD (Multiple Instruction, Single Data):** Urutan data dikirim ke sejumlah prosesor yang mengeksekusi urutan instruksi berbeda (Tidak dikomersialkan).
4. **MIMD (Multiple Instruction, Multiple Data):** Kumpulan prosesor mengeksekusi instruksi berbeda pada kumpulan data berbeda. Terbagi menjadi:
   - *Shared Memory (Tightly Coupled):* Symmetric Multiprocessor (SMP) dan Nonuniform Memory Access (NUMA).
   - *Distributed Memory (Loosely Coupled):* Clusters.

---

## 2. Symmetric Multiprocessor (SMP)
**Definisi:** Sistem komputasi mandiri yang terdiri dari dua atau lebih prosesor berkemampuan setara, saling berbagi modul memori utama dan modul I/O tunggal melalui jaringan interkoneksi internal (umumnya arsitektur Bus), serta dikendalikan oleh satu Sistem Operasi (OS) terpadu.

**Karakteristik Arsitektur Bus pada SMP:**
- *Kelebihan:* Kesederhanaan arsitektural, skalabilitas fleksibel, dan keandalan tinggi (medium transmisi pasif).
- *Kelemahan:* Kinerja dibatasi oleh waktu siklus bus sentral (*bus cycle time*).

> [!abstract] Isu Desain Sistem Operasi SMP
> Sistem Operasi pada arsitektur SMP harus memfasilitasi fungsionalitas:
> - **Proses konkuren simultan:** OS harus *reentrant* untuk mencegah *deadlock*.
> - **Penjadwalan (Scheduling):** Menghindari konflik penugasan proses aktif.
> - **Sinkronisasi:** Menyediakan fasilitas *mutual exclusion*.
> - **Manajemen Memori:** Koordinasi perangkat *paging* lintas prosesor.
> - **Reliability:** Toleransi kegagalan perangkat keras (degradasi operasional yang terstruktur).

---

## 3. Koherensi Cache dan Protokol MESI
Penggunaan modul *cache* L1/L2 pada setiap prosesor SMP menyebabkan inkonsistensi data ketika satu prosesor memodifikasi memori *shared*. Solusi diselesaikan pada tingkat perangkat keras melalui protokol koherensi cache.

**Pendekatan Hardware (Snoopy Protocols):**
Setiap pengontrol *cache* mendistribusikan kewajiban koherensi dengan cara memantau/mengintai (*snoop*) aktivitas di jalur bus. Metode utamanya adalah **Write Invalidate**: Ketika satu prosesor menulis data, *cache* lain yang memiliki salinan data tersebut dipaksa untuk mengubah statusnya menjadi "Tidak Valid".

> [!note] Protokol MESI (Write Invalidate)
> Menetapkan status empat bit diskrit pada setiap baris cache:
> 1. **Modified (M):** Baris cache telah diubah secara lokal dan valid hanya di cache ini secara eksklusif. Salinan di memori utama tidak valid.
> 2. **Exclusive (E):** Baris cache sinkron dengan memori utama, dan tidak ada di cache prosesor lain.
> 3. **Shared (S):** Baris cache sinkron dengan memori utama, dan salinan identik ada di cache prosesor lain.
> 4. **Invalid (I):** Baris cache berisikan data yang telah kedaluwarsa.

---

## 4. Multithreading dan Chip Multiprocessors
Kinerja prosesor (MIPS rate) ditingkatkan dengan mengeksploitasi *Thread* (unit eksekusi yang dapat dijadwalkan secara independen dan berisi konteks *program counter* serta *stack*).
**Pendekatan Explicit Multithreading:**
- **Interleaved (Fine-grained):** Modul prosesor melakukan *thread switch* pada setiap siklus jam.
- **Blocked (Coarse-grained):** Modul prosesor mengeksekusi satu thread secara berkelanjutan hingga muncul latensi eksekusi (seperti *cache miss*).
- **Simultaneous Multithreading (SMT):** Instruksi dari multiple thread dikirim (*issued*) secara serentak menuju unit eksekusi superskalar pada siklus yang persis bersamaan.
- **Chip Multiprocessing:** Mereplikasi unit sirkuit prosesor logik secara harfiah ke dalam satu kepingan silikon (*Multi-core*).

---

## 5. Clusters (Kluster)
**Definisi:** Sekumpulan sistem komputer utuh (node) yang saling terhubung melalui jaringan I/O berkecepatan tinggi, beroperasi secara kolektif untuk menyimulasikan ilusi sumber daya komputasi tunggal (*Single System Image*).
- **Keunggulan:** Skalabilitas absolut dan inkremental tak terbatas, rasio harga/kinerja superior, dan redundansi sirkuit (*High availability*).
- **Desain Failover OS:** Mentransfer aplikasi dari node yang mengalami malfungsi perangkat keras menuju node siaga di dalam jaringan kluster.
- **Metode Konfigurasi:** *Passive Standby*, *Active Secondary*, *Separate Servers*, dan *Servers Share Disks* (biasanya dipasangkan dengan sirkuit RAID).

---

## 6. Nonuniform Memory Access (NUMA)
**Definisi:** Arsitektur memori *shared* yang mengeleminasi batasan trafik bus SMP. NUMA mengintegrasikan *multiple node* di mana semua node memetakan memori mereka ke dalam **satu ruang pengalamatan memori logik global**.
- **Karakteristik Akses:** Kecepatan/latensi akses memori oleh suatu prosesor bervariasi bergantung pada lokasi sirkuit; akses ke *Local Memory* sangat cepat, sedangkan akses ke *Remote Node Memory* melintasi jaringan interkoneksi dan memiliki latensi yang tinggi.
- **Cache-Coherent NUMA (CC-NUMA):** Mengaplikasikan protokol *Directory* untuk mempertahankan validitas tingkat *cache* melintasi *interconnection network* berskala masif.

---

## 7. Cloud Computing
**Definisi:** Implementasi abstraksi dari infrastruktur jaringan kluster server raksasa untuk menghantarkan layanan komputasi komersial dengan kapabilitas *rapid elasticity* dan pemusatan sumber daya (*resource pooling*).
- **Service Models:**
  1. *SaaS (Software as a Service):* Pengguna berinteraksi eksklusif dengan perangkat lunak tingkat atas (infrastruktur tidak kasat mata).
  2. *PaaS (Platform as a Service):* Penyediaan *platform* pengembangan tanpa kontrol atas infrastruktur *hardware* mendasar.
  3. *IaaS (Infrastructure as a Service):* Pengguna disewakan akses administratif fundamental (CPU virtual, penyimpanan, konfigurasi memori OS).
- **Deployment Models:** *Public cloud, Private cloud, Community cloud, Hybrid cloud*.
- **NIST Reference Architecture:** Mendefinisikan lapisan aktor operasional yang meliputi *Cloud Provider, Cloud Consumer, Cloud Broker, Cloud Auditor,* dan *Cloud Carrier*.
