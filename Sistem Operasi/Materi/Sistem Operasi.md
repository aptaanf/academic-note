---
title: "Sistem Operasi (Operating System Concepts)"
course: "Sistem Operasi (KOM204)"
date: 2026-10-08
tags:
  - course/sistem-operasi
  - type/academic-note
  - semester-5
aliases:
  - "Sistem Operasi"
  - "Operating Systems"
  - "OS"
  - "Operating System Concepts"
source: "Operating System Concepts 10th Edition - Abraham Silberschatz, Peter B. Galvin, Greg Gagne (2018)"
---

# **📘 Sistem Operasi (Operating System Concepts - IPB University)**

> [!abstract] Ikhtisar Mata Kuliah & Silabus Semester 5
> Basis pengetahuan komprehensif mata kuliah **Sistem Operasi (Operating Systems - KOM204)**, Departemen Ilmu Komputer, IPB University. Dokumen terpadu ini menyajikan landasan teoretis, struktur arsitektur komputer modern, dan mekanisme internal perangkat lunak sistem yang menjembatani perangkat keras (*hardware*) dengan aplikasi pengguna. Pembahasan merentang dari organisasi sistem komputer, hierarki memori dan *caching*, operasi mode ganda (*dual-mode protection*), manajemen proses dan thread, algoritma penjadwalan CPU (*CPU scheduling*), sinkronisasi dan penanganan konkurensi, manajemen memori utama dan memori virtual, struktur sistem berkas dan penyimpanan massal (*mass-storage*), hingga teknologi virtualisasi, komputasi awan, dan arsitektur sistem operasi terdistribusi modern.

---

## **📑 Navigasi Modul Perkuliahan**

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]

---

# **📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan perdana ini menguraikan fondasi fundamental **Sistem Operasi (*Operating Systems*)** merujuk pada karya kanonikal Abraham Silberschatz, Peter B. Galvin, dan Greg Gagne (*Operating System Concepts, 10th Edition, Chapter 1*). Dekonstruksi dimulai dari dikotomi peran sistem operasi sebagai **Pengalokasi Sumber Daya (*Resource Allocator*)** dan **Program Pengendali (*Control Program*)**, serta pemetaan struktur sistem komputer empat lapis (Pengguna, Aplikasi, OS, dan Perangkat Keras). Selanjutnya, dibedah organisasi perangkat keras modern berbasis interupsi (*interrupt-driven execution*), arsitektur bus bersama, hierarki penyimpanan piramidal dari register hingga pita magnetik, mekanisme *caching* dan *cache coherency*, serta efisiensi transfer data berkecepatan tinggi melalui **Direct Memory Access (DMA)**. Bab ini juga menganalisis evolusi multiprosesor (SMP, Multi-Core, NUMA, dan Sistem Terkluster), proteksi perangkat keras berbasis **Mode Ganda (*Dual-Mode: User vs Kernel Mode*)** yang dimediasi oleh *System Call* dan *Hardware Timer*, transisi historis dari *Multiprogramming* ke *Time-Sharing Multitasking*, struktur data internal kernel (Linked List, Red-Black Tree $O(\log n)$, Bitmap), hingga lanskap komputasi kontemporer (Virtualisasi Hypervisor, Komputasi Awan IaaS/PaaS/SaaS, dan filosofi Sistem Operasi Bebas & Sumber Terbuka GNU/Linux).

---

## **📑 Daftar Isi**

- [[#1. Hakikat, Peran, dan Definisi Sistem Operasi|1. Hakikat, Peran, dan Definisi Sistem Operasi]]
  - [[#1.1 Sudut Pandang Pengguna (User View) vs Sudut Pandang Sistem (System View)|1.1 Sudut Pandang Pengguna (User View) vs Sudut Pandang Sistem (System View)]]
  - [[#1.2 Spektrum Lingkungan Komputasi Berdasarkan Alokasi Sumber Daya|1.2 Spektrum Lingkungan Komputasi Berdasarkan Alokasi Sumber Daya]]
  - [[#1.3 Dekonstruksi Komponen Sistem Komputer Empat Lapis|1.3 Dekonstruksi Komponen Sistem Komputer Empat Lapis]]
  - [[#1.4 Definisi Operasional: Kernel, Program Sistem, dan Middleware|1.4 Definisi Operasional: Kernel, Program Sistem, dan Middleware]]
- [[#2. Organisasi dan Operasi Sistem Komputer Modern|2. Organisasi dan Operasi Sistem Komputer Modern]]
  - [[#2.1 Arsitektur Bus Sistem Bersama dan Persaingan Siklus Memori|2.1 Arsitektur Bus Sistem Bersama dan Persaingan Siklus Memori]]
  - [[#2.2 Konkurensi Eksekusi CPU dan Perangkat I/O: Pengontrol, Driver, dan Buffer|2.2 Konkurensi Eksekusi CPU dan Perangkat I/O: Pengontrol, Driver, dan Buffer]]
  - [[#2.3 Arsitektur Didorong Interupsi (Interrupt-Driven Architecture)|2.3 Arsitektur Didorong Interupsi (Interrupt-Driven Architecture)]]
    - [[#2.3.1 Taksonomi Interupsi: Hardware Interrupt vs Software Trap/Exception|2.3.1 Taksonomi Interupsi: Hardware Interrupt vs Software Trap/Exception]]
    - [[#2.3.2 Vektor Interupsi (Interrupt Vector) dan Rutin Layanan (ISR)|2.3.2 Vektor Interupsi (Interrupt Vector) dan Rutin Layanan (ISR)]]
    - [[#2.3.3 Garis Waktu Interupsi dan Siklus Lengkap I/O 7-Langkah|2.3.3 Garis Waktu Interupsi dan Siklus Lengkap I/O 7-Langkah]]
    - [[#2.3.4 Metode Penanganan Interupsi: Polling vs Vectored System|2.3.4 Metode Penanganan Interupsi: Polling vs Vectored System]]
  - [[#2.4 Struktur I/O: Sinkron (Synchronous) vs Asinkron (Asynchronous)|2.4 Struktur I/O: Sinkron (Synchronous) vs Asinkron (Asynchronous)]]
- [[#3. Struktur dan Hierarki Perangkat Penyimpanan|3. Struktur dan Hierarki Perangkat Penyimpanan]]
  - [[#3.1 Memori Utama (Main Memory / RAM) dan Memori Sekunder (HDD & NVM)|3.1 Memori Utama (Main Memory / RAM) dan Memori Sekunder (HDD & NVM)]]
  - [[#3.2 Notasi dan Skala Satuan Kapasitas Penyimpanan Digital|3.2 Notasi dan Skala Satuan Kapasitas Penyimpanan Digital]]
  - [[#3.3 Piramida Hierarki Perangkat Penyimpanan|3.3 Piramida Hierarki Perangkat Penyimpanan]]
  - [[#3.4 Karakteristik Komparatif 5 Tingkat Media Penyimpanan|3.4 Karakteristik Komparatif 5 Tingkat Media Penyimpanan]]
  - [[#3.5 Prinsip Caching, Migrasi Data dari Disk ke Register, dan Cache Coherency|3.5 Prinsip Caching, Migrasi Data dari Disk ke Register, dan Cache Coherency]]
- [[#4. Arsitektur Komputer Modern dan Direct Memory Access (DMA)|4. Arsitektur Komputer Modern dan Direct Memory Access (DMA)]]
  - [[#4.1 Model Arsitektur Mesin Von Neumann|4.1 Model Arsitektur Mesin Von Neumann]]
  - [[#4.2 Struktur Akses Memori Langsung (Direct Memory Access / DMA)|4.2 Struktur Akses Memori Langsung (Direct Memory Access / DMA)]]
- [[#5. Arsitektur Sistem Komputer Multilateral|5. Arsitektur Sistem Komputer Multilateral]]
  - [[#5.1 Sistem Prosesor Tunggal vs Multiprocessor (Parallel Systems)|5.1 Sistem Prosesor Tunggal vs Multiprocessor (Parallel Systems)]]
  - [[#5.2 Tipologi Multiprocessing: Asymmetric (AMP) vs Symmetric (SMP)|5.2 Tipologi Multiprocessing: Asymmetric (AMP) vs Symmetric (SMP)]]
  - [[#5.3 Arsitektur Multi-Inti (Multi-Core / Dual-Core Design)|5.3 Arsitektur Multi-Inti (Multi-Core / Dual-Core Design)]]
  - [[#5.4 Sistem Akses Memori Tak Seragam (Non-Uniform Memory Access / NUMA)|5.4 Sistem Akses Memori Tak Seragam (Non-Uniform Memory Access / NUMA)]]
  - [[#5.5 Sistem Terkluster (Clustered Systems) dan Jaringan Area Penyimpanan (SAN)|5.5 Sistem Terkluster (Clustered Systems) dan Jaringan Area Penyimpanan (SAN)]]
  - [[#5.6 Anatomi Perangkat Keras Motherboard PC Modern|5.5 Anatomi Perangkat Keras Motherboard PC Modern]]
- [[#6. Operasi Sistem Operasi dan Perlindungan Mode Ganda|6. Operasi Sistem Operasi dan Perlindungan Mode Ganda]]
  - [[#6.1 Inisialisasi Sistem: Program Bootstrap dan Pemuatan Kernel|6.1 Inisialisasi Sistem: Program Bootstrap dan Pemuatan Kernel]]
  - [[#6.2 Operasi Mode Ganda (Dual-Mode Operation: User vs Kernel Mode)|6.2 Operasi Mode Ganda (Dual-Mode Operation: User vs Kernel Mode)]]
  - [[#6.3 Mekanisme Transisi Mode melalui Pemanggilan Sistem (System Call)|6.3 Mekanisme Transisi Mode melalui Pemanggilan Sistem (System Call)]]
  - [[#6.4 Pewaktu Perangkat Keras (Hardware Timer) Pencegah Monopoli CPU|6.4 Pewaktu Perangkat Keras (Hardware Timer) Pencegah Monopoli CPU]]
- [[#7. Multiprogramming dan Multitasking (Time-Sharing)|7. Multiprogramming dan Multitasking (Time-Sharing)]]
  - [[#7.1 Paradigma Multiprogramming pada Sistem Batch|7.1 Paradigma Multiprogramming pada Sistem Batch]]
  - [[#7.2 Paradigma Multitasking (Time-Sharing) Komputasi Interaktif|7.2 Paradigma Multitasking (Time-Sharing) Komputasi Interaktif]]
  - [[#7.3 Tata Letak Memori Sistem Multiprogramming|7.3 Tata Letak Memori Sistem Multiprogramming]]
- [[#8. Subsistem Manajemen Sumber Daya Sistem Operasi|8. Subsistem Manajemen Sumber Daya Sistem Operasi]]
  - [[#8.1 Manajemen Proses (Process Management)|8.1 Manajemen Proses (Process Management)]]
  - [[#8.2 Manajemen Memori Utama (Memory Management)|8.2 Manajemen Memori Utama (Memory Management)]]
  - [[#8.3 Manajemen Sistem Berkas (File-System Management)|8.3 Manajemen Sistem Berkas (File-System Management)]]
  - [[#8.4 Manajemen Penyimpanan Massal (Mass-Storage Management)|8.4 Manajemen Penyimpanan Massal (Mass-Storage Management)]]
  - [[#8.5 Subsistem I/O: Buffering, Caching, dan Spooling|8.5 Subsistem I/O: Buffering, Caching, dan Spooling]]
- [[#9. Proteksi, Keamanan, dan Teknologi Virtualisasi|9. Proteksi, Keamanan, dan Teknologi Virtualisasi]]
  - [[#9.1 Proteksi Internal vs Keamanan Eksternal|9.1 Proteksi Internal vs Keamanan Eksternal]]
  - [[#9.2 Teknologi Virtualisasi: Emulasi vs Virtualisasi Asli (VMM)|9.2 Teknologi Virtualisasi: Emulasi vs Virtualisasi Asli (VMM)]]
- [[#10. Struktur Data Internal Kernel Sistem Operasi|10. Struktur Data Internal Kernel Sistem Operasi]]
  - [[#10.1 Senarai Berkait (Singly, Doubly, dan Circular Linked Lists)|10.1 Senarai Berkait (Singly, Doubly, dan Circular Linked Lists)]]
  - [[#10.2 Pohon Pencarian Biner Seimbang (Red-Black Tree O(log n))|10.2 Pohon Pencarian Biner Seimbang (Red-Black Tree O(log n))]]
  - [[#10.3 Peta Hash (Hash Map) dan Peta Bit (Bitmap)|10.3 Peta Hash (Hash Map) dan Peta Bit (Bitmap)]]
- [[#11. Lanskap Lingkungan Komputasi Kontemporer|11. Lanskap Lingkungan Komputasi Kontemporer]]
  - [[#11.1 Komputasi Tradisional dan Perangkat Bergerak (Mobile Computing)|11.1 Komputasi Tradisional dan Perangkat Bergerak (Mobile Computing)]]
  - [[#11.2 Komputasi Klien-Server (Client-Server)|11.2 Komputasi Klien-Server (Client-Server)]]
  - [[#11.3 Komputasi Sejajar (Peer-to-Peer / P2P)|11.3 Komputasi Sejajar (Peer-to-Peer / P2P)]]
  - [[#11.4 Komputasi Awan (Cloud Computing: SaaS, PaaS, IaaS)|11.4 Komputasi Awan (Cloud Computing: SaaS, PaaS, IaaS)]]
  - [[#11.5 Sistem Tertanam Waktu-Nyata (Real-Time Embedded Systems)|11.5 Sistem Tertanam Waktu-Nyata (Real-Time Embedded Systems)]]
- [[#12. Gerakan Sistem Operasi Bebas dan Sumber Terbuka (Open-Source)|12. Gerakan Sistem Operasi Bebas dan Sumber Terbuka (Open-Source)]]
- [[#13. Rangkuman Bab|13. Rangkuman Bab]]
- [[#14. Peta Konsep|14. Peta Konsep]]
- [[#15. Tag dan Link Terkait|15. Tag dan Link Terkait]]

---

## **1. Hakikat, Peran, dan Definisi Sistem Operasi**

### **1.1 Sudut Pandang Pengguna (User View) vs Sudut Pandang Sistem (System View)**

Definisi dan fungsi suatu **Sistem Operasi (*Operating System / OS*)** sangat bergantung pada perspektif dari mana sistem tersebut diamati:

1. **Sudut Pandang Pengguna (*User View*):**
   - Mayoritas pengguna komputer personal (*PC/Laptop*) mendambakan **kenyamanan (*convenience*)**, **kemudahan pengoperasian (*ease of use*)**, dan **kinerja tinggi (*good performance*)**.
   - Pada komputer pengguna tunggal, pengguna umumnya sama sekali **tidak peduli terhadap utilisasi sumber daya (*resource utilization*)**—yakni persentase CPU atau memori yang menganggur—asalkan instruksinya dieksekusi seketika.
2. **Sudut Pandang Sistem (*System View*):**
   - Dari kacamata perangkat keras, sistem operasi diposisikan sebagai dua entitas fundamental:
     - **Pengalokasi Sumber Daya (*Resource Allocator*):** Sistem komputer memuat sekumpulan sumber daya fisik yang terbatas (waktu prosesor CPU, ruang memori RAM, ruang berkas penyimpanan, dan perangkat I/O). Sistem operasi bertindak sebagai manajer sumber daya yang mengatur permintaan yang saling bersaing dari berbagai program pengguna secara adil (*fair*) dan mangkus (*efficient*).
     - **Program Pengendali (*Control Program*):** Sistem operasi mengontrol eksekusi program pengguna untuk mencegah terjadinya galat fatal (*errors*) dan operasi ilegal yang dapat merusak integritas sistem atau membahayakan data pengguna lain.

---

### **1.2 Spektrum Lingkungan Komputasi Berdasarkan Alokasi Sumber Daya**

Kebutuhan akan keseimbangan antara utilisasi sumber daya dan kenyamanan bervariasi melintasi berbagai kelas komputasi:
- **Mainframe & Minicomputer (Sistem Berbagi Pakai):** Puluhan hingga ribuan pengguna berbagi sumber daya komputasi secara simultan. Fokus utama OS adalah memaksimalkan utilisasi perangkat keras agar tidak ada siklus CPU atau memori yang terbuang percuma.
- **Workstation:** Pengguna memiliki sumber daya komputasi khusus (*dedicated resources*), namun tetap berbagi sumber daya bersama (seperti server berkas, server pencetak, dan basis data) melalui jaringan lokal.
- **Perangkat Bergerak (*Mobile Devices: Smartphone & Tablet*):** Memiliki keterbatasan sumber daya fisik (*resource-poor*), kapasitas memori terbatas, dan kapasitas baterai yang terbatas. OS dioptimalkan untuk responsivitas antarmuka sentuh (*touch screen*), pengenalan suara, serta efisiensi konsumsi daya baterai.
- **Sistem Tertanam (*Embedded Systems*):** Tertanam di dalam mobil, robotik industri, dan peralatan rumah tangga (*smart appliances*). Berjalan secara otonom tanpa intervensi pengguna langsung (*no user interface*), menuntut keandalan ekstrem dan kepatuhan waktu deterministik.

---

### **1.3 Dekonstruksi Komponen Sistem Komputer Empat Lapis**

Secara arsitektural, suatu sistem komputer modern didekomposisi ke dalam empat tingkatan hierarkis:

![[so-bab1-computer-components-abstract-view-01.png]]

> [!info] Dekonstruksi Analitis Komponen Sistem Komputer
> 1. **Perangkat Keras Komputer (*Computer Hardware*):** Menyediakan sumber daya komputasi fisik dasar. Terdiri dari Unit Pemroses Sentral (**CPU**), memori utama (**Memory/RAM**), dan perangkat masukan/keluaran (**I/O Devices** seperti disk, keyboard, mouse, monitor).
> 2. **Sistem Operasi (*Operating System*):** Lapisan perangkat lunak dasar yang mengontrol dan mengoordinasikan pemanfaatan perangkat keras di antara berbagai aplikasi dan pengguna. OS bertindak sebagai jembatan abstraksi yang menyembunyikan kompleksitas register dan sinyal listrik perangkat keras.
> 3. **Program Aplikasi (*Application Programs*):** Mendefinisikan cara-cara di mana sumber daya komputasi digunakan untuk memecahkan persoalan komputasi spesifik pengguna (misalnya: *compilers*, *web browsers*, *database systems*, *word processors*, dan *video games*).
> 4. **Pengguna (*Users*):** Entitas yang memanfaatkan sistem, mencakup manusia, mesin otomasi, maupun komputer lain yang terhubung melalui jaringan.

---

### **1.4 Definisi Operasional: Kernel, Program Sistem, dan Middleware**

Dalam literatur ilmu komputer, tidak ada satu kalimat definisi tunggal universal yang disepakati untuk sistem operasi. Definisi pragmatis industri menyatakan bahwa OS adalah *"segala sesuatu yang dikirimkan oleh vendor ketika Anda memesan paket sistem operasi"*.

Namun, secara akademis dan teknis, pembedaan ketat diberlakukan:

> [!important] Taksonomi Perangkat Lunak Sistem
> - **Kernel:** Satu-satunya program yang **berjalan terus-menerus setiap saat (*the one program running at all times on the computer*)** sejak komputer dinyalakan hingga dimatikan. Kernel merupakan jantung dari sistem operasi yang mengelola memori, menjadwalkan proses, dan menangani interupsi perangkat keras.
> - **Program Sistem (*System Programs*):** Program utilitas yang disertakan dalam bundel penginstalan sistem operasi namun **bukan bagian dari kernel** (misalnya: shell/terminal, pengelola berkas GUI, kompilator, utilitas format disk).
> - **Program Aplikasi (*Application Programs*):** Seluruh perangkat lunak yang dibangun oleh pihak ketiga dan tidak memiliki kaitan langsung dengan operasi dasar sistem operasi.
> - **Middleware:** Kerangka kerja perangkat lunak lapis perantara yang menyediakan pustaka layanan tambahan bagi pengembang aplikasi, seperti mesin basis data terintegrasi, kerangka grafis 3D (*OpenGL/DirectX*), dan antarmuka multimedia.

---

## **2. Organisasi dan Operasi Sistem Komputer Modern**

### **2.1 Arsitektur Bus Sistem Bersama dan Persaingan Siklus Memori**

Operasi sistem komputer kontemporer bertumpu pada interkoneksi antara prosesor, memori, dan pengendali perangkat melalui jalur komunikasi bersama:

![[so-bab1-computer-system-organization-bus-02.png]]

> [!info] Dekonstruksi Organisasi Sistem Komputer
> - **Bus Sistem Bersama (*System Bus*):** Jalur komunikasi paralel berkecepatan tinggi yang menghubungkan satu atau lebih CPU serta sekumpulan pengontrol perangkat (*Device Controllers*) menuju memori utama (*Shared Memory*).
> - **Persaingan Siklus Memori (*Memory Cycle Contention*):** Karena CPU dan berbagai pengontrol perangkat (pengontrol disk, kartu grafis, USB controller) dapat mengeksekusi tugas secara bersamaan (*concurrent execution*), mereka saling bersaing memperebutkan siklus akses ke memori utama bersama. Pengendali memori (*memory controller*) bertugas melakukan sinkronisasi akses tersebut.

---

### **2.2 Konkurensi Eksekusi CPU dan Perangkat I/O: Pengontrol, Driver, dan Buffer**

Untuk mencegah CPU terhambat oleh lambatnya kecepatan mekanik atau optik perangkat I/O, arsitektur komputer modern menerapkan prinsip eksekusi konkuren:

> [!info] Komponen Kunci Operasi I/O
> 1. **Device Controller (Pengontrol Perangkat Perangkat Keras):** Rangkaian chip logika elektronik khusus yang bertanggung jawab mengendalikan tipe perangkat I/O tertentu (misal: *disk controller* untuk HDD/SSD, *USB controller* untuk keyboard/mouse).
> 2. **Local Buffer (Penyangga Lokal):** Memori penyimpanan sementara berukuran kecil di dalam *device controller*. Data dari perangkat fisik dikumpulkan terlebih dahulu di buffer lokal ini sebelum dipindahkan ke memori utama.
> 3. **Device Driver (Pengemudi Perangkat Perangkat Lunak):** Modul perangkat lunak khusus di dalam sistem operasi yang memahami register kendali dan protokol internal dari *device controller* tertentu, menyajikan antarmuka seragam bagi subsistem kernel lainnya.

Alur pemindahan data berlangsung sebagai berikut:
$$\text{Perangkat Fisik I/O} \longleftrightarrow \text{Local Buffer Controller} \longleftrightarrow \text{Memori Utama (RAM)}$$

CPU memulai operasi I/O dengan memuat register pada pengontrol perangkat. Pengontrol membaca muatan lokal dan memulai transfer data fisik. Setelah transfer tuntas, pengontrol memberi tahu CPU melalui sebuah **Interupsi (*Interrupt*)**.

---

### **2.3 Arsitektur Didorong Interupsi (Interrupt-Driven Architecture)**

> [!important] Prinsip Fundamental
> **Sistem Operasi modern bersifat didorong oleh interupsi (*An operating system is interrupt-driven*)**. Jika tidak ada proses yang dieksekusi dan tidak ada perangkat I/O yang meminta perhatian, CPU akan berada dalam kondisi diam (*idle*) menanti interupsi berikutnya.

#### **2.3.1 Taksonomi Interupsi: Hardware Interrupt vs Software Trap/Exception**

Interupsi adalah mekanisme perangkat keras yang memaksa CPU menghentikan aliran instruksi normalnya dan beralih mengeksekusi rutin penangan khusus:
1. **Hardware Interrupt:** Dibangkitkan oleh pengontrol perangkat keras melalui pengiriman sinyal listrik melintasi bus sistem menuju pin interupsi CPU (misal: penekanan tombol keyboard, tibanya paket data pada kartu jaringan LAN, atau selesainya pembacaan sektor disk).
2. **Software-Generated Interrupt (Trap / Exception):** Interupsi yang dibangkitkan oleh perangkat lunak dari dalam CPU itu sendiri, dipicu oleh dua kondisi:
   - **Galat Perangkat Lunak (*Error / Exception*):** Operasi pembagian dengan nol (*division by zero*), akses alamat memori tak sah (*segmentation fault*), atau percobaan mengeksekusi instruksi ilegal.
   - **Permintaan Layanan Sistem (*System Call*):** Instruksi khusus yang dipanggil secara sengaja oleh program pengguna untuk meminta kernel mengeksekusi operasi terlindungi (seperti membaca berkas disk).

#### **2.3.2 Vektor Interupsi (Interrupt Vector) dan Rutin Layanan (ISR)**

Ketika interupsi terjadi:
1. Perangkat keras CPU menghentikan eksekusi program pengguna dan menyimpan alamat instruksi berikutnya (*Program Counter / PC*) beserta status register ke dalam *stack* sistem (*preserving CPU state*).
2. CPU melompat ke alamat **Interrupt Service Routine (ISR)** yang bersangkutan.
3. Untuk mempercepat proses percabangan, sistem operasi modern menggunakan tabel larik penunjuk yang disebut **Vektor Interupsi (*Interrupt Vector*)**:

$$\text{Interrupt Vector Table} = [\text{Alamat ISR}_0, \text{Alamat ISR}_1, \dots, \text{Alamat ISR}_k, \dots, \text{Alamat ISR}_{N-1}]$$

Rincian variabel dan interpretasi:
- $\text{Alamat ISR}_k$: Alamat memori awal dari rutin penanganan interupsi untuk nomor sinyal interupsi $k$.
- Vektor interupsi disimpan pada lokasi memori tingkat rendah yang telah ditentukan (biasanya beberapa kilobita pertama RAM) agar dapat diakses seketika oleh perangkat keras CPU tanpa kalkulasi rumit.

#### **2.3.3 Garis Waktu Interupsi dan Siklus Lengkap I/O 7-Langkah**

Dinamika eksekusi konkuren antara CPU dan perangkat I/O dipetakan pada diagram garis waktu (*timeline*):

![[so-bab1-interrupt-timeline-cpu-io-03.png]]

> [!info] Analisis Garis Waktu Interupsi
> - Garis horizontal atas merepresentasikan status CPU (program pengguna vs pemrosesan interupsi I/O).
> - Garis horizontal bawah merepresentasikan status perangkat I/O (menganggur / *idle* vs mentransfer data).
> - Ketika program pengguna mengajukan permintaan I/O (*I/O request*), perangkat mulai mentransfer data. CPU dapat melanjutkan program pengguna lain. Ketika transfer perangkat selesai (*transfer done*), pengontrol menyinyalkan interupsi (*interrupt signaled*). CPU menunda tugas pengguna dan menangani interupsi (*interrupt handled*), lalu kembali melanjutkan program pengguna.

Siklus lengkap interaksi I/O berbasis interupsi dijabarkan ke dalam tujuh langkah sekuensial:

![[so-bab1-interrupt-driven-io-cycle-04.png]]

> [!info] Dekonstruksi Siklus I/O Berbasis Interupsi 7-Langkah
> 1. **Langkah 1:** Driver perangkat (*device driver*) menginisiasi permintaan operasi I/O atas instruksi proses pengguna.
> 2. **Langkah 2:** Driver menulis perintah ke register pengendali I/O (*I/O controller*).
> 3. **Langkah 3:** Pengontrol perangkat memulai transfer data fisik secara mandiri sementara CPU bebas mengeksekusi instruksi lain.
> 4. **Langkah 4:** Ketika masukan siap, keluaran selesai, atau terjadi galat, pengontrol membangkitkan sinyal interupsi perangkat keras ke CPU.
> 5. **Langkah 5:** CPU menerima interupsi, menyimpan status konteks program yang sedang berjalan, dan memindahkan kendali ke *Interrupt Handler*.
> 6. **Langkah 6:** *Interrupt Handler* memproses data di buffer lokal pengontrol, membersihkan status interupsi, dan mengeksekusi instruksi pengembalian (*return from interrupt*).
> 7. **Langkah 7:** CPU memulihkan status konteks yang tersimpan dan melanjutkan eksekusi tugas pengguna yang sempat disela.

#### **2.3.4 Metode Penanganan Interupsi: Polling vs Vectored System**

Sistem operasi mengidentifikasi sumber interupsi melalui dua pendekatan:
- **Polling:** CPU mengeksekusi loop penelusuran berurutan untuk memeriksa bendera status (*status register*) setiap pengontrol perangkat satu demi satu guna menemukan perangkat mana yang membangkitkan interupsi. Bersifat sederhana namun lambat pada sistem dengan banyak perangkat.
- **Vectored Interrupt System:** Pengendali perangkat keras (*Advanced Programmable Interrupt Controller / APIC*) mengirimkan pengenal nomor interupsi unik (*interrupt vector number*) langsung ke bus data CPU, memungkinkan CPU melompat seketika ke alamat penangan yang tepat tanpa pencarian.

---

### **2.4 Struktur I/O: Sinkron (Synchronous) vs Asinkron (Asynchronous)**

Berdasarkan relasi kendali eksekusi setelah operasi I/O dimulai, arsitektur I/O dibedakan menjadi:

#### **A. I/O Sinkron (Synchronous I/O)**
- Setelah I/O dimulai, kendali **hanya dikembalikan ke program pengguna setelah operasi I/O selesai sepenuhnya**.
- CPU dipaksa menganggur (*idled*) menggunakan instruksi `wait` atau tertahan dalam loop tunggu (*wait loop*) hingga interupsi berikutnya tiba.
- Paling banyak hanya ada satu permintaan I/O yang dapat diproses dalam satu waktu (*no simultaneous I/O processing*).

#### **B. I/O Asinkron (Asynchronous I/O)**
- Setelah I/O dimulai, kendali **langsung dikembalikan ke program pengguna tanpa menunggu operasi I/O selesai**.
- Pengguna dapat mengajukan banyak permintaan I/O secara simultan.
- Sistem operasi memelihara **Tabel Status Perangkat (*Device-Status Table*)**:
  - Berisi entri untuk setiap perangkat I/O yang mencatat tipe perangkat, alamat perangkat keras, status operasi (*busy, idle, error*), dan antrean penunjuk permintaan I/O yang tertunda.

---

## **3. Struktur dan Hierarki Perangkat Penyimpanan**

### **3.1 Memori Utama (Main Memory / RAM) dan Memori Sekunder (HDD & NVM)**

Unit dasar penyimpanan komputasi adalah **Bit** (nilai biner 0 atau 1) dan **Byte** (kumpulan 8 bit, unit terkecil pemindahan data yang memiliki alamat fisik independen di sebagian besar arsitektur).

Media penyimpanan komputer diklasifikasikan ke dalam:
1. **Memori Utama (*Main Memory / RAM*):**
   - Satu-satunya media penyimpanan berkapasitas besar yang dapat **diakses langsung oleh CPU (*directly accessed by CPU*)**.
   - Berupa *Dynamic Random-Access Memory (DRAM)*.
   - Bersifat **Volatil (*Volatile*)**: seluruh data yang tersimpan akan lenyap seketika saat suplai daya listrik terputus.
2. **Penyimpanan Sekunder (*Secondary Storage*):**
   - Perluasan dari memori utama yang menyediakan kapasitas penyimpanan sangat besar dan bersifat **Non-Volatil (*Nonvolatile*)**: data tetap bertahan utuh meskipun komputer dimatikan.
   - **Hard Disk Drives (HDD):** Piringan magnetik kaku dari logam atau kaca yang dilapisi material perekam magnetik. Permukaan disk dibagi secara logis ke dalam lintasan melingkar konsentris (**Tracks**), yang disubdivisi lebih lanjut menjadi sektor-sektor kecil (**Sectors**). Pengontrol disk mengatur interaksi fisik pembacaan head elektromagnetik.
   - **Non-Volatile Memory (NVM / SSD & Flash):** Media solid-state berbasis gerbang floating semikonduktor tanpa bagian mekanik bergerak. Jauh lebih cepat dan tahan guncangan dibandingkan HDD mekanik.

---

### **3.2 Notasi dan Skala Satuan Kapasitas Penyimpanan Digital**

Satuan penyimpanan komputasi dan throughput manipulasi data didefinisikan secara matematis berbasis kelipatan biner bita ($2^{10} = 1024$):

$$\text{Kilobyte (KB)} = 1.024\text{ bytes} = 2^{10}\text{ bytes}$$
$$\text{Megabyte (MB)} = 1.024^2\text{ bytes} = 2^{20}\text{ bytes} = 1.048.576\text{ bytes}$$
$$\text{Gigabyte (GB)} = 1.024^3\text{ bytes} = 2^{30}\text{ bytes} = 1.073.741.824\text{ bytes}$$
$$\text{Terabyte (TB)} = 1.024^4\text{ bytes} = 2^{40}\text{ bytes} \approx 1{,}099 \times 10^{12}\text{ bytes}$$
$$\text{Petabyte (PB)} = 1.024^5\text{ bytes} = 2^{50}\text{ bytes} \approx 1{,}125 \times 10^{15}\text{ bytes}$$

> [!warning] Distingsi Notasi Industri vs Jaringan
> - Pabrikan perangkat keras penyimpanan sering membulatkan angka ini ke basis desimal: $1\text{ MB} = 10^6\text{ bytes}$ dan $1\text{ GB} = 10^9\text{ bytes}$.
> - Pengukuran throughput jaringan telekomunikasi merupakan pengecualian mutlak: **selalu dinyatakan dalam satuan bit per detik (*bps*)**, karena jaringan mentransfer data bit demi bit melintasi media fisik.

---

### **3.3 Piramida Hierarki Perangkat Penyimpanan**

Seluruh media penyimpanan komputer disusun ke dalam sebuah hierarki piramidal berdasarkan trade-off antara **kecepatan akses (*access speed*)**, **biaya per bit (*cost per bit*)**, dan **volatilitas (*volatility*)**:

![[so-bab1-storage-device-hierarchy-pyramid-05.png]]

> [!important] Dekonstruksi Piramida Hierarki Penyimpanan
> - **Puncak Piramida (Terkecil, Tercepat, Termahal, Volatil):**
>   - **Registers:** Berada di dalam inti CPU, waktu akses sub-nanodetik ($< 1\text{ ns}$).
>   - **Cache (L1, L2, L3):** Memori SRAM terpadu on-chip, waktu akses $0{,}5 - 25\text{ ns}$.
>   - **Main Memory (DRAM):** Memori kerja utama, waktu akses $80 - 250\text{ ns}$.
>   *(Ketiga tingkatan teratas ini membentuk Primary Storage yang bersifat volatil).*
> - **Tingkat Menengah (Non-Volatil, Kapasitas Besar, Menengah):**
>   - **Nonvolatile Memory (NVM / SSD):** Flash memory, waktu akses $25 - 50\ \mu\text{s}$.
>   - **Hard-Disk Drives (HDD):** Piringan magnetik mekanik, waktu akses $5\text{ ms} = 5.000.000\text{ ns}$.
>   *(Membentuk Secondary Storage yang bersifat persisten).*
> - **Dasar Piramida (Terbesar, Terlambat, Termurah, Non-Volatil):**
>   - **Optical Disks (CD/DVD/Blu-ray):** Media baca laser optik.
>   - **Magnetic Tapes:** Pita magnetik penyimpanan arsip (*Tertiary Storage*).

---

### **3.4 Karakteristik Komparatif 5 Tingkat Media Penyimpanan**

Tabel analitis berikut merangkum metrik teknis komparatif lima tingkatan penyimpanan teratas:

![[so-bab1-storage-types-characteristics-table-14.png]]

| Tingkat (*Level*) | 1 | 2 | 3 | 4 | 5 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Nama Media** | **Registers** | **Cache** | **Main Memory** | **Solid-State Disk** | **Magnetic Disk** |
| **Ukuran Tipikal** | $< 1\text{ KB}$ | $< 16\text{ MB}$ | $< 64\text{ GB}$ | $< 1\text{ TB}$ | $< 10\text{ TB}$ |
| **Teknologi Implementasi** | Custom CMOS multi-port | On-chip / Off-chip CMOS SRAM | CMOS DRAM | Flash memory | Piringan magnetik |
| **Waktu Akses (*Access Time*)** | $0{,}25 - 0{,}5\text{ ns}$ | $0{,}5 - 25\text{ ns}$ | $80 - 250\text{ ns}$ | $25.000 - 50.000\text{ ns}$ | $5.000.000\text{ ns}$ |
| **Lebar Pita (*Bandwidth*)** | $20.000 - 100.000\text{ MB/s}$ | $5.000 - 10.000\text{ MB/s}$ | $1.000 - 5.000\text{ MB/s}$ | $500\text{ MB/s}$ | $20 - 150\text{ MB/s}$ |
| **Dikelola Oleh (*Managed By*)** | Kompilator (*Compiler*) | Perangkat keras (*Hardware*) | Sistem Operasi (*OS*) | Sistem Operasi (*OS*) | Sistem Operasi (*OS*) |
| **Didukung Oleh (*Backed By*)** | Cache | Memori utama | Disk penyimpanan | Disk / Tape | Tape arsip |

Perpindahan data antartingkat hierarki dapat berlangsung secara **eksplisit** (diatur oleh instruksi penulisan berkas OS) atau **implisit** (diatur otomatis oleh logika sirkuit cache perangkat keras).

---

### **3.5 Prinsip Caching, Migrasi Data dari Disk ke Register, dan Cache Coherency**

> [!info] Definisi Caching
> **Caching** adalah teknik arsitektural menyalin informasi yang sedang aktif digunakan dari sistem penyimpanan yang lebih lambat ke media penyimpanan yang lebih cepat (*cache*) secara sementara.

Alur pencarian data:
1. Ketika CPU membutuhkan suatu data, memori tembolok (*cache*) diperiksa terlebih dahulu.
2. Jika data ditemukan (**Cache Hit**), informasi dibaca langsung dari cache dengan latensi minimal.
3. Jika data tidak ditemukan (**Cache Miss**), data disalin dari penyimpanan yang lebih lambat ke cache, lalu diserahkan ke CPU.

#### **A. Migrasi Data dari Disk ke Register**

Ketika suatu variabel $A$ dimanipulasi oleh instruksi program, salinan nilai $A$ bermigrasi melintasi beberapa tingkatan hierarki penyimpanan:

![[so-bab1-data-migration-disk-to-register-15.png]]

$$\text{Magnetic Disk} \xrightarrow{\ A\ } \text{Main Memory} \xrightarrow{\ A\ } \text{Cache} \xrightarrow{\ A\ } \text{Hardware Register}$$

#### **B. Masalah Konsistensi Tembolok (Cache Coherency)**

Pada sistem komputasi multiprosesor (*multiprocessor system*), setiap inti CPU memiliki cache privatnya masing-masing:
- Jika CPU 1 memodifikasi nilai variabel $A$ di cache lokalnya, salinan $A$ di memori utama dan di cache milik CPU 2 menjadi basi (*stale/outdated*).
- Perangkat keras dan sistem operasi wajib mengimplementasikan protokol **Cache Coherency** (seperti *MESI protocol / bus snooping*) untuk menjamin bahwa seluruh CPU senantiasa membaca nilai mutakhir dari variabel bersama.
- Pada sistem terdistribusi (*distributed systems*), konsistensi data menjadi jauh lebih kompleks karena salinan data tersebar melintasi jaringan independen.

---

## **4. Arsitektur Komputer Modern dan Direct Memory Access (DMA)**

### **4.1 Model Arsitektur Mesin Von Neumann**

Struktur operasional komputer modern mengadopsi model arsitektur Von Neumann:

![[so-bab1-von-neumann-architecture-dma-06.png]]

> [!info] Dekonstruksi Alur Eksekusi Von Neumann
> - **Siklus Eksekusi Instruksi (*Instruction Execution Cycle*):** CPU mengambil (*fetch*) instruksi dari memori utama ke register instruksi internal, mendekode instruksi, dan mengeksekusinya terhadap data.
> - **Aliran Data (*Data Movement*):** Data berpindah bolak-balik antara memori dan register CPU melalui cache.
> - **Interaksi Perangkat I/O:** Perangkat membangkitkan interupsi untuk meminta perhatian CPU, sementara CPU mengirimkan instruksi I/O request.

---

### **4.2 Struktur Akses Memori Langsung (Direct Memory Access / DMA)**

Untuk perangkat I/O berkecepatan tinggi yang mampu mentransmisikan data mendekati kecepatan bus memori (seperti pengontrol disk NVMe, kartu jaringan 10Gbps Ethernet, dan pengontrol kartu grafis), penggunaan interupsi berbasis byte konvensional akan melumpuhkan CPU (*interrupt overhead saturation*).

Solusinya adalah implementasi **Direct Memory Access (DMA)**:

> [!important] Prinsip Kerja DMA
> 1. CPU mengonfigurasi pengontrol DMA dengan menetapkan pointer alamat memori sumber/tujuan dan jumlah byte yang akan ditransfer.
> 2. Pengontrol DMA mengambil alih bus memori dan **mentransfer seluruh blok data secara langsung antara buffer perangkat dan memori utama tanpa keterlibatan CPU (*without CPU intervention*)**.
> 3. Pengontrol DMA hanya membangkitkan **satu kali interupsi per blok data (*only one interrupt per block*)**, bukan satu interupsi per byte!
> 4. Sementara transfer DMA berlangsung, CPU bebas mengeksekusi instruksi komputasi lainnya, melipatgandakan throughput sistem secara masif.

---

## **5. Arsitektur Sistem Komputer Multilateral**

### **5.1 Sistem Prosesor Tunggal vs Multiprocessor (Parallel Systems)**

Berdasarkan jumlah prosesor tujuan umum (*general-purpose CPUs*), sistem komputer diklasifikasikan menjadi:
1. **Sistem Prosesor Tunggal (*Single-Processor System*):** Memiliki satu CPU utama yang mengeksekusi rangkaian instruksi umum, meskipun dapat memuat prosesor khusus tambahan (seperti mikrokontroler keyboard atau pengontrol disk).
2. **Sistem Multiprocessor (*Multiprocessor Systems / Parallel / Tightly-Coupled Systems*):** Memiliki dua atau lebih prosesor yang berbagi bus komputer, jam detak (*clock*), memori utama, dan perangkat periferal.

Tiga keuntungan utama sistem multiprocessor:
1. **Peningkatan Throughput (*Increased Throughput*):** Menyelesaikan lebih banyak pekerjaan dalam satuan waktu yang lebih singkat. Meskipun penambahan $N$ prosesor tidak menghasilkan percepatan murni $N\times$ akibat overhead sinkronisasi dan persaingan sumber daya bersama.
2. **Keekonomisan Skala (*Economy of Scale*):** Sistem multiprosesor lebih murah dibandingkan membangun sistem komputer terpisah dalam jumlah yang setara karena mereka berbagi papan sirkuit, catu daya, dan media penyimpanan bersama.
3. **Peningkatan Keandalan (*Increased Reliability*):** Kegagalan satu prosesor tidak melumpuhkan seluruh sistem, melainkan hanya memperlambat kinerjanya. Kemampuan bertahan ini dikenal sebagai **Graceful Degradation** atau **Toleransi Kesalahan (*Fault Tolerance*)**.

---

### **5.2 Tipologi Multiprocessing: Asymmetric (AMP) vs Symmetric (SMP)**

![[so-bab1-symmetric-multiprocessing-smp-07.png]]

> [!info] Komparasi Dua Arsitektur Multiprocessing
> 1. **Asymmetric Multiprocessing (AMP / Master-Slave):**
>    - Setiap prosesor diberikan tugas spesifik yang telah ditentukan sebelumnya.
>    - Satu prosesor bertindak sebagai **Master** yang menjalankan sistem operasi dan menjadwalkan tugas kepada prosesor-prosesor lain (**Slaves**).
> 2. **Symmetric Multiprocessing (SMP):**
>    - Model paling dominan dalam komputasi modern.
>    - Seluruh prosesor berkedudukan setara (**Peers**); setiap prosesor menjalankan salinan kernel sistem operasi dan mengeksekusi semua tugas secara mandiri.
>    - Seluruh prosesor berbagi memori utama (*Main Memory*) secara seragam melalui bus bersama.

---

### **5.3 Arsitektur Multi-Inti (Multi-Core / Dual-Core Design)**

Dalam perkembangan teknologi semikonduktor, integrasi beberapa inti komputasi pada satu keping silikon tunggal (**Multi-Core Chip**) menggantikan arsitektur multi-chip terpisah:

![[so-bab1-dual-core-multicore-design-08.png]]

> [!info] Dekonstruksi Desain Multi-Inti (Dual-Core)
> - **Satu Keping Silikon (*Processor 0*):** Memuat dua inti CPU independen: **CPU core 0** dan **CPU core 1**.
> - **Struktur Cache Berlapis:**
>   - Setiap inti CPU memiliki register dan **L1 Cache privat** berkecepatan paling tinggi.
>   - Kedua inti berbagi **L2 Cache terpadu on-chip**, yang memangkas latensi komunikasi antar-inti secara drastis dibandingkan berkomunikasi melintasi bus eksternal.
> - Seluruh chip terhubung ke memori utama bersama (*Main Memory*). Desain ini jauh lebih hemat daya dan menghasilkan throughput termal yang superior.

---

### **5.4 Sistem Akses Memori Tak Seragam (Non-Uniform Memory Access / NUMA)**

Ketika jumlah prosesor dalam sistem SMP berskala besar bertambah melebihi batas kapasitas bus bersama, terjadi kemacetan (*bus contention*). Solusi untuk skala masif adalah arsitektur **NUMA**:

![[so-bab1-numa-multiprocessor-architecture-09.png]]

> [!important] Karakteristik Arsitektur NUMA
> - Setiap CPU dikelompokkan bersama modul memori fisiknya sendiri (**Local Memory**).
> - Seluruh node prosesor-memori saling terhubung melalui jaringan interkoneksi berkecepatan tinggi (*system interconnect*).
> - **Akses Tak Seragam:** CPU dapat mengakses memori lokalnya sendiri dengan sangat cepat (*low latency*). Sebaliknya, ketika CPU harus mengakses memori milik node lain (**Remote Memory**), waktu akses menjadi lebih lambat karena harus melintasi interkoneksi.
> - Sistem operasi NUMA modern (seperti Linux dan Windows Server) wajib memiliki penjadwal yang sadar-topologi (*NUMA-aware scheduler*) untuk menempatkan thread proses pada CPU yang sama dengan lokasi alokasi memori datanya.

---

### **5.5 Sistem Terkluster (Clustered Systems) dan Jaringan Area Penyimpanan (SAN)**

Berbeda dari sistem multiprosesor yang terpasang pada satu chassis fisik, **Sistem Terkluster (*Clustered Systems*)** menggabungkan dua atau lebih sistem komputer independen yang bekerja sama melintasi jaringan area lokal:

![[so-bab1-clustered-systems-san-10.png]]

> [!info] Dekonstruksi Sistem Terkluster
> - Kumpulan komputer mandiri saling terhubung melalui interkoneksi jaringan (*cluster interconnect*) dan berbagi penyimpanan bersama melalui **Storage-Area Network (SAN)**.
> - **Penyediaan Ketersediaan Tinggi (*High-Availability / HA*):** Menjamin layanan tetap berjalan tanpa henti meskipun salah satu node komputer mengalami kerusakan fisik total:
>   - **Asymmetric Clustering:** Satu mesin menjalankan aplikasi aktif, sementara mesin lain berada dalam status siaga panas (**Hot-Standby Mode**) memantau server aktif. Jika server aktif runtuh, server standby seketika mengambil alih peran.
>   - **Symmetric Clustering:** Semua node menjalankan aplikasi secara aktif dan saling memantau satu sama lain, memaksimalkan efisiensi perangkat keras.
> - **Komputasi Berkinerja Tinggi (*High-Performance Computing / HPC*):** Aplikasi dibagi ke dalam komputasi paralel melintasi ratusan node kluster.
> - **Distributed Lock Manager (DLM):** Sistem kunci terdistribusi yang wajib diimplementasikan untuk mencegah konflik penulisan simultan saat beberapa komputer mengakses data yang sama pada SAN.

---

### **5.6 Anatomi Perangkat Keras Motherboard PC Modern**

Seluruh konsep organisasi komputasi terwujud secara fisik pada papan induk komputer (*motherboard*):

![[so-bab1-pc-motherboard-hardware-annotated-11.png]]

> [!info] Komponen Kunci Motherboard PC
> - **Processor Socket:** Tempat terpasangnya CPU modern yang memuat banyak inti (*multi-core*). Motherboard tingkat lanjut mendukung lebih dari satu soket prosesor, membentuk topologi NUMA fisik.
> - **DRAM Slots:** Slot memori utama berkecepatan tinggi yang terhubung langsung ke pengendali memori prosesor.
> - **PCIe Bus Slots:** Antarmuka ekspansi berkecepatan tinggi untuk menghubungkan pengendali perangkat khusus (GPU, NVMe host controller, NIC 10GbE).
> - **Konektor I/O & Daya:** Menghubungkan jalur periferal eksternal (USB, audio, display, Ethernet) ke bus sistem.

---

## **6. Operasi Sistem Operasi dan Perlindungan Mode Ganda**

### **6.1 Inisialisasi Sistem: Program Bootstrap dan Pemuatan Kernel**

Ketika komputer dinyalakan atau di-reboot (*power-on / reset*):
1. CPU mengeksekusi kode awal yang tersimpan pada memori non-volatil ROM atau EEPROM (dikenal sebagai firmware **BIOS** atau **UEFI**).
2. Kode ini menjalankan **Program Bootstrap**:
   - Melakukan diagnosis perangkat keras (*Power-On Self-Test / POST*).
   - Menginisialisasi register CPU, pengontrol perangkat, dan memori.
   - Menemukan lokasi citra kernel sistem operasi pada media penyimpanan sekunder dan memuatnya ke dalam memori utama (RAM).
3. Kernel mulai dieksekusi dan menginisialisasi subsistem internalnya.
4. Kernel meluncurkan proses sistem latar belakang perdana yang disebut **System Daemons** (layanan sistem yang berjalan di luar kernel, seperti `systemd` pada Linux atau `services.exe` pada Windows).
5. Sistem menyelesaikan proses booting dan beralih menanti interupsi peristiwa (*waiting for events*).

---

### **6.2 Operasi Mode Ganda (Dual-Mode Operation: User vs Kernel Mode)**

Untuk mencegah program pengguna yang keliru (*buggy*) atau berbahaya (*malicious*) merusak sistem operasi atau mengganggu proses milik pengguna lain, perangkat keras CPU modern menyediakan dukungan fisik bagi **Operasi Mode Ganda (*Dual-Mode Operation*)**:

> [!important] Dua Mode Operasi Fundamental
> 1. **Mode Pengguna (*User Mode*):** Mode eksekusi terbatas di mana program aplikasi berjalan. Program pengguna tidak memiliki akses langsung ke perangkat keras fisik atau instruksi sistem tertentu.
> 2. **Mode Kernel (*Kernel Mode / Supervisor Mode / System Mode / Privileged Mode*):** Mode eksekusi dengan hak istimewa penuh di mana kernel sistem operasi berjalan. Memiliki akses bebas ke seluruh ruang memori dan instruksi perangkat keras mesin.

Perangkat keras menyediakan satu bit register khusus yang disebut **Mode Bit**:
- `Mode Bit = 1` $\implies$ Sistem beroperasi dalam **User Mode**.
- `Mode Bit = 0` $\implies$ Sistem beroperasi dalam **Kernel Mode**.

Instruksi mesin yang berpotensi membahayakan sistem diklasifikasikan sebagai **Instruksi Istimewa (*Privileged Instructions*)**:
- Contoh instruksi istimewa: instruksi I/O langsung, memodifikasi timer perangkat keras, mengosongkan tabel vektor interupsi, mengubah mode bit, dan menonaktifkan interupsi.
- Instruksi istimewa **hanya dapat dieksekusi dalam Kernel Mode**. Jika sebuah proses pengguna mencoba mengeksekusi instruksi istimewa dalam User Mode, perangkat keras CPU menolak instruksi tersebut dan membangkitkan trap/exception fatal, memicu OS menghentikan program tersebut (*crash/terminate*).

---

### **6.3 Mekanisme Transisi Mode melalui Pemanggilan Sistem (System Call)**

Ketika program aplikasi pengguna membutuhkan layanan terlindungi dari sistem operasi (misalnya membuka berkas, mengalokasikan memori, atau mengirim paket jaringan), program harus melakukan **Pemanggilan Sistem (*System Call*)**:

![[so-bab1-user-kernel-mode-transition-13.png]]

> [!info] Dekonstruksi Siklus Transisi Mode Melalui System Call
> 1. **User Mode (Mode Bit = 1):** Proses pengguna sedang berjalan normal mengeksekusi kode komputasi aplikasinya.
> 2. **Pemicuan System Call:** Aplikasi memanggil fungsi system call (misal: `read()`). Pustaka sistem mengeksekusi instruksi trap perangkat lunak khusus.
> 3. **Transisi Perangkat Keras ke Kernel (Mode Bit $\to$ 0):** Perangkat keras CPU mendeteksi instruksi trap, mengubah **Mode Bit menjadi 0**, menyimpan status eksekusi pengguna, dan mengalihkan penunjuk instruksi ke tabel layanan system call kernel.
> 4. **Eksekusi di Kernel Mode (Mode Bit = 0):** Kernel memverifikasi parameter pemanggilan, mengeksekusi operasi I/O atau manipulasi berkas yang diminta menggunakan instruksi istimewa, dan meletakkan hasil eksekusi ke register status.
> 5. **Pengembalian ke User Mode (Mode Bit $\to$ 1):** Kernel mengeksekusi instruksi kembali khusus (*return from system call*). Perangkat keras secara otomatis **mengembalikan Mode Bit menjadi 1**, memulihkan konteks proses pengguna, dan mengembalikan kendali ke aplikasi.

---

### **6.4 Pewaktu Perangkat Keras (Hardware Timer) Pencegah Monopoli CPU**

Sistem operasi harus menjamin bahwa kendali CPU selalu dapat direbut kembali dari proses pengguna yang mengalami loop tak terbatas (*infinite loop*) atau menolak melepas CPU:

> [!info] Mekanisme Hardware Timer
> - Sistem operasi mengatur **Pewaktu Perangkat Keras (*Hardware Timer*)** sebelum menyerahkan CPU kepada proses pengguna.
> - Pengaturan timer dilakukan menggunakan **instruksi istimewa** dalam mode kernel.
> - Timer memiliki pencacah (*counter*) yang nilainya didekremen secara otomatis oleh detak jam fisik (*physical clock*).
> - Ketika nilai counter mencapai nol ($0$), perangkat keras timer membangkitkan sebuah **interupsi timer (*timer interrupt*)**.
> - Interupsi ini seketika menghentikan proses pengguna yang sedang berjalan, mengalihkan mode kembali ke kernel mode (`mode bit = 0`), dan memberi kesempatan kepada penjadwal OS (*CPU scheduler*) untuk menghentikan proses yang melampaui batas waktu atau mengalihkan giliran CPU ke proses lain.

---

## **7. Multiprogramming dan Multitasking (Time-Sharing)**

### **7.1 Paradigma Multiprogramming pada Sistem Batch**

Pada masa awal komputasi pengguna tunggal (*single-user batch*), ketika suatu program harus menunggu penyelesaian operasi I/O dari pembaca kartu atau pita magnetik yang lambat, CPU dibiarkan menganggur tanpa melakukan pekerjaan apa pun.

Untuk mengatasi inefisiensi masif ini, dikembangkan teknik **Multiprogramming**:

> [!important] Esensi Multiprogramming
> - Sistem operasi memuat sekumpulan pekerjaan (*jobs: code and data*) sekaligus ke dalam memori utama.
> - OS memilih satu pekerjaan untuk dieksekusi oleh CPU melalui mekanisme **Penjadwalan Pekerjaan (*Job Scheduling*)**.
> - Ketika pekerjaan yang sedang aktif harus menunggu peristiwa I/O, sistem operasi **seketika mengalihkan CPU untuk mengeksekusi pekerjaan lain** yang telah siap di memori.
> - Begitu pekerjaan kedua menunggu I/O, CPU dialihkan ke pekerjaan ketiga, dan seterusnya.
> - Hasilnya: CPU senantiasa sibuk bekerja, melipatgandakan utilisasi perangkat keras secara drastis.

---

### **7.2 Paradigma Multitasking (Time-Sharing) Komputasi Interaktif**

**Multitasking (*Time-Sharing*)** adalah ekstensi logis modern dari multiprogramming yang mentransformasi komputer batch menjadi sistem komputasi interaktif:
- CPU mengalihkan eksekusi di antara berbagai pekerjaan dengan frekuensi yang teramat tinggi (*frequent context switching*), sehingga setiap pengguna merasakan ilusi bahwa seluruh program berjalan secara bersamaan (*concurrently*).
- **Waktu Respons Interaktif (*Interactive Response Time*):** Dirancang agar waktu respons sistem terhadap masukan pengguna berada di bawah **1 detik ($< 1\text{ s}$)**.
- **Proses (*Process*):** Setiap program yang dimuat dan dieksekusi di memori disebut proses.
- Jika banyak proses siap dieksekusi secara simultan, OS mengeksekusi algoritma **Penjadwalan CPU (*CPU Scheduling*)**.
- Jika ukuran total proses melampaui kapasitas memori fisik, sistem menerapkan mekanisme **Swapping** (memindahkan proses sementara ke disk) dan **Memori Virtual (*Virtual Memory*)** yang memungkinkan pengeksekusian proses yang hanya sebagian kecilnya dimuat di memori fisik.

---

### **7.3 Tata Letak Memori Sistem Multiprogramming**

Memori utama pada sistem multiprogramming dibagi secara logis ke dalam beberapa partisi ruang alamat:

![[so-bab1-multiprogramming-memory-layout-12.png]]

> [!info] Dekonstruksi Tata Letak Memori
> - **Ruang Alamat Terbawah ($0$):** Dialokasikan khusus untuk memuat kode kernel sistem operasi bersama tabel vektor interupsinya.
> - **Ruang Alamat Pengguna ($1 \dots \text{Max}$):** Dibagi menjadi partisi-partisi independen yang memuat ruang alamat terlindungi dari berbagai proses pengguna yang sedang aktif (**Process 1, Process 2, Process 3, Process 4**). Perangkat keras unit manajemen memori (*MMU*) menjaga agar suatu proses tidak dapat membaca atau menimpa partisi proses lain.

---

## **8. Subsistem Manajemen Sumber Daya Sistem Operasi**

Sistem operasi mengemban tanggung jawab manajemen terhadap lima subsistem sumber daya utama:

### **8.1 Manajemen Proses (Process Management)**
- **Distingsi Konseptual:** Program adalah **entitas pasif** (*passive entity*, berkas biner statis yang tersimpan di disk); sedangkan Proses adalah **entitas aktif** (*active entity*, program yang sedang dieksekusi dengan *Program Counter*, register, dan alokasi memori).
- Proses tunggal-thread (*single-threaded*) memiliki satu Program Counter; proses multi-thread (*multi-threaded*) memiliki satu Program Counter untuk setiap thread eksekusi.
- **Lima Aktivitas Utama OS:**
  1. Membuat (*creating*) dan menghapus (*deleting*) proses pengguna maupun proses sistem.
  2. Menangguhkan (*suspending*) dan melanjutkan kembali (*resuming*) eksekusi proses.
  3. Menyediakan mekanisme sinkronisasi proses (*process synchronization*).
  4. Menyediakan mekanisme komunikasi antar-proses (*interprocess communication / IPC*).
  5. Menyediakan mekanisme penanganan kondisi kebuntuan (*deadlock handling*).

### **8.2 Manajemen Memori Utama (Memory Management)**
- Agar instruksi dapat dieksekusi oleh CPU, seluruh (atau sebagian) kode dan data instruksi wajib berada di dalam memori fisik.
- **Tiga Aktivitas Utama OS:**
  1. Melacak bagian memori mana yang sedang aktif digunakan dan oleh proses mana.
  2. Memutuskan proses-proses dan data mana yang harus dimuat (*swapped in*) atau dikeluarkan (*swapped out*) saat ruang memori terbatas.
  3. Mengalokasikan (*allocating*) dan membebaskan (*deallocating*) ruang alamat memori secara dinamis sesuai kebutuhan proses.

### **8.3 Manajemen Sistem Berkas (File-System Management)**
- OS mengabstraksikan properti fisik beragam media penyimpanan (disk magnetik, SSD, pita optik) menjadi satu unit penyimpanan logis seragam yang disebut **Berkas (*File*)**.
- Berkas diorganisasikan ke dalam struktur direktori hierarkis dengan kendali hak akses (*access control*).
- **Aktivitas OS:** Pembuatan/penghapusan berkas dan direktori, penyediaan primitif manipulasi berkas (baca, tulis, cari), pemetaan berkas logis ke blok-blok fisik penyimpanan sekunder, serta pencadangan berkas ke media non-volatil stabil.

### **8.4 Manajemen Penyimpanan Massal (Mass-Storage Management)**
- Mengelola subsistem disk penyimpanan sekunder (HDD/SSD) dan tersier (pita magnetik):
- Kecepatan keseluruhan operasi komputer sangat bergantung pada efisiensi subsistem disk dan algoritmanya.
- **Aktivitas OS:** Pemasangan dan pelepasan sistem berkas (*mounting & unmounting*), manajemen ruang kosong disk (*free-space management*), alokasi ruang penyimpanan (*storage allocation*), penjadwalan antrean pembacaan disk (*disk scheduling*), pemartisian (*partitioning*), dan proteksi data.

### **8.5 Subsistem I/O: Buffering, Caching, dan Spooling**
- Subsistem I/O bertugas menyembunyikan kekhususan teknis perangkat keras dari pengguna melalui antarmuka seragam.
- **Tiga Teknik Manajemen Memori I/O:**
  1. **Buffering:** Menyimpan data sementara di memori saat data sedang ditransfer antardua perangkat yang memiliki kecepatan atau ukuran blok transfer berbeda.
  2. **Caching:** Menyimpan salinan data I/O pada memori berkecepatan tinggi untuk mendongkrak performa akses ulang.
  3. **Spooling (*Simultaneous Peripheral Operations On-Line*):** Menumpuk keluaran pekerjaan komputasi ke dalam ruang antrean disk terlebih dahulu sebelum diteruskan ke perangkat lambat yang tidak dapat melayani data terinterleave (seperti mesin printer fisik).

---

## **9. Proteksi, Keamanan, dan Teknologi Virtualisasi**

### **9.1 Proteksi Internal vs Keamanan Eksternal**

Meskipun sering disamakan, terdapat distingsi formal antara proteksi dan keamanan:
- **Proteksi (*Protection*):** Mekanisme internal apa pun yang dirancang untuk **mengendalikan akses proses atau pengguna** ke sumber daya sistem yang didefinisikan oleh OS (CPU, memori, berkas, I/O).
- **Keamanan (*Security*):** Pertahanan menyeluruh sistem komputer terhadap **serangan internal dan eksternal** yang berniat jahat (mencakup: serangan penolakan layanan / *Denial-of-Service*, virus, worms, pencurian identitas, dan penyusupan ilegal).

Sistem operasi mengimplementasikan sistem identifikasi berbasis hak akses:
- **User ID (UID):** Angka pengenal unik per pengguna yang dikaitkan dengan seluruh proses dan berkas milik pengguna tersebut guna membatasi hak akses.
- **Group ID (GID):** Mengelompokkan sekumpulan pengguna untuk berbagi hak akses bersama terhadap proyek atau berkas tertentu.
- **Eskalasi Hak Istimewa (*Privilege Escalation*):** Mekanisme terkontrol yang mengizinkan proses pengguna biasa berganti status menjadi ID yang memiliki hak istimewa lebih tinggi (seperti utilitas `sudo` pada Linux) untuk menjalankan fungsi administratif sah.

---

### **9.2 Teknologi Virtualisasi: Emulasi vs Virtualisasi Asli (VMM)**

Virtualisasi merevolusi industri komputasi dengan memungkinkan suatu sistem operasi menjalankan sistem operasi lain secara bersamaan di atas perangkat keras fisik yang sama.

> [!info] Komparasi Emulasi vs Virtualisasi Asli
> 1. **Emulasi (*Emulation*):**
>    - Digunakan ketika arsitektur CPU sistem sumber berbeda secara mendasar dari arsitektur CPU target (misalnya menjalankan sistem operasi Apple PowerPC di atas prosesor Intel x86).
>    - Setiap instruksi mesin sumber harus diterjemahkan dan diinterpretasikan satu demi satu ke dalam instruksi mesin target (*interpretation*).
>    - Merupakan metode paling lambat dengan degradasi performa yang signifikan.
> 2. **Virtualisasi Asli (*Native Virtualization*):**
>    - Sistem Operasi Tamu (**Guest OS**) dikompilasi secara asli untuk arsitektur CPU yang identik dengan prosesor fisik sistem inang (**Host OS**).
>    - Sebagian besar instruksi mesin dieksekusi langsung oleh perangkat keras fisik tanpa penerjemahan.
>    - Diatur oleh perangkat lunak pengendali yang disebut **Virtual Machine Manager (VMM)** atau **Hypervisor**.

Perbandingan arsitektural antara lingkungan tanpa virtualisasi dan berbasis virtualisasi:

![[so-bab1-virtualization-architecture-vmm-16.png]]

> [!info] Dekonstruksi Arsitektur Virtualisasi
> - **Panel (a) Tanpa Virtualisasi:**
>   Proses-proses aplikasi berjalan langsung di atas antarmuka kernel OS tunggal, yang mengendalikan perangkat keras fisik secara langsung.
> - **Panel (b) Dengan Virtualisasi VMM:**
>   Perangkat keras fisik dikendalikan oleh **Virtual Machine Manager (VMM)**. VMM menyajikan ilusi beberapa mesin virtual independen (**VM1, VM2, VM3**). Setiap VM menjalankan salinan kernel sistem operasinya sendiri secara terisolasi penuh, memungkinkan eksekusi Windows, Linux, dan FreeBSD secara berdampingan di atas satu server fisik tunggal.
> - **Tipe Hypervisor:**
>   - *Type-2 (Hosted):* VMM berjalan sebagai aplikasi di atas OS host umum (contoh: VMware Workstation, Oracle VirtualBox).
>   - *Type-1 (Bare-Metal):* VMM berjalan langsung di atas perangkat keras tanpa OS host perantara (contoh: VMware ESXi, Citrix XenServer, KVM).

---

## **10. Struktur Data Internal Kernel Sistem Operasi**

Dalam mengelola tabel proses, alokasi memori, dan buffer berkas, kernel sistem operasi mengimplementasikan struktur data klasik berkinerja tinggi:

### **10.1 Senarai Berkait (Singly, Doubly, dan Circular Linked Lists)**

![[so-bab1-kernel-data-structures-linked-lists-17.png]]

> [!info] Tiga Varian Linked List pada Kernel
> 1. **Singly Linked List:** Setiap simpul data memuat satu penunjuk (*pointer*) ke simpul berikutnya, berakhir pada penunjuk `NULL`.
> 2. **Doubly Linked List:** Setiap simpul memuat dua penunjuk: penunjuk maju ke simpul berikutnya dan penunjuk mundur ke simpul sebelumnya, memungkinkan penelusuran dua arah.
> 3. **Circular Linked List:** Penunjuk simpul terakhir tidak bernilai null, melainkan menunjuk kembali ke simpul pertama, membentuk lingkaran tertutup. Struktur ini sangat ideal untuk antrean penjadwalan CPU Round Robin.

---

### **10.2 Pohon Pencarian Biner Seimbang (Red-Black Tree $O(\log n)$)**

![[so-bab1-kernel-data-structures-binary-search-tree-18.png]]

> [!important] Analisis Kompleksitas Pohon Pencarian Kernel
> - Pada **Binary Search Tree (BST)** standar, simpul anak kiri selalu lebih kecil atau sama dengan simpul induk, dan simpul anak kanan selalu lebih besar ($\text{left} \le \text{parent} < \text{right}$).
> - Dalam kondisi terburuk (*skewed tree*), performa pencarian BST mengalami degradasi menjadi linear:
>
> $$\text{Kompleksitas Pencarian BST Terburuk} = \mathcal{O}(n)$$
>
> - Oleh karena itu, kernel modern mengimplementasikan **Pohon Pencarian Biner Seimbang (*Balanced Binary Search Tree*)**, khususnya struktur **Red-Black Tree**:
>
> $$\text{Kompleksitas Pencarian Red-Black Tree Terjamin} = \mathcal{O}(\log n)$$
>
> Implementasi konkret: Kernel Linux mendefinisikan pustaka `<linux/rbtree.h>` yang menjadi tulang punggung penjadwal proses utama Linux, yakni **Completely Fair Scheduler (CFS)**.

---

### **10.3 Peta Hash (Hash Map) dan Peta Bit (Bitmap)**

![[so-bab1-kernel-data-structures-hash-map-19.png]]

> [!info] Hash Map dan Bitmap
> - **Hash Map:** Menggunakan fungsi matematika $\text{hash\_function}(key)$ untuk memetakan kunci pencarian sembarang ke dalam indeks larik diskret ($0, 1, \dots, n$). Memberikan kompleksitas waktu pencarian rata-rata instan $\mathcal{O}(1)$.
> - **Bitmap (Peta Bit):** Untaian $n$ digit biner (0 atau 1) yang merepresentasikan status ketersediaan dari $n$ sumber daya fisik.
>   - Nilai bit `0` menandakan blok bebas/kosong.
>   - Nilai bit `1` menandakan blok sedang terpakai.
>   - Sangat hemat memori; sebuah bitmap berukuran 1 MB sanggup melacak status alokasi dari $8.388.608$ blok disk!

---

## **11. Lanskap Lingkungan Komputasi Kontemporer**

### **11.1 Komputasi Tradisional dan Perangkat Bergerak (Mobile Computing)**
- **Tradisional:** Komputer desktop mandiri yang terhubung ke Internet, portal web, dan terminal web *thin clients*, diproteksi oleh firewall.
- **Perangkat Bergerak (*Mobile Computing*):** Smartphone dan tablet yang dilengkapi sensor giroskop, kompas, GPS, antarmuka sentuh, konektivitas seluler 4G/5G, serta mendukung komputasi masa depan seperti *Augmented Reality (AR)*. Dipimpin oleh sistem operasi Google Android dan Apple iOS.

### **11.2 Komputasi Klien-Server (Client-Server)**

![[so-bab1-client-server-computing-environment-20.png]]

> [!info] Arsitektur Klien-Server
> Terminal bodoh (*dumb terminals*) digantikan oleh komputer personal pintar (*smart PCs*). Komputer klien (desktop, laptop, smartphone) mengajukan permintaan layanan melintasi jaringan menuju mesin Server:
> - **Compute-Server System:** Server menyediakan antarmuka pemrosesan komputasi untuk mengeksekusi kueri berat atas permintaan klien (misalnya server basis data SQL).
> - **File-Server System:** Server menyediakan antarmuka penyimpanan terpusat bagi klien untuk membuat, membaca, dan memodifikasi berkas.

### **11.3 Komputasi Sejajar (Peer-to-Peer / P2P)**

![[so-bab1-peer-to-peer-computing-environment-21.png]]

> [!info] Arsitektur Peer-to-Peer
> Model sistem terdistribusi tanpa hierarki server terpusat. Seluruh simpul (*nodes*) diperlakukan setara sebagai **Peers** yang dapat bertindak sebagai klien sekaligus server secara simultan. Simpul menemukan rekanan melalui pendaftaran direktori terpusat atau protokol penemuan siaran (*broadcast discovery protocol*). Contoh: Gnutella, BitTorrent, dan transmisi suara VoIP Skype.

### **11.4 Komputasi Awan (Cloud Computing: SaaS, PaaS, IaaS)**

Komputasi Awan mendistribusikan kapasitas komputasi, penyimpanan, dan aplikasi sebagai layanan jaringan berbasis utilitas:

![[so-bab1-cloud-computing-architecture-22.png]]

> [!info] Dekonstruksi Arsitektur Komputasi Awan
> - Permintaan pelanggan (*customer requests*) masuk melalui Internet melintasi **Firewall** dan didistribusikan secara merata oleh **Load Balancer** menuju kolam server virtual (*Virtual Machines*), media penyimpanan terpusat, dan layanan manajemen awan.
> - **Tiga Model Layanan Awan:**
>   1. **Software as a Service (SaaS):** Aplikasi siap pakai yang diakses langsung melalui peramban web (misal: Google Docs, Office 365).
>   2. **Platform as a Service (PaaS):** Tumpukan perangkat lunak dan lingkungan eksekusi siap pakai bagi pengembang (misal: Google App Engine, AWS Elastic Beanstalk).
>   3. **Infrastructure as a Service (IaaS):** Penyewaan perangkat keras komputasi mentah berupa mesin virtual, CPU, dan blok penyimpanan disk melintasi Internet (misal: Amazon EC2, Google Cloud Compute Engine).
> - **Model Penyebaran:** Public Cloud (terbuka untuk umum berbasis bayar-per-pemakaian), Private Cloud (eksklusif untuk satu perusahaan internal), dan Hybrid Cloud (kombinasi publik dan privat).

### **11.5 Sistem Tertanam Waktu-Nyata (Real-Time Embedded Systems)**
- Merupakan bentuk sistem komputer paling banyak populasinya di muka bumi, tertanam di dalam mesin mobil, peralatan medis, pengendali pabrik, dan avionik pesawat.
- Dikelola oleh **Real-Time Operating System (RTOS)** yang memiliki batasan waktu kaku (*well-defined fixed time constraints*). Operasi dinyatakan benar **hanya jika pemrosesan diselesaikan sebelum batas waktu (*deadline*)** yang ditentukan.

---

## **12. Gerakan Sistem Operasi Bebas dan Sumber Terbuka (Open-Source)**

Perkembangan sistem operasi modern dipacu secara revolusioner oleh gerakan perangkat lunak sumber terbuka:
- **Latar Belakang:** Kontra terhadap gerakan perangkat lunak biner tertutup berpemilik (*proprietary closed-source*) dan Manajemen Hak Digital (*Digital Rights Management / DRM*).
- **Free Software Foundation (FSF):** Didirikan oleh Richard Stallman dengan lisensi revolusioner **GNU General Public License (GPL)** yang mengusung prinsip **Copyleft** (menjamin bahwa setiap modifikasi dan kode turunan wajib tetap berstatus sumber terbuka bebas).
- **Contoh Utama:** **GNU/Linux**, **BSD UNIX** (yang menjadi fondasi bagi kernel Darwin pada Apple macOS dan iOS), serta Solaris.
- **Nilai Edukatif:** Keberadaan kode sumber terbuka memungkinkan mahasiswa dan praktisi mempelajari cara kerja sistem operasi secara langsung dari dalam (*inside out*), bukan sekadar menebak perilaku sistem dari dokumentasi luar.

---

## **13. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Bab ini meletakkan fondasi teoretis dan arsitektural dari disiplin ilmu Sistem Operasi. Ruang lingkup bahasan mencakup definisi dan peran ganda OS (*Resource Allocator & Control Program*), organisasi perangkat keras komputer berbasis interupsi, struktur hierarki memori dan *caching*, arsitektur multiprosesor (SMP, Multi-Core, NUMA, Kluster), mekanisme proteksi mode ganda (*User vs Kernel Mode*) dengan penegakan *system call* dan *timer*, transisi historis multiprogramming menuju multitasking interaktif, serta struktur data internal kernel dan paradigma komputasi modern (Virtualisasi, Awan, dan Open-Source).

### **Ringkasan per Subbab**

#### **1. Hakikat, Peran, dan Definisi Sistem Operasi**
Sistem operasi menjembatani pengguna dan perangkat keras komputer dengan bertindak sebagai *Resource Allocator* yang membagi sumber daya fisik secara adil dan *Control Program* yang mengawasi eksekusi program guna mencegah galat. Struktur sistem komputer terdekomposisi ke dalam empat lapisan: Pengguna, Aplikasi, OS, dan Perangkat Keras. Kernel didefinisikan secara presisi sebagai satu-satunya program yang berjalan terus-menerus setiap saat pada komputer, didukung oleh program sistem, aplikasi, dan middleware.

#### **2. Organisasi dan Operasi Sistem Komputer Modern**
Komputer modern mengintegrasikan CPU dan beragam pengontrol perangkat melalui bus sistem bersama yang bersaing memperebutkan siklus memori. Sistem operasi beroperasi dengan prinsip *interrupt-driven*, di mana penyelesaian transfer I/O disinyalkan oleh pengendali perangkat keras melalui interupsi yang memicu eksekusi *Interrupt Service Routine* via *Interrupt Vector Table*. Interupsi perangkat lunak (*trap/exception*) menangani galat kode dan permintaan pemanggilan sistem (*system call*).

#### **3. Struktur dan Hierarki Perangkat Penyimpanan**
Media penyimpanan disusun ke dalam piramida hierarkis berdasarkan kompromi kecepatan, biaya, dan volatilitas: Register $\to$ Cache SRAM $\to$ Memori Utama DRAM $\to$ NVM/SSD $\to$ Hard Disk Magnetik $\to$ Pita Optik/Magnetik. Teknik *caching* menyalin data aktif ke media berkecepatan lebih tinggi, menuntut protokol *cache coherency* perangkat keras pada sistem multiprosesor untuk menjaga konsistensi data variabel bersama.

#### **4. Arsitektur Komputer Modern dan Direct Memory Access (DMA)**
Model Von Neumann mengeksekusi siklus *fetch-decode-execute* instruksi dari memori utama. Untuk perangkat I/O berkecepatan tinggi, mekanisme *Direct Memory Access (DMA)* memungkinkan pengontrol memindahkan blok data berukuran besar langsung ke memori utama tanpa campur tangan CPU, mereduksi beban pemrosesan menjadi hanya satu kali interupsi per blok data.

#### **5. Arsitektur Sistem Komputer Multilateral**
Sistem multiprosesor mendongkrak throughput, efisiensi skala, dan keandalan (*graceful degradation*). Desain Symmetric Multiprocessing (SMP) menempatkan semua prosesor sebagai rekan setara; arsitektur multi-inti mengintegrasikan banyak CPU pada satu chip dengan L2 cache terpadu; arsitektur NUMA menyediakan memori lokal independen per node untuk mengatasi kemacetan bus; sedangkan sistem terkluster menghubungkan komputer-komputer mandiri melalui SAN untuk ketersediaan tinggi (*high availability*).

#### **6. Operasi Sistem Operasi dan Perlindungan Mode Ganda**
Inisialisasi sistem dimulai dari program bootstrap firmware ROM yang memuat kernel ke RAM dan menyalakan daemon sistem. Perangkat keras menegakkan operasi mode ganda (*Dual-Mode*) melalui *Mode Bit*: User Mode (`1`) untuk aplikasi terbatas dan Kernel Mode (`0`) untuk eksekusi instruksi istimewa. Transisi mode dimediasi secara aman melalui *System Call* via instruksi trap. Pewaktu perangkat keras (*Hardware Timer*) mencegah proses nakal memonopoli CPU melalui interupsi berkala.

#### **7. Multiprogramming dan Multitasking (Time-Sharing)**
Multiprogramming menjaga CPU senantiasa sibuk dengan memuat banyak pekerjaan di memori dan mengalihkan CPU saat terjadi operasi I/O. Multitasking memperluas konsep ini melalui pengalihan tugas frekuensi tinggi untuk menghasilkan komputasi interaktif dengan waktu respons di bawah 1 detik, melahirkan konsep proses, penjadwalan CPU, dan memori virtual.

#### **8. Subsistem Manajemen Sumber Daya Sistem Operasi**
OS mengelola lima pilar sumber daya: Manajemen Proses (entitas aktif eksekusi program dengan thread dan Program Counter), Manajemen Memori Utama (alokasi dinamis dan pelacakan ruang), Manajemen Sistem Berkas (abstraksi berkas dan direktori logis), Manajemen Penyimpanan Massal (penjadwalan disk dan manajemen ruang kosong), serta Subsistem I/O (buffering, caching, spooling, dan driver seragam).

#### **9. Proteksi, Keamanan, dan Teknologi Virtualisasi**
Proteksi mengendalikan akses internal proses via User ID dan Group ID, sedangkan keamanan membentengi sistem dari ancaman eksternal. Virtualisasi memungkinkan eksekusi beberapa OS tamu di atas satu mesin inang melalui Virtual Machine Manager (VMM/Hypervisor) tanpa penalti interpretasi lambat seperti pada emulasi.

#### **10. Struktur Data Internal Kernel Sistem Operasi**
Tabel internal kernel diorganisasikan menggunakan struktur data klasik: senarai berkait (*linked list* untuk antrean), pohon pencarian biner seimbang (*Red-Black Tree* berkemampuan pencarian optimal $\mathcal{O}(\log n)$ pada penjadwal Linux CFS), serta peta hash dan peta bit (*bitmap* untuk manajemen blok kosong).

#### **11. Lanskap Lingkungan Komputasi Kontemporer**
Komputasi modern mencakup ragam arsitektur: sistem komputasi bergerak hemat daya (Android & iOS), model Klien-Server, model terdistribusi Peer-to-Peer setara, komputasi awan utilitas (SaaS, PaaS, IaaS pada lingkungan public/private/hybrid cloud), serta sistem tertanam waktu-nyata (*RTOS*) dengan kendala tenggat waktu deterministik.

#### **12. Gerakan Sistem Operasi Bebas dan Sumber Terbuka (Open-Source)**
Dipicu oleh lisensi GNU GPL FSF dengan asas *copyleft*, gerakan sumber terbuka melahirkan sistem operasi kelas dunia seperti GNU/Linux dan BSD UNIX, mendemokratisasi akses ke kode sumber kernel dan mempercepat inovasi teknologi komputasi global.

> [!important] Poin Kunci & Formula Esensial Bab 1
> 1. **Definisi Inti Kernel:** Kernel adalah satu-satunya program yang berjalan tanpa henti setiap saat di komputer (*the one program running at all times*).
> 2. **Sifat Sistem Operasi:** Sistem operasi modern didorong sepenuhnya oleh interupsi (*interrupt-driven*).
> 3. **Skala Satuan Kapasitas Biner:** $\text{KB} = 2^{10}$, $\text{MB} = 2^{20}$, $\text{GB} = 2^{30}$, $\text{TB} = 2^{40}$, $\text{PB} = 2^{50}\text{ bytes}$. Throughput jaringan diukur dalam satuan bit per detik (*bps*).
> 4. **Efisiensi Interupsi DMA:** DMA mentransfer blok data langsung ke RAM dan hanya membangkitkan 1 interupsi per blok (*one interrupt per block*), bukan per byte.
> 5. **Penegakan Mode Ganda:** Mode Bit perangkat keras (`0 = Kernel Mode`, `1 = User Mode`). Instruksi istimewa hanya sah dieksekusi saat `Mode Bit = 0`.
> 6. **Batas Waktu Respon Interaktif Multitasking:** Waktu respons sistem interaktif wajib berada di bawah 1 detik ($< 1\text{ s}$).
> 7. **Kompleksitas Pencarian Struktur Data Kernel:** BST terburuk $\mathcal{O}(n)$, Red-Black Tree seimbang terjamin $\mathcal{O}(\log n)$, dan Hash Map rata-rata $\mathcal{O}(1)$.

### **Tabel Komparasi Menyeluruh Paradigma Komputasi Sistem Operasi**

| Parameter Evaluasi | Single-User Batch | Multiprogramming | Multitasking (Time-Sharing) | Virtualization (VMM) |
| :--- | :--- | :--- | :--- | :--- |
| **Tujuan Utama** | Eksekusi satu program berurutan | Maksimalkan utilisasi CPU | Respons interaktif pengguna | Isolasi lingkungan OS majemuk |
| **Jumlah Job di Memori**| 1 pekerjaan tunggal | Banyak pekerjaan ($> 1$) | Banyak proses interaktif | Banyak OS tamu (*Guest OSes*) |
| **Pemicu Alih Tugas** | Program selesai sepenuhnya | Pekerjaan aktif menunggu I/O | Timer interrupt berkala (kuantum) | Penjadwalan hypervisor |
| **Interaksi Pengguna** | Tidak ada (data diserahkan di awal)| Tidak ada (berorientasi batch) | Langsung waktu-nyata ($< 1\text{ s}$) | Penuh melintasi konsol virtual |
| **Mekanisme Proteksi** | Sangat minim | Partisi memori dasar | Proteksi mode ganda & memori virtual | Isolasi perangkat keras oleh VMM |

### **Kesimpulan Bab**
Setelah mempelajari bab pengantar ini, pembaca menguasai arsitektur menyeluruh sistem komputer, memahami bagaimana interupsi dan mode ganda melindungi integritas sistem operasi, mengenali peran kritis hierarki penyimpanan dan DMA, serta memiliki peta jalan konseptual yang kokoh untuk membedah manajemen proses, memori, dan sistem berkas pada bab-bab berikutnya.

---

## **14. Peta Konsep**

```mermaid
mindmap
  root((Pengantar Sistem Operasi))
    Hakikat dan Definisi
      Peran Alokator Sumber Daya
      Program Pengendali Eksekusi
      Komponen Komputer Empat Lapis
      Definisi Inti Kernel Sistem
    Organisasi Komputer
      Arsitektur Bus Bersama
      Konkurensi CPU dan Perangkat
      Arsitektur Didorong Interupsi
        Vektor Interupsi dan Rutin ISR
        Perangkat Lunak Trap Exception
        Siklus Interupsi Tujuh Langkah
      Struktur IO Sinkron Asinkron
      Direct Memory Access DMA
    Hierarki Penyimpanan
      Memori Utama Volatil DRAM
      Penyimpanan Sekunder HDD NVM
      Piramida Hierarki Kecepatan Biaya
      Prinsip Caching Migrasi Data
      Konsistensi Tembolok Cache Coherency
    Arsitektur Sistem Multilateral
      Multiprosesor Simetris SMP
      Desain Multi Inti Multicore
      Akses Memori Tak Seragam NUMA
      Sistem Terkluster Jaringan SAN
    Operasi dan Proteksi
      Inisialisasi Program Bootstrap
      Mode Ganda User dan Kernel
      Transisi Mode Melalui System Call
      Pewaktu Perangkat Keras Timer
    Evolusi Multitasking
      Multiprogramming Pemanfaatan CPU
      Multitasking Waktu Berbagi Interaktif
      Memori Virtual dan Swapping
    Manajemen Sumber Daya
      Manajemen Proses Entitas Aktif
      Manajemen Memori Utama Dinamis
      Manajemen Berkas Abstraksi Seragam
      Manajemen Penyimpanan Massal Disk
      Subsistem IO Buffering Spooling
    Struktur Data dan Lingkungan
      Pohon Seimbang Red Black Tree
      Virtualisasi Hypervisor Mesin Virtual
      Komputasi Awan dan Terdistribusi
      Gerakan Sistem Sumber Terbuka
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Pengantar Sistem Operasi** sebagai fondasi pemahaman perangkat lunak sistem.
> - **Cabang Utama (Level 1):** Mengurai 8 pilar sistemik: (1) Hakikat dan Definisi, (2) Organisasi Komputer, (3) Hierarki Penyimpanan, (4) Arsitektur Sistem Multilateral, (5) Operasi dan Proteksi, (6) Evolusi Multitasking, (7) Manajemen Sumber Daya, serta (8) Struktur Data dan Lingkungan.
> - **Cabang Rincian (Level 2 & Level 3):** Membedah secara hierarkis mekanisme teknis interupsi, operasi DMA, pembuktian proteksi mode ganda, struktur data kernel, hingga model komputasi awan dan virtualisasi modern.

---

## **15. Tag dan Link Terkait**

#sistem-operasi #pengantar-os #kernel #interrupt-driven #dma #storage-hierarchy #caching #cache-coherency #smp #multicore #numa #clustered-systems #dual-mode #system-call #multiprogramming #multitasking #virtual-memory #process-management #virtualization #red-black-tree #cloud-computing #open-source #semester-5 #ipb-university

- [[Sistem Operasi#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[Sistem Operasi#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[Sistem Operasi#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[Sistem Operasi#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Catatan Jaringan Komputer KDJK]]
- [[AI#📚 Kuliah 1: Pengenalan Kecerdasan Buatan (Artificial Intelligence)|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

# **📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini menguraikan dekonstruksi arsitektur internal dan eksternal sistem operasi yang menjembatani interaksi antara pengguna, aplikasi, dan perangkat keras komputer. Pembahasan diawali dengan taksonomi layanan sistem operasi (*services*), ragam antarmuka pengguna (CLI, GUI, dan Touchscreen), serta mekanisme panggilan sistem (*system calls*) yang bertindak sebagai gerbang terproteksi antara *user mode* dan *kernel mode*. Selanjutnya, dibedah siklus hidup perangkat lunak melalui peran vital *linker*, *loader*, dan *Application Binary Interface* (ABI), diikuti analisis komparatif mendalam mengenai struktur desain kernel—mencakup arsitektur monolitik, berlapis (*layered*), mikrokernel (*microkernel*), modul kernel terpemuat (LKM), hingga arsitektur hibrida modern pada macOS/iOS dan Android. Pembahasan diakhiri dengan metodologi pembangunan (*building*) dan *booting* sistem operasi, penanganan galat (*debugging*), serta teknik observabilitas dan penelusuran performa mutakhir menggunakan eBPF dan BPF Compiler Collection (BCC).

---

## **📑 Daftar Isi**

- [[#1. Layanan Sistem Operasi (Operating System Services)]]
  - [[#1.1 Layanan Berorientasi Kemudahan Pengguna (User-Oriented Services)]]
  - [[#1.2 Layanan Berorientasi Efisiensi Sistem (System-Oriented Services)]]
  - [[#1.3 Dekonstruksi Arsitektur Layanan Sistem Operasi]]
- [[#2. Antarmuka Pengguna Sistem Operasi (User Operating-System Interface)]]
  - [[#2.1 Antarmuka Baris Perintah (Command-Line Interface - CLI) dan Arsitektur Shell]]
  - [[#2.2 Analisis Sesi Terminal UNIX Bourne Shell]]
  - [[#2.3 Antarmuka Pengguna Grafis (Graphical User Interface - GUI) Berbasis Desktop Metaphor]]
  - [[#2.4 Antarmuka Layar Sentuh (Touchscreen Interfaces) pada Perangkat Bergerak]]
- [[#3. Panggilan Sistem (System Calls) dan Antarmuka Pemrograman Aplikasi (API)]]
  - [[#3.1 Hakikat dan Peran Proteksi Panggilan Sistem]]
  - [[#3.2 Dikotomi Panggilan Sistem vs Application Programming Interface (API)]]
  - [[#3.3 Studi Kasus Rangkaian Panggilan Sistem pada Operasi Penyalinan Berkas]]
  - [[#3.4 Analisis Standar POSIX API pada Fungsi read()]]
- [[#4. Implementasi Panggilan Sistem dan Transmisi Parameter]]
  - [[#4.1 Mekanisme Tabel Panggilan Sistem dan Transisi Mode Eksekusi]]
  - [[#4.2 Tiga Metode Transmisi Parameter ke Kernel]]
  - [[#4.3 Intersepsi Pustaka Standar C (C Standard Library libc)]]
- [[#5. Taksonomi Jenis-Jenis Panggilan Sistem (Types of System Calls)]]
  - [[#5.1 Enam Kategori Fungsional Panggilan Sistem]]
  - [[#5.2 Komparasi Panggilan Sistem Windows (Win32) vs UNIX/Linux (POSIX)]]
  - [[#5.3 Komparasi Arsitektur Eksekusi: Lingkungan Tunggal vs Multi-Tasking]]
- [[#6. Program Sistem dan Layanan Latar Belakang (System Programs & Services)]]
  - [[#6.1 Hakikat dan Klasifikasi Program Sistem]]
  - [[#6.2 Layanan Latar Belakang (Background Services / Daemons / Subsystems)]]
- [[#7. Mekanisme Kompilasi, Penghubung (Linker), dan Pemuat (Loader)]]
  - [[#7.1 Siklus Hidup Transformasi Kode Sumber Menjadi Citra Memori]]
  - [[#7.2 Relokasi Memori dan Resolusi Simbol Biner]]
  - [[#7.3 Penautan Statis vs Penautan Dinamis (Dynamically Linked Libraries - DLL / .so)]]
- [[#8. Portabilitas Perangkat Lunak dan Application Binary Interface (ABI)]]
  - [[#8.1 Faktor Keterikatan Aplikasi Terhadap Sistem Operasi Spesifik]]
  - [[#8.2 Perbedaan Fundamental API vs Application Binary Interface (ABI)]]
  - [[#8.3 Strategi Portabilitas Aplikasi Lintas Sistem Operasi]]
- [[#9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi]]
  - [[#9.1 Sasaran Desain: User Goals vs System Goals]]
  - [[#9.2 Prinsip Pemisahan Kebijakan (Policy) dan Mekanisme (Mechanism)]]
  - [[#9.3 Bahasa Implementasi Kernel dan Konsep Emulasi Perangkat Keras]]
  - [[#9.4 Struktur Sederhana (Simple Structure): MS-DOS]]
  - [[#9.5 Struktur Monolitik Murni (Monolithic Structure): Original UNIX]]
  - [[#9.6 Struktur Monolitik Modular Modern: Linux System Structure]]
  - [[#9.7 Pendekatan Berlapis (Layered Approach)]]
  - [[#9.8 Arsitektur Mikrokernel (Microkernel Structure): Mach]]
  - [[#9.9 Modul Kernel Terpemuat (Loadable Kernel Modules - LKM)]]
  - [[#9.10 Arsitektur Sistem Hibrida (Hybrid Systems): macOS, iOS, dan Android]]
- [[#10. Pembangunan, Booting, Debugging, dan Tuning Performa Sistem Operasi]]
  - [[#10.1 Alur Pembangunan Kernel Linux dari Kode Sumber]]
  - [[#10.2 Mekanisme Booting Sistem: BIOS vs UEFI dan Peran Bootloader GRUB]]
  - [[#10.3 Debugging Sistem Operasi: Log Files, Core Dump, dan Crash Dump]]
  - [[#10.4 Hukum Brian Kernighan dalam Kompleksitas Debugging]]
  - [[#10.5 Penyetelan Performa (Performance Tuning) dan Pemantauan Sumber Daya]]
  - [[#10.6 Penelusuran Peristiwa Berkelanjutan (Tracing)]]
  - [[#10.7 Observabilitas Tingkat Lanjut: BPF Compiler Collection (BCC) dan eBPF]]
- [[#11. Rangkuman Bab 2]]
- [[#12. Peta Konsep]]
- [[#13. Catatan Terkait & Jejaring Pengetahuan]]

---
## 1. Layanan Sistem Operasi (Operating System Services)

> [!info] Definisi Layanan Sistem Operasi
> **Layanan Sistem Operasi (*Operating System Services*)** adalah sekumpulan fungsi, abstraksi perangkat keras, dan lingkungan komputasi terkelola yang disediakan oleh kernel sistem operasi untuk memfasilitasi eksekusi program pengguna (*user programs*) secara aman, efisien, dan konsisten tanpa membebani pemrogram dengan kerumitan pengendalian register perangkat keras secara langsung.

Secara taksonomi arsitektural, layanan yang disematkan ke dalam sistem operasi terbagi secara fundamental menjadi dua kategori utama yang saling melengkapi: layanan yang dirancang untuk **kenyamanan dan efisiensi pengguna (*user convenience*)**, serta layanan yang dioptimalkan untuk **efisiensi operasional dan proteksi sistem (*system efficiency and sharing*)**.

### 1.1 Layanan Berorientasi Kemudahan Pengguna (User-Oriented Services)

Layanan pada kelompok ini berinteraksi langsung atau tidak langsung dengan pemrogram dan pengguna aplikasi guna memastikan kelancaran siklus hidup aplikasi:

1. **Antarmuka Pengguna (*User Interface - UI*)**:
   Menyediakan gerbang komunikasi antara manusia dan sistem komputer. Spektrum antarmuka ini mencakup *Command-Line Interface* (CLI) berbasis masukan teks, *Graphical User Interface* (GUI) berbasis manipulasi jendela visual, antarmuka layar sentuh (*touchscreen*) berbasis gestur fisik, hingga sistem *batch* untuk pemrosesan pekerjaan tanpa intervensi manusia langsung.
2. **Eksekusi Program (*Program Execution*)**:
   Sistem operasi bertanggung jawab memuat instruksi biner program dari penyimpanan sekunder ke dalam memori utama (*RAM*), mengalokasikan ruang tumpukan (*stack*) dan *heap*, menginisialisasi register CPU, menjadwalkan eksekusinya, serta menangani terminasi proses—baik yang berlangsung normal maupun tidak normal (*abnormal termination* akibat kesalahan segmentasi, pembagian nol, atau interupsi paksa).
3. **Operasi Input/Output (*I/O Operations*)**:
   Program yang sedang berjalan membutuhkan transfer data ke dan dari perangkat fisik (diska, monitor, antarmuka jaringan). Demi keamanan dan efisiensi, perangkat keras I/O tidak boleh diakses secara sembarangan oleh aplikasi pengguna. Sistem operasi mengabstraksikan perintah kontrol I/O tingkat rendah (*low-level I/O controller instructions*) ke dalam primitif operasi baca (*read*) dan tulis (*write*) seragam.
4. **Manipulasi Sistem Berkas (*File-System Manipulation*)**:
   Berkas (*files*) dan direktori (*directories*) merupakan abstraksi penyimpanan logis paling krusial. Sistem operasi menyediakan layanan komprehensif untuk membuat, membaca, menulis, menghapus, mencari, mendaftarkan informasi meta-data berkas (*file metadata/attributes*), serta menegakkan mekanisme perizinan akses (*access control list / permission management*).
5. **Komunikasi Antar-Proses (*Interprocess Communications - IPC*)**:
   Dalam paradigma *multitasking*, proses-proses sering kali perlu bertukar informasi, baik yang berjalan pada mesin komputasi lokal yang sama maupun melintasi jaringan terdistribusi (*networked systems*). Sistem operasi menyediakan dua mekanisme pertukaran data utama:
   - **Memori Berbagi (*Shared Memory*)**: Dua atau lebih proses memetakan segmen memori fisik yang sama ke ruang alamat logis masing-masing, memungkinkan transfer data berkecepatan tinggi tanpa intervensi kernel berulang.
   - **Penerusan Pesan (*Message Passing*)**: Paket informasi dipindahkan melalui perantaraan kernel menggunakan protokol soket atau antrean pesan (*queues*), menjamin isolasi memori yang ketat dan kemudahan implementasi lintas simpul jaringan.
6. **Deteksi dan Penanganan Kesalahan (*Error Detection and Handling*)**:
   Sistem operasi harus mempertahankan integritas komputasi secara terus-menerus terhadap potensi anomali yang timbul di setiap tingkatan sistem:
   - Pada perangkat keras CPU dan memori (misalnya *parity error*, kegagalan koreksi bit ECC, *bus error*, atau panas berlebih).
   - Pada perangkat I/O (misalnya *parity error* transmisi pita, kegagalan mekanis sektor disk, atau *frame error* antarmuka jaringan).
   - Pada program pengguna (misalnya *arithmetic overflow*, pelanggaran batas memori, atau instruksi ilegal).
   Untuk setiap galat yang terdeteksi, kernel mengambil tindakan mitigasi korektif (seperti mencoba ulang operasi I/O, mencatat log galat, menghasilkan berkas *core dump*, atau menghentikan proses yang bermasalah) tanpa meruntuhkan stabilitas sistem secara keseluruhan. Fasilitas *debugging* yang disediakan sistem operasi mempercepat proses diagnostik dan perbaikan kode.

### 1.2 Layanan Berorientasi Efisiensi Sistem (System-Oriented Services)

Kelompok layanan kedua beroperasi di latar belakang demi memastikan penggunaan perangkat keras bersama (*shared resources*) berjalan secara optimal, adil, dan aman:

1. **Alokasi Sumber Daya (*Resource Allocation*)**:
   Ketika banyak proses atau pengguna mengeksekusi beban kerja secara bersamaan (*concurrent execution*), sistem operasi berperan sebagai pengelola utama (*resource allocator*). Kernel menentukan alokasi siklus CPU (*CPU scheduling cycles*), ruang memori fisik (*page frames*), kuota penyimpanan diska (*disk storage space*), dan jalur akses kanal I/O melalui algoritma alokasi matematis yang memprioritaskan efisiensi dan keadilan (*fairness*).
2. **Pencatatan dan Akuntansi (*Logging / Accounting*)**:
   Sistem operasi merekam secara presisi volume dan jenis sumber daya komputasi yang dikonsumsi oleh setiap pengguna atau proses (misalnya waktu CPU, kapasitas memori puncak, bandwidth jaringan, dan I/O disk). Data ini krusial untuk penagihan komputasi multi-penyewa (*multi-tenant billing*), audit keamanan, serta analisis kapasitas dan perencanaan infrastruktur (*capacity planning*).
3. **Proteksi dan Keamanan (*Protection and Security*)**:
   - **Proteksi (*Protection*)**: Menjamin bahwa seluruh akses ke sumber daya sistem dikontrol secara ketat. Memastikan bahwa proses-proses yang berjalan konkuren tidak dapat saling merusak memori, memanipulasi berkas secara ilegal, atau memonopoli CPU.
   - **Keamanan (*Security*)**: Melindungi sistem dari ancaman pihak luar (*outsiders*). Dimulai dari proses otentikasi identitas pengguna (*user authentication via passwords, certificates, or biometrics*), otorisasi hak akses (*role-based authorization*), hingga pertahanan terhadap paket jaringan berbahaya dan akses periferal ilegal.

---

### 1.3 Dekonstruksi Arsitektur Layanan Sistem Operasi

Hubungan hierarkis antara aplikasi pengguna, antarmuka pengguna, panggilan sistem, layanan inti kernel, dan perangkat keras dimodelkan secara visual pada diagram berikut:

![[so-bab2-view-of-operating-system-services-01.png]]

> [!info] **Dekonstruksi Analitis Diagram: A View of Operating System Services**
> - **Lapisan Tertinggi (User & System Programs)**: Menunjukkan program aplikasi pengguna serta utilitas sistem yang berjalan di ranah *User Space*. Interaksi pengguna difasilitasi oleh tiga modalitas antarmuka visual/tekstual: *GUI* (*Graphical User Interface*), *Touch Screen*, dan *Command Line*.
> - **Lapisan Pembatas (System Calls)**: Bertindak sebagai dinding pemisah dan satu-satunya gerbang legal antara *User Mode* dan *Kernel Mode*. Setiap permintaan layanan dari antarmuka atau aplikasi harus melewati lapisan *system calls* ini melalui mekanisme *software interrupt* (*trap*).
> - **Lapisan Layanan Inti (Operating System Services)**: Terbagi menjadi blok-blok modular fungsional:
>   - Blok Pengguna: *program execution*, *I/O operations*, *file systems*, *communication*.
>   - Blok Sistem: *resource allocation*, *accounting*, *error detection*, *protection and security*.
> - **Lapisan Terbawah (Hardware)**: Fondasi fisik berupa CPU, RAM, pengendali disk, dan kartu jaringan yang menerima instruksi mesin terproteksi dari kernel.

---
## 2. Antarmuka Pengguna Sistem Operasi (User Operating-System Interface)

Antarmuka sistem operasi merepresentasikan modalitas interaksi manusia-komputer (*human-computer interaction*) dalam mengontrol jalannya eksekusi program dan manajemen sumber daya.

### 2.1 Antarmuka Baris Perintah (Command-Line Interface - CLI) dan Arsitektur Shell

> [!info] Definisi Shell / Command Interpreter
> **Shell** atau **Command Interpreter** adalah program sistem antarmuka berbasis teks yang membaca perintah (*command strings*) yang dimasukkan pengguna secara interaktif atau dari skrip *batch*, menerjemahkan semantik perintah tersebut, dan mengorkestrasi eksekusinya oleh sistem operasi.

Dalam sistem UNIX/Linux, shell dapat diimplementasikan dalam berbagai varian (*flavors*), seperti Bourne Shell (`sh`), Bourne-Again Shell (`bash`), C Shell (`csh`), Korn Shell (`ksh`), dan Z Shell (`zsh`). Pada sistem Windows, antarmuka CLI disediakan oleh `cmd.exe` dan *PowerShell*.

Secara fundamental arsitektural, penerjemah perintah mengeksekusi instruksi pengguna melalui dua paradigma utama:

1. **Perintah Internal / Bawaan (*Built-in Commands*)**:
   Kode implementasi perintah berada langsung di dalam biner program shell itu sendiri. Contoh: perintah `cd` (*change directory*) atau `exit`. Jika `cd` dijalankan sebagai program eksternal, proses anak yang dibuat akan berpindah direktori, tetapi direktori kerja proses shell induk tidak akan berubah. Oleh karena itu, manipulasi lingkungan shell wajib diimplementasikan sebagai *built-in command*.
2. **Perintah Berkas Eksternal (*External Executable Programs*)**:
   Perintah hanyalah representasi dari nama berkas biner eksekusi independen yang tersimpan di sistem penyimpanan (misalnya `/bin/ls`, `/usr/bin/grep`, `/usr/bin/find`). Saat pengguna mengetikkan perintah:
   - Shell mencari berkas biner yang sesuai di dalam daftar direktori yang didefinisikan oleh variabel lingkungan `$PATH$`.
   - Shell melakukan panggilan sistem `fork()` untuk menduplikasi proses shell, diikuti `exec()` untuk mengganti ruang alamat proses anak dengan biner yang diminta.
   - **Keunggulan Arsitektural**: Penambahan fitur atau utilitas baru ke dalam sistem operasi sama sekali tidak memerlukan modifikasi atau kompilasi ulang pada kode sumber shell (*adding new features does not require shell modification*).

### 2.2 Analisis Sesi Terminal UNIX Bourne Shell

Tangkapan layar berikut memperlihatkan sesi interaktif terminal jarak jauh (*remote terminal via SSH*) pada lingkungan UNIX/Linux:

![[so-bab2-bourne-shell-command-interpreter-02.png]]

> [!info] **Dekonstruksi Analitis Gambar: Sesi Bourne Shell Command Interpreter**
> - **Autentikasi & Jejak Akses**: Menunjukkan koneksi terenkripsi via `ssh` ke *host* `r6181-d5-us01` dengan informasi login terakhir (*last login timestamp* dan alamat IP klien).
> - **Perintah Diagnostik `uptime`**: Menghasilkan metrik krusial:
>   - Durasi aktif sistem: $16	ext{ hari, } 10:52$.
>   - Jumlah pengguna aktif: $3	ext{ users}$.
>   - Beban rata-rata (*load average*): $129.52$, $80.33$, $56.55$ (merepresentasikan rata-rata panjang antrean proses yang siap dieksekusi CPU selama interval 1, 5, dan 15 menit terakhir pada sistem multi-core berskala besar).
> - **Perintah `df -kh` (*Disk Free*)**: Menampilkan hierarki sistem berkas termuat (*mounted filesystems*), mencakup volume logis `/dev/mapper/vg_ks-lv_root` ($50	ext{ GB}$, utilisasi $41\%$), partisi memori virtual `tmpfs` ($127	ext{ GB}$), partisi boot `/dev/sda1` ($477	ext{ MB}$), serta sistem berkas kluster terdistribusi berskala besar `tcp://192.168.150.1:3334/orangefs` ($12	ext{ TB}$) dan `/dev/gpfs-test` ($23	ext{ TB}$).
> - **Pipeline Kompleks `ps aux | sort -nrk 3,3 | head -n 5`**: Menggambarkan keunggulan filosofi UNIX (*pipes and filters*). Proses didaftarkan (`ps aux`), diurutkan secara numerik menurun berdasarkan persentase utilisasi CPU kolom ketiga (`sort -nrk 3,3`), dan dipotong untuk 5 proses teratas (`head -n 5`), mengekspos thread sistem `vpthread` dan thread server GPFS `mmfsd`.
> - **Perintah `ls -l`**: Menampilkan hak akses berkas biner POSIX (`-r-x------`), kepemilikan pengguna `root`, ukuran biner ($20.667.161	ext{ byte}$), dan stempel waktu modifikasi.

### 2.3 Antarmuka Pengguna Grafis (Graphical User Interface - GUI) Berbasis Desktop Metaphor

> [!info] Definisi Desktop Metaphor
> **Desktop Metaphor** adalah paradigma antarmuka visual grafis yang memetakan layar monitor sebagai meja kerja fisik virtual (*desktop*). Dokumen direpresentasikan sebagai *ikon*, kumpulan dokumen disimpan di dalam wadah yang disebut *folder* (direktori logis), dan aplikasi berjalan di dalam jendela persegi (*windows*) yang dapat ditumpuk dan digeser secara dinamis menggunakan peranti penunjuk (*mouse/trackpad*).

GUI dipelopori melalui riset Xerox PARC (*Palo Alto Research Center*) pada awal dekade 1970-an (pada sistem Xerox Alto dan Xerox Star), sebelum dipopulerkan secara komersial secara luas oleh Apple Macintosh (1984) dan sistem operasi Microsoft Windows.

Sistem operasi modern umumnya menyediakan integrasi hibrida antara GUI dan CLI:
- **Microsoft Windows**: Mengedepankan antarmuka GUI Windows Shell (*Desktop, Explorer, Taskbar*), namun tetap menyediakan konsol CLI canggih (`cmd.exe` dan *PowerShell*).
- **Apple macOS**: Menghadirkan antarmuka grafis *Aqua* yang beroperasi di atas fondasi subsistem UNIX/BSD bersertifikasi (*Darwin kernel*), dengan aplikasi *Terminal* yang menyediakan akses penuh ke shell Unix.
- **Linux/UNIX**: Secara inheren berbasis CLI teks murni, namun mendukung lingkungan desktop grafis modular (*Desktop Environments*) seperti GNOME, KDE Plasma, XFCE, atau CDE yang berjalan di atas protokol display server X11 atau Wayland.

![[so-bab2-macos-gui-interface-04.png]]

> [!info] **Dekonstruksi Analitis Gambar: Mac OS X GUI Workspace**
> Tangkapan layar memperlihatkan paradigma komputasi multi-jendela (*multitasking visual*) pada macOS:
> - **Manajemen Jendela Terpadu**: Berbagai jendela aplikasi berjalan simultan—mencakup aplikasi produktivitas (presentasi sistem berkas berkinerja tinggi DSSD), penjelajah berkas *Finder* dengan struktur hierarki direktori kolom Miller, kamus sistem (*Dictionary*), kalkulator numerik, serta direktori dokumen.
> - **Integrasi CLI di Bawah GUI**: Di balik antarmuka grafis yang ramah pengguna, sistem operasi mengelola puluhan proses *background* secara konkuren melalui abstraksi kernel Unix Mach/BSD.

### 2.4 Antarmuka Layar Sentuh (Touchscreen Interfaces) pada Perangkat Bergerak

Perangkat komputasi portabel modern (seperti *smartphone* dan tablet) mengeliminasi keberadaan mouse fisik dan papan ketik mekanis tradisional demi fleksibilitas mobilitas fisik. Hal ini melahirkan paradigma antarmuka baru:

- **Interaksi Berbasis Gestur Fisik (*Gesture-based Interaction*)**: Aksi pemilihan dan navigasi dilakukan melalui sentuhan jari langsung—seperti ketukan (*tap*), sapuan geser (*swipe/flick*), jepitan dua jari untuk skala (*pinch-to-zoom*), dan sentuhan tahan (*press-and-hold*).
- **Papan Ketik Virtual (*Virtual / On-Screen Keyboard*)**: Ditampilkan secara kontekstual di atas layar hanya ketika aplikasi meminta masukan teks, memaksimalkan ruang tampilan grafis saat mengetik tidak diperlukan.
- **Antarmuka Perintah Suara (*Voice Command Interfaces*)**: Menggunakan model pemrosesan bahasa alami terintegrasi (seperti Apple Siri, Google Assistant) untuk mengoperasikan perangkat tanpa sentuhan tangan.

![[so-bab2-touchscreen-interface-ios-03.png]]

> [!info] **Dekonstruksi Analitis Gambar: Antarmuka Layar Sentuh iOS**
> - **Kisi Aplikasi Berorientasi Sentuhan (*Icon Grid Layout*)**: Ikon aplikasi dirancang dengan target sentuh (*touch target size*) yang dioptimalkan untuk jari manusia (standar pedoman $\ge 44 	imes 44$ point) guna meminimalkan kesalahan ketukan (*mis-touch*).
> - **Lencana Notifikasi (*Notification Badges*)**: Indikator numerik merah pada pojok kanan atas ikon (misalnya 155 pesan surat belum terbaca) memberikan informasi status real-time tanpa perlu membuka aplikasi.
> - **Dock Bawah Permanen**: Menyediakan akses instan satu jempol ke fungsi telepon, peramban Safari, surel, dan pemutar musik.

---
## 3. Panggilan Sistem (System Calls) dan Antarmuka Pemrograman Aplikasi (API)

### 3.1 Hakikat dan Peran Proteksi Panggilan Sistem

> [!important] Definisi Panggilan Sistem (System Call)
> **Panggilan Sistem (*System Call*)** adalah antarmuka terprogram (*programming interface*) yang disediakan oleh kernel sistem operasi yang memungkinkan proses di ruang pengguna (*user space*) meminta layanan berhak istimewa (*privileged services*) yang hanya boleh dieksekusi oleh sistem operasi di *kernel mode*.

Panggilan sistem umumnya ditulis dalam bahasa pemrograman tingkat tinggi seperti C atau C++, meskipun pada tingkatan terendah melibatkan instruksi perakitan (*assembly instruction*) seperti `syscall` (pada arsitektur x86-64), `sysenter` (x86-32), atau `svc` (*Supervisor Call* pada ARM).

Mengapa program pengguna tidak boleh memanggil fungsi kernel secara langsung?
1. **Proteksi Perangkat Keras**: Arsitektur CPU modern membagi eksekusi ke dalam *ring of protection*. Program pengguna berjalan di Ring 3 (*User Mode*), sementara kernel berjalan di Ring 0 (*Supervisor / Kernel Mode*). Instruksi untuk mengontrol disk atau mengubah tabel memori adalah *privileged instructions*. Pengeksekusian langsung oleh user mode akan memicu interupsi kesalahan perangkat keras (*General Protection Fault*).
2. **Abstraksi Kerumitan**: Perangkat keras memiliki register status dan perintah yang sangat rumit serta bervariasi antar pabrikan. System call memberikan antarmuka logis seragam yang menyembunyikan perbedaan perangkat keras fisik.

### 3.2 Dikotomi Panggilan Sistem vs Application Programming Interface (API)

Pada praktiknya, pemrogram aplikasi hampir tidak pernah menulis instruksi panggilan sistem tingkat rendah secara langsung. Alih-alih demikian, aplikasi berinteraksi melalui **Antarmuka Pemrograman Aplikasi (*Application Programming Interface - API*)**.

Tiga API standar paling dominan dalam industri komputasi:
1. **Win32 API**: Digunakan secara universal pada keluarga sistem operasi Microsoft Windows untuk aplikasi berbasis C/C++.
2. **POSIX API (*Portable Operating System Interface*)**: Standar berbasis standar IEEE 1003.1 yang diadopsi oleh seluruh sistem berbasis UNIX, Linux, FreeBSD, Solaris, dan macOS. Pustaka standar C (*libc* atau *glibc*) mengimplementasikan API ini.
3. **Java API**: Pustaka kelas komprehensif yang berjalan di atas Mesin Virtual Java (*JVM*), memungkinkan portabilitas aplikasi multi-platform murni (*write once, run anywhere*).

```
+-------------------------------------------------------------+
|                     Aplikasi Pengguna                       |
+-------------------------------------------------------------+
                              |
                              v  Memanggil fungsi API (misal: read())
+-------------------------------------------------------------+
|        Pustaka Waktu Nyata / API (glibc, Win32 DLL)         |
+-------------------------------------------------------------+
                              |
                              v  Mengeksekusi instruksi trap/syscall
+=============================================================+
|             Gerbang Antarmuka System Call                   |  <-- Batas User/Kernel
+=============================================================+
                              |
                              v  Mengindeks System Call Table
+-------------------------------------------------------------+
|                 Rutin Layanan Kernel (sys_read)             |
+-------------------------------------------------------------+
```

Alasan utama penggunaan API dibandingkan System Call langsung:
- **Portabilitas Kode Sumber (*Source Code Portability*)**: Kode program yang memanggil fungsi API standar POSIX dapat dikompilasi dan dijalankan pada Linux, FreeBSD, dan macOS tanpa mengubah satu baris kode pun, meskipun nomor panggilan sistem dan implementasi kernel di ketiga OS tersebut sangat berbeda.
- **Penanganan Tipe Data Kompleks & Buffering**: API menangani alokasi penyangga memori internal (*user-space buffering* seperti pada `fread()` dan `printf()`), konversi format string, serta validasi argumen awal sebelum beralih ke mode kernel yang berbiaya mahal (*expensive context switch*).

### 3.3 Studi Kasus Rangkaian Panggilan Sistem pada Operasi Penyalinan Berkas

Meskipun tugas yang diminta pengguna tampak sederhana—seperti menyalin isi satu berkas ke berkas lain (`cp file1 file2` atau operasi copy-paste file)—sistem operasi sebenarnya harus mengeksekusi puluhan panggilan sistem berurutan di balik layar.

![[so-bab2-example-system-call-copy-file-05.png]]

> [!info] **Dekonstruksi Analitis Diagram: Example of System Call Sequence**
> Diagram mengilustrasikan rangkaian panggilan sistem berurutan yang dieksekusi mesin untuk menyalin berkas sumber (*source file*) ke berkas tujuan (*destination file*):
> 1. **Fase Inisialisasi & Masukan Pengguna**:
>    - Panggilan sistem I/O konsol untuk menampilkan prompt ke layar: `write()` / `WriteConsole()`.
>    - Panggilan sistem masukan untuk membaca string nama berkas masukan dari keyboard: `read()` / `ReadConsole()`.
>    - Panggilan sistem serupa untuk memperoleh nama berkas luaran.
> 2. **Fase Pembukaan & Validasi Berkas**:
>    - Panggilan sistem pembukaan berkas sumber: `open("source", O_RDONLY)` / `CreateFile()`.
>    - **Percabangan Kondisi Galat**: Jika berkas tidak ditemukan, eksekusi dibatalkan (*abort*), memicu panggilan penulisan pesan kesalahan ke layar dan terminasi abnormal.
>    - Panggilan sistem pembuatan berkas tujuan: `creat("destination", 0644)` atau `open(..., O_CREAT | O_WRONLY)`.
>    - **Percabangan Kondisi Konflik**: Jika berkas luaran sudah ada, sistem dapat membatalkan atau meminta konfirmasi timpa (*overwrite*).
> 3. **Fase Loop Transfer Data (I/O Read-Write Cycle)**:
>    - Melakukan loop berulang:
>      $$	ext{read(input\_fd, buffer, BUFFER\_SIZE)}$$
>      $$	ext{write(output\_fd, buffer, bytes\_read)}$$
>    - Loop berhenti seketika saat `read()` mengembalikan nilai $0$, yang menandakan bahwa penunjuk posisi berkas telah mencapai akhir berkas (*End of File - EOF*), atau nilai negatif (indikasi galat baca).
> 4. **Fase Penutupan & Terminasi**:
>    - Panggilan pelepasan *file descriptor*: `close(input_fd)` dan `close(output_fd)`.
>    - Panggilan penulisan pesan sukses ke terminal.
>    - Panggilan penghentian proses secara teratur: `exit(0)`.

### 3.4 Analisis Standar POSIX API pada Fungsi read()

Dokumentasi resmi fungsi standar API POSIX untuk operasi pembacaan berkas (`read`) ditampilkan pada dokumen teknis berikut:

![[so-bab2-example-standard-api-read-06.png]]

> [!info] **Dekonstruksi Teknis Prototipe Standar API `read()`**
> ```c
> #include <unistd.h>
> ssize_t read(int fd, void *buf, size_t count);
> ```
> 
> **Analisis Parameter Matematis dan Fisik:**
> 1. `int fd` (*File Descriptor*):
>    - Integer penanda indeks pada tabel deskriptor berkas proses (*per-process open-file table*). Nilai standar: $0$ untuk `stdin`, $1$ untuk `stdout`, $2$ untuk `stderr`, dan nilai $\ge 3$ untuk berkas reguler atau soket yang berhasil dibuka.
> 2. `void *buf` (*Buffer Pointer*):
>    - Penunjuk ke blok memori di *user space* tempat data yang dibaca dari disk/saluran I/O akan disimpan secara kontinu.
> 3. `size_t count` (*Byte Count Requested*):
>    - Tipe integer tak bertanda (*unsigned integer*) yang merepresentasikan batas volume data maksimum (dalam satuan byte) yang diminta program untuk dibaca ke dalam penyangga `buf`.
> 
> **Analisis Nilai Kembalian (*Return Value*) `ssize_t`:**
> Tipe `ssize_t` adalah integer bertanda (*signed integer*) yang dapat mengembalikan tiga spektrum kondisi:
> $$ssize\_t = egin{cases} > 0 & : 	ext{Jumlah byte aktual yang berhasil dibaca } (\le count) \ 0 & : 	ext{Kondisi akhir berkas tercapai (End of File - EOF)} \ -1 & : 	ext{Terjadi kegagalan/galat (variabel eksternal } errno 	ext{ diset kernel)} \end{cases}$$
> Variabel $errno$ akan berisi kode galat terstandarisasi POSIX (seperti `EBADF` jika deskriptor tidak valid, `EFAULT` jika pointer buffer berada di luar ruang alamat proses, atau `EINTR` jika pembacaan diinterupsi sinyal).

---
## 4. Implementasi Panggilan Sistem dan Transmisi Parameter

### 4.1 Mekanisme Tabel Panggilan Sistem dan Transisi Mode Eksekusi

Pada level kernel, implementasi panggilan sistem dikelola melalui pemetaan indeks numerik deterministik.

> [!info] Definisi System Call Table
> **Tabel Panggilan Sistem (*System Call Table*)** adalah array terstruktur berisi penunjuk fungsi (*function pointers*) yang dipelihara di dalam memori kernel. Setiap panggilan sistem diasosiasikan dengan nomor unik integer non-negatif. Nomor ini bertindak sebagai indeks langsung ke entri tabel yang memuat alamat rutin penanganan layanan kernel yang bersangkutan.

![[so-bab2-api-system-call-os-relationship-07.png]]

> [!info] **Dekonstruksi Analitis Diagram: Hubungan API, System Call, dan OS**
> Diagram di atas membedah alur perpindahan kendali dari aplikasi tingkat pengguna ke dalam inti terdalam kernel:
> 1. **Panggilan API Pengguna**: Aplikasi pengguna memanggil fungsi API berorientasi pustaka (misalnya `open()`).
> 2. **Pemicuan Antarmuka Panggilan Sistem**: Pustaka menyiapkan nomor panggilan sistem (misalnya nomor $i$) dan memicu instruksi *trap* perangkat keras.
> 3. **Transisi Mode**: CPU secara otomatis beralih dari *User Mode* ($bit = 1$) ke *Kernel Mode* ($bit = 0$), menyimpan register program counter ($PC$) dan stack pointer ($SP$) ke kernel stack.
> 4. **Pengindeksan Tabel Kernel**: Rutin penangan trap (*trap handler*) memeriksa nomor $i$ pada *system call table*.
> 5. **Eksekusi Rutin Layanan Kernel**: Kernel mengeksekusi rutin internal penangan panggilan (misalnya `sys_open()`).
> 6. **Pengembalian Status & Transisi Balik**: Nilai status kembalian dimuat ke register, CPU beralih kembali ke *User Mode*, dan eksekusi aplikasi berlanjut pada instruksi setelah fungsi `open()`.

### 4.2 Tiga Metode Transmisi Parameter ke Kernel

Sebagian besar panggilan sistem membutuhkan informasi tambahan di luar sekadar identitas nomor panggilannya (misalnya nama berkas, hak akses, atau ukuran buffer data). Sistem operasi menerapkan tiga metodologi utama dalam meneruskan parameter dari ruang pengguna ke kernel:

```
                          METODE TRANSMISI PARAMETER
                                      |
         +----------------------------+----------------------------+
         |                            |                            |
         v                            v                            v
  1. Register CPU             2. Blok / Tabel Memori         3. Tumpukan (Stack)
  - Paling cepat               - Ukuran fleksibel             - Struktur LIFO alami
  - Terbatas jumlah            - Alamat dimuat ke reg         - Dipush program user
    register fisik arsitektur  - Dipakai Linux & Solaris     - Dipop oleh kernel
```

#### 1. Transmisi Melalui Register CPU (*Passing in Registers*)
Metode paling sederhana dan tercepat. Parameter langsung dimuat ke register prosesor tujuan umum (*general-purpose registers* seperti `rdi`, `rsi`, `rdx`, `r10`, `r8`, `r9` pada arsitektur x86-64).
- **Keterbatasan Fisik**: Jumlah parameter yang dapat dilewatkan dibatasi secara ketat oleh jumlah register CPU yang tersedia. Jika panggilan memerlukan lebih banyak parameter daripada register fisik, metode ini tidak dapat digunakan secara mandiri.

#### 2. Transmisi Melalui Blok atau Tabel Memori (*Passing via Block/Table in Memory*)
Parameter disimpan dalam sebuah blok kontinu atau tabel struktur data di dalam memori pengguna (*user space memory*), kemudian **alamat memori awal blok ($X$)** tersebut dimuat ke dalam sebuah register CPU tunggal. Pendekatan ini merupakan arsitektur standar yang diterapkan oleh **Linux** dan **Solaris**.

![[so-bab2-parameter-passing-via-table-08.png]]

> [!info] **Dekonstruksi Analitis Diagram: Parameter Passing via Table**
> - **Blok Parameter di Ruang Pengguna**: Program pengguna mengalokasikan blok memori pada alamat $X$ dan mengisi semua parameter yang dibutuhkan untuk panggilan sistem (misal parameter sistem call 13).
> - **Pemuatan Alamat ke Register**: Program mengeksekusi instruksi perakitan untuk memuat nilai alamat $X$ ke register prosesor:
>   $$	ext{Register} \leftarrow X$$
> - **Eksekusi Trap ke Kernel**: Program memicu instruksi trap untuk panggilan sistem nomor 13.
> - **Pengaksesan Parameter oleh Kernel**: Kernel membaca isi register prosesor, memverifikasi keabsahan alamat ruang pengguna $X$, dan membaca parameter dari tabel $X$ di memori untuk menjalankan kode rutin panggilan sistem 13.
> - **Keunggulan Teknis**: Pendekatan blok memori ini **tidak membatasi jumlah maupun panjang parameter** yang dapat dilewatkan (*does not limit the number or length of parameters*).

#### 3. Transmisi Melalui Tumpukan Memori (*Passing via Stack*)
Parameter didorong (*pushed*) ke dalam struktur data tumpukan (*user program stack*) oleh program pengguna, kemudian ditarik (*popped*) keluar dari tumpukan oleh rutin kernel saat panggilan sistem dieksekusi. Sama seperti metode blok memori, metode stack tidak membatasi ukuran dan kuantitas parameter.

### 4.3 Intersepsi Pustaka Standar C (C Standard Library libc)

Sebagai ilustrasi konkret transmisi parameter dan transisi mode eksekusi, perhatikan diagram eksekusi pemanggilan fungsi `printf()` pada bahasa C di bawah ini:

![[so-bab2-standard-c-library-example-10.png]]

> [!info] **Dekonstruksi Analitis Diagram: Standard C Library Interception**
> Diagram mengilustrasikan pembagian kerja antara pustaka runtime bahasa tingkat tinggi dan kernel sistem operasi:
> 1. Program aplikasi C memanggil fungsi pustaka format keluaran: `printf("Greetings");`.
> 2. Pustaka Standar C (*glibc*) mengintersepsi pemanggilan tersebut di ranah *User Mode*. Fungsi `printf()` memformat string keluaran ke dalam penyangga internal dan memetakan permintaan penulisan tersebut ke fungsi API POSIX `write()`.
> 3. Fungsi pembungkus `write()` memuat nomor panggilan sistem untuk operasi tulis (pada arsitektur Linux x86-64 adalah syscall 1) ke register `rax`, memuat deskriptor file (`stdout` = 1) ke `rdi`, alamat buffer string ke `rsi`, dan panjang string ke `rdx`.
> 4. Instruksi `syscall` dieksekusi, memicu transisi ke *Kernel Mode*.
> 5. Kernel mengeksekusi rutin `sys_write()` untuk mengirimkan aliran byte karakter ke pengontrol perangkat keras terminal/layar.
> 6. Kernel mengembalikan kode status ke pustaka C di User Mode, yang kemudian mengembalikan nilai integer jumlah karakter yang ditulis ke aplikasi pengguna.

---
## 5. Taksonomi Jenis-Jenis Panggilan Sistem (Types of System Calls)

### 5.1 Enam Kategori Fungsional Panggilan Sistem

Panggilan sistem dapat diklasifikasikan secara komprehensif ke dalam enam ranah fungsional:

1. **Kontrol Proses (*Process Control*)**:
   - Pembuatan dan terminasi proses: membuat proses baru (`create process`), menghentikan proses secara sukarela (`end/exit`), membatalkan proses paksa akibat galat (`abort`).
   - Pemuatan dan eksekusi biner program: `load`, `execute`.
   - Manajemen atribut proses: membaca atribut proses (`get process attributes`), mengubah prioritas proses (`set process attributes`).
   - Penyelarasan waktu dan sinkronisasi peristiwa: menunda eksekusi selama durasi tertentu (`wait for time`), menunggu pemicuan peristiwa (`wait event`), memancarkan sinyal ke proses lain (`signal event`).
   - Manajemen memori proses: meminta alokasi ruang memori tambahan (`allocate memory`), membebaskan memori yang tidak lagi digunakan (`free memory`).
   - Penanganan diagnostik: membuang isi memori ke berkas dump saat terjadi galat fatal (*dump memory if error*).
   - Pengoperasian debugger untuk analisis bug dan penelusuran instruksi tunggal (*single-step execution*).
   - Mekanisme penguncian (*locks*) untuk mengatur akses konkurensi terhadap data berbagi antar-proses.
2. **Manajemen Berkas (*File Management*)**:
   - Pembuatan dan penghapusan entri berkas: `create file`, `delete file`.
   - Pembukaan dan penutupan kanal berkas: `open file`, `close file`.
   - Operasi I/O berkas: membaca data dari berkas (`read`), menulis data ke berkas (`write`), memindahkan penunjuk posisi pembacaan/penulisan berkas (`reposition / lseek`).
   - Manipulasi metadata: membaca atribut berkas (`get file attributes`), mengubah izin atau waktu modifikasi (`set file attributes`).
3. **Manajemen Perangkat (*Device Management*)**:
   - Alokasi perangkat keras eksklusif: meminta akses eksklusif ke perangkat (`request device`), melepaskan perangkat setelah selesai (`release device`).
   - Operasi transfer I/O perangkat fisik: `read`, `write`, `reposition`.
   - Pembacaan dan konfigurasi karakteristik periferal: `get device attributes`, `set device attributes`.
   - Pengikatan logis: memasang perangkat secara logis (*logically attach / mount*) atau melepasnya (*detach / unmount*).
4. **Pemeliharaan Informasi (*Information Maintenance*)**:
   - Manipulasi waktu sistem: mengambil waktu dan tanggal real-time (`get time or date`), menyinkronkan jam sistem (`set time or date`).
   - Inspeksi parameter sistem: memperoleh data performa dan kapasitas sistem (`get system data`), mengonfigurasi parameter kernel (`set system data`).
   - Pelacakan atribut proses, berkas, atau perangkat: memperoleh identitas proses (`PID`), metrik penggunaan memori, dan statistik I/O.
5. **Komunikasi Antar-Proses (*Communications*)**:
   - Manajemen koneksi virtual: membuat saluran komunikasi (`create communication connection`), memutuskan saluran (`delete communication connection`).
   - Model Pengiriman Pesan (*Message-Passing Model*): mengirim pesan (`send message`), menerima pesan (`receive message`) antar simpul host atau nama proses, baik dalam arsitektur klien-ke-peladen (*client-to-server*) maupun jaringan terdistribusi.
   - Model Memori Berbagi (*Shared-Memory Model*): membuat wilayah memori bersama (`create shared memory region`), memetakan wilayah tersebut ke ruang alamat proses (`gain access to memory regions`).
   - Transfer informasi status koneksi serta pemasangan periferal jarak jauh (*attach and detach remote devices*).
6. **Proteksi (*Protection*)**:
   - Mengendalikan hak akses pengguna terhadap sumber daya komputasi (*control access to resources*).
   - Membaca dan menetapkan izin keamanan (*get and set permissions / ACL*).
   - Mengizinkan atau menolak akses pengguna terhadap berkas, memori, atau perangkat keras (*allow and deny user access*).

---

### 5.2 Komparasi Panggilan Sistem Windows (Win32) vs UNIX/Linux (POSIX)

Tabel berikut menyajikan pemetaan komparatif fungsi API standar pada platform Microsoft Windows terhadap sistem operasi berbasis UNIX/Linux:

![[so-bab2-windows-unix-system-calls-table-09.png]]

> [!important] **Tabel Komparasi Lengkap: Panggilan Sistem Windows vs UNIX/Linux**
> 
> | Kategori Fungsional | Antarmuka Windows (Win32 API) | Antarmuka UNIX / Linux (POSIX) | Perbedaan Konseptual Utama |
> | :--- | :--- | :--- | :--- |
> | **Process Control** | `CreateProcess()`<br>`ExitProcess()`<br>`WaitForSingleObject()` | `fork()`<br>`exit()`<br>`wait()` | Windows membuat proses baru sekaligus memuat biner dalam satu panggilan (`CreateProcess`). UNIX memisahkan duplikasi proses (`fork()`) dari pemuatan citra biner baru (`exec()`). |
> | **File Management** | `CreateFile()`<br>`ReadFile()`<br>`WriteFile()`<br>`CloseHandle()` | `open()`<br>`read()`<br>`write()`<br>`close()` | Windows menggunakan konsep generik *Handle* (`HANDLE`), sedangkan UNIX menggunakan integer skalar *File Descriptor* (`fd`). |
> | **Device Management** | `SetConsoleMode()`<br>`ReadConsole()`<br>`WriteConsole()` | `ioctl()`<br>`read()`<br>`write()` | UNIX memperlakukan perangkat keras periferal sebagai berkas khusus (*everything is a file*), mengontrolnya via `ioctl()` (*I/O Control*). |
> | **Information Maintenance** | `GetCurrentProcessID()`<br>`SetTimer()`<br>`Sleep()` | `getpid()`<br>`alarm()`<br>`sleep()` | Fungsi berkorespondensi langsung; Windows mengandalkan tipe waktu resolusi tinggi berbasis tick 100-nanodetik. |
> | **Communications** | `CreatePipe()`<br>`CreateFileMapping()`<br>`MapViewOfFile()` | `pipe()`<br>`shm_open()`<br>`mmap()` | Windows memetakan memori berbagi melalui abstraksi *file mapping object*; POSIX menggunakan memori bersama berbasis deskriptor berkas semu (`shm_open`). |
> | **Protection** | `SetFileSecurity()`<br>`InitializeSecurityDescriptor()`<br>`SetSecurityDescriptorGroup()` | `chmod()`<br>`umask()`<br>`chown()` | Windows mengandalkan *Security Descriptors* dan daftar kontrol akses granular (*DACL/SACL*); UNIX mengandalkan model izin tripartit oktal (*User, Group, Others*) serta ACL POSIX opsional. |

---

### 5.3 Komparasi Arsitektur Eksekusi: Lingkungan Tunggal vs Multi-Tasking

Tuntutan fungsionalitas panggilan sistem sangat bergantung pada arsitektur perangkat keras dan apakah sistem dirancang untuk eksekusi tugas tunggal (*single-tasking*) atau tugas jamak (*multitasking*).

#### 1. Sistem Single-Tasking Tanpa OS: Arduino
Pada mikrokontroler sederhana seperti Arduino (berbasis mikroprosesor AVR 8-bit), sistem tidak memiliki sistem operasi formal yang memisahkan ruang pengguna dari ruang kernel.

![[so-bab2-arduino-single-tasking-memory-11.png]]

> [!info] **Dekonstruksi Analitis Diagram: Tata Letak Memori Arduino**
> - **Kondisi Startup (a)**: Memori flash dan SRAM hanya dihuni oleh program kecil pemuat awal (*bootloader*) di alamat rendah, sementara seluruh sisa ruang memori berstatus *free memory*.
> - **Kondisi Eksekusi Program (b)**: Sketsa (*sketch*) pengguna dimuat melalui antarmuka USB langsung ke ruang memori bebas. Hanya ada satu program pengguna yang dapat berjalan dalam satu waktu (*single-tasking*). Program memiliki akses penuh tanpa proteksi ke seluruh register perangkat keras.
> - **Siklus Hidup**: Saat program selesai atau mengalami terminasi, kontrol dikembalikan ke bootloader yang memuat ulang antarmuka tanpa isolasi proses atau manajemen virtual memory.

#### 2. Sistem Multi-Tasking UNIX: FreeBSD
Sebaliknya, pada sistem operasi multi-tasking komprehensif seperti FreeBSD (varian UNIX modern), memori fisik dan logis dipartisi secara ketat dengan proteksi berbasis perangkat keras.

![[so-bab2-freebsd-multitasking-memory-12.png]]

> [!info] **Dekonstruksi Analitis Diagram: Tata Letak Memori Multitasking FreeBSD**
> - **Partisi Memori Terproteksi**: Ruang memori dibagi menjadi ruang alamat kernel (*Kernel Space*) di memori tinggi (*high memory*) yang dilindungi oleh bit mode CPU, dan ruang proses aplikasi pengguna (*Process B, C, D*, serta penerjemah perintah *interpreter*) di memori rendah (*low memory*).
> - **Mekanisme `fork()` dan `exec()`**:
>   1. Pengguna login dan shell (*interpreter*) aktif.
>   2. Shell mengeksekusi panggilan sistem `fork()` untuk menduplikasi ruang alamatnya menjadi proses anak.
>   3. Proses anak mengeksekusi `exec()` untuk menimpa ruang alamatnya dengan biner program yang diminta pengguna (misalnya Proses C).
>   4. Shell induk mengeksekusi `wait()` untuk menunggu proses anak selesai, atau tetap berjalan di latar depan/belakang menerima perintah baru.
> - **Evaluasi Kode Status Terminasi**:
>   $$	ext{Exit Code} = egin{cases} 0 & : 	ext{Terminasi sukses tanpa kesalahan (no error)} \ > 0 & : 	ext{Terminasi abnormal / kode galat spesifik (error code)} \end{cases}$$

---
## 6. Program Sistem dan Layanan Latar Belakang (System Programs & Services)

### 6.1 Hakikat dan Klasifikasi Program Sistem

> [!info] Definisi Program Sistem (System Programs)
> **Program Sistem (*System Programs*)**, sering disebut utilitas sistem (*system utilities*), adalah kumpulan perangkat lunak pendukung yang menyediakan lingkungan praktis untuk pengembangan program, pemeliharaan sistem, dan eksekusi aplikasi. Bagi sebagian besar pengguna komputer, persepsi mengenai sistem operasi ditentukan oleh program-program sistem ini, bukan oleh panggilan sistem internal kernel secara langsung.

Program sistem mempermudah akses ke layanan kernel. Secara fungsional, program sistem diklasifikasikan ke dalam 7 ranah utama:

1. **Manipulasi Berkas (*File Manipulation*)**:
   Utilitas untuk membuat, menghapus, menyalin, mengubah nama, mencetak, membuang isi (*dump*), menampilkan daftar (*list*), dan mengorganisasi berkas serta direktori (contoh: `cp`, `mv`, `rm`, `ls`, `mkdir`, `touch`).
2. **Informasi Status (*Status Information*)**:
   - Program penampil informasi sistem: waktu, tanggal, kapasitas memori bebas, ruang diska tersisa, utilisasi prosesor, daftar pengguna yang sedang aktif (contoh: `date`, `uptime`, `df`, `free`, `w`).
   - Program diagnostik dan pemantauan performa terperinci: `top`, `vmstat`, `iostat`, `netstat`.
   - **Registri Sistem (*System Registry*)**: Pada sistem Microsoft Windows, informasi konfigurasi sistem operasi, preferensi perangkat lunak, dan asosiasi driver disimpan dan diakses secara terpusat melalui struktur basis data hierarkis registri.
3. **Modifikasi Berkas (*File Modification*)**:
   Aplikasi penyunting teks (*text editors*) untuk membuat dan memodifikasi konfigurasi atau berkas kode (seperti `vim`, `nano`, `gedit`, Notepad), serta perkakas manipulasi transformasi teks berbasis ekspresi reguler (seperti `sed`, `awk`, `grep`).
4. **Dukungan Bahasa Pemrograman (*Programming-Language Support*)**:
   Kompilator (*compilers* seperti `gcc`, `clang`, `javac`), perakit (*assemblers* seperti `nasm`), penganalisis (*linkers*), penafsir (*interpreters* seperti Python, Perl), dan kakas pencari kutu (*debuggers* seperti `gdb`).
5. **Pemuatan dan Eksekusi Program (*Program Loading and Execution*)**:
   Kakas untuk memuat biner ke memori: *absolute loaders*, *relocatable loaders*, *linkage editors*, dan sistem penanganan pustaka dinamis.
6. **Komunikasi (*Communications*)**:
   Menyediakan mekanisme untuk membangun koneksi virtual antar proses, pengguna, dan komputer yang terpisah secara fisik. Memungkinkan pengguna bertukar pesan ke layar pengguna lain, menjelajahi situs web, mengirim surel, login jarak jauh (*remote login* via `ssh`), dan mentransfer berkas antar mesin (`scp`, `rsync`, `sftp`).
7. **Program Aplikasi (*Application Programs*)**:
   Perangkat lunak yang berorientasi pada kebutuhan spesifik pengguna akhir (seperti peramban web, pengolah kata, pemutar multimedia, sistem basis data). Secara teknis arsitektur, program aplikasi tidak dianggap sebagai bagian dari sistem operasi, tetapi dieksekusi di atas layanan yang disediakan oleh sistem operasi dan program sistem.

### 6.2 Layanan Latar Belakang (Background Services / Daemons / Subsystems)

> [!important] Definisi Daemon / Service
> **Layanan Latar Belakang (*Background Services*)**—dikenal sebagai **daemons** pada lingkungan UNIX/Linux atau **services** pada lingkungan Windows—adalah proses sistem yang diluncurkan saat sistem operasi melakukan *booting* dan terus berjalan secara persisten di latar belakang (*background*) sepanjang masa hidup sistem (*from system boot to shutdown*) tanpa terikat pada terminal kendali pengguna tertentu.

Karakteristik teknis daemon sistem:
- **Konteks Eksekusi**: Daemon **berjalan di konteks ruang pengguna (*user space context*)**, bukan di ruang kernel (*kernel context*), sehingga tunduk pada mekanisme proteksi memori sistem operasi.
- **Fungsionalitas**: Menjalankan pemantauan dan pengelolaan tugas rutin berkala:
  - Pemeriksaan integritas sistem berkas (*disk checking*).
  - Penjadwalan proses berkala (*scheduled tasks* seperti `cron` daemon).
  - Pencatatan log peristiwa sistem (*system logging* seperti `rsyslogd` atau `systemd-journald`).
  - Antrean pencetakan dokumen (*print spooler* seperti `cupsd`).
  - Peladen koneksi jaringan (seperti daemon SSH `sshd`, daemon HTTP `httpd`/`nginx`).
- Beberapa daemon hanya diluncurkan pada fase inisialisasi awal sistem untuk menyelesaikan tugas konfigurasi perangkat keras tertentu, lalu segera mengakhiri eksekusinya (*terminate*). Sementara itu, daemon utama tetap berjalan dalam status *idle* (tidur) menunggu pemicuan peristiwa atau permintaan jaringan.

---
## 7. Mekanisme Kompilasi, Penghubung (Linker), dan Pemuat (Loader)

### 7.1 Siklus Hidup Transformasi Kode Sumber Menjadi Citra Memori

Perjalanan program dari kode sumber yang ditulis manusia hingga menjadi instruksi mesin yang dieksekusi oleh CPU di memori utama melibatkan orkestrasi berantai antara kompilator, *linker*, dan *loader*.

![[so-bab2-role-of-linker-and-loader-13.png]]

> [!info] **Dekonstruksi Analitis Diagram: Peran Linker dan Loader**
> Diagram di atas membedah alur transformasi rantai alat kompilasi (*toolchain*):
> 1. **Kode Sumber (*Source Program*)**: Berkas teks tingkat tinggi (misalnya `main.c`).
> 2. **Kompilasi (*Compiler*)**: Perintah kompilasi `gcc -c main.c` mentranslasikan kode sumber C menjadi berkas objek relokatabel (*relocatable object file* `main.o`).
> 3. **Penghubungan (*Linker*)**: Perintah `gcc -o main main.o -lm` memanggil *linker* (`ld`) untuk menggabungkan `main.o` dengan berkas objek lain serta pustaka biner terkait (misalnya pustaka matematika `-lm`), menghasilkan berkas biner eksekusi mandiri (*executable file* `main`).
> 4. **Pemuatan (*Loader*)**: Perintah pengeksekusian `./main` menginstruksikan shell memanggil *loader*. Loader membaca biner dari penyimpanan sekunder, mengalokasikan ruang memori proses, menyelesaikan relokasi alamat, menautkan pustaka tertaut dinamis (*dynamically linked libraries* / DLL / `.so`), dan meletakkan program ke dalam memori utama (*program in memory*) untuk dieksekusi CPU.

### 7.2 Relokasi Memori dan Resolusi Simbol Biner

> [!info] Definisi Relocatable Object File & Relocation
> **Berkas Objek Relokatabel (*Relocatable Object File*)** adalah berkas biner hasil kompilasi yang memuat kode mesin yang belum memiliki alamat memori fisik mutlak. Semua alamat instruksi dan variabel di dalamnya dinyatakan sebagai offset relatif dari awal berkas.
> **Relokasi (*Relocation*)** adalah proses penyesuaian matematis yang dilakukan oleh *linker* dan *loader* untuk mengikat alamat memori relatif tersebut ke alamat fisik/virtual aktual tempat program dimuat di RAM.

Hubungan pemetaan alamat relokasi dapat diformulasikan secara matematis:
$$	ext{Alamat Memori Aktual} = 	ext{Offset Relatif Program} + 	ext{Base Address}$$
Di mana:
- $	ext{Alamat Memori Aktual}$: Alamat fisik atau alamat virtual absolut tempat CPU melakukan fetch instruksi atau manipulasi data di memori utama.
- $	ext{Offset Relatif Program}$: Jarak offset biner instruksi atau variabel dari awal segmen kode (`.text`) atau segmen data (`.data`) di berkas objek.
- $	ext{Base Address}$: Alamat awal segmen memori yang dialokasikan oleh sistem operasi dan loader untuk proses tersebut.

**Resolusi Simbol (*Symbol Resolution*)**:
Kompilator mencatat semua simbol fungsi dan variabel global di dalam *symbol table*. Jika berkas `main.c` memanggil fungsi `sin()` yang didefinisikan di pustaka matematika eksternal, kompilator meninggalkan referensi tak terdefinisi (*unresolved reference*). *Linker* bertanggung jawab menelusuri pustaka `libm.a` atau `libm.so`, mencocokkan nama simbol, menyalin kode atau menyisipkan stub penunjuk, dan menambal offset instruksi lompatan (*jump instruction target*).

### 7.3 Penautan Statis vs Penautan Dinamis (Dynamically Linked Libraries - DLL / .so)

Sistem komputasi modern mengadopsi evolusi penting dari penautan statis ke penautan dinamis:

```
+-----------------------------------+-----------------------------------+
|     Penautan Statis (Static)      |     Penautan Dinamis (Dynamic)    |
+-----------------------------------+-----------------------------------+
| Pustaka disalin utuh ke executable| Hanya stub/referensi simbolik     |
| Ukuran berkas biner membengkak    | Ukuran berkas biner sangat kecil  |
| Boros memori (duplikasi di RAM)   | Efisien (dimuat sekali ke memori) |
| Pembaruan butuh kompilasi ulang   | Pembaruan modul modular & instan  |
+-----------------------------------+-----------------------------------+
```

- **Pustaka Tertaut Dinamis (*Dynamically Linked Libraries - DLL / Shared Objects .so*)**:
  Alih-alih menyalin kode pustaka ke dalam setiap berkas eksekusi biner, *linker* dinamis hanya menyematkan informasi penunjuk simbolik (*symbolic dynamic reference*).
- **Mekanisme Pemuatan Waktu Nyata (*Load-on-Demand*)**:
  Saat program pertama kali dijalankan, *dynamic linker/loader* sistem operasi memuat pustaka bersama (seperti `libc.so` atau `kernel32.dll`) ke dalam memori fisik. Jika ada sepuluh program berbeda yang menggunakan versi pustaka yang sama, pustaka tersebut **hanya dimuat satu kali ke memori fisik (*loaded once into memory*)** dan dipetakan bersama (*shared memory pages*) ke ruang alamat virtual masing-masing proses.

Format berkas eksekusi biner terstandarisasi—seperti **ELF** (*Executable and Linkable Format*) pada Linux dan UNIX, **PE** (*Portable Executable*) pada Windows, serta **Mach-O** pada macOS—memuat header metadata terstruktur sehingga loader kernel memahami secara persis di mana segmen kode, data, dan tabel relokasi harus diletakkan.

---
## 8. Portabilitas Perangkat Lunak dan Application Binary Interface (ABI)

### 8.1 Faktor Keterikatan Aplikasi Terhadap Sistem Operasi Spesifik

Aplikasi yang dikompilasi pada satu sistem operasi umumnya tidak dapat langsung dieksekusi pada sistem operasi lain. Keterikatan spesifik (*OS-specific nature*) ini disebabkan oleh tiga determinan arsitektural:

1. **Format Berkas Biner Eksekusi yang Berbeda**:
   Header berkas biner Linux (ELF) memiliki struktur magis (*magic numbers*), tabel segmen, dan informasi pemuatan yang sama sekali tidak kompatibel dengan header berkas biner Windows (PE) atau macOS (Mach-O). Loader Windows tidak akan mampu menginterpretasikan tata letak berkas biner Linux.
2. **Nomor dan Semantik Panggilan Sistem yang Unik**:
   Setiap kernel menetapkan konvensi nomor indeks panggilan sistemnya sendiri. Sebagai contoh, instruksi panggilan sistem dengan nomor 1 pada Linux x86-64 merepresentasikan `sys_write`, sedangkan pada sistem operasi FreeBSD atau Windows, nomor 1 dapat merepresentasikan layanan yang sepenuhnya berbeda.
3. **Struktur Data dan Arsitektur CPU yang Berbeda**:
   Cara representasi parameter, batas ukuran tipe data primitif, serta tata letak memori struktur data (*data alignment and packing*) bervariasi antar sistem operasi dan arsitektur perangkat keras mikroprosesor.

### 8.2 Perbedaan Fundamental API vs Application Binary Interface (ABI)

> [!important] Komparasi Krusial: API vs ABI
> - **API (*Application Programming Interface*)**:
>   Mendefinisikan antarmuka komunikasi perangkat lunak pada **tingkat kode sumber (*source code level*)**. Menentukan nama fungsi, tipe parameter masukan, dan tipe nilai kembali. Menjamin **portabilitas kode sumber (*source code portability*)** melalui rekompilasi.
> - **ABI (*Application Binary Interface*)**:
>   Mendefinisikan antarmuka komunikasi perangkat lunak pada **tingkat kode mesin dan biner (*binary and machine level*)**. Menentukan konvensi pemanggilan fungsi (*calling convention*—register mana yang menampung argumen pertama, kedua, dll.), lebar bit tipe data, penyelarasan struktur data di memori (*memory alignment/padding*), mekanisme penanganan stack frame, tata letak format berkas objek, serta instruksi trap sistem operasi pada arsitektur perangkat keras fisik tertentu. Menjamin **portabilitas biner (*binary compatibility*)**.

### 8.3 Strategi Portabilitas Aplikasi Lintas Sistem Operasi

Terdapat tiga strategi rekayasa perangkat lunak untuk mencapai portabilitas multi-sistem operasi (*multi-operating system applications*):

1. **Bahasa Terinterpretasi (*Interpreted Languages*)**:
   Kode program ditulis dalam bahasa skrip tingkat tinggi (seperti Python, Ruby, PHP, JavaScript). Pengembang mendistribusikan berkas skrip kode sumber murni. Sistem operasi target menyediakan program penafsir (*interpreter*) spesifik OS yang mengeksekusi instruksi skrip tersebut secara langsung.
2. **Mesin Virtual Berbasis Bytecode (*Virtual Machine Languages*)**:
   Bahasa pemrograman seperti Java atau C# dikompilasi menjadi representasi instruksi perantara yang netral terhadap perangkat keras, yaitu **bytecode**. Aplikasi berjalan di atas mesin virtual (*Java Virtual Machine - JVM* atau *.NET Common Language Runtime - CLR*). Selama mesin virtual terpasang pada OS target, berkas biner bytecode (`.class` atau `.jar`) dapat dieksekusi secara identik di semua platform.
3. **Rekompilasi Mandiri Berbasis Bahasa Standar**:
   Kode sumber ditulis menggunakan bahasa pemrograman standar (seperti C atau C++) yang secara ketat mematuhi pustaka standar industri (seperti POSIX API). Kode sumber yang sama dikompilasi ulang secara terpisah menggunakan kompilator spesifik di setiap target OS untuk menghasilkan biner yang sesuai dengan ABI masing-masing sistem.

---
## 9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi

### 9.1 Sasaran Desain: User Goals vs System Goals

Merancang sistem operasi adalah tugas rekayasa perangkat lunak yang sangat kompleks dan tidak memiliki solusi algoritme tunggal yang mutlak (*not a solvable problem*). Pendekatan desain selalu dimulai dengan menetapkan dua kutub tujuan:

1. **Sasaran Pengguna (*User Goals*)**:
   Sistem operasi harus nyaman digunakan (*convenient*), mudah dipelajari (*easy to learn*), andal (*reliable*), aman dari gangguan data (*safe*), dan memiliki responsivitas berkecepatan tinggi (*fast*).
2. **Sasaran Sistem (*System Goals*)**:
   Sistem operasi harus mudah dirancang (*easy to design*), mudah diimplementasikan, mudah dirawat dan diperbarui (*maintainable*), serta fleksibel, efisien dalam konsumsi sumber daya, dan bebas dari galat kritis (*error-free*).

### 9.2 Prinsip Pemisahan Kebijakan (Policy) dan Mekanisme (Mechanism)

> [!important] Prinsip Emas Rekayasa Sistem Operasi: Policy vs Mechanism
> - **Mekanisme (*Mechanism*)**: Menentukan **Bagaimana (*How*)** suatu pekerjaan atau fungsi teknis dijalankan.
> - **Kebijakan (*Policy*)**: Menentukan **Apa (*What*)** keputusan yang harus diambil dan parameter apa yang harus diterapkan.

**Studi Kasus Pewaktu (*Timer Hardware*)**:
- **Mekanisme**: Perangkat keras CPU menyediakan register pewaktu (*interval timer*) yang menghitung mundur siklus detak jam dan memicu interupsi listrik ke prosesor saat nilai hitungan mencapai nol. Mekanisme ini tidak peduli proses apa yang sedang berjalan atau berapa lama proses tersebut telah menggunakan CPU.
- **Kebijakan**: Penjadwal CPU sistem operasi memutuskan bahwa setiap proses dalam kategori prioritas interaktif diberikan kuantum waktu sebesar $10	ext{ ms}$, sedangkan proses latar belakang diberikan $50	ext{ ms}$.
- **Signifikansi Arsitektural**: Pemisahan mekanisme dari kebijakan memberikan fleksibilitas perancangan maksimal. Administrator sistem atau pengembang dapat mengubah kebijakan alokasi sumber daya kapan saja tanpa perlu merancang ulang atau mengubah sirkuit perangkat keras dan rutin mekanisme dasar.

### 9.3 Bahasa Implementasi Kernel dan Konsep Emulasi Perangkat Keras

Evolusi bahasa pemrograman sistem operasi mencerminkan pergeseran trade-off antara kecepatan eksekusi mentah dan portabilitas kode:
- **Era Awal**: Seluruh sistem operasi ditulis secara manual menggunakan bahasa rakitan (*Assembly language*). Sangat cepat dan efisien, tetapi terikat mati pada arsitektur CPU tertentu dan hampir mustahil di-porting ke mikroprosesor lain.
- **Era Transisi**: Penggunaan bahasa pemrograman sistem tingkat menengah seperti Algol dan PL/1.
- **Era Modern**: Inti kernel ditulis dalam bahasa **C** dan **C++**. Tingkat terendah yang memanipulasi register CPU spesifik (seperti bootloader, penanganan interupsi, dan *context switching*) tetap diimplementasikan dalam bahasa Assembly ringkas. Bagian tubuh utama kernel ditulis dalam C, sedangkan program sistem dan utilitas pendukung ditulis dalam C, C++, Python, atau skrip shell.
- **Emulasi (*Hardware Emulation*)**:
  Ketika suatu sistem operasi atau biner aplikasi dirancang untuk arsitektur CPU tertentu (misalnya x86) tetapi harus dijalankan di atas CPU yang sama sekali berbeda (misalnya ARM), perangkat lunak emulator menerjemahkan setiap instruksi mesin target ke dalam instruksi mesin lokal secara dinamis. Emulasi memungkinkan kompatibilitas lintas arsitektur, namun menimbulkan penalti penurunan kecepatan komputasi.

---

### 9.4 Struktur Sederhana (Simple Structure): MS-DOS

Pada masa awal mikrokomputer, sistem operasi dirancang untuk perangkat keras yang sangat terbatas (memori RAM di bawah $640	ext{ KB}$ dan CPU tanpa dukungan dual-mode protection). Contoh klasik arsitektur ini adalah **MS-DOS**.

```
+-----------------------------------+
|         Program Aplikasi          |
+-----------------------------------+
|     Driver Perangkat Residen      |
+-----------------------------------+
|             MS-DOS                |
+-----------------------------------+
|             ROM BIOS              |
+-----------------------------------+
```

- **Karakteristik**: Tidak memiliki struktur modular formal. Batas antara antarmuka aplikasi, sistem operasi, dan perangkat keras sangat kabur.
- **Kerentanan Fatal**: Program aplikasi memiliki akses langsung ke rutin ROM BIOS dan register perangkat keras fisik. Kesalahan biner atau virus pada program pengguna dapat menimpa kode sistem operasi di memori utama, mengakibatkan kegagalan total sistem (*system crash*).

---

### 9.5 Struktur Monolitik Murni (Monolithic Structure): Original UNIX

Arsitektur sistem operasi UNIX generasi awal dirancang dengan struktur monolitik yang membagi sistem menjadi dua bagian utama: program sistem (*systems programs*) dan **kernel**.

![[so-bab2-traditional-unix-system-structure-14.png]]

> [!info] **Dekonstruksi Analitis Diagram: Arsitektur Tradisional UNIX**
> Diagram di atas mendekomposisi struktur hierarki sistem operasi UNIX tradisional:
> 1. **Ranah Pengguna (*The Users*)**: Berinteraksi melalui shell, utilitas baris perintah, kompilator, penafsir, dan pustaka sistem.
> 2. **Batas Antarmuka System Call**: Menjadi batas demarkasi tegas pemisah antara ruang pengguna dan ruang kernel.
> 3. **Inti Kernel Monolitik**: Menyatukan seluruh fungsionalitas sistem operasi ke dalam **satu ruang alamat memori tunggal**:
>    - Penanganan sinyal, sistem I/O karakter, dan driver terminal.
>    - Manajemen sistem berkas, sistem I/O blok pertukaran (*swapping block I/O*), dan driver diska/pita magnetik.
>    - Penjadwalan CPU, penggantian halaman (*page replacement*), *demand paging*, dan memori virtual.
> 4. **Batas Antarmuka Hardware Kernel**: Berinteraksi langsung dengan pengontrol periferal (pengendali terminal, perangkat diska, dan pengontrol memori fisik).
> 
> **Kelebihan dan Kekurangan Struktur Monolitik**:
> - **Kelebihan**: Kinerja sangat tinggi (*exceptional performance*). Komunikasi dan transfer data antar subsistem internal (misal dari sistem berkas ke penjadwal CPU) dilakukan melalui pemanggilan fungsi memori langsung tanpa *overhead* pengalihan konteks (*no IPC/context-switching overhead*).
> - **Kekurangan**: Kompleksitas kolosal dan kerapuhan isolasi. Karena semua komponen berjalan di ruang alamat kernel yang sama dengan hak istimewa penuh, bug kecil pada satu driver periferal dapat merusak memori kernel dan menjatuhkan seluruh sistem (*kernel panic*).

---

### 9.6 Struktur Monolitik Modular Modern: Linux System Structure

Sistem operasi Linux modern mengadopsi evolusi dari struktur monolitik tradisional dengan menyematkan kapabilitas modularitas dinamis (*monolithic plus modular design*).

![[so-bab2-linux-system-structure-15.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Sistem Linux**
> - **Lapisan Pengguna**: Aplikasi pengguna memanfaatkan pustaka standar C (`glibc standard c library`) untuk menerbitkan permintaan layanan.
> - **System-Call Interface**: Menyediakan lapisan abstraksi tunggal yang memfilter dan meneruskan panggilan dari aplikasi ke subsistem kernel internal.
> - **Subsistem Kernel Paralel Terintegrasi**:
>   - Subsistem Berkas: Virtual File System (*VFS*) dan driver sistem berkas konkret (ext4, XFS, Btrfs).
>   - Subsistem Jaringan: Tumpukan protokol jaringan (*TCP/IP, UDP, Sockets*).
>   - Subsistem Komputasi: Penjadwal CPU (*CPU Scheduler*) dan pengelola memori virtual (*Memory Manager*).
>   - Subsistem Perangkat: Penanganan perangkat blok (*block devices*) dan karakter (*character devices*).
> - **Lapisan Driver Perangkat (*Device Drivers*)**: Mengabstraksikan antarmuka perangkat keras fisik melalui modul-modul driver yang dapat dimuat secara dinamis.

---

### 9.7 Pendekatan Berlapis (Layered Approach)

Pendekatan berlapis mencoba mengatasi kerapuhan monolitik dengan menerapkan modularitas hierarkis yang ketat.

![[so-bab2-layered-approach-architecture-16.png]]

> [!info] **Dekonstruksi Analitis Diagram: Pendekatan Berlapis (Layered Approach)**
> - **Prinsip Lingkaran Konsentris**: Sistem operasi dibagi menjadi sejumlah lapisan tingkatan (*levels*), mulai dari **Lapisan 0 (Layer 0: Hardware)** di inti terdalam, hingga **Lapisan N (Layer N: User Interface)** di lingkaran terluar.
> - **Aturan Akses Fungsional**: Setiap lapisan $M$ hanya diizinkan memanggil fungsi dan layanan yang disediakan oleh lapisan tepat di bawahnya ($M-1$). Lapisan tidak boleh melewati lapisan lain atau memanggil lapisan di atasnya.
> - **Keunggulan**: Kemudahan verifikasi, debugging, dan pemeliharaan sistem. Lapisan pertama dapat diuji secara independen di atas perangkat keras; setelah terbukti bebas galat, lapisan kedua dapat dibangun di atasnya.
> - **Kelemahan**:
>   1. Sangat sulit mendefinisikan pembagian fungsionalitas lapisan secara bersih (misalnya: apakah driver diska cadangan untuk memori virtual harus berada di bawah atau di atas manajer memori virtual?).
>   2. Penurunan efisiensi performa (*performance traversal overhead*). Panggilan I/O dari antarmuka pengguna harus melewati puluhan lapisan perantara sebelum menyentuh perangkat keras.

---

### 9.8 Arsitektur Mikrokernel (Microkernel Structure): Mach

Arsitektur mikrokernel merevolusi desain sistem operasi dengan filosofi minimalisme kernel radikal: **memindahkan sebanyak mungkin fungsionalitas keluar dari kernel ke dalam ruang pengguna (*moves as much from the kernel into user space*)**. Pelopor utama arsitektur ini adalah sistem operasi **Mach** yang dikembangkan di Carnegie Mellon University.

![[so-bab2-microkernel-system-structure-17.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Sistem Mikrokernel**
> - **Pemisahan Ruang Eksekusi**:
>   - **Ruang Pengguna (*User Mode*)**: Subsistem yang secara tradisional berada di dalam kernel—seperti **program aplikasi (*application program*)**, **sistem berkas (*file system*)**, dan **driver perangkat (*device driver*)**—dikeluarkan dan dijalankan sebagai proses pengguna biasa dengan hak terbatas.
>   - **Ruang Kernel (*Kernel Mode*)**: Mikrokernel hanya mempertahankan fungsi paling esensial yang mutlak diperlukan untuk mengoperasikan perangkat keras:
>     1. **Komunikasi Antar-Proses (*Interprocess Communication - IPC*)**.
>     2. **Manajemen Memori Dasar (*Memory Management*)**.
>     3. **Penjadwalan CPU Tingkat Rendah (*CPU Scheduling*)**.
> - **Mekanisme Penerusan Pesan (*Message Passing*)**:
>   Aplikasi pengguna tidak memanggil sistem berkas secara langsung; alih-alih, aplikasi mengirim pesan (*message*) ke mikrokernel. Mikrokernel meneruskan pesan tersebut ke proses server sistem berkas di user mode via IPC, menerima balasannya, dan mengirimkannya kembali ke aplikasi pengguna.
> 
> **Evaluasi Komparatif Mikrokernel:**
> - **Keuntungan (*Benefits*)**:
>   - **Kemudahan Ekstensibilitas (*Easier to extend*)**: Penambahan layanan baru cukup dilakukan dengan membuat proses pengguna baru tanpa perlu mengubah kode sumber kernel.
>   - **Portabilitas Tinggi (*Easier to port*)**: Karena ukuran kode kernel sangat ringkas, penyesuaian ke arsitektur prosesor baru jauh lebih cepat.
>   - **Keandalan dan Keamanan Unggul (*More reliable and secure*)**: Jika server sistem berkas atau driver kartu grafis mengalami kegagalan/crash fatal, proses tersebut mati terisolasi di user space tanpa meruntuhkan mikrokernel. Sistem dapat me-restart driver tersebut secara otomatis.
> - **Kelemahan (*Detriments*)**:
>   - **Penalti Performa (*Performance overhead*)**: Pertukaran pesan antar proses user space membutuhkan switching konteks ganda (*double context switch* dari user mode $	o$ kernel mode $	o$ server user mode $	o$ kernel mode $	o$ client user mode) dan penyalinan data memori yang menurunkan throughput sistem.

---

### 9.9 Modul Kernel Terpemuat (Loadable Kernel Modules - LKM)

Pendekatan modern paling sukses yang diadopsi oleh Linux, Solaris, dan FreeBSD adalah **Modul Kernel Terpemuat (*Loadable Kernel Modules - LKMs*)**.

- **Prinsip Kerja Berorientasi Objek**: Kernel menyediakan inti monolitik ringan (*core kernel*). Komponen tambahan—seperti driver perangkat periferal baru, protokol sistem berkas baru (misal ZFS), atau filter jaringan—dikompilasi sebagai berkas modul biner mandiri (`.ko` pada Linux).
- **Pemuatan Waktu Nyata (*Dynamic Loading on Demand*)**: Modul hanya dimuat ke dalam memori kernel saat perangkat keras dicolokkan atau layanan diaktifkan, dan dapat dibongkar (*unloaded*) saat tidak lagi diperlukan tanpa harus me-reboot mesin.
- **Sintesis Arsitektural**: LKM menggabungkan keunggulan modularitas dan fleksibilitas pendekatan berlapis dengan efisiensi pemanggilan fungsi langsung struktur monolitik.

---

### 9.10 Arsitektur Sistem Hibrida (Hybrid Systems): macOS, iOS, dan Android

Sistem operasi komersial modern hampir tidak pernah menerapkan satu arsitektur secara murni; mereka menggabungkan elemen monolitik, mikrokernel, dan modular ke dalam **Sistem Hibrida (*Hybrid Systems*)** untuk menyeimbangkan performa, keamanan, dan pengalaman pengguna.

#### 1. Arsitektur Apple macOS dan iOS
Sistem operasi Apple mengombinasikan antarmuka visual canggih di tingkat atas dengan fondasi kernel hibrida bersertifikasi di tingkat bawah.

![[so-bab2-macos-ios-architecture-layers-18.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Lapisan macOS dan iOS**
> - **Applications**: Perangkat lunak aplikasi yang dieksekusi pengguna.
> - **User Experience**: Antarmuka grafis *Aqua* (pada macOS) atau *SpringBoard/Cocoa Touch* (pada iOS) untuk manipulasi visual langsung.
> - **Application Frameworks**: Lingkungan pengembangan berbasis Cocoa, Cocoa Touch, dan Swift UI yang menyediakan pustaka objek tingkat tinggi.
> - **Core Frameworks**: Kerangka kerja komputasi multimedia, grafik (Metal, OpenGL), komputasi audio, dan jaringan inti.
> - **Kernel Environment (Darwin)**: Subsistem inti sistem operasi sumber terbuka Apple.

Arsitektur internal dari lingkungan kernel **Darwin** didekonstruksi secara terperinci pada diagram berikut:

![[so-bab2-darwin-kernel-architecture-19.png]]

> [!info] **Dekonstruksi Analitis Diagram: Arsitektur Kernel Darwin**
> - **Antarmuka Pustaka (*Library Interface*)**: Menerima panggilan dari aplikasi pengguna dan membaginya ke dua jalur pemrosesan:
>   - Jalur *Mach Traps*: Meneruskan panggilan berorientasi IPC, tugas mikrokernel, dan manajemen memori.
>   - Jalur *BSD (POSIX) System Calls*: Meneruskan panggilan sistem operasi terstandarisasi POSIX (berkas, soket, sinyal, proses).
> - **Integrasi Mach Kernel & BSD**:
>   - Inti **Mach**: Menangani primitif terendah: penjadwalan thread (*thread scheduling*), komunikasi pesan antar-proses (*IPC*), dan perlindungan memori virtual.
>   - Lapisan **BSD**: Menyediakan model perizinan berkas POSIX, jaringan TCP/IP, model proses Unix, dan manajemen kredensial keamanan.
> - **Subsistem Driver I/O Kit dan Kexts**:
>   - *IOKit*: Kerangka kerja berorientasi objek C++ untuk penulisan driver perangkat keras interaktif.
>   - *Kernel Extensions (kexts)*: Modul kernel yang dapat dimuat secara dinamis saat runtime.

#### 2. Arsitektur Google Android
Android adalah tumpukan perangkat lunak sumber terbuka (*open source software stack*) yang dikembangkan oleh Open Handset Alliance (dipimpin oleh Google) untuk perangkat seluler.

![[so-bab2-android-system-architecture-20.png]]

> [!info] **Dekonstruksi Analitis Diagram: Android System Architecture**
> Diagram mengilustrasikan tumpukan arsitektur Android dari lapisan teratas hingga perangkat keras:
> 1. **Applications**: Aplikasi Android yang ditulis dalam bahasa Java atau Kotlin.
> 2. **Application Frameworks & Runtime**:
>    - **Android Frameworks**: Manajer aktivitas (*Activity Manager*), penyedia konten (*Content Providers*), manajer tampilan (*View System*), manajer notifikasi.
>    - **ART VM (*Android Runtime*)**: Mesin virtual teroptimasi yang mengeksekusi biner DEX (*Dalvik Executable*) menggunakan teknik kompilasi AOT (*Ahead-Of-Time*) dan JIT (*Just-In-Time*). Menggantikan mesin virtual Dalvik warisan.
>    - **JNI (*Java Native Interface*)**: Jembatan interaksi antara kode Java/Kotlin dan pustaka C/C++ tingkat rendah.
> 3. **Native Libraries**: Pustaka kode C/C++ berkinerja tinggi yang mencakup *SQLite* (basis data), *OpenGL ES* (grafik 3D), *WebKit* (mesin peramban web), *Surface Manager* (komposisi jendela), *SSL* (keamanan kriptografi), dan *Media Framework*.
> 4. **Hardware Abstraction Layer (HAL)**: Menyediakan antarmuka standar C/C++ yang mengabstraksikan kemampuan perangkat keras fisik (seperti kamera, Bluetooth, sensor audio, GPS) ke kerangka kerja aplikasi Java tanpa mengekspos detail driver kernel.
> 5. **Pustaka Bionic**: Implementasi pustaka standar C (`libc`) kustom yang dirancang oleh Google dengan ukuran jejak memori kecil (*small memory footprint*) dan dioptimalkan khusus untuk prosesor perangkat bergerak berkecepatan terbatas.
> 6. **Linux Kernel (Modified)**: Kernel Linux yang dimodifikasi secara ekstensif oleh Google untuk menambahkan:
>    - Manajemen daya agresif (*Wakelocks*) untuk menghemat baterai perangkat bergerak.
>    - Subsistem memori khusus (*Low Memory Killer* - LMK).
>    - Mekanisme komunikasi antar-proses berkecepatan tinggi berbasis memori (*Binder IPC*).

---
## 10. Pembangunan, Booting, Debugging, dan Tuning Performa Sistem Operasi

### 10.1 Alur Pembangunan Kernel Linux dari Kode Sumber

Sistem operasi dirancang untuk dapat dikonfigurasi dan dikompilasi ulang sesuai kebutuhan arsitektur perangkat keras spesifik. Alur pembangunan kernel Linux dari kode sumber (*building an OS from scratch*) melibatkan urutan instruksi standar:

1. **Unduh Kode Sumber**: Mengambil arsip kode sumber resmi kernel Linux dari portal `http://www.kernel.org`.
2. **Konfigurasi Kernel (`make menuconfig`)**:
   Menjalankan antarmuka menu berbasis teks (menggunakan pustaka ncurses) untuk memilih subsistem yang akan diaktifkan, dinonaktifkan, atau dikompilasi sebagai modul terpisah (`[*] Built-in`, `[M] Module`, `[ ] Excluded`). Konfigurasi disimpan ke berkas `.config`.
3. **Kompilasi Citra Kernel Utama (`make`)**:
   Proses kompilasi memproses berkas sumber C dan Assembly menjadi berkas biner kernel terkompresi yang siap di-*boot*, bernama **`vmlinuz`** (*virtual memory Linux gzip compressed*).
4. **Kompilasi Modul Terpisah (`make modules`)**:
   Mengompilasi seluruh driver dan modul terpemuat yang ditandai dengan opsi `[M]`.
5. **Instalasi Modul (`make modules_install`)**:
   Menyalin berkas objek modul biner (`.ko`) ke dalam direktori target sistem, biasanya di `/lib/modules/$(uname -r)/`.
6. **Instalasi Citra Kernel Baru (`make install`)**:
   Menyalin biner `vmlinuz`, membuat citra RAM disk awal (*initramfs / initrd*), menyalin berkas pemetaan simbol `System.map` ke direktori `/boot/`, serta memperbarui konfigurasi bootloader GRUB.

### 10.2 Mekanisme Booting Sistem: BIOS vs UEFI dan Peran Bootloader GRUB

Proses inisialisasi awal saat komputer pertama kali dinyalakan (*power-on*) berlangsung secara bertahap melalui mekanisme deterministik perangkat keras:

```
+----------------+      +------------------+      +----------------+      +----------------+
|  Power-On CPU  | ---> |   BIOS / UEFI    | ---> |   Bootloader   | ---> |  Kernel Linux  |
| (Reset Vector) |      | (POST & HW Init) |      |  (GRUB Stage)  |      |   (PID 1 Init) |
+----------------+      +------------------+      +----------------+      +----------------+
```

1. **Inisialisasi Daya dan Reset Vektor**:
   Saat daya listrik dialirkan ke motherboard, register CPU di-reset. Program Counter ($PC$) secara otomatis diarahkan ke alamat memori fisik tetap (*fixed memory location*) di ROM/EEPROM tempat kode **Bootstrap Loader** atau firmware sistem disimpan.
2. **Firmware Sistem: BIOS vs UEFI**:
   - **BIOS (*Basic Input/Output System*)**: Firmware warisan 16-bit. Membaca sektor pertama disk ($512	ext{ byte}$) yang disebut **Master Boot Record (MBR)**. Kode *boot block* kecil di MBR memuat sisa kode bootloader dari partisi disk. Keterbatasan: Hanya mendukung kapasitas disk hingga $2	ext{ TB}$ dan maksimal 4 partisi primer.
   - **UEFI (*Unified Extensible Firmware Interface*)**: Standar firmware modern 32/64-bit. Menggantikan BIOS dengan arsitektur mandiri yang mampu membaca sistem berkas (FAT32) langsung dari partisi sistem EFI (*EFI System Partition - ESP*), mendukung skema partisi **GPT** (*GUID Partition Table*) hingga kapasitas jutaan terabyte, serta mendukung verifikasi keamanan kriptografi *Secure Boot*.
3. **Peran Bootloader (GRUB)**:
   Program bootloader tingkat lanjut—seperti **GRUB** (*Grand Unified Bootloader*) pada Linux—memberikan menu antarmuka bagi pengguna untuk memilih sistem operasi atau versi kernel yang diinginkan dari berbagai disk dan partisi, serta melewatkan parameter booting (seperti *single-user mode* untuk pemulihan darurat).
4. **Pemuatan Kernel & Eksekusi PID 1**:
   Bootloader memuat citra kernel `vmlinuz` dan `initramfs` ke dalam RAM, lalu mengalihkan kendali eksekusi CPU ke titik masuk kernel. Kernel menginisialisasi tabel deskriptor interupsi, manajemen memori virtual, mendeteksi perangkat keras, memasang sistem berkas akar (*root filesystem*), dan mengeksekusi proses pengguna perdana sistem: **`systemd`** atau `/sbin/init` (Process ID = 1).

---

### 10.3 Debugging Sistem Operasi: Log Files, Core Dump, dan Crash Dump

Debugging sistem operasi mencakup pencarian dan perbaikan galat (*bugs*) serta penyetelan efisiensi sumber daya (*performance tuning*).

Sistem operasi menghasilkan tiga kelas berkas diagnostik utama saat terjadi anomali:
1. **Berkas Log (*Log Files*)**: Berkas teks terstruktur yang mencatat peristiwa berkala dan peringatan sistem (misalnya `/var/log/syslog`, `/var/log/messages`, atau *Windows Event Log*).
2. **Core Dump File**: Ketika sebuah program aplikasi pengguna mengalami kegagalan fatal (*fatal crash* seperti kesalahan pengaksesan memori *Segmentation Fault / SIGSEGV*), sistem operasi menangkap dan menyimpan seluruh kondisi memori proses tersebut (*process memory snapshot*) ke sebuah berkas biner bernama **core dump**. Berkas ini dapat dibuka oleh debugger seperti `gdb` untuk merekonstruksi posisi baris kode dan *stack frame* penyebab kegagalan.
3. **Crash Dump File**: Ketika sistem operasi itu sendiri mengalami kegagalan internal yang tidak dapat dipulihkan (*unrecoverable kernel failure*—dikenal sebagai **Kernel Panic** pada UNIX/Linux atau **Blue Screen of Death / BSOD** pada Windows), kernel menyalin seluruh isi memori fisik (*kernel memory snapshot*) ke penyimpanan sekunder sebelum sistem terhenti total. Berkas ini digunakan oleh insinyur sistem untuk mengidentifikasi driver atau pointer kernel yang korup.

---

### 10.4 Hukum Brian Kernighan dalam Kompleksitas Debugging

Tantangan intelektual dalam melakukan debugging sistem operasi diungkapkan secara filosofis oleh Brian Kernighan melalui postulat terkenalnya:

> [!important] Hukum Kernighan (Kernighan's Law)
> $$	ext{"Debugging is twice as hard as writing the code in the first place. Therefore, if you write the code as cleverly as possible, you are, by definition, not smart enough to debug it."}$$
> 
> *(Melakukan debugging dua kali lebih sulit daripada menulis kodenya pertama kali. Oleh karena itu, jika Anda menulis kode secerdik/serumit mungkin, secara definisi Anda tidak cukup pintar untuk mencari bug di dalamnya.)*

**Interpretasi Rekayasa Perangkat Lunak:**
Dalam konteks perancangan sistem operasi, kode kernel harus ditulis dengan arsitektur yang **sederhana, modular, transparan, dan mudah dibaca**, bukan penuh dengan trik mikro-optimasi yang rumit (*clever code*). Kompleksitas kode yang tinggi berkorelasi eksponensial terhadap waktu dan kesulitan dalam mengisolasi galat konkurensi atau *race condition* di lingkungan kernel multi-core.

---

### 10.5 Penyetelan Performa (Performance Tuning) dan Pemantauan Sumber Daya

Tujuan utama **Penyetelan Performa (*Performance Tuning*)** adalah mengidentifikasi dan mengeliminasi leher botol (*bottlenecks*) sistem—yaitu komponen perangkat keras atau perangkat lunak yang membatasi throughput keseluruhan komputasi.

Sistem operasi menyediakan kakas pemantau visual dan statistik untuk mengukur perilaku sistem secara real-time (seperti utilitas `top`, `htop`, `vmstat` pada Linux, atau *Task Manager* pada Windows).

![[so-bab2-windows-task-manager-performance-21.png]]

> [!info] **Dekonstruksi Analitis Gambar: Windows Task Manager Performance Tuning**
> Tangkapan layar memperlihatkan metrik perilaku sistem secara komprehensif pada antarmuka *Task Manager*:
> - **Grafik Utilisasi CPU Waktu Nyata**: Sumbu horizontal merepresentasikan jendela waktu $60	ext{ detik}$, sedangkan sumbu vertikal menunjukkan persentase utilisasi komputasi ($0 - 100\%$). Terlihat lonjakan aktivitas intermiten dengan utilisasi rata-rata saat ini sebesar $14\%$.
> - **Karakteristik Fisik Perangkat Keras**: Prosesor Intel Core i5-2520M @ $2.50	ext{ GHz}$, frekuensi dinamis saat ini $1.65	ext{ GHz}$, memiliki $1	ext{ Soket}$, $2	ext{ Core Fisik}$, dan $4	ext{ Logical Processors}$ (*Hyper-Threading*), dengan dukungan virtualisasi aktif (*Hardware Virtualization Enabled*).
> - **Hierarki Cache Mikroprosesor**: Kapasitas L1 cache ($128	ext{ KB}$), L2 cache ($512	ext{ KB}$), dan L3 shared cache ($3.0	ext{ MB}$).
> - **Metrik Beban Multitasking Sistem**:
>   - Jumlah proses aktif (*Processes*): $112	ext{ proses}$.
>   - Jumlah thread aktif (*Threads*): $1.550	ext{ threads}$.
>   - Jumlah objek kontrol (*Handles*): $49.904	ext{ handles}$.
>   - Waktu aktif tanpa henti (*Up time*): $143	ext{ hari, } 08:39:26$.

---

### 10.6 Penelusuran Peristiwa Berkelanjutan (Tracing)

Berbeda dengan pemantauan berbasis rata-rata berkala (*profiling by periodic sampling*), **Penelusuran (*Tracing*)** mengumpulkan data rekaman runtun waktu (*event trace*) untuk setiap kali peristiwa spesifik terjadi (misalnya setiap kali sebuah instruksi panggilan sistem dieksekusi).

Kakas Penelusuran Esensial pada Lingkungan UNIX/Linux:
- **`strace`**: Merekam dan menampilkan setiap panggilan sistem yang dipanggil oleh suatu proses pengguna, lengkap dengan nilai argumen masukan dan kode kembaliannya. Sangat berguna untuk mendiagnosis mengapa aplikasi gagal membuka berkas atau mendadak berhenti.
- **`gdb` (*GNU Debugger*)**: Kakas debugger tingkat kode sumber untuk menetapkan breakpoint, memeriksa isi register dan memori variabel, serta menelusuri eksekusi instruksi per instruksi (*single-stepping*).
- **`perf`**: Kumpulan kakas profiler performa subsistem Linux berbasis *Hardware Performance Counters* (PMU) untuk mengukur *cache misses*, *branch mispredictions*, dan fungsi kernel yang paling banyak menyerap siklus clock.
- **`tcpdump`**: Kakas penelusur paket data jaringan (*packet sniffer*) untuk menangkap dan menganalisis aliran lalu lintas paket protokol TCP/IP.

---

### 10.7 Observabilitas Tingkat Lanjut: BPF Compiler Collection (BCC) dan eBPF

Mendiagnosis interaksi rumit antara kode di ruang pengguna dan subsistem internal kernel secara tradisional sangat sulit dan berisiko tinggi. Memodifikasi kernel atau memuat driver instrumentasi kustom dapat memicu ketidakstabilan sistem.

Revolusi observabilitas modern hadir melalui teknologi **eBPF (*Extended Berkeley Packet Filter*)** dan perkakas **BCC (*BPF Compiler Collection*)**. eBPF menyediakan mesin virtual mini terverifikasi di dalam kernel (*in-kernel verified virtual machine*) yang memungkinkan eksekusi program penelusuran secara dinamis, aman, dan berkinerja tinggi tanpa perlu mengompilasi ulang kernel.

Salah satu contoh utilitas BCC adalah `disksnoop.py` yang melacak latensi setiap operasi transfer I/O diska fisik:
$$	ext{Latensi I/O} = T_{	ext{selesai}} - T_{	ext{permintaan}}$$
Di mana $T_{	ext{selesai}}$ adalah stempel waktu saat pengendali disk mengirimkan sinyal interupsi penyelesaian, dan $T_{	ext{permintaan}}$ adalah saat panggilan I/O pertama kali dimasukkan ke antrean blok driver.

Peta komprehensif ekosistem perkakas penelusuran BCC/eBPF terhadap seluruh subsistem kernel Linux disajikan pada diagram arsitektur berikut:

![[so-bab2-linux-bcc-bpf-tracing-tools-22.png]]

> [!info] **Dekonstruksi Analitis Diagram: Linux bcc/BPF Tracing Tools Architecture**
> Diagram di atas memetakan spesialisasi puluhan kakas penelusuran BCC secara tepat ke setiap lapisan arsitektur sistem operasi Linux:
> 1. **Lapisan Aplikasi & Runtime Bahasa (`Applications`)**:
>    - `ucalls`, `uflow`: Menganalisis pemanggilan fungsi pada bahasa tingkat tinggi (C, Java, Node.js, PHP, Python, Ruby).
>    - `execsnoop`: Menelusuri proses baru yang diluncurkan via panggilan `exec()`.
>    - `killsnoop`: Melacak sinyal pemusnahan proses yang dikirim via panggilan `kill()`.
>    - `memleak`: Mendeteksi kebocoran alokasi memori yang belum dibebaskan.
>    - `sslsniff`: Menginspeksi payload data terenkripsi SSL/TLS sebelum dienkripsi oleh pustaka pengguna.
> 2. **Lapisan Pustaka Sistem & System Call Interface**:
>    - `syscount`: Menghitung frekuensi dan latensi pemanggilan setiap nomor panggilan sistem.
>    - `trace`, `argdist`: Melacak argumen fungsi kernel dan menampilkan distribusi statistiknya.
>    - `funccount`, `funclatency`: Mengukur frekuensi dan durasi eksekusi fungsi kernel spesifik.
> 3. **Lapisan Sistem Berkas Virtual (VFS & Block Layer)**:
>    - `opensnoop`: Melacak setiap operasi pembukaan berkas secara real-time.
>    - `filetop`, `fileslower`: Mengidentifikasi berkas yang paling banyak dibaca/ditulis serta mendeteksi operasi berkas yang mengalami keterlambatan abnormal.
>    - Utilitas spesifik berkas: `ext4slower`, `ext4dist`, `xfsdist`, `zfsdist`, `btrfsdist` untuk mengukur latensi I/O sistem berkas lokal.
>    - `biotop`, `biosnoop`, `biolatency`, `bitesize`: Menganalisis operasi I/O blok perangkat diska, ukuran request payload, dan antrean penjadwalan diska.
> 4. **Lapisan Penjadwal CPU & Memori Virtual**:
>    - `runqlat`: Mengukur waktu tunggu proses di antrean eksekusi sebelum mendapatkan giliran CPU (*scheduler run-queue latency*).
>    - `cpudist`: Distribusi penggunaan siklus CPU per proses.
>    - `oomkill`: Menelusuri pemicuan pembunuh proses saat kehabisan memori (*Out-Of-Memory Killer*).
> 5. **Lapisan Jaringan (Sockets, TCP/UDP, IP, Ethernet)**:
>    - `tcpconnect`, `tcpaccept`: Merekam inisiasi dan penerimaan koneksi TCP aktif/pasif.
>    - `tcptop`, `tcplife`: Memantau throughput bandwidth per koneksi dan masa hidup sesi TCP.
>    - `tcpretrans`: Mendeteksi paket data TCP yang mengalami retransmisi akibat kongesti atau paket hilang di jaringan.

---
## 11. Rangkuman Bab 2

### Tujuan & Ruang Lingkup
Bab ini membedah arsitektur struktural sistem operasi modern dari perspektif antarmuka luar dan mekanisme desain dalam. Ruang lingkup materi merentang dari klasifikasi layanan komputasi, ragam antarmuka pengguna (CLI, GUI, Touchscreen), mekanisme formal panggilan sistem (*system calls*), peran rantai alat kompilasi (*linker* dan *loader*), taksonomi arsitektur kernel (monolitik, berlapis, mikrokernel, LKM, dan hibrida), hingga metodologi pembangunan, proses *booting*, penanganan galat (*debugging*), dan observabilitas performa sistem menggunakan teknologi eBPF/BCC.

### Ringkasan per Subbab

#### 1. Layanan Sistem Operasi (Operating System Services)
Sistem operasi menyediakan dua kutub layanan esensial: layanan untuk kenyamanan pengguna (*user interface, program execution, I/O operations, file manipulation, communications, error detection*) dan layanan untuk efisiensi sistem internal (*resource allocation, accounting/logging, protection and security*).

#### 2. Antarmuka Pengguna Sistem Operasi (User Operating-System Interface)
Interaksi difasilitasi oleh tiga paradigma utama: CLI/Shell (mengevaluasi perintah bawaan vs program biner eksternal via `$PATH$`), GUI berbasis *desktop metaphor* yang dipelopori Xerox PARC, serta antarmuka layar sentuh (*touchscreen*) yang mengandalkan gestur fisik kapasitif dan papan ketik virtual.

#### 3. Panggilan Sistem (System Calls) dan API
Panggilan sistem adalah gerbang terprogram untuk meminta layanan berhak istimewa kernel dari ruang pengguna. Pemrogram berinteraksi melalui API standar (Win32, POSIX, Java) demi menjamin portabilitas kode sumber dan menghindari kerumitan teknis instruksi trap tingkat rendah.

#### 4. Implementasi Panggilan Sistem dan Transmisi Parameter
Kernel mengelola panggilan sistem melalui tabel nomor indeks fungsi (*System Call Table*). Parameter diteruskan ke kernel melalui tiga moda: register CPU (tercepat namun terbatas), blok/tabel memori dengan alamat dimuat ke register (fleksibel, standar Linux/Solaris), atau didorong ke tumpukan (*stack*).

#### 5. Taksonomi Jenis-Jenis Panggilan Sistem
Panggilan sistem terbagi ke dalam 6 ranah fungsional: kontrol proses, manajemen berkas, manajemen perangkat, pemeliharaan informasi, komunikasi (*message passing* vs *shared memory*), dan proteksi. Sistem single-tasking (seperti Arduino) memiliki ruang alamat tunggal tanpa proteksi, sedangkan sistem multitasking (seperti FreeBSD) mempartisi memori antara kernel dan proses pengguna melalui mekanisme `fork()` dan `exec()`.

#### 6. Program Sistem dan Layanan Latar Belakang
Program sistem menyediakan lingkungan praktis bagi pengguna dan pengembang aplikasi. Layanan latar belakang (*daemons* / *services*) berjalan persisten di ruang pengguna sejak sistem boot hingga shutdown untuk mengelola tugas terjadwal, peladen jaringan, dan pencatatan log.

#### 7. Mekanisme Kompilasi, Penghubung (Linker), dan Pemuat (Loader)
Transformasi program bergerak dari kode sumber $	o$ berkas objek relokatabel (`.o`) $	o$ biner eksekusi $	o$ citra memori. Linker menyelesaikan resolusi simbol pustaka, sedangkan loader memetakan program ke RAM melalui proses relokasi memori fisik: $	ext{Alamat Fisik} = 	ext{Offset Relatif} + 	ext{Base Address}$. Pustaka dinamis (DLL/`.so`) dimuat hanya sekali ke memori fisik dan digunakan bersama oleh banyak proses.

#### 8. Portabilitas Perangkat Lunak dan ABI
Aplikasi terikat pada OS tertentu akibat perbedaan format berkas biner (ELF vs PE vs Mach-O) dan nomor panggilan sistem. API menjamin portabilitas pada tingkat kode sumber (*source code level*), sedangkan ABI (*Application Binary Interface*) mendefinisikan kompatibilitas biner arsitektur perangkat keras (*calling convention, register mapping, memory alignment*). Portabilitas lintas OS dicapai via interpreter, mesin virtual (JVM bytecode), atau rekompilasi kode sumber standar.

#### 9. Desain, Implementasi, dan Ragam Arsitektur Struktur Sistem Operasi
Prinsip utama desain kernel adalah pemisahan ketat antara **kebijakan (*policy - what*)** dan **mekanisme (*mechanism - how*)**. Kernel berevolusi dari struktur monolitik murni (kinerja tinggi tetapi rapuh), pendekatan berlapis (modular namun lambat), mikrokernel (keamanan dan portabilitas tinggi dengan memindahkan layanan ke ruang pengguna via IPC, namun terbebani overhead context switch), modul kernel terpemuat / LKM (modular dinamis berkecepatan monolitik), hingga arsitektur hibrida modern seperti macOS/iOS (Darwin = Mach + BSD + I/O Kit) dan Android (Linux kernel + HAL + Bionic + ART VM).

#### 10. Pembangunan, Booting, Debugging, dan Tuning Performa
Kernel Linux dapat dikonfigurasi (`make menuconfig`) dan dikompilasi menjadi citra `vmlinuz`. Inisialisasi booting bergerak dari reset vektor CPU $	o$ BIOS/UEFI $	o$ bootloader GRUB $	o$ kernel $	o$ proses init PID 1. Debugging didukung berkas *core dump* dan *crash dump*, dipandu oleh Hukum Kernighan bahwa penulisan kode harus sederhana. Penyetelan performa dan penelusuran memanfaatkan kakas `strace`, `perf`, serta instrumentasi modern eBPF/BCC yang memetakan metrik performa ke seluruh subsistem kernel Linux.

---

### Poin Kunci

> [!important] **Poin-Poin Kritis & Formula Esensial Bab 2**
> 1. **Pemisahan Mode Proteksi**: Panggilan sistem adalah satu-satunya jembatan legal dari *User Mode* ($bit = 1$) ke *Kernel Mode* ($bit = 0$) melalui pemicuan instruksi trap/software interrupt.
> 2. **Metode Transmisi Parameter**: Transmisi via blok tabel memori (standar Linux/Solaris) tidak membatasi ukuran atau kuantitas parameter karena hanya alamat awal blok yang dimuat ke register.
> 3. **Rumus Relokasi Memori**:
>    $$	ext{Alamat Fisik} = 	ext{Offset Relatif Program} + 	ext{Base Address}$$
> 4. **Formula Nilai Kembalian POSIX API `read()`**:
>    $$ssize\_t = egin{cases} > 0 & : 	ext{Byte aktual berhasil dibaca} \ 0 & : 	ext{End of File (EOF)} \ -1 & : 	ext{Galat sistem (periksa variabel } errno	ext{)} \end{cases}$$
> 5. **Dikotomi Filosofis**: **Mekanisme** menentukan *bagaimana* fungsi dijalankan, sedangkan **Kebijakan** menentukan *apa* keputusan alokasi yang diambil.
> 6. **Trade-off Mikrokernel**: Mengorbankan efisiensi performa (*overhead double context switch*) demi meraih keandalan isolasi memori dan kemudahan ekstensibilitas sistem.
> 7. **Hukum Kernighan**: Kerumitan penulisan kode berkorelasi eksponensial terhadap kesulitan debugging; kesederhanaan dan modularitas adalah syarat mutlak keandalan kernel.
> 8. **Observabilitas eBPF/BCC**: Mesin virtual terverifikasi di dalam kernel memungkinkan instrumentasi dinamis real-time tanpa risiko crash atau overhead kompilasi ulang kernel.

---

### Tabel Perbandingan Arsitektur Kernel Sistem Operasi

| Parameter Evaluasi | Monolitik Murni (UNIX Tradisional) | Pendekatan Berlapis (Layered) | Mikrokernel (Mach) | Modul Terpemuat (LKM - Linux) | Arsitektur Hibrida (Darwin / Android) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Lokasi Layanan Sistem** | Seluruh layanan berada di kernel space | Tersebar di layer 0 hingga N | Sebagian besar dipindah ke user space | Inti di kernel, ekstensi dimuat dinamis | Kombinasi terintegrasi multi-subsistem |
| **Mekanisme Komunikasi** | Pemanggilan fungsi langsung (*direct call*) | Melintasi layer berdekatan | Penerusan pesan (*IPC Message Passing*) | Pemanggilan fungsi antarmuka modul | Kombinasi IPC cepat dan direct call |
| **Kinerja / Throughput** | Sangat Tinggi (Maksimal) | Rendah (Overhead traversal layer) | Menengah-Rendah (Overhead context switch) | Sangat Tinggi (Mendekati monolitik murni) | Tinggi (Dioptimalkan per subsistem) |
| **Keandalan & Isolasi** | Rendah (Bug driver dapat memicu panic) | Menengah (Terisolasi per layer) | Sangat Tinggi (Layanan crash terisolasi di user) | Tinggi (Driver bermasalah dapat di-unload) | Tinggi (Crash driver ditangani terpisah) |
| **Fleksibilitas & Ekstensibilitas** | Kaku (Perlu kompilasi ulang seluruh kernel) | Kaku (Sulit restrukturisasi lapisan) | Sangat Fleksibel (Tambah server di user space) | Sangat Fleksibel (Muat/bongkar modul saat runtime) | Fleksibel (Dukungan framework multi-tier) |
| **Contoh Sistem Nyata** | Original UNIX, MS-DOS | THE OS, Venus | Mach, QNX, L4 | Linux modern, Solaris, FreeBSD | macOS, iOS, Android, Windows NT |

---

### Kesimpulan Bab
Setelah mempelajari Bab 2, pembaca diharapkan mampu memahami dekonstruksi struktural sistem operasi modern secara komprehensif: bagaimana panggilan sistem memediasi akses aman ke sumber daya perangkat keras, bagaimana kode sumber ditransformasikan oleh linker dan loader menjadi proses aktif di memori fisik, serta bagaimana mengevaluasi kelebihan dan kekurangan berbagai paradigma arsitektur kernel (monolitik, mikrokernel, LKM, dan hibrida). Penguasaan konsep ini menjadi fondasi mutlak untuk memahami modul-modul lanjutan mengenai manajemen proses, penjadwalan CPU, sinkronisasi konkurensi, dan memori virtual.

---
## 12. Peta Konsep

```mermaid
mindmap
  root((Struktur Sistem Operasi))
    Layanan Sistem Operasi
      Orientasi Kemudahan Pengguna
      Orientasi Efisiensi Sistem
      Abstraksi Lapisan Layanan
    Antarmuka Pengguna OS
      Command Line Interface
      Eksekusi Perintah Shell
      Graphical User Interface
      Antarmuka Layar Sentuh
    Panggilan Sistem dan API
      Jembatan Mode Eksekusi
      Standar POSIX Win32 Java
      Alur Salin Berkas
      Struktur API Read
    Transmisi Parameter Sistem
      Register CPU Cepat
      Blok Tabel Memori
      Tumpukan Memori Stack
      Intersepsi Pustaka Standar C
    Jenis Panggilan Sistem
      Kontrol Proses Eksekusi
      Manajemen Berkas Penyimpanan
      Manajemen Perangkat IO
      Pemeliharaan Informasi Sistem
      Komunikasi Antar Proses
      Proteksi Hak Akses
    Program Sistem Utilitas
      Manipulasi Berkas Status
      Dukungan Kompilator Bahasa
      Layanan Latar Belakang Daemons
    Linker dan Loader
      Kompilasi Berkas Objek Relokatabel
      Penghubung Simbol Eksekusi
      Pemuat Alamat Memori Fisik
      Pustaka Dinamis DLL
    Portabilitas dan ABI
      Spesifikasi Sistem Operasi
      Perbedaan API dan ABI
      Mesin Virtual Bytecode
    Arsitektur Struktur OS
      Struktur Sederhana MSDOS
      Monolitik Tradisional UNIX
      Monolitik Modular Linux
      Pendekatan Berlapis Layered
      Mikrokernel Mach IPC
      Modul Kernel Terpemuat LKM
      Sistem Hibrida Darwin Android
    Booting Debugging Performa
      Pembangunan Kernel Linux
      Proses Booting BIOS UEFI
      Manajemen Dump dan Galat
      Hukum Brian Kernighan
      Observabilitas BCC dan eBPF
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari simpul akar **Struktur Sistem Operasi**, lalu pelajari cabang **Layanan Sistem Operasi** dan **Antarmuka Pengguna OS** untuk memahami interaksi luar sistem. Lanjutkan ke cabang **Panggilan Sistem dan API**, **Transmisi Parameter Sistem**, dan **Jenis Panggilan Sistem** guna menguasai jembatan komunikasi antara user mode dan kernel mode. Kemudian, telaah cabang **Linker dan Loader** serta **Portabilitas dan ABI** untuk memahami daur hidup biner program. Puncaki pemahaman dengan membandingkan cabang **Arsitektur Struktur OS** (dari monolitik hingga hibrida) dan mengakhiri studi pada cabang **Booting Debugging Performa** untuk memahami siklus inisialisasi dan observabilitas sistem operasi modern.

---

## 13. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

# **📚 Bab 3: Manajemen Proses (Processes)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini menguraikan konsep fundamental **Proses (*Processes*)** sebagai unit dasar eksekusi program di dalam sistem operasi modern. Pembahasan merentang dari pembedahan struktur anatomi proses di memori utama (teks, data, heap, dan stack), siklus transisi lima status proses, representasi internal pada kernel melalui *Process Control Block* (PCB) dan `task_struct`, mekanisme penjadwalan serta antrean proses, hingga biaya *overhead* peralihan konteks (*context switch*). Lebih lanjut, bab ini mengupas operasi siklus hidup proses (pembuatan via `fork()`/`CreateProcess()`, terminasi via `exit()`/`abort()`, penanganan proses *zombie* dan *orphan*), arsitektur multi-proses peramban web modern, dua paradigma utama komunikasi antar-proses (IPC: *Shared Memory* vs *Message Passing*), bahaya kondisi perlombaan (*race condition*), serta implementasi konkret pada sistem nyata mencakup POSIX Shared Memory, Mach IPC, Windows LPC, *Pipes* (biasa dan bernama), hingga komunikasi jaringan berbasis Soket dan *Remote Procedure Calls* (RPC).

---

## **📑 Daftar Isi**

- [[#1. Konsep Fundamental Proses (Process Concept)]]
  - [[#1.1 Hakikat Proses: Entitas Aktif vs Berkas Pasif]]
  - [[#1.2 Anatomi Komponen Proses di Memori Utama]]
  - [[#1.3 Pemetaan Tata Letak Memori Program C]]
- [[#2. Status Proses dan Siklus Hidup Eksekusi (Process State)]]
  - [[#2.1 Lima Status Fundamental Proses]]
  - [[#2.2 Diagram Transisi Status dan Dinamika Eksekusi]]
- [[#3. Blok Kendali Proses (Process Control Block - PCB) dan Representasi Kernel]]
  - [[#3.1 Struktur Data PCB (Task Control Block)]]
  - [[#3.2 Representasi Proses pada Kernel Linux (struct task_struct)]]
  - [[#3.3 Pengantar Konsep Thread dalam Ruang Alamat Proses]]
- [[#4. Penjadwalan Proses (Process Scheduling) dan Model Antrean]]
  - [[#4.1 Sasaran Penjadwalan dan Antrean Proses (Ready vs Wait Queues)]]
  - [[#4.2 Model Antrean Penjadwalan (Queueing Diagram)]]
- [[#5. Peralihan Konteks (Context Switch) dan Overhead Kinerja]]
  - [[#5.1 Hakikat dan Mekanisme Kerja Context Switch]]
  - [[#5.2 Analisis Biaya Overhead dan Dukungan Perangkat Keras]]
- [[#6. Multitasking pada Lingkungan Perangkat Bergerak (Mobile Systems)]]
  - [[#6.1 Keterbatasan Sumber Daya Perangkat Bergerak]]
  - [[#6.2 Hierarki Kepentingan Proses pada Android OS]]
- [[#7. Operasi Siklus Hidup Proses (Operations on Processes)]]
  - [[#7.1 Pembuatan Proses (Process Creation) dan Hubungan Hirarkis Induk-Anak]]
  - [[#7.2 Pohon Proses Linux (Process Tree)]]
  - [[#7.3 Implementasi Pembuatan Proses: UNIX (fork & exec) vs Windows (CreateProcess)]]
  - [[#7.4 Terminasi Proses: exit, abort, Cascading Termination, Zombie, dan Orphan]]
  - [[#7.5 Studi Kasus Arsitektur Multi-Proses Google Chrome]]
- [[#8. Komunikasi Antar-Proses (Interprocess Communication - IPC)]]
  - [[#8.1 Dikotomi Proses Independen vs Proses Bekerja Sama (Cooperating Processes)]]
  - [[#8.2 Dua Model Fundamental IPC: Shared Memory vs Message Passing]]
- [[#9. Masalah Produsen-Konsumen dan Bahaya Kondisi Perlombaan (Race Condition)]]
  - [[#9.1 Paradigma Masalah Produsen-Konsumen (Producer-Consumer Problem)]]
  - [[#9.2 Solusi Bounded-Buffer Menggunakan Memori Berbagi (Circular Buffer)]]
  - [[#9.3 Pemanfaatan Penuh Buffer dan Fenomena Race Condition]]
- [[#10. Sistem Penerusan Pesan (Message-Passing Systems)]]
  - [[#10.1 Primitif send() dan receive()]]
  - [[#10.2 Karakteristik Tautan Komunikasi: Langsung vs Tak Langsung]]
  - [[#10.3 Sinkronisasi Pesan: Pemblokiran (Blocking) vs Non-Pemblokiran (Non-blocking)]]
  - [[#10.4 Kapasitas Penyangga (Buffering: Zero, Bounded, Unbounded)]]
- [[#11. Implementasi Konkret Sistem IPC]]
  - [[#11.1 POSIX Shared Memory API (shm_open, ftruncate, mmap)]]
  - [[#11.2 Komunikasi Berbasis Pesan Mikrokernel Mach]]
  - [[#11.3 Local Procedure Calls (LPC) pada Microsoft Windows]]
  - [[#11.4 Pipa Data (Pipes): Pipa Biasa (Anonymous) vs Pipa Bernama (FIFO)]]
- [[#12. Komunikasi dalam Sistem Klien-Peladen (Client-Server Systems)]]
  - [[#12.1 Komunikasi Soket Jaringan (Network Sockets)]]
  - [[#12.2 Panggilan Prosedur Jarak Jauh (Remote Procedure Calls - RPC)]]
- [[#13. Rangkuman Bab 3]]
- [[#14. Peta Konsep]]
- [[#15. Catatan Terkait & Jejaring Pengetahuan]]

---
## 1. Konsep Fundamental Proses (Process Concept)

### 1.1 Hakikat Proses: Entitas Aktif vs Berkas Pasif

> [!info] Definisi Proses
> **Proses (*Process*)** secara formal didefinisikan sebagai **program yang sedang berada dalam status eksekusi (*a program in execution*)**. Eksekusi instruksi di dalam suatu proses harus berjalan secara sekuensial dan deterministik, di mana tidak ada eksekusi paralel instruksi yang terjadi secara bersamaan di dalam satu alur kendali tunggal (*thread of execution*).

Terdapat perbedaan mendasar antara istilah *program* dan *proses*:
- **Program adalah Entitas Pasif (*Passive Entity*)**: Berupa berkas biner eksekusi (*executable file*, seperti berkas `a.out`, skrip biner, atau `program.exe`) yang tersimpan secara statis di dalam penyimpanan sekunder (diska keras atau SSD).
- **Proses adalah Entitas Aktif (*Active Entity*)**: Program bermutasi menjadi proses aktif ketika berkas eksekusi tersebut dimuat (*loaded*) ke dalam memori utama (*RAM*). Proses memiliki status eksekusi, penunjuk instruksi aktif (*Program Counter*), dan sekumpulan sumber daya sistem yang dialokasikan oleh kernel.

Satu berkas program yang sama dapat menghasilkan banyak proses independen. Sebagai contoh, jika empat pengguna yang berbeda membuka peramban web atau menjalankan kompilator `gcc` secara bersamaan, sistem operasi akan menginstansiasi empat proses unik yang masing-masing memiliki ruang alamat memori, register, dan data yang terisolasi sepenuhnya.

### 1.2 Anatomi Komponen Proses di Memori Utama

Ketika sebuah proses aktif menempati ruang alamat logis di memori utama, sistem operasi menstrukturkannya ke dalam empat segmen hierarkis:

![[so-bab3-process-in-memory-sections-01.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Proses di Memori**
> Diagram di atas mendekomposisi ruang alamat linier proses dari alamat terendah ($0$) hingga alamat tertinggi ($	ext{max}$):
> 1. **Bagian Teks (*Text Section*)**: Terletak pada alamat memori rendah. Berisi kode program biner (*machine instructions*) yang dieksekusi CPU. Segmen ini umumnya bersifat *read-only* guna mencegah modifikasi kode oleh proses itu sendiri dan dapat dibagikan (*shared*) antar-proses yang mengeksekusi biner yang sama.
> 2. **Bagian Data (*Data Section*)**: Terletak tepat di atas segmen teks. Menyimpan variabel global dan variabel statis yang masa hidupnya berlangsung sepanjang durasi proses.
> 3. **Tumpukan Memori Dinamis (*Heap*)**: Wilayah memori yang dialokasikan secara dinamis oleh pemrogram saat waktu berjalan (*run time*) melalui fungsi alokasi memori (seperti `malloc()`, `calloc()`, atau operator `new`). Segmen heap **bertumbuh ke arah alamat memori yang lebih tinggi (*grows upward*)**.
> 4. **Tumpukan Fungsi (*Stack*)**: Terletak di alamat memori tertinggi ($	ext{max}$). Menyimpan data kontekstual sementara saat pemanggilan fungsi berlangsung, mencakup: parameter fungsi, alamat kembali (*return addresses*), dan variabel lokal (*local variables*). Segmen stack **bertumbuh ke arah alamat memori yang lebih rendah (*grows downward*)**.
> 5. **Ruang Kosong Penyangga Dinamis**: Area bebas di antara batas atas Heap dan batas bawah Stack memungkinkan kedua segmen bertumbuh secara dinamis sesuai kebutuhan komputasi. Jika batas Heap dan Stack bertemu akibat konsumsi memori berlebih, sistem operasi memicu galat kehabisan memori (*stack overflow* atau *out-of-memory*).

### 1.3 Pemetaan Tata Letak Memori Program C

Untuk memahami secara konkret bagaimana variabel dan instruksi bahasa tingkat tinggi dipetakan ke dalam struktur memori di atas, perhatikan pemetaan kode program C berikut:

![[so-bab3-memory-layout-c-program-02.png]]

> [!info] **Dekonstruksi Teknis: Pemetaan Kode Sumber C ke Segmen Memori**
> Diagram mengilustrasikan korelasi presisi antara sintaks bahasa C dan segmen memori fisik:
> - **Argumen Baris Perintah (`argc, argv`)**: Ditempatkan pada wilayah memori paling atas (*highest memory address*) tepat sebelum batas stack, sehingga dapat diakses oleh fungsi `main()`.
> - **Stack Frame**: Menampung variabel lokal fungsi `main()`, yaitu pointer `int *values;` dan integer iterator `int i;`. Saat fungsi `main()` selesai dieksekusi, ruang stack ini dibebaskan seketika.
> - **Heap Allocation**: Pemanggilan fungsi `malloc(sizeof(int) * 5)` mengalokasikan $20	ext{ byte}$ blok memori kontinu di area Heap. Pointer lokal `values` di Stack diarahkan (*points to*) ke alamat awal blok memori di Heap ini.
> - **Uninitialized Data Section (BSS - Block Started by Symbol)**: Menyimpan variabel global `int x;` yang tidak diinisialisasi nilai awalnya oleh pemrogram. Kernel secara otomatis menginisialisasi blok BSS dengan nilai nol ($0$) saat program dimuat.
> - **Initialized Data Section**: Menyimpan variabel global `int y = 15;` yang nilai awal konstanta eksplisitnya disalin langsung dari berkas biner eksekusi.
> - **Text Section**: Menyimpan seluruh instruksi mesin kompilasi dari fungsi `main()`, loop `for`, serta header pustaka `<stdio.h>` dan `<stdlib.h>`.

---
## 2. Status Proses dan Siklus Hidup Eksekusi (Process State)

### 2.1 Lima Status Fundamental Proses

Sepanjang masa hidupnya dari penciptaan hingga terminasi, sebuah proses bergerak dinamis melintasi serangkaian status diskret (*process states*). Sistem operasi mendefinisikan lima status utama:

```
+------------+       admitted        +------------+   scheduler dispatch   +------------+
|    New     | --------------------> |   Ready    | ---------------------> |  Running   |
+------------+                       +------------+                        +------------+
                                           ^                                  |   |
                                           |      interrupt                   |   | exit
                                           +----------------------------------+   v
                                           |                                 +------------+
                                           |  I/O or event                   | Terminated |
                                           |  completion                     +------------+
                                     +------------+                               |
                                     |  Waiting   | <-----------------------------+
                                     +------------+        I/O or event wait
```

1. **New**: Status saat proses sedang dalam tahap penciptaan awal oleh sistem operasi (mengalokasikan struktur kontrol dan membaca biner dari disk).
2. **Running**: Status ketika instruksi-instruksi proses sedang dieksekusi secara aktif oleh unit pemrosesan pusat (inti CPU).
3. **Waiting (Blocked)**: Status ketika proses tidak dapat melanjutkan eksekusi karena sedang menunggu terjadinya suatu peristiwa eksternal (seperti penyelesaian transfer I/O diska, penekanan tombol keyboard, atau penerimaan sinyal IPC dari proses lain).
4. **Ready**: Status ketika proses telah memiliki seluruh sumber daya yang diperlukan dan siap dieksekusi, tetapi sedang menunggu giliran alokasi inti CPU oleh penjadwal (*scheduler*).
5. **Terminated**: Status ketika proses telah menyelesaikan eksekusi instruksi terakhirnya atau dihentikan secara paksa, dan sistem operasi sedang membersihkan ruang memori serta struktur kontrolnya.

### 2.2 Diagram Transisi Status dan Dinamika Eksekusi

Dinamika perpindahan antar-status dimodelkan secara visual pada diagram berikut:

![[so-bab3-diagram-of-process-state-03.png]]

> [!info] **Dekonstruksi Analitis Diagram: Diagram of Process State**
> Diagram mengilustrasikan enam pemicu transisi status sistem operasi:
> 1. **`admitted` (New $	o$ Ready)**: Sistem operasi menerima pekerjaan baru, mengalokasikan memori, dan memasukkan proses ke dalam antrean *Ready Queue*.
> 2. **`scheduler dispatch` (Ready $	o$ Running)**: Modul *CPU Scheduler* dan *Dispatcher* memilih proses dari *Ready Queue* dan mengalokasikan siklus komputasi CPU kepadanya.
> 3. **`interrupt` (Running $	o$ Ready)**: Proses yang sedang berjalan diinterupsi oleh pewaktu perangkat keras (*timer interrupt / quantum expiration*) karena kuantum waktunya habis, atau digantikan oleh proses dengan prioritas lebih tinggi (*preemption*).
> 4. **`I/O or event wait` (Running $	o$ Waiting)**: Proses menerbitkan panggilan sistem I/O (seperti `read()`) atau menunggu sinyal anak (`wait()`), melepaskan CPU secara sukarela untuk menunggu di antrean I/O.
> 5. **`I/O or event completion` (Waiting $	o$ Ready)**: Pengendali perangkat I/O mengirimkan sinyal interupsi perangkat keras yang menandakan data telah siap di buffer memori. Proses dipindahkan kembali ke *Ready Queue* (tidak pernah langsung ke *Running*).
> 6. **`exit` (Running $	o$ Terminated)**: Proses menyelesaikan komputasi atau memanggil `exit()`, memulai tahap pelepasan sumber daya.

---
## 3. Blok Kendali Proses (Process Control Block - PCB) dan Representasi Kernel

### 3.1 Struktur Data PCB (Task Control Block)

> [!important] Definisi Process Control Block (PCB)
> **Blok Kendali Proses (*Process Control Block - PCB*)**, disebut juga **Task Control Block**, adalah struktur data komprehensif yang dipelihara di dalam ruang memori kernel untuk setiap proses yang ada di sistem. PCB bertindak sebagai repositori sentral seluruh informasi status dan atribut operasional yang diperlukan sistem operasi untuk mengelola, melacak, dan menghentikan/menjalankan kembali proses tersebut.

![[so-bab3-process-control-block-pcb-04.png]]

> [!info] **Dekonstruksi Analitis Elemen-Elemen PCB**
> Struktur data PCB memuat sekumpulan parameter krusial berikut:
> 1. **Status Proses (*Process State*)**: Menyimpan kondisi terkini proses (*new, ready, running, waiting, terminated*).
> 2. **Pengidentifikasi Proses (*Process Number / PID*)**: Bilangan bulat unik yang diberikan oleh kernel untuk membedakan proses tersebut dari seluruh proses lain di sistem.
> 3. **Penunjuk Program (*Program Counter - PC*)**: Alamat memori instruksi mesin berikutnya yang harus dieksekusi ketika proses ini kembali dijadwalkan ke CPU.
> 4. **Register-Register CPU (*CPU Registers*)**: Menyimpan salinan isi seluruh register arsitektur prosesor saat proses dihentikan sementara, mencakup: akumulator, register indeks, *stack pointer* ($SP$), register basis, dan *condition codes / flags*.
> 5. **Informasi Penjadwalan CPU (*CPU-Scheduling Information*)**: Parameter prioritas proses, penunjuk antrean penjadwalan (*scheduling queue pointers*), dan parameter algoritma penjadwalan lainnya.
> 6. **Informasi Manajemen Memori (*Memory-Management Information*)**: Parameter yang mendefinisikan batas ruang alamat proses, seperti nilai register *base* dan *limit*, tabel halaman (*page tables*), atau tabel segmen (*segment tables*).
> 7. **Informasi Akuntansi (*Accounting Information*)**: Jumlah waktu CPU aktual yang telah dikonsumsi, batas waktu maksimum yang diizinkan (*time limits*), nomor akun pengguna, dan statistik performa.
> 8. **Informasi Status I/O (*I/O Status Information*)**: Daftar perangkat I/O yang dialokasikan secara eksklusif ke proses tersebut, serta tabel deskriptor berkas terbuka (*list of open files*).

### 3.2 Representasi Proses pada Kernel Linux (struct task_struct)

Di dalam kernel Linux, Process Control Block diimplementasikan secara konkret menggunakan struktur bahasa C bernama **`struct task_struct`** yang didefinisikan dalam berkas header `<linux/sched.h>`.

![[so-bab3-linux-task-struct-representation-05.png]]

> [!info] **Dekonstruksi Teknis: Representasi `task_struct` pada Kernel Linux**
> Potongan kode C dan topologi senarai pada diagram menunjukkan field representatif:
> ```c
> pid_t pid;                 /* Pengidentifikasi unik proses (Process ID) */
> long state;                /* Status eksekusi proses (-1 unrunnable, 0 runnable, >0 stopped) */
> unsigned int time_slice;   /* Informasi kuantum penjadwalan CPU */
> struct task_struct *parent;/* Penunjuk ke task_struct proses induk */
> struct list_head children; /* Kepala senarai berantai ke anak-anak proses */
> struct files_struct *files;/* Penunjuk ke tabel berkas-berkas terbuka */
> struct mm_struct *mm;      /* Penunjuk ke deskriptor ruang alamat memori proses */
> ```
> 
> **Topologi Senarai Berantai Melingkar (*Circular Doubly-Linked List*):**
> Kernel Linux mengaitkan seluruh `task_struct` dari seluruh proses yang aktif ke dalam struktur data **senarai berantai ganda melingkar**. Pointer global **`current`** selalu menunjuk secara langsung ke struktur `task_struct` dari proses yang saat ini sedang dieksekusi oleh inti CPU, memungkinkan kernel membaca atau memodifikasi atribut proses aktif dalam kompleksitas waktu $O(1)$.

### 3.3 Pengantar Konsep Thread dalam Ruang Alamat Proses

Pada model tradisional yang dibahas sejauh ini, sebuah proses hanya memiliki **satu alur eksekusi tunggal (*single thread of execution*)**. Hal ini membatasi proses untuk hanya dapat mengeksekusi satu instruksi mesin pada satu waktu.

Dalam sistem komputasi modern:
- Sebuah proses dapat memiliki **banyak alur kendali (*multiple threads of control*)**, yang dikenal sebagai **Threads**.
- Setiap thread memiliki **Program Counter ($PC$)**, set register, dan stack independennya sendiri.
- Seluruh thread di dalam proses yang sama **berbagi segmen teks (kode), segmen data, segmen heap, dan sumber daya sistem operasi** (seperti berkas terbuka dan koneksi soket).
- Hal ini memungkinkan eksekusi konkuren multi-tugas yang efisien pada prosesor multi-core tanpa overhead isolasi ruang alamat penuh.

---
## 4. Penjadwalan Proses (Process Scheduling) dan Model Antrean

### 4.1 Sasaran Penjadwalan dan Antrean Proses (Ready vs Wait Queues)

Tujuan utama sistem *multiprogramming* adalah menjaga agar CPU selalu sibuk mengeksekusi instruksi guna mencapai pemanfaatan CPU maksimum (*maximum CPU utilization*). Sementara itu, tujuan sistem *time-sharing* adalah mengalihkan CPU di antara proses-proses secara sangat cepat sehingga pengguna dapat berinteraksi secara mulus dengan setiap program saat sedang berjalan.

Untuk mencapai sasaran tersebut, modul **Penjadwal Proses (*Process Scheduler*)** mengelola proses-proses melalui serangkaian **Antrean Penjadwalan (*Scheduling Queues*)**:

1. **Antrean Siap (*Ready Queue*)**:
   Himpunan seluruh proses yang bertempat di memori utama (*RAM*), berada dalam status *ready*, dan sedang menunggu giliran untuk dialokasikan ke inti CPU. Antrean ini umumnya diimplementasikan sebagai senarai berantai tertaut (*linked list*).
2. **Antrean Tunggu / Perangkat (*Wait Queues / Device Queues*)**:
   Himpunan proses yang sedang menunggu ketersediaan perangkat I/O tertentu atau penyelesaian peristiwa khusus (misalnya antrean diska, antrean kartu jaringan). Setiap pengontrol perangkat keras memiliki *wait queue*-nya sendiri.

![[so-bab3-ready-and-wait-queues-06.png]]

> [!info] **Dekonstruksi Analitis Diagram: Ready and Wait Queues**
> - **Header Antrean (*Queue Header*)**: Terdiri dari dua penunjuk memori: penunjuk kepala (*head pointer*) yang mengarah ke PCB pertama dalam antrean, dan penunjuk ekor (*tail pointer*) yang mengarah ke PCB terakhir.
> - **Ready Queue**: Menunjukkan senarai berantai di mana `head` menunjuk ke $	ext{PCB}_7$. Field penunjuk dalam $	ext{PCB}_7$ mengarah ke $	ext{PCB}_2$, dan field penunjuk $	ext{PCB}_2$ bernilai `null` (diindikasikan oleh simbol ground fisik di ujung penunjuk) sebagai batas akhir antrean.
> - **Wait Queue (I/O)**: Menunjukkan tiga proses yang sedang diblokir menunggu transfer data: `head` menunjuk ke $	ext{PCB}_3 	o 	ext{PCB}_{14} 	o 	ext{PCB}_6 	o 	ext{null}$. Saat operasi I/O selesai, proses di kepala antrean dilepas dan dipindahkan ke *Ready Queue*.

### 4.2 Model Antrean Penjadwalan (Queueing Diagram)

Siklus migrasi proses melintasi antrean-antrean sistem operasi dimodelkan secara komprehensif melalui diagram antrean (*Queueing Diagram*):

![[so-bab3-process-scheduling-queueing-diagram-07.png]]

> [!info] **Dekonstruksi Analitis Diagram: Representation of Process Scheduling**
> Diagram merepresentasikan siklus hidup penjadwalan proses di dalam sistem komputer:
> 1. Proses baru masuk ke **`ready queue`** dan menunggu hingga dialokasikan ke **`CPU`**.
> 2. Setelah proses mengeksekusi instruksi di CPU, salah satu dari empat skenario peristiwa berikut dapat terjadi:
>    - **Permintaan I/O (*I/O request*)**: Proses menerbitkan permintaan I/O, dipindahkan ke **`I/O wait queue`**, menunggu perangkat I/O menyelesaikan transfer data, dan setelah selesai dimasukkan kembali ke **`ready queue`**.
>    - **Kuantum Waktu Habis (*Time slice expired*)**: Penjadwal menginterupsi proses karena jatah waktu eksekusinya telah habis; proses langsung dikembalikan ke **`ready queue`**.
>    - **Penciptaan Proses Anak (*Create child process*)**: Proses mengeksekusi `fork()`, lalu ditempatkan di **`child termination wait queue`** menunggu hingga proses anak mengakhiri eksekusinya, kemudian kembali ke **`ready queue`**.
>    - **Menunggu Interupsi (*Wait for an interrupt*)**: Proses menunggu interupsi perangkat keras atau sinyal eksternal di **`interrupt wait queue`**, dan setelah interupsi terjadi, kembali ke **`ready queue`**.
> 3. Siklus ini berulang hingga proses menyelesaikan seluruh pekerjaannya dan mengakhiri eksekusi (*exit/terminate*).

---
## 5. Peralihan Konteks (Context Switch) dan Overhead Kinerja

### 5.1 Hakikat dan Mekanisme Kerja Context Switch

> [!important] Definisi Peralihan Konteks (Context Switch)
> **Peralihan Konteks (*Context Switch*)** adalah mekanisme operasional tingkat rendah sistem operasi di mana CPU melepaskan eksekusi dari satu proses aktif dan beralih mengeksekusi proses lain. Mekanisme ini menuntut sistem untuk **menyimpan seluruh kondisi (*state*) dari proses lama ke dalam PCB-nya**, dan **memuat kondisi tersimpan dari proses baru dari PCB-nya** ke dalam register fisik CPU.

Linimasa pengeksekusian context switch antara dua proses ($P_0$ dan $P_1$) digambarkan secara detail di bawah ini:

![[so-bab3-cpu-context-switch-timeline-08.png]]

> [!info] **Dekonstruksi Analitis Diagram: Linimasa CPU Switch From Process to Process**
> - **Fase 1: Eksekusi $P_0$ Terhenti**: Proses $P_0$ sedang berjalan (*executing*). Terjadi pemicuan interupsi perangkat keras (*hardware interrupt*) atau panggilan sistem (*system call*).
> - **Fase 2: Simpan Konteks $P_0$**: Sistem operasi mengeksekusi rutin trap untuk menyimpan kondisi register, program counter, dan pointer stack proses $P_0$ ke dalam struktur $	ext{PCB}_0$ di memori kernel. Selama fase ini, proses $P_0$ dan $P_1$ sama-sama berada dalam kondisi diam (*idle*).
> - **Fase 3: Muat Konteks $P_1$**: Sistem operasi menelusuri $	ext{PCB}_1$, memuat nilai-nilai register dan program counter tersimpan dari $P_1$ ke register fisik CPU.
> - **Fase 4: Eksekusi $P_1$**: Proses $P_1$ mulai mengeksekusi instruksi (*executing*), sementara $P_0$ berstatus *idle*.
> - **Fase 5: Pengalihan Balik ke $P_0$**: Terjadi interupsi berikutnya. Kernel menyimpan kondisi $P_1$ ke $	ext{PCB}_1$, lalu memuat kembali kondisi dari $	ext{PCB}_0$. Proses $P_0$ melanjutkan eksekusi tepat pada instruksi setelah titik interupsi sebelumnya.

### 5.2 Analisis Biaya Overhead dan Dukungan Perangkat Keras

Waktu yang dihabiskan CPU untuk melakukan context switch merupakan **beban overhead murni (*pure overhead*)**. Selama proses peralihan berlangsung, sistem komputer sama sekali tidak melakukan komputasi yang berguna bagi aplikasi pengguna (*the system does no useful work while switching*).

Faktor-faktor yang memengaruhi durasi context switch:
1. **Kompleksitas Sistem Operasi dan PCB**: Semakin banyak register dan struktur status memori virtual yang harus disimpan dan divalidasi, semakin lama waktu yang dibutuhkan (umumnya berkisar antara $1$ hingga $100	ext{ mikrodetik}$).
2. **Invalidasi Cache Memori**: Beralih proses menyebabkan cache instruksi dan data CPU (L1/L2/L3) serta *Translation Lookaside Buffer* (TLB) memori virtual menjadi dingin (*cold cache / cache pollution*), memicu penalti lonjakan *cache miss* saat proses baru mulai berjalan.
3. **Dukungan Perangkat Keras Arsitektur Mikroprosesor**:
   Beberapa arsitektur prosesor canggih (seperti arsitektur register windows SPARC atau mikroprosesor dengan multi-register set) menyediakan beberapa set register fisik independen. Pada perangkat keras ini, context switch dapat dilakukan secara instan hanya dengan **mengubah penunjuk set register aktif (*register pointer*)**, tanpa perlu menyalin data register ke RAM.

---
## 6. Multitasking pada Lingkungan Perangkat Bergerak (Mobile Systems)

### 6.1 Keterbatasan Sumber Daya Perangkat Bergerak

Sistem operasi pada perangkat komputasi bergerak (*mobile systems* seperti iOS dan Android) menghadapi tantangan rekayasa yang sangat berbeda dibandingkan sistem operasi komputer desktop konvensional:
- **Keterbatasan Luas Layar (*Screen Real Estate*)**: Pengguna hanya dapat berinteraksi secara visual dengan satu antarmuka aplikasi pada satu waktu.
- **Keterbatasan Kapasitas Daya Baterai**: Menjalankan banyak proses secara paralel di latar belakang akan menguras daya baterai secara drastis.
- **Kapasitas Memori RAM Terbatas**: Perangkat mobile umumnya tidak menggunakan ruang *swap* di penyimpanan flash (untuk mencegah degradasi siklus tulis memori flash).

Evolusi Multitasking Bergerak:
- **Model iOS Awal**: Hanya mengizinkan satu proses yang berjalan di latar depan (*foreground*), sementara semua aplikasi lain ditangguhkan secara total (*suspended*). Pada versi modern, iOS mengizinkan satu proses foreground dan beberapa proses *background* terbatas untuk tugas-tugas berdurasi pendek, penerimaan notifikasi remote, atau tugas persisten khusus (seperti pemutaran audio di latar belakang).
- **Model Android**: Mendukung proses foreground dan background secara simultan dengan batasan lebih longgar. Android mengabstraksikan tugas latar belakang ke dalam komponen **Service**—sebuah proses tanpa antarmuka pengguna yang mengonsumsi memori kecil dan dapat terus berjalan meskipun proses aplikasi induknya disuspensi.

### 6.2 Hierarki Kepentingan Proses pada Android OS

Ketika memori fisik sistem menipis, kernel Android tidak memindahkan halaman ke disk swap, melainkan mengaktifkan modul **Low Memory Killer (LMK)** untuk menghentikan (*terminate*) proses secara selektif berdasarkan hierarki kepentingan:



> [!important] **Hierarki Kepentingan Proses Android (Dari Paling Kritis ke Paling Rentan Dihentikan)**:
> 1. **Foreground Process (Paling Penting)**: Proses yang saat ini sedang berinteraksi langsung dengan pengguna (misalnya Activity yang sedang ditampilkan di layar, atau Service yang sedang memainkan audio yang terdengar pengguna). Proses ini **hampir tidak pernah dihentikan**, kecuali jika memori sangat kritis sehingga sistem terancam crash total.
> 2. **Visible Process**: Proses yang tidak berada di latar depan secara langsung, tetapi masih memengaruhi tampilan yang dilihat pengguna (misalnya Activity yang tertutup sebagian oleh dialog transparan).
> 3. **Service Process**: Proses yang menjalankan komponen Service latar belakang yang penting bagi pengguna (misalnya mengunggah berkas besar ke cloud atau sinkronisasi data jaringan).
> 4. **Background Process**: Proses yang seluruh komponen aktivitasnya tidak terlihat oleh pengguna (misalnya aplikasi yang di-minimize pengguna saat menekan tombol Home). Android memelihara proses-proses ini dalam antrean LRU (*Least Recently Used*).
> 5. **Empty Process (Paling Tidak Penting)**: Proses yang tidak lagi memuat komponen aktif apa pun. Proses ini dipertahankan di RAM murni sebagai *cache* untuk mempercepat waktu peluncuran (*startup time*) jika pengguna membuka kembali aplikasi tersebut di masa mendatang.
> 
> **Kebijakan Terminasi**: Saat memori fisik mencapai ambang batas kritis (*critical threshold*), Android akan mulai **menghentikan proses dari urutan paling bawah (Empty Process)**, bergerak naik ke Background Process, hingga kapasitas memori bebas yang aman berhasil dipulihkan.

---
## 7. Operasi Siklus Hidup Proses (Operations on Processes)

### 7.1 Pembuatan Proses (Process Creation) dan Hubungan Hirarkis Induk-Anak

Proses di dalam sistem operasi dapat membuat proses-proses baru melalui panggilan sistem pembuatan proses. Proses pembuat disebut **Proses Induk (*Parent Process*)**, sedangkan proses baru yang diciptakan disebut **Proses Anak (*Child Process*)**. Proses anak pada gilirannya dapat membuat proses lain, membentuk struktur hierarkis **Pohon Proses (*Tree of Processes*)**.

Sistem operasi mengidentifikasi dan mengelola setiap proses secara deterministik melalui bilangan bulat unik bernama **Process Identifier (`pid`)**.

Variasi Pembagian Sumber Daya (*Resource-Sharing Options*):
1. Induk dan anak berbagi seluruh sumber daya sistem (*share all resources*).
2. Anak hanya berbagi sebagian (*subset*) dari sumber daya yang dimiliki induk.
3. Induk dan anak tidak berbagi sumber daya sama sekali (*share no resources*).

Variasi Eksekusi (*Execution Options*):
1. Induk dan anak mengeksekusi instruksi secara konkuren (*execute concurrently*).
2. Induk menunda eksekusinya dan menunggu (*waits*) hingga sebagian atau seluruh anak menyelesaikan eksekusinya.

Variasi Ruang Alamat (*Address-Space Options*):
1. Ruang alamat anak merupakan duplikat identik dari ruang alamat induk (*duplicate of parent*).
2. Anak memiliki program biner baru yang dimuat ke dalam ruang alamatnya (*program loaded into it*).

![[so-bab3-process-creation-fork-exec-flow-09.png]]

> [!info] **Dekonstruksi Analitis Diagram: Alur Eksekusi Fork & Exec**
> Diagram merepresentasikan alur percabangan pembuatan proses UNIX:
> 1. Proses induk mengeksekusi panggilan sistem `fork()`.
> 2. Sistem operasi menduplikasi ruang alamat memori. Panggilan `fork()` mengembalikan nilai numerik:
>    $$	ext{Return Value of } fork() = egin{cases} > 0 & (	ext{PID anak}) : 	ext{Diterima oleh Proses Induk} \ 0 & : 	ext{Diterima oleh Proses Anak} \ < 0 & : 	ext{Terjadi kegagalan pembuatan proses (Fork Failed)} \end{cases}$$
> 3. **Cabang Induk (`pid > 0`)**: Induk mengeksekusi panggilan sistem `wait()` untuk memblokir dirinya hingga proses anak selesai.
> 4. **Cabang Anak (`pid == 0`)**: Anak mengeksekusi panggilan sistem `exec()` untuk menimpa kode memori dan datanya dengan berkas biner baru, menjalankan tugasnya, dan memanggil `exit()`.
> 5. **Penyatuan Alur**: Sinyal terminasi anak membangkitkan induk dari panggilan `wait()`, dan proses induk melanjutkan eksekusinya (*parent resumes*).

### 7.2 Pohon Proses Linux (Process Tree)

Pada sistem operasi Linux modern, seluruh proses bermuara pada satu proses leluhur tunggal (*root ancestor process*) bernama **`systemd`** yang selalu memiliki **$	ext{PID} = 1$**.

![[so-bab3-tree-of-processes-linux-10.png]]

> [!info] **Dekonstruksi Analitis Diagram: A Tree of Processes in Linux**
> Diagram mengilustrasikan struktur pohon hierarkis proses pada Linux:
> - **Akar Pohon (`systemd, PID = 1`)**: Diciptakan langsung oleh kernel saat booting selesai. `systemd` bertindak sebagai induk dari seluruh layanan sistem.
> - **Cabang Autentikasi Pengguna**:
>   - `systemd (1)` melahirkan daemon login `logind (8415)`.
>   - `logind` memvalidasi kredensial pengguna dan melahirkan shell interaktif `bash (8416)`.
>   - Dari shell `bash`, pengguna menjalankan perintah pemantau `ps (9298)` dan editor teks `vim (9204)`.
> - **Cabang Skrip Latar Belakang**:
>   - `systemd` melahirkan penafsir bahasa `python (2808)`.
> - **Cabang Layanan Jarak Jauh (SSH)**:
>   - `systemd` melahirkan daemon pendengar SSH `sshd (3028)`.
>   - Saat koneksi klien masuk, daemon induk membuat proses anak `sshd (3610)` untuk menangani sesi koneksi tersebut, yang kemudian melahirkan shell C `tcsh (4005)`.

### 7.3 Implementasi Pembuatan Proses: UNIX (fork & exec) vs Windows (CreateProcess)

#### 1. Implementasi Pembuatan Proses pada UNIX (C POSIX)
Pada UNIX, pembuatan proses dipisahkan secara elegan menjadi dua panggilan sistem independen: `fork()` untuk menduplikasi ruang alamat, dan `exec()` untuk memuat program baru.

![[so-bab3-c-program-fork-process-11.png]]

> [!info] **Dekonstruksi Teknis Kode C: Pembuatan Proses UNIX**
> ```c
> #include <sys/types.h>
> #include <stdio.h>
> #include <unistd.h>
> 
> int main() {
>     pid_t pid;
>     /* Menduplikasi proses */
>     pid = fork();
>     
>     if (pid < 0) { /* Terjadi kegagalan */
>         fprintf(stderr, "Fork Failed");
>         return 1;
>     }
>     else if (pid == 0) { /* Blok Eksekusi Proses Anak */
>         execlp("/bin/ls", "ls", NULL);
>     }
>     else { /* Blok Eksekusi Proses Induk */
>         /* Induk menunggu proses anak selesai */
>         wait(NULL);
>         printf("Child Complete");
>     }
>     return 0;
> }
> ```
> Panggilan `execlp()` memuat biner `/bin/ls` ke dalam ruang alamat anak. Jika `execlp()` berhasil, instruksi di bawahnya tidak akan pernah dieksekusi karena segmen kode anak telah ditimpa secara total.

#### 2. Implementasi Pembuatan Proses pada Windows API
Berbeda dengan UNIX, Windows API menggabungkan pembuatan proses dan pemuatan biner program baru ke dalam satu panggilan fungsi tunggal: **`CreateProcess()`**.

![[so-bab3-windows-create-process-api-12.png]]

> [!info] **Dekonstruksi Teknis Kode C: Pembuatan Proses Windows API**
> ```c
> #include <stdio.h>
> #include <windows.h>
> 
> int main(VOID) {
>     STARTUPINFO si;
>     PROCESS_INFORMATION pi;
>     
>     /* Inisialisasi struktur memori */
>     ZeroMemory(&si, sizeof(si));
>     si.cb = sizeof(si);
>     ZeroMemory(&pi, sizeof(pi));
>     
>     /* Membuat proses anak baru */
>     if (!CreateProcess(NULL, "C:\WINDOWS\system32\mspaint.exe",
>         NULL, NULL, FALSE, 0, NULL, NULL, &si, &pi)) {
>         fprintf(stderr, "Create Process Failed");
>         return -1;
>     }
>     
>     /* Induk menunggu anak selesai */
>     WaitForSingleObject(pi.hProcess, INFINITE);
>     printf("Child Complete");
>     
>     /* Menutup handle proses dan thread */
>     CloseHandle(pi.hProcess);
>     CloseHandle(pi.hThread);
> }
> ```
> Fungsi `CreateProcess()` memerlukan 10 parameter konfigurasi eksplisit. Variabel `pi` (*PROCESS_INFORMATION*) mengembalikan *handle* dan *identifier* dari proses dan thread utama yang baru dibuat. Fungsi `WaitForSingleObject()` setara dengan `wait()` pada UNIX.

---

### 7.4 Terminasi Proses: exit, abort, Cascading Termination, Zombie, dan Orphan

Proses dapat mengakhiri eksistensinya melalui dua mekanisme utama:
1. **Terminasi Normal / Sukarela (`exit()`)**:
   Proses mengeksekusi instruksi terakhirnya atau secara eksplisit memanggil `exit(status)`. Sistem operasi membebaskan seluruh sumber daya proses (memori fisik/virtual, deskriptor berkas terbuka, kunci I/O) dan mengembalikan nilai integer status keluar ke proses induk melalui pemanggilan `wait(&status)`.
2. **Terminasi Paksa oleh Induk (`abort()`)**:
   Proses induk dapat mematikan proses anaknya menggunakan panggilan `abort()` atau pengiriman sinyal (misal `kill()`). Alasan umum:
   - Proses anak mengonsumsi sumber daya melebihi kuota alokasi.
   - Pekerjaan atau tugas yang didelegasikan ke anak tidak lagi dibutuhkan.
   - Proses induk hendak keluar, dan sistem operasi tidak mengizinkan anak bertahan hidup tanpa induknya.

> [!important] Fenomena Khusus Terminasi Proses:
> - **Terminasi Bertingkat (*Cascading Termination*)**: Pada beberapa sistem operasi, jika suatu proses induk berakhir (baik normal maupun abnormal), seluruh proses anak, cucu, dan keturunannya secara otomatis dihentikan secara bertingkat oleh sistem operasi.
> - **Proses Zombi (*Zombie Process*)**:
>   Kondisi di mana proses anak telah mengakhiri eksekusinya (`exit()`), tetapi proses induknya **belum memanggil `wait()`**. Meskipun seluruh memori dan sumber daya anak telah dibebaskan, entri proses dan status kembaliannya tetap dipertahankan di dalam *Process Table* kernel agar induk dapat membaca kode keluarnya di kemudian hari.
> - **Proses Yatim Piatu (*Orphan Process*)**:
>   Kondisi di mana proses induk telah mengakhiri eksekusinya **tanpa memanggil `wait()` untuk proses-proses anaknya**. Pada sistem Linux/UNIX, proses yatim piatu ini secara otomatis **diadopsi oleh proses akar `systemd` / `init` (PID 1)**. Proses `systemd` secara berkala memanggil `wait()` untuk mengumpulkan status keluar proses anak yatim tersebut, sehingga mencegah akumulasi proses zombie permanen di tabel proses.

---

### 7.5 Studi Kasus Arsitektur Multi-Proses Google Chrome

Peramban web tradisional dirancang dengan arsitektur proses tunggal (*single-process architecture*). Pada model lama ini, jika satu tab membuka situs web yang memuat kode JavaScript cacat atau mengalami kerusakan memori, **seluruh jendela peramban web akan hang atau crash secara total**.

Google Chrome merevolusi desain peramban web dengan mengadopsi **Arsitektur Multi-Proses (*Multiprocess Architecture*)**:

![[so-bab3-chrome-multiprocess-architecture-13.png]]

> [!info] **Dekonstruksi Analitis Diagram: Arsitektur Multi-Proses Google Chrome**
> Tangkapan layar antarmuka peramban Chrome memperlihatkan pemisahan tab menjadi entitas proses independen:
> 1. **Proses Peramban (*Browser Process*)**: Satu proses utama yang bertanggung jawab mengelola antarmuka pengguna (jendela, bilah alamat, bookmark), serta mengorkestrasi I/O diska dan komunikasi jaringan.
> 2. **Proses Perender (*Renderer Process*)**: Setiap tab atau situs web baru menginstansiasi proses perender tersendiri. Proses ini bertanggung jawab mem-parsing kode HTML, CSS, dan mengeksekusi JavaScript.
>    - **Proteksi Kotak Pasir (*Sandbox Execution*)**: Proses renderer dijalankan di dalam lingkungan *sandbox* terproteksi yang membatasi akses ke sistem berkas diska lokal dan perangkat keras jaringan, sehingga malware pada situs web tidak dapat menginfeksi sistem operasi host.
> 3. **Proses Plugin (*Plug-in Process*)**: Dibuat secara terpisah untuk setiap jenis plugin aktif (misalnya Flash atau pemutar multimedia khusus) guna mencegah crash plugin meruntuhkan tab browser.

---
## 8. Komunikasi Antar-Proses (Interprocess Communication - IPC)

### 8.1 Dikotomi Proses Independen vs Proses Bekerja Sama (Cooperating Processes)

Proses-proses yang berjalan secara konkuren di dalam sistem operasi dapat diklasifikasikan ke dalam dua kelompok:
- **Proses Independen (*Independent Processes*)**: Proses yang eksekusinya berdiri sendiri; tidak dapat memengaruhi atau dipengaruhi oleh eksekusi proses lain di sistem. Proses independen tidak membagikan data apa pun dengan proses lain.
- **Proses Bekerja Sama (*Cooperating Processes*)**: Proses yang dapat memengaruhi atau dipengaruhi oleh proses lain yang berjalan simultan, termasuk dalam hal berbagi data atau sinkronisasi komputasi.

Alasan fundamental perancangan lingkungan proses yang bekerja sama:
1. **Berbagi Informasi (*Information Sharing*)**: Memungkinkan banyak pengguna atau aplikasi mengakses data bersama secara simultan (misalnya berkas basis data terdistribusi).
2. **Peningkatan Kecepatan Komputasi (*Computation Speedup*)**: Memecah tugas komputasi berskala besar menjadi sub-tugas paralel yang dieksekusi secara simultan pada banyak inti CPU (*multi-core processors*).
3. **Modularitas Sistem (*Modularity*)**: Membangun sistem operasi dan perangkat lunak menggunakan paradigma modular (seperti pembagian tugas mikrokernel).
4. **Kenyamanan (*Convenience*)**: Memungkinkan pengguna menjalankan banyak tugas saling terhubung secara bersamaan (misalnya mengedit, mengompilasi, dan mendengarkan musik).

Untuk bekerja sama, proses membutuhkan mekanisme **Komunikasi Antar-Proses (*Interprocess Communication - IPC*)**.

### 8.2 Dua Model Fundamental IPC: Shared Memory vs Message Passing

Sistem operasi menyediakan dua model dasar komunikasi antar-proses:

![[so-bab3-ipc-communications-models-14.png]]

> [!info] **Dekonstruksi Analitis Diagram: Communications Models**
> Diagram mengontraskan topologi pertukaran data dua model IPC:
> 
> **(a) Model Memori Berbagi (*Shared Memory*)**:
> - **Mekanisme**: Suatu wilayah memori fisik dipetakan secara simultan ke dalam ruang alamat logis Proses A dan Proses B.
> - **Karakteristik**: Pertukaran data berlangsung secepat kecepatan memori utama (*RAM speed*). Proses membaca dan menulis data langsung ke memori tanpa intervensi kernel berulang. Kendali sinkronisasi sepenuhnya berada di tangan proses pengguna (*user processes*), bukan sistem operasi.
> 
> **(b) Model Penerusan Pesan (*Message Passing*)**:
> - **Mekanisme**: Komunikasi dimediasi oleh kernel sistem operasi melalui antrean pesan (*message queue* $m_0, m_1, m_2, \dots, m_n$).
> - **Karakteristik**: Proses A mengirim pesan ke kernel, dan kernel memindahkan paket pesan tersebut ke Proses B. Sangat berguna untuk mentransfer volume data kecil dan sangat mudah diimplementasikan melintasi simpul jaringan terdistribusi (*distributed systems*). Namun, membutuhkan overhead peralihan mode (*system call context switch*) pada setiap pengiriman pesan.

---
## 9. Masalah Produsen-Konsumen dan Bahaya Kondisi Perlombaan (Race Condition)

### 9.1 Paradigma Masalah Produsen-Konsumen (Producer-Consumer Problem)

> [!info] Definisi Paradigma Produsen-Konsumen
> **Masalah Produsen-Konsumen (*Producer-Consumer Problem*)** adalah paradigma kanonikal untuk proses-proses yang bekerja sama, di mana sebuah proses **Produsen (*Producer*)** menghasilkan informasi/item data yang dikonsumsi oleh proses **Konsumen (*Consumer*)**.

Dua variasi penyangga data (*buffer*):
1. **Unbounded-Buffer (Penyangga Tak Terbatas)**:
   Kapasitas buffer dianggap tidak memiliki batas praktis. Produsen dapat terus menghasilkan item baru tanpa pernah diblokir (*producer never waits*). Konsumen hanya menunggu jika buffer dalam keadaan kosong (*empty*).
2. **Bounded-Buffer (Penyangga Terbatas)**:
   Buffer memiliki ukuran kapasitas fisik tetap sebesar $N$ elemen. Produsen **harus menunggu jika seluruh slot buffer penuh (*buffer full*)**. Konsumen **harus menunggu jika buffer kosong (*buffer empty*)**.

### 9.2 Solusi Bounded-Buffer Menggunakan Memori Berbagi (Circular Buffer)

Implementasi struktur penyangga terbatas berbasis memori berbagi menggunakan struktur array melingkar (*circular array*) dengan dua penunjuk indeks:
```c
#define BUFFER_SIZE 10

typedef struct {
    /* Representasi item data */
} item;

item buffer[BUFFER_SIZE];
int in = 0;   /* Menunjuk ke slot kosong berikutnya tempat produsen menulis */
int out = 0;  /* Menunjuk ke slot terisi pertama tempat konsumen membaca */
```

- **Kondisi Penyangga Kosong**:
  $$	ext{in} == 	ext{out}$$
- **Kondisi Penyangga Penuh**:
  $$(	ext{in} + 1) \pmod{	ext{BUFFER\_SIZE}} == 	ext{out}$$

![[so-bab3-producer-shared-memory-code-15.png]]

> [!info] **Dekonstruksi Algoritma: Proses Produsen (Shared Memory)**
> ```c
> item next_produced;
> while (true) {
>     /* Memproduksi item baru ke next_produced */
>     while (((in + 1) % BUFFER_SIZE) == out)
>         ; /* Do nothing (busy waiting saat buffer penuh) */
>     buffer[in] = next_produced;
>     in = (in + 1) % BUFFER_SIZE;
> }
> ```

![[so-bab3-consumer-shared-memory-code-16.png]]

> [!info] **Dekonstruksi Algoritma: Proses Konsumen (Shared Memory)**
> ```c
> item next_consumed;
> while (true) {
>     while (in == out)
>         ; /* Do nothing (busy waiting saat buffer kosong) */
>     next_consumed = buffer[out];
>     out = (out + 1) % BUFFER_SIZE;
>     /* Mengonsumsi item di next_consumed */
> }
> ```
> 
> **Keterbatasan Kapasitas Solusi Dasar:**
> Algoritma di atas benar secara matematis, namun **hanya dapat mengisi maksimal $	ext{BUFFER\_SIZE} - 1$ elemen**. Jika seluruh slot diisi ($	ext{BUFFER\_SIZE}$ elemen), maka nilai $	ext{in}$ akan sama dengan $	ext{out}$, yang secara ambigu akan diinterpretasikan sistem sebagai kondisi buffer kosong!

---

### 9.3 Pemanfaatan Penuh Buffer dan Fenomena Race Condition

Untuk memungkinkan pengisian seluruh kapasitas buffer ($N$ elemen penuh), pengembang dapat menambahkan variabel integer pencacah bersama: **`int counter = 0;`**.
- Produsen menaikkan nilai pencacah setiap kali menulis item: `counter++;`.
- Konsumen menurunkan nilai pencacah setiap kali membaca item: `counter--;`.

Secara logika tingkat tinggi, solusi ini tampak sempurna. Namun, pada level instruksi mesin perangkat keras mikroprosesor, operasi aritmetika `counter++` dan `counter--` **bukanlah operasi atomik (*atomic operations*)**. Masing-masing operasi dipecah oleh CPU menjadi tiga instruksi mesin terpisah:

$$egin{aligned}
	ext{Operasi } 	exttt{counter++}: & \quad egin{cases} 	ext{register}_1 = 	ext{counter} \ 	ext{register}_1 = 	ext{register}_1 + 1 \ 	ext{counter} = 	ext{register}_1 \end{cases} \
	ext{Operasi } 	exttt{counter--}: & \quad egin{cases} 	ext{register}_2 = 	ext{counter} \ 	ext{register}_2 = 	ext{register}_2 - 1 \ 	ext{counter} = 	ext{register}_2 \end{cases}
\end{aligned}$$

![[so-bab3-race-condition-interleaving-17.png]]

> [!important] **Dekonstruksi Analitis: Interleaving Eksekusi Race Condition**
> Asumsikan nilai awal $	ext{counter} = 5$. Jika produsen dan konsumen mengeksekusi instruksi secara konkuren dan terjadi *preemption* di tengah jalan, urutan eksekusi (*interleaving sequence*) dapat berlangsung sebagai berikut:
> - **$S_0$**: Produsen mengeksekusi $	ext{register}_1 = 	ext{counter}$ $	o \{	ext{register}_1 = 5\}$
> - **$S_1$**: Produsen mengeksekusi $	ext{register}_1 = 	ext{register}_1 + 1$ $	o \{	ext{register}_1 = 6\}$
> - *(Terjadi Context Switch ke Konsumen)*
> - **$S_2$**: Konsumen mengeksekusi $	ext{register}_2 = 	ext{counter}$ $	o \{	ext{register}_2 = 5\}$
> - **$S_3$**: Konsumen mengeksekusi $	ext{register}_2 = 	ext{register}_2 - 1$ $	o \{	ext{register}_2 = 4\}$
> - *(Terjadi Context Switch ke Produsen)*
> - **$S_4$**: Produsen mengeksekusi $	ext{counter} = 	ext{register}_1$ $	o \{	ext{counter} = 6\}$
> - *(Terjadi Context Switch ke Konsumen)*
> - **$S_5$**: Konsumen mengeksekusi $	ext{counter} = 	ext{register}_2$ $	o \{	ext{counter} = 4\}$
> 
> **Kesimpulan Bahaya Kritis**: Nilai akhir variabel pencacah menjadi **$4$** (atau **$6$** jika urutan $S_4$ dan $S_5$ bertukar), padahal lima item diproduksi dan satu dikonsumsi sehingga nilai seharusnya tetap **$5$**!
> 
> **Kondisi Perlombaan (*Race Condition*)** terjadi ketika beberapa proses mengakses dan memanipulasi data bersama secara bersamaan, di mana hasil akhir komputasi bergantung pada urutan eksekusi instruksi yang tidak deterministik. Fenomena ini menuntut mekanisme **Sinkronisasi Proses (*Process Synchronization*)** menggunakan *Mutex* dan *Semaphore* (dibahas mendalam pada Bab 6 dan 7).

---
## 10. Sistem Penerusan Pesan (Message-Passing Systems)

### 10.1 Primitif send() dan receive()

Pada model penerusan pesan (*message-passing*), proses-proses berkomunikasi satu sama lain tanpa menggunakan variabel bersama. Sistem operasi menyediakan fasilitas IPC minimal dengan dua operasi primitif:
- **`send(message)`**: Mengirimkan pesan ke penerima.
- **`receive(message)`**: Menerima pesan dari pengirim.

Ukuran muatan pesan (*message payload size*) dapat dirancang berukuran tetap (*fixed size*) atau bervariasi (*variable size*).

Jika dua proses $P$ dan $Q$ hendak bertukar informasi, mereka harus terlebih dahulu membangun **Tautan Komunikasi (*Communication Link*)** di antara keduanya, lalu mengeksekusi primitif `send` dan `receive`.

### 10.2 Karakteristik Tautan Komunikasi: Langsung vs Tak Langsung

Secara logis, pembentukan tautan komunikasi dapat diklasifikasikan ke dalam dua metode:

#### 1. Komunikasi Langsung (*Direct Communication*)
Setiap proses yang ingin berkomunikasi harus menyebutkan identitas nama proses pasangannya secara eksplisit (*symmetric addressing*):
- `send(P, message)`: Mengirim pesan langsung ke proses $P$.
- `receive(Q, message)`: Menerima pesan langsung dari proses $Q$.

**Karakteristik Tautan Langsung**: Tautan terbentuk secara otomatis antara setiap pasangan proses yang berkomunikasi; tepat ada satu tautan untuk setiap pasangan proses; tautan biasanya bersifat dua arah (*bidirectional*).
**Kelemahan Arsitektur**: Modularitas kode rendah (*hard-coded process identifiers*). Jika pengidentifikasi PID suatu proses berubah, seluruh kode sumber proses lain yang merujuknya harus diperbarui.

#### 2. Komunikasi Tak Langsung (*Indirect Communication*)
Pesan dikirim dan diterima melalui perantara wadah penampung abstrak yang disebut **Kotak Surat (*Mailbox*)** atau **Port Jaringan (*Port*)**. Setiap mailbox memiliki pengidentifikasi integer unik.
- `send(A, message)`: Mengirim pesan ke mailbox $A$.
- `receive(A, message)`: Menerima pesan dari mailbox $A$.

**Karakteristik Tautan Tak Langsung**: Tautan komunikasi hanya terbentuk jika kedua proses berbagi mailbox yang sama; satu tautan dapat diasosiasikan dengan banyak proses berbeda; sepasang proses dapat berbagi beberapa tautan komunikasi independen.

**Dilema Berbagi Mailbox (*Mailbox Sharing Problem*)**:
Jika proses $P_1$ mengirim pesan ke mailbox $A$, sementara proses $P_2$ dan $P_3$ sama-sama mengeksekusi `receive(A, message)`, proses manakah yang berhak menerima pesan tersebut?
Solusi desain sistem operasi:
1. Membatasi tautan agar hanya boleh diasosiasikan dengan maksimal dua proses.
2. Mengizinkan hanya satu proses pada satu waktu untuk mengeksekusi operasi `receive`.
3. Mengizinkan sistem operasi memilih penerima secara acak/arbitrer (*system selects receiver*), dan memberi notifikasi ke pengirim mengenai identitas penerima terpilih.

### 10.3 Sinkronisasi Pesan: Pemblokiran (Blocking) vs Non-Pemblokiran (Non-blocking)

Pertukaran pesan dapat diimplementasikan menggunakan semantik sinkron atau asinkron:

- **Pemblokiran (*Blocking*) — Dianggap Sinkron (*Synchronous*)**:
  - **Blocking Send**: Proses pengirim diblokir (*suspended*) hingga pesan berhasil diterima oleh proses penerima atau tersimpan di mailbox.
  - **Blocking Receive**: Proses penerima diblokir hingga pesan tersedia untuk dibaca.
- **Non-Pemblokiran (*Non-blocking*) — Dianggap Asinkron (*Asynchronous*)**:
  - **Non-blocking Send**: Pengirim mengirimkan pesan dan langsung melanjutkan eksekusinya tanpa menunggu.
  - **Non-blocking Receive**: Penerima mengambil pesan yang valid jika tersedia, atau segera menerima nilai `null` jika tidak ada pesan.
- **Rendezvous**:
  Kondisi khusus yang tercipta ketika **operasi `send` dan `receive` sama-sama bertipe blocking**. Pengirim dan penerima bertemu tepat pada titik sinkronisasi waktu pertukaran data tanpa memerlukan penyangga memori perantara.

### 10.4 Kapasitas Penyangga (Buffering: Zero, Bounded, Unbounded)

Antrean pesan yang melekat pada tautan komunikasi dapat diimplementasikan dalam tiga kapasitas:
1. **Kapasitas Nol (*Zero Capacity - 0 Messages*)**:
   Tautan tidak memiliki antrean penyimpanan pesan sama sekali. Pengirim **wajib menunggu (*must wait*)** hingga penerima siap menerima pesan secara langsung (*rendezvous*).
2. **Kapasitas Terbatas (*Bounded Capacity - $n$ Messages*)**:
   Tautan memiliki antrean berkapasitas tetap sebesar $n$ pesan. Jika antrean belum penuh, pengirim dapat mengirim pesan tanpa menunggu. Jika antrean penuh ($n$ pesan), pengirim diblokir hingga ada ruang kosong yang dibebaskan oleh penerima.
3. **Kapasitas Tak Terbatas (*Unbounded Capacity - $\infty$ Messages*)**:
   Panjang antrean secara teoretis tidak terbatas. Pengirim **tidak pernah diblokir (*sender never waits*)**, berapapun banyaknya pesan yang dikirimkan.

---
## 11. Implementasi Konkret Sistem IPC

### 11.1 POSIX Shared Memory API (shm_open, ftruncate, mmap)

Standar POSIX menyediakan antarmuka memori berbagi modern berbasis deskriptor berkas semu di memori (*memory-mapped files*):

1. **`shm_open()`**: Membuat atau membuka objek memori berbagi:
   ```c
   int shm_fd = shm_open(name, O_CREAT | O_RDWR, 0666);
   ```
2. **`ftruncate()`**: Mengonfigurasi kapasitas ukuran fisik objek memori dalam satuan byte:
   ```c
   ftruncate(shm_fd, 4096);
   ```
3. **`mmap()`**: Memetakan objek memori bersama ke dalam ruang alamat virtual proses aktif, mengembalikan pointer memori:
   ```c
   void *ptr = mmap(0, SIZE, PROT_READ | PROT_WRITE, MAP_SHARED, shm_fd, 0);
   ```
4. **`shm_unlink()`**: Melepaskan dan menghapus objek memori berbagi dari sistem.

![[so-bab3-posix-shared-memory-producer-18.png]]

> [!info] **Dekonstruksi Teknis Kode C: POSIX Shared Memory Producer**
> Kode program produsen mendemonstrasikan penulisan string ke memori berbagi:
> - Mengalokasikan objek berukuran `SIZE = 4096` dengan nama `"OS"`.
> - Menulis string `"Hello"` dan `"World!"` ke memori menggunakan fungsi `sprintf(ptr, ...)`. Pointer `ptr` dimajukan sesuai panjang string `strlen()` untuk penulisan berurutan.

![[so-bab3-posix-shared-memory-consumer-19.png]]

> [!info] **Dekonstruksi Teknis Kode C: POSIX Shared Memory Consumer**
> Kode program konsumen mendemonstrasikan pembacaan data:
> - Membuka objek `"OS"` dengan mode hanya baca (`O_RDONLY`).
> - Memetakan memori dengan proteksi `PROT_READ`.
> - Membaca dan menampilkan isi string memori menggunakan `printf("%s", (char *)ptr);`.
> - Mengakhiri sesi dengan memanggil `shm_unlink(name)` untuk menghapus segmen dari kernel.

### 11.2 Komunikasi Berbasis Pesan Mikrokernel Mach

Sistem operasi **Mach** (fondasi kernel macOS/Darwin) mengadopsi komunikasi berbasis pesan secara murni. Bahkan seluruh panggilan sistem di Mach diimplementasikan sebagai pesan (*even system calls are messages*).

Karakteristik IPC Mach:
- Setiap tugas (*task*) diberikan dua port komunikasi otomatis saat penciptaan: **Kernel Port** dan **Notify Port**.
- Pertukaran pesan dilakukan menggunakan fungsi serbaguna **`mach_msg()`**.
- Port baru dialokasikan via panggilan sistem `mach_port_allocate()`.
- Opsi pengiriman saat antrean mailbox penuh:
  1. Menunggu tanpa batas (*wait indefinitely*).
  2. Menunggu paling lama $n	ext{ milidetik}$ (*wait at most $n$ milliseconds*).
  3. Langsung kembali tanpa memblokir (*return immediately*).
  4. Menyimpan pesan sementara di cache (*temporarily cache a message*).

### 11.3 Local Procedure Calls (LPC) pada Microsoft Windows

Pada sistem operasi Microsoft Windows, komunikasi antar-proses lokal pada mesin yang sama dioptimalkan melalui fasilitas **Advanced Local Procedure Call (LPC)**.

![[so-bab3-windows-local-procedure-calls-lpc-20.png]]

> [!info] **Dekonstruksi Analitis Diagram: Alur Kerja Windows LPC**
> Diagram mengilustrasikan mekanisme pertukaran pesan LPC:
> 1. Klien membuka handle ke objek **Connection Port** publik yang dimiliki subsistem peladen (*Server*).
> 2. Klien mengirimkan pesan permintaan koneksi (*Connection request*).
> 3. Peladen menerima permintaan, membuat dua **Private Communication Ports** baru, dan mengembalikan salah satu handle port tersebut ke klien.
> 4. Klien dan peladen menggunakan handle port privat masing-masing untuk mengirim pesan, menerima callback, dan mendengarkan balasan secara aman.
> 5. **Optimasi Ukuran Pesan (*Shared Section Object*)**:
>    - Untuk pesan berukuran kecil ($\le 256	ext{ byte}$), data pesan disalin langsung melalui antrean port kernel.
>    - Untuk pesan berukuran besar ($> 256	ext{ byte}$), sistem LPC secara otomatis mengalokasikan **Shared Section Object** (wilayah memori bersama) di antara klien dan server guna menghindari penalti penyalinan data memori yang lambat.

### 11.4 Pipa Data (Pipes): Pipa Biasa (Anonymous) vs Pipa Bernama (FIFO)

Pipa (*Pipe*) bertindak sebagai saluran data (*conduit*) yang menghubungkan aliran keluaran suatu proses langsung ke aliran masukan proses lainnya.

```
                          TAKSONOMI PIPA (PIPES)
                                     |
         +---------------------------+---------------------------+
         |                                                       |
         v                                                       v
  Pipa Biasa (Ordinary / Anonymous)                 Pipa Bernama (Named / FIFO)
  - Searah (Unidirectional)                         - Dua arah (Bidirectional)
  - Butuh relasi Induk-Anak                         - Tidak butuh relasi keluarga
  - Dibuat via pipe(fd) di memori                   - Muncul di filesystem via mkfifo
  - Hilang saat proses terminasi                    - Persisten di filesystem
```

![[so-bab3-ordinary-pipes-producer-consumer-21.png]]

> [!info] **Dekonstruksi Analitis Diagram: Ordinary Pipes Data Flow**
> - **Inisialisasi**: Panggilan `pipe(int fd[2])` menciptakan dua deskriptor berkas:
>   - `fd[0]`: Ujung pembacaan pipa (*read-end*).
>   - `fd[1]`: Ujung penulisan pipa (*write-end*).
> - **Alur Produsen-Konsumen**: Proses induk menulis data ke `fd[1]`. Aliran byte mengalir melalui pipa di memori kernel, dan proses anak membaca data tersebut melalui `fd[0]`.
> - **Sifat Searah (*Unidirectional*)**: Jika komunikasi dua arah bolak-balik diperlukan, dua pipa independen yang berlawanan arah harus dibuat secara terpisah.

---
## 12. Komunikasi dalam Sistem Klien-Peladen (Client-Server Systems)

### 12.1 Komunikasi Soket Jaringan (Network Sockets)

> [!info] Definisi Soket
> **Soket (*Socket*)** didefinisikan sebagai titik akhir (*endpoint*) terluar untuk komunikasi dua arah melintasi jaringan komputer. Sebuah soket dibentuk secara unik melalui **konkatenasi antara Alamat IP (*IP Address*) dan Nomor Port (*Port Number*)**.

Sebagai contoh, penulisan soket `161.25.19.8:1625` merujuk ke nomor port $1625$ pada komputer host dengan alamat IP $161.25.19.8$.

![[so-bab3-socket-communication-endpoints-22.png]]

> [!info] **Dekonstruksi Analitis Diagram: Socket Communication**
> Diagram mengilustrasikan pembentukan sesi komunikasi antara dua mesin melalui pasangan soket (*pair of sockets*):
> - **Host Klien $X$ (`146.86.5.20`)**: Menetapkan nomor port dinamis (*ephemeral port*) $> 1024$, yaitu port $1625$, membentuk soket `146.86.5.20:1625`.
> - **Web Server (`161.25.19.8`)**: Menjalankan daemon HTTP yang mendengarkan pada *well-known port* standar $80$, membentuk soket `161.25.19.8:80`.
> - **Loopback Address**: Sistem operasi menyediakan alamat IP semu khusus `127.0.0.1` (*localhost*) untuk pengujian aplikasi jaringan antar-proses pada mesin yang sama tanpa melibatkan kartu jaringan fisik.
> - **Tiga Paradigma Soket**:
>   1. *Connection-oriented* (TCP): Menggunakan kelas `Socket` dan `ServerSocket` untuk pertukaran aliran byte andal terurut.
>   2. *Connectionless* (UDP): Menggunakan kelas `DatagramSocket` untuk pengiriman paket independen berkecepatan tinggi tanpa jaminan urutan.
>   3. *MulticastSocket*: Memungkinkan penyebaran data ke banyak penerima simultan dalam grup multicast.

### 12.2 Panggilan Prosedur Jarak Jauh (Remote Procedure Calls - RPC)

> [!important] Definisi Remote Procedure Call (RPC)
> **Panggilan Prosedur Jarak Jauh (*Remote Procedure Call - RPC*)** adalah paradigma komputasi terdistribusi yang mengabstraksikan pemanggilan fungsi atau prosedur, sehingga pemanggilan fungsi yang berlokasi pada sistem jarak jauh tampak seolah-olah seperti pemanggilan fungsi lokal biasa di dalam ruang alamat program itu sendiri.

Tantangan dan Komponen Arsitektur RPC:
1. **Stub Klien (*Client-Side Stub*)**: Proksi lokal di sisi klien yang mencari lokasi server dan melakukan **pembungkusan parameter (*marshalling*)** ke dalam format pesan jaringan standar.
2. **Stub Peladen (*Server-Side Stub*)**: Komponen penerima di sisi server yang membongkar pesan parameter (*unmarshalling*) dan memanggil prosedur aktual di server.
3. **Representasi Data Eksternal (*External Data Representation - XDR*)**: Format data standar yang mengatasi perbedaan arsitektur mesin mikroprosesor, seperti perbedaan urutan byte *Big-Endian* vs *Little-Endian*.
4. **Semantik Penanganan Kegagalan**: Memastikan pesan dieksekusi secara tepat (*exactly once*) alih-alih paling banyak satu kali (*at most once*) melalui penyematan cap waktu (*timestamps*) dan ID transaksi unik.

![[so-bab3-execution-of-rpc-flowchart-23.png]]

> [!info] **Dekonstruksi Analitis Diagram: Alur Eksekusi Protokol RPC**
> Diagram alur membedah koordinasi berantai antara klien, layanan pencari (*matchmaker*), dan peladen:
> 1. Aplikasi pengguna di sisi klien memanggil fungsi RPC ke kernel untuk mengeksekusi prosedur $X$.
> 2. Kernel klien mengirim pesan ke layanan **Matchmaker / Portmapper** di peladen untuk menanyakan nomor port daemon yang menangani prosedur $X$.
> 3. Matchmaker peladen mencari port, dan mengembalikan nomor port $P$ ke kernel klien.
> 4. Kernel klien memasang nomor port $P$ ke dalam paket RPC message.
> 5. Kernel klien mengirimkan pesan RPC (berisi parameter termarshall) ke port $P$.
> 6. Daemon peladen yang mendengarkan di port $P$ menerima pesan, mengeksekusi prosedur, dan menghasilkan keluaran.
> 7. Daemon mengirimkan paket balasan keluaran (*output*) kembali ke kernel klien.
> 8. Kernel klien menerima balasan dan menyerahkan hasil komputasi ke aplikasi pengguna.

---
## 13. Rangkuman Bab 3

### Tujuan & Ruang Lingkup
Bab ini menguraikan konsep dasar proses sebagai unit eksekusi terisolasi di dalam sistem operasi. Pembahasan mencakup struktur memori proses, siklus hidup lima status proses, representasi blok kendali proses (PCB / `task_struct`), dinamika antrean penjadwalan, analisis biaya peralihan konteks (*context switch*), operasi pembuatan dan terminasi proses, bahaya konkurensi kondisi perlombaan (*race condition*), serta taksonomi komprehensif mekanisme komunikasi antar-proses (IPC) mulai dari memori berbagi, penerusan pesan, pipa, soket, hingga RPC.

### Ringkasan per Subbab

#### 1. Konsep Fundamental Proses (Process Concept)
Proses adalah entitas aktif berupa program yang sedang dieksekusi di memori utama. Ruang alamat proses didekomposisi menjadi empat segmen utama: segmen teks (kode mesin), segmen data (variabel global/statis terinisialisasi dan BSS), heap (alokasi memori dinamis yang bertumbuh ke atas), dan stack (variabel lokal dan parameter fungsi yang bertumbuh ke bawah).

#### 2. Status Proses dan Siklus Hidup Eksekusi (Process State)
Proses bertransisi melintasi lima status diskret: *New* (pembuatan), *Ready* (menunggu giliran CPU), *Running* (instruksi dieksekusi CPU), *Waiting* (menunggu peristiwa/I/O), dan *Terminated* (selesai). Pemicu transisi mencakup *admitted*, *scheduler dispatch*, interupsi pewaktu (*quantum expiration*), pemblokiran I/O, dan penyelesaian I/O.

#### 3. Blok Kendali Proses (Process Control Block - PCB)
PCB adalah repositori memori kernel yang menyimpan seluruh konteks proses: nomor PID, Program Counter ($PC$), register CPU, informasi penjadwalan, informasi manajemen memori, akuntansi, dan status I/O. Di Linux, proses dimodelkan oleh `struct task_struct` yang dikaitkan ke dalam senarai berantai ganda melingkar dengan pointer global `current`. Konsep *thread* memperluas proses untuk memiliki banyak alur kendali independen dalam ruang alamat yang sama.

#### 4. Penjadwalan Proses dan Model Antrean
Penjadwal CPU mengatur proses melintasi antrean penjadwalan: *Ready Queue* (senarai proses siap jalan di RAM) dan *Wait Queues* (antrean proses menunggu perangkat I/O). Diagram antrean memodelkan perpindahan proses dari ready queue menuju CPU, diselingi permintaan I/O, habisnya kuantum waktu, pembuatan anak, atau interupsi.

#### 5. Peralihan Konteks (Context Switch)
Context switch adalah mekanisme penyimpanan kondisi proses lama ke PCB-nya dan pemuatan kondisi tersimpan proses baru dari PCB-nya ke register CPU. Durasi peralihan konteks adalah beban overhead murni (*pure overhead*) di mana CPU tidak melakukan komputasi pengguna yang berguna. Penurunan penalti switch didukung oleh perangkat keras dengan multi-register set.

#### 6. Multitasking pada Lingkungan Perangkat Bergerak
Sistem operasi bergerak membatasi proses latar belakang demi menghemat daya baterai dan memori. Android mengelola proses melalui hierarki kepentingan (Foreground, Visible, Service, Background, Empty Process) dan mengaktifkan *Low Memory Killer* (LMK) untuk mematikan proses dari yang paling tidak penting saat memori menipis.

#### 7. Operasi Siklus Hidup Proses
Proses dibuat melalui relasi hierarkis induk-anak (Process Tree) berakar pada `systemd` (PID 1). Pada UNIX, proses dibuat via `fork()` (duplikasi ruang alamat) dan `exec()` (pemuatan biner baru); pada Windows via `CreateProcess()`. Terminasi sukarela via `exit()` dan paksa via `abort()`. Anak yang selesai sebelum induk memanggil `wait()` menjadi *Zombie*; anak yang ditinggal mati induk menjadi *Orphan* dan diadopsi oleh `systemd`. Chrome menerapkan arsitektur multi-proses (Browser, Renderer terisolasi sandbox, Plugin) untuk mencegah kegagalan fatal satu tab meruntuhkan seluruh peramban.

#### 8. Komunikasi Antar-Proses (IPC)
Proses bekerja sama (*cooperating processes*) membutuhkan IPC untuk berbagi informasi, komputasi paralel, dan modularitas. IPC terbagi ke dalam dua model fundamental: *Shared Memory* (sangat cepat berbasis RAM, sinkronisasi dikendalikan proses pengguna) dan *Message Passing* (dimediasi kernel, cocok untuk volume data kecil dan sistem terdistribusi).

#### 9. Masalah Produsen-Konsumen dan Race Condition
Paradigma produsen-konsumen dapat diimplementasikan dengan circular array bounded-buffer berkapasitas $N-1$. Penggunaan variabel bersama `counter` untuk mengisi $N$ elemen memicu bahaya **Race Condition**, di mana operasi non-atomik `counter++` dan `counter--` menghasilkan inkonsistensi nilai akhir akibat interleaving instruksi mesin CPU yang tidak tersinkronisasi.

#### 10. Sistem Penerusan Pesan (Message Passing)
Mengandalkan primitif `send()` dan `receive()`. Tautan komunikasi dapat bersifat langsung (penamaan eksplisit simetris) atau tak langsung (melalui Mailbox/Port). Sinkronisasi dapat bertipe blocking (sinkron) atau non-blocking (asinkron); pertemuan dua operasi blocking disebut *rendezvous*. Penyangga tautan memiliki tiga kapasitas: zero (rendezvous), bounded (antrean $n$), dan unbounded (antrean $\infty$).

#### 11. Implementasi Konkret Sistem IPC
Mencakup POSIX Shared Memory API (`shm_open`, `ftruncate`, `mmap`, `shm_unlink`), sistem pesan mikrokernel Mach (`mach_msg` dengan port Kernel dan Notify), Windows LPC (Connection Port, private communication ports, dan Shared Section Object $> 256	ext{ byte}$), serta Pipa (Ordinary Pipes searah berbasis relasi induk-anak vs Named Pipes dua arah yang persisten di filesystem).

#### 12. Komunikasi Sistem Klien-Peladen
Soket bertindak sebagai titik akhir komunikasi jaringan berbasis konkatenasi Alamat IP dan Nomor Port (mendukung TCP, UDP, dan Multicast). RPC (*Remote Procedure Call*) mengabstraksikan pemanggilan prosedur jaringan melalui proksi *Client Stub* (marshalling parameter) dan *Server Stub* (unmarshalling), format representasi XDR (*endianness*), serta layanan Matchmaker.

---

### Poin Kunci

> [!important] **Poin-Poin Kritis & Formula Esensial Bab 3**
> 1. **Dua Entitas Memori Dinamis**: Stack bertumbuh ke bawah (*downward*) menyimpan data fungsi sementara, sedangkan Heap bertumbuh ke atas (*upward*) menyimpan alokasi dinamis `malloc()`.
> 2. **Kondisi Penyangga Melingkar (Circular Buffer)**:
>    $$	ext{Buffer Kosong} \iff 	ext{in} == 	ext{out}$$
>    $$	ext{Buffer Penuh} \iff (	ext{in} + 1) \pmod{	ext{BUFFER\_SIZE}} == 	ext{out}$$
> 3. **Nilai Kembalian Primitif `fork()`**:
>    $$	ext{PID} = egin{cases} > 0 & : 	ext{Diterima proses induk (berisi PID anak)} \ 0 & : 	ext{Diterima proses anak} \ < 0 & : 	ext{Gagal (Fork Error)} \end{cases}$$
> 4. **Anatomi Race Condition**: Operasi `counter++` dan `counter--` bukan operasi atomik; interleaving 3 instruksi mesin register di tingkat CPU dapat merusak konsistensi data bersama.
> 5. **Definisi Formal Socket**:
>    $$	ext{Socket} = \langle 	ext{IP Address} 
angle : \langle 	ext{Port Number} 
angle$$
> 6. **Zombie vs Orphan**: Zombi terjadi jika anak mati tetapi induk belum memanggil `wait()`; Yatim piatu terjadi jika induk mati mendahului anak (diadopsi oleh PID 1 `systemd`).
> 7. **Kompensasi Overhead Context Switch**: Context switch adalah biaya murni (*pure overhead*); perangkat keras multi-register set mengurangi penyalinan memori dengan mengalihkan pointer register aktif.

---

### Tabel Perbandingan Mekanisme Komunikasi Antar-Proses (IPC)

| Parameter Evaluasi | Memori Berbagi (Shared Memory) | Penerusan Pesan (Message Passing) | Pipa Biasa (Ordinary Pipe) | Pipa Bernama (Named Pipe / FIFO) | Soket Jaringan (Sockets) | Remote Procedure Call (RPC) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Lokasi Pertukaran Data** | Wilayah RAM bersama | Antrean memori kernel | Penyangga memori kernel | Penyangga memori kernel | Tumpukan protokol jaringan (TCP/IP) | Format pesan jaringan terabstraksi (XDR) |
| **Kecepatan / Throughput** | Maksimal (Kecepatan bus RAM) | Menengah (Overhead syscall kernel) | Cepat (Aliran byte streaming) | Cepat (Aliran byte streaming) | Menengah-Lambat (Latensi jaringan) | Menengah-Lambat (Marshalling + jaringan) |
| **Ketergantungan Kernel** | Hanya saat inisialisasi awal | Terlibat pada setiap send/receive | Terlibat saat read/write I/O | Terlibat saat read/write I/O | Terlibat penuh pada stack soket | Terlibat penuh pada stack soket |
| **Kebutuhan Relasi Proses** | Tidak perlu | Tidak perlu | Wajib relasi Induk-Anak (*Parent-Child*) | Bebas (Tidak butuh relasi proses) | Bebas (Lintas mesin / host berbeda) | Bebas (Lintas mesin / host berbeda) |
| **Arah Aliran Data** | Dua arah (*Bidirectional*) | Dua arah (*Bidirectional*) | Searah (*Unidirectional*) | Dua arah (*Bidirectional*) | Dua arah (*Full-duplex*) | Dua arah (*Request-Reply*) |
| **Cakupan Sistem** | Mesin lokal tunggal | Lokal atau Terdistribusi | Mesin lokal tunggal | Mesin lokal tunggal | Jaringan lokal & Internet | Jaringan lokal & Internet |

---

### Kesimpulan Bab
Setelah mempelajari Bab 3, pembaca diharapkan mampu menguasai konsep esensial manajemen proses: bagaimana sistem operasi mengisolasi ruang alamat proses di memori, bagaimana siklus transisi status dikendalikan oleh penjadwal melalui struktur data PCB dan senarai antrean, bagaimana relasi hierarkis proses diciptakan dan diterminasi secara aman, serta bagaimana mengevaluasi trade-off arsitektural antara performa mentah *Shared Memory* dan kenyamanan abstraksi modular *Message Passing*, Pipa, Soket, dan RPC.

---
## 14. Peta Konsep

```mermaid
mindmap
  root((Manajemen Proses))
    Konsep Dasar Proses
      Entitas Aktif di Memori
      Segmen Teks Data Heap Stack
      Tata Letak Memori Bahasa C
    Status Siklus Hidup Proses
      Status New Ready Running
      Status Waiting dan Terminated
      Diagram Transisi Status
    Blok Kendali Proses PCB
      Struktur Data task struct
      Pointer Current Melingkar
      Pengantar Konsep Thread
    Penjadwalan Antrean Proses
      Ready Queue dan Wait Queue
      Model Antrean Siklus Eksekusi
    Peralihan Konteks CPU
      Penyimpanan Pemulihan State PCB
      Biaya Overhead Murni Sistem
      Dukungan Multi Register Set
    Multitasking Sistem Bergerak
      Keterbatasan Sumber Daya Layar
      Hierarki Kepentingan Proses Android
    Operasi Pembuatan Terminasi
      Relasi Induk Anak Process Tree
      Panggilan Fork Exec dan CreateProcess
      Proses Zombie dan Orphan
      Arsitektur Multi Proses Chrome
    Model Komunikasi IPC
      Shared Memory Berkecepatan Tinggi
      Message Passing Termediasi Kernel
    Masalah Produsen Konsumen
      Penyangga Terbatas Bounded Buffer
      Bahaya Kondisi Race Condition
      Kebutuhan Sinkronisasi Proses
    Sistem Penerusan Pesan
      Primitif Send dan Receive
      Tautan Langsung dan Tidak Langsung
      Sinkronisasi Blocking Non blocking
      Kapasitas Buffering Antrean
    Implementasi Nyata IPC
      Standar POSIX Shared Memory
      Mikrokernel Mach Port Message
      Windows Local Procedure Calls
      Pipa Biasa dan Pipa Bernama
    Komunikasi Klien Peladen
      Soket Jaringan IP Port
      Remote Procedure Calls RPC
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah eksplorasi dari simpul akar **Manajemen Proses**, lalu telusuri cabang **Konsep Dasar Proses**, **Status Siklus Hidup Proses**, dan **Blok Kendali Proses PCB** untuk memahami struktur statis dan dinamis sebuah proses di memori. Lanjutkan ke cabang **Penjadwalan Antrean Proses**, **Peralihan Konteks CPU**, dan **Operasi Pembuatan Terminasi** guna memahami bagaimana prosesor mengeksekusi dan mengorkestrasi siklus hidup proses secara konkuren. Terakhir, perdalam cabang **Model Komunikasi IPC**, **Masalah Produsen Konsumen**, **Sistem Penerusan Pesan**, **Implementasi Nyata IPC**, dan **Komunikasi Klien Peladen** untuk menguasai mekanisme koordinasi data antar-proses lokal maupun melintasi jaringan komputer.

---

## 15. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

# **📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ini menguraikan dekonstruksi konsep **Thread** sebagai unit dasar pemanfaatan CPU (*basic unit of CPU utilization*) dan fondasi eksekusi konkuren pada arsitektur komputasi modern. Pembahasan diawali dengan motivasi efisiensi *light-weight thread* dibandingkan *heavy-weight process*, pembedahan struktur internal proses multi-thread, serta analisis perbedaan fundamental antara konkurensi (*concurrency*) dan paralelisme (*parallelism*). Selanjutnya, dibedah batas matematis percepatan performa prosesor multi-core melalui **Hukum Amdahl (*Amdahl's Law*)**, taksonomi model pemetaan multithreading (*Many-to-One, One-to-One, Many-to-Many, Two-Level*), penggunaan pustaka thread eksplisit (POSIX Pthreads, Win32 Threads, Java Threads), serta paradigma modern *implicit threading* mencakup *Thread Pools*, *Fork-Join Framework*, OpenMP, Apple Grand Central Dispatch (GCD), dan Intel TBB. Bab ini ditutup dengan analisis isu-isu kritis multithreading (semantik `fork()`/`exec()`, penanganan sinyal, pembatalan thread asinkron vs tertunda, *Thread-Local Storage*, dan *Scheduler Activations* LWP) serta representasi konkret thread pada kernel Windows (ETHREAD/KTHREAD/TEB) dan Linux (`clone()` flags).

---

## **📑 Daftar Isi**

- [[#1. Ikhtisar dan Motivasi Konsep Thread (Overview & Motivation)]]
  - [[#1.1 Hakikat Thread: Unit Pemanfaatan CPU Ringan]]
  - [[#1.2 Arsitektur Peladen Multithreaded (Multithreaded Server Architecture)]]
  - [[#1.3 Dekonstruksi Anatomi: Proses Thread Tunggal vs Multi-Thread]]
  - [[#1.4 Empat Keuntungan Utama Multithreading (Benefits)]]
- [[#2. Pemrograman Multi-Core dan Batas Kinerja Amdahl (Multicore Programming)]]
  - [[#2.1 Tantangan Pemrograman pada Sistem Multi-Core]]
  - [[#2.2 Konkurensi vs Paralelisme (Concurrency vs Parallelism)]]
  - [[#2.3 Paralelisme Data vs Paralelisme Tugas (Data and Task Parallelism)]]
  - [[#2.4 Analisis Matematis Hukum Amdahl (Amdahl's Law)]]
- [[#3. Model-Model Multithreading (Multithreading Models)]]
  - [[#3.1 Dikotomi Thread Pengguna vs Thread Kernel]]
  - [[#3.2 Model Many-to-One]]
  - [[#3.3 Model One-to-One]]
  - [[#3.4 Model Many-to-Many]]
  - [[#3.5 Model Dua Tingkat (Two-Level Model)]]
- [[#4. Pustaka Thread Eksplisit (Thread Libraries)]]
  - [[#4.1 Standar POSIX Pthreads (IEEE 1003.1c)]]
  - [[#4.2 Pustaka Thread Windows (Win32 API)]]
  - [[#4.3 Pustaka Thread Java dan Executor Framework]]
- [[#5. Paradigma Threading Implisit (Implicit Threading)]]
  - [[#5.1 Kolam Thread (Thread Pools)]]
  - [[#5.2 Paralelisme Percabangan-Penyatuan (Fork-Join Parallelism)]]
  - [[#5.3 Pemrograman Paralel OpenMP Direktif Kompilator]]
  - [[#5.4 Apple Grand Central Dispatch (GCD)]]
  - [[#5.5 Intel Threading Building Blocks (TBB)]]
- [[#6. Isu-Isu Kritis dalam Multithreading (Threading Issues)]]
  - [[#6.1 Semantik Panggilan Sistem fork() dan exec()]]
  - [[#6.2 Mekanisme Penanganan Sinyal (Signal Handling)]]
  - [[#6.3 Pembatalan Thread (Thread Cancellation: Asynchronous vs Deferred)]]
  - [[#6.4 Penyimpanan Data Lokal Thread (Thread-Local Storage - TLS)]]
  - [[#6.5 Aktivasi Penjadwal dan Lightweight Process (LWP)]]
- [[#7. Studi Kasus Implementasi Thread pada Sistem Operasi Nyata]]
  - [[#7.1 Arsitektur Thread Windows (ETHREAD, KTHREAD, dan TEB)]]
  - [[#7.2 Arsitektur Thread Linux (Panggilan clone dan Manajemen Task)]]
- [[#8. Rangkuman Bab 4]]
- [[#9. Peta Konsep]]
- [[#10. Catatan Terkait & Jejaring Pengetahuan]]

---
## 1. Ikhtisar dan Motivasi Konsep Thread (Overview & Motivation)

### 1.1 Hakikat Thread: Unit Pemanfaatan CPU Ringan

> [!info] Definisi Thread
> **Thread** adalah unit dasar dari pemanfaatan CPU (*a basic unit of CPU utilization*). Thread merepresentasikan alur kendali eksekusi independen di dalam sebuah proses. Sebuah thread memiliki **Program Counter ($PC$)**, set register prosesor, dan ruang tumpukan (*stack*) sendiri, namun **berbagi segmen kode (*text*), segmen data, dan sumber daya sistem operasi** (seperti tabel berkas terbuka dan sinyal) dengan thread-thread lain yang berada di dalam proses yang sama.

Dalam paradigma komputasi klasik, setiap proses hanya memiliki satu alur eksekusi tunggal (*heavy-weight process*). Pembuatan proses baru melalui pemanggilan `fork()` membutuhkan alokasi ruang alamat memori virtual baru dan duplikasi struktur data kontrol proses, yang memakan waktu dan sumber daya komputasi secara signifikan. Sebaliknya, pembuatan thread (*thread creation*) bersifat **ringan (*light-weight*)** karena thread baru langsung memanfaatkan ruang alamat memori yang sudah dialokasikan oleh proses induknya.

Aplikasi komputasi modern umumnya dirancang menggunakan paradigma multi-thread (*multithreaded applications*). Sebagai contoh konkret:
- Pada aplikasi pengolah kata (*word processor*): Satu thread bertugas menampilkan antarmuka grafis dan menerima input ketukan keyboard, thread kedua melakukan pemeriksaan tata bahasa dan ejaan (*spell checking*) di latar belakang, dan thread ketiga secara otomatis menyimpan dokumen secara berkala ke diska.
- Pada peramban web (*web browser*): Satu thread merender tampilan teks dan grafis, sementara thread-thread lain mengunduh gambar dan data multimedia dari jaringan secara paralel.

### 1.2 Arsitektur Peladen Multithreaded (Multithreaded Server Architecture)

Salah satu aplikasi paling vital dari konsep thread adalah pada perancangan peladen jaringan (*network servers*, seperti web server atau database server).

![[so-bab4-multithreaded-server-architecture-02.png]]

> [!info] **Dekonstruksi Analitis Diagram: Multithreaded Server Architecture**
> Diagram di atas memodelkan alur koordinasi peladen modern dalam menangani lonjakan permintaan klien secara efisien:
> 1. **(1) Permintaan Masuk (*Client Request*)**: Klien mengirimkan paket permintaan koneksi ke peladen jaringan.
> 2. **(2) Penciptaan Thread Layanan (*Create New Thread*)**: Alih-alih membuat proses anak baru yang lambat atau melayani klien secara serial, peladen utama segera menginstansiasi sebuah thread ringan baru (*thread*) untuk menangani permintaan klien tersebut secara eksklusif.
> 3. **(3) Melanjutkan Mendengarkan (*Resume Listening*)**: Peladen utama segera kembali ke status mendengarkan (*listening state*) untuk menerima dan melayani permintaan dari klien-klien berikutnya tanpa terblokir (*non-blocking*).

Jika peladen beroperasi dengan model proses tunggal (*single-process*), peladen hanya dapat melayani satu klien pada satu waktu. Klien-klien lain harus mengantre lama hingga klien pertama selesai. Jika peladen membuat proses baru (`fork()`) untuk setiap klien, kapasitas memori server akan cepat habis terkuras akibat overhead duplikasi proses. Arsitektur multi-thread memberikan kompromi optimal antara efisiensi memori dan throughput konkurensi.

### 1.3 Dekonstruksi Anatomi: Proses Thread Tunggal vs Multi-Thread

Perbedaan struktural antara proses konvensional (*single-threaded*) dan proses multi-thread (*multithreaded*) di dalam memori utama didekonstruksi secara terperinci pada diagram berikut:

![[so-bab4-single-and-multithreaded-processes-01.png]]

> [!info] **Dekonstruksi Analitis Diagram: Single and Multithreaded Processes**
> Diagram mengontraskan tata letak sumber daya proses:
> - **Proses Thread Tunggal (*Single-Threaded Process*)**:
>   - Seluruh proses hanya memiliki satu set register, satu Program Counter ($PC$), dan satu Stack.
>   - Jika alur eksekusi thread ini terblokir (misalnya menunggu I/O), seluruh proses terhenti total.
> - **Proses Multi-Thread (*Multithreaded Process*)**:
>   - **Komponen Berbagi (*Shared Components*)**: Seluruh thread di dalam proses berbagi ruang memori yang sama, mencakup:
>     - **`code` (Text Section)**: Instruksi mesin yang dieksekusi bersama.
>     - **`data` (Data Section)**: Variabel global dan variabel statis yang dapat dibaca/ditulis oleh semua thread.
>     - **`files`**: Deskriptor berkas terbuka, soket jaringan, dan izin akses perangkat keras.
>   - **Komponen Privat per Thread (*Private Thread Context*)**: Setiap thread memiliki identitas eksekusi mandiri yang mencakup:
>     - **`registers`**: Menyimpan status sementara variabel lokal CPU saat thread dialihkan.
>     - **`PC` (Program Counter)**: Menunjukkan posisi instruksi mesin yang sedang dieksekusi oleh thread tersebut.
>     - **`stack`**: Ruang memori tumpukan khusus yang menyimpan frame fungsi, parameter, dan variabel lokal dari thread yang bersangkutan.

### 1.4 Empat Keuntungan Utama Multithreading (Benefits)

Penerapan multithreading memberikan empat keunggulan arsitektural utama:

1. **Responsivitas (*Responsiveness*)**:
   Multithreading memungkinkan aplikasi interaktif tetap responsif terhadap input pengguna meskipun sebagian dari proses sedang menjalankan operasi komputasi berat atau terblokir menunggu I/O. Sebagai contoh, pengguna dapat tetap mengklik tombol pembatalan pada antarmuka GUI saat proses lain sedang mengunduh berkas besar.
2. **Pembagian Sumber Daya (*Resource Sharing*)**:
   Secara *default*, thread berbagi memori dan sumber daya dari proses induknya. Keuntungan ini meniadakan kerumitan teknik komunikasi antar-proses (IPC seperti *shared memory* atau *message passing*) yang membutuhkan pengaturan eksplisit dan intervensi kernel.
3. **Ekonomis (*Economy*)**:
   Mengalokasikan memori dan sumber daya untuk pembuatan proses baru sangat mahal. Pada sistem operasi Solaris, pembuatan proses $30\times$ lebih lambat dibandingkan pembuatan thread, dan peralihan konteks proses (*context switch*) $5\times$ lebih lambat daripada peralihan konteks antar-thread.
4. **Skalabilitas (*Scalability*)**:
   Manfaat multithreading meningkat secara dramatis pada arsitektur multi-prosesor dan multi-core. Thread-thread dari proses yang sama dapat dijadwalkan secara paralel pada inti-inti CPU yang berbeda, memanfaatkan kapasitas pemrosesan perangkat keras secara maksimal.

---
## 2. Pemrograman Multi-Core dan Batas Kinerja Amdahl (Multicore Programming)

### 2.1 Tantangan Pemrograman pada Sistem Multi-Core

Perkembangan arsitektur komputer modern telah beralih dari peningkatan kecepatan frekuensi detak jam tunggal (*clock speed*) ke penambahan jumlah inti prosesor (*multi-core systems*). Perubahan perangkat keras ini memberikan tekanan besar pada pemrogram perangkat lunak, yang menghadapi lima tantangan perancangan utama:

1. **Membagi Aktivitas (*Dividing Activities*)**: Pemrogram harus menganalisis algoritma untuk menemukan area komputasi independen yang dapat dipecah menjadi tugas-tugas terpisah yang dapat berjalan simultan.
2. **Keseimbangan Beban (*Balance*)**: Memastikan bahwa setiap tugas paralel memberikan kontribusi beban kerja yang seimbang ke masing-masing core, sehingga tidak ada core yang menganggur sementara core lain kelebihan beban (*idle cores*).
3. **Pemisahan Data (*Data Splitting*)**: Sebagaimana aktivitas dibagi, data yang diakses dan dimanipulasi oleh tugas-tugas tersebut juga harus dibagi agar dapat diproses secara lokal oleh masing-masing thread.
4. **Ketergantungan Data (*Data Dependency*)**: Pemrogram harus mengidentifikasi dan menyinkronkan data yang diakses oleh dua thread atau lebih untuk mencegah inkonsistensi (*race condition*).
5. **Pengujian dan Debugging (*Testing and Debugging*)**: Menguji program konkuren jauh lebih rumit daripada program sekuensial karena urutan eksekusi thread bersifat non-deterministik.

---

### 2.2 Konkurensi vs Paralelisme (Concurrency vs Parallelism)

> [!important] Perbedaan Fundamental: Concurrency vs Parallelism
> - **Konkurensi (*Concurrency*)**: Kondisi di mana suatu sistem mendukung **lebih dari satu tugas membuat kemajuan secara bersamaan (*more than one task making progress*)**. Pada prosesor inti tunggal (*single-core*), penjadwal CPU memberikan ilusi eksekusi bersamaan dengan menyelingi eksekusi instruksi antar-thread secara cepat (*interleaving*).
> - **Paralelisme (*Parallelism*)**: Kemampuan sistem untuk mengeksekusi **lebih dari satu tugas secara simultan pada saat fisik yang sama (*perform more than one task simultaneously*)**. Paralelisme mutlak membutuhkan arsitektur perangkat keras multi-core atau multi-prosesor.

![[so-bab4-concurrency-vs-parallelism-03.png]]

> [!info] **Dekonstruksi Analitis Diagram: Concurrency vs. Parallelism**
> - **Eksekusi Konkuren pada Single-Core (*Atas*)**:
>   - CPU hanya memiliki 1 inti fisik. Thread $T_1, T_2, T_3, T_4$ dieksekusi secara bergantian melintasi sumbu waktu (*time axis*). Pada setiap detik fisik tertentu, **hanya ada satu thread** yang dieksekusi oleh sirkuit ALU prosesor.
> - **Paralelisme pada Multi-Core (*Bawah*)**:
>   - CPU memiliki Core 1 dan Core 2. Pada setiap titik waktu tertentu, Core 1 mengeksekusi thread $T_1$ atau $T_3$ secara simultan bersamaan dengan Core 2 yang mengeksekusi thread $T_2$ atau $T_4$. Dua instruksi mesin diproses secara fisik bersamaan.

---

### 2.3 Paralelisme Data vs Paralelisme Tugas (Data and Task Parallelism)

Dalam rekayasa komputasi paralel, pemrosesan multi-core diklasifikasikan ke dalam dua model:

![[so-bab4-data-and-task-parallelism-04.png]]

> [!info] **Dekonstruksi Analitis Diagram: Data and Task Parallelism**
> - **Paralelisme Data (*Data Parallelism*)**:
>   - Fokus pada pendistribusian subset dari **data yang sama** melintasi beberapa inti pemrosesan ($\text{core } 0, \text{core } 1, \text{core } 2, \text{core } 3$).
>   - Setiap core mengeksekusi **operasi komputasi yang identik** pada subset datanya masing-masing (misalnya: menjumlahkan elemen array berukuran 1 juta elemen, di mana setiap core dari 4 core menjumlahkan 250.000 elemen).
> - **Paralelisme Tugas (*Task Parallelism*)**:
>   - Fokus pada pendistribusian **tugas/fungsi unik yang berbeda** melintasi beberapa inti pemrosesan.
>   - Setiap thread mengeksekusi operasi yang berbeda pada data yang sama atau data yang berbeda (misalnya: Core 0 menjalankan perhitungan statistik, Core 1 merender grafik UI, dan Core 2 memproses kompresi data).

---

### 2.4 Analisis Matematis Hukum Amdahl (Amdahl's Law)

Gene Amdahl merumuskan hukum matematis untuk memprediksi batas atas peningkatan performa (*speedup*) teoretis yang dapat diraih saat menambahkan inti pemrosesan ke dalam suatu sistem komputasi.

> [!important] Formula Matematis Hukum Amdahl
> $$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$$
> 
> **Definisi Variabel dan Interpretasi Matematis:**
> - $\text{Speedup}$: Rasio peningkatan kecepatan eksekusi program relatif terhadap eksekusi pada 1 inti prosesor tunggal.
> - $S$: Fraksi porsi program yang wajib dieksekusi secara serial ($0 \le S \le 1$). Bagian ini tidak dapat dibagi ke banyak thread (misal: inisialisasi I/O, sinkronisasi kunci).
> - $1 - S$: Fraksi porsi program yang dapat diparalelkan ke banyak inti prosesor.
> - $N$: Jumlah inti pemrosesan fisik (*number of processing cores*).

**Analisis Batas Asimtotik (*Asymptotic Limit*):**
Ketika jumlah inti pemrosesan ditambah hingga tak terhingga ($N \to \infty$), suku $\frac{1 - S}{N}$ mendekati nol ($0$):
$$\lim_{N \to \infty} \text{Speedup} = \frac{1}{S}$$

**Implikasi Fisis & Rekayasa:**
Porsi serial ($S$) dari suatu aplikasi memiliki **pengaruh disproporsional yang membatasi percepatan performa secara absolut**. Penambahan ribuan core tidak akan mampu melampaui batas $\frac{1}{S}$.
- *Contoh Kasus*: Jika sebuah aplikasi memiliki komponen serial $S = 25\%$ ($0.25$) dan komponen paralel $75\%$ ($0.75$):
  - Dengan $N = 2\text{ cores}$:
    $$\text{Speedup} \le \frac{1}{0.25 + \frac{0.75}{2}} = \frac{1}{0.25 + 0.375} = \frac{1}{0.625} = 1.6\times$$
  - Dengan $N = 16\text{ cores}$:
    $$\text{Speedup} \le \frac{1}{0.25 + \frac{0.75}{16}} = \frac{1}{0.25 + 0.046875} = \frac{1}{0.296875} \approx 3.37\times$$
  - Batas maksimum mutlak ($N \to \infty$):
    $$\text{Speedup}_{\max} = \frac{1}{0.25} = 4.0\times$$
  Bahkan jika sistem memiliki $10.000\text{ core}$, percepatan program tidak akan pernah melebihi $4\times$.

![[so-bab4-amdahls-law-speedup-curves-05.png]]

> [!info] **Dekonstruksi Analitis Grafik: Kurva Percepatan Hukum Amdahl**
> - **Sumbu Horizontal**: Menunjukkan jumlah inti pemrosesan ($N = 0 \text{ hingga } 16\text{ cores}$).
> - **Sumbu Vertikal**: Menunjukkan rasio percepatan (*Speedup*, $0 \text{ hingga } 16\times$).
> - **Kurva Ideal (*Merah*)**: Percepatan linier sempurna ($\text{Speedup} = N$) yang hanya dapat tercapai jika $S = 0$ (aplikasi $100\%$ paralel murni).
> - **Kurva $S = 0.05$ (*Hijau*)**: Serial $5\%$; percepatan mencapai $\approx 10.2\times$ pada 16 core, dengan batas asimtotik $20\times$.
> - **Kurva $S = 0.10$ (*Biru*)**: Serial $10\%$; percepatan melandai di $\approx 6.4\times$ pada 16 core, dengan batas asimtotik $10\times$.
> - **Kurva $S = 0.50$ (*Ungu*)**: Serial $50\%$; kurva mendatar sangat cepat di bawah $2.0\times$, dengan batas atas maksimum hanya $2\times$ berapapun jumlah core yang ditambahkan.

---
## 3. Model-Model Multithreading (Multithreading Models)

### 3.1 Dikotomi Thread Pengguna vs Thread Kernel

Dukungan eksekusi thread harus disediakan pada dua tingkatan sistem yang berbeda:

![[so-bab4-user-and-kernel-threads-06.png]]

> [!info] **Dekonstruksi Analitis Diagram: User and Kernel Threads**
> - **Thread Pengguna (*User Threads*)**:
>   - Berada dan dikelola sepenuhnya di dalam ruang pengguna (*user space*) oleh pustaka thread tingkat tinggi (*user-level thread library*).
>   - Operasi pembuatan, penjadwalan, dan sinkronisasi thread berlangsung cepat tanpa memerlukan intervensi panggilan sistem ke kernel. Tiga pustaka utama: POSIX Pthreads, Windows threads, Java threads.
> - **Thread Kernel (*Kernel Threads*)**:
>   - Didukung, dibuat, dan dijadwalkan secara langsung oleh kernel sistem operasi di ruang kernel (*kernel space*).
>   - Hampir seluruh sistem operasi tujuan umum modern (Windows, Linux, macOS, iOS, Android) mendukung kernel threads secara native.

Hubungan pemetaan antara thread pengguna dan thread kernel diklasifikasikan ke dalam empat model multithreading:

---

### 3.2 Model Many-to-One

Model Many-to-One memetakan **banyak thread tingkat pengguna ke satu thread tingkat kernel tunggal**.

![[so-bab4-many-to-one-model-07.png]]

> [!info] **Dekonstruksi Analitis: Karakteristik Model Many-to-One**
> - **Mekanisme**: Seluruh manajemen thread ditangani oleh pustaka di ruang pengguna. Kernel sistem operasi sama sekali tidak mengetahui keberadaan thread pengguna individual; kernel hanya melihat satu proses tunggal.
> - **Kelemahan Fatal**:
>   1. **Pemblokiran Sistem Total (*Blocking Issue*)**: Jika salah satu thread pengguna menerbitkan panggilan sistem yang memblokir (misalnya membaca disk), seluruh proses akan terblokir karena thread kernel tunggalnya ikut tertahan.
>   2. **Ketiadaan Paralelisme Multi-Core**: Thread pengguna tidak dapat berjalan secara paralel pada prosesor multi-core karena kernel hanya dapat menjadwalkan satu thread ke satu inti CPU pada satu waktu.
> - **Contoh Sistem Warisan**: *Solaris Green Threads* dan *GNU Portable Threads*. Model ini saat ini sudah hampir ditinggalkan sepenuhnya.

---

### 3.3 Model One-to-One

Model One-to-One memetakan **setiap thread tingkat pengguna tepat ke satu thread tingkat kernel**.

![[so-bab4-one-to-one-model-08.png]]

> [!info] **Dekonstruksi Analitis: Karakteristik Model One-to-One**
> - **Mekanisme**: Setiap kali aplikasi membuat thread pengguna baru, kernel sistem operasi secara simultan membuat thread kernel pendamping.
> - **Keunggulan**:
>   1. **Konkurensi Superior**: Jika satu thread terblokir oleh panggilan I/O, thread lain dalam proses yang sama dapat terus mengeksekusi instruksi di CPU.
>   2. **Dukungan Penuh Multi-Core**: Thread-thread dapat dijadwalkan secara paralel pada inti-inti fisik yang berbeda.
> - **Kelemahan**: Overhead pembuatan thread kernel. Mengingat setiap thread mengonsumsi struktur data kernel dan ruang kernel stack, sistem operasi biasanya membatasi jumlah maksimum thread yang dapat dibuat oleh satu proses agar memori kernel tidak habis.
> - **Standar Industri Modern**: Diterapkan oleh **Microsoft Windows** dan **Linux**.

---

### 3.4 Model Many-to-Many

Model Many-to-Many memultipleks **banyak thread tingkat pengguna ke sejumlah thread tingkat kernel yang berjumlah sama atau lebih sedikit ($M:N$)**.

![[so-bab4-many-to-many-model-09.png]]

> [!info] **Dekonstruksi Analitis: Karakteristik Model Many-to-Many**
> - **Mekanisme**: Pengembang bebas membuat thread pengguna sebanyak mungkin tanpa khawatir membebani kernel. Kernel sistem operasi membuat sejumlah thread kernel yang mencukupi (biasanya disesuaikan dengan jumlah core CPU yang tersedia di mesin) untuk mengeksekusi thread pengguna tersebut secara konkuren.
> - **Keunggulan**: Menggabungkan efisiensi pembuatan thread ringan dari Many-to-One dengan kapabilitas non-blocking dan paralelisme multi-core dari One-to-One.
> - **Kelemahan**: Kompleksitas implementasi penjadwalan yang sangat tinggi karena memerlukan koordinasi dua tingkat (*two-level scheduler coordination*).

---

### 3.5 Model Dua Tingkat (Two-Level Model)

Model Dua Tingkat adalah variasi lanjutan dari model Many-to-Many yang memberikan fleksibilitas tambahan.

![[so-bab4-two-level-model-10.png]]

> [!info] **Dekonstruksi Analitis: Karakteristik Two-Level Model**
> - **Mekanisme**: Sebagian besar thread pengguna dimultipleks ke kumpulan thread kernel ($M:N$), namun sistem **mengizinkan thread pengguna tertentu untuk diikat secara permanen (*bound*) ke satu thread kernel khusus ($1:1$)**.
> - **Kasus Penggunaan**: Sangat bermanfaat untuk thread aplikasi yang memiliki batas waktu waktu nyata (*real-time constraints*) atau tugas grafis kritis yang tidak boleh mengalami penundaan penjadwalan akibat multiplexing.
> - **Contoh Sistem**: Sistem operasi HP-UX, Tru64 UNIX, dan Solaris versi lama (sebelum Solaris 9 beralih ke One-to-One).

---
## 4. Pustaka Thread Eksplisit (Thread Libraries)

Pustaka thread (*Thread Library*) menyediakan API bagi pemrogram untuk membuat, menjadwalkan, dan mengelola thread secara eksplisit. Dua pendekatan implementasi pustaka thread:
1. Pustaka sepenuhnya di ruang pengguna (*user space library*): Kode fungsi pustaka berada di user space; pemanggilan fungsi tidak memicu system call.
2. Pustaka tingkat kernel (*kernel-level library*): Kode dan struktur data pustaka didukung langsung oleh kernel; pemanggilan fungsi menghasilkan panggilan sistem ke kernel.

### 4.1 Standar POSIX Pthreads (IEEE 1003.1c)

> [!info] Hakikat Pthreads
> **Pthreads** adalah spesifikasi standar POSIX (IEEE 1003.1c) yang mendefinisikan antarmuka pemrograman untuk pembuatan dan sinkronisasi thread. Pthreads adalah **spesifikasi, bukan implementasi (*a specification, not an implementation*)**. Implementasi konkret diserahkan kepada perancang sistem operasi (seperti `NPTL` / *Native POSIX Thread Library* pada Linux).

Program C berikut mendemonstrasikan penghitungan jumlahan aritmetika $\sum_{i=1}^{N} i$ menggunakan Pthreads:

![[so-bab4-pthreads-c-example-11.png]]
![[so-bab4-pthreads-runner-function-12.png]]

> [!info] **Dekonstruksi Teknis Kode C: Pembuatan Thread POSIX Pthreads**
> 1. **Data Berbagi**: Variabel global `int sum;` dialokasikan di segmen Data dan dapat diakses bersama oleh thread utama dan thread pekerja.
> 2. **Inisialisasi Atribut**: `pthread_attr_init(&attr);` mengonfigurasi atribut thread ke pengaturan default sistem.
> 3. **Pembuatan Thread Pekerja**:
>    ```c
>    pthread_create(&tid, &attr, runner, argv[1]);
>    ```
>    Fungsi ini mengalokasikan thread baru dengan identifier `tid`, atribut `attr`, mengeksekusi fungsi penanganan `runner()`, dan melewatkan string `argv[1]` sebagai argumen masukan.
> 4. **Fungsi Eksekusi Pekerja (*Runner*)**:
>    Fungsi `void *runner(void *param)` mengonversi string ke integer menggunakan `atoi()`, melakukan loop akumulasi `sum += i;`, dan mengakhiri eksekusi thread secara teratur melalui pemanggilan `pthread_exit(0);`.
> 5. **Sinkronisasi Penyatuan (*Joining*)**:
>    Thread utama mengeksekusi `pthread_join(tid, NULL);`. Panggilan ini memblokir thread utama hingga thread pekerja `tid` menyelesaikan komputasinya. Setelah selesai, thread utama mencetak hasil variabel bersama `sum`.

Untuk mengorkestrasi banyak thread pekerja secara simultan, pemrogram dapat menggunakan senarai array penampung thread:

![[so-bab4-pthreads-joining-threads-13.png]]

> [!info] **Dekonstruksi Teknis: Pola Sinkronisasi 10 Thread Pthreads**
> ```c
> #define NUM_THREADS 10
> pthread_t workers[NUM_THREADS];
> 
> for (int i = 0; i < NUM_THREADS; i++)
>     pthread_join(workers[i], NULL);
> ```
> Kode di atas mengiterasi array thread `workers` dan memblokir pemanggil hingga seluruh $10\text{ thread}$ pekerja menyelesaikan tugasnya masing-masing secara berurutan.

---

### 4.2 Pustaka Thread Windows (Win32 API)

Pada sistem operasi Microsoft Windows, pembuatan thread tingkat rendah dikelola melalui Windows API:

![[so-bab4-windows-thread-summation-function-14.png]]
![[so-bab4-windows-createthread-main-15.png]]

> [!info] **Dekonstruksi Teknis Kode C: Pembuatan Thread Windows API**
> 1. **Fungsi Thread**: Didefinisikan dengan konvensi pemanggilan `DWORD WINAPI Summation(LPVOID Param)`. Mengembalikan status 32-bit `DWORD`.
> 2. **Pembuatan Thread**:
>    ```c
>    ThreadHandle = CreateThread(NULL, 0, Summation, &Param, 0, &ThreadId);
>    ```
>    Fungsi `CreateThread()` memerlukan parameter: atribut keamanan default (`NULL`), ukuran stack default (`0`), fungsi target (`Summation`), parameter masukan (`&Param`), flag pembuatan langsung (`0`), dan pointer penampung ID thread (`&ThreadId`).
> 3. **Sinkronisasi**: Fungsi `WaitForSingleObject(ThreadHandle, INFINITE);` memblokir thread pemanggil hingga handle thread pekerja beralih ke status tersinyal (*signaled state*).
> 4. **Pembersihan Handle**: Windows mengharuskan pemrogram menutup handle sumber daya kernel secara eksplisit menggunakan `CloseHandle(ThreadHandle);`.

---

### 4.3 Pustaka Thread Java dan Executor Framework

Seluruh program Java dieksekusi di dalam Java Virtual Machine (JVM). Thread Java dikelola oleh JVM dan umumnya dipetakan secara One-to-One ke thread kernel sistem operasi host.

Dua pendekatan tradisional pembuatan thread Java:
1. Menurunkan (*subclassing*) kelas `Thread` dan meng-override metode `run()`.
2. Mengimplementasikan antarmuka `Runnable` (`public void run()`) dan meneruskannya ke konstruktor `Thread worker = new Thread(new Task()); worker.start();`.

#### Java Executor Framework (Pola Modern)
Mulai dari Java 5.0, pustaka `java.util.concurrent` memperkenalkan abstraksi **Executor Framework** yang memisahkan pembuatan dan pengelolaan thread dari tugas komputasi (*separates task execution from thread mechanics*).

![[so-bab4-java-callable-summation-16.png]]
![[so-bab4-java-executorservice-driver-17.png]]

> [!info] **Dekonstruksi Teknis: Java Callable dan ExecutorService**
> 1. **Antarmuka `Callable<Integer>`**: Berbeda dengan `Runnable` yang tidak dapat mengembalikan nilai (`void`), antarmuka `Callable` mendefinisikan metode `public Integer call()` yang dapat **mengembalikan nilai hasil komputasi** atau melempar pengecualian (*exception*).
> 2. **Manajer Kolam Eksekutor**:
>    ```java
>    ExecutorService pool = Executors.newSingleThreadExecutor();
>    Future<Integer> result = pool.submit(new Summation(upper));
>    ```
> 3. **Objek `Future<Integer>`**: Bertindak sebagai wadah penampung nilai asinkron. Nilai hasil komputasi diambil melalui pemanggilan blocking `result.get();` setelah thread selesai mengeksekusi tugas.

---
## 5. Paradigma Threading Implisit (Implicit Threading)

Seiring bertambahnya jumlah inti CPU menjadi puluhan hingga ratusan, merancang aplikasi dengan pembuatan, sinkronisasi, dan pembongkaran ratusan thread secara manual (*explicit threading*) menjadi sangat rentan terhadap kesalahan (*race conditions*, *deadlocks*).

> [!important] Definisi Implicit Threading
> **Threading Implisit (*Implicit Threading*)** adalah paradigma pemrograman di mana tanggung jawab pembuatan, alokasi, dan pengelolaan thread dialihkan dari pemrogram ke **kompilator (*compilers*)** dan **pustaka waktu nyata (*run-time libraries*)**. Pemrogram hanya bertugas mengidentifikasi tugas-tugas (*tasks*) yang dapat berjalan secara paralel, bukan mengontrol thread fisik secara langsung.

Terdapat lima pendekatan utama threading implisit yang diterapkan secara luas:

---

### 5.1 Kolam Thread (Thread Pools)

> [!info] Definisi Thread Pool
> **Kolam Thread (*Thread Pool*)** adalah sekumpulan thread yang dialokasikan dalam jumlah tertentu pada saat sistem melakukan inisialisasi awal (*startup*), yang duduk dalam status diam (*idle*) menunggu datangnya pekerjaan/tugas di antrean kerja.

```
                    ARSITEKTUR THREAD POOL
+-------------------------------------------------------------+
|                     Antrean Tugas (Queue)                   |
|                   [Tugas 1] [Tugas 2] [Tugas 3]             |
+-------------------------------------------------------------+
                                |
                                v
+=============================================================+
|                      KOLAM THREAD (POOL)                    |
|       +----------+    +----------+    +----------+          |
|       | Thread 1 |    | Thread 2 |    | Thread 3 |  ...     |
|       |  (Aktif) |    |  (Idle)  |    |  (Aktif) |          |
|       +----------+    +----------+    +----------+          |
+=============================================================+
```

Keunggulan Arsitektural Thread Pool:
1. **Kecepatan Layanan**: Melayani permintaan dengan thread yang sudah ada jauh lebih cepat daripada membuat thread baru dari awal (*avoids thread creation overhead*).
2. **Pembatasan Sumber Daya**: Membatasi jumlah thread maksimum yang aktif di dalam sistem agar tidak melebihi kapasitas memori fisik dan daya komputasi CPU.
3. **Pemisahan Tugas dan Eksekusi**: Memisahkan mekanika eksekusi tugas memungkinkan penerapan strategi penjadwalan berkala (*periodic execution*).

Implementasi Pabrik Thread Pool Java (`Executors`):
- `Executors.newSingleThreadExecutor()`: Kolam dengan ukuran 1 thread tunggal.
- `Executors.newFixedThreadPool(int size)`: Kolam dengan jumlah thread tetap berukuran `size`.
- `Executors.newCachedThreadPool()`: Kolam dinamis yang membuat thread baru jika diperlukan dan menggunakan kembali thread yang menganggur.

---

### 5.2 Paralelisme Percabangan-Penyatuan (Fork-Join Parallelism)

Model **Fork-Join** membagi tugas besar secara rekursif menjadi sub-tugas yang lebih kecil (*fork*), mengeksekusinya secara paralel, dan kemudian menyatukan kembali hasilnya (*join*).

![[so-bab4-fork-join-parallelism-model-18.png]]

> [!info] **Dekonstruksi Analitis Diagram: Model Fork-Join**
> - **Fork**: Thread utama bercabang melahirkan beberapa sub-tugas paralel (`task 1`, `task 2`).
> - **Join**: Thread utama memblokir eksekusinya pada titik penyatuan (*join point*) hingga seluruh sub-tugas selesai, lalu menggabungkan hasil keluaran dan melanjutkan eksekusi.

Model ini sering diimplementasikan secara rekursif menggunakan algoritma *Divide and Conquer*:

![[so-bab4-fork-join-recursive-tree-19.png]]

> [!info] **Dekonstruksi Analitis Diagram: Pohon Rekursif Fork-Join**
> - Suatu masalah komputasi diuji terhadap ambang batas (*threshold*). Jika masalah cukup kecil, masalah diselesaikan secara langsung (*base case*).
> - Jika masalah masih besar, masalah di-*fork* menjadi dua sub-tugas baru. Proses ini berulang membentuk pohon percabangan hierarkis hingga seluruh daun pohon mencapai ambang batas, dieksekusi secara paralel pada thread pool, dan disatukan kembali (*join*) naik ke atas pohon.

Framework Fork-Join pada Java:
Menggunakan kelas abstrak dasar `ForkJoinTask<V>` yang memiliki dua kelas turunan:
- **`RecursiveTask<V>`**: Menghasilkan nilai kembali (*returns a result*) melalui metode `compute()`.
- **`RecursiveAction`**: Tidak mengembalikan nilai hasil komputasi (*void compute()*).

![[so-bab4-java-forkjoin-sumtask-20.png]]
![[so-bab4-java-forkjointask-hierarchy-21.png]]

> [!info] **Dekonstruksi Teknis Kode C/Java: Java Fork-Join Implementation**
> Potongan kode kelas `SumTask extends RecursiveTask<Integer>` menunjukkan logika rekursif:
> ```java
> if ((end - begin) < THRESHOLD) {
>     /* Selesaikan secara serial */
> } else {
>     int mid = (begin + end) / 2;
>     SumTask leftTask = new SumTask(begin, mid, array);
>     SumTask rightTask = new SumTask(mid + 1, end, array);
>     leftTask.fork();  /* Eksekusi subtask kiri secara asinkron */
>     rightTask.fork(); /* Eksekusi subtask kanan secara asinkron */
>     return rightTask.join() + leftTask.join(); /* Gabungkan hasil */
> }
> ```

---

### 5.3 Pemrograman Paralel OpenMP Direktif Kompilator

> [!info] Definisi OpenMP
> **OpenMP** adalah kumpulan direktif kompilator (*compiler directives*) dan API pustaka untuk bahasa C, C++, dan Fortran yang menyediakan dukungan komprehensif bagi pemrograman paralel pada lingkungan memori berbagi (*shared-memory environments*).

![[so-bab4-openmp-pragma-parallel-22.png]]

> [!info] **Dekonstruksi Teknis Kode: OpenMP Parallel Region**
> Pemrogram menandai blok kode yang dapat berjalan paralel menggunakan direktif:
> ```c
> #pragma omp parallel
> {
>     printf("I am a parallel region.
");
> }
> ```
> Saat kompilator menemukan `#pragma omp parallel`, kompilator secara otomatis membuat thread sebanyak jumlah core CPU fisik yang ada di sistem dan mengeksekusi blok kode di dalam tanda kurung kurawal `{ }` secara simultan di setiap core.
> 
> **Paralelisasi Perulangan (*Parallel Loop*):**
> ```c
> #pragma omp parallel for
> for (i = 0; i < N; i++) {
>     c[i] = a[i] + b[i];
> }
> ```
> Direktif `#pragma omp parallel for` secara otomatis membagi rentang iterasi loop $0 \dots N-1$ ke sejumlah thread yang tersedia di sistem tanpa memerlukan penulisan kode thread eksplisit.

---

### 5.4 Apple Grand Central Dispatch (GCD)

**Grand Central Dispatch (GCD)** adalah teknologi komputasi paralel komprehensif yang dikembangkan oleh Apple untuk sistem operasi macOS dan iOS. GCD mengintegrasikan ekstensi bahasa C/C++/Objective-C/Swift dengan antarmuka runtime dan manajemen kernel.

Karakteristik Komponen GCD:
- **Blok Kode (*Block*)**: Didefinisikan menggunakan simbol caret `^{ }`:
  ```c
  ^{ printf("I am a block
"); }
  ```
- Dalam bahasa Swift, tugas didefinisikan sebagai *closure*:
  ```swift
  dispatch_async(queue) { print("I am a closure") }
  ```
- **Antrean Pengiriman (*Dispatch Queues*)**: Blok-blok kode ditempatkan ke dalam antrean pengiriman. GCD mengalokasikan blok dari antrean ke thread yang tersedia di dalam thread pool yang dikelola kernel.

Dua Jenis Antrean Pengiriman GCD:
1. **Antrean Serial (*Serial Queue*)**:
   Blok dieksekusi secara FIFO (*First-In-First-Out*). Setiap proses memiliki satu antrean serial utama (*main queue*). Blok-blok di dalam antrean serial dieksekusi satu per satu tanpa pernah tumpang tindih.
2. **Antrean Konkuren (*Concurrent Queue*)**:
   Blok dikeluarkan secara FIFO, namun beberapa blok dapat dieksekusi secara simultan pada banyak thread sekaligus. Sistem operasi menyediakan empat antrean global yang dipartisi berdasarkan *Quality of Service* (QoS):
   - `QOS_CLASS_USER_INTERACTIVE`: Tugas antarmuka pengguna visual prioritas tertinggi.
   - `QOS_CLASS_USER_INITIATED`: Tugas yang diinisiasi pengguna dan membutuhkan respons cepat.
   - `QOS_CLASS_USER_UTILITY`: Tugas komputasi jangka panjang yang membutuhkan waktu (misalnya ekspor data).
   - `QOS_CLASS_USER_BACKGROUND`: Tugas pemeliharaan latar belakang prioritas terendah (misalnya pengindeksan pencarian).

---

### 5.5 Intel Threading Building Blocks (TBB)

**Intel Threading Building Blocks (TBB)** adalah pustaka templat berbasis C++ yang dirancang untuk mempermudah perancangan program paralel tanpa memerlukan dukungan kompilator khusus.

![[so-bab4-intel-tbb-parallel-for-23.png]]

> [!info] **Dekonstruksi Teknis Kode: Intel TBB Parallel For**
> - **Kode Serial Konvensional**:
>   ```cpp
>   for (int i = 0; i < n; i++) {
>       apply(v[i]);
>   }
>   ```
> - **Transformasi Paralel Menggunakan TBB**:
>   ```cpp
>   parallel_for(size_t(0), n, [=](size_t i) { apply(v[i]); });
>   ```
> Pustaka TBB memecah rentang iterasi $0 \dots n$ menjadi beberapa segmen dan mendistribusikannya ke thread pool internal menggunakan ekspresi lambda C++, memanfaatkan algoritma *work-stealing* untuk menyeimbangkan beban komputasi di setiap core prosesor.

---
## 6. Isu-Isu Kritis dalam Multithreading (Threading Issues)

Perancangan program multithreaded memunculkan sejumlah tantangan semantik dan operasional tingkat rendah yang harus ditangani oleh sistem operasi:

### 6.1 Semantik Panggilan Sistem fork() dan exec()

Ketika sebuah thread di dalam proses multithreaded mengeksekusi panggilan sistem `fork()`, timbul ambiguitas semantik:
- **Apakah `fork()` menduplikasi seluruh thread yang ada di dalam proses, atau hanya menduplikasi thread pemanggil?**
- Solusi Sistem Operasi: Beberapa varian sistem operasi UNIX menyediakan dua versi `fork()` yang berbeda:
  1. Versi yang menduplikasi seluruh thread proses.
  2. Versi yang hanya menduplikasi satu thread yang memanggil `fork()` (standar POSIX).
- **Semantik `exec()`**: Jika suatu thread memanggil `exec()`, program biner baru yang ditentukan akan dimuat dan **menggantikan seluruh proses, memusnahkan seluruh thread yang ada di dalamnya**. Jika `exec()` akan segera dipanggil setelah `fork()`, menduplikasi seluruh thread adalah tindakan boros; versi `fork()` yang hanya menduplikasi thread pemanggil jauh lebih efisien.

### 6.2 Mekanisme Penanganan Sinyal (Signal Handling)

> [!info] Definisi Sinyal UNIX
> **Sinyal (*Signal*)** adalah mekanisme notifikasi peristiwa perangkat lunak pada sistem UNIX yang digunakan untuk memberitahukan suatu proses bahwa peristiwa spesifik telah terjadi (misal: kesalahan aritmetika, interupsi keyboard, pengatur waktu habis).

Siklus Sinyal:
1. Sinyal dihasilkan oleh peristiwa tertentu (*generated*).
2. Sinyal dikirimkan ke suatu proses (*delivered*).
3. Sinyal ditangani oleh penangan sinyal (*handled*), baik oleh *Default Signal Handler* kernel atau *User-Defined Signal Handler*.

**Dilema Pengiriman Sinyal pada Proses Multi-Thread:**
Ke mana sinyal harus dikirimkan jika sebuah proses memiliki puluhan thread aktif?
1. Mengirim sinyal **hanya ke thread yang relevan** (misalnya sinyal sinkron seperti *division-by-zero* atau *illegal memory access* dikirimkan ke thread yang menyebabkan instruksi tersebut).
2. Mengirim sinyal ke **seluruh thread di dalam proses** (misalnya sinyal terminasi `SIGTERM` atau `SIGKILL`).
3. Mengirim sinyal ke **subset thread tertentu** di dalam proses.
4. Menetapkan **satu thread khusus** yang didedikasikan secara eksklusif untuk menangani seluruh sinyal proses.

---

### 6.3 Pembatalan Thread (Thread Cancellation: Asynchronous vs Deferred)

> [!info] Definisi Pembatalan Thread
> **Pembatalan Thread (*Thread Cancellation*)** adalah operasi penghentian suatu thread secara paksa sebelum thread tersebut menyelesaikan eksekusinya secara alami. Thread yang menjadi target pembatalan disebut **Target Thread**.

Dua pendekatan umum pembatalan thread:
1. **Pembatalan Asinkron (*Asynchronous Cancellation*)**:
   Thread target dihentikan seketika oleh sistem operasi.
   - *Bahaya Kritis*: Jika thread target sedang memperbarui struktur data bersama di tengah jalan atau sedang memegang kunci (*mutex lock*), penghentian mendadak akan meninggalkan sistem dalam kondisi data korup atau memicu deadlock permanen bagi thread lain.
2. **Pembatalan Tertunda (*Deferred Cancellation*)**:
   Thread target secara berkala memeriksa apakah ada permintaan pembatalan yang tertunda. Pembatalan hanya dieksekusi ketika thread mencapai lokasi aman yang disebut **Titik Pembatalan (*Cancellation Point*)** (misalnya saat memanggil fungsi `pthread_testcancel()`). Pendekatan ini memungkinkan thread memanggil rutin pembersih (*cleanup handler*) untuk melepaskan kunci dan membebaskan memori sebelum keluar.

![[so-bab4-thread-cancellation-modes-table-24.png]]

> [!important] **Tabel Status dan Tipe Pembatalan Thread POSIX**
> 
> | Mode Operasi | Status (*State*) | Tipe (*Type*) | Deskripsi Perilaku |
> | :--- | :--- | :--- | :--- |
> | **Off** | Disabled | — | Permintaan pembatalan ditahan (*pending*) dan diabaikan hingga thread mengaktifkannya kembali. |
> | **Deferred** | Enabled | Deferred | *(Default)* Thread hanya berhenti saat mencapai titik pembatalan (*cancellation point*). |
> | **Asynchronous** | Enabled | Asynchronous | Thread dihentikan seketika saat permintaan pembatalan diterima. |

Pada sistem Linux, pembatalan thread diimplementasikan melalui penanganan sinyal. Pada Java, pembatalan tertunda diimplementasikan menggunakan metode `worker.interrupt()` yang mengubah status flag interupsi thread, yang kemudian diperiksa secara berkala melalui perulangan `while (!Thread.currentThread().isInterrupted())`.

---

### 6.4 Penyimpanan Data Lokal Thread (Thread-Local Storage - TLS)

Meskipun kekuatan utama thread adalah berbagi ruang alamat proses, dalam banyak skenario setiap thread membutuhkan salinan data uniknya sendiri yang tidak dibagikan dengan thread lain. Fasilitas ini disebut **Thread-Local Storage (TLS)**.

Perbedaan TLS dengan Variabel Lokal dan Data Statis:
- **Variabel Lokal**: Hanya terlihat dan dapat diakses selama satu pemanggilan fungsi berlangsung di dalam stack frame.
- **Thread-Local Storage (TLS)**: Bersifat persisten melintasi pemanggilan banyak fungsi yang berbeda sepanjang masa hidup thread tersebut (mirip data statis), tetapi **unik dan terisolasi untuk masing-masing thread individual**.
- TLS sangat penting saat menggunakan pustaka *thread pool*, di mana pemrogram tidak membuat thread secara langsung tetapi membutuhkan variabel status per-thread.

---

### 6.5 Aktivasi Penjadwal dan Lightweight Process (LWP)

Pada model multithreading Many-to-Many dan Two-Level, koordinasi antara pustaka thread di ruang pengguna dan kernel sistem operasi membutuhkan struktur data perantara yang dikenal sebagai **Lightweight Process (LWP)**.

![[so-bab4-scheduler-activations-lwp-25.png]]

> [!info] **Dekonstruksi Analitis Diagram: Scheduler Activations & LWP**
> - **LWP sebagai Prosesor Virtual**: LWP bertindak sebagai prosesor virtual tempat pustaka thread ruang pengguna dapat menjadwalkan thread pengguna untuk dieksekusi.
> - **Keterikatan LWP**: Setiap LWP terikat secara permanen tepat ke satu thread kernel di ruang kernel.
> - **Mekanisme Aktivasi Penjadwal (*Scheduler Activations*)**:
>   Kernel menginformasikan status peristiwa perangkat keras ke pustaka thread melalui panggilan balik yang disebut **Upcall**. Rutin *upcall handler* di pustaka thread kemudian mengalokasikan ulang thread pengguna ke LWP yang tersedia, memastikan jumlah thread kernel yang aktif selalu optimal.

---
## 7. Studi Kasus Implementasi Thread pada Sistem Operasi Nyata

### 7.1 Arsitektur Thread Windows (ETHREAD, KTHREAD, dan TEB)

Sistem operasi Microsoft Windows menerapkan model multithreading **One-to-One** di mana setiap thread aplikasi dipetakan secara langsung ke thread kernel.

![[so-bab4-windows-threads-data-structures-26.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Data Thread Windows**
> Struktur data sebuah thread pada Windows dipartisi secara ketat melintasi ruang kernel dan ruang pengguna:
> 
> **1. Di Ruang Kernel (*Kernel Space*)**:
> - **`ETHREAD` (Executive Thread Block)**:
>   - Blok tingkat eksekutif kernel Windows.
>   - Memuat: alamat awal eksekusi thread (*thread start address*), penunjuk ke proses induk pemilik thread (*pointer to parent process*), dan penunjuk ke struktur internal `KTHREAD`.
> - **`KTHREAD` (Kernel Thread Block)**:
>   - Blok kontrol tingkat mikrokernel.
>   - Memuat: informasi penjadwalan dan prioritas CPU (*scheduling & synchronization info*), tumpukan memori mode kernel (*kernel-mode stack*), dan penunjuk ke struktur `TEB` di ruang pengguna.
> 
> **2. Di Ruang Pengguna (*User Space*)**:
> - **`TEB` (Thread Environment Block)**:
>   - Struktur data thread yang dapat diakses langsung oleh aplikasi pengguna di user mode.
>   - Memuat: pengidentifikasi unik thread (*thread identifier*), tumpukan memori mode pengguna (*user-mode stack*), dan larik data lokal thread (*Thread-Local Storage - TLS*).

---

### 7.2 Arsitektur Thread Linux (Panggilan clone dan Manajemen Task)

Sistem operasi Linux memiliki filosofi desain unik: **Linux tidak membedakan secara kaku antara konsep proses dan konsep thread**. Linux mengabstraksikan keduanya ke dalam satu unit eksekusi generik yang disebut **Task** (`struct task_struct`).

Penciptaan alur eksekusi pada Linux diorkestrasi melalui panggilan sistem serbaguna **`clone()`**.

> [!info] Panggilan Sistem `clone()` Linux
> Panggilan `clone()` bertindak sebagai generalisasi dari `fork()`. Ketika `clone()` dieksekusi, sistem operasi menerima sekumpulan bendera kendali (*flags*) yang menentukan derajat pembagian sumber daya antara task induk dan task anak.

![[so-bab4-linux-clone-flags-table-27.png]]

> [!important] **Tabel Bendera Utama Panggilan Sistem `clone()` Linux**
> 
> | Bendera Kendali (*Flag*) | Semantik dan Perilaku Pembagian Sumber Daya |
> | :--- | :--- |
> | **`CLONE_FS`** | Informasi sistem berkas dibagikan bersama (*File-system information is shared*, mencakup direktori kerja dan root). |
> | **`CLONE_VM`** | Ruang alamat memori virtual dibagikan bersama (*The same memory space is shared*). Sifat esensial dari thread. |
> | **`CLONE_SIGHAND`** | Tabel penangan sinyal dibagikan bersama (*Signal handlers are shared*). |
> | **`CLONE_FILES`** | Tabel deskriptor berkas terbuka dibagikan bersama (*The set of open files is shared*). |

**Spektrum Eksekusi `clone()`:**
- Jika pemanggilan `clone()` dilakukan dengan menyalakan seluruh flag (`CLONE_FS | CLONE_VM | CLONE_SIGHAND | CLONE_FILES`), task baru yang terbentuk berperilaku persis seperti **Thread konvensional**.
- Jika pemanggilan `clone()` dilakukan tanpa menyalakan flag tersebut (seluruh flag nol), task baru yang terbentuk berperilaku persis seperti **Proses baru independen** (identik dengan semantik panggilan `fork()`).

---
## 8. Rangkuman Bab 4

### Tujuan & Ruang Lingkup
Bab ini menguraikan konsep thread sebagai unit dasar eksekusi CPU di dalam sistem operasi modern. Ruang lingkup materi mencakup motivasi efisiensi arsitektur multithreaded, analisis batas percepatan komputasi multi-core melalui Hukum Amdahl, perbandingan empat model multithreading (*Many-to-One, One-to-One, Many-to-Many, Two-Level*), penggunaan pustaka thread eksplisit (Pthreads, Win32, Java), ragam strategi *implicit threading* (*Thread Pools, Fork-Join, OpenMP, GCD, TBB*), penyelesaian isu semantik konkurensi (fork/exec, sinyal, pembatalan thread, TLS, scheduler activations), serta studi kasus representasi thread pada kernel Windows dan Linux.

### Ringkasan per Subbab

#### 1. Ikhtisar dan Motivasi Konsep Thread
Thread adalah alur kendali ringan (*light-weight*) di dalam proses yang memiliki Program Counter ($PC$), register, dan stack mandiri, namun berbagi kode, data, dan berkas dengan thread lain dalam proses yang sama. Arsitektur server multithreaded meningkatkan responsivitas dengan membuat thread baru untuk setiap permintaan klien tanpa memblokir server. Multithreading memberikan 4 keuntungan: responsivitas, pembagian sumber daya alami, efisiensi ekonomis sumber daya, dan skalabilitas multi-core.

#### 2. Pemrograman Multi-Core dan Batas Kinerja Amdahl
Sistem multi-core menuntut pemrogram mengatasi tantangan pembagian aktivitas, keseimbangan beban, pemisahan data, ketergantungan, dan debugging. Konkurensi mendukung banyak tugas membuat kemajuan (dapat terjadi pada single-core via interleaving), sedangkan Paralelisme mengeksekusi banyak tugas secara simultan (membutuhkan multi-core fisik). Paralelisme terbagi menjadi paralelisme data dan tugas. Hukum Amdahl memformulasikan batas atas percepatan: $\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$, membuktikan bahwa porsi serial ($S$) membatasi percepatan maksimum secara asimtotik menjadi $\frac{1}{S}$.

#### 3. Model-Model Multithreading
Memetakan thread pengguna (*user threads*) ke thread kernel (*kernel threads*). Model Many-to-One efisien tetapi rentan blocking total dan tidak mendukung paralelisme multi-core. Model One-to-One (standar Linux dan Windows) memberikan konkurensi tinggi dan paralelisme multi-core sejati, namun dibatasi overhead pembuatan thread kernel. Model Many-to-Many dan Two-Level menggabungkan keunggulan keduanya melalui multiplexing $M:N$ dan pengikatan thread prioritas.

#### 4. Pustaka Thread Eksplisit
Pustaka thread menyediakan API pembuatan dan sinkronisasi thread. POSIX Pthreads (IEEE 1003.1c) menetapkan standar spesifikasi pada sistem UNIX/Linux (`pthread_create`, `pthread_join`, `pthread_exit`). Windows Threads API menyediakan fungsi native Win32 (`CreateThread`, `WaitForSingleObject`). Java Threads dikelola oleh JVM, berevolusi dari `Thread`/`Runnable` ke Executor Framework berbasis `Callable<V>`, `Future<V>`, dan `ExecutorService`.

#### 5. Paradigma Threading Implisit
Mengalihkan tanggung jawab manajemen thread ke kompilator dan pustaka runtime. Strategi mencakup *Thread Pools* (menggunakan kembali thread idle untuk membatasi overhead), *Fork-Join Parallelism* (pemecahan tugas rekursif Divide and Conquer via `ForkJoinPool` dan `RecursiveTask`), *OpenMP* (direktif kompilator `#pragma omp parallel` pada memori berbagi), Apple *Grand Central Dispatch* (GCD antrean serial dan konkuren berbasis blok/closure dan QoS), serta Intel *Threading Building Blocks* (TBB `parallel_for` pada C++).

#### 6. Isu-Isu Kritis dalam Multithreading
Mencakup semantik `fork()` (duplikasi seluruh thread vs thread pemanggil) dan `exec()` (menggantikan seluruh proses); penanganan sinyal sinkron vs asinkron pada multi-thread; pembatalan thread asinkron (seketika dan berisiko) vs tertunda (*deferred cancellation* pada *cancellation points* aman); Thread-Local Storage (TLS) untuk data persisten per-thread; serta Scheduler Activations menggunakan Lightweight Process (LWP) dan sinyal Upcall antara kernel dan pustaka thread.

#### 7. Implementasi Thread pada Sistem Operasi Nyata
Windows mengimplementasikan model One-to-One menggunakan blok data kernel `ETHREAD` dan `KTHREAD` serta blok user space `TEB`. Linux tidak membedakan proses dan thread secara kaku, mengabstraksikan keduanya sebagai *Task* (`struct task_struct`), dan mengontrol tingkat pembagian memori dan sumber daya melalui parameter flag panggilan sistem `clone()` (`CLONE_VM`, `CLONE_FS`, `CLONE_FILES`, `CLONE_SIGHAND`).

---

### Poin Kunci

> [!important] **Poin-Poin Kritis & Formula Esensial Bab 4**
> 1. **Anatomi Thread**: Thread berbagi segmen Text, Data, Heap, dan Files; namun memiliki Program Counter ($PC$), Register, dan Stack independen.
> 2. **Formula Hukum Amdahl**:
>    $$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}}$$
> 3. **Batas Asimtotik Amdahl**:
>    $$\lim_{N \to \infty} \text{Speedup} = \frac{1}{S}$$
> 4. **Konkurensi vs Paralelisme**: Konkurensi adalah ilusi kemajuan bersamaan pada 1 core (time slicing); Paralelisme adalah eksekusi fisik simultan pada multi-core.
> 5. **Model One-to-One**: Standar sistem operasi modern (Windows dan Linux) yang mengorbankan overhead pembuatan thread kernel demi konkurensi sejati dan non-blocking.
> 6. **Pembatalan Tertunda (Deferred Cancellation)**: Standar aman pembatalan thread di mana thread target membersihkan sumber daya pada *cancellation point* (`pthread_testcancel()`).
> 7. **Hakikat Task pada Linux**: Thread dan proses dibuat melalui panggilan yang sama, `clone()`; perbedaannya hanya ditentukan oleh ada atau tidaknya flag `CLONE_VM` dan struktur berbagi lainnya.

---

### Tabel Perbandingan Komprehensif Model Multithreading

| Parameter Evaluasi | Model Many-to-One | Model One-to-One | Model Many-to-Many | Model Dua Tingkat (Two-Level) |
| :--- | :--- | :--- | :--- | :--- |
| **Pemetaan Arsitektur** | Banyak User Thread $\to$ 1 Kernel Thread | 1 User Thread $\to$ 1 Kernel Thread | $M$ User Thread $\to$ $N$ Kernel Thread ($M \ge N$) | $M:N$ dengan opsi pengikatan $1:1$ |
| **Konkurensi** | Sangat Rendah (1 thread block = semua block) | Sangat Tinggi (Thread lain tetap jalan) | Tinggi (Multiplexing dinamis) | Maksimal (Prioritas tinggi diikat) |
| **Paralelisme Multi-Core** | Tidak Didukung (Hanya 1 di kernel) | Didukung Penuh (Simultan per core) | Didukung Penuh (Simultan per core) | Didukung Penuh (Simultan per core) |
| **Overhead Kernel** | Minimum (Kernel tidak tahu ada user thread) | Tinggi (1 thread user = 1 thread kernel) | Terkontrol (Jumlah kernel thread dibatasi) | Terkontrol (Hanya thread khusus diikat) |
| **Kompleksitas Desain** | Sederhana (Manajemen di user space) | Menengah (Dukungan kernel standar) | Sangat Kompleks (Koordinasi LWP/Upcalls) | Sangat Kompleks (Dua tingkatan penjadwalan) |
| **Sistem Pengadopsi** | Green Threads, GNU Portable Threads | Windows, Linux modern | IRIX, HP-UX, Solaris lama | Solaris 8, HP-UX |

---

### Kesimpulan Bab
Setelah mempelajari Bab 4, pembaca diharapkan mampu menguasai arsitektur thread dan konkurensi: memahami keuntungan pemisahan alur kendali ringan di dalam memori proses, menghitung batas percepatan komputasi multi-core menggunakan Hukum Amdahl, mengevaluasi trade-off model pemetaan thread pengguna ke kernel, mengimplementasikan kode thread eksplisit (Pthreads, Win32, Java) dan implicit threading (Fork-Join, OpenMP, GCD), serta memahami secara mendalam isu-isu kritis konkurensi dan implementasi internal kernel pada Windows dan Linux.

---
## 9. Peta Konsep

```mermaid
mindmap
  root((Thread dan Konkurensi))
    Konsep Dasar Thread
      Unit Ringan Utilisasi CPU
      Pembagian Kode Data Berkas
      Stack dan Register Mandiri
      Arsitektur Peladen Multithreaded
    Pemrograman Multi Core
      Tantangan Desain Konkurensi
      Konkurensi vs Paralelisme
      Paralelisme Data dan Tugas
      Hukum Kecepatan Amdahl
    Model Multithreading
      Model Many to One
      Model One to One
      Model Many to Many
      Model Dua Tingkat
    Pustaka Thread Eksplisit
      Standar POSIX Pthreads
      Antarmuka Windows Threads
      Java Thread dan Executor
    Paradigma Threading Implisit
      Kolam Thread Pools
      Paralelisme Fork Join
      Direktif Kompilator OpenMP
      Grand Central Dispatch GCD
      Intel Building Blocks TBB
    Isu Kritis Multithreading
      Semantik Fork dan Exec
      Mekanisme Penanganan Sinyal
      Pembatalan Asinkron dan Tertunda
      Thread Local Storage TLS
      Scheduler Activations LWP
    Implementasi Sistem Nyata
      Windows ETHREAD KTHREAD TEB
      Linux Task dan Clone Flags
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah eksplorasi dari simpul akar **Thread dan Konkurensi**, lalu pelajari cabang **Konsep Dasar Thread** dan **Pemrograman Multi Core** untuk memahami fondasi teoretis serta batasan matematis Hukum Amdahl. Lanjutkan ke cabang **Model Multithreading**, **Pustaka Thread Eksplisit**, dan **Paradigma Threading Implisit** untuk menguasai berbagai teknik perancangan aplikasi konkuren dari tingkat manual hingga terotomasi. Akhiri penelusuran pada cabang **Isu Kritis Multithreading** dan **Implementasi Sistem Nyata** guna memahami mekanisme mendalam penanganan sinyal, pembatalan thread, serta arsitektur internal kernel Windows dan Linux.

---

## 10. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

---

---

# **📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)**

> [!abstract] Ringkasan Eksekutif Bab 5
> Penjadwalan CPU (*CPU Scheduling*) merupakan basis fundamental dari sistem operasi modern multiprogramming. Dengan merekayasa alokasi CPU di antara deretan proses siap (*ready*), sistem operasi memaksimalkan pemanfaatan CPU (*CPU Utilization*) dan menjaga interaktivitas sistem. Modul Bab 5 mengkaji secara komprehensif siklus *CPU–I/O Burst*, distribusi frekuensi burst, peran sentral *CPU Scheduler* dan *Dispatcher*, parameter optimasi performa, serta algoritma penjadwalan uniprocessor klasik (FCFS, SJF, SRTF, Round Robin, Priority, Multilevel Queue, dan Multilevel Feedback Queue) yang diuji dan dievaluasi secara deterministik.

---

## **📑 Daftar Isi**

- [[#1. Konsep Dasar Penjadwalan Proses (Basic Concepts)|1. Konsep Dasar Penjadwalan Proses (Basic Concepts)]]
  - [[#1.1 Siklus Semburan CPU dan I/O (CPU–I/O Burst Cycle)|1.1 Siklus Semburan CPU dan I/O (CPU–I/O Burst Cycle)]]
  - [[#1.2 Distribusi Frekuensi Semburan CPU|1.2 Distribusi Frekuensi Semburan CPU]]
  - [[#1.3 Titik Keputusan Penjadwalan: Preemptive vs Nonpreemptive|1.3 Titik Keputusan Penjadwalan: Preemptive vs Nonpreemptive]]
  - [[#1.4 Peran Modul Dispatcher dan Dispatch Latency|1.4 Peran Modul Dispatcher dan Dispatch Latency]]
- [[#2. Kriteria-Kriteria Penjadwalan Proses (Scheduling Criteria)|2. Kriteria-Kriteria Penjadwalan Proses (Scheduling Criteria)]]
  - [[#2.1 Lima Metrik Kinerja Utama|2.1 Lima Metrik Kinerja Utama]]
  - [[#2.2 Sasaran Optimasi Algoritma|2.2 Sasaran Optimasi Algoritma]]
- [[#3. Berbagai Algoritme Penjadwalan Proses (Scheduling Algorithms)|3. Berbagai Algoritme Penjadwalan Proses (Scheduling Algorithms)]]
  - [[#3.1 First-Come, First-Served (FCFS) dan Fenomena Convoy Effect|3.1 First-Come, First-Served (FCFS) dan Fenomena Convoy Effect]]
  - [[#3.2 Shortest-Job-First (SJF) dan Prediksi Rata-Rata Eksponensial|3.2 Shortest-Job-First (SJF) dan Prediksi Rata-Rata Eksponensial]]
  - [[#3.3 Shortest-Remaining-Time-First (SRTF / Preemptive SJF)|3.3 Shortest-Remaining-Time-First (SRTF / Preemptive SJF)]]
  - [[#3.4 Round Robin (RR) dan Optimalisasi Kuantum Waktu|3.4 Round Robin (RR) dan Optimalisasi Kuantum Waktu]]
  - [[#3.5 Penjadwalan Prioritas (Priority Scheduling), Starvation, dan Solusi Aging|3.5 Penjadwalan Prioritas (Priority Scheduling), Starvation, dan Solusi Aging]]
  - [[#3.6 Antrean Multi-Tingkat (Multilevel Queue Scheduling)|3.6 Antrean Multi-Tingkat (Multilevel Queue Scheduling)]]
  - [[#3.7 Antrean Umpan Balik Multi-Tingkat (Multilevel Feedback Queue - MLFQ)|3.7 Antrean Umpan Balik Multi-Tingkat (Multilevel Feedback Queue - MLFQ)]]
- [[#4. Evaluasi Komparatif Algoritme Dasar (Pemodelan Deterministik)|4. Evaluasi Komparatif Algoritme Dasar (Pemodelan Deterministik)]]
  - [[#4.1 Metodologi Pemodelan Deterministik (Deterministic Modeling)|4.1 Metodologi Pemodelan Deterministik (Deterministic Modeling)]]
- [[#5. Rangkuman Bab 5|5. Rangkuman Bab 5]]
  - [[#Matriks Komparasi Algoritma Penjadwalan Uniprocessor Klasik|Matriks Komparasi Algoritma Penjadwalan Uniprocessor Klasik]]
- [[#6. Peta Konsep|6. Peta Konsep]]
- [[#7. Catatan Terkait & Jejaring Pengetahuan|7. Catatan Terkait & Jejaring Pengetahuan]]

---

## 1. Konsep Dasar Penjadwalan Proses (Basic Concepts)

### 1.1 Siklus Semburan CPU dan I/O (CPU–I/O Burst Cycle)

> [!info] Definisi CPU–I/O Burst Cycle
> Keberhasilan sistem operasi dalam menerapkan *multiprogramming* bertumpu pada karakteristik fundamental eksekusi proses: **siklus semburan CPU dan I/O (*CPU–I/O Burst Cycle*)**. Eksekusi suatu proses terdiri dari perulangan alternasi antara aktivitas pemrosesan komputasi pada CPU (**CPU burst**) dan penantian transfer data pada periferal (**I/O burst**).

![[so-bab5-cpu-io-burst-cycle-01.png]]

> [!info] **Dekonstruksi Analitis Diagram: Alur Siklus CPU–I/O Burst**
> Diagram mengilustrasikan linimasa eksekusi proses yang berselang-seling:
> 1. Proses memulai eksekusinya dengan **CPU burst**: mengeksekusi instruksi perakitan seperti `load store`, `add store`, dan pemrosesan data register.
> 2. Proses menerbitkan panggilan sistem I/O (misalnya `read from file`), sehingga proses beralih ke status **I/O burst** (`wait for I/O`) menunggu pengendali diska mentransfer data.
> 3. Setelah transfer data selesai, proses kembali mengalami **CPU burst**: memproses data (`store increment index`, manipulasi variabel) hingga menerbitkan panggilan penulisan `write to file`.
> 4. Proses masuk ke fase **I/O burst** berikutnya, dan siklus ini berlanjut secara repetitif hingga CPU burst terakhir mengakhiri proses melalui permintaan terminasi sistem.

### 1.2 Distribusi Frekuensi Semburan CPU

Meskipun durasi semburan CPU sangat bervariasi antar-proses dan antar-aplikasi, pengukuran empiris menunjukkan bahwa distribusi frekuensi semburan CPU memiliki pola kurva eksponensial yang seragam:

![[so-bab5-histogram-cpu-burst-times-02.png]]

> [!info] **Dekonstruksi Analitis Grafik: Histogram of CPU-burst Times**
> - **Sumbu Horizontal (*Burst Duration*)**: Durasi waktu eksekusi semburan CPU (dalam satuan milidetik).
> - **Sumbu Vertikal (*Frequency*)**: Frekuensi kemunculan durasi semburan tersebut.
> - **Karakteristik Kurva**:
>   - **Puncak Tajam pada Durasi Pendek**: Terdapat sejumlah besar semburan CPU berdurasi sangat singkat (*large number of short bursts*), umumnya berkisar antara $1$ hingga $8\text{ milidetik}$. Pola ini mencirikan program interaktif dan proses berorientasi I/O (*I/O-bound processes*).
>   - **Ekor Panjang Melandai (*Long Tail*)**: Terdapat sejumlah kecil semburan CPU berdurasi panjang (*small number of longer bursts*), mencirikan program intensif komputasi matematis (*CPU-bound processes*).
> - **Kesimpulan Rekayasa**: Penjadwal CPU harus dioptimalkan untuk memprioritaskan penyelesaian cepat semburan-semburan pendek tanpa mengabaikan kelangsungan semburan panjang.

---

### 1.3 Titik Keputusan Penjadwalan: Preemptive vs Nonpreemptive

Modul **Penjadwal CPU (*CPU Scheduler*)** bertugas memilih satu proses dari antrean siap (*Ready Queue*) dan mengalokasikan inti CPU kepadanya. Keputusan penjadwalan CPU dapat terjadi pada empat kondisi transisi status proses:

1. **Kondisi 1**: Proses beralih dari status *Running* ke status *Waiting* (misalnya akibat permintaan I/O atau pemanggilan `wait()` menunggu proses anak).
2. **Kondisi 2**: Proses beralih dari status *Running* ke status *Ready* (misalnya saat terjadi interupsi pewaktu / *timer interrupt* atau kedatangan interupsi eksternal).
3. **Kondisi 3**: Proses beralih dari status *Waiting* ke status *Ready* (misalnya saat operasi I/O selesai atau sinyal peristiwa diterima).
4. **Kondisi 4**: Proses mengakhiri eksekusinya (*Terminates*).

> [!important] Dikotomi Skema Penjadwalan:
> - **Penjadwalan Non-Preemptive (*Cooperative Scheduling*)**:
>   Penjadwalan yang **hanya terjadi pada Kondisi 1 dan Kondisi 4**. Pada skema ini, sekali CPU dialokasikan ke suatu proses, proses tersebut memegang kendali CPU secara mutlak hingga ia melepaskannya secara sukarela (baik karena menunggu I/O atau selesai/terminasi). Tidak ada interupsi paksa di tengah jalan.
> - **Penjadwalan Preemptive (*Preemptive Scheduling*)**:
>   Penjadwalan yang dapat terjadi pada **Kondisi 2 dan Kondisi 3**. Sistem operasi memiliki hak istimewa untuk menghentikan (*preempt*) proses yang sedang berjalan di tengah komputasi dan memindahkan CPU ke proses lain yang memiliki prioritas lebih tinggi atau karena kuantum waktu telah habis. Seluruh sistem operasi modern (Windows, macOS, Linux, UNIX) menerapkan skema preemptive.

**Bahaya Kondisi Perlombaan (*Race Conditions*) pada Skema Preemptive:**
Meskipun preemptive meningkatkan responsivitas, skema ini memicu bahaya konkurensi serius: jika proses $P_1$ di-preempt saat sedang memodifikasi data bersama di memori kernel, dan proses $P_2$ dijadwalkan lalu membaca data yang belum selesai diperbarui tersebut, sistem dapat mengalami inkonsistensi data fatal. Hal ini menuntut perancangan struktur data kernel yang aman terhadap konkurensi (*reentrant kernel* dan primitif sinkronisasi).

---

### 1.4 Peran Modul Dispatcher dan Dispatch Latency

> [!info] Definisi Dispatcher
> **Dispatcher** adalah modul perangkat lunak sistem operasi tingkat rendah yang memberikan kendali fisik CPU kepada proses yang telah dipilih oleh modul *CPU Scheduler*.

Fungsi utama Dispatcher melibatkan tiga operasi berurutan:
1. Melakukan pengalihan konteks (*Switching context*).
2. Beralih dari mode kernel ke mode pengguna (*Switching to user mode*).
3. Melompat ke lokasi program counter yang tepat di memori program pengguna untuk memulai atau melanjutkan eksekusi (*Jumping to the proper location*).

![[so-bab5-dispatcher-dispatch-latency-03.png]]

> [!info] **Dekonstruksi Analitis Diagram: Dispatch Latency**
> - **Linimasa Alur Kerja**:
>   1. Proses $P_0$ sedang mengeksekusi instruksi. Terjadi interupsi atau panggilan sistem.
>   2. Dispatcher menyimpan status register dan program counter $P_0$ ke dalam $\text{PCB}_0$ di memori kernel.
>   3. Dispatcher memulihkan status register dan program counter proses $P_1$ dari $\text{PCB}_1$.
>   4. Proses $P_1$ mulai dieksekusi oleh CPU.
> - **Definisi Formal Dispatch Latency**: Waktu yang terbuang saat dispatcher menghentikan satu proses dan memulai proses lainnya:
>   $$\text{Dispatch Latency} = T_{\text{start } P_1} - T_{\text{stop } P_0}$$
>   Dispatcher dipanggil pada setiap pengalihan proses, sehingga *dispatch latency* harus dirancang seringkas mungkin (biasanya dalam orde nanodetik hingga beberapa mikrodetik).

---

---

## 2. Kriteria-Kriteria Penjadwalan Proses (Scheduling Criteria)

### 2.1 Lima Metrik Kinerja Utama

Berbagai algoritma penjadwalan CPU memiliki karakteristik yang berbeda. Untuk mengevaluasi dan memilih algoritma yang optimal, digunakan lima kriteria performa:

1. **Pemanfaatan CPU (*CPU Utilization*)**:
   Persentase fraksi waktu di mana CPU berada dalam kondisi sibuk mengeksekusi instruksi yang berguna. Pada sistem nyata, utilisasi berkisar antara $40\%$ (beban sistem ringan) hingga $90\%$ (beban komputasi berat).
2. **Hasil Kerja (*Throughput*)**:
   Jumlah proses yang berhasil menyelesaikan siklus eksekusinya per satuan waktu (misalnya $10\text{ proses/detik}$).
3. **Waktu Perputaran (*Turnaround Time*)**:
   Selang waktu total yang dihabiskan suatu proses dari saat pertama kali diserahkan (*submission*) hingga proses tersebut selesai dieksekusi secara sempurna (*completion*):
   $$\text{Turnaround Time} = T_{\text{selesai}} - T_{\text{masuk}}$$
   Mencakup akumulasi waktu tunggu memori, waktu di ready queue, eksekusi CPU, dan transfer I/O.
4. **Waktu Tunggu (*Waiting Time*)**:
   Total akumulasi waktu yang dihabiskan oleh suatu proses mengantre di dalam *Ready Queue* menunggu dialokasikan ke CPU:
   $$\text{Waiting Time} = \text{Turnaround Time} - \text{Burst Time}$$
   Algoritma penjadwalan CPU secara langsung memengaruhi waktu tunggu, bukan waktu eksekusi aktual program.
5. **Waktu Tanggap (*Response Time*)**:
   Rentang waktu yang dibutuhkan dari saat permintaan atau perintah diserahkan oleh pengguna hingga respons keluaran pertama kali dihasilkan oleh sistem. Metrik ini paling krusial pada sistem interaktif *desktop* dan *time-sharing*.

---

### 2.2 Sasaran Optimasi Algoritma

Sasaran umum perancangan algoritma penjadwalan adalah mencapai keseimbangan trade-off optimal:
- **Maksimalkan ($\uparrow$)**: CPU Utilization dan Throughput.
- **Minimalkan ($\downarrow$)**: Turnaround Time, Waiting Time, dan Response Time.

Pada sebagian besar sistem interaktif, tujuan utama bukan meminimalkan waktu tanggap rata-rata, melainkan **meminimalkan varians waktu tanggap (*minimizing variance in response time*)** guna menjamin pengalaman pengguna yang konsisten dan dapat diprediksi.

---

---

## 3. Berbagai Algoritme Penjadwalan Proses (Scheduling Algorithms)

### 3.1 First-Come, First-Served (FCFS) dan Fenomena Convoy Effect

> [!info] Prinsip Algoritma FCFS
> **First-Come, First-Served (FCFS)** adalah algoritma penjadwalan paling sederhana berbasis antrean FIFO (*First-In, First-Out*). Proses yang pertama kali meminta CPU akan dialokasikan CPU terlebih dahulu. Bersifat **Non-Preemptive**.

#### Studi Kasus 1: Urutan Tiba $P_1, P_2, P_3$
Diketahui tiga proses tiba bersamaan pada waktu $0$:
- $P_1$ dengan durasi semburan CPU $= 24\text{ ms}$
- $P_2$ dengan durasi semburan CPU $= 3\text{ ms}$
- $P_3$ dengan durasi semburan CPU $= 3\text{ ms}$

![[so-bab5-fcfs-gantt-chart-order-1-04.png]]

> [!info] **Dekonstruksi Analitis Bagan Gantt Kasus 1**
> - **Waktu Tunggu Masing-Masing Proses**:
>   - $W(P_1) = 0\text{ ms}$
>   - $W(P_2) = 24\text{ ms}$
>   - $W(P_3) = 24 + 3 = 27\text{ ms}$
> - **Rata-Rata Waktu Tunggu (*Average Waiting Time - AWT*)**:
>   $$\text{AWT} = \frac{0 + 24 + 27}{3} = \frac{51}{3} = 17\text{ ms}$$

#### Studi Kasus 2: Efek Perubahan Urutan Tiba $P_2, P_3, P_1$
Jika ketiga proses tiba dengan urutan $P_2, P_3, P_1$:

![[so-bab5-fcfs-gantt-chart-order-2-convoy-05.png]]

> [!info] **Dekonstruksi Analitis Bagan Gantt Kasus 2**
> - **Waktu Tunggu Masing-Masing Proses**:
>   - $W(P_2) = 0\text{ ms}$
>   - $W(P_3) = 3\text{ ms}$
>   - $W(P_1) = 3 + 3 = 6\text{ ms}$
> - **Rata-Rata Waktu Tunggu**:
>   $$\text{AWT} = \frac{0 + 3 + 6}{3} = \frac{9}{3} = 3\text{ ms}$$

> [!warning] Efek Konvoi (Convoy Effect)
> Penurunan drastis AWT dari $17\text{ ms}$ menjadi $3\text{ ms}$ mengekspos kelemahan kritis FCFS: **Efek Konvoi (*Convoy Effect*)**. Terjadi ketika satu proses panjang yang intensif CPU (*CPU-bound process*) memonopoli prosesor, memaksa puluhan proses pendek yang berorientasi I/O (*I/O-bound processes*) mengantre panjang di belakangnya. Akibatnya, utilisasi perangkat I/O dan throughput sistem anjlok secara drastis.

---

### 3.2 Shortest-Job-First (SJF) dan Prediksi Rata-Rata Eksponensial

> [!info] Prinsip Algoritma SJF
> **Shortest-Job-First (SJF)** mengaitkan setiap proses dengan panjang semburan CPU berikutnya (*next CPU burst*). Ketika CPU bebas, proses dengan durasi semburan terpendek akan dialokasikan terlebih dahulu. Jika terdapat dua proses dengan burst identik, pemecahan seri dilakukan via FCFS.

SJF terbukti **optimal secara matematis** karena menghasilkan rata-rata waktu tunggu minimum untuk sekumpulan proses tertentu.

#### Contoh Non-Preemptive SJF
Empat proses tiba di waktu $0$: $P_1 = 6, P_2 = 8, P_3 = 7, P_4 = 3\text{ ms}$.
Urutan eksekusi SJF: $P_4 (3\text{ ms}) \to P_1 (6\text{ ms}) \to P_3 (7\text{ ms}) \to P_2 (8\text{ ms})$.

![[so-bab5-sjf-gantt-chart-06.png]]

> [!info] **Dekonstruksi Analitis Bagan Gantt Non-Preemptive SJF**
> - Waktu tunggu: $W(P_4) = 0$, $W(P_1) = 3$, $W(P_3) = 9$, $W(P_2) = 16\text{ ms}$.
> - Rata-rata waktu tunggu:
>   $$\text{AWT} = \frac{0 + 3 + 9 + 16}{4} = \frac{28}{4} = 7\text{ ms}$$
>   *(Bandingkan dengan FCFS urutan $P_1, P_2, P_3, P_4$ yang menghasilkan $\text{AWT} = 10.25\text{ ms}$)*.

#### Prediksi Durasi Semburan CPU Berikutnya (Exponential Averaging)
Kesulitan mendasar dalam mengimplementasikan SJF pada sistem jangka pendek adalah ketidaktahuan sistem operasi mengenai durasi semburan CPU berikutnya sebelum proses berjalan. Sistem operasi mengatasinya dengan **memperkirakan durasi semburan berikutnya** menggunakan teknik rata-rata eksponensial (*Exponential Averaging*):

> [!important] Formula Prediksi Rata-Rata Eksponensial
> $$\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$$
> 
> **Definisi Variabel Matematis:**
> - $\tau_{n+1}$: Nilai prediksi durasi semburan CPU ke-$(n+1)$.
> - $t_n$: Panjang aktual semburan CPU ke-$n$ yang baru saja selesai.
> - $\tau_n$: Nilai prediksi semburan CPU ke-$n$ sebelumnya.
> - $\alpha$: Konstanta bobot riwayat relatif ($0 \le \alpha \le 1$, umumnya bernilai $\alpha = \frac{1}{2} = 0.5$).

**Analisis Parameter $\alpha$:**
- Jika $\alpha = 0$: $\tau_{n+1} = \tau_n$. Riwayat semburan aktual terbaru tidak dihitung sama sekali (kondisi statis).
- Jika $\alpha = 1$: $\tau_{n+1} = t_n$. Hanya durasi nyata semburan terakhir yang diperhitungkan, mengabaikan riwayat masa lalu.
- **Ekspansi Deret Geometris:**
  $$\tau_{n+1} = \alpha t_n + (1 - \alpha)\alpha t_{n-1} + \dots + (1 - \alpha)^j \alpha t_{n-j} + \dots + (1 - \alpha)^{n+1}\tau_0$$
  Karena $\alpha$ dan $(1 - \alpha) \le 1$, setiap suku riwayat masa lalu memiliki bobot eksponensial yang semakin mengecil seiring berjalannya waktu.

![[so-bab5-prediction-cpu-burst-exponential-averaging-07.png]]

> [!info] **Dekonstruksi Analitis Grafik Prediksi: Actual vs. Guess**
> - Garis hitam tebal merepresentasikan durasi semburan aktual CPU ($t_i = 6, 4, 6, 4, 13, 13, 13\text{ ms}$).
> - Garis kurva biru merepresentasikan nilai tebakan prediksi ($\tau_i = 10, 8, 6, 6, 5, 9, 11, 12\text{ ms}$).
> - Terlihat bahwa kurva prediksi melacak dan menghaluskan fluktuasi tajam semburan aktual secara mulus, memberikan estimasi yang andal untuk penjadwal.

---

### 3.3 Shortest-Remaining-Time-First (SRTF / Preemptive SJF)

Ketika SJF diterapkan dengan skema preemptive, algoritma ini dinamakan **Shortest-Remaining-Time-First (SRTF)**. Jika proses baru tiba dengan sisa waktu semburan CPU lebih kecil daripada sisa waktu proses yang sedang berjalan, proses aktif dihentikan seketika dan CPU dialihkan ke proses baru.

#### Studi Kasus SRTF dengan Waktu Kedatangan Berbeda:
- $P_1$: Tiba waktu $0$, Burst $= 8\text{ ms}$
- $P_2$: Tiba waktu $1$, Burst $= 4\text{ ms}$
- $P_3$: Tiba waktu $2$, Burst $= 9\text{ ms}$
- $P_4$: Tiba waktu $3$, Burst $= 5\text{ ms}$

![[so-bab5-srtf-preemptive-sjf-gantt-chart-08.png]]

> [!info] **Dekonstruksi Analitis Bagan Gantt SRTF**
> 1. Pada waktu $0$, hanya $P_1$ yang ada; $P_1$ berjalan hingga waktu $1$ (sisa burst $P_1 = 7$).
> 2. Pada waktu $1$, $P_2$ tiba dengan burst $4$. Karena $4 < 7$, $P_1$ di-preempt dan $P_2$ dieksekusi hingga selesai di waktu $5$.
> 3. Pada waktu $5$, proses yang ada: $P_1$ (sisa 7), $P_3$ (sisa 9), $P_4$ (sisa 5). $P_4$ memiliki sisa terpendek ($5$), sehingga $P_4$ berjalan hingga waktu $10$.
> 4. Pada waktu $10$, tersisa $P_1$ (7) dan $P_3$ (9). $P_1$ dieksekusi hingga waktu $17$.
> 5. Terakhir, $P_3$ dieksekusi dari waktu $17$ hingga $26$.
> 
> **Kalkulasi Waktu Tunggu:**
> - $W(P_1) = (10 - 1) = 9\text{ ms}$ (tiba di 0, jalan 0-1, menunggu 1-10, selesai eksekusi di 17).
> - $W(P_2) = (1 - 1) = 0\text{ ms}$ (tiba di 1, langsung jalan di 1).
> - $W(P_3) = (17 - 2) = 15\text{ ms}$ (tiba di 2, menunggu hingga 17).
> - $W(P_4) = (5 - 3) = 2\text{ ms}$ (tiba di 3, menunggu hingga 5).
> 
> **Rata-Rata Waktu Tunggu SRTF:**
> $$\text{AWT} = \frac{9 + 0 + 15 + 2}{4} = \frac{26}{4} = 6.5\text{ ms}$$

---

### 3.4 Round Robin (RR) dan Optimalisasi Kuantum Waktu

> [!info] Prinsip Algoritma Round Robin
> **Round Robin (RR)** dirancang khusus untuk lingkungan komputasi interaktif *time-sharing*. CPU dialokasikan secara melingkar ke setiap proses di dalam *Ready Queue* selama selang waktu diskret yang disebut **Kuantum Waktu (*Time Quantum $q$*)**, umumnya berkisar antara $10$ hingga $100\text{ milidetik}$.

Jika kuantum waktu suatu proses habis sebelum semburan CPU-nya selesai, proses tersebut di-preempt melalui interupsi pewaktu (*timer interrupt*) dan dipindahkan ke ujung belakang *Ready Queue*. Jika terdapat $n$ proses di ready queue dan kuantum waktu sebesar $q$:
- Setiap proses memperoleh alokasi $\frac{1}{n}$ dari total waktu CPU dalam potongan maksimal $q$ unit waktu.
- **Tidak ada proses yang menunggu lebih dari $(n - 1)q$ unit waktu** sebelum mendapatkan giliran CPU berikutnya.

#### Contoh Gantt Chart Round Robin ($q = 4$):
Proses $P_1 = 24, P_2 = 3, P_3 = 3$ tiba di waktu $0$.

![[so-bab5-round-robin-quantum-4-gantt-chart-09.png]]

> [!info] **Dekonstruksi Analitis Bagan Gantt Round Robin**
> - $P_1$ dialokasikan CPU selama $q = 4$, di-preempt pada waktu $4$ (sisa burst $20$).
> - $P_2$ dialokasikan CPU, selesai pada waktu $7$ ($< q$, melepaskan CPU secara sukarela).
> - $P_3$ dialokasikan CPU, selesai pada waktu $10$ ($< q$, melepaskan CPU sukarela).
> - $P_1$ mengeksekusi sisa semburannya dalam potongan $4\text{ ms}$ berulang ($10-14, 14-18, 18-22, 22-26, 26-30$) hingga selesai.
> - **Waktu Tunggu**: $W(P_1) = (10 - 4) = 6$, $W(P_2) = 4$, $W(P_3) = 7\text{ ms}$. $\text{AWT} = \frac{6 + 4 + 7}{3} = 5.66\text{ ms}$.

#### Hubungan Kuantum Waktu dan Biaya Context Switch

Performa Round Robin sangat bergantung pada pemilihan besaran nilai kuantum waktu $q$:

![[so-bab5-time-quantum-vs-context-switch-10.png]]

> [!info] **Dekonstruksi Analitis: Pengaruh Kuantum Waktu terhadap Context Switch**
> Diagram mengasumsikan suatu proses memiliki durasi semburan $10\text{ unit waktu}$:
> 1. **Kuantum $q = 12$**: Proses selesai dalam satu siklus kuantum tanpa ada peralihan konteks ($\text{Context Switches} = 0$).
> 2. **Kuantum $q = 6$**: Proses di-preempt sekali pada waktu $6$, menghasilkan $1$ kali peralihan konteks ($\text{Context Switches} = 1$).
> 3. **Kuantum $q = 1$**: Proses di-preempt sembilan kali, menghasilkan $9$ kali peralihan konteks ($\text{Context Switches} = 9$).
> 
> **Aturan Rekayasa Pemilihan $q$:**
> - Jika $q$ terlalu besar ($q \to \infty$): RR berubah perilakunya menjadi **FCFS** (kehilangan sifat responsivitas).
> - Jika $q$ terlalu kecil ($q \to 0$): Biaya overhead *context switch* mendominasi siklus CPU, menurunkan throughput secara fatal.
> - Waktu context switch umumnya $< 10\text{ mikrodetik}$, sehingga kuantum waktu $q$ harus dipilih jauh lebih besar ($10 - 100\text{ ms}$).

![[so-bab5-turnaround-time-vs-quantum-graph-11.png]]

> [!info] **Dekonstruksi Grafik: Variasi Rata-Rata Turnaround Time terhadap Time Quantum**
> Grafik menunjukkan bahwa rata-rata *turnaround time* tidak selalu membaik seiring bertambahnya kuantum waktu. Kurva berfluktuasi secara non-monotonik.
> **Aturan Praktis Emas (*Rule of Thumb*)**: Sekitar **$80\%$ dari semburan CPU proses harus lebih pendek daripada kuantum waktu $q$** agar sebagian besar proses dapat menyelesaikan semburannya tanpa terkena preemption.

---

### 3.5 Penjadwalan Prioritas (Priority Scheduling), Starvation, dan Solusi Aging

> [!info] Prinsip Penjadwalan Prioritas
> Setiap proses diasosiasikan dengan nilai integer prioritas. CPU dialokasikan ke proses yang memiliki **prioritas tertinggi**. Pada mayoritas sistem operasi (seperti UNIX/Linux), **bilangan integer terkecil merepresentasikan tingkat prioritas tertinggi (*smallest integer $\equiv$ highest priority*)**.

Penjadwalan prioritas dapat berupa *preemptive* atau *non-preemptive*. Algoritma SJF pada hakikatnya merupakan bentuk khusus dari penjadwalan prioritas di mana prioritas ditentukan secara terbalik terhadap prediksi semburan berikutnya ($p = \frac{1}{\tau}$).

![[so-bab5-priority-scheduling-gantt-chart-12.png]]

> [!info] **Dekonstruksi Bagan Gantt Contoh Penjadwalan Prioritas**
> Lima proses tiba pada waktu $0$:
> - $P_1$ (Burst 10, Priority 3), $P_2$ (Burst 1, Priority 1), $P_3$ (Burst 2, Priority 4), $P_4$ (Burst 1, Priority 5), $P_5$ (Burst 5, Priority 2).
> - Urutan eksekusi berdasarkan prioritas: $P_2 (\text{prio } 1) \to P_5 (\text{prio } 2) \to P_1 (\text{prio } 3) \to P_3 (\text{prio } 4) \to P_4 (\text{prio } 5)$.
> - Waktu tunggu: $W(P_2) = 0, W(P_5) = 1, W(P_1) = 6, W(P_3) = 16, W(P_4) = 18\text{ ms}$.
> - Rata-rata waktu tunggu: $\text{AWT} = \frac{0 + 1 + 6 + 16 + 18}{5} = \frac{41}{5} = 8.2\text{ ms}$.

> [!caution] Masalah Kelaparan (Starvation / Indefinite Blocking)
> Kelemahan fatal dari penjadwalan prioritas murni adalah **Kelaparan (*Starvation*)**: Proses-proses berprioritas rendah dapat tertahan di ready queue selamanya dan **tidak pernah dieksekusi** jika aliran proses berprioritas tinggi terus berdatangan tanpa henti.

> [!tip] Solusi Penuaan (Aging)
> **Aging** adalah teknik solusi di mana sistem operasi **meningkatkan prioritas suatu proses secara bertahap seiring lamanya waktu proses tersebut menunggu di dalam ready queue**. Sebagai contoh, jika prioritas berkisar dari 127 hingga 0, prioritas proses dinaikkan sebesar 1 tingkat setiap kali proses menunggu selama 15 menit. Pada akhirnya, proses berprioritas terendah sekalipun akan mencapai prioritas tertinggi dan dieksekusi oleh CPU.

Jika terdapat beberapa proses yang memiliki tingkat prioritas yang setara, penjadwal mengombinasikannya dengan algoritma Round Robin:

![[so-bab5-priority-with-round-robin-gantt-chart-13.png]]

> [!info] **Dekonstruksi Bagan Gantt: Priority Scheduling dengan Round-Robin**
> Proses $P_2$ dan $P_3$ sama-sama memiliki prioritas 2. Setelah $P_4$ (prioritas 1) selesai dieksekusi ($0-7$), $P_2$ dan $P_3$ dieksekusi secara bergantian menggunakan Round Robin dengan kuantum $q = 2$ ($7-16$). Setelah keduanya selesai, giliran $P_1$ dan $P_5$ (prioritas 3) dieksekusi secara Round Robin ($16-27$).

---

### 3.6 Antrean Multi-Tingkat (Multilevel Queue Scheduling)

Pada lingkungan sistem yang kompleks, proses-proses dapat diklasifikasikan ke dalam kelompok yang berbeda. **Antrean Multi-Tingkat (*Multilevel Queue*)** mempartisi *Ready Queue* menjadi beberapa antrean terpisah:

![[so-bab5-multilevel-queue-separate-queues-14.png]]
![[so-bab5-multilevel-queue-process-types-15.png]]

> [!info] **Dekonstruksi Analitis Diagram: Multilevel Queue Hierarchy**
> - **Partisi Berdasarkan Tipe Proses**:
>   1. **Antrean 1 (Prioritas Tertinggi)**: *Real-time processes* (membutuhkan respons deterministik instan).
>   2. **Antrean 2**: *System processes* (daemon sistem dan driver kernel).
>   3. **Antrean 3**: *Interactive processes* (aplikasi GUI pengguna, dijadwalkan via Round Robin).
>   4. **Antrean 4 (Prioritas Terendah)**: *Batch processes* (komputasi kompilasi atau render latar belakang, dijadwalkan via FCFS).
> - **Penjadwalan Antar-Antrean**:
>   - *Fixed-Priority Preemptive Scheduling*: Tidak ada proses di antrean batch yang dapat berjalan jika masih ada proses di antrean interaktif atau sistem.
>   - *Time-Slice Scheduling*: Setiap antrean diberi porsi waktu CPU tertentu (misalnya $80\%$ untuk antrean interaktif dan $20\%$ untuk batch).

---

### 3.7 Antrean Umpan Balik Multi-Tingkat (Multilevel Feedback Queue - MLFQ)

Pada model *Multilevel Queue* biasa, proses terikat secara permanen pada antrean awalnya sejak awal. Sebaliknya, **Antrean Umpan Balik Multi-Tingkat (*Multilevel Feedback Queue - MLFQ*)** mengizinkan **proses untuk berpindah (*move*) antar-antrean** berdasarkan perilaku konsumsi CPU-nya.

![[so-bab5-multilevel-feedback-queue-flow-16.png]]

> [!info] **Dekonstruksi Analitis Diagram: Alur Penjadwalan Tiga Antrean MLFQ**
> 1. **Antrean $Q_0$**: Menggunakan Round Robin dengan kuantum waktu sangat singkat ($q = 8\text{ ms}$). Seluruh proses baru masuk ke $Q_0$.
>    - Jika proses menyelesaikan semburannya dalam $\le 8\text{ ms}$, proses langsung keluar.
>    - Jika proses tidak selesai dalam $8\text{ ms}$, proses **diturunkan pangkatnya (*demoted*)** ke antrean $Q_1$.
> 2. **Antrean $Q_1$**: Menggunakan Round Robin dengan kuantum waktu menengah ($q = 16\text{ ms}$).
>    - Proses yang tidak selesai dalam $16\text{ ms}$ tambahan diturunkan lagi ke antrean $Q_2$.
> 3. **Antrean $Q_2$**: Menggunakan algoritma **FCFS**. Hanya dieksekusi saat $Q_0$ dan $Q_1$ kosong.
> 
> **Keunggulan Desain MLFQ:**
> - Memberikan responsivitas instan bagi proses interaktif pendek (selesai di $Q_0$).
> - Mencegah starvation bagi proses panjang di $Q_2$ melalui mekanisme **Aging** (proses yang menunggu terlalu lama di $Q_2$ dinaikkan kembali ke $Q_1$ atau $Q_0$).
> - MLFQ merupakan algoritma paling fleksibel sekaligus paling kompleks dalam perancangan sistem operasi.

---

---

## 4. Evaluasi Komparatif Algoritme Dasar (Pemodelan Deterministik)

### 4.1 Metodologi Pemodelan Deterministik (Deterministic Modeling)

> [!info] Definisi Pemodelan Deterministik
> **Pemodelan Deterministik (*Deterministic Modeling*)** adalah salah satu metode evaluasi analitis yang menguji dan menghitung performa setiap algoritma penjadwalan terhadap sekumpulan beban kerja bernilai angka pasti (*predetermined workload*) yang telah ditentukan sebelumnya.

#### Contoh Evaluasi Deterministik 5 Proses:
Beban kerja: $P_1 = 10, P_2 = 29, P_3 = 3, P_4 = 7, P_5 = 12\text{ ms}$ seluruhnya tiba pada waktu $0$.

![[so-bab5-deterministic-evaluation-gantt-charts-36.png]]

> [!info] **Dekonstruksi Analitis Komparasi Bagan Gantt**
> 1. **FCFS Scheduling**:
>    - Urutan: $P_1 (10) \to P_2 (29) \to P_3 (3) \to P_4 (7) \to P_5 (12)$.
>    - Waktu tunggu: $P_1 = 0, P_2 = 10, P_3 = 39, P_4 = 42, P_5 = 49\text{ ms}$.
>    - **Rata-Rata Waktu Tunggu FCFS**:
>      $$\text{AWT}_{\text{FCFS}} = \frac{0 + 10 + 39 + 42 + 49}{5} = \frac{140}{5} = 28\text{ ms}$$
> 2. **Non-Preemptive SJF Scheduling**:
>    - Urutan: $P_3 (3) \to P_4 (7) \to P_1 (10) \to P_5 (12) \to P_2 (29)$.
>    - Waktu tunggu: $P_3 = 0, P_4 = 3, P_1 = 10, P_5 = 20, P_2 = 32\text{ ms}$.
>    - **Rata-Rata Waktu Tunggu SJF**:
>      $$\text{AWT}_{\text{SJF}} = \frac{0 + 3 + 10 + 20 + 32}{5} = \frac{65}{5} = 13\text{ ms}$$
> 3. **Round Robin ($q = 10\text{ ms}$)**:
>    - Urutan: $P_1(10) \to P_2(10) \to P_3(3) \to P_4(7) \to P_5(10) \to P_2(10) \to P_5(2) \to P_2(9)$.
>    - Waktu tunggu: $P_1 = 0, P_2 = 32, P_3 = 20, P_4 = 23, P_5 = 40\text{ ms}$.
>    - **Rata-Rata Waktu Tunggu RR**:
>      $$\text{AWT}_{\text{RR}} = \frac{0 + 32 + 20 + 23 + 40}{5} = \frac{115}{5} = 23\text{ ms}$$
> 
> **Kesimpulan**: Untuk beban kerja spesifik ini, SJF memberikan performa terbaik ($13\text{ ms}$), diikuti RR ($23\text{ ms}$), dan FCFS paling lambat ($28\text{ ms}$). Kelemahan metode ini adalah hasilnya hanya berlaku mutlak pada data masukan tersebut.

---

---

## 5. Rangkuman Bab 5

1. **Siklus Burst CPU–I/O**: Eksekusi proses senantiasa berosilasi antara siklus *CPU burst* dan *I/O burst*. Mayoritas proses sistem didominasi oleh *burst* CPU berdurasi sangat singkat ($< 8\text{ ms}$).
2. **Kriteria Optimasi**: Pemanfaatan sistem diukur dari maksimasi *CPU Utilization* dan *Throughput*, serta minimasi *Turnaround Time*, *Waiting Time*, dan *Response Time*.
3. **FCFS vs Convoy Effect**: Algoritma paling sederhana namun rentan terhadap efek konvoi di mana proses I/O-bound terhambat di belakang proses CPU-bound raksasa.
4. **Optimalitas SJF & Prediksi Smoothing**: SJF terbukti optimal secara matematis dalam meminimalkan waktu tunggu rata-rata. Estimasi burst berikutnya dihitung via *exponential smoothing*:
   $$\tau_{n+1} = \alpha t_n + (1 - \alpha)\tau_n$$
5. **Round-Robin & Ukuran Quantum**: Kinerja RR sangat bergantung pada nilai kuantum $q$. Jika $q$ terlalu besar mendekati FCFS; jika terlalu kecil, overhead *context switch* membebani sistem. Kaidah praktis: $80\%$ CPU burst harus lebih pendek dari $q$.
6. **Priority Scheduling & Aging**: Penjadwalan prioritas rentan mengalami *starvation* (kebuntuan permanen), yang diselesaikan melalui teknik *aging* (peningkatan prioritas inkremental seiring waktu tunggu).
7. **Multilevel Queue vs Multilevel Feedback Queue**: Multilevel Queue mempartisi proses secara statis (foreground vs background), sedangkan MLFQ secara adaptif memindahkan proses antar-antrean berdasarkan perilaku riil CPU burst dan interaktivitasnya.

### Matriks Komparasi Algoritma Penjadwalan Uniprocessor Klasik

| Algoritma | Tipe Eksekusi | Keunggulan Utama | Kelemahan / Risiko Kritis | Kompleksitas Waktu | Metrik Teroptimasi |
| :--- | :---: | :--- | :--- | :---: | :--- |
| **FCFS** | Non-preemptive | Sederhana, adil kedatangan, *overhead* rendah | *Convoy Effect*, waktu tunggu rata-rata tinggi | $O(1)$ | FIFO Order |
| **SJF** | Non-preemptive | Waktu tunggu rata-rata minimal absolut | Tidak mengetahui masa depan (*future burst*), *starvation* job panjang | $O(\log n)$ | Min Waiting Time |
| **SRTF** | Preemptive | Responsif terhadap tugas pendek baru tiba | Biaya *preemption* & *context switch*, *starvation* | $O(\log n)$ | Min Avg Wait Time |
| **Round Robin** | Preemptive | Adil interaktif, bebas *starvation*, respons cepat | Sensitif nilai kuantum $q$, utilisasi drop jika $q$ mini | $O(1)$ | Min Response Time |
| **Priority** | Keduanya | Menjamin eksekusi tugas paling krusial | *Indefinite Blocking / Starvation* jika tanpa *aging* | $O(\log n)$ | Task Importance |
| **Multilevel Queue** | Tergantung antrean | Mengelompokkan proses berdasarkan sifat dasar | Tidak fleksibel, partisi antrean bersifat kaku | $O(1)$ | Workload Separation |
| **MLFQ** | Preemptive | Adaptif penuh, belajar pola perilaku proses | Konfigurasi rumit (banyak parameter tuning) | $O(1)$ per queue | Throughput & Response |

---

## 6. Peta Konsep

```mermaid
mindmap
  root((Penjadwalan CPU))
    Konsep Dasar Penjadwalan
      Siklus Burst CPU IO
      Distribusi Durasi Burst
      Penjadwalan Preemptive Nonpreemptive
      Peran Dispatcher Latensi
    Kriteria Optimasi Penjadwalan
      Maksimalkan Utilisasi CPU
      Maksimalkan Throughput Sistem
      Minimalkan Turnaround Time
      Minimalkan Waktu Tunggu
      Minimalkan Response Time
    Algoritme Penjadwalan Uniprocessor
      First Come First Served
      Shortest Job First
      Shortest Remaining Time
      Round Robin Time Quantum
      Priority Scheduling Aging
      Multilevel Feedback Queue
    Evaluasi Deterministik Beban
      Beban Kerja Pasti Terdefinisi
      Analisis Bagan Gantt Komparatif
      Perhitungan Waktu Tunggu Rata
```

> [!tip] **Cara Membaca Peta Konsep**
> Peta konsep di atas mengorganisasikan **Bab 5: Manajemen Proses - Penjadwalan CPU** ke dalam empat kuadran utama searah jarum jam: (1) **Konsep Dasar Penjadwalan** (karakteristik workload dan mekanisme dispatcher), (2) **Kriteria Optimasi Penjadwalan** (metrik performa yang hendak dimaksimalkan atau diminimalkan), (3) **Algoritme Penjadwalan Uniprocessor** (deretan algoritma klasik dari FCFS hingga MLFQ), dan (4) **Evaluasi Deterministik Beban** (metode analisis matematis analitis untuk membandingkan performa algoritma).

---

## 7. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

# **📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)**
- [[#📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)|Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)]]

> [!abstract] Ringkasan Eksekutif Bab 6
> Setelah menguasai fondasi algoritma uniprocessor pada Bab 5, modul Bab 6 mengeksplorasi arsitektur penjadwalan kontemporer tingkat lanjut. Pembahasan mencakup eksekusi konkuren pada sistem banyak prosesor (*Multi-Processor & Multicore Systems*), penanganan macet memori (*Memory Stall*) via *Chip Multithreading*, afinitas prosesor dan NUMA, abstraksi penjadwalan thread kernel POSIX Pthreads, penjaminan deterministik sistem waktu-nyata (*Real-Time Scheduling: RMS & EDF*), hingga studi kasus implementasi nyata pada kernel modern (Linux CFS, Windows, dan Solaris) serta metodologi evaluasi stokastik berbasis teori antrean dan simulasi jejak (*trace tapes*).

---

## **📑 Daftar Isi**

- [[#1. Penjadwalan Proses pada Multiple-Processor (Multi-Processor Scheduling)|1. Penjadwalan Proses pada Multiple-Processor (Multi-Processor Scheduling)]]
  - [[#1.1 Multiprocessing Simetris (SMP: Common vs Per-Core Queues)|1.1 Multiprocessing Simetris (SMP: Common vs Per-Core Queues)]]
  - [[#1.2 Prosesor Multi-Core dan Fenomena Memory Stall Cycle|1.2 Prosesor Multi-Core dan Fenomena Memory Stall Cycle]]
  - [[#1.3 Multithreading Perangkat Keras (Hyper-Threading / CMT)|1.3 Multithreading Perangkat Keras (Hyper-Threading / CMT)]]
  - [[#1.4 Keseimbangan Beban: Push vs Pull Migration|1.4 Keseimbangan Beban: Push vs Pull Migration]]
  - [[#1.5 Afinitas Prosesor (Processor Affinity: Soft vs Hard)|1.5 Afinitas Prosesor (Processor Affinity: Soft vs Hard)]]
  - [[#1.6 Penjadwalan Sadar NUMA (Non-Uniform Memory Access)|1.6 Penjadwalan Sadar NUMA (Non-Uniform Memory Access)]]
- [[#2. Penjadwalan Thread (Thread Scheduling)|2. Penjadwalan Thread (Thread Scheduling)]]
  - [[#2.1 Lingkup Persaingan Proses vs Sistem (PCS vs SCS)|2.1 Lingkup Persaingan Proses vs Sistem (PCS vs SCS)]]
  - [[#2.2 Antarmuka Penjadwalan POSIX Pthreads API|2.2 Antarmuka Penjadwalan POSIX Pthreads API]]
- [[#3. Penjadwalan Proses pada Sistem Real-Time (Real-Time CPU Scheduling)|3. Penjadwalan Proses pada Sistem Real-Time (Real-Time CPU Scheduling)]]
  - [[#3.1 Sistem Waktu Nyata Lunak vs Keras (Soft vs Hard Real-Time)|3.1 Sistem Waktu Nyata Lunak vs Keras (Soft vs Hard Real-Time)]]
  - [[#3.2 Latensi Peristiwa: Interrupt Latency dan Dispatch Latency Conflict Phase|3.2 Latensi Peristiwa: Interrupt Latency dan Dispatch Latency Conflict Phase]]
  - [[#3.3 Model Waktu Tugas Periodik|3.3 Model Waktu Tugas Periodik]]
  - [[#3.4 Rate-Monotonic Scheduling (RMS)|3.4 Rate-Monotonic Scheduling (RMS)]]
  - [[#3.5 Earliest-Deadline-First Scheduling (EDF)|3.5 Earliest-Deadline-First Scheduling (EDF)]]
  - [[#3.6 Penjadwalan Berbagi Proporsional (Proportional Share)|3.6 Penjadwalan Berbagi Proporsional (Proportional Share)]]
  - [[#3.7 Standar Penjadwalan Waktu Nyata POSIX.1b|3.7 Standar Penjadwalan Waktu Nyata POSIX.1b]]
- [[#4. Contoh Penerapan pada Beberapa Sistem Operasi & Evaluasi Lanjutan|4. Contoh Penerapan pada Beberapa Sistem Operasi & Evaluasi Lanjutan]]
  - [[#4.1 Penjadwalan Linux: Dari O(1) ke Completely Fair Scheduler (CFS)|4.1 Penjadwalan Linux: Dari O(1) ke Completely Fair Scheduler (CFS)]]
  - [[#4.2 Penjadwalan Microsoft Windows (32 Tingkat Prioritas & UMS)|4.2 Penjadwalan Microsoft Windows (32 Tingkat Prioritas & UMS)]]
  - [[#4.3 Penjadwalan Oracle Solaris (Tabel Dispatch & 6 Kelas Prioritas)|4.3 Penjadwalan Oracle Solaris (Tabel Dispatch & 6 Kelas Prioritas)]]
  - [[#4.4 Metodologi Evaluasi Lanjutan: Teori Antrean & Simulasi Trace Tapes|4.4 Metodologi Evaluasi Lanjutan: Teori Antrean & Simulasi Trace Tapes]]
- [[#5. Rangkuman Bab 6|5. Rangkuman Bab 6]]
  - [[#Matriks Komparasi Pendekatan Penjadwalan Lanjutan & Kernel OS|Matriks Komparasi Pendekatan Penjadwalan Lanjutan & Kernel OS]]
- [[#6. Peta Konsep|6. Peta Konsep]]
- [[#7. Catatan Terkait & Jejaring Pengetahuan|7. Catatan Terkait & Jejaring Pengetahuan]]

---

## 1. Penjadwalan Proses pada Multiple-Processor (Multi-Processor Scheduling)

### 1.1 Multiprocessing Simetris (SMP: Common vs Per-Core Queues)

Pada sistem *Symmetric Multiprocessing* (SMP), setiap prosesor mengelola keputusannya sendiri (*self-scheduling*). Penjadwalan SMP dapat diorganisasi menggunakan dua pendekatan antrean:

![[so-bab5-smp-common-vs-per-core-queues-17.png]]

> [!info] **Dekonstruksi Analitis Diagram: SMP Queue Architectures**
> - **(a) Antrean Siap Bersama (*Common Ready Queue*)**:
>   - Seluruh thread ($T_0, T_1, \dots, T_n$) berada dalam satu antrean global tunggal.
>   - Setiap inti prosesor ($\text{core}_0, \text{core}_1, \dots, \text{core}_n$) mengambil tugas dari antrean bersama ini.
>   - **Kelemahan Kritis**: Membutuhkan mekanisme penguncian (*mutex locking*) yang ketat pada antrean agar dua core tidak mengambil thread yang sama. Penguncian ini memicu leher botol persaingan (*lock contention*) saat jumlah core bertambah.
> - **(b) Antrean Terpisah per Inti (*Per-Core Run Queues*)**:
>   - Setiap inti prosesor memiliki antrean privatnya sendiri.
>   - Mengeliminasi persaingan penguncian antrean global, meningkatkan skalabilitas. Ini adalah arsitektur standar yang diterapkan pada kernel Linux dan Windows modern.

---

### 1.2 Prosesor Multi-Core dan Fenomena Memory Stall Cycle

Pada mikroprosesor modern, kecepatan pemrosesan CPU jauh melampaui kecepatan transfer bus memori utama (*memory latency gap*). Akibatnya, prosesor sering kali mengalami **Macet Memori (*Memory Stall Cycle*)**:

![[so-bab5-multicore-memory-stall-cycle-18.png]]

> [!info] **Dekonstruksi Analitis Diagram: Siklus Komputasi vs Macet Memori**
> Diagram mengilustrasikan linimasa eksekusi thread pada inti prosesor:
> - **Siklus Komputasi (*Compute Cycle - C*)**: Waktu di mana prosesor aktif mengeksekusi instruksi dari register dan cache L1.
> - **Siklus Macet Memori (*Memory Stall Cycle - M*)**: Waktu di mana prosesor berhenti bekerja dan menganggur (*stalls*) menunggu data diambil dari memori utama RAM (misalnya saat terjadi *cache miss*).
> - Siklus komputasi dan macet memori berselang-seling sepanjang waktu, menyebabkan utilisasi fisik sirkuit inti prosesor menjadi rendah.

---

### 1.3 Multithreading Perangkat Keras (Hyper-Threading / CMT)

Untuk mengatasi pemborosan siklus macet memori, arsitektur perangkat keras modern menerapkan **Chip-Multithreading (CMT)** atau yang dikenal pada prosesor Intel sebagai **Hyper-Threading**:

![[so-bab5-multithreaded-multicore-interleaving-19.png]]

> [!info] **Dekonstruksi Analitis: Interleaving Thread Perangkat Keras**
> Satu inti fisik CPU dilengkapi dengan dua atau lebih set register independen (*hardware threads*):
> - Ketika $\text{thread}_0$ mengalami macet memori ($M$), sirkuit inti fisik tidak dibiarkan menganggur; inti CPU seketika beralih mengeksekusi instruksi komputasi dari $\text{thread}_1$ ($C$).
> - Pemanfaatan sirkuit ALU prosesor menjadi maksimal karena siklus macet memori dari satu thread ditutup oleh siklus komputasi dari thread lainnya.

![[so-bab5-chip-multithreading-hyperthreading-view-20.png]]

> [!info] **Dekonstruksi Diagram: Pandangan Sistem Operasi terhadap Hyperthreading**
> - **Tingkat Perangkat Keras Fisik**: Satu chip prosesor quad-core ($\text{core}_0, \text{core}_1, \text{core}_2, \text{core}_3$) dengan masing-masing 2 hardware threads.
> - **Tingkat Sistem Operasi**: Kernel sistem operasi melihat **8 prosesor logis** (*8 Logical CPUs*: $\text{CPU}_0$ hingga $\text{CPU}_7$)** dan dapat menjadwalkan 8 software thread secara simultan.

Penjadwalan pada sistem multithreaded multicore berlangsung dalam **dua tingkatan (*Two Levels of Scheduling*)**:

![[so-bab5-two-levels-multicore-scheduling-21.png]]

> [!info] **Dekonstruksi Diagram: Dua Tingkat Penjadwalan Multicore**
> - **Tingkat 1 (*Level 1 - Software Scheduler*)**: Sistem operasi memutuskan software thread mana yang akan dialokasikan ke masing-masing prosesor logis (hardware thread).
> - **Tingkat 2 (*Level 2 - Hardware Core Dispatcher*)**: Sirkuit silikon inti fisik CPU menentukan hardware thread mana yang akan dieksekusi pada pipeline fisik pada setiap siklus clock mikroarsitektur.

---

### 1.4 Keseimbangan Beban: Push vs Pull Migration

Pada sistem SMP dengan antrean terpisah per inti (*per-core queues*), beban kerja antar-core dapat menjadi tidak seimbang. Sistem operasi menerapkan mekanisme **Keseimbangan Beban (*Load Balancing*)**:
1. **Migrasi Dorong (*Push Migration*)**:
   Tugas pemantau berkala memeriksa beban kerja pada setiap prosesor. Jika ditemukan prosesor yang kelebihan beban (*overloaded*), tugas ini secara aktif mendorong (*pushes*) beberapa task dari prosesor sibuk ke antrean prosesor yang sedang menganggur (*idle*).
2. **Migrasi Tarik (*Pull Migration*)**:
   Ketika suatu prosesor menyelesaikan seluruh tugas di antrean pribadinya dan menjadi menganggur (*idle*), prosesor tersebut secara proaktif menarik (*pulls*) task yang sedang menunggu dari antrean prosesor lain yang sibuk.

---

### 1.5 Afinitas Prosesor (Processor Affinity: Soft vs Hard)

> [!info] Definisi Afinitas Prosesor
> Ketika sebuah thread dieksekusi pada suatu prosesor, isi memori cache prosesor tersebut terisi dengan data yang baru saja diakses oleh thread tersebut. **Afinitas Prosesor (*Processor Affinity*)** adalah kecenderungan sistem operasi untuk mempertahankan eksekusi suatu thread pada prosesor yang sama guna memanfaatkan data hangat yang sudah berada di dalam cache (*cache warmth*).

- **Afinitas Lunak (*Soft Affinity*)**: Sistem operasi berusaha menjaga thread berjalan pada prosesor yang sama, namun tidak memberikan jaminan mutlak (thread dapat dipindahkan demi keseimbangan beban).
- **Afinitas Keras (*Hard Affinity*)**: Sistem operasi mengizinkan proses secara eksplisit mengunci dirinya ke sekumpulan prosesor tertentu (misalnya melalui panggilan `sched_setaffinity()` pada Linux).

**Dilema Rekayasa**: Terdapat konflik mendasar antara *Load Balancing* dan *Processor Affinity*. Memindahkan thread ke core lain menyeimbangkan beban komputasi, namun membatalkan keuntungan cache lokal dan menimbulkan penalti *cache invalidation*.

---

### 1.6 Penjadwalan Sadar NUMA (Non-Uniform Memory Access)

Pada sistem berskala besar dengan arsitektur **NUMA (*Non-Uniform Memory Access*)**, waktu pengaksesan memori tidak seragam di seluruh sistem:

![[so-bab5-numa-cpu-memory-scheduling-22.png]]

> [!info] **Dekonstruksi Analitis Diagram: NUMA and CPU Scheduling**
> - **Akses Cepat (*Fast Access*)**: Setiap CPU memiliki akses berkecepatan tinggi ke memori lokal yang terpasang langsung pada soket prosesornya.
> - **Akses Lambat (*Slow Access*)**: Mengakses memori yang terpasang pada CPU lain membutuhkan transmisi melintasi bus interkoneksi sistem (*system interconnect*), menimbulkan latensi tinggi.
> - **Penjadwalan Sadar NUMA (*NUMA-Aware Scheduling*)**: Sistem operasi modern secara cerdas menempatkan thread dan mengalokasikan ruang memorinya pada simpul NUMA (*NUMA node*) yang sama, memastikan akses memori selalu berlangsung secara lokal.

---

---

## 2. Penjadwalan Thread (Thread Scheduling)

### 2.1 Lingkup Persaingan Proses vs Sistem (PCS vs SCS)

Ketika sistem operasi mendukung konsep thread, yang dijadwalkan oleh CPU adalah **thread tingkat kernel (*kernel threads*)**, bukan proses secara utuh. Terdapat dua lingkup persaingan penjadwalan (*scheduling contention scopes*):

1. **Process-Contention Scope (PCS)**:
   - Berlaku pada model multithreading Many-to-One dan Many-to-Many.
   - Pustaka thread di ruang pengguna menjadwalkan thread pengguna untuk berjalan di atas *Lightweight Process* (LWP) yang tersedia.
   - Persaingan alokasi CPU berlangsung secara lokal **hanya di antara thread-thread yang dimiliki oleh proses yang sama**.
2. **System-Contention Scope (SCS)**:
   - Berlaku pada model One-to-One.
   - Kernel sistem operasi menjadwalkan thread kernel untuk dialokasikan ke inti CPU fisik.
   - Persaingan alokasi CPU berlangsung secara global **di antara seluruh thread yang ada di dalam sistem komputer**.

---

### 2.2 Antarmuka Penjadwalan POSIX Pthreads API

Standar POSIX Pthreads menyediakan API eksplisit untuk menentukan lingkup persaingan saat membuat thread:
- `PTHREAD_SCOPE_PROCESS`: Menjadwalkan thread menggunakan skema PCS.
- `PTHREAD_SCOPE_SYSTEM`: Menjadwalkan thread menggunakan skema SCS.

```c
#include <pthread.h>
#include <stdio.h>

int main() {
    pthread_attr_t attr;
    pthread_attr_init(&attr);
    
    /* Mengonfigurasi lingkup penjadwalan ke SCS */
    pthread_attr_setscope(&attr, PTHREAD_SCOPE_SYSTEM);
    
    /* Membuat thread dengan atribut SCS */
    pthread_create(&tid, &attr, runner, NULL);
}
```

Pada sistem operasi modern seperti **Linux dan macOS**, kernel hanya mengizinkan penggunaan **`PTHREAD_SCOPE_SYSTEM`** karena kedua OS menerapkan model multithreading One-to-One murni.

---

---

## 3. Penjadwalan Proses pada Sistem Real-Time (Real-Time CPU Scheduling)

### 3.1 Sistem Waktu Nyata Lunak vs Keras (Soft vs Hard Real-Time)

Sistem komputasi waktu nyata (*real-time systems*) menuntut ketepatan waktu eksekusi di samping kebenaran komputasi matematis:
- **Soft Real-Time Systems**: Menjamin bahwa tugas-tugas kritis mendapatkan prioritas penjadwalan tertinggi dibandingkan tugas non-kritis, namun **tidak memberikan jaminan mutlak kapan tugas tersebut akan selesai dieksekusi**.
- **Hard Real-Time Systems**: Tugas memiliki tenggat waktu (*deadline*) yang ketat. Tugas **wajib selesai dilayani sebelum tenggat waktunya habis**; kegagalan memenuhi tenggat waktu dianggap sebagai kegagalan total sistem (*catastrophic system failure*, misal pada sistem kendali rem ABS atau avionik penerbangan).

---

### 3.2 Latensi Peristiwa: Interrupt Latency dan Dispatch Latency Conflict Phase

Keberhasilan penjadwalan waktu nyata diukur melalui **Latensi Peristiwa (*Event Latency*)**:

![[so-bab5-realtime-event-latency-timeline-23.png]]

> [!info] **Dekonstruksi Diagram: Event Latency Timeline**
> - Rentang waktu dari saat peristiwa $E$ pertama kali terjadi ($t_0$) hingga sistem waktu nyata merespons peristiwa tersebut ($t_1$).
> - Latensi peristiwa tersusun atas dua komponen berurutan:
>   $$\text{Event Latency} = \text{Interrupt Latency} + \text{Dispatch Latency}$$

#### 1. Latensi Interupsi (*Interrupt Latency*)

![[so-bab5-interrupt-latency-components-24.png]]

> [!info] **Dekonstruksi Analitis: Komponen Interrupt Latency**
> Waktu dari kedatangan sinyal interupsi hingga dimulainya eksekusi Rutin Layanan Interupsi (*Interrupt Service Routine - ISR*):
> 1. CPU menyelesaikan instruksi mesin yang sedang berjalan.
> 2. Menentukan jenis interupsi yang terjadi (*determine interrupt type*).
> 3. Menyimpan konteks status proses aktif saat ini (*context switch*).
> 4. Melompat ke alamat awal kode ISR.

#### 2. Latensi Pengiriman (*Dispatch Latency*) dan Fase Konflik

![[so-bab5-dispatch-latency-conflict-phase-25.png]]

> [!info] **Dekonstruksi Analitis: Fase Konflik pada Dispatch Latency**
> Waktu yang dibutuhkan penjadwal untuk menghentikan proses aktif dan mengalihkan CPU ke proses waktu nyata. Terbagi menjadi dua fase:
> 1. **Fase Konflik (*Conflict Phase*)**:
>    - Melakukan preemption terhadap proses apa pun yang sedang berjalan di kernel mode.
>    - Memaksa proses berprioritas rendah melepaskan sumber daya terkunci yang dibutuhkan oleh proses berprioritas tinggi (*resource preemption*).
> 2. **Fase Pengiriman (*Dispatch Phase*)**: Dispatcher menjadwalkan proses waktu nyata ke CPU.

---

### 3.3 Model Waktu Tugas Periodik

Tugas-tugas waktu nyata umumnya memiliki karakteristik periodik yang membutuhkan CPU pada interval waktu konstan:

![[so-bab5-periodic-task-timing-model-26.png]]

> [!info] **Dekonstruksi Analitis Diagram: Model Waktu Tugas Periodik**
> Setiap tugas periodik didefinisikan oleh tiga parameter:
> - **Waktu Pemrosesan ($t$)**: Durasi semburan CPU yang dibutuhkan untuk menyelesaikan tugas.
> - **Tenggat Waktu ($d$)**: Waktu relatif di mana tugas harus selesai dilayani.
> - **Periode ($p$)**: Selang interval waktu pengulangan tugas.
> 
> Hubungan matematis:
> $$0 \le t \le d \le p$$
> Laju kedatangan tugas periodik (*Rate*):
> $$\text{Rate} = \frac{1}{p}$$

---

### 3.4 Rate-Monotonic Scheduling (RMS)

> [!important] Prinsip Rate-Monotonic Scheduling
> **Rate-Monotonic Scheduling (RMS)** menetapkan prioritas statis berdasarkan **kebalikan dari periodenya (*inverse of its period*)**:
> - **Periode lebih pendek $\to$ Prioritas lebih tinggi**.
> - **Periode lebih panjang $\to$ Prioritas lebih rendah**.
> Teori ini mengasumsikan bahwa waktu pemrosesan $t$ konstan pada setiap periode dan tenggat waktu sama dengan periodenya ($d = p$).

#### Contoh Keberhasilan RMS:
Dua proses:
- $P_1$: Periode $p_1 = 50$, Waktu pemrosesan $t_1 = 20$.
- $P_2$: Periode $p_2 = 100$, Waktu pemrosesan $t_2 = 35$.
Karena $p_1 < p_2$, maka $P_1$ memiliki prioritas lebih tinggi daripada $P_2$.

![[so-bab5-rate-monotonic-scheduling-gantt-chart-27.png]]

> [!info] **Dekonstruksi Analitis: Keberhasilan Penjadwalan RMS**
> - Pada $t = 0$, $P_1$ berjalan hingga selesai di $t = 20$.
> - $P_2$ mulai berjalan dari $t = 20$ hingga $t = 50$ (berhasil mengeksekusi $30$ unit waktu).
> - Pada $t = 50$, periode kedua $P_1$ dimulai. Karena prioritas $P_1 > P_2$, $P_2$ di-preempt dan $P_1$ berjalan dari $t = 50$ hingga $t = 70$.
> - Pada $t = 70$, $P_2$ melanjutkan sisa $5$ unit waktunya hingga selesai di $t = 75$ (jauh sebelum tenggat waktunya di $t = 100$). Kedua proses berhasil memenuhi seluruh deadline.

#### Contoh Kegagalan Tenggat Waktu pada RMS:
Jika $P_1$ ($p_1 = 50, t_1 = 25$) dan $P_2$ ($p_2 = 80, t_2 = 35$):
Utilisasi total CPU: $\frac{25}{50} + \frac{35}{80} = 0.50 + 0.4375 = 93.75\%$.

![[so-bab5-rate-monotonic-missed-deadline-28.png]]

> [!warning] **Dekonstruksi Analitis: Kegagalan Tenggat Waktu RMS**
> Pada waktu $t = 80$, proses $P_2$ baru menyelesaikan $30$ unit waktu (masih kurang $5$ unit waktu), sehingga **$P_2$ melewatkan tenggat waktunya (*missed deadline*)**.
> Hal ini terjadi karena utilisasi $93.75\%$ melampaui batas teoretis maksimum Liu dan Layland untuk 2 proses:
> $$U \le 2(2^{1/2} - 1) \approx 82.8\%$$

---

### 3.5 Earliest-Deadline-First Scheduling (EDF)

> [!important] Prinsip Earliest-Deadline-First (EDF)
> **Earliest-Deadline-First (EDF)** menetapkan prioritas secara dinamis berdasarkan kedekatan tenggat waktu:
> - **Tenggat waktu paling dekat (*earlier deadline*) $\to$ Prioritas tertinggi**.
> - **Tenggat waktu lebih jauh (*later deadline*) $\to$ Prioritas lebih rendah**.

Berbeda dengan RMS, EDF **tidak mewajibkan tugas bersifat periodik murni** dan mampu mencapai **utilisasi CPU teoretis hingga $100\%$** tanpa melewatkan tenggat waktu.

![[so-bab5-earliest-deadline-first-edf-gantt-29.png]]

> [!info] **Dekonstruksi Bagan Gantt EDF**
> Pada proses yang sama di mana RMS gagal ($P_1: p=50, t=25$; $P_2: p=80, t=35$), algoritma EDF berhasil memenuhi seluruh tenggat waktu karena prioritas dihitung ulang secara dinamis saat tugas baru tiba, mencegah preemption yang tidak perlu.

---

### 3.6 Penjadwalan Berbagi Proporsional (Proportional Share)

Penjadwal **Proportional Share** mengalokasikan total $T$ lembar saham (*shares*) ke seluruh aplikasi di sistem. Jika sebuah aplikasi menerima alokasi $N$ lembar saham (di mana $N < T$), maka sistem menjamin bahwa aplikasi tersebut akan menerima fraksi waktu CPU sebesar:
$$\text{Alokasi Waktu CPU} = \frac{N}{T}$$

Jika suatu proses baru meminta alokasi saham tetapi sisa saham yang tersedia di sistem tidak mencukupi, sistem operasi menolak permintaan masuk proses tersebut (*admission control*).

---

### 3.7 Standar Penjadwalan Waktu Nyata POSIX.1b

Standar IEEE POSIX.1b mendefinisikan dua kelas penjadwalan waktu nyata:
1. **`SCHED_FIFO`**: Thread waktu nyata dijadwalkan secara FCFS tanpa batas kuantum waktu (*no time-slicing*). Thread berjalan hingga selesai atau diblokir.
2. **`SCHED_RR`**: Sama seperti `SCHED_FIFO`, namun menerapkan kuantum waktu (*time-slicing*) untuk thread yang memiliki tingkat prioritas setara.
3. **`SCHED_OTHER`**: Kebijakan default untuk thread non-real-time biasa.

Fungsi manipulasi kebijakan:
```c
pthread_attr_setschedpolicy(&attr, SCHED_FIFO);
pthread_attr_getschedpolicy(&attr, &policy);
```

---

---

## 4. Contoh Penerapan pada Beberapa Sistem Operasi & Evaluasi Lanjutan

### 4.1 Penjadwalan Linux: Dari O(1) ke Completely Fair Scheduler (CFS)

Evolusi algoritma penjadwal pada kernel Linux mencerminkan pencarian efisiensi komputasi:
- **Kernel Linux Versi $\le 2.4$**: Menggunakan variasi algoritma UNIX klasik dengan kompleksitas waktu $O(N)$ yang lambat pada jumlah proses besar.
- **Kernel Linux Versi $2.5$**: Memperkenalkan algoritma dengan kompleksitas konstan **$O(1)$**. Menggunakan struktur data *runqueue* per-CPU dengan dua larik prioritas (*active array* dan *expired array*). Namun, penjadwal ini menghasilkan responsivitas yang buruk bagi aplikasi interaktif.
- **Kernel Linux Versi $2.6.23+$ ke Atas**: Mengadopsi **Completely Fair Scheduler (CFS)**.

#### Prinsip Kerja Completely Fair Scheduler (CFS)
CFS tidak menggunakan kuantum waktu tetap berbasis milidetik kaku. Alih-alih demikian, CFS mengalokasikan waktu CPU berdasarkan **proporsi waktu CPU relatif** terhadap beban sistem:
1. **Target Latency**: Interval waktu di mana setiap proses yang dapat berjalan harus mendapatkan giliran CPU setidaknya satu kali.
2. **Nilai Nice (`nice`)**: Menentukan bobot prioritas proses, bernilai dari $-20$ (prioritas tertinggi) hingga $+19$ (prioritas terendah). Nilai default adalah $0$.
3. **Virtual Run Time (`vruntime`)**:
   CFS mencatat akumulasi waktu eksekusi virtual setiap proses di dalam variabel `vruntime`:
   $$\text{vruntime} \propto \frac{\text{Waktu Eksekusi Aktual}}{\text{Bobot Prioritas}}$$
   Proses berprioritas rendah mengalami peningkatan `vruntime` lebih cepat daripada proses berprioritas tinggi untuk durasi eksekusi fisik yang sama.
4. **Keputusan Penjadwalan**: Penjadwal selalu memilih proses dengan **nilai `vruntime` terkecil**.

![[so-bab5-linux-cfs-red-black-tree-vruntime-30.png]]

> [!info] **Dekonstruksi Analitis Diagram: Struktur Red-Black Tree pada Linux CFS**
> - Seluruh tugas yang siap berjalan (*runnable tasks*) diorganisasi ke dalam struktur data **Pohon Merah-Hitam (*Red-Black Tree*)**—pohon pencarian biner seimbang mandiri (*self-balancing binary search tree*).
> - Nilai kunci indeks pohon adalah **`vruntime`**.
> - Tugas dengan `vruntime` terkecil berada pada **simpul paling kiri pohon (*leftmost node*)**, yaitu $T_7$ pada diagram.
> - Kernel Linux meng-cache pointer ke simpul paling kiri di dalam variabel **`rb_leftmost`**, sehingga pemilihan tugas berikutnya berbiaya **$O(1)$ konstan**.
> - Penambahan atau penghapusan tugas ke pohon merah-hitam berbiaya **$O(\log N)$**.

![[so-bab5-linux-priority-scheme-realtime-normal-31.png]]

> [!info] **Dekonstruksi Skema Prioritas Global Linux**
> - **Prioritas $0 - 99$**: Didedikasikan untuk tugas waktu nyata (*Real-Time tasks*) yang mematuhi POSIX.1b.
> - **Prioritas $100 - 139$**: Didedikasikan untuk tugas normal (*Normal time-sharing tasks*). Nilai `nice = -20` dipetakan ke prioritas $100$, sedangkan `nice = +19` dipetakan ke prioritas $139$.

![[so-bab5-linux-scheduling-domains-numa-32.png]]

> [!info] **Dekonstruksi Diagram: Linux Scheduling Domains**
> Pada arsitektur NUMA multi-core, Linux mengelompokkan inti CPU ke dalam **Domain Penjadwalan (*Scheduling Domains*)** berdasarkan kedekatan memori cache bersama (misal Core 0 dan Core 1 berbagi L2 cache di Domain 0; seluruh core berbagi L3 cache di simpul NUMA). Penyeimbangan beban dioptimalkan di dalam domain yang sama guna mencegah migrasi thread melintasi batas domain cache.

---

### 4.2 Penjadwalan Microsoft Windows (32 Tingkat Prioritas & UMS)

Sistem operasi Microsoft Windows menerapkan penjadwalan preemptive berbasis prioritas bertingkat 32 level:

![[so-bab5-windows-priority-matrix-table-33.png]]

> [!important] **Dekonstruksi Matriks Prioritas Windows**
> - **Kelas Real-Time (Level $16 - 31$)**: Prioritas bersifat tetap (*fixed priority*).
> - **Kelas Variabel (Level $1 - 15$)**: Prioritas dapat disesuaikan secara dinamis oleh kernel.
> - **Level $0$**: Thread pembersihan memori (*Zero-Page Thread*).
> - Pemetaan Kelas Prioritas Proses Win32 terhadap Prioritas Relatif Thread:
>   - Proses dengan kelas `NORMAL_PRIORITY_CLASS` dan thread `NORMAL` menghasilkan prioritas numerik **$8$**.
>   - Nilai prioritas terendah adalah `IDLE` ($1$), dan nilai prioritas variabel tertinggi adalah `TIME_CRITICAL` ($15$).
> - **Peningkatan Prioritas Dinamis (*Priority Boost*)**:
>   - Windows memberikan peningkatan prioritas $3\times$ lipat untuk jendela aplikasi yang sedang aktif di latar depan (*foreground window*).
>   - Thread yang bangun dari operasi I/O (seperti keyboard atau mouse) menerima boost prioritas sementara agar antarmuka segera merespons pengguna.
> - **User-Mode Scheduling (UMS)**: Diperkenalkan pada Windows 7, memungkinkan aplikasi membuat dan mengelola thread secara independen di ruang pengguna menggunakan framework seperti *C++ Concurrent Runtime (ConcRT)*.

---

### 4.3 Penjadwalan Oracle Solaris (Tabel Dispatch & 6 Kelas Prioritas)

Sistem operasi Oracle Solaris menggunakan skema penjadwalan berbasis prioritas global 170 tingkat:

![[so-bab5-solaris-priority-classes-hierarchy-35.png]]

> [!info] **Dekonstruksi Hierarki Kelas Prioritas Solaris**
> 1. **Prioritas $160 - 169$ (Tertinggi)**: *Interrupt threads* (penanganan interupsi perangkat keras berprioritas mutlak).
> 2. **Prioritas $100 - 159$**: *Real-time (RT) threads*.
> 3. **Prioritas $60 - 99$**: *System (SYS) threads* (kernel daemons).
> 4. **Prioritas $0 - 59$ (Terendah)**: *Fair Share (FSS)*, *Fixed Priority (FX)*, *Time-Sharing (TS)*, dan *Interactive (IA)*.

Pengaturan penjadwalan kelas *Time-Sharing* dikendalikan oleh tabel konfigurasi yang dapat dimuat dinamis (*Solaris Dispatch Table*):

![[so-bab5-solaris-dispatch-table-34.png]]

> [!info] **Dekonstruksi Analitis: Solaris Dispatch Table**
> - **Kolom `priority` ($0 - 59$)**: Tingkat prioritas global thread.
> - **Kolom `time quantum`**: Alokasi kuantum waktu CPU. Terlihat hubungan terbalik: **prioritas rendah (0) mendapat kuantum waktu sangat panjang ($200\text{ ms}$)**, sedangkan **prioritas tinggi (59) mendapat kuantum waktu sangat pendek ($20\text{ ms}$)**.
> - **Kolom `time quantum expired`**: Menunjukkan prioritas baru jika thread menghabiskan seluruh kuantumnya tanpa I/O (diturunkan ke prioritas lebih rendah).
> - **Kolom `return from sleep`**: Menunjukkan prioritas baru jika thread bangun dari penantian I/O (dinaikkan ke prioritas tinggi, misal prioritas 50-59).

---

### 4.4 Metodologi Evaluasi Lanjutan: Teori Antrean & Simulasi Trace Tapes

#### 4.4.1 Model Teori Antrean dan Rumus Little (Little's Formula)

Pada sistem komputasi nyata, waktu kedatangan proses dan durasi semburan tidak dapat ditentukan secara statis; mereka dimodelkan secara probabilistik menggunakan distribusi matematis (seperti distribusi Poisson atau distribusi eksponensial).

Sistem komputer dimodelkan sebagai jaringan peladen (*network of servers*), masing-masing dengan antrean proses yang menunggu.

> [!important] Rumus Little (Little's Law)
> Pada kondisi mapan (*steady state*), di mana jumlah proses yang masuk ke antrean sama dengan jumlah proses yang keluar dari antrean, berlaku hubungan fundamental:
> $$n = \lambda \times W$$
> 
> **Definisi Variabel:**
> - $n$: Panjang rata-rata antrean (*average queue length*).
> - $\lambda$: Tingkat kedatangan rata-rata proses baru ke dalam antrean (*average arrival rate*).
> - $W$: Waktu tunggu rata-rata yang dihabiskan proses di dalam antrean (*average waiting time in queue*).

**Sifat Universal:**
Rumus Little berlaku mutlak untuk **algoritma penjadwalan apa pun** dan **distribusi kedatangan probabilistik apa pun**.
- *Contoh Perhitungan*: Jika rata-rata $7\text{ proses}$ tiba per detik ($\lambda = 7$) dan rata-rata terdapat $14\text{ proses}$ yang mengantre di dalam ready queue ($n = 14$):
  $$W = \frac{n}{\lambda} = \frac{14}{7} = 2\text{ detik}$$
  Maka rata-rata waktu tunggu setiap proses adalah $2\text{ detik}$.

---

#### 4.4.2 Simulasi Berbasis Rekaman Jejak (Trace Tapes)

Untuk mengatasi keterbatasan model matematika teoretis, perancang sistem menggunakan **Simulasi Komputer (*Simulations*)**:

![[so-bab5-simulation-cpu-schedulers-trace-tape-37.png]]

> [!info] **Dekonstruksi Diagram: Evaluasi Simulasi Menggunakan Trace Tapes**
> 1. Sistem mencatat urutan peristiwa eksekusi nyata dari sistem produksi aktual ke dalam berkas rekaman jejak (**Trace Tape**). Berkas ini memuat urutan tepat dari instruksi CPU burst dan I/O burst nyata.
> 2. Berkas rekaman jejak yang identik diumpankan sebagai masukan ke tiga modul simulasi independen: simulator FCFS, simulator SJF, dan simulator Round Robin ($q = 14$).
> 3. Masing-masing simulator menghitung metrik performa statistik (utilisasi CPU, throughput, waktu tunggu).
> 4. Hasil statistik dibandingkan untuk menentukan algoritma yang paling unggul terhadap profil beban kerja sistem nyata tersebut.

---

#### 4.4.3 Implementasi Nyata pada Kernel Sistem Operasi

Meskipun simulasi memberikan akurasi tinggi, metode evaluasi paling mutakhir dan akurat adalah **mengimplementasikan algoritma secara langsung ke dalam kernel sistem operasi** dan mengujinya pada lingkungan produksi nyata.
- **Kelebihan**: Akurasi performa $100\%$ riil.
- **Kelemahan**: Biaya rekayasa sangat tinggi dan risiko instabilitas sistem (*high cost, high risk*). Sistem operasi modern mengatasinya dengan menyediakan antarmuka konfigurasi modular dan API yang memungkinkan administrator sistem menyesuaikan parameter prioritas dan kelas penjadwal saat runtime.

---

---

## 5. Rangkuman Bab 6

1. **Symmetric Multiprocessing (SMP)**: Sistem SMP modern mengadopsi struktur antrean privat per-inti (*per-core ready queue*) demi melokalisasi cache CPU dan meminimalkan perebutan kunci (*lock contention*).
2. **Memory Stall & Chip Multithreading**: Jeda komputasi akibat penundaan akses memori (*memory stall*) diatasi oleh multithreading perangkat keras (*Hardware Threads / Hyper-Threading*), di mana satu inti fisik mengeksekusi thread komputasi saat thread lain menunggu data memori.
3. **Penjadwalan Dua Tingkat**: Pada arsitektur multithreaded multicore, OS menjadwalkan software thread ke prosesor logis (Tingkat 1), sedangkan sirkuit silikon mikroprosesor memilih instruksi hardware thread pada pipeline (Tingkat 2).
4. **Afinitas Prosesor & NUMA**: Penjadwal sadar NUMA memastikan thread dialokasikan pada inti yang terhubung langsung dengan simpul memori lokal guna mencegah latensi tinggi akibat melintasi bus interkoneksi sistem.
5. **Penjadwalan Thread POSIX**: Membedakan antara *Process-Contention Scope* (PCS) pada pustaka user thread dan *System-Contention Scope* (SCS) pada model 1:1 kernel thread.
6. **Sistem Real-Time (RMS & EDF)**: Rate-Monotonic menetapkan prioritas statis berbanding terbalik dengan periode, dibatasi oleh ambang Liu & Layland ($69{,}3\%$). Earliest-Deadline-First menetapkan prioritas dinamis berdasarkan kedekatan deadline, mampu mencapai utilisasi teoritis $100\%$.
7. **Penerapan Kernel Modern**:
   - **Linux CFS**: Menjamin keadilan eksekusi berbasis $vruntime$ dan pohon seimbang Red-Black Tree ($O(\log n)$).
   - **Windows**: Mengelola matriks 32 prioritas berjenjang dengan mekanisme *priority boost* adaptif.
   - **Solaris**: Mengatur penalti dan promosi prioritas proses melalui *dispatch table* multi-kelas.
8. **Metodologi Evaluasi Lanjutan**: Teori antrean memanfaatkan Hukum Little ($n = \lambda \times W$) untuk estimasi analitis, sedangkan simulasi berbasis *trace tapes* memberikan akurasi tinggi menggunakan rekaman pola kedatangan sistem produksi riil.

### Matriks Komparasi Pendekatan Penjadwalan Lanjutan & Kernel OS

| Domain Penjadwalan | Paradigma / Algoritma | Mekanisme Inti | Skalabilitas & Efisiensi | Karakteristik Utama |
| :--- | :--- | :--- | :---: | :--- |
| **Multi-Processor** | Per-Core Queue + Load Balancing | Antrean privat, *push/pull migration*, *soft/hard affinity* | Sangat Tinggi ($O(1)$) | Menjaga kehangatan cache L1/L2, meminimalkan lock contention |
| **Topologi NUMA** | NUMA-Aware Scheduling | Mengikat thread ke prosesor dekat bank RAM lokal | Skalabilitas Memori Prima | Mencegah penalti latensi bus interkoneksi antar-node |
| **Real-Time Statis** | Rate-Monotonic (RMS) | Prioritas statis $\propto 1/p$, batas utilisasi $\approx 69{,}3\%$ | Deterministik Tinggi | Sederhana, aman jika utilisasi $\le 69{,}3\%$, preemption statis |
| **Real-Time Dinamis**| Earliest-Deadline-First (EDF) | Prioritas dinamis $\propto 1/(d - t)$, utilisasi hingga $100\%$ | Efisiensi Maksimal ($100\%$) | Tidak ada deadline miss selama $U \le 1$, overhead kalkulasi |
| **Linux Kernel** | Completely Fair Scheduler (CFS) | Pohon Red-Black Tree, penyeimbangan nilai $vruntime$ | Skalabilitas $O(\log n)$ | Sangat adil, memprioritaskan proses I/O-bound secara alamiah |
| **Windows Kernel** | 32-Level Preemptive Priority | Matriks prioritas, *quantum replenishment*, *priority boost* | Sangat Cepat ($O(1)$ bitmap) | Responsif untuk thread GUI/interaktif, *dynamic boosting* |
| **Solaris Kernel** | Multi-Class Dispatch Table | Tabel parameter statis, pergeseran prioritas *tqexp* & *slpret*| Terstruktur Rapi | Pemisahan tegas kelas Time-Sharing, Real-Time, dan Fair-Share |

---

## 6. Peta Konsep

```mermaid
mindmap
  root((Penjadwalan Lanjutan))
    Sistem Multiple Processor
      Antrean Bersama vs Privat
      Multicore Memory Stall
      Chip Multithreading Dua Tingkat
      Penyeimbangan Beban Migrasi
      Afinitas Memori NUMA
    Penjadwalan Thread Kernel
      Lingkup Kontensi Proses PCS
      Lingkup Kontensi Sistem SCS
      Standar POSIX Pthread API
    Sistem Waktu Nyata
      Latensi Interupsi Dispat Konflik
      Model Tugas Periodik
      Rate Monotonic Bound Liu
      Earliest Deadline First Dinamis
      Alokasi Proporsional Tiket
    Implementasi Kernel Evaluasi
      Linux CFS Virtual Runtime
      Windows Prioritas Tiga Puluh
      Solaris Tabel Dispat Kelas
      Teori Antrean Hukum Little
      Simulasi Pita Rekaman Jejak
```

> [!tip] **Cara Membaca Peta Konsep**
> Peta konsep di atas mengorganisasikan **Bab 6: Manajemen Proses - Penjadwalan Proses** ke dalam empat kuadran utama: (1) **Sistem Multiple Processor** (arsitektur SMP, Hyper-Threading, NUMA, dan penyeimbangan beban), (2) **Penjadwalan Thread Kernel** (lingkup PCS vs SCS dan API Pthreads), (3) **Sistem Waktu Nyata** (latensi deterministik, RMS, EDF, dan alokasi proporsional), serta (4) **Implementasi Kernel Evaluasi** (arsitektur penjadwal Linux CFS, Windows, Solaris, teori antrean, dan simulasi trace tape).

---

## 7. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]

---

# **📚 Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock (Process Synchronization & Deadlocks)**

> [!abstract] Ringkasan Eksekutif Bab 7
> Eksekusi konkuren pada sistem operasi multiprogramming dan multicore membuka potensi terjadinya **kondisi balapan (*Race Condition*)**, di mana inkonsistensi data muncul akibat manipulasi memori bersama secara serempak. Modul terpadu Bab 7 ini menyintesiskan pilar-pilar fundamental sinkronisasi proses: pemecahan masalah **Bagian Kritis (*Critical-Section Problem*)**, eksplorasi instrumen konkurensi dari tingkat instruksi perangkat keras atomik (*Test-and-Set*, *Compare-and-Swap*, *Memory Barriers*) hingga abstraksi perangkat lunak (*Mutex Locks*, *Semaphores*, *Monitors*), analisis kasus klasik (*Bounded-Buffer*, *Readers-Writers*, *Dining-Philosophers*), serta penyelidikan komprehensif fenomena kebuntuan sistem (**Deadlock**) beserta empat metodologi penanganannya: pencegahan (*prevention*), penghindaran (*avoidance via Banker's algorithm*), pendeteksian (*detection*), dan pemulihan (*recovery*).

---

## **📑 Daftar Isi**

- [[#1. Masalah Critical Section & Konsep Konkurensi|1. Masalah Critical Section & Konsep Konkurensi]]
  - [[#1.1 Latar Belakang Konkurensi dan Kondisi Balapan (Race Condition)|1.1 Latar Belakang Konkurensi dan Kondisi Balapan (Race Condition)]]
  - [[#1.2 Definisi Masalah Bagian Kritis (The Critical-Section Problem)|1.2 Definisi Masalah Bagian Kritis (The Critical-Section Problem)]]
  - [[#1.3 Tiga Kriteria Mutlak Solusi Critical Section|1.3 Tiga Kriteria Mutlak Solusi Critical Section]]
  - [[#1.4 Solusi Perangkat Lunak 1: Alternating Turn dan Kelemahannya|1.4 Solusi Perangkat Lunak 1: Alternating Turn dan Kelemahannya]]
  - [[#1.5 Solusi Peterson (Peterson's Solution)|1.5 Solusi Peterson (Peterson's Solution)]]
  - [[#1.6 Kegagalan Solusi Peterson pada Arsitektur Modern & Memory Barriers|1.6 Kegagalan Solusi Peterson pada Arsitektur Modern & Memory Barriers]]
- [[#2. Mekanisme Konkurensi: Alat Sinkronisasi Perangkat Keras dan Perangkat Lunak|2. Mekanisme Konkurensi: Alat Sinkronisasi Perangkat Keras dan Perangkat Lunak]]
  - [[#2.1 Dukungan Perangkat Keras: Instruksi Atomik Hardware|2.1 Dukungan Perangkat Keras: Instruksi Atomik Hardware]]
  - [[#2.2 Variabel Atomik (Atomic Variables)|2.2 Variabel Atomik (Atomic Variables)]]
  - [[#2.3 Kunci Mutex (Mutex Locks & Spinlocks)|2.3 Kunci Mutex (Mutex Locks & Spinlocks)]]
  - [[#2.4 Semafor (Semaphores)|2.4 Semafor (Semaphores)]]
  - [[#2.5 Monitor dan Variabel Kondisi (Condition Variables)|2.5 Monitor dan Variabel Kondisi (Condition Variables)]]
  - [[#2.6 Masalah Liveness: Deadlock, Starvation, dan Priority Inversion|2.6 Masalah Liveness: Deadlock, Starvation, dan Priority Inversion]]
  - [[#2.7 Pendekatan Sinkronisasi Alternatif Kontemporer|2.7 Pendekatan Sinkronisasi Alternatif Kontemporer]]
- [[#3. Contoh Kasus Sinkronisasi Klasik & Sinkronisasi Sistem Operasi Nyata|3. Contoh Kasus Sinkronisasi Klasik & Sinkronisasi Sistem Operasi Nyata]]
  - [[#3.1 Masalah Penyangga Terbatas (Bounded-Buffer / Producer-Consumer Problem)|3.1 Masalah Penyangga Terbatas (Bounded-Buffer / Producer-Consumer Problem)]]
  - [[#3.2 Masalah Pembaca-Penulis (Readers-Writers Problem)|3.2 Masalah Pembaca-Penulis (Readers-Writers Problem)]]
  - [[#3.3 Masalah Filsuf Makan (Dining-Philosophers Problem)|3.3 Masalah Filsuf Makan (Dining-Philosophers Problem)]]
  - [[#3.4 Sinkronisasi Kernel Microsoft Windows|3.4 Sinkronisasi Kernel Microsoft Windows]]
  - [[#3.5 Sinkronisasi Kernel Linux|3.5 Sinkronisasi Kernel Linux]]
  - [[#3.6 Standar Sinkronisasi POSIX Threads (Pthreads)|3.6 Standar Sinkronisasi POSIX Threads (Pthreads)]]
  - [[#3.7 Sinkronisasi Bahasa Pemrograman Java|3.7 Sinkronisasi Bahasa Pemrograman Java]]
- [[#4. Deadlock dan Metode Penanganannya|4. Deadlock dan Metode Penanganannya]]
  - [[#4.1 Model Sistem Sumber Daya (System Model)|4.1 Model Sistem Sumber Daya (System Model)]]
  - [[#4.2 Karakterisasi Deadlock: Empat Syarat Perlu Coffman|4.2 Karakterisasi Deadlock: Empat Syarat Perlu Coffman]]
  - [[#4.3 Graf Alokasi Sumber Daya (Resource-Allocation Graph / RAG)|4.3 Graf Alokasi Sumber Daya (Resource-Allocation Graph / RAG)]]
  - [[#4.4 Paradigma Penanganan Deadlock|4.4 Paradigma Penanganan Deadlock]]
  - [[#4.5 Pencegahan Deadlock (Deadlock Prevention)|4.5 Pencegahan Deadlock (Deadlock Prevention)]]
  - [[#4.6 Penghindaran Deadlock (Deadlock Avoidance) & Algoritma Bankir|4.6 Penghindaran Deadlock (Deadlock Avoidance) & Algoritma Bankir]]
  - [[#4.7 Pendeteksian Deadlock (Deadlock Detection)|4.7 Pendeteksian Deadlock (Deadlock Detection)]]
  - [[#4.8 Pemulihan dari Deadlock (Recovery from Deadlock)|4.8 Pemulihan dari Deadlock (Recovery from Deadlock)]]
- [[#5. Rangkuman Bab 7|5. Rangkuman Bab 7]]
  - [[#Matriks Komparasi Mekanisme Konkurensi|Matriks Komparasi Mekanisme Konkurensi]]
  - [[#Matriks Komparasi Pendekatan Penanganan Deadlock|Matriks Komparasi Pendekatan Penanganan Deadlock]]
- [[#6. Peta Konsep|6. Peta Konsep]]
- [[#7. Catatan Terkait & Jejaring Pengetahuan|7. Catatan Terkait & Jejaring Pengetahuan]]

---

## 1. Masalah Critical Section & Konsep Konkurensi

### 1.1 Latar Belakang Konkurensi dan Kondisi Balapan (Race Condition)

Dalam sistem operasi modern, berbagai proses dapat berjalan secara konkuren (*concurrent execution*). Eksekusi proses dapat diinterupsi kapan saja oleh penjadwal CPU melalui pengalihan konteks (*context switch*), menyebabkan eksekusi instruksi hanya selesai sebagian (*partially completed execution*).

> [!caution] Bahaya Akses Konkuren pada Data Bersama
> Akses konkuren terhadap data bersama (*shared data*) tanpa mekanisme koordinasi yang tertata dapat menimbulkan **inkonsistensi data (*data inconsistency*)**. Menjaga konsistensi data menuntut mekanisme ketat guna memastikan proses-proses yang saling bekerja sama (*cooperating processes*) dieksekusi secara tertib dan teratur.

Fenomena ketidakkonsistenan ini diilustrasikan secara gamblang oleh **Kondisi Balapan (*Race Condition*)**: situasi di mana beberapa proses mengakses dan memanipulasi data bersama secara bersamaan, dan hasil akhir eksekusi bergantung pada urutan waktu relatif saat akses tersebut terjadi.

Sebagai contoh konkret dalam kernel sistem operasi, perhatikan dua proses $P_0$ dan $P_1$ yang secara simultan memanggil sistem `fork()` untuk menciptakan proses anak:

![[so-bab7-race-condition-process-pid-fork-01.png]]

> [!info] **Dekonstruksi Analitis: Kondisi Balapan pada Alokasi PID Kernel**
> - **Variabel Bersama Kernel**: Variabel `next_available_pid` menyimpan nomor pengenal proses berikutnya yang masih tersedia (misal: bernilai `2615`).
> - **Kronologi Balapan Waktu**:
>   1. Proses $P_0$ mengeksekusi `pid_t child = fork();` dan meminta alokasi PID. Kernel membaca nilai `next_available_pid = 2615`.
>   2. Sebelum $P_0$ sempat memperbarui nilai `next_available_pid` menjadi `2616`, penjadwal CPU menginterupsi $P_0$ dan mengalihkan CPU ke proses $P_1$.
>   3. Proses $P_1$ juga mengeksekusi `pid_t child = fork();` dan membaca variabel yang sama yang masih bernilai `2615`.
>   4. Kedua proses akhirnya menerima nomor PID yang identik: `child = 2615`.
> - **Implikasi Arsitektur**: Terjadi pelanggaran integritas fatal di mana dua proses independen memiliki identitas proses yang sama di dalam tabel proses kernel. Diperlukan mekanisme mutual exclusion agar hanya satu proses yang dapat mengakses `next_available_pid` pada satu waktu.

---

### 1.2 Definisi Masalah Bagian Kritis (The Critical-Section Problem)

Pandang suatu sistem yang terdiri atas $n$ proses $\{P_0, P_1, \dots, P_{n-1}\}$. Setiap proses memiliki segmen kode program yang disebut **Bagian Kritis (*Critical Section / CS*)**.

> [!info] Definisi Critical Section
> **Bagian Kritis (*Critical Section*)** adalah segmen kode di mana proses mengakses, membaca, atau memodifikasi sumber daya atau data bersama—seperti memperbarui variabel bersama, menulis tabel memori kernel, atau memodifikasi berkas.

Aturan fundamental sistem konkurensi menyatakan: **Ketika satu proses sedang mengeksekusi bagian kritisnya, tidak boleh ada proses lain yang diizinkan mengeksekusi bagian kritis mereka secara simultan.**

Struktur umum siklus hidup proses dalam menangani bagian kritis diatur melalui empat segmen kode:

```mermaid
flowchart TD
    subgraph Siklus_Eksekusi_Proses ["Siklus Eksekusi Proses Pi"]
        A["Entry Section<br>Meminta izin memasuki Bagian Kritis"] --> B["Critical Section<br>Akses dan modifikasi data bersama"]
        B --> C["Exit Section<br>Melepaskan izin dan memberi sinyal"]
        C --> D["Remainder Section<br>Komputasi lokal non-kritis"]
        D --> A
    end
```

Format algoritmis proses $P_i$:
```c
while (true) {
    /* Entry section: minta izin */
    
    /* Critical section: manipulasi data bersama */
    
    /* Exit section: lepas izin */
    
    /* Remainder section: komputasi sisa */
}
```

---

### 1.3 Tiga Kriteria Mutlak Solusi Critical Section

Setiap solusi perancangan protokol *Critical-Section Problem* wajib memenuhi **tiga persyaratan mutlak**:

1. **Mutual Exclusion (Saling Pengecualian)**:
   Jika proses $P_i$ sedang mengeksekusi bagian kritisnya, maka tidak ada proses lain yang dapat mengeksekusi bagian kritis mereka.
2. **Progress (Kemajuan)**:
   Jika tidak ada proses yang sedang mengeksekusi bagian kritisnya dan terdapat beberapa proses yang ingin masuk ke bagian kritis, maka hanya proses-proses yang tidak sedang berada di bagian sisa (*remainder section*) yang dapat berpartisipasi dalam menentukan proses mana yang berhak masuk berikutnya, dan pemilihan ini **tidak boleh ditunda tanpa batas waktu (*cannot be postponed indefinitely*)**.
3. **Bounded Waiting (Penantian Terbatas)**:
   Harus ada batasan tegas (*bound*) pada berapa kali proses-proses lain diizinkan memasuki bagian kritis mereka setelah suatu proses mengajukan permohonan untuk masuk ke bagian kritis dan sebelum permohonan tersebut dikabulkan. Hal ini mencegah terjadinya kelaparan permanen (*starvation*).

> [!important] Asumsi Dasar Eksekusi
> Protokol mengasumsikan bahwa setiap proses mengeksekusi instruksinya pada kecepatan bukan nol ($\text{speed} > 0$). Namun, tidak ada asumsi apa pun yang dibuat mengenai **kecepatan relatif** dari $n$ proses tersebut.

---

### 1.4 Solusi Perangkat Lunak 1: Alternating Turn dan Kelemahannya

Upaya awal memecahkan masalah dua proses ($P_0$ dan $P_1$, di mana $j = 1 - i$) menggunakan variabel giliran bersama:
```c
int turn; /* Diinisialisasi awal bernilai i */
```

Struktur algoritma untuk proses $P_i$:
```c
while (true) {
    while (turn == j)
        ; /* Busy waiting: tunggu selama giliran milik proses j */
        
    /* Critical section */
    
    turn = j; /* Serahkan giliran ke proses j */
    
    /* Remainder section */
}
```

> [!caution] Evaluasi Kritis Solusi Alternating Turn
> - **Mutual Exclusion**: Terpenuhi, karena $P_i$ hanya dapat masuk jika $\text{turn} == i$, dan nilai `turn` tidak mungkin bernilai `0` dan `1` secara serentak.
> - **Pelanggaran Progress**: **GAGAL**. Algoritma ini memaksakan pergantian giliran secara bergantian kaku (*strict alternation*). Jika $P_0$ keluar dari CS dan menyetel $\text{turn} = 1$, lalu $P_0$ ingin segera masuk kembali ke CS sementara $P_1$ sedang lambat di *remainder section*, maka $P_0$ terblokir menunggu $P_1$. Ini melanggar kriteria *Progress*.

---

### 1.5 Solusi Peterson (Peterson's Solution)

Solusi klasik berbasis perangkat lunak murni untuk dua proses dirancang oleh Gary L. Peterson (1981). Solusi ini mengasumsikan bahwa instruksi bahasa mesin `load` dan `store` bersifat atomik (tidak dapat diinterupsi di tengah jalan).

Dua proses berbagi dua variabel memori:
```c
int turn;
boolean flag[2];
```
- `turn`: Menentukan proses mana yang berhak masuk ke *critical section*.
- `flag[i] = true`: Menandakan bahwa proses $P_i$ **siap (*ready*)** untuk memasuki *critical section*.

#### Algoritma Lengkap untuk Proses $P_i$:
```c
while (true) {
    flag[i] = true;              /* Nyatakan niat siap masuk */
    turn = j;                    /* Berikan kesempatan sopan kepada pihak lawan */
    while (flag[j] && turn == j)
        ;                        /* Sibuk menunggu (busy wait) */
        
    /* ========================================= */
    /* CRITICAL SECTION                          */
    /* ========================================= */
    
    flag[i] = false;             /* Nyatakan keluar dari critical section */
    
    /* ========================================= */
    /* REMAINDER SECTION                         */
    /* ========================================= */
}
```

> [!info] **Pembuktian Kebenaran Solusi Peterson**
> 1. **Mutual Exclusion Terjamin**: Proses $P_i$ hanya dapat memasuki CS jika $\text{flag}[j] == \text{false}$ atau $\text{turn} == i$. Jika kedua proses ingin masuk bersamaan ($\text{flag}[0] == \text{true}$ dan $\text{flag}[1] == \text{true}$), nilai `turn` hanya bisa berupa `0` atau `1` (nilai terakhir yang ditulis menimpa nilai sebelumnya). Oleh karena itu, hanya satu proses yang dapat lolos dari loop `while`.
> 2. **Progress Terpenuhi**: Proses $P_i$ hanya terhalang jika $\text{flag}[j] == \text{true}$ dan $\text{turn} == j$. Jika $P_j$ tidak ingin masuk ($\text{flag}[j] == \text{false}$), $P_i$ langsung lolos masuk.
> 3. **Bounded Waiting Terpenuhi**: $P_i$ tidak akan menunggu lebih dari satu kali giliran setelah $P_j$ keluar dari CS, karena ketika $P_j$ ingin masuk lagi, ia akan menyetel $\text{turn} = i$.

---

### 1.6 Kegagalan Solusi Peterson pada Arsitektur Modern & Memory Barriers

Meskipun elegan secara teoretis, **Solusi Peterson tidak dijamin bekerja pada arsitektur prosesor modern**.

#### Mengapa Solusi Peterson Gagal pada Perangkat Keras Modern?
Demi mendongkrak performa komputasi, prosesor modern (*superscalar, out-of-order execution*) dan pengompilasi (*optimizing compilers*) secara agresif melakukan **penataan ulang instruksi (*Instruction Reordering*)** terhadap operasi-operasi yang tidak memiliki dependensi data langsung.

Misalkan dua thread berbagi variabel `boolean flag = false;` dan `int x = 0;`:
- **Thread 1**:
  ```c
  while (!flag) ;
  print(x);
  ```
- **Thread 2**:
  ```c
  x = 100;
  flag = true;
  ```
Secara intuitif, output yang diharapkan adalah `100`. Namun, karena variabel `flag` dan `x` saling independen, perangkat keras atau kompilator dapat menukar urutan instruksi Thread 2 menjadi:
```c
flag = true;
x = 100;
```
Jika ini terjadi, Thread 1 dapat mendeteksi `flag == true` sebelum nilai `x = 100` ditulis ke memori, menghasilkan output **`0`**!

Pada Solusi Peterson, penataan ulang instruksi penulisan `turn` dan `flag` menyebabkan kedua proses dapat memasuki *critical section* secara bersamaan:

![[so-bab7-peterson-instruction-reordering-timeline-02.png]]

> [!caution] **Dekonstruksi Analitis: Pelanggaran Mutual Exclusion akibat Reordering**
> - **Kronologi Eksekusi**:
>   - Pada proses $P_0$, instruksi `turn = 1` dieksekusi lebih dulu, sedangkan penulisan `flag[0] = true` ditunda oleh pipeline CPU.
>   - Proses $P_1$ mengeksekusi `turn = 0` dan `flag[1] = true`.
>   - Karena `flag[0]` masih bernilai `false`, loop `while` pada $P_1$ seketika bernilai `false`, dan $P_1$ masuk ke CS.
>   - Sementara itu, $P_0$ akhirnya mengeksekusi `flag[0] = true`. Karena `turn` bernilai `0` (ditulis oleh $P_1$), $P_0$ mendapati $\text{turn} == 0$, sehingga loop `while` pada $P_0$ juga tembus!
> - **Akibat Fatal**: Kedua proses berada di dalam Bagian Kritis (*CS*) secara bersamaan, meruntuhkan jaminan *Mutual Exclusion*.

#### Solusi Perangkat Keras: Penghalang Memori (Memory Barrier / Fence)
Untuk memulihkan kebenaran sinkronisasi, arsitektur modern menyediakan instruksi **Memory Barrier**:

> [!info] Definisi Memory Barrier
> **Memory Barrier (*Memory Fence*)** adalah instruksi perangkat keras khusus yang memaksa seluruh modifikasi memori (*load* dan *store*) yang dideklarasikan sebelum barrier diselesaikan dan disebarkan (*propagated*) ke seluruh prosesor sebelum instruksi *load* atau *store* berikutnya diizinkan berjalan.

Dengan menyisipkan `memory_barrier()`, urutan penulisan dipaksa berjalan secara sekuensial deterministik:
- **Thread 1**:
  ```c
  while (!flag)
      memory_barrier();
  print(x);
  ```
- **Thread 2**:
  ```c
  x = 100;
  memory_barrier();
  flag = true;
  ```
Jaminan propagasi ini memastikan bahwa arsitektur yang beroperasi secara *Weakly Ordered* (modifikasi memori tidak langsung terlihat oleh CPU lain) berperilaku layaknya *Strongly Ordered* pada titik-titik sinkronisasi kritis.

---

## 2. Mekanisme Konkurensi: Alat Sinkronisasi Perangkat Keras dan Perangkat Lunak

### 2.1 Dukungan Perangkat Keras: Instruksi Atomik Hardware

Sistem komputer modern menyediakan dukungan instruksi perangkat keras khusus untuk menguji dan memodifikasi isi suatu kata memori (*word*) secara **atomik (*uninterruptibly*)**.

#### 1. Instruksi `test_and_set()`
Semantik fungsional instruksi dieksekusi secara atomik pada sirkuit silikon CPU:
```c
boolean test_and_set (boolean *target) {
    boolean rv = *target;
    *target = true;
    return rv;
}
```
Karakteristik: Mengembalikan nilai asli dari target, lalu secara bersamaan mengubah nilai target menjadi `true`.

Implementasi Mutual Exclusion dengan `test_and_set()`:
```c
/* Variabel bersama diinisialisasi false */
boolean lock = false;

do {
    while (test_and_set(&lock))
        ; /* Sibuk menunggu jika lock sudah true */
        
    /* Critical Section */
    
    lock = false; /* Buka kunci */
    
    /* Remainder Section */
} while (true);
```

#### 2. Instruksi `compare_and_swap()` (CAS)
Instruksi CAS bekerja pada nilai integer:
```c
int compare_and_swap (int *value, int expected, int new_value) {
    int temp = *value;
    if (*value == expected)
        *value = new_value;
    return temp;
}
```
Karakteristik: Mengembalikan nilai asli `value`. Pertukaran nilai ke `new_value` **hanya terjadi** jika `*value == expected`.

Implementasi Mutual Exclusion sederhana dengan CAS:
```c
int lock = 0;

while (true) {
    while (compare_and_swap(&lock, 0, 1) != 0)
        ; /* Do nothing */
        
    /* Critical Section */
    
    lock = 0;
    
    /* Remainder Section */
}
```

#### 3. Penjaminan Bounded Waiting dengan `compare_and_swap()`
Agar memenuhi ketiga syarat CS (termasuk *Bounded Waiting*), algoritma CAS diperluas menggunakan array antrean `waiting[n]`:

```c
boolean waiting[n]; /* Inisialisasi seluruhnya false */
int lock = 0;

while (true) {
    waiting[i] = true;
    int key = 1;
    while (waiting[i] && key == 1)
        key = compare_and_swap(&lock, 0, 1);
    waiting[i] = false;
    
    /* ========================================= */
    /* CRITICAL SECTION                          */
    /* ========================================= */
    
    /* Cari proses berikutnya dalam antrean cincin yang sedang menunggu */
    int j = (i + 1) % n;
    while ((j != i) && !waiting[j])
        j = (j + 1) % n;
        
    if (j == i)
        lock = 0;          /* Tidak ada yang menunggu, buka kunci global */
    else
        waiting[j] = false; /* Berikan izin langsung ke proses j */
        
    /* Remainder Section */
}
```

> [!important] Analisis Penjaminan Penantian Terbatas
> Pemindaian siklis dari indeks $i + 1$ hingga kembali ke $i$ memastikan bahwa setiap proses yang menunggu dijamin akan mendapatkan giliran masuk ke bagian kritis dalam waktu maksimal **$n - 1$ kali putaran**, menghapus potensi kelaparan (*starvation*).

---

### 2.2 Variabel Atomik (Atomic Variables)

Instruksi `compare_and_swap` sering dijadikan blok pembangun (*building blocks*) untuk tipe data abstrak yang lebih tinggi. Salah satu instrumen yang sangat populer dalam kernel adalah **Variabel Atomik (*Atomic Variables*)**.

Variabel atomik menjamin operasi penambahan, pengurangan, dan pembaruan terhadap tipe data dasar (seperti integer atau boolean) berlangsung secara atomik tanpa memerlukan penguncian mutex yang berat.

Implementasi fungsi kenaikan atomik `increment()`:
```c
void increment(atomic_int *v) {
    int temp;
    do {
        temp = *v;
    } while (temp != compare_and_swap(v, temp, temp + 1));
}
```
Jika ada thread lain yang memodifikasi `v` saat `temp` sedang dibaca, CAS akan gagal mendeteksi kesesuaian nilai dan mengulang loop `do-while` hingga berhasil secara atomik.

---

### 2.3 Kunci Mutex (Mutex Locks & Spinlocks)

Perancang sistem operasi membangun alat tingkat perangkat lunak agar pemrogram aplikasi tidak perlu berhadapan langsung dengan instruksi perakitan perangkat keras yang rumit. Instrumen paling sederhana adalah **Mutex Lock (*Mutual Exclusion Lock*)**.

Struktur operasi:
- `acquire()`: Mengunci mutex (jika kunci sedang dipegang pihak lain, pemanggil terblokir).
- `release()`: Membuka kunci mutex.

```c
while (true) {
    acquire(lock);
    
    /* Critical Section */
    
    release(lock);
    
    /* Remainder Section */
}
```

> [!info] Hakikat Kunci Putar (Spinlock)
> Implementasi dasar Mutex yang menggunakan loop sibuk pada saat menunggu (`busy waiting`) disebut sebagai **Spinlock**.
> - **Kelebihan**: Tidak memerlukan *context switch* kernel ke status tidur, sehingga sangat efisien pada sistem multiprosesor jika durasi penahanan kunci sangat singkat.
> - **Kekurangan**: Memboroskan siklus clock CPU jika kunci ditahan dalam durasi yang lama.

---

### 2.4 Semafor (Semaphores)

Diperkenalkan oleh Edsger Dijkstra, **Semafor (*Semaphore*)** $S$ adalah variabel integer yang hanya dapat diakses melalui dua operasi standar yang tidak dapat dipecah (*atomic and indivisible*):
- **`wait(S)`** (awalnya dinamakan $P$ dari bahasa Belanda *proberen*, menguji).
- **`signal(S)`** (awalnya dinamakan $V$ dari bahasa Belanda *verhogen*, menaikkan).

Definisi klasik:
```c
wait(S) {
    while (S <= 0)
        ; /* Busy wait */
    S--;
}

signal(S) {
    S++;
}
```

#### Klasifikasi Semafor
1. **Counting Semaphore**: Nilai integer berkisar pada domain tak terbatas, digunakan untuk mengontrol akses ke sekumpulan sumber daya yang memiliki sejumlah instans terbatas.
2. **Binary Semaphore**: Nilai integer hanya berkisar antara $0$ dan $1$ (identik dengan cara kerja Mutex Lock).

#### Implementasi Semafor Tanpa Busy Waiting
Untuk meniadakan pemborosan CPU akibat *busy waiting*, sistem operasi mengasosiasikan semafor dengan sebuah **antrean tunggu (*waiting queue*)**:

```c
typedef struct {
    int value;
    struct process *list; /* Senarai berkait proses yang menunggu */
} semaphore;
```

Operasi sistem kernel:
- `block()`: Menempatkan proses pemanggil ke antrean tunggu semafor dan mengalihkan status proses ke *waiting*.
- `wakeup(P)`: Menghapus proses $P$ dari antrean tunggu dan memindahkannya ke *ready queue*.

```c
void wait(semaphore *S) {
    S->value--;
    if (S->value < 0) {
        add this process to S->list;
        block();
    }
}

void signal(semaphore *S) {
    S->value++;
    if (S->value <= 0) {
        remove a process P from S->list;
        wakeup(P);
    }
}
```

> [!important] Interpretasi Nilai Negatif Semafor
> Ketika nilai $S \to \text{value}$ bernilai negatif, besaran mutlaknya $|S \to \text{value}|$ menyatakan secara presisi **jumlah proses yang saat ini sedang tertidur dan menunggu** di dalam antrean semafor tersebut.

---

### 2.5 Monitor dan Variabel Kondisi (Condition Variables)

Penggunaan semafor yang salah oleh pemrogram (misalnya lupa memanggil `signal()`, menukar urutan `signal()` mendahului `wait()`, atau `wait()` berulang) dapat melumpuhkan sistem dengan kebuntuan permanen. Untuk mengatasi kelemahan ini, dikembangkan konstruk bahasa tingkat tinggi: **Monitor**.

> [!info] Definisi Monitor
> **Monitor** adalah tipe data abstrak (*Abstract Data Type / ADT*) yang membungkus sekumpulan data bersama beserta fungsi/prosedur yang beroperasi di atasnya. Kompilator menjamin bahwa **hanya satu proses yang dapat aktif mengeksekusi kode di dalam monitor pada satu waktu (*Mutual Exclusion Terbina-Dalam*)**.

![[so-bab7-schematic-view-monitor-architecture-03.png]]

> [!info] **Dekonstruksi Analitis: Skematik Arsitektur Monitor Klasik**
> - **Komponen Utama**:
>   - **Data Bersama (*Shared Data*)**: Variabel internal yang hanya dapat diakses melalui fungsi-fungsi monitor.
>   - **Operasi / Prosedur (*Operations*)**: Prosedur publik yang dipanggil oleh proses eksternal.
>   - **Kode Inisialisasi (*Initialization Code*)**: Mengatur kondisi awal variabel internal.
> - **Antrean Masuk (*Entry Queue*)**: Proses-proses lain yang mencoba memanggil prosedur monitor saat monitor sedang sibuk diwajibkan mengantre di luar pintu masuk gerbang monitor.

#### Variabel Kondisi (Condition Variables)
Untuk memungkinkan sinkronisasi yang lebih fleksibel di mana proses harus menunggu suatu kondisi logis terpenuhi di dalam monitor, digunakan tipe **`condition`**:
```c
condition x, y;
```
Dua operasi yang didukung pada variabel kondisi:
- **`x.wait()`**: Proses pemanggil monitor ditangguhkan (*suspended*) dan ditempatkan ke dalam antrean tunggu khusus variabel $x$. Kunci monitor dilepaskan agar proses lain dapat masuk.
- **`x.signal()`**: Membangunkan tepat satu proses yang sedang menunggu pada kondisi $x$. Jika tidak ada proses yang menunggu pada $x$, operasi `signal()` tidak memiliki efek memori apa pun (berbeda drastis dengan `signal()` pada semafor).

![[so-bab7-monitor-with-condition-variables-queues-04.png]]

> [!info] **Dekonstruksi Analitis: Monitor dengan Variabel Kondisi**
> - Diagram di atas memperlihatkan keberadaan antrean terpisah untuk setiap variabel kondisi ($x$ dan $y$) di dalam monitor.
> - Proses yang memanggil `x.wait()` keluar dari ruang eksekusi aktif dan parkir di antrean kondisi $x$, memungkinkan proses berikutnya dari *Entry Queue* masuk ke dalam monitor.

#### Semantik Sinyal: Signal and Wait vs Signal and Continue
Ketika proses $P$ memanggil `x.signal()` dan proses $Q$ yang menunggu dibangunkan, ada dua proses yang berpotensi aktif di dalam monitor. Dua paradigma penyelesaian:
1. **Signal and Wait (Hoare Semantics)**: Proses $P$ yang memberi sinyal segera ditangguhkan dan menunggu hingga $Q$ keluar dari monitor atau menunggu kondisi lain.
2. **Signal and Continue (Mesa / Java / POSIX Semantics)**: Proses $P$ tetap melanjutkan eksekusinya di dalam monitor hingga selesai, sedangkan proses $Q$ menunggu hingga $P$ melepaskan monitor.

#### Penundaan Bersyarat (Conditional Wait)
Konstruk `x.wait(c)` menyertakan bilangan bulat prioritas $c$. Ketika `x.signal()` dieksekusi, proses dengan nilai prioritas $c$ terkecil (prioritas tertinggi) akan dibangunkan pertama kali.

---

### 2.6 Masalah Liveness: Deadlock, Starvation, dan Priority Inversion

Sebuah sistem sinkronisasi tidak hanya wajib menjaga integritas *safety* (tidak terjadi korupsi data), tetapi juga wajib memenuhi sifat **Liveness**:

> [!info] Definisi Liveness
> **Liveness** merujuk pada serangkaian properti yang wajib dipenuhi oleh sistem komputer guna memastikan bahwa proses-proses senantiasa membuat kemajuan eksekusi (*make progress*) sepanjang daur hidupnya.

Kegagalan liveness termanifestasi dalam tiga bentuk kritis:
1. **Deadlock**: Kondisi saling sandera di mana dua proses atau lebih menunggu tanpa batas suatu kejadian yang hanya dapat dipicu oleh proses lain di dalam kelompok tersebut.
   - Contoh sederhana dengan dua semafor $S$ dan $Q$ yang diinisialisasi $1$:
     - $P_0$: `wait(S); wait(Q); ... signal(S); signal(Q);`
     - $P_1$: `wait(Q); wait(S); ... signal(Q); signal(S);`
     - Jika $P_0$ mengeksekusi `wait(S)` dan $P_1$ mengeksekusi `wait(Q)`, maka saat $P_0$ meminta $Q$ ia terblokir menunggu $P_1$, sementara $P_1$ meminta $S$ ia terblokir menunggu $P_0$. Deadlock tercipta!
2. **Starvation (Indefinite Blocking)**: Proses dibiarkan tertahan tanpa batas waktu di dalam antrean tunggu semafor atau monitor (misalnya akibat antrean diatur berdasarkan tumpukan LIFO atau pengutamaan prioritas tanpa penuaan).
3. **Pembalikan Prioritas (Priority Inversion)**: Masalah penjadwalan di mana proses berprioritas tinggi terhalang secara tidak langsung oleh proses berprioritas menengah akibat proses berprioritas rendah sedang memegang sumber daya yang dibutuhkan proses tinggi.

#### Protokol Pewarisan Prioritas (Priority Inheritance Protocol)
Pertimbangkan skenario tiga proses: $P_1$ (prioritas tertinggi), $P_2$ (prioritas menengah), dan $P_3$ (prioritas terendah).
- $P_3$ mengunci semafor $S$.
- $P_1$ membutuhkan $S$ dan terblokir menunggu $P_3$.
- Tiba-tiba $P_2$ menjadi siap (*runnable*) dan karena prioritasnya lebih tinggi dari $P_3$, penjadwal CPU merebut CPU dari $P_3$ untuk menjalankan $P_2$.
- Akibatnya, $P_2$ (proses menengah) secara tidak langsung menunda eksekusi $P_1$ (proses tertinggi) dalam durasi yang tak dapat diprediksi!

> [!important] Mekanisme Priority Inheritance
> Untuk mencegah pembalikan prioritas, sistem menerapkan **Priority Inheritance Protocol**: Proses berprioritas rendah ($P_3$) yang sedang memegang sumber daya yang dibutuhkan proses berprioritas tinggi ($P_1$) **mewarisi secara sementara tingkat prioritas tertinggi dari proses $P_1$**. Dengan demikian, proses menengah ($P_2$) tidak dapat merebut CPU dari $P_3$ sampai $P_3$ selesai melepaskan sumber daya tersebut dan mengembalikan prioritas aslinya.

---

### 2.7 Pendekatan Sinkronisasi Alternatif Kontemporer

Seiring pesatnya perkembangan komputasi multi-core, pendekatan penguncian konvensional menghadapi kendala skalabilitas (*lock contention*, *cache coherency overhead*). Muncul paradigma alternatif:

1. **Memori Transaksional (*Transactional Memory*)**:
   Mengadopsi konsep transaksi basis data ke memori utama:
   ```c
   void update() {
       atomic {
           /* Sekumpulan operasi baca-tulis memori */
           count += value;
       }
   }
   ```
   Blok `atomic { S }` dieksekusi sebagai satu transaksi terpadu. Jika terdeteksi konflik penulisan serempak oleh CPU lain, transaksi di-*rollback* dan dicoba ulang secara otomatis.
2. **Direktif Kompilator OpenMP**:
   Pustaka pemrosesan paralel tingkat tinggi dengan penandaan bagian kritis secara deklaratif:
   ```c
   #pragma omp critical
   {
       count += value;
   }
   ```
   Kompilator secara otomatis menghasilkan kode penguncian atomik yang optimal untuk arsitektur target.
3. **Bahasa Pemrograman Fungsional (*Functional Programming*)**:
   Bahasa seperti Erlang, Scala, dan Elixir mengadopsi model *immutable state* di mana variabel tidak pernah diubah nilainya setelah diinisialisasi. Karena tidak ada mutasi data memori bersama, kondisi balapan (*race condition*) secara inheren tidak pernah terjadi.

---

## 3. Contoh Kasus Sinkronisasi Klasik & Sinkronisasi Sistem Operasi Nyata

### 3.1 Masalah Penyangga Terbatas (Bounded-Buffer / Producer-Consumer Problem)

Kasus klasik di mana proses Produsen menghasilkan data ke dalam buffer berukuran $n$, dan proses Konsumen mengambil data dari buffer tersebut.

Struktur semafor sinkronisasi:
```c
int n;                          /* Kapasitas total buffer */
semaphore mutex = 1;            /* Mengamankan akses eksklusif ke buffer */
semaphore empty = n;            /* Menghitung jumlah slot kosong */
semaphore full = 0;             /* Menghitung jumlah slot terisi */
```

#### Kode Proses Produsen:
```c
while (true) {
    /* Menghasilkan item baru di next_produced */
    
    wait(empty);                /* Tunggu hingga ada slot kosong (decrement empty) */
    wait(mutex);                /* Kunci akses eksklusif ke buffer */
    
    /* Masukkan next_produced ke dalam buffer */
    
    signal(mutex);              /* Buka kunci buffer */
    signal(full);               /* Tambah penghitung slot terisi (increment full) */
}
```

#### Kode Proses Konsumen:
```c
while (true) {
    wait(full);                 /* Tunggu hingga ada item terisi (decrement full) */
    wait(mutex);                /* Kunci akses eksklusif ke buffer */
    
    /* Ambil item dari buffer ke next_consumed */
    
    signal(mutex);              /* Buka kunci buffer */
    signal(empty);              /* Tambah penghitung slot kosong (increment empty) */
    
    /* Konsumsi item di next_consumed */
}
```

---

### 3.2 Masalah Pembaca-Penulis (Readers-Writers Problem)

Kumpulan proses konkuren mengakses basis data bersama:
- **Readers (Pembaca)**: Hanya membaca data; tidak memodifikasi. Banyak pembaca diizinkan membaca secara simultan.
- **Writers (Penulis)**: Membaca dan memodifikasi data. Hanya tepat satu penulis yang diizinkan mengakses data pada satu waktu, dan tidak boleh ada pembaca yang aktif saat penulisan berlangsung.

#### Variasi Pertama (First Readers-Writers Problem)
Tidak ada pembaca yang dibuat menunggu kecuali jika seorang penulis telah memperoleh izin untuk menggunakan objek bersama (mengutamakan pembaca; berpotensi menimbulkan kelaparan bagi penulis).

Data bersama:
```c
semaphore rw_mutex = 1;         /* Eksklusivitas penulis atau pembaca pertama/terakhir */
semaphore mutex = 1;            /* Melindungi pembaruan variabel read_count */
int read_count = 0;             /* Jumlah pembaca yang sedang aktif */
```

#### Struktur Proses Penulis (*Writer*):
```c
while (true) {
    wait(rw_mutex);
    
    /* Operasi penulisan data dilakukan secara eksklusif */
    
    signal(rw_mutex);
}
```

#### Struktur Proses Pembaca (*Reader*):
```c
while (true) {
    wait(mutex);
    read_count++;
    if (read_count == 1)
        wait(rw_mutex);         /* Pembaca pertama mengunci akses penulis */
    signal(mutex);
    
    /* Operasi pembacaan data dilakukan bersamaan */
    
    wait(mutex);
    read_count--;
    if (read_count == 0)
        signal(rw_mutex);       /* Pembaca terakhir melepaskan kunci untuk penulis */
    signal(mutex);
}
```

---

### 3.3 Masalah Filsuf Makan (Dining-Philosophers Problem)

Lima filsuf menghabiskan hidup mereka dengan bergantian berpikir dan makan. Mereka duduk mengelilingi meja bundar dengan semangkuk nasi di tengahnya dan lima sumpit (*chopsticks*).

![[so-bab7-dining-philosophers-round-table-model-05.png]]

> [!info] **Dekonstruksi Model Meja Bundar Filsuf Makan**
> - **Topologi Sumber Daya**: 5 filsuf dan 5 sumpit diletakkan berselang-seling.
> - **Aturan Makan**: Seorang filsuf membutuhkan **dua sumpit** (kiri dan kanan) untuk dapat makan dari mangkuk nasi. Setelah selesai makan, kedua sumpit diletakkan kembali.
> - **Semafor Sederhana**: `semaphore chopstick[5];` (seluruhnya diinisialisasi bernilai `1`).
>   Filsuf $i$ mengambil sumpit:
>   `wait(chopstick[i]); wait(chopstick[(i + 1) % 5]);`
> - **Kelemahan Fatal**: Jika kelima filsuf lapar secara simultan dan serentak mengambil sumpit kiri mereka masing-masing, kelima semafor bernilai `0`. Ketika mereka mencoba mengambil sumpit kanan, seluruhnya terblokir. Terjadi **Deadlock Total**!

#### Solusi Monitor Bebas Deadlock
Sebuah monitor mengabstraksikan kondisi filsuf agar hanya makan jika kedua tetangganya sedang tidak makan:

```c
monitor DiningPhilosophers {
    enum { THINKING, HUNGRY, EATING } state[5];
    condition self[5];
    
    void pickup(int i) {
        state[i] = HUNGRY;
        test(i);
        if (state[i] != EATING)
            self[i].wait();
    }
    
    void putdown(int i) {
        state[i] = THINKING;
        test((i + 4) % 5);      /* Uji tetangga kiri */
        test((i + 1) % 5);      /* Uji tetangga kanan */
    }
    
    void test(int i) {
        if ((state[(i + 4) % 5] != EATING) &&
            (state[i] == HUNGRY) &&
            (state[(i + 1) % 5] != EATING)) {
            state[i] = EATING;
            self[i].signal();
        }
    }
    
    initialization_code() {
        for (int i = 0; i < 5; i++)
            state[i] = THINKING;
    }
}
```
Solusi monitor ini menjamin tidak ada dua tetangga yang makan bersamaan dan **bebas dari deadlock**, meskipun kelaparan (*starvation*) masih mungkin terjadi secara teoretis bagi filsuf tertentu jika kedua tetangganya bergiliran makan terus-menerus.

---

### 3.4 Sinkronisasi Kernel Microsoft Windows

Kernel Windows menyediakan mekanisme berjenjang:
- Pada sistem uniprocessor: menggunakan **topeng interupsi (*interrupt masks*)** untuk melindungi akses ke variabel global dengan menonaktifkan penanganan interupsi.
- Pada sistem multiprocessor: menggunakan **spinlocks** non-preemptive untuk bagian kritis yang sangat pendek.
- Untuk ruang pengguna (*user-land*): menyediakan **Objek Dispatcher (*Dispatcher Objects*)**, yang meliputi Mutex, Semaphores, Events, dan Timers.

Objek dispatcher beroperasi dalam dua status biner:
1. **Signaled State**: Objek tersedia; thread yang memintanya tidak akan terblokir.
2. **Nonsignaled State**: Objek sedang dikuasai pihak lain; thread yang memintanya akan dialihkan ke status terblokir (*blocked*).

![[so-bab7-windows-mutex-dispatcher-object-states-06.png]]

> [!info] **Dekonstruksi Analitis: Transisi Status Objek Dispatcher Windows**
> - **Akuisisi Kunci**: Ketika sebuah thread berhasil mengakuisisi objek mutex, status objek bertransisi dari *Signaled* menuju *Nonsignaled*. Thread-thread lain yang mencoba mengaksesnya seketika ditangguhkan.
> - **Pelepasan Kunci**: Ketika thread pemilik melepaskan mutex, status objek bertransisi kembali dari *Nonsignaled* ke *Signaled*, membangunkan salah satu thread yang sedang menanti di antrean.

---

### 3.5 Sinkronisasi Kernel Linux

Sebelum versi 2.6, Linux menonaktifkan interupsi untuk bagian kritis singkat. Mulai kernel 2.6 ke atas, Linux menerapkan kernel **sepenuhnya preemptive (*fully preemptive kernel*)**.

Instrumen sinkronisasi Linux meliputi:
- **Semaphores & Spinlocks**: Dilengkapi varian pembaca-penulis (*Reader-Writer versions*). Pada arsitektur CPU tunggal, spinlock dioptimalkan dengan sekadar mengaktifkan/menonaktifkan preemption kernel (`preempt_disable()` dan `preempt_enable()`).
- **Bilangan Bulat Atomik (`atomic_t`)**: Menjamin operasi matematika dasar dieksekusi tanpa overhead penguncian.

Tabel operasi primitif `atomic_t` pada Linux:

| Operasi Atomik Linux | Efek Komputasi | Status Nilai Hasil |
| :--- | :--- | :---: |
| `atomic_set(&counter, 5)` | Menetapkan nilai variabel counter menjadi 5 | $\text{counter} = 5$ |
| `atomic_add(10, &counter)` | Menambahkan nilai 10 ke dalam counter | $\text{counter} = 15$ |
| `atomic_sub(4, &counter)` | Mengurangkan nilai 4 dari counter | $\text{counter} = 11$ |
| `atomic_inc(&counter)` | Menaikkan nilai counter sebesar 1 | $\text{counter} = 12$ |
| `value = atomic_read(&counter)` | Membaca nilai counter secara atomik | $\text{value} = 12$ |

---

### 3.6 Standar Sinkronisasi POSIX Threads (Pthreads)

Standar antarmuka POSIX API banyak diimplementasikan pada UNIX, Linux, dan macOS:

1. **POSIX Mutex Locks**:
   ```c
   #include <pthread.h>
   pthread_mutex_t mutex;
   
   /* Inisialisasi */
   pthread_mutex_init(&mutex, NULL);
   
   /* Penggunaan */
   pthread_mutex_lock(&mutex);
   /* critical section */
   pthread_mutex_unlock(&mutex);
   ```
2. **POSIX Semaphores**:
   - **Named Semaphores** (`sem_open("SEM", O_CREAT, 0666, 1)`): Dapat diakses oleh beberapa proses yang tidak saling berhubungan melalui penamaan sistem berkas global.
   - **Unnamed Semaphores** (`sem_init(&sem, 0, 1)`): Hanya dapat diakses oleh thread-thread di dalam ruang alamat memori proses yang sama.
   - Operasi: `sem_wait(&sem)` dan `sem_post(&sem)`.
3. **POSIX Condition Variables**:
   Variabel kondisi diikatkan dengan sebuah mutex lock untuk menjamin mutual exclusion:
   ```c
   pthread_mutex_t mutex;
   pthread_cond_t cond_var;
   
   /* Menunggu kondisi terpenuhi */
   pthread_mutex_lock(&mutex);
   while (a != b)
       pthread_cond_wait(&cond_var, &mutex);
   pthread_mutex_unlock(&mutex);
   
   /* Memberi sinyal ke thread lain */
   pthread_mutex_lock(&mutex);
   a = b;
   pthread_cond_signal(&cond_var);
   pthread_mutex_unlock(&mutex);
   ```

---

### 3.7 Sinkronisasi Bahasa Pemrograman Java

Java mengintegrasikan dukungan konkurensi langsung ke dalam mesin virtual Java (JVM):

1. **Java Monitors & Kata Kunci `synchronized`**:
   Setiap objek di Java memiliki kunci tunggal (*intrinsic lock*). Ketika sebuah method dideklarasikan `synchronized`, thread pemanggil wajib memiliki kunci objek tersebut.

![[so-bab7-java-synchronization-object-lock-entry-set-07.png]]

> [!info] **Dekonstruksi: Java Entry Set**
> Thread yang mencoba mengakuisisi lock objek yang sedang dikuasai oleh thread lain ditempatkan ke dalam antrean **Entry Set**.

![[so-bab7-java-synchronization-entry-set-and-wait-set-08.png]]

> [!info] **Dekonstruksi: Java Wait Set**
> Ketika thread pemilik lock memanggil method `wait()`:
> 1. Kunci objek dilepaskan secara otomatis.
> 2. Status thread diubah menjadi *Blocked*.
> 3. Thread dipindahkan ke dalam antrean **Wait Set**.
> Ketika thread lain memanggil `notify()`, satu thread acak dari *Wait Set* dipindahkan kembali ke *Entry Set*, di mana statusnya menjadi *Runnable* dan dapat kembali bersaing memperebutkan lock objek.

2. **Java Reentrant Locks**:
   Menyediakan fungsi serupa mutex lock dengan blok `try-finally` untuk menjamin pelepasan kunci jika terjadi pengecualian (*exception*):
   ```java
   Lock key = new ReentrantLock();
   key.lock();
   try {
       /* critical section */
   } finally {
       key.unlock();
   }
   ```
3. **Java Condition Variables**:
   Diciptakan melalui method `key.newCondition()`. Thread menunggu dengan memanggil `condVar.await()` dan memberi sinyal menggunakan `condVar.signal()`.

---

## 4. Deadlock dan Metode Penanganannya

### 4.1 Model Sistem Sumber Daya (System Model)

Sebuah sistem komputasi terdiri atas sejumlah sumber daya terbatas yang diperebutkan oleh serangkaian proses yang bersaing:
- **Tipe Sumber Daya**: $R_1, R_2, \dots, R_m$ (misalnya: siklus CPU, ruang alamat memori, berkas penyimpanan, perangkat pencetak / printer).
- **Instans Sumber Daya**: Setiap tipe sumber daya $R_i$ memiliki sejumlah $W_i$ instans fisik atau logis yang identik.

Setiap proses memanfaatkan sumber daya melalui protokol tiga tahap:
1. **Permohonan (*Request*)**: Jika permohonan tidak dapat segera dipenuhi (seluruh instans sedang dialokasikan), proses pemohon wajib menunggu.
2. **Penggunaan (*Use*)**: Proses beroperasi menggunakan sumber daya tersebut.
3. **Pelepasan (*Release*)**: Proses melepaskan sumber daya agar dapat digunakan kembali oleh sistem.

---

### 4.2 Karakterisasi Deadlock: Empat Syarat Perlu Coffman

Kondisi kebuntuan (*Deadlock*) hanya dapat muncul jika dan hanya jika **keempat kondisi perlu (*Four Necessary Conditions*) Coffman (1971)** terpenuhi secara simultan di dalam sistem:

1. **Mutual Exclusion (Saling Pengecualian)**:
   Minimal satu sumber daya harus dipegang dalam mode tak-dapat-dibagi (*non-shareable*); hanya satu proses yang dapat menggunakannya pada satu waktu.
2. **Hold and Wait (Pegang dan Tunggu)**:
   Suatu proses sedang memegang minimal satu sumber daya dan pada saat yang sama sedang menunggu untuk memperoleh sumber daya tambahan yang saat ini sedang dipegang oleh proses-proses lain.
3. **No Preemption (Tanpa Preemption)**:
   Sumber daya tidak dapat direbut paksa dari proses yang sedang memegangnya; sumber daya hanya dapat dilepaskan secara sukarela oleh proses pemilik setelah proses tersebut menyelesaikan seluruh tugasnya.
4. **Circular Wait (Penantian Melingkar)**:
   Terdapat sekumpulan rantai proses yang saling menunggu $\{P_0, P_1, \dots, P_n\}$ sedemikian rupa sehingga:
   - $P_0$ menunggu sumber daya yang dipegang oleh $P_1$,
   - $P_1$ menunggu sumber daya yang dipegang oleh $P_2$,
   - $\dots$,
   - $P_{n-1}$ menunggu sumber daya yang dipegang oleh $P_n$, dan
   - $P_n$ menunggu sumber daya yang dipegang oleh $P_0$.

---

### 4.3 Graf Alokasi Sumber Daya (Resource-Allocation Graph / RAG)

Deadlock dapat dideskripsikan secara matematis dan visual menggunakan graf berarah yang disebut **Graf Alokasi Sumber Daya (*Resource-Allocation Graph / RAG*)**.

Struktur Graf $G = (V, E)$:
- **Himpunan Simpul $V$** dipartisi menjadi dua kelompok:
  - $P = \{P_1, P_2, \dots, P_n\}$: Himpunan seluruh proses aktif dalam sistem (digambarkan lingkaran).
  - $R = \{R_1, R_2, \dots, R_m\}$: Himpunan seluruh tipe sumber daya dalam sistem (digambarkan persegi panjang dengan titik-titik di dalamnya yang melambangkan instans).
- **Himpunan Sisi Berarah $E$**:
  - **Sisi Permohonan (*Request Edge*)**: $P_i \to R_j$ (proses $P_i$ meminta satu instans dari sumber daya $R_j$).
  - **Sisi Penugasan (*Assignment Edge*)**: $R_j \to P_i$ (satu instans dari sumber daya $R_j$ telah dialokasikan ke proses $P_i$).

![[so-bab7-resource-allocation-graph-basic-example-09.png]]

> [!info] **Dekonstruksi Contoh Dasar RAG**
> - Sumber daya: $R_1$ (1 instans), $R_2$ (2 instans), $R_3$ (1 instans), $R_4$ (3 instans).
> - Proses: $T_1$ memegang 1 instans $R_2$ dan meminta $R_1$; $T_2$ memegang 1 instans $R_1$, 1 instans $R_2$, dan meminta $R_3$; $T_3$ memegang 1 instans $R_3$.
> - **Evaluasi**: Graf ini tidak memuat siklus melingkar, sehingga sistem berada pada status aman dan bebas deadlock.

#### Teorema Fundamental RAG dan Siklus:
- **Teorema 1**: Jika graf **tidak memuat siklus (*no cycles*)**, maka sistem dipastikan **TIDAK MENGALAMI DEADLOCK**.
- **Teorema 2**: Jika graf **memuat siklus (*contains a cycle*)**:
  - Jika setiap tipe sumber daya hanya memiliki **satu instans tunggal**, maka kemunculan siklus menjadi kondisi perlu dan cukup untuk terjadinya **DEADLOCK**.
  - Jika tipe sumber daya memiliki **beberapa instans (*multiple instances*)**, keberadaan siklus mengindikasikan **KEMUNGKINAN DEADLOCK** (bisa deadlock, bisa tidak).

Komparasi graf bersiklus:

![[so-bab7-resource-allocation-graph-with-deadlock-cycle-10.png]]

> [!caution] **Dekonstruksi Graf dengan Deadlock**
> Diagram di atas memuat dua siklus yang saling bertautan:
> 1. $T_1 \to R_1 \to T_2 \to R_3 \to T_3 \to R_2 \to T_1$
> 2. $T_2 \to R_3 \to T_3 \to R_2 \to T_2$
> Karena seluruh instans $R_1$ dan $R_2$ terkunci di dalam siklus penantian tanpa ada instans bebas yang dapat dilepaskan dari luar, proses $T_1, T_2,$ dan $T_3$ mengalami **Deadlock Mutlak**.

Sebaliknya, perhatikan graf di bawah ini yang memuat siklus namun **TIDAK DEADLOCK**:

![[so-bab7-resource-allocation-graph-cycle-no-deadlock-11.png]]

> [!info] **Dekonstruksi Graf Bersiklus Tanpa Deadlock**
> - Siklus terdeteksi: $T_1 \to R_1 \to T_3 \to R_2 \to T_1$.
> - Mengapa tidak deadlock? Karena proses $T_2$ dan $T_4$ tidak menunggu sumber daya apa pun. Ketika $T_4$ menyelesaikan komputasinya, ia melepaskan satu instans $R_2$. Instans $R_2$ yang bebas ini seketika dapat dialokasikan ke $T_1$, memecah siklus melingkar dan memungkinkan sistem terus berjalan!

---

### 4.4 Paradigma Penanganan Deadlock

Terdapat tiga filosofi utama dalam menangani masalah deadlock:
1. **Pencegahan atau Penghindaran Mutlak**: Memastikan bahwa sistem secara matematis tidak akan pernah memasuki status deadlock (*Deadlock Prevention* atau *Deadlock Avoidance*).
2. **Deteksi dan Pemulihan Reaktif**: Mengizinkan deadlock terjadi, secara periodik mendeteksinya menggunakan algoritma khusus, lalu melakukan pemulihan (*Deadlock Detection & Recovery*).
3. **Pengabaian Masalah (Algoritma Burung Unta / Ostrich Algorithm)**: Mengabaikan masalah dan berpura-pura bahwa deadlock tidak pernah terjadi di dalam sistem.
   - Paradigma ini diadopsi oleh mayoritas sistem operasi modern (seperti Linux, Windows, dan macOS).
   - Rasionalisasi teknis: Biaya komputasi dan penurunan performa akibat menjalankan algoritma pencegahan/penghindaran terus-menerus jauh lebih mahal daripada insiden deadlock itu sendiri yang relatif jarang terjadi di lingkungan nyata; penanganan diserahkan kepada pengguna atau admin sistem melalui penghentian aplikasi (*kill process*).

---

### 4.5 Pencegahan Deadlock (Deadlock Prevention)

Metode pencegahan berfokus pada **mengeliminasi minimal satu dari empat syarat perlu Coffman**:

1. **Meniadakan Mutual Exclusion**:
   - Untuk sumber daya yang dapat dibagi (*sharable resources*, misal berkas hanya-baca), proses dapat mengakses secara serentak tanpa penguncian.
   - Namun, kondisi ini **tidak dapat dieliminasi secara total** karena sumber daya tertentu (seperti printer, tape drive, atau kunci mutex) secara intrinsik bersifat tak-dapat-dibagi (*inherently non-sharable*).
2. **Meniadakan Hold and Wait**:
   - Protokol mewajibkan setiap proses untuk meminta dan memperoleh **seluruh sumber daya yang dibutuhkannya sekaligus sebelum memulai eksekusi**, ATAU proses hanya diizinkan meminta sumber daya baru jika ia **sedang tidak memegang satu pun sumber daya lain**.
   - Kelemahan: Utilisasi sumber daya menjadi sangat rendah (sumber daya dipegang lama meski jarang dipakai) dan rawan kelaparan (*starvation*) bagi proses yang membutuhkan banyak sumber daya populer.
3. **Meniadakan No Preemption**:
   - Jika suatu proses yang sedang memegang sejumlah sumber daya meminta sumber daya lain yang belum tersedia, maka **seluruh sumber daya yang sedang dipegangnya direbut paksa (*preempted*) secara otomatis**.
   - Proses ditempatkan dalam antrean tunggu dan hanya dapat dimulai ulang ketika ia berhasil mendapatkan kembali sumber daya lamanya beserta sumber daya baru yang dimintanya.
   - Metode ini cocok untuk sumber daya yang statusnya mudah disimpan dan dipulihkan (seperti register CPU dan ruang memori), namun tidak dapat diterapkan pada perangkat seperti printer atau tape drive.
4. **Meniadakan Circular Wait (Pendekatan Paling Praktis)**:
   - Sistem menetapkan urutan linier total (*total ordering*) pada seluruh tipe sumber daya melalui fungsi pemetaan satu-ke-satu:
     $$F: R \to \mathbb{N}$$
   - Protokol mewajibkan setiap proses hanya boleh meminta sumber daya dalam **urutan indeks yang meningkat secara monoton**:
     Jika suatu proses telah dialokasikan sumber daya $R_i$, maka proses tersebut hanya boleh meminta sumber daya $R_j$ jika:
     $$F(R_j) > F(R_i)$$
   - Pembuktian matematis menunjukkan bahwa penetapan urutan total ini menjamin tidak akan pernah terbentuk rantai penantian melingkar.

---

### 4.6 Penghindaran Deadlock (Deadlock Avoidance) & Algoritma Bankir

Berbeda dengan pencegahan yang membatasi cara permohonan sumber daya, pendekatan penghindaran (*Deadlock Avoidance*) membutuhkan informasi apriori tambahan: **Setiap proses wajib mendeklarasikan jumlah maksimum instans dari setiap tipe sumber daya yang mungkin dibutuhkannya selama hidupnya.**

Algoritma penghindaran secara dinamis memeriksa status alokasi sumber daya sistem untuk menjamin bahwa kondisi penantian melingkar (*circular-wait*) tidak akan pernah terwujud.

#### Status Aman (Safe State) vs Status Tidak Aman (Unsafe State)
Sistem dikatakan berada dalam **Status Aman (*Safe State*)** jika terdapat **Urutan Aman (*Safe Sequence*)** $\langle P_0, P_1, \dots, P_{n-1} \rangle$ sedemikian rupa sehingga untuk setiap $P_i$, sumber daya tambahan yang masih mungkin diminta oleh $P_i$ dapat dipenuhi oleh sumber daya yang saat ini sedang tersedia ditambah sumber daya yang sedang dipegang oleh seluruh proses pendahulunya $P_j$ (dengan $j < i$).

![[so-bab7-safe-unsafe-deadlock-state-spaces-12.png]]

> [!important] **Dekonstruksi Ruang Status Sistem**
> - Jika sistem berada dalam **Safe State** $\implies$ **TIDAK AKAN PERNAH TERJADI DEADLOCK**.
> - Jika sistem tergelincir ke dalam **Unsafe State** $\implies$ **TERDAPAT POTENSI DEADLOCK**.
> - **Deadlock adalah himpunan bagian (*subset*) murni dari Unsafe State**.
> - Inti dari Algoritma Penghindaran adalah: **Menolak permohonan alokasi sumber daya yang dapat memindahkan status sistem dari Safe State menuju Unsafe State.**

#### 1. Penghindaran pada Sumber Daya Instans Tunggal: Skema Claim Edge
Pada sistem di mana setiap tipe sumber daya hanya memiliki satu instans, RAG diperluas dengan **Sisi Klaim (*Claim Edge*)** $P_i \dashrightarrow R_j$ (garis putus-putus), yang menandakan bahwa proses $P_i$ *mungkin* akan meminta sumber daya $R_j$ di masa mendatang.

![[so-bab7-resource-allocation-graph-claim-edges-avoidance-13.png]]
![[so-bab7-unsafe-state-resource-allocation-graph-14.png]]

> [!info] **Dekonstruksi Skema Claim Edge**
> - Sisi klaim $P_i \dashrightarrow R_j$ dikonversi menjadi *request edge* $P_i \to R_j$ saat proses mengajukan permohonan riil.
> - Permohonan hanya boleh dikabulkan jika pengubahan sisi permohonan menjadi sisi penugasan ($R_j \to P_i$) **tidak menghasilkan siklus** di dalam graf (termasuk memperhitungkan sisi klaim putus-putus).
> - Pada gambar kedua, mengalokasikan $R_2$ ke $T_2$ menghasilkan siklus tersembunyi ($T_1 \to R_1 \to T_2 \dashrightarrow R_2 \dashrightarrow T_1$), menjerumuskan sistem ke dalam *Unsafe State*, sehingga alokasi harus ditunda!

#### 2. Penghindaran pada Sumber Daya Multi-Instans: Algoritma Bankir (Banker's Algorithm)
Dinamakan Algoritma Bankir karena analog dengan skema perbankan yang tidak pernah mengalokasikan seluruh uang tunainya sedemikian rupa sehingga tidak dapat lagi memuaskan kebutuhan pinjaman kredit nasabahnya.

Struktur Data Sistem ($n$ proses, $m$ tipe sumber daya):
- **$\text{Available}[m]$**: Vektor panjang $m$. Jika $\text{Available}[j] = k$, terdapat $k$ instans sumber daya $R_j$ yang saat ini bebas.
- **$\text{Max}[n \times m]$**: Matriks $n \times m$. Jika $\text{Max}[i, j] = k$, proses $P_i$ dapat meminta maksimal $k$ instans dari sumber daya $R_j$.
- **$\text{Allocation}[n \times m]$**: Matriks $n \times m$. Jika $\text{Allocation}[i, j] = k$, proses $P_i$ saat ini sedang memegang $k$ instans dari sumber daya $R_j$.
- **$\text{Need}[n \times m]$**: Matriks $n \times m$. Menyatakan sisa sumber daya yang masih mungkin diminta oleh proses $P_i$ untuk menuntaskan pekerjaannya:
  $$\text{Need}[i, j] = \text{Max}[i, j] - \text{Allocation}[i, j]$$

#### A. Algoritma Keselamatan (Safety Algorithm)
Digunakan untuk menguji apakah status sistem saat ini aman:
1. Inisialisasi vektor kerja $\text{Work}$ (panjang $m$) dan $\text{Finish}$ (panjang $n$):
   $$\text{Work} = \text{Available}$$
   $$\text{Finish}[i] = \text{false}, \quad \forall i \in \{0, 1, \dots, n-1\}$$
2. Cari indeks $i$ sedemikian rupa sehingga memenuhi kedua syarat:
   $$\text{Finish}[i] == \text{false}$$
   $$\text{Need}_i \le \text{Work}$$
   Jika tidak ada $i$ yang memenuhi, lompat ke Langkah 4.
3. Simulasikan bahwa proses $P_i$ menyelesaikan tugasnya dan melepaskan seluruh sumber dayanya:
   $$\text{Work} = \text{Work} + \text{Allocation}_i$$
   $$\text{Finish}[i] = \text{true}$$
   Kembali ke Langkah 2.
4. Jika $\text{Finish}[i] == \text{true}$ untuk seluruh $i$, maka sistem berada dalam **Safe State**.
- **Kompleksitas Waktu**: Algoritma keselamatan membutuhkan operasi komputasi berorde $O(m \times n^2)$.

#### B. Algoritma Permohonan Sumber Daya (Resource-Request Algorithm)
Ketika proses $P_i$ mengajukan permohonan vektor $\text{Request}_i$:
1. Jika $\text{Request}_i \le \text{Need}_i$, lanjut ke Langkah 2. Jika tidak, bangkitkan kondisi galat (*error*) karena proses melanggar batas klaim maksimum.
2. Jika $\text{Request}_i \le \text{Available}$, lanjut ke Langkah 3. Jika tidak, proses $P_i$ harus menunggu karena sumber daya tidak mencukupi.
3. Modifikasi status sistem secara pura-pura (*pretend allocation*):
   $$\text{Available} = \text{Available} - \text{Request}_i$$
   $$\text{Allocation}_i = \text{Allocation}_i + \text{Request}_i$$
   $$\text{Need}_i = \text{Need}_i - \text{Request}_i$$
4. Jalankan **Safety Algorithm**:
   - Jika status yang dihasilkan **Aman (*Safe*)**, maka sumber daya dialokasikan secara nyata ke $P_i$.
   - Jika status yang dihasilkan **Tidak Aman (*Unsafe*)**, proses $P_i$ harus menunggu, dan status alokasi lama dipulihkan kembali.

#### Studi Kasus Riil Algoritma Bankir
Sistem terdiri atas 5 proses ($P_0 \dots P_4$) dan 3 tipe sumber daya: $A$ (10 instans), $B$ (5 instans), dan $C$ (7 instans).

**Snapshot Status Awal pada Waktu $T_0$**:

| Proses | Allocation ($A, B, C$) | Max ($A, B, C$) | Need = Max - Alloc ($A, B, C$) | Available ($A, B, C$) |
| :---: | :---: | :---: | :---: | :---: |
| $P_0$ | $0, 1, 0$ | $7, 5, 3$ | $7, 4, 3$ | **$3, 3, 2$** |
| $P_1$ | $2, 0, 0$ | $3, 2, 2$ | $1, 2, 2$ | |
| $P_2$ | $3, 0, 2$ | $9, 0, 2$ | $6, 0, 0$ | |
| $P_3$ | $2, 1, 1$ | $2, 2, 2$ | $0, 1, 1$ | |
| $P_4$ | $0, 0, 2$ | $4, 3, 3$ | $4, 3, 1$ | |

- **Uji Keselamatan $T_0$**:
  1. $\text{Work} = (3, 3, 2)$. Proses $P_1$ memiliki $\text{Need}_1 = (1, 2, 2) \le (3, 3, 2)$. $P_1$ jalan!
     $\text{Work} = (3, 3, 2) + (2, 0, 0) = (5, 3, 2)$. $\text{Finish}[1] = \text{true}$.
  2. $\text{Need}_3 = (0, 1, 1) \le (5, 3, 2)$. $P_3$ jalan!
     $\text{Work} = (5, 3, 2) + (2, 1, 1) = (7, 4, 3)$. $\text{Finish}[3] = \text{true}$.
  3. $\text{Need}_4 = (4, 3, 1) \le (7, 4, 3)$. $P_4$ jalan!
     $\text{Work} = (7, 4, 3) + (0, 0, 2) = (7, 4, 5)$. $\text{Finish}[4] = \text{true}$.
  4. $\text{Need}_2 = (6, 0, 0) \le (7, 4, 5)$. $P_2$ jalan!
     $\text{Work} = (7, 4, 5) + (3, 0, 2) = (10, 4, 7)$. $\text{Finish}[2] = \text{true}$.
  5. $\text{Need}_0 = (7, 4, 3) \le (10, 4, 7)$. $P_0$ jalan!
     $\text{Work} = (10, 4, 7) + (0, 1, 0) = (10, 5, 7)$. $\text{Finish}[0] = \text{true}$.
- **Kesimpulan**: Seluruh proses tuntas. Urutan aman $\langle P_1, P_3, P_4, P_2, P_0 \rangle$ membuktikan bahwa sistem berada pada **Safe State**.

**Pengujian Permohonan Baru**:
- Jika $P_1$ meminta $\text{Request}_1 = (1, 0, 2)$:
  $\text{Request}_1 \le \text{Available} \implies (1, 0, 2) \le (3, 3, 2)$ (Benar).
  Status sementara: $\text{Available} = (2, 3, 0)$, $\text{Allocation}_1 = (3, 0, 2)$, $\text{Need}_1 = (0, 2, 0)$.
  Uji keselamatan menghasilkan urutan aman: $\langle P_1, P_3, P_4, P_0, P_2 \rangle$. Permohonan **DIKABULKAN SEGERA**.
- Jika $P_4$ meminta $(3, 3, 0)$: Permohonan ditolak/ditunda karena $(3, 3, 0) > \text{Available} (2, 3, 0)$.
- Jika $P_0$ meminta $(0, 2, 0)$: Meskipun $(0, 2, 0) \le \text{Available}$, simulasi menghasilkan status tidak aman (*unsafe*), sehingga $P_0$ **WAJIB MENUNGGU**.

---

### 4.7 Pendeteksian Deadlock (Deadlock Detection)

Jika sistem tidak menerapkan pencegahan maupun penghindaran, deadlock dapat terjadi. Sistem memerlukan:
1. Algoritma untuk memeriksa status sistem secara berkala guna menentukan apakah deadlock telah terjadi.
2. Skema pemulihan untuk memulihkan sistem dari kondisi kebuntuan.

#### 1. Sumber Daya Instans Tunggal: Graf Tunggu (Wait-for Graph)
Pada sumber daya instans tunggal, graf alokasi direduksi menjadi **Graf Tunggu (*Wait-for Graph*)** dengan membuang simpul sumber daya dan menarik busur langsung antar-proses:
$$P_i \to P_j \iff P_i \text{ sedang menunggu sumber daya yang dipegang oleh } P_j$$

![[so-bab7-resource-allocation-and-wait-for-graph-15.png]]

> [!info] **Dekonstruksi: Konversi RAG ke Wait-for Graph**
> - Gambar (a) memperlihatkan RAG lengkap dengan simpul proses $T_1 \dots T_5$ dan sumber daya $R_1 \dots R_5$.
> - Gambar (b) memperlihatkan graf tunggu padat hasil reduksi.
> - **Pendeteksian**: Deadlock ada jika dan hanya jika terdapat **siklus** di dalam *Wait-for Graph*.
> - Contoh siklus pada gambar (b): $T_1 \to T_2 \to T_4 \to T_1$ dan $T_2 \to T_3 \to T_4 \to T_2$.
> - Kompleksitas algoritma deteksi siklus graf adalah berorde $O(n^2)$, di mana $n$ adalah jumlah simpul proses.

#### 2. Sumber Daya Multi-Instans: Algoritma Deteksi Matriks
Menggunakan struktur data:
- $\text{Available}[m]$: Vektor instans bebas.
- $\text{Allocation}[n \times m]$: Matriks alokasi saat ini.
- $\text{Request}[n \times m]$: Matriks permohonan saat ini (jika $\text{Request}[i, j] = k$, proses $P_i$ sedang meminta $k$ instans sumber daya $R_j$).

Algoritma:
1. $\text{Work} = \text{Available}$.
   Untuk $i = 0, \dots, n-1$:
   Jika $\text{Allocation}_i \ne 0$, set $\text{Finish}[i] = \text{false}$; selain itu $\text{Finish}[i] = \text{true}$.
2. Cari $i$ sedemikian rupa sehingga $\text{Finish}[i] == \text{false}$ dan $\text{Request}_i \le \text{Work}$.
   Jika tidak ada, lompat ke Langkah 4.
3. $\text{Work} = \text{Work} + \text{Allocation}_i$; $\text{Finish}[i] = \text{true}$; kembali ke Langkah 2.
4. Jika terdapat indeks $i$ dengan $\text{Finish}[i] == \text{false}$, maka sistem berada dalam status **Deadlock**, dan **proses $P_i$ mengalami deadlock**.
- **Kompleksitas Waktu**: Berorde $O(m \times n^2)$.

---

### 4.8 Pemulihan dari Deadlock (Recovery from Deadlock)

Ketika algoritma deteksi mengonfirmasi terjadinya deadlock, sistem harus memilih salah satu strategi pemulihan:

#### 1. Penghentian Proses (Process Termination)
- **Metode A: Batalkan Semua Proses Deadlock (*Abort all deadlocked processes*)**:
  Seketika menghancurkan siklus kebuntuan, namun berbiaya sangat mahal karena pekerjaan komputasi panjang yang telah dilakukan oleh seluruh proses tersebut menjadi hangus dan harus diulang dari awal.
- **Metode B: Batalkan Satu Proses pada Satu Waktu (*Abort one process at a time*)**:
  Batalkan satu proses, lalu jalankan kembali algoritma deteksi deadlock untuk melihat apakah siklus masih ada. Ulangi hingga deadlock teratasi.
- **Kriteria Pemilihan Proses yang Dibatalkan**:
  1. Prioritas proses (korbankan prioritas rendah).
  2. Berapa lama proses telah berjalan dan berapa lama lagi hingga rampung.
  3. Kuantitas dan jenis sumber daya yang telah dikuasai proses.
  4. Berapa banyak sumber daya tambahan yang masih dibutuhkan proses untuk selesai.
  5. Berapa banyak proses yang terpaksa harus diterminasi.
  6. Sifat proses: interaktif atau batch.

#### 2. Preemption Sumber Daya (Resource Preemption)
Merebut sumber daya dari proses pemegang dan mengalokasikannya ke proses lain:
1. **Memilih Korban (*Selecting a Victim*)**: Menentukan proses mana dan sumber daya apa yang harus direbut untuk meminimalkan penalti biaya komputasi sistem.
2. **Pengembalian Status (*Rollback*)**: Karena proses yang sumber dayanya direbut tidak dapat melanjutkan eksekusi normal, proses tersebut harus di-*rollback* ke *Safe State* terdekat (memerlukan mekanisme pencatatan riwayat / *checkpointing* berkala). Alternatif ekstrem adalah *total rollback* (restart dari awal).
3. **Mencegah Kelaparan (*Starvation Prevention*)**: Jika pemilihan korban hanya didasarkan pada biaya terkecil, proses yang sama mungkin akan selalu dipilih sebagai korban berulang kali dan tidak pernah selesai. Solusi: masukkan **jumlah riwayat rollback (*number of rollbacks*)** ke dalam kalkulasi faktor biaya korban.

---

## 5. Rangkuman Bab 7

### Tujuan & Ruang Lingkup
Bab 7 mengintegrasikan seluruh spektrum konkurensi proses dalam sistem operasi modern. Ruang lingkup materi merentang dari analisis teoritis dan praktis terhadap fenomena *Race Condition* dan *Critical-Section Problem*, evaluasi menyeluruh instrumen sinkronisasi perangkat keras dan lunak (Peterson, atomisitas CAS/TAS, Mutex, Semafor, Monitor, hingga bahasa fungsional), pembedahan studi kasus klasik dan implementasi kernel produksi (Windows, Linux, Java, POSIX), hingga investigasi tuntas terhadap patologi kebuntuan sistem (*Deadlock*) melalui empat strategi: *prevention, avoidance (Banker's Algorithm), detection, dan recovery*.

### Ringkasan per Subbab Sumber
- **Masalah Critical Section**: Akses konkuren pada data bersama menimbulkan kondisi balapan (*race condition*). Tiga syarat mutlak penyelesaian bagian kritis mencakup *Mutual Exclusion*, *Progress*, dan *Bounded Waiting*. Solusi perangkat lunak klasik Peterson terbukti benar secara matematis namun rentan gagal pada arsitektur prosesor modern akibat *instruction reordering*, yang memerlukan instruksi *Memory Barrier* untuk penegakan konsistensi propagasi memori.
- **Mekanisme Konkurensi**: Dukungan perangkat keras melalui instruksi atomik tak terbagi (`test_and_set` dan `compare_and_swap`) menjadi fondasi pembangun variabel atomik dan kunci mutex. Semafor memperluas sinkronisasi dengan operasi atomik `wait()` dan `signal()`, yang diimplementasikan tanpa *busy waiting* menggunakan antrean tunggu proses (*waiting queue*). Monitor menyediakan abstraksi tipe data abstrak tingkat tinggi dengan mutual exclusion terotomatisasi dan variabel kondisi untuk koordinasi sinyal (*Signal-and-Wait* vs *Signal-and-Continue*). Masalah kelangsungan hidup (*liveness*) seperti pembalikan prioritas (*priority inversion*) dituntaskan melalui *Priority Inheritance Protocol*.
- **Contoh Kasus Sinkronisasi Klasik**: Tiga masalah klasik menguji efektivitas instrumen konkurensi: *Bounded-Buffer* (koordinasi produsen-konsumen via semafor `full`, `empty`, `mutex`), *Readers-Writers* (eksklusivitas penulis vs inklusivitas pembaca melalui semafor `rw_mutex`), dan *Dining-Philosophers* (pencegahan deadlock 5 filsuf menggunakan monitor bersyarat). Sistem operasi nyata menerapkan solusi teradaptasi: Windows memanfaatkan *dispatcher objects* (signaled vs nonsignaled), Linux mengandalkan kernel preemptive, *spinlocks*, dan bilangan bulat atomik `atomic_t`, POSIX menyediakan pustaka standar Pthreads, sedangkan Java mengintegrasikan monitor objek, method `synchronized`, dan mekanisme antrean *Entry Set* serta *Wait Set*.
- **Deadlock dan Metode Penanganannya**: Kebuntuan terjadi jika dan hanya jika empat syarat Coffman (*Mutual Exclusion, Hold and Wait, No Preemption, Circular Wait*) terpenuhi secara serentak, yang dimodelkan melalui Graf Alokasi Sumber Daya (*RAG*). Penanganan dilakukan melalui empat pilar: (1) *Prevention* dengan meniadakan minimal satu syarat Coffman (terutama penetapan urutan linier sumber daya untuk meniadakan *circular wait*), (2) *Avoidance* yang menjaga sistem selalu dalam *Safe State* menggunakan Algoritma Bankir ($O(m \times n^2)$), (3) *Detection* berbasis *Wait-for Graph* ($O(n^2)$) atau matriks permohonan, serta (4) *Recovery* melalui terminasi proses terhitung atau perebutan sumber daya (*preemption*) berperingkat dengan mitigasi *starvation*.

> [!important] Poin Kunci Bab 7
> 1. **Kondisi Balapan (*Race Condition*)**: Kerusakan integritas data akibat eksekusi konkuren tak terkoordinasi; dicegah dengan menjamin *Mutual Exclusion* pada *Critical Section*.
> 2. **Tiga Syarat CS**: *Mutual Exclusion* (hanya 1 proses di CS), *Progress* (pemilihan proses berikutnya tidak macet), dan *Bounded Waiting* (batas tunggu terhingga).
> 3. **Memory Barrier**: Solusi perangkat keras esensial pada prosesor modern untuk mencegah anomali *instruction reordering* pada algoritma sinkronisasi seperti Peterson.
> 4. **Instruksi Atomik Hardware**: `compare_and_swap()` (CAS) dan `test_and_set()` (TAS) menyediakan jaminan atomisitas level silikon untuk membangun primitif sinkronisasi.
> 5. **Nilai Negatif Semafor**: Pada implementasi tanpa busy waiting, besaran $|S \to \text{value}|$ menyatakan jumlah proses yang sedang terblokir di antrean tunggu semafor.
> 6. **Empat Syarat Coffman**: Deadlock $\iff$ *Mutual Exclusion* $\land$ *Hold and Wait* $\land$ *No Preemption* $\land$ *Circular Wait*.
> 7. **Algoritma Bankir**: Menjamin penghindaran deadlock dengan menguji ketersediaan urutan aman (*Safe Sequence*) sebelum mengabulkan alokasi sumber daya via rumus:
>    $$\text{Need}[i, j] = \text{Max}[i, j] - \text{Allocation}[i, j]$$
>    dengan kompleksitas komputasi $O(m \times n^2)$.
> 8. **Wait-for Graph vs RAG**: Pada sumber daya instans tunggal, keberadaan siklus pada graf tunggu menjadi syarat mutlak terjadinya deadlock ($O(n^2)$).

### Matriks Komparasi Mekanisme Konkurensi

| Mekanisme Konkurensi | Tingkatan Abstraksi | Tipe Penantian | Kelebihan Utama | Kelemahan Utama | Kasus Penggunaan Ideal |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **Instruksi Atomik (CAS/TAS)** | Perangkat Keras | Busy Waiting | Paling mendasar, performa silikon maksimal, bebas deadlock | Sangat rumit diprogram, pemborosan CPU | Membangun spinlock & struktur data bebas kunci (*lock-free*) |
| **Mutex Lock** | Sistem Operasi / Pustaka | Busy Waiting (Spinlock) / Sleep | Sederhana, antarmuka `acquire()` & `release()` jelas | Terbatas untuk proteksi biner, risiko priority inversion | Melindungi critical section pendek pada multiprosesor |
| **Counting Semaphore** | Sistem Operasi / Pustaka | Sleep-Wait (Antrean Blokir) | Mampu mengelola alokasi multi-instans sumber daya | Rawan kesalahan pemanggilan pemrogram (`wait`/`signal`) | Alokasi kolam sumber daya (*resource pool*) & Bounded-Buffer |
| **Monitor** | Bahasa Pemrograman | Antrean Kondisi (Monitored Sleep) | Mutual exclusion otomatis dijamin kompilator, sangat terstruktur | Hanya didukung bahasa tertentu, fleksibilitas lebih kaku | Sinkronisasi berorientasi objek (Java, C#) & Dining-Philosophers |

### Matriks Komparasi Pendekatan Penanganan Deadlock

| Pendekatan Penanganan | Mekanisme Inti | Kapan Diintervensi? | Overhead Performa | Utilisasi Sumber Daya | Kelemahan Utama |
| :--- | :--- | :--- | :---: | :---: | :--- |
| **Deadlock Ignorance (Ostrich)** | Mengabaikan masalah | Tidak pernah (reboot manual) | $O(0)$ (Nol) | Maksimal | Sistem macet total jika deadlock terjadi |
| **Deadlock Prevention** | Mengeliminasi salah satu dari 4 syarat Coffman | Statis saat perancangan sistem | Rendah | Rendah (Kaku) | Pemborosan sumber daya, potensi kelaparan |
| **Deadlock Avoidance (Banker)** | Menguji status aman (*Safe State*) sebelum alokasi | Dinamis pada setiap request | Sedang ($O(m \times n^2)$) | Sedang–Tinggi | Wajib mendeklarasikan klaim maksimum di awal (*a priori*) |
| **Detection & Recovery** | Melacak siklus graf / evaluasi matriks berkala | Reaktif setelah deadlock terdeteksi | Periodik ($O(m \times n^2)$) | Sangat Tinggi | Biaya rollback & terminasi proses mahal, risiko starvation |

### Kesimpulan Bab
Penguasaan Bab 7 membekali mahasiswa dengan fondasi kokoh dalam merekayasa program konkuren yang aman dan tangguh. Mahasiswa memahami batas antara proteksi perangkat keras tingkat rendah dengan abstraksi bahasa tingkat tinggi, mampu merancang koordinasi thread bebas anomali balapan (*race condition*), serta memiliki kompetensi analitis dalam mendiagnosis, mencegah, dan memitigasi kebuntuan (*deadlock*) pada arsitektur sistem operasi modern.

---

## 6. Peta Konsep

```mermaid
mindmap
  root((Sinkronisasi dan Deadlock))
    Masalah Critical Section
      Kondisi Balapan Race Condition
      Tiga Kriteria Mutlak Solusi
      Solusi Peterson Perangkat Lunak
      Kegagalan Penataan Ulang Instruksi
      Penghalang Memori Memory Barrier
    Mekanisme Konkurensi
      Instruksi Atomik Hardware CAS
      Variabel Atomik Bebas Kunci
      Kunci Mutex dan Spinlock
      Semafor Antrean Tanpa Menunggu
      Monitor dan Variabel Kondisi
      Masalah Kelangsungan Hidup Liveness
      Protokol Pewarisan Prioritas
    Kasus Sinkronisasi Klasik
      Masalah Penyangga Terbatas
      Masalah Pembaca Penulis Data
      Masalah Filsuf Meja Makan
      Objek Dispatcher Kernel Windows
      Preemptive Spinlock Kernel Linux
      Pustaka Standar POSIX Pthreads
      Antrean Entry Wait Set Java
    Deadlock dan Penanganannya
      Empat Syarat Perlu Coffman
      Graf Alokasi Sumber Daya
      Pencegahan Eliminasi Syarat Coffman
      Penghindaran Status Aman Terdefinisi
      Algoritma Bankir Multi Instans
      Deteksi Graf Tunggu Siklus
      Pemulihan Terminasi Preemption Korban
```

> [!tip] **Cara Membaca Peta Konsep**
> Peta konsep di atas mengorganisasikan **Bab 7: Sinkronisasi Proses – Synchronization Tools dan Deadlock** ke dalam empat kuadran terpadu searah jarum jam: (1) **Masalah Critical Section** (akar permasalahan konkurensi, solusi Peterson, dan penanganan reordering via memory barrier), (2) **Mekanisme Konkurensi** (spektrum alat dari instruksi silikon CAS/TAS hingga monitor dan protokol pewarisan prioritas), (3) **Kasus Sinkronisasi Klasik** (aplikasi pada tiga masalah komputasi klasik serta implementasi nyata pada kernel Windows, Linux, POSIX, dan Java), serta (4) **Deadlock dan Penanganannya** (empat syarat Coffman, pemodelan RAG, algoritma keselamatan Bankir, deteksi graf tunggu, dan strategi pemulihan sistem).

---

## 7. Catatan Terkait & Jejaring Pengetahuan

- [[#📚 Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)|Bab 1: Pengantar Sistem Operasi (Introduction to Operating Systems)]]
- [[#📚 Bab 2: Struktur Sistem Operasi (Operating-System Structures)|Bab 2: Struktur Sistem Operasi (Operating-System Structures)]]
- [[#📚 Bab 3: Manajemen Proses (Processes)|Bab 3: Manajemen Proses (Processes)]]
- [[#📚 Bab 4: Thread dan Konkurensi (Threads & Concurrency)|Bab 4: Thread dan Konkurensi (Threads & Concurrency)]]
- [[#📚 Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)|Bab 5: Manajemen Proses - Penjadwalan CPU (CPU Scheduling)]]
- [[#📚 Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)|Bab 6: Manajemen Proses - Penjadwalan Proses (Process & Advanced Scheduling)]]
- [[Sesi UTS_KDJK|Catatan Komunikasi Data dan Jaringan Komputer]]
- [[AI|Catatan Kecerdasan Buatan]]
- [[Sesi UTS_Analgor|Catatan Analisis Algoritme]]
