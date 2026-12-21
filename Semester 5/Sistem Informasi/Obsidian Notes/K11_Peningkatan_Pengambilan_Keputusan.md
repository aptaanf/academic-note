---
title: "Enhancing Decision Making"
course: "Sistem Informasi"
meeting: "K11"
tags:
  - course/sistem-informasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-10
---

# K11: Enhancing Decision Making (Peningkatan Pengambilan Keputusan)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K10_Mengelola_Pengetahuan_dan_Kecerdasan_Buatan|K10: Mengelola Pengetahuan & Kecerdasan Buatan]] | **Index Matkul:** [[K1-K7|K1-K7: Sistem Informasi]] | **Selanjutnya:** [[K12_Membangun_Sistem_Informasi|K12: Membangun Sistem Informasi]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-11 membahas bagaimana sistem informasi meningkatkan kualitas dan kecepatan pengambilan keputusan organisasi di seluruh tingkatan manajemen. Pembahasan meliputi tiga jenis keputusan (*structured, semistructured, unstructured*), empat tahap proses keputusan menurut Simon (*Intelligence, Design, Choice, Implementation*), peran manajerial klasik vs model perilaku (**10 Peran Mintzberg**), hambatan keputusan di dunia nyata (*information quality, management filters, organizational inertia & politics*), serta keputusan otomatis berkecepatan tinggi (*high-velocity automated decision making*). Selanjutnya dikaji ekosistem **Business Intelligence (BI)** dan **Business Analytics (BA)**—termasuk enam elemen lingkungan BI, kapabilitas analitik (*production/parameterized reports, dashboards, ad hoc query, drill-down, predictive analytics, Big Data, operational intelligence/IoT, GIS*), dukungan **DSS** (*what-if, sensitivity analysis, OLAP/pivot tables*), **ESS** (*Balanced Scorecard & BPM*), dan **Group Decision-Support Systems (GDSS)**.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Jenis Keputusan & Proses Pengambilan Keputusan|1. Jenis Keputusan & Proses Pengambilan Keputusan]]
>   - [[#1.1 Nilai Bisnis & Studi Kasus Pembuka Precision Agriculture|1.1 Nilai Bisnis & Studi Kasus Pembuka Precision Agriculture]]
>   - [[#1.2 Tiga Kategori Keputusan & Piramida Kebutuhan Informasi|1.2 Tiga Kategori Keputusan & Piramida Kebutuhan Informasi]]
>   - [[#1.3 Empat Tahap Proses Pengambilan Keputusan|1.3 Empat Tahap Proses Pengambilan Keputusan]]
> - [[#2. Peran Manajerial, Realitas Keputusan, & Otomasi Berkecepatan Tinggi|2. Peran Manajerial, Realitas Keputusan, & Otomasi Berkecepatan Tinggi]]
>   - [[#2.1 Model Klasik vs Perilaku & 10 Peran Manajerial Mintzberg|2.1 Model Klasik vs Perilaku & 10 Peran Manajerial Mintzberg]]
>   - [[#2.2 Hambatan Dunia Nyata & High-Velocity Automated Decision Making|2.2 Hambatan Dunia Nyata & High-Velocity Automated Decision Making]]
> - [[#3. Business Intelligence (BI) & Business Analytics (BA)|3. Business Intelligence (BI) & Business Analytics (BA)]]
>   - [[#3.1 Infrastruktur BI, Toolset Analitik, & Enam Elemen Lingkungan BI|3.1 Infrastruktur BI, Toolset Analitik, & Enam Elemen Lingkungan BI]]
>   - [[#3.2 Enam Kapabilitas Analitik BI & Laporan Produksi Fungsional|3.2 Enam Kapabilitas Analitik BI & Laporan Produksi Fungsional]]
>   - [[#3.3 Predictive Analytics, Big Data, Operational Intelligence, & GIS|3.3 Predictive Analytics, Big Data, Operational Intelligence, & GIS]]
> - [[#4. Konstituen Pengguna BI, DSS, ESS, & GDSS|4. Konstituen Pengguna BI, DSS, ESS, & GDSS]]
>   - [[#4.1 Power Users (Producers) vs Casual Users (Consumers)|4.1 Power Users (Producers) vs Casual Users (Consumers)]]
>   - [[#4.2 Dukungan Keputusan Semiterstruktur: DSS, Sensitivity Analysis, & OLAP|4.2 Dukungan Keputusan Semiterstruktur: DSS, Sensitivity Analysis, & OLAP]]
>   - [[#4.3 Dukungan Manajemen Senior: ESS, Balanced Scorecard, & BPM|4.3 Dukungan Manajemen Senior: ESS, Balanced Scorecard, & BPM]]
>   - [[#4.4 Group Decision-Support Systems (GDSS)|4.4 Group Decision-Support Systems (GDSS)]]
> - [[#5. Bagaimana SIM Membantu Pengembangan Karir|5. Bagaimana SIM Membantu Pengembangan Karir]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Jenis Keputusan & Proses Pengambilan Keputusan

### 1.1 Nilai Bisnis & Studi Kasus Pembuka Precision Agriculture

Nilai bisnis dari peningkatan kualitas pengambilan keputusan tidak hanya bersumber dari beberapa keputusan strategis bernilai miliaran rupiah, melainkan dari akumulasi perbaikan ratusan ribu keputusan operasional kecil setiap hari yang jika dijumlahkan menghasilkan nilai ekonomi tahunan sangat besar bagi perusahaan.

- **Studi Kasus Pembuka (*Big Data and the Internet of Things Drive Precision Agriculture*):**
  - **Masalah:** Pertumbuhan populasi global yang eksplosif menuntut peningkatan produksi pangan sekaligus membuka peluang adopsi teknologi baru di sektor pertanian.
  - **Solusi:** Mengidentifikasi teknologi tepat guna, mengembangkan perbaikan proses kerja petani, memasang sensor nirkabel **Internet of Things (IoT)** di lahan, memproses data masif melalui **supercomputer**, menjalankan perangkat lunak analitik (*analytic software*), serta mengirimkan wawasan langsung melalui tautan web ke petani (*Precision Agriculture Systems*).
  - **Signifikansi:** Membuktikan peran TI dan *business intelligence* membantu pelaku usaha kecil seperti petani meningkatkan efisiensi secara drastis hingga mentransformasi keseluruhan industri.

### 1.2 Tiga Kategori Keputusan & Piramida Kebutuhan Informasi

Keputusan organisasi diklasifikasikan berdasarkan tingkat keterstrukturan prosedurnya menjadi tiga tipe:

1. **Keputusan Tidak Terstruktur (*Unstructured Decisions*):** Keputusan yang menuntut penilaian (*judgment*), evaluasi, dan wawasan (*insight*) pengambil keputusan untuk memecahkan masalah karena belum ada prosedur baku yang disepakati. Umumnya diambil oleh **manajemen senior (*senior managers*)**.
2. **Keputusan Terstruktur (*Structured Decisions*):** Keputusan berulang dan rutin (*repetitive and routine*) dengan prosedur penanganan yang sudah pasti sehingga tidak perlu diperlakukan sebagai masalah baru setiap kali muncul. Umumnya diambil oleh **manajemen operasional (*operational managers*)** dan karyawan garis depan.
3. **Keputusan Semiterstruktur (*Semistructured Decisions*):** Keputusan ketika hanya sebagian masalah yang memiliki jawaban baku dari prosedur yang diterima, sedangkan sebagian lainnya tetap memerlukan penilaian manusia. Umumnya diambil oleh **manajemen menengah (*middle managers*)**.

![[si-k11-decision-making-groups-01.png]]

**Analisis Teknis Diagram (`Figure 12.1 Information Requirements of Key Decision-Making Groups in a Firm`):**
- **Struktur Piramida 3 Lapis:**
  - **Puncak — *Senior Management* (*Unstructured*):** Contoh keputusan meliputi menentukan masuk atau keluar dari suatu pasar, menyetujui anggaran modal (*capital budget*), serta menetapkan tujuan jangka panjang.
  - **Tengah — *Middle Management* (*Semistructured*):** Contoh keputusan meliputi merancang rencana pemasaran, menyusun anggaran departemen, dan merancang situs web korporat baru.
  - **Dasar — *Operational Management, Individual Employees and Teams* (*Structured*):** Contoh keputusan meliputi menentukan kelayakan lembur (*overtime eligibility*), mengisi ulang inventaris (*restock inventory*), menawarkan kredit ke pelanggan, dan menentukan penawaran khusus pelanggan.

### 1.3 Empat Tahap Proses Pengambilan Keputusan

Proses pengambilan keputusan berlangsung melalui empat tahapan berurutan yang memiliki mekanisme umpan balik (*feedback loop*):

1. **Inteligensi (*Intelligence*):** Menemukan, mengidentifikasi, dan memahami masalah yang terjadi di dalam organisasi (*What is the problem?*).
2. **Perancangan (*Design*):** Mengidentifikasi dan mengeksplorasi berbagai alternatif solusi yang mungkin untuk masalah tersebut (*What are the possible solutions?*).
3. **Pemilihan (*Choice*):** Memilih alternatif solusi terbaik dari kandidat yang tersedia (*What is the best solution?*).
4. **Implementasi (*Implementation*):** Menjalankan alternatif terpilih agar bekerja di lapangan serta terus memantau efektivitasnya (*Is the solution working? Can we make it work better?*).

![[si-k11-stages-decision-making-02.png]]

**Analisis Teknis Alur (`Figure 12.2 Stages in Decision Making`):**
- **Alur Utama & Loop Umpan Balik:** Panah vertikal menghubungkan *Intelligence* $\rightarrow$ *Design* $\rightarrow$ *Choice* $\rightarrow$ *Implementation*. Panah balik di sisi kanan memungkinkan pengambil keputusan kembali dari *Design* ke *Intelligence* (bila definisi masalah belum tepat), dari *Choice* ke *Design* (bila tidak ada opsi memadai), maupun dari *Implementation* ke *Choice* (bila eksekusi solusi tidak berjalan sesuai harapan).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Peran Manajerial, Realitas Keputusan, & Otomasi Berkecepatan Tinggi|Selanjutnya: 2. Peran Manajerial & Realitas Keputusan]]

---

## 2. Peran Manajerial, Realitas Keputusan, & Otomasi Berkecepatan Tinggi

### 2.1 Model Klasik vs Perilaku & 10 Peran Manajerial Mintzberg

Sistem informasi hanya mampu membantu **sebagian** dari peran yang dijalankan manajer karena karakteristik kerja manajerial di lapangan berbeda dari teori ideal:
- **Model Manajemen Klasik (*Classical Model of Management*):** Menggambarkan manajemen secara teratur dalam lima fungsi formal: *planning, organizing, coordinating, deciding,* dan *controlling*.
- **Model Perilaku Kontemporer (*Behavioral Models*):** Pengamatan empiris menunjukkan perilaku aktual manajer jauh lebih informal, kurang sistematis, lebih reaktif terhadap gangguan mendadak, kurang reflektif, dan tidak serapi model klasik.

Henry Mintzberg merumuskan **10 Peran Manajerial (*Mintzberg's 10 Managerial Roles*)** ke dalam tiga kategori:

| Kategori Peran | Daftar Peran Spesifik | Fokus Aktivitas Manajer |
| :--- | :--- | :--- |
| **1. Interpersonal Roles** | *Figurehead, Leader, Liaison* | Mewakili organisasi secara seremonial, memotivasi/memimpin bawahan, dan membangun jejaring penghubung lintas unit maupun eksternal. |
| **2. Informational Roles** | *Nerve center, Disseminator, Spokesperson* | Bertindak sebagai pusat saraf informasi, menyebarkan informasi relevan ke internal tim, dan menjadi juru bicara organisasi ke pihak luar. |
| **3. Decisional Roles** | *Entrepreneur, Disturbance handler, Resource allocator, Negotiator* | Menginisiasi perubahan/inovasi, menangani krisis mendadak, mengalokasikan anggaran/sumber daya, serta bernegosiasi dengan mitra atau serikat kerja. |

### 2.2 Hambatan Dunia Nyata & High-Velocity Automated Decision Making

Dalam praktiknya, investasi TI tidak selalu otomatis menghasilkan keputusan yang lebih baik karena tiga hambatan utama (*Real-World Decision Making*):
1. **Kualitas Informasi (*Information Quality*):** Keputusan berkualitas tinggi mensyaratkan data dan informasi yang akurat, lengkap (*completeness*), tepat waktu (*timeliness*), konsisten, dan transparan.
2. **Penyaringan Manajemen (*Management Filters*):** Manajer memiliki atensi selektif (*selective attention*) dan beragam bias kognitif yang membuat mereka menolak informasi yang bertentangan dengan keyakinan atau konsepsi awalnya.
3. **Inersia Organisasi & Politik (*Organizational Inertia and Politics*):** Kekuatan birokrasi dan kepentingan politik internal sering menolak perubahan besar meskipun data analitik membuktikan perlunya perubahan tersebut.

Di sisi ekstrem sebaliknya, untuk keputusan sangat terstruktur yang menuntut respons milidetik, organisasi menerapkan **High-Velocity Automated Decision Making**:
- Dimungkinkan oleh algoritma komputer yang mendefinisikan langkah keputusan terstruktur secara presisi sehingga **manusia dikeluarkan dari eksekusi keputusan (*humans taken out of decision*)**.
- Contoh nyata: program perdagangan saham berkecepatan tinggi (*high-speed computer trading programs*) yang mengeksekusi transaksi dalam **30 milidetik**.
- Wajib disertai **pengaman (*safeguards*) dan regulasi** yang ketat guna mencegah kegagalan sistemik atau gejolak pasar tak terkendali.

> [!navigasi] Navigasi Subbab
> [[#1. Jenis Keputusan & Proses Pengambilan Keputusan|Sebelumnya: 1. Jenis & Proses Keputusan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Business Intelligence (BI) & Business Analytics (BA)|Selanjutnya: 3. Business Intelligence & Analytics]]

---

## 3. Business Intelligence (BI) & Business Analytics (BA)

### 3.1 Infrastruktur BI, Toolset Analitik, & Enam Elemen Lingkungan BI

- **Business Intelligence (BI):** Infrastruktur untuk mengumpulkan, menyimpan, dan menganalisis data yang dihasilkan oleh aktivitas bisnis, meliputi *databases, data warehouses,* dan *data marts*.
- **Business Analytics (BA):** Perangkat dan teknik untuk menganalisis data secara mendalam guna menjawab persoalan bisnis, meliputi **OLAP (*Online Analytical Processing*)**, statistika, pemodelan matematis, dan *data mining*.
- **Business Intelligence Vendors:** Penyedia perangkat lunak BI & BA komersial yang dibeli perusahaan.

Lingkungan *Business Intelligence* terdiri atas **enam elemen terpadu**:
1. *Data from the business environment* (sumber data internal dan eksternal).
2. *Business intelligence infrastructure* (repositori data).
3. *Business analytics toolset* (mesin analitik).
4. *Managerial users and methods* (strategi bisnis dan metode manajerial).
5. *Delivery platform* — **MIS, DSS, ESS**.
6. *User interface* (laporan, dasbor, perangkat visualisasi data).

![[si-k11-bi-analytics-environment-03.png]]

**Analisis Teknis Arsitektur (`Figure 12.3 Business Intelligence and Analytics for Decision Support`):**
- **Alur Kiri-ke-Kanan & Sirkular:** Data berasal dari *Call centers, Web data, Mobile devices, Social media data, Stores, Suppliers,* serta *Governmental and economic data* masuk ke *BI Infrastructure* (*Databases, Data Warehouses, Data Marts, Analytic platforms*). Data kemudian diolah oleh *Business Analytics Toolset* (*Models, Data mining, OLAP, Reporting and query tools, Big Data analytics*), diarahkan oleh *Managerial Users and Methods* (*Business strategy, Performance management, Balanced scorecard, Forecasts*), lalu didistribusikan melalui *Platform* (*MIS, DSS, ESS*) menuju *User Interface* (*Reports, Dashboards, Scorecards, Desktop, Mobile, Web portal, Social media*).

### 3.2 Enam Kapabilitas Analitik BI & Laporan Produksi Fungsional

Tujuan utama BI adalah menyajikan informasi yang akurat dan *real-time* bagi pengambil keputusan melalui **enam fungsionalitas analitik utama**:
1. **Production Reports:** Laporan terstandar terjadwal yang dihasilkan otomatis secara berkala.
2. **Parameterized Reports:** Laporan kustom di mana pengguna memasukkan parameter masukan (misalnya rentang tanggal atau wilayah) untuk menyaring keluaran.
3. **Dashboards / Scorecards:** Antarmuka visual ringkas berisi indikator kinerja utama (*KPI*).
4. **Ad Hoc Query / Search / Report Creation:** Kemampuan pengguna membuat kueri dan laporan mendadak sesuai kebutuhan spesifik tanpa menunggu tim TI.
5. **Drill Down:** Kemampuan menelusuri rincian data granular dari angka agregat tingkat tinggi.
6. **Forecasts, Scenarios, Models:** Pembuatan proyeksi masa depan, simulasi skenario, dan model matematis.

- **Kasus Diskusi (*Interactive Session: Technology – Siemens Makes Business Processes More Visible*):** Siemens menggunakan perangkat lunak **process mining** untuk menganalisis jejak log sistem transaksi secara aktual, menyingkap hambatan tersembunyi (*bottleneck*) dalam alur proses bisnis sehingga keputusan perbaikan proses menjadi transparan dan berbasis bukti.

| Area Fungsional Bisnis | Contoh *Predefined Production Reports* (*Table 12.4*) |
| :--- | :--- |
| **Sales** | Peramalan penjualan (*forecast sales*), kinerja tim penjualan, *cross-selling*, waktu siklus penjualan. |
| **Service / Call Center** | Kepuasan pelanggan, biaya layanan, tingkat penyelesaian masalah (*resolution rates*), *churn rates*. |
| **Marketing** | Efektivitas kampanye, loyalitas dan atrisi pelanggan, *market basket analysis*. |
| **Procurement & Support** | Belanja langsung/tidak langsung, pembelian di luar kontrak (*off-contract purchases*), kinerja pemasok. |
| **Supply Chain** | *Backlog*, status pemenuhan pesanan, waktu siklus pesanan (*order cycle time*), analisis *bill of materials*. |
| **Financials** | Buku besar (*general ledger*), piutang dan utang usaha, arus kas (*cash flow*), profitabilitas. |
| **Human Resources** | Produktivitas karyawan, kompensasi, demografi tenaga kerja, dan retensi karyawan. |

### 3.3 Predictive Analytics, Big Data, Operational Intelligence, & GIS

1. **Predictive Analytics:** Menggunakan kombinasi analisis statistik, *data mining*, data historis, dan asumsi untuk memprediksi tren masa depan serta pola perilaku (misalnya *credit scoring* dan prediksi respons kampanye pemasaran langsung—dengan catatan risiko *overfitting* jika model terlalu pas di data latih namun buruk pada data baru).
2. **Big Data Analytics:** Pengolahan dataset raksasa (berkarakteristik volume, kecepatan, dan variasi tinggi) dari media sosial, transaksi daring, maupun gerai fisik untuk menciptakan pengalaman belanja terpersonalisasi secara *real-time* serta tata kelola **Smart Cities** (rekam publik, sensor kota, dan data lokasi *smartphone* untuk mengevaluasi dampak perubahan suatu layanan publik).
3. **Operational Intelligence and Analytics:** Pemantauan aktivitas bisnis (*business activity monitoring*) secara langsung atas aliran data berkecepatan tinggi (*high-velocity streaming data*) dari sensor **Internet of Things (IoT)** dan aktivitas web dengan tuntutan latensi sangat rendah.
4. **Location Analytics & Geographic Information Systems (GIS):** Menggali wawasan bisnis dari komponen geografis data (ponsel, sensor, perangkat pemindai, peta), di mana **GIS** mengaitkan data berbasis lokasi ke peta digital—misalnya membantu pemerintah daerah menghitung waktu tanggap terhadap bencana alam.

> [!navigasi] Navigasi Subbab
> [[#2. Peran Manajerial, Realitas Keputusan, & Otomasi Berkecepatan Tinggi|Sebelumnya: 2. Peran Manajerial & Realitas Keputusan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Konstituen Pengguna BI, DSS, ESS, & GDSS|Selanjutnya: 4. Konstituen BI, DSS, ESS, & GDSS]]

---

## 4. Konstituen Pengguna BI, DSS, ESS, & GDSS

### 4.1 Power Users (Producers) vs Casual Users (Consumers)

Pengguna BI di dalam organisasi terbagi menjadi dua kelompok dengan porsi **20% produsen** dan **80% konsumen**:
- **Power Users / Producers (20% karyawan):** Meliputi *IT developers, Super users, Business analysts,* dan *Analytical modelers* yang membangun kueri kompleks, model statistik, dan laporan baru.
- **Casual Users / Consumers (80% karyawan):** Meliputi *Customers/suppliers, Operational employees, Senior managers, Managers/Staff,* dan *Business analysis consumers* yang mengonsumsi laporan jadi, dasbor, dan parameter sederhana.

![[si-k11-business-intelligence-users-04.png]]

**Analisis Teknis Diagram (`Figure 12.4 Business Intelligence Users`):**
- **Pemetaan 5 Lapisan Kapabilitas:** Dari atas ke bawah menunjukkan spektrum penggunaan dari laporan standar hingga pemodelan lanjut: *Production Reports* &rarr; *Parameterized Reports* &rarr; *Dashboards/Scorecards* &rarr; *Ad hoc queries; Drill down Search/OLAP* &rarr; *Forecasts; What if Analysis; statistical models*. Semakin ke bawah, kebutuhan keahlian teknis semakin tinggi dan lebih dominan dipakai oleh *Power Users*.

### 4.2 Dukungan Keputusan Semiterstruktur: DSS, Sensitivity Analysis, & OLAP

**Decision-Support Systems (DSS)** berfokus mendukung keputusan **semiterstruktur** dengan memanfaatkan model matematis atau analitik untuk empat teknik analisis utama:
1. **What-If Analysis:** Mengamati dampak perubahan nilai satu atau beberapa variabel asumsi terhadap hasil akhir.
2. **Sensitivity Analysis:** Menguji secara sistematis perubahan keluaran ketika satu atau dua variabel masukan diubah berulang kali pada rentang tertentu.
3. **Backward Sensitivity Analysis (*Goal-Seeking*):** Menetapkan nilai target keluaran terlebih dahulu lalu menghitung mundur nilai variabel masukan yang dibutuhkan untuk mencapainya.
4. **Multidimensional Analysis / OLAP:** Menganalisis data dari berbagai dimensi secara simultan (*slice, dice, pivoting*), misalnya melalui **Pivot Tables**.

![[si-k11-sensitivity-analysis-05.png]]

**Analisis Teknis Tabel (`Figure 12.5 Sensitivity Analysis`):**
- **Parameter Model Titik Impas (*Break-Even Point*):** *Total fixed costs* ($FC$) = `19.000`, *Variable cost per unit* ($VC$) = `3`, *Average sales price* ($P$) = `17`, menghasilkan *Contribution margin* ($P - VC$) = `14` dan *Break-even point* = `1.357` unit.
- **Matriks Dua Variabel:** Baris merepresentasikan variasi *Price* (`14` s.d. `18`) dan kolom merepresentasikan variasi *Variable Cost per Unit* (`2` s.d. `6`). Pada kondisi dasar ($P = 17, VC = 3$), titik impas tepat **1.357** unit; jika biaya variabel naik ke `6` dan harga turun ke `14`, titik impas melonjak ke **2.375** unit.

Formula matematis analisis sensitivitas titik impas (*Break-Even Point* / $BEP$) di atas adalah:

$$BEP = \frac{FC}{P - VC}$$

*Keterangan:*
- $BEP$ : Volume penjualan titik impas dalam unit (pada gambar bernilai $\lceil 19{,}000 / (17 - 3) \rceil \approx 1{,}357$ unit).
- $FC$ : Total biaya tetap (*total fixed costs*, pada contoh bernilai `19.000`).
- $P$ : Harga jual rata-rata per unit (*average sales price*, `14` hingga `18`).
- $VC$ : Biaya variabel per unit (*variable cost per unit*, `2` hingga `6`), sehingga $(P - VC)$ merupakan *contribution margin* per unit.

![[si-k11-pivot-table-example-06.png]]

**Analisis Teknis Tabel Silang (`Figure 12.6 A Pivot Table That Examines Customer Regional Distribution and Advertising Source`):**
- **Struktur Multidimensi:** Lembar kerja Excel mengelompokkan *Cust ID* (`Count of Cust ID`) berdasarkan baris **Region** (`East, North, South, West`) dan kolom **Source** (`Email, Web`).
- **Pembacaan Agregat:** Wilayah `West` mencatat jumlah pelanggan terbanyak (`211` total: `57` dari *Email* dan `154` dari *Web*), disusul `South` (`106`), `East` (`101`), dan `North` (`92`), dengan *Grand Total* **510** pelanggan (`142` *Email*, `368` *Web*).

### 4.3 Dukungan Manajemen Senior: ESS, Balanced Scorecard, & BPM

**Executive Support Systems (ESS)** membantu manajemen senior memusatkan perhatian pada informasi kinerja paling krusial dengan menyatukan data internal dari *enterprise applications* dan data eksternal (seperti basis data pasar keuangan), dilengkapi kemampuan **drill-down** dan **drill-through** (mengakses langsung data transaksi mentah di balik laporan ringkas).

Dua kerangka kerja strategis yang digunakan ESS adalah:
1. **Balanced Scorecard Method:** Mengukur luaran organisasi secara seimbang pada **empat dimensi**—**Financial, Business Processes, Customers, dan Learning and Growth**—di mana masing-masing dimensi diukur menggunakan **Key Performance Indicators (KPIs)**.
2. **Business Performance Management (BPM):** Menerjemahkan strategi perusahaan (seperti diferensiasi, produsen berbiaya rendah, atau cakupan operasi) menjadi target operasional dan KPI terukur guna memantau progres pencapaiannya.

![[si-k11-balanced-scorecard-framework-07.png]]

**Analisis Teknis Kerangka (`Figure 12.7 The Balanced Scorecard Framework`):**
- **Empat Perspektif Mengelilingi *Firm Strategy and Objectives*:**
  - **Financial:** *Cash flow, Return on investment (ROI), Financial result, Return on capital employed, Return on equity*.
  - **Customers:** *Delivery performance, Quality performance, Customer satisfaction, Customer loyalty, Customer retention*.
  - **Business Processes:** *Number of activities, Process execution time, Accident ratios, Resource efficiency, Equipment downtime*.
  - **Learning and Growth:** *Investment rate, Illness rate, Internal promotions %, Employee turnover, Gender ratios*.

- **Kasus Diskusi (*Interactive Session: Management – Anthem Benefits from More Business Intelligence*):** Perusahaan asuransi kesehatan Anthem membangun portal **PDC (*People Data Central*)** untuk menyatukan data SDM dan analitik tenaga kerja, mengubah fungsi HR menjadi mitra strategis berbasis data bagi pimpinan dan unit bisnis.

### 4.4 Group Decision-Support Systems (GDSS)

**Group Decision-Support Systems (GDSS)** adalah sistem interaktif berbasis komputer untuk memfasilitasi pemecahan masalah **tidak terstruktur** oleh sekelompok pengambil keputusan secara kolektif.
- **Perangkat Khusus:** Ruang kolaborasi virtual (*virtual collaboration rooms*), perangkat lunak pengumpulan, pemeringkatan (*ranking*), serta penyuntingan ide dan tanggapan peserta.
- **Keunggulan Psikologis & Teknis:** Mendorong atmosfer kolaboratif dan menyediakan fitur **anonimitas (*anonymity*)** sehingga ide dinilai berdasarkan kualitasnya tanpa terhambat senioritas jabatan.
- **Contoh Implementasi:** *Cisco's Collaboration Meeting Rooms Hybrid (CMR)* dan *Skype for Business*.

> [!navigasi] Navigasi Subbab
> [[#3. Business Intelligence (BI) & Business Analytics (BA)|Sebelumnya: 3. Business Intelligence & Analytics]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Bagaimana SIM Membantu Pengembangan Karir|Selanjutnya: 5. Bagaimana SIM Membantu Karir]]

---

## 5. Bagaimana SIM Membantu Pengembangan Karir

Pada skenario karir di **Western Well Health** untuk posisi **Entry-Level Data Analyst**, penguasaan konsep K11 menjadi bekal langsung bagi lulusan dalam mengolah data operasional layanan kesehatan, menyusun kueri dan laporan BI, membangun visualisasi dasbor KPI, melakukan analisis *what-if* dan *pivot tables*, serta menerjemahkan temuan analitik menjadi rekomendasi keputusan yang jelas bagi manajer klinis maupun eksekutif.

> [!navigasi] Navigasi Subbab
> [[#4. Konstituen Pengguna BI, DSS, ESS, & GDSS|Sebelumnya: 4. Konstituen BI, DSS, ESS, & GDSS]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif Terpisah
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **salinan langsung 46 soal K11** (tanpa variasi) dari arsip di folder `Soal/` mata kuliah Sistem Informasi: **25 soal** dari [`Kuis 4 SI - K10, K11, & K12.pdf`](../Soal/Kuis%204%20SI%20-%20K10,%20K11,%20&%20K12.pdf) dan **21 soal K11 relevan** dari [`Kuis 5 SI - K11 & K12.pdf`](../Soal/Kuis%205%20SI%20-%20K11%20&%20K12.pdf).

![[K11_Peningkatan_Pengambilan_Keputusan_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K11_Peningkatan_Pengambilan_Keputusan_Soal.html`](../Soal/K11_Peningkatan_Pengambilan_Keputusan_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Bagaimana SIM Membantu Pengembangan Karir|Sebelumnya: 5. Bagaimana SIM Membantu Karir]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K11: Peningkatan Pengambilan Keputusan</b>"]

    Root --> B1["<b>1. Tipe & Proses Keputusan</b>"]
    Root --> B2["<b>2. Peran Manajer & Realitas</b>"]
    Root --> B3["<b>3. Business Intelligence & Analytics</b>"]
    Root --> B4["<b>4. Pengguna, DSS, ESS, & GDSS</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Tiga Tipe Keputusan</b><br/>- Unstructured: Judgment senior manager (strategis)<br/>- Semistructured: Sebagian prosedural (middle manager)<br/>- Structured: Rutin & berulang (operasional)"]
    B1 --> B1_2["<b>Empat Tahap Keputusan Simon</b><br/>- Intelligence -&gt; Design -&gt; Choice -&gt; Implementation<br/>- Dilengkapi loop feedback ke tahap sebelumnya<br/>- Nilai bisnis berasal dari akumulasi keputusan harian"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Peran Manajerial Mintzberg</b><br/>- Interpersonal: Figurehead, Leader, Liaison<br/>- Informational: Nerve center, Disseminator, Spokesperson<br/>- Decisional: Entrepreneur, Disturbance, Allocator, Negotiator"]
    B2 --> B2_2["<b>Hambatan &amp; Otomasi Cepat</b><br/>- Gagal karena kualitas info, filter manajemen, &amp; politik<br/>- High-velocity automated: Trading 30 ms tanpa manusia<br/>- Wajib memiliki pengaman dan regulasi operasional"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Ekosistem 6 Elemen BI</b><br/>- Data lingkungan -&gt; Infrastruktur (DW/Data Mart)<br/>- Analytics toolset (OLAP, mining) -&gt; Platform (MIS/DSS/ESS)<br/>- 6 kapabilitas: Production, parameterized, dashboard, drill-down"]
    B3 --> B3_2["<b>Analitik Lanjut &amp; Spasial</b><br/>- Predictive analytics (statistik/mining; waspada overfitting)<br/>- Big Data, Smart Cities, &amp; Operational Intelligence (IoT)<br/>- Location analytics &amp; GIS hubungkan data ke peta"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>DSS &amp; Kelompok Pengguna BI</b><br/>- Power Users (20% Producers) vs Casual Users (80% Consumers)<br/>- DSS: What-if, sensitivity analysis (BEP), backward goal-seek<br/>- OLAP multidimensional &amp; Pivot Tables (slice, dice, pivot)"]
    B4 --> B4_2["<b>ESS, Balanced Scorecard, &amp; GDSS</b><br/>- ESS: Drill-through ke data mentah &amp; eksternal<br/>- Balanced Scorecard: Financial, Customer, Process, Learning<br/>- GDSS: Anonymity &amp; ruang kolaborasi masalah tak terstruktur"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[K1-K7|K1-K7: Sistem Informasi]]
