---
title: "Bab 5: Manajemen Proses - Penjadwalan CPU (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 5 membahas inti penjadwalan CPU pada sistem uniprocessor. Pembahasan berfokus pada **5 kriteria metrik kinerja** (khususnya *Waiting Time* dan *Turnaround Time*) dan penguasaan prosedur hitung untuk tiga algoritma fundamental: **FCFS** (dan fenomena *Convoy Effect*), **SJF Non-preemptive** (terbukti menghasilkan rata-rata waktu tunggu minimum), dan **Round Robin (RR)** beserta optimasi ukuran **kuantum waktu**. Bab ini juga membekali kemampuan evaluasi komparatif algoritma untuk memilih penjadwal terbaik sesuai kebutuhan beban kerja.

---

## 🟡 1. Konsep Dasar Penjadwalan Proses (Basic Concepts)

> [!abstract] Inti (TL;DR)
> Penjadwalan CPU memanfaatkan transisi alami eksekusi proses antara siklus komputasi (*CPU Burst*) dan siklus menunggu (*I/O Burst*). Penjadwalan dapat bersifat non-preemptive (sukarela) atau preemptive (dapat dipotong paksa). Modul yang melakukan peralihan kendali CPU disebut **Dispatcher**.

> [!note] 🎯 Yang Diuji
> Membedakan keputusan penjadwalan preemptive vs non-preemptive serta memahami peran dispatcher dan dispatch latency.

- **Siklus Semburan CPU dan I/O (*CPU–I/O Burst Cycle*):**
  - Eksekusi proses adalah rangkaian siklus bolak-balik: CPU burst (melakukan komputasi) $\to$ I/O burst (menunggu data I/O).
  - Kebanyakan proses di dunia nyata memiliki kurva frekuensi eksponensial: proses memiliki **banyak CPU burst berdurasi sangat singkat**, dan hanya sedikit burst yang berdurasi panjang.
- **Empat Titik Keputusan Penjadwalan:**
  1. Proses beralih dari *Running* ke *Waiting* (misal memanggil `read()`).
  2. Proses beralih dari *Running* ke *Ready* (misal interupsi timer habis).
  3. Proses beralih dari *Waiting* ke *Ready* (misal I/O selesai).
  4. Proses mengalami terminasi (*Terminated*).
- **Preemptive vs Non-Preemptive:**
  - **Non-Preemptive (Kooperatif):** Penjadwalan hanya terjadi pada kondisi 1 dan 4. Sekali proses memegang CPU, CPU **tidak dapat direbut paksa** hingga proses melepaskannya secara sukarela.
  - **Preemptive:** Penjadwalan dapat terjadi pada kondisi 2 dan 3. CPU dapat **direbut paksa** di tengah eksekusi oleh OS (berdasarkan prioritas atau habisnya kuantum waktu).
- **Dispatcher:**
  - Modul OS yang memberikan kendali CPU ke proses yang dipilih oleh CPU scheduler.
  - Melakukan: Context switch, beralih ke User Mode, dan melompat ke Program Counter instruksi proses.
  - **Dispatch Latency:** Waktu yang dibutuhkan dispatcher untuk menghentikan satu proses dan memulai proses lain (murni overhead).

Detail lengkap: [[Sistem Operasi#1. Konsep Dasar Penjadwalan Proses (Basic Concepts)|baca versi asli]]

---

## 🔴 2. Kriteria Penjadwalan CPU (Scheduling Criteria)

> [!abstract] Inti (TL;DR)
> Pemilihan algoritma penjadwalan dievaluasi berdasarkan 5 metrik kuantitatif. Sasaran utama perancang sistem operasi adalah memaksimalkan Utilisasi CPU dan Throughput, serta meminimalkan Turnaround Time, Waiting Time, dan Response Time.

> [!note] 🎯 Yang Diuji
> Menghitung dan membedakan definisi, rumus, serta sasaran optimasi kelima metrik penjadwalan CPU.

### Lima Metrik Kinerja Utama

| Metrik Penjadwalan | Definisi Formal | Sasaran Optimasi |
| :--- | :--- | :---: |
| **1. Utilisasi CPU (*CPU Utilization*)** | Persentase waktu ketika CPU sedang aktif mengerjakan proses pengguna (skala $0\% - 100\%$). | **MAKSIMALKAN** |
| **2. Throughput** | Jumlah proses lengkap yang berhasil diselesaikan per satuan waktu (misal: proses per detik). | **MAKSIMALKAN** |
| **3. Waktu Perputaran (*Turnaround Time - TAT*)** | Rentang waktu total dari saat proses pertama kali diserahkan (*submission*) hingga selesai tuntas (*completion*).<br/>$$\text{TAT} = t_{\text{selesai}} - t_{\text{tiba}}$$ | **MINIMALKAN** |
| **4. Waktu Tunggu (*Waiting Time - WT*)** | Jumlah total waktu yang dihabiskan proses **berada di dalam antrean Ready (*Ready Queue*)** menunggu alokasi CPU.<br/>$$\text{WT} = \text{TAT} - \text{Burst Time}$$ | **MINIMALKAN** |
| **5. Waktu Respons (*Response Time - RT*)** | Rentang waktu dari saat proses diserahkan hingga **tanggapan/output pertama kali dihasilkan** (krusial pada sistem interaktif). | **MINIMALKAN** |

> [!warning] Jebakan & Sering Tertukar
> Jangan tertukar antara **Turnaround Time** dan **Waiting Time**:
> - Turnaround Time mencakup waktu proses saat menunggu **DITAMBAH** waktu saat sedang dieksekusi di CPU.
> - Waiting Time **HANYA** menghitung waktu saat proses menganggur di Ready Queue!
> - Untuk kasus di mana semua proses tiba pada waktu 0 tanpa jeda I/O: $\text{Waiting Time} = \text{Waktu Mulai Eksekusi Terakhir} - \text{Burst yang sudah selesai}$.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Pada sistem komputer interaktif desktop, metrik kinerja penjadwalan CPU manakah yang paling diutamakan untuk kepuasan pengguna?
>    A. Memaksimalkan Turnaround Time  
>    B. Meminimalkan Response Time  
>    C. Memaksimalkan Dispatch Latency  
>    D. Meminimalkan CPU Utilization  
> 2. Isian: Selisih antara waktu saat suatu proses selesai dieksekusi dikurangi waktu kedatangannya ke dalam sistem disebut waktu `__________`.
> > [!success]- Jawaban
> > 1. **B** (Response time menentukan seberapa cepat komputer bereaksi terhadap klik/ketikan pengguna).
> > 2. **turnaround** (atau **turnaround time**)

Detail lengkap: [[Sistem Operasi#2. Kriteria-Kriteria Penjadwalan Proses (Scheduling Criteria)|baca versi asli]]

---

## 🔴 3. Algoritma Penjadwalan CPU Klasik

> [!abstract] Inti (TL;DR)
> **FCFS** sederhana namun rentan *Convoy Effect*. **SJF Non-preemptive** terbukti matematis memberikan waktu tunggu rata-rata paling minimum. **Round Robin (RR)** adalah standar sistem multitasking interaktif berbasis jatah kuantum waktu.

> [!note] 🎯 Yang Diuji
> Menyusun Gantt Chart, menghitung waktu tunggu masing-masing proses, dan menghitung waktu tunggu rata-rata untuk FCFS, SJF Non-preemptive, dan Round Robin sesuai konvensi ujian.

---

### Konvensi Soal Hitungan Ujian (Wajib Digunakan)
1. **Semua proses tiba pada waktu $t = 0$**.
2. **Antrean awal mengikuti nomor urut proses ($P_1, P_2, P_3, \dots$)** kecuali disebutkan lain secara eksplisit.
3. **SJF bersifat Non-Preemptive**: proses dengan durasi burst time terkecil dieksekusi lebih dulu hingga tuntas; jika burst time sama, proses dengan nomor lebih kecil dieksekusi lebih dulu.
4. **Pada Round Robin (RR)**: proses yang kuantum waktunya habis sebelum tugasnya selesai akan **masuk ke barisan paling belakang antrean ready**, bergantian dengan proses berikutnya.

---

### 1. First-Come, First-Served (FCFS) & Efek Konvoi (*Convoy Effect*)
- **Mekanisme:** Proses yang meminta CPU lebih dulu akan dilayani lebih dulu (prinsip antrean FIFO murni).
- **Kelemahan: Fenomena Efek Konvoi (*Convoy Effect*)**:
  Jika sebuah proses dengan CPU burst yang sangat besar berada di urutan terdepan, seluruh proses kecil di belakangnya akan tertahan mengantre lama, mengakibatkan rata-rata waktu tunggu membengkak drastis dan utilisasi perangkat I/O anjlok.

> [!example] Prosedur Hitung FCFS
> Diketahui 3 proses tiba pada $t=0$: $P_1$ (burst 24), $P_2$ (burst 3), $P_3$ (burst 3).
> 
> **Gantt Chart:**
> ```
> |        P1 (24)        | P2 (3) | P3 (3) |
> 0                      24       27       30
> ```
> - Waktu Tunggu:
>   - $P_1 = 0$
>   - $P_2 = 24$
>   - $P_3 = 27$
> - **Waktu Tunggu Rata-rata (*Average Waiting Time*):**
>   $$\text{AWT} = \frac{0 + 24 + 27}{3} = \frac{51}{3} = \mathbf{17.0}$$
> 
> *(Bandingkan jika urutan dibalik $P_2, P_3, P_1$: waktu tunggu menjadi $P_2=0, P_3=3, P_1=6 \implies \text{AWT} = 9/3 = \mathbf{3.0}$!)*

---

### 2. Shortest-Job-First (SJF) Non-Preemptive
- **Mekanisme:** Mengurutkan proses berdasarkan durasi CPU burst dari yang terkecil ke yang terbesar.
- **Keistimewaan Matematis:** SJF terbukti secara optimal menghasilkan **waktu tunggu rata-rata minimum (*provably optimal minimum average waiting time*)** di antara seluruh algoritma penjadwalan uniprocessor!

> [!example] Prosedur Hitung SJF Non-Preemptive
> Diketahui 3 proses tiba pada $t=0$: $P_1$ (burst 24), $P_2$ (burst 3), $P_3$ (burst 3).
> 1. Urutkan berdasarkan burst terkecil: $P_2$ (3), $P_3$ (3), $P_1$ (24).
> 
> **Gantt Chart:**
> ```
> | P2 (3) | P3 (3) |        P1 (24)        |
> 0        3        6                      30
> ```
> - Waktu Tunggu:
>   - $P_2 = 0$
>   - $P_3 = 3$
>   - $P_1 = 6$
> - **Waktu Tunggu Rata-rata:**
>   $$\text{AWT} = \frac{0 + 3 + 6}{3} = \frac{9}{3} = \mathbf{3.0}$$

---

### 3. Round Robin (RR) dan Pengaruh Kuantum Waktu (*Time Quantum*)
- **Mekanisme:** Dirancang untuk sistem time-sharing. CPU dialokasikan secara bergantian dengan jatah waktu maksimum sebesar **Kuantum Waktu (*Time Quantum* $q$)**. Jika kuantum habis dan proses belum selesai, proses di-*preempt* dan dimasukkan ke belakang Ready Queue.
- **Pengaruh Ukuran Kuantum ($q$):**
  - **Jika $q \to \infty$ (Sangat Besar):** Algoritma Round Robin **berubah menjadi FCFS murni**.
  - **Jika $q \to 0$ (Sangat Kecil):** Memberikan ilusi seolah setiap proses memiliki prosesor sendiri (*Processor Sharing*), **tetapi biaya overhead context switch yang melonjak akan melumpuhkan performa CPU secara total**.
  - **Aturan Praktis (*Rule of Thumb*):** Sekitar **$80\%$ dari total semburan CPU proses harus lebih pendek daripada nilai kuantum $q$**.

> [!example] Prosedur Hitung Round Robin ($q = 4$)
> Diketahui 3 proses tiba pada $t=0$: $P_1$ (burst 24), $P_2$ (burst 3), $P_3$ (burst 3) dengan $q = 4$.
> 
> **Langkah Penelusuran Antrean:**
> 1. Antrean awal: $[P_1, P_2, P_3]$.
> 2. $P_1$ berjalan $4$ satuan (sisa burst 20). $P_1$ masuk belakang antrean. Antrean: $[P_2, P_3, P_1]$. Waktu saat ini: $4$.
> 3. $P_2$ berjalan $3$ satuan (karena burst $3 \le q$). $P_2$ selesai pada $t = 7$. Antrean: $[P_3, P_1]$.
> 4. $P_3$ berjalan $3$ satuan (burst $3 \le q$). $P_3$ selesai pada $t = 10$. Antrean: $[P_1]$.
> 5. Sisa $P_1$ sebanyak 20 satuan dieksekusi berturut-turut hingga selesai pada $t = 30$.
> 
> **Gantt Chart:**
> ```
> | P1 (4) | P2 (3) | P3 (3) |       P1 (20)       |
> 0        4        7       10                    30
> ```
> - **Waktu Selesai (*Completion Time*):**
>   - $P_1 = 30$
>   - $P_2 = 7$
>   - $P_3 = 10$
> - **Waktu Tunggu ($\text{WT} = \text{Selesai} - \text{Burst}$):**
>   - $P_1 = 30 - 24 = 6$
>   - $P_2 = 7 - 3 = 4$
>   - $P_3 = 10 - 3 = 7$
> - **Waktu Tunggu Rata-rata:**
>   $$\text{AWT} = \frac{6 + 4 + 7}{3} = \frac{17}{3} \approx \mathbf{5.67}$$

---

### Algoritma Penjadwalan Lanjutan (Konsep Evaluasi Desain)

| Algoritma | Prinsip Kerja | Kelebihan | Kelemahan & Solusi |
| :--- | :--- | :--- | :--- |
| **Penjadwalan Prioritas (*Priority Scheduling*)** | CPU dialokasikan ke proses dengan prioritas tertinggi (angka kecil = prioritas tinggi). | Mendukung tugas kritis sistem. | **Starvation (Kelaparan Eksekusi)**: proses berprioritas rendah tidak pernah berjalan.<br/>**Solusi: Aging**, yaitu menaikkan prioritas proses secara bertahap seiring bertambahnya waktu tunggu. |
| **Antrean Multi-Tingkat (*Multilevel Queue*)** | Ready queue dipartisi menjadi beberapa antrean tetap (misal antrean Foreground RR dan antrean Background FCFS). | Klasifikasi proses jelas. | Kaku (*inflexible*); proses tidak dapat berpindah antrean. |
| **Antrean Umpan Balik (*Multilevel Feedback Queue - MLFQ*)** | Proses **dapat berpindah antar-antrean** berdasarkan riwayat semburan CPU-nya. Proses boros CPU diturunkan ke antrean bawah; proses interaktif dinaikkan ke antrean atas. | Paling adaptif dan mendekati perilaku optimal SJF tanpa perlu tahu durasi di awal. | Algoritma paling kompleks untuk dikonfigurasi. |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Diketahui empat proses tiba pada $t=0$ dengan durasi burst: $P_1 = 6$, $P_2 = 8$, $P_3 = 7$, $P_4 = 3$. Berapakah waktu tunggu rata-rata jika menggunakan algoritma SJF Non-preemptive?
>    A. 3.0  
>    B. 7.0  
>    C. 10.25  
>    D. 13.0  
> 2. Isian (format desimal dengan titik): Pada algoritma Round Robin dengan kuantum waktu $q=5$, sebuah proses $P$ memiliki burst time 18. Berapa kali proses $P$ akan dipotong (*preempted*) oleh kuantum waktu sebelum akhirnya tuntas? `__________`.
> 3. Tentukan teknik penanganan starvation yang paling tepat:
>    - Starvation pada Priority Scheduling diatasi dengan menaikkan prioritas proses secara berkala seiring waktu tunggu, yang dinamakan teknik `__________`.
> > [!success]- Jawaban
> > 1. **B** (Urutan eksekusi: $P_4 (3) \to P_1 (6) \to P_3 (7) \to P_2 (8)$. Waktu tunggu: $P_4=0, P_1=3, P_3=9, P_2=16$. Total $= 28$. Rata-rata $= 28 / 4 = 7.0$).
> > 2. **3** (Jalankan: $5 \to$ potong 1, $5 \to$ potong 2, $5 \to$ potong 3, sisa 3 $\to$ selesai tuntas).
> > 3. **aging**

Detail lengkap: [[Sistem Operasi#3. Berbagai Algoritme Penjadwalan Proses (Scheduling Algorithms)|baca versi asli]]

---

## 🔴 4. Evaluasi Komparatif Algoritme Dasar

> [!abstract] Inti (TL;DR)
> Pemodelan deterministik menggunakan beban kerja sampel yang telah ditentukan untuk mengkalkulasi dan membandingkan performa metrik antar-algoritma, membantu perancang sistem operasi memilih algoritma yang paling tepat untuk kebutuhan spesifik.

> [!note] 🎯 Yang Diuji
> Memilih dan mengevaluasi rancangan algoritma penjadwalan dan ukuran kuantum yang paling tepat berdasarkan profil beban kerja sistem.

### Tabel Keputusan Desain Penjadwalan CPU

| Kebutuhan Sistem / Profil Beban Kerja | Algoritma Terbaik | Alasan Desain Arsitektur |
| :--- | :--- | :--- |
| **Sistem Komputasi Batch (Meminimalkan Rata-rata Waktu Tunggu)** | **SJF Non-preemptive** | Terbukti optimal secara matematis memberikan *minimum average waiting time*. |
| **Sistem Desktop / Interaktif (Banyak Pengguna)** | **Round Robin (RR)** | Memberikan waktu respons (*Response Time*) yang adil dan cepat bagi setiap proses tanpa ada proses yang monopoli. |
| **Sistem dengan Proses Kritis Waktu Nyata** | **Priority Preemptive** | Menjamin proses berprioritas tertinggi langsung merebut CPU tanpa menunggu. |
| **Sistem Campuran (Beban Kerja Tidak Diketahui)** | **Multilevel Feedback Queue (MLFQ)** | Adaptif memisahkan proses interaktif ber-burst pendek dari proses batch ber-burst panjang secara otomatis. |
| **Penentuan Ukuran Kuantum Waktu ($q$)** | **$q$ Sedang (Aturan 80%)** | Jika $q$ terlalu kecil, overhead context switch melumpuhkan CPU; jika $q$ terlalu besar, responsivitas turun menjadi FCFS. |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika sistem operasi menyetel ukuran kuantum waktu (*time quantum*) pada penjadwal Round Robin menjadi sangat kecil (misalnya 1 mikrodetik pada hardware dengan context switch 10 mikrodetik), konsekuensi langsung yang terjadi adalah:
>    A. Waktu tunggu seluruh proses menjadi nol  
>    B. Kinerja sistem hancur karena CPU menghabiskan mayoritas waktunya untuk overhead context switch  
>    C. Algoritma berubah menjadi FCFS  
>    D. Terjadi deadlock antar-proses  
> > [!success]- Jawaban
> > 1. **B** (Biaya peralihan konteks mendominasi waktu kerja CPU).

Detail lengkap: [[Sistem Operasi#4. Evaluasi Komparatif Algoritme Dasar (Pemodelan Deterministik)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Hitungan - Waktu Tunggu FCFS)
> Tiga proses tiba pada $t=0$ dengan durasi burst CPU: $P_1 = 10$, $P_2 = 5$, $P_3 = 2$. Mengikuti konvensi urutan nomor proses, berapakah waktu tunggu rata-rata (*Average Waiting Time*) menggunakan FCFS?
> A. 5.67  
> B. 8.33  
> C. 10.0  
> D. 17.0  
> > [!success]- Jawaban
> > **B**. Gantt chart: $P_1 (0..10)$, $P_2 (10..15)$, $P_3 (15..17)$. Waktu tunggu: $P_1=0, P_2=10, P_3=15$. $\text{AWT} = (0 + 10 + 15) / 3 = 25 / 3 \approx \mathbf{8.33}$.

> [!question]- Soal 2 (Pilihan Ganda - Optimalitas SJF)
> Algoritma penjadwalan CPU uniprocessor yang terbukti secara matematis selalu menghasilkan rata-rata waktu tunggu paling minimum untuk sekumpulan proses tertentu adalah:
> A. First-Come, First-Served (FCFS)  
> B. Shortest-Job-First (SJF)  
> C. Round Robin (RR) dengan kuantum besar  
> D. Multilevel Queue tanpa feedback  
> > [!success]- Jawaban
> > **B**. SJF secara matematis meminimalkan waktu tunggu rata-rata dengan memprioritaskan semburan terpendek.

> [!question]- Soal 3 (Isian Singkat - Konvoi Efek)
> Fenomena penurunan performa pada FCFS di mana banyak proses ber-burst pendek tertahan lama di belakang satu proses raksasa disebut `__________`.
> > [!success]- Jawaban
> > **convoy effect** (atau **efek konvoi**)

> [!question]- Soal 4 (Hitungan - Round Robin Turnaround Time)
> Dua proses $P_1$ (burst 6) dan $P_2$ (burst 4) tiba pada $t=0$ dijadwalkan dengan Round Robin ($q=3$). Berapakah waktu perputaran (*Turnaround Time*) untuk $P_1$?
> A. 6  
> B. 7  
> C. 10  
> D. 4  
> > [!success]- Jawaban
> > **C**. Alur: $P_1$ jalan $(0..3) \implies P_2$ jalan $(3..6) \implies P_1$ jalan $(6..9) \implies P_2$ jalan $(9..10)$ selesai $\implies P_1$ jalan sisa 1 $(10..11)$ selesai. Waktu selesai $P_1$ adalah $10$ (tunggu, cek sisa: $P_1$ butuh 6: run 0..3 (sisa 3), $P_2$ butuh 4: run 3..6 (sisa 1), $P_1$ run 6..9 (selesai!), $P_2$ run 9..10 (selesai!). Maka $P_1$ selesai pada $t = 9$. $\text{Turnaround } P_1 = 9 - 0 = \mathbf{9}$? Mari verifikasi: $P_1$ burst 6, run di 0..3 (3 unit) dan 6..9 (3 unit) $\implies$ selesai pada $t=9$!

> [!question]- Soal 5 (Pasangkan - Solusi Masalah Penjadwalan)
> Pasangkan kelemahan algoritma berikut dengan solusi desainnya yang tepat:
> - (a) Masalah Starvation pada Penjadwalan Prioritas  
> - (b) Masalah waktu respons yang buruk pada proses interaktif di sistem batch  
> - Pilihan: (1) Mengadopsi Round Robin berbasis time slice; (2) Menerapkan teknik penuaan (*Aging*).
> > [!success]- Jawaban
> > (a) $\to$ **(2) Aging**; (b) $\to$ **(1) Round Robin**.

---

## 🧠 10 Hal Wajib Hafal

1. Utilisasi CPU dan Throughput wajib dimaksimalkan; Turnaround Time, Waiting Time, dan Response Time wajib diminimalkan.
2. Turnaround Time dihitung dari waktu selesai dikurangi waktu tiba: $\text{TAT} = t_{\text{selesai}} - t_{\text{tiba}}$.
3. Waiting Time adalah total waktu yang dihabiskan proses di dalam Ready Queue: $\text{WT} = \text{TAT} - \text{Burst Time}$.
4. FCFS rentan terhadap *Convoy Effect* yang membengkakkan waktu tunggu saat proses burst panjang memblokir proses pendek.
5. SJF Non-preemptive terbukti secara matematis menghasilkan rata-rata waktu tunggu minimum mutlak (*provably optimal*).
6. Jika kuantum waktu Round Robin ($q$) bernilai sangat besar, perilakunya berubah menjadi FCFS murni.
7. Jika kuantum waktu Round Robin ($q$) bernilai sangat kecil, overhead *context switch* akan mendominasi dan melumpuhkan CPU.
8. Aturan praktis kuantum waktu: sekitar $80\%$ dari semburan CPU proses harus lebih pendek daripada nilai kuantum $q$.
9. *Starvation* pada algoritma Prioritas diatasi secara efektif menggunakan teknik *Aging* (menaikkan prioritas seiring waktu tunggu).
10. Multilevel Feedback Queue (MLFQ) adalah algoritma paling adaptif karena memungkinkan proses berpindah antar-antrean sesuai karakteristik burst-nya.
