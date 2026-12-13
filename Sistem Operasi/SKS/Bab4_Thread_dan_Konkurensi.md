---
title: "Bab 4: Thread dan Konkurensi (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 4 membahas **Thread** sebagai unit terkecil pemanfaatan CPU di dalam proses. Perbedaan krusial antara **Konkurensi** (interleaving) dan **Paralelisme** (eksekusi simultan) menjadi pijakan dalam mengevaluasi batas percepatan perangkat keras multi-core melalui **Hukum Amdahl** dan perhitungan **Overhead Pembuatan Thread** (paralel vs serial). Aspek rancangan menguji pemilihan model multithreading (**Many-to-One**, **One-to-One**, **Many-to-Many**), pengisian kode standar **POSIX Pthreads**, serta paradigma modern seperti **Thread Pools** dan **OpenMP**.

---

## 🟡 1. Ikhtisar dan Motivasi Konsep Thread

> [!abstract] Inti (TL;DR)
> Thread adalah unit eksekusi dasar pemanfaatan CPU. Sebuah proses dapat memiliki banyak thread yang berbagi ruang kode, data, dan berkas terbuka yang sama, namun masing-masing thread memiliki identitas unik berupa Thread ID, Program Counter, register CPU, dan Stack mandiri.

> [!note] 🎯 Yang Diuji
> Menyebutkan apa yang dibagi bersama antar-thread dalam satu proses vs apa yang privat, serta 4 keuntungan multithreading.

```
+---------------------------------------------------------------------------------+
| PROSES MULTITHREADED                                                            |
|                                                                                 |
| DIBAGI BERSAMA (SHARED) OLEH SEMUA THREAD:                                      |
| - Text / Code Section                                                           |
| - Data Section (Variabel Global & Statis)                                       |
| - Berkas & Sumber Daya OS Terbuka (Open Files, Sinyal)                          |
|                                                                                 |
| +---------------------+   +---------------------+   +---------------------+     |
| | THREAD 1 (PRIVAT)   |   | THREAD 2 (PRIVAT)   |   | THREAD 3 (PRIVAT)   |     |
| | - Thread ID         |   | - Thread ID         |   | - Thread ID         |     |
| | - Program Counter   |   | - Program Counter   |   | - Program Counter   |     |
| | - Register Set      |   | - Register Set      |   | - Register Set      |     |
| | - Stack (Var Lokal) |   | - Stack (Var Lokal) |   | - Stack (Var Lokal) |     |
| +---------------------+   +---------------------+   +---------------------+     |
+---------------------------------------------------------------------------------+
```

### Empat Keuntungan Utama Multithreading
1. **Responsivitas (*Responsiveness*):** Memungkinkan aplikasi interaktif tetap merespons input pengguna (misal tombol UI) meskipun thread pekerja di latar belakang sedang sibuk memproses komputasi berat.
2. **Berbagi Sumber Daya (*Resource Sharing*):** Seluruh thread di dalam satu proses secara alami berbagi memori dan berkas tanpa perlu konfigurasi IPC yang rumit.
3. **Ekonomis (*Economy*):** Jauh lebih murah dan hemat biaya:
   - Mengalokasikan memori dan membuat thread baru membutuhkan waktu dan sumber daya jauh lebih kecil daripada membuat proses baru via `fork()`.
   - Context switch antar-thread jauh lebih cepat daripada context switch antar-proses karena tidak perlu mengganti pemetaan ruang memori (*page table*).
4. **Skalabilitas (*Scalability*):** Aplikasi multithreaded dapat mengeksploitasi arsitektur multi-core secara maksimal, di mana masing-masing thread dapat dieksekusi secara paralel di inti prosesor yang berbeda.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Manakah komponen berikut yang **tidak dibagi bersama** antar-thread di dalam satu proses yang sama?
>    A. Berkas-berkas yang sedang dibuka  
>    B. Segmen Stack dan register CPU  
>    C. Segmen Text / Kode instruksi  
>    D. Variabel global di segmen Data  
> 2. Isian: Keuntungan multithreading yang memungkinkan aplikasi UI tetap dapat menerima input pengguna saat komputasi panjang sedang berlangsung di latar belakang disebut `__________`.
> > [!success]- Jawaban
> > 1. **B** (Stack dan register CPU bersifat privat untuk setiap thread).
> > 2. **responsiveness** (atau **responsivitas**)

Detail lengkap: [[Sistem Operasi#1. Ikhtisar dan Motivasi Konsep Thread (Overview & Motivation)|baca versi asli]]

---

## 🔴 2. Pemrograman Multi-Core, Hukum Amdahl, dan Overhead Thread

> [!abstract] Inti (TL;DR)
> Konkurensi mendukung banyak tugas dengan membuat progres bergantian, sedangkan Paralelisme menjalankan tugas secara benar-benar simultan pada core fisik terpisah. Batas percepatan penambahan core diatur secara matematis oleh **Hukum Amdahl**, dan efisiensi pembagian tugas dibatasi oleh **Overhead Pembuatan Thread**.

> [!note] 🎯 Yang Diuji
> Membedakan konkurensi vs paralelisme, data vs task parallelism, menghitung speedup Hukum Amdahl, dan menghitung total waktu eksekusi dengan overhead pembuatan thread (paralel vs serial).

### Konkurensi vs Paralelisme & Data vs Task Parallelism
- **Konkurensi (*Concurrency*):** Kondisi di mana lebih dari satu tugas membuat progres (*making progress*) dalam rentang waktu yang sama. Dapat berjalan pada sistem **1 inti tunggal** melalui penjadwalan pembagian waktu bergantian (*interleaving*).
- **Paralelisme (*Parallelism*):** Kondisi di mana lebih dari satu tugas dieksekusi **secara benar-benar bersamaan pada instan waktu yang persis sama (*simultaneous execution*)**. Mutlak membutuhkan **perangkat keras prosesor multi-core**.
- **Paralelisme Data (*Data Parallelism*):** Membagi subset **data yang sama** ke beberapa core dan menjalankan **operasi/fungsi yang identik** pada masing-masing core (misal: menjumlahkan array 1 juta angka dengan membagi 250 ribu angka per core).
- **Paralelisme Tugas (*Task Parallelism*):** Membagikan **tugas/fungsi yang berbeda** ke masing-masing core; tiap thread mengeksekusi algoritma uniknya sendiri (misal: Core 1 render UI, Core 2 kueri database, Core 3 audio).

---

### Hukum Amdahl (Amdahl's Law)

> [!important] Rumus Hukum Amdahl
> $$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$$
> 
> - $\text{Speedup}$: Rasio percepatan relatif terhadap eksekusi pada 1 core tunggal.
> - $S$: Fraksi porsi program yang bersifat serial murni ($0 \le S \le 1$). Bagian ini tidak bisa diparalelkan.
> - $1 - S$: Fraksi porsi program yang dapat diparalelkan.
> - $N$: Jumlah inti pemrosesan (*cores*).
> 
> **Batas Maksimum Mutlak ($N \to \infty$):**
> $$\text{Speedup}_{\max} = \frac{1}{S}$$

> [!example] Prosedur Hitung Amdahl & Contoh
> 1. Ubah persentase serial menjadi desimal $S$ (misal $20\% \to S = 0.20$).
> 2. Hitung porsi paralel: $1 - S$ (misal $1 - 0.20 = 0.80$).
> 3. Bagi porsi paralel dengan jumlah core: $\frac{1 - S}{N}$.
> 4. Tambahkan dengan $S$, lalu bagi 1 dengan hasil penjumlahan tersebut.
> 
> *Contoh:* Sebuah aplikasi memiliki $25\%$ porsi serial ($S = 0.25$) dan dijalankan pada sistem $4\text{ core}$ ($N = 4$):
> $$\text{Speedup} \le \frac{1}{0.25 + \frac{0.75}{4}} = \frac{1}{0.25 + 0.1875} = \frac{1}{0.4375} \approx \mathbf{2.2857\times}$$
> Jika core ditambah hingga tak terhingga: $\text{Speedup}_{\max} = \frac{1}{0.25} = \mathbf{4.0\times}$.

---

### Overhead Pembuatan Thread (Konvensi Kisi-Kisi UTS)

> [!important] Rumus Waktu Eksekusi Thread dengan Overhead
> Sebuah pekerjaan dengan total waktu $T$ dibagi rata ke dalam $n$ buah thread. Waktu komputasi bersih per thread adalah:
> $$T_{\text{thread}} = \frac{T}{n}$$
> Setiap thread memiliki biaya overhead pembuatan sebesar $o$.
> 
> **1. Pembuatan Paralel (Dibuat Bersamaan):**
> Seluruh thread diinisialisasi secara simultan, sehingga overhead pembuatan yang dialami hanya satu kali $o$:
> $$T_{\text{total}} = T_{\text{thread}} + o = \frac{T}{n} + o$$
> 
> **2. Pembuatan Serial (Dibuat Satu per Satu):**
> Thread dibuat bergantian satu demi satu sebelum eksekusi, sehingga overhead terakumulasi sebesar $n \times o$:
> $$T_{\text{total}} = T_{\text{thread}} + (n \times o) = \frac{T}{n} + n \cdot o$$

> [!example] Contoh Perhitungan Overhead Thread
> Sebuah tugas membutuhkan waktu komputasi total $100\text{ ms}$ dan dibagi rata ke dalam $n = 4\text{ thread}$. Overhead pembuatan per thread adalah $o = 5\text{ ms}$.
> - Waktu per thread: $\frac{100}{4} = 25\text{ ms}$.
> - **Jika dibuat paralel:** $T_{\text{total}} = 25 + 5 = \mathbf{30\text{ ms}}$.
> - **Jika dibuat serial:** $T_{\text{total}} = 25 + (4 \times 5) = 25 + 20 = \mathbf{45\text{ ms}}$.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Menurut Hukum Amdahl, jika sebuah aplikasi memiliki porsi serial $40\%$ ($S = 0.4$), berapakah batas atas percepatan (*speedup*) maksimum mutlak yang dapat dicapai meskipun prosesor memiliki $1.000.000\text{ core}$?
>    A. 40.0  
>    B. 2.5  
>    C. 1.67  
>    D. 0.4  
> 2. Isian (format desimal dengan titik): Suatu tugas komputasi 60 detik dibagi rata ke 6 thread dengan overhead pembuatan per thread 2 detik. Jika thread dibuat secara serial satu per satu, total waktu eksekusinya adalah `__________` detik.
> 3. Pasangkan skenario berikut dengan jenis paralelisme yang sesuai:
>    - (a) Memproses filter kecerahan pada 10.000 baris piksel gambar secara simultan di 8 core  
>    - (b) Satu core mengeksekusi kompresi audio sementara core lain memproses enkripsi data jaringan  
>    - Pilihan: (1) Task Parallelism; (2) Data Parallelism.
> > [!success]- Jawaban
> > 1. **B** ($\text{Speedup}_{\max} = 1 / 0.4 = 2.5\times$).
> > 2. **22.0** ($T_{\text{thread}} = 60/6 = 10$; Serial: $10 + (6 \times 2) = 10 + 12 = 22.0$).
> > 3. (a) $\to$ (2) Data Parallelism; (b) $\to$ (1) Task Parallelism.

Detail lengkap: [[Sistem Operasi#2. Pemrograman Multi-Core dan Batas Kinerja Amdahl (Multicore Programming)|baca versi asli]]

---

## 🔴 3. Model-Model Multithreading (Pemetaan User ke Kernel Thread)

> [!abstract] Inti (TL;DR)
> Thread pengguna (*User Thread*) dijalankan di atas kernel tanpa dukungan kernel langsung, sedangkan thread kernel (*Kernel Thread*) dikelola langsung oleh OS. Terdapat 3 model pemetaan relasi antar-keduanya: **Many-to-One**, **One-to-One**, dan **Many-to-Many**.

> [!note] 🎯 Yang Diuji
> Menjelaskan karakteristik, kelebihan, kelemahan, dan contoh penggunaan dari masing-masing model multithreading, serta mengevaluasi pilihan model thread untuk skenario tertentu.

```mermaid
flowchart TD
    subgraph MTO[Many-to-One]
        UT1[User Thread 1] & UT2[User Thread 2] & UT3[User Thread 3] --> KT1[1 Kernel Thread]
    end
    subgraph OTO[One-to-One: Standar Modern]
        UT4[User Thread A] --> KT4[Kernel Thread A]
        UT5[User Thread B] --> KT5[Kernel Thread B]
    end
    subgraph MTM[Many-to-Many]
        UT6[User Thread] & UT7[User Thread] & UT8[User Thread] --> KT6[Kernel Thread] & KT7[Kernel Thread]
    end
```

### Tabel Komparasi Menyeluruh Model Multithreading

| Model Relasi Thread | Mekanisme Pemetaan | Kelebihan | Kelemahan Fatal | Status & Contoh |
| :--- | :--- | :--- | :--- | :--- |
| **Many-to-One** | Banyak user thread dipetakan ke **1 kernel thread tunggal**. Manajemen thread dilakukan di user space via pustaka. | Manajemen thread sangat efisien, cepat, dan hemat sumber daya. | **Jika 1 thread memanggil blocking system call, seluruh proses terhenti total!** Tidak bisa berjalan paralel di sistem multi-core. | Jarang dipakai; GNU Pth, Green Threads lama |
| **One-to-One** | Setiap 1 user thread dipetakan ke tepat **1 kernel thread**. | **Konkurensi tinggi**; blocking pada 1 thread tidak memengaruhi thread lain. Dapat berjalan paralel di multi-core. | **Overhead pembuatan kernel thread tinggi**; jumlah thread yang bisa dibuat dibatasi oleh sistem operasi. | **Standar industri modern**: Linux, Windows, macOS |
| **Many-to-Many** | Memetakan banyak ($M$) user thread ke sejumlah ($N$) kernel thread ($M \ge N$). | Pengembang bebas membuat user thread sebanyak mungkin; kernel thread dialokasikan seperlunya secara paralel. | Sangat rumit diimplementasikan; penjadwalan kompleks. | Solaris (versi lama), IRIX |
| **Two-Level Model** | Variasi Many-to-Many di mana sebagian user thread tetap dapat **diikat permanen (*bound*) ke 1 kernel thread khusus**. | Fleksibilitas maksimal untuk thread kritis waktu (*real-time thread*). | Kompleksitas arsitektur kernel sangat tinggi. | HP-UX, Tru64 UNIX |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Kelemahan fatal dari model multithreading *Many-to-One* adalah:
>    A. Membutuhkan konsumsi memori kernel yang sangat besar  
>    B. Jika satu thread melakukan pemanggilan system call yang memblokir, seluruh proses akan tertahan (*block*)  
>    C. Tidak dapat dijalankan pada prosesor single-core  
>    D. Membutuhkan kompilator khusus OpenMP  
> 2. Isian: Model multithreading yang menjadi standar utama pada sistem operasi modern (seperti Linux dan Windows) adalah model `__________`.
> 3. Tentukan model multithreading yang paling tepat untuk skenario:
>    - Aplikasi pemantau radar darurat yang memiliki 1 thread pelacak yang tidak boleh terinterupsi sama sekali oleh thread lainnya $\to$ Model `__________`.
> > [!success]- Jawaban
> > 1. **B** (Blocking system call pada satu user thread menghentikan satu-satunya kernel thread penyangga).
> > 2. **One-to-One**
> > 3. **Two-Level Model** (mengikat thread pelacak secara kaku ke 1 kernel thread khusus).

Detail lengkap: [[Sistem Operasi#3. Model-Model Multithreading (Multithreading Models)|baca versi asli]]

---

## 🔴 4. Pustaka Thread Eksplisit: POSIX Pthreads

> [!abstract] Inti (TL;DR)
> Pthreads (IEEE 1003.1c) adalah standar spesifikasi API untuk pembuatan dan sinkronisasi thread pada keluarga UNIX. Tiga fungsi kunci yang wajib dikuasai: `pthread_create()` untuk membuat thread, `pthread_join()` untuk menunggu thread selesai, dan `pthread_exit()` untuk terminasi.

> [!note] 🎯 Yang Diuji
> Melengkapi potongan kode program C Pthreads dan menelusuri alur eksekusi thread.

### Pola Kode Standar POSIX Pthreads
```c
#include <pthread.h>
#include <stdio.h>
#include <stdlib.h>

int sum = 0; // Variabel global (Shared Data)

// Fungsi yang akan dieksekusi oleh thread pekerja
void *runner(void *param) {
    int upper = atoi((char *)param);
    for (int i = 1; i <= upper; i++)
        sum += i;
    pthread_exit(0); // Mengakhiri eksekusi thread
}

int main(int argc, char *argv[]) {
    pthread_t tid;       // Identifier thread
    pthread_attr_t attr;  // Atribut thread

    pthread_attr_init(&attr); // Inisialisasi atribut default
    
    // Membuat thread pekerja baru
    pthread_create(&tid, &attr, runner, argv[1]);
    
    // Menunggu thread pekerja selesai eksekusi
    pthread_join(tid, NULL);
    
    printf("Hasil Sum = %d\n", sum);
    return 0;
}
```

### Penjelasan Parameter Kunci `pthread_create`
```c
int pthread_create(pthread_t *thread, const pthread_attr_t *attr, 
                   void *(*start_routine) (void *), void *arg);
```
1. `thread`: Penunjuk ke variabel penampung ID thread (`&tid`).
2. `attr`: Penunjuk ke atribut thread (diisi `&attr`, atau `NULL` untuk atribut default).
3. `start_routine`: Nama fungsi penanganan yang akan dieksekusi oleh thread (`runner`).
4. `arg`: Argumen tunggal bertipe `void *` yang dilewatkan ke dalam fungsi thread (`argv[1]`).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Fungsi POSIX Pthreads yang digunakan oleh thread utama untuk menunda eksekusinya sampai thread pekerja tertentu selesai bekerja adalah:
>    A. `pthread_yield()`  
>    B. `pthread_exit()`  
>    C. `pthread_join()`  
>    D. `pthread_create()`  
> 2. Isian: Tipe data yang digunakan untuk menyimpan identifier thread pada standar POSIX Pthreads adalah `__________`.
> 3. Lengkapi potongan kode pembuatan thread berikut:
>    `pthread_create(&tid, NULL, worker_function, __________ );` jika ingin mengirim parameter integer pointer `&data`.
> > [!success]- Jawaban
> > 1. **C** (`pthread_join()`).
> > 2. **pthread_t**
> > 3. **&data** (atau **(void *)&data**)

Detail lengkap: [[Sistem Operasi#4. Pustaka Thread Eksplisit (Thread Libraries)|baca versi asli]]

---

## 🔴 5. Paradigma Threading Implisit (Implicit Threading)

> [!abstract] Inti (TL;DR)
> Pada aplikasi skala besar, pembuatan ratusan thread secara manual memicu pemborosan memori dan waktu CPU. *Implicit Threading* menyerahkan tanggung jawab pembuatan dan manajemen thread kepada kompilator dan pustaka runtime sistem (misal: **Thread Pools** dan **OpenMP**).

> [!note] 🎯 Yang Diuji
> Menjelaskan cara kerja dan manfaat Thread Pool, serta direktif kompilator OpenMP.

### Kolam Thread (*Thread Pools*)
- **Cara Kerja:**
  1. Saat aplikasi dinyalakan, sejumlah thread dibuat di awal (*pre-created*) dan ditempatkan dalam kondisi menganggur (*idle*) di dalam **Pool**.
  2. Ketika ada permintaan tugas masuk (misal koneksi HTTP web server), tugas diserahkan ke salah satu thread yang tersedia di pool.
  3. Setelah tugas selesai dieksekusi, thread **tidak dihancurkan**, melainkan kembali mengantre di dalam pool menunggu tugas berikutnya.
  4. Jika semua thread di pool sedang sibuk, tugas baru mengantre hingga ada thread yang bebas.
- **Dua Manfaat Utama Thread Pool:**
  1. **Kecepatan Eksekusi:** Menghilangkan overhead pembuatan dan penghancuran thread berulang-ulang untuk melayani setiap permintaan.
  2. **Pembatasan Sumber Daya Sistem:** Membatasi jumlah maksimum thread yang hidup secara bersamaan, mencegah sistem kehabisan memori (*memory exhaustion*).

### Direktif Kompilator OpenMP
- OpenMP adalah pustaka kompilator berbasis direktif `#pragma` untuk bahasa C/C++ pada sistem shared-memory.
- Cukup dengan menambahkan direktif:
  ```c
  #pragma omp parallel
  {
      printf("Saya dieksekusi oleh thread paralel!\n");
  }
  ```
  Kompiler OpenMP secara otomatis membedah blok kode dan menjalankannya secara paralel pada sebanyak mungkin thread sesuai jumlah core prosesor yang ada.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Manakah keuntungan utama dari penerapan arsitektur *Thread Pool* pada peladen web berkinerja tinggi?
>    A. Memungkinkan setiap thread berjalan di kernel mode  
>    B. Menghindari biaya overhead penciptaan thread baru secara berulang dan mencegah kehabisan memori sistem  
>    C. Menghilangkan kebutuhan sinkronisasi critical section  
>    D. Mengubah model thread menjadi Many-to-One  
> 2. Isian: Direktif kompilator OpenMP yang digunakan untuk mengidentifikasi wilayah paralel pada bahasa C adalah `#pragma omp __________`.
> > [!success]- Jawaban
> > 1. **B** (Efisiensi penggunaan kembali thread dan pembatasan batas atas kuota thread).
> > 2. **parallel**

Detail lengkap: [[Sistem Operasi#5. Paradigma Threading Implisit (Implicit Threading)|baca versi asli]]

---

## 🟢 6 & ⚪ 7. Isu-Isu Kritis dalam Multithreading & Konteks Kernel OS

> [!abstract] Inti (TL;DR)
> Jika salah satu thread memanggil `fork()`, apakah seluruh thread ikut diduplikasi? UNIX menyediakan dua versi `fork()`: satu menduplikasi seluruh thread, satu hanya menduplikasi thread pemanggil. *Thread-Local Storage (TLS)* menyediakan variabel unik privat per thread yang bertahan melintasi pemanggilan fungsi.

Detail lengkap: [[Sistem Operasi#6. Isu-Isu Kritis dalam Multithreading (Threading Issues)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Amdahl's Law)
> Sebuah algoritma kecerdasan buatan memiliki porsi komputasi serial sebesar $20\%$ ($S = 0.20$). Jika algoritma tersebut dioptimalkan pada mesin server baru dengan $8\text{ inti prosesor}$ ($N = 8$), berapakah peningkatan kecepatan (*speedup*) teoretisnya?
> A. $8.0\times$  
> B. $3.33\times$  
> C. $5.0\times$  
> D. $2.5\times$  
> > [!success]- Jawaban
> > **B**. $\text{Speedup} \le \frac{1}{0.20 + \frac{0.80}{8}} = \frac{1}{0.20 + 0.10} = \frac{1}{0.30} \approx \mathbf{3.33\times}$.

> [!question]- Soal 2 (Hitungan - Overhead Thread Paralel)
> Sebuah komputasi perenderan grafis membutuhkan waktu $120\text{ ms}$ pada 1 CPU. Pekerjaan dibagi rata ke dalam $n = 4\text{ thread}$ dengan overhead pembuatan $o = 10\text{ ms}$ per thread. Jika seluruh thread dibuat secara paralel bersamaan, berapakah waktu total eksekusinya?
> A. $40\text{ ms}$  
> B. $70\text{ ms}$  
> C. $30\text{ ms}$  
> D. $160\text{ ms}$  
> > [!success]- Jawaban
> > **A**. $T_{\text{thread}} = 120 / 4 = 30\text{ ms}$. Pembuatan paralel: $T_{\text{total}} = 30 + 10 = \mathbf{40\text{ ms}}$.

> [!question]- Soal 3 (Isian Singkat - Pthreads Termination)
> Fungsi pada pustaka POSIX Pthreads yang secara eksplisit dipanggil di dalam fungsi pekerja untuk mengakhiri eksekusi thread dan mengembalikan status adalah `__________`.
> > [!success]- Jawaban
> > **pthread_exit()** (atau **pthread_exit**)

> [!question]- Soal 4 (Pilihan Ganda - Model Thread One-to-One)
> Mengapa sistem operasi modern lebih menyukai model multithreading One-to-One dibandingkan Many-to-One?
> A. Karena One-to-One tidak membutuhkan dukungan perangkat keras multi-core  
> B. Karena One-to-One menjamin konkurensi sejati dan satu thread yang terhenti (*blocked*) tidak akan melumpuhkan thread lain  
> C. Karena One-to-One tidak mengonsumsi ruang memori kernel sama sekali  
> D. Karena One-to-One lebih mudah dibuat tanpa pustaka pthreads  
> > [!success]- Jawaban
> > **B**. Pada model One-to-One, tiap user thread memiliki kernel thread mandiri, sehingga blocking system call tidak melumpuhkan seluruh proses.

> [!question]- Soal 5 (Pasangkan - Data vs Task Parallelism)
> Pasangkan pernyataan berikut dengan konsep paralelisme yang tepat:
> - (a) Mendistribusikan elemen-elemen array matriks ke banyak core untuk dikalikan dengan skalar yang sama  
> - (b) Menjalankan proses validasi input teks pada Core 1 dan proses kompresi audio pada Core 2  
> - Pilihan: (1) Data Parallelism; (2) Task Parallelism.
> > [!success]- Jawaban
> > (a) $\to$ **(1) Data Parallelism**; (b) $\to$ **(2) Task Parallelism**.

---

## 🧠 10 Hal Wajib Hafal

1. Thread berbagi Code, Data, dan Open Files dari proses induknya, tetapi memiliki Stack, Program Counter, dan Register privat.
2. Konkurensi adalah membuat progres pada banyak tugas secara bergantian; Paralelisme adalah eksekusi simultan tugas pada core fisik terpisah.
3. Paralelisme Data membagi data yang sama untuk diolah dengan fungsi serupa; Paralelisme Tugas membagikan fungsi-fungsi yang berbeda ke tiap core.
4. Hukum Amdahl menyatakan batas percepatan penambahan $N$ core dibatasi oleh porsi serial program: $\text{Speedup} \le 1 / (S + (1 - S)/N)$.
5. Batas percepatan maksimum mutlak Hukum Amdahl saat $N \to \infty$ adalah $1 / S$.
6. Waktu eksekusi thread paralel $= (T / n) + o$; Waktu eksekusi thread serial $= (T / n) + (n \times o)$.
7. Model Many-to-One memetakan banyak user thread ke 1 kernel thread; kelemahan fatalnya adalah satu blocking call melumpuhkan seluruh proses.
8. Model One-to-One (standar Linux dan Windows) memetakan tiap user thread ke 1 kernel thread mandiri untuk konkurensi maksimal.
9. Tiga fungsi dasar POSIX Pthreads adalah `pthread_create()`, `pthread_join()`, dan `pthread_exit()`.
10. *Thread Pool* menyediakan sekumpulan thread yang siap pakai ulang untuk mengeliminasi overhead penciptaan thread dan membatasi konsumsi memori.
