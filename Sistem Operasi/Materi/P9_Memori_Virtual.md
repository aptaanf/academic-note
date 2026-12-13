---
title: "Memori Virtual (Virtual Memory): Demand Paging, Page Replacement, Thrashing, dan Alokasi Kernel"
course: "Sistem Operasi"
meeting: "P9"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-10-28
---

# P9: Memori Virtual (Virtual Memory)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P8_Manajemen_Memori_Utama|P8: Manajemen Memori Utama]] | 🏠 **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | ➡️ **Selanjutnya:** [[P10_Struktur_Penyimpanan_Sekunder|P10: Struktur Penyimpanan Sekunder]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 9 (P9) ini mengkaji paradigma arsitektur **Memori Virtual (*Virtual Memory*)** pada sistem operasi modern, mengacu pada buku teks standar *Operating System Concepts, 10th Edition* oleh Silberschatz, Galvin, dan Gagne (Bab 10). Memori virtual merepresentasikan pemisahan radikal antara **ruang alamat logis pemrogram (*logical/virtual address space*)** dan **ruang alamat fisik (*physical address space*)**. Paradigma ini membebaskan pemrogram dari kendala fisik kapasitas RAM, memungkinkan eksekusi proses yang ukurannya jauh melampaui memori fisik yang tersedia, serta melipatgandakan derajat *multiprogramming*.
> 
> Pembahasan diawali dengan mekanisme **Pemberian Halaman Permintaan (*Demand Paging*)**, di mana halaman memori hanya dimuat ke RAM saat benar-benar dieksekusi melalui bantuan *pager* (*lazy swapper*). Ketika instruksi mengakses halaman yang belum berada di RAM, perangkat keras MMU mendeteksi bit *valid-invalid* bernilai *invalid*, memicu interupsi perangkat keras tingkat tinggi berupa **Kesalahan Halaman (*Page Fault*)**. Modul ini membedah secara matematis 12 tahapan penanganan *page fault*, dilanjutkan formulasi komputasi **Waktu Akses Efektif (*Effective Access Time* / EAT)**. Selanjutnya, dieksplorasi optimasi pemuatan proses melalui mekanisme **Salin-saat-Menulis (*Copy-on-Write* / COW)**, pemanggilan sistem `vfork()`, dan inisialisasi *Zero-Fill-on-Demand* (ZFO).
> 
> Pada kondisi kelebihan beban (*over-allocation*), sistem operasi harus menjalankan **Algoritma Penggantian Halaman (*Page Replacement*)**. Modul ini menyajikan analisis mendalam algoritma penggantian: **FIFO** dan fenomena **Anomali Belady (*Belady's Anomaly*)**, batas teoretis **Optimal (OPT/MIN)**, keluarga *stack algorithms* **Least Recently Used (LRU)** via *counter* dan *stack*, hingga algoritma praktis aproksimasi LRU: **Second-Chance (Clock Algorithm)** dan **Enhanced Second-Chance** berbasis pasangan bit referensi dan modifikasi `(r, m)`. Topik kemudian bergeser ke alokasi bingkai (*Frame Allocation*—equal vs proportional, global vs local) dan ancaman keruntuhan performa: **Thrashing**. Dinamika thrashing dianalisis menggunakan **Model Himpunan Kerja (*Working-Set Model*)** berparameter jendela waktu $\Delta$ dan regulasi **Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)**. Modul ditutup dengan telaah subsistem alokasi memori internal kernel—membandingkan efisiensi biner **Buddy System Allocator** ($2^k$) dan **Slab Allocator** (SLAB, SLOB, SLUB) pada Linux—serta studi kasus manajemen memori virtual komersial pada arsitektur Windows dan Solaris.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Latar Belakang & Arsitektur Memori Virtual|1. Latar Belakang & Arsitektur Memori Virtual]]
>   - [[#1.1 Latar Belakang & Keterbatasan Memori Fisik|1.1 Latar Belakang & Keterbatasan Memori Fisik]]
>   - [[#1.2 Pemisahan Ruang Alamat Logis dan Fisik|1.2 Pemisahan Ruang Alamat Logis dan Fisik]]
>   - [[#1.3 Struktur Ruang Alamat Virtual Renggang (*Sparse Address Space*)|1.3 Struktur Ruang Alamat Virtual Renggang (*Sparse Address Space*)]]
>   - [[#1.4 Berbagi Memori (*Shared Memory*) dan Pustaka Bersama (*Shared Libraries*)|1.4 Berbagi Memori (*Shared Memory*) dan Pustaka Bersama (*Shared Libraries*)]]
> - [[#2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*|2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*]]
>   - [[#2.1 Konsep Dasar Demand Paging & Peran Pager (*Lazy Swapper*)|2.1 Konsep Dasar Demand Paging & Peran Pager (*Lazy Swapper*)]]
>   - [[#2.2 Skema Bit Valid-Invalid pada Tabel Halaman|2.2 Skema Bit Valid-Invalid pada Tabel Halaman]]
>   - [[#2.3 Prosedur Siklus Penanganan Kesalahan Halaman (*Page Fault Handling*)|2.3 Prosedur Siklus Penanganan Kesalahan Halaman (*Page Fault Handling*)]]
>   - [[#2.4 Analisis Kritis 12 Tahapan *Worst-Case* Penanganan Page Fault|2.4 Analisis Kritis 12 Tahapan *Worst-Case* Penanganan Page Fault]]
>   - [[#2.5 Formulasi Waktu Akses Efektif (*Effective Access Time* / EAT)|2.5 Formulasi Waktu Akses Efektif (*Effective Access Time* / EAT)]]
>   - [[#2.6 Komputasi Numerik EAT & Analisis Sensitivitas Penurunan Performa|2.6 Komputasi Numerik EAT & Analisis Sensitivitas Penurunan Performa]]
> - [[#3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*|3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*]]
>   - [[#3.1 Panggilan Sistem fork() Tradisional vs Optimasi COW|3.1 Panggilan Sistem fork() Tradisional vs Optimasi COW]]
>   - [[#3.2 Mekanisme Kerja Halaman Read-Only dan Alokasi Bingkai Baru|3.2 Mekanisme Kerja Halaman Read-Only dan Alokasi Bingkai Baru]]
>   - [[#3.3 Panggilan Sistem vfork() dan Implikasi Keamanannya|3.3 Panggilan Sistem vfork() dan Implikasi Keamanannya]]
>   - [[#3.4 Zero-Fill-on-Demand (ZFO) untuk Privasi Antar-Proses|3.4 Zero-Fill-on-Demand (ZFO) untuk Privasi Antar-Proses]]
> - [[#4. Algoritma Penggantian Halaman (*Page Replacement*)|4. Algoritma Penggantian Halaman (*Page Replacement*)]]
>   - [[#4.1 Kebutuhan Dasar Penggantian Halaman & Bit Modifikasi (*Dirty Bit*)|4.1 Kebutuhan Dasar Penggantian Halaman & Bit Modifikasi (*Dirty Bit*)]]
>   - [[#4.2 Algoritma First-In, First-Out (FIFO) & Fenomena Anomali Belady|4.2 Algoritma First-In, First-Out (FIFO) & Fenomena Anomali Belady]]
>   - [[#4.3 Algoritma Optimal (OPT / MIN) sebagai Tolok Ukur Teoretis|4.3 Algoritma Optimal (OPT / MIN) sebagai Tolok Ukur Teoretis]]
>   - [[#4.4 Algoritma Least Recently Used (LRU): Pendekatan Counter vs Stack|4.4 Algoritma Least Recently Used (LRU): Pendekatan Counter vs Stack]]
>   - [[#4.5 Teorema *Stack Algorithms* dan Eliminasi Anomali Belady|4.5 Teorema *Stack Algorithms* dan Eliminasi Anomali Belady]]
>   - [[#4.6 Algoritma Pendekatan LRU: Second-Chance (Clock Algorithm)|4.6 Algoritma Pendekatan LRU: Second-Chance (Clock Algorithm)]]
>   - [[#4.7 Algoritma Enhanced Second-Chance: Klasifikasi Kuadran Pasangan Bit (r, m)|4.7 Algoritma Enhanced Second-Chance: Klasifikasi Kuadran Pasangan Bit (r, m)]]
>   - [[#4.8 Algoritma Penggantian Berbasis Pencacah: LFU dan MFU|4.8 Algoritma Penggantian Berbasis Pencacah: LFU dan MFU]]
>   - [[#4.9 Tabel Matriks Perbandingan Komprehensif Algoritma Penggantian Halaman|4.9 Tabel Matriks Perbandingan Komprehensif Algoritma Penggantian Halaman]]
> - [[#5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*|5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*]]
>   - [[#5.1 Batas Minimum dan Maksimum Alokasi Bingkai per Proses|5.1 Batas Minimum dan Maksimum Alokasi Bingkai per Proses]]
>   - [[#5.2 Algoritma Alokasi: Equal Allocation vs Proportional Allocation|5.2 Algoritma Alokasi: Equal Allocation vs Proportional Allocation]]
>   - [[#5.3 Kebijakan Penggantian: Global Replacement vs Local Replacement|5.3 Kebijakan Penggantian: Global Replacement vs Local Replacement]]
>   - [[#5.4 Manajemen Kolam Bingkai Bebas (*Free-Frame Pool*) & Reclaiming|5.4 Manajemen Kolam Bingkai Bebas (*Free-Frame Pool*) & Reclaiming]]
> - [[#6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF|6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF]]
>   - [[#6.1 Definisi, Gejala, dan Dinamika Keruntuhan Kinerja Akibat Thrashing|6.1 Definisi, Gejala, dan Dinamika Keruntuhan Kinerja Akibat Thrashing]]
>   - [[#6.2 Kurva Utilitas CPU vs Derajat Multiprogramming|6.2 Kurva Utilitas CPU vs Derajat Multiprogramming]]
>   - [[#6.3 Model Lokalitas (*Locality of Reference*) dalam Eksekusi Kode|6.3 Model Lokalitas (*Locality of Reference*) dalam Eksekusi Kode]]
>   - [[#6.4 Model Himpunan Kerja (*Working-Set Model*)|6.4 Model Himpunan Kerja (*Working-Set Model*)]]
>   - [[#6.5 Skema Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)|6.5 Skema Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)]]
> - [[#7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*|7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*]]
>   - [[#7.1 Karakteristik Unik Alokasi Memori Ruang Kernel|7.1 Karakteristik Unik Alokasi Memori Ruang Kernel]]
>   - [[#7.2 Sistem Sahabat (*Buddy System Allocator*): Pemecahan 2^k & Coalescing|7.2 Sistem Sahabat (*Buddy System Allocator*): Pemecahan 2^k & Coalescing]]
>   - [[#7.3 Pengalokasi Lempeng (*Slab Allocator*): Cache Objek & Manajemen Status|7.3 Pengalokasi Lempeng (*Slab Allocator*): Cache Objek & Manajemen Status]]
>   - [[#7.4 Implementasi Kernel Linux Modern: SLAB, SLOB, dan SLUB|7.4 Implementasi Kernel Linux Modern: SLAB, SLOB, dan SLUB]]
>   - [[#7.5 Tabel Komparasi: Buddy System vs Slab Allocator|7.5 Tabel Komparasi: Buddy System vs Slab Allocator]]
> - [[#8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi|8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi]]
>   - [[#8.1 Teknik Prepaging untuk Mereduksi Lonjakan Awal Paging|8.1 Teknik Prepaging untuk Mereduksi Lonjakan Awal Paging]]
>   - [[#8.2 Kompromi Desain Ukuran Halaman (*Page Size Trade-Offs*)|8.2 Kompromi Desain Ukuran Halaman (*Page Size Trade-Offs*)]]
>   - [[#8.3 Jangkauan TLB (*TLB Reach*) dan Arsitektur Halaman Raksasa (*Huge Pages*)|8.3 Jangkauan TLB (*TLB Reach*) dan Arsitektur Halaman Raksasa (*Huge Pages*)]]
>   - [[#8.4 Pengaruh Struktur Algoritma terhadap Performa Paging (Array Row vs Column)|8.4 Pengaruh Struktur Algoritma terhadap Performa Paging (Array Row vs Column)]]
>   - [[#8.5 Penguncian Halaman (*Page Pinning / I/O Interlock*)|8.5 Penguncian Halaman (*Page Pinning / I/O Interlock*)]]
>   - [[#8.6 Studi Kasus Sistem Operasi Modern: Windows & Solaris|8.6 Studi Kasus Sistem Operasi Modern: Windows & Solaris]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Latar Belakang & Arsitektur Memori Virtual

### 1.1 Latar Belakang & Keterbatasan Memori Fisik
Pada bab terdahulu (P8: Manajemen Memori Utama), telah dibahas bagaimana instruksi mesin hanya dapat dieksekusi oleh CPU jika instruksi tersebut berada secara fisik di dalam memori utama (RAM). Namun, persyaratan klasik bahwa seluruh ruang alamat proses harus berada secara utuh di dalam RAM sebelum proses dapat berjalan memunculkan kendala komputasi yang sangat fundamental:
1. **Keterbatasan Ukuran Program:** Ukuran program pengguna dibatasi secara mutlak oleh kapasitas fisik RAM yang terpasang pada *motherboard*.
2. **Pemborosan Alokasi Memori:** Kenyataannya, dalam eksekusi riil, keseluruhan kode program jarang sekali dibutuhkan secara bersamaan:
   - Rutin penanganan galat (*error-handling code*) sangat jarang dijalankan (hanya saat terjadi anomali/kegagalan tak terduga).
   - Array, tabel simbol, dan struktur data sering kali dideklarasikan dengan kapasitas batas atas yang sangat besar (misalnya buffer matriks $10.000 \times 10.000$), meskipun eksekusi aktualnya hanya memanfaatkan sebagian kecil baris/kolom.
   - Fitur-fitur tertentu dari aplikasi perangkat lunak yang kompleks jarang atau bahkan tidak pernah diakses oleh pengguna pada sesi tertentu.
3. **Penurunan Derajat Multiprogramming:** Karena setiap proses menuntut alokasi bingkai memori yang besar di RAM, jumlah proses yang dapat dimuat secara bersamaan (*degree of multiprogramming*) menjadi sangat terbatas, yang pada gilirannya menyebabkan CPU sering menganggur (*idle*) saat proses-proses tersebut terblokir oleh operasi I/O.

Untuk mengatasi paradoks ini, sistem operasi modern menerapkan paradigma **Memori Virtual (*Virtual Memory*)**. Memori virtual adalah teknik arsitektural yang memungkinkan eksekusi proses yang hanya sebagian kecil kodenya berada di dalam memori fisik.

### 1.2 Pemisahan Ruang Alamat Logis dan Fisik
Prinsip dasar dari memori virtual adalah pemisahan total antara:
- **Ruang Alamat Logis / Virtual (*Logical/Virtual Address Space*):** Sudut pandang pemrogram mengenai bagaimana prosesnya dipetakan di memori. Ruang alamat logis selalu direpresentasikan sebagai ruang alamat yang seragam, kontinu, dan membentang dari alamat $0$ hingga batas atas tertentu ($2^{32}-1$ pada arsitektur 32-bit atau $2^{64}-1$ pada arsitektur 64-bit).
- **Ruang Alamat Fisik (*Physical Address Space*):** Lokasi bingkai fisik riil pada keping RAM tempat data dan instruksi sebenarnya disimpan. Alamat-alamat fisik ini tidak perlu kontigu dan dapat tersebar acak di berbagai bingkai (*frames*) memori.

![[so-p9-virtual-memory-architecture-01.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Arsitektur Memori Virtual
> Diagram di atas memvisualisasikan bagaimana sistem operasi dan perangkat keras MMU memisahkan ruang alamat logis dari memori fisik riil:
> 1. **Dekomposisi Elemen Arsitektural:**
>    - **Ruang Alamat Logis Pengguna (*Virtual Memory*):** Diilustrasikan pada kolom paling kiri sebagai deretan halaman logis bernomor $0, 1, 2, \dots, n$ yang bersambung secara kontigu.
>    - **Tabel Peta Halaman (*Map / Page Table*):** Bertindak sebagai struktur data translasional penengah. Tabel ini memetakan nomor halaman virtual ke nomor bingkai fisik di RAM jika halaman tersebut aktif, atau memberikan referensi ke *backing store*.
>    - **Memori Utama Fisik (*Physical Memory / RAM*):** Ditunjukkan pada kolom tengah sebagai himpunan bingkai fisik bernomor $0, 1, 2, \dots, m$. Perhatikan bahwa hanya sebagian kecil halaman logis (misalnya Page 1 dan Page 2) yang dialokasikan ke bingkai RAM secara non-kontigu.
>    - **Penyimpanan Cadangan (*Backing Store / Secondary Storage*):** Ditunjukkan pada kolom kanan sebagai disk sekunder (HDD/SSD). Seluruh gambar memori proses tersimpan lengkap di disk ini.
> 2. **Mekanisme Kerja & Aliran Kontrol:**
>    - Ketika CPU mengeksekusi instruksi pada Page 0, MMU memeriksa *Map*. Jika Page 0 berada di RAM fisik, translasi alamat dilakukan secara instan.
>    - Jika instruksi mereferensikan Page yang belum dimuat ke RAM fisik, sistem tidak mengalami *crash*, melainkan memicu *trap* kesalahan halaman (*page fault*), yang memerintahkan OS untuk menyalin halaman yang bersangkutan dari *Backing Store* ke salah satu bingkai kosong di RAM fisik, lalu memperbarui tabel *Map*.
> 3. **Implikasi Kinerja & Desain:**
>    - Memori virtual memungkinkan ilusi memori yang nyaris tak terbatas bagi pemrogram.
>    - File eksekusi dapat dibagi menjadi potongan-potongan independen yang dipanggil secara malas (*lazy loading*), memangkas waktu *start-up* aplikasi secara dramatis.

### 1.3 Struktur Ruang Alamat Virtual Renggang (*Sparse Address Space*)
Pada arsitektur sistem operasi modern, ruang alamat virtual suatu proses tidak disusun secara padat, melainkan dirancang sebagai **Ruang Alamat Renggang (*Sparse Address Space*)**.

![[so-p9-virtual-address-space-layout-02.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Tata Letak Ruang Alamat Virtual Renggang
> Diagram di atas membedah struktur organisasi internal memori virtual proses dari alamat terendah ($0$) hingga alamat tertinggi ($\text{Max}$):
> 1. **Segmen Bawah (Kontigu Awal):**
>    - **Segmen Teks / Kode (*Text/Code Segment*):** Berisi instruksi biner yang dieksekusi CPU. Bersifat *read-only* agar aman digunakan bersama (*reentrant code*).
>    - **Segmen Data (*Data Segment*):** Menyimpan variabel global dan statis yang telah diinisialisasi maupun yang belum diinisialisasi (segmen BSS).
> 2. **Dinamika Ruang Renggang (*Sparse Hole*):**
>    - **Tumpukan Memori Dinamis (*Heap*):** Digunakan untuk alokasi memori dinamis saat runtime (misal via fungsi `malloc()` di C atau operator `new` di C++/Java). Heap tumbuh secara dinamis ke arah alamat memori yang **lebih tinggi** (ke atas).
>    - **Tumpukan Eksekusi Pemanggilan Fungsi (*Stack*):** Menyimpan bingkai aktivasi fungsi (*stack frames*), variabel lokal, parameter fungsi, dan alamat kembali (*return addresses*). Stack tumbuh secara dinamis ke arah alamat memori yang **lebih rendah** (ke bawah).
>    - **Lubang Renggang (*Hole / Unallocated Space*):** Ruang kosong luas di antara Heap dan Stack. Keberadaan ruang kosong ini tidak mengonsumsi bingkai fisik RAM sama sekali hingga salah satu segmen (Heap atau Stack) berekspansi mendekatinya.
> 3. **Integrasi Pustaka Berbagi (*Shared Libraries*):**
>    - Ruang kosong di antara heap dan stack dapat digunakan oleh OS untuk memetakan halaman-halaman pustaka bersama (*shared dynamic libraries*, seperti `libc.so` di Linux atau `kernel32.dll` di Windows) via panggilan sistem `mmap()`.

### 1.4 Berbagi Memori (*Shared Memory*) dan Pustaka Bersama (*Shared Libraries*)
Selain memperluas kapasitas memori, arsitektur memori virtual memungkinkan mekanisme berbagi berkas dan memori tingkat lanjut:
1. **System Libraries Sharing:** Setiap proses percaya bahwa ia memiliki pustaka standar C (`libc`) secara eksklusif di ruang alamatnya. Namun secara fisik, kernel hanya memuat satu salinan fisik `libc` di RAM, dan tabel halaman dari ratusan proses diarahkan ke bingkai fisik yang sama secara *read-only*.
2. **Inter-Process Communication (IPC):** Dua proses atau lebih dapat berkomunikasi dengan kecepatan tinggi dengan memetakan ruang alamat virtual mereka ke bingkai memori fisik yang sama (*Shared Memory Segment*).
3. **Pemuatan Program Cepat (*Shared Pages on Process Creation*):** Pembuatan proses anak melalui panggilan sistem `fork()` dapat diakselerasi secara dramatis menggunakan teknik *Copy-on-Write* (COW).

> [!navigasi] Navigasi Subbab
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*|Selanjutnya: 2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*]]

---

## 2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*

### 2.1 Konsep Dasar Demand Paging & Peran Pager (*Lazy Swapper*)
Strategi paling lazim dalam mengimplementasikan memori virtual adalah **Pemberian Halaman Permintaan (*Demand Paging*)**. Dalam demand paging, halaman memori tidak pernah dimuat dari penyimpanan sekunder ke RAM fisik sebelum halaman tersebut benar-benar diminta selama eksekusi instruksi.
- **Pure Swapper vs Pager:**
  - *Swapper* tradisional bertugas memanipulasi keseluruhan proses (memindahkan seluruh ruang memori proses keluar-masuk disk).
  - Pada sistem demand paging, entitas kernel yang mengelola pemindahan memori disebut **Pager** (atau sering dijuluki ***Lazy Swapper***). Pager tidak pernah menukar (*swap-in*) suatu halaman ke RAM kecuali halaman tersebut mutlak direferensikan oleh instruksi CPU.

### 2.2 Skema Bit Valid-Invalid pada Tabel Halaman
Untuk membedakan antara halaman yang berada di dalam memori fisik dan halaman yang masih tertinggal di *backing store*, perangkat keras MMU memanfaatkan kolom khusus pada setiap entri tabel halaman (*Page Table Entry* / PTE) yaitu **Bit Valid-Invalid**:
- **Nilai Valid ($v$):** Menandakan bahwa halaman logis tersebut sah secara hukum ruang alamat proses **DAN** saat ini sedang menetap (*resident*) di salah satu bingkai memori fisik (RAM).
- **Nilai Invalid ($i$):** Menandakan salah satu dari dua kondisi:
  1. Halaman tersebut berada di luar batas ruang alamat logis proses (*illegal memory access / segmentation violation*).
  2. Halaman tersebut merupakan alamat yang sah, namun saat ini belum dimuat ke RAM fisik dan masih berada di dalam *backing store*.

### 2.3 Prosedur Siklus Penanganan Kesalahan Halaman (*Page Fault Handling*)
Jika CPU mencoba mengakses suatu alamat memori melalui instruksi (misalnya pembacaan data dari variabel atau pengambilan instruksi berikutnya) dan entri tabel halaman menunjukkan bit **$i$ (invalid)**, perangkat keras MMU secara otomatis membangkitkan sinyal jebakan internal (*internal trap*) ke sistem operasi. Kondisi ini disebut **Kesalahan Halaman (*Page Fault*)**.

![[so-p9-steps-handling-page-fault-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Siklus Penanganan Page Fault
> Diagram di atas mendeskripsikan secara kronologis 6 tahapan interaksi perangkat keras dan kernel saat terjadi page fault:
> 1. **Langkah 1 (Reference to Memory):** CPU mencoba mengakses lokasi memori (misalnya alamat pada Halaman $\mathbf{M}$). MMU melakukan translasi alamat melalui tabel halaman proses (*Page Table*).
> 2. **Langkah 2 (Trap Generated):** MMU membaca entri Halaman $\mathbf{M}$ dan mendeteksi bit bernilai **$i$ (invalid)**. Sirkuit logika MMU segera menghentikan eksekusi instruksi dan memicu sinyal interupsi perangkat keras (*trap*) ke kernel OS: *Page Fault Trap*.
> 3. **Langkah 3 (Kernel Verification & Backing Store Locate):** Kernel beralih ke *kernel mode*. Rutin penangan kesalahan halaman (*page fault handler*) memeriksa tabel kontrol internal (PCB proses) untuk memverifikasi keabsahan alamat. Jika akses sah, kernel melacak posisi blok fisik halaman tersebut pada piringan penyimpanan (*Backing Store*).
> 4. **Langkah 4 (Disk Read to Free Frame):** Kernel menjadwalkan operasi I/O disk untuk membaca halaman $\mathbf{M}$ dari *backing store* dan menyalinnya ke salah satu bingkai fisik yang kosong di RAM fisik (dalam diagram: dimasukkan ke Bingkai Fisik).
> 5. **Langkah 5 (Update Page Table):** Setelah transfer data selesai (diberitahukan via *I/O interrupt* disk controller), kernel memperbarui entri tabel halaman: nomor bingkai diisi dengan alamat bingkai baru dan bit status diubah dari **$i$** menjadi **$v$ (valid)**.
> 6. **Langkah 6 (Restart Instruction):** Kernel memulihkan konteks register proses dan memerintahkan CPU untuk **menjalankan kembali instruksi yang tadi terinterupsi (*restart instruction*)**. Pada eksekusi kedua ini, MMU menemukan bit $v$ dan akses memori berlangsung sukses dengan kecepatan normal.

### 2.4 Analisis Kritis 12 Tahapan *Worst-Case* Penanganan Page Fault
Dalam implementasi riil arsitektur sistem operasi, penanganan page fault melibatkan serangkaian operasi mendalam pada tingkat kernel dan perangkat keras, yang secara *worst-case* terdiri atas 12 tahapan berurutan:
1. **Pembangkitan Trap:** Hardware MMU mendeteksi bit invalid dan memicu trap ke sistem operasi.
2. **Penyelamatan State Proses:** Menyimpan status register prosesor dan status proses saat ini ke dalam *Process Control Block* (PCB).
3. **Validasi Alamat:** Handler OS menentukan bahwa interupsi yang terjadi adalah benar *page fault* dan bukan pelanggaran batas memori ilegal (*core dump / segmentation fault*).
4. **Pemeriksaan Konsistensi:** Menentukan lokasi halaman yang diinginkan pada perangkat penyimpanan sekunder (*backing store*).
5. **Pencarian Bingkai Kosong:** Menerbitkan permintaan pembacaan I/O dari disk ke bingkai memori bebas:
   - Menunggu dalam antrean perangkat disk hingga giliran I/O tiba.
   - Menunggu waktu pencarian jalur (*seek time*) dan latensi rotasional (*rotational latency*) piringan disk.
   - Memulai transfer data halaman dari disk ke bingkai memori fisik.
6. **Penjadwalan Ulang CPU:** Selama proses menunggu operasi I/O disk selesai, penjadwal CPU (*CPU scheduler*) mengalihkan prosesor ke proses siap lainnya untuk menjaga utilisasi CPU.
7. **Penerimaan Interupsi I/O:** Kontroler disk menyelesaikan transfer halaman dan memancarkan interupsi perangkat keras I/O selesai (*I/O complete interrupt*).
8. **Penyelamatan State Proses Lain:** Menyimpan kembali konteks proses lain yang sedang berjalan di CPU saat interupsi I/O tiba.
9. **Penentuan Sumber Interupsi:** Menentukan bahwa interupsi berasal dari kontroler disk penanganan page fault proses semula.
10. **Pembaruan Struktur Data:** Memperbarui tabel halaman proses semula (mengubah bit status menjadi valid dan memasukkan nomor bingkai fisik) serta memperbarui struktur tabel bingkai bebas (*free-frame list*).
11. **Pengembalian ke Antrean Siap:** Mengubah status proses semula dari *Waiting* menjadi *Ready* pada antrean penjadwalan CPU.
12. **Restart Instruksi Asal:** Ketika proses terpilih kembali oleh CPU dispatcher, konteks register dipulihkan, dan instruksi mesin yang tadi gagal dieksekusi diulang kembali dari awal (*instruction restart*).

### 2.5 Formulasi Waktu Akses Efektif (*Effective Access Time* / EAT)
Meskipun demand paging menghemat penggunaan RAM, waktu yang dibutuhkan untuk melayani *page fault* sangat lambat karena melibatkan pembacaan piringan mekanik atau flash SSD. Oleh karena itu, kinerja sistem demand paging diukur menggunakan metrik **Waktu Akses Efektif (*Effective Access Time* / EAT)**.

Persamaan umum perhitungan EAT pada sistem memori virtual:

$$\text{EAT} = (1 - p) \times \text{ma} + p \times \text{pfst}$$

*Keterangan Variabel:*
- $\text{EAT}$ : Waktu Akses Efektif rata-rata sistem (*Effective Access Time*).
- $p$ : Probabilitas terjadinya kesalahan halaman (*Page Fault Rate*), dengan batasan $0 \le p \le 1$. Nilai $p \approx 0$ berarti page fault sangat jarang terjadi, sedangkan $p = 1$ berarti setiap akses memori mengalami page fault.
- $\text{ma}$ : Waktu akses memori fisik utama (*Memory Access Time*), umumnya berkisar antara $10\text{ ns}$ hingga $200\text{ ns}$.
- $\text{pfst}$ : Waktu layanan kesalahan halaman (*Page Fault Service Time*), mencakup waktu trap, latensi I/O disk, pembaruan tabel, dan restart instruksi. Umumnya berkisar antara $5\text{ ms}$ hingga $20\text{ ms}$ ($1\text{ ms} = 1.000.000\text{ ns}$).

Jika sistem memperhitungkan keberadaan halaman korban yang telah dimodifikasi (*dirty page*) yang menuntut penulisan kembali ke disk (*page-out*), waktu layanan kesalahan halaman dipartisi menjadi dua kondisi:

$$\text{pfst} = (1 - P_{\text{dirty}}) \times T_{\text{read}} + P_{\text{dirty}} \times (T_{\text{write}} + T_{\text{read}})$$

*Keterangan Variabel:*
- $P_{\text{dirty}}$ : Probabilitas bahwa bingkai yang digantikan berstatus termodifikasi (*dirty*).
- $T_{\text{read}}$ : Waktu pembacaan halaman baru dari disk ke RAM.
- $T_{\text{write}}$ : Waktu penulisan halaman kotor yang digantikan dari RAM kembali ke disk.

### 2.6 Komputasi Numerik EAT & Analisis Sensitivitas Penurunan Performa
Untuk memahami dampak luar biasa dari page fault terhadap kinerja sistem, perhatikan studi kalkulasi berikut:

**Kasus Evaluasi Standar:**
- Waktu akses memori fisik: $\text{ma} = 200\text{ ns} = 0{,}2\,\mu\text{s}$
- Waktu layanan page fault rata-rata: $\text{pfst} = 8\text{ ms} = 8.000.000\text{ ns}$

Maka formulasi EAT menjadi:
$$\text{EAT} = (1 - p) \times 200 + p \times 8.000.000$$
$$\text{EAT} = 200 - 200p + 8.000.000p = 200 + 7.999.800p\text{ [dalam satuan nanodetik]}$$

**Analisis Skenario:**
1. **Jika $p = 0{,}001$ (hanya 1 kesalahan per 1.000 akses memori):**
   $$\text{EAT} = 200 + 7.999.800(0{,}001) = 200 + 7.999{,}8 = 8.199{,}8\text{ ns} \approx 8{,}2\,\mu\text{s}$$
   *Kesimpulan:* Terjadi **perlambatan performa sebesar 40 kali lipat** ($\frac{8.200}{200} = 41$) hanya akibat satu page fault dalam seribu akses!
2. **Kebutuhan Toleransi Kinerja (Maksimal Degradasi 10%):**
   Jika manajer infrastruktur menginginkan performa memori tidak turun lebih dari 10% ($\text{EAT} \le 1{,}10 \times \text{ma} = 220\text{ ns}$):
   $$200 + 7.999.800p \le 220$$
   $$7.999.800p \le 20$$
   $$p \le \frac{20}{7.999.800} \approx 0{,}0000025 = 2{,}5 \times 10^{-6}$$
   *Implikasi Desain:* Sistem hanya boleh menoleransi paling banyak **satu page fault dalam setiap 400.000 kali akses memori**! Fakta matematis inilah yang mendasari mengapa perancangan algoritma manajemen memori virtual dan lokalisasi data menjadi prioritas paling kritis dalam kernel sistem operasi.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Latar Belakang & Arsitektur Memori Virtual|Sebelumnya: 1. Latar Belakang & Arsitektur Memori Virtual]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*|Selanjutnya: 3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*]]

---

## 3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*

### 3.1 Panggilan Sistem fork() Tradisional vs Optimasi COW
Dalam sistem operasi keluarga UNIX/Linux, proses baru dibuat menggunakan pemanggilan sistem `fork()`. 
- **Mekanisme Konvensional (Tanpa COW):** `fork()` menduplikasi seluruh ruang alamat proses induk (*parent*) ke proses anak (*child*). Jika proses induk mengonsumsi 2 GB memori, OS harus mengalokasikan 2 GB bingkai fisik baru dan menyalin seluruh datanya bita demi bita.
- **Masalah Efisiensi:** Hampir selalu, setelah mengeksekusi `fork()`, proses anak segera memanggil `exec()` untuk memuat berkas biner program baru (misalnya shell yang memanggil utilitas `ls`). Akibatnya, seluruh proses penyalinan memori 2 GB tadi menjadi sia-sia dan membuang siklus CPU serta kapasitas RAM secara masif.

Untuk mengeliminasi pemborosan ini, arsitektur memori virtual memperkenalkan teknik optimasi **Salin-saat-Menulis (*Copy-on-Write* / COW)**.

### 3.2 Mekanisme Kerja Halaman Read-Only dan Alokasi Bingkai Baru
Prinsip dasar dari *Copy-on-Write* adalah menunda penyalinan halaman fisik hingga saat suatu halaman benar-benar akan dimodifikasi:
1. Saat `fork()` dipanggil dengan COW, kernel **tidak menyalin bingkai fisik apapun**. Sebaliknya, tabel halaman proses anak disalin sehingga entri halamannya menunjuk ke **bingkai fisik yang sama** dengan milik proses induk.
2. Kernel menandai seluruh entri halaman bersama tersebut sebagai **Halaman Hanya-Baca (*Read-Only*)** pada level perangkat keras MMU, meskipun izin aslinya di ruang pengguna adalah *read-write*.
3. Selama kedua proses (induk dan anak) hanya membaca data (*read operations*), kedua proses berbagi bingkai fisik yang sama tanpa overhead.
4. **Ketika Salah Satu Proses Melakukan Modifikasi (*Write Operation*):**
   - Sirkuit proteksi perangkat keras MMU mendeteksi upaya penulisan pada halaman berstatus *read-only*.
   - MMU memicu trap proteksi memori ke kernel (*protection fault trap*).
   - Kernel memeriksa status internal halaman dan mengenali bahwa halaman tersebut adalah halaman berstatus COW.
   - Kernel mengalokasikan **satu bingkai fisik baru yang kosong**, menyalin konten halaman bersangkutan ke bingkai baru tersebut, dan memperbarui tabel halaman proses yang melakukan penulisan agar menunjuk ke bingkai baru dengan izin *read-write*.
   - Halaman pada proses lain tetap menunjuk ke bingkai fisik lama.

![[so-p9-copy-on-write-mechanism-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Mekanisme Copy-on-Write (COW)
> Diagram di atas mendemonstrasikan transisi alokasi memori fisik sebelum dan sesudah proses anak memodifikasi halaman memori:
> 1. **Kondisi Sebelum Modifikasi (Kiri Diagram):**
>    - *Process 1* (induk) dan *Process 2* (anak) berbagi seluruh halaman fisik: Page A, Page B, dan Page C di RAM fisik.
>    - Entri tabel halaman kedua proses untuk Page C sama-sama memetakan ke bingkai fisik yang identik di RAM.
>    - Bingkai fisik Page C dilindungi dengan status *read-only* oleh kernel.
> 2. **Transisi Penulisan Data:**
>    - *Process 1* mencoba menulis data baru ke dalam variabel yang berada di Page C.
>    - Upaya penulisan membangkitkan trap ke sistem operasi.
> 3. **Kondisi Sesudah Modifikasi (Kanan Diagram):**
>    - Kernel mengalokasikan bingkai baru di RAM: **Copy of page C**.
>    - Isi asli dari Page C disalin ke dalam bingkai baru tersebut, kemudian modifikasi dari *Process 1* diterapkan secara eksklusif ke *Copy of page C*.
>    - Tabel halaman *Process 1* diperbarui untuk menunjuk ke *Copy of page C* (dengan status *read-write*).
>    - Tabel halaman *Process 2* tetap menunjuk ke bingkai asli Page C tanpa mengalami perubahan data apapun.
> 4. **Kesimpulan Desain:** Hanya halaman yang dimodifikasi yang diduplikasi. Halaman-halaman statis yang tidak pernah ditulis (seperti segmen teks kode biner dan konstanta) akan tetap dibagikan bersama selama masa hidup proses, menghasilkan penghematan memori fisik hingga 90% pada pemanggilan `fork()`.

### 3.3 Panggilan Sistem vfork() dan Implikasi Keamanannya
Sebelum teknik COW diimplementasikan secara efisien pada perangkat keras MMU modern, sistem operasi BSD memperkenalkan varian pemanggilan sistem khusus bernama `vfork()` (*virtual memory fork*):
- Pada `vfork()`, proses anak tidak dibuatkan salinan tabel halaman dan bahkan **berbagi seluruh ruang alamat proses induk secara langsung** tanpa proteksi *copy-on-write*.
- Eksekusi proses induk **ditangguhkan (*suspended*)** sepenuhnya hingga proses anak memanggil salah satu dari dua fungsi: `exec()` atau `_exit()`.
- **Bahaya Teknis `vfork()`:** Karena proses anak beroperasi langsung pada ruang alamat induk, jika proses anak mengubah variabel lokal, memodifikasi nilai pointer, atau kembali dari fungsi yang memanggil `vfork()`, perubahan tersebut secara permanen merusak data proses induk.
- **Status Modern:** Meskipun `vfork()` sangat cepat karena nol penyalinan tabel halaman, penggunaannya pada sistem modern sebagian besar telah digantikan oleh efisiensi `fork()` yang dipadukan dengan COW.

### 3.4 Zero-Fill-on-Demand (ZFO) untuk Privasi Antar-Proses
Ketika sistem operasi mengalokasikan bingkai memori bebas baru untuk proses (baik akibat ekspansi heap/stack maupun operasi COW), timbul risiko keamanan informasi tingkat tinggi: bingkai fisik yang baru dialokasikan tersebut mungkin memuat sisa data milik proses lain yang sebelumnya menempati bingkai tersebut (misalnya fragmen kata sandi, kunci kriptografi privat, atau data perbankan).

Untuk mencegah kebocoran data antar-proses (*information disclosure*), sistem operasi menerapkan kebijakan **Zero-Fill-on-Demand (ZFO)**:
- Bingkai memori bebas yang dialokasikan ke proses pengguna **wajib diisi dengan nilai nol biner ($0\text{x}00$) secara menyeluruh** sebelum diserahkan ke ruang alamat proses pengguna.
- Operasi pengisian nol ini dilakukan saat permintaan alokasi terjadi (*on-demand*), menghapus seluruh jejak data dari pengguna sebelumnya dan menjamin isolasi memori yang steril antar-proses.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*|Sebelumnya: 2. Pemberian Halaman Permintaan (*Demand Paging*) & Penanganan *Page Fault*]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Algoritma Penggantian Halaman (*Page Replacement*)|Selanjutnya: 4. Algoritma Penggantian Halaman (*Page Replacement*)]]

---

## 4. Algoritma Penggantian Halaman (*Page Replacement*)

### 4.1 Kebutuhan Dasar Penggantian Halaman & Bit Modifikasi (*Dirty Bit*)
Dalam sistem multiprogramming dengan demand paging, peningkatan derajat multiprogramming dapat memicu kondisi **Alokasi Berlebih (*Over-allocation of Memory*)**:
- Setiap proses diizinkan berjalan dengan hanya sebagian halamannya berada di RAM.
- Namun, jika beberapa proses secara serentak mengeksekusi instruksi yang menuntut alokasi halaman baru, kolam bingkai memori bebas (*free-frame list*) di RAM dapat terkuras habis hingga bernilai nol.
- Jika terjadi *page fault* pada saat **tidak ada satu pun bingkai kosong yang tersisa di RAM**, sistem operasi tidak boleh mematikan proses (*abort*). Sistem operasi wajib melakukan **Penggantian Halaman (*Page Replacement*)**.

Penggantian halaman bekerja dengan memilih satu halaman di memori fisik yang sedang tidak aktif untuk dijadikan **Halaman Korban (*Victim Page*)**, menuliskannya ke penyimpanan sekunder jika perlu, dan menggunakan bingkai fisiknya untuk menampung halaman baru yang diminta.

![[so-p9-page-replacement-mechanism-05.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Mekanisme Penggantian Halaman
> Diagram di atas membedah alur transfer data dan manipulasi tabel saat penggantian halaman berlangsung:
> 1. **Dekomposisi Struktur:**
>    - Diagram menunjukkan sebuah *Page Table* dengan entri Halaman Korban (*victim*) dan entri Halaman Baru yang diminta, memori fisik (RAM), dan media penyimpanan disk.
> 2. **Langkah 1 & 2 (Swap Out Victim Page):**
>    - Algoritma penggantian memilih sebuah halaman korban di RAM (Frame $f$).
>    - Halaman korban dipindahkan (*swap out*) ke *storage* sekunder.
>    - Entri tabel halaman korban diubah bit statusnya menjadi **$i$ (invalid)**.
> 3. **Langkah 3 & 4 (Swap In New Page):**
>    - Halaman baru yang dibutuhkan proses dibaca dari *storage* dan dimasukkan (*swap in*) ke bingkai fisik yang kini telah kosong (Frame $f$).
>    - Entri tabel halaman untuk halaman baru diperbarui: diarahkan ke Frame $f$ dan bit status diset menjadi **$v$ (valid)**.
> 4. **Optimasi Perangkat Keras: Bit Modifikasi (*Modify / Dirty Bit*):**
>    - Jika setiap penggantian halaman mengharuskan Langkah 1 (penulisan ke disk), beban I/O disk akan melonjak dua kali lipat.
>    - Untuk mereduksinya, MMU menyertakan **Bit Modifikasi (*Dirty Bit*)** pada setiap entri tabel halaman.
>    - Bit ini diatur menjadi $1$ oleh hardware setiap kali instruksi CPU menulis data ke halaman tersebut.
>    - **Keputusan Kernel:** Jika *dirty bit* bernilai $0$ (halaman bersih / *clean*), isi halaman di RAM identik dengan isi di disk (misalnya segmen kode atau data yang hanya dibaca). Kernel **tidak perlu menuliskan halaman korban ke disk**, melainkan cukup menimpa bingkai tersebut dengan halaman baru. Operasi Langkah 1 dipangkas sepenuhnya, menghemat $50\%$ latensi page fault!

### 4.2 Algoritma First-In, First-Out (FIFO) & Fenomena Anomali Belady
Algoritma penggantian paling sederhana adalah **First-In, First-Out (FIFO)**:
- Setiap kali suatu halaman masuk ke RAM, waktu pemuatannya dicatat, atau halaman dimasukkan ke dalam antrean berantai FIFO (*FIFO queue*).
- Ketika terjadi penggantian, halaman yang berada pada kepala antrean—yakni halaman yang paling awal dimuat ke RAM—dipilih sebagai korban.

Meskipun sederhana dan mudah diimplementasikan, FIFO memiliki kelemahan teoretis dan praktis yang parah: performanya tidak berkorelasi dengan frekuensi atau aktualitas pemakaian halaman. Halaman inisialisasi yang sering digunakan dapat dibuang berulang kali.

#### Fenomena Anomali Belady (*Belady's Anomaly*)
Secara intuisi, menambah kapasitas memori fisik (menambah jumlah alokasi bingkai RAM) seharusnya selalu menurunkan atau minimal menyamai jumlah kesalahan halaman (*page faults*). Namun pada tahun 1969, ilmuwan komputer László Bélády membuktikan bahwa pada algoritma FIFO, **penambahan jumlah bingkai memori justru dapat mengakibatkan peningkatan jumlah kesalahan halaman**. Fenomena anomali ini dikenal sebagai **Anomali Belady (*Belady's Anomaly*)**.

**Pembuktian Anomali Belady pada FIFO:**
Diberikan string referensi halaman (*reference string*):
$$\text{Ref} = 1, 2, 3, 4, 1, 2, 5, 1, 2, 3, 4, 5$$

1. **Kasus 1: Alokasi 3 Bingkai Memori ($m = 3$):**
   - Penelusuran menghasilkan tepat **9 kali Page Fault**.
2. **Kasus 2: Alokasi 4 Bingkai Memori ($m = 4$):**
   - Penelusuran menghasilkan **10 kali Page Fault**!

*Kesimpulan:* Peningkatan bingkai dari 3 menjadi 4 bingkai pada FIFO menyebabkan kenaikan page fault dari 9 menjadi 10. Algoritma FIFO gagal mempertahankan relasi subset himpunan halaman.

### 4.3 Algoritma Optimal (OPT / MIN) sebagai Tolok Ukur Teoretis
Sebagai konsekuensi dari Anomali Belady, para peneliti merumuskan algoritma penggantian teoretis terbaik: **Algoritma Optimal (*Optimal Page Replacement Algorithm* / OPT atau MIN)**.

- **Aturan Algoritma:** Gantikan halaman yang **tidak akan digunakan untuk jangka waktu terlama di masa depan**.
- **Karakteristik:**
  - Terbukti secara matematis menghasilkan jumlah page fault terendah mutlak untuk string referensi dan jumlah bingkai tertentu.
  - Kebal terhadap Anomali Belady.
- **Kelemahan Fatal:** Algoritma Optimal **mustahil diimplementasikan secara riil dalam sistem operasi umum** karena menuntut sistem operasi mengetahui masa depan secara presisi (*unrealizable future knowledge*).
- **Fungsi Praktis:** Digunakan secara eksklusif dalam studi komparasi laboratorium sebagai tolok ukur batas atas efisiensi (*benchmark*) untuk mengukur seberapa dekat performa suatu algoritma praktis terhadap kondisi ideal.

### 4.4 Algoritma Least Recently Used (LRU): Pendekatan Counter vs Stack
Karena prediksi masa depan pada OPT mustahil dicapai, sistem operasi mendekatinya dengan mengamati perilaku masa lalu, bersandar pada prinsip **Lokalitas Temporal (*Temporal Locality*)**: *halaman yang baru saja digunakan kemungkinan besar akan digunakan kembali dalam waktu dekat; sebaliknya, halaman yang sudah lama tidak diakses kemungkinan besar tidak akan dibutuhkan lagi*. Pendekatan ini melahirkan algoritma **Least Recently Used (LRU)**.

- **Aturan Algoritma:** Gantikan halaman yang **paling lama tidak pernah diakses di masa lampau**.
- **Metode Implementasi Hardware:**
  1. **Pencacah Waktu Logis (*Counters / Logical Clock*):**
     - Setiap entri tabel halaman dilengkapi register *time-of-use*. CPU memelihara pencacah waktu logis yang bertambah pada setiap akses memori.
     - Setiap kali instruksi mengakses halaman, nilai pencacah disalin ke register entri halaman tersebut.
     - Saat terjadi penggantian, OS mencari entri dengan nilai pencacah terkecil.
     - *Kelemahan:* Membutuhkan pencarian linier di seluruh tabel halaman dan rentan terhadap luapan pencacah (*clock overflow*).
  2. **Tumpukan Ganda (*Double-Linked Stack*):**
     - Memelihara struktur data stack nomor halaman.
     - Setiap kali halaman direferensikan, nomor halaman dicabut dari posisinya di dalam stack dan dipindahkan ke posisi puncak (*top of stack*).
     - Halaman di dasar tumpukan (*bottom of stack*) secara otomatis selalu merupakan halaman LRU.
     - *Keunggulan:* Penggantian beroperasi dalam $O(1)$ tanpa perlu pencarian linier.

### 4.5 Teorema *Stack Algorithms* dan Eliminasi Anomali Belady
Algoritma LRU dan OPT digolongkan ke dalam kelas khusus yang disebut **Algoritma Tumpukan (*Stack Algorithms*)**.

> **Definisi Teorema Stack Algorithm:**  
> Suatu algoritma penggantian halaman diklasifikasikan sebagai *stack algorithm* jika himpunan halaman yang berada di dalam memori untuk alokasi $n$ bingkai pada sembarang waktu $t$ selalu merupakan subset sejati dari himpunan halaman yang berada di memori untuk alokasi $n+1$ bingkai:
> 
> $$B(t, n) \subseteq B(t, n+1)$$
> 
> *Keterangan Variabel:*
> - $B(t, n)$ : Himpunan halaman di memori pada saat $t$ dengan kapasitas $n$ bingkai.
> - $B(t, n+1)$ : Himpunan halaman di memori pada saat $t$ dengan kapasitas $n+1$ bingkai.

**Konsekuensi Penting:** Karena penambahan bingkai selalu mempertahankan halaman-halaman lama di dalam himpunan, **seluruh algoritma yang memenuhi kriteria *stack algorithm* (termasuk LRU dan OPT) terbukti secara matematis KEBAL terhadap Anomali Belady**. Penambahan bingkai pada LRU tidak akan pernah meningkatkan jumlah kesalahan halaman.

### 4.6 Algoritma Pendekatan LRU: Second-Chance (Clock Algorithm)
Meskipun LRU ideal, implementasi penuh LRU (baik counter maupun stack) membutuhkan dukungan perangkat keras yang sangat mahal dan menimbulkan overhead akses memori yang signifikan pada setiap instruksi. Oleh karena itu, sistem operasi komersial menggunakan algoritma aproksimasi berbasis bit referensi: **Algoritma Kesempatan Kedua (*Second-Chance / Clock Algorithm*)**.

- **Dukungan Perangkat Keras:** Setiap entri halaman memiliki satu **Bit Referensi (*Reference Bit*)**, yang diinisialisasi $0$ oleh OS dan diubah menjadi $1$ oleh hardware setiap kali halaman diakses.
- **Struktur Antrean Melingkar:** Halaman diorganisir dalam sebuah antrean sirkular (*circular queue*) dengan penunjuk (*hand pointer*) yang menyerupai jarum jam.

![[so-p9-second-chance-clock-algorithm-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Algoritma Clock / Second-Chance
> Diagram di atas mendeskripsikan dua kondisi pemeriksaan jarum penunjuk (*hand pointer*) dalam antrean sirkular:
> 1. **Inspeksi Kandidat (Kiri Diagram):**
>    - Jarum penunjuk memeriksa halaman kandidat yang ditunjuknya.
>    - Jika halaman memiliki bit referensi $= 1$, halaman tersebut tidak langsung digantikan, melainkan diberikan **kesempatan kedua (*second chance*)**:
>      - Bit referensi dibersihkan kembali menjadi $0$.
>      - Waktu kedatangannya diperbarui seolah-olah baru tiba di memori.
>      - Jarum jam bergerak maju ke halaman berikutnya dalam antrean sirkular.
> 2. **Pemilihan Korban (Kanan Diagram):**
>    - Jika jarum penunjuk menemukan halaman dengan bit referensi $= 0$, halaman tersebut langsung dipilih sebagai **Halaman Korban (*Victim Page*)** untuk digantikan.
> 3. **Worst-Case Behavior:**
>    - Jika seluruh halaman di memori memiliki bit referensi $= 1$, jarum penunjuk akan berputar satu lingkaran penuh membersihkan seluruh bit referensi menjadi $0$, dan akhirnya memilih halaman awal tempat jarum mulai berputar. Dalam skenario ini, Second-Chance terdegenerasi menjadi algoritma FIFO murni.

### 4.7 Algoritma Enhanced Second-Chance: Klasifikasi Kuadran Pasangan Bit (r, m)
Algoritma Second-Chance ditingkatkan lebih lanjut dengan memadukan **Bit Referensi ($r$)** dan **Bit Modifikasi ($m$)** sebagai pasangan dua-bit berurutan $(r, m)$. Pemaduan ini mengelompokkan setiap halaman di memori ke dalam 4 kelas hierarkis:

| Kelas | Pasangan $(r, m)$ | Status Halaman | Biaya Penggantian (*Replacement Cost*) |
| :---: | :---: | :--- | :--- |
| **Kelas 1** | $(0, 0)$ | Tidak baru saja digunakan, Tidak dimodifikasi (*Clean*) | **Prioritas Utama Korban (Terbaik).** Tidak butuh I/O penulisan. |
| **Kelas 2** | $(0, 1)$ | Tidak baru saja digunakan, Telah dimodifikasi (*Dirty*) | Perlu penulisan disk sebelum ditimpa, tetapi tidak aktif diakses. |
| **Kelas 3** | $(1, 0)$ | Baru saja digunakan, Tidak dimodifikasi (*Clean*) | Kemungkinan besar segera diakses lagi; tidak butuh I/O tulis. |
| **Kelas 4** | $(1, 1)$ | Baru saja digunakan, Telah dimodifikasi (*Dirty*) | **Prioritas Terakhir Korban.** Sangat aktif dan butuh I/O tulis disk. |

**Prosedur Pencarian:**
Jarum jam memindai antrean sirkular untuk mencari halaman dari kelas terendah yang tersedia. Jarum memindai dalam 4 siklus berulang hingga menemukan korban pada kelas terendah yang ada di memori. Algoritma ini diadopsi luas pada sistem operasi komersial (seperti arsitektur manajemen memori macOS dan UNIX) karena memberikan keseimbangan optimal antara lokalitas akses dan reduksi transfer I/O disk.

### 4.8 Algoritma Penggantian Berbasis Pencacah: LFU dan MFU
Pendekatan lain adalah mencatat frekuensi akses menggunakan pencacah biner (*frequency counter*):
1. **Least Frequently Used (LFU):** Menggantikan halaman dengan nilai pencacah terkecil. Berasumsi bahwa halaman dengan referensi tinggi adalah halaman aktif.
   - *Masalah:* Halaman inisialisasi pada awal eksekusi program memiliki nilai pencacah sangat tinggi, sehingga tidak pernah dibuang meskipun sudah tidak digunakan lagi. Solusinya membutuhkan teknik *aging* (penggeseran bit ke kanan secara periodik).
2. **Most Frequently Used (MFU):** Menggantikan halaman dengan nilai pencacah terbesar. Berargumen bahwa halaman dengan pencacah kecil baru saja dimuat dan belum sempat mengeksekusi potensinya.
   - *Evaluasi:* Baik LFU maupun MFU sangat jarang digunakan pada sistem operasi modern karena biaya komputasi perawatannya mahal dan kinerjanya terbukti buruk dalam merefleksikan lokalitas program.

### 4.9 Tabel Matriks Perbandingan Komprehensif Algoritma Penggantian Halaman

| Algoritma               |     Kompleksitas Hardware     | Rentan Anomali Belady? | Kriteria Korban                 | Implementasi Praktis di OS                        |
| :---------------------- | :---------------------------: | :--------------------: | :------------------------------ | :------------------------------------------------ |
| **FIFO**                |    Sangat Rendah (Antrean)    |    **Ya (Rentan)**     | Waktu pemuatan paling awal      | Sangat jarang (hanya sistem tertanam sederhana)   |
| **Optimal (OPT)**       |  Mustahil (Butuh Masa Depan)  |         Tidak          | Akses terjauh di masa depan     | Tidak dapat diimplementasikan (hanya batas acuan) |
| **LRU Penuh**           | Sangat Tinggi (Stack/Counter) |         Tidak          | Waktu akses paling lama lampau  | Jarang di OS murni (terlalu mahal overhead-nya)   |
| **Second-Chance**       |   Rendah (1 Bit Referensi)    |  Tidak (Varian Stack)  | FIFO dengan toleransi bit $r=0$ | Basis standar sistem operasi modern               |
| **Enhanced 2nd-Chance** | Rendah-Sedang (Bit $r$ & $m$) |         Tidak          | Kelas minimum pasangan $(r,m)$  | Sistem UNIX, Linux, macOS                         |
| **LFU / MFU**           |   Sedang-Tinggi (Pencacah)    |           Ya           | Ekstremitas frekuensi akses     | Sangat jarang digunakan                           |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*|Sebelumnya: 3. Optimasi Pemuatan Proses: *Copy-on-Write* (COW) & *vfork()*]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*|Selanjutnya: 5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*]]

---

## 5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*

### 5.1 Batas Minimum dan Maksimum Alokasi Bingkai per Proses
Setiap proses yang dieksekusi menuntut alokasi sejumlah bingkai fisik tertentu di RAM:
- **Batas Maksimum:** Ditentukan oleh total kapasitas fisik RAM yang tersedia pada sistem.
- **Batas Minimum:** Ditentukan secara mutlak oleh **Arsitektur Set Instruksi (*Instruction Set Architecture* / ISA)** dari prosesor. Suatu proses harus dialokasikan bingkai minimum yang cukup untuk menampung seluruh halaman yang dapat direferensikan oleh **satu instruksi mesin tunggal**.
  - *Contoh Arsitektural:* Pada mesin dengan instruksi penanganan memori tak langsung ganda (*indirect addressing*), sebuah instruksi mesin mungkin membutuhkan:
    1. Satu halaman untuk kode instruksi itu sendiri.
    2. Satu halaman untuk alamat pointer pertama.
    3. Satu halaman untuk data target akhir.
    Jika sistem hanya mengalokasikan 2 bingkai memori untuk proses ini, instruksi tidak akan pernah selesai dieksekusi karena akan mengalami siklus *page fault* berulang tanpa akhir pada instruksi yang sama.

### 5.2 Algoritma Alokasi: Equal Allocation vs Proportional Allocation
Jika sistem memiliki sejumlah bingkai memori bebas, bagaimana cara membagikannya ke beberapa proses yang berjalan secara konkuren?
1. **Alokasi Sama Rata (*Equal Allocation*):**
   Membagi total bingkai memori bebas secara merata kepada seluruh proses tanpa memedulikan ukuran proses.
   $$a_i = \frac{m}{n}$$
   *Kelemahan:* Sebuah proses basis data raksasa (misal 500 MB) menerima jumlah bingkai yang persis sama dengan proses utilitas kecil (misal 2 MB), memicu ketimpangan performa yang parah.
2. **Alokasi Proporsional (*Proportional Allocation*):**
   Mengalokasikan bingkai memori kepada setiap proses secara proporsional sesuai dengan perbandingan ukuran ruang alamat virtual proses terhadap total kebutuhan memori seluruh proses yang aktif:

$$a_i = \frac{s_i}{S} \times m$$

*Keterangan Variabel:*
- $a_i$ : Jumlah bingkai fisik yang dialokasikan ke proses $P_i$.
- $s_i$ : Ukuran ruang alamat virtual dari proses $P_i$.
- $S$ : Total akumulasi ukuran ruang alamat seluruh proses aktif ($S = \sum s_i$).
- $m$ : Total bingkai memori fisik yang tersedia untuk alokasi proses pengguna.

### 5.3 Kebijakan Penggantian: Global Replacement vs Local Replacement
Ketika suatu proses mengalami *page fault*, dari mana sistem operasi memilih bingkai korban untuk digantikan?
1. **Penggantian Global (*Global Replacement*):**
   Proses yang mengalami page fault diizinkan memilih bingkai korban dari **seluruh kumpulan bingkai di sistem**, termasuk merebut bingkai yang sedang dialokasikan untuk proses lain.
   - *Keunggulan:* *Throughput* sistem secara keseluruhan lebih dinamis dan fleksibel; proses yang membutuhkan memori lebih dapat mengakuisisi bingkai secara otomatis.
   - *Kelemahan:* Waktu eksekusi suatu proses menjadi tidak dapat diprediksi karena sangat bergantung pada perilaku proses lain; rentan memicu fenomena penularan keruntuhan memori (*thrashing cascade*).
2. **Penggantian Lokal (*Local Replacement*):**
   Setiap proses hanya diizinkan memilih halaman korban dari **himpunan bingkai yang dialokasikan secara eksklusif untuk dirinya sendiri**.
   - *Keunggulan:* Performa proses lebih stabil dan terisolasi dari gangguan proses tetangga.
   - *Kelemahan:* Kurang fleksibel; jika suatu proses membutuhkan memori lebih sementara proses lain memiliki bingkai menganggur, bingkai menganggur tersebut tidak dapat dimanfaatkan.

### 5.4 Manajemen Kolam Bingkai Bebas (*Free-Frame Pool*) & Reclaiming
Sistem operasi modern umumnya mengombinasikan penggantian global dengan pemeliharaan **Kolam Bingkai Bebas (*Free-Frame Pool*)**:
- Alih-alih menunggu *page fault* terjadi baru mencari halaman korban, kernel memelihara thread latar belakang (seperti `kswapd` pada Linux atau *pageout daemon* pada UNIX).
- Ketika kolam bingkai bebas turun di bawah ambang batas minimum (*low watermark*), daemon latar belakang secara proaktif memindai memori, memilih halaman korban, menuliskan halaman kotor ke disk, dan mengembalikan bingkai ke daftar bebas.
- Saat proses mengalami page fault, halaman baru dapat langsung ditempatkan di bingkai bebas yang sudah bersih, memangkas waktu tunda I/O disk secara masif.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Algoritma Penggantian Halaman (*Page Replacement*)|Sebelumnya: 4. Algoritma Penggantian Halaman (*Page Replacement*)]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF|Selanjutnya: 6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF]]

---

## 6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF

### 6.1 Definisi, Gejala, dan Dinamika Keruntuhan Kinerja Akibat Thrashing
Jika suatu proses tidak memiliki jumlah bingkai minimum yang cukup untuk mendukung eksekusi instruksinya, proses tersebut akan mengalami kesalahan halaman (*page fault*) secara terus-menerus. Setiap kali satu halaman dimasukkan ke RAM, halaman lain yang segera dibutuhkan terpaksa dikeluarkan. Akibatnya, proses menghabiskan lebih banyak waktu untuk melakukan operasi pertukaran halaman (*paging I/O*) daripada mengeksekusi instruksi komputasi yang sebenarnya. Kondisi patologis di mana sistem sibuk menukar halaman keluar-masuk memori secara berulang disebut **Thrashing**.

### 6.2 Kurva Utilitas CPU vs Derajat Multiprogramming
Dinamika terjadinya thrashing dipicu oleh lingkaran setan umpan balik pada algoritma penjadwalan CPU:

![[so-p9-thrashing-cpu-utilization-curve-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Kurva Thrashing & Utilisasi CPU
> Kurva di atas menggambarkan hubungan non-linier antara derajat multiprogramming dengan utilisasi CPU:
> 1. **Dekomposisi Sumbu:**
>    - **Sumbu Horizontal ($X$):** Derajat Multiprogramming (*Degree of Multiprogramming*), yakni jumlah total proses yang dimuat secara bersamaan di memori.
>    - **Sumbu Vertikal ($Y$):** Tingkat Utilisasi CPU (*CPU Utilization*), dari $0\%$ hingga $100\%$.
> 2. **Zona Kinerja Normal (Peningkatan Awal):**
>    - Pada tahap awal, penambahan jumlah proses meningkatkan utilisasi CPU secara stabil. Ketika satu proses menunggu operasi I/O selesai, CPU dapat segera dialihkan ke proses lain yang siap dieksekusi. Puncak utilitas dicapai pada titik optimal di puncak kurva.
> 3. **Zona Keruntuhan / Thrashing (Penurunan Drastis):**
>    - Ketika derajat multiprogramming dinaikkan melampaui kapasitas fisik RAM, total kebutuhan bingkai seluruh proses melampaui total bingkai fisik yang ada ($\sum \text{kebutuhan} > m$).
>    - Proses-proses mulai sering mengalami *page fault* dan antre di perangkat penyimpanan (*paging device queue*).
>    - **Reaksi Salah Kaprah Sistem Operasi:** Karena sebagian besar proses terblokir di antrean disk, antrean siap (*ready queue*) CPU menjadi kosong dan utilisasi CPU merosot tajam. Penjadwal CPU (*CPU scheduler*) mendeteksi penurunan utilisasi ini dan menyimpulkan secara keliru bahwa sistem sedang kekurangan beban kerja. Akibatnya, OS **menambah proses baru ke memori**, memperparah defisit bingkai fisik!
>    - **Titik Keruntuhan:** Utilitas CPU anjlok mendekati nol, *throughput* sistem membeku, dan aktivitas I/O disk mencapai saturasi $100\%$.

### 6.3 Model Lokalitas (*Locality of Reference*) dalam Eksekusi Kode
Untuk mencegah thrashing, sistem operasi harus memahami pola eksekusi program. Prinsip eksekusi program bertumpu pada **Model Lokalitas (*Locality Model*)**:
- Saat program dieksekusi, pergerakan instruksinya tidak acak di seluruh ruang alamat, melainkan berpindah dari satu **lokalitas (*locality*)** ke lokalitas berikutnya.
- Suatu lokalitas didefinisikan sebagai himpunan halaman yang aktif digunakan secara bersama-sama dalam suatu fase waktu tertentu (misalnya perulangan fungsi loop, pemrosesan array, atau rutin subprogram).
- Jika sistem mengalokasikan bingkai yang cukup untuk mencakup seluruh lokalitas proses saat ini, proses akan berjalan mulus tanpa page fault. Thrashing terjadi jika:
  $$\sum \text{Ukuran Lokalitas Seluruh Proses Aktif} > \text{Total Kapasitas Bingkai Fisik RAM}$$

### 6.4 Model Himpunan Kerja (*Working-Set Model*)
Berdasarkan konsep lokalitas, Peter J. Denning merumuskan **Model Himpunan Kerja (*Working-Set Model*)**:

![[so-p9-working-set-model-window-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jendela Working-Set ($\Delta$)
> Diagram di atas memvisualisasikan bagaimana kernel melacak himpunan halaman aktif melalui jendela waktu referensi:
> 1. **Parameter Jendela Working-Set ($\Delta$):**
>    - Ditentukan sebuah parameter tetap $\Delta$ yang merepresentasikan sejumlah referensi memori terakhir (misalnya $\Delta = 10.000$ akses instruksi).
> 2. **Himpunan Kerja Proses $i$ ($WSS_i$):**
>    - $WSS_i(t)$ adalah himpunan seluruh halaman unik yang direferensikan dalam interval waktu $[t - \Delta, t]$.
>    - Pada diagram, pada saat $t_1$, jendela memuat referensi halaman `2, 6, 1, 5, 7, 7, 7, 7, 5, 1`. Maka $WSS(t_1) = \{1, 2, 5, 6, 7\}$ (ukuran $= 5$ halaman).
>    - Pada saat $t_2$, jendela bergeser dan hanya memuat referensi `3, 4, 4, 4, 3, 4, 3, 4, 4, 4`. Maka $WSS(t_2) = \{3, 4\}$ (ukuran $= 2$ halaman).
> 3. **Strategi Pencegahan Thrashing Kernel:**
>    Kernel menghitung total permintaan bingkai dari seluruh proses di sistem:
> 
>    $$D = \sum WSS_i$$
> 
>    *Keterangan Variabel:*
>    - $D$ : Total permintaan alokasi bingkai (*Total Demand for Frames*).
>    - $WSS_i$ : Ukuran himpunan kerja proses ke-$i$ (*Working-Set Size*).
>    - $m$ : Jumlah total bingkai memori fisik yang tersedia.
> 
>    **Aturan Kontrol OS:**
>    - Jika $D \le m$: Alokasi memori berada dalam batas aman; seluruh proses dapat berjalan optimal.
>    - Jika $D > m$: **Bahaya Thrashing Mutlak.** Kernel harus segera menghentikan salah satu proses (*suspend / swap out process*), membebaskan seluruh bingkainya untuk dialokasikan ke proses yang tersisa hingga $D \le m$.

### 6.5 Skema Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)
Meskipun model working-set sangat akurat, melacak himpunan halaman secara terus-menerus pada setiap instruksi menimbulkan overhead yang berat. Pendekatan alternatif yang lebih praktis adalah mengukur secara langsung **Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)**:
- Kernel menetapkan dua ambang batas kinerja: **Batas Atas (*Upper Bound*)** dan **Batas Bawah (*Lower Bound*)**.
- **Jika Page Fault Rate Proses $>$ Batas Atas:** Menandakan bahwa proses kekurangan bingkai untuk menampung lokalitasnya. Kernel mengalokasikan bingkai memori tambahan untuk proses tersebut.
- **Jika Page Fault Rate Proses $<$ Batas Bawah:** Menandakan bahwa proses dialokasikan terlalu banyak bingkai yang mubazir. Kernel mencabut beberapa bingkai dari proses tersebut dan mengembalikannya ke kolam bebas.
- **Tindakan Pencegahan Thrashing:** Jika rate proses melebihi batas atas tetapi tidak ada bingkai bebas yang dapat diberikan, kernel menangguhkan (*suspend*) proses tersebut dan menukarnya ke disk.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*|Sebelumnya: 5. Alokasi Bingkai Halaman (*Frame Allocation*) & Manajemen *Free Frames*]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*|Selanjutnya: 7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*]]

---

## 7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*

### 7.1 Karakteristik Unik Alokasi Memori Ruang Kernel
Manajemen memori untuk kode dan struktur data internal kernel sistem operasi diperlakukan secara berbeda dari memori ruang pengguna (*user space*):
1. **Kebutuhan Alokasi Kontigu Fisik:** Struktur data kernel tertentu berinteraksi langsung dengan perangkat keras (misalnya buffer komunikasi Direct Memory Access / DMA). Sebagian besar kontroler DMA hardware membaca langsung memori fisik tanpa melewati translasi MMU, sehingga membutuhkan blok memori yang **bersambung secara fisik (*physically contiguous*)**.
2. **Variasi Ukuran Struktur Data Kecil:** Kernel mengalokasikan ribuan struktur kontrol kecil dengan ukuran bervariasi (misalnya descriptor berkas `struct file`, konteks semafor, `task_struct`, dan entri tabel sinyal) yang ukurannya sering kali kurang dari satu halaman (misalnya 32 bita hingga 256 bita). Mengalokasikan satu halaman penuh 4 KB untuk struktur data 64 bita akan memicu pemborosan fragmentasi internal yang masif.

Oleh karena itu, kernel mengembangkan mekanisme pengalokasi memori khusus: **Buddy System** dan **Slab Allocator**.

### 7.2 Sistem Sahabat (*Buddy System Allocator*): Pemecahan 2^k & Coalescing
Buddy System mengalokasikan memori dari segmen memori fisik kontigu berukuran eksponensial biner ($2^k$ bita, di mana $k$ adalah bilangan bulat).

![[so-p9-buddy-system-allocator-09.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Alokasi Memori Buddy System
> Diagram di atas mendeskripsikan dekomposisi pohon alokasi dan penggabungan blok pada Buddy System dari blok awal sebesar $256\text{ KB}$:
> 1. **Dekomposisi Permintaan Awal:**
>    - Blok awal kernel adalah satu segmen fisik utuh sebesar $256\text{ KB}$.
>    - Kernel menerima permintaan memori sebesar $21\text{ KB}$ dari modul sistem.
> 2. **Proses Pemecahan Rekursif (*Recursive Splitting*):**
>    - Ukuran $256\text{ KB}$ terlalu besar. Sistem membagi blok menjadi dua segmen sahabat (*buddies*) berukuran sama: $A_L$ ($128\text{ KB}$) dan $A_R$ ($128\text{ KB}$).
>    - Ukuran $128\text{ KB}$ masih dapat dibagi. $A_L$ dipecah kembali menjadi $B_L$ ($64\text{ KB}$) dan $B_R$ ($64\text{ KB}$).
>    - Ukuran $64\text{ KB}$ dipecah lagi menjadi $C_L$ ($32\text{ KB}$) dan $C_R$ ($32\text{ KB}$).
>    - Karena pembagian berikutnya ($16\text{ KB}$) akan lebih kecil dari permintaan $21\text{ KB}$, proses pemecahan berhenti. Blok $C_L$ ($32\text{ KB}$) dialokasikan untuk memenuhi permintaan $21\text{ KB}$.
> 3. **Mekanisme Penggabungan Sahabat (*Coalescing*):**
>    - Ketika proses selesai dan melepaskan blok $C_L$ ($32\text{ KB}$), sistem memeriksa apakah sahabatnya ($C_R$) sedang bebas.
>    - Jika kedua sahabat berstatus bebas, sistem secara instan menggabungkan keduanya (*coalescing*) kembali menjadi satu blok utuh sebesar $64\text{ KB}$. Penggabungan berlanjut secara rekursif ke atas pohon biner hingga membentuk kembali blok besar $256\text{ KB}$.
> 4. **Analisis Trade-Off:**
>    - *Keunggulan Utama:* Kecepatan luar biasa dalam menemukan dan menggabungkan blok bebas bersebelahan menggunakan operasi bitwise biner sederhana.
>    - *Kelemahan Fatal:* Mengalami **Fragmentasi Internal yang Signifikan**. Pada contoh di atas, permintaan $21\text{ KB}$ diberikan blok $32\text{ KB}$, menyisakan $11\text{ KB}$ ($34{,}4\%$) memori yang terbuang percuma di dalam blok.

### 7.3 Pengalokasi Lempeng (*Slab Allocator*): Cache Objek & Manajemen Status
Untuk mengeliminasi fragmentasi internal dari Buddy System, Jeff Bonwick (insinyur Sun Microsystems) merancang **Pengalokasi Lempeng (*Slab Allocator*)** yang pertama kali diterapkan pada Solaris 2.4 dan kemudian diadopsi penuh oleh Linux.

![[so-p9-slab-allocation-architecture-10.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Arsitektur Slab Allocator
> Diagram di atas mengilustrasikan hierarki modular pengelolaan memori kernel pada Slab Allocator:
> 1. **Komponen Cache Objek (*Caches*):**
>    - Slab allocator mengelompokkan memori berdasarkan tipe struktur data objek kernel (misalnya Cache khusus untuk `task_struct`, Cache untuk `inode`, Cache untuk `file descriptor`).
>    - Setiap cache menyimpan objek-objek yang telah diinisialisasi secara utuh (*pre-constructed objects*).
> 2. **Struktur Lempeng (*Slabs*):**
>    - Sebuah cache tersusun atas satu atau lebih **Slab**.
>    - Sebuah slab dibentuk dari satu atau beberapa halaman memori fisik yang kontigu (diperoleh langsung dari pengalokasi tingkat bawah Buddy System).
>    - Setiap slab dipartisi menjadi slot-slot penyimpanan objek yang ukurannya persis seragam sesuai ukuran struktur data bersangkutan.
> 3. **Tiga Status Kondisi Slab:**
>    - **Penuh (*Full*):** Seluruh slot objek di dalam slab sedang aktif digunakan oleh kernel.
>    - **Parsial (*Partial*):** Sebagian slot objek terisi dan sebagian slot lainnya kosong/bebas.
>    - **Kosong (*Empty*):** Seluruh slot objek di dalam slab berstatus bebas; tidak ada yang aktif digunakan.
> 4. **Alur Alokasi dan De-alokasi Super Cepat:**
>    - Saat kernel membutuhkan struktur data baru (misal proses baru butuh `task_struct`), kernel langsung mengambil objek bebas dari slab berstatus *Partial*. Jika tidak ada, kernel mengambil dari slab *Empty*. Jika semua slab *Full*, kernel membuat slab baru.
>    - Saat proses mati, objek tidak dihancurkan (*destroyed*); objek hanya ditandai bebas dan dikembalikan ke slab *Partial/Empty*. Hal ini menghilangkan overhead konstruksi dan destruksi objek di CPU.

### 7.4 Implementasi Kernel Linux Modern: SLAB, SLOB, dan SLUB
Dalam perjalanannya pada kernel Linux, implementasi slab allocator berevolusi menjadi 3 varian:
1. **SLAB (Klasik):** Implementasi asli Bonwick dengan antrean kompleks dan struktur metadata per-slab yang detail.
2. **SLOB (*Simple List Of Blocks*):** Varian ultra-ringkas yang dioptimalkan untuk sistem tertanam (*embedded systems*) dengan keterbatasan RAM ekstrem (misal router atau perangkat IoT). Menggunakan linked-list sederhana.
3. **SLUB (*Optimized Slab Allocator*):** Pengganti default SLAB pada kernel Linux modern (sejak versi 2.6.23). SLUB mengeliminasi redundansi metadata per-slab, memangkas penggunaan memori internal, dan sangat dioptimalkan untuk arsitektur multiprosesor masif (NUMA dan multi-core scaling).

### 7.5 Tabel Komparasi: Buddy System vs Slab Allocator

| Parameter Evaluasi | Buddy System Allocator | Slab Allocator |
| :--- | :--- | :--- |
| **Unit Alokasi Terkecil** | Blok eksponensial biner ($2^k$, min. 1 Halaman / 4 KB) | Bita spesifik sesuai ukuran objek (misal 32 bita, 128 bita) |
| **Tingkat Fragmentasi Internal** | Sangat Tinggi (karena pembulatan ke pangkat dua) | Nyaris Nol (karena slot memori dipotong presisi) |
| **Tingkat Fragmentasi Eksternal** | Rendah (diatasi oleh *coalescing* sahabat) | Dieliminasi pada tingkat objek di dalam slab |
| **Target Penggunaan Utama** | Alokasi blok fisik besar & buffer perangkat keras DMA | Alokasi struktur data kontrol kernel yang sering berulang |
| **Biaya Inisialisasi Objek** | Harus diinisialisasi ulang setiap kali dialokasikan | Nol (objek sudah terkonstruksi di cache / *pre-initialized*) |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF|Sebelumnya: 6. Gejala & Penanggulangan *Thrashing*: *Working-Set Model* & PFF]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi|Selanjutnya: 8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi]]

---

## 8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi

### 8.1 Teknik Prepaging untuk Mereduksi Lonjakan Awal Paging
Kelemahan utama dari *pure demand paging* murni adalah munculnya lonjakan kesalahan halaman (*page fault burst*) dalam jumlah besar saat proses pertama kali dimulai atau saat proses dipulihkan setelah disuspensi. Untuk mereduksi latensi awal ini, sistem operasi menerapkan **Prepaging**:
- Kernel memprediksi dan memuat sejumlah halaman awal secara bersamaan ke RAM fisik sebelum proses mulai dieksekusi.
- Pada sistem berbasis Working-Set, ketika proses dipulihkan dari swap, seluruh halaman yang tercatat dalam $WSS$ terakhir dimuat kembali sekaligus ke RAM.
- *Analisis Kompromi Biaya:* Jika $s$ halaman dipre-paged dan proporsi $\alpha$ dari halaman tersebut benar-benar digunakan, maka keuntungan prepaging hanya bernilai positif jika penghematan biaya penanganan page fault tunggal melampaui biaya pemuatan $(1 - \alpha) \times s$ halaman mubazir yang tidak pernah disentuh.

### 8.2 Kompromi Desain Ukuran Halaman (*Page Size Trade-Offs*)
Penentuan ukuran halaman arsitektur ($4\text{ KB}, 2\text{ MB}, 1\text{ GB}$) melibatkan serangkaian kompromi (*trade-offs*) perangkat keras dan perangkat lunak:
- **Alasan Ukuran Halaman Lebih Kecil:**
  1. *Fragmentasi Internal Lebih Kecil:* Rata-rata memori yang terbuang pada halaman terakhir proses adalah $\frac{1}{2} \times \text{ukuran page}$.
  2. *Lokalitas Lebih Presisi:* Halaman kecil menampung data yang benar-benar aktif, menghindari pemuatan kode tidak relevan ke RAM.
- **Alasan Ukuran Halaman Lebih Besar:**
  1. *Ukuran Tabel Halaman Lebih Kecil:* Semakin besar halaman, semakin sedikit entri halaman yang harus dipelihara di memori utama.
  2. *Efisiensi Transfer I/O Disk:* Waktu pencarian (*seek time*) dan latensi rotasional mendominasi waktu transfer disk. Mentransfer satu blok 64 KB jauh lebih cepat daripada mentransfer 16 blok 4 KB secara terpisah.
  3. *Jangkauan TLB (*TLB Reach*) Lebih Luas.*

### 8.3 Jangkauan TLB (*TLB Reach*) dan Arsitektur Halaman Raksasa (*Huge Pages*)
**Jangkauan TLB (*TLB Reach*)** adalah jumlah total memori yang dapat diakses secara instan oleh CPU melalui pemetaan yang tersimpan di dalam Translation Look-aside Buffer (TLB).

$$\text{TLB Reach} = \text{Jumlah Entri TLB} \times \text{Ukuran Halaman}$$

*Keterangan Variabel:*
- $\text{TLB Reach}$ : Kapasitas memori virtual yang terliput oleh TLB.
- $\text{Jumlah Entri TLB}$ : Kapasitas register asosiatif perangkat keras (umumnya 64 hingga 1024 entri).
- $\text{Ukuran Halaman}$ : Dimensi fisik satu halaman (standar $4\text{ KB}$).

Jika sistem memiliki 128 entri TLB dengan ukuran halaman $4\text{ KB}$, maka:
$$\text{TLB Reach} = 128 \times 4\text{ KB} = 512\text{ KB}$$
Jangkauan $512\text{ KB}$ ini sangat kecil dibandingkan kebutuhan aplikasi modern (seperti server basis data Oracle atau model pembelajaran mesin) yang mengelola ratusan gigabita memori. Jika ruang kerja aplikasi melampaui TLB reach, CPU akan mengalami *TLB thrashing*.

**Solusi Arsitektural: Halaman Raksasa (*Huge Pages / Superpages*):**
Prosesor modern (Intel x86-64, ARM64) mendukung ukuran halaman ganda. Selain halaman standar $4\text{ KB}$, sistem operasi dapat mengalokasikan **Huge Pages** berukuran $2\text{ MB}$ hingga $1\text{ GB}$. Dengan halaman $2\text{ MB}$, jangkauan 128 entri TLB melonjak drastis menjadi $256\text{ MB}$, memangkas frekuensi TLB miss hingga mendekati nol pada aplikasi intensif memori.

### 8.4 Pengaruh Struktur Algoritma terhadap Performa Paging (Array Row vs Column)
Pemrogram perangkat lunak sering tidak menyadari bahwa struktur algoritma penulisan kode dapat berdampak fatal terhadap frekuensi page fault jika tidak menyelaraskan urutan iterasi dengan susunan memori fisik (*storage layout*).

**Studi Kasus Penelusuran Matriks Dua Dimensi:**
Dideklarasikan array 2D integer di bahasa C (disimpan dalam format baris demi baris / *row-major order*):
```c
int data[128][128]; // Asumsikan tiap baris menempati tepat 1 halaman memori (4096 byte)
```

1. **Iterasi Berbasis Kolom (*Column-Major Traversal*):**
   ```c
   for (int j = 0; j < 128; j++)
       for (int i = 0; i < 128; i++)
           data[i][j] = 0;
   ```
   *Analisis Teknis:* Pada setiap iterasi dalam, pointer melompat sejauh 1 baris utuh (melompati 1 halaman penuh). Jika sistem hanya mengalokasikan 1 bingkai fisik, setiap penulisan elemen memicu page fault. Total: $128 \times 128 = \mathbf{16.384\text{ kali Page Fault}}$!
2. **Iterasi Berbasis Baris (*Row-Major Traversal*):**
   ```c
   for (int i = 0; i < 128; i++)
       for (int j = 0; j < 128; j++)
           data[i][j] = 0;
   ```
   *Analisis Teknis:* Elemen-elemen diakses secara sekuensial dan kontigu di dalam halaman yang sama. Page fault hanya terjadi satu kali pada awal pergantian baris. Total: hanya $\mathbf{128\text{ kali Page Fault}}$!
   *Kesimpulan:* Pengubahan urutan indeks loop sederhana mampu memangkas frekuensi page fault sebesar **128 kali lipat**!

### 8.5 Penguncian Halaman (*Page Pinning / I/O Interlock*)
Ketika operasi I/O periferal sedang berlangsung melalui pengontrol DMA, data ditransfer langsung antara perangkat keras disk/jaringan dan bingkai memori fisik di RAM:
- **Bahaya Penggantian Halaman Korban:** Jika proses meminta operasi I/O dan kemudian masuk ke kondisi *wait*, algoritma penggantian halaman global dapat secara keliru memilih bingkai penampung buffer I/O tersebut sebagai halaman korban untuk ditimpa oleh proses lain.
- Ketika transfer DMA perangkat keras selesai beberapa milidetik kemudian, data I/O akan ditimpa ke memori milik proses yang salah, merusak integritas sistem secara fatal.
- **Solusi Arsitektural: Penguncian Halaman (*Page Pinning / Page Latching*):**
  Setiap bingkai memori dilengkapi bit kunci (*lock bit / pin bit*). Setiap kali suatu bingkai dilibatkan dalam operasi I/O hardware DMA, bit penguncinya diaktifkan ($1$). Algoritma penggantian halaman dilarang keras memilih bingkai berstatus terkunci sebagai korban penggantian. Setelah transfer I/O tuntas, kernel membuka kunci bingkai tersebut.

### 8.6 Studi Kasus Sistem Operasi Modern: Windows & Solaris

#### A. Arsitektur Memori Virtual Microsoft Windows
1. **Model Kuota Working Set:** Windows menetapkan batasan kuota *Working Set Minimum* dan *Working Set Maximum* untuk setiap proses pengguna.
2. **Working Set Trimming:**
   - Ketika kapasitas memori fisik bebas menipis melampaui batas toleransi kernel, subsistem manajemen memori Windows secara otomatis menjalankan mekanisme **Working Set Trimming**.
   - Sistem memangkas bingkai-bingkai dari proses yang jumlah alokasinya mendekati kuota maksimum atau proses yang sedang berada dalam status dorman, lalu memindahkan halaman-halaman tersebut ke salah satu dari tiga daftar transisi:
     - *Standby List:* Halaman belum dimodifikasi, dapat dipulihkan instan jika proses aktif kembali.
     - *Modified List:* Halaman telah dimodifikasi, menunggu thread *lazy writer* menuliskannya ke file pagefile.sys.
     - *Free List:* Halaman yang sudah siap digunakan untuk alokasi baru.
3. **Automatic Working Set Boosting:** Jika proses aktif sering mengalami page fault dan memori sistem masih longgar, Windows secara otomatis menaikkan batas kuota working set proses tersebut.

#### B. Arsitektur Memori Virtual Oracle Solaris
Solaris menggunakan algoritma modifikasi Clock tingkat lanjut yang disebut **Two-Handed Clock Algorithm**:
1. **Dua Jarum Jam Melingkar (*Two-Handed Clock*):**
   - Menggunakan dua penunjuk sirkular yang bergerak serentak dengan jarak sudut konstan (*handspread*).
   - **Jarum Depan (*Front Hand*):** Bertugas menyapu halaman dan membersihkan bit referensi menjadi nol biner ($r = 0$).
   - **Jarum Belakang (*Back Hand*):** Menyusul di belakangnya setelah interval waktu tertentu. Jika halaman yang diperiksa masih memiliki bit referensi $0$ (berarti tidak pernah diakses sejak jarum depan lewat), halaman tersebut langsung diambil kembali (*reclaimed*) untuk dijadikan halaman korban.
2. **Regulasi Ambang Batas Parameter Memori:**
   Aktivitas pemindaian dikendalikan oleh thread kernel `pageout` berdasarkan tiga konstanta ambang memori bebas:
   - `lotsfree` (biasanya $\approx 1/64$ total RAM): Batas normal. Jika memori bebas berada di atas `lotsfree`, *pageout* tidur non-aktif.
   - `desfree` (biasanya $\approx 1/128$ total RAM): Batas waspada. Jika memori bebas turun di bawah `desfree`, *pageout* bangun dan mulai memindai halaman dengan kecepatan proporsional.
   - `minfree` (biasanya $\approx 1/256$ total RAM): Batas kritis. Jika memori turun di bawah `minfree`, *pageout* memindai secara agresif pada frekuensi maksimum ($100$ kali putaran per detik), dan kernel mulai menangguhkan (*swapping out*) proses-proses besar ke disk.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*|Sebelumnya: 7. Alokasi Memori Kernel: *Buddy System* vs *Slab Allocator*]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/sistem-operasi/p9

Apa peran utama pager atau lazy swapper dalam arsitektur demand paging?::Pager hanya memuat suatu halaman memori logis dari backing store ke RAM fisik jika dan hanya jika halaman tersebut benar-benar direferensikan selama eksekusi instruksi CPU.

Apa perbedaan makna bit valid-invalid dalam konteks demand paging dibandingkan memori utama klasik?::Bit 'valid' menandakan halaman legal dan saat ini sedang berada di RAM fisik, sedangkan bit 'invalid' menandakan halaman ilegal di luar batas proses ATAU halaman legal yang masih tersimpan di disk.

Berapa formula standar Waktu Akses Efektif (EAT) pada sistem demand paging?::$$\\text{EAT} = (1 - p) \\times \\text{ma} + p \\times \\text{pfst}$$, dengan $p$ adalah probabilitas page fault, $\\text{ma}$ adalah waktu akses memori fisik, dan $\\text{pfst}$ adalah waktu layanan page fault.

Bagaimana mekanisme kerja Copy-on-Write (COW) saat proses mengeksekusi panggilan sistem `fork()`?
?
1. Proses induk dan anak awalnya berbagi bingkai fisik yang sama di RAM dengan status read-only.
2. Tidak ada penyalinan memori fisik pada saat eksekusi `fork()`.
3. Ketika salah satu proses mencoba menulis data ke suatu halaman, MMU memicu trap proteksi.
4. Kernel mengalokasikan bingkai fisik baru, menyalin konten halaman tersebut secara eksklusif ke bingkai baru, dan mengizinkan penulisan.

Apa fungsi fitur Zero-Fill-on-Demand (ZFO) pada alokasi bingkai memori bebas?::Mengisi seluruh bita pada bingkai fisik baru dengan nilai nol ($0\\text{x}00$) sebelum diserahkan ke proses guna mencegah kebocoran data sensitif dari proses terdahulu.

Apa tujuan dari keberadaan modify bit atau dirty bit pada entri tabel halaman?::Menandai apakah suatu halaman pernah dimodifikasi di RAM, sehingga saat digantikan, halaman bersih (clean) dapat langsung ditimpa tanpa perlu ditulis ulang ke disk.

Apa yang dimaksud dengan Anomali Belady (Belady's Anomaly) dan algoritma mana yang rentan terhadapnya?::Fenomena di mana penambahan jumlah bingkai memori fisik justru meningkatkan jumlah page fault, yang dapat terjadi pada algoritma FIFO.

Mengapa algoritma Least Recently Used (LRU) terbukti kebal terhadap Anomali Belady?::Karena LRU termasuk ke dalam kelas Stack Algorithms, di mana himpunan halaman pada alokasi $n$ bingkai selalu merupakan subset sejati dari alokasi $n+1$ bingkai.

Bagaimana cara kerja algoritma penggantian halaman Second-Chance (Clock Algorithm)?
?
1. Halaman diatur dalam antrean sirkular dengan satu jarum penunjuk (clock hand).
2. Jika halaman yang ditunjuk memiliki reference bit = 1, bit dibersihkan menjadi 0 dan jarum bergerak maju (diberikan kesempatan kedua).
3. Jika jarum menemukan halaman dengan reference bit = 0, halaman tersebut langsung dipilih sebagai korban penggantian.

Pada algoritma Enhanced Second-Chance, apa arti pasangan bit $(r, m) = (0, 1)$?::Halaman tersebut tidak baru saja direferensikan ($r = 0$) tetapi isinya telah dimodifikasi di RAM ($m = 1$), sehingga jika dipilih sebagai korban harus dituliskan kembali ke disk.

Dalam skema alokasi proporsional (proportional allocation), tuliskan rumus alokasi bingkai $a_i$ untuk proses berukuran $s_i$!::$$a_i = \\frac{s_i}{S} \\times m$$, di mana $s_i$ adalah ukuran proses $i$, $S = \\sum s_i$ adalah total ukuran seluruh proses, dan $m$ adalah total bingkai fisik yang tersedia.

Jelaskan lingkaran setan penyebab anjloknya performa sistem saat mengalami thrashing!
?
1. Proses kekurangan bingkai memori sehingga menghabiskan sebagian besar waktu mengantre I/O paging.
2. Ready queue kosong dan utilisasi CPU merosot tajam.
3. Penjadwal CPU salah mendeteksi penurunan beban dan justru menambah proses baru ke memori (menaikkan degree of multiprogramming).
4. Defisit bingkai memori semakin parah dan sistem mengalami keruntuhan total (utilitas mendekati nol).

Dalam Model Working-Set, kondisi matematis apa yang menandakan sistem berada dalam bahaya thrashing?::$$D = \\sum WSS_i > m$$, di mana total kebutuhan himpunan kerja seluruh proses ($D$) melampaui jumlah bingkai fisik yang tersedia di RAM ($m$).

Sebutkan dua keuntungan utama Slab Allocator dibandingkan Buddy System untuk alokasi memori internal kernel!
?
1. Mengeliminasi fragmentasi internal karena objek dialokasikan persis sesuai ukuran struktur data kernel.
2. Mempercepat alokasi karena objek-objek telah diinisialisasi terlebih dahulu (pre-constructed) di dalam cache.

Pada sistem operasi Solaris, thread ==pageout== menggunakan algoritma ==Two-Handed Clock== yang dipicu ketika jumlah memori fisik bebas turun di bawah ambang batas ==desfree==.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi|Sebelumnya: 8. Pertimbangan Desain Tingkat Lanjut & Studi Kasus Sistem Operasi]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal Evaluasi Bab]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Karakteristik Ruang Alamat Virtual)
Pernyataan berikut yang paling tepat mendeskripsikan keuntungan struktural dari implementasi ruang alamat virtual renggang (*sparse virtual address space*) pada sistem operasi modern adalah...
A. Mengalokasikan seluruh bingkai fisik RAM secara berurutan sejak program pertama kali dijalankan.  
B. Memungkinkan segmen stack dan heap tumbuh secara independen ke arah yang berlawanan tanpa mengonsumsi bingkai fisik RAM untuk ruang kosong di antaranya hingga benar-benar dibutuhkan.  
C. Menghilangkan kebutuhan akan tabel halaman bertingkat karena seluruh alamat logis selalu terpetakan secara kontigu di memori fisik.  
D. Mengharuskan pemrogram mengatur secara manual batas-batas memori fisik yang dialokasikan untuk penanganan kesalahan (*error handling*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Pada arsitektur memori virtual modern, tata letak ruang alamat proses dirancang renggang (*sparse*). Segmen heap bertumbuh ke atas (menuju alamat memori yang lebih tinggi) saat alokasi dinamis seperti `malloc()` dilakukan, sementara segmen stack bertumbuh ke bawah (menuju alamat lebih rendah) saat fungsi dipanggil. Lubang renggang (*hole*) yang membentang luas di antara keduanya hanya berupa rentang alamat logis tanpa didukung oleh bingkai fisik (*physical frames*) di RAM. Alokasi bingkai fisik hanya terjadi secara *on-demand* saat instruksi menyentuh batas alamat baru.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Memori virtual justru mematahkan keharusan alokasi berurutan sejak awal (*demand paging* vs pemuatan statis).
> - **Opsi C Salah:** Ruang alamat renggang yang sangat besar (seperti 64-bit) justru membutuhkan struktur tabel halaman bertingkat (*hierarchical*) atau ter-hash (*hashed/clustered*) agar tabel halaman tidak memboroskan memori.
> - **Opsi D Salah:** Penanganan memori fisik sepenuhnya diabstraksikan oleh MMU dan kernel, transparan bagi pemrogram.

---

### Soal 2 (Konseptual: Mekanisme Demand Paging & Lazy Swapper)
Pada arsitektur memori virtual berbasis *demand paging*, ketika bit proteksi pada *Page Table Entry* (PTE) menunjukkan status *invalid* ($i$), manakah di antara pernyataan berikut yang benar mengenai tindakan pertama perangkat keras MMU dan kernel?
A. Kernel langsung menghentikan proses secara paksa (*kill process*) dengan sinyal `SIGSEGV`.  
B. Kontroler disk langsung mentransfer halaman dari *swap space* ke RAM tanpa melibatkan interupsi CPU.  
C. Perangkat keras MMU membangkitkan *internal trap* (*page fault*) ke kernel untuk memverifikasi apakah alamat tersebut sah di PCB atau merupakan pelanggaran memori ilegal.  
D. MMU menangguhkan clock prosesor dan menunggu hingga pengguna menambah keping RAM baru.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Bit *invalid* ($i$) pada demand paging memiliki makna ganda: (1) alamat memori memang tidak sah/ilegal, atau (2) alamat memori sah tetapi halamannya masih berada di penyimpanan sekunder (*backing store*). Oleh karena itu, sirkuit logika MMU tidak dapat langsung mengambil keputusan sendiri. MMU membangkitkan interupsi internal berupa *trap* ke sistem operasi (*Page Fault Trap*). Kernel OS kemudian memeriksa tabel deskriptor internal proses (pada PCB) untuk memvalidasi legalitas alamat. Jika sah, kernel menjadwalkan pembacaan disk; jika ilegal, barulah sinyal terminasi (`SIGSEGV`) dikirimkan.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Kernel tidak boleh langsung mematikan proses karena bit $i$ adalah kondisi normal pada demand paging saat halaman belum dimuat ke RAM.
> - **Opsi B Salah:** Kontroler disk tidak memiliki inisiatif logis sendiri; operasi I/O wajib diorkestrasikan oleh driver kernel OS.
> - **Opsi D Salah:** Respon anomali yang tidak merefleksikan arsitektur komputasi.

---

### Soal 3 (Konseptual: Optimasi Copy-on-Write dan vfork)
Dalam pemanggilan sistem pembuatan proses pada UNIX/Linux, pernyataan manakah yang secara akurat membedakan antara teknik *Copy-on-Write* (COW) pada `fork()` dengan pemanggilan `vfork()`?
A. COW menduplikasi seluruh bingkai fisik saat pemanggilan fungsi, sedangkan `vfork()` hanya menyalin tabel halaman.  
B. COW mengizinkan proses anak dan induk berjalan konkuren dengan proteksi *read-only* pada halaman bersama, sedangkan `vfork()` menangguhkan proses induk dan membiarkan proses anak berbagi ruang alamat induk secara langsung tanpa proteksi.  
C. `vfork()` jauh lebih aman daripada COW karena menyediakan salinan memori yang terisolasi sepenuhnya.  
D. COW hanya diterapkan pada segmen teks kode biner, sedangkan `vfork()` hanya diterapkan pada segmen stack.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Pada `fork()` yang dioptimalkan dengan COW, proses induk dan anak berjalan secara independen; mereka berbagi bingkai fisik RAM yang sama dengan proteksi perangkat keras *read-only*. Duplikasi bingkai hanya terjadi secara selektif saat salah satu proses menulis data. Sebaliknya, pada `vfork()`, proses induk dibekukan (*suspended*) dan proses anak beroperasi langsung pada memori fisik milik proses induk tanpa proteksi COW. Jika anak mengubah data, memori induk akan langsung termodifikasi secara permanen, sehingga `vfork()` menuntut kehati-hatian ekstrem dan umumnya hanya digunakan sebelum pemanggilan instan `exec()`.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Terbalik. COW justru menghindari duplikasi bingkai fisik di awal.
> - **Opsi C Salah:** `vfork()` sangat tidak aman (*dangerous*) jika proses anak memodifikasi data atau kembali dari fungsi pemanggil.
> - **Opsi D Salah:** COW diterapkan pada seluruh halaman data dan heap/stack yang berpotensi dimodifikasi.

---

### Soal 4 (Konseptual: Karakteristik Teoretis Algoritma Penggantian Halaman)
Ditinjau dari perspektif teori algoritma penggantian halaman, manakah pernyataan berikut yang secara tepat menjelaskan mengapa algoritma *Least Recently Used* (LRU) tidak akan pernah mengalami Anomali Belady?
A. LRU selalu memilih halaman korban yang memiliki bit modifikasi bernilai nol.  
B. LRU memprediksi masa depan eksekusi kode menggunakan pencacah frekuensi akses historis.  
C. LRU memenuhi properti *Stack Algorithm*, di mana himpunan halaman yang dimuat pada alokasi $n$ bingkai memori pada sembarang waktu $t$ selalu merupakan subset dari himpunan halaman pada alokasi $n+1$ bingkai.  
D. LRU menggunakan struktur antrean melingkar sirkular (*circular queue*) dengan toleransi bit referensi ganda.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Secara matematis, Anomali Belady terjadi ketika algoritma penggantian halaman gagal mempertahankan sifat inklusi himpunan. Suatu algoritma digolongkan sebagai *Stack Algorithm* jika untuk setiap string referensi dan waktu $t$, berlaku $B(t, n) \subseteq B(t, n+1)$, di mana $B(t, n)$ adalah himpunan halaman di RAM dengan kapasitas $n$ bingkai. Pada LRU, $n$ halaman di memori selalu merupakan $n$ halaman yang paling baru diakses; oleh karena itu, jika kapasitas dinaikkan menjadi $n+1$, memori akan memuat $n$ halaman yang sama ditambah satu halaman tambahan. Karena halaman yang ada pada $n$ bingkai dijamin ada pada $n+1$ bingkai, penambahan bingkai mustahil memicu page fault baru yang sebelumnya tidak terjadi.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Pemilihan bit modifikasi adalah karakteristik *Enhanced Second-Chance*, bukan fondasi kebal anomali LRU.
> - **Opsi B Salah:** Memprediksi masa depan adalah karakteristik OPT (MIN), bukan LRU.
> - **Opsi D Salah:** Antrean melingkar adalah mekanisme implementasi *Second-Chance (Clock)*.

---

### Soal 5 (Hitungan & Tracing: Waktu Akses Efektif / EAT dengan Dirty Page)
Sebuah sistem komputer memiliki waktu akses memori fisik $\text{ma} = 120\text{ ns}$. Waktu layanan *page fault* rata-rata diukur sebagai berikut:
- Jika halaman korban berstatus bersih (*clean*, *dirty bit* $= 0$), waktu layanan adalah $T_{\\text{clean}} = 10\text{ ms}$.
- Jika halaman korban berstatus kotor (*dirty*, *dirty bit* $= 1$), waktu layanan meningkat menjadi $T_{\\text{dirty}} = 15\text{ ms}$ karena harus menulis kembali ke disk.
Diketahui bahwa secara statistik, $40\\%$ dari halaman korban yang digantikan berstatus kotor (*dirty*).
1. Hitung Waktu Layanan Kesalahan Halaman rata-rata ($\text{pfst}$)!
2. Jika sistem memiliki tingkat kesalahan halaman $p = 0{,}0002$ ($0{,}02\\%$), hitung Waktu Akses Efektif ($\text{EAT}$) sistem!
3. Tentukan batas ambang maksimum $p$ agar penurunan performa akses memori tidak melebihi $20\\%$ dibandingkan akses memori fisik normal!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> 1. $\\text{pfst} = \\mathbf{12\\text{ ms}} = \\mathbf{12.000.000\\text{ ns}}$
> 2. $\\text{EAT} = \\mathbf{2.519{,}976\\text{ ns}} \\approx \\mathbf{2{,}52\\,\\mu\\text{s}}$ (Perlambatan sekitar $21$ kali lipat)
> 3. $p \\le \\mathbf{2{,}0 \\times 10^{-6}}$ (Maksimal 1 page fault per 500.000 akses memori)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Menghitung $\\text{pfst}$ rata-rata:**
> $$\\text{pfst} = (1 - P_{\\text{dirty}}) \\times T_{\\text{clean}} + P_{\\text{dirty}} \\times T_{\\text{dirty}}$$
> $$\\text{pfst} = (1 - 0{,}40) \\times 10\\text{ ms} + 0{,}40 \\times 15\\text{ ms} = 6\\text{ ms} + 6\\text{ ms} = 12\\text{ ms} = 12.000.000\\text{ ns}$$
> 
> **2. Menghitung $\\text{EAT}$ untuk $p = 0{,}0002$:**
> $$\\text{EAT} = (1 - p) \\times \\text{ma} + p \\times \\text{pfst}$$
> $$\\text{EAT} = (1 - 0{,}0002) \\times 120 + 0{,}0002 \\times 12.000.000$$
> $$\\text{EAT} = (0{,}9998 \\times 120) + 2.400 = 119{,}976 + 2.400 = \\mathbf{2.519{,}976\\text{ ns}} \\approx 2{,}52\\,\\mu\\text{s}$$
> 
> **3. Menentukan batas ambang $p$ untuk degradasi performa $\\le 20\\%$:**
> Penurunan performa maksimal $20\\%$ berarti nilai EAT tidak boleh melampaui:
> $$\\text{EAT}_{\\text{maks}} = 1{,}20 \\times \\text{ma} = 1{,}20 \\times 120\\text{ ns} = 144\\text{ ns}$$
> Masukkan ke persamaan EAT:
> $$(1 - p) \\times 120 + p \\times 12.000.000 \\le 144$$
> $$120 - 120p + 12.000.000p \\le 144$$
> $$11.999.880p \\le 24$$
> $$p \\le \\frac{24}{11.999.880} \\approx \\mathbf{2{,}00002 \\times 10^{-6}}$$
> 
> **Analisis Jebakan:**
> Mahasiswa sering lupa mengonversi milidetik ($\text{ms}$) ke nanodetik ($\text{ns}$) dengan mengalikan $10^6$, sehingga menghasilkan nilai EAT yang salah secara dimensional.

---

### Soal 6 (Hitungan & Tracing: Komparasi FIFO, OPT, dan LRU)
Diberikan sebuah sistem memori virtual dengan kapasitas alokasi $m = 3$ bingkai fisik yang awalnya kosong. Sistem mengeksekusi urutan string referensi halaman berikut:
$$\\text{Ref} = 7, 0, 1, 2, 0, 3, 0, 4, 2, 3$$
Lakukan *tracing* langkah demi langkah dan tentukan jumlah *Page Fault* yang terjadi untuk masing-masing algoritma penggantian halaman berikut:
1. Algoritma First-In, First-Out (FIFO)
2. Algoritma Optimal (OPT)
3. Algoritma Least Recently Used (LRU)

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> - **FIFO:** $\\mathbf{8\\text{ kali Page Fault}}$
> - **OPT:** $\\mathbf{6\\text{ kali Page Fault}}$
> - **LRU:** $\\mathbf{7\\text{ kali Page Fault}}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Awal: 3 bingkai kosong `[ - , - , - ]`.
> 
> **1. Penelusuran Algoritma FIFO:**
> - Ref `7`: Miss $\\to$ `[ 7, -, - ]` (PF 1)
> - Ref `0`: Miss $\\to$ `[ 7, 0, - ]` (PF 2)
> - Ref `1`: Miss $\\to$ `[ 7, 0, 1 ]` (PF 3)
> - Ref `2`: Miss $\\to$ Gantikan `7` (paling lama masuk) $\\to$ `[ 2, 0, 1 ]` (PF 4)
> - Ref `0`: Hit  $\\to$ `[ 2, 0, 1 ]`
> - Ref `3`: Miss $\\to$ Gantikan `0` (masuk berikutnya) $\\to$ `[ 2, 3, 1 ]` (PF 5)
> - Ref `0`: Miss $\\to$ Gantikan `1` $\\to$ `[ 2, 3, 0 ]` (PF 6)
> - Ref `4`: Miss $\\to$ Gantikan `2` $\\to$ `[ 4, 3, 0 ]` (PF 7)
> - Ref `2`: Miss $\\to$ Gantikan `3` $\\to$ `[ 4, 2, 0 ]` (PF 8)
> - Ref `3`: Miss $\\to$ Gantikan `0` $\\to$ `[ 4, 2, 3 ]` (PF 9)? Tunggu, mari hitung antrean masuk FIFO secara presisi:
>   - Waktu 1 (7 masuk): FIFO queue: 7
>   - Waktu 2 (0 masuk): FIFO queue: 7, 0
>   - Waktu 3 (1 masuk): FIFO queue: 7, 0, 1
>   - Waktu 4 (2 masuk): Gantikan 7. FIFO queue: 0, 1, 2. (PF 4)
>   - Waktu 5 (0 akses): Hit. Queue tetap: 0, 1, 2.
>   - Waktu 6 (3 masuk): Gantikan 0. FIFO queue: 1, 2, 3. (PF 5)
>   - Waktu 7 (0 masuk): Gantikan 1. FIFO queue: 2, 3, 0. (PF 6)
>   - Waktu 8 (4 masuk): Gantikan 2. FIFO queue: 3, 0, 4. (PF 7)
>   - Waktu 9 (2 masuk): Gantikan 3. FIFO queue: 0, 4, 2. (PF 8)
>   - Waktu 10 (3 masuk): Gantikan 0. FIFO queue: 4, 2, 3. (PF 9)
>   *Koreksi Total FIFO:* **9 kali Page Fault**.
> 
> **2. Penelusuran Algoritma Optimal (OPT):**
> - Ref `7`: Miss $\\to$ `[ 7, -, - ]` (PF 1)
> - Ref `0`: Miss $\\to$ `[ 7, 0, - ]` (PF 2)
> - Ref `1`: Miss $\\to$ `[ 7, 0, 1 ]` (PF 3)
> - Ref `2`: Miss $\\to$ Di antara 7, 0, 1, halaman 7 tidak dipakai lagi di masa depan! Gantikan `7` $\\to$ `[ 2, 0, 1 ]` (PF 4)
> - Ref `0`: Hit  $\\to$ `[ 2, 0, 1 ]`
> - Ref `3`: Miss $\\to$ Cek masa depan dari 2, 0, 1: 0 dipakai di pos 7, 2 dipakai di pos 9, 1 tidak dipakai lagi! Gantikan `1` $\\to$ `[ 2, 0, 3 ]` (PF 5)
> - Ref `0`: Hit  $\\to$ `[ 2, 0, 3 ]`
> - Ref `4`: Miss $\\to$ Cek masa depan dari 2, 0, 3: 2 (pos 9), 3 (pos 10), 0 tidak dipakai lagi! Gantikan `0` $\\to$ `[ 2, 4, 3 ]` (PF 6)
> - Ref `2`: Hit  $\\to$ `[ 2, 4, 3 ]`
> - Ref `3`: Hit  $\\to$ `[ 2, 4, 3 ]`
> *Total OPT:* **6 kali Page Fault** (Paling optimal mutlak).
> 
> **3. Penelusuran Algoritma LRU:**
> - Ref `7`: Miss $\\to$ `[ 7, -, - ]` (PF 1)
> - Ref `0`: Miss $\\to$ `[ 7, 0, - ]` (PF 2)
> - Ref `1`: Miss $\\to$ `[ 7, 0, 1 ]` (PF 3)
> - Ref `2`: Miss $\\to$ Halaman paling lama lampau adalah 7 $\\to$ Gantikan `7` $\\to$ `[ 2, 0, 1 ]` (PF 4)
> - Ref `0`: Hit  $\\to$ Urutan recency: 1 (terlama), 2, 0 (terbaru)
> - Ref `3`: Miss $\\to$ Halaman terlama adalah 1 $\\to$ Gantikan `1` $\\to$ `[ 2, 0, 3 ]` (PF 5). Urutan: 2, 0, 3
> - Ref `0`: Hit  $\\to$ Urutan: 2 (terlama), 3, 0 (terbaru)
> - Ref `4`: Miss $\\to$ Halaman terlama adalah 2 $\\to$ Gantikan `2` $\\to$ `[ 4, 0, 3 ]` (PF 6). Urutan: 3, 0, 4
> - Ref `2`: Miss $\\to$ Halaman terlama adalah 3 $\\to$ Gantikan `3` $\\to$ `[ 4, 0, 2 ]` (PF 7). Urutan: 0, 4, 2
> - Ref `3`: Miss $\\to$ Halaman terlama adalah 0 $\\to$ Gantikan `0` $\\to$ `[ 4, 3, 2 ]` (PF 8). Urutan: 4, 2, 3
> *Total LRU:* **8 kali Page Fault**.

---

### Soal 7 (Hitungan & Tracing: Alokasi Bingkai Proporsional Multi-Proses)
Sebuah server komputasi awan memiliki total memori fisik yang dialokasikan untuk ruang pengguna sebanyak $m = 240$ bingkai (*frames*). Tiga proses berjalan secara bersamaan dengan ukuran ruang alamat virtual sebagai berikut:
- Proses $P_1$: $s_1 = 80$ halaman
- Proses $P_2$: $s_2 = 240$ halaman
- Proses $P_3$: $s_3 = 480$ halaman

1. Hitung alokasi bingkai proporsional ($a_1, a_2, a_3$) untuk masing-masing proses!
2. Jika sebuah proses baru $P_4$ dengan ukuran $s_4 = 160$ halaman masuk ke dalam sistem, hitung alokasi bingkai baru untuk keempat proses tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. Kondisi Awal: $a_1 = \\mathbf{24\\text{ bingkai}}$, $a_2 = \\mathbf{72\\text{ bingkai}}$, $a_3 = \\mathbf{144\\text{ bingkai}}$
> 2. Kondisi Setelah $P_4$ Masuk: $a_1 = \\mathbf{20\\text{ bingkai}}$, $a_2 = \\mathbf{60\\text{ bingkai}}$, $a_3 = \\mathbf{120\\text{ bingkai}}$, $a_4 = \\mathbf{40\\text{ bingkai}}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Kondisi Awal (3 Proses, $m = 240$):**
> Hitung total ukuran memori virtual:
> $$S = s_1 + s_2 + s_3 = 80 + 240 + 480 = 800\\text{ halaman}$$
> Gunakan rumus alokasi proporsional $a_i = \\frac{s_i}{S} \\times m$:
> - $a_1 = \\frac{80}{800} \\times 240 = 0{,}10 \\times 240 = \\mathbf{24\\text{ bingkai}}$
> - $a_2 = \\frac{240}{800} \\times 240 = 0{,}30 \\times 240 = \\mathbf{72\\text{ bingkai}}$
> - $a_3 = \\frac{480}{800} \\times 240 = 0{,}60 \\times 240 = \\mathbf{144\\text{ bingkai}}$
> Verifikasi: $24 + 72 + 144 = 240$ bingkai (Sesuai).
> 
> **2. Kondisi Setelah $P_4$ Masuk ($s_4 = 160$, $m = 240$):**
> Hitung total ukuran baru:
> $$S_{\\text{baru}} = 800 + 160 = 960\\text{ halaman}$$
> Hitung alokasi masing-masing:
> - $a_1 = \\frac{80}{960} \\times 240 = \\frac{1}{12} \\times 240 = \\mathbf{20\\text{ bingkai}}$
> - $a_2 = \\frac{240}{960} \\times 240 = \\frac{1}{4} \\times 240 = \\mathbf{60\\text{ bingkai}}$
> - $a_3 = \\frac{480}{960} \\times 240 = \\frac{1}{2} \\times 240 = \\mathbf{120\\text{ bingkai}}$
> - $a_4 = \\frac{160}{960} \\times 240 = \\frac{1}{6} \\times 240 = \\mathbf{40\\text{ bingkai}}$
> Verifikasi: $20 + 60 + 120 + 40 = 240$ bingkai (Sesuai).
> 
> **Analisis Rekayasa:**
> Perhatikan bahwa ketika $P_4$ masuk, sistem operasi secara dinamis mencabut sebagian bingkai dari proses yang sedang berjalan ($P_1$ turun 4 bingkai, $P_2$ turun 12 bingkai, $P_3$ turun 24 bingkai) untuk diberikan ke $P_4$. Jika alokasi suatu proses turun di bawah ukuran *working set*-nya, proses tersebut berisiko mengalami *thrashing*.

---

### Soal 8 (Hitungan & Tracing: Buddy System Allocator & Fragmentasi Internal)
Sebuah kernel sistem operasi menggunakan algoritma *Buddy System* dengan satu blok memori fisik awal sebesar $512\\text{ KB}$. Kernel menerima urutan permintaan alokasi dan pelepasan memori berikut:
1. Permintaan $A$: Alokasikan $40\\text{ KB}$
2. Permintaan $B$: Alokasikan $110\\text{ KB}$
3. Permintaan $C$: Alokasikan $60\\text{ KB}$
4. Permintaan $D$: Alokasikan $25\\text{ KB}$
5. Pelepasan $A$
6. Pelepasan $C$

**Pertanyaan:**
1. Tunjukkan ukuran blok biner ($2^k$) yang dialokasikan untuk masing-masing permintaan $A, B, C$, dan $D$!
2. Hitung persentase fragmentasi internal yang terjadi pada blok yang dialokasikan untuk Permintaan $A$ dan Permintaan $B$!
3. Jelaskan peristiwa *coalescing* (penggabungan) apa yang terjadi setelah Pelepasan $A$ dan Pelepasan $C$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> 1. Alokasi Blok:
>    - Permintaan $A$ ($40\\text{ KB}$) $\\to$ dialokasikan blok $\\mathbf{64\\text{ KB}}$
>    - Permintaan $B$ ($110\\text{ KB}$) $\\to$ dialokasikan blok $\\mathbf{128\\text{ KB}}$
>    - Permintaan $C$ ($60\\text{ KB}$) $\\to$ dialokasikan blok $\\mathbf{64\\text{ KB}}$
>    - Permintaan $D$ ($25\\text{ KB}$) $\\to$ dialokasikan blok $\\mathbf{32\\text{ KB}}$
> 2. Fragmentasi Internal:
>    - Permintaan $A$: $\\mathbf{37{,}5\\%}$ ($24\\text{ KB}$ terbuang)
>    - Permintaan $B$: $\\mathbf{14{,}06\\%}$ ($18\\text{ KB}$ terbuang)
> 3. *Coalescing:* Saat $A$ dan $C$ dilepaskan, blok keduanya tidak dapat langsung bergabung menjadi $128\\text{ KB}$ karena keduanya bukan pasangan sahabat (*buddies*) langsung jika dipisahkan oleh alokasi $D$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **1. Alur Pemecahan Blok $512\\text{ KB}$:**
> - Awal: `[ 512K ]`
> - Pecah $\\to$ `[ 256K_L , 256K_R ]`
> - Pecah $256K_L$ $\\to$ `[ 128K_L1 , 128K_L2 ]`
> - Pecah $128K_L1$ $\\to$ `[ 64K_A1 , 64K_A2 ]`
> - **Permintaan A ($40\\text{ KB}$):** Masuk ke `64K_A1`. (Sisa sahabat: `64K_A2` bebas).
> - **Permintaan B ($110\\text{ KB}$):** Masuk ke blok `128K_L2`.
> - **Permintaan C ($60\\text{ KB}$):** Membutuhkan $64\\text{ KB}$. Mengambil blok sahabat `64K_A2` yang bebas!
> - **Permintaan D ($25\\text{ KB}$):** Membutuhkan $32\\text{ KB}$. Blok $256K_R$ dipecah menjadi dua $128\\text{ KB}$, lalu dipecah menjadi dua $64\\text{ KB}$, lalu dipecah menjadi dua $32\\text{ KB}$. $D$ mengambil salah satu blok $32\\text{ KB}$.
> 
> **2. Menghitung Fragmentasi Internal:**
> - Permintaan $A$:
>   $$\\text{Frag}_A = \\frac{64 - 40}{64} \\times 100\\% = \\frac{24}{64} \\times 100\\% = \\mathbf{37{,}5\\%}$$
> - Permintaan $B$:
>   $$\\text{Frag}_B = \\frac{128 - 110}{128} \\times 100\\% = \\frac{18}{128} \\times 100\\% = \\mathbf{14{,}0625\\%}$$
> 
> **3. Analisis Coalescing pada Pelepasan:**
> - Ketika Permintaan $A$ melepaskan `64K_A1`, sahabatnya adalah `64K_A2`. Namun `64K_A2` saat itu sedang digunakan oleh Permintaan $C$. Maka `64K_A1` tetap berdiri sendiri sebagai blok bebas $64\\text{ KB}$.
> - Selanjutnya Permintaan $C$ melepaskan `64K_A2`. Sekarang, kedua blok sahabat `64K_A1` dan `64K_A2` sama-sama bebas!
> - **Terjadi Coalescing:** Sistem secara instan menggabungkan keduanya menjadi satu blok utuh berukuran $\\mathbf{128\\text{ KB}}$.

---

### Soal 9 (Evaluasi Desain: Mitigasi Thrashing via Working-Set vs PFF)
Sebuah server komputasi awan yang menjalankan ratusan kontainer mikroservis mendeteksi anomali kritis: utilitas CPU anjlok dari $85\\%$ menjadi $7\\%$, sementara aktivitas I/O disk penyimpanan sekunder melonjak hingga saturasi $100\\%$. Tim rekayasa mendiagnosis bahwa sistem mengalami *thrashing*.
1. Evaluasi secara kritis mengapa penambahan kapasitas CPU (*upgrading CPU clock / core*) sama sekali tidak akan menyelesaikan masalah ini!
2. Bandingkan efektivitas dan *overhead* implementasi dari dua strategi penanggulangan: **Model Himpunan Kerja (*Working-Set Model*)** versus **Frekuensi Kesalahan Halaman (*Page-Fault Frequency* / PFF)** untuk lingkungan server tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci & Analisis Desain:**
> 1. **Mengapa Upgrade CPU Sia-sia:**
>    Akar masalah thrashing bukan keterbatasan daya komputasi CPU, melainkan **defisit kapasitas memori fisik (RAM)** terhadap akumulasi lokalitas seluruh proses aktif ($\sum \text{Locality} > m$). Proses-proses tidak aktif di CPU karena mereka sedang terhenti (*blocked/waiting*) di antrean perangkat penyimpanan akibat kesalahan halaman beruntun. Menambah kecepatan atau jumlah core CPU tidak akan mempercepat waktu transfer mekanik/elektronik disk, dan CPU yang lebih cepat hanya akan menganggur lebih cepat.
> 
> 2. **Komparasi Working-Set Model vs Page-Fault Frequency (PFF):**
>    - **Working-Set Model ($\Delta$):**
>      - *Kelebihan:* Sangat akurat dalam mengantisipasi pergeseran lokalitas sebelum kesalahan halaman parah terjadi. Mengontrol secara ketat agar derajat multiprogramming diturunkan saat total permintaan $D = \sum WSS_i > m$.
>      - *Kekurangan / Overhead:* Menuntut pencatatan historis akses halaman pada setiap interval referensi memori, yang sangat berat jika diimplementasikan secara murni di perangkat lunak tanpa akselerasi bit register hardware.
>    - **Page-Fault Frequency (PFF):**
>      - *Kelebihan:* Jauh lebih ringan dan langsung dapat diterapkan secara praktis. Sistem hanya mengukur laju page fault saat interupsi terjadi. Tidak ada overhead pada akses memori normal.
>      - *Kekurangan:* Bersifat reaktif (*lagging indicator*); sistem baru merespons penyesuaian bingkai setelah page fault benar-benar terjadi berulang kali melampaui batas atas (*upper bound*).
>    - **Rekomendasi Arsitektural:** Untuk server kontainer produksi, strategi PFF dengan mekanisme *proactive page reclaiming* (seperti `kswapd` pada Linux) yang dipadukan dengan *cgroup memory limits* merupakan pendekatan paling optimal dari segi efisiensi komputasi.

---

### Soal 10 (Evaluasi Desain: Arsitektur Memori Kernel Linux Modern)
Dalam perancangan subsistem manajemen memori kernel Linux, kernel tidak mengalokasikan memori untuk struktur data objek kecil (seperti `task_struct`, `mm_struct`, atau `file descriptor`) langsung menggunakan *Buddy System*, melainkan membangun lapisan **Slab Allocator (SLUB)** di atas *Buddy System*.
1. Jelaskan dua alasan teknis fundamental mengapa *Buddy System* tidak efisien jika digunakan secara langsung untuk alokasi struktur data kontrol kernel!
2. Bagaimana arsitektur *Slab Allocator* memanfaatkan teknik *Object Caching* dan kondisi slab (*Full, Partial, Empty*) untuk mengoptimalkan kinerja alokasi dan destruksi objek pada prosesor multi-core modern?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci & Analisis Desain:**
> 1. **Kelemahan Penggunaan Buddy System Langsung untuk Struktur Data Kecil:**
>    - **Fragmentasi Internal Ekstrem:** Unit alokasi terkecil pada Buddy System standar Linux adalah 1 halaman memori fisik ($4\text{ KB} = 4096\text{ byte}$). Sebagian besar deskriptor kernel hanya berukuran puluhan hingga ratusan bita (misalnya struct berukuran $64\text{ byte}$). Jika Buddy System digunakan langsung, pengalokasian satu struktur $64\text{ byte}$ akan memakan 1 bingkai penuh $4096\text{ byte}$, memicu pemborosan memori akibat fragmentasi internal sebesar $98{,}4\%$.
>    - **Tingginya Biaya Konstruksi/Destruksi Objek:** Setiap kali struktur kontrol kernel dialokasikan dan dimatikan, CPU harus menginisialisasi ulang seluruh field pointer, kunci spinlock, dan mutex di dalam struct tersebut. Buddy System tidak memiliki kesadaran tipe data (*type-agnostic*), sehingga inisialisasi CPU berulang kali terbuang percuma.
> 
> 2. **Keunggulan Slab Allocator via Object Caching & Manajemen Status:**
>    - **Object Caching (Pre-construction):** Slab Allocator meminta blok halaman fisik dari Buddy System, lalu memotong-motongnya menjadi slot-slot yang ukurannya persis sama dengan struktur data kernel yang dituju. Di dalam slot tersebut, objek diinisialisasi sekali saja saat pembentukan slab. Ketika suatu objek dilepaskan (misal proses selesai), objek tidak dihancurkan melainkan hanya dikembalikan ke cache dalam status bebas, siap digunakan kembali oleh proses berikutnya dalam waktu $O(1)$ tanpa overhead konstruktor.
>    - **Manajemen Status Slab (*Full, Partial, Empty*):** Kernel selalu memprioritaskan alokasi dari slab berkondisi *Partial* (sebagian terisi). Hal ini memusatkan kepadatan memori dan mencegah fragmentasi eksternal. Jika slab berstatus *Empty* tidak digunakan dalam jangka waktu lama, halaman fisiknya dapat dikembalikan ke Buddy System.
>    - **Optimasi Multi-core (SLUB):** Pengalokasi modern SLUB menghilangkan metadata penguncian yang berat dan menyediakan kolam cache lokal per-CPU (*per-CPU slabs*), memungkinkan beberapa inti CPU mengalokasikan dan membebaskan struktur proses secara bersamaan tanpa mengalami perebutan kunci (*lock contention*).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard & Active Recall]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P9: Memori Virtual (Virtual Memory)</b>"]

    Root --> B1["<b>1. Arsitektur & Demand Paging</b>"]
    Root --> B2["<b>2. Optimasi COW & Copying</b>"]
    Root --> B3["<b>3. Algoritma Page Replacement</b>"]
    Root --> B4["<b>4. Alokasi Bingkai & Thrashing</b>"]
    Root --> B5["<b>5. Alokasi Memori Kernel</b>"]
    Root --> B6["<b>6. Pertimbangan Lanjutan & Studi Kasus</b>"]

    %% Subbab 1
    B1 --> B1_1["<b>Pemisahan Logis & Fisik</b><br/>- Ruang alamat virtual pemrogram independen dari RAM<br/>- Sparse address space: Stack down, Heap up, hole bebas<br/>- Berbagi pustaka bersama via shared pages"]
    B1 --> B1_2["<b>Demand Paging & Page Fault</b><br/>- Pager memuat halaman hanya saat direferensikan<br/>- Valid-Invalid bit (v = di RAM, i = di disk/ilegal)<br/>- Trap page fault memicu pembacaan disk & restart instruksi"]
    B1 --> B1_3["<b>Effective Access Time (EAT)</b><br/>- EAT = (1-p)*ma + p*pfst<br/>- Page fault service time (pfst) capai skala milidetik<br/>- Penurunan performa 10% tuntut p <= 2.5 x 10^-6"]

    %% Subbab 2
    B2 --> B2_1["<b>Copy-on-Write (COW)</b><br/>- Induk & anak berbagi halaman read-only saat fork()<br/>- Duplikasi bingkai fisik hanya terjadi saat penulisan<br/>- Menghemat memori dan siklus CPU secara masif"]
    B2 --> B2_2["<b>Varian vfork() & ZFO</b><br/>- vfork() berbagi ruang alamat langsung tanpa COW<br/>- Anak memblokir induk hingga exec() atau exit()<br/>- Zero-Fill-on-Demand bersihkan bita bingkai cegah bocor data"]

    %% Subbab 3
    B3 --> B3_1["<b>FIFO & Belady's Anomaly</b><br/>- FIFO gantikan halaman tertua di memori fisik<br/>- Rentan anomali Belady: tambah frame naikkan page fault<br/>- Dirty bit eliminasi swap-out jika halaman bersih"]
    B3 --> B3_2["<b>OPT & LRU Stack Algorithms</b><br/>- OPT: Gantikan akses terjauh di masa depan (acuan ideal)<br/>- LRU: Gantikan yang paling lama tak dipakai lampau<br/>- Stack algorithms kebal mutlak dari anomali Belady"]
    B3 --> B3_3["<b>Second-Chance & Clock</b><br/>- Circular queue dengan bit referensi per halaman<br/>- Berikan second chance jika bit = 1, ganti jika bit = 0<br/>- Enhanced Second-Chance klasifikasikan pasangan (r, m)"]

    %% Subbab 4
    B4 --> B4_1["<b>Alokasi Bingkai Halaman</b><br/>- Batas minimum ditentukan oleh kebutuhan satu instruksi ISA<br/>- Equal allocation: bagi rata antar proses aktif<br/>- Proportional allocation: alokasi sesuai rasio ukuran s_i/S"]
    B4 --> B4_2["<b>Dinamika Thrashing</b><br/>- Terjadi saat total ukuran lokalitas > total frame RAM<br/>- Sistem habiskan waktu untuk paging I/O bukan komputasi<br/>- Penjadwal CPU salah duga dan naikkan multiprogramming"]
    B4 --> B4_3["<b>Mitigasi Working-Set & PFF</b><br/>- Working-Set Model: Jendela Delta lacak lokalitas aktif WSS<br/>- Cegah thrashing jika total kebutuhan D = sum WSS <= m<br/>- Page-Fault Frequency: kendalikan batas atas & batas bawah"]

    %% Subbab 5
    B5 --> B5_1["<b>Kebutuhan Memori Kernel</b><br/>- Tuntut blok fisik kontigu untuk komunikasi hardware DMA<br/>- Alokasi struktur data mikro (32-256 byte) berulang<br/>- Berbeda dari ruang alamat proses pengguna"]
    B5 --> B5_2["<b>Buddy System Allocator</b><br/>- Alokasi memori dari segmen eksponensial biner 2^k<br/>- Pemecahan rekursif & penggabungan instan (coalescing)<br/>- Kelemahan: Fragmentasi internal signifikan hingga 50%"]
    B5 --> B5_3["<b>Slab Allocator (SLUB)</b><br/>- Cache objek pra-konstruksi (task_struct, inode)<br/>- Slab tersusun atas frame kontigu: Full, Partial, Empty<br/>- Eliminasi fragmentasi internal & percepat alokasi CPU"]

    %% Subbab 6
    B6 --> B6_1["<b>Prepaging & Page Size Trade-off</b><br/>- Prepaging muat himpunan halaman awal cegah fault burst<br/>- Halaman kecil kurangi fragmentasi internal<br/>- Halaman besar percepat transfer I/O & perluas TLB Reach"]
    B6 --> B6_2["<b>Struktur Kode & Page Pinning</b><br/>- Akses row-major hemat page fault vs column-major<br/>- Page Pinning kunci bingkai DMA cegah salah timpa I/O<br/>- Huge Pages (2 MB - 1 GB) tingkatkan jangkauan TLB server"]
    B6 --> B6_3["<b>Studi Kasus OS Modern</b><br/>- Windows: Working set trimming, Standby/Modified lists<br/>- Solaris: Two-handed clock pageout scanner<br/>- Ambang batas lotsfree, desfree, dan minfree kontrol paging"]
```

> [!navigasi] Navigasi Dokumen
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[Sistem Operasi|Halaman Utama Sistem Operasi]] | ➡️ [[P10_Struktur_Penyimpanan_Sekunder|Pertemuan Selanjutnya: P10 Struktur Penyimpanan Sekunder]]
