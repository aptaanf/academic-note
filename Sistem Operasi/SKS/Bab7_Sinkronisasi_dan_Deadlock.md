---
title: "Bab 7: Sinkronisasi Proses dan Deadlock (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 7 adalah materi paling berbobot dalam ujian, mencakup dua pilar besar: **Sinkronisasi Konkurensi** dan **Deadlock**. Bagian pertama mengupas bahaya *Race Condition*, tiga syarat mutlak *Critical Section*, mekanisme *Mutex Locks*, *Spinlocks*, dan pelacakan nilai *Semaphore* pada masalah klasik (*Bounded-Buffer* dan *Dining Philosophers*). Bagian kedua membedah **Deadlock**: empat kondisi Coffman, cara membaca **Resource-Allocation Graph (RAG)**, komparasi strategi *Prevention* vs *Avoidance*, serta prosedur hitung **Algoritma Bankir (*Banker's Algorithm*)** untuk menentukan status aman (*Safe State*) dan pengabulan permintaan sumber daya.

---

## 🔴 1. Masalah Critical Section & Konsep Konkurensi

> [!abstract] Inti (TL;DR)
> *Race Condition* terjadi saat beberapa proses memanipulasi data bersama secara bersamaan dan hasil akhirnya bergantung pada urutan eksekusi. Solusi *Critical Section* wajib memenuhi 3 syarat mutlak: **Mutual Exclusion**, **Progress**, dan **Bounded Waiting**.

> [!note] 🎯 Yang Diuji
> Mengidentifikasi terjadinya kondisi balapan (*race condition*), menjelaskan definisi critical section, dan menganalisis pemenuhan 3 kriteria solusi.

### Hakikat Kondisi Balapan (*Race Condition*)
- **Definisi:** Situasi di mana beberapa proses atau thread mengakses dan memanipulasi data bersama (*shared data*) secara konkuren, di mana hasil akhir komputasi **bergantung pada urutan waktu eksekusi instruksi mesin secara spesifik**.
- **Contoh Klasik:** Operasi `count++` pada bahasa C diterjemahkan menjadi 3 instruksi mesin tingkat rendah:
  1. `register1 = count`
  2. `register1 = register1 + 1`
  3. `count = register1`
  Jika terjadi peralihan konteks (*interrupt / context switch*) di antara ketiga instruksi ini saat proses lain juga menjalankan `count--`, nilai akhir `count` menjadi rusak (*inconsistent*).

### Tiga Kriteria Mutlak Solusi Critical Section

| Kriteria Solusi | Definisi Formal | Pelanggaran yang Terjadi Jika Gagal |
| :--- | :--- | :--- |
| **1. Mutual Exclusion (Saling Pengecualian)** | Jika sebuah proses sedang mengeksekusi *critical section*-nya, **tidak ada proses lain yang diizinkan berada di dalam *critical section* mereka**. | Terjadi *data corruption* dan *race condition*. |
| **2. Kemajuan (*Progress*)** | Jika tidak ada proses di dalam *critical section* dan ada proses yang ingin masuk, hanya proses yang **tidak sedang berada di *remainder section*** yang boleh berpartisipasi menentukan siapa yang masuk berikutnya, dan **keputusan pemilihan tidak boleh ditunda tanpa batas**. | Terjadi kebuntuan (*deadlock*) di pintu masuk critical section. |
| **3. Penungguan Berbatas (*Bounded Waiting*)** | Harus ada **batasan yang pasti** terhadap berapa kali proses-proses lain diizinkan mendahului masuk ke *critical section* setelah sebuah proses mengajukan permintaan masuk, sebelum permintaan proses tersebut dikabulkan. | Terjadi kelaparan eksekusi (*starvation / indefinite blocking*). |

> [!note] Evaluasi Solusi Software Klasik (Subbab 1.4 – 1.5)
> - **Solusi Alternating Turn (`turn = 0/1`):** Memenuhi Mutual Exclusion, tetapi **GAGAL memenuhi syarat Progress** karena proses diwajibkan bergantian secara kaku meskipun proses pasangannya sedang tidak berminat masuk critical section.
> - **Solusi Peterson (Peterson's Algorithm):** Menggabungkan array boolean `flag[2]` (menyatakan kesiapan) dan integer `turn` (menyatakan giliran). Terbukti matematis memenuhi ketiga syarat (Mutual Exclusion, Progress, dan Bounded Waiting) untuk 2 proses, namun tidak dapat diandalkan pada CPU modern akibat penataan ulang instruksi perangkat keras (*instruction reordering*).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Kondisi di mana sebuah proses yang ingin masuk ke critical section tidak pernah diizinkan masuk karena selalu diserobot oleh proses lain yang berulang kali masuk melanggar kriteria:
>    A. Mutual Exclusion  
>    B. Bounded Waiting  
>    C. Atomisitas  
>    D. Relokasi  
> 2. Isian: Segmen kode program tempat data bersama diakses dan dimanipulasi secara konkuren dinamakan `__________`.
> 3. Tentukan apakah pernyataan berikut Benar atau Salah:
>    - (a) Solusi alternating turn sederhana memenuhi kriteria Progress.  
>    - (b) Kriteria Mutual Exclusion menjamin hanya satu proses yang berada di critical section pada satu waktu.  
> > [!success]- Jawaban
> > 1. **B** (Bounded Waiting dilanggar, memicu starvation).
> > 2. **critical section** (atau **bagian kritis**)
> > 3. (a) **Salah** (melanggar Progress); (b) **Benar**.

Detail lengkap: [[Sistem Operasi#1. Masalah Critical Section & Konsep Konkurensi|baca versi asli]]

---

## 🔴 2. Mekanisme Konkurensi: Mutex Locks, Spinlocks, dan Semaphores

> [!abstract] Inti (TL;DR)
> **Mutex Lock** menyediakan kunci biner (`acquire()` dan `release()`). **Spinlock** adalah mutex dengan *busy waiting* (efisien untuk durasi kunci singkat di multi-core). **Semaphore** adalah variabel integer dengan dua operasi atomik: `wait()` (dekremen) dan `signal()` (inkremen).

> [!note] 🎯 Yang Diuji
> Menelusuri nilai variabel semaphore, membedakan Counting vs Binary Semaphore, dan menganalisis kapan spinlock lebih efisien daripada context switch.

### Kunci Mutex (*Mutex Locks*) & Spinlocks
- Kunci paling sederhana: proses harus memanggil `acquire()` sebelum masuk critical section dan `release()` saat keluar.
- Implementasi dasar menggunakan perulangan sibuk (*busy waiting*):
  ```c
  acquire() {
      while (!available); // busy waiting
      available = false;
  }
  release() {
      available = true;
  }
  ```
- **Spinlock:** Mutex lock yang menggunakan mekanisme *busy waiting* (CPU terus berputar mengecek kondisi).
- **Evaluasi Desain Spinlock:**
  - *Kelemahan:* Membuang siklus CPU jika proses pemegang kunci berjalan lama.
  - *Kelebihan / Kapan Spinlock Efisien:* **Sangat efisien jika kunci hanya ditahan dalam waktu sangat singkat pada sistem prosesor multi-core**, karena tidak menimbulkan biaya overhead *context switch* yang mahal!

---

### Semafor (*Semaphores*)

> [!important] Definisi Formal Operasi Semafor
> Semafor $S$ adalah variabel integer yang hanya dapat diakses melalui dua operasi atomik standar: **`wait()`** (dahulu disebut $P$) dan **`signal()`** (dahulu disebut $V$).
> 
> ```c
> wait(S) {
>     while (S <= 0); // busy wait
>     S--;
> }
> 
> signal(S) {
>     S++;
> }
> ```

### Dua Klasifikasi Semafor
1. **Counting Semaphore:** Nilai integer $S$ tidak memiliki batas atas (dapat bernilai integer positif sembarang). Digunakan untuk **mengontrol akses ke sekumpulan $N$ instans sumber daya**. Nilai awal $S$ diinisialisasi sebesar $N$ (jumlah unit sumber daya yang tersedia).
2. **Binary Semaphore:** Nilai integer $S$ hanya dapat berkisar antara `0` dan `1`. Berperilaku persis seperti *Mutex Lock*.

> [!tip] Kaidah Pelacakan (*Tracing*) Nilai Semaphore
> - Setiap pemanggilan **`wait(S)`** yang berhasil akan **MENGURANGI nilai $S$ sebesar 1** ($S \leftarrow S - 1$).
> - Setiap pemanggilan **`signal(S)`** akan **MENAMBAH nilai $S$ sebesar 1** ($S \leftarrow S + 1$).
> - Jika implementasi menggunakan antrean blokir tanpa busy waiting:
>   - Jika $S < 0$, maka **besar absolut $|S|$ menunjukkan jumlah proses yang sedang mengantre tidur di antrean semaphore**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah counting semaphore diinisialisasi dengan nilai $S = 5$. Berturut-turut dieksekusi operasi: 3 kali `wait(S)` dan 1 kali `signal(S)`. Berapakah nilai akhir semaphore $S$?
>    A. 1  
>    B. 2  
>    C. 3  
>    D. 4  
> 2. Isian: Jenis mutex lock di mana proses berputar terus-menerus mengecek ketersediaan kunci dalam loop aktif dinamakan `__________`.
> 3. Tentukan apakah pernyataan berikut Benar atau Salah:
>    - (a) Spinlock lebih efisien daripada pemblokiran tidur jika kunci hanya ditahan dalam durasi beberapa mikrodetik pada sistem multi-core.  
>    - (b) Operasi `signal()` pada semaphore akan mengurangi nilai integer semaphore sebesar 1.  
> > [!success]- Jawaban
> > 1. **C** (Awal: 5. Setelah $3\times wait \implies 5 - 3 = 2$. Setelah $1\times signal \implies 2 + 1 = \mathbf{3}$).
> > 2. **spinlock**
> > 3. (a) **Benar**; (b) **Salah** (`signal()` menambah nilai semaphore).

Detail lengkap: [[Sistem Operasi#2. Mekanisme Konkurensi: Alat Sinkronisasi Perangkat Keras dan Perangkat Lunak|baca versi asli]]

---

## 🔴 3. Contoh Kasus Sinkronisasi Klasik

> [!abstract] Inti (TL;DR)
> **Bounded-Buffer** mengorkestrasikan produsen-konsumen dengan 3 semaphore (`empty`, `full`, `mutex`). **Dining Philosophers** mengilustrasikan bahaya alokasi sumber daya berganda tanpa deadlock.

> [!note] 🎯 Yang Diuji
> Menganalisis kode sinkronisasi Bounded-Buffer, urutan operasi semaphore, dan solusi bebas deadlock pada Dining Philosophers.

### 1. Masalah Penyangga Terbatas (*Bounded-Buffer Problem*)
- Menggunakan buffer berkapasitas tetap sebesar $n$ slot.
- **Tiga Semafor Sinkronisasi:**
  - `semaphore mutex = 1;` (Binary semaphore untuk mutual exclusion saat memanipulasi pointer buffer).
  - `semaphore empty = n;` (Counting semaphore mencatat jumlah slot kosong).
  - `semaphore full = 0;` (Counting semaphore mencatat jumlah slot terisi).

```c
// Kode Proses Produsen
do {
    // ... hasilkan item baru ...
    wait(empty); // tunggu ada slot kosong
    wait(mutex); // kunci buffer
    
    // tambahkan item ke buffer (Critical Section)
    
    signal(mutex); // lepas kunci
    signal(full);  // beri tahu konsumen ada item baru
} while (true);

// Kode Proses Konsumen
do {
    wait(full);  // tunggu ada item terisi
    wait(mutex); // kunci buffer
    
    // ambil item dari buffer (Critical Section)
    
    signal(mutex); // lepas kunci
    signal(empty); // beri tahu produsen ada slot kosong
} while (true);
```

> [!warning] Jebakan Ujian Kritis: Urutan Pemanggilan `wait()`
> Pada kode di atas, urutan `wait(empty)` lalu `wait(mutex)` **TIDAK BOLEH DIBALIK**!
> Jika pemrogram menukar urutannya menjadi:
> ```c
> wait(mutex);
> wait(empty);
> ```
> Saat buffer dalam keadaan penuh (`empty = 0`), produsen akan mengunci `mutex`, lalu tertahan (*blocked*) di `wait(empty)`. Konsumen tidak akan pernah bisa masuk mengambil item karena `mutex` dikunci oleh produsen. Terjadilah **Deadlock mematikan**!

---

### 2. Masalah Filsuf Makan (*Dining-Philosophers Problem*)
- 5 filsuf duduk melingkar dengan 5 sumpit di antara mereka. Untuk makan, seorang filsuf wajib memegang **dua sumpit** (kiri dan kanan).
- **Bahaya Solusi Naif:** Masing-masing filsuf mengambil sumpit kiri, lalu sumpit kanan.
  Jika kelima filsuf lapar secara bersamaan dan serentak mengambil sumpit kiri, kelimanya akan memegang 1 sumpit dan menunggu sumpit kanan $\implies$ **DEADLOCK TOTAL**!
- **Solusi Rekayasa Bebas Deadlock:**
  1. Batasi maksimal hanya 4 filsuf yang boleh duduk bersamaan di meja.
  2. Izinkan filsuf mengambil sumpit hanya jika **kedua sumpit (kiri dan kanan) sedang tersedia secara simultan**.
  3. **Solusi Asimetris:** Filsuf bernomor ganjil mengambil sumpit kiri dulu baru kanan, sedangkan filsuf bernomor genap mengambil sumpit kanan dulu baru kiri.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Pada solusi Bounded-Buffer, jika kapasitas buffer adalah $N = 8$, nilai awal untuk semaphore `empty` dan `full` berturut-turut adalah:
>    A. 0 dan 8  
>    B. 8 dan 0  
>    C. 1 dan 1  
>    D. 8 dan 8  
> 2. Isian: Solusi masalah Dining Philosophers di mana filsuf ganjil mengambil sumpit kiri terlebih dahulu sedangkan filsuf genap mengambil sumpit kanan terlebih dahulu disebut solusi `__________`.
> > [!success]- Jawaban
> > 1. **B** (`empty = 8` karena awalnya semua kosong; `full = 0` karena belum ada data).
> > 2. **asimetris** (atau **asymmetric**)

Detail lengkap: [[Sistem Operasi#3. Contoh Kasus Sinkronisasi Klasik & Sinkronisasi Sistem Operasi Nyata|baca versi asli]]

---

## 🔴 4. Karakterisasi Deadlock, RAG, Prevention, dan Algoritma Banker

> [!abstract] Inti (TL;DR)
> Deadlock terjadi jika dan hanya jika **4 kondisi Coffman** terpenuhi simultan. Pada graf RAG, siklus pasti menghasilkan deadlock untuk sumber daya instans tunggal. *Prevention* menggugurkan salah satu dari 4 kondisi. *Avoidance* menggunakan **Algoritma Bankir** untuk menjamin sistem selalu berada dalam **Safe State**.

> [!note] 🎯 Yang Diuji
> Mengidentifikasi 4 kondisi deadlock, membaca siklus pada RAG, membedakan Prevention vs Avoidance, serta menghitung Safety Algorithm dan Resource-Request Algorithm pada Algoritma Bankir.

### Empat Syarat Perlu Deadlock (Coffman Conditions)
Deadlock dapat terjadi jika dan hanya jika keempat kondisi berikut **terpenuhi secara serentak**:
1. **Mutual Exclusion:** Setidaknya satu sumber daya bersifat non-sharable (hanya 1 proses yang dapat menggunakannya pada satu waktu).
2. **Hold and Wait (Pegang dan Tunggu):** Sebuah proses sedang memegang minimal satu sumber daya, dan sedang menunggu untuk memperoleh sumber daya tambahan yang sedang dipegang proses lain.
3. **No Preemption (Tanpa Preemption):** Sumber daya tidak dapat direbut paksa dari proses pemegang; sumber daya hanya dilepaskan secara sukarela setelah proses tuntas.
4. **Circular Wait (Menunggu Melingkar):** Terdapat rantai himpunan proses $\{P_0, P_1, \dots, P_n\}$ sedemikian rupa sehingga $P_0$ menunggu sumber daya yang dipegang $P_1$, $P_1$ menunggu $P_2$, ..., dan $P_n$ menunggu sumber daya milik $P_0$.

---

### Membaca Graf Alokasi Sumber Daya (*Resource-Allocation Graph / RAG*)
- **Simpul (*Nodes*):**
  - Lingkaran = Proses ($P_i$).
  - Persegi panjang = Tipe Sumber Daya ($R_j$), titik di dalamnya menunjukkan jumlah instans unit.
- **Sisi Berarah (*Directed Edges*):**
  - **Sisi Permintaan (*Request Edge*):** $P_i \to R_j$ (panah dari lingkaran menuju persegi $\implies$ proses sedang meminta sumber daya).
  - **Sisi Penugasan (*Assignment Edge*):** $R_j \to P_i$ (panah dari titik instans menuju lingkaran $\implies$ sumber daya telah dialokasikan ke proses).

```mermaid
flowchart LR
    P1((P1)) -->|Request Edge| R1[R1: 1 Instans]
    R1 -->|Assignment Edge| P2((P2))
    P2 -->|Request Edge| R2[R2: 1 Instans]
    R2 -->|Assignment Edge| P1
```

> [!important] Teorema Mutlak Pembacaan Siklus RAG
> 1. **Jika graf RAG TIDAK MEMILIKI SIKLUS $\implies$ PASTI TIDAK ADA DEADLOCK!**
> 2. **Jika graf RAG MEMILIKI SIKLUS:**
>    - Jika setiap tipe sumber daya **hanya memiliki 1 instans unit (*single-instance*)** $\implies$ **PASTI TERJADI DEADLOCK!**
>    - Jika ada tipe sumber daya yang memiliki **banyak instans (*multi-instance*)** $\implies$ **MUNGKIN terjadi deadlock, mungkin tidak** (siklus adalah syarat perlu, bukan syarat cukup).

---

### Strategi Penanganan: Pencegahan (*Prevention*) vs Penghindaran (*Avoidance*)

| Dimensi | Pencegahan Deadlock (*Deadlock Prevention*) | Penghindaran Deadlock (*Deadlock Avoidance*) |
| :--- | :--- | :--- |
| **Prinsip Dasar** | Merancang sistem agar **menggugurkan minimal 1 dari 4 syarat Coffman** secara permanen. | Memeriksa status sistem secara dinamis sebelum alokasi untuk memastikan sistem selalu berada dalam **Safe State**. |
| **Metode Implementasi** | 1. Mencegah *Hold & Wait*: Wajibkan proses meminta semua sumber daya di awal.<br/>2. Mencegah *Circular Wait*: Beri penomoran urutan unik pada semua sumber daya; proses hanya boleh meminta sumber daya dengan nomor lebih tinggi secara strictly increasing. | Menggunakan informasi deklarasi alokasi maksimum (*Max Claim*) melalui **Algoritma Bankir (*Banker's Algorithm*)**. |
| **Efisiensi Sumber Daya** | Sangat konservatif; utilisasi perangkat rendah dan membatasi akses proses. | Lebih fleksibel dan efisien; utilisasi sumber daya lebih tinggi. |

---

### Algoritma Bankir (*Banker's Algorithm*)

> [!important] Struktur Data & Rumus Need
> Diketahui $n$ proses dan $m$ tipe sumber daya:
> - $\text{Available}[m]$: Vektor jumlah instans yang tersedia saat ini.
> - $\text{Max}[n][m]$: Matriks batas klaim maksimum masing-masing proses.
> - $\text{Allocation}[n][m]$: Matriks alokasi sumber daya yang sedang dipegang saat ini.
> - **Matriks Kebutuhan Sisa (*Need*):**
>   $$\mathbf{\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]}$$

---

> [!example] Prosedur Uji Status Aman (*Safety Algorithm*)
> 1. Inisialisasi: $\text{Work} = \text{Available}$ dan $\text{Finish}[i] = \text{False}$ untuk seluruh proses.
> 2. Cari indeks proses $P_i$ yang memenuhi:
>    $$\text{Finish}[i] == \text{False} \quad \text{DAN} \quad \text{Need}_i \le \text{Work}$$
>    Jika tidak ada proses yang memenuhi, langsung lompat ke Langkah 4.
> 3. Jika proses $P_i$ ditemukan:
>    - Anggap $P_i$ selesai mengeksekusi dan mengembalikan seluruh sumber dayanya:
>      $$\text{Work} = \text{Work} + \text{Allocation}_i$$
>    - Tandai $\text{Finish}[i] = \text{True}$.
>    - Catat $P_i$ ke dalam barisan aman (*Safe Sequence*), lalu kembali ke Langkah 2.
> 4. Evaluasi Akhir: Jika **seluruh $\text{Finish}[i] == \text{True}$**, sistem berada dalam **Status Aman (*Safe State*)**. Jika ada yang tetap False, sistem berada dalam **Unsafe State (berpotensi deadlock)**.

---

> [!example] Contoh Perhitungan Riil Algoritma Bankir
> Diketahui 5 proses ($P_0$ s.d. $P_4$) dan 3 jenis sumber daya ($A, B, C$) dengan $\text{Available} = [3, 3, 2]$:
> 
> | Proses | Allocation | Max | Need (Max - Alloc) |
> | :---: | :---: | :---: | :---: |
> | $P_0$ | `0 1 0` | `7 5 3` | `7 4 3` |
> | $P_1$ | `2 0 0` | `3 2 2` | `1 2 2` |
> | $P_2$ | `3 0 2` | `9 0 2` | `6 0 0` |
> | $P_3$ | `2 1 1` | `2 2 2` | `0 1 1` |
> | $P_4$ | `0 0 2` | `4 3 3` | `4 3 1` |
> 
> **Langkah Penelusuran Safety:**
> - $\text{Work} = [3, 3, 2]$.
> - Periksa $P_0$: $\text{Need} [7, 4, 3] \le [3, 3, 2]$? **Tidak**.
> - Periksa $P_1$: $\text{Need} [1, 2, 2] \le [3, 3, 2]$? **YA!**  
>   $\implies \text{Work} = [3, 3, 2] + [2, 0, 0] = [5, 3, 2]$. $P_1$ selesai.
> - Periksa $P_3$: $\text{Need} [0, 1, 1] \le [5, 3, 2]$? **YA!**  
>   $\implies \text{Work} = [5, 3, 2] + [2, 1, 1] = [7, 4, 3]$. $P_3$ selesai.
> - Periksa $P_4$: $\text{Need} [4, 3, 1] \le [7, 4, 3]$? **YA!**  
>   $\implies \text{Work} = [7, 4, 3] + [0, 0, 2] = [7, 4, 5]$. $P_4$ selesai.
> - Periksa $P_0$: $\text{Need} [7, 4, 3] \le [7, 4, 5]$? **YA!**  
>   $\implies \text{Work} = [7, 4, 5] + [0, 1, 0] = [7, 5, 5]$. $P_0$ selesai.
> - Periksa $P_2$: $\text{Need} [6, 0, 0] \le [7, 5, 5]$? **YA!**  
>   $\implies \text{Work} = [7, 5, 5] + [3, 0, 2] = [10, 5, 7]$. $P_2$ selesai.
> 
> Seluruh proses selesai! Sistem berada dalam **Status Aman (*Safe State*)** dengan urutan aman:
> $$\mathbf{\langle P_1, P_3, P_4, P_0, P_2 \rangle}$$

---

> [!example] Prosedur Uji Permohonan Sumber Daya (*Resource-Request Algorithm*)
> Jika proses $P_i$ mengajukan permintaan baru $\text{Request}_i$:
> 1. Jika $\text{Request}_i \le \text{Need}_i$, lanjut ke langkah 2. Jika tidak $\implies$ **Error (meminta melebihi klaim maksimum)**.
> 2. Jika $\text{Request}_i \le \text{Available}$, lanjut ke langkah 3. Jika tidak $\implies$ **$P_i$ harus menunggu (sumber daya belum cukup)**.
> 3. Buat alokasi sementara:
>    $$\text{Available} = \text{Available} - \text{Request}_i$$
>    $$\text{Allocation}_i = \text{Allocation}_i + \text{Request}_i$$
>    $$\text{Need}_i = \text{Need}_i - \text{Request}_i$$
> 4. Jalankan *Safety Algorithm*.
>    - Jika Safe $\implies$ **Permohonan Dikabulkan (*Granted*)**.
>    - Jika Unsafe $\implies$ **Permohonan Ditolak**, pulihkan data awal, dan $P_i$ harus menunggu.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah graf alokasi sumber daya (RAG) memiliki satu siklus tertutup. Jika setiap jenis sumber daya di dalam graf tersebut hanya memiliki tepat 1 instans, kesimpulan mutlak yang dapat ditarik adalah:
>    A. Sistem berada dalam safe state  
>    B. Pasti terjadi deadlock  
>    C. Tidak mungkin terjadi deadlock  
>    D. Diperlukan penambahan algoritma bankir  
> 2. Isian: Kondisi deadlock di mana alokasi sumber daya tidak dapat direbut secara paksa dari tangan proses pemegang disebut `__________`.
> 3. Pada matriks algoritma bankir, jika $\text{Max}[P_1] = [5, 4]$ dan $\text{Allocation}[P_1] = [2, 1]$, maka nilai vektor $\text{Need}[P_1]$ adalah `[____, ____]`.
> > [!success]- Jawaban
> > 1. **B** (Pada single-instance, siklus identik dengan deadlock).
> > 2. **no preemption**
> > 3. **[3, 3]** ($5 - 2 = 3$ dan $4 - 1 = 3$).

Detail lengkap: [[Sistem Operasi#4. Deadlock dan Metode Penanganannya|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Syarat Deadlock)
> Manakah strategi berikut yang berhasil mencegah terjadinya kondisi *Circular Wait* pada Deadlock Prevention?
> A. Mewajibkan proses meminta seluruh sumber daya sekaligus di awal eksekusi  
> B. Menetapkan penomoran urutan linier global pada semua sumber daya dan mewajibkan permintaan mengikuti urutan menaik secara ketat  
> C. Mengubah seluruh memori menjadi non-shareable  
> D. Menggunakan algoritma Round Robin pada CPU  
> > [!success]- Jawaban
> > **B**. Penomoran linier global ($F: R \to \mathbb{N}$) secara matematis mematahkan kemungkinan terbentuknya rantai penungguan melingkar.

> [!question]- Soal 2 (Pilihan Ganda - Karakteristik Spinlock)
> Kapan penggunaan kunci spinlock paling disarankan oleh perancang sistem operasi?
> A. Ketika proses berjalan pada komputer single-core  
> B. Ketika durasi pemegangan critical section sangat panjang  
> C. Ketika proses berjalan pada komputer multi-core dan kunci hanya ditahan dalam durasi sangat singkat  
> D. Ketika sistem operasi tidak memiliki tabel interupsi  
> > [!success]- Jawaban
> > **C**. Spinlock menghindari overhead context switch yang mahal; pada multi-core, thread lain dapat spin di core berbeda tanpa memblokir pemegang kunci.

> [!question]- Soal 3 (Isian Singkat - Nilai Semaphore)
> Sebuah semaphore penghitung diinisialisasi dengan $S = 2$. Empat proses berturut-turut mengeksekusi operasi `wait(S)` tanpa ada `signal(S)`. Jika menggunakan implementasi antrean blokir tanpa busy waiting, nilai akhir semaphore $S$ adalah `__________`.
> > [!success]- Jawaban
> > **-2** ($2 - 4 = -2$; tanda minus menandakan ada 2 proses yang sedang tertidur di antrean).

> [!question]- Soal 4 (Urutan Alur - Algoritma Bankir)
> Urutkan langkah-langkah penanganan saat proses $P_i$ meminta sumber daya pada Algoritma Bankir:
> (1) Simulasikan alokasi dengan mengubah Available, Allocation, dan Need  
> (2) Uji apakah $\text{Request}_i \le \text{Available}$  
> (3) Jalankan Safety Algorithm untuk memastikan status tetap aman  
> (4) Uji apakah $\text{Request}_i \le \text{Need}_i$  
> > [!success]- Jawaban
> > Urutan yang benar: **(4) $\to$ (2) $\to$ (1) $\to$ (3)**.

> [!question]- Soal 5 (Pasangkan - Istilah Konkurensi & Deadlock)
> Pasangkan istilah berikut dengan definisinya yang tepat:
> - (a) Safe State  
> - (b) Race Condition  
> - Pilihan: (1) Situasi di mana hasil akhir data bergantung pada urutan eksekusi proses; (2) Kondisi di mana terdapat urutan alokasi sumber daya yang menjamin seluruh proses dapat tuntas tanpa deadlock.
> > [!success]- Jawaban
> > (a) $\to$ **(2) Safe State**; (b) $\to$ **(1) Race Condition**.

---

## 🧠 10 Hal Wajib Hafal

1. *Race Condition* terjadi saat manipulasi data konkuren menghasilkan keluaran yang bergantung pada urutan eksekusi instruksi.
2. Tiga kriteria mutlak solusi Critical Section: Mutual Exclusion (hanya 1 proses masuk), Progress (tidak buntu), dan Bounded Waiting (tidak kelaparan).
3. Spinlock efisien untuk penahanan kunci berdurasi sangat singkat pada sistem multi-core karena meniadakan overhead context switch.
4. Operasi `wait(S)` mendekremen nilai semaphore, sedangkan operasi `signal(S)` menginkremen nilai semaphore.
5. Pada Bounded-Buffer, urutan pemanggilan `wait(empty)` sebelum `wait(mutex)` mutlak tidak boleh dibalik agar tidak memicu deadlock.
6. Deadlock terjadi jika dan hanya jika 4 syarat Coffman terpenuhi simultan: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait.
7. Pada Resource-Allocation Graph (RAG), jika tidak ada siklus maka pasti bebas deadlock; pada single-instance, siklus identik dengan deadlock.
8. *Deadlock Prevention* menggugurkan minimal salah satu dari 4 syarat Coffman secara permanen (misal penomoran urutan linier untuk Circular Wait).
9. *Deadlock Avoidance* secara dinamis memeriksa setiap permohonan menggunakan Algoritma Bankir agar sistem selalu berada dalam *Safe State*.
10. Matriks Kebutuhan pada Algoritma Bankir dihitung dari: $\text{Need}[i][j] = \text{Max}[i][j] - \text{Allocation}[i][j]$.
