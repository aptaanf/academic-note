---
title: "Implementasi Sistem Berkas (File System Implementation)"
course: "Sistem Operasi"
meeting: "K12"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K12: Implementasi Sistem Berkas (File System Implementation)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K11_File_System_Interface|K11: File System Interface]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K13_Keamanan_dan_Proteksi|K13: Keamanan dan Proteksi]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 12: File System Implementation** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada kompetensi yang diuji: (1) arsitektur sistem *file* berlapis, struktur *File Control Block* (FCB) dan *in-memory*, serta urutan langkah `open()` dan `read()`; (2) implementasi direktori (*linear list* vs *hash table*); (3) metode alokasi berkas (*contiguous, extent, linked, FAT, indexed*, dan *combined scheme*) lengkap dengan pelacakan isi berkas dan analisis kerusakan *pointer* serta fragmentasi; (4) manajemen ruang kosong (*bit vector*, *linked list*, *grouping*, *counting*) termasuk perhitungan ukuran dan blok kosong pertama (**konvensi UAS: bit `1` = blok kosong**); serta (5) *TRIM*, *unified buffer cache*, *journaling*, dan *pooled storage*.

**Sumber materi:** [[K12 - File System Implementation.pdf|Slide K12 - File System Implementation]] & [[K10 - Mass Storage Structure.pdf|Slide K10 (Pooled Storage, hlm. 43)]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 14) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Sistem File Berlapis, FCB, dan Alur open() serta read()|1. Sistem File Berlapis, FCB, dan Alur open() serta read()]]
>   - [[#1.1 Arsitektur Sistem File Berlapis (Layered File System)|1.1 Arsitektur Sistem File Berlapis (Layered File System)]]
>   - [[#1.2 Struktur On-Disk, FCB, dan In-Memory|1.2 Struktur On-Disk, FCB, dan In-Memory]]
>   - [[#1.3 Urutan Langkah Operasi open() dan read()|1.3 Urutan Langkah Operasi open() dan read()]]
> - [[#2. Implementasi Direktori|2. Implementasi Direktori]]
> - [[#3. Metode Alokasi Berkas dan Dampak Kerusakan|3. Metode Alokasi Berkas dan Dampak Kerusakan]]
>   - [[#3.1 Contiguous dan Extent-Based Allocation|3.1 Contiguous dan Extent-Based Allocation]]
>   - [[#3.2 Linked Allocation dan File-Allocation Table (FAT)|3.2 Linked Allocation dan File-Allocation Table (FAT)]]
>   - [[#3.3 Indexed Allocation dan Combined Scheme (UNIX UFS)|3.3 Indexed Allocation dan Combined Scheme (UNIX UFS)]]
>   - [[#3.4 Perbandingan Kinerja, Fragmentasi, dan Kerusakan Pointer|3.4 Perbandingan Kinerja, Fragmentasi, dan Kerusakan Pointer]]
> - [[#4. Manajemen Ruang Kosong dan TRIM|4. Manajemen Ruang Kosong dan TRIM]]
>   - [[#4.1 Empat Metode Pencatatan Ruang Kosong|4.1 Empat Metode Pencatatan Ruang Kosong]]
>   - [[#4.2 Perhitungan Ukuran Bit Vector dan Blok Kosong Pertama|4.2 Perhitungan Ukuran Bit Vector dan Blok Kosong Pertama]]
>   - [[#4.3 Operasi TRIM pada NVM/SSD|4.3 Operasi TRIM pada NVM/SSD]]
> - [[#5. Unified Buffer Cache, Pemulihan (Journaling), dan Pooled Storage|5. Unified Buffer Cache, Pemulihan (Journaling), dan Pooled Storage]]
>   - [[#5.1 Unified Buffer Cache (Mencegah Double Caching)|5.1 Unified Buffer Cache (Mencegah Double Caching)]]
>   - [[#5.2 Pemulihan Sistem File (Consistency Checking vs Journaling)|5.2 Pemulihan Sistem File (Consistency Checking vs Journaling)]]
>   - [[#5.3 Pooled Storage (ZFS)|5.3 Pooled Storage (ZFS)]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Sistem File Berlapis, FCB, dan Alur open() serta read()

> [!note] 🎯 Fokus Kisi-Kisi
> Mengidentifikasi peran tiap lapisan sistem berkas, membedakan komponen *on-disk* vs *in-memory* (terutama **FCB**, *system-wide open-file table*, dan *per-process open-file table*), serta **mengurutkan langkah operasi `open()` dan `read()`** secara tepat (juga menjadi soal **lintas pertemuan** K11–K12).

### 1.1 Arsitektur Sistem File Berlapis (Layered File System)

Sistem berkas dirancang secara berlapis (*layered architecture*) agar kompleksitas terisolasi dan antarmuka perangkat keras tetap seragam.

![[so-k12-layered-file-system-01.png]]

- **Aliran kontrol terurut dari atas ke bawah:**
  1. **Application Programs:** Memanggil *system call* berkas (`open`, `read`, `write`, `close`).
  2. **Logical File System:** Mengelola **metadata** (semua struktur kecuali data isi berkas), memetakan nama simbolis menjadi *File Control Block* (**FCB** / *inode* di UNIX), menjaga struktur direktori, serta mengecek hak akses (*protection*).
  3. **File-Organization Module:** Menerjemahkan **alamat blok logis** (*logical block address*, berindeks $0 \dots N$ milik satu berkas) menjadi **alamat blok fisik** (*physical block address* pada disk) sekaligus mengelola **free-space manager**.
  4. **Basic File System:** Mengirim perintah umum baca/tulis blok fisik ke *device driver* (berdasarkan nomor *drive* dan blok logis/fisik perangkat) serta mengelola **memory buffers & caches**.
  5. **I/O Control:** Berisi **device drivers** dan *interrupt handlers* untuk menerjemahkan instruksi abstrak menjadi perintah pengendali perangkat keras (DMA/kontroler disk).
  6. **Devices:** Media penyimpanan fisik (HDD/SSD/NVM).

### 1.2 Struktur On-Disk, FCB, dan In-Memory

Implementasi sistem berkas memerlukan dua kelompok struktur: struktur **on-disk** (persisten di penyimpanan sekunder) dan struktur **in-memory** (sementara di RAM untuk akses cepat dan manajemen konkurensi).

| Kategori | Struktur Utama | Fungsi Spesifik |
| :--- | :--- | :--- |
| **On-Disk** | **Boot Control Block** | Informasi untuk mem-boot OS dari volume tersebut (*boot block* di UFS, *partition boot sector* di NTFS); kosong jika volume tidak memuat OS. |
| **On-Disk** | **Volume Control Block** | Metadata volume/partisi: jumlah total blok, ukuran blok, daftar blok kosong, serta jumlah dan pointer FCB (*superblock* di UFS, *Master File Table* di NTFS). |
| **On-Disk** | **Directory Structure** | Memetakan nama berkas ke pengidentifikasi FCB/*inode* yang bersesuaian. |
| **On-Disk** | **Per-File FCB** | Menyimpan detail satu berkas: izin akses, kepemilikan, ukuran, stempel waktu (*timestamps*), dan **pointer ke blok data** (di UNIX disebut *inode*). |
| **In-Memory** | **Mount Table** | Menyimpan informasi setiap *file system* yang sedang di-*mount* beserta *mount point*-nya. |
| **In-Memory** | **Directory-Structure Cache** | Menampung metadata direktori yang baru diakses agar resolusi *path* berikutnya cepat. |
| **In-Memory** | **System-Wide Open-File Table** | Menyimpan **salinan FCB** tiap berkas yang sedang dibuka di seluruh sistem serta jumlah proses pembuka (*open count*). |
| **In-Memory** | **Per-Process Open-File Table** | Menyimpan *pointer* ke entri di *system-wide open-file table*, **current file pointer**, dan mode akses proses; diakses lewat indeks (*file descriptor* / *file handle*). |

### 1.3 Urutan Langkah Operasi open() dan read()

Diagram berikut memvisualisasikan perbedaan alur **saat membuka berkas (`open`)** dan **saat membaca berkas (`read`)** antara *user space*, *kernel memory*, dan *secondary storage*.

![[so-k12-open-read-in-memory-02.png]]

- **Urutan langkah `open(nama_file)` (Resolusi Nama ke *File Descriptor*):**
  1. Proses di *user space* memanggil *system call* `open(nama_file)`.
  2. Kernel (*logical file system*) menelusuri **directory structure** (di *cache* atau disk) untuk menemukan entri nama berkas tersebut.
  3. Kernel menyalin **FCB** berkas dari *secondary storage* ke entri pada **system-wide open-file table** (jika belum terbuka oleh proses lain) dan menaikkan *open count*.
  4. Kernel membuat entri baru pada **per-process open-file table** milik proses pemanggil yang menunjuk ke entri di *system-wide open-file table* tersebut, lalu mengembalikan indeks entrinya (**file descriptor** / *file handle*) ke *user space*.

- **Urutan langkah `read(index)` (Akses Data Tanpa Pencarian Nama):**
  1. Proses memanggil `read(index, buffer, n)` dengan menyertakan **indeks** (*file descriptor*) yang diperoleh dari `open()`.
  2. Kernel menggunakan `index` untuk langsung mengakses entri pada **per-process open-file table** (mengambil *current file pointer* dan alamat entri global).
  3. Kernel mengikuti *pointer* menuju **system-wide open-file table** untuk membaca lokasi blok data di dalam **salinan FCB** (tanpa perlu memindai ulang direktori).
  4. Kernel menerjemahkan offset menjadi nomor blok fisik melalui *file-organization module* dan membaca **data blocks** dari *secondary storage* ke *buffer* pengguna, lalu memajukan *file pointer*.

> [!warning] Jebakan Ujian
> - Pencarian nama berkas di direktori **hanya terjadi pada `open()`** (bukan berulang setiap `read()`). Operasi `read()` menerima **index** (*file descriptor*), bukan nama berkas.
> - **File Control Block (FCB)** bersifat *per-file* dan disimpan *on-disk*, lalu disalin ke **system-wide open-file table** di memori saat berkas dibuka; sedangkan posisi *cursor* (*current file pointer*) bersifat *per-process* di **per-process open-file table**.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#2. Implementasi Direktori|➡️ Lanjut ke Subbab 2: Implementasi Direktori]]

---

## 2. Implementasi Direktori

> [!note] 🎯 Fokus Kisi-Kisi
> Membandingkan kompleksitas pencarian, struktur data, dan risiko antara **linear list** dan **hash table** pada implementasi direktori.

- Pemilihan struktur direktori sangat memengaruhi performa pembukaan dan pembuatan berkas.

| Aspek | Linear List | Hash Table |
| :--- | :--- | :--- |
| **Cara Kerja** | Daftar berurutan berisi `(nama file, pointer ke data/FCB)`. | *Linear list* tetap dipakai untuk menyimpan entri, ditambah **tabel hash** yang memetakan nama berkas langsung ke entrinya. |
| **Waktu Pencarian** | Lambat — memerlukan **pencarian linear** $O(n)$ (terasa saat membuat/menghapus berkas karena harus memastikan nama belum ada). | Sangat cepat — waktu pencarian rata-rata konstan $O(1)$. |
| **Kelemahan & Penanganan** | Operasi direktori besar mahal (dapat diredam dengan *software cache* atau *B+ tree*). | Terjadi **kolisi (collision)** saat dua nama menghasilkan nilai hash sama; sering memakai ukuran tabel tetap atau *chained-overflow hash table* (daftar berantai di tiap ember/slot). |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#3. Metode Alokasi Berkas dan Dampak Kerusakan|➡️ Lanjut ke Subbab 3: Metode Alokasi Berkas]]

---

## 3. Metode Alokasi Berkas dan Dampak Kerusakan

> [!note] 🎯 Fokus Kisi-Kisi
> Menghitung alamat blok atau **menentukan isi/urutan blok berkas dari tabel FAT atau *index block*** (konvensi UAS: FAT berisi nomor blok berikutnya, `EOF` / `-1` = akhir berkas), serta **menganalisis dampak kerusakan *pointer* dan fragmentasi** pada setiap metode.

### 3.1 Contiguous dan Extent-Based Allocation

- **Contiguous Allocation:** Setiap berkas menempati sekumpulan blok yang **bersebelahan secara fisik**; entri direktori cukup menyimpan `(start block, length)`.
  - **Pemetaan alamat logis ($LA$) dengan ukuran blok $B$:**
    $$Q = \left\lfloor \frac{LA}{B} \right\rfloor, \qquad R = LA \bmod B \implies \text{Blok Fisik} = \text{Start} + Q, \quad \text{Offset} = R$$
  - **Contoh Terverifikasi:** Berkas dimulai di blok $14$, ukuran blok $B = 512\text{ byte}$, diminta $LA = 1600$:
    - $Q = \lfloor 1600 / 512 \rfloor = 3$, $R = 1600 \bmod 512 = 64$.
    - Blok fisik $= 14 + 3 = 17$, byte ke-$64$.
  - **Masalah utama:** Sangat cepat untuk akses sekuensial dan acak (*direct*), tetapi menderita **external fragmentation** (ruang kosong terpecah kecil-kecil sehingga butuh **compaction**) dan sulit memprediksi ekspansi ukuran berkas saat dibuat (*internal/external space trade-off*).
- **Extent-Based Systems:** Modifikasi *contiguous allocation* yang mengalokasikan blok dalam potongan bersebelahan bernama **extent** (dipakai oleh banyak sistem modern seperti ext4, XFS). Satu berkas dapat terdiri dari satu atau beberapa *extent*; bila ukuran berkas bertambah, OS menambah *extent* baru tanpa memindahkan *extent* lama—menekan fragmentasi sekaligus mendukung pertumbuhan berkas secara dinamis.

### 3.2 Linked Allocation dan File-Allocation Table (FAT)

- **Linked Allocation Standar:** Setiap berkas berupa *linked list* blok disk yang dapat tersebar di mana saja. Entri direktori menyimpan *pointer* `start` (dan `end`). Di dalam setiap blok data tersimpan *pointer* menuju blok berikutnya (`-1` atau `nil` sebagai penanda akhir berkas).
  - **Pemetaan alamat logis ($LA$) dengan ukuran blok $B$ dan ukuran pointer $p$:** Kapasitas data efektif per blok adalah $u = B - p$, sehingga $Q = \lfloor LA / u \rfloor$ menunjukkan blok ke-$Q$ dalam rantai (berbasis-0) pada posisi byte $R + p$ (dengan $R = LA \bmod u$).
    - *Contoh Terverifikasi:* $B = 512\text{ B}$, $p = 4\text{ B} \implies u = 508\text{ B}$. Untuk $LA = 1600$: $Q = \lfloor 1600 / 508 \rfloor = 3$ (blok ke-4 dalam rantai), $R = 1600 \bmod 508 = 76$, posisi baca di dalam blok $= 76 + 4 = \text{byte } 80$.
  - **Kelebihan & Kelemahan:** Tidak ada *external fragmentation* dan ukuran berkas bebas bertambah, tetapi **akses acak (*random access*) sangat buruk** ($O(n)$ membaca pointer dari disk satu per satu) dan **rentan kerusakan pointer**.

- **File-Allocation Table (FAT):** Variasi *linked allocation* yang **memisahkan seluruh pointer blok ke satu tabel khusus** di awal volume (*FAT*) sehingga blok data utuh hanya menyimpan data.

![[so-k12-fat-allocation-03.png]]

- **Cara membaca FAT (mengikuti konvensi resmi UAS):**
  1. Entri direktori menyimpan nomor **start block** milik berkas.
  2. Setiap entri `FAT[i]` menyimpan **nomor blok berikutnya** setelah blok `i`, atau nilai khusus **`EOF` (`-1`)** jika blok `i` adalah blok terakhir berkas.
  3. **Pelacakan contoh diagram:** Berkas `test` memiliki `start block = 217`. Dari tabel: `FAT[217] = 618` $\to$ `FAT[618] = 339` $\to$ `FAT[339] = EOF (-1)`. Maka isi blok berurutan milik `test` adalah **`217 → 618 → 339`**.
  4. Karena tabel FAT berukuran kecil dan dapat di-*cache* di RAM, pencarian blok ke-$Q$ menjadi jauh lebih cepat dibanding *linked allocation* di dalam blok data.

### 3.3 Indexed Allocation dan Combined Scheme (UNIX UFS)

- **Indexed Allocation:** Setiap berkas memiliki **index block** khusus yang berisi larik *pointer* ke semua blok datanya. Entri direktori menunjuk ke nomor *index block* tersebut (`-1` menandakan slot kosong).

![[so-k12-indexed-allocation-04.png]]

- **Analisis diagram *Indexed Allocation*:**
  - Direktori mencatat berkas `jeep` memiliki **`index block = 19`**.
  - Isi blok `19` adalah `[9, 16, 1, 10, 25, -1, -1, -1]`. Artinya blok logis `0..4` milik `jeep` berada di blok fisik **`9, 16, 1, 10, 25`**.
  - Mendukung **akses acak langsung $O(1)$** tanpa *external fragmentation*, karena untuk membaca blok logis ke-$Q$, sistem langsung membaca `index_block[Q]`.
  - Kekurangan: menimbulkan **overhead ruang** satu *index block* utuh per berkas (boros untuk berkas sangat kecil), serta kapasitas berkas maksimal dibatasi jumlah pointer dalam satu blok kecuali memakai *linked index blocks*, *multilevel index*, atau *combined scheme*.

- **Combined Scheme (UNIX UFS / *inode*):** Menggabungkan kecepatan akses berkas kecil dengan skalabilitas berkas raksasa dalam satu *inode*.

![[so-k12-ufs-combined-scheme-05.png]]

- **Struktur pointer pada *inode* UFS (4 KB per blok, alamat 32-bit = 4 B $\implies 1024$ pointer per blok indeks):**
  - **Direct blocks (mis. 12 entri):** Langsung menunjuk ke blok data (berkas kecil langsung diakses tanpa membaca *index block* tambahan).
  - **Single indirect block:** Menunjuk ke 1 *index block* berisi 1024 alamat blok data.
  - **Double indirect block:** Menunjuk ke *index block* tingkat-1 yang menunjuk hingga $1024$ *index block* tingkat-2 ($1024^2 = 1{,}048{,}576$ blok data).
  - **Triple indirect block:** 3 tingkat indireksi hingga $1024^3 = 1{,}073{,}741{,}824$ blok data (total kapasitas pointer $1{,}074{,}791{,}436$ blok atau $> 4\text{ TB}$ jika ukuran file tidak dibatasi pointer 32-bit).

### 3.4 Perbandingan Kinerja, Fragmentasi, dan Kerusakan Pointer

| Metode Alokasi | Akses Sekuensial | Akses Acak (*Direct*) | Fragmentasi | Dampak Jika *Pointer* Rusak |
| :--- | :--- | :--- | :--- | :--- |
| **Contiguous** | Sangat cepat | Sangat cepat ($O(1)$) | **External fragmentation** berat | Jika panjang/start pada direktori rusak, batas berkas salah. |
| **Linked (in-block)** | Cepat | Sangat lambat ($O(n)$) | Internal sedikit (ruang pointer di blok) | **Katastropik:** kerusakan 1 pointer memutus seluruh sisa blok setelahnya atau nyasar ke *free/file* lain. |
| **FAT** | Cepat | Cepat jika FAT di-RAM | Tidak ada *external frag*; internal di blok akhir | Kerusakan entri FAT hanya memutus rantai mulai dari entri itu; mudah di-*backup* karena terpusat dalam 1 tabel. |
| **Indexed** | Cepat | Cepat ($O(1)$) | Tidak ada *external frag*; **overhead index block** | Jika 1 entri data rusak, hanya blok itu hilang; namun **jika *index block* rusak**, seluruh peta blok berkas hilang sekaligus. |

> [!warning] Jebakan Ujian
> - Saat melacak **FAT**, nilai di dalam `FAT[i]` adalah **blok berikutnya** (`start block` itu sendiri termasuk sebagai **blok pertama** berkas). Pada **Indexed Allocation**, nomor *index block* **bukan** blok data—isi data hanya ada pada nomor-nomor blok yang tercantum di dalam *index block* tersebut!
> - Pada **linked allocation** biasa, hilangnya satu *pointer* memutuskan seluruh ekor berkas; sedangkan pada **indexed allocation**, rusaknya 1 *pointer* di dalam *index block* hanya menghilangkan 1 blok data, kecuali jika *index block*-nya sendiri yang hancur.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#4. Manajemen Ruang Kosong dan TRIM|➡️ Lanjut ke Subbab 4: Manajemen Ruang Kosong & TRIM]]

---

## 4. Manajemen Ruang Kosong dan TRIM

> [!note] 🎯 Fokus Kisi-Kisi
> Menguasai 4 metode manajemen ruang kosong, **menghitung ukuran *bit vector* dan mencari blok kosong pertama** menggunakan **konvensi resmi UAS (bit `1` = blok kosong, bit `0` = blok terpakai)**, serta memahami fungsi **TRIM** pada SSD/NVM.

### 4.1 Empat Metode Pencatatan Ruang Kosong

1. **Bit Vector (*Bitmap*):** Setiap blok pada disk direpresentasikan oleh **1 bit**.
   - **Konvensi resmi perkuliahan & UAS:**
     $$\text{bit}[i] = \begin{cases} 1 & \text{jika blok } i \text{ kosong (free)} \\ 0 & \text{jika blok } i \text{ terisi (allocated)} \end{cases}$$
   - Sangat mudah menemukan $n$ blok kosong yang bersebelahan secara cepat melalui instruksi CPU *bit-manipulation*; kekurangannya seluruh *bitmap* sebaiknya dimuat di memori utama agar cepat.
2. **Linked List (*Free List*):** Semua blok kosong dirangkai dalam daftar berantai. Tidak memakan ruang tambahan di RAM, tetapi menelusuri daftar atau mencari blok kosong berurutan sangat lambat karena harus melakukan banyak I/O ke disk.
3. **Grouping:** Modifikasi *free list* di mana blok kosong pertama menyimpan alamat dari **$n - 1$ blok kosong** sekaligus, dan alamat ke-$n$ menunjuk ke blok kosong lain yang juga memuat daftar alamat blok kosong berikutnya. Mempercepat pencarian banyak blok kosong sekaligus.
4. **Counting:** Memanfaatkan fakta bahwa banyak blok dialokasikan/dibebaskan secara bersebelahan. Setiap entri cukup menyimpan pasangan **`(alamat blok kosong pertama, jumlah blok kosong bersebelahan/count)`** alih-alih mendaftar tiap blok satu per satu—menghemat ruang daftar bebas secara drastis.

### 4.2 Perhitungan Ukuran Bit Vector dan Blok Kosong Pertama

- **Rumus Ukuran *Bit Vector*:**
  $$\text{Jumlah Blok} = \frac{\text{Kapasitas Disk}}{\text{Ukuran Blok (atau Cluster)}}, \qquad \text{Ukuran Bit Vector (byte)} = \left\lceil \frac{\text{Jumlah Blok}}{8} \right\rceil$$
  - **Contoh Terverifikasi (Slide 26):** Disk $1\text{ TB} = 2^{40}\text{ byte}$, ukuran blok $4\text{ KB} = 2^{12}\text{ byte}$.
    - Jumlah blok $= 2^{40} / 2^{12} = 2^{28}\text{ blok} = 2^{28}\text{ bit}$.
    - Ukuran *bitmap* $= 2^{28} / 8 = 2^{25}\text{ byte} = 32\text{ MB}$.
    - Jika dikelompokkan dalam **cluster** berisi 4 blok ($16\text{ KB}$ per cluster), jumlah bit menyusut seperempatnya sehingga ukuran *bitmap* menjadi **$8\text{ MB}$**.

- **Rumus Mencari Blok Kosong Pertama (*First Free Block*) — Konvensi `1 = free`:**
  $$\text{Nomor Blok Kosong Pertama} = (\text{jumlah bit per word}) \times (\text{jumlah word bernilai } 0 \text{ di awal}) + \text{offset bit } 1 \text{ pertama}$$
  *(dengan penomoran word, bit, dan blok dimulai dari `0`)*
  - **Contoh Terverifikasi:** Arsitektur *word* $16\text{-bit}$ (indeks bit `0` di bit paling kiri/MSB). Diketahui Word 0 = `0x0000`, Word 1 = `0x0000`, Word 2 = `0x0500` (`0000 0101 0000 0000`$_2$).
    - Ada 2 *word* bernilai nol di awal (Word 0 dan Word 1).
    - Pada Word 2, bit `1` pertama muncul di **offset `5`** (`0,1,2,3,4` bernilai `0`, posisi ke-`5` bernilai `1`).
    - Nomor blok kosong pertama $= (16 \times 2) + 5 = \mathbf{37}$.

### 4.3 Operasi TRIM pada NVM/SSD

- Pada **HDD magnetik**, blok yang sudah tidak dipakai langsung ditimpa (*overwrite in-place*) saat dialokasikan ulang, sehingga OS tidak perlu memberi tahu disk ketika sebuah berkas dihapus.
- Sebaliknya, pada **SSD / NVM (Non-Volatile Memory)**, blok flash tidak bisa langsung ditimpa—**harus dihapus (*erase*) terlebih dahulu** sebelum ditulis kembali (*erase* hanya bekerja per blok besar, jauh lebih lambat dari tulis halaman).
- **Fungsi perintah `TRIM` (atau `UNMAP`/`discard`):** Ketika sistem berkas menghapus berkas atau membebaskan halaman, OS mengirim perintah **`TRIM`** agar pengendali SSD tahu halaman fisik mana saja yang sudah menjadi sampah (*invalid*). Pengendali dapat melakukan **garbage collection** dan penghapusan blok di latar belakang lebih awal sehingga penulisan baru nantinya tetap cepat dan tidak memicu *write amplification*.

> [!warning] Jebakan Ujian
> - Selalu periksa konvensi bit vektor: dalam mata kuliah ini (dan **aturan resmi UAS**), **bit `1` = blok kosong (free)**, bit `0` = blok terpakai! Jangan tertukar dengan beberapa buku/sistem lain yang memakai `0 = free`.
> - Untuk soal isian angka ukuran *bit vector*, ingat tangga basis-2: $1\text{ KB} = 2^{10}\text{ B}$, $1\text{ MB} = 2^{20}\text{ B}$, $1\text{ GB} = 2^{30}\text{ B}$, $1\text{ TB} = 2^{40}\text{ B}$, dan $1\text{ byte} = 8\text{ bit}$ ($2^3$).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#5. Unified Buffer Cache, Pemulihan (Journaling), dan Pooled Storage|➡️ Lanjut ke Subbab 5: Unified Buffer Cache, Journaling & Pooled Storage]]

---

## 5. Unified Buffer Cache, Pemulihan (Journaling), dan Pooled Storage

> [!note] 🎯 Fokus Kisi-Kisi
> Menjelaskan cara **unified buffer cache** menghilangkan *double caching*, mekanisme **journaling** dalam mempercepat dan menjamin konsistensi pemulihan pasca-*crash* dibanding *consistency checking*, serta konsep **pooled storage** pada sistem berkas modern seperti ZFS.

### 5.1 Unified Buffer Cache (Mencegah Double Caching)

![[so-k12-unified-buffer-cache-06.png]]

- **Masalah tanpa *Unified Buffer Cache* (Double Caching):** *Memory-mapped I/O* menyimpan halaman berkas di **page cache** milik subsistem memori virtual, sedangkan system call `read()` dan `write()` menyimpan blok di **buffer cache** milik sistem berkas. Akibatnya, berkas yang sama dapat tersalin dua kali di RAM (boros memori) dan berisiko tidak sinkron (*inconsistent*) saat salah satu sisi memodifikasinya.
- **Solusi *Unified Buffer Cache*:** Mempersatukan *page cache* dan *buffer cache* ke **satu cache bersama** sehingga `read()`/`write()` dan *memory-mapped I/O* mengakses salinan data yang sama persis—hemat RAM sekaligus konsisten. *(Untuk **synchronous vs asynchronous writes**: asynchronous writes di-buffer di cache sehingga cepat, sedangkan metadata penting sering ditulis sinkron atau dijaga lewat log agar aman saat mati mendadak).*

### 5.2 Pemulihan Sistem File (Consistency Checking vs Journaling)

| Pendekatan Pemulihan | Mekanisme Kerja | Kelebihan & Kekurangan |
| :--- | :--- | :--- |
| **Consistency Checking** (`fsck` / `chkdsk`) | Membandingkan konsistensi antara metadata direktori, FCB/*inode*, dan tabel alokasi/ruang bebas setelah *crash* (memeriksa blok hilang, duplikat pointer, *link count*). | Mudah memperbaiki inkonsistensi sederhana, tetapi **sangat lambat** karena harus memindai seluruh struktur disk; pada sistem sangat besar butuh waktu lama. |
| **Log-Structured / Journaling Recovery** | Setiap perubahan metadata dicatat terlebih dahulu secara sekuensial sebagai **transaksi ke log (journal)**. Setelah ditulis ke *log*, transaksi dianggap **committed** dan panggilan sistem segera kembali ke proses; pembaruan kemudian diterapkan (*replayed*) secara asinkron ke struktur disk utama lalu dihapus dari *log*. | Pemulihan pasca-*crash* **sangat cepat & atomik**: OS tidak perlu memindai seluruh disk, cukup memeriksa *journal*: transaksi yang sudah *committed* diputar ulang hingga tuntas, sedangkan transaksi setengah jalan (belum *committed*) dibatalkan. |

### 5.3 Pooled Storage (ZFS)

![[so-k12-pooled-storage-07.png]]

- **Sistem Tradisional (`Traditional Volumes and File Systems`):** Setiap *file system* terikat kaku pada satu partisi/volume tetap. Jika satu sistem *file* penuh sementara partisi lain masih longgar, ruang kosong tersebut tidak dapat langsung dipakai bersama tanpa pemartisian ulang atau *resizing* manual yang berisiko.
- **Pooled Storage (contoh: ZFS):** Semua perangkat penyimpanan fisik digabungkan ke satu **storage pool** bersama; banyak sistem *file* kemudian mengambil kapasitas langsung dari kolam tersebut secara dinamis (analog dengan `malloc()` dan `free()` di memori utama). Tidak perlu lagi menentukan ukuran partisi tetap di awal, kapasitas baru cukup ditambahkan ke *pool* agar langsung dimanfaatkan seluruh sistem *file*.

> [!warning] Jebakan Ujian
> - **Journaling** umumnya mencatat perubahan **metadata** (bukan selalu seluruh blok data isi berkas demi kecepatan, meskipun beberapa mode *full-journal* bisa melakukannya) dan bekerja memakai **transaksi berurutan** agar *recovery* tidak memerlukan pemindaian disk total seperti `fsck`.
> - **Double caching** terjadi ketika *page cache* (*memory-mapped I/O*) terpisah dari *buffer cache* (`read()`/`write()`); solusinya adalah **unified buffer cache**.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|➡️ Lanjut ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

Latihan terarah Kisi-Kisi UAS KOM1313 tersedia pada halaman HTML interaktif di bawah ini agar dapat dikerjakan lengkap dengan verifikasi otomatis, aturan penalti multi-jawaban, dan pembahasan tersembunyi:

- **Buka Halaman Latihan Interaktif:** [[K12_File_System_Implementation_Soal.html|K12: File System Implementation — Latihan Kisi-Kisi UAS (8 Soal)]]
- **Cakupan Kompetensi yang Diuji:**
  1. Pelacakan rantai blok berkas pada **tabel FAT** dan pembacaan alamat fisik melalui **index block** (isian angka tanpa satuan).
  2. Perhitungan **blok kosong pertama** dan **ukuran *bit vector*** dalam MB sesuai konvensi UAS (`bit 1 = kosong`).
  3. Pengurutan langkah operasi **`open()` dan `read()`** (*lintas pertemuan*), analisis dampak kerusakan *pointer*/fragmentasi, serta pemadanan mekanisme **TRIM, *unified buffer cache*, *journaling*, dan *pooled storage***.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|➡️ Lanjut ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    K12["K12: Implementasi Sistem Berkas"]

    K12 --> L1["Arsitektur & Direktori"]
    K12 --> L2["Metode Alokasi Berkas"]
    K12 --> L3["Ruang Kosong, Cache, Pemulihan & Pool"]

    L1 --> L1A["Sistem Berlapis: Logical FS -> File-Org -> Basic FS -> I/O"]
    L1 --> L1B["open(): cari direktori -> FCB ke system-wide -> per-process FD"]
    L1 --> L1C["read(index): per-process -> system-wide -> blok data; Direktori: Linear vs Hash"]

    L2 --> L2A["Contiguous & Extent: akses cepat, rentan external fragmentation"]
    L2 --> L2B["Linked & FAT: tanpa external frag; pointer blok di FAT (-1 = EOF)"]
    L2 --> L2C["Indexed & UFS Inode: index block O(1) acak + direct/indirect; rawan rusak index"]

    L3 --> L3A["Free-Space: Bit Vector (1 = free), Linked List, Grouping, Counting + TRIM SSD"]
    L3 --> L3B["Unified Buffer Cache (cegah double caching) & Journaling (replay transaksi log)"]
    L3 --> L3C["Pooled Storage (ZFS): berbagi kapasitas dinamis dari 1 storage pool"]
```

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K11_File_System_Interface|K11: File System Interface]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K13_Keamanan_dan_Proteksi|K13: Keamanan dan Proteksi]]
