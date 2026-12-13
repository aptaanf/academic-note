---
title: "Manajemen Memori Utama (Main Memory)"
course: "Sistem Operasi"
meeting: "P8"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-10-20
---

# P8: Manajemen Memori Utama (Main Memory)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | 🏠 **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | ➡️ **Selanjutnya:** [[P9_Memori_Virtual|P9: Memori Virtual]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 8 (P8) ini membahas fondasi, arsitektur, dan algoritma **Manajemen Memori Utama (*Main Memory Management*)** pada sistem operasi modern, merujuk pada *Silberschatz, Galvin, and Gagne (Operating System Concepts, 10th Edition, Chapter 9)*. Pembahasan diawali dari keterbatasan perangkat keras memori, fenomena kelambatan memori (*memory stall*), serta mekanisme proteksi ruang alamat berbasis pasangan register dasar dan batas (*base and limit registers*). Selanjutnya dibedah tiga tahapan pengikatan alamat (*address binding*), pemisahan fundamental antara **ruang alamat logis (*virtual*)** dan **ruang alamat fisik** oleh **Unit Manajemen Memori (*Memory-Management Unit* / MMU)**, pemuatan dinamis (*dynamic loading*), dan penautan dinamis (*dynamic linking / shared libraries*).
> 
> Bagian inti modul ini membandingkan teknik alokasi memori kontigu (*contiguous allocation* dengan algoritma *First-Fit, Best-Fit, Worst-Fit*) dan analisis anomali fragmentasi eksternal (termasuk *50-Percent Rule* Knuth) serta fragmentasi internal. Modul kemudian mendalami arsitektur **Segmentasi (*Segmentation*)** yang mendukung sudut pandang pemrogram, sebelum beralih ke paradigma dominan modern: **Pemberian Halaman (*Paging*)**. Topik paging dianalisis secara matematis dan arsitektural—mencakup translasi alamat $\langle p, d \rangle \to \langle f, d \rangle$, akselerasi perangkat keras via **Translation Look-aside Buffer (TLB)** dan kalkulasi *Effective Access Time* (EAT), bit proteksi (*valid-invalid*), serta halaman berbagi (*shared reentrant code*). Struktur tabel halaman tingkat lanjut diperiksa secara mendalam (*Hierarchical Paging, Hashed/Clustered Page Tables, Inverted Page Tables*), diikuti mekanisme pertukaran proses (*swapping* dan penanganan memori pada iOS/Android), serta diakhiri dengan studi kasus arsitektur riil industri: **Intel IA-32 (segmentasi + paging + PAE)**, **Intel x86-64 (paging 4-tingkat)**, dan **ARMv8 (hierarki mikro-TLB)**.

---

## 📑 Daftar Isi

- [[#1. Latar Belakang & Fondasi Perangkat Keras Memori]]
  - [[#1.1 Prinsip Dasar Eksekusi Program dan Hierarki Memori]]
  - [[#1.2 Masalah Disparitas Kecepatan dan Fenomena *Memory Stall*]]
  - [[#1.3 Proteksi Memori: Register Dasar (*Base*) dan Register Batas (*Limit*)]]
  - [[#1.4 Sirkuit Proteksi Alamat Perangkat Keras (*Hardware Address Protection*)]]
- [[#2. Pengikatan Alamat (*Address Binding*) & Ruang Alamat Logis vs Fisik]]
  - [[#2.1 Konsep Antrean Masukan (*Input Queue*) dan Transformasi Alamat]]
  - [[#2.2 Tiga Waktu Pengikatan Alamat (*Binding Times*)]]
  - [[#2.3 Pemrosesan Multitahap Program Pengguna (*Multistep Processing*)]]
  - [[#2.4 Ruang Alamat Logis vs Ruang Alamat Fisik]]
  - [[#2.5 Unit Manajemen Memori (*Memory-Management Unit* / MMU)]]
  - [[#2.6 Pemuatan Dinamis (*Dynamic Loading*) vs Penautan Dinamis (*Dynamic Linking*)]]
- [[#3. Alokasi Memori Kontigu & Permasalahan Fragmentasi]]
  - [[#3.1 Konsep Alokasi Kontigu (*Contiguous Allocation*)]]
  - [[#3.2 Skema Partisi Variabel (*Variable-Partition Allocation*)]]
  - [[#3.3 Masalah Alokasi Penyimpanan Dinamis (*Dynamic Storage-Allocation Problem*)]]
  - [[#3.4 Analisis Fragmentasi: Eksternal vs Internal]]
  - [[#3.5 Solusi Kompaksi (*Compaction*) dan Masalah Operasi I/O]]
- [[#4. Segmentasi (*Segmentation*)]]
  - [[#4.1 Sudut Pandang Pemrogram Terhadap Memori (*User's View*)]]
  - [[#4.2 Arsitektur dan Perangkat Keras Segmentasi]]
  - [[#4.3 Proteksi dan Berbagi Segmen (*Sharing*)]]
- [[#5. Pemberian Halaman (*Paging*)]]
  - [[#5.1 Prinsip Fundamental dan Eliminasi Fragmentasi Eksternal]]
  - [[#5.2 Skema Translasi Alamat Paging Perangkat Keras]]
  - [[#5.3 Contoh Numerik Konkret Paging]]
  - [[#5.4 Analisis Fragmentasi Internal pada Paging]]
- [[#6. Akselerasi Perangkat Keras: Translation Look-aside Buffer (TLB)]]
  - [[#6.1 Masalah Akses Memori Ganda (*The Two Memory Access Problem*)]]
  - [[#6.2 Arsitektur dan Karakteristik TLB]]
  - [[#6.3 Formulasi Waktu Akses Efektif (*Effective Access Time* / EAT)]]
- [[#7. Proteksi Memori & Halaman Bersama (*Shared Pages*)]]
  - [[#7.1 Bit Proteksi dan Valid-Invalid Bit]]
  - [[#7.2 Halaman Bersama (*Shared Pages*) dan Kode *Reentrant*]]
- [[#8. Struktur Tabel Halaman Tingkat Lanjut (*Page Table Structures*)]]
  - [[#8.1 Paging Bertingkat / Hierarkis (*Hierarchical Paging*)]]
  - [[#8.2 Tabel Halaman Ter-hash (*Hashed Page Tables*)]]
  - [[#8.3 Tabel Halaman Terbalik (*Inverted Page Tables*)]]
- [[#9. Pertukaran Memori (*Swapping*)]]
  - [[#9.1 Konsep Swapping Standar dan Backing Store]]
  - [[#9.2 Analisis Waktu Pergantian Konteks pada Swapping]]
  - [[#9.3 Swapping dengan Paging (*Paging Swapping*)]]
  - [[#9.4 Penanganan Memori pada Sistem Bergerak (*Mobile Systems: iOS dan Android*)]]
- [[#10. Studi Kasus Arsitektur Nyata: Intel IA-32, x86-64, dan ARMv8]]
  - [[#10.1 Arsitektur Intel IA-32 (Pentium 32-Bit)]]
  - [[#10.2 Arsitektur Intel x86-64 (AMD64 / EM64T)]]
  - [[#10.3 Arsitektur ARMv8 (Prosesor Seluler)]]

---

## 1. Latar Belakang & Fondasi Perangkat Keras Memori

### 1.1 Prinsip Dasar Eksekusi Program dan Hierarki Memori
Sebuah program komputer yang tersimpan di media penyimpanan sekunder (cakram keras atau SSD) adalah berkas pasif berisi instruksi biner. Agar dapat dieksekusi oleh unit pemroses sentral (*Central Processing Unit* / CPU), program tersebut harus:
1. Dimuat (*brought from disk*) ke dalam memori utama (*main memory / RAM*).
2. Ditempatkan di dalam konteks sebuah proses yang aktif (*placed within a process*).

Dari perspektif arsitektur perangkat keras, **hanya memori utama dan register-register CPU yang dapat diakses secara langsung oleh CPU** melalui bus sistem. Perangkat instruksi mesin tidak dapat mengeksekusi operan yang berada langsung di dalam media penyimpanan sekunder tanpa memindahkannya terlebih dahulu ke memori utama.

Unit memori (*memory unit*) hanya memandang sistem komputasi sebagai aliran alamat memori biner yang berkelanjutan:
- **Operasi Baca (*Read*):** Menerima alamat memori $\to$ mengirimkan data/instruksi yang tersimpan di alamat tersebut ke CPU.
- **Operasi Tulis (*Write*):** Menerima alamat memori + data $\to$ menyimpan data ke lokasi memori yang dituju.

### 1.2 Masalah Disparitas Kecepatan dan Fenomena *Memory Stall*
Terdapat jurang performa (*speed gap*) yang sangat masif di antara register CPU dan memori utama:
- **Akses Register:** Berlangsung dalam **satu siklus detak CPU (*one CPU clock cycle*)** atau bahkan kurang melalui teknik *pipelining*.
- **Akses Memori Utama:** Membutuhkan **puluhan hingga ratusan siklus detak CPU** melalui interkoneksi bus memori.

Ketika CPU mengeksekusi instruksi yang membutuhkan data dari memori utama dan data tersebut belum tersedia, CPU terpaksa menghentikan eksekusinya sementara. Kondisi ini disebut **Kelambatan Memori (*Memory Stall*)**. Untuk menjembatani jurang kecepatan ini, perancang perangkat keras menempatkan memori perantara berkecepatan tinggi yang disebut **Memori Sembunyi (*Cache Memory*)** di antara CPU dan memori utama. Cache diatur secara hierarkis (L1, L2, L3) pada tingkat silikon perangkat keras untuk meminimalkan terjadinya memory stall tanpa intervensi langsung dari sistem operasi.

```mermaid
flowchart LR
    CPU["CPU Core<br/>(Registers: <= 1 cycle)"] <--> Cache["Cache L1 / L2 / L3<br/>(SRAM: 2 - 20 cycles)"]
    Cache <--> MainMem["Memori Utama<br/>(DRAM: 100 - 300 cycles<br/><i>Memory Stall Risk</i>)"]
    MainMem <--> Storage["Penyimpanan Sekunder<br/>(SSD / HDD: Milliseconds)"]
```

### 1.3 Proteksi Memori: Register Dasar (*Base*) dan Register Batas (*Limit*)
Dalam lingkungan multiprogramming di mana banyak proses berada di memori secara serentak, sistem operasi wajib menjamin bahwa:
1. Suatu proses pengguna (*user process*) **hanya dapat mengakses alamat memori yang berada di dalam ruang alamat legal miliknya**.
2. Proses pengguna tidak dapat memodifikasi kode atau struktur data milik sistem operasi maupun milik proses lain.

Mekanisme proteksi paling dasar pada arsitektur perangkat keras diimplementasikan menggunakan sepasang register khusus:
- **Register Dasar (*Base Register*):** Menyimpan alamat fisik terkecil (*smallest legal physical memory address*) yang dialokasikan untuk proses tersebut.
- **Register Batas (*Limit Register*):** Menentukan rentang ukuran (*range / size*) dari ruang alamat logis proses.

![[so-bab8-base-limit-registers-hardware-protection-01.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.1 Proteksi Memori Berbasis Register Base dan Limit
> - **Komponen dan Peta Alamat:** Gambar di atas mengilustrasikan pembagian memori fisik menjadi partisi sistem operasi (alamat rendah `0` hingga `256000`) dan beberapa ruang proses pengguna.
> - **Batas Alamat Legal:** Sebuah proses pengguna dialokasikan pada alamat fisik awal $\text{Base} = 300040$ dengan ukuran alokasi $\text{Limit} = 120900$.
> - **Kalkulasi Rentang Fisik:**
>   - Alamat fisik terendah: $\text{Base} = 300040$.
>   - Alamat fisik tertinggi yang diizinkan: $\text{Base} + \text{Limit} = 300040 + 120900 = 420940$.
> - **Kesimpulan Teknis:** Setiap upaya penulisan atau pembacaan memori oleh proses ini di luar interval tertutup $[300040, 420940)$ dikategorikan sebagai pelanggaran ilegal dan dicegah secara fisik oleh gerbang sirkuit perangkat keras.

### 1.4 Sirkuit Proteksi Alamat Perangkat Keras (*Hardware Address Protection*)
Setiap alamat memori yang dihasilkan oleh CPU saat berada di **Mode Pengguna (*User Mode*)** wajib diverifikasi oleh rangkaian komparator perangkat keras secara *real-time* sebelum sinyal alamat dialirkan ke pin bus memori fisik.

![[so-bab8-hardware-address-protection-relocation-02.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.2 Logika Perangkat Keras Proteksi Alamat
> - **Alur Komparasi Ganda:**
>   1. CPU memancarkan alamat memori yang diminta.
>   2. **Komparator 1:** Menguji apakah $\text{Address} \ge \text{Base}$. Jika `No`, sirkuit langsung memicu interupsi perangkat lunak: **Trap ke sistem operasi (kesalahan pengalamatan ilegal / *illegal addressing error*)**.
>   3. Jika `Yes`, sinyal diteruskan ke **Komparator 2**: Menguji apakah $\text{Address} < \text{Base} + \text{Limit}$. Jika `No`, dipicu trap kesalahan pengalamatan ilegal ke OS.
>   4. Jika kedua pengujian bernilai `Yes`, alamat tersebut dinyatakan sah dan sinyal diizinkan mengakses sel memori fisik (*physical memory*).
> - **Aturan Privilese Khusus:** Instruksi mesin untuk memuat (*load*) nilai baru ke dalam register base dan limit dikategorikan sebagai **Instruksi Terprivilese (*Privileged Instructions*)**. Instruksi ini hanya dapat dieksekusi saat CPU berada di **Mode Kernel (*Kernel Mode / Ring 0*)**, mencegah program jahat mengubah batas memorinya sendiri.

Formulasi matematis kondisi legalitas akses memori:
$$\text{Base} \le \text{Physical Address} < \text{Base} + \text{Limit}$$
*Keterangan:*
- $\text{Physical Address}$ : Alamat fisik aktual yang dituju di modul RAM.
- $\text{Base}$ : Nilai register dasar proses aktif.
- $\text{Limit}$ : Nilai register batas (panjang alokasi memori proses).

---

## 2. Pengikatan Alamat (*Address Binding*) & Ruang Alamat Logis vs Fisik

### 2.1 Konsep Antrean Masukan (*Input Queue*) dan Transformasi Alamat
Program yang berada di disk dan siap dimuat ke memori untuk dieksekusi membentuk sebuah **Antrean Masukan (*Input Queue*)**. Tanpa dukungan relokasi, program harus selalu dimuat ke alamat fisik `0000`, yang tentu sangat tidak fleksibel dan mustahil diterapkan pada sistem multiprogramming modern karena alamat `0000` umumnya telah ditempati oleh vektor interupsi sistem operasi.

Sepanjang siklus hidupnya, alamat-alamat dalam program direpresentasikan dalam format yang berbeda:
1. **Kode Sumber (*Source Code*):** Alamat direpresentasikan secara **Simbolis (*Symbolic Addresses*)**, seperti nama variabel `count`, nama fungsi `calculate_total()`, atau label lompatan `loop_start`.
2. **Kode Terkompilasi (*Compiled Code / Object Module*):** Kompiler mengikat (*bind*) alamat simbolis ke dalam **Alamat Terelokasi (*Relocatable Addresses*)**, misalnya: *"14 byte setelah awal modul objek ini"*.
3. **Pemuatan / Penautan (*Linker & Loader*):** Editor penaut (*linkage editor*) atau pemuat (*loader*) mengikat alamat terelokasi menjadi **Alamat Absolut (*Absolute Addresses*)**, misalnya alamat fisik definitif `74014`.

### 2.2 Tiga Waktu Pengikatan Alamat (*Binding Times*)
Pengikatan instruksi dan data ke alamat memori fisik dapat terjadi pada salah satu dari tiga tahapan berikut:

| Waktu Pengikatan (*Binding Time*) | Mekanisme & Karakteristik Teknis | Fleksibilitas Relokasi | Konsekuensi & Kebutuhan Hardware |
| :--- | :--- | :--- | :--- |
| **1. Waktu Kompilasi (*Compile Time*)** | Jika lokasi memori awal diketahui secara pasti (*a priori*) saat kompilasi, kompiler langsung menghasilkan **Kode Absolut (*Absolute Code*)**. | **Sangat Kaku**: Jika alamat awal berubah, seluruh kode sumber **wajib dikompilasi ulang** (*recompile*). | Digunakan pada sistem tertanam (*embedded systems*) sederhana atau program boot ROM (BIOS). |
| **2. Waktu Pemuatan (*Load Time*)** | Jika lokasi memori tidak diketahui saat kompilasi, kompiler menghasilkan **Kode Terelokasi (*Relocatable Code*)**. Pengikatan ke alamat absolut dilakukan oleh *loader* saat program dimasukkan ke RAM. | **Moderat**: Jika alamat awal berubah, program cukup dimuat ulang (*reload*) tanpa perlu kompilasi ulang. | Kode tidak dapat berpindah lokasi fisik di memori selama masa eksekusinya. |
| **3. Waktu Eksekusi (*Execution Time / Run Time*)** | Pengikatan ditunda hingga saat program benar-benar berjalan. Digunakan jika proses dapat dipindahkan (*moved/swapped*) dari satu segmen memori ke segmen lain selama eksekusinya. | **Sangat Fleksibel**: Proses dapat dipindah ke mana saja di memori fisik secara dinamis. | **Wajib memiliki dukungan perangkat keras khusus** pemetaan alamat (*Hardware Address Translation*), seperti MMU. |

### 2.3 Pemrosesan Multitahap Program Pengguna (*Multistep Processing*)

![[so-bab8-multistep-processing-user-program-03.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.3 Tahapan Pemrosesan Program Pengguna
> - **Tahap 1: Waktu Kompilasi (*Compile Time*):** Berkas kode sumber (*source program*) diproses oleh kompiler atau assembler untuk menghasilkan modul objek (*object module*) biner beralamat relatif.
> - **Tahap 2: Editor Penautan (*Linkage Editor*):** Menggabungkan modul objek utama dengan modul objek lain yang dikompilasi terpisah serta pustaka sistem statis (*system library*) untuk membentuk **Modul Muat (*Load Module*)**.
> - **Tahap 3: Waktu Pemuatan (*Load Time*):** Pemuat (*loader*) membawa load module ke dalam memori utama. Jika menggunakan penautan dinamis (*dynamic linking*), pustaka sistem yang dimuat secara dinamis (*dynamically loaded system library*) dihubungkan saat proses siap berjalan.
> - **Tahap 4: Waktu Eksekusi (*Execution Time*):** Citra biner program aktif di memori (*in-memory binary memory image*) dieksekusi instruksi demi instruksi oleh CPU.

### 2.4 Ruang Alamat Logis vs Ruang Alamat Fisik
Pemisahan antara ruang alamat logis dan fisik adalah pilar paling fundamental dalam manajemen memori modern:
- **Alamat Logis (*Logical Address*):** Alamat yang dihasilkan secara internal oleh CPU saat mengeksekusi instruksi. Sering disebut juga sebagai **Alamat Virtual (*Virtual Address*)**.
- **Alamat Fisik (*Physical Address*):** Alamat aktual yang dimuat ke dalam *Memory Address Register* (MAR) pada perangkat keras bus memori dan dilihat oleh unit memori utama.
- **Ruang Alamat Logis (*Logical Address Space*):** Himpunan seluruh alamat logis yang dihasilkan oleh suatu program pengguna.
- **Ruang Alamat Fisik (*Physical Address Space*):** Himpunan seluruh alamat fisik yang berkorespondensi dengan alamat-alamat logis tersebut di dalam modul RAM.

> [!important] Aturan Pengikatan Alamat
> Pada skema pengikatan **Compile-Time** dan **Load-Time**, alamat logis **identik (sama persis)** dengan alamat fisik. Namun, pada skema pengikatan **Execution-Time**, alamat logis (virtual) **berbeda secara substansial** dengan alamat fisik aktual.

### 2.5 Unit Manajemen Memori (*Memory-Management Unit* / MMU)
Pemetaan dari alamat logis (virtual) ke alamat fisik pada waktu eksekusi dilakukan secara transparan dan berkecepatan tinggi oleh perangkat keras khusus bernama **Unit Manajemen Memori (*Memory-Management Unit* / MMU)**.

![[so-bab8-mmu-basic-concept-mapping-04.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.4 Peran Arsitektural MMU
> - **Aliran Sinyal:** CPU membangkitkan *logical address* $\to$ masuk ke unit MMU sebagai input $\to$ MMU menerjemahkan alamat via tabel relokasi atau tabel halaman $\to$ mengeluarkan *physical address* ke bus memori fisik. Program pengguna tidak pernah melihat atau memanipulasi alamat fisik nyata.

#### Skema Relokasi Dinamis dengan Register Relokasi
Bentuk MMU paling sederhana merupakan generalisasi dari skema register dasar, di mana register dasar kini disebut sebagai **Register Relokasi (*Relocation Register*)**. Nilai di dalam register relokasi secara otomatis ditambahkan ke setiap alamat logis yang dihasilkan proses pengguna pada saat dikirim ke memori.

![[so-bab8-mmu-relocation-register-example-05.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.5 Contoh Numerik Relokasi Dinamis
> - **Nilai Register:** Register relokasi disetel oleh sistem operasi pada nilai basis `14000`.
> - **Alamat Logis:** CPU mengeksekusi instruksi yang mengakses alamat logis `346`.
> - **Penjumlahan Perangkat Keras:** Sirkuit adder MMU menjumlahkan kedua nilai:
>   $$\text{Physical Address} = 14000 + 346 = 14346$$
> - **Hasil:** Unit memori fisik menerima permintaan baca/tulis pada lokasi absolut `14346`. Program pengguna menganggap memorinya dimulai dari alamat `0` hingga batas ukurannya.

Rumus umum relokasi dinamis sederhana:
$$\text{Physical Address} = \text{Logical Address} + \text{Relocation Register}$$
*Keterangan:*
- $\text{Physical Address}$ : Alamat fisik absolut pada chip memori.
- $\text{Logical Address}$ : Alamat pergeseran relatif yang dibangkitkan CPU ($0 \le \text{Logical Address} < \text{Limit}$).
- $\text{Relocation Register}$ : Alamat fisik awal tempat partisi proses diletakkan.

### 2.6 Pemuatan Dinamis (*Dynamic Loading*) vs Penautan Dinamis (*Dynamic Linking*)
Dua teknik penting untuk mengoptimalkan efisiensi penggunaan memori utama:

#### Pemuatan Dinamis (*Dynamic Loading*)
- **Prinsip Kerja:** Seluruh modul program tidak perlu dimuat sekaligus ke memori untuk dapat dieksekusi. Sebuah subrutin (*routine*) **tidak akan dimuat dari disk ke memori sampai subrutin tersebut benar-benar dipanggil (*called*)**.
- **Keunggulan:** Pemanfaatan ruang memori jauh lebih optimal. Kode-kode penanganan galat (*error-handling routines*) atau kasus-kasus langka yang jarang terjadi tidak akan pernah menghabiskan memori utama.
- **Implementasi:** Seluruh modul disimpan di disk dalam format muat terelokasi (*relocatable load format*). Pemuatan dinamis dirancang melalui logika program (arsitektur perangkat lunak) tanpa memerlukan dukungan arsitektur perangkat keras khusus dari OS, meskipun OS menyediakan pustaka pembantu API (*helper libraries*).

#### Penautan Dinamis (*Dynamic Linking*) dan Pustaka Bersama (*Shared Libraries*)
- **Penautan Statis (*Static Linking*):** Seluruh pustaka sistem (*system libraries*) digabungkan secara fisik bersama kode program pengguna oleh *linker* ke dalam citra biner monolitik. Setiap proses membawa salinan identik pustaka tersebut di memorinya, memboroskan ruang RAM dan kapasitas disk.
- **Penautan Dinamis (*Dynamic Linking*):** Proses penautan ditunda hingga waktu eksekusi program.
- **Mekanisme *Stub*:** Citra program hanya menyertakan kode kecil yang disebut **Stub**. Saat subrutin pustaka dipanggil:
  1. Stub memeriksa apakah pustaka yang bersangkutan sudah berada di memori utama.
  2. Jika belum ada, sistem operasi memuat pustaka tersebut ke memori.
  3. Stub kemudian **menggantikan dirinya sendiri dengan alamat fisik aktual dari subrutin** tersebut dan melompat mengeksekusi kode subrutin.
  4. Panggilan berikutnya langsung melompat ke alamat subrutin tanpa melalui stub lagi.
- **Pustaka Berbagi (*Shared Libraries* / DLL / `.so`):** Memungkinkan ratusan proses menggunakan satu salinan fisik pustaka C (`libc.so`) secara serentak di RAM. Mempermudah pembaruan (*patching*) pustaka sistem tanpa perlu mengompilasi ulang ribuan aplikasi pengguna (membutuhkan mekanisme *versioning* untuk mencegah konflik versi).

---

## 3. Alokasi Memori Kontigu & Permasalahan Fragmentasi

### 3.1 Konsep Alokasi Kontigu (*Contiguous Allocation*)
Dalam skema **Alokasi Kontigu**, memori utama umumnya dibagi menjadi dua partisi utama:
1. **Sistem Operasi Residen (*Resident OS*):** Ditempatkan pada partisi memori bawah (*low memory*) bersama dengan vektor interupsi perangkat keras.
2. **Proses-Proses Pengguna (*User Processes*):** Ditempatkan pada partisi memori atas (*high memory*).

Setiap proses pengguna dialokasikan dalam **satu blok memori tunggal yang bersambungan secara fisik (kontigu)**.

![[so-bab8-hardware-support-relocation-limit-registers-06.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.6 Dukungan Perangkat Keras Relokasi dan Limit pada Alokasi Kontigu
> - **Mekanisme Pengecekan:**
>   1. CPU memancarkan *logical address*.
>   2. **Komparator Batas:** Menguji apakah $\text{Logical Address} < \text{Limit Register}$.
>   3. Jika `No` (melebihi batas alokasi), sirkuit memicu **Trap: addressing error** untuk menghentikan proses ilegal.
>   4. Jika `Yes`, sinyal dialirkan ke **Adder Perangkat Keras (+)** untuk dijumlahkan dengan isi **Relocation Register**, menghasilkan *physical address* absolut.
> - **Dampak Operasional:** Memungkinkan kode kernel bersifat sementara (*transient code*) dan ukuran kernel dapat membesar atau mengecil secara dinamis selama sistem berjalan.

### 3.2 Skema Partisi Variabel (*Variable-Partition Allocation*)
Sistem operasi multiprogramming awal membagi memori menjadi beberapa partisi berukuran dinamis yang disesuaikan persis dengan kebutuhan ukuran tiap proses yang tiba.
- **Derajat Multiprogramming (*Degree of Multiprogramming*):** Dibatasi secara kaku oleh jumlah partisi yang dapat ditampung memori.
- **Lubang Bebas (*Hole*):** Blok memori bebas yang tersedia. Ketika proses berjalan, keluar, dan masuk silih berganti, lubang-lubang memori dengan berbagai variasi ukuran tersebar di seluruh memori.

![[so-bab8-variable-partition-allocation-holes-07.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.7 Dinamika Alokasi Partisi Variabel dan Penggabungan Lubang
> - **Keadaan Awal:** Memori menampung OS, Process 5, Process 8, dan Process 2.
> - **Terminasi Proses:** Ketika Process 8 selesai dan keluar dari sistem, ruang memorinya dibebaskan menjadi sebuah *hole* bebas.
> - **Kedatangan Proses Baru:** Process 9 tiba dengan ukuran yang muat di dalam hole bekas Process 8. Sisa memori yang tidak terpakai menjadi hole baru yang lebih kecil.
> - **Penggabungan Hole Berdekatan (*Coalescing*):** Jika dua atau lebih lubang memori bebas saling bersentuhan (*adjacent*), sistem operasi secara otomatis menggabungkannya menjadi satu blok lubang bebas yang lebih besar.

### 3.3 Masalah Alokasi Penyimpanan Dinamis (*Dynamic Storage-Allocation Problem*)
Bagaimana memilih lubang bebas berukuran $H$ dari daftar lubang yang tersedia untuk memenuhi permintaan memori proses berukuran $n$ ($H \ge n$)? Tiga strategi utama:

1. **First-Fit (Kesesuaian Pertama):**
   - Alokasikan lubang **pertama yang ditemukan yang cukup besar** untuk menampung proses.
   - Pencarian dapat dimulai dari awal daftar lubang atau dari titik di mana pencarian *first-fit* sebelumnya berakhir (*next-fit*).
   - **Karakteristik:** Algoritma tercepat karena berhenti begitu menemukan blok yang memenuhi syarat.
2. **Best-Fit (Kesesuaian Terbaik):**
   - Alokasikan lubang **terkecil yang cukup besar** untuk menampung proses.
   - Wajib menelusuri seluruh daftar lubang bebas (kecuali daftar telah diurutkan berdasarkan ukuran).
   - **Karakteristik:** Menghasilkan sisa lubang terkecil (*smallest leftover hole*). Namun, sisa lubang mikro ini sering kali terlalu kecil untuk dimanfaatkan proses lain.
3. **Worst-Fit (Kesesuaian Terburuk):**
   - Alokasikan lubang **paling besar yang tersedia** di memori.
   - Wajib menelusuri seluruh daftar lubang bebas (kecuali diurutkan secara menurun).
   - **Karakteristik:** Menghasilkan sisa lubang terbesar (*largest leftover hole*), dengan harapan sisa lubang tersebut masih cukup besar untuk menampung proses lain. Secara empiris, terbukti paling buruk dalam utilisasi penyimpanan.

> [!tip] Evaluasi Efisiensi
> Pengujian simulasi dan analitik menunjukkan bahwa **First-Fit dan Best-Fit secara konsisten mengungguli Worst-Fit** dalam hal efisiensi waktu eksekusi (*speed*) dan utilisasi kapasitas memori (*storage utilization*). First-fit umumnya lebih cepat dibandingkan Best-fit.

### 3.4 Analisis Fragmentasi: Eksternal vs Internal
Alokasi memori kontigu tidak dapat lepas dari dua patologi fragmentasi:

1. **Fragmentasi Eksternal (*External Fragmentation*):**
   - Terjadi ketika **total ruang memori bebas yang tersedia mencukupi untuk memenuhi permintaan proses, namun memori bebas tersebut terpecah-pecah menjadi potongan-potongan non-kontigu**.
   - Contoh: Terdapat total 50 MB memori bebas yang terdistribusi ke dalam 10 lubang terpisah masing-masing 5 MB. Proses yang membutuhkan alokasi kontigu sebesar 20 MB tidak dapat dimuat, meskipun total memori kosong jauh melebihi 20 MB.
2. **Fragmentasi Internal (*Internal Fragmentation*):**
   - Terjadi ketika **memori yang dialokasikan kepada proses sedikit lebih besar daripada ukuran memori yang diminta oleh proses tersebut**.
   - Selisih kelebihan memori ini berada di dalam batas partisi proses (*internal to partition*) tetapi dibiarkan menganggur dan tidak dapat diakses oleh proses lain.

#### Aturan 50-Persen (*The 50-Percent Rule* Knuth)
Berdasarkan analisis statistik formal oleh Donald Knuth terhadap alokasi First-Fit:
> Jika terdapat $N$ blok memori yang dialokasikan kepada proses aktif, maka rata-rata terdapat sekitar $0{,}5 N$ blok memori lainnya yang hilang dan terisolasi sebagai lubang fragmentasi eksternal.

Formulasi matematis rasio memori yang tidak terpakai:
$$\text{Fraksi Hilang} = \frac{0{,}5 N}{N + 0{,}5 N} = \frac{0{,}5 N}{1{,}5 N} = \frac{1}{3} \approx 33{,}33\%$$
*Keterangan:*
- $N$ : Jumlah blok partisi proses yang teralokasi di memori.
- $0{,}5 N$ : Estimasi jumlah blok lubang yang terperangkap akibat fragmentasi eksternal.
- Konsekuensi: **Sepertiga ($1/3$) dari kapasitas memori sistem berisiko menjadi tidak dapat digunakan sama sekali!**

### 3.5 Solusi Kompaksi (*Compaction*) dan Masalah Operasi I/O
Fragmentasi eksternal dapat diatasi melalui teknik **Kompaksi (*Compaction*)**:
- **Mekanisme:** Sistem operasi memindahkan dan menggeser posisi proses-proses aktif di memori fisik sedemikian rupa sehingga seluruh memori bebas disatukan menjadi satu blok kontigu raksasa.
- **Syarat Mutlak:** Kompaksi **hanya dapat dilakukan jika relokasi alamat bersifat dinamis dan dieksekusi pada waktu berjalan (*execution-time binding*)**. Jika program menggunakan pengikatan alamat waktu kompilasi atau waktu pemuatan, kompaksi mustahil dilakukan.
- **Kendala Operasi I/O (*The I/O Problem*):**
  Jika proses sedang menunggu operasi transfer data I/O (misalnya pembacaan berkas dari disk langsung ke buffer memori proses melalui Direct Memory Access / DMA), proses tersebut **dilarang dipindahkan**. Jika dipindahkan saat I/O berjalan, perangkat DMA akan menulis data ke alamat fisik lama yang kini mungkin telah ditempati oleh proses lain, merusak integritas memori.
- **Solusi I/O:**
  1. **Penguncian Salinan (*I/O Latching / Memory Pinning*):** Mengunci partisi proses di memori sehingga dilarang digeser selama operasi I/O belum tuntas.
  2. **Penyanggaan Ganda (*Double Buffering*):** Melakukan seluruh transfer I/O ke dalam penyangga milik sistem operasi (*OS kernel buffers*), lalu menyalinnya ke ruang memori proses pengguna. Solusi ini menambah *overhead* penyalinan data di CPU.

---

## 4. Segmentasi (*Segmentation*)

### 4.1 Sudut Pandang Pemrogram Terhadap Memori (*User's View*)
Skema alokasi kontigu maupun paging fisik memandang memori sebagai larik linier byte yang seragam. Namun, seorang pemrogram tidak pernah memikirkan kodenya sebagai larik byte linier. Pemrogram memandang program sebagai **kumpulan modul logis dengan fungsionalitas dan sifat yang berbeda-beda**.

![[so-bab8-users-view-of-a-program-segments-08.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.8 Sudut Pandang Pemrogram (User's View)
> - **Komponen Segmen Logis:** Sebuah program pengguna terdiri dari segmen-segmen independen: program utama (*main program*), prosedur/subrutin (*subroutine*), fungsi pustaka matematika (`sqrt`), tumpukan eksekusi (*stack*), tabel simbol (*symbol table*), dan larik data (*arrays*).
> - **Karakteristik:** Tiap segmen memiliki nama/identitas, panjang yang bervariasi (*variable length*), dan tujuan semantik tersendiri.

### 4.2 Arsitektur dan Perangkat Keras Segmentasi
Dalam **Segmentasi**, ruang alamat logis merupakan kumpulan dari segmen-segmen dua dimensi. Setiap alamat logis yang dihasilkan CPU ditentukan oleh pasangan 2-tupel:
$$\langle s, d \rangle$$
*Keterangan:*
- $s$ : Nomor segmen (*segment number*), digunakan sebagai indeks ke dalam tabel segmen.
- $d$ : Offset atau pergeseran (*displacement*) di dalam segmen ($0 \le d < \text{Limit}$).

#### Tabel Segmen (*Segment Table*)
Setiap entri dalam tabel segmen memuat:
- **`base`:** Alamat fisik awal tempat segmen tersebut diletakkan di memori utama.
- **`limit`:** Panjang atau ukuran dari segmen bersangkutan.

Dua register perangkat keras khusus yang mengelola tabel segmen:
- **STBR (*Segment-Table Base Register*):** Menunjuk ke alamat fisik awal tabel segmen di memori utama.
- **STLR (*Segment-Table Length Register*):** Menyimpan jumlah total segmen yang digunakan oleh program. Nomor segmen $s$ dinyatakan legal jika dan hanya jika $s < STLR$.

![[so-bab8-segmentation-hardware-translation-09.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.9 Perangkat Keras Translasi Segmentasi
> - **Alur Kerja Sirkuit:**
>   1. CPU memancarkan alamat logis $\langle s, d \rangle$.
>   2. Nomor segmen $s$ digunakan untuk mengindeks entri ke-$s$ pada *Segment Table*.
>   3. **Komparator Perangkat Keras:** Membandingkan nilai offset $d$ dengan nilai `limit` pada tabel segmen.
>   4. Jika $d \ge \text{limit}$, kondisi batas dilanggar $\to$ sirkuit memicu **Trap: addressing error** ke kernel.
>   5. Jika $d < \text{limit}$ (valid), sinyal `yes` mengaktifkan **Adder Perangkat Keras (+)**.
>   6. Alamat fisik akhir dihitung dengan menjumlahkan `base` segmen dengan offset $d$:
>      $$\text{Physical Address} = \text{Base}_s + d$$

### 4.3 Proteksi dan Berbagi Segmen (*Sharing*)
- **Bit Proteksi:** Setiap entri tabel segmen dilengkapi bit validasi ($0 \implies$ ilegal) serta bit privilese akses (*read*, *write*, *execute*).
- **Berbagi Segmen (*Segment Sharing*):** Karena segmen mencerminkan unit semantik logis program (misalnya segmen editor teks atau pustaka bersama), **berbagi kode (*code sharing*) dapat dilakukan secara alami pada tingkat segmen**. Dua proses dapat berbagi segmen yang sama dengan mengarahkan entri tabel segmen masing-masing ke alamat basis fisik yang sama.
- **Kelemahan Kritis Segmentasi:** Karena ukuran segmen bervariasi secara dinamis, alokasi memori fisik untuk segmen kembali menghadapi **masalah alokasi penyimpanan dinamis (*dynamic storage-allocation problem*)** dan menimbulkan **fragmentasi eksternal** yang parah.

---

## 5. Pemberian Halaman (*Paging*)

### 5.1 Prinsip Fundamental dan Eliminasi Fragmentasi Eksternal
**Pemberian Halaman (*Paging*)** adalah skema manajemen memori yang memungkinkan ruang alamat fisik suatu proses bersifat **tidak bersambungan (non-kontigu / *noncontiguous*)**. 

Paging merupakan terobosan terpenting dalam manajemen memori karena:
1. **Menghilangkan Fragmentasi Eksternal Sepenuhnya:** Memori fisik dapat dialokasikan kepada proses di mana pun blok memori bebas tersedia, tanpa mengharuskan keterhubungan fisik.
2. **Menghindari Masalah Alokasi Partisi Berukuran Berbeda:** Seluruh blok memori distandarisasi ke dalam ukuran tetap (*fixed size*).

#### Pembagian Blok Memori:
- **Frame (Bingkai Halaman):** Memori fisik dibagi menjadi blok-blok berukuran tetap yang disebut **Frame**. Ukuran frame selalu bernilai pangkat 2 ($2^n$), berkisar antara 512 byte hingga 16 MB per frame (standar modern: 4 KB).
- **Page (Halaman):** Memori logis proses dibagi menjadi blok-blok dengan ukuran yang **sama persis** dengan ukuran frame fisik.

Sistem operasi mengelola sebuah struktur data bernama **Daftar Frame Bebas (*Free-Frame List*)**. Untuk menjalankan program berukuran $N$ page, sistem operasi cukup mencari $N$ frame bebas di mana saja di memori fisik dan memuat page-page program ke dalam frame-frame tersebut.

![[so-bab8-free-frames-allocation-process-13.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.10 Alokasi Frame Bebas Sebelum dan Sesudah Pemuatan Proses
> - **Sebelum Alokasi (a):** *Free-frame list* mencatat frame kosong yang tersedia: `14, 13, 18, 20, 15`. Proses baru memiliki 4 page: `page 0, page 1, page 2, page 3`.
> - **Proses Alokasi:** OS mengambil 4 frame pertama dari daftar:
>   - `page 0` dialokasikan ke `frame 14`
>   - `page 1` dialokasikan ke `frame 13`
>   - `page 2` dialokasikan ke `frame 18`
>   - `page 3` dialokasikan ke `frame 20`
> - **Sesudah Alokasi (b):** Dihasilkan **Tabel Page (*Page Table*)** baru untuk proses tersebut yang memetakan relasi logis-ke-fisik, dan sisa *free-frame list* kini hanya menyisakan `frame 15`.

### 5.2 Skema Translasi Alamat Paging Perangkat Keras
Setiap alamat logis yang dibangkitkan oleh CPU dipecah oleh perangkat keras menjadi dua bagian:

```text
+-----------------------+---------------------+
|   Page Number (p)     |   Page Offset (d)   |
+-----------------------+---------------------+
       m - n bit                 n bit
```

- **Nomor Halaman (*Page Number* / $p$):** Digunakan sebagai indeks ke dalam **Tabel Halaman (*Page Table*)**. Entri tabel page berisi nomor frame fisik ($f$) tempat halaman tersebut berada di RAM.
- **Offset Halaman (*Page Offset* / $d$):** Pergeseran posisi byte di dalam halaman/frame bersangkutan. Offset dikombinasikan dengan alamat dasar frame untuk menentukan alamat fisik akhir.

Jika ruang alamat logis berukuran $2^m$ byte dan ukuran page adalah $2^n$ byte, maka:
- Bit untuk offset $d$ adalah sebanyak $n$ bit.
- Bit untuk page number $p$ adalah sebanyak $m - n$ bit.

![[so-bab8-paging-hardware-address-translation-10.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.11 Perangkat Keras Paging dan Translasi Alamat
> - **Alur Translasi:**
>   1. CPU memancarkan alamat logis $\langle p, d \rangle$.
>   2. Bit-bit $p$ masuk ke *Page Table* sebagai nomor baris.
>   3. Dari baris $p$, dibaca nilai nomor frame fisik $f$.
>   4. Bit-bit $f$ disandingkan langsung (*concatenated*) dengan bit-bit offset $d$ asli.
>   5. Terbentuk alamat fisik $\langle f, d \rangle$ yang dikirimkan ke unit memori fisik.

![[so-bab8-paging-model-logical-and-physical-memory-11.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.12 Model Paging Memori Logis dan Fisik
> - Memori logis memuat `page 0, 1, 2, 3` secara berurutan.
> - *Page Table* memetakan: `0 -> 1`, `1 -> 4`, `2 -> 3`, `3 -> 7`.
> - Di memori fisik, data proses terdistribusi secara acak dan non-kontigu pada frame 1, 4, 3, dan 7, membuktikan independensi lokasi fisik terhadap ruang alamat logis.

### 5.3 Contoh Numerik Konkret Paging
Sebagai demonstrasi matematis pada sistem skala mikro:
- Ruang alamat logis: $m = 4$ bit (total ruang alamat $= 2^4 = 16$ byte, dari `0` s.d. `15`).
- Ukuran page: $n = 2$ bit (ukuran page $= 2^2 = 4$ byte).
- Panjang page number: $m - n = 4 - 2 = 2$ bit (jumlah page $= 2^2 = 4$ page).
- Memori fisik: $32$ byte ($2^5$ byte, terdiri dari $32 / 4 = 8$ frame fisik).

![[so-bab8-paging-concrete-numerical-example-12.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.13 Pemetaan Memori Paging Konkret
> - **Struktur Karakter:**
>   - `Page 0` (alamat logis 0–3): memuat karakter `a, b, c, d`.
>   - `Page 1` (alamat logis 4–7): memuat karakter `e, f, g, h`.
>   - `Page 2` (alamat logis 8–11): memuat karakter `i, j, k, l`.
>   - `Page 3` (alamat logis 12–15): memuat karakter `m, n, o, p`.
> - **Isi Page Table:** `0 -> 5`, `1 -> 6`, `2 -> 1`, `3 -> 2`.
> - **Translasi Alamat Logis 10:**
>   - Biner 10: `1010`$_2$.
>   - 2 bit atas ($p$): `10`$_2 = 2$ (merujuk ke Page 2).
>   - 2 bit bawah ($d$): `10`$_2 = 2$ (karakter `k`).
>   - Di tabel page, entri 2 memuat frame $f = 1$ (`001`$_2$).
>   - Alamat fisik: gabungkan $f$ (frame 1) dan $d$ (2):
>     $$\text{Physical Address} = (1 \times 4) + 2 = 6$$
>   - Karakter `k` ditemukan di alamat fisik 6 di memori nyata.

### 5.4 Analisis Fragmentasi Internal pada Paging
Meskipun paging menghilangkan fragmentasi eksternal, paging **tetap mengalami Fragmentasi Internal (*Internal Fragmentation*)**. Fragmentasi internal terjadi karena ukuran alokasi memori fisik selalu berupa kelipatan bulat dari ukuran frame. Jika ukuran proses bukan kelipatan persis ukuran frame, maka frame terakhir yang dialokasikan tidak akan terisi penuh.

#### Formulasi Matematis Fragmentasi Internal:
Misalkan ukuran page adalah $S$ byte dan ukuran proses adalah $P$ byte:
$$\text{Jumlah Page yang Dibutuhkan} = \left\lceil \frac{P}{S} \right\rceil$$
$$\text{Ukuran Memori yang Terpakai pada Frame Terakhir} = P \pmod S$$
$$\text{Fragmentasi Internal} = S - (P \pmod S) \quad (\text{jika } P \pmod S \ne 0)$$
*Keterangan:*
- $S$ : Ukuran satu frame/page dalam byte ($S = 2^n$).
- $P$ : Ukuran total proses dalam byte.
- $\lceil \cdot \rceil$ : Fungsi pembulatan ke atas (*ceiling*).

> [!example] Perhitungan Kasus Nyata (Contoh Slide Silberschatz)
> Diketahui: Ukuran page $S = 2.048$ byte ($2\text{ KB}$), ukuran proses $P = 72.766$ byte.
> 1. Jumlah page yang dialokasikan:
>    $$\frac{72.766}{2.048} \approx 35{,}53 \implies \lceil 35{,}53 \rceil = 36\text{ page}$$
> 2. Memori yang ditempati pada 35 page pertama yang terisi penuh:
>    $$35 \times 2.048 = 71.680\text{ byte}$$
> 3. Alokasi sisa pada page ke-36:
>    $$72.766 - 71.680 = 1.086\text{ byte}$$
> 4. Besaran Fragmentasi Internal:
>    $$\text{Fragmentasi Internal} = 2.048 - 1.086 = \mathbf{962\text{ byte}}$$

- **Kasus Terburuk (*Worst-Case Internal Fragmentation*):** Terjadi jika proses hanya membutuhkan 1 byte ekstra melebihi kelipatan frame, sehingga dialokasikan 1 frame baru yang menyisakan pemborosan sebesar:
  $$\text{Worst Case} = 1\text{ Frame} - 1\text{ Byte}$$
- **Rata-Rata Fragmentasi Internal (*Average Internal Fragmentation*):** Secara probabilistik pada distribusi seragam:
  $$\text{Rata-rata} = \frac{1}{2} \times S = \frac{1}{2}\text{ Ukuran Frame}$$

> [!question] Apakah Sebaiknya Menggunakan Ukuran Page Sangat Kecil?
> Menggunakan ukuran page kecil (misal 512 byte) akan memperkecil fragmentasi internal. Namun, ukuran page kecil menyebabkan **jumlah baris dalam tabel page membengkak secara masif**, memboroskan memori untuk menyimpan tabel page itu sendiri (*page table overhead*). Oleh karena itu, arsitektur modern condong memilih ukuran page lebih besar (4 KB, 2 MB, 1 GB) demi efisiensi transfer I/O dan kapasitas TLB.

---

## 6. Akselerasi Perangkat Keras: Translation Look-aside Buffer (TLB)

### 6.1 Masalah Akses Memori Ganda (*The Two Memory Access Problem*)
Pada komputer modern, ukuran tabel page terlalu besar untuk disimpan di dalam register CPU khusus, sehingga **Tabel Page wajib disimpan di dalam Memori Utama (RAM)**.
Dua register CPU bertugas melacak tabel page:
- **PTBR (*Page-Table Base Register*):** Menunjuk ke alamat fisik awal tabel page di RAM.
- **PTLR (*Page-Table Length Register*):** Menyimpan ukuran panjang tabel page.

Konsekuensi fatal dari arsitektur ini adalah **Masalah Akses Memori Ganda**:
> Setiap kali proses membaca atau menulis data/instruksi, CPU harus melakukan **dua kali akses ke memori fisik**:
> 1. **Akses Memori ke-1:** Membaca entri tabel page di RAM untuk menerjemahkan nomor page $p$ menjadi frame $f$.
> 2. **Akses Memori ke-2:** Membaca/menulis data atau instruksi fisik aktual di frame $f$ pada RAM.

Mekanisme ini memperlambat eksekusi seluruh program sebesar **$100\%$ (kecepatan anjlok hingga separuh)**.

### 6.2 Arsitektur dan Karakteristik TLB
Untuk mengatasi penalti akses ganda, sistem komputer menggunakan cache perangkat keras khusus berkecepatan tinggi bernama **Translation Look-aside Buffer (TLB)** (sering disebut juga sebagai **Memori Asosiatif / *Associative Memory***).

Karakteristik teknis TLB:
- **Pencarian Paralel Asosiatif (*Parallel Associative Search*):** Seluruh baris entri diuji secara simultan oleh sirkuit perangkat keras dalam waktu satu siklus CPU.
- **Ukuran Kecil:** Berkisar antara 64 hingga 1.024 entri karena biaya sirkuit silikon yang sangat mahal.
- **Struktur Entri TLB:**
  ```text
  +------------------+-------------------+-----------------+
  | Page Number (p)  | Frame Number (f)  | ASID / Flags    |
  +------------------+-------------------+-----------------+
  ```
- **Identifier Ruang Alamat (*Address-Space Identifiers* / ASID):** Beberapa prosesor menyimpan ASID (mirip PID proses) pada tiap entri TLB. ASID menjamin proteksi ruang alamat antar-proses, sehingga sistem operasi **tidak perlu membilas (*flush*) seluruh isi TLB setiap kali terjadi pergantian konteks (*context switch*)**.
- **Entri Terkunci (*Wired-down Entries*):** Entri yang memetakan kode kernel kritis dikunci agar tidak dapat digantikan oleh kebijakan penggantian (*replacement policy* seperti LRU).

![[so-bab8-paging-hardware-with-tlb-architecture-14.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.14 Perangkat Keras Paging dengan Akselerasi TLB
> - **Jalur 1: TLB Hit (Keberhasilan Pencarian):**
>   1. CPU memancarkan alamat logis $\langle p, d \rangle$.
>   2. Nomor page $p$ diumpankan ke TLB dan dicari secara paralel.
>   3. Jika $p$ ditemukan (**TLB Hit**), nomor frame $f$ langsung diambil dari register asosiatif TLB.
>   4. Alamat fisik $\langle f, d \rangle$ langsung terbentuk $\to$ **hanya memerlukan 1 kali akses memori utama**.
> - **Jalur 2: TLB Miss (Kegagalan Pencarian):**
>   1. Jika $p$ tidak ada di TLB (**TLB Miss**), hardware mengalirkan sinyal ke memori utama untuk membaca entri baris $p$ pada *Page Table* (Akses Memori ke-1).
>   2. Frame $f$ diambil dari tabel page, lalu **disalin ke dalam entri TLB** agar akses berikutnya menjadi hit.
>   3. Alamat fisik $\langle f, d \rangle$ terbentuk dan CPU mengakses data riil di memori fisik (Akses Memori ke-2).

### 6.3 Formulasi Waktu Akses Efektif (*Effective Access Time* / EAT)
Performa keseluruhan sistem paging diukur menggunakan metrik **Waktu Akses Efektif (*Effective Access Time* / EAT)**:
$$\alpha = \text{Hit Ratio} = \frac{\text{Jumlah Kejadian TLB Hit}}{\text{Total Akses Memori}}$$
$$EAT = \alpha \times (t_{\text{TLB}} + t_{\text{mem}}) + (1 - \alpha) \times (t_{\text{TLB}} + 2 \times t_{\text{mem}})$$
Jika waktu pencarian TLB ($t_{\text{TLB}}$) diabaikan atau dianggap terintegrasi dalam siklus jam CPU, formula disederhanakan menjadi:
$$EAT = \alpha \times t_{\text{mem}} + (1 - \alpha) \times (2 \times t_{\text{mem}})$$
$$EAT = (2 - \alpha) \times t_{\text{mem}}$$
*Keterangan:*
- $EAT$ : Rata-rata waktu efektif yang dibutuhkan CPU untuk mengakses sebuah operan memori (dalam nanodetik).
- $\alpha$ : Rasio keberhasilan pencarian pada TLB (*Hit Ratio*, $0 \le \alpha \le 1$).
- $1 - \alpha$ : Rasio kegagalan pencarian pada TLB (*Miss Ratio*).
- $t_{\text{mem}}$ : Waktu akses satu siklus memori utama RAM.
- $t_{\text{TLB}}$ : Waktu pencarian asosiatif pada sirkuit TLB.

> [!example] Evaluasi Dampak Hit Ratio (Contoh Slide Silberschatz)
> Asumsikan waktu akses memori $t_{\text{mem}} = 10\text{ ns}$ dan $t_{\text{TLB}} \approx 0\text{ ns}$:
> 1. **Kasus Hit Ratio 80% ($\alpha = 0{,}80$):**
>    $$EAT = 0{,}80 \times 10\text{ ns} + 0{,}20 \times 20\text{ ns} = 8 + 4 = \mathbf{12\text{ ns}}$$
>    *Implikasi:* Terjadi penurunan performa akses memori sebesar $20\%$ dibandingkan akses memori ideal (10 ns).
> 2. **Kasus Realistis Hit Ratio 99% ($\alpha = 0{,}99$):**
>    $$EAT = 0{,}99 \times 10\text{ ns} + 0{,}01 \times 20\text{ ns} = 9{,}9 + 0{,}2 = \mathbf{10{,}1\text{ ns}}$$
>    *Implikasi:* Penurunan kecepatan hanya sebesar $1\%$, membuktikan bahwa TLB beroperasi sangat efektif mendekati kecepatan fisik memori ideal.

---

## 7. Proteksi Memori & Halaman Bersama (*Shared Pages*)

### 7.1 Bit Proteksi dan Valid-Invalid Bit
Sistem paging menyediakan proteksi memori perangkat keras melalui bit-bit status yang dilekatkan pada setiap entri di tabel page:
1. **Bit Hak Akses (*Protection Bits*):** Mengatur apakah frame bersangkutan bersifat *read-only*, *read-write*, atau *execute-only* (mencegah eksploitasi eksekusi kode berbahaya pada area data/buffer overflow).
2. **Bit Validitas (*Valid-Invalid Bit*):**
   - **`valid (v)`:** Menandakan bahwa page tersebut berada dalam ruang alamat logis proses (legal untuk diakses).
   - **`invalid (i)`:** Menandakan bahwa page tersebut berada di luar ruang alamat logis proses (ilegal).

![[so-bab8-page-table-valid-invalid-protection-bit-15.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.15 Bit Valid (v) dan Invalid (i) pada Tabel Page
> - **Kapasitas Proses:** Sebuah proses hanya memiliki alamat logis sah dari `0` hingga `10.468` (menempati page 0 sampai page 5). Ukuran page adalah 2 KB (2.048 byte).
> - **Pemetaan Tabel Page:**
>   - Entri 0 s.d. 5 ditandai dengan bit `v` (*valid*) dan dipetakan ke frame 2, 3, 4, 7, 8, dan 9.
>   - Entri 6 dan 7 tidak digunakan oleh proses dan ditandai dengan bit `i` (*invalid*).
> - **Penanganan Pelanggaran:** Jika program mencoba mengakses alamat logis di area page 6 atau 7 (misalnya alamat `12.287`), perangkat keras MMU mendeteksi bit `i` dan langsung membangkitkan **Trap ke Kernel (Segmentation Fault / Access Violation)**.

### 7.2 Halaman Bersama (*Shared Pages*) dan Kode *Reentrant*
Paging memfasilitasi mekanisme berbagi memori (*memory sharing*) yang sangat efisien antar-proses.

![[so-bab8-shared-pages-example-libc-processes-16.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.16 Berbagi Pustaka Standar C (libc) Antara Tiga Proses
> - **Struktur Tiga Proses:** Proses $P_1$, $P_2$, dan $P_3$ masing-masing menjalankan aplikasi yang menggunakan pustaka bersama C (`libc 1, libc 2, libc 3, libc 4`).
> - **Konfigurasi Tabel Page:**
>   - Tabel page $P_1$ memetakan halaman pustakanya ke frame fisik `3, 4, 6, 1`.
>   - Tabel page $P_2$ juga memetakan halaman pustakanya ke frame fisik `3, 4, 6, 1`.
>   - Tabel page $P_3$ juga memetakan halaman pustakanya ke frame fisik `3, 4, 6, 1`.
> - **Penghematan Memori:** Satu salinan fisik `libc` di RAM digunakan bersama oleh ketiga proses secara serentak.
> - **Syarat Mutlak: Kode *Reentrant*:** Kode yang dibagikan **wajib bersifat Reentrant (murni read-only)**. Kode reentrant adalah kode program yang tidak pernah mengubah dirinya sendiri selama eksekusi; dua atau lebih proses dapat mengeksekusi instruksi yang sama persis pada saat yang sama tanpa saling mengganggu. Variabel data privat dan stack disimpan pada frame terpisah milik masing-masing proses.

---

## 8. Struktur Tabel Halaman Tingkat Lanjut (*Page Table Structures*)

Pada sistem komputasi modern dengan ruang alamat logis yang masif (32-bit hingga 64-bit), tabel page sederhana satu tingkat (*flat page table*) menjadi tidak mungkin diterapkan karena ukurannya yang terlampau besar.

> [!warning] Krisis Ukuran Tabel Halaman 32-Bit
> - Ruang alamat logis: 32 bit ($2^{32} = 4\text{ GB}$).
> - Ukuran page: 4 KB ($2^{12}\text{ byte}$).
> - Jumlah entri tabel page:
>   $$\frac{2^{32}}{2^{12}} = 2^{20} \approx 1\text{ juta entri (1.048.576 entri)}$$
> - Jika setiap entri tabel page (*Page Table Entry* / PTE) berukuran 4 byte:
>   $$\text{Ukuran Tabel Page} = 2^{20} \times 4\text{ byte} = \mathbf{4\text{ MB per proses!}}$$
> Jika terdapat 100 proses aktif, dibutuhkan 400 MB memori fisik murni hanya untuk menyimpan struktur tabel page. Terlebih lagi, sistem operasi tidak dapat mengalokasikan 4 MB memori ini secara kontigu di RAM.

Tiga pendekatan arsitektural untuk mengelola tabel page berskala besar:

### 8.1 Paging Bertingkat / Hierarkis (*Hierarchical Paging*)
Prinsip dasar paging bertingkat adalah **"membuat halaman dari tabel halaman itu sendiri" (*paging the page table*)**.

#### Skema Paging Dua Tingkat (*Two-Level Paging / Forward-Mapped Page Table*)
Pada mesin 32-bit dengan ukuran page 4 KB, nomor halaman 20-bit dipecah lagi menjadi:
- **$p_1$ (10 bit):** Indeks ke dalam **Tabel Halaman Luar (*Outer Page Table / Page Directory*)**.
- **$p_2$ (10 bit):** Indeks pergeseran ke dalam **Tabel Halaman Dalam (*Inner Page Table*)**.
- **$d$ (12 bit):** Offset byte di dalam frame fisik.

```text
+-----------------------+-----------------------+---------------------+
|  Outer Page (p1)      |  Inner Page (p2)      |  Page Offset (d)    |
+-----------------------+-----------------------+---------------------+
         10 bit                  10 bit                  12 bit
```

![[so-bab8-two-level-hierarchical-page-table-structure-17.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.17 Struktur Tabel Halaman Hierarkis Dua Tingkat
> - *Outer page table* memuat penunjuk ke tabel-tabel halaman dalam (*pages of page table*).
> - Keunggulan utamanya: **Tabel halaman dalam tidak perlu berada di memori utama jika proses belum menggunakannya** (hanya dialokasikan saat dibutuhkan).

![[so-bab8-two-level-paging-address-translation-scheme-18.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.18 Alur Translasi Alamat Paging Dua Tingkat
> - $p_1$ mengindeks entri pada *Outer Page Table* $\to$ menghasilkan basis *Inner Page Table*.
> - $p_2$ mengindeks entri pada *Inner Page Table* $\to$ menghasilkan nomor frame fisik.
> - Nomor frame digabungkan dengan offset $d \to$ alamat memori fisik.

#### Batasan Paging Bertingkat pada Arsitektur 64-Bit
Pada arsitektur 64-bit murni dengan page 4 KB ($2^{12}$):
- Sisa bit untuk nomor halaman adalah $64 - 12 = 52$ bit.
- Jika digunakan skema 2-tingkat dengan inner page table 10 bit ($2^{10}$ entri $\times$ 4 byte), maka outer page table membutuhkan $52 - 10 = 42$ bit ($2^{42}$ entri $\approx 4\text{ Terabyte}$ hanya untuk outer page table!).
- Menambahkan tingkat ke-3 (*Three-level paging*) masih menyisakan outer table sebesar 32 bit ($2^{34}$ byte = 16 GB).
- Akibatnya, sistem 64-bit memerlukan 4 hingga 7 tingkatan paging. Setiap tingkatan membutuhkan satu kali akses memori tambahan saat TLB miss, sehingga penalti performa menjadi sangat lambat.

### 8.2 Tabel Halaman Ter-hash (*Hashed Page Tables*)
Umum digunakan pada ruang alamat $> 32$ bit. Nomor virtual page diumpankan ke dalam fungsi hash.

![[so-bab8-hashed-page-table-architecture-19.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.19 Arsitektur Hashed Page Table
> - **Struktur Elemen Berantai (*Linked List Chain*):** Setiap slot pada tabel hash memuat sebuah *linked list* elemen untuk menangani tabrakan hash (*hash collisions*).
> - **Format Node:** Tiap elemen memuat 3 bidang:
>   1. Nomor virtual page ($p$).
>   2. Nilai nomor frame yang dipetakan ($r$).
>   3. Penunjuk (*pointer*) ke elemen berikutnya dalam rantai.
> - **Alur Eksekusi:** Nilai $p$ dari alamat logis di-hash $\to$ dicocokkan sepanjang rantai *linked list* $\to$ jika ditemukan kecocokan, frame $r$ diekstrak dan disatukan dengan offset $d \to$ alamat fisik.
> - **Variasi Clustered Page Tables:** Pada sistem 64-bit, digunakan variasi di mana setiap entri merujuk ke beberapa page berurutan (misalnya 16 page sekaligus). Sangat efisien untuk **ruang alamat renggang (*sparse address spaces*)** di mana referensi memori tidak kontigu dan tersebar.

### 8.3 Tabel Halaman Terbalik (*Inverted Page Tables*)
Alih-alih setiap proses memiliki tabel halaman masing-masing, sistem operasi **hanya memelihara SATU tabel halaman tunggal untuk seluruh memori fisik sistem**.

![[so-bab8-inverted-page-table-architecture-20.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.20 Arsitektur Inverted Page Table
> - **Prinsip Indeksasi:** Tabel halaman terbalik memiliki tepat satu entri untuk setiap frame fisik nyata di RAM.
> - **Format Entri:** Setiap baris entri mencatat:
>   $$\langle \text{pid}, p \rangle$$
>   di mana $\text{pid}$ adalah ID proses pemilik frame, dan $p$ adalah nomor virtual page dari proses tersebut.
> - **Translasi:** CPU memancarkan $\langle \text{pid}, p, d \rangle \to$ perangkat keras menelusuri (*search*) tabel mencari pasangan $\langle \text{pid}, p \rangle \to$ jika ditemukan pada baris ke-$i$, maka nomor frame fisik adalah $i \to$ alamat fisik terbentuk $\langle i, d \rangle$.
> - **Keunggulan:** Mengurangi konsumsi memori untuk page table secara ekstrem (hanya sebanding dengan ukuran RAM fisik, bukan ukuran ruang alamat virtual proses).
> - **Kelemahan & Tantangan:**
>   1. **Waktu Pencarian:** Menelusuri seluruh tabel membutuhkan waktu $O(n)$ (diatasi dengan memadukan tabel hash dan TLB).
>   2. **Kesulitan Memori Bersama (*Shared Memory Problem*):** Sangat sulit diimplementasikan karena hanya ada satu entri fisik untuk setiap frame fisik di memori, sehingga frame fisik tersebut tidak dapat dipetakan ke dua virtual address yang berbeda secara simultan.

---

## 9. Pertukaran Memori (*Swapping*)

### 9.1 Konsep Swapping Standar dan Backing Store
**Swapping (Pertukaran)** adalah mekanisme di mana suatu proses dapat dipindahkan untuk sementara waktu dari memori utama ke media penyimpanan sekunder yang cepat (**Penyimpanan Cadangan / *Backing Store* / Swap Space**), dan kemudian dibawa kembali ke memori utama untuk melanjutkan eksekusinya.

Swapping memungkinkan **total akumulasi ruang alamat fisik seluruh proses aktif melebihi kapasitas fisik RAM yang tersedia di sistem**.

![[so-bab8-schematic-view-of-swapping-backing-store-21.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.21 Skema Alur Pertukaran Proses (Swapping)
> - **Mekanisme Swap-Out (1):** Proses $P_1$ yang sedang terhenti atau tidak aktif dipindahkan dari ruang pengguna (*user space*) di RAM ke *backing store* (partisi swap disk).
> - **Mekanisme Swap-In (2):** Proses $P_2$ yang berada di antrean siap (*ready queue*) dibawa masuk dari *backing store* ke ruang memori pengguna untuk dieksekusi oleh CPU.
> - **Variasi *Roll Out, Roll In*:** Digunakan pada algoritma penjadwalan berbasis prioritas: jika proses berprioritas lebih tinggi tiba, proses berprioritas rendah di-*swap out* secara paksa agar proses prioritas tinggi dapat segera dimuat dan dieksekusi.

### 9.2 Analisis Waktu Pergantian Konteks pada Swapping
Bagian terbesar dari waktu yang dihabiskan dalam proses swapping adalah **Waktu Transfer (*Transfer Time*)**. Total waktu transfer berbanding lurus secara linier dengan ukuran memori yang dipertukarkan.

#### Perhitungan Matematis Penalti Swapping (Contoh Slide Silberschatz):
Misalkan sebuah proses berukuran $100\text{ MB}$ di-swap ke cakram keras dengan laju transfer transfer rate $50\text{ MB/detik}$:
1. **Waktu Swap-Out:**
   $$\text{Waktu Swap-Out} = \frac{100\text{ MB}}{50\text{ MB/s}} = 2\text{ detik} = 2.000\text{ ms}$$
2. **Waktu Swap-In (Proses Pengganti berukuran sama):**
   $$\text{Waktu Swap-In} = \frac{100\text{ MB}}{50\text{ MB/s}} = 2\text{ detik} = 2.000\text{ ms}$$
3. **Total Komponen Swapping pada Pergantian Konteks:**
   $$\text{Total Waktu} = 2.000\text{ ms} + 2.000\text{ ms} = \mathbf{4.000\text{ ms} = 4\text{ detik!}}$$

Penalti 4 detik merupakan latensi yang sangat masif bagi komputer modern yang mengeksekusi miliaran instruksi per detik. Untuk mereduksi waktu ini, sistem operasi hanya menukar memori yang **benar-benar digunakan** melalui panggilan sistem `request_memory()` dan `release_memory()`.

### 9.3 Swapping dengan Paging (*Paging Swapping*)
Swapping proses secara utuh (*standard swapping*) **sudah tidak digunakan lagi pada sistem operasi modern** (seperti Linux, Windows, dan macOS). Sebagai gantinya, sistem operasi modern menggunakan variasi **Swapping dengan Paging**:
- Sistem tidak memindahkan seluruh proses ke disk, melainkan hanya menukar halaman-halaman individual (*pages*).
- **Page-Out:** Memindahkan halaman yang jarang diakses dari RAM ke swap space.
- **Page-In:** Membawa halaman yang dibutuhkan kembali ke RAM saat terjadi *page fault*.

![[so-bab8-swapping-with-paging-page-out-page-in-22.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.22 Swapping Berbasis Halaman (Paging Swapping)
> - Proses A hanya menukar halaman `c` dan `e` ke *backing store* (*page out*), sementara halaman `a, b, d` tetap berada di memori utama.
> - Proses B memuat halaman `f, h, j` dari backing store (*page in*).
> - Mekanisme ini memangkas volume transfer data secara drastis dari ratusan megabyte menjadi hanya 4 KB per transaksi transfer.

### 9.4 Penanganan Memori pada Sistem Bergerak (*Mobile Systems: iOS dan Android*)
Sistem operasi perangkat bergerak (ponsel pintar dan tablet) **secara umum TIDAK mendukung swapping tradisional ke penyimpanan sekunder**, karena:
1. **Karakteristik Memori Flash:** Media penyimpanan seluler berbasis memori *NAND flash* memiliki kapasitas ruang terbatas dan **jumlah siklus tulis yang terbatas (*limited write cycles / flash endurance*)**. Swapping konstan akan merusak chip flash dalam waktu singkat.
2. **Throughput Rendah:** Kecepatan transfer bus I/O antara memori flash dan CPU pada platform seluler relatif terbatas dibandingkan desktop.

Strategi alternatif pelepasan memori pada sistem seluler:
- **Pendekatan Apple iOS:** Meminta aplikasi secara sukarela melepaskan memori yang dialokasikan (*memory warning*). Data *read-only* (seperti kode program) dibuang dari RAM karena dapat dimuat ulang dari flash kapan saja jika dibutuhkan. Jika aplikasi gagal melepaskan memori saat kondisi kritis, **iOS menterminasi aplikasi secara paksa**.
- **Pendekatan Google Android:** Jika memori bebas menipis, Android menterminasi proses di latar belakang (*background processes*). Namun sebelum terminasi, Android terlebih dahulu **menuliskan status aplikasi (*application state*) ke memori flash** agar pengguna dapat melakukan *fast restart* tanpa kehilangan data formulir atau posisi tampilan aplikasi.

---

## 10. Studi Kasus Arsitektur Nyata: Intel IA-32, x86-64, dan ARMv8

### 10.1 Arsitektur Intel IA-32 (Pentium 32-Bit)
Arsitektur Intel IA-32 menggabungkan mekanisme **Segmentasi** dan **Paging** ke dalam sebuah pipa translasi alamat hibrida.

![[so-bab8-intel-ia32-translation-pipeline-25.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.23 Pipa Translasi Alamat Lengkap Intel IA-32
> - **Tahap 1 (Unit Segmentasi):** CPU membangkitkan *Logical Address* $\to$ diproses oleh *Segmentation Unit* $\to$ menghasilkan **Alamat Linier 32-bit (*Linear Address*)**.
> - **Tahap 2 (Unit Paging):** *Linear Address* diproses oleh *Paging Unit* (berfungsi sebagai MMU) $\to$ menghasilkan **Alamat Fisik (*Physical Address*)** di RAM.

#### Segmentasi Intel IA-32

![[so-bab8-intel-ia32-segmentation-selector-descriptor-23.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.24 Segmentasi Intel IA-32
> - Ruang alamat logis terdiri dari selektor 16-bit (*selector*) dan offset 32-bit.
> - **Format Selektor:**
>   - $s$ (13 bit): Nomor segmen (mampu menampung hingga $2^{13} = 8.192$ segmen).
>   - $g$ (1 bit): Indikator tabel segmen ($0 \implies$ LDT / *Local Descriptor Table*, $1 \implies$ GDT / *Global Descriptor Table*).
>   - $p$ (2 bit): Tingkat hak akses perlindungan (*Protection / Privilege Level Rings 0-3*).
> - Selektor menunjuk entri *Descriptor Table* $\to$ alamat basis segmen dijumlahkan dengan offset logis $\to$ menghasilkan *32-bit linear address*.

#### Paging Intel IA-32

![[so-bab8-intel-ia32-paging-architecture-directory-24.png]]

> [!info] Analisis Teknis Mendalam: Gambar 9.25 Arsitektur Paging Dua Tingkat Intel IA-32
> - Register kontrol **`CR3`** menunjuk ke alamat fisik *Page Directory*.
> - **Ukuran Page Standar 4 KB:**
>   Alamat linier dipecah: Page Directory (bit 31–22, 10 bit) $\to$ Page Table (bit 21–12, 10 bit) $\to$ Offset (bit 11–0, 12 bit) $\to$ mengarah ke page 4 KB.
> - **Ukuran Page Besar 4 MB:**
>   IA-32 mendukung mode page besar 4 MB: bit 31–22 langsung mengindeks *Page Directory*, dan bit 21–0 (22 bit) berfungsi langsung sebagai offset ke dalam page 4 MB tanpa melalui page table tingkat dua.

#### Intel Page Address Extension (PAE)
Keterbatasan alamat fisik 32-bit (maksimal 4 GB RAM) mendorong Intel menciptakan **Page Address Extension (PAE)**:
- Paging beralih ke skema **3 tingkat**: 2 bit teratas merujuk ke *Page Directory Pointer Table* (PDPT).
- Entri tabel direktori dan tabel halaman diperbesar dari 32 bit menjadi **64 bit**.
- **Hasil Bersih:** Memperluas ruang alamat fisik dari 32 bit menjadi **36 bit**, memungkinkan sistem operasi 32-bit mengakses hingga **64 GB RAM fisik**.

### 10.2 Arsitektur Intel x86-64 (AMD64 / EM64T)
- Meskipun secara teoretis ruang alamat 64-bit dapat mengalamatkan $> 16\text{ Exabyte}$, implementasi prosesor saat ini hanya mengimplementasikan **48-bit pengalamatan virtual** (setara dengan 256 Terabyte ruang alamat).
- Menggunakan **Paging 4 Tingkat (*Four-level Paging Hierarchy*)**:
  ```text
  +---------+---------------+---------------+---------------+---------------+---------------+
  | Unused  | Page Map Lvl4 | Page Dir Ptr  | Page Directory|  Page Table   |    Offset     |
  +---------+---------------+---------------+---------------+---------------+---------------+
    63 - 48      47 - 39         38 - 30         29 - 21         20 - 12         11 - 0
    (Sign Ext)    (9 bit)         (9 bit)         (9 bit)         (9 bit)        (12 bit)
  ```
- Mendukung variasi ukuran page: 4 KB, 2 MB, dan 1 GB.
- Dengan PAE, prosesor x86-64 mendukung pengalamatan fisik aktual hingga 52 bit (4 Petabyte RAM fisik).

### 10.3 Arsitektur ARMv8 (Prosesor Seluler)
- Arsitektur prosesor dominan pada perangkat komputasi bergerak modern (Apple Silicon A-series/M-series dan Qualcomm Snapdragon/Android).
- CPU hemat daya berperforma tinggi yang mendukung arsitektur 32-bit dan 64-bit.
- Mendukung ukuran page 4 KB dan 16 KB, serta blok besar (*sections*) berukuran 1 MB dan 16 MB.
- Mengimplementasikan **Hierarki Dua Tingkat TLB**:
  1. **Tingkat Luar (*Outer Level*):** Terdiri dari dua **Micro-TLB** berkecepatan ultra-tinggi yang terpisah secara fisik: satu khusus untuk instruksi CPU (*instruction micro-TLB*), dan satu khusus untuk data (*data micro-TLB*).
  2. **Tingkat Dalam (*Inner Level*):** Satu **Main TLB** tunggal yang berkapasitas lebih besar.
  3. **Alur Pencarian:** Pemeriksaan pertama dilakukan pada micro-TLB; jika miss, sistem memeriksa main TLB; jika miss kembali, CPU mengeksekusi penelusuran tabel halaman (*page table walk*) di memori utama.

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/sistem-operasi/p8

Apa perbedaan mendasar antara Alamat Logis (Virtual Address) dan Alamat Fisik?::Alamat logis dibangkitkan secara internal oleh CPU saat mengeksekusi program, sedangkan alamat fisik adalah alamat nyata yang diterima oleh modul perangkat keras RAM melalui Memory Address Register (MAR).

Sebutkan 3 tahapan pengikatan alamat (address binding) instruksi dan data ke memori serta karakteristik fleksibilitasnya!
?
1. Compile Time: Mengikat ke alamat absolut; kaku karena perubahan lokasi awal mengharuskan kompilasi ulang (recompile).
2. Load Time: Kompiler menghasilkan kode terelokasi (relocatable code); pengikatan ke alamat absolut dilakukan saat program dimuat ke RAM.
3. Execution Time: Pengikatan ditunda hingga program berjalan; proses dapat berpindah lokasi fisik di RAM dan wajib didukung perangkat keras MMU.

Apa peran utama perangkat keras Unit Manajemen Memori (Memory-Management Unit / MMU)?::Menerjemahkan (memetakan) alamat logis/virtual yang dibangkitkan CPU menjadi alamat fisik di RAM secara transparan pada waktu eksekusi (runtime).

Jelaskan perbedaan antara fragmentasi eksternal dan fragmentasi internal pada manajemen memori!
?
1. Fragmentasi Eksternal: Total memori bebas mencukupi untuk memenuhi permintaan proses, namun memori tersebut terpecah-pecah menjadi blok-blok kecil non-kontigu.
2. Fragmentasi Internal: Memori fisik yang dialokasikan ke proses lebih besar daripada memori yang diminta; sisa ruang di dalam partisi/frame tersebut menganggur dan terbuang sia-sia.

Bagaimana pernyataan formal dari Aturan 50-Persen (50-Percent Rule) oleh Knuth pada strategi First-Fit?::Untuk setiap $N$ blok partisi yang dialokasikan kepada proses aktif, sekitar $0{,}5 N$ blok memori lainnya hilang akibat fragmentasi eksternal, yang berarti sepertiga ($1/3$ atau $\approx 33{,}3\%$) dari total memori sistem menjadi tidak terpakai.

Apa yang dimaksud dengan Translation Look-aside Buffer (TLB) dan mengapa TLB mutlak dibutuhkan pada arsitektur paging?::TLB adalah cache perangkat keras asosiatif berkecepatan tinggi yang mencari nomor frame secara paralel; dibutuhkan untuk menyelesaikan masalah akses ganda (two memory access problem) sehingga akses memori tidak melambat 100%.

Tuliskan formula matematis dari Waktu Akses Efektif (Effective Access Time / EAT) dengan memperhitungkan rasio hit TLB ($\alpha$) dan waktu akses memori ($t_{\text{mem}}$)!
?
$$EAT = \alpha \times t_{\text{mem}} + (1 - \alpha) \times (2 \times t_{\text{mem}})$$
Keterangan: $\alpha$ adalah rasio hit TLB ($0 \le \alpha \le 1$), $t_{\text{mem}}$ adalah waktu satu siklus akses memori utama RAM, dan $(1 - \alpha)$ adalah rasio miss TLB.

Sebutkan dua keuntungan utama arsitektur Paging dibandingkan Alokasi Memori Kontigu!
?
1. Menghilangkan fragmentasi eksternal sepenuhnya karena ruang alamat fisik proses dapat ditempatkan secara non-kontigu.
2. Menghindari kerumitan alokasi partisi berukuran dinamis karena seluruh memori fisik dibagi menjadi blok-blok tetap berukuran sama (frame).

Mengapa sistem operasi perangkat bergerak modern seperti iOS dan Android umumnya tidak mendukung mekanisme swapping tradisional ke memori flash?
?
1. Memori NAND Flash memiliki batasan siklus penulisan (write endurance); swapping konstan akan merusak keandalan media penyimpanan secara permanen.
2. Throughput bus I/O antara memori flash dan CPU pada perangkat seluler relatif lambat, menimbulkan penurunan responsivitas sistem.

Apa perbedaan struktural utama antara Hashed Page Table dan Inverted Page Table pada ruang alamat besar?::Hashed Page Table memetakan nomor virtual page ke dalam bucket rantai hash linked-list, sedangkan Inverted Page Table hanya memiliki satu entri untuk setiap frame fisik nyata di RAM berformat $\langle \text{pid}, p \rangle$.

Dalam arsitektur segmentasi, alamat logis dinyatakan dalam pasangan 2-tupel ==$\langle s, d \rangle$==, di mana variabel $s$ merepresentasikan ==nomor segmen (segment number)== dan variabel $d$ merepresentasikan ==offset/pergeseran (displacement)== di dalam segmen.

Kode program yang bersifat ==reentrant (murni read-only)== dapat digunakan bersama (*shared code*) secara aman oleh banyak proses berbeda di memori fisik karena instruksi-instruksinya tidak pernah dimodifikasi selama eksekusi.

Pada prosesor Intel IA-32, teknologi ==Page Address Extension (PAE)== memperluas ruang pengalamatan fisik dari 32 bit menjadi ==36 bit==, sehingga memungkinkan sistem operasi mengakses kapasitas RAM fisik hingga ==64 GB==.

Untuk mencegah pembilasan (*flush*) seluruh isi cache TLB setiap kali terjadi pergantian konteks (*context switch*), beberapa prosesor menyematkan atribut ==Address-Space Identifier (ASID)== pada setiap entri TLB.

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konsep & Terminologi: Proteksi Perangkat Keras)
Pada sebuah sistem komputer dengan mekanisme alokasi memori kontigu, register dasar (*base register*) sebuah proses pengguna disetel pada nilai `0x4000` dan register batas (*limit register*) disetel pada nilai `0x1800`. Manakah dari pernyataan berikut yang **paling tepat** mengenai penanganan akses memori oleh perangkat keras?
A. Alamat logis `0x1800` merupakan alamat legal dan dipetakan ke alamat fisik `0x5800`.  
B. Alamat fisik `0x4000` adalah alamat legal pertama, dan alamat fisik legal tertinggi yang dapat diakses oleh proses tersebut adalah `0x57FF`.  
C. Jika proses pengguna berada di user mode dan mencoba menulis ke register batas untuk memperbesar ruang memorinya, CPU akan mengizinkannya tanpa hambatan.  
D. Alamat logis bernilai negatif diizinkan selama hasil penjumlahannya dengan register dasar berada di bawah batas memori sistem operasi.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** B. Alamat fisik `0x4000` adalah alamat legal pertama, dan alamat fisik legal tertinggi yang dapat diakses oleh proses tersebut adalah `0x57FF`.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Kondisi proteksi perangkat keras pada alokasi kontigu mensyaratkan:
> $$0 \le \text{Logical Address} < \text{Limit}$$
> $$\text{Physical Address} = \text{Base} + \text{Logical Address}$$
> - Nilai $\text{Base} = \text{0x4000}$.
> - Nilai $\text{Limit} = \text{0x1800}$.
> - Alamat logis legal terendah adalah `0x0000` $\implies \text{Physical Address} = \text{0x4000} + \text{0x0000} = \mathbf{\text{0x4000}}$.
> - Alamat logis legal tertinggi adalah $\text{Limit} - 1 = \text{0x1800} - 1 = \text{0x17FF}$.
> - Alamat fisik legal tertinggi:
>   $$\text{Physical Address Maksimum} = \text{0x4000} + \text{0x17FF} = \mathbf{\text{0x57FF}}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena batas atas alokasi adalah strictly less than ($<$ limit). Alamat logis `0x1800` persis menyentuh nilai limit, sehingga $\text{Address} < \text{Limit}$ bernilai `No` dan langsung memicu trap illegal addressing.
> - Opsi C salah karena instruksi untuk memodifikasi register base dan limit adalah *privileged instructions* yang hanya dapat dieksekusi di Kernel Mode. Upaya eksekusi di User Mode memicu trap privilege violation.
> - Opsi D salah karena alamat logis adalah bilangan biner unsigned non-negatif.

---

### Soal 2 (Konsep & Terminologi: Karakteristik Segmentasi vs Paging)
Manakah dari pernyataan berikut yang membedakan secara fundamental antara konsep **Segmentasi** dan konsep **Paging** dalam manajemen memori?
A. Segmentasi membagi memori fisik menjadi blok-blok berukuran tetap, sedangkan paging membagi memori menjadi blok-blok berukuran dinamis.  
B. Paging mendukung sudut pandang logis pemrogram terhadap struktur kode program, sedangkan segmentasi sepenuhnya transparan terhadap pemrogram.  
C. Segmentasi rentan terhadap fragmentasi eksternal, sedangkan paging murni kebal dari fragmentasi eksternal namun rentan terhadap fragmentasi internal.  
D. Paging membutuhkan register base dan limit untuk setiap frame, sedangkan segmentasi hanya memerlukan bit validitas tunggal.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** C. Segmentasi rentan terhadap fragmentasi eksternal, sedangkan paging murni kebal dari fragmentasi eksternal namun rentan terhadap fragmentasi internal.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **Segmentasi:** Karena ukuran segmen ditentukan oleh kebutuhan semantik pemrogram (fungsi, larik, tumpukan) yang panjangnya bervariasi secara bebas, alokasi memori fisik untuk segmen menghasilkan lubang-lubang dinamis yang memicu **fragmentasi eksternal**.
> - **Paging:** Membagi memori fisik menjadi unit-unit tetap berukuran seragam (frame kelipatan pangkat 2). Setiap page dapat ditempatkan di frame mana pun yang kosong. Karena tidak ada ruang sisa di antara frame, paging **100% bebas dari fragmentasi eksternal**, namun menyisakan pemborosan di frame terakhir proses (**fragmentasi internal**).
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A terbalik secara total; paging yang berukuran tetap (fixed size) dan segmentasi berukuran variabel.
> - Opsi B terbalik; segmentasi yang mencerminkan *user's view*, sedangkan paging bekerja di tingkat perangkat keras fisik yang transparan bagi pemrogram.
> - Opsi D salah karena paging menggunakan tabel halaman terindeks (bukan pasangan base/limit per frame).

---

### Soal 3 (Konsep & Terminologi: Karakteristik Inverted Page Table)
Sebuah sistem operasi 64-bit beralih menggunakan arsitektur **Inverted Page Table** untuk mengatasi pembengkakan ukuran tabel halaman hierarkis. Konsekuensi teknis yang **paling tepat** dari penerapan arsitektur tersebut adalah:
A. Ukuran memori yang dibutuhkan untuk menyimpan tabel halaman kini sebanding dengan total kapasitas memori fisik RAM, bukan sebanding dengan ukuran ruang alamat virtual proses.  
B. Implementasi memori bersama (*shared memory*) antar-proses menjadi jauh lebih mudah dan cepat dibandingkan skema tabel halaman konvensional.  
C. Waktu penelusuran alamat pada saat terjadi TLB miss menjadi jauh lebih cepat dibandingkan tabel halaman satu tingkat tanpa memerlukan struktur data pembantu.  
D. Setiap proses di sistem tetap memiliki berkas Inverted Page Table pribadinya sendiri-sendiri di ruang alamat kernel.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** A. Ukuran memori yang dibutuhkan untuk menyimpan tabel halaman kini sebanding dengan total kapasitas memori fisik RAM, bukan sebanding dengan ukuran ruang alamat virtual proses.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Pada *Inverted Page Table*, hanya ada **satu tabel halaman global untuk seluruh sistem**, di mana setiap entri merepresentasikan tepat satu frame fisik memori nyata. Dengan demikian, konsumsi memori untuk tabel halaman hanya ditentukan oleh jumlah frame fisik di RAM ($M_{\text{RAM}} / \text{Page Size}$), terlepas dari seberapa besar ruang alamat virtual (misal 64-bit) yang dimiliki ratusan proses.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi B salah karena *shared memory* justru menjadi **kelemahan terbesar** Inverted Page Table; karena satu frame fisik hanya memiliki satu entri $\langle \text{pid}, p \rangle$, sangat sulit memetakan dua virtual address berbeda milik dua proses ke frame fisik yang sama secara bersamaan.
> - Opsi C salah karena penelusuran tabel terbalik secara sekuensial membutuhkan waktu $O(n)$ yang sangat lambat; dibutuhkan tabel hash tambahan untuk mempercepatnya.
> - Opsi D salah karena sistem hanya memelihara satu tabel untuk seluruh sistem, bukan satu per proses.

---

### Soal 4 (Konsep & Terminologi: Manajemen Memori Sistem Bergerak)
Mengapa sistem operasi ponsel pintar modern seperti Apple iOS dan Google Android menolak menerapkan mekanisme pertukaran proses tradisional (*standard swapping*) ke media penyimpanan internal perangkat?
A. Memori internal perangkat bergerak tidak menggunakan sistem berkas berbasis blok.  
B. Memori NAND Flash memiliki batasan ketahanan siklus tulis (*write endurance*), dan operasi swapping berulang akan memperpendek umur pakai perangkat secara drastis.  
C. Perangkat bergerak tidak memiliki sirkuit MMU pada prosesornya.  
D. Sistem operasi bergerak tidak mendukung konsep multiprogramming atau pemindahan proses latar belakang.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. Memori NAND Flash memiliki batasan ketahanan siklus tulis (*write endurance*), dan operasi swapping berulang akan memperpendek umur pakai perangkat secara drastis.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Media penyimpanan perangkat bergerak menggunakan chip *NAND Flash Memory*. Karakteristik silikon flash memory mengalami degradasi fisik setiap kali sel memorinya dihapus dan ditulis ulang (*P/E cycles / program-erase cycles*). Mekanisme *standard swapping* yang terus-menerus memindahkan puluhan megabyte data proses bolak-balik antara RAM dan flash akan menghabiskan siklus tulis dalam hitungan bulan, menyebabkan kerusakan perangkat keras permanen. Selain itu, throughput bus flash memory seluler relatif terbatas dibandingkan bus RAM.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena penyimpanan seluler tetap menggunakan sistem berkas modern (APFS pada iOS, ext4/F2FS pada Android).
> - Opsi C salah karena seluruh prosesor ARMv7/ARMv8/Apple Silicon memiliki MMU canggih dengan dukungan paging perangkat keras.
> - Opsi D salah karena ponsel modern menjalankan puluhan proses latar belakang secara konkuren.

---

### Soal 5 (Hitungan & Prosedural: Fragmentasi Internal Paging)
Sebuah arsitektur komputer menggunakan sistem paging dengan ukuran page sebesar $4.096\text{ byte}$ ($4\text{ KB}$). Sebuah proses baru bernama `worker_daemon` tiba di antrean eksekusi dengan ukuran memori total sebesar $150.000\text{ byte}$.

Hitunglah:
1. Jumlah page yang wajib dialokasikan oleh sistem operasi untuk menampung proses tersebut!
2. Besaran fragmentasi internal yang terjadi pada frame terakhir dari proses tersebut (dalam satuan byte)!
3. Persentase efisiensi pemanfaatan ruang memori pada frame terakhir tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> 1. Jumlah page dialokasikan = $\mathbf{37\text{ page}}$
> 2. Fragmentasi internal = $\mathbf{1.552\text{ byte}}$
> 3. Efisiensi frame terakhir = $\mathbf{62{,}11\%}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 
> **1. Menghitung Jumlah Page:**
> Diketahui: Ukuran page $S = 4.096\text{ byte}$, ukuran proses $P = 150.000\text{ byte}$.
> $$\text{Jumlah Page} = \left\lceil \frac{P}{S} \right\rceil = \left\lceil \frac{150.000}{4.096} \right\rceil$$
> Perhitungan pecahan:
> $$\frac{150.000}{4.096} \approx 36{,}621$$
> Karena memori dialokasikan dalam unit diskret bulat, dibulatkan ke atas:
> $$\lceil 36{,}621 \rceil = \mathbf{37\text{ page}}$$
> 
> **2. Menghitung Fragmentasi Internal:**
> Total memori yang terpakai pada 36 page pertama yang penuh:
> $$36 \times 4.096 = 147.456\text{ byte}$$
> Sisa memori proses yang menempati page ke-37:
> $$\text{Memori Terpakai di Page Terakhir} = 150.000 - 147.456 = 2.544\text{ byte}$$
> Fragmentasi internal adalah ruang kosong yang tidak terpakai pada frame ke-37:
> $$\text{Fragmentasi Internal} = S - 2.544 = 4.096 - 2.544 = \mathbf{1.552\text{ byte}}$$
> 
> **3. Menghitung Efisiensi Frame Terakhir:**
> $$\text{Efisiensi} = \frac{\text{Memori Terpakai}}{\text{Ukuran Frame}} \times 100\% = \frac{2.544}{4.096} \times 100\% \approx \mathbf{62{,}11\%}$$
> Pemborosan pada frame terakhir adalah $100\% - 62{,}11\% = 37{,}89\%$.

---

### Soal 6 (Hitungan & Prosedural: Waktu Akses Efektif / EAT dengan TLB)
Sebuah prosesor mengeksekusi instruksi dengan dukungan perangkat keras Translation Look-aside Buffer (TLB). Waktu yang dibutuhkan untuk melakukan pencarian asosiatif pada TLB adalah $2\text{ ns}$, sedangkan waktu untuk mengakses memori utama (RAM) adalah $80\text{ ns}$.

Hitunglah:
1. Waktu akses memori jika terjadi **TLB Hit**!
2. Waktu akses memori jika terjadi **TLB Miss** (asumsikan skema paging satu tingkat)!
3. Nilai **Waktu Akses Efektif (*Effective Access Time* / EAT)** jika rasio keberhasilan pencarian TLB (*hit ratio*) adalah $\alpha = 95\%$!
4. Berapa nilai minimum rasio hit ($\alpha$) yang harus dicapai agar rata-rata waktu akses efektif sistem tidak melebihi $90\text{ ns}$?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> 1. Waktu akses saat TLB Hit = $\mathbf{82\text{ ns}}$
> 2. Waktu akses saat TLB Miss = $\mathbf{162\text{ ns}}$
> 3. Waktu Akses Efektif ($EAT$) = $\mathbf{86\text{ ns}}$
> 4. Nilai minimum hit ratio $\alpha = \mathbf{90\%}$ ($0{,}90$)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 
> **1. Waktu Akses saat TLB Hit:**
> CPU mencari di TLB (2 ns), nomor frame langsung didapat, lalu mengakses data fisik di RAM (80 ns):
> $$t_{\text{hit}} = t_{\text{TLB}} + t_{\text{mem}} = 2 + 80 = \mathbf{82\text{ ns}}$$
> 
> **2. Waktu Akses saat TLB Miss:**
> CPU mencari di TLB dan gagal (2 ns), lalu membaca entri tabel page di RAM (80 ns), kemudian membaca data fisik aktual di RAM (80 ns):
> $$t_{\text{miss}} = t_{\text{TLB}} + 2 \times t_{\text{mem}} = 2 + (2 \times 80) = 2 + 160 = \mathbf{162\text{ ns}}$$
> 
> **3. Menghitung EAT ($\alpha = 0{,}95$):**
> $$EAT = \alpha \times t_{\text{hit}} + (1 - \alpha) \times t_{\text{miss}}$$
> $$EAT = 0{,}95 \times 82 + 0{,}05 \times 162$$
> $$EAT = 77{,}9 + 8{,}1 = \mathbf{86\text{ ns}}$$
> 
> **4. Menentukan Ambang Batas Minimum $\alpha$ untuk $EAT \le 90\text{ ns}$:**
> $$\alpha \times 82 + (1 - \alpha) \times 162 \le 90$$
> $$82\alpha + 162 - 162\alpha \le 90$$
> $$-80\alpha \le 90 - 162$$
> $$-80\alpha \le -72 \implies \alpha \ge \frac{-72}{-80} \implies \alpha \ge \mathbf{0{,}90\text{ (atau } 90\%)}$$
> Sistem wajib mempertahankan hit ratio minimal $90\%$ agar rata-rata waktu akses memori tidak melampaui 90 ns.

---

### Soal 7 (Hitungan & Prosedural: Dekomposisi Alamat Paging Dua Tingkat)
Sebuah arsitektur komputer 32-bit menerapkan skema **Paging Dua Tingkat (*Two-Level Paging*)** dengan ukuran page sebesar $1.024\text{ byte}$ ($1\text{ KB}$). Tabel halaman dalam (*inner page table*) dipaginasi sedemikian rupa sehingga setiap tabel halaman dalam memiliki tepat $1.024$ entri (berukuran 10 bit).

Tentukan:
1. Jumlah bit yang dialokasikan untuk offset halaman ($d$)!
2. Jumlah bit yang dialokasikan untuk indeks tabel halaman dalam ($p_2$)!
3. Jumlah bit yang dialokasikan untuk indeks tabel halaman luar / page directory ($p_1$)!
4. Jika CPU membangkitkan alamat logis heksadesimal `0x00403456`, lakukan dekomposisi alamat tersebut dan tentukan nilai $p_1$, $p_2$, dan $d$ dalam format heksadesimal atau desimal!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. Bit offset $d = \mathbf{10\text{ bit}}$
> 2. Bit inner page table $p_2 = \mathbf{10\text{ bit}}$
> 3. Bit outer page table $p_1 = \mathbf{12\text{ bit}}$
> 4. Dekomposisi alamat `0x00403456`: $p_1 = \mathbf{\text{0x004}}$ (atau 4), $p_2 = \mathbf{\text{0x00D}}$ (atau 13), offset $d = \mathbf{\text{0x056}}$ (atau 86)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 
> **1. Menghitung Bit Offset ($d$):**
> Ukuran page $= 1.024\text{ byte} = 2^{10}\text{ byte} \implies \mathbf{n = 10\text{ bit}}$.
> 
> **2. Menghitung Bit Inner Page Table ($p_2$):**
> Inner page table memiliki $1.024$ entri $= 2^{10}$ entri $\implies \mathbf{p_2 = 10\text{ bit}}$.
> 
> **3. Menghitung Bit Outer Page Table ($p_1$):**
> Total panjang alamat logis $= 32\text{ bit}$.
> $$p_1 = 32 - p_2 - d = 32 - 10 - 10 = \mathbf{12\text{ bit}}$$
> Struktur alamat biner 32-bit:
> ```text
> [ 31 ............ 20 ] [ 19 ........ 10 ] [ 9 ........... 0 ]
>        p1 (12 bit)          p2 (10 bit)         d (10 bit)
> ```
> 
> **4. Dekomposisi Alamat Heksadesimal `0x00403456`:**
> Konversi ke representasi biner 32-bit penuh:
> `0000 0000 0100 0000 0011 0100 0101 0110`
> 
> - **Ekstraksi 12 bit pertama (bit 31–20) untuk $p_1$:**
>   `0000 0000 0100`$_2 = \mathbf{\text{0x004}} = \mathbf{4}$
> - **Ekstraksi 10 bit kedua (bit 19–10) untuk $p_2$:**
>   Bit 19 s.d. 10 adalah `00 0011 0100`$_2 \dots$ Mari periksa per digit:
>   - Bit 19–16: `0000`
>   - Bit 15–12: `0011`
>   - Bit 11–10: `01`
>   Gabungan 10 bit: `0000 0011 01`$_2 = \mathbf{\text{0x00D}} = \mathbf{13}$
> - **Ekstraksi 10 bit terakhir (bit 9–0) untuk offset $d$:**
>   - Bit 9–8: `00`
>   - Bit 7–4: `0101`
>   - Bit 3–0: `0110`
>   Gabungan 10 bit: `00 0101 0110`$_2 = \mathbf{\text{0x056}} = \mathbf{86}$
> 
> *Verifikasi Rekonstruksi:*
> $$(p_1 \times 2^{20}) + (p_2 \times 2^{10}) + d = (4 \times 1.048.576) + (13 \times 1.024) + 86$$
> $$= 4.194.304 + 13.312 + 86 = 4.207.702$$
> Nilai desimal dari `0x00403456` $= (4 \times 16^5) + (3 \times 16^3) + (4 \times 16^2) + (5 \times 16^1) + 6$
> $$= 4.194.304 + 12.288 + 1.024 + 80 + 6 = 4.207.702 \quad \text{(Tepat Terverifikasi!)}$$

---

### Soal 8 (Hitungan & Prosedural: Analisis Biaya Swapping Total)
Dalam sebuah server pemrosesan transaksi, sistem operasi harus melakukan pergantian konteks (*context switch*) dengan menukar keluar (*swap-out*) sebuah proses batch yang memakan memori sebesar $256\text{ MB}$, lalu memuat masuk (*swap-in*) proses interaktif berukuran $128\text{ MB}$. Media penyimpanan *backing store* berupa hard disk mekanis dengan laju transfer data sekuensial sebesar $80\text{ MB/detik}$ dan rata-rata latensi pencarian (*seek + rotational latency*) sebesar $10\text{ ms}$ per operasi swap. Waktu peralihan konteks CPU murni (*CPU context switch overhead*) adalah $20\ \mu\text{s}$.

Hitunglah:
1. Waktu transfer untuk operasi swap-out proses batch!
2. Waktu transfer untuk operasi swap-in proses interaktif!
3. Total waktu penalti komponen swapping yang harus ditanggung CPU selama pergantian konteks tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> 1. Waktu transfer swap-out = $\mathbf{3{,}2\text{ detik}}$ ($3.200\text{ ms}$)
> 2. Waktu transfer swap-in = $\mathbf{1{,}6\text{ detik}}$ ($1.600\text{ ms}$)
> 3. Total waktu penalti swapping = $\mathbf{4{,}82\text{ detik}}$ ($4.820\text{ ms}$)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 
> **1. Menghitung Waktu Transfer Swap-Out ($256\text{ MB}$):**
> $$t_{\text{transfer\_out}} = \frac{\text{Ukuran Memori}}{\text{Transfer Rate}} = \frac{256\text{ MB}}{80\text{ MB/s}} = \mathbf{3{,}2\text{ detik} = 3.200\text{ ms}}$$
> Ditambah latensi mekanis disk: $t_{\text{out\_total}} = 3.200 + 10 = 3.210\text{ ms}$.
> 
> **2. Menghitung Waktu Transfer Swap-In ($128\text{ MB}$):**
> $$t_{\text{transfer\_in}} = \frac{128\text{ MB}}{80\text{ MB/s}} = \mathbf{1{,}6\text{ detik} = 1.600\text{ ms}}$$
> Ditambah latensi mekanis disk: $t_{\text{in\_total}} = 1.600 + 10 = 1.610\text{ ms}$.
> 
> **3. Total Penalti Pergantian Konteks:**
> Total waktu mencakup transfer swap-out, transfer swap-in, latensi disk untuk kedua operasi, serta overhead CPU ($20\ \mu\text{s} = 0{,}02\text{ ms}$):
> $$\text{Total Waktu} = t_{\text{out\_total}} + t_{\text{in\_total}} + t_{\text{CPU}}$$
> $$\text{Total Waktu} = 3.210\text{ ms} + 1.610\text{ ms} + 0{,}02\text{ ms} = 4.820{,}02\text{ ms} \approx \mathbf{4{,}82\text{ detik}}$$
> 
> **Analisis Implikasi Rekayasa:**
> Penalti waktu hampir 5 detik membuktikan mengapa swapping proses penuh mustahil diterapkan dalam sistem interaktif modern. Inilah yang mendasari evolusi menuju *swapping with paging* di mana hanya page berukuran 4 KB yang dipindahkan jika terjadi kondisi *low memory*.

---

### Soal 9 (Studi Kasus Desain: Evaluasi Algoritma Alokasi Penyimpanan Dinamis)
**Skenario Kasus:**
Sebuah sistem operasi yang menggunakan skema alokasi partisi variabel (*variable-partition allocation*) memiliki daftar lubang memori bebas (*free memory holes*) dengan urutan alamat fisik sebagai berikut:
- Lubang A: $150\text{ KB}$
- Lubang B: $500\text{ KB}$
- Lubang C: $200\text{ KB}$
- Lubang D: $300\text{ KB}$
- Lubang E: $600\text{ KB}$

Tiga proses baru tiba secara berurutan dan membutuhkan alokasi memori berturut-turut:
- Proses $P_1$ membutuhkan $212\text{ KB}$
- Proses $P_2$ membutuhkan $417\text{ KB}$
- Proses $P_3$ membutuhkan $112\text{ KB}$
- Proses $P_4$ membutuhkan $426\text{ KB}$

**Tugas Evaluasi & Desain:**
1. Simulasikan penempatan keempat proses tersebut jika sistem menggunakan strategi **First-Fit**!
2. Simulasikan penempatan keempat proses tersebut jika sistem menggunakan strategi **Best-Fit**!
3. Manakah algoritma yang berhasil mengalokasikan **seluruh proses ($P_1, P_2, P_3, P_4$)** tanpa ada proses yang tertolak/menunggu, dan jelaskan mengapa strategi lainnya gagal!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:** Strategi **Best-Fit BERHASIL** mengalokasikan seluruh proses ($P_1, P_2, P_3, P_4$), sedangkan strategi **First-Fit GAGAL** mengalokasikan $P_4$.
> 
> **Langkah Pengerjaan & Simulasi Lengkap:**
> 
> **1. Simulasi Algoritma First-Fit:**
> Lubang Awal: [150 KB, 500 KB, 200 KB, 300 KB, 600 KB]
> - **Alokasi $P_1$ (212 KB):**
>   - Cari dari awal: Lubang 150 KB (tidak muat) $\to$ Lubang 500 KB (muat!).
>   - $P_1$ masuk ke lubang 500 KB. Sisa lubang: $500 - 212 = 288\text{ KB}$.
>   - Status Lubang: [150 KB, **288 KB**, 200 KB, 300 KB, 600 KB].
> - **Alokasi $P_2$ (417 KB):**
>   - Cari dari awal: 150 KB (tidak), 288 KB (tidak), 200 KB (tidak), 300 KB (tidak), 600 KB (muat!).
>   - $P_2$ masuk ke lubang 600 KB. Sisa lubang: $600 - 417 = 183\text{ KB}$.
>   - Status Lubang: [150 KB, 288 KB, 200 KB, 300 KB, **183 KB**].
> - **Alokasi $P_3$ (112 KB):**
>   - Cari dari awal: Lubang 150 KB (muat!).
>   - $P_3$ masuk ke lubang 150 KB. Sisa lubang: $150 - 112 = 38\text{ KB}$.
>   - Status Lubang: [**38 KB**, 288 KB, 200 KB, 300 KB, 183 KB].
> - **Alokasi $P_4$ (426 KB):**
>   - Cari dari awal: 38 KB (tidak), 288 KB (tidak), 200 KB (tidak), 300 KB (tidak), 183 KB (tidak).
>   - **GAGAL!** Tidak ada satu pun lubang yang berukuran $\ge 426\text{ KB}$. $P_4$ terpaksa menunggu (terjadi fragmentasi eksternal total memori kosong $= 38+288+200+300+183 = 1.009\text{ KB}$, namun terpecah!).
> 
> **2. Simulasi Algoritma Best-Fit:**
> Lubang Awal: [150 KB, 500 KB, 200 KB, 300 KB, 600 KB]
> - **Alokasi $P_1$ (212 KB):**
>   - Lubang yang muat: 500 KB, 300 KB, 600 KB. Terkecil adalah **300 KB**.
>   - $P_1$ masuk ke lubang 300 KB. Sisa lubang: $300 - 212 = 88\text{ KB}$.
>   - Status Lubang: [150 KB, 500 KB, 200 KB, **88 KB**, 600 KB].
> - **Alokasi $P_2$ (417 KB):**
>   - Lubang yang muat: 500 KB, 600 KB. Terkecil adalah **500 KB**.
>   - $P_2$ masuk ke lubang 500 KB. Sisa lubang: $500 - 417 = 83\text{ KB}$.
>   - Status Lubang: [150 KB, **83 KB**, 200 KB, 88 KB, 600 KB].
> - **Alokasi $P_3$ (112 KB):**
>   - Lubang yang muat: 150 KB, 200 KB, 600 KB. Terkecil adalah **150 KB**.
>   - $P_3$ masuk ke lubang 150 KB. Sisa lubang: $150 - 112 = 38\text{ KB}$.
>   - Status Lubang: [**38 KB**, 83 KB, 200 KB, 88 KB, 600 KB].
> - **Alokasi $P_4$ (426 KB):**
>   - Lubang yang muat: **600 KB**.
>   - $P_4$ masuk ke lubang 600 KB. Sisa lubang: $600 - 426 = 174\text{ KB}$.
>   - **SUKSES!** Seluruh proses berhasil dialokasikan.
> 
> **3. Analisis Komparatif:**
> Best-fit sukses karena berhasil mempertahankan lubang besar (600 KB) tetap utuh bagi kebutuhan proses raksasa ($P_4$), sementara First-fit memecah lubang 500 KB dan 600 KB untuk proses-proses kecil di awal alokasi.

---

### Soal 10 (Studi Kasus Desain: Perancangan Arsitektur Tabel Halaman Sistem 64-Bit)
**Skenario Kasus:**
Sebuah tim rekayasa kernel sedang merancang sistem operasi server 64-bit baru yang berjalan di atas prosesor dengan ruang alamat virtual $48\text{ bit}$ dan ukuran page standar $4\text{ KB}$. Beban kerja server didominasi oleh basis data dalam memori (*in-memory database*) yang memiliki pola akses memori sangat renggang (*highly sparse address space*), di mana proses database memetakan rentang alamat virtual yang sangat masif namun hanya sebagian kecil halaman diskret yang benar-benar aktif digunakan.

**Tugas Evaluasi & Desain Arsitektur:**
1. Hitunglah berapa jumlah tingkatan (*levels*) yang dibutuhkan jika arsitek memilih menggunakan **Hierarchical Paging** konvensional (asumsikan tiap tingkatan page table berukuran tepat 4 KB dan entri tabel berukuran 8 byte)!
2. Evaluasi kelemahan kritis dari skema Hierarchical Paging tersebut jika diterapkan pada beban kerja memori renggang (*sparse*)!
3. Rekomendasikan arsitektur alternatif yang paling optimal antara **Hashed/Clustered Page Table** atau **Inverted Page Table** untuk kasus beban kerja renggang dan dukungan multi-threading bersama (*shared memory*) ini, serta berikan justifikasi teknisnya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci & Rekomendasi Solusi Desain:**
> 
> **1. Perhitungan Jumlah Tingkat Hierarchical Paging:**
> - Ukuran page $= 4\text{ KB} = 2^{12}\text{ byte} \implies \text{Offset } d = 12\text{ bit}$.
> - Sisa bit virtual address untuk nomor halaman: $48 - 12 = 36\text{ bit}$.
> - Kapasitas satu tabel page 4 KB dengan entri 8 byte ($2^3$ byte):
>   $$\text{Jumlah Entri per Halaman Tabel} = \frac{4\text{ KB}}{8\text{ byte}} = \frac{2^{12}}{2^3} = 2^9 = 512\text{ entri} \implies 9\text{ bit per tingkat}$$
> - Jumlah tingkatan paging yang dibutuhkan:
>   $$\text{Jumlah Tingkat} = \frac{36\text{ bit}}{9\text{ bit/tingkat}} = \mathbf{4\text{ Tingkatan (PML4, PDPT, PD, PT)}}$$
> 
> **2. Evaluasi Kelemahan Paging 4-Tingkat pada Ruang Alamat Renggang (*Sparse*):**
> - **Pemborosan Struktur Hirarki:** Pada ruang alamat renggang, sebuah proses mungkin hanya menggunakan 10 halaman yang tersebar jauh di ruang 48-bit. Namun untuk setiap halaman yang tersebar tersebut, OS terpaksa mengalokasikan pohon hierarki penuh (1 PML4 + 1 PDPT + 1 PD + 1 PT = 4 tabel $\times 4\text{ KB} = 16\text{ KB}$ struktur tabel hanya untuk memetakan satu page 4 KB!).
> - **Penalti Latensi Penelusuran (*Page Table Walk*):** Saat terjadi TLB miss, CPU terpaksa melakukan **4 kali akses memori berurutan** hanya untuk menemukan satu frame fisik.
> 
> **3. Rekomendasi Arsitektur Terbaik: Clustered Page Table (Variasi Hashed Page Table):**
> - **Mengapa BUKAN Inverted Page Table?** Inverted Page Table sangat buruk dalam mendukung memori bersama (*shared memory*), yang merupakan kebutuhan mutlak bagi proses multi-threaded dan database inter-process communication (IPC).
> - **Mengapa Clustered Page Table Paling Optimal?**
>   1. **Efisiensi Alamat Renggang:** Clustered page table hanya membuat entri hash jika dan hanya jika halaman tersebut benar-benar dialokasikan. Tidak ada alokasi pohon tabel kosong.
>   2. **Pengelompokan Halaman Diskret:** Setiap entri hash pada *clustered table* memetakan sebuah kelompok halaman (misalnya 16 page kontigu sekaligus). Hal ini sangat memangkas panjang rantai pencarian *linked list*.
>   3. **Dukungan Penuh Shared Memory:** Memungkinkan beberapa virtual page dari proses berbeda di-hash ke frame fisik yang sama tanpa konflik arsitektur.

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P8: Manajemen Memori Utama (Main Memory)</b>"]

    Root --> B1["<b>1. Fondasi Hardware & Proteksi</b>"]
    Root --> B2["<b>2. Pengikatan Alamat & MMU</b>"]
    Root --> B3["<b>3. Alokasi Kontigu & Fragmentasi</b>"]
    Root --> B4["<b>4. Segmentasi Logis</b>"]
    Root --> B5["<b>5. Paging & Akselerasi TLB</b>"]
    Root --> B6["<b>6. Struktur Tabel Page & Swapping</b>"]

    %% Cabang Subbab 1: Fondasi Hardware & Proteksi
    B1 --> B1_1["<b>Hierarki Memori & Stall</b><br/>- Register (<= 1 cycle) vs RAM (100-300 cycles)<br/>- Memory stall diatasi oleh Cache L1/L2/L3<br/>- CPU hanya akses RAM dan register secara langsung"]
    B1 --> B1_2["<b>Register Base & Limit</b><br/>- Base: alamat fisik awal terendah proses<br/>- Limit: rentang ukuran logis yang diizinkan<br/>- Verifikasi hardware: Base <= Fisik < Base + Limit"]
    B1 --> B1_3["<b>Proteksi & Privilese</b><br/>- Pelanggaran memicu Trap: Illegal Addressing Error<br/>- Pemuatan register Base/Limit adalah Privileged Instruction<br/>- Menjaga integritas Kernel terhadap proses pengguna"]

    %% Cabang Subbab 2: Pengikatan Alamat & MMU
    B2 --> B2_1["<b>Tahapan Pengikatan Alamat</b><br/>- Compile Time: Kode absolut, kaku, recompile jika geser<br/>- Load Time: Kode terelokasi (relocatable), bind saat load<br/>- Execution Time: Bind saat runtime, butuh MMU hardware"]
    B2 --> B2_2["<b>Unit Manajemen Memori (MMU)</b><br/>- Translasi dinamis: Alamat Fisik = Alamat Logis + Relokasi<br/>- Ruang alamat logis virtual terisolasi dari memori fisik<br/>- Program pengguna tidak pernah melihat alamat fisik riil"]
    B2 --> B2_3["<b>Loading & Linking Dinamis</b><br/>- Dynamic Loading: Rutin dimuat hanya saat dipanggil<br/>- Dynamic Linking: Penautan ditunda hingga runtime via stub<br/>- Shared Libraries: Satu salinan libc dipakai bersama di RAM"]

    %% Cabang Subbab 3: Alokasi Kontigu & Fragmentasi
    B3 --> B3_1["<b>Partisi Variabel & Lubang</b><br/>- Resident OS di Low Memory, Proses di High Memory<br/>- Hole: Blok memori bebas tersebar akibat proses keluar<br/>- Penggabungan (coalescing) lubang bebas bersebelahan"]
    B3 --> B3_2["<b>Masalah Alokasi Dinamis</b><br/>- First-Fit: Lubang pertama yang cukup, paling cepat<br/>- Best-Fit: Lubang terkecil yang cukup, sisa lubang mikro<br/>- Worst-Fit: Lubang terbesar, terbukti paling buruk empiris"]
    B3 --> B3_3["<b>Fragmentasi & Kompaksi</b><br/>- Fragmentasi Eksternal: Memori bebas cukup tapi terpecah<br/>- 50-Percent Rule Knuth: 1/3 memori hilang akibat fragmentasi<br/>- Kompaksi geser proses di RAM, terkendala operasi I/O (latching)"]

    %% Cabang Subbab 4: Segmentasi Logis
    B4 --> B4_1["<b>Sudut Pandang Pemrogram</b><br/>- Program sebagai koleksi modul logis (main, stack, array)<br/>- Alamat 2-tupel: Segment Number s dan Offset d<br/>- Panjang segmen bervariasi sesuai semantik pemrogram"]
    B4 --> B4_2["<b>Tabel Segmen & Hardware</b><br/>- Tiap entri memuat Base fisik dan Limit panjang segmen<br/>- Register STBR (basis tabel) dan STLR (panjang tabel)<br/>- Komparasi hardware: d < Limit jika lolos Fisik = Base + d"]
    B4 --> B4_3["<b>Proteksi & Sharing Segmen</b><br/>- Bit valid-invalid dan hak akses (read/write/execute)<br/>- Berbagi kode alami pada tingkat modul semantik<br/>- Kelemahan: Kembali timbul fragmentasi eksternal"]

    %% Cabang Subbab 5: Paging & Akselerasi TLB
    B5 --> B5_1["<b>Arsitektur Paging Dasar</b><br/>- Memori fisik dipecah jadi Frame, logis jadi Page<br/>- Non-kontigu: Eliminasi fragmentasi eksternal total<br/>- Mengalami fragmentasi internal (rata-rata 1/2 frame terakhir)"]
    B5 --> B5_2["<b>Translasi Alamat Paging</b><br/>- Alamat p, d dipetakan Page Table menjadi f, d<br/>- Ukuran page pangkat 2 (2^n byte), standar modern 4 KB<br/>- Proteksi via bit valid-invalid dan kode reentrant shared libc"]
    B5 --> B5_3["<b>Akselerasi Hardware TLB</b><br/>- Mengatasi Two Memory Access Problem via pencarian paralel<br/>- TLB Hit (1 akses) vs TLB Miss (update TLB + 2 akses RAM)<br/>- Effective Access Time: EAT = alpha * t_mem + (1-alpha) * 2t_mem"]

    %% Cabang Subbab 6: Struktur Tabel Page & Swapping
    B6 --> B6_1["<b>Struktur Tabel Halaman Modern</b><br/>- Hierarchical: Paging the page table (Two-Level, x86-64 4-Level)<br/>- Hashed/Clustered: Hash function ke linked-list, hemat memori sparse<br/>- Inverted: 1 tabel global berdasar frame fisik pid, p"]
    B6 --> B6_2["<b>Mekanisme Swapping</b><br/>- Memindahkan proses/page ke Backing Store (Swap space)<br/>- Roll-out Roll-in untuk prioritas, transfer time mendominasi latensi<br/>- Paging Swapping (Page-In / Page-Out) standar modern OS"]
    B6 --> B6_3["<b>Sistem Bergerak & Studi Kasus</b><br/>- Mobile OS (iOS/Android): Swapping dihindari demi flash endurance<br/>- Intel IA-32: Pipa hybrid Segmentasi + Paging + PAE 36-bit (64 GB)<br/>- ARMv8: Multi-level TLB (Micro-TLB Data/Instruksi + Main TLB)"]
```

> [!navigasi] Navigasi Dokumen
> ⬆️ [[#📑 Daftar Isi|Kembali ke Daftar Isi]] | 🏠 [[Sistem Operasi|Halaman Utama Sistem Operasi]] | ➡️ [[P9_Memori_Virtual|Pertemuan Selanjutnya: P9 Memori Virtual]]

