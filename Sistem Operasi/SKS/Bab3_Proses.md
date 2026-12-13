---
title: "Bab 3: Manajemen Proses (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 3 membedah konsep **Proses** sebagai unit kerja aktif sistem operasi. Pembahasan diawali dengan dikotomi proses vs program dan tata letak memori 4 segmen, diikuti siklus hidup **5 status proses** dan representasi kernel dalam **PCB**. Pemahaman teknis difokuskan pada operasi pembuatan proses UNIX (`fork()`, `exec()`, `wait()`), penelusuran status eksekusi (*tracing fork output*), fenomena proses **Zombie** dan **Orphan**, serta analisis biaya peralihan konteks (**Context Switch**). Bab ini ditutup dengan mekanisme komunikasi antar-proses (**IPC**) melalui perbandingan mendalam antara *Shared Memory*, *Message Passing*, dan *Pipes*.

---

## 🔴 1. Konsep Fundamental Proses & Tata Letak Memori

> [!abstract] Inti (TL;DR)
> Program adalah entitas pasif berupa berkas biner di disk, sedangkan proses adalah program yang sedang aktif dieksekusi di memori utama RAM. Struktur memori proses dibagi menjadi 4 bagian: Text, Data, Heap, dan Stack.

> [!note] 🎯 Yang Diuji
> Membedakan proses vs program dan menentukan fungsi serta arah pertumbuhan 4 segmen memori proses.

### Dikotomi: Program vs Proses
- **Program (Entitas Pasif):** Berkas berekstensi tereksekusi (*executable file*, misal `a.out` atau `app.exe`) yang tersimpan diam di media penyimpanan sekunder (disk).
- **Proses (Entitas Aktif):** Program yang telah dimuat ke memori utama (RAM) lengkap dengan *Program Counter* (PC) yang menunjukkan instruksi berikutnya, register CPU, dan ruang alokasi memorinya.

```
+---------------------------------------+  Alamat Memori Tinggi (0xFFFFFFFF)
|                STACK                  |  (Variabel lokal, parameter, return address)
|                  |                    |  Tumbuh ke Bawah (Menuju Alamat Rendah)
|                  v                    |
|                                       |
|                  ^                    |
|                  |                    |  Tumbuh ke Atas (Menuju Alamat Tinggi)
|                 HEAP                  |  (Memori dinamis via malloc / new)
+---------------------------------------+
|                 DATA                  |  (Variabel global & statis yang diinisialisasi)
+---------------------------------------+
|                 TEXT                  |  (Kode instruksi biner program - Read Only)
+---------------------------------------+  Alamat Memori Rendah (0x00000000)
```

### Empat Komponen Segmen Memori Proses

| Segmen Memori | Isi dan Fungsi Pokok | Karakteristik Pertumbuhan / Akses |
| :--- | :--- | :--- |
| **1. Text Section** | Berisi kode instruksi mesin program yang dapat dieksekusi oleh CPU. | Berukuran tetap (*fixed size*), bersifat **Hanya-Baca (*Read-Only*)** agar aman dibagi bersama. |
| **2. Data Section** | Menyimpan **variabel global** dan **variabel statis** (`static`) program. | Terbagi dua: variabel terinisialisasi dan yang belum diinisialisasi (BSS segment). Ukuran tetap saat runtime. |
| **3. Heap Section** | Ruang memori yang dialokasikan secara **dinamis** saat program berjalan (pemanggilan fungsi `malloc()`, `calloc()` di C, atau operator `new` di C++/Java). | **Tumbuh ke atas (*upward*)** menuju alamat memori yang lebih tinggi. Harus dibebaskan via `free()` atau *garbage collector*. |
| **4. Stack Section** | Menyimpan data sementara fungsi: **parameter fungsi**, **variabel lokal**, dan **alamat kembali (*return address*)**. | **Tumbuh ke bawah (*downward*)** menuju alamat memori yang lebih rendah. Dikelola otomatis dengan prinsip LIFO saat pemanggilan fungsi (*push/pop*). |

> [!warning] Jebakan & Sering Tertukar
> - Jangan tertukar arah pertumbuhan memori: **Stack tumbuh ke bawah** (ke arah alamat lebih rendah), sedangkan **Heap tumbuh ke atas** (ke arah alamat lebih tinggi). Jika keduanya bertemu akibat alokasi berlebih tanpa batas, terjadi bencana *Stack Overflow* atau *Out of Memory*.
> - Variabel lokal di dalam fungsi masuk ke **Stack**, tetapi variabel global yang dideklarasikan di luar fungsi masuk ke **Data**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Ketika sebuah fungsi C mengeksekusi baris kode `int *ptr = (int *) malloc(sizeof(int) * 100);`, blok memori 100 integer tersebut dialokasikan pada segmen:
>    A. Stack  
>    B. Text  
>    C. Heap  
>    D. Data  
> 2. Isian: Segmen memori yang menyimpan kode instruksi biner yang bersifat hanya-baca (*read-only*) adalah segmen `__________`.
> 3. Pasangkan variabel berikut dengan segmen memori tempat penyimpanannya:
>    - (a) Variabel global `int counter = 0;`  
>    - (b) Variabel lokal fungsi `int temp;`  
>    - Pilihan: (1) Stack Section; (2) Data Section.
> > [!success]- Jawaban
> > 1. **C** (Fungsi `malloc` mengalokasikan memori dinamis di Heap).
> > 2. **Text** (atau **text section**)
> > 3. (a) $\to$ (2) Data; (b) $\to$ (1) Stack.

Detail lengkap: [[Sistem Operasi#1. Konsep Fundamental Proses (Process Concept)|baca versi asli]]

---

## 🔴 2. Status Proses dan Siklus Hidup Eksekusi (Process State)

> [!abstract] Inti (TL;DR)
> Sepanjang siklus hidupnya, sebuah proses bertransisi melintasi lima status fundamental: **New $\to$ Ready $\rightleftharpoons$ Running $\to$ Terminated**, dengan cabang ke **Waiting** saat membutuhkan operasi I/O atau menunggu peristiwa tertentu.

> [!note] 🎯 Yang Diuji
> Menentukan status proses yang tepat dari suatu narasi skenario eksekusi dan membaca diagram transisi status.

```mermaid
stateDiagram-v2
    [*] --> New: Program dimuat dari disk
    New --> Ready: Diterima oleh kernel (Admitted)
    Ready --> Running: Dipilih oleh Scheduler (Dispatch)
    Running --> Ready: Kuantum waktu habis / Preemption
    Running --> Waiting: Meminta I/O atau menunggu event
    Waiting --> Ready: Operasi I/O selesai (I/O Completion)
    Running --> Terminated: Eksekusi selesai / Exit
    Terminated --> [*]
```

### Lima Status Fundamental Proses

| Status Proses | Kondisi dan Perilaku Nyata | Pemicu Transisi Keluar |
| :--- | :--- | :--- |
| **1. Baru (*New*)** | Proses sedang dalam tahap penciptaan oleh OS; ruang PCB dan memori sedang dialokasikan. | Diterima ke sistem $\to$ beralih ke **Ready**. |
| **2. Siap (*Ready*)** | Proses telah berada di memori utama RAM, memiliki semua sumber daya yang diperlukan, dan **hanya menunggu dialokasikan waktu CPU**. | Dipilih oleh CPU scheduler (*dispatch*) $\to$ beralih ke **Running**. |
| **3. Berjalan (*Running*)** | Instruksi-instruksi proses sedang aktif dieksekusi oleh inti prosesor (CPU core). | 1) Kuantum waktu habis $\to$ **Ready**;<br/>2) Minta I/O $\to$ **Waiting**;<br/>3) Selesai $\to$ **Terminated**. |
| **4. Menunggu (*Waiting / Blocked*)** | Proses **tidak dapat berjalan** meskipun CPU sedang menganggur, karena sedang menunggu penyelesaian peristiwa eksternal (operasi I/O disk/jaringan atau sinyal anak). | Peristiwa I/O selesai $\to$ beralih ke **Ready** (TIDAK BISA langsung ke Running!). |
| **5. Berhenti (*Terminated*)** | Proses telah menyelesaikan seluruh instruksinya atau dihentikan paksa; menunggu pembersihan sumber daya. | Status dibaca induk $\to$ memori dibebaskan seutuhnya. |

> [!warning] Jebakan Ujian Paling Sering Muncul!
> Ketika sebuah proses yang sedang menunggu I/O selesai menerima datanya (misal data dari hard disk tiba), proses tersebut **TIDAK PERNAH langsung berpindah dari status Waiting ke Running**! Proses tersebut **wajib masuk ke antrean Ready terlebih dahulu** untuk bersaing mendapatkan giliran CPU dari scheduler.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah proses sedang berjalan di CPU lalu mengeksekusi instruksi pembacaan berkas dari disk `read()`. Status proses tersebut akan berubah dari:
>    A. Running menjadi Ready  
>    B. Running menjadi Waiting  
>    C. Waiting menjadi Ready  
>    D. Running menjadi Terminated  
> 2. Isian: Proses yang berada di memori utama dan siap dieksekusi namun belum mendapatkan jatah CPU berada dalam status `__________`.
> 3. Urutkan transisi status proses berikut saat terjadi pergantian jatah waktu pada penjadwalan Round Robin:
>    - Running $\to$ `__________` $\to$ Running kembali.
> > [!success]- Jawaban
> > 1. **B** (Menunggu penyelesaian pembacaan I/O disk mengubah status ke Waiting).
> > 2. **Ready**
> > 3. **Ready** (Running $\to$ Ready akibat kuantum habis $\to$ Running kembali saat terpilih scheduler).

Detail lengkap: [[Sistem Operasi#2. Status Proses dan Siklus Hidup Eksekusi (Process State)|baca versi asli]]

---

## 🔴 3. Blok Kendali Proses (Process Control Block - PCB)

> [!abstract] Inti (TL;DR)
> PCB (disebut juga *Task Control Block*) adalah struktur data kernel terpenting yang bertindak sebagai "KTP" bagi setiap proses. PCB merangkum seluruh informasi yang diperlukan sistem operasi untuk mengontrol, menjadwalkan, dan melakukan *context switch* pada proses tersebut.

> [!note] 🎯 Yang Diuji
> Menyebutkan dan mengidentifikasi informasi penting yang disimpan di dalam PCB.

### Komponen Utama Struktur Data PCB
1. **Identifier Proses (*PID - Process Identifier*):** Bilangan integer unik pengenal proses di dalam sistem (misal PID 1 untuk `systemd`).
2. **Status Proses (*Process State*):** Status saat ini (New, Ready, Running, Waiting, atau Terminated).
3. **Pencacah Program (*Program Counter - PC*):** Menyimpan alamat memori instruksi berikutnya yang harus dieksekusi saat proses mendapatkan giliran CPU kembali.
4. **Register CPU (*CPU Registers*):** Akumulator, register indeks, stack pointer, dan status word register (disimpan ke PCB saat proses dihentikan sementara).
5. **Informasi Penjadwalan CPU (*CPU-Scheduling Information*):** Prioritas proses, penunjuk ke antrean penjadwalan, dan kuantum waktu.
6. **Informasi Manajemen Memori (*Memory-Management Information*):** Nilai register basis dan batas (*base and limit registers*), atau tabel halaman (*page tables / segment tables*).
7. **Informasi Akuntansi (*Accounting Information*):** Jumlah waktu CPU yang telah digunakan, batas waktu eksekusi, nomor akun pengguna.
8. **Informasi Status I/O (*I/O Status Information*):** Daftar perangkat I/O yang dialokasikan untuk proses dan daftar berkas yang sedang dibuka (*list of open file descriptors*).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Manakah dari informasi berikut yang **tidak** disimpan di dalam Process Control Block (PCB)?
>    A. Nilai Program Counter  
>    B. Daftar berkas yang sedang dibuka oleh proses  
>    C. Kode sumber program dalam format teks C  
>    D. Nilai register CPU saat context switch  
> 2. Isian: Komponen di dalam PCB yang menyimpan alamat memori instruksi mesin berikutnya yang akan dieksekusi adalah `__________`.
> > [!success]- Jawaban
> > 1. **C** (Kode sumber C tidak disimpan di PCB; PCB hanya mencatat representasi status biner).
> > 2. **Program Counter** (atau **PC**)

Detail lengkap: [[Sistem Operasi#3. Blok Kendali Proses (Process Control Block - PCB) dan Representasi Kernel|baca versi asli]]

---

## 🟡 4. Penjadwalan Proses dan Model Antrean

> [!abstract] Inti (TL;DR)
> CPU Scheduler memilih proses dari **Ready Queue** untuk dieksekusi di CPU. Proses yang menunggu peristiwa tertentu dikelompokkan ke dalam **Wait Queue** (atau *Device Queue*).

> [!note] 🎯 Yang Diuji
> Membedakan penempatan proses dalam Ready Queue vs Wait Queue.

- **Ready Queue:** Berisi seluruh proses yang berada di memori utama, berstatus Ready, dan menunggu alokasi waktu CPU. Umumnya diimplementasikan sebagai senarai berkait (*linked list*) penunjuk PCB.
- **Wait Queue:** Kumpulan proses yang terhenti sementara (*blocked*) menunggu perangkat I/O tertentu bebas atau menunggu sinyal data.

Detail lengkap: [[Sistem Operasi#4. Penjadwalan Proses (Process Scheduling) dan Model Antrean|baca versi asli]]

---

## 🔴 5. Peralihan Konteks (Context Switch) dan Biaya Overhead

> [!abstract] Inti (TL;DR)
> *Context Switch* adalah mekanisme menyimpan status proses saat ini (ke PCB-nya) dan memulihkan status proses baru (dari PCB-nya) agar CPU dapat beralih eksekusi. Waktu selama context switch adalah **murni overhead (waktu terbuang)** karena sistem tidak melakukan pekerjaan komputasi berguna.

> [!note] 🎯 Yang Diuji
> Menjelaskan mekanisme simpan-pulihkan status pada context switch dan penyebab biaya overhead (termasuk hilangnya cache memori).

```mermaid
sequenceDiagram
    autonumber
    participant P1 as Proses P1
    participant OS as Kernel Sistem Operasi
    participant P2 as Proses P2

    Note over P1: P1 sedang dieksekusi di CPU
    P1->>OS: Interupsi atau System Call terjadi
    Note over OS: SIMPAN status P1 ke dalam PCB1
    Note over OS: [OVERHEAD CONTEXT SWITCH: CPU tidak mengerjakan komputasi pengguna]
    Note over OS: PULIHKAN status P2 dari PCB2
    OS->>P2: CPU dialihkan ke P2
    Note over P2: P2 mulai dieksekusi di CPU
```

### Analisis Biaya Overhead Context Switch
- **Overhead Langsung:** Waktu yang dihabiskan kernel untuk menyimpan puluhan register prosesor ke PCB di RAM dan memuat register baru (berkisar antara beberapa mikrodetik).
- **Overhead Tak Langsung (Paling Mahal):** **Hilangnya Konteks Cache Memori (*Cache Invalidation / Cache Pollution*)**. Saat proses baru masuk, data di Cache L1/L2 milik proses lama tidak lagi berguna. Proses baru mengalami rentetan *cache miss* yang memaksa pembacaan lambat ke RAM utama.

> [!warning] Jebakan & Sering Tertukar
> Semakin sering sistem operasi melakukan context switch (misalnya akibat kuantum waktu yang disetel terlalu kecil), sistem akan semakin responsif bagi pengguna, **tetapi persentase waktu CPU yang terbuang percuma untuk overhead context switch akan melonjak tajam**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa waktu yang dihabiskan untuk melakukan *context switch* dikategorikan sebagai *overhead murni*?
>    A. Karena context switch merusak data yang ada di RAM  
>    B. Karena CPU tidak mengeksekusi komputasi pengguna yang berguna selama proses peralihan berlangsung  
>    C. Karena context switch hanya dapat dilakukan jika komputer di-restart  
>    D. Karena context switch mematikan fungsi perangkat I/O  
> 2. Isian: Struktur data tempat sistem operasi menyimpan status register dari proses yang sedang dihentikan sementara saat context switch adalah `__________`.
> > [!success]- Jawaban
> > 1. **B** (CPU sibuk melayani administrasi pemindahan register antar-PCB, bukan menjalankan program aplikasi).
> > 2. **PCB** (atau **Process Control Block**)

Detail lengkap: [[Sistem Operasi#5. Peralihan Konteks (Context Switch) dan Overhead Kinerja|baca versi asli]]

---

## 🔴 7. Operasi Siklus Hidup Proses (fork, exec, wait), Zombie, dan Orphan

> [!abstract] Inti (TL;DR)
> Pada UNIX, proses dibuat melalui `fork()`, program baru dimuat melalui `exec()`, dan induk menunggu anak melalui `wait()`. Kegagalan sinkronisasi terminasi menghasilkan proses **Zombie** (anak selesai tapi induk belum `wait()`) atau proses **Orphan** (induk mati sebelum anak selesai, lalu diadopsi oleh `init` / `systemd`).

> [!note] 🎯 Yang Diuji
> Menelusuri alur dan keluaran program `fork()`, menganalisis nilai kembalian `fork()`, serta mengidentifikasi kondisi proses Zombie vs Orphan.

### Tiga Panggilan Sistem Pokok UNIX
1. **`pid_t fork()`:**
   - Menduplikasi proses pemanggil secara identik (proses induk menduplikasi dirinya menjadi proses anak).
   - Nilai kembalian (*Return Value*):
     - **Pada Proses Anak (*Child*):** Bernilai `0`.
     - **Pada Proses Induk (*Parent*):** Bernilai `PID proses anak` ($> 0$).
     - **Jika Gagal:** Bernilai negatif (`< 0`).
2. **`int execlp(...)` / `execvp(...)`:**
   - Mengganti seluruh ruang alamat memori proses pemanggil dengan citra program baru dari disk. Kode di bawah pemanggilan `exec` **tidak akan pernah dieksekusi jika `exec` berhasil**!
3. **`pid_t wait(int *status)`:**
   - Menghentikan sementara (*blocking*) proses induk hingga salah satu proses anaknya selesai mengeksekusi `exit()`.

---

> [!example] Prosedur Trace & Pola Soal `fork()`
> 
> **Pola Soal 1: Berapa jumlah proses yang tercipta?**
> - Rumus umum: Jika `fork()` dipanggil sebanyak $n$ kali secara berurutan tanpa pengkondisian:
>   $$\text{Total Proses} = 2^n$$
>   $$\text{Jumlah Proses Anak Baru} = 2^n - 1$$
> 
> **Pola Soal 2: Penelusuran Variabel Privat (Copy-on-Write)**
> ```c
> #include <stdio.h>
> #include <unistd.h>
> #include <sys/wait.h>
> 
> int value = 5;
> int main() {
>     pid_t pid = fork();
>     if (pid == 0) { // Proses Anak
>         value += 15;
>         return 0;
>     }
>     else if (pid > 0) { // Proses Induk
>         wait(NULL);
>         printf("Nilai = %d\n", value);
>     }
>     return 0;
> }
> ```
> - **Langkah Penelusuran:**
>   1. Program mulai dengan `value = 5`.
>   2. `fork()` dipanggil $\to$ menduplikasi memori. Induk dan anak memiliki salinan variabel `value` masing-masing di ruang memorinya yang terisolasi!
>   3. Proses anak mengubah `value` miliknya menjadi $5 + 15 = 20$.
>   4. Proses induk menunggu anak selesai via `wait(NULL)`, lalu mencetak variabel `value` miliknya sendiri.
>   5. **Hasil Cetak:** `Nilai = 5` (BUKAN 20! Karena proses tidak berbagi memori variabel secara otomatis).

---

### Fenomena Khusus: Zombie vs Orphan Process

| Karakteristik | Proses Zombi (*Zombie Process*) | Proses Yatim Piatu (*Orphan Process*) |
| :--- | :--- | :--- |
| **Kondisi Terjadinya** | Proses anak telah **selesai eksekusi (`exit()`)**, tetapi proses induknya **belum memanggil `wait()`**. | Proses induk telah **berakhir / mati**, sementara proses-proses anaknya **masih aktif berjalan**. |
| **Status di Sistem** | Seluruh memori anak telah dibebaskan, tetapi entri proses tetap tertahan di tabel proses kernel (*Process Table*) untuk menyimpan nilai status keluar. | Proses anak tetap hidup dan berjalan normal di sistem operasi. |
| **Dampak Masalah** | Jika menumpuk terlalu banyak, dapat menghabiskan kuota ID proses (*PID exhaustion*). | Tidak membahayakan, tetapi membutuhkan pengasuh baru. |
| **Penyelesaian / Solusi** | Induk harus segera memanggil `wait()`, atau jika induk mati, anak zombie otomatis dibersihkan oleh `systemd`. | Sistem operasi otomatis **mengadopsikan proses anak yatim ke proses akar (`init` / `systemd`, PID 1)** yang secara rutin memanggil `wait()`. |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Kode program berikut dipanggil pada sistem Linux:
>    ```c
>    fork();
>    fork();
>    fork();
>    ```
>    Berapakah total proses anak baru yang terbentuk akibat pemanggilan tersebut?
>    A. 3 proses  
>    B. 6 proses  
>    C. 7 proses  
>    D. 8 proses  
> 2. Isian: Proses anak yang telah mengakhiri eksekusinya namun entri tabel prosesnya belum dibersihkan karena induknya belum memanggil `wait()` disebut proses `__________`.
> 3. Suatu program C mengeksekusi potongan kode berikut:
>    ```c
>    pid_t pid = fork();
>    if (pid == 0) {
>        printf("A");
>    } else {
>        wait(NULL);
>        printf("B");
>    }
>    ```
>    Tentukan urutan pencetakan huruf di layar terminal yang pasti dihasilkan: `__________`.
> > [!success]- Jawaban
> > 1. **C** ($2^3 - 1 = 8 - 1 = 7$ proses anak baru; total proses bersama induk adalah 8).
> > 2. **zombie**
> > 3. **AB** (karena induk tertahan `wait(NULL)`, anak mencetak `A` terlebih dahulu hingga selesai, baru induk mencetak `B`).

Detail lengkap: [[Sistem Operasi#7. Operasi Siklus Hidup Proses (Operations on Processes)|baca versi asli]]

---

## 🔴 8 & 10. Komunikasi Antar-Proses (IPC): Shared Memory vs Message Passing

> [!abstract] Inti (TL;DR)
> Proses independen tidak dapat memengaruhi proses lain, sedangkan proses yang bekerja sama (*cooperating*) membutuhkan mekanisme Komunikasi Antar-Proses (**IPC**). Dua model fundamental IPC adalah **Shared Memory** (pertukaran data secepat akses memori) dan **Message Passing** (pertukaran pesan via kernel).

> [!note] 🎯 Yang Diuji
> Membandingkan kelebihan, kekurangan, dan skenario penggunaan Shared Memory vs Message Passing, serta memahami karakteristik primitif Message Passing.

```mermaid
flowchart LR
    subgraph SM[Model Shared Memory]
        P1[Proses A] <--> RAM[(Memori Berbagi / Shared Memory)] <--> P2[Proses B]
    end
    subgraph MP[Model Message Passing]
        P3[Proses A] -->|send(pesan)| K[Kernel OS / Mailbox]
        K -->|receive(pesan)| P4[Proses B]
    end
```

### Tabel Komparasi Mutlak Model IPC

| Dimensi Perbandingan | Memori Berbagi (*Shared Memory*) | Penerusan Pesan (*Message Passing*) |
| :--- | :--- | :--- |
| **Mekanisme Kerja** | Dua proses memetakan segmen memori fisik yang sama ke ruang alamat masing-masing. | Data dibungkus ke dalam pesan dan dikirimkan melalui bantuan kernel via `send()` dan `receive()`. |
| **Keterlibatan Kernel** | **Hanya saat inisiasi awal** pembuatan segmen memori; pertukaran data selanjutnya tanpa campur tangan kernel. | **Setiap pertukaran pesan** melibatkan intervensi kernel (overhead system call berkali-kali). |
| **Kecepatan Komputasi** | **Sangat Cepat** (kecepatan baca/tulis memori lokal). | Lebih lambat karena ada overhead salin data (*data copying*) dan interupsi kernel. |
| **Isu Sinkronisasi** | **Tanggung Jawab Pemrogram** (rawan *race condition* jika tidak dikunci dengan mutex/semaphore). | **Ditangani Otomatis oleh Sistem Operasi** melalui mekanisme antrean buffer kernel. |
| **Cocok untuk Skenario** | Pertukaran **data berukuran besar** pada komputer lokal yang sama. | Pertukaran **data kecil** atau komunikasi lintas komputer pada sistem terdistribusi/jaringan. |

### Karakteristik Sistem Message Passing (Subbab 10)
- **Komunikasi Langsung (*Direct Communication*):** Pengirim dan penerima harus menyebutkan nama proses secara eksplisit (`send(P, message)`, `receive(Q, message)`). Kerugian: skema pengalamatan bersifat kaku (*hardcoded*).
- **Komunikasi Tak Langsung (*Indirect Communication*):** Pesan dikirim dan diterima melalui struktur perantara yang disebut **Kotak Surat (*Mailbox*)** atau **Port** (`send(A, message)`, `receive(A, message)`). Lebih fleksibel.
- **Sinkronisasi Pesan:**
  - **Blocking (Sinkron):** `Blocking send` (pengirim terhenti sampai pesan diterima); `Blocking receive` (penerima terhenti sampai ada pesan tiba).
  - **Non-blocking (Asinkron):** `Non-blocking send` (pengirim mengirim pesan dan langsung melanjutkan eksekusi); `Non-blocking receive` (penerima mengambil pesan valid atau nilai null/kosong seketika).
- **Kapasitas Buffer (*Buffering*):**
  - **Zero Capacity:** Kapasitas 0 pesan $\to$ pengirim wajib blocking menunggu penerima (disebut sistem *Rendezvous*).
  - **Bounded Capacity:** Panjang antrean terbatas ($N$ pesan). Pengirim blocking jika buffer penuh.
  - **Unbounded Capacity:** Kapasitas tak hingga $\to$ pengirim tidak pernah diblokir.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Kondisi komunikasi pesan di mana pengirim dan penerima keduanya saling memblokir (*blocking send* dan *blocking receive*) hingga data berhasil berpindah tangan disebut sebagai:
>    A. Spooling  
>    B. Rendezvous  
>    C. Shared memory  
>    D. Polling  
> 2. Isian: Model IPC yang paling tepat digunakan untuk mentransfer file video mentah berukuran puluhan gigabyte antar-proses pada mesin yang sama adalah `__________`.
> > [!success]- Jawaban
> > 1. **B** (*Rendezvous*).
> > 2. **shared memory** (karena tidak membebani kernel dengan salinan pesan bolak-balik).

Detail lengkap: [[Sistem Operasi#8. Komunikasi Antar-Proses (Interprocess Communication - IPC)|baca versi asli]]

---

## 🔴 11. Implementasi Konkret IPC: Pipa Data (Pipes)

> [!abstract] Inti (TL;DR)
> Pipa (*Pipe*) adalah saluran data searah (*unidirectional*) yang menghubungkan dua proses. Terbagi menjadi **Anonymous Pipes** (hanya untuk proses yang memiliki hubungan keluarga induk-anak) dan **Named Pipes / FIFO** (dapat diakses oleh sembarang proses independen di sistem).

> [!note] 🎯 Yang Diuji
> Membedakan karakteristik, arah komunikasi, dan lingkup pemakaian antara Anonymous Pipe dan Named Pipe (FIFO).

### Komparasi Mendalam: Anonymous Pipe vs Named Pipe (FIFO)

| Karakteristik | Pipa Biasa (*Ordinary / Anonymous Pipes*) | Pipa Bernama (*Named Pipes / FIFO*) |
| :--- | :--- | :--- |
| **Arah Komunikasi** | **Searah murni (*Unidirectional*)**. Komunikasi dua arah membutuhkan dua pipa terpisah. | **Dua arah (*Bidirectional*)** pada Windows; pada Linux umumnya digunakan satu arah. |
| **Hubungan Antar-Proses** | **Wajib memiliki hubungan keluarga** (hanya antara proses induk dan anak yang diciptakan via `fork()`). | **Bebas hubungan keluarga**; sembarang proses yang mengetahui nama pipa dapat membukanya. |
| **Masa Hidup (*Lifetime*)** | Hanya bertahan selama proses pembuatnya aktif; lenyap seketika begitu proses selesai. | Bertahan permanen di sistem berkas (*file system*) hingga dihapus secara eksplisit. |
| **Representasi di UNIX** | Dua file descriptor integer: `fd[0]` (ujung baca) dan `fd[1]` (ujung tulis). | Muncul sebagai berkas berjenis khusus di direktori (dibuat via perintah `mkfifo`). |

> [!tip] Kaidah Baca/Tulis Pipa UNIX
> Pada pipa biasa UNIX:
> - `fd[0]`: Ujung untuk **membaca data (*Read end*)** $\to$ *ingat angka 0 mirip mulut yang terbuka*.
> - `fd[1]`: Ujung untuk **menulis data (*Write end*)** $\to$ *ingat angka 1 mirip pena untuk menulis*.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika dua buah proses aplikasi yang dibuat oleh dua pengembang berbeda dan tidak memiliki hubungan keturunan ingin bertukar data melalui mekanisme pipa pada sistem operasi Linux, jenis pipa yang wajib digunakan adalah:
>    A. Ordinary pipe  
>    B. Named pipe (FIFO)  
>    C. Anonymous pipe  
>    D. Byte-stream pipe  
> 2. Isian: Pada pemanggilan fungsi `pipe(int fd[2])` di sistem operasi Linux, deskriptor array yang digunakan untuk membaca aliran data adalah `fd[____]`.
> > [!success]- Jawaban
> > 1. **B** (Named pipe dapat menghubungkan proses tanpa hubungan induk-anak).
> > 2. **0** (`fd[0]` untuk read, `fd[1]` untuk write).

Detail lengkap: [[Sistem Operasi#11. Implementasi Konkret Sistem IPC|baca versi asli]]

---

## ⚪ 6 & 12. Konteks Mobile Multitasking & Client-Server

> [!abstract] Inti (TL;DR)
> Sistem mobile (Android) mengelola memori ketat dengan membunuh proses di latar belakang (*empty $\to$ background $\to$ service $\to$ visible $\to$ foreground*). Komunikasi Klien-Server menggunakan Sockets jaringan (alamat IP + Port) dan Remote Procedure Calls (RPC) yang mengabstraksikan pemanggilan fungsi lintas jaringan via *stub/skeleton*.

Detail lengkap: [[Sistem Operasi#12. Komunikasi dalam Sistem Klien-Peladen (Client-Server Systems)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Segmen Memori)
> Bagian dari ruang memori proses yang ukurannya bertambah ke arah alamat memori rendah saat pemanggilan fungsi bertingkat dieksekusi adalah:
> A. Text section  
> B. Data section  
> C. Heap section  
> D. Stack section  
> > [!success]- Jawaban
> > **D**. Stack menyimpan variabel lokal dan alamat kembali pemanggilan fungsi, tumbuh ke arah bawah (alamat memori rendah).

> [!question]- Soal 2 (Pilihan Ganda - Zombie vs Orphan)
> Suatu proses anak telah selesai mengeksekusi instruksi terakhirnya dan memanggil `exit(0)`. Namun, proses induknya tidak pernah memanggil `wait()` karena sedang terjebak dalam komputasi matematis panjang. Status proses anak tersebut adalah:
> A. Orphan  
> B. Ready  
> C. Zombie  
> D. Running  
> > [!success]- Jawaban
> > **C**. Proses anak yang sudah exit tetapi belum di-wait oleh induknya berstatus Zombie.

> [!question]- Soal 3 (Isian Singkat - Return Value fork)
> Nilai kembalian yang diterima oleh proses anak sesaat setelah fungsi `fork()` berhasil dieksekusi adalah `__________`.
> > [!success]- Jawaban
> > **0**

> [!question]- Soal 4 (Urutan Alur - Siklus Eksekusi fork dan exec)
> Urutkan alur eksekusi pembuatan proses dan pemuatan program baru pada UNIX:
> (1) Proses anak memanggil `execlp()` untuk mengganti memorinya dengan program baru  
> (2) Proses induk memanggil `fork()` untuk menduplikasi ruang alamat  
> (3) Proses induk memanggil `wait()` untuk menampung status terminasi anak  
> (4) Program baru di anak selesai dan memanggil `exit()`  
> > [!success]- Jawaban
> > Urutan yang benar: **(2) $\to$ (1) $\to$ (4) $\to$ (3)**.

> [!question]- Soal 5 (Pasangkan - Model IPC)
> Pasangkan skenario komunikasi dengan model IPC yang paling efisien:
> - (a) Dua proses pada komputer berbeda di jaringan LAN bertukar instruksi kontrol berukuran 64 byte  
> - (b) Dua proses rendering video pada server multi-core lokal bertukar buffer bingkai citra 4K mentah sebesar 8 GB  
> - Pilihan: (1) Shared Memory; (2) Message Passing.
> > [!success]- Jawaban
> > (a) $\to$ **(2) Message Passing**; (b) $\to$ **(1) Shared Memory**.

---

## 🧠 10 Hal Wajib Hafal

1. Program adalah entitas pasif (berkas di disk), sedangkan Proses adalah program aktif yang sedang berjalan di memori utama RAM.
2. Memori proses terbagi 4: Text (kode biner), Data (variabel global/statis), Heap (alokasi dinamis ke atas), dan Stack (variabel lokal fungsi ke bawah).
3. Lima status proses: New $\to$ Ready $\rightleftharpoons$ Running $\to$ Terminated (dengan cabang ke Waiting saat meminta I/O).
4. Proses dari status Waiting yang telah menyelesaikan operasi I/O **wajib masuk ke Ready Queue terlebih dahulu**, tidak bisa langsung ke Running.
5. Process Control Block (PCB) adalah struktur data kernel yang menyimpan seluruh informasi proses (PID, PC, register, memori, I/O).
6. Context Switch adalah mekanisme menyimpan dan memulihkan status CPU antar-PCB; seluruh waktu yang dihabiskan adalah *overhead murni*.
7. Panggilan `fork()` menghasilkan 0 pada proses anak, PID anak pada proses induk, dan menciptakan $2^n$ proses jika dipanggil $n$ kali.
8. Proses Zombie terjadi jika anak selesai tapi induk belum `wait()`; Proses Orphan terjadi jika induk mati mendahului anak (diadopsi PID 1 `systemd`).
9. Shared Memory lebih cepat untuk transfer data besar lokal, sedangkan Message Passing lebih mudah dan aman untuk data kecil dan sistem terdistribusi.
10. Anonymous Pipe bersifat searah dan mewajibkan hubungan keluarga (induk-anak), sedangkan Named Pipe (FIFO) dapat menghubungkan proses independen.
