---
title: "Arsitektur Jaringan Lanjut: Review TCP/IP, ATM & AAL, Model Overlay vs Peer (MPLS), IntServ, RSVP, dan DiffServ"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K13"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K13: Arsitektur Jaringan Lanjut (ATM, Model Overlay, MPLS, RSVP, dan DiffServ)

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[K12_Layanan_Jaringan_DHCP_dan_Aplikasi_Internet|K12: Layanan Jaringan dan Aplikasi-aplikasi Internet]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K14_Keamanan_Jaringan_Ancaman_Firewall_dan_Kriptografi|K14: Protokol Keamanan Jaringan & Kriptografi]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-13 (K13)** mengkaji transisi dan evolusi menuju **Arsitektur Jaringan Lanjut (*Advanced Network Architectures*)** untuk menjawab keterbatasan jaringan IP konvensional yang bersifat *best-effort* dalam menghadapi lonjakan lalu lintas multimedia (*real-time*) dan pertumbuhan host berskala eksponensial. Pembahasan dimulai dari tinjauan ulang cakupan jaringan serta tumpukan protokol **TCP/IP**, dilanjutkan dengan analisis mendalam terhadap teknologi **Asynchronous Transfer Mode (ATM)** beserta model tiga bidang **B-ISDN** dan sublapisan **ATM Adaptation Layer (AAL Type 0, 1, 2, 3/4, dan 5/SEAL)**. Selanjutnya, modul membedah taksonomi penerusan paket berkinerja tinggi (*High-Performance Forwarder*) antara **Model Overlay** (*IP over ATM*, *LANE*, *NHRP*, *MPOA*) dan **Model Peer** (**MPLS**), sebelum menutup dengan arsitektur jaminan **Quality of Service (QoS)** di Internet melalui **Integrated Services (IntServ)**, protokol pensinyalan **RSVP**, keterbatasan skalabilitas *per-flow*, serta peralihan menuju **Differentiated Services (DiffServ)**.
> *(Catatan cakupan sumber: Meskipun kata **VPN** tercantum pada judul dek salindia pembuka, salindia K13 berfokus pada TCP/IP, ATM/AAL, IP Forwarding Overlay/MPLS, IntServ/RSVP, dan pengantar DiffServ).*

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Tinjauan Ulang Arsitektur Jaringan dan Suite Protokol TCP/IP|1. Tinjauan Ulang Arsitektur Jaringan dan Suite Protokol TCP/IP]]
>   - [[#1.1 Fungsi Teknologi Jaringan, Cakupan Wilayah, dan Intranet-Extranet-Internet|1.1 Fungsi Teknologi Jaringan, Cakupan Wilayah, dan Intranet-Extranet-Internet]]
>   - [[#1.2 Perbandingan Model Referensi OSI vs Suite Protokol TCP/IP dan Enkapsulasi|1.2 Perbandingan Model Referensi OSI vs Suite Protokol TCP/IP dan Enkapsulasi]]
>   - [[#1.3 Karakteristik Dasar Jaringan IP dan Layanan Best-Effort|1.3 Karakteristik Dasar Jaringan IP dan Layanan Best-Effort]]
> - [[#2. Arsitektur Asynchronous Transfer Mode (ATM) dan Model Referensi B-ISDN|2. Arsitektur Asynchronous Transfer Mode (ATM) dan Model Referensi B-ISDN]]
>   - [[#2.1 Motivasi ATM untuk QoS End-to-End dan Model Referensi B-ISDN Tiga Bidang|2.1 Motivasi ATM untuk QoS End-to-End dan Model Referensi B-ISDN Tiga Bidang]]
>   - [[#2.2 Konversi Trafik Multi-Layanan ke Sel Berukuran Tetap oleh AAL|2.2 Konversi Trafik Multi-Layanan ke Sel Berukuran Tetap oleh AAL]]
>   - [[#2.3 Contoh Arsitektur ATM Dunia Nyata (Broadband Aggregation dan MAGNet)|2.3 Contoh Arsitektur ATM Dunia Nyata (Broadband Aggregation dan MAGNet)]]
> - [[#3. ATM Adaptation Layer (AAL): Klasifikasi Layanan, Sublapisan CS/SAR, dan Efisiensi AAL5|3. ATM Adaptation Layer (AAL): Klasifikasi Layanan, Sublapisan CS/SAR, dan Efisiensi AAL5]]
>   - [[#3.1 Peran Tumpukan TCP/IP di Atas AAL dan Layanan Inti AAL|3.1 Peran Tumpukan TCP/IP di Atas AAL dan Layanan Inti AAL]]
>   - [[#3.2 Klasifikasi Layanan ITU-T (Kelas A, B, X, C, D) dan Pemetaan Protokol AAL|3.2 Klasifikasi Layanan ITU-T (Kelas A, B, X, C, D) dan Pemetaan Protokol AAL]]
>   - [[#3.3 Anatomi Detail Sublapisan Convergence Sublayer (CS) dan Segmentation and Reassembly (SAR)|3.3 Anatomi Detail Sublapisan Convergence Sublayer (CS) dan Segmentation and Reassembly (SAR)]]
>   - [[#3.4 Perbandingan Overhead Protokol: AAL1, AAL3/4, dan AAL5 (SEAL)|3.4 Perbandingan Overhead Protokol: AAL1, AAL3/4, dan AAL5 (SEAL)]]
> - [[#4. Masalah Skalabilitas Inti Internet dan Taksonomi IP Forwarding (Overlay vs Peer/MPLS)|4. Masalah Skalabilitas Inti Internet dan Taksonomi IP Forwarding (Overlay vs Peer/MPLS)]]
>   - [[#4.1 Pertumbuhan Eksponensial Internet, Kemacetan Inti, dan Peningkatan Backbone|4.1 Pertumbuhan Eksponensial Internet, Kemacetan Inti, dan Peningkatan Backbone]]
>   - [[#4.2 Taksonomi High-Performance Forwarder: Destination-Based vs Switched Forwarding|4.2 Taksonomi High-Performance Forwarder: Destination-Based vs Switched Forwarding]]
>   - [[#4.3 Model Overlay (IP over ATM) vs Model Peer (MPLS)|4.3 Model Overlay (IP over ATM) vs Model Peer (MPLS)]]
> - [[#5. Integrated Services (IntServ), Model Layanan QoS, dan Protokol RSVP|5. Integrated Services (IntServ), Model Layanan QoS, dan Protokol RSVP]]
>   - [[#5.1 Konsep Flow-Based QoS, Integrated Services, dan Peran RSVP|5.1 Konsep Flow-Based QoS, Integrated Services, dan Peran RSVP]]
>   - [[#5.2 Tiga Model Layanan Jaringan: Best Effort, Guaranteed Service, dan Controlled Load|5.2 Tiga Model Layanan Jaringan: Best Effort, Guaranteed Service, dan Controlled Load]]
>   - [[#5.3 Arsitektur Router IntServ dan Mekanisme Admission Control (Flow Descriptor)|5.3 Arsitektur Router IntServ dan Mekanisme Admission Control (Flow Descriptor)]]
> - [[#6. Masalah Skalabilitas IntServ dan Transisi Menuju Differentiated Services (DiffServ)|6. Masalah Skalabilitas IntServ dan Transisi Menuju Differentiated Services (DiffServ)]]
>   - [[#6.1 Bottleneck Kompleksitas Per-Flow pada IntServ|6.1 Bottleneck Kompleksitas Per-Flow pada IntServ]]
>   - [[#6.2 Pengenalan Differentiated Services (DiffServ) sebagai Solusi Skalabel IETF|6.2 Pengenalan Differentiated Services (DiffServ) sebagai Solusi Skalabel IETF]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Tinjauan Ulang Arsitektur Jaringan dan Suite Protokol TCP/IP

### 1.1 Fungsi Teknologi Jaringan, Cakupan Wilayah, dan Intranet-Extranet-Internet

Setiap teknologi jaringan fisik dirancang untuk memenuhi himpunan batasan spesifik sehingga **tidak ada satu pun teknologi jaringan tunggal yang optimal untuk seluruh kebutuhan**. Organisasi besar dengan kebutuhan komunikasi yang beragam pada praktiknya mengombinasikan beberapa jaringan fisik sekaligus:
- **Teknologi LAN (*Local Area Network*):** Dioptimalkan untuk komunikasi berkecepatan tinggi melintasi jarak geografis pendek (gedung atau kampus).
- **Teknologi WAN (*Wide Area Network*):** Dioptimalkan untuk menyediakan konektivitas andal melintasi jarak geografis luas (antarkota hingga lintas benua).

![[kdjk-k13-cakupan-jenis-jaringan-01.png]]

**Analisis Teknis Diagram Cakupan Jenis Jaringan:**
Diagram Venn di atas memetakan keterkaitan antara cakupan fisik jaringan (**PAN → LAN → MAN → WAN**) dengan batas administratif aksesnya (**Intranet → Extranet → Internet**):
1. **Lapisan Terdalam — Cakupan Fisik Lokal ke Luas:** Dimulai dari **PAN** (*Personal Area Network*), lalu **LAN** (*Local Area Network*), **MAN** (*Metropolitan Area Network*), hingga **WAN** (*Wide Area Network*). Selain itu, taksonomi skala jarak lengkap mencakup skala mikro hingga global berturut-turut: **Nano → BAN (*Body Area Network*) → PAN → LAN → CAN (*Campus Area Network*) → MAN → RAN (*Regional Area Network*) → WAN**.
2. **Intranet (*"intra" = inside*):** Jaringan internal berbasis teknologi TCP/IP yang hanya dapat diakses secara eksklusif oleh pengguna di dalam satu organisasi, dapat melingkupi beberapa LAN, MAN, hingga WAN privat organisasi tersebut.
3. **Extranet (*"extra" = outside*):** Perluasan terkendali dari Intranet agar mitra bisnis, pemasok, atau pelanggan terotentikasi dari luar organisasi dapat mengakses layanan internal tertentu.
4. **Internet (*"inter" = between*):** Interkoneksi jaringan global antarjaringan (*network of networks*) yang menghubungkan berbagai jaringan publik, privat, akademik, maupun komersial di seluruh dunia.

---

### 1.2 Perbandingan Model Referensi OSI vs Suite Protokol TCP/IP dan Enkapsulasi

![[kdjk-k13-ringkasan-osi-tcpip-02.png]]

**Analisis Teknis Ringkasan Standar OSI hingga TCP/IP:**
Gambar komposit di atas menyatukan lima perspektif fundamental arsitektur komunikasi data:
1. **Model Referensi OSI (7 Lapisan):** Memisahkan fungsi komunikasi menjadi tujuh lapisan dari *Physical* (1) hingga *Application* (7), dengan komunikasi logis *peer-to-peer* pada tiap lapisan antara Perangkat A dan Perangkat B, sedangkan *intermediate node* (router/switch) hanya memproses hingga Lapisan 3 (*Network*).
2. **Pemetaan *TCP/IP Protocol Suite* (4 Lapisan):** Memadatkan lapisan *Application–Presentation–Session* menjadi satu lapisan **Application** (HTTP, POP, SMTP, aplikasi pesan instan), diikuti **Transport** (TCP, UDP), **Internet** (IP, ARP, ICMP, RARP), dan **Datalink / Network Interface** (Ethernet, ATM, Frame Relay).
3. **Proses Enkapsulasi (*Header Stacking*):** Saat `HTTP Request` (*payload*) turun dari lapisan atas ke bawah, tiap lapisan menambahkan kepalanya sendiri: `TCP header` → `IP header` → `Ethernet header` + `FCS` (*Frame Check Sequence* di ekor frame).
4. **Proses Transmisi TCP/IP (*Multiplexing*):** Lapisan Transport bercabang dua menjadi **TCP** (*reliable stream service* untuk HTTP/SMTP) dan **UDP** (*user datagram service* untuk DNS/RTP), yang keduanya mengalir ke **IP** (*best-effort connectionless packet transfer* dibantu ICMP dan ARP) sebelum keluar melalui beragam antarmuka fisik (*Network Interface 1, 2, 3*).
5. **Model Pengiriman End-to-End (*TCP/IP Delivery*):** Host A mengirim paket melintasi beberapa **Router** penghubung (*Net 2 → Net 4 → Net 1 → Net 3*) menuju Host B. Router antara hanya membongkar hingga lapisan **Internet Layer** untuk membaca alamat tujuan IP lalu membungkusnya kembali sesuai antarmuka jaringan tujuan berikutnya.

---

### 1.3 Karakteristik Dasar Jaringan IP dan Layanan Best-Effort

![[kdjk-k13-arsitektur-ip-network-03.png]]

**Analisis Teknis Arsitektur Jaringan IP:**
Protokol **IP (IPv4 maupun IPv6/*next generation*)** dirancang sebagai lapisan penengah (*narrow waist*) yang mampu menyediakan fungsi *internetworking* di atas berbagai teknologi jaringan fisik yang heterogen:
- Bagian atas gambar menunjukkan **IP** sebagai poros tengah antara protokol kendali/resolusi jaringan lokal (**ICMP, ARP, RARP**) dan protokol transportasi (**TCP, UDP**).
- Bagian bawah memperlihatkan mekanisme penyampaian pesan dari *Source* menuju *Destination* melewati *Router* di antara dua jaringan fisik berbeda: lapisan IP bekerja seragam di ujung sumber, router perantara, dan ujung tujuan, sementara bingkai data di lapisan *Network* dapat dipecah (*fragmented*) atau dienkapsulasi ulang menyesuaikan kapasitas MTU jaringan yang dilaluinya.
- **Konsekuensi Keterbatasan:** Karena IP secara bawaan bersifat *connectionless* dan **best-effort**, IP **tidak memberikan jaminan** batas keterlambatan (*delay*), variasi kedatangan paket (*jitter*), kehilangan paket (*packet loss*), ataupun lebar pita (*bandwidth*) minimum bagi aplikasi suara dan video *real-time*.

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ▶️ **Lanjut ke Bab 2:** [[#2. Arsitektur Asynchronous Transfer Mode (ATM) dan Model Referensi B-ISDN|Arsitektur ATM & B-ISDN]]

---

## 2. Arsitektur Asynchronous Transfer Mode (ATM) dan Model Referensi B-ISDN

### 2.1 Motivasi ATM untuk QoS End-to-End dan Model Referensi B-ISDN Tiga Bidang

Untuk mengatasi ketidakmampuan IP klasik dalam menjamin kualitas layanan multimedia, teknologi **ATM (*Asynchronous Transfer Mode*)** dirancang sejak awal guna menyediakan dukungan **Quality-of-Service (QoS) *end-to-end*** untuk spektrum layanan suara, video, dan data secara terpadu dalam satu infrastruktur jaringan cepat berbasis *cell switching*.

![[kdjk-k13-atm-bisdn-reference-model-04.png]]

**Analisis Teknis Model Referensi B-ISDN Tiga Bidang:**
Diagram kubus tiga dimensi (atas) dan alur tumpukan protokol *end-to-end* (bawah) di atas menjelaskan arsitektur standar **B-ISDN (*Broadband Integrated Services Digital Network*)** yang mendasari ATM:
1. **Bidang Pengguna (*User Plane*):** Mengelola transfer informasi data pengguna aktual disertai mekanisme kendali aliran dan pemulihan galat dari ujung ke ujung (*end system* ke *end system*).
2. **Bidang Kendali (*Control Plane*):** Bertanggung jawab atas fungsi pensinyalan (*signaling*), yaitu pembentukan, pengawasan, negosiasi parameter QoS, dan pemutusan koneksi sirkuit virtual (*Virtual Circuit*) sebelum sel pengguna dikirim.
3. **Bidang Manajemen (*Management Plane*):** Terdiri dari *Layer Management* (mengawasi operasi spesifik tiap lapisan) dan *Plane Management* (mengoordinasikan kerja lintas bidang serta fungsi administrasi jaringan secara menyeluruh).
4. **Arsitektur End-to-End (Gambar Bawah):** Perhatikan perbedaan peran node pada jaringan ATM: *End system* menjalankan tumpukan lengkap **PHY → ATM → AAL** guna mengadaptasi data pengguna, sedangkan switch perantara di dalam inti *Network* **hanya memproses lapisan PHY dan ATM** (tanpa membongkar AAL). Hal ini memungkinkan penerusan sel pada level perangkat keras dengan latensi sangat rendah.

---

### 2.2 Konversi Trafik Multi-Layanan ke Sel Berukuran Tetap oleh AAL

![[kdjk-k13-aal-konversi-sel-05.png]]

**Analisis Teknis Konversi Multi-Layanan oleh AAL ke Sel ATM:**
Salah satu kekuatan utama ATM adalah kemampuannya mengangkut tiga jenis trafik dengan karakteristik sangat kontras ke dalam **sel ATM berukuran tetap (53 byte: 5 byte header + 48 byte payload)** melalui peran **ATM Adaptation Layer (AAL)**:
1. **Trafik Suara (*Voice*):** Sinyal analog suara disampling dan dikuantisasi melalui konverter **A/D** menjadi sampel suara digital kontinu berkecepatan tetap ($s_1, s_2, \dots$), kemudian dikemas oleh AAL menjadi deretan sel seragam yang membutuhkan ketepatan waktu tinggi.
2. **Trafik Video:** Sinyal video didigitalkan (**A/D**) menjadi *picture frames*, dikompresi oleh modul *Compression* sehingga menghasilkan *compressed frames* dengan ukuran bervariasi bergantung kompleksitas citra, lalu dipecah oleh AAL menjadi sel-sel yang tetap terikat pada relasi waktu antarframe.
3. **Trafik Data (*Bursty Variable-Length Packets*):** Paket data komputer muncul secara sporadis (*bursty*) dengan panjang variabel; AAL memotong paket-paket panjang tersebut menjadi sel-sel berukuran tetap tanpa memerlukan sinkronisasi waktu ketat seperti suara atau video.

---

### 2.3 Contoh Arsitektur ATM Dunia Nyata (Broadband Aggregation dan MAGNet)

Dalam implementasi penyedia layanan dan pemerintahan berskala besar, ATM berfungsi sebagai jaringan tulang punggung (*backbone*) pemersatu berbagai akses pelanggan yang heterogen.

![[kdjk-k13-arsitektur-atm-broadband-10.png]]

**Analisis Teknis Contoh #1 — Broadband Aggregation dan Leased-Line (Cisco 10000 Series):**
Diagram di atas memperlihatkan integrasi pelanggan korporat (*Business Customer*) berjalur **T1/E1** melalui awan **ATM** menuju *router* agregasi **Cisco 10000 series** dan akhirnya diteruskan ke **IP network**:
- Paket **IP** dari pelanggan ditumpangkan di atas skema **RFC/REC 1483** (*Multiprotocol Encapsulation over ATM AAL5*) yang berjalan langsung di atas infrastruktur transmisi serat optik **SONET/SDH**.
- Dengan memetakan sirkuit pelanggan ke antarmuka ATM konsentrator tunggal (*ATM interface*), penyedia layanan dapat menggabungkan ribuan jalur sewa berkecepatan rendah ke inti *IP network* dengan efisiensi tinggi.

![[kdjk-k13-arsitektur-atm-magnet-11.png]]

**Analisis Teknis Contoh #2 — Arsitektur Jaringan Commonwealth of Massachusetts (MAGNet):**
Diagram di atas memisahkan sisi jaringan instansi (*Agency Networks/Internet*) dan sisi tulang punggung pemerintah negara bagian (**MAGNet**) pada batas **Service Access Point (SAP)**, menghubungkan *Group Hub (GH)* dengan *Core Hub (CH)* melintasi lima skema integrasi:
- **Skema (1)–(3):** Menjembatani LAN klasik melalui *LAN Repeater*, *LAN Bridge*, *Router*, sistem *IBM Mainframe* (SNA/Telnet Server), dan *INTERNET* (melalui *Firewall*) menuju *WAN T1/Frame Relay* serta terhubung pula dengan *ATM MAN/WAN*.
- **Skema (4)–(5):** Mendukung stasiun kerja **Native ATM** secara langsung maupun **LAN Emulation (LANE)** ke **ATM Switch (GH/CH)** dan infrastruktur **ATM MAN/WAN**, membuktikan fleksibilitas ATM untuk mengangkut trafik *legacy* sekaligus trafik berkecepatan tinggi secara berdampingan.

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 1:** [[#1. Tinjauan Ulang Arsitektur Jaringan dan Suite Protokol TCP/IP|Review TCP/IP]] | ▶️ **Lanjut ke Bab 3:** [[#3. ATM Adaptation Layer (AAL): Klasifikasi Layanan, Sublapisan CS/SAR, dan Efisiensi AAL5|ATM Adaptation Layer (AAL)]]

---

## 3. ATM Adaptation Layer (AAL): Klasifikasi Layanan, Sublapisan CS/SAR, dan Efisiensi AAL5

### 3.1 Peran Tumpukan TCP/IP di Atas AAL dan Layanan Inti AAL

![[kdjk-k13-contoh-stack-aal-06.png]]

**Analisis Teknis Tumpukan Protokol TCP/IP di Atas AAL:**
Saat jaringan IP menggunakan ATM sebagai media angkutnya (*transport fabric*), **AAL** berada persis di antara lapisan **IP** dan lapisan **ATM** pada kedua host atau *edge router* yang berkomunikasi melintasi **ATM NETWORK**. Karena sifat aplikasi di atas lapisan ATM sangat beragam (suara, video terkompresi, data paket berorientasi koneksi maupun tanpa koneksi), ITU-T mendefinisikan lima varian protokol adaptasi (**AAL Type 0, AAL Type 1, AAL Type 2, AAL Type 3/4, dan AAL Type 5**).

Secara umum, empat layanan utama yang disediakan oleh lapisan **AAL** adalah:
1. **Segmentation and Reassembly (SAR):** Memecah *Protocol Data Unit (PDU)* berukuran besar dari lapisan atas menjadi potongan sel berkapasitas 48 byte di pengirim, lalu merakitnya kembali secara utuh di penerima.
2. **Penanganan Galat Transmisi (*Handling of transmission errors*):** Mendeteksi bit rusak atau kesalahan muatan menggunakan informasi kontrol maupun *CRC*.
3. **Penanganan Sel Hilang atau Salah Sisip (*Lost and misinserted cell conditions*):** Memanfaatkan nomor urut (*sequence count*) dan penandaan panjang pesan untuk mendeteksi jika ada sel yang hilang di jaringan atau sel asing yang masuk ke aliran koneksi.
4. **Pewaktuan dan Kendali Aliran (*Timing and flow control*):** Mempertahankan kesinkronan waktu antara pengirim dan penerima (terutama untuk layanan *real-time*) serta menjaga laju pengiriman.

---

### 3.2 Klasifikasi Layanan ITU-T (Kelas A, B, X, C, D) dan Pemetaan Protokol AAL

Agar jumlah protokol AAL tidak membengkak untuk setiap aplikasi baru, **ITU-T** mengelompokkan seluruh kebutuhan layanan berdasarkan tiga parameter utama:
1. **Relasi Pewaktuan Pengirim–Penerima (*Timing Relationship*):** *Related* (diperlukan sinkronisasi waktu ketat) vs *Not related*.
2. **Laju Bit (*Bit Rate*):** *Constant Bit Rate (CBR)* vs *Variable Bit Rate (VBR)*.
3. **Mode Koneksi (*Connection Mode*):** *Connection-oriented* vs *Connectionless*.

| Kelas Layanan ITU-T | Contoh Aplikasi | Laju Bit | Relasi Pewaktuan (*Timing*) | Mode Koneksi | Protokol AAL | Karakteristik & Penggunaan Utama |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Class A** | *Circuit emulation* (T1/DS1, E1, $n \times 64\text{ kbit/s}$) | **CBR** (*Constant Bit Rate*) | **Required** (Sinkron) | *Connection-oriented* | **AAL 1** | Menjamin aliran bit kontinu dengan latensi dan *jitter* terprediksi untuk suara dan sirkuit sewa klasik. |
| **Class B** | *Compressed video*, *Voice over ATM*, aplikasi nirkabel | **VBR-RT** (*Variable Bit Rate - Real Time*) | **Required** (Sinkron) | *Connection-oriented* | **AAL 2** | Mendukung paket suara banyak pengguna yang dimultipleks dalam satu koneksi ATM dengan ketergantungan waktu. |
| **Class X** | *Cell relay* (sel mentah) | **VBR** (tanpa pembatasan AAL) | **Not Required** | *Connection-oriented* | **AAL 0** | Dikenal sebagai *raw cells*; memakai seluruh 48 byte *payload* tanpa reservasi field khusus AAL. |
| **Class C** | *Bursty data* (Frame Relay, X.25) | **VBR** | **Not Required** (Asinkron) | *Connection-oriented* | **AAL 3/4** | Data paket berorientasi koneksi dengan verifikasi per sel yang ketat (4 byte overhead per sel). |
| **Class D** | *Datagram service* (SMDS, IP over ATM, Ethernet over ATM, LANE) | **VBR** | **Not Required** (Asinkron) | *Connectionless* | **AAL 3/4 & AAL 5** | **AAL 5** mendominasi trafik data karena jauh lebih ringan dan efisien dibanding AAL 3/4. |

---

### 3.3 Anatomi Detail Sublapisan Convergence Sublayer (CS) dan Segmentation and Reassembly (SAR)

Secara arsitektural, AAL tidak bekerja sebagai satu blok tunggal, melainkan terbagi atas dua sublapisan berurutan sebelum masuk ke lapisan ATM:

```mermaid
flowchart LR
    H["Higher Layer<br/>(IP Packet / Data)"] --> CS["Convergence Sublayer (CS)<br/>Tambah CS-header, Pad, CS-trailer"]
    CS --> SAR["Segmentation & Reassembly (SAR)<br/>Pecah menjadi SAR-PDU (48 byte total)"]
    SAR --> ATM["ATM Layer<br/>Tambah 5-byte Cell Header -> Sel 53 byte"]
```

![[kdjk-k13-detail-lapisan-cs-sar-atm-07.png]]

**Analisis Teknis Anatomi Sublapisan CS dan SAR:**
Diagram empat lapis di atas memvisualisasikan transformasi bertahap sebuah paket data (*Higher layer PDU*) hingga siap dikirim sebagai sel ATM di media fisik:
1. **Higher Layer:** Menghasilkan unit data **PDU** (misalnya paket IP atau frame data) dengan panjang bervariasi.
2. **Convergence Sublayer (CS):** Membungkus PDU lapisan atas dengan menyisipkan **CS-header**, bit pengisi (**Pad**) agar total ukuran menjadi kelipatan bulat dari kapasitas *payload* SAR, serta **CS-trailer** yang membawa informasi pengurutan, kontrol, dan pendeteksi kesalahan tingkat pesan.
3. **Segmentation and Reassembly (SAR):** Memecah hasil rakitan CS menjadi potongan-potongan tetap yang masing-masing dibubuhi **SAR-PDU header** dan **SAR-PDU trailer** (tergantung tipe AAL yang dipakai) sehingga setiap fragmen berukuran pas **48 byte**.
4. **ATM Layer:** Menerima setiap blok 48 byte tersebut sebagai **Cell payload**, lalu menempelkan **5-byte Cell header** (berisi *VPI/VCI*, *PTI*, *CLP*, *HEC*) untuk menghasilkan sel ATM standar berukuran **53 byte**.

---

### 3.4 Perbandingan Overhead Protokol: AAL1, AAL3/4, dan AAL5 (SEAL)

Perbedaan desain antara **AAL 1**, **AAL 3/4**, dan **AAL 5** terletak pada besaran *overhead* per sel untuk kendali kesalahan dan pelacakan segmen:

1. **AAL 1 (1 byte overhead per sel):** Di dalam 48 byte *payload* ATM, AAL 1 mengambil **1 byte (8 bit)** sehingga tersisa **47 byte data pengguna** per sel. Rincian 8 bit overhead tersebut terdiri atas:
   - **1 bit CSI** (*Convergence Sublayer Indication*),
   - **3 bit *Sequence Count*** (mendeteksi sel hilang/salah urutan),
   - **3 bit CRC** (proteksi kesalahan bidang urutan), dan
   - **1 bit *Parity*** (pemeriksaan paritas genap).
2. **AAL 3/4 (4 byte overhead per sel — *Very High Overhead!*):** Dirancang dengan proteksi tingkat sel yang sangat berat dengan memotong **4 byte** di tiap sel sehingga tersisa hanya **44 byte data bersih** per sel:
   - **16-bit (2 byte) Header:** `2 bit` tipe segmen + `4 bit` nomor urut + `10 bit MID` (*Multiplexing Identifier*).
   - **16-bit (2 byte) Trailer:** `6 bit` panjang isi (*length*) + `10 bit CRC`.
   - Efisiensi maksimal muatan data per sel 53 byte hanya mencapai:
     $$\eta_{\text{AAL3/4}} = \frac{44}{53} \approx 83.02\%$$
3. **AAL 5 — *Simple and Efficient Adaptation Layer (SEAL)*:** Dirancang oleh komunitas riset jaringan data untuk **menghapus overhead 4 byte per sel pada AAL 3/4** dengan memindahkan seluruh informasi kontrol dan pemeriksaan integritas ke bagian ekor pesan (*trailer per PDU*), sehingga setiap sel mengangkut penuh **48 byte data pengguna**:
   - Efisiensi muatan sel meningkat mendekati batas teoretis sel ATM:
     $$\eta_{\text{sel ATM}} = \frac{48}{53} \approx 90.57\%$$
   - Mengandalkan hanya **1 bit penanda (*PTI / Payload Type Indicator* flag)** pada *cell header* ATM di sel terakhir untuk menandai batas akhir sebuah PDU (*end-of-message*), lalu meletakkan **8-byte *trailer*** cukup satu kali di akhir PDU tersebut (bukan di setiap sel).

![[kdjk-k13-aal5-segmentasi-sel-08.png]]

**Analisis Teknis Segmentasi Sel pada AAL 5:**
Gambar di atas menunjukkan *User data* utuh dari lapisan atas dipecah secara bersih ke dalam deretan sel berkapasitas penuh **48 bytes of data** dan **5 byte header** masing-masing. Tidak ada header atau trailer tambahan milik SAR di setiap sel pertengahan; hanya pada sel terakhir saja terdapat bit penanda **flag (PTI)** di header serta **8 byte trailer** di penghujung sel terakhir tersebut.

![[kdjk-k13-format-pdu-aal5-09.png]]

**Analisis Teknis Format CS-PDU pada AAL 5:**
Diagram di atas merinci struktur bingkai logis **AAL 5** sebelum dipecah menjadi sel-sel 48 byte:
- **User data:** Muatan aktual dari lapisan atas (hingga $65\,535$ byte).
- **Pad (`0–47 bytes`):** Pengisi (*padding*) agar total panjang keseluruhan $(\text{User data} + \text{Pad} + 8\text{ byte trailer})$ habis dibagi $48\text{ byte}$ tanpa sisa. Secara matematis, panjang padding $P$ adalah:
  $$P = \left(48 - \bigl((L_{\text{data}} + 8) \bmod 48\bigr)\right) \bmod 48$$
- **Control field (`2 bytes`):** Berisi informasi pengguna-ke-pengguna (*CPCS-UU*) dan penanda umum (*CPI*).
- **Length field (`2 bytes`):** Menyimpan panjang akurat *User data* agar penerima dapat membuang *Pad* secara presisi saat perakitan ulang (*reassembly*).
- **CRC-32 (`4 bytes`):** *Cyclic Redundancy Check* 32-bit yang memverifikasi keutuhan seluruh PDU secara menyeluruh dalam satu kali pengecekan di penerima, jauh lebih efisien dibanding memeriksa CRC per sel seperti pada AAL 3/4. Oleh karena itu, **AAL 5 dinyatakan sebagai protokol AAL terbaik untuk trafik data** (*classic IP over ATM*, *Ethernet over ATM*, *SMDS*, dan *LANE*).

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 2:** [[#2. Arsitektur Asynchronous Transfer Mode (ATM) dan Model Referensi B-ISDN|Arsitektur ATM & B-ISDN]] | ▶️ **Lanjut ke Bab 4:** [[#4. Masalah Skalabilitas Inti Internet dan Taksonomi IP Forwarding (Overlay vs Peer/MPLS)|IP Forwarding & Overlay/MPLS]]

---

## 4. Masalah Skalabilitas Inti Internet dan Taksonomi IP Forwarding (Overlay vs Peer/MPLS)

### 4.1 Pertumbuhan Eksponensial Internet, Kemacetan Inti, dan Peningkatan Backbone

Pertumbuhan Internet berlangsung secara eksponensial dari tiga dimensi sekaligus: **jumlah host**, **jumlah domain** (terlihat dari alokasi IP global APNIC, RIPE NCC, ARIN, Level 3, dsb.), serta **permintaan trafik** (data ITU mencatat persentase pengguna Internet global terus menanjak tajam antara 2008 hingga 2013 di seluruh kawasan dunia).

Lonjakan permintaan trafik ini memicu tiga masalah kinerja serius (*Performance Problem Issues*) pada jaringan:
1. Membebani secara berat infrastruktur jaringan inti (*stressing existing infrastructures in the core networks*).
2. Memicu keruntuhan akibat kemacetan (*congestion collapse*).
3. Menurunkan kinerja jaringan secara keseluruhan (*degradation of network performance*).

![[kdjk-k13-upgrade-backbone-atm-router-12.png]]

**Analisis Teknis Solusi Peningkatan Infrastruktur Backbone:**
Menghadapi ledakan trafik inti tersebut, penyedia layanan (*service providers*) wajib melakukan pemutakhiran (*upgrade*) secara serempak pada tiga elemen pada gambar di atas:
- **Jalur Transmisi / Backbone:** Menggunakan tautan berkecepatan tinggi berbasis teknologi **ATM**.
- **Router Inti (ikon bundar bertanda panah):** Melakukan pengambilan keputusan rute antarjaringan secara cepat.
- **Switch Akses/Distribusi (ikon persegi bertanda panah):** Melakukan penyambungan paket berlatensi rendah di tingkat lokal dan agregasi.

---

### 4.2 Taksonomi High-Performance Forwarder: Destination-Based vs Switched Forwarding

Untuk mempercepat proses penerusan paket di dalam inti jaringan, desain *High-Performance Forwarder* diklasifikasikan ke dalam dua paradigma utama seperti ditunjukkan pada taksonomi berikut:

![[kdjk-k13-taksonomi-ip-forwarding-13.png]]

**Analisis Teknis Taksonomi High-Performance Forwarder:**
Pohon klasifikasi di atas membagi pendekatan penerusan paket berkecepatan tinggi menjadi dua cabang utama:

1. **(1) Pure Destination-Based Forwarding (*Lookup Based on IP Address*):**
   - Tetap mempertahankan paradigma penerusan berbasis pemeriksaan alamat IP tujuan seperti pada *router* konvensional, tetapi mengatasi kemacetan internal dengan memodifikasi arsitektur perangkat keras *router*.
   - **Solusi Arsitektural:** Mengganti *bus backplane* (yang memaksa paket mengantre bergantian) dengan **switch backplane** guna memungkinkan penerusan paket secara simultan antarport, serta menempatkan mesin pencarian tabel IP (*IP lookup engine*) khusus di **setiap antarmuka (*per-interface*)** untuk meningkatkan skalabilitas (diterapkan pada desain *gigabit routers*).

2. **(2) Switched Forwarding:**
   - Menyederhanakan proses pencarian rute dengan **mengganti pencocokan prefiks IP berpanjang variabel (*longest-prefix match*) yang mahal dengan label pendek berpanjang tetap (*short, fixed-length labels*)**.
   - Pencarian label memakai mekanisme **pengindeksan langsung (*direct indexing*)** di perangkat keras (jauh lebih cepat dibanding implementasi pencarian alamat IP berbasis perangkat lunak/*firmware*).
   - **Contoh pada IP over ATM:** Menggunakan nilai **VPI (*Virtual Path Identifier*)** dan **VCI (*Virtual Channel Identifier*)** yang datang sebagai indeks langsung ke entri tabel koneksi untuk segera mengetahui VPI/VCI keluar serta port tujuan hanya dalam waktu **satu sel (*one cell time*)**.

---

### 4.3 Model Overlay (IP over ATM) vs Model Peer (MPLS)

Cabang *Switched Forwarding* selanjutnya terbagi menjadi dua model arsitektural, yakni **(a) Model Overlay** dan **(b) Model Peer**:

| Aspek Pembanding | (a) Model Overlay | (b) Model Peer — **MPLS (*Multiprotocol Label Switching*)** |
| :--- | :--- | :--- |
| **Filosofi Arsitektur** | Menjalankan jaringan IP sebagai lapisan logis terpisah (*overlay*) di atas jaringan *switching* fisik (umumnya ATM) yang memiliki sistem pengalamatan dan *routing* sendiri. | Mengintegrasikan kontrol *routing* IP secara langsung dengan mekanisme *label switching* perangkat keras dalam satu bidang kendali yang setara (*peer*). |
| **Contoh Protokol & Standar** | • **Classical IP over ATM**<br/>• **LAN Emulation (LANE)**<br/>• **Next-Hop Resolution Protocol (NHRP)**<br/>• **Multiprotocol over ATM (MPOA)** | • **MPLS (*Multiprotocol Label Switching*)** — dinyatakan sebagai model paling menjanjikan untuk pendekatan *peer model*. |
| **Mekanisme Penerusan** | Memetakan alamat IP ke sirkuit virtual ATM (**VPI/VCI**) di batas jaringan; tabel *routing* IP terpisah dari manajemen koneksi ATM. | Paket IP diberi label pendek berpanjang tetap saat masuk domain MPLS, lalu diteruskan oleh *Label Switching Router* berdasarkan label tanpa *IP lookup* berulang. |
| **Keunggulan & Kelemahan** | Memanfaatkan kecepatan *switching* ATM yang sudah ada, namun menimbulkan kerumitan ganda karena pengelola jaringan harus mengurus dua topologi dan protokol pensinyalan terpisah. | Menghilangkan kesenjangan semantik antara lapisan IP dan *data link*, menyederhanakan manajemen topologi tunggal, serta mempermudah *Traffic Engineering* dan QoS. |

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 3:** [[#3. ATM Adaptation Layer (AAL): Klasifikasi Layanan, Sublapisan CS/SAR, dan Efisiensi AAL5|ATM Adaptation Layer (AAL)]] | ▶️ **Lanjut ke Bab 5:** [[#5. Integrated Services (IntServ), Model Layanan QoS, dan Protokol RSVP|IntServ & RSVP]]

---

## 5. Integrated Services (IntServ), Model Layanan QoS, dan Protokol RSVP

### 5.1 Konsep Flow-Based QoS, Integrated Services, dan Peran RSVP

Model **Integrated Services (IntServ)** dirancang agar jaringan IP mampu memberikan layanan **"Better than Best Effort"** khususnya bagi aplikasi suara dan video *real-time*. Konsep dasarnya bertumpu pada entitas **flow** (*aliran paket IP yang dihasilkan oleh satu pengirim menuju satu tujuan yang membutuhkan perlakuan QoS seragam*).

Untuk menjamin QoS bagi setiap *flow* individual di Internet, dibutuhkan mekanisme manajemen lalu lintas di setiap router sepanjang lintasan:
- **Klasifikasi Paket (*Packet classification*):** Mengidentifikasi *flow* milik setiap paket yang datang.
- **Penjadwalan (*Scheduling*):** Menentukan urutan transmisi paket pada antrean keluaran agar batas keterlambatan terpenuhi.
- **Kontrol Penerimaan (*Admission control*):** Memutuskan apakah router masih memiliki sumber daya (*buffer* dan *bandwidth*) untuk menerima *flow* baru tanpa merusak jaminan *flow* yang sudah berjalan.
- **Pensinyalan Sumber Daya via RSVP (*Resource Reservation Protocol*):** RSVP bertindak sebagai protokol pembawa pesan reservasi eksplisit *buffer* dan *bandwidth* bagi setiap *flow* di **setiap node** di sepanjang jalur lintasan yang direncanakan.

![[kdjk-k13-alokasi-rsvp-per-node-15.png]]

**Analisis Teknis Kinerja End-to-End dan Alokasi RSVP Per-Node:**
Diagram di atas menggambarkan aliran paket (*garis kurva oranye*) melintasi tiga router berurutan (**Router 1 → Router 2 → Router 3**):
- Kinerja *end-to-end* yang dirasakan oleh sebuah *flow* (*delay*, *jitter*, *packet loss*, dan *bandwidth*) merupakan akumulasi kinerja per-switch di setiap hop (*Router 1, Router 2, dan Router 3*).
- Kinerja di masing-masing switch bergantung pada dua hal: pemrosesan per-paket yang berlaku umum untuk seluruh paket (*tanda panah putus-putus*) serta perlakuan spesifik per-koneksi/per-kelas (*kotak merah jingga* yang menunjukkan *buffer* dan alokasi antrean yang direservasi khusus).
- **Kewajiban RSVP:** Agar jaminan *end-to-end* terwujud, RSVP harus memesan alokasi sumber daya secara eksplisit untuk *flow* bersangkutan di **semua router sepanjang jalur** tanpa kecuali.

---

### 5.2 Tiga Model Layanan Jaringan: Best Effort, Guaranteed Service, dan Controlled Load

Di dalam arsitektur jaringan modern dan IntServ, terdapat tiga model layanan jaringan yang ditawarkan kepada aplikasi:

| Model Layanan | Sasaran Trafik & Jaminan | Mekanisme Pengendalian (*Shaping & Policing*) | Rumus / Parameter Teknis |
| :--- | :--- | :--- | :--- |
| **1. Best Effort Service** | Untuk trafik elastis (*web, email*); **tidak ada jaminan** delay/loss. Pada beban jaringan rendah, tetap memadai untuk banyak kelas trafik. | Antrean standar *First-In First-Out (FIFO)* tanpa reservasi sumber daya. | Tidak ada batas matematis delay maupun bandwidth minimum. |
| **2. Guaranteed Service** | Untuk aplikasi *real-time* ketat yang memerlukan **batas atas delay pasti (*firm delay bound*)** dan **jaminan *bandwidth* tersedia**. | • Setiap *flow* dibentuk (*shaped*) oleh **leaky bucket $(b, r)$** ($b$ = ukuran *token bucket*, $r$ = *token rate*).<br/>• Dilakukan *policing* untuk kepatuhan laju.<br/>• Direservasi laju bit $R > r$ di setiap node menggunakan *Weighted Fair Queueing (WFQ)*. | $$D \le \frac{b}{R} + \frac{(H - 1)m}{R} + \sum_{j=1}^{H} \frac{M}{R_j}$$ |
| **3. Controlled Load Service** | Untuk aplikasi yang menoleransi sedikit delay namun sensitif terhadap kepadatan berlebih. Setara **"Best Effort under Light Traffic"** (delay rendah & kehilangan rendah, **tanpa jaminan kuantitatif mutlak**). | • Lebih sederhana daripada *Guaranteed Service*.<br/>• *Flow* tetap dibentuk dengan **leaky bucket $(b, r)$**.<br/>• *Admission control* membatasi volume total kelas ini.<br/>• Laju bit direservasi untuk keseluruhan kelas; paket yang melanggar batas (*non-conforming*) diturunkan ke layanan *best effort*. | Menggunakan batas agregat kelas agar kondisi antrean selalu menyerupai jaringan berbeban ringan. |

**Penjelasan Variabel Formula Batas Delay *Guaranteed Service*:**
Pada persamaan $D \le \frac{b}{R} + \frac{(H - 1)m}{R} + \sum_{j=1}^{H} \frac{M}{R_j}$:
- $D$: Batas atas total *queuing delay* dari ujung ke ujung (*end-to-end delay bound*).
- $b$: Ukuran *token bucket* (kapasitas *burst* maksimum yang diperbolehkan dalam bit/byte).
- $R$: Laju bit (*bandwidth*) yang direservasi di setiap node (dengan syarat $R > r$, di mana $r$ adalah laju pengisian token).
- $H$: Jumlah *hop* (*router*) sepanjang lintasan dari pengirim ke penerima.
- $m$: Ukuran paket maksimum di dalam *flow* bersangkutan.
- $M$: Ukuran paket maksimum yang diizinkan di seluruh jaringan (*maximum packet size in network*).
- $R_j$: Laju bit (*transmission rate*) dari tautan fisik ke-$j$.

Suku $\frac{b}{R}$ merepresentasikan waktu pengurasan ledakan trafik (*burst drain time*) pada *leaky bucket*, suku $\frac{(H-1)m}{R}$ adalah kontribusi serialisasi paket *flow* itu sendiri di router-router sepanjang jalur, dan $\sum_{j=1}^{H} \frac{M}{R_j}$ memperhitungkan keterlambatan akibat satu paket berukuran maksimum $M$ dari aliran lain yang sedang terlanjur dikirim di setiap tautan $j$ (*non-preemptive transmission delay*).

---

### 5.3 Arsitektur Router IntServ dan Mekanisme Admission Control (Flow Descriptor)

![[kdjk-k13-model-router-intserv-14.png]]

**Analisis Teknis Model Router IntServ:**
Diagram arsitektur router IntServ di atas terbagi menjadi **Bidang Kendali (*Control Plane* — paruh atas)** dan **Bidang Data (*Data Plane* — paruh bawah)** dengan empat fungsi inti yang disorot pada kotak sisi kanan:
1. **Routing agent → Routing database:** Mengelola protokol *routing* standar untuk menentukan lintasan menuju alamat tujuan dan menyuapi informasi rute ke *Classifier*.
2. **Reservation agent (RSVP) & Management agent:** Menerima permintaan reservasi sumber daya dari host/router lain maupun kebijakan manajemen jaringan.
3. **Admission control (*"Accept/reject a flow"*):** Menilai apakah kapasitas *Traffic control database* masih mencukupi untuk menerima aliran baru; jika diterima, parameter *flow* dicatat ke *Traffic control database*.
4. **Input driver → Classifier (*"Identify a packet's flow"*):** Memeriksa *header* paket yang masuk guna memetakannya ke *flow* atau kelas QoS yang sesuai berdasarkan *Routing database* dan *Traffic control database*.
5. **Packet scheduler & Output driver (*"Buffering to control loss"* & *"Transmission scheduling to control delay"*):** Menempatkan paket ke antrean *buffer* terpisah (untuk menekan *loss*) dan menjadwalkan pengirimannya ke tautan keluar (untuk menekan *delay* sesuai janji WFQ/QoS).

**Mekanisme Negosiasi *Admission Control* (*Flow Descriptor*):**
Saat sebuah *flow* individu bernegosiasi untuk diterima ke dalam jaringan oleh setiap node di sepanjang jalur, permintaannya dibungkus dalam **Flow Descriptor** yang memiliki dua komponen:
1. **Filter Specification (*filterspec*):** Menyediakan informasi identifikasi paket (seperti pasangan alamat IP sumber/tujuan dan nomor port) yang dibutuhkan oleh *Classifier* agar dapat mengenali paket mana saja yang termasuk dalam *flow* tersebut.
2. **Flow Specification (*flowspec*):** Mendeskripsikan profil trafik dan syarat QoS yang diminta melalui dua sub-spesifikasi:
   - **Traffic Specification (*Tspec*):** Menggambarkan karakteristik trafik pengirim dalam parameter *token bucket* $(b, r)$.
   - **Request Specification (*Rspec*):** Mendefinisikan kebutuhan QoS yang diinginkan aplikasi dalam ukuran *bandwidth*, batas *delay*, dan *packet loss*.

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 4:** [[#4. Masalah Skalabilitas Inti Internet dan Taksonomi IP Forwarding (Overlay vs Peer/MPLS)|IP Forwarding & Overlay/MPLS]] | ▶️ **Lanjut ke Bab 6:** [[#6. Masalah Skalabilitas IntServ dan Transisi Menuju Differentiated Services (DiffServ)|Skalabilitas IntServ & DiffServ]]

---

## 6. Masalah Skalabilitas IntServ dan Transisi Menuju Differentiated Services (DiffServ)

### 6.1 Bottleneck Kompleksitas Per-Flow pada IntServ

Meskipun IntServ dan RSVP mampu memberikan jaminan QoS *end-to-end* yang ketat secara matematis, arsitektur ini **gagal berskala (*not scalable*)** di router inti Internet berukuran besar (*backbone*) karena jumlah aliran aplikasi (*application flows*) dapat membengkak hingga jutaan sesi secara bersamaan.

![[kdjk-k13-kompleksitas-intserv-16.png]]

**Analisis Teknis Titik Kemacetan Kompleksitas pada IntServ:**
Dua lingkaran merah pada diagram router IntServ di atas menandai dua sumber utama pembengkakan kompleksitas komputasi dan memori ketika jumlah *flow* membengkak secara ekstrem:
1. **Beban di Bidang Kendali (Lingkaran Atas — *Admission Control*):**
   - Setiap router inti harus membangun (*set up*), menyimpan status (*soft state*), memperbarui secara periodik melalui pesan RSVP, dan membubarkan ratusan ribu hingga jutaan catatan *flow* individual di *Traffic control database*.
   - Hal ini memicu **beban pemrosesan (*processing load*) sangat tinggi** pada CPU router.
2. **Beban di Bidang Data (Lingkaran Bawah — *Traffic Management*):**
   - Diperlukan **Per-flow classifier** yang harus memeriksa multi-field header setiap paket terhadap tabel aturan raksasa.
   - Diperlukan **Per-flow queueing** dan **Per-flow scheduling** yang membutuhkan ukuran tabel sangat besar (*huge table sizes*) serta **kompleksitas perangkat keras yang sangat mahal** untuk menyangga jutaan antrean terpisah pada kecepatan tautan multi-gigabit.
- **Kesimpulan Kritis:** ***IntServ is not scalable*** untuk diterapkan di tulang punggung Internet publik.

---

### 6.2 Pengenalan Differentiated Services (DiffServ) sebagai Solusi Skalabel IETF

Untuk memecahkan kebuntuan skalabilitas yang dialami IntServ, **IETF (*Internet Engineering Task Force*)** memperkenalkan model **Differentiated Services (DiffServ)**:
- Alih-alih melacak status, antrean, dan reservasi untuk *setiap flow individual* di seluruh router inti, **DiffServ mengelompokkan trafik menjadi sejumlah kecil kelas agregat layanan (*levels of QoS classes*)** pada batas tepi jaringan (*edge router*).
- Router di dalam inti jaringan (*core routers*) cukup membaca penanda kelas paket berukuran ringkas di header IP (tanpa pensinyalan RSVP per-aliran dan tanpa *Traffic control database* berisi jutaan *flow*), sehingga mampu memberikan perlakuan diferensiasi QoS yang **jauh lebih skalabel** pada kecepatan tulang punggung Internet. *(Pembahasan mendetail mengenai mekanisme DiffServ dan QoS manajemen jaringan dilanjutkan pada pertemuan K15).*

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 5:** [[#5. Integrated Services (IntServ), Model Layanan QoS, dan Protokol RSVP|IntServ & RSVP]] | ▶️ **Lihat Ringkasan Visual:** [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K13: Arsitektur Jaringan Lanjut</b>"]

    Root --> B1["<b>1. Review TCP/IP & Kebutuhan Jaringan</b>"]
    Root --> B2["<b>2. Arsitektur ATM & Model B-ISDN</b>"]
    Root --> B3["<b>3. ATM Adaptation Layer (AAL)</b>"]
    Root --> B4["<b>4. IP Forwarding: Overlay vs MPLS</b>"]
    Root --> B5["<b>5. Integrated Services & Protokol RSVP</b>"]
    Root --> B6["<b>6. Skalabilitas IntServ & DiffServ</b>"]

    B1 --> B1_1["<b>Cakupan Jaringan & Batas Akses</b><br/>- Skala fisik: Nano-BAN-PAN-LAN-CAN-MAN-RAN-WAN<br/>- Batas administratif: Intranet, Extranet, Internet"]
    B1 --> B1_2["<b>Keterbatasan Best-Effort TCP/IP</b><br/>- IP menjembatani media fisik via best-effort<br/>- Tidak ada jaminan delay, jitter, loss untuk real-time"]

    B2 --> B2_1["<b>Tiga Bidang B-ISDN & Sel 53B</b><br/>- User, Control (signaling), dan Management plane<br/>- Core switch hanya proses PHY & ATM demi latensi rendah"]
    B2 --> B2_2["<b>Integrasi Multi-Layanan</b><br/>- Voice, video terkompresi, dan data dipecah ke sel 53B<br/>- Contoh nyata: Cisco 10000 (REC 1483) & MAGNet"]

    B3 --> B3_1["<b>Klasifikasi ITU-T & Sublapisan</b><br/>- Kelas A (AAL1), B (AAL2), X (AAL0), C-D (AAL3/4, AAL5)<br/>- Sublapisan CS (header/pad/trailer) lalu SAR (sel 48B)"]
    B3 --> B3_2["<b>Efisiensi Overhead AAL5 (SEAL)</b><br/>- AAL1: 1B/sel; AAL3/4: 4B/sel (83.02% efisiensi)<br/>- AAL5: penuh 48B data/sel + 8B trailer/PDU (terbaik utk data)"]

    B4 --> B4_1["<b>Taksonomi High-Performance Forwarder</b><br/>- Pure destination-based: switch backplane & lookup per-port<br/>- Switched forwarding: label pendek fixed-length di hardware"]
    B4 --> B4_2["<b>Model Overlay vs Peer (MPLS)</b><br/>- Overlay (IP/ATM, LANE, NHRP, MPOA): 2 layer kontrol terpisah<br/>- Peer (MPLS): satukan IP routing & label switching"]

    B5 --> B5_1["<b>Model Layanan & Rumus Delay</b><br/>- Best Effort, Controlled Load, Guaranteed Service (WFQ)<br/>- Batas delay: b/R + (H-1)m/R + sum(M/Rj) via (b,r) bucket"]
    B5 --> B5_2["<b>Router IntServ & RSVP Admission</b><br/>- RSVP pesan buffer/bandwidth di setiap router jalur<br/>- Flow Descriptor: filterspec + flowspec (Tspec & Rspec)"]

    B6 --> B6_1["<b>Bottleneck Per-Flow pada IntServ</b><br/>- Per-flow classifier, queue, scheduler memicu tabel raksasa<br/>- Beban setup jutaan flow membebani CPU -> tidak skalabel"]
    B6 --> B6_2["<b>Transisi ke DiffServ (IETF)</b><br/>- Mengelompokkan trafik menjadi beberapa kelas agregat QoS<br/>- Tanpa state per-flow di core router -> skalabel untuk Internet"]
```

---

> [!navigasi] Navigasi Akhir Bab
> ◀️ **Sebelumnya:** [[K12_Layanan_Jaringan_DHCP_dan_Aplikasi_Internet|K12: Layanan Jaringan dan Aplikasi-aplikasi Internet]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K14_Keamanan_Jaringan_Ancaman_Firewall_dan_Kriptografi|K14: Protokol Keamanan Jaringan & Kriptografi]]
