---
title: "Bab 1: Pengantar Sistem Operasi (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 1 meletakkan fondasi arsitektur sistem operasi sebagai perantara antara perangkat keras dan pengguna. Alur pembelajaran berpusat pada dua pilar: **peran sistem operasi** (sebagai *Resource Allocator* dan *Control Program*) serta **mekanisme proteksi perangkat keras** untuk menjamin keamanan eksekusi. Topik paling sering diuji dalam kisi-kisi adalah operasi *Dual-Mode* (User vs Kernel mode), instruksi berhak-istimewa (*Privileged Instructions*), perangkat *Hardware Timer*, evolusi *Multiprogramming* ke *Multitasking*, serta taksonomi *Hypervisor* pada virtualisasi.

---

## 🔴 1. Hakikat, Peran, dan Definisi Sistem Operasi

> [!abstract] Inti (TL;DR)
> Sistem operasi adalah perangkat lunak dasar yang bertindak sebagai jembatan antara pengguna dan perangkat keras komputer. Dua tujuan utamanya adalah memberikan kemudahan penggunaan bagi pengguna (*convenience*) dan mengoperasikan perangkat keras secara efisien (*efficiency*).

> [!note] 🎯 Yang Diuji
> Menjelaskan peran sistem operasi sebagai pengalokasi sumber daya (*resource allocator*) dan program pengendali (*control program*), serta tujuan perancangannya.

### Dua Sudut Pandang Sistem Operasi
1. **Sudut Pandang Pengguna (*User View*):**
   - Dirancang untuk **kemudahan penggunaan (*convenience*)** dan performa tinggi.
   - Pada PC/laptop, utilisasi sumber daya tidak diprioritaskan dibandingkan kemudahan interaksi.
2. **Sudut Pandang Sistem (*System View*):**
   - Sistem operasi dipandang sebagai program yang paling dekat dengan perangkat keras.
   - Bertindak sebagai **pengendali utama** seluruh komponen sistem.

### Dua Peran Vital Sistem Operasi
- **Pengalokasi Sumber Daya (*Resource Allocator*):**
  - Komputer memiliki beragam sumber daya: waktu CPU, ruang memori utama, ruang penyimpanan berkas, dan perangkat I/O.
  - Sistem operasi berperan layaknya manajer: menyelesaikan konflik permintaan sumber daya dari berbagai pengguna atau program secara **adil (*fair*)** dan **efisien (*efficient*)**.
- **Program Pengendali (*Control Program*):**
  - Mengatur dan mengawasi eksekusi program pengguna untuk **mencegah terjadinya galat (*errors*)** dan **mencegah operasi ilegal / penyalahgunaan komputer (*improper use*)**.

> [!important] Definisi Formal Kernel
> Tidak ada definisi tunggal sistem operasi yang disepakati secara universal, namun definisi paling fundamental dalam ilmu komputer adalah:
> *"Satu-satunya program yang berjalan terus-menerus sepanjang waktu komputer menyala adalah **Kernel**."*
> Segala sesuatu di luar kernel digolongkan menjadi:
> 1. **Program Sistem (*System Programs*):** Berasosiasi dengan OS tetapi bukan bagian dari kernel (misal: compiler, shell, GUI).
> 2. **Program Aplikasi (*Application Programs*):** Perangkat lunak pihak ketiga yang memecahkan masalah pengguna (misal: peramban web, basis data, pengolah kata).

> [!warning] Jebakan & Sering Tertukar
> - Jangan samakan sistem operasi dengan keseluruhan program yang dikirim dalam satu paket instalasi. Program seperti peramban web, pemutar media, atau compiler **bukan bagian dari kernel**.
> - Pada sistem mainframe atau server multi-user, tujuan utama SO adalah **efisiensi sumber daya**, sedangkan pada komputer workstation pribadi tujuannya adalah **kenyamanan dan responsivitas**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa sistem operasi disebut sebagai *Resource Allocator*?
>    A. Karena SO mengubah kode sumber program menjadi biner  
>    B. Karena SO mengatur alokasi CPU, memori, dan I/O secara adil dan efisien ketika terjadi perebutan sumber daya  
>    C. Karena SO adalah satu-satunya program yang tersimpan di ROM  
>    D. Karena SO menyediakan antarmuka GUI bagi pengguna  
> 2. Isian: Program yang berjalan tanpa henti di latar belakang selama sistem komputer aktif disebut sebagai `__________`.
> 3. Pasangkan peran sistem operasi dengan fungsinya yang tepat:
>    - (a) Resource Allocator  
>    - (b) Control Program  
>    - Pilihan: (1) Mengawasi jalannya program untuk mencegah eksekusi ilegal; (2) Memutuskan pembagian kuota memori dan waktu CPU antar-proses.
> > [!success]- Jawaban
> > 1. **B** (Mengatur alokasi sumber daya secara adil dan efisien).
> > 2. **kernel**
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#1. Hakikat, Peran, dan Definisi Sistem Operasi|baca versi asli]]

---

## 🟡 2. Organisasi dan Operasi Sistem Komputer Modern

> [!abstract] Inti (TL;DR)
> Komputer modern beroperasi berdasarkan kendali interupsi (*interrupt-driven*). Interupsi memungkinkan perangkat keras dan lunak memberi tahu CPU bahwa suatu peristiwa membutuhkan perhatian mendesak tanpa membuat CPU membuang siklus untuk menunggu (*polling*).

> [!note] 🎯 Yang Diuji
> Menjelaskan peran interupsi, struktur vektor interupsi, dan inisialisasi boot loader.

- **Siklus Interupsi (*Interrupt Cycle*):**
  - Perangkat I/O mengirim sinyal listrik melalui bus sistem (*hardware interrupt*).
  - CPU menangguhkan eksekusi instruksi saat ini, menyimpan status (*Program Counter* dan register), lalu melompat ke alamat penangan interupsi.
- **Vektor Interupsi (*Interrupt Vector*):**
  - Tabel array penunjuk memori di memori rendah yang memetakan nomor interupsi ke alamat rutin layanan (*Interrupt Service Routine / ISR*).
- **Perangkat Lunak (*Software Interrupt / Trap / Exception*):**
  - Interupsi yang dihasilkan oleh perangkat lunak akibat galat (*division by zero*, *invalid memory access*) atau akibat permintaan layanan khusus ke sistem operasi (**system call**).
- **Program Pemuat Boot (*Bootstrap Program / Boot Loader*):**
  - Program pertama yang dieksekusi saat komputer pertama kali dinyalakan (*power-on* atau *reboot*).
  - Tersimpan permanen dalam memori non-volatile seperti **ROM** atau **EEPROM** (dikenal sebagai *firmware*).
  - Tugas utama: menguji dan menginisialisasi seluruh perangkat keras (POST), mendiagnosis sistem, mencari lokasi kernel di media penyimpanan, memuat citra kernel ke RAM, dan melompat ke titik awal eksekusi kernel.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa perbedaan utama antara *hardware interrupt* dan *trap*?
>    A. Hardware interrupt dibangkitkan oleh I/O controller, sedangkan trap dibangkitkan oleh software/CPU  
>    B. Hardware interrupt bersifat fatal mematikan sistem, trap tidak  
>    C. Trap tidak memerlukan interrupt vector  
>    D. Hardware interrupt selalu berjalan pada user mode  
> 2. Isian: Program awal yang tersimpan pada firmware ROM dan bertugas memuat kernel ke memori saat komputer dinyalakan adalah `__________`.
> > [!success]- Jawaban
> > 1. **A** (Hardware interrupt dibangkitkan sinyal eksternal perangkat I/O, sedangkan trap dibangkitkan secara internal oleh instruksi software/CPU).
> > 2. **bootstrap program** (atau **boot loader**)

Detail lengkap: [[Sistem Operasi#2. Organisasi dan Operasi Sistem Komputer Modern|baca versi asli]]

---

## 🟢 3–5. Hierarki Memori, DMA, dan Sistem Multilateral

> [!abstract] Inti (TL;DR)
> Hierarki memori menyeimbangkan kompromi antara kecepatan, kapasitas, dan biaya per bit: Register $\to$ Cache L1/L2/L3 $\to$ RAM (Volatile) $\to$ SSD/HDD $\to$ Pita Magnetik (Non-Volatile). DMA (*Direct Memory Access*) memungkinkan kontroler perangkat mentransfer blok data langsung ke memori utama tanpa membebani CPU per byte data. Sistem multiprosesor berkembang dari SMP (*Symmetric Multiprocessing*) di mana semua CPU berbagi memori fisik yang sama, sistem multi-core (beberapa inti komputasi pada satu keping silikon), hingga sistem NUMA (*Non-Uniform Memory Access*).

Detail lengkap: [[Sistem Operasi#3. Struktur dan Hierarki Perangkat Penyimpanan|baca versi asli]]

---

## 🔴 6. Operasi Mode Ganda (Dual-Mode) & Proteksi Hardware

> [!abstract] Inti (TL;DR)
> Untuk mencegah program pengguna merusak sistem operasi atau program pengguna lain, perangkat keras menyediakan arsitektur operasi mode ganda (*dual-mode*): **User Mode** dan **Kernel Mode**. Transisi mode dikendalikan oleh **Mode Bit** di perangkat keras CPU.

> [!note] 🎯 Yang Diuji
> Menjelaskan mekanisme proteksi mode ganda, transisi mode saat system call/interupsi, daftar instruksi berhak-istimewa (*privileged instructions*), dan proteksi CPU via *Hardware Timer*.

### Mekanisme Mode Ganda (*Dual-Mode Operation*)
- **Mode Bit:** Bit status pada perangkat keras register CPU:
  - `1` = **Mode Pengguna (*User Mode*)**
  - `0` = **Mode Kernel (*Kernel Mode* / *Supervisor Mode* / *Privileged Mode* / *System Mode*)**
- Saat komputer melakukan *booting*, perangkat keras berjalan di **Kernel Mode**. Sistem operasi kemudian memuat program aplikasi pengguna dan menyetel mode bit ke `1` (**User Mode**).
- Setiap kali terjadi **interupsi** atau pemanggilan **system call**, perangkat keras secara atomik beralih dari User Mode ke **Kernel Mode** (bit disetel ke `0`). Setelah layanan selesai dieksekusi, sistem operasi mengembalikan mode bit ke `1` sebelum kembali ke aplikasi pengguna.

```mermaid
sequenceDiagram
    autonumber
    participant U as Program Pengguna (User Mode: bit 1)
    participant H as Perangkat Keras CPU
    participant K as Kernel Sistem Operasi (Kernel Mode: bit 0)

    U->>H: Mengeksekusi System Call (misal: read())
    Note over H: Trap dibangkitkan! Mode bit diubah: 1 -> 0
    H->>K: Eksekusi Rutin Layanan System Call
    Note over K: Kernel menjalankan operasi I/O berhak-istimewa
    K->>H: Kembalikan hasil layanan
    Note over H: Mode bit dikembalikan: 0 -> 1
    H->>U: Melanjutkan eksekusi aplikasi pengguna
```

### Instruksi Berhak-Istimewa (*Privileged Instructions*)
- Adalah instruksi mesin yang berpotensi menimbulkan bahaya besar bagi integritas sistem jika dieksekusi secara sembarangan oleh pengguna.
- Perangkat keras CPU **hanya mengizinkan eksekusi instruksi ini saat CPU berada dalam Mode Kernel (bit 0)**!
- Jika program dalam User Mode nekat mengeksekusi instruksi berhak-istimewa, CPU menganggapnya ilegal, membangkitkan *trap exception*, dan OS langsung menghentikan program tersebut secara paksa (*abort / segfault*).

| Kategori Proteksi | Contoh Instruksi Berhak-Istimewa (*Privileged*) | Alasan Proteksi |
| :--- | :--- | :--- |
| **Operasi I/O Langsung** | Mengirim sinyal kontrol langsung ke port hardware I/O | Mencegah program membaca/menulis data milik pengguna lain secara ilegal |
| **Manajemen Memori** | Mengubah register batas dan relokasi (Base & Limit Register), memanipulasi Page Table | Mencegah program mengakses atau menimpa ruang memori kernel dan proses lain |
| **Manajemen CPU & Status** | Mematikan kerja prosesor (`HALT`), mengubah mode bit CPU | Mencegah aplikasi membekukan komputer secara permanen |
| **Manajemen Interupsi** | Menyalakan/mematikan penanganan interupsi (*disable interrupts*), mengubah tabel vektor interupsi | Mencegah aplikasi membajak alur kendali perangkat keras |
| **Manajemen Timer** | Menyetel nilai pencacah (*counter*) pada perangkat hardware timer | Mencegah program memonopoli siklus waktu CPU |

### Proteksi CPU Menggunakan Hardware Timer
- **Masalah:** Bagaimana mencegah program pengguna yang mengalami *infinite loop* (atau berniat jahat) menolak melepaskan CPU kembali ke sistem operasi?
- **Solusi:** Menggunakan **Perangkat Penghitung Waktu Perangkat Keras (*Hardware Timer*)**.
- **Cara Kerja:**
  1. Sebelum menyerahkan kendali CPU ke proses pengguna, kernel menyetel nilai awal pencacah (*counter*) pada timer.
  2. Setiap pulsa clock perangkat keras, nilai pencacah berkurang 1 secara otomatis.
  3. Ketika pencacah menyentuh angka `0`, perangkat keras timer membangkitkan **Timer Interrupt**.
  4. Timer interrupt secara otomatis memaksa CPU beralih ke Kernel Mode dan menyerahkan kendali kepada OS scheduler untuk mengalihkan CPU ke proses lain (*preemption*).
  5. Instruksi penyetelan timer adalah **privileged instruction**, sehingga pengguna tidak dapat mereset timer sendiri.

> [!warning] Jebakan & Sering Tertukar
> - Mengubah mode bit dari User ke Kernel **bukan** merupakan instruksi privileged biasa yang bisa dipanggil begitu saja dengan perintah rakitan, melainkan terjadi melalui mekanisme perangkat keras akibat pemicu eksternal/internal (**trap / interrupt**).
> - Instruksi membaca waktu saat ini (*read clock*) adalah non-privileged, tetapi instruksi menyetel pewaktu sistem (*set timer*) adalah **privileged**!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Manakah instruksi di bawah ini yang tergolong sebagai *privileged instruction*?
>    A. Membaca waktu kalender sistem  
>    B. Menghitung penjumlahan matriks dua dimensi  
>    C. Mengubah isi *base register* memori utama  
>    D. Melakukan lompatan kondisional cabang `jump`  
> 2. Isian: Komponen perangkat keras yang digunakan sistem operasi untuk mencegah sebuah proses memonopoli CPU secara sepihak adalah `__________`.
> 3. Tentukan apakah pernyataan berikut Benar atau Salah:
>    - (a) Eksekusi system call menyebabkan mode bit berubah dari 0 ke 1.  
>    - (b) Instruksi mematikan interupsi (*turn off interrupts*) hanya boleh dijalankan pada Kernel Mode.
> > [!success]- Jawaban
> > 1. **C** (Mengubah base register memori mengancam isolasi memori, wajib privileged).
> > 2. **timer** (atau **hardware timer**)
> > 3. (a) **Salah** (berubah dari 1 ke 0 saat masuk kernel); (b) **Benar** (privileged instruction).

Detail lengkap: [[Sistem Operasi#6. Operasi Sistem Operasi dan Perlindungan Mode Ganda|baca versi asli]]

---

## 🔴 7. Multiprogramming vs Multitasking (Time-Sharing)

> [!abstract] Inti (TL;DR)
> *Multiprogramming* bertujuan memaksimalkan utilisasi CPU dengan selalu menyediakan pekerjaan saat pekerjaan lain menunggu I/O. *Multitasking* (pembagian waktu / *time-sharing*) adalah evolusi interaktifnya, di mana CPU beralih sangat cepat antar-proses sehingga pengguna dapat berinteraksi langsung dengan program saat sedang dieksekusi.

> [!note] 🎯 Yang Diuji
> Membedakan tujuan, sasaran kinerja, interaksi pengguna, dan mekanisme operasional antara Multiprogramming dan Multitasking.

```mermaid
flowchart TD
    subgraph MP[Multiprogramming: Fokus Utilisasi CPU]
        P1A[Job 1 Eksekusi CPU] -->|Menunggu I/O| Switch1[OS Alihkan CPU]
        Switch1 --> P2A[Job 2 Eksekusi CPU]
    end
    subgraph MT[Multitasking: Fokus Waktu Respons Interaktif]
        P1B[Proses 1 Eksekusi] -->|Quantum Waktu Habis| Switch2[OS Preempt Proses]
        Switch2 --> P2B[Proses 2 Eksekusi]
        Switch2 --> P3B[Proses 3 Eksekusi]
    end
```

### Tabel Perbandingan Mutlak: Multiprogramming vs Multitasking

| Dimensi Perbandingan | Multiprogramming Klasik | Multitasking (*Time-Sharing*) Modern |
| :--- | :--- | :--- |
| **Tujuan Utama (*Primary Goal*)** | **Memaksimalkan utilisasi CPU** (*keep CPU busy 100%*) | **Meminimalkan waktu respons** (*minimize response time*) |
| **Orientasi Sistem** | Efisiensi komputasi tumpukan (*batch system*) | Kemudahan dan interaktivitas manusia (*interactive user*) |
| **Pemicu Pengalihan CPU** | Pekerjaan beralih **hanya saat meminta operasi I/O** | CPU beralih secara periodik berdasarkan **kuantum waktu (*time quantum*)** |
| **Interaksi Pengguna** | Tidak interaktif; pekerjaan diserahkan dan ditunggu hingga tuntas | Sangat interaktif; waktu respons sangat singkat ($< 1\text{ detik}$) |
| **Konsep Kunci Pendukung** | Partisi memori majemuk dan *Job Scheduling* | *CPU Scheduling*, *Context Switching*, dan *Virtual Memory* |

> [!tip] Jembatan Keledai (Bantuan Mengingat)
> - **M**ultiprogramming = **M**esin fokusnya (jangan biarkan CPU menganggur).
> - **M**ultitasking = **M**anusia fokusnya (pengguna ingin respons cepat).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Perbedaan mendasar antara *multiprogramming* dan *multitasking (time-sharing)* adalah:
>    A. Multiprogramming hanya dapat menjalankan satu program dalam memori  
>    B. Multitasking menggunakan pembagian kuantum waktu agar pengguna dapat berinteraksi secara real-time  
>    C. Multiprogramming membutuhkan prosesor multi-core  
>    D. Multitasking tidak memerlukan mekanisme context switch  
> 2. Isian: Pada sistem time-sharing, alokasi waktu CPU yang sangat singkat yang diberikan kepada setiap proses disebut `__________`.
> 3. Pasangkan kebutuhan dengan sistem yang paling tepat:
>    - (a) Perusahaan ingin memaksimalkan throughput pemrosesan laporan keuangan akhir bulan secara otomatis tanpa interaksi operator.  
>    - (b) Beberapa analis data ingin menjalankan kueri dan melihat visualisasi grafis secara bersamaan pada server bersama.  
>    - Pilihan: (1) Sistem Multitasking; (2) Sistem Batch Multiprogramming.
> > [!success]- Jawaban
> > 1. **B** (Multitasking berorientasi pada respons interaktif berbasis time slice).
> > 2. **time quantum** (atau **time slice**)
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#7. Multiprogramming dan Multitasking (Time-Sharing)|baca versi asli]]

---

## 🟡 8. Subsistem Manajemen Sumber Daya Sistem Operasi

> [!abstract] Inti (TL;DR)
> Kernel mengorganisasikan tugas-tugasnya ke dalam 4 subsistem manajemen utama: Proses (penciptaan, penjadwalan, sinkronisasi), Memori Utama (alokasi ruang alamat), Sistem Berkas (organisasi direktori dan izin akses), serta Penyimpanan Massal & I/O (manajemen blok disk, buffering, caching, spooling).

> [!note] 🎯 Yang Diuji
> Mengaitkan skenario operasi komputer dengan subsistem manajemen sistem operasi yang bertanggung jawab.

- **Manajemen Proses:** Menjadwalkan alur eksekusi, menangani sinkronisasi, deadlock, dan komunikasi antar-proses.
- **Manajemen Memori:** Melacak bagian memori mana yang sedang dipakai, mengalokasikan dan mendealokasikan ruang memori saat proses membutuhkan.
- **Manajemen Sistem Berkas:** Abstraksi representasi berkas, direktori, dan kontrol hak akses (*permissions*).
- **Manajemen I/O:** Menyembunyikan kekhususan perangkat keras di balik *device driver*, menyediakan teknik *buffering*, *caching*, dan *spooling*.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Teknik penampungan data sementara pada printer agar pekerjaan cetak tidak menahan CPU disebut:
>    A. Caching  
>    B. Spooling  
>    C. Swapping  
>    D. Paging  
> > [!success]- Jawaban
> > 1. **B** (*Spooling - Simultaneous Peripheral Operations On-Line*).

Detail lengkap: [[Sistem Operasi#8. Subsistem Manajemen Sumber Daya Sistem Operasi|baca versi asli]]

---

## 🔴 9. Teknologi Virtualisasi & Hypervisor

> [!abstract] Inti (TL;DR)
> Virtualisasi mengabstraksikan perangkat keras fisik menjadi beberapa lingkungan eksekusi independen yang disebut Mesin Virtual (*Virtual Machine / VM*). Komponen pengendali utamanya disebut **Hypervisor** atau **Virtual Machine Manager (VMM)**.

> [!note] 🎯 Yang Diuji
> Membedakan arsitektur, lokasi eksekusi, overhead, dan kasus penggunaan Type 1 Hypervisor vs Type 2 Hypervisor, serta konsep proteksi virtualisasi.

### Perbedaan Emulasi vs Virtualisasi Asli
- **Emulasi (*Emulation*):** Perangkat lunak menerjemahkan arsitektur instruksi perangkat keras yang sepenuhnya berbeda (misal: menjalankan kode prosesor ARM di atas komputer berprosesor Intel x86). Konsekuensi: **sangat lambat** karena setiap instruksi harus diterjemahkan baris per baris.
- **Virtualisasi Asli (*Native Virtualization*):** Sistem operasi tamu (*Guest OS*) memiliki arsitektur prosesor yang sama dengan perangkat keras fisik. Instruksi non-berbahaya dieksekusi **langsung pada CPU fisik** dengan kecepatan penuh; hanya instruksi berhak-istimewa yang diintersepsi oleh Hypervisor.

### Taksonomi Hypervisor: Type 1 vs Type 2

| Karakteristik | Type 1 Hypervisor (*Bare-Metal*) | Type 2 Hypervisor (*Hosted*) |
| :--- | :--- | :--- |
| **Lapisan Tempat Berjalan** | Berjalan **langsung di atas perangkat keras fisik** | Berjalan **di atas Sistem Operasi Induk (*Host OS*)** |
| **Peran Sistem Operasi** | Hypervisor itu sendiri bertindak sebagai OS kernel mikro | Membutuhkan OS lengkap di bawahnya (Windows, Linux, macOS) |
| **Kinerja & Overhead** | **Efisiensi mendekati performa fisik**, latensi amat rendah | Memiliki overhead ganda (melalui Host OS dan driver aplikasi) |
| **Kasus Penggunaan Utama** | Pusat data (*Data Center*), infrastruktur Cloud (AWS, GCP, Azure) | Komputer pengembang perangkat lunak, uji coba lab, edukasi |
| **Contoh Perangkat Lunak** | VMware ESXi, KVM, Xen, Microsoft Hyper-V | Oracle VirtualBox, VMware Workstation, Parallels Desktop |

```mermaid
flowchart TD
    subgraph T1[Type 1: Bare-Metal]
        HW1[Perangkat Keras Fisik] --> Hyp1[Hypervisor Type 1 / VMM]
        Hyp1 --> VM1A[Guest OS A + Apps]
        Hyp1 --> VM1B[Guest OS B + Apps]
    end
    subgraph T2[Type 2: Hosted]
        HW2[Perangkat Keras Fisik] --> HostOS[Host Operating System]
        HostOS --> Hyp2[Hypervisor Type 2 / App]
        Hyp2 --> VM2A[Guest OS A + Apps]
        Hyp2 --> VM2B[Guest OS B + Apps]
    end
```

> [!warning] Jebakan & Sering Tertukar
> - Jangan mengira Type 2 lebih aman dari Type 1. Pada Type 2, jika *Host OS* terkena malware atau crash, seluruh VM di atasnya ikut runtuh.
> - KVM (*Kernel-based Virtual Machine*) di Linux sering diklasifikasikan sebagai Type 1 karena modul kernelnya mengubah kernel Linux menjadi bare-metal hypervisor.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah penyedia layanan komputasi awan ingin membangun infrastruktur ribuan server dengan performa setinggi mungkin dan overhead seminimal mungkin. Pilihan arsitektur virtualisasi yang paling tepat adalah:
>    A. Type 2 Hypervisor menggunakan Oracle VirtualBox  
>    B. Emulasi instruksi penuh berbasis Java Virtual Machine  
>    C. Type 1 Hypervisor seperti VMware ESXi atau KVM  
>    D. Menggunakan firmware BIOS standar tanpa VMM  
> 2. Isian: Pengelola mesin virtual yang berjalan langsung di atas perangkat keras mentah tanpa sistem operasi perantara disebut hypervisor tipe `__________`.
> 3. Pasangkan perangkat lunak virtualisasi dengan jenis hypervisornya:
>    - (a) Oracle VirtualBox  
>    - (b) VMware ESXi  
>    - Pilihan: (1) Type 1 Bare-Metal; (2) Type 2 Hosted.
> > [!success]- Jawaban
> > 1. **C** (Type 1 Bare-Metal memberikan efisiensi tinggi tanpa overhead Host OS).
> > 2. **1** (atau **bare-metal**)
> > 3. (a) $\to$ (2); (b) $\to$ (1).

Detail lengkap: [[Sistem Operasi#9. Proteksi, Keamanan, dan Teknologi Virtualisasi|baca versi asli]]

---

## ⚪ 10–12. Konteks Struktur Data Kernel & Open-Source

> [!abstract] Inti (TL;DR)
> Kernel memanfaatkan struktur data klasik seperti senarai berkai ganda (*doubly linked list* untuk tabel proses), Red-Black Tree $O(\log n)$ (untuk penjadwal CPU CFS Linux), dan bitmap (untuk alokasi disk). Gerakan perangkat lunak sumber terbuka (GNU/Linux dan GPL) memungkinkan kode kernel dipelajari, diaudit, dan dikembangkan secara global.

Detail lengkap: [[Sistem Operasi#10. Struktur Data Internal Kernel Sistem Operasi|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Proteksi Mode Ganda)
> Ketika program pengguna sedang membaca data dari peramban web dan memerlukan pembacaan berkas lokal dari hard disk, peristiwa yang terjadi pada perangkat keras CPU adalah:
> A. CPU tetap berada pada user mode dan membaca disk secara langsung  
> B. CPU membangkitkan trap/system call yang mengalihkan mode bit dari 1 ke 0 (kernel mode)  
> C. CPU mematikan sistem operasi dan merestart dari boot loader  
> D. CPU menaikkan nilai timer counter menjadi tak hingga  
> > [!success]- Jawaban
> > **B**. Pembacaan I/O disk adalah operasi berhak-istimewa. Program memanggil system call, memicu trap yang mengubah mode bit dari 1 (user) menjadi 0 (kernel).

> [!question]- Soal 2 (Pilihan Ganda - Multiprogramming vs Multitasking)
> Perbedaan utama filosofi desain antara sistem Multiprogramming dan Multitasking adalah:
> A. Multiprogramming berorientasi pada respons interaktif, sedangkan multitasking pada utilisasi CPU  
> B. Multiprogramming beralih pekerjaan saat I/O wait, sedangkan multitasking beralih berdasarkan alokasi kuantum waktu  
> C. Multiprogramming membutuhkan arsitektur dual-core, sedangkan multitasking uniprocessor  
> D. Multiprogramming tidak memiliki komponen sistem operasi kernel  
> > [!success]- Jawaban
> > **B**. Multiprogramming menunggu proses meminta I/O untuk mengalihkan CPU demi menjaga utilisasi; multitasking menggunakan time-sharing kuantum waktu demi waktu respons interaktif.

> [!question]- Soal 3 (Isian Singkat - Instruksi Istimewa)
> Instruksi bahasa mesin yang hanya diizinkan untuk dieksekusi saat CPU berada dalam Kernel Mode dinamakan `__________`.
> > [!success]- Jawaban
> > **privileged instruction** (atau **instruksi berhak-istimewa**)

> [!question]- Soal 4 (Urutan Alur - Booting Sistem Komputer)
> Urutkan langkah-langkah inisialisasi awal saat komputer pertama kali dinyalakan:
> (1) CPU melompat ke titik awal eksekusi kernel di RAM  
> (2) Listrik menyala, CPU mengeksekusi bootstrap program di ROM firmware  
> (3) Kernel menginisialisasi struktur data sistem dan meluncurkan proses init/systemd pertama  
> (4) Boot loader membaca media penyimpanan dan memuat citra kernel ke memori utama  
> > [!success]- Jawaban
> > Urutan yang benar: **(2) $\to$ (4) $\to$ (1) $\to$ (3)**.

> [!question]- Soal 5 (Pasangkan - Arsitektur Hypervisor)
> Pasangkan skenario berikut dengan jenis hypervisor yang paling tepat:
> - (a) Server produksi Amazon EC2 yang melayani jutaan transaksi per detik  
> - (b) Mahasiswa yang ingin menjalankan distro Ubuntu di dalam laptop Windows 11 untuk praktikum  
> - Pilihan: (1) Type 1 Bare-Metal Hypervisor; (2) Type 2 Hosted Hypervisor.
> > [!success]- Jawaban
> > (a) $\to$ **(1) Type 1 Bare-Metal**; (b) $\to$ **(2) Type 2 Hosted**.

---

## 🧠 10 Hal Wajib Hafal

1. Kernel adalah satu-satunya program yang berjalan tanpa henti (*continuously*) sepanjang komputer menyala.
2. Dua peran esensial sistem operasi adalah Pengalokasi Sumber Daya (*Resource Allocator*) dan Program Pengendali (*Control Program*).
3. Mode Ganda (*Dual-Mode*) membagi operasi CPU menjadi Mode Pengguna (bit = 1) dan Mode Kernel (bit = 0).
4. Instruksi berhak-istimewa (*Privileged Instructions*) hanya dapat dieksekusi di Mode Kernel untuk menjaga keamanan sistem.
5. Pemanggilan sistem (*System Call*) memicu *software interrupt / trap* yang mengalihkan CPU dari Mode Pengguna ke Mode Kernel.
6. Perangkat *Hardware Timer* mencegah program memonopoli CPU dengan membangkitkan interupsi berkala saat counter menyentuh nol.
7. *Multiprogramming* berfokus memaksimalkan utilisasi CPU (pindah saat I/O), sedangkan *Multitasking* berfokus pada waktu respons pengguna (pindah berdasarkan kuantum waktu).
8. Program pemuat boot (*Bootstrap Program / Boot Loader*) tersimpan di memori non-volatile (ROM/firmware) untuk memuat kernel ke RAM saat awal menyala.
9. Hypervisor Type 1 (*Bare-Metal*) berjalan langsung di atas perangkat keras mentah dengan performa tinggi untuk server data center.
10. Hypervisor Type 2 (*Hosted*) berjalan sebagai aplikasi di atas Sistem Operasi Induk (*Host OS*) dengan overhead lebih tinggi untuk kebutuhan desktop.
