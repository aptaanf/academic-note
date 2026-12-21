---
title: "Buku Panduan Rumus, Prosedur Hitung, dan Tabel Lintas Bab"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

# 📑 Buku Panduan Rumus, Prosedur Hitung, dan Tabel Lintas Bab

Berkas ini memuat seluruh ringkasan formula matematis, urutan langkah perhitungan, prosedur *tracing* algoritma/kode, diagram alur, dan tabel perbandingan arsitektur untuk seluruh materi Bab 1 hingga Bab 7. Siap digunakan sebagai bahan rujukan utama dan pembuatan *cheatsheet* tulisan tangan.

---

## 🧮 1. Prosedur Hitung & Rumus Penjadwalan CPU Klasik

Rujukan: [[Bab5_Penjadwalan_CPU#🔴 3. Algoritma Penjadwalan CPU Klasik|Bab 5 Subbab 3]]

### Konvensi Hitungan Standar Ujian
1. Seluruh proses tiba pada waktu $t = 0$.
2. Urutan antrean awal mengikuti nomor urut proses ($P_1, P_2, P_3, \dots$).
3. SJF beroperasi secara **Non-Preemptive** (burst terkecil jalan duluan hingga selesai).
4. Pada Round Robin, proses yang kuantum waktunya habis sebelum tuntas langsung masuk ke **belakang antrean ready**.

### Formula Dasar Metrik Kinerja
- **Waktu Perputaran (*Turnaround Time - TAT*):**
  $$\text{TAT} = t_{\text{selesai}} - t_{\text{tiba}}$$
- **Waktu Tunggu (*Waiting Time - WT*):**
  $$\text{WT} = \text{TAT} - \text{Burst Time}$$
- **Rata-rata Waktu Tunggu (*Average Waiting Time - AWT*):**
  $$\text{AWT} = \frac{\sum_{i=1}^{n} \text{WT}_i}{n}$$

---

### Prosedur Langkah demi Langkah

#### A. Prosedur FCFS (First-Come, First-Served)
1. Gambarkan Gantt Chart secara linier mengikuti urutan kedatangan antrean ($P_1 \to P_2 \to P_3 \to \dots$).
2. Waktu selesai $P_i$ adalah waktu selesai proses sebelumnya ditambah burst time $P_i$.
3. Hitung $\text{WT}_i = t_{\text{mulai } i} - t_{\text{tiba } i}$.
4. Jumlahkan seluruh $\text{WT}$ lalu bagi dengan jumlah proses $n$.

#### B. Prosedur SJF Non-Preemptive
1. Urutkan seluruh proses berdasarkan durasi **Burst Time secara menaik (terkecil ke terbesar)**.
2. Jika ada dua proses dengan burst time sama, dahulukan proses yang memiliki nomor urut lebih kecil.
3. Gambarkan Gantt Chart sesuai urutan burst terkecil tersebut.
4. Hitung $\text{WT}_i$ dan rata-ratanya (dijamin menghasilkan nilai AWT paling minimum).

#### C. Prosedur Round Robin (Kuantum Waktu $q$)
1. Buat struktur antrean ready queue: $[P_1, P_2, P_3, \dots]$. Waktu saat ini $t = 0$.
2. Ambil proses terdepan dari antrean ($P_{\text{depan}}$):
   - Jika sisa burst $\le q$: jalankan selama sisa burst hingga tuntas, catat $t_{\text{selesai}}$, keluarkan dari antrean.
   - Jika sisa burst $> q$: jalankan selama tepat $q$ satuan, kurangi sisa burst sebesar $q$, lalu masukkan kembali $P_{\text{depan}}$ ke **urutan paling belakang antrean**.
3. Ulangi hingga seluruh proses tuntas dan antrean kosong.
4. Hitung $\text{WT}_i = t_{\text{selesai } i} - \text{Burst Awal}_i$.

---

## ⏱️ 2. Prosedur Hitung & Rumus Penjadwalan Real-Time (RM & EDF)

Rujukan: [[Bab6_Penjadwalan_Real_Time#🔴 3. Penjadwalan Proses pada Sistem Real-Time (Real-Time Scheduling)|Bab 6 Subbab 3]]

### Konvensi Standar Ujian
1. Proses periodik dinyatakan dengan pasangan $(p, t)$: periode $p$ dan waktu eksekusi $t$.
2. Tenggat waktu (*deadline*) setiap instance adalah **akhir periodenya** ($d = p$).
3. Instance pertama seluruh proses tiba serentak pada $t = 0$.
4. **Rate-Monotonic (RM):** Prioritas statis (periode lebih pendek $p$ = prioritas lebih tinggi), preemptive. Proses yang melewati deadline tetap dijalankan sampai selesai. Tabel diisi sampai instance pertama $P_2$ selesai.
5. **Earliest-Deadline-First (EDF):** Prioritas dinamis (deadline terdekat = prioritas tertinggi). Bila deadline sama, proses yang sedang berjalan dilanjutkan. Tabel diisi sampai **KPK kedua periode**. Tulis `"___"` bila CPU idle.

### Formula Matematis Real-Time
- **Utilisasi Proses Tunggal:** $U_i = \frac{t_i}{p_i}$
- **Total Utilisasi Sistem:** $U = \sum_{i=1}^{n} \frac{t_i}{p_i}$
- **Batas Utilisasi Liu & Layland (Rate-Monotonic):**
  $$U \le n \left(2^{1/n} - 1\right)$$
  - $n = 1 \implies U \le 1.0\quad (100\%)$
  - $n = 2 \implies U \le 2(\sqrt{2}-1) \approx \mathbf{0.8284}\quad (82.84\%)$
  - $n \to \infty \implies U \to \ln(2) \approx \mathbf{0.6931}\quad (69.31\%)$
- **Batas Utilisasi EDF:** $U \le 1.0\quad (100\%)$

---

## ⚡ 3. Hukum Amdahl & Overhead Pembuatan Thread

Rujukan: [[Bab4_Thread_dan_Konkurensi#🔴 2. Pemrograman Multi-Core, Hukum Amdahl, dan Overhead Thread|Bab 4 Subbab 2]]

### Formula Hukum Amdahl
$$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$$
$$\text{Speedup}_{\max} = \frac{1}{S} \quad (N \to \infty)$$
- $S$: Bagian serial program ($0 \le S \le 1$).
- $1 - S$: Bagian paralel program.
- $N$: Jumlah core prosesor.

### Formula Overhead Pembuatan Thread (Konvensi Kisi-Kisi)
Pekerjaan total $T$ dibagi rata ke $n$ thread $\implies T_{\text{thread}} = \frac{T}{n}$. Tiap thread memiliki overhead pembuatan $o$.
1. **Dibuat Paralel (Simultan):**
   $$T_{\text{total}} = \frac{T}{n} + o$$
2. **Dibuat Serial (Bergantian Satu per Satu):**
   $$T_{\text{total}} = \frac{T}{n} + (n \times o)$$

---

## 🏦 4. Prosedur Algoritma Bankir (*Banker's Algorithm*)

Rujukan: [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]

### Matriks Kebutuhan (*Need Matrix*)
$$\mathbf{\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]}$$

### Algoritma Keselamatan (*Safety Algorithm*)
1. Set $\text{Work} = \text{Available}$ dan $\text{Finish}[i] = \text{False}$ untuk semua $i$.
2. Cari proses $P_i$ yang memenuhi: $\text{Finish}[i] == \text{False}$ dan $\text{Need}_i \le \text{Work}$.
3. Jika ditemukan:
   $$\text{Work} = \text{Work} + \text{Allocation}_i$$
   $$\text{Finish}[i] = \text{True}$$
   Catat $P_i$ ke Safe Sequence, kembali ke Langkah 2.
4. Jika seluruh proses $\text{Finish} == \text{True} \implies$ **SISTEM AMAN (*SAFE STATE*)**.

### Algoritma Permintaan Sumber Daya (*Resource-Request Algorithm*)
Jika $P_i$ meminta $\text{Request}_i$:
1. Periksa apakah $\text{Request}_i \le \text{Need}_i$. Jika tidak $\implies$ Error.
2. Periksa apakah $\text{Request}_i \le \text{Available}$. Jika tidak $\implies$ $P_i$ harus menunggu.
3. Simulasikan alokasi:
   - $\text{Available} \leftarrow \text{Available} - \text{Request}_i$
   - $\text{Allocation}_i \leftarrow \text{Allocation}_i + \text{Request}_i$
   - $\text{Need}_i \leftarrow \text{Need}_i - \text{Request}_i$
4. Jalankan *Safety Algorithm*. Jika Safe $\implies$ **Alokasi Diberikan**. Jika Unsafe $\implies$ **Ditolak/Menunggu**.

---

## 🌿 5. Prosedur Tracing `fork()`, Semaphore, dan Pembacaan RAG

### A. Prosedur Penelusuran Pemanggilan `fork()`
Rujukan: [[Bab3_Proses#🔴 7. Operasi Siklus Hidup Proses (fork, exec, wait), Zombie, dan Orphan|Bab 3 Subbab 7]]
1. **Jumlah Proses:** $n$ pemanggilan `fork()` mandiri berurutan menghasilkan:
   $$\text{Total Proses} = 2^n \quad\text{dan}\quad \text{Anak Baru} = 2^n - 1$$
2. **Nilai Kembalian:**
   - Pada proses anak: `fork() == 0`.
   - Pada proses induk: `fork() == PID anak (> 0)`.
3. **Isolasi Memori:** Variabel yang diubah oleh anak setelah `fork()` **TIDAK memengaruhi variabel milik induk** (ruang memori terpisah).

### B. Prosedur Penelusuran Nilai Semafor
Rujukan: [[Bab7_Sinkronisasi_dan_Deadlock#🔴 2. Mekanisme Konkurensi: Mutex Locks, Spinlocks, dan Semaphores|Bab 7 Subbab 2]]
- `wait(S)`: $S \leftarrow S - 1$. Jika $S < 0$, proses diblokir tidur.
- `signal(S)`: $S \leftarrow S + 1$. Jika ada proses tidur, bangunkan satu proses.
- Besar nilai negatif $|S|$ menyatakan jumlah proses yang sedang tidur di antrean.

### C. Teorema Pembacaan Graf RAG (Resource-Allocation Graph)
Rujukan: [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]
- **Panah Permintaan:** $P_i \to R_j$ (Proses meminta Sumber Daya).
- **Panah Penugasan:** $R_j \to P_i$ (Sumber Daya dipegang Proses).
- **Aturan Evaluasi:**
  1. Jika **TIDAK ADA SIKLUS** $\implies$ **Pasti Tidak Deadlock**.
  2. Jika **ADA SIKLUS**:
     - Sumber daya **Single-Instance** (1 titik) $\implies$ **PASTI DEADLOCK**.
     - Sumber daya **Multi-Instance** (banyak titik) $\implies$ **Mungkin Deadlock, Mungkin Tidak** (evaluasi apakah ada proses di luar siklus yang bisa selesai dan melepaskan sumber daya).

---

## 🔄 6. Diagram Transisi Status Proses

Rujukan: [[Bab3_Proses#🔴 2. Status Proses dan Siklus Hidup Eksekusi (Process State)|Bab 3 Subbab 2]]

```
                +---------------------------------------+
                |                                       |
                |           Kuantum Habis               |
                |       +-----------------------+       |
                |       |                       |       |
                v       v                       |       |
  [NEW] ----> [READY] -----> [RUNNING] ---------+       |
    |                   ^        |                      |
    | (Admitted)        |        | (Minta I/O)          |
    |                   |        v                      |
    |                   +---- [WAITING] <---------------+
    |                           (I/O Selesai)
    |
    +-----> [TERMINATED] (Exit)
```

---

## 🚫 7. Empat Kondisi Deadlock Coffman & Metode Pencegahannya

Rujukan: [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]

| Kondisi Coffman | Definisi Singkat | Strategi Pencegahan (*Deadlock Prevention*) |
| :--- | :--- | :--- |
| **1. Mutual Exclusion** | Sumber daya bersifat non-sharable (hanya 1 proses dalam 1 waktu). | Jadikan sharable (misal: berkas *read-only*). Namun sumber daya intrinsik seperti printer tidak bisa dibuat sharable. |
| **2. Hold and Wait** | Proses memegang sumber daya sambil menunggu sumber daya lain. | Wajibkan proses meminta seluruh sumber daya sekaligus di awal, atau hanya boleh meminta jika tidak sedang memegang sumber daya apa pun. |
| **3. No Preemption** | Sumber daya tidak dapat direbut paksa dari proses pemegang. | Jika proses meminta sumber daya yang sibuk, semua sumber daya yang sedang dipegangnya direbut paksa (*preempted*) dan proses harus menunggu. |
| **4. Circular Wait** | Rantai proses saling menunggu secara melingkar. | Tetapkan penomoran urutan linier global $F: R \to \mathbb{N}$; proses hanya diizinkan meminta sumber daya dengan urutan nomor menaik secara ketat ($F(R_j) > F(R_i)$). |

---

## ⚖️ 8. Matriks Tabel Komparasi Inti Lintas Bab

### A. Model Multithreading
Rujukan: [[Bab4_Thread_dan_Konkurensi#🔴 3. Model-Model Multithreading (Pemetaan User ke Kernel Thread)|Bab 4 Subbab 3]]

| Model | Pemetaan | Kelebihan | Kelemahan |
| :--- | :--- | :--- | :--- |
| **Many-to-One** | Banyak User $\to$ 1 Kernel | Sangat efisien, hemat memori | Blocking pada 1 thread memblokir seluruh proses; tidak bisa paralel di multi-core |
| **One-to-One** | 1 User $\to$ 1 Kernel | Konkurensi sejati, bisa paralel | Overhead pembuatan kernel thread tinggi jika jumlah masif (Standar Linux & Windows) |
| **Many-to-Many** | Banyak User $\to$ Banyak Kernel | Fleksibel, tanpa limit thread | Arsitektur penjadwalan kernel sangat rumit |

---

### B. Penjadwalan Real-Time: RM vs EDF
Rujukan: [[Bab6_Penjadwalan_Real_Time#🔴 3. Penjadwalan Proses pada Sistem Real-Time (Real-Time Scheduling)|Bab 6 Subbab 3]]

| Kriteria | Rate-Monotonic (RM) | Earliest-Deadline-First (EDF) |
| :--- | :--- | :--- |
| **Prioritas** | **Statis** (Periode lebih pendek = prioritas lebih tinggi) | **Dinamis** (Deadline terdekat = prioritas tertinggi) |
| **Batas Utilisasi** | $U \le n(2^{1/n}-1)$ ($\approx 82.8\%$ untuk 2 proses) | **Maksimum 100% ($U \le 1.0$)** |
| **Implementasi** | Sangat sederhana, overhead rendah | Membutuhkan pelacakan deadline dinamis di runtime |

---

### C. Penanganan Deadlock: Prevention vs Avoidance
Rujukan: [[Bab7_Sinkronisasi_dan_Deadlock#🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker|Bab 7 Subbab 4]]

| Kriteria | Deadlock Prevention | Deadlock Avoidance |
| :--- | :--- | :--- |
| **Prinsip** | Menggugurkan salah satu dari 4 syarat Coffman secara statis | Mengevaluasi status alokasi dinamis via Algoritma Bankir |
| **Informasi Awal** | Tidak butuh informasi klaim masa depan | Membutuhkan deklarasi alokasi maksimum (*Max Claim*) di awal |
| **Utilisasi Sistem** | Rendah (sangat kaku dan konservatif) | Jauh lebih optimal dan fleksibel |

---

### D. Enam Kategori Panggilan Sistem (System Call Taxonomy)
Rujukan: [[Bab2_Layanan_dan_Struktur_SO#🔴 5. Taksonomi Jenis-Jenis Panggilan Sistem|Bab 2 Subbab 5]]

| Kategori | Tugas Pokok | Contoh POSIX | Contoh Win32 |
| :--- | :--- | :--- | :--- |
| **Process Control** | Buat/terminasi proses, alokasi memori | `fork()`, `exit()`, `wait()` | `CreateProcess()`, `ExitProcess()` |
| **File Management** | Buka, baca, tulis, tutup berkas | `open()`, `read()`, `write()`, `close()` | `CreateFile()`, `ReadFile()` |
| **Device Management** | Kontrol perangkat keras I/O | `ioctl()`, `read()`, `write()` | `SetConsoleMode()` |
| **Information** | Waktu sistem, PID, data akuntansi | `getpid()`, `time()`, `alarm()` | `GetCurrentProcessId()` |
| **Communications** | Pertukaran pesan, pipa, memori bersama | `pipe()`, `shmget()`, `mmap()` | `CreatePipe()`, `MapViewOfFile()` |
| **Protection** | Izin berkas, kepemilikan keamanan | `chmod()`, `chown()` | `SetFileSecurity()` |

---

### E. Struktur Kernel Sistem Operasi
Rujukan: [[Bab2_Layanan_dan_Struktur_SO#🔴 9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi|Bab 2 Subbab 9]]

| Arsitektur | Lokasi Komponen | Kelebihan | Kelemahan |
| :--- | :--- | :--- | :--- |
| **Monolitik** | Semua di satu ruang kernel | Kinerja komputasi paling cepat | Driver cacat meruntuhkan seluruh kernel |
| **Layered** | $N$ lapisan hierarkis terisolasi | Sangat modular, mudah didebug | Kinerja lambat melintasi banyak lapisan |
| **Mikrokernel** | Hanya fungsi minimal di kernel; sisanya di user space | Sangat stabil dan aman | Penurunan performa akibat overhead pesan IPC |
| **LKM (Modul)** | Kernel monolitik dengan modul dinamis | Performa monolitik + fleksibilitas runtime | Modul jahat tetap dapat merusak kernel |
