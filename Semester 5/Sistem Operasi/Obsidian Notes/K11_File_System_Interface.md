---
title: "Antarmuka Sistem Berkas (File System Interface)"
course: "Sistem Operasi"
meeting: "K11"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K11: Antarmuka Sistem Berkas (File System Interface)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K10_Mass_Storage_Structure|K10: Mass Storage Structure]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K12_File_System_Implementation|K12: File System Implementation]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 11: File System Interface** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada kompetensi yang diuji: (1) konsep, atribut, tipe, operasi berkas, dan komponen *open-file table*; (2) pemilihan metode akses (*sequential*, *direct/relative*, dan *indexed*); (3) pemilihan struktur direktori (*single-level, two-level, tree, acyclic-graph, general graph*), *hard link*, dan *mounting*; serta (4) *file locking*, *consistency semantics* (UFS vs AFS), serta penentuan dan perancangan **mode akses oktal UNIX** (`r=4, w=2, x=1`).

**Sumber materi:** [[K11 - File-System Interface.pdf|Slide K11 - File-System Interface]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 13) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Konsep, Atribut, Tipe, dan Operasi File|1. Konsep, Atribut, Tipe, dan Operasi File]]
>   - [[#1.1 Konsep, Atribut, dan Tipe File|1.1 Konsep, Atribut, dan Tipe File]]
>   - [[#1.2 Operasi File dan Open-File Table|1.2 Operasi File dan Open-File Table]]
> - [[#2. Metode Akses File|2. Metode Akses File]]
>   - [[#2.1 Sequential, Direct (Relative), dan Indexed Access|2.1 Sequential, Direct (Relative), dan Indexed Access]]
> - [[#3. Struktur Direktori, Hard Link, dan Mounting|3. Struktur Direktori, Hard Link, dan Mounting]]
>   - [[#3.1 Lima Struktur Direktori dan Pemilihan Desain|3.1 Lima Struktur Direktori dan Pemilihan Desain]]
>   - [[#3.2 Hard Link, Aliasing, dan Dangling Pointer|3.2 Hard Link, Aliasing, dan Dangling Pointer]]
>   - [[#3.3 File System Mounting|3.3 File System Mounting]]
> - [[#4. File Locking, Consistency Semantics, dan Proteksi UNIX|4. File Locking, Consistency Semantics, dan Proteksi UNIX]]
>   - [[#4.1 File Locking dan Consistency Semantics|4.1 File Locking dan Consistency Semantics]]
>   - [[#4.2 Proteksi dan Mode Akses Oktal UNIX|4.2 Proteksi dan Mode Akses Oktal UNIX]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Konsep, Atribut, Tipe, dan Operasi File

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Konsep dan atribut *file*, operasi *file* dan *open-file table*, tipe *file*.  
> **Kemampuan yang diuji:** Memahami fungsi komponen *open-file table* dan operasi dasar berkas.

### 1.1 Konsep, Atribut, dan Tipe File

- **File:** Ruang alamat logis yang bersebelahan (*contiguous logical address space*) untuk menyimpan data atau program pada penyimpanan non-volatil.
- **Atribut Utama File** (disimpan di struktur direktori pada disk):
  - **Name** (satu-satunya informasi dalam bentuk ramah-manusia), **Identifier** (tag/nomor unik di *file system*), **Type**, **Location** (penunjuk lokasi di perangkat), **Size**, **Protection** (kendali baca/tulis/eksekusi), serta **Time, date, and user identification**.
- **Tipe File:** Secara umum terbagi atas **Data** (*numeric, character, binary*) dan **Program** (*source, object, executable*), yang sering dikenali lewat ekstensi (`.exe`/`.bin`, `.o`/`.obj`, `.c`/`.java`, `.txt`, `.tar`/`.zip`, dll.).

---

### 1.2 Operasi File dan Open-File Table

File adalah *abstract data type* dengan operasi dasar: **`Create`**, **`Write`** (pada *write pointer*), **`Read`** (pada *read pointer*), **`Seek`** (*reposition within file*), **`Delete`**, **`Truncate`** (menghapus isi tanpa menghapus atribut), **`Open(F_i)`** (menyalin entri direktori ke memori), dan **`Close(F_i)`** (menghapus entri dari tabel terbuka / memperbarui direktori).

Agar OS tidak mencari direktori di disk setiap kali baca/tulis, digunakan ***Open-File Table*** dengan 4 elemen utama:

| Komponen Manajemen *Open File* | Fungsi Teknis |
| :--- | :--- |
| **File Pointer** | Penunjuk posisi baca/tulis terakhir; bersifat **per proses** (*per-process open-file table*) agar tiap proses punya kursor sendiri. |
| **File-Open Count** | Penghitung jumlah proses yang sedang membuka file tersebut (disimpan di tabel global sistem) untuk menentukan kapan entri aman dihapus saat `close()` terakhir dipanggil. |
| **Disk Location of File** | *Cache* lokasi blok disk di memori untuk mempercepat akses tanpa mencari direktori berulang kali. |
| **Access Rights** | Informasi mode akses (*read/write*) yang diizinkan untuk proses pembuka tersebut. |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Metode Akses File|Selanjutnya ke Metode Akses File]]

---

## 2. Metode Akses File

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Metode akses (*sequential*, *direct*, *indexed*).  
> **Kemampuan yang diuji:** Memilih metode akses yang tepat untuk suatu skenario kebutuhan.

### 2.1 Sequential, Direct (Relative), dan Indexed Access

| Metode Akses | Operasi Utama | Karakteristik & Cara Kerja | Skenario Paling Tepat |
| :--- | :--- | :--- | :--- |
| **Sequential Access** | `read next`, `write next`, `reset` (*rewind*) | Data diakses **berurutan** dari awal hingga akhir; `current position` maju otomatis setelah baca/tulis. | Pemrosesan log, kompilator membaca kode sumber, *streaming* audio/video dari awal ke akhir. |
| **Direct (Relative) Access** | `read n`, `write n`, `position to n`, `rewrite n` | File dipandang sebagai *logical records* berukuran tetap bernomor blok relatif $n$; dapat melompat **acak seketika** ke posisi $n$. (Dapat mensimulasikan *sequential* dengan `cp = 0`, `cp = cp + 1`). | **Basis data** dengan akses cepat ke rekaman tertentu berdasarkan nomor blok. |
| **Indexed Access** | Cari kunci di *index* $\to$ lompat ke *relative block* | Dibangun di atas *direct access*: menyimpan berkas **indeks** berisi pasangan `(kunci, nomor record/pointer)` yang dapat dimuat ke RAM untuk pencarian cepat. | Pencarian data berdasar **kunci non-numerik** (misal nama belakang atau kode UPC pada tabel besar). |

![[so-k11-index-relative-access-01.png]]

- **Alur akses terindeks:** Pencarian kata kunci (misal `Smith`) dilakukan pada *index file* yang kecil (bisa di RAM), lalu *logical record number* yang ditemukan dipakai untuk melompat langsung ke rekaman lengkapnya pada *relative file*.

> [!navigasi] Navigasi Subbab
> [[#1. Konsep, Atribut, Tipe, dan Operasi File|Sebelumnya ke Konsep, Atribut, Tipe, dan Operasi File]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Struktur Direktori, Hard Link, dan Mounting|Selanjutnya ke Struktur Direktori, Hard Link, dan Mounting]]

---

## 3. Struktur Direktori, Hard Link, dan Mounting

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Struktur direktori, *mounting*, *hard link*.  
> **Kemampuan yang diuji:** Memilih struktur direktori yang tepat; memahami cara kerja *hard link* (*link count* & *dangling pointer*) serta *mount point*.

### 3.1 Lima Struktur Direktori dan Pemilihan Desain

Direktori memetakan nama berkas ke entri berkas di disk dan diorganisasi untuk **efisiensi pencarian**, **kenyamanan penamaan**, dan **pengelompokan logis (*grouping*)**:

| Struktur Direktori | Fitur Utama | Kelebihan | Kelemahan & Catatan Pemilihan |
| :--- | :--- | :--- | :--- |
| **1. Single-Level** | Semua file berada di **1 direktori tunggal** untuk seluruh pengguna. | Sangat sederhana. | **Gagal penamaan (*naming problem*)** jika 2 user memakai nama sama, dan **tidak bisa *grouping***; hanya layak untuk sistem tertanam sangat kecil. |
| **2. Two-Level** | *Master File Directory (MFD)* menunjuk *User File Directory (UFD)* per pengguna. | Pengguna berbeda boleh memakai nama file sama; pencarian cepat lewat *path* user. | **Tidak ada fitur *grouping* internal** per user dan sulit berbagi file antar-user. |
| **3. Tree-Structured** | Pohon hierarkis subdirektori bertingkat (*absolute* vs *relative path*, *current/working directory*). | **Mendukung *grouping* penuh** dan penamaan bebas; standar sistem operasi modern. | **Tidak mendukung berbagi file/subdirektori yang sama** di dua cabang berbeda tanpa menyalinnya. *(Catatan: menghapus direktori akar cabang akan menghapus seluruh sub-pohonnya).* |
| **4. Acyclic-Graph** | Mengizinkan **berbagi (*sharing*) file atau subdirektori** yang sama lewat ***link*** (*aliasing*), tanpa siklus. | Berbagi kolaboratif tanpa duplikasi data fisik. | Berisiko ***dangling pointer*** saat salah satu pemilik menghapus file; butuh manajemen *reference count*. |
| **5. General Graph** | Mengizinkan *link* ke subdirektori yang membentuk **siklus (*cycle*)**. | Paling fleksibel. | Penelusuran (*traversal*) dan penghapusan bisa terjebak *infinite loop*; butuh **deteksi siklus** atau ***garbage collection*** (atau batasi *hard link* hanya untuk file, bukan direktori). |

![[so-k11-tree-directory-02.png]]
![[so-k11-acyclic-graph-dir-03.png]]

- **Perbedaan visual utama:** Pada *tree-structured* setiap berkas hanya memiliki tepat satu induk, sedangkan pada *acyclic-graph* satu berkas atau subdirektori (misal `count` dan `list`) ditunjuk oleh dua cabang berbeda (`dict` dan `spell`).

---

### 3.2 Hard Link, Aliasing, dan Dangling Pointer

- **Hard Link (*Aliasing*):** Dua atau lebih entri direktori menunjuk langsung ke berkas/inode fisik yang sama (*acyclic-graph*). Berbeda dari *symbolic/soft link* yang hanya menyimpan jalur nama (*path pointer*), *hard link* menunjuk langsung ke identitas berkas di *file system*.
- **Penanganan *Dangling Pointer* saat Penghapusan:**
  - Jika `dict` menghapus `list` padahal `spell` masih menunjuknya, pointer `spell` bisa menjadi *dangling pointer*.
  - **Solusi *Entry-Hold-Count* (Link Count pada UNIX):** Berkas menyimpan pencacah jumlah *hard link* yang menunjuknya (terlihat pada kolom ke-2 output `ls -l`). Perintah `rm` hanya menghapus entri direktori dan menurunkan *link count* sebesar $1$; ruang blok fisik file **baru benar-benar dihapus** ketika *link count* mencapai **$0$** (dan tidak ada proses yang membukanya).
  - Untuk mencegah siklus pada graf umum, OS umumnya **melarang *hard link* ke direktori** (hanya diizinkan ke file biasa).

---

### 3.3 File System Mounting

![[so-k11-mounting-04.png]]

- Suatu *file system* pada partisi/perangkat terpisah **wajib di-*mount*** terlebih dahulu sebelum dapat diakses.
- Sistem operasi memeriksa konsistensi metadata *file system* tersebut, lalu menempelkan akarnya ke sebuah direktori kosong yang disebut ***mount point*** (pada diagram: pohon *(b)* ditempelkan pada simpul `users` atau direktori tertentu di pohon *(a)*) dan mencatatnya di *mount table*.

> [!navigasi] Navigasi Subbab
> [[#2. Metode Akses File|Sebelumnya ke Metode Akses File]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. File Locking, Consistency Semantics, dan Proteksi UNIX|Selanjutnya ke File Locking, Consistency Semantics, dan Proteksi UNIX]]

---

## 4. File Locking, Consistency Semantics, dan Proteksi UNIX

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *File locking*, *consistency semantics*, proteksi dan mode akses UNIX.  
> **Kemampuan yang diuji:** Menentukan mode akses oktal; merancang hak akses UNIX yang tepat.

### 4.1 File Locking dan Consistency Semantics

1. **File Locking** (mekanisme sinkronisasi akses konkuren ke berkas, mirip *reader-writer lock*):
   - **Shared Lock (Read Lock):** Beberapa proses dapat memegang kunci baca secara bersamaan.
   - **Exclusive Lock (Write Lock):** Hanya satu proses yang boleh memegang kunci tulis pada rentang tersebut; mencegah proses lain membaca/menulis.
   - **Mandatory vs Advisory:** ***Mandatory*** berarti OS langsung memblokir akses proses yang melanggar kunci; ***Advisory*** (umum di UNIX) berarti OS tidak memaksa, proses harus memeriksa status kunci secara sukarela.
2. **Consistency Semantics** (aturan kapan hasil modifikasi oleh satu pengguna terlihat oleh pengguna lain yang mengakses berkas bersama):
   - **UNIX File System (UFS):** Penulisan ke berkas terbuka **seketika terlihat** oleh pengguna lain yang membuka berkas yang sama (mendukung *shared file pointer* untuk baca/tulis konkuren).
   - **Andrew File System (AFS) — *Session Semantics*:** Perubahan hanya terlihat pada salinan lokal selama sesi berlangsung, dan **baru terlihat oleh sesi lain setelah berkas ditutup (`close()`)**.

---

### 4.2 Proteksi dan Mode Akses Oktal UNIX

UNIX/Linux membagi pengguna ke dalam tiga kelas berurutan: **Owner (`u`)**, **Group (`g`)**, dan **Public/Others (`o`)**, masing-masing memiliki tiga bit izin **`r` (Read), `w` (Write), `x` (Execute)**:

| Simbol | Nilai Oktal | Bit Biner (`rwx`) | Arti pada **File Biasa (`-`)** | Arti pada **Direktori (`d`)** |
| :---: | :---: | :---: | :--- | :--- |
| `r` | **$4$** | `100` | Membaca isi file. | Melihat daftar nama file di dalam direktori (`ls`). |
| `w` | **$2$** | `010` | Mengubah/menulis isi file. | Membuat, mengganti nama, atau menghapus file di dalam direktori. |
| `x` | **$1$** | `001` | Menjalankan file sebagai program/skrip. | Masuk/melintasi direktori (`cd`) dan mengakses atribut/isi file di dalamnya. |
| `-` | **$0$** | `000` | Tidak ada izin untuk posisi tersebut. | Tidak ada izin untuk posisi tersebut. |

$$\text{Digit Oktal per Kelas} = 4 \cdot b_r + 2 \cdot b_w + 1 \cdot b_x \qquad (b_r, b_w, b_x \in \{0, 1\})$$

![[so-k11-unix-ls-listing-05.png]]

- **Cara membaca listing `ls -l` (10 karakter pertama):**
  - Karakter `1`: tipe berkas (`-` = file biasa, `d` = direktori).
  - Karakter `2–4`: izin **Owner**; `5–7`: izin **Group**; `8–10`: izin **Public/Others**.
  - Contoh dari gambar:
    - `-rw-rw-r--` (`intro.ps`) $\implies$ Owner `rw-` ($4+2=6$), Group `rw-` ($6$), Others `r--` ($4$) $\implies$ **`664`**.
    - `drwx--x--x` (`lib/`) $\implies$ Owner `rwx` ($7$), Group `--x` ($1$), Others `--x` ($1$) $\implies$ **`711`** (semua user dapat melintasi direktori `lib/` untuk membuka file tertentu, tetapi tidak bisa melihat isi daftar `ls` direktori tersebut).
    - `drwxrwx---` (`student-proj/`) $\implies$ Owner `rwx` ($7$), Group `rwx` ($7$), Others `---` ($0$) $\implies$ **`770`**.

> [!example] Contoh Perancangan Hak Akses (Soal Desain)
> **Kebutuhan:** Berkas skrip `deploy.sh` harus dapat dibaca, diubah, dan dieksekusi oleh pemilik (`rwx`); anggota grup hanya boleh membaca dan mengeksekusi tanpa mengubah (`r-x`); sedangkan pengguna lain tidak boleh mengakses sama sekali (`---`).  
> **Solusi:** Owner $= 4+2+1 = 7$, Group $= 4+0+1 = 5$, Others $= 0 \implies$ mode oktal **`750`** (`chmod 750 deploy.sh`).

> [!warning] Jebakan Ujian: Karakter Pertama & Direktori `x`
> - Karakter paling kiri (`d` atau `-`) **bukan** bagian dari 3 digit oktal dasar! Selalu konversi 9 karakter setelahnya menjadi 3 kelompok @ 3 huruf.
> - Pada direktori, izin **`x` wajib ada** agar user bisa melakukan `cd` atau membuka file di dalamnya, meski hanya tahu nama persisnya (`--x` = `1`).

> [!navigasi] Navigasi Subbab
> [[#3. Struktur Direktori, Hard Link, dan Mounting|Sebelumnya ke Struktur Direktori, Hard Link, dan Mounting]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> Belum tersedia berkas arsip soal UAS Sistem Operasi pada vault. Sesuai Protokol 04, berkas soal memuat **8 soal latihan terarah berbasis Kisi-Kisi UAS KOM1313** yang mencakup **2 isian angka** mode oktal UNIX (`chmod`/konversi `ls -l`), **3 pilihan ganda tunggal** (pemilihan struktur direktori, metode akses, dan perancangan hak akses), **2 pilihan ganda multi-jawaban** berpenalti (*open-file table*, *hard link*, *file locking*, *consistency semantics*), serta **1 menjodohkan** (*open-file table* & mekanisme berbagi/proteksi).

![[K11_File_System_Interface_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal evaluasi bab](../Soal/K11_File_System_Interface_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. File Locking, Consistency Semantics, dan Proteksi UNIX|Sebelumnya ke File Locking, Consistency Semantics, dan Proteksi UNIX]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K11: File System Interface (Kisi-Kisi UAS)</b>"]

    Root --> B1["<b>1. Konsep, Operasi & Open-File</b>"]
    Root --> B2["<b>2. Metode Akses</b>"]
    Root --> B3["<b>3. Direktori, Link & Mount</b>"]
    Root --> B4["<b>4. Locking, Semantik & Proteksi</b>"]

    B1 --> B1_1["<b>Atribut & Operasi</b><br/>- Name, ID, Type, Location, Size, Protection<br/>- Create, Open, Read, Write, Seek, Close"]
    B1 --> B1_2["<b>Open-File Table</b><br/>- File pointer (per proses)<br/>- File-open count, disk loc, access rights"]

    B2 --> B2_1["<b>Sequential vs Direct</b><br/>- Sequential: read/write next, rewind<br/>- Direct: lompat ke logical record ke-n"]
    B2 --> B2_2["<b>Indexed Access</b><br/>- Index file (kunci -> record #)<br/>- Cocok pencarian kunci non-numerik"]

    B3 --> B3_1["<b>Struktur Direktori</b><br/>- Tree: grouping penuh tanpa share<br/>- Acyclic-Graph: share file/dir tanpa siklus"]
    B3 --> B3_2["<b>Hard Link & Mounting</b><br/>- Link count cegah dangling pointer<br/>- Mount tempel FS ke mount point"]

    B4 --> B4_1["<b>Locking & Consistency</b><br/>- Shared (read) vs Exclusive (write)<br/>- UFS: langsung terlihat; AFS: saat close()"]
    B4 --> B4_2["<b>Mode Oktal UNIX</b><br/>- r=4, w=2, x=1 untuk Owner-Group-Others<br/>- Dir butuh x untuk melintasi/cd"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sistem Operasi|Halaman Utama Sistem Operasi]]
