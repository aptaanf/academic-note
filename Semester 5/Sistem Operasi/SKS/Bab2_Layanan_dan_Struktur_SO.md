---
title: "Bab 2: Layanan dan Struktur Sistem Operasi (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 2 mengkaji struktur internal sistem operasi dan antarmuka yang disediakannya untuk pengguna dan aplikasi. Titik fokus utama adalah bagaimana sebuah aplikasi meminta layanan perangkat keras yang dilindungi melalui **System Call** dan perbedaannya dengan **API**, bagaimana parameter dikirimkan ke kernel, serta proses kompilasi, penautan dinamis (**DLL**), dan pemuatan ke memori oleh **Loader**. Pada aspek rancangan, bab ini menguji evaluasi mendalam terhadap arsitektur kernel: **Monolitik**, **Layered**, **Mikrokernel**, dan **Loadable Kernel Modules (LKM)**, serta pemisahan prinsipil antara **Kebijakan (*Policy*)** dan **Mekanisme (*Mechanism*)**.

---

## 🔴 1. Layanan Sistem Operasi (Operating System Services)

> [!abstract] Inti (TL;DR)
> Sistem operasi menyediakan lingkungan eksekusi program melalui sekumpulan layanan terpadu. Layanan ini terbagi menjadi dua kelompok besar: layanan untuk kenyamanan dan bantuan pengguna (*User-Oriented*) dan layanan untuk menjamin operasi sistem yang efisien dan aman (*System-Oriented*).

> [!note] 🎯 Yang Diuji
> Mengaitkan skenario kebutuhan komputasi dengan kategori layanan sistem operasi yang bertanggung jawab.

### Dua Kelompok Layanan Sistem Operasi
1. **Layanan untuk Membantu Pengguna (*User-Oriented Services*):**
   - **Eksekusi Program (*Program Execution*):** Memuat program dari disk ke memori utama (RAM), mengalokasikan CPU, dan menjalankan proses hingga selesai atau galat.
   - **Operasi I/O (*I/O Operations*):** Menyediakan antarmuka seragam bagi aplikasi untuk mengakses perangkat I/O (disket, layar, printer) tanpa perlu memahami instruksi kontroler fisik.
   - **Manipulasi Sistem Berkas (*File-System Manipulation*):** Membaca, menulis, membuat, menghapus, mencari direktori, dan mengatur izin akses berkas.
   - **Komunikasi (*Communications*):** Pertukaran data antar-proses yang berjalan pada satu komputer yang sama atau melintasi jaringan (*Shared Memory* atau *Message Passing*).
   - **Deteksi Galat (*Error Detection*):** Menjamin komputasi benar dengan mendeteksi dan menangani galat pada CPU/memori, perangkat I/O (*parity error*, kehabisan kertas), dan program pengguna (*division by zero*, *overflow*).

2. **Layanan untuk Efisiensi Sistem (*System-Oriented Services*):**
   - **Alokasi Sumber Daya (*Resource Allocation*):** Mendistribusikan siklus CPU, memori, saluran I/O, dan ruang penyimpanan secara optimal kepada banyak pengguna atau proses yang berjalan serentak.
   - **Pencatatan / Akuntansi (*Accounting*):** Melacak dan mencatat berapa banyak dan jenis sumber daya apa saja yang digunakan oleh masing-masing pengguna (untuk penagihan biaya atau analisis kapasitas).
   - **Proteksi dan Keamanan (*Protection & Security*):** 
     - *Proteksi:* Memastikan semua akses ke sumber daya sistem dikendalikan secara terkendali di antara proses-proses internal yang berjalan bersamaan.
     - *Keamanan:* Melindungi sistem dari serangan pihak luar (autentikasi pengguna, kata sandi, pertahanan dari akses tak berizin).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Manakah layanan sistem operasi berikut yang tergolong sebagai layanan yang berorientasi pada efisiensi operasi sistem internal?
>    A. Manipulasi sistem berkas  
>    B. Antarmuka baris perintah (CLI)  
>    C. Alokasi sumber daya (*Resource Allocation*)  
>    D. Eksekusi program  
> 2. Isian: Layanan sistem operasi yang melacak durasi pemakaian CPU dan kuota memori pengguna untuk kebutuhan statistik dan penagihan biaya disebut `__________`.
> 3. Pasangkan skenario berikut dengan layanan sistem operasi yang relevan:
>    - (a) Aplikasi basis data membaca catatan dari hard disk tanpa mengetahui sektor fisik disk  
>    - (b) Sistem menolak upaya pengguna B membuka berkas privat milik pengguna A  
>    - Pilihan: (1) Proteksi dan Keamanan; (2) Operasi I/O.
> > [!success]- Jawaban
> > 1. **C** (Alokasi sumber daya berorientasi pada efisiensi sistem internal).
> > 2. **accounting** (atau **pencatatan / akuntansi**)
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#1. Layanan Sistem Operasi (Operating System Services)|baca versi asli]]

---

## 🟢 2. Antarmuka Pengguna Sistem Operasi (CLI, GUI, Touch)

> [!abstract] Inti (TL;DR)
> Antarmuka pengguna adalah pintu interaksi manusia dengan OS: Command-Line Interface (CLI/Shell) yang mengeksekusi perintah teks secara efisien dan fleksibel, Graphical User Interface (GUI) berbasis metafora desktop (jendela, ikon, mouse), serta Touchscreen Interface berbasis gestur fisik pada perangkat bergerak.

Detail lengkap: [[Sistem Operasi#2. Antarmuka Pengguna Sistem Operasi (User Operating-System Interface)|baca versi asli]]

---

## 🔴 3. Panggilan Sistem (System Calls) dan Antarmuka Pemrograman Aplikasi (API)

> [!abstract] Inti (TL;DR)
> *System Call* adalah antarmuka terprogram (*programmatic interface*) yang menjembatani program aplikasi dengan layanan kernel berhak-istimewa. Pemrogram umumnya tidak memanggil system call secara langsung, melainkan melalui perantara **Application Programming Interface (API)** demi portabilitas kode.

> [!note] 🎯 Yang Diuji
> Menjelaskan tujuan system call sebagai mekanisme proteksi, perbedaan mendasar antara System Call dan API, serta contoh standar API (POSIX, Win32, Java).

### Dikotomi Fundamental: System Call vs API

| Dimensi Perbandingan | Panggilan Sistem (*System Call*) | Application Programming Interface (*API*) |
| :--- | :--- | :--- |
| **Definisi** | Instruksi perangkat lunak langsung untuk meminta layanan dari kernel sistem operasi | Sekumpulan fungsi pustaka standar yang disediakan bagi pemrogram aplikasi |
| **Tingkat Abstraksi** | Tingkat rendah (*low-level*), spesifik pada arsitektur kernel tertentu | Tingkat tinggi (*high-level*), abstrak, dan ramah pemrogram |
| **Moda Eksekusi** | Melakukan transisi perangkat keras dari **User Mode ke Kernel Mode** | Berjalan di dalam **User Mode** (sebelum memanggil system call di baliknya) |
| **Portabilitas Kode** | **Tidak Portabel**; berbeda drastis antara Windows, Linux, dan macOS | **Portabel**; kode yang ditulis menggunakan standar API dapat dikompilasi ulang di OS lain |
| **Contoh Nyata** | `sys_read()`, `sys_fork()`, `sys_open()` pada Linux | `read()` pada POSIX (C), `ReadFile()` pada Win32 Windows |

### Tiga Standar API Terpopuler
1. **POSIX API (Portable Operating System Interface):** Standar industri untuk keluarga UNIX, Linux, dan macOS.
2. **Win32 API:** Antarmuka pemrograman untuk keluarga sistem operasi Microsoft Windows.
3. **Java API:** Antarmuka tingkat tinggi yang dikelola oleh Java Virtual Machine (JVM) untuk dijalankan di sembarang OS (*Write Once, Run Anywhere*).

> [!warning] Jebakan & Sering Tertukar
> Pemanggilan fungsi pustaka C standar seperti `printf()` bukanlah sebuah system call murni! `printf()` adalah fungsi API pustaka runtime C yang memformat teks di memori (User Mode), lalu di lapisan terbawahnya memanggil system call `write()` untuk menampilkan teks ke layar via kernel.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa pemrogram aplikasi lebih disarankan menulis program menggunakan API dibandingkan langsung memanggil System Call?
>    A. Karena API berjalan di Kernel Mode sehingga eksekusinya jauh lebih cepat  
>    B. Karena API menyediakan portabilitas dan menyembunyikan kompleksitas biner kernel yang spesifik  
>    C. Karena System Call tidak dapat membaca file dari disk  
>    D. Karena API menonaktifkan mekanisme proteksi mode ganda  
> 2. Isian: Standar API internasional yang digunakan untuk menjamin portabilitas kode aplikasi pada keluarga sistem UNIX dan Linux adalah `__________`.
> 3. Tentukan padanan fungsi API pembacaan berkas pada POSIX dan Windows:
>    - (a) POSIX C API  
>    - (b) Win32 API  
>    - Pilihan: (1) `ReadFile()`; (2) `read()`.
> > [!success]- Jawaban
> > 1. **B** (API memberikan portabilitas kode lintas OS dan kemudahan penulisan).
> > 2. **POSIX**
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#3. Panggilan Sistem (System Calls) dan Antarmuka Pemrograman Aplikasi (API)|baca versi asli]]

---

## 🔴 4. Implementasi Panggilan Sistem dan Transmisi Parameter

> [!abstract] Inti (TL;DR)
> Pemanggilan system call menggunakan **Tabel Panggilan Sistem (*System-Call Table*)** terindeks. Karena program aplikasi berjalan di ruang pengguna (*user space*) dan kernel berada di ruang terlindungi (*kernel space*), diperlukan mekanisme khusus untuk meneruskan parameter data masukan ke kernel.

> [!note] 🎯 Yang Diuji
> Menjelaskan alur pemanggilan via tabel sistem, transisi mode ganda, dan tiga metode transmisi parameter beserta kelebihan/kekurangannya.

```mermaid
sequenceDiagram
    autonumber
    participant App as Program Aplikasi (User Mode)
    participant Lib as Pustaka C (libc)
    participant Trap as Hardware CPU
    participant Table as Tabel System Call (Kernel)
    participant Impl as Implementasi Kernel

    App->>Lib: Panggil API read(fd, buf, n)
    Note over Lib: Siapkan nomor syscall & parameter
    Lib->>Trap: Instruksi Trap / Syscall
    Note over Trap: Mode Bit: 1 -> 0 (User -> Kernel)
    Trap->>Table: Indeks Tabel Nomor Syscall
    Table->>Impl: Eksekusi sys_read()
    Impl-->>Table: Hasil Eksekusi Selesai
    Table-->>Trap: Kembalikan Nilai
    Note over Trap: Mode Bit: 0 -> 1 (Kernel -> User)
    Trap-->>Lib: Lanjut di User Space
    Lib-->>App: Kembalikan Nilai Fungsi read()
```

### Tiga Metode Transmisi Parameter ke Kernel

| Metode Transmisi Parameter | Mekanisme Operasi | Kelebihan | Kekurangan / Batasan |
| :--- | :--- | :--- | :--- |
| **1. Melalui Register CPU (*Passing in Registers*)** | Parameter dimuat langsung ke dalam register prosesor serbaguna (misal: register EAX, EBX, ECX pada x86). | **Sangat cepat**, tidak memerlukan akses tambahan ke memori utama RAM. | **Jumlah parameter sangat terbatas** oleh jumlah register fisik yang tersedia pada CPU. |
| **2. Melalui Blok/Tabel Memori (*Passing via Block/Table*)** | Parameter disimpan dalam satu blok data terstruktur di memori RAM, lalu **alamat blok memori tersebut dikirimkan via satu register**. | **Tidak ada batasan jumlah atau ukuran parameter**; sangat fleksibel. | Sedikit lebih lambat karena kernel harus membaca data dari RAM pengguna. |
| **3. Melalui Tumpukan (*Passing via Stack*)** | Program pengguna mendorong (*push*) parameter ke dalam struktur data *stack* di memori; kernel kemudian menarik (*pop*) parameter tersebut. | Fleksibel dan alami bagi bahasa tingkat tinggi (C). | Membutuhkan operasi push/pop yang memakan siklus memori. |

> [!tip] Kaidah Desain OS (Soal Favorit Ujian)
> Sistem operasi modern seperti Linux dan Solaris menggunakan **pendekatan kombinasi**: menggunakan **Register CPU** jika parameter berjumlah sedikit ($\le 5 - 6$ parameter). Jika parameter lebih banyak, OS beralih menggunakan metode **Blok Memori (Block/Table)**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika sebuah system call membutuhkan pengiriman 15 parameter data berukuran besar ke kernel, metode transmisi parameter manakah yang paling tepat dipilih?
>    A. Menggunakan register CPU saja  
>    B. Menyimpan parameter dalam blok memori lalu mengirim alamat blok via register  
>    C. Menyimpan parameter dalam ROM firmware  
>    D. Menggunakan instruksi I/O port langsung  
> 2. Isian: Komponen internal kernel berupa array penunjuk fungsi yang memetakan nomor unik panggilan sistem ke alamat implementasi fungsinya disebut `__________`.
> 3. Tentukan apakah pernyataan berikut Benar atau Salah:
>    - (a) Metode register CPU adalah metode transmisi parameter yang paling cepat.  
>    - (b) Selama rutin panggilan sistem dieksekusi di dalam kernel, mode bit bernilai 1.  
> > [!success]- Jawaban
> > 1. **B** (Metode blok memori dapat menampung parameter berjumlah sembarang tanpa dibatasi jumlah register fisik CPU).
> > 2. **tabel panggilan sistem** (atau **system-call table**)
> > 3. (a) **Benar**; (b) **Salah** (saat berada di kernel, mode bit bernilai 0).

Detail lengkap: [[Sistem Operasi#4. Implementasi Panggilan Sistem dan Transmisi Parameter|baca versi asli]]

---

## 🔴 5. Taksonomi Jenis-Jenis Panggilan Sistem

> [!abstract] Inti (TL;DR)
> Panggilan sistem diklasifikasikan ke dalam 6 kategori fungsional utama untuk mencakup seluruh siklus hidup proses, manipulasi data, interaksi perangkat, pemeliharaan status, komunikasi, dan penegakan hak akses.

> [!note] 🎯 Yang Diuji
> Mengelompokkan fungsi-fungsi system call ke dalam 6 kategori utama dan membedakan padanan fungsi antara POSIX (UNIX/Linux) dan Win32 (Windows).

### Enam Kategori Fungsional Panggilan Sistem

| Kategori Fungsional | Deskripsi Fungsi Pokok | Contoh POSIX (UNIX/Linux) | Contoh Win32 (Windows) |
| :--- | :--- | :--- | :--- |
| **1. Pengendalian Proses (*Process Control*)** | Membuat, menghentikan, memuat, dan menunggu proses; alokasi memori | `fork()`, `exit()`, `wait()`, `execve()` | `CreateProcess()`, `ExitProcess()`, `WaitForSingleObject()` |
| **2. Manipulasi Berkas (*File Management*)** | Membuat, menghapus, membuka, menutup, membaca, dan menulis berkas | `open()`, `read()`, `write()`, `close()` | `CreateFile()`, `ReadFile()`, `WriteFile()`, `CloseHandle()` |
| **3. Manipulasi Perangkat (*Device Management*)** | Meminta, melepaskan, membaca, menulis, dan mengatur atribut perangkat I/O | `ioctl()`, `read()`, `write()` | `SetConsoleMode()`, `ReadConsole()`, `WriteConsole()` |
| **4. Pemeliharaan Informasi (*Information Maintenance*)** | Mengambil atau menyetel waktu, tanggal, data sistem, dan atribut proses | `getpid()`, `alarm()`, `sleep()`, `time()` | `GetCurrentProcessId()`, `SetTimer()`, `GetSystemTime()` |
| **5. Komunikasi (*Communications*)** | Membuat koneksi, mengirim/menerima pesan (*message passing*), memetakan memori bersama (*shared memory*) | `pipe()`, `shmget()`, `mmap()` | `CreatePipe()`, `CreateFileMapping()`, `MapViewOfFile()` |
| **6. Proteksi (*Protection*)** | Mengontrol dan menetapkan izin akses terhadap sumber daya sistem | `chmod()`, `chown()`, `umask()` | `SetFileSecurity()`, `InitializeSecurityDescriptor()` |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Panggilan sistem `fork()` pada lingkungan UNIX tergolong ke dalam kategori:
>    A. File Management  
>    B. Process Control  
>    C. Device Management  
>    D. Information Maintenance  
> 2. Isian: Pasangan fungsi pembuat proses baru pada Windows yang setara dengan pemanggilan fungsi `fork()` diikuti `exec()` pada UNIX adalah `__________`.
> 3. Pasangkan system call POSIX berikut dengan kategorinya:
>    - (a) `chmod()`  
>    - (b) `pipe()`  
>    - Pilihan: (1) Komunikasi; (2) Proteksi.
> > [!success]- Jawaban
> > 1. **B** (Pengendalian proses).
> > 2. **CreateProcess()**
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#5. Taksonomi Jenis-Jenis Panggilan Sistem (Types of System Calls)|baca versi asli]]

---

## 🟢 6. Program Sistem dan Layanan Latar Belakang (Daemons)

> [!abstract] Inti (TL;DR)
> Program sistem menyediakan lingkungan yang nyaman untuk pengembangan dan eksekusi program (manipulasi berkas, status sistem, modifikasi berkas, dukungan bahasa pemrograman, pemuatan program, dan utilitas komunikasi). Layanan latar belakang (*background services*, disebut **daemons** di UNIX atau **services** di Windows) berjalan terus-menerus sejak waktu boot untuk melayani tugas-tugas sistem (misal: penjadwal cron, server web httpd, server sshd).

Detail lengkap: [[Sistem Operasi#6. Program Sistem dan Layanan Latar Belakang (System Programs & Services)|baca versi asli]]

---

## 🔴 7. Mekanisme Kompilasi, Penghubung (Linker), dan Pemuat (Loader)

> [!abstract] Inti (TL;DR)
> Program komputer bertransformasi melalui tahapan: Kode Sumber $\to$ Kompiler $\to$ Berkas Objek Relokatabel $\to$ Linker $\to$ Berkas Biner Terformat $\to$ Loader $\to$ Citra Proses di Memori RAM. Pemuatan pustaka dapat dilakukan secara statis (*Static Linking*) atau dinamis (*Dynamic Linking / DLL*).

> [!note] 🎯 Yang Diuji
> Menjelaskan peran loader dalam menempatkan biner ke memori fisik, serta mengevaluasi trade-off antara Static Linking dan Dynamic Linking (DLL).

### Alur Transformasi Kode Sumber ke Memori
1. **Kompiler (*Compiler*):** Menerjemahkan kode sumber (.c, .cpp) menjadi berkas objek relokatabel (.o, .obj). Alamat memori di dalamnya masih berupa alamat relatif berbasis nol (*relocatable addresses*).
2. **Penghubung (*Linker*):** Menggabungkan beberapa berkas objek relokatabel beserta pustaka standar menjadi satu berkas biner tereksekusi utuh (*executable binary*, misal format ELF di Linux atau PE di Windows).
3. **Pemuat (*Loader*):** 
   - Membaca berkas biner dari disk, mengalokasikan ruang memori di RAM.
   - Melakukan **relokasi alamat** (mengikat alamat logika ke alamat fisik riil).
   - Menginisialisasi register CPU dan *Program Counter* untuk memulai eksekusi.

### Komparasi Kritis: Static Linking vs Dynamic Linking (DLL)

| Aspek Komparasi | Penautan Statis (*Static Linking*) | Penautan Dinamis (*Dynamic Linking / DLL / .so*) |
| :--- | :--- | :--- |
| **Waktu Penggabungan Pustaka** | Saat waktu kompilasi / linking (*compile/link time*) | Ditunda hingga program dijalankan (*run time*) |
| **Ukuran Berkas Biner di Disk** | **Besar**, karena seluruh kode pustaka disalin langsung ke dalam setiap berkas executable | **Kecil**, karena biner hanya memuat penunjuk rujukan stub (*pointer*) |
| **Pemakaian Memori Utama RAM** | **Boros**; jika 10 program menggunakan pustaka C yang sama, ada 10 salinan kode pustaka di RAM | **Sangat Hemat**; satu salinan kode pustaka di RAM dibagi bersama (*shared*) oleh semua proses |
| **Kemudahan Pembaruan (*Update*)** | **Sulit**; jika ada perbaikan bug pada pustaka, seluruh program harus dikompilasi ulang | **Sangat Mudah**; cukup mengganti berkas DLL baru, semua program otomatis memakai versi terbaru |
| **Ketergantungan Eksternal** | Mandiri (*self-contained*), bebas risiko kehilangan file dependensi di komputer target | Rentan terhadap masalah dependensi (*DLL Hell* jika versi pustaka tidak kompatibel) |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Keuntungan utama dari penggunaan *Dynamically Linked Libraries* (DLL) dibandingkan *Static Linking* adalah:
>    A. DLL tidak memerlukan peran loader saat dieksekusi di RAM  
>    B. Menghemat ruang memori utama karena kode pustaka dapat dibagi bersama oleh banyak proses  
>    C. DLL berjalan langsung di kernel mode tanpa perlu system call  
>    D. Menjamin program tidak akan pernah mengalami crash akibat dependensi  
> 2. Isian: Komponen sistem operasi yang bertugas memuat berkas biner berekstensi executable dari media disk ke dalam memori utama dan menyiapkan status eksekusinya disebut `__________`.
> 3. Tentukan apakah skenario berikut paling tepat menggunakan Static Linking atau Dynamic Linking:
>    - (a) Aplikasi sistem tertanam (*embedded system*) kritis medis yang harus mandiri dan tidak boleh terpengaruh perubahan file sistem luar.  
>    - (b) Sistem operasi modern desktop yang menjalankan ratusan aplikasi dengan antarmuka grafis yang sama.  
>    - Pilihan: (1) Dynamic Linking; (2) Static Linking.
> > [!success]- Jawaban
> > 1. **B** (Menghemat konsumsi RAM via shared library code).
> > 2. **loader**
> > 3. (a) $\to$ (2) Static Linking; (b) $\to$ (1) Dynamic Linking.

Detail lengkap: [[Sistem Operasi#7. Mekanisme Kompilasi, Penghubung (Linker), dan Pemuat (Loader)|baca versi asli]]

---

## 🟢 8. Portabilitas Perangkat Lunak dan Application Binary Interface (ABI)

> [!abstract] Inti (TL;DR)
> API mendefinisikan portabilitas kode sumber pada tingkat bahasa pemrograman (kode sumber yang sama dapat dikompilasi ulang di OS lain yang mendukung API tersebut). Sebaliknya, **Application Binary Interface (ABI)** mendefinisikan antarmuka tingkat rendah biner pada arsitektur tertentu (tata letak register, ukuran tipe data, format berkas biner ELF/PE). Program yang terkompilasi hanya dapat berjalan langsung tanpa kompilasi ulang pada sistem yang memiliki ABI identik.

Detail lengkap: [[Sistem Operasi#8. Portabilitas Perangkat Lunak dan Application Binary Interface (ABI)|baca versi asli]]

---

## 🔴 9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi

> [!abstract] Inti (TL;DR)
> Perancangan sistem operasi berpegang pada pemisahan mendasar antara **Kebijakan (*Policy*)** dan **Mekanisme (*Mechanism*)**. Struktur kernel berevolusi dari arsitektur **Monolitik** (semua layanan dalam satu ruang memori kernel), **Layered** (bertingkat), **Mikrokernel** (layanan non-esensial dipindahkan ke ruang pengguna), hingga **Loadable Kernel Modules (LKM)** yang modular dan fleksibel.

> [!note] 🎯 Yang Diuji
> Membedakan Policy vs Mechanism; mengevaluasi kelebihan, kelemahan, dan karakteristik arsitektur Monolitik, Layered, Mikrokernel, dan LKM.

### Prinsip Pemisahan: Kebijakan (*Policy*) vs Mekanisme (*Mechanism*)
- **Mekanisme (*Mechanism*):** Menentukan **BAGAIMANA CARA (*HOW*)** melakukan suatu tindakan.
  - Sifat: Cenderung tetap dan stabil dalam jangka panjang.
  - Contoh: Struktur perangkat keras timer yang dapat menginterupsi CPU setelah selang waktu tertentu.
- **Kebijakan (*Policy*):** Menentukan **APA YANG HARUS DILAKUKAN (*WHAT*)** pada situasi tertentu.
  - Sifat: Dinamis, fleksibel, dan dapat diubah sesuai kebutuhan beban kerja pengguna.
  - Contoh: Menentukan berapa milidetik kuantum waktu yang dialokasikan untuk proses interaktif vs proses komputasi batch.
- **Pentingnya Pemisahan:** Memungkinkan perubahan kebijakan penjadwalan atau alokasi sumber daya secara fleksibel **tanpa perlu menulis ulang atau merombak mekanisme perangkat keras kernel dasar**!

---

### Tabel Evaluasi Komparatif Arsitektur Kernel Sistem Operasi

| Model Arsitektur Kernel | Prinsip Desain | Kelebihan Utama | Kelemahan Utama | Contoh Sistem |
| :--- | :--- | :--- | :--- | :--- |
| **Monolitik (*Monolithic*)** | Seluruh layanan OS (scheduler, berkas, memori, driver) dikompilasi bersama dalam **satu ruang alamat kernel (*single address space*)**. | **Kinerja sangat cepat (*raw performance*)** karena komunikasi antar-komponen dilakukan via pemanggilan fungsi internal langsung tanpa overhead context switch. | **Tidak andal dan sulit dipelihara**; jika satu driver bermasalah, seluruh kernel bisa mengalami crash (*kernel panic / BSOD*). | Original UNIX, MS-DOS, Linux tradisional |
| **Pendekatan Berlapis (*Layered Approach*)** | Sistem dibagi menjadi $N$ lapisan hierarkis. Lapisan terbawah (Lapisan 0) adalah hardware; lapisan teratas (Lapisan $N$) adalah user interface. | **Sangat modular dan mudah didebug**; tiap lapisan hanya berinteraksi dengan lapisan tepat di bawahnya. | **Kinerja lambat** akibat overhead transit data melintasi banyak lapisan; sulit mendefinisikan batasan lapisan secara presisi. | THE Operating System, Venus |
| **Mikrokernel (*Microkernel*)** | Memindahkan sebanyak mungkin komponen dari kernel ke **ruang pengguna (*user space*)**. Kernel hanya menyisakan fungsi minimal mutlak: manajemen memori dasar, manajemen proses/thread primitif, dan fasilitas komunikasi (**IPC**). | **Sangat andal (*robust*), aman, dan mudah diperluas**; jika modul sistem berkas crash di user space, kernel utama tetap beroperasi normal. | **Penurunan performa (*performance penalty*)** akibat tingginya overhead pertukaran pesan via IPC dan bolak-balik context switch antara User dan Kernel Mode. | Mach, QNX (Real-Time OS), Minix |
| **Modul Terpemuat (*Loadable Kernel Modules / LKM*)** | Kernel monolitik inti yang fleksibel di mana modul-modul tambahan (device driver, file system) dapat **dimuat dan dilepas ke memori secara dinamis saat sistem berjalan (*run-time*)** tanpa perlu kompilasi ulang atau reboot. | **Gabungan terbaik**: performa secepat monolitik (berjalan di ruang kernel) dengan fleksibilitas modularitas mirip mikrokernel. | Modul yang rusak tetap dapat merusak ruang memori kernel jika tidak diverifikasi dengan baik. | Linux modern, Solaris, macOS |

```mermaid
flowchart TD
    subgraph Mono[Kernel Monolitik]
        App1[Aplikasi Pengguna]
        subgraph KM1[Kernel Space]
            SC1[System Call]
            VFS1[File System]
            IPC1[IPC]
            CPU1[CPU Scheduler]
            DD1[Device Drivers]
        end
        App1 --> SC1
    end
    subgraph Micro[Arsitektur Mikrokernel]
        App2[Aplikasi Pengguna]
        FS2[File Server (User Space)]
        DD2[Device Driver (User Space)]
        subgraph KM2[Mikrokernel Space Minimal]
            IPC2[IPC Messaging]
            Mem2[Virtual Memory]
            Proc2[Low-Level Scheduling]
        end
        App2 -->|Pesan IPC| KM2
        KM2 -->|Teruskan Pesan| FS2
    end
```

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah sistem operasi dirancang untuk wahana antariksa otonom yang mutlak tidak boleh mengalami crash total meskipun modul driver kamera mengalami kegagalan fungsi. Arsitektur kernel yang paling ideal dipilih adalah:
>    A. Struktur monolitik murni  
>    B. Arsitektur mikrokernel  
>    C. Arsitektur MS-DOS sederhana  
>    D. Single-tasking loader  
> 2. Isian: Pemisahan prinsip dalam perancangan OS antara "apa yang harus dilakukan" dan "bagaimana cara melakukannya" dikenal sebagai pemisahan antara `__________` dan `__________`.
> 3. Pasangkan arsitektur kernel dengan karakteristiknya:
>    - (a) Monolitik  
>    - (b) Mikrokernel  
>    - (c) Loadable Kernel Modules (LKM)  
>    - Pilihan: (1) Layanan non-esensial dijalankan di user space dan berkomunikasi via IPC; (2) Seluruh layanan berada dalam satu ruang alamat kernel untuk performa maksimal; (3) Komponen dapat disisipkan ke kernel saat runtime tanpa reboot.
> > [!success]- Jawaban
> > 1. **B** (Mikrokernel mengisolasi driver di user space sehingga kegagalan driver tidak menjatuhkan kernel utama).
> > 2. **kebijakan (*policy*)** dan **mekanisme (*mechanism*)**
> > 3. (a) $\to$ (2); (b) $\to$ (1); (c) $\to$ (3).

Detail lengkap: [[Sistem Operasi#9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi|baca versi asli]]

---

## 🟡 10. Mekanisme Booting Sistem Komputer

> [!abstract] Inti (TL;DR)
> *Booting* adalah proses inisialisasi perangkat keras hingga sistem operasi siap digunakan: Firmware (BIOS/UEFI) menjalankan POST $\to$ membaca Master Boot Record (MBR) atau EFI System Partition $\to$ mengeksekusi Bootloader (misal: GRUB) $\to$ memuat kernel OS ke RAM $\to$ kernel menginisialisasi hardware dan meluncurkan proses induk pertama (PID 1: `systemd` atau `init`).

> [!note] 🎯 Yang Diuji
> Menjelaskan urutan langkah booting dan peran bootloader dalam memuat sistem operasi.

- **BIOS vs UEFI:**
  - **BIOS (*Basic Input/Output System*):** Sistem warisan lama, membaca kode bootloader 512 byte pertama pada sektor MBR (*Master Boot Record*).
  - **UEFI (*Unified Extensible Firmware Interface*):** Standar modern 64-bit yang lebih cepat, mendukung disk $> 2\text{ TB}$ dengan partisi GPT (*GUID Partition Table*), serta mendukung fitur keamanan *Secure Boot*.
- **Bootloader (misal: GRUB - Grand Unified Bootloader):**
  - Perangkat lunak perantara yang memungkinkan pemilihan beberapa sistem operasi (*dual-boot*) atau konfigurasi kernel yang berbeda.
  - Bertugas mendekompresi citra kernel (*vmlinuz*) dan *initramfs*, lalu menyerahkan kendali CPU seutuhnya ke titik awal eksekusi kernel.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Proses pertama yang diluncurkan oleh kernel Linux di ruang pengguna (User Space) dengan ID proses bernilai 1 adalah:
>    A. GRUB  
>    B. BIOS  
>    C. systemd (atau init)  
>    D. bash shell  
> > [!success]- Jawaban
> > 1. **C** (`systemd` atau `init`, merupakan nenek moyang dari seluruh proses pengguna).

Detail lengkap: [[Sistem Operasi#10. Pembangunan, Booting, Debugging, dan Tuning Performa Sistem Operasi|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Parameter Passing System Call)
> Mengapa sistem operasi modern tidak menggunakan register CPU untuk seluruh transmisi parameter system call?
> A. Karena register CPU tidak dapat diakses di Kernel Mode  
> B. Karena jumlah register fisik pada arsitektur CPU sangat terbatas  
> C. Karena register memori bersifat non-volatile  
> D. Karena register hanya dapat menyimpan alamat memori, bukan nilai angka  
> > [!success]- Jawaban
> > **B**. Jumlah register fisik CPU terbatas ($< 16 - 32$ register), sehingga parameter yang berjumlah banyak atau berukuran besar harus dialihkan menggunakan blok memori atau stack.

> [!question]- Soal 2 (Pilihan Ganda - Evaluasi Arsitektur Kernel)
> Sebuah tim pengembang ingin membuat sistem operasi dengan performa pemrosesan grafis dan komputasi jaringan secepat mungkin tanpa memedulikan risiko overhead pesan IPC. Pilihan arsitektur kernel yang paling tepat adalah:
> A. Arsitektur Mikrokernel murni  
> B. Arsitektur Layered dengan 50 lapisan terisolasi  
> C. Arsitektur Kernel Monolitik  
> D. Emulasi perangkat lunak berbasis Java  
> > [!success]- Jawaban
> > **C**. Kernel Monolitik menempatkan seluruh komponen dalam satu ruang alamat memori tunggal, menghasilkan kecepatan eksekusi tertinggi tanpa beban context switch IPC.

> [!question]- Soal 3 (Isian Singkat - Policy vs Mechanism)
> Pada perancangan sistem operasi, aturan yang menentukan "berapa kuantum waktu yang diberikan kepada setiap proses" digolongkan sebagai `__________`, sedangkan perangkat timer hardware yang menghentikan proses digolongkan sebagai `__________`.
> > [!success]- Jawaban
> > **kebijakan (*policy*)** dan **mekanisme (*mechanism*)**

> [!question]- Soal 4 (Urutan Alur - Siklus Kompilasi dan Eksekusi)
> Urutkan tahapan transformasi sebuah berkas program C hingga berjalan di memori:
> (1) Berkas executable biner dibaca oleh Loader dan diletakkan di RAM  
> (2) Linker menggabungkan berkas objek dengan pustaka sistem  
> (3) Kompiler menerjemahkan kode sumber menjadi berkas objek relokatabel  
> (4) CPU mengeksekusi instruksi pertama program di RAM  
> > [!success]- Jawaban
> > Urutan yang benar: **(3) $\to$ (2) $\to$ (1) $\to$ (4)**.

> [!question]- Soal 5 (Pasangkan - System Call Categories)
> Pasangkan panggilan sistem berikut dengan kelompok kategorinya yang tepat:
> - (a) `read()` dan `write()`  
> - (b) `CreateProcess()` dan `exit()`  
> - (c) `shmget()` dan `pipe()`  
> - Pilihan: (1) Communication; (2) Process Control; (3) File Management.
> > [!success]- Jawaban
> > (a) $\to$ **(3) File Management**; (b) $\to$ **(2) Process Control**; (c) $\to$ **(1) Communication**.

---

## 🧠 10 Hal Wajib Hafal

1. System Call adalah satu-satunya gerbang masuk terprogram bagi aplikasi pengguna untuk meminta layanan kernel berhak-istimewa.
2. Pemrogram mengakses layanan sistem melalui API (seperti POSIX, Win32, Java) demi portabilitas kode lintas platform.
3. Transmisi parameter system call dilakukan melalui 3 cara: Register CPU (tercepat tapi terbatas), Blok Memori (fleksibel tanpa batas), atau Tumpukan (*Stack*).
4. Enam taksonomi system call adalah Pengendalian Proses, Manipulasi Berkas, Manipulasi Perangkat, Pemeliharaan Informasi, Komunikasi, dan Proteksi.
5. Loader bertanggung jawab memuat berkas biner dari disk ke RAM dan merealokasikan alamat memori fisik untuk dieksekusi CPU.
6. Pustaka Tertaut Dinamis (*Dynamic Linking / DLL*) menghemat konsumsi RAM secara masif karena satu salinan kode pustaka dapat dibagi bersama oleh banyak proses.
7. Prinsip perancangan OS memisahkan Mekanisme (*Mechanism*: bagaimana cara melakukannya) dari Kebijakan (*Policy*: apa yang harus dilakukan).
8. Arsitektur Monolitik menawarkan performa eksekusi tercepat karena seluruh subsistem berada dalam satu ruang alamat kernel tunggal.
9. Arsitektur Mikrokernel meningkatkan keandalan dan keamanan dengan memindahkan layanan non-esensial ke ruang pengguna (*user space*), namun membayar penalti performa pada IPC.
10. Modul Kernel Terpemuat (*Loadable Kernel Modules / LKM*) memadukan keunggulan performa monolitik dengan fleksibilitas modularitas dinamis saat runtime tanpa perlu reboot.
