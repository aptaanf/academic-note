---
title: "Panduan Belajar SKS Sistem Operasi"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

# 🚀 Panduan Belajar Sistem Kebut Semalam (SKS) Sistem Operasi

Selamat datang di modul belajar **Sistem Kebut Semalam (SKS) Sistem Operasi (Operating System Concepts - IPB University)**. Berkas ini dirancang khusus untuk menghadapi Ujian Tengah Semester (UTS) dengan memusatkan energi belajar pada topik berbobot tinggi, prosedur hitungan, dan latihan mengingat aktif (*active recall*).

---

## 🎯 Metode Belajar 3-Pass (Strategi Efektif Tanpa Panik)

Gunakan metode tiga putaran (*3-Pass Approach*) berikut secara berurutan untuk memaksimalkan retensi memori jangka pendek:

### Putaran 1: Penguasaan Garis Besar (*Pass 1 - The 10 Commandments*)
1. Buka bagian paling akhir dari setiap berkas bab: **`🧠 10 Hal Wajib Hafal`** (mulai dari [[Bab1_Pengantar_Sistem_Operasi#🧠 10 Hal Wajib Hafal|Bab 1]] hingga [[Bab7_Sinkronisasi_dan_Deadlock#🧠 10 Hal Wajib Hafal|Bab 7]]).
2. Baca seluruh 70 butir rangkuman tersebut secara cepat untuk membangun peta mental (*mental map*) dan mengenali kata kunci utama.

### Putaran 2: Pemahaman Inti & Penguasaan Hitungan (*Pass 2 - Deep Dive*)
1. Baca materi yang bertanda **🔴 WAJIB** pada setiap bab, lalu lanjutkan ke topik bertanda **🟡 PENTING**. Lewati topik bertanda 🟢 dan ⚪.
2. Saat membaca subbab bertipe hitungan, tutup solusinya dan kerjakan ulang langkah-langkah pada callout `> [!example] Prosedur Hitung / Trace & Contoh`.
3. Jawab seluruh soal `> [!question]- Cek Pemahaman` secara mandiri sebelum membuka callout jawaban.

### Putaran 3: Uji Coba Mandiri & Penguatan Kelemahan (*Pass 3 - Active Recall*)
1. Kerjakan seluruh soal pada [[98_Latihan_Hitungan|98_Latihan_Hitungan.md]] untuk memantapkan jenis-jenis soal hitungan dan pelacakan graf/kode.
2. Kerjakan bagian **`⚡ Kuis Kilat Akhir Bab`** pada masing-masing file bab.
3. Gunakan [[99_Prosedur_dan_Rumus|99_Prosedur_dan_Rumus.md]] sebagai lembar contekan (*cheatsheet*) ringkas untuk mengulang seluruh rumus dan tabel perbandingan sesaat sebelum memasuki ruang ujian.

---

## 🗺️ Urutan Belajar Berdasarkan Prioritas Kisi-Kisi UTS

Karena soal hitungan dan *tracing* mencakup sekitar separuh total poin ujian, dahulukan topik hitungan dan mekanisme logika terlebih dahulu:

1. **Prioritas 1: Topik Hitungan dan Tracing Algoritma (Paling Rawan Salah Hitung)**
   - **Penjadwalan CPU Klasik:** FCFS (Convoy Effect), SJF Non-preemptive (AWT minimum), Round Robin (Gantt chart & kuantum) $\to$ [[Bab5_Penjadwalan_CPU#🔴 3. Algoritma Penjadwalan CPU Klasik|Bab 5 Subbab 3]]
   - **Penjadwalan Real-Time:** Rate-Monotonic (utilization bound & timeline), Earliest-Deadline-First (timeline hingga KPK periode, penanda idle `"___"`) $\to$ [[Bab6_Penjadwalan_Real_Time#🔴 3. Penjadwalan Proses pada Sistem Real-Time (Real-Time Scheduling)|Bab 6 Subbab 3]]
   - **Algoritma Bankir (*Banker's Algorithm*):** Perhitungan matriks Need, Safety Algorithm (pencarian safe sequence), Resource-Request Algorithm $\to$ [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]
   - **Hukum Amdahl & Overhead Thread:** Perhitungan Speedup Amdahl dan perbandingan waktu eksekusi thread paralel vs serial $\to$ [[Bab4_Thread_dan_Konkurensi#🔴 2. Pemrograman Multi-Core, Hukum Amdahl, dan Overhead Thread|Bab 4 Subbab 2]]
   - **Tracing Pembuatan Proses `fork()`:** Menghitung jumlah proses ($2^n$) dan isolasi nilai variabel $\to$ [[Bab3_Proses#🔴 7. Operasi Siklus Hidup Proses (fork, exec, wait), Zombie, dan Orphan|Bab 3 Subbab 7]]
   - **Tracing Operasi Semaphore:** Pelacakan nilai $S$ via `wait()` dan `signal()` $\to$ [[Bab7_Sinkronisasi_dan_Deadlock#🔴 2. Mekanisme Konkurensi: Mutex Locks, Spinlocks, dan Semaphores|Bab 7 Subbab 2]]
   - **Membaca Graf RAG:** Menentukan adanya deadlock pada sumber daya instans tunggal vs multi-instans $\to$ [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]

2. **Prioritas 2: Mekanisme Inti & Evaluasi Desain (Soal Pilihan Ganda & Analisis Kasus)**
   - **Proteksi Mode Ganda:** Dual-mode bit (1 vs 0), privileged instructions, dan hardware timer $\to$ [[Bab1_Pengantar_Sistem_Operasi#🔴 6. Operasi Mode Ganda (Dual-Mode) & Proteksi Hardware|Bab 1 Subbab 6]]
   - **Multiprogramming vs Multitasking:** Pembedaan tujuan utilisasi CPU vs waktu respons interaktif $\to$ [[Bab1_Pengantar_Sistem_Operasi#🔴 7. Multiprogramming vs Multitasking (Time-Sharing)|Bab 1 Subbab 7]]
   - **Virtualisasi:** Arsitektur Type 1 Bare-Metal vs Type 2 Hosted Hypervisor $\to$ [[Bab1_Pengantar_Sistem_Operasi#🔴 9. Teknologi Virtualisasi & Hypervisor|Bab 1 Subbab 9]]
   - **System Call & API:** Transisi mode, 3 metode transmisi parameter, 6 taksonomi system call, dan DLL vs static linking $\to$ [[Bab2_Layanan_dan_Struktur_SO#🔴 3. Panggilan Sistem (System Calls) dan Antarmuka Pemrograman Aplikasi (API)|Bab 2 Subbab 3, 4, 5, 7]]
   - **Arsitektur Kernel:** Prinsip Policy vs Mechanism; komparasi Monolitik, Layered, Mikrokernel, dan LKM $\to$ [[Bab2_Layanan_dan_Struktur_SO#🔴 9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi|Bab 2 Subbab 9]]
   - **Manajemen Proses:** Text/Data/Heap/Stack, diagram 5 status proses, PCB, context switch overhead, proses Zombie vs Orphan, IPC Shared Memory vs Message Passing, dan Pipes $\to$ [[Bab3_Proses#🔴 1. Konsep Fundamental Proses & Tata Letak Memori|Bab 3 Subbab 1, 2, 3, 5, 7, 8, 10, 11]]
   - **Thread & Konkurensi:** Konkurensi vs Paralelisme, Data vs Task Parallelism, Model Thread (Many-to-One, One-to-One, Many-to-Many), Pthreads API, dan Thread Pool $\to$ [[Bab4_Thread_dan_Konkurensi#🔴 2. Pemrograman Multi-Core, Hukum Amdahl, dan Overhead Thread|Bab 4 Subbab 2, 3, 4, 5]]
   - **Sinkronisasi & Deadlock:** Tiga syarat Critical Section, Bounded-Buffer semaphores, Dining Philosophers, 4 kondisi Coffman, dan Deadlock Prevention vs Avoidance $\to$ [[Bab7_Sinkronisasi_dan_Deadlock#🔴 1. Masalah Critical Section & Konsep Konkurensi|Bab 7 Subbab 1, 3, 4]]

3. **Prioritas 3: Konsep Pelengkap (Subbab 🟡 PENTING)**
   - Selesaikan sisa subbab bertanda 🟡 pada masing-masing bab untuk mengamankan poin pada soal definisi dan pencocokan istilah (*drag-and-drop*).

---

## 📊 Matriks Distribusi Subbab Materi SKS

| Berkas Materi | Judul Bab | 🔴 Wajib | 🟡 Penting | 🟢 Skim | ⚪ Lewati | Total |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: |
| [Bab 1](Bab1_Pengantar_Sistem_Operasi.md) | Pengantar Sistem Operasi | 4 | 2 | 3 | 3 | 12 |
| [Bab 2](Bab2_Layanan_dan_Struktur_SO.md) | Layanan dan Struktur SO | 6 | 1 | 3 | 0 | 10 |
| [Bab 3](Bab3_Proses.md) | Manajemen Proses | 8 | 2 | 0 | 2 | 12 |
| [Bab 4](Bab4_Thread_dan_Konkurensi.md) | Thread dan Konkurensi | 4 | 1 | 1 | 1 | 7 |
| [Bab 5](Bab5_Penjadwalan_CPU.md) | Penjadwalan CPU | 3 | 1 | 0 | 0 | 4 |
| [Bab 6](Bab6_Penjadwalan_Real_Time.md) | Penjadwalan Real-Time | 1 | 0 | 2 | 1 | 4 |
| [Bab 7](Bab7_Sinkronisasi_dan_Deadlock.md) | Sinkronisasi dan Deadlock | 4 | 0 | 0 | 0 | 4 |
| **TOTAL KESELURUHAN** | **Bab 1 – Bab 7** | **30** | **7** | **9** | **7** | **53** |

---

## ✍️ Tips Ketelitian Format Jawaban Ujian

Berdasarkan petunjuk kisi-kisi resmi, perhatikan aturan penulisan jawaban berikut agar tidak kehilangan poin akibat salah format:
1. **Tanda Desimal:** Pada soal isian/cloze yang membutuhkan nilai pecahan/desimal, **WAJIB menggunakan tanda titik (`.`)**, bukan tanda koma (misal: tulis `2.29` atau `0.828`, bukan `2,29` atau `0,828`).
2. **Nama Fungsi dan Panggilan Sistem:** Tulis nama fungsi/system call secara eksak persis seperti yang ada di catatan (misal: `fork()`, `pthread_create`, `wait`, `systemd`, `CreateProcess`).
3. **Penanda CPU Menganggur pada Real-Time:** Pada pengisian tabel segmen eksekusi timeline Earliest-Deadline-First (EDF), jika CPU dalam kondisi idle tanpa proses yang berjalan, isi kolom proses dengan tanda **tiga garis bawah (`___`)**.
4. **Penyelesaian Tabel RM:** Tabel penjadwalan Rate-Monotonic diisi hingga instance pertama proses kedua ($P_2$) selesai tuntas. Pastikan mencatat secara terpisah saat $P_2$ mengalami *deadline miss* dan saat $P_2$ selesai.
5. **Penyelesaian Tabel EDF:** Tabel penjadwalan EDF diisi hingga mencapai nilai Kelipatan Persekutuan Terkecil (**KPK**) dari kedua periode proses.

---

## 📂 Direktori Navigasi Seluruh Berkas SKS

- 📋 [[00_Manifest|00_Manifest.md]]: Pemetaan klasifikasi prioritas dan Matriks Cakupan Kisi-Kisi UTS 100%.
- 📘 [[Bab1_Pengantar_Sistem_Operasi|Bab1_Pengantar_Sistem_Operasi.md]]: Peran SO, Dual-Mode, Privileged Instructions, Timer, Multiprogramming vs Multitasking, Booting, Hypervisor.
- 📗 [[Bab2_Layanan_dan_Struktur_SO|Bab2_Layanan_dan_Struktur_SO.md]]: Layanan SO, System Call & API, Transmisi Parameter, Loader, DLL, Arsitektur Monolitik/Layered/Mikrokernel/LKM, Policy vs Mechanism.
- 📕 [[Bab3_Proses|Bab3_Proses.md]]: Segmen Memori (Text, Data, Heap, Stack), 5 Status Proses, PCB, Context Switch, `fork()` / `exec()` / `wait()`, Zombie & Orphan, IPC (Shared Memory vs Message Passing), Pipes.
- 📙 [[Bab4_Thread_dan_Konkurensi|Bab4_Thread_dan_Konkurensi.md]]: Konkurensi vs Paralelisme, Data vs Task Parallelism, Hukum Amdahl, Overhead Thread Paralel vs Serial, Model Thread, Pthreads, Thread Pool.
- 📓 [[Bab5_Penjadwalan_CPU|Bab5_Penjadwalan_CPU.md]]: Metrik Penjadwalan, FCFS (Convoy Effect), SJF Non-preemptive, Round Robin & Kuantum Waktu, Evaluasi Deterministik.
- 📒 [[Bab6_Penjadwalan_Real_Time|Bab6_Penjadwalan_Real_Time.md]]: Rate-Monotonic (RMS), Batas Utilisasi Liu & Layland, Earliest-Deadline-First (EDF), Timeline Segmen & Deadline Miss.
- 📔 [[Bab7_Sinkronisasi_dan_Deadlock|Bab7_Sinkronisasi_dan_Deadlock.md]]: Race Condition, 3 Syarat Critical Section, Mutex, Spinlock, Semaphore, Bounded-Buffer, Dining Philosophers, 4 Kondisi Coffman, RAG, Prevention vs Avoidance, Algoritma Bankir.
- 📑 [[99_Prosedur_dan_Rumus|99_Prosedur_dan_Rumus.md]]: Kumpulan seluruh rumus, prosedur langkah demi langkah, dan tabel komparasi lintas bab siap cetak.
- 📝 [[98_Latihan_Hitungan|98_Latihan_Hitungan.md]]: Bank 31 soal hitungan dan tracing terverifikasi (mudah, sedang, jebakan) beserta solusi lengkap.
- 📊 [[LAPORAN|LAPORAN.md]]: Laporan audit matematis, kompresi berkas, verifikasi klaim acak, temuan bug catatan asli, dan analisis perbedaan kode mata kuliah.
