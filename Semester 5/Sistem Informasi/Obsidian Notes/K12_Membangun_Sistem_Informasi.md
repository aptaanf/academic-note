---
title: "Building Information Systems"
course: "Sistem Informasi"
meeting: "K12"
tags:
  - course/sistem-informasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-10
---

# K12: Building Information Systems (Membangun Sistem Informasi)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K11_Peningkatan_Pengambilan_Keputusan|K11: Peningkatan Pengambilan Keputusan]] | **Index Matkul:** [[K1-K7|K1-K7: Sistem Informasi]] | **Selanjutnya:** [[K14_Manajemen_Proyek_dan_Sistem_Global|K14: Manajemen Proyek & Sistem Global]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-12 membedah seluruh siklus dan strategi **Pembangunan Sistem Informasi (*Building Information Systems*)** di dalam organisasi modern. Pembahasan dimulai dari empat spektrum perubahan organisasi berbasis TI (*automation, rationalization, business process redesign, paradigm shifts*) serta langkah sistematis **Business Process Management (BPM)**. Selanjutnya dibahas enam aktivitas inti proses pengembangan sistem (*systems analysis, systems design, programming, testing, conversion, production & maintenance*), perspektif rekayasa perangkat lunak (*Waterfall, V-Model, Agile/Scrum, Evolutionary Strategy*), metodologi pemodelan terstruktur (**DFD, ERD, Data Dictionary, Structure Chart**) versus **Object-Oriented Development**, metode pembangunan alternatif (**SDLC Tradisional, Prototyping, Software Packages/SaaS, & Outsourcing** beserta analisis *Total Cost of Ownership* tersembunyi), hingga pendekatan modern era digital (**RAD, JAD, Automated Testing, DevOps CI/CD, Low-Code/No-Code, & Mobile/Responsive Web Design**).

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Perubahan Organisasi & Business Process Management (BPM)|1. Perubahan Organisasi & Business Process Management (BPM)]]
>   - [[#1.1 Studi Kasus Pembuka Vinci Energies & Empat Spektrum Perubahan|1.1 Studi Kasus Pembuka Vinci Energies & Empat Spektrum Perubahan]]
>   - [[#1.2 Business Process Redesign, BPM, & Kasus Tommy Hilfiger|1.2 Business Process Redesign, BPM, & Kasus Tommy Hilfiger]]
> - [[#2. Aktivitas Inti Proses Pengembangan Sistem|2. Aktivitas Inti Proses Pengembangan Sistem]]
>   - [[#2.1 Systems Analysis & Systems Design (Spesifikasi & Trade-Off)|2.1 Systems Analysis & Systems Design (Spesifikasi & Trade-Off)]]
>   - [[#2.2 Programming, Testing, Conversion, & Production/Maintenance|2.2 Programming, Testing, Conversion, & Production/Maintenance]]
>   - [[#2.3 Perspektif Rekayasa Perangkat Lunak: Waterfall, V-Model, & Agile|2.3 Perspektif Rekayasa Perangkat Lunak: Waterfall, V-Model, & Agile]]
> - [[#3. Metodologi Pemodelan & Perancangan Sistem|3. Metodologi Pemodelan & Perancangan Sistem]]
>   - [[#3.1 Metodologi Terstruktur: DFD, ERD, & Structure Chart|3.1 Metodologi Terstruktur: DFD, ERD, & Structure Chart]]
>   - [[#3.2 Pengembangan Berorientasi Objek (Object-Oriented Development)|3.2 Pengembangan Berorientasi Objek (Object-Oriented Development)]]
> - [[#4. Metode Alternatif Pembangunan Sistem Informasi|4. Metode Alternatif Pembangunan Sistem Informasi]]
>   - [[#4.1 Traditional Systems Life Cycle & Prototyping|4.1 Traditional Systems Life Cycle & Prototyping]]
>   - [[#4.2 Application Software Packages, SaaS, & Outsourcing (TCO)|4.2 Application Software Packages, SaaS, & Outsourcing (TCO)]]
> - [[#5. Pendekatan Modern Era Digital: RAD, DevOps, Low-Code, & Mobile|5. Pendekatan Modern Era Digital: RAD, DevOps, Low-Code, & Mobile]]
>   - [[#5.1 RAD, JAD, Agile, Automated Testing, & DevOps CI/CD|5.1 RAD, JAD, Agile, Automated Testing, & DevOps CI/CD]]
>   - [[#5.2 Low-Code/No-Code & Mobile Application Development|5.2 Low-Code/No-Code & Mobile Application Development]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Perubahan Organisasi & Business Process Management (BPM)

### 1.1 Studi Kasus Pembuka Vinci Energies & Empat Spektrum Perubahan

Membangun sistem informasi baru bukan sekadar persoalan teknis perangkat lunak, melainkan bentuk **perubahan organisasi terencana (*IT-enabled organizational change*)**.

- **Studi Kasus Pembuka (*Vinci Energies Builds a New Mobile Employee Time Sheet App*):**
  - **Masalah:** Perusahaan jasa rekayasa dan energi yang tumbuh cepat dengan struktur organisasi berbasis proyek dan tersebar secara geografis menghadapi ketidakefisienan proses pelaporan jam kerja (*timesheet*) manual.
  - **Solusi:** Memilih solusi sistem terintegrasi, memantau proyek, dan **mendesain ulang proses pelaporan *timesheet*** menggunakan **SAP S/4HANA** serta **SAP Cloud Platform** untuk melahirkan aplikasi seluler **MOBTIME** pada ponsel pintar dan tablet.
  - **Signifikansi:** Mendemonstrasikan langkah merancang sistem baru sekaligus menegaskan bahwa perancangan ulang proses bisnis merupakan bagian tak terpisahkan dari pembangunan sistem informasi.

Terdapat **empat jenis perubahan organisasi struktural** berbasis TI yang memiliki spektrum risiko dan imbal hasil (*risk vs return*) berbeda:
1. **Otomasi (*Automation*):** Menggunakan komputer untuk membantu karyawan menjalankan tugas yang sudah ada lebih cepat dan efisien (menggantikan tugas manual). Risiko rendah, imbal hasil relatif rendah.
2. **Rasionalisasi Prosedur (*Rationalization of Procedures*):** Merampingkan *standard operating procedures* (SOP) dengan menghapus kemacetan agar otomatisasi berjalan mulus—sering menjadi bagian program peningkatan kualitas berkelanjutan seperti **Total Quality Management (TQM)** dan **Six Sigma**.
3. **Desain Ulang Proses Bisnis (*Business Process Redesign*):** Menganalisis, menyederhanakan, dan merombak alur kerja secara radikal—menggabungkan langkah kerja dan menghilangkan pengulangan (*eliminating repetition*).
4. **Pergeseran Paradigma (*Paradigm Shifts*):** Memikirkan ulang hakikat bisnis, merumuskan model bisnis baru, dan mengubah bentuk dasar organisasi. Risiko tertinggi, namun potensi imbal hasilnya paling besar.

![[si-k12-organizational-change-risk-reward-01.png]]

**Analisis Teknis Grafik (`Figure 13.1 Organizational Change Carries Risks and Rewards`):**
- **Sumbu Vertikal (`RISK`) & Horizontal (`RETURN`):** Kuadran menampilkan empat busur konsentris dari pojok kiri bawah (`Low Risk / Low Return`) menuju luar (`High Risk / High Return`) dengan urutan: **Automation** $\rightarrow$ **Rationalization** $\rightarrow$ **Redesign** $\rightarrow$ **Paradigm shifts**.
- **Implikasi Teknis:** Proyek *Business Process Redesign* dan *Paradigm Shifts* sering gagal bukan karena teknologinya, melainkan karena kurangnya manajemen perubahan (*inadequate change management*) terhadap resistensi manusia dan budaya organisasi.

### 1.2 Business Process Redesign, BPM, & Kasus Tommy Hilfiger

**Business Process Management (BPM)** menyediakan beragam perangkat dan metodologi untuk menganalisis, merancang, serta mengoptimalkan proses bisnis berkelanjutan melalui **lima langkah baku**:
1. Mengidentifikasi proses yang perlu diubah (*Identify processes for change*).
2. Menganalisis proses yang berjalan saat ini (*Analyze existing processes*).
3. Merancang proses baru (*Design the new process*).
4. Mengimplementasikan proses baru (*Implement the new process*).
5. Melakukan pengukuran berkelanjutan (*Continuous measurement*).

Perangkat lunak BPM (*Tools for BPM*) membantu tim mendokumentasikan proses eksisting dan menemukan inefisiensi, memodelkan proses perbaikan, menegakkan aturan bisnis otomatis, mengintegrasikan sistem yang ada, memverifikasi peningkatan proses, serta mengukur dampaknya terhadap indikator kinerja utama (*KPI*).

- **Kasus Diskusi (*Interactive Session: Organizations – Tommy Hilfiger Transforms Its Wholesale Sales Process with Digital Showrooms*):** Mengganti proses pemesanan grosir konvensional berbiaya tinggi dan lambat dengan *digital showrooms* terintegrasi sehingga mempercepat siklus pemesanan koleksi ritel, meminimalkan kesalahan sampel fisik, dan memangkas biaya operasional.

![[si-k12-as-is-bookstore-process-02.png]]

**Analisis Teknis Alur (`Figure 13.2 As-is Business Process for Purchasing a Book from a Physical Bookstore`):**
- **Diagram Swimlane Dua Aktor (`Customer` vs `Clerk`):** Proses berawal saat pelanggan ke toko, mencari rak, dan mengecek ketersediaan buku. Jika tidak tersedia (`No`), petugas mencari ulang (`Clerk searches`), menanyakan opsi pemesanan (`Inquire about ordering`), melakukan *Place order* $\rightarrow$ *Receive book* $\rightarrow$ *Notify customer*, lalu pelanggan harus kembali ke toko (*Return to store*) sebelum membeli dan membawa pulang buku—melibatkan banyak langkah manual, perjalanan berulang, dan potensi pembatalan ke toko lain.

![[si-k12-redesigned-online-book-process-03.png]]

**Analisis Teknis Alur (`Figure 13.3 Redesigned Process for Purchasing a Book Online`):**
- **Alur Terpangkas & Terotomasi:** Pelanggan langsung mengakses toko daring (*Access online bookstore*) $\rightarrow$ mencari katalog (*Search online catalog*) $\rightarrow$ memeriksa ketersediaan (`Book available?`) $\rightarrow$ memasukkan pesanan dan pembayaran (*Enter order and payment data*) $\rightarrow$ menerima buku via pos (*Receive book in mail*). Jika stok kosong (`No`), pelanggan langsung memilih toko daring lain dalam hitungan detik—menghilangkan peran perantara *clerk* dan memangkas waktu tunggu proses.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Aktivitas Inti Proses Pengembangan Sistem|Selanjutnya: 2. Aktivitas Inti Pengembangan Sistem]]

---

## 2. Aktivitas Inti Proses Pengembangan Sistem

### 2.1 Systems Analysis & Systems Design (Spesifikasi & Trade-Off)

**Pengembangan sistem (*systems development*)** adalah rangkaian aktivitas terstruktur untuk menghasilkan solusi sistem informasi terhadap masalah atau peluang organisasi (**Figure 13.4** & **Table 13.2**), yang diawali oleh dua fase fundamental:

![[si-k12-systems-development-process-04.png]]

1. **Analisis Sistem (*Systems Analysis*):** Analisis atas masalah yang akan diselesaikan oleh sistem baru, meliputi:
   - Mendefinisikan masalah (*defining the problem*), mengidentifikasi akar penyebab (*identifying causes*), serta merumuskan alternatif solusi (*specifying solutions*).
   - Melakukan **studi kelayakan (*feasibility study*)** (teknis, ekonomi, dan operasional) dan menyusun **laporan proposal sistem (*systems proposal report*)**.
   - **Mengidentifikasi kebutuhan informasi (*identifying information requirements*):** Menentukan siapa membutuhkan informasi apa, di mana, kapan, dan bagaimana. Kesalahan pada tahap analisis kebutuhan merupakan **penyebab utama kegagalan sistem dan pembengkakan biaya pengembangan**.
2. **Perancangan Sistem (*Systems Design*):** Merumuskan spesifikasi teknis (arsitektural maupun terperinci) yang akan mewujudkan fungsi hasil tahap analisis, mencakup seluruh komponen **manajerial, organisasional, dan teknologis** serta menimbang berbagai ***trade-offs*** desain.
   - **Perancangan Arsitektural (*Architectural Systems Design*):** Menetapkan komponen utama sistem dan interaksinya dalam konteks organisasi/lingkungan yang lebih luas, menunjukkan dukungan lingkungan yang dibutuhkan, dan memfasilitasi diskusi *trade-offs* antar-desain alternatif melalui diagram visual (*"a picture is worth a thousand words"*).
   - **Peran Pengguna Akhir (*End Users*):** Kebutuhan pengguna menggerakkan perancangan sistem; **kurangnya keterlibatan pengguna dalam upaya desain adalah penyebab besar kegagalan sistem**.

| Kategori Spesifikasi (*Table 13.1*) | Rincian Komponen Perancangan Sistem |
| :--- | :--- |
| **Output & Input** | *Output*: Medium, konten, waktu. *Input*: Sumber asal (*origins*), aliran, dan mekanisme entri data. |
| **User Interface & Database** | *UI*: Kesederhanaan, efisiensi, logika, umpan balik, penanganan galat. *Database*: Model data logis, kebutuhan volume/kecepatan, organisasi berkas, spesifikasi rekaman. |
| **Processing, Manual, & Controls** | *Processing*: Kalkulasi, modul program, laporan, waktu keluaran. *Manual*: Aktivitas, pelaku, waktu, cara, lokasi. *Controls*: Kontrol input (karakter, batas, kewajaran), proses, output, dan prosedural. |
| **Security & Documentation** | *Security*: Kontrol akses, rencana bencana (*catastrophe plans*), *audit trails*. *Documentation*: Dokumentasi operasi, sistem, dan pengguna. |
| **Conversion, Training, & Org. Changes** | *Conversion*: Transfer berkas, prosedur baru, metode uji, *cutover*. *Training*: Teknik, modul, fasilitas pelatihan. *Organizational Changes*: Desain ulang tugas, jabatan, proses, struktur, dan relasi pelaporan. |

### 2.2 Programming, Testing, Conversion, & Production/Maintenance

3. **Pemrograman (*Programming*):** Menerjemahkan spesifikasi desain menjadi kode program perangkat lunak yang dapat dieksekusi.
4. **Pengujian (*Testing*):** Memastikan sistem menghasilkan keluaran yang benar sebelum beroperasi, berlandaskan **rencana uji (*test plan*)** dan tiga tingkatan pengujian:
   - **Unit Testing:** Menguji setiap program/modul dalam sistem secara terpisah.
   - **System Testing:** Menguji berfungsinya seluruh sistem sebagai satu kesatuan terintegrasi.
   - **Acceptance Testing:** Memastikan sistem siap dipakai pada lingkungan produksi oleh pengguna akhir.

![[si-k12-sample-test-plan-08.png]]

**Analisis Teknis Tabel (`Figure 13.5 A Sample Test Plan to Test a Record Change`):**
- **Struktur Matriks Uji:** Untuk prosedur *Address and Maintenance "Record Change Series"* (`Test Series 2`), setiap kasus uji (`2.1` s.d. `2.6`) mendefinisikan *Condition Tested*, *Special Requirements*, *Expected Results* (mis. `Not allowed` saat mengubah *key field* rekaman yang ada, `"Invalid key"` pada rekaman tak ada, `"Deleted"` pada rekaman terhapus), *Output On* (`Transaction file`), dan *Next Screen* (`V45`).

5. **Konversi (*Conversion / Cutover*):** Proses beralih dari sistem lama ke sistem baru, membutuhkan pelatihan pengguna akhir serta finalisasi dokumentasi teknis dan pengguna, melalui **empat strategi utama**:
   - **Parallel Strategy:** Sistem lama dan baru dijalankan bersamaan hingga sistem baru terbukti andal (paling aman, tetapi biaya operasi ganda).
   - **Direct Cutover:** Sistem lama dimatikan seketika pada tanggal tertentu dan langsung diganti sistem baru (paling berisiko bila ada bug fatal).
   - **Pilot Study:** Sistem baru diujicobakan pada satu bagian organisasi/cabang terbatas sebelum diterapkan menyeluruh.
   - **Phased Approach:** Sistem baru diperkenalkan secara bertahap menurut fungsi atau unit organisasi.
6. **Produksi dan Pemeliharaan (*Production and Maintenance*):** Sistem ditinjau secara berkala (termasuk melalui dokumen **audit pasca-implementasi / *post-implementation audit***) untuk menilai perlunya revisi. **Maintenance** mencakup perubahan pada perangkat keras, perangkat lunak, dokumentasi, maupun prosedur untuk memperbaiki galat, memenuhi kebutuhan baru, atau meningkatkan efisiensi pemrosesan.

### 2.3 Perspektif Rekayasa Perangkat Lunak: Waterfall, V-Model, & Agile

Slide perkuliahan melengkapi model siklus hidup di atas dengan prinsip rekayasa perangkat lunak modern:

![[si-k12-waterfall-cost-of-change-05.png]]

**Analisis Teknis Diagram (`Waterfall & Biaya Perbaikan Masalah`):**
- **Alur Kaskade Berurutan:** *Inception* (menghasilkan *requirements*) $\rightarrow$ *Definition* (*specification*) $\rightarrow$ *Arch. Des* (*architecture*) $\rightarrow$ *Detail Des* (*module specs*) $\rightarrow$ *Code* (*modules*) $\rightarrow$ *Integration* (*system*) $\rightarrow$ *Operation*.
- **Hukum Biaya Cacat:** Semakin awal suatu masalah dibuat dan semakin terlambat masalah itu ditemukan, **semakin mahal biaya perbaikannya** (*the earlier problem created, the later discovered, the more costly to repair*).

![[si-k12-v-model-discover-problems-06.png]]

**Analisis Teknis Diagram (`V-Model: When do you discover problems?`):**
- **Korespondensi Verifikasi & Validasi:** Sisi kiri (*Initiation / Requirements* $\rightarrow$ *Design* $\rightarrow$ *Coding*) berpasangan horizontal dengan sisi kanan (*Unit testing* $\leftrightarrow$ *Coding*; *Integration* $\leftrightarrow$ *Design*; *Acceptance tests* $\leftrightarrow$ *Requirements*). Cacat pada fase *Requirements* baru terungkap di *Acceptance tests* setelah rentang `time` paling panjang, yang menjelaskan tingginya biaya perbaikan jika tidak diverifikasi sejak dini.

![[si-k12-agile-scrum-lifecycle-07.png]]

**Analisis Teknis Siklus (`The Agile Process`):**
- **Tiga Fase Utama:** *Pre-game staging Sprint* (*Vision* $\rightarrow$ *Product Backlog*), *Development Sprints* (*Sprint Planning* $\rightarrow$ *Sprint Backlog* $\rightarrow$ siklus *Daily Scrum 24h* dalam iterasi *30d* menghasilkan *Increment* $\rightarrow$ *Sprint Review*), dan *Release Sprint* (*Product*).
- **Strategy & Inertia vs Evolutionary Strategy (Tom Gilb, 1988):** Pendekatan kaku yang langsung mengklaim `'it is done'!` sering meleset dari sasaran (*Objective 1st/2nd year*), sedangkan **Evolutionary Strategy** menerapkan *continuous monitoring and evaluation* untuk menyesuaikan arah (*revised course towards new objectives*) secara bertahap.

> [!navigasi] Navigasi Subbab
> [[#1. Perubahan Organisasi & Business Process Management (BPM)|Sebelumnya: 1. Perubahan Organisasi & BPM]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Metodologi Pemodelan & Perancangan Sistem|Selanjutnya: 3. Metodologi Pemodelan & Perancangan]]

---

## 3. Metodologi Pemodelan & Perancangan Sistem

Suatu metodologi mengintegrasikan seperangkat alat dan teknik di bawah perspektif/filosofi tertentu, dengan tingkat preskriptivitas berkisar dari model **"Cookbook"** yang sangat terstruktur langkah demi langkah (seperti **SSADM, MASCOT, SAD**) hingga model **"Toolbox"** yang fleksibel (**Multiview, OOSE/RUP**), di samping puluhan model dan notasi lain seperti **UML, JSD, DSDM, Spiral, Extreme Programming, Petri Nets, VDM, Z**. Dua paradigma utama pemodelan pada bab ini adalah **Metodologi Terstruktur** dan **Pengembangan Berorientasi Objek**.

### 3.1 Metodologi Terstruktur: DFD, ERD, & Structure Chart

**Metodologi terstruktur (*structured methodologies*)** bersifat langkah demi langkah (*step-by-step*), progresif, **berorientasi proses (*process-oriented*)**, dan **memisahkan data dari proses** secara tegas. Perangkat utamanya meliputi:

1. **Data Flow Diagram (DFD):** Model grafis logis yang merepresentasikan komponen proses sistem serta aliran data di antara proses, entitas eksternal, dan penyimpanan data (*data stores*).
2. **Entity-Relationship Diagram (ERD):** Memodelkan entitas data utama (objek/konsep) beserta atribut dan relasi kardinalitas antarentitas.
3. **Data Dictionary:** Mendefinisikan isi rinci setiap aliran data dan *data store* di dalam DFD.
4. **Process Specifications:** Menjelaskan logika transformasi data pada proses tingkat paling bawah (primitif) di DFD.
5. **Structure Chart:** Bagan hierarkis *top-down* yang memetakan modul program pada tiap tingkat desain dan hubungannya dalam struktur program keseluruhan.

![[si-k12-data-flow-diagram-registration-09.png]]

**Analisis Teknis Diagram (`Figure 13.6 Data Flow Diagram for Mail-in University Registration System`):**
- **Empat Simbol Baku:** Entitas eksternal (`Student` kotak merah muda), proses bernomor (`1.0 Verify availability`, `2.0 Enroll student`, `3.0 Confirm registration` kotak biru membulat), penyimpanan data (`Course file`, `Student master file` garis putus-putus terbuka), dan panah aliran data.
- **Alur Data:** `Student` mengirim *Requested courses* ke `1.0` yang mengecek *Open courses* dari `Course file`. Hasil *Accepted/rejected-selections* masuk ke `2.0` untuk memperbarui *Course enrollment* ke `Course file` sekaligus mengambil *Course details* serta menulis *Student details* ke `Student master file`, lalu data *Registration* menuju `3.0` untuk menerbitkan *Confirmation letter* kembali ke `Student`.

![[si-k12-er-diagram-company-10.png]]

**Analisis Teknis Skema (`Figure 9.1 The ER Conceptual Schema Diagram for the COMPANY Database`):**
- **Entitas & Relasi Kardinalitas:** Memetakan empat entitas (`EMPLOYEE, DEPARTMENT, PROJECT, DEPENDENT`—entitas lemah bergaris ganda) beserta relasi: `WORKS_FOR` ($N:1$), `MANAGES` ($1:1$ dengan atribut `Start_date`), `CONTROLS` ($1:N$), `WORKS_ON` ($M:N$ dengan atribut `Hours`), `SUPERVISION` (relasi rekursif $1:N$ *Supervisor–Supervisee*), dan `DEPENDENTS_OF` ($1:N$).

![[si-k12-structure-chart-payroll-11.png]]

**Analisis Teknis Bagan (`Figure 13.7 High-level Structure Chart for a Payroll System`):**
- **Dekomposisi Modular Top-Down:** Modul akar `Process payroll` dipecah menjadi tiga modul tingkat menengah (`Get valid inputs`, `Calculate pay`, `Write outputs`), yang masing-masing dipecah lagi menjadi enam modul kerja terperinci: `Get inputs`, `Validate inputs`, `Calculate gross pay`, `Calculate net pay`, `Update master file`, dan `Write checks, reports, and output files`.

### 3.2 Pengembangan Berorientasi Objek (Object-Oriented Development)

Berbeda dari metodologi terstruktur yang memisahkan data dan proses, **pengembangan berorientasi objek (*object-oriented development*)** menjadikan **Objek (*Object*)** sebagai unit dasar analisis dan desain:
- Setiap objek **menggabungkan data sekaligus proses/operasi (*methods*)** yang bekerja pada data tersebut; data hanya boleh diakses oleh operasi milik objek itu sendiri (*encapsulation*).
- Pemodelan berorientasi objek bertumpu pada konsep **Kelas (*Class*)** dan **Pewarisan (*Inheritance*)**: objek merupakan anggota kelas tertentu dan dapat mewarisi struktur atribut serta perilaku (*behaviors*) dari kelas induk (*ancestor class*) yang lebih umum.
- Pendekatan ini lebih **iteratif dan inkremental** (*systems analysis* mengidentifikasi objek dari interaksi pengguna-sistem $\rightarrow$ *design* memetakan perilaku/hierarki kelas $\rightarrow$ *implementation* memakai ulang kelas dari pustaka kelas yang ada), sehingga berpotensi **menekan waktu dan biaya pengembangan** melalui sifat dapat digunakan ulang (*reusable*).

![[si-k12-class-inheritance-12.png]]

**Analisis Teknis Diagram (`Figure 13.8 Class and Inheritance`):**
- **Superclass `Employee`:** Mendefinisikan atribut umum (`id, name, address, dateHired, position`) dan operasi bersama (`pay`).
- **Tiga Subclass Turunan:** `Salaried` (menambah `annualSalary, bonus` dan `calcBonus`), `Hourly` (menambah `hourlyRate, overtimeRate` dan `calcOvertime`), serta `Temporary` (menambah `dailyRate, ytdHours` dan `determinePermEligibility`). Panah ke atas menandakan ketiganya mewarisi seluruh atribut dan metode `Employee`.

> [!navigasi] Navigasi Subbab
> [[#2. Aktivitas Inti Proses Pengembangan Sistem|Sebelumnya: 2. Aktivitas Inti Pengembangan Sistem]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Metode Alternatif Pembangunan Sistem Informasi|Selanjutnya: 4. Metode Alternatif Pembangunan]]

---

## 4. Metode Alternatif Pembangunan Sistem Informasi

### 4.1 Traditional Systems Life Cycle & Prototyping

1. **Siklus Hidup Sistem Tradisional (*Traditional Systems Life Cycle / Waterfall*):** Metode tertua dengan pendekatan bertahap formal di mana satu tahap harus selesai sepenuhnya sebelum tahap berikutnya dimulai. Memiliki pembagian kerja formal antara pengguna akhir dan spesialis TI serta penekanan kuat pada spesifikasi formal dan dokumentasi tertulis. Masih dipakai untuk sistem berskala besar yang sangat kompleks, namun cenderung **mahal, memakan waktu lama, dan tidak fleksibel**.

![[si-k12-traditional-sdlc-waterfall-13.png]]

**Analisis Teknis Diagram (`Figure 13.9 The Traditional Systems Development Life Cycle`):**
- **Enam Anak Tangga Sekuensial:** *Systems Analysis* $\rightarrow$ *System Design* $\rightarrow$ *Programming* $\rightarrow$ *Testing* $\rightarrow$ *Conversion* $\rightarrow$ *Production and Maintenance* dengan aliran satu arah menurun tanpa panah balik langsung antar-tahap jauh.

2. **Pembuatan Prototipe (*Prototyping*):** Membangun sistem eksperimental secara cepat dan murah untuk dievaluasi langsung oleh pengguna akhir; **prototipe** merupakan versi awal sistem yang sudah bekerja dan setelah disetujui menjadi templat sistem final. Empat langkahnya: *Identify user requirements* $\rightarrow$ *Develop initial prototype* $\rightarrow$ *Use prototype* $\rightarrow$ *Revise and enhance prototype*.
   - **Kelebihan:** Sangat efektif saat terdapat ketidakpastian atas kebutuhan atau solusi desain, banyak dipakai untuk merancang antarmuka pengguna (*UI*), serta lebih akurat memenuhi kebutuhan pengguna akhir.
   - **Kelemahan:** Berisiko melewatkan langkah esensial dokumentasi dan pengujian penuh, serta sering tidak mampu menampung volume data atau jumlah pengguna berskala besar.

![[si-k12-prototyping-process-14.png]]

**Analisis Teknis Alur (`Figure 13.10 The Prototyping Process`):**
- **Loop Iteratif 4 Langkah:** *Step 1* (`Identify basic requirements`) $\rightarrow$ *Step 2* (`Develop a working prototype`) $\rightarrow$ *Step 3* (`Use the prototype`) $\rightarrow$ gerbang keputusan `User satisfied?`. Jika `NO`, masuk ke *Step 4* (`Revise and enhance the prototype`) lalu berulang ke *Step 3* hingga `YES` menghasilkan `Operational prototype`.

### 4.2 Application Software Packages, SaaS, & Outsourcing (TCO)

- **Paket Perangkat Lunak Aplikasi & Layanan Perangkat Lunak (*Software Packages & SaaS*):** Menghemat waktu dan biaya pengembangan internal serta menyediakan fitur konfigurasi/kustomisasi. Analisis kebutuhan mengevaluasi kriteria fungsi, fleksibilitas, kemudahan penggunaan, kebutuhan sumber daya/basis data, upaya instalasi-pemeliharaan, dokumentasi, kualitas vendor, dan biaya melalui dokumen resmi **Request for Proposal (RFP)** yang dikirim ke para vendor kandidat.
- **Alih Daya (*Outsourcing*):** Terdiri atas penyedia *Cloud/SaaS* maupun vendor eksternal (*domestic outsourcing* untuk memperoleh keahlian/sumber daya tambahan, dan *offshore outsourcing* untuk penghematan biaya).
  - **Kelebihan:** Fleksibilitas dalam memenuhi kebutuhan TI organisasi.
  - **Kelemahan:** Membuka proses bisnis proprietari ke pihak ketiga dan munculnya **biaya tersembunyi (*hidden costs*)** seperti biaya seleksi vendor dan biaya transisi.

![[si-k12-offshore-outsourcing-tco-15.png]]

**Analisis Teknis Matriks (`Figure 13.11 Total Cost of Offshore Outsourcing`):**
- **Enam Kategori Biaya Tersembunyi pada Kontrak \$10.000.000:**
  1. *Vendor selection*: 0,02% (\$20.000) *Best Case* vs 2% (\$200.000) *Worst Case*.
  2. *Transition costs*: 2% (\$200.000) vs 3% (\$300.000).
  3. *Layoffs & retention*: 3% (\$300.000) vs 5% (\$500.000).
  4. *Lost productivity/cultural issues*: 3% (\$300.000) vs **27% (\$2.700.000)**.
  5. *Improving development processes*: 1% (\$100.000) vs 10% (\$1.000.000).
  6. *Managing the contract*: 6% (\$600.000) vs 10% (\$1.000.000).
- **Total Cost of Outsourcing (TCO):** Pada kontrak awal \$10.000.000, tambahan biaya *Best Case* mencapai **\$1.520.000 (+15,2% $\rightarrow$ total \$11.520.000)**, sedangkan pada *Worst Case* membengkak menjadi **\$5.700.000 (+57,0% $\rightarrow$ total \$15.700.000)**.

Formula perhitungan *Total Cost of Ownership* (TCO) pada proyek alih daya dirumuskan sebagai:

$$TCO_{\text{outsourcing}} = C_{\text{contract}} + \sum_{k=1}^{6} H_k, \qquad \%\Delta_{\text{hidden}} = \frac{\sum_{k=1}^{6} H_k}{C_{\text{contract}}} \times 100\%$$

*Keterangan:*
- $TCO_{\text{outsourcing}}$ : Total biaya kepemilikan riil proyek alih daya.
- $C_{\text{contract}}$ : Nilai kontrak dasar yang disepakati dengan vendor (misalnya \$10.000.000).
- $H_k$ : Komponen biaya tersembunyi ke-$k$ ($k = 1\dots 6$: seleksi vendor, transisi, PHK/retensi, penurunan produktivitas/budaya, perbaikan proses, dan pengelolaan kontrak).
- $\%\Delta_{\text{hidden}}$ : Persentase tambahan biaya tersembunyi di atas nilai kontrak dasar (15,2% hingga 57,0% pada kasus **Figure 13.11**).

> [!navigasi] Navigasi Subbab
> [[#3. Metodologi Pemodelan & Perancangan Sistem|Sebelumnya: 3. Metodologi Pemodelan & Perancangan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Pendekatan Modern Era Digital: RAD, DevOps, Low-Code, & Mobile|Selanjutnya: 5. Pendekatan Modern Era Digital]]

---

## 5. Pendekatan Modern Era Digital: RAD, DevOps, Low-Code, & Mobile

### 5.1 RAD, JAD, Agile, Automated Testing, & DevOps CI/CD

1. **Rapid Application Development (RAD):** Proses membangun sistem yang dapat bekerja dalam waktu sangat singkat melalui kombinasi prototyping, alat visual, dan komponen siap pakai.
2. **Joint Application Design (JAD):** Lokakarya terstruktur antara pengguna akhir dan spesialis sistem untuk mempercepat perumusan kebutuhan informasi dan desain awal sistem.
3. **Agile Development:** Berfokus pada pengiriman perangkat lunak berfungsi secara cepat dengan memecah proyek besar menjadi subproyek kecil (*sprints*) yang diselesaikan dalam jangka waktu singkat.
4. **Automated Software Testing:** Perangkat otomasi untuk menguji perangkat lunak, melaporkan hasil, dan membandingkannya dengan eksekusi pengujian terdahulu. (*Interactive Session: Technology – McAfee Turns to Automated Software Testing* menunjukkan bagaimana pemanfaatan *Worksoft Certify* mempercepat siklus rilis dan menekan cacat regresi pada sistem bisnis McAfee).
5. **DevOps (Continuous Integration / Continuous Delivery):** Strategi organisasional berlandaskan prinsip *agile* yang menyatukan kolaborasi tim pengembangan (*Dev*) dan operasi (*Ops*), mengotomasi alur pengiriman perangkat lunak, memangkas jarak waktu/upaya antara *development* dan *operations*, serta mengelola infrastruktur menggunakan kode (**Infrastructure-as-Code / IaC**).

![[si-k12-devops-ci-cd-loop-16.png]]

**Analisis Teknis Loop (`Continuous Integration / Continuous Delivery - DevOps`):**
- **Siklus Tak Terputus Delapan Fase:** Sisi **Dev** (*plan $\rightarrow$ code $\rightarrow$ build $\rightarrow$ test*) mengalir langsung ke sisi **Ops** (*release $\rightarrow$ deploy $\rightarrow$ operate $\rightarrow$ monitor*) dan kembali memberi umpan balik ke fase *plan* secara otomatis dan berkesinambungan.

### 5.2 Low-Code/No-Code & Mobile Application Development

- **Low-Code Development:** Mempercepat pembuatan aplikasi dengan penulisan kode manual seminimal mungkin melalui pemodelan visual di antarmuka grafis.
- **No-Code Development:** Menyediakan perangkat bawaan agar pengguna bisnis dapat membuat aplikasi tanpa menulis kode sama sekali; namun memiliki kelemahan berupa **keterbatasan fungsionalitas** dan risiko **pengguna membuat aplikasi tanpa pengawasan manajemen yang memadai** (*shadow IT*).
- **Pengembangan Aplikasi Seluler (*Mobile Application Development*):** Organisasi tidak lagi dapat mengabaikan kanal seluler dengan tiga pilihan arsitektur: **Mobile Websites**, **Mobile Web Apps**, dan **Native Apps**. Pengembangan seluler menghadapi kendala khusus berupa layar kecil, papan ketik ringkas, gestur *multitouch*, serta penghematan memori dan daya pemrosesan—yang diatasi antara lain melalui **Responsive Web Design** (situs web diprogram agar tata letaknya otomatis beradaptasi mengikuti ukuran layar perangkat komputasi pengguna).

> [!navigasi] Navigasi Subbab
> [[#4. Metode Alternatif Pembangunan Sistem Informasi|Sebelumnya: 4. Metode Alternatif Pembangunan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif Terpisah
> Arsip folder `Soal/` saat ini belum memuat berkas soal untuk materi **K12 (Building Information Systems)** (`Kuis 3`, `Kuis 4`, dan `Kuis 5` seluruhnya berisi materi K8 dan K11). Sesuai Protokol 02 mode *fallback*, latihan evaluasi bab ini disediakan dalam berkas HTML interaktif mandiri berisi **10 soal standar evaluasi bab** (4 Konsep & Terminologi, 4 Hitungan & Prosedural/Tracing, 2 Evaluasi Kasus & Desain).

![[K12_Membangun_Sistem_Informasi_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K12_Membangun_Sistem_Informasi_Soal.html`](../Soal/K12_Membangun_Sistem_Informasi_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Pendekatan Modern Era Digital: RAD, DevOps, Low-Code, & Mobile|Sebelumnya: 5. Pendekatan Modern Era Digital]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K12: Membangun Sistem Informasi</b>"]

    Root --> B1["<b>1. Perubahan Organisasi &amp; BPM</b>"]
    Root --> B2["<b>2. Proses Pengembangan Sistem</b>"]
    Root --> B3["<b>3. Metodologi Pemodelan</b>"]
    Root --> B4["<b>4. Metode Pembangunan Alternatif</b>"]
    Root --> B5["<b>5. Pendekatan Era Digital</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>4 Spektrum Perubahan TI</b><br/>- Automation &amp; Rationalization (TQM, Six Sigma)<br/>- Business Process Redesign &amp; Paradigm Shifts<br/>- Risiko &amp; imbal hasil naik sejajar tingkat perubahan"]
    B1 --> B1_2["<b>5 Langkah BPM</b><br/>- Identify -&gt; Analyze -&gt; Design -&gt; Implement -&gt; Measure<br/>- Kasus Vinci Energies (MOBTIME) &amp; Tommy Hilfiger<br/>- As-is fisik vs proses online terpangkas"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>6 Aktivitas Inti Pengembangan</b><br/>- Analysis (kelayakan &amp; kebutuhan) -&gt; Design (trade-off)<br/>- Programming -&gt; Testing (Unit, System, Acceptance)<br/>- Conversion (4 strategi) -&gt; Production &amp; Maintenance"]
    B2 --> B2_2["<b>Waterfall, V-Model, &amp; Agile</b><br/>- Cacat makin telat ditemukan makin mahal perbaikannya<br/>- V-Model pasangkan Requirements &lt;-&gt; Acceptance test<br/>- Evolutionary strategy (Tom Gilb) vs kaku"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Metodologi Terstruktur</b><br/>- Progresif &amp; memisahkan data dari proses<br/>- DFD (aliran data), ERD (relasi entitas), Data Dictionary<br/>- Process specs &amp; Structure chart top-down"]
    B3 --> B3_2["<b>Object-Oriented Development</b><br/>- Object gabungkan data + operasi dalam satu unit<br/>- Berbasis Class &amp; Inheritance (Employee -&gt; Salaried/Hourly)<br/>- Iteratif, reusable, &amp; hemat waktu/biaya"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>SDLC Tradisional &amp; Prototyping</b><br/>- SDLC Waterfall: formal, dokumentasi berat, kaku<br/>- Prototyping: 4 langkah iteratif cepat untuk UI/kebutuhan<br/>- Kelemahan prototipe: minim uji skala besar"]
    B4 --> B4_2["<b>Paket Perangkat Lunak &amp; Outsourcing</b><br/>- Evaluasi via RFP; Cloud/SaaS vs Domestic/Offshore<br/>- Hidden costs (seleksi, transisi, budaya, manajemen)<br/>- TCO kontrak $10M naik +15.2% hingga +57.0%"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>RAD, JAD, Agile, &amp; DevOps</b><br/>- RAD &amp; JAD percepat desain serta pembuatan sistem<br/>- Automated testing (McAfee) &amp; Agile sprints<br/>- DevOps CI/CD (plan-code-build-test-release-deploy-monitor)"]
    B5 --> B5_2["<b>Low-Code, No-Code, &amp; Mobile</b><br/>- Low-code visual vs No-code (risiko tanpa pengawasan)<br/>- Mobile websites, web apps, &amp; native apps<br/>- Responsive web design adaptif lintas ukuran layar"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[K1-K7|K1-K7: Sistem Informasi]]
