---
title: "Cheatsheet UTS Sistem Operasi (KOM1313 / KOM204)"
course: "Sistem Operasi (KOM1313)"
source: "Operating System Concepts 10th Ed. (Silberschatz dkk.) / FMIPA IPB University"
tags:
  - semester-5
  - sistem-operasi
  - cheatsheet
  - rangkuman
  - uts
---

# ⚡ CHEATSHEET MASTER UTS: SISTEM OPERASI (KOM1313)
**Bahan Master Salin Tangan (1 Lembar Kertas A4 Bolak-Balik: Sisi A & Sisi B)**  
*Rujukan Utama: Operating System Concepts ed. 10 (Silberschatz, Galvin, Gagne, Bab 1–7)*

> [!important] ⚠️ ATURAN MUTLAK UJIAN (SANKSI NILAI E)
> 1. **Wajib Ditulis Tangan**: Ujian bersifat *open cheatsheet* **1 lembar kertas fisik** (A4/F4) yang **WAJIB DITULIS TANGAN dengan tinta basah** (pulpen).
> 2. **Dilarang Dicetak/Fotokopi**: Hasil cetak komputer, fotokopi, tempelan stiker, atau penggunaan gawai/HP saat ujian **dilarang keras** (Sanksi: Nilai Akhir Matakuliah = **E**).
> 3. Catatan ini dirancang presisi sebagai **master bahan salin**. Salinlah teks di bawah ini ke 1 lembar kertas A4 fisik (dibagi 2 kolom per sisi) sebelum ujian berlangsung.

---

## 📌 Peta Berkas & Dokumen Terkait
- **Master PDF Cetak**: [[cheatsheet/Sistem Operasi/cheatsheet_SO.pdf|cheatsheet_SO.pdf]] (Tepat 2 halaman A4 siap cetak untuk panduan mata)
- **Sumber Master HTML**: [[cheatsheet/Sistem Operasi/cheatsheet_SO.html|cheatsheet_SO.html]]
- **Panduan Zonasi Kertas**: [[cheatsheet/Sistem Operasi/PANDUAN_SALIN|PANDUAN_SALIN.md]]
- **Laporan Audit Kisi-Kisi**: [[cheatsheet/Sistem Operasi/LAPORAN|LAPORAN.md]]

---

# 📄 SISI A (HALAMAN 1): KONSEP DASAR, STRUKTUR, PROSES & THREAD

> [!abstract] Peta Materi Sisi A (Kolom Kiri & Kolom Kanan)
> **P1**: Pengantar SO, Dual-Mode & Proteksi • **P2**: Layanan & Struktur SO, Syscall & Kernel • **P3**: Manajemen Proses, State & IPC • **P4**: Thread, Konkurensi & Hukum Amdahl

![Pratinjau Sisi A](cheatsheet/Sistem%20Operasi/preview_sisiA.png)

---

### 1. Pengantar Sistem Operasi (P1)
- **Definisi & Peran Utama SO**:
  - *Resource Allocator*: Mengelola dan mengalokasikan sumber daya perangkat keras (CPU, RAM, ruang disk, perangkat I/O) secara adil, aman, dan efisien.
  - *Control Program*: Mengendalikan eksekusi program pengguna guna mencegah kesalahan (*error prevention*) dan penggunaan komputer yang tidak semestinya (*improper use*).
- **Dual-Mode Operation**:
  - **User Mode** (`mode bit = 1`): Tempat aplikasi pengguna berjalan. Tidak memiliki akses langsung ke perangkat keras.
  - **Kernel Mode** / Supervisor / Privileged (`mode bit = 0`): Tempat kernel SO berjalan dengan kendali penuh atas instruksi mesin dan hardware.
- **Privileged Instructions**:
  - Kumpulan instruksi berbahaya yang hanya dapat dieksekusi saat prosesor berada dalam Kernel Mode.
  - Contoh: Akses I/O langsung, manipulasi base/limit register memori, mematikan CPU (`halt`), dan modifikasi timer hardware. Jika dipanggil di user mode, perangkat keras akan memicu *trap*/*exception* (pelanggaran proteksi ilegal).
- **Hardware Timer (Interupsi Pewaktu)**:
  - Mekanisme berbasis hardware counter yang menghitung mundur setiap clock tick.
  - Menghasilkan interupsi berkala untuk mengembalikan kendali CPU ke SO, mencegah program pengguna mengalami loop tak hingga (*infinite loop*) atau memonopoli CPU.
- **Multiprogramming vs Multitasking (Time-Sharing)**:
  - *Multiprogramming*: Menyimpan beberapa pekerjaan (*jobs*) di memori secara simultan untuk **memaksimalkan utilisasi CPU** (ketika pekerjaan yang aktif menunggu I/O, CPU dialihkan ke pekerjaan lain).
  - *Multitasking*: Ekstensi logis dari multiprogramming di mana CPU berpindah antar-proses secara sangat cepat (kuantum waktu) untuk memberikan **respons interaktif langsung** kepada pengguna seolah-olah sistem merespons simultan.
- **Boot Loader (Proses Bootstrap)**:
  - Program awal kecil yang tersimpan di ROM atau EEPROM (*firmware*).
  - Menginisialisasi register CPU, kontroler perangkat keras, dan memori fisik, lalu menemukan dan memuat biner kernel sistem operasi dari media sekunder ke RAM.
- **Hypervisor (Virtualisasi)**:
  - *Type 1 (Bare-Metal)*: Berjalan langsung di atas perangkat keras tanpa OS perantara (contoh: VMware ESXi, KVM, Xen). Kinerja tinggi, latensi rendah, standar pusat data.
  - *Type 2 (Hosted)*: Berjalan di atas sistem operasi induk sebagai aplikasi biasa (contoh: Oracle VirtualBox, VMware Workstation). Memiliki overhead lapisan OS tambahan, praktis untuk uji coba dan lab.

---

### 2. Layanan dan Struktur Sistem Operasi (P2)
- **Layanan-Layanan Esensial SO**:
  - Eksekusi program, operasi I/O, manipulasi sistem berkas, komunikasi antar-proses (IPC), alokasi sumber daya (*resource allocation*), akuntansi, serta deteksi kesalahan dan proteksi/keamanan.
- **System Call**:
  - Antarmuka terprogram antara program pengguna yang sedang berjalan dan layanan yang disediakan oleh kernel SO.
  - **6 Kategori Utama**:
    1. *Process Control*: `fork()`, `exec()`, `exit()`, `wait()`.
    2. *File Management*: `open()`, `read()`, `write()`, `close()`.
    3. *Device Management*: `ioctl()`, `read()`, `write()`.
    4. *Information Maintenance*: `getpid()`, `alarm()`, `time()`.
    5. *Communications*: `pipe()`, `shmget()`, `send()`, `recv()`.
    6. *Protection*: `chmod()`, `chown()`.
- **Perpindahan Mode Saat Pemanggilan System Call**:
  1. Aplikasi pengguna memanggil fungsi API (misal `printf()`).
  2. Pustaka memicu trap/software interrupt ke kernel (mode bit: `1` $\to$ `0`).
  3. Kernel memeriksa indeks pada *System Call Interface* (tabel vektor system call).
  4. Kernel mengeksekusi rutin layanan (*service routine*) di Kernel Mode.
  5. Setelah selesai, mode bit dikembalikan ke User Mode (`0` $\to$ `1`), dan eksekusi dilanjutkan di aplikasi pengguna.
- **Metode Pengiriman Parameter (Passing Parameters)**:
  1. *Register CPU*: Parameter dimasukkan langsung ke register CPU (kecepatan tercepat, tetapi jumlah register terbatas).
  2. *Blok/Tabel Memori*: Parameter disimpan di blok memori/tabel, lalu alamat blok tersebut dikirimkan ke register (mendukung data berukuran besar).
  3. *Stack*: Parameter didorong (*push*) ke stack oleh program dan diambil (*pop*) oleh kernel.
- **API vs System Call, Loader, dan DLL**:
  - *API (Application Programming Interface)*: Antarmuka fungsi tingkat tinggi (seperti POSIX API, Win32 API) yang menyederhanakan pemanggilan system call dan menjamin portabilitas kode.
  - *Loader*: Program yang memuat berkas biner tereksekusi dari disk ke memori fisik, mengalokasikan segmen memori, dan menyiapkan eksekusi.
  - *Static Linking*: Pustaka digabungkan sepenuhnya ke dalam biner program saat kompilasi (ukuran file besar, pemborosan memori).
  - *Dynamic Linking (DLL)*: Pustaka hanya ditautkan saat runtime; beberapa program yang berjalan dapat berbagi 1 salinan pustaka yang sama di RAM (hemat memori dan modular).
- **Arsitektur Kernel Sistem Operasi**:
  | Model Arsitektur | Karakteristik Utama | Kelebihan | Kelemahan |
  | :--- | :--- | :--- | :--- |
  | **Monolitik** (UNIX awal, MS-DOS) | Seluruh modul sistem (driver, scheduler, FS) berjalan di Kernel Space. | Performa tertinggi, overhead pemanggilan minimal. | Sulit dimodifikasi, jika 1 modul bug/crash maka seluruh sistem kolaps. |
  | **Layered (Berlapis)** | Sistem dibagi menjadi lapisan $N$ lapis terstruktur ($0 = \text{Hardware}, N = \text{UI}$). | Desain modular, pelacakan bug dan pengujian mudah. | Efisiensi rendah karena overhead melintasi banyak lapisan. |
  | **Microkernel** (Mach, QNX) | Kernel dibuat sekecil mungkin (hanya IPC, memori dasar, CPU scheduling); layanan lain di user space. | Keamanan & reliabilitas tinggi; kernel stabil. | Overhead komunikasi pesan (IPC) antar-modul cukup besar. |
  | **Loadable Kernel Modules (LKM)** | Pendekatan monolitik modern (Linux); modul dapat dimuat dan dilepas dinamis saat runtime. | Fleksibel, hemat memori, performa setara monolitik tanpa perlu restart kernel. | Tetap memiliki risiko keamanan monolitik jika modul rusak. |
- **Prinsip Policy vs Mechanism**:
  - *Mechanism (Mekanisme)*: Menentukan **BAGAIMANA** sesuatu dilakukan (contoh: timer hardware mampu menghasilkan interupsi alih konteks).
  - *Policy (Kebijakan)*: Menentukan **APA** yang harus dilakukan (contoh: berapa milidetik kuantum waktu yang diberikan ke proses).
  - Pemisahan keduanya menjamin fleksibilitas sistem operasi tanpa perlu merombak struktur kernel dasar.

---

### 3. Manajemen Proses (P3)
- **Proses vs Program**:
  - *Program*: Entitas pasif (*passive entity*), berupa berkas biner statis yang tersimpan di media penyimpanan sekunder (disk).
  - *Proses*: Entitas aktif (*active entity*), yaitu program yang sedang dieksekusi di RAM, lengkap dengan Program Counter (PC), register CPU, dan segmen memorinya.
- **Tata Letak Memori Proses (Memory Layout)**:
  - `Text`: Berisi instruksi kode mesin biner program (bersifat read-only dan dapat dibagikan).
  - `Data`: Menyimpan variabel global dan statis yang telah diinisialisasi nilainya.
  - `BSS`: Menyimpan variabel global dan statis yang belum diinisialisasi (diisi nol oleh loader).
  - `Heap`: Area memori alokasi dinamis saat runtime (misal `malloc()` / `new`); **tumbuh ke atas (alamat memori tinggi)**.
  - `Stack`: Menyimpan variabel lokal, parameter fungsi, dan alamat kembali (*return address*); **tumbuh ke bawah (alamat memori rendah)**.
- **Process Control Block (PCB)**:
  - Struktur data kernel yang merepresentasikan informasi unik suatu proses:
    - Identifier Proses (PID).
    - Status Proses (*Process State*).
    - Program Counter (PC) & Register CPU.
    - Informasi Penjadwalan CPU (prioritas, pointer antrean).
    - Informasi Manajemen Memori (base/limit register, tabel halaman).
    - Informasi Akuntansi & Status I/O (daftar berkas terbuka).
- **Context Switch (Alih Konteks)**:
  - Proses penyimpanan status CPU proses lama ke dalam PCB-nya dan pemuatan status proses baru dari PCB-nya saat CPU berpindah tugas.
  - Alih konteks merupakan murni *overhead* komputasi (CPU tidak melakukan komputasi produktif selama alih konteks berlangsung).
- **Diagram 5 State Siklus Hidup Proses**:
  ```text
  [New] ──(admit)──► [Ready] ◄──(timeout / interrupt)── [Running] ──(exit)──► [Terminated]
                        ▲                                  │
                        │                                  │
                   (I/O Selesai)                      (Minta I/O)
                        │                                  ▼
                        └──────────────────────────── [Waiting]
  ```
  - *New*: Proses baru saja diciptakan tetapi belum dialokasikan ke memori.
  - *Ready*: Proses berada di memori siap dieksekusi, menunggu giliran dialokasikan CPU.
  - *Running*: Instruksi proses sedang dieksekusi oleh core prosesor.
  - *Waiting / Blocked*: Proses tertahan menunggu kejadian eksternal (penyelesaian operasi I/O atau penerimaan sinyal).
  - *Terminated*: Proses telah menyelesaikan eksekusinya dan dibersihkan dari sistem.
- **Operasi Proses: fork(), exec(), wait()**:
  - `fork()`: Menciptakan proses anak baru yang merupakan duplikat identik dari proses induk (*parent*).
    - Mengembalikan `0` pada proses anak.
    - Mengembalikan `PID anak (> 0)` pada proses induk.
    - Mengembalikan `< 0` jika pembuatan proses gagal.
  - `exec*()`: Menimpa seluruh ruang alamat memori proses saat ini dengan kode program biner baru (PID tetap sama, namun kode lama lenyap).
  - `wait()`: Memaksa proses induk tertunda (*waiting*) hingga proses anak selesai dieksekusi, sekaligus mengambil kode keluar anak dan membebaskan PCB-nya.
  - **Pohon Fork ($2^n$)**: Jika fungsi `fork()` dipanggil berturut-turut sebanyak $n$ kali tanpa percabangan kondisi:
    $$\text{Total Proses Terbentuk} = 2^n \quad \mid \quad \text{Total Proses Anak Baru} = 2^n - 1$$
    *(Contoh: 3 panggilan `fork()` berturut-turut menghasilkan $2^3 = 8$ proses total, terdiri dari 1 induk dan 7 anak).*
- **Zombie Process vs Orphan Process**:
  - *Zombie*: Proses anak yang telah selesai mengeksekusi perintahnya (`exit()`), tetapi proses induk belum memanggil `wait()`. Status proses tetap tercatat di tabel PCB.
  - *Orphan*: Proses anak yang masih berjalan, namun proses induknya telah mati/terminasi lebih dahulu. Anak yatim akan diadopsi secara otomatis oleh proses akar sistem (`init` atau `systemd` dengan PID = 1).
- **Inter-Process Communication (IPC)**:
  - *Shared Memory*: Memetakan segmen RAM bersama yang dapat diakses langsung oleh dua atau lebih proses. Sangat cepat (tanpa trap kernel setelah inisialisasi), namun pengelolaan sinkronisasi data diserahkan kepada programmer aplikasi.
  - *Message Passing*: Komunikasi bertukar pesan melalui fasilitas kernel sistem operasi menggunakan primitif `send()` dan `receive()`. Lebih lambat karena melibatkan trap kernel, tetapi sangat aman dan ideal untuk lingkungan terdistribusi/jaringan.
  - *Ordinary Pipe*: Saluran pipa searah (*unidirectional*) antarmuka proses induk dan anak. Memerlukan 2 deskriptor berkas: `fd[1]` untuk menulis data (*write-end*) dan `fd[0]` untuk membaca data (*read-end*).

---

### 4. Thread, Konkurensi & Hukum Amdahl (P4)
- **Definisi Thread (Lightweight Process - LWP)**:
  - Unit dasar pemanfaatan CPU yang berjalan di dalam konteks suatu proses.
  - Berbagi (*sharing*) segmen Text (kode), Data, dan sumber daya OS (berkas terbuka) bersama thread lain dalam proses yang sama.
  - Memiliki salinan mandiri untuk: **Thread ID (TID), Program Counter (PC), Register CPU, dan Stack**.
- **Manfaat Pemrograman Multithreading**:
  - *Responsiveness*: Aplikasi tetap responsif (misal antarmuka UI tidak macet saat tugas berat di-background).
  - *Resource Sharing*: Berbagi memori secara alami tanpa perlu konfigurasi IPC yang rumit.
  - *Economy*: Biaya alokasi memori dan alih konteks thread jauh lebih murah (*lower overhead*) dibanding alih konteks proses.
  - *Scalability*: Pemanfaatan arsitektur multi-core/multiprocessor secara maksimal.
- **Model Pemetaan Thread (User Thread vs Kernel Thread)**:
  - *Many-to-One*: Banyak user thread dipetakan ke 1 kernel thread. Sangat efisien di tingkat user space, tetapi jika satu thread memanggil blocking system call, **seluruh proses akan terblokir**. Tidak mampu berjalan paralel pada multicore.
  - *One-to-One*: Setiap 1 user thread dipetakan tepat ke 1 kernel thread (standar Linux & Windows). Memberikan konkurensi sejati pada multicore, namun pembuatan thread dibatasi karena overhead struktur data kernel.
  - *Many-to-Many*: Memetakan banyak user thread ke sejumlah kernel thread yang setara atau lebih sedikit ($M \ge N$). Fleksibel dan optimal, tetapi implementasi penjadwalannya sangat kompleks.
- **Implicit Threading**:
  - Manajemen pembuatan dan pengelolaan thread diserahkan ke pustaka/kompiler, bukan programmer:
    - *Thread Pool*: Kumpulan thread yang dibuat di awal dan siap menerima tugas; membatasi jumlah thread aktif dan menghindari overhead berulang pembuatan thread baru.
    - *OpenMP*: Ekstensi kompiler C/C++ menggunakan direktif `#pragma omp parallel`.
- **Data Parallelism vs Task Parallelism**:
  - *Data Parallelism*: Membagi dataset yang besar ke beberapa core untuk menjalankan operasi matematika/komputasi yang sama secara serentak.
  - *Task Parallelism*: Membagi tugas/fungsi yang berbeda-beda ke beberapa core pemrosesan.
- **Konkurensi vs Paralelisme**:
  - *Konkurensi*: Kemampuan sistem mendukung lebih dari satu tugas dengan menjadwalkan eksekusi secara bergantian (*interleaved progress*) pada single core.
  - *Paralelisme*: Kemampuan sistem mengeksekusi lebih dari satu tugas secara fisik serentak pada waktu yang sama menggunakan arsitektur multi-core.
- **Sintaks Dasar Pthreads API**:
  - Pembuatan thread: `pthread_create(&tid, NULL, fungsi_thread, argumen);`
  - Menunggu thread selesai: `pthread_join(tid, NULL);`
  - Mengakhiri thread: `pthread_exit(NULL);`
- **Hukum Amdahl & Batas Asimtotik Speedup**:
  - Menghitung batas peningkatan performa (*speedup*) dari penambahan prosesor pada program yang memiliki bagian serial:
    $$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$$
    Di mana $S$ adalah fraksi porsi serial ($0 \le S \le 1$), dan $N$ adalah jumlah core prosesor.
  - **Batas Asimtotik** ($N \to \infty$):
    $$\lim_{N \to \infty} \text{Speedup} = \frac{1}{S}$$
    *(Contoh: Jika suatu program memiliki $25\%$ kode serial ($S = 0,25$), maka berapapun prosesor yang ditambahkan, speedup maksimal sistem tidak akan pernah melebihi $\frac{1}{0,25} = 4\times$).*
- **Rumus Overhead Pembuatan Thread**:
  - Untuk total komputasi $T$, jumlah thread $n$, dan biaya overhead pembuatan per thread $o$:
    $$\text{Pembuatan Paralel (Simultan)}: T_{\text{total}} = \frac{T}{n} + o$$
    $$\text{Pembuatan Serial (Satu Per Satu)}: T_{\text{total}} = \frac{T}{n} + (n \times o)$$

---

# 📄 SISI B (HALAMAN 2): PENJADWALAN CPU, REAL-TIME, DEADLOCK & RUMUS

> [!abstract] Peta Materi Sisi B (Kolom Kiri & Kolom Kanan)
> **P5**: Penjadwalan CPU & Kuantum • **P6**: Penjadwalan Real-Time (RM & EDF) • **P7**: Sinkronisasi & Algoritma Banker • **Rumus & Contoh Hitungan Terverifikasi**

![Pratinjau Sisi B](cheatsheet/Sistem%20Operasi/preview_sisiB.png)

---

### 5. Penjadwalan CPU (P5)
> [!tip] Konvensi Ujian Penjadwalan CPU (Wajib Diingat!)
> - Semua proses tiba bersamaan pada waktu $t = 0$.
> - Antrean awal (*ready queue*) diurutkan berdasarkan nomor urut proses ($P_1, P_2, P_3, \dots$).
> - Algoritma SJF selalu dianggap **non-preemptive**.
> - Pada Round Robin (RR): jika proses menghabiskan kuantumnya dan belum selesai, proses tersebut langsung **masuk ke barisan paling belakang antrean**.

- **Metrik Kinerja Penjadwalan**:
  - *Turnaround Time* ($T_i$): Selang waktu dari kedatangan hingga selesai:
    $$T_i = C_i - A_i \quad (\text{Waktu Selesai } C_i - \text{Waktu Datang } A_i)$$
  - *Waiting Time / Waktu Tunggu* ($W_i$): Total waktu yang dihabiskan proses menunggu di ready queue:
    $$W_i = T_i - \text{Burst}_i$$
  - *Average Waiting Time (AWT)*: Rata-rata waktu tunggu seluruh proses:
    $$\text{AWT} = \frac{\sum_{i=1}^n W_i}{n}$$
- **First-Come, First-Served (FCFS)**:
  - Proses dieksekusi murni berdasarkan urutan kedatangan ($P_1 \to P_2 \to P_3$).
  - Non-preemptive, sangat mudah diimplementasikan dengan antrean FIFO.
  - **Convoy Effect**: Kelemahan fatal di mana proses raksasa yang intensif CPU (*CPU-bound*) menahan puluhan proses pendek berorientasi I/O (*I/O-bound*) di belakangnya, menyebabkan AWT melonjak tinggi dan utilisasi I/O merosot.
- **Shortest-Job-First (SJF) Non-Preemptive**:
  - Proses dengan durasi burst CPU terpendek dialokasikan CPU terlebih dahulu.
  - Jika durasi burst sama, tie-breaker diselesaikan dengan nomor PID terkecil.
  - **Optimalitas**: Secara matematis terbukti menghasilkan AWT minimum untuk kumpulan proses yang diberikan.
  - Kelemahan: Rentan memicu kelaparan (*starvation*) bagi proses dengan burst panjang jika proses pendek terus berdatangan.
- **Round Robin (RR)**:
  - Penjadwalan preemptive berbasis pembagian kuantum waktu (*time quantum* $q$).
  - CPU mengalokasikan waktu maksimal sebesar $q$ per proses:
    - Jika proses selesai sebelum $q$ habis, proses melepaskan CPU secara sukarela.
    - Jika kuantum $q$ habis dan proses belum selesai, CPU diinterupsi oleh timer, proses dipindahkan ke ekor antrean ready queue.
  - **Pengaruh Nilai Kuantum $q$**:
    - Jika $q \to \infty$: Round Robin berperilaku identik dengan algoritma FCFS.
    - Jika $q \to 0$: Terjadi *Processor Sharing*, namun memicu *overhead* alih konteks yang luar biasa tinggi dan melumpuhkan sistem.
    - *Aturan Praktis (Rule of Thumb)*: Pilih kuantum $q$ sedemikian rupa sehingga $\ge 80\%$ durasi burst proses selesai dalam 1 kuantum.
- **Priority Inversion & Priority Inheritance**:
  - *Priority Inversion*: Fenomena anomali di mana proses prioritas tinggi terhambat eksekusinya karena harus menunggu sumber daya (lock) yang sedang dipegang oleh proses prioritas rendah, sementara proses prioritas menengah menyela eksekusi proses rendah tersebut.
  - *Solusi (Priority Inheritance)*: Proses prioritas rendah yang sedang memegang lock secara temporer dinaikkan prioritasnya menjadi setara dengan prioritas tertinggi proses yang sedang mengantre lock tersebut, sehingga proses rendah lekas selesai dan melepaskan lock.

---

### 6. Penjadwalan Real-Time: Rate-Monotonic (RM) & Earliest-Deadline-First (EDF) (P6)
> [!tip] Konvensi Ujian Penjadwalan Real-Time (Wajib Diingat!)
> - Proses periodik memiliki parameter periode $p$, waktu eksekusi burst $t$, dan tenggat waktu (*deadline*) $d = p$.
> - Seluruh proses instance pertama tiba secara simultan pada waktu $t = 0$.
> - Utilisasi CPU total sistem dihitung dengan:
>   $$U = \sum_{i=1}^n \frac{t_i}{p_i}$$

- **Rate-Monotonic Scheduling (RMS)**:
  - Menggunakan prioritas **statis**: Proses dengan periode $p$ yang lebih pendek mendapatkan tingkat prioritas yang lebih tinggi. Bersifat preemptive.
  - **Ambang Batas Keterjadwalan (Utilization Bound - Liu & Layland)**:
    $$U = \sum_{i=1}^n \frac{t_i}{p_i} \le n\left(2^{1/n} - 1\right)$$
    - Untuk $n = 2 \implies U \le 2(\sqrt{2} - 1) \approx 0,828 \quad (82,8\%)$
    - Batas asimtotik saat $n \to \infty \implies \ln 2 \approx 0,693 \quad (69,3\%)$
    - *Evaluasi*: Jika $U \le \text{bound}$, sistem dijamin pasti terjadwal (*guaranteed schedulable*). Jika $\text{bound} < U \le 1,0$, sistem mungkin terjadwal atau tidak (harus diuji melalui timeline).
  - **Aturan Penelusuran Ujian RM**:
    - Jika proses mengalami keterlambatan (*deadline miss*), sesuai konvensi ujian proses tersebut **tetap dijalankan sampai selesai** (*run to completion*).
    - Tabel penelusuran diisi sampai **instance pertama proses $P_2$ selesai dieksekusi**, lalu catat tepat pada detik ke berapa $P_2$ melewati deadline dan detik ke berapa $P_2$ akhirnya selesai.
- **Earliest-Deadline-First (EDF)**:
  - Menggunakan prioritas **dinamis**: Proses dengan tenggat waktu absolut (*absolute deadline*) yang paling dekat dialokasikan prioritas tertinggi pada setiap satuan waktu. Bersifat preemptive.
  - **Ambang Batas Keterjadwalan**:
    $$U = \sum_{i=1}^n \frac{t_i}{p_i} \le 1,0 \quad (100\%)$$
    - Secara teoritis optimal: selama $U \le 1,0$, proses dijamin tidak akan pernah mengalami deadline miss.
  - **Aturan Penelusuran Ujian EDF**:
    - Jika terdapat dua proses yang memiliki tenggat waktu absolut identik, konvensi ujian menetapkan: **proses yang sedang berjalan dilanjutkan** (*non-preemption antar deadline sama*).
    - Tabel penelusuran diisi hingga mencapai **KPK dari kedua periode** ($\text{KPK}(p_1, p_2)$).
    - Jika terjadi jeda di mana tidak ada proses yang siap dieksekusi (CPU idle), slot kosong **wajib diisi dengan string `"___"`** (tiga garis bawah).

---

### 7. Sinkronisasi Proses & Penanganan Deadlock (P7)
- **Kondisi Balapan (Race Condition)**:
  - Situasi di mana beberapa proses/thread mengakses dan memanipulasi data bersama secara serentak, di mana hasil akhir eksekusi bergantung sepenuhnya pada urutan waktu relatif akses tersebut.
- **Bagian Kritis (Critical Section - CS) & 3 Syarat Solusi Mutlak**:
  1. **Mutual Exclusion**: Jika proses $P_i$ sedang mengeksekusi critical section-nya, tidak ada proses lain yang diizinkan berada di dalam critical section.
  2. **Progress**: Jika tidak ada proses di critical section dan ada proses yang ingin masuk, hanya proses yang tidak berada di remainder section yang dapat berpartisipasi memilih proses berikutnya, dan pemilihan tidak boleh ditunda tanpa batas.
  3. **Bounded Waiting**: Terdapat batasan berapa kali proses lain diizinkan masuk ke critical section setelah suatu proses mengajukan permintaan sebelum permintaan itu dikabulkan (mencegah starvation).
- **Mekanisme & Perangkat Sinkronisasi**:
  - *Mutex Lock*: Kunci biner sederhana (`acquire()` untuk mengunci, `release()` untuk membuka).
  - *Spinlock*: Mutex lock yang menggunakan perulangan sibuk (*busy waiting*); sangat efisien pada arsitektur multicore jika waktu penahanan lock sangat singkat.
  - *Semaphore*: Variabel integer atomik yang diakses hanya melalui dua fungsi standar:
    - `wait(S)` / `P(S)`: Mengurangi nilai $S$. Jika $S \le 0$, proses diblokir.
    - `signal(S)` / `V(S)`: Menambah nilai $S$. Jika ada proses tertidur, bangunkan salah satu.
    - *Counting Semaphore*: Nilai $S \ge 0$, mengontrol akses ke kumpulan sumber daya berkapasitas $N$.
    - *Binary Semaphore*: Nilai $S \in \{0, 1\}$, setara dengan Mutex Lock.
  - *Bounded-Buffer Problem*: Menggunakan 3 semaphore: `mutex = 1` (mutual exclusion), `empty = N` (ruang buffer kosong), `full = 0` (ruang buffer terisi).
  - *Dining-Philosophers Problem*: Model kompetisi alokasi sumber daya. Solusi aman: penomoran ganjil-genap mengambil sumpit kiri/kanan lebih dahulu.
- **4 Syarat Simultan Deadlock (Coffman Conditions)**:
  1. *Mutual Exclusion*: Minimal satu sumber daya ditahan secara non-shareable.
  2. *Hold and Wait*: Suatu proses menahan minimal satu sumber daya sambil menunggu alokasi sumber daya lain.
  3. *No Preemption*: Sumber daya tidak dapat dirampas paksa; hanya dapat dilepas sukarela oleh proses pemiliknya.
  4. *Circular Wait*: Terdapat rantai proses tertutup $\{P_0, P_1, \dots, P_n\}$ di mana $P_0$ menunggu sumber daya milik $P_1$, dan $P_n$ menunggu milik $P_0$.
- **Pencegahan (Prevention) vs Penghindaran (Avoidance)**:
  - *Deadlock Prevention*: Meniadakan secara statis minimal 1 dari 4 syarat Coffman (contoh: menghapus Circular Wait dengan mewajibkan permintaan sumber daya terurut naik secara global).
  - *Deadlock Avoidance*: Memeriksa kondisi sistem secara dinamis sebelum mengalokasikan sumber daya untuk memastikan sistem selalu berada dalam status aman (*Safe State*) menggunakan Algoritma Banker.
- **Graf Alokasi Sumber Daya (Resource-Allocation Graph - RAG)**:
  - Titik berupa lingkaran (Proses $P_i$) dan persegi (Resource $R_j$, berisi dot instance).
  - Panah Permintaan (*Request Edge*): $P_i \to R_j$.
  - Panah Penugasan (*Assignment Edge*): $R_j \to P_i$.
  - **Evaluasi Siklus**:
    - Jika graf **TIDAK memiliki siklus** $\implies$ Sistem **PASTI TIDAK Deadlock**.
    - Jika graf memiliki siklus dan setiap resource bertipe **single-instance** $\implies$ Sistem **PASTI Deadlock**.
    - Jika graf memiliki siklus namun resource bertipe **multi-instance** $\implies$ Sistem **MUNGKIN Deadlock** (harus dievaluasi lebih lanjut).
- **Algoritma Banker (Dijkstra)**:
  - Struktur Data:
    - $\text{Available}[m]$: Vektor jumlah sumber daya yang tersedia.
    - $\text{Max}[n][m]$: Matriks batas klaim maksimum tiap proses.
    - $\text{Allocation}[n][m]$: Matriks sumber daya yang sedang dialokasikan.
    - $\text{Need}[n][m]$: Matriks sisa kebutuhan:
      $$\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]$$
  - **Safety Algorithm (Uji Status Aman)**:
    1. Inisialisasi: $\text{Work} = \text{Available}$ dan $\text{Finish}[i] = \text{false}$ untuk semua $i$.
    2. Cari indeks proses $i$ sedemikian rupa sehingga:
       $$\text{Finish}[i] == \text{false} \quad \text{dan} \quad \text{Need}_i \le \text{Work}$$
       Jika tidak ditemukan, lompat ke langkah 4.
    3. Simulasikan pelepasan sumber daya:
       $$\text{Work} = \text{Work} + \text{Allocation}_i \quad \text{dan} \quad \text{Finish}[i] = \text{true}$$
       Kembali ke langkah 2.
    4. Jika $\text{Finish}[i] == \text{true}$ untuk seluruh proses $i$, maka sistem berada dalam **Safe State**. Urutan proses tersebut dinamakan *Safe Sequence*.

---

### 8. Tabel Rumus Emas & Ringkasan Perhitungan Cepat
| Topik Bahasan | Rumus / Formula Perhitungan | Keterangan Variabel |
| :--- | :--- | :--- |
| **Waktu Turnaround** | $T_i = C_i - A_i$ | $C_i$: waktu selesai, $A_i$: waktu datang |
| **Waktu Tunggu** | $W_i = T_i - \text{Burst}_i$ | Selisih turnaround dengan durasi CPU |
| **Hukum Amdahl** | $\text{Speedup} \le \frac{1}{S + \frac{1-S}{N}}$ | $S$: fraksi serial, $N$: jumlah core |
| **Batas Asimtot Amdahl** | $\lim_{N \to \infty} \text{Speedup} = \frac{1}{S}$ | Batas maksimal penambahan core |
| **Thread Paralel** | $T_{\text{total}} = \frac{T}{n} + o$ | $T$: kerja, $n$: thread, $o$: overhead |
| **Thread Serial** | $T_{\text{total}} = \frac{T}{n} + (n \times o)$ | Pembuatan satu demi satu |
| **Pohon Proses fork** | $\text{Total} = 2^n \mid \text{Anak Baru} = 2^n - 1$ | $n$: jumlah pemanggilan `fork()` sekuensial |
| **Utilisasi Rate-Monotonic** | $U \le n(2^{1/n} - 1)$ | $n=2 \implies 0,828$; $n \to \infty \implies 0,693$ |
| **Utilisasi EDF** | $U \le 1,0 \quad (100\%)$ | Optimal dinamis tanpa deadline miss |
| **Matriks Kebutuhan** | $\text{Need} = \text{Max} - \text{Allocation}$ | Perhitungan elemen per elemen matriks |

---

### 9. Konsep yang Sering Tertukar pada Pilihan Ganda (≠)
- **Konkurensi $\ne$ Paralelisme**: Konkurensi adalah alih cepat eksekusi pada 1 core; Paralelisme adalah eksekusi simultan fisik pada multi-core.
- **Zombie Process $\ne$ Orphan Process**: Zombie adalah proses yang telah mati tapi belum di-`wait()` induknya; Orphan adalah anak yang masih hidup tetapi induknya sudah mati (diadopsi PID 1).
- **Monolitik $\ne$ Microkernel**: Monolitik menyatukan semua modul di Kernel Space; Microkernel memindahkan modul ke User Space via IPC.
- **Deadlock Prevention $\ne$ Deadlock Avoidance**: Prevention mematikan syarat Coffman secara statis; Avoidance mengecek alokasi secara dinamis agar tetap dalam Safe State (Banker).
- **Starvation $\ne$ Deadlock**: Starvation terjadi saat suatu proses ditunda tanpa batas waktu namun sistem tetap berjalan; Deadlock terjadi saat sekumpulan proses saling mengunci dan sistem macet total.

---

### 10. Contoh Kilat Hitungan Terverifikasi
1. **Perhitungan Hukum Amdahl**:
   - Diketahui porsi serial program $S = 25\% = 0,25$ dan prosesor memiliki $N = 4$ core:
     $$\text{Speedup} \le \frac{1}{0,25 + \frac{1 - 0,25}{4}} = \frac{1}{0,25 + 0,1875} = \frac{1}{0,4375} \approx 2,29\times$$
   - Batas maksimal asimtotik prosesor tak terhingga: $\frac{1}{0,25} = 4,0\times$.
2. **Perhitungan Overhead Pembuatan Thread**:
   - Diketahui total waktu eksekusi serial $T = 100\text{ ms}$, jumlah thread $n = 4$, biaya pembuatan per thread $o = 5\text{ ms}$:
     - Waktu Paralel: $\frac{100}{4} + 5 = 25 + 5 = \mathbf{30\text{ ms}}$.
     - Waktu Serial: $\frac{100}{4} + (4 \times 5) = 25 + 20 = \mathbf{45\text{ ms}}$.
3. **Uji Keterjadwalan Rate-Monotonic (RM)**:
   - Diketahui dua tugas periodik: $T_1(p_1 = 50, t_1 = 20)$ dan $T_2(p_2 = 100, t_2 = 35)$:
     $$U = \frac{20}{50} + \frac{35}{100} = 0,40 + 0,35 = 0,75$$
   - Nilai batas keterjadwalan untuk $n = 2$ tugas adalah $2(2^{1/2} - 1) \approx 0,828$.
   - Karena $U = 0,75 \le 0,828$, sistem **pasti terjadwal (*Guaranteed Schedulable*)**.
4. **Pohon Proses fork()**:
   - Jika suatu program mengeksekusi 3 perintah `fork()` sekuensial:
     - Total proses di sistem $= 2^3 = \mathbf{8\text{ proses}}$.
     - Total proses anak baru yang diciptakan $= 2^3 - 1 = \mathbf{7\text{ proses anak}}$.

---

### 11. Format Penulisan Jawaban pada Ujian UTS
> [!caution] Ketelitian Pengisian Isian Singkat & Cloze (Sesuai Kisi-Kisi)
> 1. **Tanda Desimal**: Pada isian angka pecahan, **wajib menggunakan tanda titik (`.`)**, bukan koma (`,`). Contoh: `0.75` (BUKAN `0,75`).
> 2. **Nama Fungsi Persis**: Tuliskan nama pemanggilan fungsi secara persis tanpa tanda kurung jika diminta nama fungsi: `fork`, `execvp`, `wait`, `pthread_create`, `pthread_join`, `sem_wait`, `sem_post`.
> 3. **CPU Idle pada Real-Time**: Jika terjadi kekosongan pemrosesan pada tabel timeline penjadwalan real-time, wajib mengisi dengan string `"___"` (tiga karakter underscore).
> 4. **Operator Matematika Banker**: Syarat eksekusi algoritma Banker menggunakan operator lebih kecil sama dengan ($\le$), yaitu `Need_i <= Work` dan `Request_i <= Available`.
