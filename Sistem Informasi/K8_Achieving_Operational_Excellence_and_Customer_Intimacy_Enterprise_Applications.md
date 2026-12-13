---
title: "Achieving Operational Excellence and Customer Intimacy: Enterprise Applications"
course: "Sistem Informasi"
meeting: "K8"
tags:
  - course/sistem-informasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-09
---

# K8: Achieving Operational Excellence and Customer Intimacy: Enterprise Applications

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[Bab_7_Telecommunications|K7: Telecommunications, the Internet, and Wireless Technology]] | **Index Matkul:** [[K1-K7|Halaman Utama Sistem Informasi]] | **Selanjutnya:** [[K9_E_Commerce_Pasar_Digital_dan_Barang_Digital|K9: E-Commerce, Pasar Digital, & Barang Digital]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-8 membahas peran **Aplikasi Perusahaan (*Enterprise Applications*)** dalam menyatukan proses bisnis lintas departemen dan lintas batas organisasi untuk mencapai **Keunggulan Operasional (*Operational Excellence*)** dan **Keintiman Pelanggan (*Customer Intimacy*)**. Pembahasan mencakup tiga sistem utama: **Sistem Perusahaan (*Enterprise Resource Planning* / ERP)** dengan basis data terpusat dan proses bisnis praktik terbaik (*best practices*); **Sistem Manajemen Rantai Pasok (*Supply Chain Management* / SCM)** untuk menyelaraskan pengadaan, produksi, dan distribusi hulu-hilir serta meredam *bullwhip effect*; serta **Sistem Manajemen Hubungan Pelanggan (*Customer Relationship Management* / CRM)** yang menggabungkan *Operational CRM* dan *Analytical CRM* untuk mengoptimalkan *Customer Lifetime Value* (CLTV) dan menekan *churn rate*. Bagian akhir mengulas tantangan implementasi berskala besar, biaya peralihan (*switching costs*), serta evolusi aplikasi perusahaan generasi berikutnya berbasis komputasi awan (*cloud*), *Service-Oriented Architecture* (SOA), *Social CRM*, dan *Business Intelligence* (BI).

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Pengantar & Arsitektur Fundamental Aplikasi Perusahaan|1. Pengantar & Arsitektur Fundamental Aplikasi Perusahaan]]
>   - [[#1.1 Masalah Sekat Fungsional dan Tiga Pilar Aplikasi Perusahaan|1.1 Masalah Sekat Fungsional dan Tiga Pilar Aplikasi Perusahaan]]
>   - [[#1.2 Studi Kasus Pembuka: Lenzing Group & Avon Products|1.2 Studi Kasus Pembuka: Lenzing Group & Avon Products]]
> - [[#2. Sistem Perusahaan (Enterprise Resource Planning / ERP)|2. Sistem Perusahaan (Enterprise Resource Planning / ERP)]]
>   - [[#2.1 Definisi dan Prinsip Basis Data Terpusat|2.1 Definisi dan Prinsip Basis Data Terpusat]]
>   - [[#2.2 Perangkat Lunak Enterprise, Best Practices, dan Konfigurasi|2.2 Perangkat Lunak Enterprise, Best Practices, dan Konfigurasi]]
>   - [[#2.3 Nilai Bisnis Sistem Perusahaan|2.3 Nilai Bisnis Sistem Perusahaan]]
> - [[#3. Sistem Manajemen Rantai Pasok (Supply Chain Management / SCM)|3. Sistem Manajemen Rantai Pasok (Supply Chain Management / SCM)]]
>   - [[#3.1 Anatomi Rantai Pasok: Upstream, Internal, dan Downstream|3.1 Anatomi Rantai Pasok: Upstream, Internal, dan Downstream]]
>   - [[#3.2 Inefisiensi Rantai Pasok, Just-In-Time, Safety Stock, dan Bullwhip Effect|3.2 Inefisiensi Rantai Pasok, Just-In-Time, Safety Stock, dan Bullwhip Effect]]
>   - [[#3.3 Perangkat Lunak SCM: Planning Systems vs Execution Systems|3.3 Perangkat Lunak SCM: Planning Systems vs Execution Systems]]
>   - [[#3.4 Rantai Pasok Global dan Jaringan Berbasis Internet|3.4 Rantai Pasok Global dan Jaringan Berbasis Internet]]
>   - [[#3.5 Model Push-Based vs Pull-Based Supply Chain|3.5 Model Push-Based vs Pull-Based Supply Chain]]
>   - [[#3.6 Nilai Bisnis Sistem SCM|3.6 Nilai Bisnis Sistem SCM]]
> - [[#4. Sistem Manajemen Hubungan Pelanggan (Customer Relationship Management / CRM)|4. Sistem Manajemen Hubungan Pelanggan (Customer Relationship Management / CRM)]]
>   - [[#4.1 Titik Sentuh Pelanggan dan Pandangan Tunggal (Single Enterprise View)|4.1 Titik Sentuh Pelanggan dan Pandangan Tunggal (Single Enterprise View)]]
>   - [[#4.2 Portofolio Perangkat Lunak CRM, PRM, dan ERM|4.2 Portofolio Perangkat Lunak CRM, PRM, dan ERM]]
>   - [[#4.3 Tiga Pilar Kapabilitas CRM: SFA, Customer Service, dan Marketing|4.3 Tiga Pilar Kapabilitas CRM: SFA, Customer Service, dan Marketing]]
>   - [[#4.4 Operational CRM vs Analytical CRM dan Metrik Bisnis|4.4 Operational CRM vs Analytical CRM dan Metrik Bisnis]]
>   - [[#4.5 Nilai Bisnis CRM dan Studi Kasus Industri|4.5 Nilai Bisnis CRM dan Studi Kasus Industri]]
> - [[#5. Tantangan Implementasi & Aplikasi Perusahaan Generasi Berikutnya|5. Tantangan Implementasi & Aplikasi Perusahaan Generasi Berikutnya]]
>   - [[#5.1 Tantangan Kritis Implementasi dan Biaya Peralihan|5.1 Tantangan Kritis Implementasi dan Biaya Peralihan]]
>   - [[#5.2 Evolusi Aplikasi Perusahaan Generasi Berikutnya|5.2 Evolusi Aplikasi Perusahaan Generasi Berikutnya]]
> - [[#6. Bagaimana SIM Membantu Pengembangan Karir|6. Bagaimana SIM Membantu Pengembangan Karir]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Pengantar & Arsitektur Fundamental Aplikasi Perusahaan

### 1.1 Masalah Sekat Fungsional dan Tiga Pilar Aplikasi Perusahaan

Perusahaan berskala menengah hingga besar sering kali terjebak dalam **sekat fungsional (*functional silos*)**, yakni kondisi ketika setiap departemen mengoperasikan sistem dan basis data sendiri yang tidak saling berkomunikasi. Misalnya, bagian penjualan menerima pesanan tanpa mengetahui sisa stok aktual di gudang, sementara bagian produksi menyusun jadwal pabrik tanpa visibilitas atas riwayat kredit pelanggan di bagian keuangan. Ketidaksinkronan ini memaksa manajemen mengandalkan laporan manual yang cepat usang, memicu duplikasi data, dan memperlambat pengambilan keputusan.

**Aplikasi perusahaan (*enterprise applications*)** dirancang untuk menjembatani sekat internal dan eksternal tersebut melalui tiga pilar utama:

1. **Sistem Perusahaan (*Enterprise Resource Planning* / ERP):** Mengintegrasikan proses bisnis inti internal—keuangan dan akuntansi, sumber daya manusia, manufaktur dan produksi, serta penjualan dan pemasaran—ke dalam satu perangkat lunak dan basis data terpusat.
2. **Sistem Manajemen Rantai Pasok (*Supply Chain Management* / SCM):** Mengoordinasikan aliran informasi, material, dan pembayaran antara perusahaan dengan pemasok, distributor, mitra logistik, hingga pelanggan akhir.
3. **Sistem Manajemen Hubungan Pelanggan (*Customer Relationship Management* / CRM):** Mengonsolidasikan data interaksi pelanggan dari seluruh kanal penjualan, pemasaran, dan layanan purnajual agar perusahaan memahami nilai dan kebutuhan setiap pelanggan secara utuh.

```mermaid
flowchart LR
    UP["<b>Pemasok (Upstream)</b><br/>Tier 3 -> Tier 2 -> Tier 1"] <-->|"Aliran Material & Info Pasokan (SCM)"| CORE
    subgraph CORE["<b>Perusahaan Inti (ERP Centralized Database)</b>"]
        direction TB
        FIN["Keuangan & Akuntansi"] <--> MFG["Manufaktur & Produksi"]
        HR["Sumber Daya Manusia"] <--> SLS["Penjualan & Pemasaran"]
    end
    CORE <-->|"Distribusi, Pesanan, & Layanan (SCM + CRM)"| DOWN["<b>Pelanggan & Kanal (Downstream)</b><br/>Distributor -> Ritel -> Pelanggan"]
```

### 1.2 Studi Kasus Pembuka: Lenzing Group & Avon Products

Dua kasus pembuka pada materi kuliah dan buku teks menunjukkan urgensi transformasi dari sistem manual menuju aplikasi perusahaan terpadu:

- **Lenzing Group (Buku Teks Bab 9):** Produsen serat selulosa botani asal Austria dengan jaringan pabrik dan kantor pemasaran global (>6.500 karyawan, pendapatan >\$2,3 miliar) menghadapi kesulitan menyeimbangkan pasokan dan permintaan secara akurat. Ketergantungan pada *spreadsheet* Excel manual menimbulkan kelebihan stok yang boros biaya atau kekosongan barang saat pelanggan memesan, yang bertentangan dengan misi keberlanjutan lingkungan perusahaan. Dengan mengadopsi **JDA Sales & Operations Planning (S&OP)** berbasis *Software as a Service* (SaaS) di awan, Lenzing menautkan peramalan permintaan, perencanaan penjualan, penyeimbangan pasokan-permintaan, dan evaluasi kinerja keuangan secara lintas fungsi—memangkas waktu perencanaan dan pengambilan keputusan hingga 50% sekaligus menekan limbah rantai pasok.
- **Avon Products (Slide Kuliah K8):** Menghadapi permintaan pasar yang bergejolak (*volatile demand*), operasi global yang kompleks, dan proses rantai pasok yang masih manual, Avon merevisi proses rantai pasoknya dan menerapkan sistem **JDA Manufacturing Intelligent Fulfillment**. Integrasi perencanaan dan pengambilan keputusan ini memberi kendali langsung terhadap persediaan global dan estimasi kebutuhan masa depan.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Sistem Perusahaan (Enterprise Resource Planning / ERP)|Selanjutnya: 2. Sistem Perusahaan (ERP)]]

---

## 2. Sistem Perusahaan (Enterprise Resource Planning / ERP)

### 2.1 Definisi dan Prinsip Basis Data Terpusat

**Sistem perusahaan (*Enterprise Resource Planning* / ERP)** adalah rangkaian modul perangkat lunak terintegrasi yang bertumpu pada satu **basis data terpusat (*common central database*)**. Basis data ini mengumpulkan data dari berbagai divisi dan proses bisnis utama organisasi sehingga setiap informasi yang dimasukkan oleh satu proses langsung tersedia seketika (*real-time*) bagi proses bisnis lainnya di seluruh perusahaan.

![[si-how-enterprise-systems-work-01.png]]

**Analisis Teknis Diagram (`Figure 9.1 How Enterprise Systems Work`):**
- **Komponen Inti:** Pusat diagram ditempati oleh *Centralized Database* yang terhubung dua arah ke empat kluster proses bisnis: *Finance & Accounting* (kas, piutang, kredit pelanggan, pendapatan), *Human Resources* (jam kerja, biaya tenaga kerja, keahlian), *Sales & Marketing* (pesanan, peramalan penjualan, retur, perubahan harga), dan *Manufacturing & Production* (material, jadwal produksi, tanggal pengiriman, kapasitas produksi, pembelian).
- **Antarmuka & Alur Transaksi:** Panah dua arah menunjukkan sinkronisasi baca-tulis tanpa jeda replikasi manual. Ketika staf penjualan menginput pesanan pelek ban (*tire rims*), sistem otomatis memeriksa batas kredit pelanggan di modul keuangan, memesan stok dari gudang atau menjadwalkan produksi baru beserta pembelian bahan baku jika stok kurang, memperbarui proyeksi penjualan/produksi, dan membukukan jurnal pendapatan serta kas pada buku besar.
- **Implikasi Teknis:** Manajemen memperoleh visibilitas status pesanan tiap menit serta analisis biaya produk dan profitabilitas lintas unit secara seragam, menggantikan ratusan sistem terpisah yang tidak kompatibel.

| Area Proses Bisnis | Contoh Proses yang Didukung oleh ERP (*Table 9.1*) |
| :--- | :--- |
| **Keuangan & Akuntansi** | Buku besar (*general ledger*), utang (*accounts payable*), piutang (*accounts receivable*), aset tetap, manajemen & peramalan kas, akuntansi biaya produk, akuntansi pajak, manajemen kredit, dan pelaporan keuangan. |
| **Sumber Daya Manusia** | Administrasi personalia, pencatatan waktu kerja, penggajian (*payroll*), manajemen tunjangan, pelacakan pelamar, kompensasi, perencanaan tenaga kerja, manajemen kinerja, dan pelaporan biaya perjalanan dinas. |
| **Manufaktur & Produksi** | Pengadaan (*procurement*), manajemen inventaris, pembelian, pengiriman, perencanaan & penjadwalan produksi, *material requirements planning* (MRP), kontrol kualitas, eksekusi transportasi, serta pemeliharaan pabrik dan peralatan. |
| **Penjualan & Pemasaran** | Pemrosesan pesanan, penawaran harga (*quotes*), kontrak, konfigurasi produk, penetapan harga (*pricing*), penagihan (*billing*), pemeriksaan kredit, manajemen insentif/komisi, dan perencanaan penjualan. |

### 2.2 Perangkat Lunak Enterprise, Best Practices, dan Konfigurasi

**Perangkat lunak *enterprise* (*enterprise software*)** dibangun di atas ribuan proses bisnis terdefinisi sebelumnya (*predefined business processes*) yang mencerminkan **praktik terbaik industri (*best practices*)**. Vendor terkemuka di kategori ini antara lain **SAP, Oracle, IBM, Infor Global Solutions**, dan **Microsoft** (termasuk versi *cloud* dan paket untuk usaha kecil/menengah).

Langkah implementasi baku ketika organisasi mengadopsi perangkat lunak ERP adalah:
1. **Memilih fungsi sistem** yang ingin digunakan organisasi.
2. **Memetakan proses bisnis perusahaan ke proses bisnis bawaan perangkat lunak** (*map the company's business processes to the software's business processes*).
3. **Memanfaatkan tabel konfigurasi (*configuration tables*)** bawaan vendor untuk menyesuaikan aspek spesifik operasi tanpa mengubah kode inti program—misalnya menentukan apakah pendapatan dilacak per lini produk, wilayah geografis, atau kanal distribusi (SAP menyediakan lebih dari 3.000 tabel konfigurasi).

> [!warning] Risiko Kustomisasi Kode Berlebihan
> Perusahaan memang dapat menulis ulang (*rewrite*) sebagian kode ERP agar mengikuti cara kerja lama perusahaan, tetapi perangkat lunak *enterprise* sangat kompleks. Kustomisasi ekstensif dapat menurunkan kinerja sistem, merusak integrasi data-proses, dan menyulitkan pembaruan versi (*upgrade*). Studi kasus **Tasty Baking Company** menunjukkan praktik ideal: mereka memetakan proses bisnisnya ke SAP ERP dan sengaja membatasi kustomisasi di bawah 5%.

### 2.3 Nilai Bisnis Sistem Perusahaan

Implementasi ERP menghasilkan dua nilai strategis utama bagi organisasi:
1. **Meningkatkan Efisiensi Operasional:** Perusahaan multinasional seperti **Coca-Cola** menerapkan SAP ERP untuk menstandardisasi proses di 200 negara sehingga mampu memanfaatkan daya beli global (*worldwide buying power*) guna menekan harga bahan baku dan merespons perubahan pasar dengan cepat. **Alcoa** (operasi di 31 negara, >200 lokasi) menggantikan sistem redundan dengan Oracle ERP, memangkas waktu siklus *requisition-to-pay* (total waktu dari awal hingga akhir proses), menurunkan transaksi pemrosesan utang sebesar 89%, dan mengurangi hampir 20% biaya operasional globalnya.
2. **Respons Cepat & Dukungan Keputusan Berbasis Data Seragam:** Integrasi data pesanan, produksi, dan pengiriman memastikan pabrik hanya memproduksi sesuai pesanan aktual (*fill actual orders*) dan menekan waktu penyimpanan inventaris. Definisi dan format data yang terstandardisasi membuat angka performa bermakna identik di seluruh organisasi, lengkap dengan alat analitik untuk mengevaluasi profitabilitas produk dan efektivitas SDM.

> [!navigasi] Navigasi Subbab
> [[#1. Pengantar & Arsitektur Fundamental Aplikasi Perusahaan|Sebelumnya: 1. Pengantar & Arsitektur]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Sistem Manajemen Rantai Pasok (Supply Chain Management / SCM)|Selanjutnya: 3. Sistem Manajemen Rantai Pasok (SCM)]]

---

## 3. Sistem Manajemen Rantai Pasok (Supply Chain Management / SCM)

### 3.1 Anatomi Rantai Pasok: Upstream, Internal, dan Downstream

**Rantai pasok (*supply chain*)** adalah jaringan organisasi dan proses bisnis untuk pengadaan bahan baku (*procuring raw materials*), transformasi bahan tersebut menjadi produk setengah jadi (*intermediate products* / komponen) hingga produk jadi (*finished products*), serta pendistribusian produk jadi kepada pelanggan akhir. Di dalam rantai ini, material, informasi, dan pembayaran mengalir secara dua arah.

![[si-nikes-supply-chain-structure-02.png]]

**Analisis Teknis Diagram (`Figure 9.2 Nike's Supply Chain`):**
- **Posisi & Entitas:** Diagram memetakan tiga segmen rantai pasok menggunakan studi kasus sepatu kets Nike:
  1. **Bagian Hulu (*Upstream*):** Mencakup pemasok langsung Nike yaitu pabrik kontrak (*Contract Supplier* sebagai *Tier 1 Suppliers*), pemasok komponen sol/tali/mata ayam/upper (*Tier 2 Suppliers*), hingga pemasok bahan dasar seperti karet sintetis, bahan kimia cetakan, dan benang (*Tier 3 Suppliers*).
  2. **Rantai Pasok Internal (*Internal Supply Chain*):** Proses transformasi material dan manajemen inventaris di dalam masing-masing fasilitas manufaktur.
  3. **Bagian Hilir (*Downstream*):** Organisasi dan proses distribusi dari Nike menuju *Distributor*, *Retailer*, hingga *Customer* akhir.
- **Alur Informasi Dua Arah:** Jalur atas menyalurkan data kapasitas, level inventaris, jadwal pengiriman, dan ketentuan pembayaran; jalur bawah mengalirkan pesanan, permintaan retur, permintaan perbaikan/layanan, dan pembayaran (termasuk aliran balik *reverse logistics* dari pembeli ke penjual).
- **Implikasi Teknis:** Skala rantai pasok global melibatkan ribuan entitas lintas negara yang mustahil dikoordinasikan secara manual tanpa sistem SCM.

### 3.2 Inefisiensi Rantai Pasok, Just-In-Time, Safety Stock, dan Bullwhip Effect

Ketidakakuratan atau keterlambatan informasi memicu kekurangan suku cadang, kapasitas pabrik menganggur, penumpukan barang jadi, dan biaya transportasi tinggi. Pemborosan akibat inefisiensi rantai pasok ini dapat menggerus hingga **25% biaya operasional perusahaan**.

- **Strategi Tepat Waktu (*Just-in-Time* / JIT):** Jika produsen memiliki informasi sempurna (*perfect information*) mengenai jumlah, waktu permintaan, dan kapasitas produksi, komponen dapat tiba tepat pada saat dibutuhkan di lini perakitan dan barang jadi langsung dikirim begitu selesai diproduksi.
- **Stok Pengaman (*Safety Stock*):** Karena rantai pasok nyata dipenuhi ketidakpastian (lonjakan permintaan mendadak, keterlambatan pengiriman pemasok, bahan cacat, atau kerusakan mesin), perusahaan menyimpan cadangan persediaan berlebih sebagai penyangga (*buffer*) terhadap kekakuan rantai pasok, guna menjaga *fill rate* agar pesanan tidak dibatalkan. Namun, kelebihan persediaan di gudang menaikkan biaya simpan (*inventory costs*).

Secara kuantitatif, perhitungan stok pengaman dan titik pemesanan ulang (*Reorder Point* / ROP) dirumuskan sebagai:

$$SS = Z \cdot \sqrt{\bar{L} \cdot \sigma_D^2 + \bar{D}^2 \cdot \sigma_L^2}, \qquad ROP = \bar{D} \cdot \bar{L} + SS$$

*Keterangan:*
- $SS$ : Jumlah stok pengaman (*safety stock*) dalam unit.
- $Z$ : Faktor tingkat layanan (*service-level z-score*, misalnya $Z \approx 1{,}65$ untuk tingkat layanan 95%).
- $\bar{D}, \sigma_D$ : Rata-rata dan simpangan baku permintaan per periode waktu.
- $\bar{L}, \sigma_L$ : Rata-rata dan simpangan baku waktu tunggu (*lead time*) pengiriman pemasok.
- $ROP$ : Titik pemesanan ulang (*reorder point*), yaitu ambang batas stok saat pesanan baru harus segera dikirim ke pemasok.

Salah satu distorsi kronis dalam SCM adalah **efek cambuk (*bullwhip effect*)**, yaitu kondisi ketika informasi mengenai permintaan suatu produk terdistorsi dan teramplifikasi semakin besar saat bergerak ke arah hulu dari satu entitas ke entitas berikutnya.

![[si-the-bullwhip-effect-distortion-03.png]]

**Analisis Teknis Diagram (`Figure 9.3 The Bullwhip Effect`):**
- **Sumbu & Pola Gelombang Bawah:** Sumbu horizontal merepresentasikan urutan entitas dari kanan (*Customer* $\rightarrow$ *Retailer* $\rightarrow$ *Distributor* $\rightarrow$ *Manufacturer*) menuju kiri ke pemasok hulu (*Tier 1* $\rightarrow$ *Tier 2* $\rightarrow$ *Tier 3 Suppliers*). Kurva fluktuasi di bawah tiap entitas merepresentasikan amplitudo variasi volume pesanan dari waktu ke waktu.
- **Mekanisme Amplifikasi:** Fluktuasi kecil pada permintaan aktual pelanggan di ritel memicu distributor, produsen, hingga pemasok tingkat 3 menimbun stok cadangan "untuk berjaga-jaga", sehingga amplitudo lonjakan pesanan membesar drastis ke arah hulu. (Kasus **Procter & Gamble**: promosi harga memicu lonjakan pesanan distributor pada popok Pampers padahal pembelian konsumen ritel sebenarnya stabil, menyebabkan penumpukan inventaris masif di sepanjang rantai pasok.)
- **Ukuran Kuantitatif & Mitigasi:** Rasio amplifikasi varians pesanan antar tingkat dirumuskan:

$$B = \frac{\sigma^2_{\text{order}}}{\sigma^2_{\text{demand}}}$$

*Keterangan:*
- $B$ : Rasio *bullwhip* (*bullwhip amplification ratio*); nilai $B > 1$ menandakan terjadinya distorsi amplifikasi pesanan ke arah hulu.
- $\sigma^2_{\text{order}}$ : Varians volume pesanan yang diteruskan ke pemasok hulu.
- $\sigma^2_{\text{demand}}$ : Varians permintaan aktual dari pelanggan akhir.

Efek *bullwhip* hanya dapat dijinakkan ketika seluruh anggota rantai pasok berbagi informasi dinamis yang akurat dan mutakhir mengenai level inventaris, jadwal produksi, peramalan, serta status pengiriman.

### 3.3 Perangkat Lunak SCM: Planning Systems vs Execution Systems

Perangkat lunak SCM terbagi menjadi dua klasifikasi fungsional:

1. **Sistem Perencanaan Rantai Pasok (*Supply Chain Planning Systems*):** Memungkinkan perusahaan memodelkan rantai pasok yang ada, menghasilkan peramalan permintaan (*demand forecasts*), serta menyusun rencana pengadaan dan manufaktur yang optimal. Fungsi terpenting sekaligus paling kompleks di dalamnya adalah **perencanaan permintaan (*demand planning*)**, yang menentukan seberapa banyak produk harus diproduksi guna memenuhi seluruh permintaan pelanggan, menetapkan level persediaan bahan baku/komponen/barang jadi, lokasi gudang, dan moda transportasi (vendor utama: **JDA Software, SAP, Oracle**).
2. **Sistem Eksekusi Rantai Pasok (*Supply Chain Execution Systems*):** Mengelola aliran fisik produk melalui pusat distribusi dan gudang agar barang terkirim ke lokasi yang tepat secara paling efisien. Sistem ini melacak status fisik barang, manajemen material, operasi gudang dan transportasi, serta informasi finansial antar pihak. Contohnya adalah **Warehouse Management System (WMS)** pada **Haworth Incorporated** yang mengarahkan pergerakan barang di pusat distribusi berdasarkan kondisi aktual ruang, peralatan, stok, dan personel.

### 3.4 Rantai Pasok Global dan Jaringan Berbasis Internet

Globalisasi memperluas rantai pasok lintas negara dan benua (seperti alih daya manufaktur ke negara berbiaya tenaga kerja rendah maupun penggunaan penyedia logistik pihak ketiga / 3PL seperti **UPS Supply Chain Solutions** dan **DHL**). Kompleksitas tambahan pada rantai pasok global meliputi:
- Jarak geografis yang jauh dan perbedaan zona waktu.
- Partisipan dari beragam negara dengan standar kinerja yang berbeda-beda.
- Perbedaan regulasi pemerintah asing dan perbedaan budaya kerja.

Sebelum era Internet, koordinasi terhambat oleh ketidaksesuaian platform antara sistem internal (pembelian, manajemen material, manufaktur, distribusi) dan sistem mitra eksternal. Teknologi web menyediakan antarmuka daring terpadu bagi manajer untuk memeriksa kapasitas pemasok secara langsung, berkolaborasi menyusun peramalan, dan memantau jadwal produksi serta pengiriman.

![[si-emerging-internet-driven-supply-chain-05.png]]

**Analisis Teknis Diagram (`Figure 9.5 The Emerging Internet-Driven Supply Chain`):**
- **Komponen Jaringan:** Diagram menggambarkan jejaring multipihak yang terdiri atas *Suppliers*, *Manufacturers*, *Distributors*, *Retailers*, *Customers*, *Virtual Manufacturers*, *Contract Manufacturers*, *Logistics Providers*, serta dua simpul platform digital: *Private Industrial Networks / Net Marketplaces* dan *Logistics Exchanges*.
- **Pola Komunikasi (Garis Putus-Putus Dua Arah):** Menggantikan model rantai sekuensial linear menjadi **rantai pasok serempak (*concurrent supply chains*)** berpola *mesh* multidirectional—ibarat *digital logistics nervous system*—sehingga seluruh mitra dapat langsung menyesuaikan persediaan, pesanan, dan kapasitas ketika terjadi perubahan jadwal.

### 3.5 Model Push-Based vs Pull-Based Supply Chain

![[si-push-vs-pull-supply-chain-models-04.png]]

**Analisis Teknis Diagram (`Figure 9.4 Push- Versus Pull-Based Supply Chain Models`):**
- **Model Dorong (*Push-Based Model* / *Build-to-Stock*):** Baris atas menunjukkan aliran dari kiri ke kanan (*Supplier* $\rightarrow$ *Manufacturer* $\rightarrow$ *Distributor* $\rightarrow$ *Retailer* $\rightarrow$ *Customer*). Jadwal produksi utama, persediaan gudang, dan stok toko seluruhnya didorong berdasarkan tebakan/ramalan permintaan (*forecasts*), sehingga pelanggan hanya membeli apa yang tersedia di rak ("*sell what we make*").
- **Model Tarik (*Pull-Based Model* / *Demand-Driven* / *Build-to-Order*):** Baris bawah membalik arah pemicu dari kanan ke kiri (*Customer orders* $\rightarrow$ *Retailer* $\rightarrow$ *Distributor* $\rightarrow$ *Manufacturer* $\rightarrow$ *Supplier*). Pesanan aktual pelanggan memicu pengisian stok toko dan gudang secara otomatis (seperti sistem *continuous replenishment* Walmart), lalu informasi permintaan nyata tersebut menggerakkan jadwal produksi dan pengadaan bahan baku ("*make what we sell*").
- **Implikasi Teknis:** Transisi berbasis web dari *push* ke *pull* menekan penumpukan barang tak terjual dan mempercepat respons terhadap perubahan selera pasar.

### 3.6 Nilai Bisnis Sistem SCM

Di sejumlah industri, total biaya rantai pasok dapat mencapai hingga **75% dari total anggaran operasional**. Implementasi sistem SCM terintegrasi memberikan nilai bisnis langsung berupa:
- Penyelarasan pasokan terhadap permintaan aktual (*match supply to demand*).
- Penurunan tingkat persediaan dan biaya simpan gudang.
- Peningkatan kualitas layanan pengiriman dan kecepatan waktu ke pasar (*time to market*).
- Pemanfaatan aset yang lebih efektif dan peningkatan penjualan karena ketersediaan barang tepat waktu saat pelanggan ingin membeli.

> [!navigasi] Navigasi Subbab
> [[#2. Sistem Perusahaan (Enterprise Resource Planning / ERP)|Sebelumnya: 2. Sistem Perusahaan (ERP)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Sistem Manajemen Hubungan Pelanggan (Customer Relationship Management / CRM)|Selanjutnya: 4. Sistem Manajemen Hubungan Pelanggan (CRM)]]

---

## 4. Sistem Manajemen Hubungan Pelanggan (Customer Relationship Management / CRM)

### 4.1 Titik Sentuh Pelanggan dan Pandangan Tunggal (Single Enterprise View)

Ketika bisnis bertumbuh ke skala metropolitan atau global, manajemen tidak lagi dapat mengenal pelanggan secara personal karena proses penjualan, layanan, dan pemasaran terfragmentasi dalam departemen terpisah (data tersimpan menurut akun atau menurut produk yang dibeli). **Sistem CRM** menangkap dan mengintegrasikan data pelanggan dari seluruh organisasi, mengonsolidasikan serta menganalisisnya, lalu mendistribusikan hasilnya ke berbagai sistem dan **titik sentuh pelanggan (*touch points*)**—yakni segala titik interaksi seperti telepon, email, meja layanan (*customer service desk*), surat konvensional, media sosial, situs web, perangkat nirkabel, hingga gerai ritel—untuk membentuk **pandangan tunggal pelanggan (*single enterprise view of customers*)**.

![[si-customer-relationship-management-touchpoints-06.png]]

**Analisis Teknis Diagram (`Figure 9.6 Customer Relationship Management (CRM)`):**
- **Struktur Radial:** *Customer* berada tepat di pusat lingkaran, dikelilingi tiga sektor fungsional terpadu: *Sales* (*telephone, web, retail store, field sales*), *Marketing* (*campaign data, content, data analysis*), dan *Service* (*call center, web self-service, wireless, field service, social networking data*).
- **Implikasi Teknis:** Sistem CRM menjawab pertanyaan strategis penting: berapa nilai pelanggan bagi perusahaan sepanjang masa hubungannya, siapa pelanggan paling loyal dan paling menguntungkan, serta produk apa yang ingin mereka beli—sehingga akuisisi dan retensi berjalan tepat sasaran.

### 4.2 Portofolio Perangkat Lunak CRM, PRM, dan ERM

Paket CRM komersial (vendor utama: **Oracle, SAP, Salesforce.com, Microsoft Dynamics CRM**) tidak hanya mencakup interaksi langsung dengan konsumen akhir, tetapi pada versi komprehensif juga menyertakan dua modul perluasan:
- **Manajemen Hubungan Mitra (*Partner Relationship Management* / PRM):** Digunakan perusahaan yang menjual melalui distributor atau peritel (bukan menjual langsung). PRM menyediakan portal pertukaran data prospek (*lead generation*), penetapan harga, promosi, konfigurasi pesanan, ketersediaan stok, serta perangkat evaluasi performa mitra penjualan.
- **Manajemen Hubungan Karyawan (*Employee Relationship Management* / ERM):** Menangani aspek internal terkait staf yang melayani pelanggan, seperti penetapan target (*setting objectives*), manajemen kinerja karyawan, kompensasi berbasis kinerja (*performance-based compensation*), dan pelatihan karyawan.

### 4.3 Tiga Pilar Kapabilitas CRM: SFA, Customer Service, dan Marketing

1. **Otomasi Tenaga Penjualan (*Sales Force Automation* / SFA):** Membantu staf penjualan memfokuskan energi pada prospek paling menguntungkan dengan menyediakan data kontak/prospek, informasi & konfigurasi produk, pembuatan penawaran harga (*sales quote*), rekomendasi terpersonalisasi berbasis histori pembelian, peramalan penjualan, manajemen wilayah, serta *team selling*—sekaligus menghubungkan penjualan, pemasaran, dan pengiriman.
2. **Layanan Pelanggan (*Customer Service*):** Meningkatkan efisiensi *call center*, *help desk*, dan staf dukungan melalui pengelolaan permintaan layanan dan perutean panggilan cerdas. Informasi pelanggan diinput cukup satu kali sehingga agen mana pun dapat mengakses riwayatnya secara konsisten (mempercepat durasi panggilan dan meningkatkan produktivitas), dilengkapi kapabilitas layanan mandiri berbasis web (*web-based self-service*).
3. **Pemasaran (*Marketing*):** Mendukung kampanye pemasaran langsung dengan menangkap data prospek/pelanggan, melakukan kualifikasi *leads*, menjadwalkan serta melacak email/surat kampanye, mengevaluasi pelanggan yang menguntungkan vs tidak menguntungkan, dan mengidentifikasi peluang **penjualan silang (*cross-selling*)**—yaitu memasarkan produk pelengkap kepada pelanggan yang sudah ada (misalnya nasabah rekening giro ditawari akun pasar uang atau kredit renovasi rumah).

![[si-crm-campaign-response-channels-07.png]]

**Analisis Teknis Diagram (`Figure 9.7 How CRM Systems Support Marketing`):**
- **Data Grafik Donat:** Menampilkan distribusi respons pelanggan terhadap kampanye promosi Januari 2019 (pada edisi cetak 2021 tercatat identik persentasenya) lintas lima kanal: **Telephone (30,8%)**, **Direct Mail (29,2%)**, **Email (17,3%)**, **Web (16,0%)**, dan **Social Media (6,7%)**.
- **Implikasi Teknis:** Modul pemasaran CRM mengukur efektivitas tiap kanal secara kuantitatif sehingga anggaran kampanye berikutnya dapat dialokasikan ke kanal berimbal hasil tertinggi (misalnya kanal telepon dan surat langsung yang menyumbang 60% respons pada kampanye tersebut).

![[si-crm-software-functional-capabilities-08.png]]

**Analisis Teknis Diagram (`Figure 9.8 CRM Software Capabilities`):**
- **Hierarki Modul:** Lapisan atas adalah basis *Customer Data* bersama yang bercabang ke tiga pilar vertikal:
  - *Sales*: *Account Management* $\rightarrow$ *Lead Management* $\rightarrow$ *Order Management* $\rightarrow$ *Sales Planning* $\rightarrow$ *Field Sales* $\rightarrow$ *Sales Analytics*.
  - *Marketing*: *Campaign Management* $\rightarrow$ *Channel Promotions Management* $\rightarrow$ *Events Management* $\rightarrow$ *Market Planning* $\rightarrow$ *Marketing Operations* $\rightarrow$ *Marketing Analytics*.
  - *Service*: *Service Delivery* $\rightarrow$ *Customer Satisfaction Management* $\rightarrow$ *Returns Management* $\rightarrow$ *Service Planning* $\rightarrow$ *Call Center & Help Desk* $\rightarrow$ *Service Analytics*.
- **Implikasi Teknis:** Setiap pilar memiliki lapisan eksekusi operasional di atas dan lapisan analitik di bagian bawah untuk menutup siklus umpan balik kinerja.

![[si-customer-loyalty-management-process-map-09.png]]

**Analisis Teknis Diagram (`Figure 9.9 Customer Loyalty Management Process Map`):**
- **Alur Logika Pengambilan Keputusan:** Proses dimulai saat sistem menerima permintaan layanan (*Receive service request*), mengambil informasi pelanggan (*Obtain customer information*) dengan terhubung ke *Customer database*.
- **Percabangan Ganda:** Jika informasi pelanggan tersedia (`Yes`), sistem menghitung skor pelanggan (*Score customer*). Jika bernilai tinggi dan loyal (`High value and loyalty?` = `Yes`), agen diarahkan memberikan penawaran khusus dan layanan prioritas (*Provide special offers and service*). Sebaliknya, jika data tidak tersedia (`No`) atau bukan pelanggan bernilai tinggi (`No`), permintaan dirutekan ke agen terbaik (*Route to best agent*) untuk menyelesaikan masalah layanan (*Resolve service issue*).

### 4.4 Operational CRM vs Analytical CRM dan Metrik Bisnis

Perangkat lunak CRM terbagi menjadi dua dimensi yang saling melengkapi:

- **Operational CRM:** Mencakup aplikasi yang berhadapan langsung dengan pelanggan (*customer-facing applications*), seperti otomasi tenaga penjualan (SFA), *call center* dan dukungan layanan pelanggan, serta otomasi pemasaran.
- **Analytical CRM:** Mencakup aplikasi yang menganalisis data pelanggan hasil tangkapan *Operational CRM* dan titik sentuh lainnya menggunakan **gudang data (*customer data warehouse*)** atau platform analitik dengan teknik **OLAP** (*Online Analytical Processing*), **data mining**, dan alat analisis lain untuk mengungkap pola pembelian, segmentasi pasar, serta identifikasi pelanggan yang menguntungkan versus merugikan.

![[si-analytical-crm-data-warehouse-architecture-10.png]]

**Analisis Teknis Diagram (`Figure 9.10 Analytical CRM`):**
- **Input Data (Kiri):** Menggabungkan sembilan kanal interaksi (*Call center, Website, Wireless, Field sales, Direct mail, Email, Retail store, Partner, Social media*) dengan empat sumber data eksternal/pendukung (*Legacy systems, Demographic data, Third-party data, Marketing campaign data*).
- **Pemrosesan Inti (Tengah):** Data dikonsolidasikan ke dalam *Customer data warehouse or analytic platform* yang berinteraksi dua arah dengan mesin *OLAP, Data mining, Other data analysis tools*.
- **Keluaran Strategis (Kanan):** Menghasilkan empat informasi bernilai tinggi: daftar *Profitable customers*, *Market segments*, *Customer profiles*, dan analisis *Churn rates*.

Dua metrik kuantitatif utama yang dievaluasi melalui CRM adalah **Customer Lifetime Value (CLTV)** dan **Churn Rate**:

$$\text{CLTV} = \sum_{t=1}^{T} \frac{R_t - C_t}{(1 + d)^t} - AC$$

*Keterangan:*
- $\text{CLTV}$ : Nilai masa hidup pelanggan bersih bagi perusahaan selama durasi hubungan $T$ periode.
- $R_t$ : Pendapatan (*revenue*) yang dihasilkan dari pelanggan pada periode ke-$t$.
- $C_t$ : Biaya layanan dan pemeliharaan pelanggan pada periode ke-$t$.
- $d$ : Tingkat diskonto (*discount rate*) per periode.
- $AC$ : Biaya akuisisi awal (*acquisition cost*) untuk mendapatkan pelanggan tersebut.

$$\text{Churn Rate} = \frac{C_{\text{hilang}}}{C_{\text{awal}}} \times 100\%$$

*Keterangan:*
- $\text{Churn Rate}$ : Persentase tingkat penghentian langganan/pembelian pelanggan dalam satu periode evaluasi.
- $C_{\text{hilang}}$ : Jumlah pelanggan eksisting yang berhenti menggunakan atau membeli produk/layanan selama periode tersebut.
- $C_{\text{awal}}$ : Total jumlah pelanggan aktif pada awal periode evaluasi (tidak termasuk pelanggan baru yang masuk di tengah periode).

### 4.5 Nilai Bisnis CRM dan Studi Kasus Industri

CRM yang efektif meningkatkan kepuasan pelanggan, menekan biaya pemasaran langsung, mengefektifkan kampanye, menurunkan biaya akuisisi dan retensi, serta menaikkan pendapatan penjualan melalui fokus pada pelanggan paling menguntungkan dan peluang *cross-selling*, sembari menekan *churn rate*.

- **Kenya Airways (Slide Kuliah K8):** Mengintegrasikan data pemesanan dan interaksi penumpang untuk memperbaiki kualitas layanan dan loyalitas di tengah persaingan maskapai regional.
- **Adidas & Salesforce.com (Buku Teks Bab 9):** Dengan penjualan global 1,2 juta pasang sepatu per hari dan saluran e-commerce terpenting yang menghasilkan €5,509 miliar pada 2019, Adidas beralih ke ekosistem **Salesforce.com** (*Marketing Cloud* dengan *Journey Builder* + *Sales Cloud* + *Service Cloud* + *Commerce Cloud* + *DMP* + asisten AI *Einstein*). Penyatuan ini menciptakan pandangan tunggal atas tiap konsumen di seluruh kanal web, aplikasi seluler, media sosial, dan gerai sehingga mencegah kontak berulang antar-divisi dan menghasilkan personalisasi satu-ke-satu secara langsung.

> [!navigasi] Navigasi Subbab
> [[#3. Sistem Manajemen Rantai Pasok (Supply Chain Management / SCM)|Sebelumnya: 3. Manajemen Rantai Pasok (SCM)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Tantangan Implementasi & Aplikasi Perusahaan Generasi Berikutnya|Selanjutnya: 5. Tantangan & Generasi Berikutnya]]

---

## 5. Tantangan Implementasi & Aplikasi Perusahaan Generasi Berikutnya

### 5.1 Tantangan Kritis Implementasi dan Biaya Peralihan

Meskipun menjanjikan efisiensi besar, proyek aplikasi perusahaan sering menghadapi hambatan berat:

1. **Biaya Tinggi & Durasi Panjang:** Implementasi berskala korporat menelan biaya jutaan dolar dan berisiko pembengkakan anggaran (survei Panorama Consulting 2020 terhadap 181 pengguna ERP mencatat 38% proyek mengalami *cost overrun* rata-rata 66% di atas anggaran).
2. **Perubahan Proses Bisnis & Pembelajaran Organisasi:** Perusahaan wajib mendesain ulang proses bisnisnya mengikuti logika perangkat lunak, melatih ulang karyawan untuk peran baru, serta menyelaraskan proses antar-organisasi pada SCM. Kegagalan memetakan proses memicu kerugian besar—seperti **Woolworth's Australia** yang gagal menghasilkan laporan laba-rugi mingguan toko selama hampir 18 bulan saat migrasi ke SAP, dan **Kmart** yang sempat kesulitan memasok rak toko saat mengimplementasikan SCM i2 Technologies akibat model bisnis berbasis promo tajam.
3. **Biaya Peralihan (*Switching Costs*) & Ketergantungan Vendor:** Mengadopsi sistem dari satu vendor besar (seperti SAP atau Oracle) membuat perusahaan sangat mahal untuk berpindah ke vendor lain dan bergantung pada pembaruan serta pemeliharaan vendor tersebut.
4. **Standardisasi, Manajemen, & Pembersihan Data (*Data Cleansing*):** Aplikasi perusahaan menuntut definisi data seragam lintas perusahaan. Contoh sukses meminimalkan kustomisasi terlihat pada **Kennametal** (mengganti ERP berisi >6.400 kustomisasi yang menghabiskan \$10 juta dalam 13 tahun menjadi SAP *plain-vanilla* tanpa kustomisasi) serta **Office Depot** (migrasi ke Oracle ERP Cloud tanpa kustomisasi dengan mengikuti *best practices* bawaan).

### 5.2 Evolusi Aplikasi Perusahaan Generasi Berikutnya

Untuk menjawab kekakuan sistem lama, vendor modern mengembangkan empat arah inovasi utama:

1. **Enterprise Solutions / Suites, SOA, & Cloud Computing:** Sistem ERP, SCM, dan CRM terpisah kini dipadukan menjadi *enterprise suites* / *e-business suites* yang fleksibel, berbasis web, mendukung perangkat seluler (*mobile platforms*), standar **SOA** (*Service-Oriented Architecture*), opsi *open-source*, serta layanan **komputasi awan (*cloud* / on-demand)**. Contohnya **SAP S/4HANA Cloud** (korporasi besar), **SAP Business ByDesign / Business One** (UKM), **Microsoft Dynamics 365**, **NetSuite**, dan pemimpin CRM awan **Salesforce.com**. (Studi kasus **Versum Materials** menunjukkan keberhasilan migrasi *big-bang* dalam 15 bulan ke SAP S/4HANA *private cloud* menggunakan model *Business Partner* tunggal, setelah melakukan tiga siklus pembersihan data).
2. **Social CRM:** Menghubungkan percakapan pelanggan di jejaring sosial (Facebook, LinkedIn, Twitter/X, YouTube) langsung ke proses CRM. Fitur *social-listening* dan *social media analytics* membantu menganalisis sentimen pelanggan, menemukan prospek baru secara langsung, dan mengoptimalkan *click-through rate* (CTR) serta *cost per click* kampanye.
3. **Business Intelligence (BI) Terintegrasi & IoT:** Vendor menyematkan kapabilitas analitik BI (pelaporan fleksibel, analisis *ad hoc*, dasbor digital, skenario *what-if*, visualisasi data, komputasi *in-memory* seperti **SAP HANA**, serta AI seperti **Salesforce Einstein** yang mendorong tambahan pendapatan 9–10%) untuk mengolah volume data raksasa termasuk sensor **Internet of Things (IoT)** dan RFID.
4. **Ketahanan Rantai Pasok Pasca-Krisis (Studi Kasus COVID-19):** Disrupsi pandemi menunjukkan bahwa strategi *lean* berstok tipis (15–30 hari) dan ketergantungan pada satu negara/pemasok membuat rantai pasok rapuh. Ketahanan jangka panjang menuntut **visibilitas rantai pasok menyeluruh (*supply chain visibility*)** (mayoritas perusahaan hanya memiliki visibilitas 20%, padahal dibutuhkan 70–80%), pemetaan sub-pemasok hingga tier bawah (*supply-network mapping*), diversifikasi lokasi pemasok regional, serta pemanfaatan AI dan IoT secara adaptif.

> [!navigasi] Navigasi Subbab
> [[#4. Sistem Manajemen Hubungan Pelanggan (Customer Relationship Management / CRM)|Sebelumnya: 4. CRM]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#6. Bagaimana SIM Membantu Pengembangan Karir|Selanjutnya: 6. Bagaimana SIM Membantu Karir]]

---

## 6. Bagaimana SIM Membantu Pengembangan Karir

Pada skenario rekrutmen **XYZ Global Industrial Components** untuk posisi **Manufacturing Management Trainee** (program rotasi dua tahun), penguasaan konsep bab ini menjadi nilai jual utama lulusan IT/SIM/teknik dengan rincian:

- **Tanggung Jawab Utama:** Bekerja bersama unit bisnis dan tim proyek dalam implementasi **ERP dan sistem manufaktur JDA**, menganalisis kebutuhan bisnis dan data tiap unit, mendokumentasikan perubahan spesifikasi fungsional, menyusun dokumentasi pengguna, serta memantau kendala pasca-implementasi.
- **Kualifikasi & Persiapan Wawancara:** IPK > 3,0; menguasai Microsoft Office (khususnya Excel dan Access); komunikasi serta kepemimpinan tim yang kuat; serta kesiapan menjelaskan peran nyata dalam proyek TI atau pengalaman bekerja dengan modul ERP/JDA, dilengkapi riset tren industri melalui LinkedIn dan literatur konsultan TI.

> [!navigasi] Navigasi Subbab
> [[#5. Tantangan Implementasi & Aplikasi Perusahaan Generasi Berikutnya|Sebelumnya: 5. Tantangan & Generasi Berikutnya]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif Terpisah
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **salinan langsung 19 soal K8** (tanpa variasi, tanpa soal bab lain) dari arsip `Soal/` mata kuliah Sistem Informasi ([`Kuis 3 SI - K8 & K9.pdf`](../Soal/Kuis%203%20SI%20-%20K8%20&%20K9.pdf)).

![[K8_Achieving_Operational_Excellence_and_Customer_Intimacy_Enterprise_Applications_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K8_Achieving_Operational_Excellence_and_Customer_Intimacy_Enterprise_Applications_Soal.html`](../Soal/K8_Achieving_Operational_Excellence_and_Customer_Intimacy_Enterprise_Applications_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#6. Bagaimana SIM Membantu Pengembangan Karir|Sebelumnya: 6. Bagaimana SIM Membantu Karir]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K8: Enterprise Applications (ERP, SCM, CRM)</b>"]

    Root --> B1["<b>1. Sistem Perusahaan (ERP)</b>"]
    Root --> B2["<b>2. Manajemen Rantai Pasok (SCM)</b>"]
    Root --> B3["<b>3. Hubungan Pelanggan (CRM)</b>"]
    Root --> B4["<b>4. Tantangan & Generasi Berikutnya</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Arsitektur Basis Data Terpusat</b><br/>- Integrasi Keuangan, SDM, Produksi, dan Penjualan<br/>- Data transaksi langsung tersedia real-time lintas fungsi<br/>- Menghapus sekat fungsional (functional silos)"]
    B1 --> B1_2["<b>Best Practices & Konfigurasi</b><br/>- Ribuan proses bisnis terdefinisi bawaan vendor<br/>- Penyesuaian via configuration tables, bukan ubah kode<br/>- Kustomisasi berlebih menurunkan kinerja (target &lt; 5%)"]
    B1 --> B1_3["<b>Nilai Bisnis ERP</b><br/>- Menstandardisasi praktik global (Coca-Cola, Alcoa)<br/>- Pangkas siklus requisition-to-pay & biaya operasional<br/>- Menyajikan analisis profitabilitas korporasi terpadu"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Anatomi & Inefisiensi Rantai Pasok</b><br/>- Segmen Upstream (Tier 1-3), Internal, dan Downstream<br/>- Inefisiensi memboroskan hingga 25% biaya operasional<br/>- Strategi Just-in-Time (JIT) vs buffer Safety Stock (SS)"]
    B2 --> B2_2["<b>Distorsi Bullwhip Effect</b><br/>- Fluktuasi permintaan kecil membesar ke arah hulu<br/>- Rasio varians B &gt; 1 menandakan amplifikasi pesanan<br/>- Mitigasi lewat berbagi data POS dan stok dinamis"]
    B2 --> B2_3["<b>Perangkat Lunak & Model Aliran</b><br/>- Planning (demand planning) vs Execution (WMS)<br/>- Pergeseran Push (build-to-stock) ke Pull (build-to-order)<br/>- Jaringan Internet menciptakan concurrent supply chain"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Pandangan Tunggal & Pilar CRM</b><br/>- Integrasi Sales (SFA), Marketing, dan Customer Service<br/>- Perluasan modul PRM (mitra) dan ERM (karyawan)<br/>- Menangkap data dari seluruh touch points pelanggan"]
    B3 --> B3_2["<b>Operational vs Analytical CRM</b><br/>- Operational: Aplikasi customer-facing & layanan harian<br/>- Analytical: Data warehouse, OLAP, dan data mining<br/>- Keluaran: Segmentasi, profil, CLTV, dan Churn Rate"]
    B3 --> B3_3["<b>Nilai Bisnis & Studi Kasus</b><br/>- Mendukung cross-selling & penekanan churn rate<br/>- Adidas: Penyatuan kanal lewat Salesforce Cloud<br/>- Kenya Airways & peta proses loyalitas berbasis skor"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Tantangan Implementasi Kritis</b><br/>- Proyek jutaan dolar, durasi panjang, & cost overrun<br/>- Tuntutan BPR, pelatihan, dan pembersihan data<br/>- Risiko switching costs dan ketergantungan vendor"]
    B4 --> B4_2["<b>Inovasi Generasi Berikutnya</b><br/>- Enterprise suites berbasis Cloud, SOA, & mobile<br/>- Social CRM: Social listening & analisis sentimen<br/>- Embedded BI, SAP HANA, AI Einstein, serta pemetaan IoT"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[K1-K7|Halaman Utama Sistem Informasi]]
