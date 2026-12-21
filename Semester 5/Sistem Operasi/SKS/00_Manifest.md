---
title: "Manifest Klasifikasi Prioritas & Matriks Kisi-Kisi UTS"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

# 📋 Manifest Klasifikasi Prioritas & Matriks Kisi-Kisi UTS

Dokumen ini memetakan seluruh subbab dalam catatan asli `Sistem Operasi.md` ke dalam empat tingkat prioritas belajar berdasarkan **Kisi-Kisi Resmi UTS Sistem Operasi (KOM1313 / KOM204)**, serta menyajikan **Matriks Cakupan Kisi-Kisi** yang menjamin 100% materi ujian terpetakan secara presisi.

---

## 🎯 Kriteria Klasifikasi Prioritas

- 🔴 **WAJIB**: Topik utama pada kisi-kisi yang menjadi dasar kemampuan hitung, *tracing* kode/algoritma, pembacaan graf (RAG), atau mekanisme proteksi dan sinkronisasi yang rawan tertukar.
- 🟡 **PENTING**: Topik pada kisi-kisi yang berupa konsep kunci, definisi formal, dan tabel komparasi rancangan arsitektur (rawan soal pilihan ganda, evaluasi desain, dan *drag-and-drop*).
- 🟢 **SKIM**: Topik pengantar atau pelengkap yang tidak disebutkan eksplisit di kisi-kisi, namun berfungsi sebagai konteks pemahaman topik utama.
- ⚪ **LEWATI**: Topik di luar silabus kisi-kisi, narasi sejarah panjang, detail implementasi internal kernel OS tertentu yang tidak diuji, atau materi yang sudah diuji pada mata kuliah lain (cukup 1 baris konteks).

---

## 📊 Tabel Klasifikasi Subbab (Bab 1 – Bab 7)

| Bab | Subbab | Judul Subbab | Label | Alasan Klasifikasi |
| :---: | :---: | :--- | :---: | :--- |
| **Bab 1** | 1 | Hakikat, Peran, dan Definisi Sistem Operasi | 🔴 WAJIB | Definisi formal SO, tujuan kenyamanan vs efisiensi, peran *resource allocator* & *control program* |
| **Bab 1** | 2 | Organisasi dan Operasi Sistem Komputer Modern | 🟡 PENTING | Siklus interupsi (*interrupt vector/service routine*), perangkat *timer*, dan *bootstrap program* |
| **Bab 1** | 3 | Struktur dan Hierarki Perangkat Penyimpanan | 🟢 SKIM | Piramida memori, volatilitas, dan *caching* (konteks perangkat keras) |
| **Bab 1** | 4 | Arsitektur Komputer Modern & Direct Memory Access (DMA) | 🟢 SKIM | Cara kerja DMA mengalirkan blok data tanpa intervensi konstan CPU |
| **Bab 1** | 5 | Arsitektur Sistem Komputer Multilateral | 🟢 SKIM | Perbedaan SMP, Multi-Core, NUMA, dan Clustered Systems |
| **Bab 1** | 6 | Operasi Mode Ganda & Perlindungan Perangkat Keras | 🔴 WAJIB | *Dual-mode operation* (User vs Kernel), bit mode, *privileged instructions*, dan proteksi CPU/memori/I/O |
| **Bab 1** | 7 | Multiprogramming dan Multitasking (Time-Sharing) | 🔴 WAJIB | Perbedaan fundamental utilisasi CPU multiprogramming vs responsivitas interaktif multitasking |
| **Bab 1** | 8 | Subsistem Manajemen Sumber Daya Sistem Operasi | 🟡 PENTING | Tugas pokok OS dalam manajemen proses, memori, berkas, dan I/O |
| **Bab 1** | 9 | Proteksi, Keamanan, dan Teknologi Virtualisasi | 🔴 WAJIB | Proteksi internal vs keamanan eksternal; arsitektur Hypervisor (Type 1 Bare-Metal vs Type 2 Hosted, VMM) |
| **Bab 1** | 10 | Struktur Data Internal Kernel Sistem Operasi | ⚪ LEWATI | Teori implementasi data structure internal (Linked List, Red-Black Tree, Bitmap) di luar kisi-kisi |
| **Bab 1** | 11 | Lanskap Lingkungan Komputasi Kontemporer | ⚪ LEWATI | Pengantar umum Cloud, P2P, Mobile, dan Embedded Systems |
| **Bab 1** | 12 | Gerakan Sistem Operasi Bebas dan Open-Source | ⚪ LEWATI | Sejarah GNU/Linux, lisensi GPL, dan filosofi open source |
| **Bab 2** | 1 | Layanan Sistem Operasi (OS Services) | 🔴 WAJIB | Klasifikasi layanan berorientasi pengguna vs efisiensi sistem; analisis skenario kebutuhan layanan |
| **Bab 2** | 2 | Antarmuka Pengguna Sistem Operasi (CLI, GUI, Touch) | 🟢 SKIM | Peran shell, terminal, GUI, dan antarmuka layar sentuh |
| **Bab 2** | 3 | Panggilan Sistem (System Calls) dan API | 🔴 WAJIB | Hakikat system call sebagai pintu gerbang kernel; perbedaan system call vs API (POSIX, Win32, Java) |
| **Bab 2** | 4 | Implementasi System Call & Transmisi Parameter | 🔴 WAJIB | Alur transisi User ke Kernel via tabel system call; 3 metode *parameter passing* (Register, Block/Table, Stack) |
| **Bab 2** | 5 | Taksonomi Jenis-Jenis Panggilan Sistem | 🔴 WAJIB | Enam kategori system call (Process Control, File, Device, Info, Comm, Protection); padanan Win32 vs POSIX |
| **Bab 2** | 6 | Program Sistem dan Layanan Latar Belakang (Daemons) | 🟢 SKIM | Program sistem penunjang, utilitas baris perintah, dan daemons/services |
| **Bab 2** | 7 | Mekanisme Kompilasi, Linker, dan Loader | 🔴 WAJIB | Siklus kode sumber $\to$ biner $\to$ memori; relokasi alamat; perbedaan *Static Linking* vs DLL (*Dynamic Linking*) |
| **Bab 2** | 8 | Portabilitas Perangkat Lunak dan ABI | 🟢 SKIM | Batasan portabilitas dan peran Application Binary Interface (ABI) |
| **Bab 2** | 9 | Desain & Ragam Arsitektur Sistem Operasi | 🔴 WAJIB | Prinsip *Policy vs Mechanism*; evaluasi komparatif Monolitik, Layered, Mikrokernel, dan Modul (LKM) |
| **Bab 2** | 10 | Pembangunan, Booting, Debugging, dan Tuning | 🟡 PENTING | Alur *booting* sistem (BIOS/UEFI, MBR/GPT, Bootloader GRUB, inisialisasi PID 1 / systemd) |
| **Bab 3** | 1 | Konsep Fundamental Proses & Tata Letak Memori | 🔴 WAJIB | Perbedaan proses (aktif) vs program (pasif); 4 segmen memori (Text, Data, Heap, Stack) |
| **Bab 3** | 2 | Status Proses dan Siklus Hidup Eksekusi | 🔴 WAJIB | Lima status proses (New, Ready, Running, Waiting, Terminated); diagram transisi status dari skenario |
| **Bab 3** | 3 | Blok Kendali Proses (PCB / Task Control Block) | 🔴 WAJIB | Komponen representasi proses di kernel (PID, State, Program Counter, Register, Info Memori/I/O) |
| **Bab 3** | 4 | Penjadwalan Proses dan Model Antrean | 🟡 PENTING | Antrean penjadwalan (Ready Queue, Wait Queue) dan peran CPU Scheduler |
| **Bab 3** | 5 | Peralihan Konteks (Context Switch) | 🔴 WAJIB | Mekanisme simpan-pulihkan status CPU; analisis biaya overhead hardware dan hilangnya cache (*cache invalidation*) |
| **Bab 3** | 6 | Multitasking pada Lingkungan Perangkat Bergerak | ⚪ LEWATI | Arsitektur proses khusus mobile OS (Android process tree) |
| **Bab 3** | 7 | Operasi Siklus Hidup Proses (fork, exec, wait) | 🔴 WAJIB | Pembuatan proses via `fork()`, penggantian citra via `exec()`, penungguan via `wait()`; fenomena Zombie & Orphan |
| **Bab 3** | 8 | Komunikasi Antar-Proses (IPC Overview) | 🔴 WAJIB | Dikotomi proses independen vs bekerja sama; komparasi *Shared Memory* vs *Message Passing* |
| **Bab 3** | 9 | Masalah Bounded-Buffer & Intro Race Condition | 🟡 PENTING | Logika circular buffer array; batas kapasitas $BUFFER\_SIZE - 1$; bahaya variabel penghitung `count` |
| **Bab 3** | 10 | Sistem Penerusan Pesan (Message Passing) | 🔴 WAJIB | Primitif `send()`/`receive()`; komunikasi langsung vs tak langsung (mailbox/port); sinkronisasi blocking vs non-blocking; buffering |
| **Bab 3** | 11 | Implementasi Konkret IPC: Pipes | 🔴 WAJIB | Pipa Biasa (*Ordinary / Anonymous Pipes*) searah parent-child vs Pipa Bernama (*Named Pipes / FIFO*) multi-proses |
| **Bab 3** | 12 | Komunikasi Klien-Peladen (Sockets & RPC) | ⚪ LEWATI | Materi jaringan dasar (sudah diuji mendalam pada mata kuliah KDJK) |
| **Bab 4** | 1 | Ikhtisar dan Motivasi Konsep Thread | 🟡 PENTING | Hakikat thread sebagai unit pemanfaatan CPU; 4 manfaat (Responsiveness, Resource Sharing, Economy, Scalability) |
| **Bab 4** | 2 | Pemrograman Multi-Core & Batas Amdahl | 🔴 WAJIB | Konkurensi vs Paralelisme; Data vs Task Parallelism; formulasi & perhitungan *Speedup* Hukum Amdahl; overhead thread |
| **Bab 4** | 3 | Model-Model Multithreading | 🔴 WAJIB | Pemetaan User-level ke Kernel-level Thread: Many-to-One, One-to-One, Many-to-Many, Two-Level; evaluasi desain |
| **Bab 4** | 4 | Pustaka Thread Eksplisit: POSIX Pthreads | 🔴 WAJIB | Standar Pthreads; pemanggilan & tracing fungsi `pthread_create()`, `pthread_join()`, `pthread_exit()` |
| **Bab 4** | 5 | Paradigma Threading Implisit | 🔴 WAJIB | Pola pengelolaan thread otomatis: *Thread Pools*, *Fork-Join Parallelism*, dan kompilator OpenMP |
| **Bab 4** | 6 | Isu-Isu Kritis dalam Multithreading | 🟢 SKIM | Semantik fork/exec pada multithreading, penanganan sinyal, dan Thread-Local Storage (TLS) |
| **Bab 4** | 7 | Implementasi Thread pada Windows & Linux | ⚪ LEWATI | Struktur data kernel `ETHREAD`/`KTHREAD` dan syscall `clone()` Linux |
| **Bab 5** | 1 | Konsep Dasar Penjadwalan Proses | 🟡 PENTING | Siklus CPU-I/O burst; keputusan preemptive vs non-preemptive; peran dispatcher & dispatch latency |
| **Bab 5** | 2 | Kriteria Penjadwalan CPU | 🔴 WAJIB | Definisi & optimasi 5 metrik: Utilisasi CPU, Throughput, Turnaround Time, Waiting Time, Response Time |
| **Bab 5** | 3 | Algoritma Penjadwalan Klasik | 🔴 WAJIB | Prosedur hitung Gantt Chart, Waiting Time, dan Turnaround Time: FCFS (Convoy Effect), SJF Non-preemptive, Round Robin (pengaruh quantum); Priority & MLFQ (🟡) |
| **Bab 5** | 4 | Evaluasi Komparatif Algoritme Penjadwalan | 🔴 WAJIB | Pemodelan deterministik; pemilihan algoritma dan ukuran quantum terbaik sesuai kebutuhan skenario |
| **Bab 6** | 1 | Penjadwalan pada Multiple-Processor | 🟢 SKIM | SMP, per-core queues, cache affinity (soft vs hard), load balancing (push/pull), dan NUMA |
| **Bab 6** | 2 | Penjadwalan Thread (PCS vs SCS) | 🟢 SKIM | Lingkup kompetisi penjadwalan Pthreads (PTHREAD_SCOPE_PROCESS vs SYSTEM) |
| **Bab 6** | 3 | Penjadwalan Real-Time (RM, EDF, Bound) | 🔴 WAJIB | Karakteristik soft vs hard real-time; periodik $(p, t)$; Rate-Monotonic (RM); Earliest-Deadline-First (EDF); *Utilization Bound* $U \le n(2^{1/n}-1)$; *Deadline Miss* |
| **Bab 6** | 4 | Contoh Penerapan OS Nyata & Teori Antrean | ⚪ LEWATI | CFS Linux (vruntime), Windows dynamic priority, dan rumus Little ($L = \lambda W$) |
| **Bab 7** | 1 | Masalah Critical Section & Konsep Konkurensi | 🔴 WAJIB | Race condition; definisi Critical Section; 3 syarat mutlak solusi (Mutual Exclusion, Progress, Bounded Waiting); Peterson's solution (🟡) |
| **Bab 7** | 2 | Mekanisme Konkurensi: Mutex, Spinlock, Semaphore | 🔴 WAJIB | *Mutex Locks* & *Spinlocks* (kelebihan/kekurangan busy waiting); *Counting* vs *Binary Semaphore*; pelacakan nilai operasi `wait()`/`signal()` |
| **Bab 7** | 3 | Contoh Kasus Sinkronisasi Klasik | 🔴 WAJIB | Solusi semaphore Bounded-Buffer (empty, full, mutex); Dining Philosophers problem (bebas deadlock & starvation); Readers-Writers (🟡) |
| **Bab 7** | 4 | Karakterisasi Deadlock, RAG, Prevention, Banker | 🔴 WAJIB | 4 kondisi Coffman; membaca Resource-Allocation Graph (RAG); strategi Prevention vs Avoidance; Algoritma Banker (Safety & Resource-Request) |

---

## 🎯 Matriks Cakupan Kisi-Kisi UTS

Tabel berikut membuktikan bahwa setiap butir dalam Kisi-Kisi UTS memiliki rujukan langsung di catatan asli dan disajikan secara mendalam pada berkas materi SKS:

| No | Butir Cakupan Kisi-Kisi | Lokasi di `Sistem Operasi.md` | Lokasi di Folder `sks/Sistem Operasi/` | Label |
| :---: | :--- | :--- | :--- | :---: |
| 1 | Definisi dan tujuan SO | Bab 1, Subbab 1.1–1.2 (baris 53–94) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 1) | 🔴 |
| 2 | SO sebagai resource allocator | Bab 1, Subbab 1.2 (baris 74–94) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 1) | 🔴 |
| 3 | Dual-mode (user/kernel mode) | Bab 1, Subbab 6.1–6.2 (baris 508–543) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 6) | 🔴 |
| 4 | Privileged instruction | Bab 1, Subbab 6.3 (baris 545–557) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 6) | 🔴 |
| 5 | Hardware Timer & pencegahan loop | Bab 1, Subbab 6.4 (baris 559–570) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 6) | 🟡 |
| 6 | Multiprogramming vs Multitasking | Bab 1, Subbab 7.1–7.2 (baris 573–590) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 7) | 🔴 |
| 7 | Boot loader & inisialisasi kernel | Bab 1 Subbab 2.1 (427) & Bab 2 Subbab 10.2 (1726) | `Bab1` (Subbab 2) & `Bab2` (Subbab 10) | 🟡 |
| 8 | Hypervisor (Type 1 vs Type 2, VMM) | Bab 1, Subbab 9.2 (baris 651–674) | `Bab1_Pengantar_Sistem_Operasi.md` (Subbab 9) | 🔴 |
| 9 | Layanan sistem operasi | Bab 2, Subbab 1.1–1.3 (baris 987–1037) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 1) | 🔴 |
| 10 | Tujuan & kategori system call | Bab 2, Subbab 3.1 & 5.1 (baris 1113, 1285) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 3 & 5) | 🔴 |
| 11 | Perpindahan mode saat system call | Bab 2, Subbab 4.1 (baris 1213–1230) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 4) | 🔴 |
| 12 | Pengiriman parameter system call | Bab 2, Subbab 4.2 (baris 1231–1267) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 4) | 🔴 |
| 13 | API vs System Call | Bab 2, Subbab 3.2 (baris 1124–1156) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 3) | 🔴 |
| 14 | Loader & relokasi biner | Bab 2, Subbab 7.1–7.2 (baris 1417–1444) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 7) | 🔴 |
| 15 | Dynamically Linked Libraries (DLL) | Bab 2, Subbab 7.3 (baris 1446–1467) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 7) | 🔴 |
| 16 | Struktur Monolitik, Layered, Microkernel | Bab 2, Subbab 9.5, 9.7, 9.8 (baris 1556–1636) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 9) | 🔴 |
| 17 | Loadable Kernel Modules (LKM) | Bab 2, Subbab 9.9 (baris 1638–1647) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 9) | 🔴 |
| 18 | Policy vs Mechanism | Bab 2, Subbab 9.2 (baris 1513–1522) | `Bab2_Layanan_dan_Struktur_SO.md` (Subbab 9) | 🔴 |
| 19 | Proses vs Program | Bab 3, Subbab 1.1 (baris 2053–2062) | `Bab3_Proses.md` (Subbab 1) | 🔴 |
| 20 | Bagian memori proses (Text, Data, Heap, Stack) | Bab 3, Subbab 1.2–1.3 (baris 2064–2092) | `Bab3_Proses.md` (Subbab 1) | 🔴 |
| 21 | Blok Kendali Proses (PCB) | Bab 3, Subbab 3.1–3.2 (baris 2139–2176) | `Bab3_Proses.md` (Subbab 3) | 🔴 |
| 22 | Context switch & analisis overhead | Bab 3, Subbab 5.1–5.2 (baris 2228–2253) | `Bab3_Proses.md` (Subbab 5) | 🔴 |
| 23 | Operasi fork(), exec(), wait() | Bab 3, Subbab 7.1 & 7.3 (baris 2286, 2337) | `Bab3_Proses.md` (Subbab 7) | 🔴 |
| 24 | Proses Zombie dan Orphan | Bab 3, Subbab 7.4 (baris 2409–2427) | `Bab3_Proses.md` (Subbab 7) | 🔴 |
| 25 | Lima Status Proses & Transisi State | Bab 3, Subbab 2.1–2.2 (baris 2096–2135) | `Bab3_Proses.md` (Subbab 2) | 🔴 |
| 26 | IPC: Shared Memory vs Message Passing | Bab 3, Subbab 8.2 & 10.1–10.4 (baris 2461, 2579) | `Bab3_Proses.md` (Subbab 8 & 10) | 🔴 |
| 27 | IPC Pipes (Anonymous vs Named FIFO) | Bab 3, Subbab 11.4 (baris 2705–2730) | `Bab3_Proses.md` (Subbab 11) | 🔴 |
| 28 | Manfaat & 4 Model Thread | Bab 4, Subbab 1.4 & 3.1–3.5 (baris 3029, 3130) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 1 & 3) | 🔴 |
| 29 | Implicit Threading & Thread Pool | Bab 4, Subbab 5.1–5.3 (baris 3303–3407) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 5) | 🔴 |
| 30 | Data vs Task Parallelism | Bab 4, Subbab 2.3 (baris 3073–3087) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 2) | 🔴 |
| 31 | Konkurensi vs Paralelisme | Bab 4, Subbab 2.2 (baris 3057–3071) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 2) | 🔴 |
| 32 | Pthreads API (create, join, exit) | Bab 4, Subbab 4.1 (baris 3210–3247) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 4) | 🔴 |
| 33 | Overhead Pembuatan Thread (Paralel vs Serial) | Dihitung via formula efisiensi multithreading | `Bab4_Thread_dan_Konkurensi.md` (Subbab 2) | 🔴 |
| 34 | Hukum Amdahl & Perhitungan Speedup | Bab 4, Subbab 2.4 (baris 3089–3126) | `Bab4_Thread_dan_Konkurensi.md` (Subbab 2) | 🔴 |
| 35 | FCFS, SJF Non-preemptive, Round Robin | Bab 5, Subbab 3.1, 3.2, 3.4 (baris 3865–4025) | `Bab5_Penjadwalan_CPU.md` (Subbab 3) | 🔴 |
| 36 | Perhitungan Waktu Tunggu & Rata-rata | Bab 5, Subbab 2.1 & 3.1–3.4 (baris 3830, 3865) | `Bab5_Penjadwalan_CPU.md` (Subbab 2 & 3) | 🔴 |
| 37 | Pengaruh Ukuran Time Quantum | Bab 5, Subbab 3.4 & 4.1 (baris 3981, 4102) | `Bab5_Penjadwalan_CPU.md` (Subbab 3 & 4) | 🔴 |
| 38 | Evaluasi & Pemilihan Algoritma Penjadwalan | Bab 5, Subbab 4.1 (baris 4102–4133) | `Bab5_Penjadwalan_CPU.md` (Subbab 4) | 🔴 |
| 39 | Rate-Monotonic Scheduling (RMS) | Bab 6, Subbab 3.4 (baris 4454–4487) | `Bab6_Penjadwalan_Real_Time.md` (Subbab 3) | 🔴 |
| 40 | Earliest-Deadline-First (EDF) | Bab 6, Subbab 3.5 (baris 4489–4503) | `Bab6_Penjadwalan_Real_Time.md` (Subbab 3) | 🔴 |
| 41 | Batas Utilisasi CPU Real-Time (Bound) | Bab 6, Subbab 3.4 (baris 4454–4460) | `Bab6_Penjadwalan_Real_Time.md` (Subbab 3) | 🔴 |
| 42 | Deadline Miss pada Penjadwalan Real-Time | Bab 6, Subbab 3.4 (baris 4476–4487) | `Bab6_Penjadwalan_Real_Time.md` (Subbab 3) | 🔴 |
| 43 | Penyusunan Timeline 2 Proses Periodik | Bab 6, Subbab 3.4–3.5 (baris 4462–4503) | `Bab6_Penjadwalan_Real_Time.md` (Subbab 3) | 🔴 |
| 44 | Race Condition & Masalah Critical Section | Bab 7, Subbab 1.1–1.2 (baris 4791–4849) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 1) | 🔴 |
| 45 | Tiga Syarat Mutlak Solusi Critical Section | Bab 7, Subbab 1.3 (baris 4851–4865) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 1) | 🔴 |
| 46 | Mutex Locks dan Spinlocks | Bab 7, Subbab 2.3 (baris 5111–5136) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 2) | 🔴 |
| 47 | Semaphore (Counting vs Binary, wait/signal) | Bab 7, Subbab 2.4 (baris 5138–5196) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 2) | 🔴 |
| 48 | Masalah Sinkronisasi: Bounded Buffer | Bab 7, Subbab 3.1 (baris 5298–5340) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 3) | 🔴 |
| 49 | Masalah Sinkronisasi: Dining Philosophers | Bab 7, Subbab 3.3 (baris 5390–5442) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 3) | 🔴 |
| 50 | Empat Kondisi Deadlock Coffman | Bab 7, Subbab 4.2 (baris 5577–5595) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 4) | 🔴 |
| 51 | Membaca Resource-Allocation Graph (RAG) | Bab 7, Subbab 4.3 (baris 5597–5640) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 4) | 🔴 |
| 52 | Deadlock Prevention vs Avoidance | Bab 7, Subbab 4.5–4.6 (baris 5653–5692) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 4) | 🔴 |
| 53 | Algoritma Banker (Safety & Resource-Request) | Bab 7, Subbab 4.6 (baris 5705–5777) | `Bab7_Sinkronisasi_dan_Deadlock.md` (Subbab 4) | 🔴 |

> [!note] Status Temuan Butir Kisi-Kisi
> Seluruh 53 butir materi cakupan kisi-kisi UTS terbukti **LENGKAP DAN DITEMUKAN** di dalam catatan `Sistem Operasi.md`. Tidak ada butir kisi-kisi yang hilang (*0 missing items*).
