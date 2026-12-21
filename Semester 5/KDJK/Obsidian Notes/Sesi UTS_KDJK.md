---
title: "Komunikasi Data dan Jaringan Komputer"
course: "Komunikasi Data dan Jaringan Komputer (KDJK)"
date: 2026-10-07
tags:
  - course/kdjk
  - type/academic-note
  - semester-5
aliases:
  - "Komunikasi Data dan Jaringan Komputer"
  - "KDJK"
  - "Data Communications and Computer Networks"
source: "MK Komunikasi Data dan Jaringan Komputer - Departemen Ilmu Komputer IPB University"
---

# **📘 Komunikasi Data dan Jaringan Komputer (MK KDJK - IPB University)**

> [!abstract] Ikhtisar Mata Kuliah & Silabus Semester 5
> Basis pengetahuan komprehensif mata kuliah **Komunikasi Data dan Jaringan Komputer (KDJK)**, Departemen Ilmu Komputer, IPB University. Dokumen terpadu ini menyajikan landasan teoretis, perancangan arsitektur, formalisasi matematis, serta implementasi praktis protokol komunikasi dan jaringan modern—merentang dari prinsip transduksi sinyal fisik, pensaklaran (*switching*), multiplexing, model hierarki OSI dan TCP/IP, protokol kontrol tautan data, jaringan nirkabel dan lokal (LAN), perutean (*routing*) berskala global, hingga dinamika ekonomi, regulasi, dan keamanan siber yang menggerakkan infrastruktur Internet masa kini.

---

## **📑 Navigasi Modul Perkuliahan**

- [[#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi]]
- [[#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan]]
- [[#📚 Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)|Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)]]
- [[#📚 Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)|Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)]]
- [[#📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)|Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)]]
- [[P8_Packet_Switching_Networks|Pertemuan 8: Jaringan Packet-Switching dan Algoritma Perutean (Modul Terpisah)]]
- [[P9_TCP_IP_Internetworking_dan_Classful_IPv4|Pertemuan 9: TCP/IP Internetworking & Classful IPv4 (Modul Terpisah)]]
- [[P10_Subnetting_CIDR_dan_IPv6|Pertemuan 10: Pengalamatan Subnet, CIDR, dan VLSM (Modul Terpisah)]]
- [[P11_Aplikasi_Internet_dan_Layanan_Jaringan|Pertemuan 11: Aplikasi Internet dan Layanan Jaringan (Modul Terpisah)]]

---

# **📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan perdana ini menguraikan fondasi fundamental **Layanan dan Jaringan Komunikasi (*Communication Services & Networks*)** berdasarkan silabus Leon-Garcia dan Widjaja. Dekonstruksi diawali dari hakikat pemisahan antara **layanan (*services*)** sebagai kapabilitas dasar transfer informasi dan **aplikasi (*applications*)** yang dibangun di atasnya, serta pemetaan komponen fisik jaringan ke dalam dikotomi **peralatan (*equipment*)** dan **fasilitas transmisi (*facilities*)**. Selanjutnya, dibedah secara komparatif evolusi historis dari **tiga pilar arsitektur utama**: (1) **Jaringan Telegraf** berbasis *message switching (store-and-forward)* digital primitif; (2) **Jaringan Telepon** berbasis *circuit switching* analog yang memecahkan krisis konektivitas kuadratik ($\mathcal{O}(N^2)$ problem) melalui sentral telepon (*Central Office*) dan sakelar otomatis elektromekanik Strowger, hingga bermutasi ke era digitalisasi PCM/TDM dan transmisi optik DWDM multi-terabit; serta (3) **Jaringan Komputer dan ARPANET** yang memperkenalkan revolusi *packet switching*, perutean terdistribusi, kontrol kongesti/aliran, Ethernet CSMA/CD, hingga fondasi arsitektur protokol Internet (IP, TCP, UDP, DNS). Pembahasan ditutup dengan telaah multidimensi mengenai konvergensi pensaklaran, aplikasi multimedia, runtuhnya asumsi kepercayaan (*end of trust*), model komputasi P2P, serta segitiga emas keberhasilan layanan baru yang dipandu oleh Hukum Moore, Efek Jaringan Metcalfe, dinamika Kurva-S, dan regulasi badan standarisasi global (IETF, ITU, IEEE 802).

---

## **📑 Daftar Isi**

- [[#1. Fundamental Konsep Layanan Komunikasi dan Jaringan]]
  - [[#1.1 Hakikat Jaringan Komunikasi: Definisi Formal, Peralatan, dan Fasilitas]]
  - [[#1.2 Dikotomi Fundamental: Layanan Komunikasi (Services) vs Aplikasi Jaringan (Applications)]]
  - [[#1.3 Taksonomi Layanan Dasar Komunikasi]]
  - [[#1.4 Arsitektur Komputasi: Client-Server vs Peer-to-Peer (P2P) Overlay Networks]]
- [[#2. Komponen Inti dan Topologi Hierarki Jaringan]]
  - [[#2.1 Dekonstruksi Komponen Inti: Switch dan Multiplexer]]
  - [[#2.2 Topologi Jaringan Hierarkis: Jaringan Metropolitan dan Jaringan Nasional]]
  - [[#2.3 Enam Fungsi Esensial Jaringan Komunikasi (The Essential Network Functions)]]
- [[#3. Evolusi Tiga Pilar Arsitektur Jaringan Historis]]
  - [[#3.1 Pilar 1 - Jaringan Telegraf: Transmisi Digital Awal dan Message Switching]]
  - [[#3.2 Pilar 2 - Jaringan Telepon Analog: Transduksi Akustik-Listrik dan Pensinyalan]]
  - [[#3.3 Krisis Topologi: Masalah N Kuadrat (The N^2 Problem) dan Kongesti Tiang Fisik]]
  - [[#3.4 Solusi Circuit Switching: Sentral Telepon (Central Office) dan Operator Manual]]
  - [[#3.5 Otomatisasi Sakelar Elektromekanik: Sakelar Rotary Strowger dan Penomoran Desimal]]
  - [[#3.6 Struktur Hierarki Jaringan Telepon: Central Office, Tandem, dan Toll Switch]]
- [[#4. Digitalisasi Jaringan Telepon dan Transmisi Kecepatan Tinggi]]
  - [[#4.1 Modulasi Kode Pulsa (Pulse Code Modulation / PCM) dan Teorema Nyquist]]
  - [[#4.2 Time Division Multiplexing (TDM) dan Sistem T-1 Carrier]]
  - [[#4.3 Sakelar Digital (Digital Switching) dan Komunikasi Seluler Digital]]
  - [[#4.4 Ledakan Bandwidth Serat Optik: SONET, OC-192, dan DWDM Multi-Terabit]]
- [[#5. Kelahiran dan Evolusi Jaringan Komputer]]
  - [[#5.1 Jaringan Berorientasi Terminal: Time-Sharing, Modem, dan Jalur Telepon]]
  - [[#5.2 Pengendalian Akses Media Awal: Saluran Multidrop dan Protokol Polling]]
  - [[#5.3 Statistical Multiplexing dan Mekanisme Store-and-Forward Frame]]
  - [[#5.4 Protokol Pengendalian Kesalahan: CRC dan Pensinyalan ACK/NAK]]
  - [[#5.5 Keterbatasan Topologi Pohon Menuju Jaringan Antar-Host (Computer-to-Computer)]]
- [[#6. Revolusi Packet Switching dan Arsitektur ARPANET]]
  - [[#6.1 Paradigma Packet Switching: Segmentasi Pesan dan Reduksi Latensi Transmisi]]
  - [[#6.2 Mekanisme Perutean Terdistribusi ARPANET (Next-Hop Routing)]]
  - [[#6.3 Tiga Pilar Pengendalian Protokol ARPANET (Error, Congestion, Flow Control)]]
  - [[#6.4 Topologi Geografis ARPANET dan Peluncuran Aplikasi Jaringan Awal]]
- [[#7. Jaringan Area Lokal (LAN) dan Inovasi Ethernet]]
  - [[#7.1 Ledakan Workstation Lokal dan Berbagi Sumber Daya]]
  - [[#7.2 Arsitektur Fisik Kabel Koaksial dan Kartu Antarmuka Jaringan (NIC)]]
  - [[#7.3 Protokol MAC Ethernet: CSMA/CD dan Binary Exponential Backoff]]
- [[#8. Arsitektur Internet dan Fondasi Protokol TCP/IP]]
  - [[#8.1 Konsep Internetworking: Menghubungkan Jaringan Heterogen]]
  - [[#8.2 Protokol Internet (IP): Router, Layanan Best-Effort, dan Paket Tanpa Koneksi]]
  - [[#8.3 Pengalamatan Hierarkis IP dan Perutean Jaringan Mesh]]
  - [[#8.4 Sistem Penamaan Domain (DNS): Translasi Hierarkis Hostname ke IP]]
  - [[#8.5 Protokol Lapisan Transport: Analisis Komparasi TCP vs UDP]]
  - [[#8.6 Ekosistem Aplikasi Internet Berbasis TCP dan UDP]]
  - [[#8.7 Sintesis Arsitektur End-to-End Jaringan Komputer Modern]]
- [[#9. Tren Evolusi, Dinamika Pasar, Hukum Ekonomi, dan Regulasi Telekomunikasi]]
  - [[#9.1 Konvergensi Jaringan: Packet Switching di Edge vs Optical Circuit Switching di Core]]
  - [[#9.2 Ledakan Aplikasi Multimedia Digital dan Konvergensi Seluler]]
  - [[#9.3 Runtuhnya Paradigma Kepercayaan (End of Trust): Lanskap Keamanan Siber Modern]]
  - [[#9.4 Paradigma P2P dan Overlay Networks: Pemanfaatan Kapasitas Idle Klien]]
  - [[#9.5 Manajemen Jaringan: Operasi, Administrasi, Pemeliharaan, dan Penagihan (OAM & Billing)]]
  - [[#9.6 Segitiga Emas Keberhasilan Layanan Baru: Teknologi, Pasar, dan Regulasi]]
  - [[#9.7 Pilar Teknologi: Kapasitas Transmisi dan Hukum Moore pada Pemrosesan]]
  - [[#9.8 Pilar Pasar: Efek Jaringan (Hukum Metcalfe), Skala Ekonomi, dan Kurva-S Rogers]]
  - [[#9.9 Pilar Regulasi, Monopoli vs Kompetisi Bebas, dan Badan Standarisasi Dunia]]
- [[#10. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci Matematis & Teoretis]]
  - [[#Tabel Komparasi Komprehensif]]
  - [[#Kesimpulan Bab]]
- [[#11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#12. Tag & Link Terkait]]

---

## **1. Fundamental Konsep Layanan Komunikasi dan Jaringan**

### **1.1 Hakikat Jaringan Komunikasi: Definisi Formal, Peralatan, dan Fasilitas**

Secara epistemologis dan keteknikan, **jaringan komunikasi (*communication network*)** didefinisikan sebagai suatu kesatuan terintegrasi dari himpunan perangkat keras (*hardware*), perangkat lunak (*software*), dan infrastruktur transmisi fisik yang secara sinergis menyediakan **layanan pertukaran informasi (*information exchange service*)** bagi para pengguna (*users*) atau entitas komputasi yang tersebar pada lokasi geografis yang berbeda.

Dalam perspektif pengguna akhir (*end-user*), kompleksitas internal jaringan bersifat transparan dan tak kasatmata. Oleh karena itu, dalam berbagai literatur rekayasa telekomunikasi klasik maupun modern, jaringan secara konseptual diabstraksikan sebagai sebuah **awan (*cloud*)**. Abstraksi awan ini merepresentasikan bahwa pengguna tidak perlu mengetahui secara terperinci bagaimana jalur sinyal dirutekan, protokol fisik apa yang beroperasi di lapisan terbawah, atau bagaimana mekanisme pensaklaran internal dikelola. Yang menjadi perhatian utama pengguna adalah keandalan antarmuka masuk (*ingress*) dan antarmuka keluar (*egress*) tempat informasi diserahkan dan diterima.

![[kdjk-intro-konsep-jaringan-cloud-equipment-facilities-02.png]]

> [!abstract] Dekonstruksi Arsitektur: Abstraksi Cloud, Peralatan, dan Fasilitas Fisik
> Gambar di atas merepresentasikan model fondasional arsitektur jaringan komunikasi. Struktur internal awan (*cloud*) dapat didekonstruksi secara ketat ke dalam dua pilar utama:
> 1. **Peralatan Jaringan (*Network Equipment*):** Merupakan komponen pemrosesan aktif (*active processing elements*) yang menjalankan logika kontrol, pensaklaran, dan modulasi. Elemen ini mencakup:
>    - **Router & Gateway:** Perangkat komputasi cerdas yang mengevaluasi header paket, memelihara tabel perutean (*routing table*), dan menentukan hop berikutnya (*next-hop*) antarjaringan yang heterogen.
>    - **Sakelar (*Switches*):** Titik persimpangan yang mengarahkan aliran data atau sirkuit fisik dari saluran masukan (*inlet*) ke saluran keluaran (*outlet*) tertentu.
>    - **Multiplexer:** Piranti pengonsentrasi yang menggabungkan banyak aliran sinyal berkecepatan rendah ke dalam satu saluran transmisi berkapasitas raksasa (*high-speed trunk*).
>    - **Konsentrator, Hub, dan Modem (*Modulator-Demodulator*):** Perangkat konversi sinyal analog-digital dan agregasi fisik terminal lokal.
>    - **Server:** Node penyedia komputasi dan repositori data yang melayani permintaan pengguna.
> 2. **Fasilitas Transmisi (*Transmission Facilities*):** Merupakan media fisik pasif maupun infrastruktur sipil pendukung yang membentangkan jalur perambatan gelombang elektromagnetik atau optik:
>    - **Media Fisik:** Sepasang kawat tembaga terpilin (*twisted-pair copper wires*), kabel koaksial (*coaxial cables*), dan serat optik (*optical fiber glass*).
>    - **Infrastruktur Sipil:** Saluran bawah tanah (*ducts and conduits*), tiang telepon (*telephone poles*), menara pemancar gelombang mikro (*microwave towers*), hingga orbit satelit komunikasi.

---

### **1.2 Dikotomi Fundamental: Layanan Komunikasi (Services) vs Aplikasi Jaringan (Applications)**

Salah satu konsep paling krusial dalam memahami arsitektur komunikasi data adalah pemisahan ortogonal antara **layanan (*service*)** dan **aplikasi (*application*)**:

1. **Layanan Komunikasi (*Communication Service*):**
   Merupakan kapabilitas dasar perpindahan informasi (*basic information transfer capability*) yang disediakan oleh infrastruktur jaringan di lapisan bawah (*underlying network*). Layanan mendefinisikan *apa* bentuk jaminan transmisi yang diberikan kepada pengguna, seperti transmisi datagram tanpa koneksi, aliran byte terurut tanpa cacat, atau alokasi bandwidth konstan berlatensi rendah untuk sinyal audio real-time.
2. **Aplikasi Jaringan (*Network Application*):**
   Merupakan program atau perangkat lunak tingkat tinggi yang berinteraksi langsung dengan manusia (*human user*) atau proses bisnis, yang memanfaatkan (*build on top of*) satu atau kombinasi beberapa layanan komunikasi dasar untuk mencapai fungsi komputasi tertentu.

![[kdjk-intro-web-browsing-client-server-01.png]]

> [!abstract] Dekonstruksi Model Web Browsing: Interaksi Klien-Server di Atas Layanan Komunikasi
> Ilustrasi di atas memperlihatkan arsitektur klasik aplikasi penjelajahan web (*Web Browsing*). Pengguna mengoperasikan aplikasi peramban web (*Web Browser / Client*) untuk meminta dan menampilkan dokumen hiperteks yang tersimpan di *Web Server*. 
> - **Tingkat Aplikasi:** Pengguna hanya berinteraksi dengan antarmuka grafis (URL, formulir, rendering HTML/CSS).
> - **Tingkat Layanan:** Aplikasi web tidak mengirimkan data secara langsung ke kawat fisik, melainkan bergantung penuh pada **Layanan Aliran Byte Andal (*Reliable Byte Stream Service*)** yang disuplai oleh protokol transport TCP di bawah abstraksi awan jaringan. Jaringan bertugas menjamin bahwa setiap karakter kode HTML, berkas gambar, dan skrip JavaScript tiba di browser klien dalam urutan yang presisi tanpa ada bit yang hilang atau rusak.

Hubungan sinergis antara aplikasi dan layanan ini memperlihatkan sifat modularitas hierarkis. Suatu aplikasi modern yang kompleks bahkan dapat mengombinasikan berbagai layanan dari jaringan yang sama sekali berbeda:
- **E-mail & Web Browsing:** Dibangun di atas *Reliable Byte Stream Service* Internet.
- **Faksimili & Dial-up Modem:** Mengonversi data digital menjadi sinyal audio analog untuk menumpang di atas *Basic Voice Telephone Service*.
- **Short Message Service (SMS):** Mengawinkan layanan pensinyalan jaringan seluler dengan layanan transmisi data paket berbasis IP.

---

### **1.3 Taksonomi Layanan Dasar Komunikasi**

Secara umum, seluruh variasi lalu lintas data di dunia telekomunikasi dapat dipetakan ke dalam tiga kategori layanan fundamental:

1. **Transfer Blok Informasi Independen (*Transfer of Individual Block of Information* / Datagram Service):**
   - Karakteristik: Informasi dipecah menjadi blok-blok diskret (paket/datagram) yang dikirimkan secara mandiri tanpa pembentukan sirkuit terlebih dahulu (*connectionless*). Setiap blok membawa alamat tujuan lengkap.
   - Paradigma: *Best-effort*—jaringan berusaha sebaik mungkin mengirimkan paket, namun tidak memberikan garansi mutlak terhadap waktu tiba, urutan kedatangan, atau pencegahan kehilangan paket.
   - Contoh Primer: Protokol IP (*Internet Protocol*) dan UDP (*User Datagram Protocol*).
2. **Transfer Aliran Byte Andal (*Reliable Transfer of a Stream of Bytes*):**
   - Karakteristik: Jaringan menjamin bahwa rentetan byte yang dipancarkan oleh pengirim akan diterima oleh penerima secara utuh (*error-free*), terurut sempurna (*in-sequence*), dan tanpa duplikasi (*no duplication*). 
   - Mekanisme: Membutuhkan pembentukan koneksi logis (*connection-oriented*), penomoran urutan (*sequence numbering*), mekanisme konfirmasi (*acknowledgement*), dan transmisi ulang otomatis (*Automatic Repeat reQuest* / ARQ) bila terjadi galat.
   - Contoh Primer: Protokol TCP (*Transmission Control Protocol*).
3. **Transfer Sinyal Suara dan Video Real-Time (*Real-Time Transfer of Voice/Video Signal*):**
   - Karakteristik: Menuntut penundaan transmisi (*delay*) yang sangat rendah dan variasi kedatangan paket (*jitter*) yang minimal. Kehilangan sedikit bit/sampel data masih dapat ditoleransi oleh persepsi indra manusia, namun keterlambatan kedatangan data akan merusak integritas interaksi percakapan.
   - Paradigma: Alokasi bandwidth terjamin atau prioritas antrean tinggi dengan kompresi kodeks khusus.
   - Contoh Primer: Kanal suara PCM 64 kbps pada PSTN (*Public Switched Telephone Network*), serta protokol VoIP berbasis RTP (*Real-time Transport Protocol*).

---

### **1.4 Arsitektur Komputasi: Client-Server vs Peer-to-Peer (P2P) Overlay Networks**

Perkembangan layanan komunikasi melahirkan dua paradigma arsitektur perangkat lunak utama dalam mengorganisasikan interaksi antar-node:

```
[Arsitektur Client-Server Tradisional]
        +-------------+
        | Web Server  |  (Pusat Beban Komputasi, Bandwidth, & Penyimpanan)
        +------+------+
               |
     +---------+---------+
     |                   |
+----+----+         +----+----+
| Client  |         | Client  |  (Konsumen Pasif, Kapasitas Idle Terbuang)
+---------+         +---------+

[Arsitektur Peer-to-Peer (P2P) Transient Overlay]
+---------+         +---------+
| Peer A  |<------->| Peer B  |  (Setiap Node Bertindak Simultan Sebagai
+----+----+ \     / +----+----+   Klien & Server / "Servent")
     |       \   /       |
     |        \ /        |       (Membentuk Jaringan Logis Virtual di Atas IP)
     |         X         |
     |        / \        |
+----+----+  /   \  +----+----+
| Peer C  |<------->| Peer D  |
+---------+         +---------+
```

1. **Model Klien-Server (*Client-Server Architecture*):**
   Model tersentralisasi di mana repositori data dan daya komputasi dikonsentrasikan pada entitas server berspesifikasi tinggi, sementara ribuan klien bertindak sebagai konsumen pasif.
   - *Kelemahan Kritis:* Menghadapi masalah titik kegagalan tunggal (*Single Point of Failure* / SPoF), kemacetan kapasitas saat beban memuncak (*bottleneck*), serta membiarkan kapasitas prosesor dan media simpan lokal pada jutaan komputer klien menganggur (*under-utilized*).
2. **Model Rekan-ke-Rekan (*Peer-to-Peer / P2P Architecture*):**
   Memanfaatkan potensi komputasi, penyimpanan, dan bandwidth yang tersebar pada node tepi (*edge nodes*). Dalam sistem P2P, setiap komputer yang sedang daring (*online*) bertindak secara simetris sebagai peminta layanan (*client*) sekaligus penyedia layanan (*server*).
   - *Jaringan Hamparan Transien (*Transient Overlay Network*):* Node-node P2P saling berkoordinasi membentuk topologi logis virtual di atas lapisan jaringan fisik IP. Ketika pengguna masuk atau keluar dari jaringan, topologi *overlay* beradaptasi secara dinamis.
   - *Aplikasi Monumental:* Pertukaran berkas terdistribusi (Napster, Gnutella, Kazaa, BitTorrent), proyek komputasi saintifik terdistribusi massal (SETI@home - *Search for ExtraTerrestrial Intelligence* yang memecah analisis sinyal radio teleskopik ke jutaan PC personal), serta panggilan suara terdistribusi (Skype generasi awal).

---

## **2. Komponen Inti dan Topologi Hierarki Jaringan**

### **2.1 Dekonstruksi Komponen Inti: Switch dan Multiplexer**

Infrastruktur jaringan telekomunikasi skala besar dibangun di atas dua komponen fungsional fundamental: **Sakelar (*Switch*)** dan **Pengganda (*Multiplexer*)**. Kedua peranti ini menyelesaikan dua tantangan paling mendasar dalam rekayasa jaringan: perutean jalur dan pemanfaatan kapasitas fisik.

![[kdjk-intro-switch-dan-multiplexer-trunk-04.png]]

> [!abstract] Dekonstruksi Komponen Inti: Switch (Routing & Forwarding) dan Multiplexer (Trunking)
> Diagram di atas mendefinisikan batas fungsional antara pensaklaran dan penggandaan:
> 1. **Sakelar (*Switch*):** Bertanggung jawab atas pengelolaan lalu lintas pada titik pertemuan multi-arah (*multi-port node*). Operasi internal switch terdiri atas dua tahap matematis/logis:
>    - **Perutean (*Routing*):** Proses kalkulasi algoritmis untuk mengevaluasi alamat tujuan paket atau sinyal dan memutuskan melalui antarmuka keluaran (*exit point / port output*) mana informasi harus diberangkatkan.
>    - **Penerusan (*Forwarding*):** Operasi fisik pemindahan blok data atau pensaklaran matriks rangkaian internal dari saluran masukan (*inlet*) ke saluran keluaran (*outlet*) yang telah diputuskan oleh mekanisme perutean.
> 2. **Pengganda (*Multiplexer*):** Berfungsi mengagregasikan sejumlah saluran masukan berkecepatan rendah menjadi satu saluran berkecepatan tinggi yang disebut **Batang Saluran (*Trunk*)**. Saluran *trunk* inilah yang menghubungkan sakelar-sakelar jaringan melintasi jarak jauh secara efisien. Di ujung penerima, piranti **Demultiplexer** memisahkan kembali aliran gabungan tersebut ke saluran individual masing-masing.

---

### **2.2 Topologi Jaringan Hierarkis: Jaringan Metropolitan dan Jaringan Nasional**

Menghubungkan setiap sakelar secara langsung satu sama lain (*full-mesh*) melintasi benua merupakan kemustahilan ekonomis dan operasional. Oleh karena itu, arsitektur telekomunikasi mengadopsi **Topologi Jaringan Hierarkis (*Hierarchical Network Topology*)**, yang membagi jaringan ke dalam tingkatan lokal/metropolitan dan tingkatan transit/nasional.

![[kdjk-intro-topologi-hierarki-metropolitan-nasional-05.png]]

> [!abstract] Dekonstruksi Topologi Hierarkis: Jaringan Metropolitan vs Jaringan Nasional
> Gambar di atas memperlihatkan penskalaan topologi berjenjang yang diterapkan pada sistem telekomunikasi:
> 1. **Jaringan Metropolitan (*Metropolitan Area Network* / MAN):**
>    - Pengguna rumahan dan korporasi terhubung melalui saluran akses berkecepatan rendah menuju sakelar lokal terdekat (*Local Switch / Central Office*).
>    - Di dalam kawasan metropolitan, sakelar-sakelar lokal ini saling diinterkoneksikan menggunakan cincin transmisi (*ring*) atau tautan *trunk* melalui sakelar perantara (*Tandem Switch*), dioptimalkan untuk lalu lintas data intra-kota yang padat.
> 2. **Jaringan Nasional (*National Backbone Network*):**
>    - Sakelar-sakelar kelas tinggi (*Toll / Gateway Switch*) di setiap metropolitan dihubungkan melintasi wilayah geografis yang luas melalui batang saluran serat optik berkapasitas sangat tinggi (*high-capacity national trunks*).
>    - Dengan pola hierarkis ini, lalu lintas lokal diselesaikan secara lokal tanpa membebani inti jaringan nasional, sementara lalu lintas jarak jauh diarahkan secara efisien melalui tulang punggung (*backbone*) terpadu.

---

### **2.3 Enam Fungsi Esensial Jaringan Komunikasi (The Essential Network Functions)**

Agar suatu jaringan komunikasi dapat mentransmisikan data dari pengirim ke penerima di seberang dunia secara andal, sistem harus mengeksekusi **enam fungsi esensial** yang saling berinteraksi:

![[kdjk-intro-fungsi-esensial-jaringan-06.png]]

> [!abstract] Dekonstruksi Diagram Alur: Enam Fungsi Esensial Jaringan Komunikasi
> Diagram fungsional di atas memetakan perjalanan pesan dari terminal pengguna melintasi blok-blok fungsional jaringan:
> 1. **Akses Pengguna (*User Access Interface*):** Antarmuka fisik dan logis yang menghubungkan stasiun kerja atau telepon pelanggan ke titik ingress jaringan, mencakup modulasi sinyal dan adaptasi format data.
> 2. **Pensinyalan (*Signaling*):** Pertukaran pesan kontrol internal untuk meminta, membangun, memantau, dan memutuskan sesi komunikasi (*call setup & tear-down*), serta mengalokasikan sumber daya jaringan.
> 3. **Pensaklaran (*Switching*):** Pengalihan fisik sirkuit elektrik atau penerusan paket data dari satu antarmuka ke antarmuka lain di dalam simpul jaringan.
> 4. **Penggandaan Saluran (*Multiplexing*):** Pemanfaatan bersama satu media transmisi berkecepatan tinggi oleh banyak percakapan atau aliran paket secara simultan melalui pembagian waktu (TDM), frekuensi (FDM), atau panjang gelombang (WDM).
> 5. **Transmisi Sinyal (*Signal Transmission*):** Perambatan gelombang elektromagnetik, pulsa cahaya, atau gelombang radio melintasi media fisik, termasuk penguatan sinyal (*amplification*) dan regenerasi pulsa.
> 6. **Kontrol Kesalahan dan Aliran (*Error & Flow Control*):** Protokol algoritmis untuk mendeteksi kerusakan bit akibat derau (*noise*), meminta transmisi ulang, serta mengatur laju pengiriman agar tidak menenggelamkan kapasitas penyangga (*buffer*) penerima.

## **3. Evolusi Tiga Pilar Arsitektur Jaringan Historis**

Evolusi arsitektur jaringan komunikasi selama lebih dari satu setengah abad didorong oleh peningkatan eksponensial dalam kapasitas pemrosesan, media transmisi, dan kebutuhan komputasi masyarakat. 

![[kdjk-intro-evolusi-arsitektur-jaringan-timeline-03.png]]

> [!abstract] Dekonstruksi Garis Waktu: Laju Transfer Informasi per Detik (1850–2000)
> Grafik semi-logaritmik di atas menyajikan lintasan historis laju transfer informasi per detik (*information transfer per second*) melintasi kurun waktu 1850 hingga 2000:
> - **Sumbu Horizontal (Waktu / Tahun):** Merentang dari era pra-elektronik (1850-an) hingga era fajar abad ke-21 (2000).
> - **Sumbu Vertikal (Laju Transfer Data - Skala Logaritmik):** Bertumbuh secara fenomenal dari orde $10^0\text{ bps}$ ($1\text{ bps}$ pada telegraf manual Morse), melesat ke $10^2\text{ bps}$ (telegrafi Baudot), melompat ke $10^6\text{ bps}$ ($1.544\text{ Mbps}$ pada sistem T-1 Carrier digital tahun 1960-an), hingga menembus $10^{10}\text{ bps}$ ($10\text{ Gbps}$ pada SONET/SDH) dan melampaui $10^{12}\text{ bps}$ ($1.6\text{ Tbps}$ pada sistem WDM optik multi-panjang gelombang).
> - **Pola Revolusi:** Terlihat jelas bahwa arsitektur jaringan berkembang secara diskret melalui tiga pilar paradigma utama: **Jaringan Telegraf**, **Jaringan Telepon**, dan **Jaringan Komputer / Internet**.

---

### **3.1 Pilar 1 - Jaringan Telegraf: Transmisi Digital Awal dan Message Switching**

Ironisnya, teknologi telekomunikasi modern tidak bermula dari sinyal analog, melainkan dari bentuk **transmisi digital primitif** melalui jaringan telegraf. Pada sistem telegraf optik Chappe di Prancis (akhir abad ke-18) dan telegraf elektrik Samuel Morse (1830-an–1840-an), alfabet dikonversikan menjadi simbol biner diskret (titik dan garis / *dots and dashes*).

![[kdjk-intro-telegraf-message-switching-chappe-07.png]]

> [!abstract] Dekonstruksi Paradigma: Message Switching pada Jaringan Telegraf Optik Chappe
> Gambar di atas mengilustrasikan mekanisme jaringan telegraf optik mekanis di Paris dan kota-kota utama Eropa pada akhir abad ke-18:
> 1. **Topologi Node:** Titik persimpangan dibangun di puncak menara tinggi tempat beberapa garis pandang semafor optik bertemu.
> 2. **Operasi Simpan-dan-Teruskan (*Store-and-Forward Operation*):**
>    - Pesan yang tiba dari satu stasiun semafor optik diamati melalui teleskop oleh operator manusia dan didekodekan menjadi teks tertulis pada kertas.
>    - Operator membaca alamat tujuan (*destination address*) yang tertera pada kepala pesan untuk menentukan segmen menara berikutnya (*next-hop in route*).
>    - Pesan fisik dibawa dengan tangan (*carried by hand*) ke meja operator pemancar saluran berikutnya, kemudian **disimpan (*stored*)** di dalam antrean sampai operator tujuan tersedia untuk **meneruskan (*forward*)** transmisi menggunakan lengan semafor.
> 3. **Signifikansi Epistemologis:** Paradigma ini melahirkan konsep dasar **Pensaklaran Pesan (*Message Switching*)**, di mana seluruh pesan ditampung utuh di setiap simpul sebelum diteruskan. Inilah leluhur sejati dari konsep *packet switching* modern!

---

### **3.2 Pilar 2 - Jaringan Telepon Analog: Transduksi Akustik-Listrik dan Pensinyalan**

Pada tahun 1875, Alexander Graham Bell ketika sedang merancang telegraf harmonik (*harmonic telegraph*) untuk menggandakan transmisi sinyal telegraf, menemukan bahwa gelombang tekanan suara manusia (*human voice acoustic waves*) dapat ditransmisikan secara langsung melalui kawat konduktor tanpa harus dienkodekan ke dalam kode Morse.

![[kdjk-intro-telepon-bell-konversi-akustik-listrik-08.png]]

> [!abstract] Dekonstruksi Prinsip Fisika: Transduksi Sinyal Akustik ke Elektrik Analog Bell
> Ilustrasi di atas memperlihatkan mekanisme konversi energi dua arah pada sistem telepon perdana Bell (Paten 1876):
> 1. **Mikrofon (*Transmitter*):** Bertindak sebagai transduser akustik-ke-listrik. Ketika pengguna mengucapkan vokal (misalnya fonem "ae" seperti pada kata *"cat"*), variasi tekanan udara menggetarkan diafragma fleksibel. Getaran mekanis ini memodulasi resistansi atau medan magnetik, menghasilkan **sinyal listrik analog kontinu ($V(t)$)** yang memiliki bentuk gelombang, frekuensi, dan amplitudo yang proporsional (*analogous*) terhadap gelombang tekanan suara asal.
> 2. **Pengeras Suara (*Loudspeaker / Receiver*):** Di ujung penerima, sinyal arus listrik analog yang merambat melintasi kawat dialirkan ke elektromagnet yang menggerakkan diafragma logam, merekonstruksi kembali variasi tekanan udara asli sehingga telinga manusia mendengar kembali suara manusia dengan fidelitas tinggi.

![[kdjk-intro-pensinyalan-dan-transfer-suara-09.png]]

> [!abstract] Dekonstruksi Kebutuhan Fungsional: Pemisahan Pensinyalan dan Transfer Suara
> Skema di atas menunjukkan bahwa pengiriman suara analog saja tidak mencukupi untuk operasional jaringan telekomunikasi. Diperlukan dua saluran pertukaran informasi yang terkoordinasi:
> 1. **Pensinyalan (*Signaling*):** Sinyal kendali untuk memberi tahu pihak yang dipanggil (*alerting / ringing*), mendeteksi status telepon diangkat (*off-hook*) atau diletakkan (*on-hook*), serta menyampaikan nomor tujuan kepada sistem atau operator.
> 2. **Transfer Sinyal Suara (*Voice Signal Transfer*):** Kanal pembawa informasi percakapan sesungguhnya (*bearer channel*) setelah sirkuit berhasil ditegakkan.

---

### **3.3 Krisis Topologi: Masalah N Kuadrat (The N^2 Problem) dan Kongesti Tiang Fisik**

Pada fase awal komersialisasi telepon oleh Bell Telephone Company (didirikan 1877), setiap pelanggan yang ingin berbicara dengan pelanggan lain dihubungkan menggunakan kawat fisik langsung dari rumah ke rumah. Pendekatan koneksi langsung penuh (*full-mesh topology*) ini segera memicu kebuntuan matematis dan fisik yang dahsyat yang dikenal sebagai **Masalah $N^2$ (*The $N^2$ Problem*)**.

![[kdjk-intro-masalah-n-kuadrat-mesh-topology-10.png]]

> [!abstract] Dekonstruksi Topologi Full-Mesh: Ledakan Jalur Non-Linear
> Diagram di atas mendemonstrasikan graf berbobot tak-berarah lengkap di mana $N$ node saling terhubung langsung. Secara formal, jumlah saluran kabel fisik independen ($C$) yang wajib digelar di udara untuk menghubungkan $N$ pelanggan dirumuskan sebagai:
> 
> $$C(N) = \frac{N(N - 1)}{2} = \mathcal{O}(N^2)$$
> 
> **Interpretasi Matematis:**
> - Setiap pelanggan ke-$i$ harus membentangkan kawat ke seluruh $(N - 1)$ pelanggan lainnya. Karena kawat fisik bersifat dwiarah (*bidirectional*), total kawat dibagi 2 untuk menghindari penghitungan ganda.
> - Sifat pertumbuhan fungsi adalah **kuadratik ($\mathcal{O}(N^2)$)**.
> - **Kalkulasi Ekstrem:** Untuk komunitas kecil dengan hanya $N = 1000$ pelanggan:
>   $$C(1000) = \frac{1000 \times (1000 - 1)}{2} = \frac{1000 \times 999}{2} = 499{,}500\text{ bentangan kabel}$$
> - **Ketidakefisienan Fatal:** Sebagian besar kabel ini menganggur (*idle*) sepanjang hari karena satu pengguna hanya berbicara dengan satu rekan pada satu waktu, sementara ruang fisik di udara habis terkuras oleh kabel.

![[kdjk-intro-foto-kongesti-tiang-telepon-11.png]]
![[kdjk-intro-foto-asli-pole-congestion.png]]

> [!abstract] Analisis Bukti Historis: Bencana Kongesti Tiang Telepon New York (Akhir 1880-an)
> Foto historis di atas memperlihatkan pemandangan nyata jalanan kota New York City (Pratt Institute / Broadway) pada akhir dekade 1880-an:
> - **Kondisi Fisik:** Tiang-tiang kayu raksasa dipasangi hingga 50 palang kayu silang (*crossarms*), masing-masing menyangga puluhan kabel tembaga telanjang. Ribuan untaian kawat menghalangi sinar matahari dan menciptakan "jaring laba-laba" logam raksasa di atas ruang publik.
> - **Kerapuhan Sistem:** Struktur ini sangat rapuh terhadap cuaca buruk. Pada peristiwa badai salju legendaris *The Great Blizzard of 1888*, beban es dan angin kencang merobohkan ratusan tiang telepon, memutus total komunikasi kota dan membuktikan secara tak terbantahkan bahwa **topologi full-mesh adalah jalan buntu rekayasa (*engineering dead-end*)**.

---

### **3.4 Solusi Circuit Switching: Sentral Telepon (Central Office) dan Operator Manual**

Untuk mengatasi krisis $N^2$, pada tahun 1877 diciptakan papan hubung (*patchcord switchboard*), yang melahirkan konsep **Sentral Telepon (*Central Office* / CO)** dan paradigma **Pensaklaran Sirkuit (*Circuit Switching*)**.

![[kdjk-intro-circuit-switching-central-office-12.png]]

> [!abstract] Dekonstruksi Arsitektur: Reduksi Kompleksitas Menjadi Linier O(N)
> Model di atas memperlihatkan bagaimana sentral telepon mengubah topologi graf jaringan:
> 1. **Transformasi Topologi:** Mengubah topologi *full-mesh* yang terdesentralisasi menjadi **topologi bintang bersentral (*centralized star topology*)**.
> 2. **Efisiensi Saluran:** Setiap pelanggan hanya membutuhkan **1 pasang kawat saluran lokal (*local loop*)** menuju Central Office. Total kabel fisik yang terpasang di kota dipangkas drastis dari kuadratik menjadi linier murni:
>    
>    $$C_{\text{CO}}(N) = N = \mathcal{O}(N)$$
>    
>    Untuk $N = 1000$ pelanggan, sistem hanya membutuhkan $1{,}000$ saluran fisik ke sentral (penghematan sebesar 99.8% dibanding $499{,}500$ kabel pada full-mesh).
> 3. **Definisi Formal Circuit Switching:** Proses pembentukan jalur tembaga fisik kontinu secara dinamis atas-permintaan (*on-demand*) dari saluran masuk (*inlet*) ke saluran keluar (*outlet*). Selama percakapan berlangsung, sirkuit tembaga tersebut terdedikasi eksklusif bagi kedua pihak pemanggil dan arus listrik mengalir tanpa hambatan.

![[kdjk-intro-foto-manual-switching-operator-13.png]]
![[kdjk-intro-foto-asli-operator-switchboard.png]]

> [!abstract] Analisis Operasional: Papan Hubung Manual dan Operator Manusia
> Foto historis di atas memperlihatkan ruang operasi sentral telepon manual pada awal abad ke-20:
> - **Mekanisme Kerja:** Pelanggan memutar engkol magneto untuk menyalakan lampu indikator di sentral. Operator manusia (didominasi wanita karena kesabaran dan kesopanan suara) merespons dengan mencolokkan kabel *patchcord* ke soket pelanggan (*jack*), menanyakan nomor tujuan secara verbal (*"Number, please?"*), lalu mencolokkan ujung kabel lainnya ke soket pihak yang dituju.
> - **Kelemahan dan Keterbatasan Sistem Manual:**
>   1. *Biaya Operasional Raksasa:* Menuntut puluhan ribu tenaga kerja manusia yang bekerja dalam giliran dinas 24/7.
>   2. *Latensi Panggilan:* Waktu tunggu penyambungan (*call setup time*) lambat dan rentan kesalahan manusia (*human error*).
>   3. *Ketiadaan Privasi:* Operator dapat mendengarkan seluruh isi percakapan rahasia bisnis maupun personal pelanggan.

---

### **3.5 Otomatisasi Sakelar Elektromekanik: Sakelar Rotary Strowger dan Penomoran Desimal**

Kelemahan mendasar sakelar manual memicu salah satu revolusi mekanikal terbesar dalam telekomunikasi: penemuan **Sakelar Otomatis Langkah-demi-Langkah (*Step-by-Step Automated Switch*)** oleh Almon Brown Strowger pada tahun 1888. 

> [!info] Anekdot Sejarah Inovasi: Balas Dendam Sang Pengusaha Pemakaman
> Almon B. Strowger adalah seorang pengusaha pemakaman (*undertaker*) di Kansas City. Ia mendapati bisnisnya merosot drastis karena istri dari kompetitor bisnisnya bekerja sebagai operator telepon di sentral lokal. Setiap kali ada warga kota yang menelepon sentral untuk mencari jasa pemakaman, sang operator secara curang mengalihkan panggilan ke suaminya. Didorong oleh kemarahan atas ketiadaan privasi dan manipulasi operator manusia, Strowger bersumpah menciptakan *"jaringan telepon tanpa operator manusia"* (*the girl-less, operator-less telephone system*). Ia merancang prototipe sakelar otomatis pertama menggunakan kotak kerah baju bundar dan jarum pentul!

![[kdjk-intro-sakelar-strowger-prinsip-kerja-14.png]]

> [!abstract] Dekonstruksi Logika: Penomoran Desimal dan Seleksi Multi-Tingkat Strowger
> Diagram di atas membedah prinsip kerja pensaklaran otomatis desimal multi-tingkat:
> 1. **Pemutar Nomor Berputar (*Rotary Dial*):** Ketika pengguna memutar angka pada piringan telepon, sakelar kontak mengirimkan rentetan pulsa arus listrik searah (DC) yang terputus-putus. Memutar angka $k$ menghasilkan $k$ pulsa listrik ($1 \le k \le 10$).
> 2. **Mekanisme Dua Sumbu Langkah-demi-Langkah (*Two-Motion Stepping Mechanism*):**
>    - **Gerak Vertikal (Digit Pertama):** Pulsa dari digit pertama mengaktifkan kumparan elektromagnetik vertikal yang menaikkan poros wiper setinggi deretan (*level*) yang sesuai (tingkat 0 hingga 9).
>    - **Gerak Rotasi Horizontal (Digit Kedua):** Pulsa dari digit kedua memutar wiper secara radial melintasi 10 kontak busur melingkar pada tingkat tersebut.
> 3. **Hierarki Penomoran Desimal (*Decimal Telephone Numbering System*):**
>    Kombinasi digit secara otomatis merutekan sirkuit melintasi serangkaian sakelar kaskade:
>    $$\text{Nomor Telepon} = \underbrace{\text{Kode Wilayah}}_{\text{Toll / Area Code}} + \underbrace{\text{Kode Sentral}}_{\text{Exchange / CO}} + \underbrace{\text{Nomor Saluran}}_{\text{Station Number}}$$
>    Setiap digit menuntun pulsa ke sakelar berikutnya, mengeliminasi kebutuhan tabel perutean kompleks dan memungkinkan desentralisasi penyambungan berskala global.

![[kdjk-intro-foto-mekanisme-strowger-switch-15.png]]
![[kdjk-intro-foto-asli-strowger-stepper.png]]

> [!abstract] Analisis Fisik: Komponen Elektromekanik Sakelar Strowger
> Foto di atas menampilkan relik fisik unit sakelar Strowger yang menjadi tulang punggung telekomunikasi dunia selama hampir satu abad (1890-an–1980-an):
> - Terlihat tabung solenoid elektromagnetik di bagian atas yang bertindak sebagai aktuator penarik gigi mekanis (*pawl and ratchet*).
> - Di bagian bawah terdapat bank kontak tembaga melengkung (*semicircular contact bank*) tempat ratusan pasang kawat pelanggan diterminasi. Wiper perunggu menyapu kontak tersebut dengan presisi tinggi saat menerima pulsa arus dari dialer pemanggil.

---

### **3.6 Struktur Hierarki Jaringan Telepon: Central Office, Tandem, dan Toll Switch**

Dengan jutaan pelanggan di seluruh penjuru negeri, jaringan telepon diorganisasikan ke dalam hierarki tiga tingkat yang sangat kokoh untuk meminimalkan jumlah kabel trunk dan menyederhanakan perutean panggilan:

![[kdjk-intro-struktur-hierarki-jaringan-telepon-co-tandem-toll-16.png]]

> [!abstract] Dekonstruksi Topologi Hierarki Jaringan Telepon
> Struktur berjenjang pada diagram di atas membagi simpul pensaklaran ke dalam tiga kelas utama:
> 1. **Sentral Lokal (*Central Office* / CO / End Office):**
>    - Simpul tingkat terendah tempat seluruh kabel tembaga pelanggan (*local loop*) bermuara.
>    - Menangani pensaklaran panggilan lokal secara mandiri jika pemanggil dan penerima berada di dalam radius sentral yang sama.
> 2. **Sakelar Tandem (*Tandem Switch*):**
>    - Sakelar perantara di kawasan metropolitan yang menghubungkan kumpulan Central Office di dalam satu kota besar.
>    - Mencegah keharusan memasang kabel trunk berkecepatan tinggi antar-setiap CO secara *full-mesh*. Jika CO 1 ingin berbicara dengan CO 4, lalu lintas cukup dialirkan melalui Tandem Switch.
> 3. **Sakelar Beban Antar-Kota (*Toll Switch / Trunk Exchange*):**
>    - Simpul tingkat puncak yang menangani panggilan jarak jauh (*long-distance / trunk calls*) antar-kota, antar-provinsi, atau internasional.
>    - Mengagregasikan lalu lintas dari berbagai Tandem dan CO ke dalam saluran pipa serat optik nasional berkapasitas ultra-tinggi.

## **4. Digitalisasi Jaringan Telepon dan Transmisi Kecepatan Tinggi**

Meskipun jaringan telepon lahir sebagai sistem transmisi analog kontinu, rekayasawan Bell System menyadari bahwa transmisi sinyal analog melintasi jarak jauh mengalami degradasi akumulatif yang parah akibat derau termal (*thermal noise*), atenuasi kabel, dan distorsi intermodulasi pada setiap penguat (*amplifier*). Solusi revolusionernya adalah mentransformasikan sinyal suara analog menjadi deretan pulsa digital diskret, yang dapat diregenerasi secara sempurna tanpa akumulasi derau oleh repeater digital.

---

### **4.1 Modulasi Kode Pulsa (Pulse Code Modulation / PCM) dan Teorema Nyquist**

Teknologi fundamental yang mendasari digitalisasi sinyal suara adalah **Modulasi Kode Pulsa (*Pulse Code Modulation* / PCM)**, yang dirumuskan secara matematis melalui **Teorema Pencuplikan Nyquist-Shannon (*Nyquist-Shannon Sampling Theorem*)**:

> [!info] Teorema Pencuplikan Nyquist-Shannon
> Suatu sinyal kontinu waktu-terbatas (*band-limited continuous signal*) dengan frekuensi tertinggi $B\text{ Hz}$ dapat direkonstruksi secara sempurna dan tanpa kehilangan informasi dari cuplikan-cuplikannya (*samples*), jika dan hanya jika frekuensi pencuplikan ($f_s$) memenuhi kriteria:
> 
> $$f_s \ge 2 B$$

Dalam rekayasa sistem telepon standar, spektrum frekuensi percakapan manusia dibatasi (*band-pass filtered*) pada rentang frekuensi wicara esensial:

$$B_{\text{telepon}} = 300\text{ Hz} \text{ hingga } 3400\text{ Hz} \quad (\text{dibulatkan ke kanal nominal } B = 4000\text{ Hz} = 4\text{ kHz})$$

Maka laju pencuplikan minimum Nyquist adalah:

$$f_s = 2 \times 4000\text{ Hz} = 8000\text{ sampel per detik}$$

Artinya, tegangan gelombang suara dicuplik tepat sekali setiap:

$$T_s = \frac{1}{f_s} = \frac{1}{8000} = 125\ \mu\text{s}$$

Setiap sampel amplitudo analog kemudian dikuantisasi ke dalam tingkat diskret non-linear (menggunakan kurva kompresi $\mu$-law di Amerika Utara/Jepang atau A-law di Eropa/internasional) dan dienkodekan ke dalam kata biner berpanjang $n = 8\text{ bit}$ ($2^8 = 256$ tingkatan kuantisasi). 

Dengan demikian, laju bit digital standar untuk satu kanal suara telepon tunggal (**DS0 - Digital Signal level 0**) dirumuskan sebagai:

$$R_{\text{PCM}} = f_s \times n = 8000\text{ sampel/detik} \times 8\text{ bit/sampel} = 64\text{ kbps} = 64 \times 10^3\text{ bps}$$

---

### **4.2 Time Division Multiplexing (TDM) dan Sistem T-1 Carrier**

Setelah sinyal suara berhasil diubah menjadi aliran data digital 64 kbps, Bell Labs pada tahun 1961 memperkenalkan sistem **T-1 Carrier**, yang menerapkan **Multiplexing Pembagian Waktu (*Time Division Multiplexing* / TDM)** untuk menggabungkan $24$ percakapan telepon digital secara simultan ke dalam sepasang kawat tembaga berkecepatan tinggi.

```
[Struktur Frame T-1 Carrier - Total 193 Bit dalam 125 Mikrodetik]
+---+------------+------------+------------+     +------------+
| F | Channel 1  | Channel 2  | Channel 3  | ... | Channel 24 |
|1b |   (8 bit)  |   (8 bit)  |   (8 bit)  |     |   (8 bit)  |
+---+------------+------------+------------+     +------------+
  ^
  Framing Bit (Sinkronisasi Penerima)
```

**Penurunan Matematis Laju Data T-1:**
1. Satu siklus pencuplikan suara berlangsung selama $125\ \mu\text{s}$ (karena $f_s = 8000\text{ Hz}$). Dalam durasi ini, setiap kanal dari ke-24 percakapan menyumbangkan tepat 1 sampel suara ($8\text{ bit}$).
2. Jumlah bit informasi per frame adalah:
   $$\text{Bit Informasi} = 24\text{ kanal} \times 8\text{ bit/kanal} = 192\text{ bit}$$
3. Untuk menjaga sinkronisasi batas frame (*frame synchronization*) antara pengirim dan penerima, ditambahkan $1\text{ bit pembingkaian (*framing bit*)}$ pada awal frame.
4. Total ukuran satu frame T-1 adalah:
   $$\text{Ukuran Frame T-1} = 192 + 1 = 193\text{ bit}$$
5. Karena ada $8000\text{ frame}$ yang ditransmisikan setiap detiknya, maka laju bit transmisi total saluran T-1 dirumuskan sebagai:
   
   $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/detik} = 1{,}544{,}000\text{ bps} = 1.544\text{ Mbps}$$

*(Catatan Komparatif: Di benua Eropa, diadopsi standar E-1 yang menggabungkan 30 kanal percakapan ditambah 2 kanal kontrol pensinyalan/sinkronisasi, menghasilkan laju data $32 \times 8 \times 8000 = 2.048\text{ Mbps}$).*

---

### **4.3 Sakelar Digital (Digital Switching) dan Komunikasi Seluler Digital**

Digitalisasi transmisi memicu gelombang transformasi arsitektur telepon berikutnya:
1. **Sakelar Digital Dekade 1980-an (*Digital Switching*):**
   Generasi sakelar lama harus mendemodulasi sinyal TDM kembali ke gelombang analog untuk disambungkan oleh matriks sakelar fisik, lalu memodulasinya kembali ke digital. Pada era 1980-an, diperkenalkan sakelar digital murni (*Time-Space-Time / TST switch*) yang menukar slot waktu TDM secara langsung di dalam memori elektronik digital tanpa pernah mengonversinya kembali ke analog.
2. **Telefoni Seluler Digital Dekade 1990-an (*Digital Cellular Telephony*):**
   Sistem telepon bergerak generasi pertama (1G - AMPS) yang boros frekuensi analog digantikan oleh teknologi seluler digital generasi kedua (2G - GSM dan IS-95 CDMA). Suara manusia dikompresi secara digital dan ditransmisikan melalui modulasi paket radio, melipatgandakan kapasitas pengguna per menara BTS.

---

### **4.4 Ledakan Bandwidth Serat Optik: SONET, OC-192, dan DWDM Multi-Terabit**

Pada akhir abad ke-20, media transmisi tembaga dan gelombang mikro mencapai batas fisik kapasitas Shannon. Lahirlah era transmisi serat optik (*optical fiber glass*) yang menyalurkan pulsa cahaya koheren melintasi serat kaca murni dengan atenuasi mendekati nol.

![[kdjk-intro-grafik-evolusi-transmisi-digital-17.png]]

> [!abstract] Dekonstruksi Lintasan Eksponensial: Evolusi Transmisi Digital (1850–2000)
> Grafik di atas menyajikan percepatan kapasitas transmisi digital dunia:
> 1. **Era Morse & Baudot (1850–1900):** Kecepatan $1\text{--}100\text{ bps}$ melalui kawat tembaga telegraf manual.
> 2. **Era Pembawa T-1 (1960–1970-an):** Lompatan ke laju $1.544\text{ Mbps}$ melalui sepasang kabel tembaga terekayasa (*shielded twisted pair*).
> 3. **Era Pembawa Optik SONET/SDH (1980–1990-an):** Standar *Synchronous Optical Network* (SONET) menetapkan hierarki transmisi optik berkecepatan tinggi:
>    - **Sinyal OC-192 (*Optical Carrier level 192*):**
>      $$R_{\text{OC-192}} = 10\text{ Gbps} = 10 \times 10^9\text{ bps} \quad (10\text{ Miliar bit per detik})$$
> 4. **Era Multiplexing Divisi Panjang Gelombang (*Wavelength Division Multiplexing* / DWDM):**
>    Teknologi DWDM memancarkan banyak laser berwarna (panjang gelombang cahaya yang berbeda, $\lambda_1, \lambda_2, \dots, \lambda_K$) secara simultan ke dalam **sehelai serat optik tunggal**.
>    - **Kalkulasi Agregat Sistem DWDM Modern:**
>      Jika satu serat optik membawa $K = 160$ kanal panjang gelombang mandiri, di mana masing-masing kanal beroperasi pada kecepatan OC-192 ($10\text{ Gbps}$), maka kapasitas total sehelai serat tersebut menembus angka spektakuler:
>      
>      $$R_{\text{DWDM}} = 160 \times 10\text{ Gbps} = 1.6\text{ Tbps} = 1.6 \times 10^{12}\text{ bps} \quad (1.6\text{ Triliun bit per detik}!)$$
>    - Kapasitas $1.6\text{ Tbps}$ ini sanggup menyalurkan lebih dari $25\text{ juta}$ panggilan telepon percakapan secara simultan hanya melalui seutas kaca setipis helai rambut manusia.

---

## **5. Kelahiran dan Evolusi Jaringan Komputer**

Paralel dengan evolusi jaringan telepon, perkembangan komputer mainframe pada era pasca-Perang Dunia II melahirkan cabang ketiga dalam sejarah telekomunikasi: **Jaringan Komputer (*Computer Networks*)**.

---

### **5.1 Jaringan Berorientasi Terminal: Time-Sharing, Modem, dan Jalur Telepon**

Pada dekade 1950-an dan 1960-an, komputer berukuran raksasa (*mainframe*) sangat mahal dan hanya dimiliki oleh universitas terkemuka, militer, dan korporasi multinasional. Untuk mengoptimalkan utilisasi mesin mahal ini, dikembangkan metode **Berbagi Waktu (*Time-Sharing*)**, di mana satu komputer sentral (*host computer*) mengeksekusi instruksi dari banyak terminal pengguna secara bergantian dalam irisan waktu milidetik.

![[kdjk-intro-terminal-oriented-network-modem-18.png]]

> [!abstract] Dekonstruksi Arsitektur: Jaringan Berorientasi Terminal Melalui PSTN
> Diagram di atas memodelkan arsitektur jaringan generasi pertama:
> 1. **Komputer Induk (*Host Computer*):** Memproses seluruh logika program dan mengelola penyimpanan data terpusat.
> 2. **Terminal Bodoh (*Dumb Terminals*):** Perangkat pengguna yang hanya terdiri atas monitor teks (sering kali layar monokrom hijau) dan papan ketik, tanpa memori atau CPU mandiri untuk komputasi lokal.
> 3. **Modem (*Modulator-Demodulator*):** Karena jaringan telepon analog (PSTN) dirancang eksklusif untuk frekuensi suara manusia ($300\text{--}3400\text{ Hz}$), pulsa digital persegi dari terminal tidak dapat merambat langsung. Modem bertugas memodulasi deretan bit biner menjadi nada audio analog di sisi pengirim, dan mendemodulasinya kembali menjadi sinyal digital di sisi penerima.
> 4. **Aplikasi Pionir:** Sistem reservasi tiket pesawat terbang komersial **SABRE** (*Semi-Automated Business Research Environment*) oleh American Airlines dan IBM pada 1960-an yang menghubungkan ribuan agen tiket di berbagai kota ke satu mainframe terpusat.

---

### **5.2 Pengendalian Akses Media Awal: Saluran Multidrop dan Protokol Polling**

Menyewa saluran telepon pribadi (*dedicated leased lines*) dari setiap terminal ke komputer induk menelan biaya yang luar biasa tinggi. Para insinyur merespons dengan menyambungkan banyak terminal di satu kawasan kota ke dalam **satu saluran fisik bersama (*shared multidrop line*)**.

![[kdjk-intro-mac-multidrop-line-polling-19.png]]

> [!abstract] Dekonstruksi Mekanisme MAC: Saluran Multidrop dan Protokol Polling Master-Slave
> Gambar di atas memperlihatkan skenario komunikasi multi-titik (*multidrop*):
> 1. **Tantangan Tabrakan Data (*Collision Hazard*):** Jika dua terminal di lokasi kota yang berbeda mengirimkan karakter teks ke arah komputer induk secara serentak pada kabel yang sama, gelombang listrik akan saling bertumpuk dan merusak data (*garbled data*).
> 2. **Solusi Pengendalian Akses Media (*Medium Access Control* / MAC):**
>    Dikembangkan protokol kendali **Polling Terpusat (*Master-Slave Polling Protocol*)**:
>    - Komputer induk (*host*) bertindak sebagai pengendali mutlak (*master*).
>    - Komputer induk mengirimkan pesan pertanyaan khusus (*polling frame*) secara bergiliran ke masing-masing terminal: *"Terminal A, apakah Anda memiliki data untuk dikirim?"*
>    - Jika Terminal A tidak memiliki data, ia membalas dengan pesan negatif, dan host melanjutkan *polling* ke Terminal B.
>    - Hanya terminal yang sedang ditunjuk oleh host yang memiliki izin memancarkan bingkai masukan (*input frames*) ke saluran bersama. Mekanisme ini menjamin keteraturan absolut bebas-tabrakan.

---

### **5.3 Statistical Multiplexing dan Mekanisme Store-and-Forward Frame**

Meskipun TDM dapat membagi saluran, TDM konvensional bersifat sangat boros untuk lalu lintas komputer. Karakteristik pengetikan manusia pada terminal bersifat **sporadis (*bursty*)**: pengguna mengetik satu kalimat, lalu terdiam beberapa menit membaca layar. Jika menggunakan TDM statis, slot waktu untuk terminal yang sedang diam akan terbuang percuma (*wasted bandwidth*).

Untuk mengatasi inefisiensi ini, diciptakan **Pengganda Statistik (*Statistical Multiplexer / Stat-Mux*)**.

![[kdjk-intro-statistical-multiplexing-store-and-forward-20.png]]

> [!abstract] Dekonstruksi Dinamika: Statistical Multiplexing dan Konsep Pembingkaian (Framing)
> Diagram di atas membedah efisiensi alokasi bandwidth berbasis kebutuhan dinamis:
> 1. **Alokasi Berdasarkan Permintaan (*On-Demand Allocation*):**
>    Statistical Multiplexer tidak menyediakan slot waktu tetap. Bandwidth saluran utama hanya dialokasikan kepada terminal yang secara aktual memiliki paket data siap-kirim.
> 2. **Prinsip Simpan-dan-Teruskan Bingkai (*Frame Store-and-Forward*):**
>    Karakter atau pesan dari terminal-terminal dikumpulkan dan ditampung terlebih dahulu di dalam memori penyangga (*buffer queue*) multiplexer. Jika saluran utama sedang sibuk menyalurkan bingkai dari Terminal 1, bingkai dari Terminal 2 akan mengantre di buffer sampai saluran kosong.
> 3. **Struktur Bingkai (*Frame Structure*):**
>    Karena slot waktu tidak lagi terikat pada posisi nomor tertentu, setiap bingkai data wajib membungkus datanya dengan struktur formal:
>    $$\text{Frame} = [\ \text{Header (Alamat Terminal \& Kendali)}\ \vert\ \text{Muatan Informasi (Payload)}\ \vert\ \text{CRC (Pendeteksi Galat)}\ ]$$
>    Header alamat ini mutlak diperlukan agar komputer induk di ujung penerima mengetahui dengan tepat dari terminal mana pesan tersebut berasal.

---

### **5.4 Protokol Pengendalian Kesalahan: CRC dan Pensinyalan ACK/NAK**

Kawat tembaga telepon dirancang untuk telinga manusia yang toleran terhadap derau statis. Namun bagi transmisi komputer, satu gangguan percikan voltase (*impulse noise*) sekecil milidetik dapat membalikkan nilai bit $0$ menjadi $1$, merusak total program atau data keuangan yang dikirimkan. Oleh karena itu, dirancanglah **Protokol Kontrol Kesalahan (*Error Control Protocol*)**.

![[kdjk-intro-error-control-crc-ack-nak-21.png]]

> [!abstract] Dekonstruksi Protokol: Pengecekan Redundansi Siklik (CRC) dan Konfirmasi ACK/NAK
> Skema di atas mendemonstrasikan mekanisme pendeteksian dan koreksi galat otomatis:
> 1. **Kalkulasi CRC (*Cyclic Redundancy Check*):**
>    - Di sisi pengirim, algoritma pembagian polinomial biner diterapkan pada seluruh deretan bit di dalam Header dan Payload Informasi.
>    - Sisa pembagian tersebut (*remainder*) menghasilkan kode verifikasi yang disebut **CRC**, yang kemudian ditambahkan pada ekor bingkai (*frame trailer*).
> 2. **Verifikasi Integritas di Penerima:**
>    - Pihak penerima menghitung ulang nilai CRC menggunakan polinomial pembagi matematika yang identik.
>    - Jika hasil kalkulasi cocok dengan nilai CRC yang tercantum pada ekor bingkai, integritas data terjamin bebas galat. Penerima mengirimkan sinyal konfirmasi positif: **ACK (*Acknowledgement*)**.
>    - Jika terdeteksi ketidakcocokan nilai bit (terjadi kerusakan data dalam perjalanan), penerima membuang bingkai yang rusak tersebut dan memancarkan sinyal konfirmasi negatif: **NAK (*Negative Acknowledgement*)**, memicu pengirim untuk segera **mentransmisikan ulang (*retransmission*)** bingkai yang hilang.

---

### **5.5 Keterbatasan Topologi Pohon Menuju Jaringan Antar-Host (Computer-to-Computer)**

Dengan mengombinasikan saluran sewa, konsentrator, dan multiplexer, jaringan berorientasi terminal berkembang membentuk **Topologi Pohon (*Tree Topology Networks*)** berskala nasional maupun internasional.

![[kdjk-intro-topologi-pohon-tree-network-22.png]]

> [!abstract] Dekonstruksi Topologi Pohon dan Titik Kegagalan Tunggal
> Gambar di atas menyajikan peta jaringan terminal berorientasi pohon yang khas pada era 1960-an:
> - **Pusat Hierarki:** Satu komputer mainframe tunggal berlokasi di markas besar New York City (NYC).
> - **Cabang Regional:** Menghubungkan konsentrator regional di Atlanta, Chicago, hingga San Francisco, yang membawahi ratusan terminal pengguna lokal ($T$).
> - **Tiga Keterbatasan Fatal Paradigma Berorientasi Pohon:**
>   1. *Perutean Kaku dan Monolitik:* Perutean sangat sederhana karena hanya mengalir dua arah: dari terminal ke host, atau dari host ke terminal. Tidak ada interkoneksi horizontal antar-cabang.
>   2. *Integritas Rapuh (*Single Point of Failure*):* Jika komputer host di New York mati (*crash*), seluruh aktivitas korporasi di San Francisco, Chicago, dan Atlanta lumpuh total seketika.
>   3. *Ketidakfleksibelan Aplikasi (*Single-Application Silo*):* Satu jaringan pohon fisik umumnya dibangun khusus untuk satu aplikasi monolitik (misal: hanya untuk perbankan atau hanya untuk tiket pesawat).
> 
> Seiring anjloknya harga perangkat keras komputer pada dekade 1970-an, organisasi mulai memasang komputer mandiri di setiap kota. Timbul kebutuhan mendesak untuk meninggalkan topologi pohon yang kaku dan membangun **Jaringan Komputer-ke-Komputer (*Computer-to-Computer Networks*)** yang fleksibel, terdesentralisasi, dan sanggup mendukung transfer berkas (*file transfer*), eksekusi program jarak jauh (*remote login*), serta pemrosesan terdistribusi antar-komputer.

## **6. Revolusi Packet Switching dan Arsitektur ARPANET**

Pada akhir dekade 1960-an, Badan Riset Proyek Pertahanan Tingkat Lanjut Amerika Serikat (**ARPA - Advanced Research Projects Agency**) membiayai proyek eksperimental paling revolusioner dalam sejarah komputasi: pembangunan jaringan **ARPANET**. ARPANET dirancang untuk memecahkan dilema fundamental: bagaimana menghubungkan komputer-komputer dari vendor yang berbeda (*heterogeneous computers*) agar dapat bertukar data dengan latensi sangat rendah untuk aplikasi interaktif, tanpa memboroskan bandwidth saluran seperti pada jaringan telepon.

---

### **6.1 Paradigma Packet Switching: Segmentasi Pesan dan Reduksi Latensi Transmisi**

Dalam jaringan *Message Switching* lama (seperti telegraf), suatu pesan utuh ditransmisikan secara penuh dari satu simpul ke simpul berikutnya. Jika sebuah komputer mengirimkan berkas data berukuran besar (misalnya 1 Megabyte) melalui saluran berkecepatan 56 kbps, saluran tersebut akan terkunci sepenuhnya selama beberapa menit. Akibatnya, paket perintah interaktif pengetikan keyboard (*interactive typing keystrokes*) dari pengguna lain akan terhambat di antrean (*head-of-line blocking*), menciptakan latensi yang tidak tertahankan.

Solusi visioner yang digagas oleh Paul Baran dan Donald Davies adalah **Pensaklaran Paket (*Packet Switching*)**.

![[kdjk-intro-arpanet-packet-switching-segmentation-23.png]]

> [!abstract] Dekonstruksi Mekanisme: Segmentasi dan Rekonstruksi Pesan pada Sakelar Paket ARPANET
> Diagram di atas membedah siklus hidup data dalam arsitektur packet switching:
> 1. **Pembangkitan Pesan (*Message Generation*):** Komputer pengirim (*Host*) menghasilkan pesan aplikasi dengan ukuran arbitrer ($M$).
> 2. **Segmentasi di Sakelar Paket Sumber (*Source Packet Switch Segmentation*):**
>    - Sakelar paket menetapkan batas panjang maksimum paket (*Maximum Packet Length*).
>    - Pesan berukuran panjang dipecah secara matematis menjadi beberapa segmen independen berukuran kecil yang disebut **Paket (*Packets*)** (misalnya Paket 1 dan Paket 2).
>    - Setiap paket dibungkus dengan header tersendiri yang memuat nomor urut, alamat sumber, dan alamat tujuan.
> 3. **Transmisi Independen (*Independent Transfer*):** Setiap paket dilepaskan ke jaringan dan dapat merambat melintasi rute simpul (*packet switches*) yang berbeda secara independen tergantung kondisi kemacetan jalur.
> 4. **Rekonstruksi di Sakelar Paket Tujuan (*Destination Packet Switch Reassembly*):**
>    - Sakelar paket di sisi penerima menampung paket-paket yang tiba (meskipun tiba tidak berurutan).
>    - Berdasarkan nomor urut pada header, paket-paket digabungkan kembali (*reassembled*) secara presisi menjadi Pesan asli yang utuh sebelum diserahkan ke komputer host tujuan.

---

#### **Formalisasi Matematis: Efek Konveyor (*Pipelining Effect*) Reduksi Latensi**

Keunggulan fenomenal packet switching atas message switching dapat dibuktikan secara analitis melalui komparasi waktu tunda transmisi (*store-and-forward latency*).

Misalkan sebuah pesan memiliki ukuran total $M\text{ bit}$ dan harus melewati jalur yang terdiri atas $H\text{ hop}$ saluran komunikasi, di mana setiap saluran memiliki laju bit $R\text{ bps}$ (kita abaikan waktu propagasi gelombang karena bernilai konstan).

**Kasus A: Message Switching (Tanpa Segmentasi)**
Seluruh pesan $M$ bit harus diterima secara utuh di setiap simpul sebelum simpul tersebut dapat mulai meneruskannya ke simpul berikutnya. Total waktu tunda pengiriman pesan dirumuskan sebagai:

$$D_{\text{message}} = H \times \frac{M}{R}$$

**Kasus B: Packet Switching (Segmentasi Pesan)**
Pesan $M$ dipecah menjadi $P$ buah paket kecil yang masing-masing berukuran $L = \frac{M}{P}\text{ bit}$. 
- Begitu paket pertama ($L$ bit) selesai dipancarkan oleh simpul pertama (memakan waktu $\frac{L}{R}$ detik), simpul kedua dapat **langsung meneruskan paket pertama tersebut secara simultan (*pipelined*)** sementara simpul pertama mulai memancarkan paket kedua!
- Paket pertama tiba di tujuan setelah menempuh $H$ hop (waktu: $H \times \frac{L}{R}$).
- Sisa $(P - 1)$ paket berikutnya akan tiba di tujuan secara berurutan tepat setiap interval $\frac{L}{R}$ detik.

Maka, total waktu tunda pengiriman paket switching dirumuskan secara analitis sebagai:

$$D_{\text{packet}} = (H + P - 1) \times \frac{L}{R} = (H + P - 1) \times \frac{M}{P \cdot R}$$

**Studi Kasus Kuantitatif:**
Misalkan pesan berukuran $M = 10{,}000\text{ bit}$ melintasi $H = 5\text{ hop}$ saluran dengan kapasitas $R = 10{,}000\text{ bps}$.
- **Message Switching:**
  $$D_{\text{message}} = 5 \times \frac{10{,}000}{10{,}000} = 5 \times 1 = 5.0\text{ detik}$$
- **Packet Switching:** Jika pesan dipecah menjadi $P = 10$ paket ($L = 1{,}000\text{ bit}$ per paket):
  $$D_{\text{packet}} = (5 + 10 - 1) \times \frac{1{,}000}{10{,}000} = 14 \times 0.1 = 1.4\text{ detik}$$
- **Kesimpulan Analitis:** Penerapan packet switching memangkas latensi transmisi sebesar **$72\%$** berkat efek konkurensi transmisi pada sambungan serial (*transmission pipeline parallelism*)!

---

### **6.2 Mekanisme Perutean Terdistribusi ARPANET (Next-Hop Routing)**

Dalam jaringan sirkuit telepon, jalur komunikasi dikunci di awal (*connection setup*). Sebaliknya, ARPANET beroperasi secara **Nirkoneksi (*Connectionless / Datagram Mode*)**: paket dapat segera dipancarkan tanpa menunggu persetujuan sirkuit dari ujung ke ujung.

![[kdjk-intro-arpanet-routing-next-hop-table-24.png]]

> [!abstract] Dekonstruksi Logika: Perutean Adaptif Berbasis Tabel Lompatan Berikutnya (Next-Hop Table)
> Gambar di atas memodelkan bagaimana setiap sakelar paket ARPANET (secara historis disebut **IMP - Interface Message Processor**) mengambil keputusan penerusan lokal:
> 1. **Inspeksi Header Paket (*Packet Header Inspection*):** Setiap paket memuat alamat sumber (*Source Address*) dan alamat tujuan akhir (*Destination Address*).
> 2. **Tabel Perutean (*Routing Table*):** Setiap IMP memelihara tabel relasional internal yang memetakan:
>    $$\text{Alamat Tujuan (Dest)} \longrightarrow \text{Lompatan Berikutnya (Next Hop)}$$
>    Ketika IMP menerima paket dengan tujuan `xyz`, ia memeriksa tabel dan mendapati bahwa *next-hop* yang optimal adalah tetangga `abc`. Paket segera disorongkan ke antrean transmisi menuju saluran tersebut.
> 3. **Algoritma Terdistribusi Adaptif (*Distributed Routing Algorithm*):**
>    Tabel perutean tidak dikonfigurasi secara manual. Setiap IMP secara periodik bertukar informasi pembaruan jarak (*routing updates*) dengan IMP tetangganya menggunakan algoritma **Vektor Jarak (*Distance Vector / Bellman-Ford*)**. Jika sebuah saluran terputus atau mengalami kemacetan parah, IMP-IMP secara otomatis menghitung rute alternatif dan memperbarui tabel tanpa intervensi manusia.

---

### **6.3 Tiga Pilar Pengendalian Protokol ARPANET (Error, Congestion, Flow Control)**

Kestabilan dan keandalan ARPANET ditegakkan melalui pemisahan yang sangat elegan dari **tiga domain kontrol yang berbeda fungsi dan jangkauannya**:

![[kdjk-intro-arpanet-tiga-kontrol-aliran-kesalahan-kongesti-25.png]]

> [!abstract] Dekonstruksi Skema: Tiga Tingkat Pengendalian Protokol ARPANET
> Diagram di atas memetakan batas tanggung jawab dari ketiga pilar kontrol:
> 1. **Pengendalian Kesalahan (*Error Control*):**
>    - **Cakupan:** Lokal (*Hop-by-Hop*), beroperasi di antara dua sakelar paket yang bertetangga langsung.
>    - **Fungsi:** Menggunakan kode CRC dan konfirmasi lokal untuk menjamin bahwa bit-bit paket tidak rusak saat merambat melintasi saluran kabel transmisi di antara kedua sakelar tersebut.
> 2. **Pengendalian Kongesti (*Congestion Control*):**
>    - **Cakupan:** Subnet Internal (*Switch-to-Switch End-to-End*), beroperasi di antara sakelar paket sumber dan sakelar paket tujuan di dalam inti jaringan.
>    - **Fungsi:** Membatasi jumlah total paket yang diizinkan mengambang dalam perjalanan (*packets in transit*) di dalam jaringan. Mencegah fenomena macet total (*congestion collapse*) akibat antrean buffer sakelar yang penuh sesak.
> 3. **Pengendalian Aliran (*Flow Control*):**
>    - **Cakupan:** Komputer Ujung (*Host-to-Host End-to-End*), beroperasi di antara komputer aplikasi pengirim dan komputer aplikasi penerima.
>    - **Fungsi:** Mengatur laju transmisi agar komputer pengirim yang berkecepatan tinggi tidak menenggelamkan (*overflow*) kapasitas memori penyangga komputer penerima yang lebih lambat.

---

### **6.4 Topologi Geografis ARPANET dan Peluncuran Aplikasi Jaringan Awal**

Pada bulan Desember 1969, empat simpul pertama ARPANET berhasil diinterkoneksikan: **UCLA**, **Stanford Research Institute (SRI)**, **UC Santa Barbara (UCSB)**, dan **University of Utah**.

![[kdjk-intro-peta-topologi-arpanet-node-geografis-26.png]]

> [!abstract] Dekonstruksi Peta Historis: Topologi Jaringan ARPANET Era 1970-an
> Peta topologi di atas memperlihatkan ekspansi jaringan ARPANET melintasi benua Amerika Serikat pada pertengahan era 1970-an:
> - **Node-Node Strategis:** Menghubungkan pusat riset militer dan akademis terkemuka, seperti UCLA, RAND Corporation, Tinker AFB, USC, NBS, UCSB, Stanford, Harvard, MIT, Carnegie Mellon (CARN), Lincoln Laboratory (LINC), dan BBN.
> - **Kelahiran Protokol dan Aplikasi Legendaris:**
>   ARPANET menjadi laboratorium tempat aplikasi-aplikasi yang membentuk peradaban digital modern dilahirkan:
>   - **Remote Login (Telnet - RFC 318):** Memungkinkan peneliti di universitas satu untuk masuk dan mengeksekusi perintah pada superkomputer di universitas lain seolah-olah duduk di depan terminal lokalnya.
>   - **File Transfer Protocol (FTP - RFC 114):** Standar pengiriman dan sinkronisasi berkas antar-sistem operasi yang heterogen.
>   - **Electronic Mail (E-mail):** Diciptakan oleh Ray Tomlinson pada tahun 1971 di BBN (yang juga memperkenalkan simbol `@` untuk memisahkan nama pengguna dan nama mesin host). E-mail segera melampaui seluruh lalu lintas komputasi ilmiah dan menjadi pembunuh aplikasi (*killer application*) pertama dalam sejarah jaringan.

---

## **7. Jaringan Area Lokal (LAN) dan Inovasi Ethernet**

Pada awal dekade 1980-an, revolusi mikroprosesor melahirkan stasiun kerja (*workstations*) dan komputer personal (PC) yang bertenaga namun terjangkau. Komputer-komputer ini ditempatkan di meja kerja setiap karyawan di dalam satu gedung perkantoran atau kampus laboratorium. Timbul kebutuhan baru: **Jaringan Area Lokal (*Local Area Network* / LAN)** untuk interkoneksi jarak dekat berkecepatan tinggi guna berbagi sumber daya mahal seperti pencetak laser (*printers*), server berkas (*file servers*), dan media penyimpanan terpusat.

---

### **7.1 Ledakan Workstation Lokal dan Berbagi Sumber Daya**

Karakteristik lingkungan lokal (radius ratusan meter di dalam satu gedung) sangat berbeda dari jaringan jarak jauh (WAN):
- Redaman dan atenuasi sinyal relatif sangat rendah.
- Laju galat bit (*bit error rate*) jauh lebih bersih dibanding kawat tembaga saluran telepon publik.
- Hal ini membuka peluang untuk mentransmisikan data pada kecepatan yang luar biasa tinggi (10 Mbps pada era awal 1980-an, ketika saluran telepon publik hanya beroperasi pada 1.2 kbps hingga 56 kbps).

---

### **7.2 Arsitektur Fisik Kabel Koaksial dan Kartu Antarmuka Jaringan (NIC)**

Standar yang memenangkan persaingan LAN dunia adalah **Ethernet**, yang dirancang oleh Robert Metcalfe di Xerox PARC (dan kemudian distandarisasi bersama DEC, Intel, dan Xerox / DIX).
- **Media Transmisi Fisik:** Menggunakan kabel koaksial tebal 50-ohm (*Thicknet / 10BASE5*) yang dibentangkan di sepanjang lorong gedung sebagai saluran siar bersama (*broadcast bus*).
- **Kartu Antarmuka Jaringan (*Network Interface Card* / NIC):** Papan sirkuit elektronik yang dipasang pada setiap workstation. Setiap NIC di seluruh dunia dibekali pengenal pabrik yang unik secara global: **Alamat MAC (*Media Access Control Address*)** sepanjang 48 bit ($6\text{ byte}$).
- **Transceiver:** Perangkat keras yang mencengkeram kabel koaksial secara fisik (*vampire tap*) untuk menyuntikkan dan menyadap sinyal tegangan listrik.

---

### **7.3 Protokol MAC Ethernet: CSMA/CD dan Binary Exponential Backoff**

Karena seluruh stasiun kerja memancarkan sinyal ke kabel koaksial bersama yang sama, mekanisme pengendalian akses media (*MAC*) yang diterapkan adalah **CSMA/CD (*Carrier Sense Multiple Access with Collision Detection*)**.

![[kdjk-intro-ethernet-csma-cd-transceiver-coaxial-27.png]]

> [!abstract] Dekonstruksi Protokol CSMA/CD: Empat Langkah Operasi Transmisi
> Ilustrasi di atas memperlihatkan workstation yang terhubung melalui transceiver ke kabel koaksial bus bersama. Protokol CSMA/CD bekerja dengan aturan analogi percakapan manusia:
> 1. **Dengar Sebelum Berbicara (*Carrier Sense*):** Sebelum memancarkan frame, stasiun kerja mendengarkan saluran kabel. Jika tegangan menunjukkan adanya transmisi stasiun lain, stasiun menahan diri.
> 2. **Akses Jamak (*Multiple Access*):** Semua stasiun memiliki hak setara untuk mengakses media siar tanpa master pengendali sentral.
> 3. **Dengar Selagi Berbicara (*Collision Detection*):** Karena perambatan gelombang listrik memiliki kecepatan terbatas ($\approx 2 \times 10^8\text{ m/s}$ di tembaga), dua stasiun di ujung berlawanan dapat mendeteksi saluran kosong secara bersamaan dan memancarkan data secara serentak. Gelombang listrik akan bertabrakan di tengah kabel (*collision*), menggandakan amplitudo tegangan. Transceiver memantau level tegangan kabel secara real-time saat memancarkan frame. Jika level tegangan melebihi ambang tabrakan, stasiun mendeteksi adanya tabrakan.
> 4. **Hentikan dan Jadwalkan Ulang (*Abort & Binary Exponential Backoff*):**
>    - Transceiver segera menghentikan pancaran data dan memancarkan sinyal gangguan khusus (*jam signal*) agar stasiun lain menyadari tabrakan tersebut.
>    - Stasiun tidak boleh langsung mencoba memancarkan ulang seketika (karena akan bertabrakan lagi). Stasiun mengeksekusi algoritma **Pengunduran Eksponensial Biner (*Binary Exponential Backoff*)**: memilih slot waktu tunda acak $r$ dari rentang $[0, 2^k - 1]$ di mana $k$ adalah jumlah percobaan tabrakan berturut-turut. Ini mendistribusikan upaya pengiriman ulang secara merata dan mencegah kemacetan total saluran.

```mermaid
flowchart TD
    Start([Siap Mengirim Data]) --> Sense{Saluran Sedang Sibuk?<br/>Carrier Sense}
    Sense -- Ya (Ada Sinyal) --> Wait[Tunda Transmisi, Tunggu Hingga Bebas]
    Wait --> Sense
    Sense -- Tidak (Sunyi) --> Transmit[Mulai Pancarkan Frame Data]
    Transmit --> Listen{Terdeteksi Tabrakan?<br/>Collision Detection}
    Listen -- Tidak --> Complete([Frame Berhasil Dikirim])
    Listen -- Ya (Voltase Bertumpuk) --> Jam[Pancarkan Jamming Signal]
    Jam --> Abort[Batalkan Transmisi Seketika]
    Abort --> Backoff[Hitung Waktu Tunda Acak<br/>Binary Exponential Backoff]
    Backoff --> Sense
```
---

## **8. Arsitektur Internet dan Fondasi Protokol TCP/IP**

Menjelang akhir dekade 1970-an, dunia komputasi tidak hanya memiliki ARPANET. Muncul berbagai jaringan paket independen yang dibangun di atas teknologi fisik yang sangat berbeda: jaringan radio paket (*Packet Radio Network / PRNET*), jaringan paket satelit (*SATNET*), dan jaringan LAN Ethernet lokal. Setiap jaringan memiliki ukuran frame, format pengalamatan, dan mekanisme fisik yang tidak kompatibel satu sama lain.

Kondisi fragmentasi ini mendorong Vinton Cerf dan Robert Kahn untuk merancang arsitektur **Internetworking**: menciptakan sekumpulan protokol universal yang sanggup merajut jaringan-jaringan heterogen tersebut menjadi satu kesatuan raksasa: **Internet ("Jaringan dari Jaringan-Jaringan" / *A Network of Networks*)**.

---

### **8.1 Konsep Internetworking: Menghubungkan Jaringan Heterogen**

Prinsip dasar internetworking adalah tidak memaksa jaringan lokal untuk mengubah teknologi fisiknya. Sebaliknya, diciptakan lapisan abstraksi baru di atas seluruh jaringan lokal tersebut.

![[kdjk-intro-ip-router-internetworking-heterogen-28.png]]

> [!abstract] Dekonstruksi Komponen: Router sebagai Jembatan Antarjaringan Heterogen
> Skema di atas menunjukkan arsitektur interkoneksi:
> 1. **Jaringan Heterogen (*Heterogeneous Subnets*):** Net 1 (misalnya LAN Ethernet kabel koaksial) dan Net 2 (misalnya saluran sewa titik-ke-titik satelit atau radio). Masing-masing memiliki ukuran frame fisik dan protokol lokal yang berbeda.
> 2. **Router / Gateway:** Komputer khusus yang memiliki beberapa antarmuka jaringan (*network interfaces*). Router menerima paket dari Net 1, mengekstrak muatan data, membungkusnya ke dalam format bingkai fisik Net 2, dan memancarkannya ke Net 2.
> 3. **Layanan Pengiriman Usaha Terbaik (*Best-Effort IP Transfer Service*):**
>    - Protokol IP dirancang dengan filosofi minimalis yang sangat cerdas: IP hanya bertugas mengirimkan paket dari sumber ke tujuan dengan prinsip *usaha terbaik* (*best-effort*).
>    - Router tidak memelihara informasi status koneksi (*stateless*), tidak menjamin paket pasti sampai, dan **tidak melakukan transmisi ulang (*no retransmission at IP layer*)** jika sebuah paket terbuang akibat buffer penuh. Penjaminan keandalan didelegasikan sepenuhnya ke lapisan transport pada komputer ujung (*end-hosts*).

---

### **8.2 Pengalamatan Hierarkis IP dan Perutean Jaringan Mesh**

Agar paket dapat menemukan jalannya melintasi jutaan komputer di seluruh dunia, diadopsi sistem **Pengalamatan Hierarkis IPv4 sepanjang 32 bit**.

![[kdjk-intro-pengalamatan-hierarkis-ip-mesh-routing-29.png]]

> [!abstract] Dekonstruksi Skema: Pengalamatan Hierarkis dan Perutean Jaringan Mesh Router
> Gambar di atas memperlihatkan jaringan mesh yang dibentuk oleh router-router gateway ($G$) yang menghubungkan Net 1, Net 2, Net 3, Net 4, dan Net 5 dengan kumpulan host ($H$):
> 1. **Struktur Alamat Dua Tingkat (*Two-Level Hierarchical Address*):**
>    Alamat IP 32-bit dipecah secara struktural menjadi dua segmen:
>    $$\text{Alamat IP} = [\ \underbrace{\text{Identitas Jaringan (Net ID)}}_{\text{Menentukan Subnet Asal/Tujuan}}\ \vert\ \underbrace{\text{Identitas Host (Host ID)}}_{\text{Menentukan Antarmuka Komputer Spesifik}}\ ]$$
> 2. **Penyederhanaan Skalabilitas Perutean (*Routing Scalability*):**
>    - Router-router di inti Internet ($G$) **tidak perlu mengetahui lokasi jutaan host komputer individual**.
>    - Tabel perutean di dalam router hanya diisi berdasarkan **Net ID**. Router cukup memutuskan: *"Untuk mencapai jaringan Net 5, kirimkan paket ke Gateway G3"*.
>    - Hanya ketika paket telah tiba di router gerbang terakhir yang menempel langsung ke Net 5, barulah router lokal tersebut membaca segmen **Host ID** untuk menyerahkan paket ke komputer host tujuan.
> 3. **Notasi Desimal Bertitik (*Dotted-Decimal Notation*):**
>    Alamat 32-bit dibagi ke dalam 4 oktet ($4 \times 8\text{ bit}$), masing-masing dituliskan dalam desimal yang dipisahkan oleh tanda titik, misalnya:
>    $$\mathtt{10000000.01100100.00001011.00000001_2} \equiv \mathbf{128.100.11.1}$$

---

### **8.3 Sistem Penamaan Domain (DNS): Translasi Hierarkis Hostname ke IP**

Manusia kesulitan mengingat rangkaian angka biner atau notasi desimal bertitik. Di sisi lain, router bekerja jauh lebih efisien menggunakan bilangan numerik biner 32-bit. Untuk menjembatani jurang kognitif ini, Paul Mockapetris pada tahun 1983 merancang **Sistem Penamaan Domain (*Domain Name System* / DNS)**.

```
[Struktur Hierarki Pohon Nama Domain]
                      . (Root)
                    /   \
                 com     edu
                        /
                     utoronto
                      /
                    comm
                    /
                  tesla
                  
  => Host FQDN: tesla.comm.utoronto.edu
  => Resolusi DNS Terjemahkan Menjadi: 128.100.11.1
```

- **Nama Domain Hierarkis:** Membaca dari kanan ke kiri: *Top-Level Domain* (`edu`), institusi (`utoronto`), departemen (`comm`), hingga nama mesin host spesifik (`tesla`).
- **Basis Data Terdistribusi DNS:** Resolusi nama ke alamat IP diselesaikan melalui jaringan server DNS terdistribusi global yang menjawab kueri dalam hitungan milidetik.

---

### **8.4 Protokol Lapisan Transport: Analisis Komparasi TCP vs UDP**

Komputer modern menjalankan ratusan proses aplikasi secara paralel (browser web, email, pemutar musik, permainan online). Protokol IP di lapisan jaringan hanya mengantarkan data antar-mesin (*host-to-host*). Dibutuhkan lapisan di atasnya, yaitu **Lapisan Transport (*Transport Layer*)**, untuk mengarahkan data ke proses aplikasi spesifik di dalam komputer (*process-to-process communication*) menggunakan nomor port identifikasi.

Sistem operasi menyediakan dua protokol transport utama di atas IP:

![[kdjk-intro-protokol-transport-tcp-vs-udp-30.png]]

> [!abstract] Dekonstruksi Paradigma: User Datagram Protocol (UDP) vs Transmission Control Protocol (TCP)
> Diagram di atas membedah dua filosofi transport yang saling melengkapi di atas lapisan IP:
> 
> 1. **User Datagram Protocol (UDP):**
>    - **Sifat Dasar:** Nirkoneksi (*connectionless*), tanpa konfirmasi (*unacknowledged*), usaha minimal (*minimal overhead*).
>    - **Mekanisme:** Mentransfer blok data individual (datagram) secara mandiri. Tidak ada pembentukan jabat tangan awal, tidak ada penomoran urutan paket, dan tidak ada transmisi ulang jika paket hilang di jalan.
>    - **Keunggulan:** Latensi nol saat inisiasi, konsumsi memori sangat rendah.
>    - **Skenario Aplikasi Ideal:** Aplikasi kueri transaksional kilat seperti DNS, serta streaming suara dan video real-time (RTP/VoIP) di mana keterlambatan data jauh lebih merusak dibanding kehilangan satu paket kecil audio.
> 
> 2. **Transmission Control Protocol (TCP):**
>    - **Sifat Dasar:** Berorientasi koneksi (*connection-oriented*), aliran byte andal (*reliable byte stream*), dupleks penuh (*full-duplex*).
>    - **Mekanisme:** 
>      - Membangun koneksi sebelum pertukaran data melalui **Jabat Tangan Tiga Arah (*Three-Way Handshake: SYN -> SYN-ACK -> ACK*)**.
>      - Memecah aliran byte menjadi segmen-segmen bernomor urut (*Sequence Numbers*).
>      - Mewajibkan penerima membalas dengan nomor konfirmasi (*Cumulative Acknowledgement / ACK*).
>      - Jika pengirim tidak menerima ACK dalam jendela batas waktu (*Retransmission Timeout* / RTO), segmen akan ditransmisikan ulang otomatis.
>      - Menjalankan algoritma pengendalian aliran berbasis jendela geser (*Sliding Window Flow Control*) dan pengendalian kongesti adaptif (*Slow Start, Congestion Avoidance*).
>    - **Skenario Aplikasi Ideal:** Seluruh aplikasi yang menuntut integritas data 100% tanpa boleh ada 1 bit pun yang cacat atau hilang (Web/HTTP, Transfer Berkas/FTP, Surat Elektronik/SMTP).

---

### **8.5 Ekosistem Aplikasi Internet Berbasis TCP dan UDP**

Salah satu alasan utama mengapa Internet meledak menjadi platform global yang menaklukkan seluruh sistem telekomunikasi lain adalah karena pustaka antarmuka soket (*Socket API*) untuk TCP dan UDP **diintegrasikan secara langsung ke dalam kernel sistem operasi komputer (BSD UNIX, Windows, Linux, macOS)**.

Akibatnya, arsitektur Internet mematuhi prinsip desain yang sangat kuat:
> *"Aplikasi apa pun yang dirancang untuk beroperasi di atas protokol TCP atau UDP akan langsung dapat berjalan melintasi seluruh jaringan Internet dunia tanpa perlu mengubah infrastruktur fisik jaringan!"*

```
+--------------------------------------------------------------------------+
|                        APLIKASI INTERNET TINGKAT TINGGI                  |
|  HTTP (Web)  |  SMTP (Email)  |  FTP (File)  |  DNS (Kueri)  | RTP (Suara)|
+--------------+----------------+--------------+---------------+-----------+
|        TCP (Reliable Byte Stream)            |  UDP (Best-Effort Datagram)|
+----------------------------------------------+---------------------------+
|                          INTERNET PROTOCOL (IP)                          |
|             (Pengalamatan 32-bit Global & Perutean Best-Effort)          |
+--------------------------------------------------------------------------+
|                     JARINGAN FISIK & TAUTAN DATA BAWAHAN                 |
|  Ethernet LAN  |  Wi-Fi (802.11)  |  Serat Optik SONET  |  Paket Seluler  |
+--------------------------------------------------------------------------+
```

---

### **8.6 Sintesis Arsitektur End-to-End Jaringan Komputer Modern**

Berdasarkan tinjauan di atas, arsitektur jaringan komputer modern dapat dirangkum ke dalam sepuluh elemen pembangun fungsional terpadu:
1. **Transmisi Digital (*Digital Transmission*):** Sinyal fisik direpresentasikan dalam bentuk deretan bit biner diskret melintasi media tembaga, optik, atau gelombang radio.
2. **Pertukaran Bingkai Antar-Peralatan Bertetangga (*Framing*):** Enkapsulasi bit ke dalam batas-batas bingkai fisik yang terdefinisi jelas.
3. **Pendeteksian Kesalahan (*Error Control*):** Pemasangan bit paritas matematis berbasis CRC pada setiap frame.
4. **Pengendalian Akses Media (*Medium Access Control* / MAC):** Regulasi algoritmis (seperti CSMA/CD atau CSMA/CA) untuk membagi media siar bersama secara adil dan bebas-tabrakan.
5. **Pengalamatan Global Jaringan (*Network Addressing*):** Penetapan alamat unik bertingkat (Alamat IP) untuk mengidentifikasi setiap perangkat yang tersambung ke jaringan global.
6. **Perutean Terdistribusi (*Distributed Packet Routing*):** Kalkulasi independen tabel perutean oleh router-router menggunakan algoritma adaptif.
7. **Pengendalian Kongesti Jaringan (*Network Congestion Control*):** Mekanisme pencegahan penumpukan paket di buffer internal sakelar.
8. **Internetworking Lintas-Jaringan Heterogen (*Interconnection via Routers*):** Penggunaan router sebagai penerjemah dan pengarah paket antar-teknologi fisik yang berlainan.
9. **Segmentasi dan Rekonstruksi Pesan (*Segmentation & Reassembly*):** Pembagian pesan aplikasi besar menjadi paket-paket kecil dan penyatuannya kembali di tujuan.
10. **Protokol Transport Ujung-ke-Ujung (*End-to-End Transport*):** Penyediaan layanan andal (TCP) atau ringan (UDP) untuk komunikasi antar-proses aplikasi.

## **9. Tren Evolusi, Dinamika Pasar, Hukum Ekonomi, dan Regulasi Telekomunikasi**

Pembangunan dan operasional jaringan komunikasi bukanlah semata-mata persoalan rekayasa elektronika atau algoritma perangkat lunak. Pembangunan jaringan berskala nasional maupun global menuntut pengeluaran modal raksasa (*huge capital expenditures*). Pada akhirnya, **layanan yang menghasilkan pendapatan (*services that generate revenues*) lah yang mengendalikan arah evolusi arsitektur jaringan**.

---

### **9.1 Konvergensi Jaringan: Packet Switching di Edge vs Optical Circuit Switching di Core**

Sepanjang sejarah, arsitektur pensaklaran silih berganti muncul dan tenggelam:
- **Telegraf:** Menggunakan *Message Switching*.
- **Telepon:** Menggunakan *Circuit Switching*.
- **Internet:** Menggunakan *Packet Switching*.

Pada era modern, terjadi **dikotomi arsitektur** yang sangat menarik antara bagian tepi jaringan (*edge*) dan bagian inti jaringan (*core*):

```
+--------------------+                               +--------------------+
|    TEPI JARINGAN   |                               |    TEPI JARINGAN   |
|   (NETWORK EDGE)   |                               |   (NETWORK EDGE)   |
|                    |     +-------------------+     |                    |
|  Packet Switching  |     |   INTI JARINGAN   |     |  Packet Switching  |
|     Berbasis IP    |====>|  (NETWORK CORE)   |====>|     Berbasis IP    |
|                    |     |                   |     |                    |
| - Fleksibilitas App|     |  Optical Circuit  |     | - Fleksibilitas App|
| - Seluler Paket    |     |  Switching (DWDM) |     | - Seluler Paket    |
| - Suara Paket(VoIP)|     | - Kapasitas Tbps  |     | - Suara Paket(VoIP)|
+--------------------+     | - Logika Ringan   |     +--------------------+
                           +-------------------+
```

1. **Dominasi Packet Switching di Tepi Jaringan (*At the Edge*):**
   - Protokol IP memungkinkan pengenalan aplikasi baru secara instan tanpa perlu memodifikasi perangkat keras jaringan.
   - Jaringan seluler generasi baru (4G LTE, 5G) sepenuhnya dibangun di atas paket IP murni (*all-IP network*).
   - Layanan suara percakapan telepon kini bermigrasi ke paket IP (*Voice over IP / VoIP* dan VoLTE), secara bertahap menggantikan jaringan telepon sirkuit tembaga warisan masa lalu.
2. **Kebutuhan Optical Circuit Switching di Inti Jaringan (*At the Core*):**
   - Serat optik sanggup menyalurkan informasi dalam volume terabit per detik ($> 1\text{ Tbps}$).
   - Namun, **kapabilitas pemrosesan sinyal optik saat ini masih sangat terbatas**. Gerbang logika optik (*optical logic circuits*) berukuran fisik sangat besar, boros daya, dan amat mahal.
   - Mengonversi sinyal optik multi-terabit kembali ke sinyal elektronik (*Optical-to-Electronic / O-E conversion*) di setiap router inti guna memeriksa header paket IP membutuhkan ribuan prosesor paralel dengan biaya yang teramat mahal.
   - **Konsekuensi Desain:** Di inti tulang punggung jaringan (*core backbone*), aliran paket raksasa dialirkan menggunakan metode mirip-sirkuit, yaitu **Pensaklaran Sirkuit Optik (*Optical Circuit Switching*)**, di mana satu berkas panjang gelombang cahaya utuh (*lightpath / lambda*) disakelar secara optik langsung tanpa pernah dibongkar ke bit elektronik.

---

### **9.2 Ledakan Aplikasi Multimedia Digital dan Konvergensi Seluler**

Evolusi jaringan diakselerasi oleh fenomena **digitalisasi total seluruh media manusia (*digitization of all media*)**:
- **Suara (*Voice*):** Beralih dari modulasi frekuensi analog ke standar audio digital terkompresi pada telepon seluler.
- **Musik (*Audio*):** Kaset pita magnetik analog digantikan oleh cakram optik digital (CD) dan kompresi berkas audio (MP3, AAC, streaming Spotify).
- **Fotografi (*Photography*):** Film seluloid kimiawi digantikan oleh sensor gambar digital (CCD/CMOS).
- **Video & Siaran Televisi (*Television & Video*):** Kaset pita analog (VHS/VCR) digantikan oleh format DVD digital; siaran televisi terestrial analog dihentikan (*analog switch-off*) dan bermigrasi ke televisi digital (DVB-T2).

Konvergensi ini mengubah jaringan telekomunikasi yang dulunya terpisah-pisah menjadi satu infrastruktur terpadu yang sanggup menyalurkan teks, suara fidelitas tinggi, citra resolusi tinggi, dan video streaming 4K secara simultan.

---

### **9.3 Runtuhnya Paradigma Kepercayaan (End of Trust): Lanskap Keamanan Siber Modern**

Pada masa awal ARPANET dan Internet akademis, jaringan beroperasi di bawah asumsi **kepercayaan mutual (*mutual trust*)**: seluruh pengguna adalah akademisi dan peneliti yang beretika, sehingga paket data dilepaskan tanpa enkripsi dan tanpa verifikasi identitas yang ketat.

Ketika Internet dikomersialisasikan dan diakses oleh miliaran manusia, asumsi kepercayaan tersebut runtuh sepenuhnya (**The End of Trust**):
1. **Spektrum Serangan Siber (*Cybersecurity Attacks*):**
   - **Spam:** Banjir surat elektronik sampah yang memboroskan bandwidth dan kapasitas penyimpanan server.
   - **Serangan Penolakan Layanan (*Denial of Service / DoS & DDoS*):** Penyerbuan server target dengan jutaan paket palsu simultan hingga sumber daya memori dan CPU server lumpuh total.
   - **Virus, Cacing (*Worms*), & Perangkat Perusak (*Malware*):** Program jahat yang mereplikasi diri secara otomatis melintasi celah keamanan jaringan untuk merusak data atau membajak sistem (*botnet*).
   - **Pemalsu Identitas (*Impersonators / Spoofing / Phishing*):** Rekayasa sosial dan manipulasi alamat header untuk mencuri kredensial finansial pengguna.
2. **Arsitektur Pertahanan Keamanan Baru:**
   - **Dinding Api (*Firewalls*) & Penyaringan Paket (*Packet Filtering*):** Pos penjaga gerbang yang menginspeksi setiap paket yang keluar-masuk organisasi berdasarkan aturan keamanan ketat.
   - **Protokol Kriptografis End-to-End:** Implementasi enkripsi matematis untuk menjamin tiga pilar keamanan data: **Kerahasiaan (*Confidentiality / Privacy*)**, **Keutuhan (*Integrity*)**, dan **Keaslian (*Authentication*)** melalui protokol seperti IPSec, TLS/SSL, dan HTTPS.

---

### **9.4 Paradigma P2P dan Overlay Networks: Pemanfaatan Kapasitas Idle Klien**

Dalam arsitektur konvensional Klien-Server, beban komputasi dan bandwidth terpusat pada server, sementara kapasitas pemrosesan mikroprosesor dan ruang penyimpanan pada miliaran PC klien di rumah-rumah sebagian besar **menganggur (*under-utilized*)**.

Aplikasi Rekan-ke-Rekan (**Peer-to-Peer / P2P**) membalikkan paradigma ini dengan menciptakan **Jaringan Hamparan Transien (*Transient Overlay Networks*)**:
- Komputer-komputer pengguna yang sedang aktif daring membentuk jejaring interkoneksi logis langsung antar-sesama node tepi.
- **Berbagi Komputasi & Pemrosesan:** Proyek **SETI@home** membagi analisis sinyal radio luar angkasa ke jutaan komputer sukarelawan, menghasilkan daya komputasi terdistribusi yang melampaui superkomputer termahal di dunia.
- **Berbagi Data & Berkas:** Protokol Napster, Gnutella, Kazaa, dan BitTorrent memungkinkan pengunduhan berkas berukuran gigabyte dari ratusan komputer rekan sekaligus secara paralel.
- **Tantangan Rekayasa Jaringan:** Lalu lintas data P2P menyumbangkan volume trafik yang sangat masif, memicu kongesti berat pada jaringan penyedia jasa internet (ISP) dan menuntut perancangan ulang mekanisme manajemen lalu lintas data global.

---

### **9.5 Manajemen Jaringan: Operasi, Administrasi, Pemeliharaan, dan Penagihan (OAM & Billing)**

Jaringan komunikasi berskala global memiliki kompleksitas operasional yang setara dengan jaringan transportasi jalan raya dan bandara internasional:
- Aliran lalu lintas data wajib dipantau secara real-time dan dikendalikan agar tidak terjadi kemacetan parah.
- Tarif dan biaya pemakaian (*tolls / bills*) wajib dihitung dan ditagihkan secara akurat kepada pelanggan.
- Fasilitas kabel dan perangkat sakelar yang rusak harus dideteksi dan diperbaiki secara preventif.
- Proyeksi pertumbuhan trafik harus dianalisis secara berkala untuk merencanakan penambahan kapasitas transmisi di masa depan.

Dalam dunia telekomunikasi, serangkaian fungsi ini distandarisasi ke dalam disiplin **OAM & Billing (*Operations, Administration, Maintenance, and Billing*)**:
- Pada jaringan telepon konvensional, divisi OAM melibatkan departemen raksasa dengan sistem manajemen terpusat yang sangat mapan.
- Pada jaringan berbasis IP, sistem OAM yang awalnya sangat longgar kini telah diotomatisasi secara ketat (*Automated Network Management*) guna meningkatkan fleksibilitas dan memangkas biaya operasional operator.

---

### **9.6 Segitiga Emas Keberhasilan Layanan Baru: Teknologi, Pasar, dan Regulasi**

Mengapa banyak teknologi telekomunikasi yang sangat canggih secara teknis justru berakhir dengan kegagalan komersial yang tragis? Jawabannya terletak pada kenyataan bahwa keunggulan teknologi bukanlah satu-satunya faktor penentu.

Keberhasilan peluncuran suatu layanan telekomunikasi baru ditentukan oleh harmonisasi tiga pilar dalam **Segitiga Emas Layanan Telekomunikasi (*The Telecom Success Triangle*)**:

![[kdjk-intro-faktor-keberhasilan-teknologi-pasar-regulasi-31.png]]

> [!abstract] Dekonstruksi Diagram Venn: Tiga Faktor Penentu Keberhasilan Layanan Baru
> Diagram Venn di atas memetakan irisan kritis yang melahirkan layanan baru yang sukses (*New Service*):
> 1. **Pilar Teknologi (*Technology*):**
>    - Pertanyaan Uji: *"Dapatkah layanan ini diimplementasikan secara hemat biaya (*cost-effectively*)?"*
>    - Mencakup ketersediaan komponen chip silikon, modulasi transmisi, efisiensi bandwidth, dan skalabilitas arsitektur perangkat keras/lunak.
> 2. **Pilar Pasar (*Market*):**
>    - Pertanyaan Uji: *"Apakah ada permintaan (*demand*) riil dan kesediaan membayar (*willingness to pay*) dari pengguna?"*
>    - Mencakup nilai utilitas layanan, keterjangkauan harga, efek jaringan, dan kemudahan adopsi budaya masyarakat.
> 3. **Pilar Regulasi (*Regulation*):**
>    - Pertanyaan Uji: *"Apakah layanan ini diizinkan secara hukum (*legally allowed*) oleh badan otoritas pemerintah?"*
>    - Mencakup alokasi lisensi spektrum frekuensi radio, kepatuhan terhadap undang-undang privasi data, regulasi anti-monopoli, dan hak interkoneksi jaringan.
> 
> Layanan baru hanya akan bertahan dan menghasilkan keuntungan berkelanjutan jika berada tepat di **titik temu ketiga lingkaran tersebut**.

---

### **9.7 Pilar Teknologi: Kapasitas Transmisi dan Hukum Moore pada Pemrosesan**

Sisi teknologi digerakkan oleh dua motor akselerasi yang tak kenal henti:

1. **Inovasi Teknologi Transmisi (*Transmission Technology*):**
   - Saluran kawat tembaga ditingkatkan kemampuannya melalui teknologi DSL (*Digital Subscriber Line*) untuk menghantarkan akses internet broadband berkecepatan megabit.
   - Jaringan seluler bergerak ditingkatkan kapasitas panggilannya dengan biaya per menit yang terus merosot.
   - Serat optik menghadirkan kapasitas terabit dengan jangkauan antar-benua, memangkas biaya komunikasi jarak jauh ke titik mendekati nol.
2. **Inovasi Teknologi Pemrosesan & Penyimpanan (*Processing Technology*):**
   Digerakkan secara konsisten oleh **Hukum Moore (*Moore's Law*)**, yang dirumuskan oleh Gordon Moore (salah satu pendiri Intel) pada tahun 1965.

![[kdjk-intro-grafik-hukum-moore-transistor-intel-32.png]]

> [!abstract] Dekonstruksi Grafik Semi-Logaritmik: Hukum Moore pada Mikroprosesor Intel
> Grafik di atas menyajikan lintasan jumlah transistor per keping sirkuit terpadu (*integrated circuit* / IC) mikroprosesor Intel dari tahun 1971 hingga 2002:
> - **Sumbu Horizontal (Tahun Rilis):** 1971 (Intel 4004), 1974 (8080), 1978 (8086), 1982 (80286), 1989 (i486 DX), 1993 (Pentium), 1995 (Pentium Pro), 1997 (Pentium II), 1999 (Pentium III), hingga 2000 (Pentium 4).
> - **Sumbu Vertikal (Jumlah Transistor - Skala Logaritmik):** Bertumbuh secara eksponensial dari $2.3 \times 10^3$ transistor pada Intel 4004, melesat menembus $10^6$ transistor pada i486, hingga melampaui $4.2 \times 10^7$ transistor pada Pentium 4!
> 
> **Formulasi Matematis Hukum Moore:**
> Secara formal, jumlah transistor pada keping silikon ($N_{\text{transistor}}$) pada waktu $t$ dimodelkan sebagai fungsi eksponensial:
> 
> $$N_{\text{transistor}}(t) = N_0 \cdot 2^{\frac{t - t_0}{T_{\text{double}}}}$$
> 
> Di mana:
> - $N_0$ adalah jumlah transistor pada tahun acuan $t_0$.
> - $T_{\text{double}}$ adalah periode penggandaan, yang secara empiris bernilai **$\approx 2\text{ tahun}$** (atau 18 hingga 24 bulan).
> 
> **Dampak Masif Hukum Moore pada Rekayasa Jaringan:**
> - **Kapasitas RAM:** Memungkinkan penyimpanan tabel perutean (*routing table*) berskala jutaan prefiks rute BGP global.
> - **Digital Signal Processor (DSP):** Pemrosesan sinyal fisik secara real-time untuk modulasi nirkabel kompleks, kompresi audio/video resolusi tinggi, dan enkripsi data berkecepatan kawat (*wire-speed*).
> - **Prosesor Jaringan (*Network Processors*):** Eksekusi pencarian rute (*route lookup*) dan pemilahan paket di switch/router pada kecepatan kawat gigabit/terabit tanpa menjatuhkan paket (*zero packet loss*).

---

### **9.8 Pilar Pasar: Efek Jaringan (Hukum Metcalfe), Skala Ekonomi, dan Kurva-S Rogers**

Dinamika pasar telekomunikasi dipandu oleh tiga fenomena ekonomi mendasar:

1. **Efek Jaringan (*The Network Effect*) dan Hukum Metcalfe:**
   Nilai kegunaan (*usefulness*) dari suatu layanan komunikasi meningkat secara non-linear seiring dengan membesarnya komunitas pengguna yang tersambung. Dirumuskan secara formal oleh Robert Metcalfe sebagai **Hukum Metcalfe (*Metcalfe's Law*)**:
   
   > [!info] Hukum Metcalfe (Metcalfe's Law)
   > Nilai finansial atau utilitas suatu jaringan telekomunikasi ($V$) berbanding lurus dengan kuadrat dari jumlah pengguna yang terhubung ($N$):
   > 
   > $$V(N) \propto N^2 \quad \text{atau secara kombinatorial} \quad V(N) = k \cdot N(N - 1) \approx k \cdot N^2$$
   > 
   > Di mana $k$ adalah konstanta nilai koneksi individual.
   
   *Ilustrasi Intuitif:* Jika hanya ada 1 orang di dunia yang memiliki mesin faks atau akun surel, nilai utilitas jaringan tersebut adalah nol ($V(1) = 0$). Jika ada 2 pengguna, tercipta 1 kemungkinan sambungan ($V(2) = 2$). Namun jika ada 1.000 pengguna, tercipta hampir $500{,}000$ kemungkinan interaksi berharga ($V(1000) \approx 10^6$)!
2. **Skala Ekonomi (*Economies of Scale*):**
   Biaya per unit peranti keras (seperti ponsel pintar, chip Wi-Fi, dan modem) anjlok drastis ketika volume manufaktur massal meningkat dari ribuan menjadi ratusan juta unit.
3. **Dinamika Kurva-S Difusi Inovasi (*The S-Curve of Service Penetration*):**
   Tingkat penetrasi layanan komunikasi baru di tengah masyarakat tidak bertumbuh secara linier, melainkan mengikuti **Kurva Berbentuk S (*S-Shaped Curve*)**.

![[kdjk-intro-kurva-s-penetrasi-layanan-efek-jaringan-33.png]]

> [!abstract] Dekonstruksi Model Pertumbuhan: Kurva-S Penetrasi Layanan & Efek Jaringan
> Diagram di atas menyajikan dinamika fungsi logistik Kurva-S Rogers:
> 
> $$P(t) = \frac{K}{1 + e^{-r(t - t_0)}}$$
> 
> Di mana:
> - $P(t)$ adalah persentase penetrasi adopsi masyarakat pada waktu $t$.
> - $K$ adalah daya dukung kapasitas saturasi pasar ($100\%$).
> - $r$ adalah laju adopsi intrinsik.
> - $t_0$ adalah titik belok (*inflection point*) di mana adopsi mencapai percepatan maksimum.
> 
> **Tiga Fase Siklus Hidup Layanan:**
> 1. **Fase Inisiasi Awal (*Slow Start*):** Layanan baru hanya diadopsi oleh segelintir inovator (*innovators*) dan pengadopsi awal (*early adopters*). Biaya infrastruktur sangat tinggi dan nilai jaringan masih rendah karena $N$ masih kecil. Tantangan terbesar bagi setiap inovasi adalah bertahan pada fase ini hingga mencapai **Massa Kritis (*Critical Mass*)**.
> 2. **Fase Lepas Landas Eksponensial (*Exponential Take-off*):** Begitu massa kritis terlewati, Hukum Metcalfe mulai bekerja secara agresif. Setiap penambahan pengguna baru melipatgandakan nilai jaringan bagi pengguna yang sudah ada, memicu ledakan pertumbuhan pasar yang sangat curam.
> 3. **Fase Kejenuhan (*Saturation Plateau*):** Layanan telah merambah mayoritas pasar (*late majority & laggards*). Pasar menjadi matang dan pertumbuhan melambat.
> 
> **Perbandingan Periode Waktu Penetrasi Historis ($T$):**
> - **Telepon Analog:** Membutuhkan periode waktu $T \approx 30\text{ tahun}$ (pembangunan fisik saluran tembaga kota demi kota).
> - **Mobil & Jalan Raya:** Membutuhkan waktu $T \approx 30\text{ tahun}$.
> - **Faksimili & Telepon Seluler:** Membutuhkan waktu $T \approx 15\text{--}20\text{ tahun}$.
> - **Internet & World Wide Web:** Membutuhkan waktu $T \approx 7\text{--}10\text{ tahun}$.
> - **Layanan P2P, Media Sosial, & Aplikasi Berbasis Cloud:** Berkat infrastruktur Internet global yang sudah terpasang, aplikasi seperti Napster, YouTube, atau WhatsApp hanya membutuhkan waktu $T \approx 2\text{--}3\text{ tahun}$ untuk mencapai ratusan juta pengguna global!

---

### **9.9 Pilar Regulasi, Monopoli vs Kompetisi Bebas, dan Badan Standarisasi Dunia**

Pilar ketiga yang mengendalikan ekosistem telekomunikasi adalah kebijakan hukum dan regulasi negara:

1. **Evolusi Monopoli Menuju Pasar Kompetitif:**
   - Pada era awal telegraf dan telepon, biaya pembangunan tiang dan kabel sangat mahal, sehingga pemerintah mengizinkan terbentuknya **Monopoli Alamiah (*Natural Monopoly*)**—seperti konglomerasi AT&T / Bell System di AS atau PTT milik negara di Eropa. Monopoli menjamin kepastian investasi dan keuntungan stabil, namun sangat lambat dalam menghasilkan inovasi teknologi baru.
   - Penemuan transmisi serat optik dan sistem nirkabel memangkas biaya infrastruktur jarak jauh secara drastis, meruntuhkan justifikasi monopoli. Pemerintah memberlakukan **deregulasi** untuk membuka kompetisi bebas, menurunkan tarif telepon secara drastis bagi konsumen.
2. **Pengelolaan Spektrum Frekuensi Radio:**
   - Otoritas regulasi (seperti FCC di AS atau Kominfo di Indonesia) membagi spektrum gelombang elektromagnetik ke dalam:
     - **Spektrum Berlisensi (*Licensed Spectrum*):** Dilelang dengan nilai puluhan triliun rupiah kepada operator seluler dengan jaminan eksklusivitas tanpa interferensi.
     - **Spektrum Tak Berlisensi (*Unlicensed Bands*):** Pita frekuensi bebas (seperti ISM $2.4\text{ GHz}$ dan $5\text{ GHz}$) yang dapat digunakan gratis oleh siapa saja asalkan mematuhi batas daya pancar, melahirkan ledakan inovasi perangkat Wi-Fi dan Bluetooth.
3. **Pertarungan Nilai Tambah (*Tussle for Revenues*):**
   Terjadi ketegangan ekonomi abadi antara penyedia konektivitas dasar (*Network Service Providers / Telco*) yang menanggung biaya infrastruktur fisik bernilai triliunan rupiah namun hanya menjadi "pipa transmisi pasif" (*dumb pipes*), melawan penyedia konten aplikasi over-the-top (*OTT Application Providers* seperti Google, Meta, Netflix) yang meraup mayoritas pendapatan iklan dan langganan di atas jaringan tersebut.
4. **Urgensi Standarisasi Global (*Standards & Interoperability*):**
   Pengembangan teknologi telekomunikasi baru menelan biaya litbang yang sangat besar dan berisiko tinggi. **Standar terbuka (*Open Standards*)** memungkinkan berbagai vendor perangkat keras dan operator untuk:
   - Berbagi risiko riset dan memperluas skala pasar bersama.
   - Menjamin **Interoperabilitas Antar-Vendor (*Interoperability*)**: router Cisco dapat berkomunikasi sempurna dengan router Juniper; laptop buatan Apple dapat tersambung mulus ke access point Wi-Fi buatan Huawei.
   - Melengkapi seluruh rantai nilai (*value chain*): dari produsen wafer semikonduktor, perakit papan sirkuit, vendor sistem jaringan, hingga penyedia layanan telekomunikasi.
5. **Organisasi dan Badan Standarisasi Dunia Utama:**
   - **IETF (*Internet Engineering Task Force*):** Badan independen global yang menyusun standar protokol Internet (IP, TCP, HTTP, DNS). Standar dipublikasikan dalam dokumen teknis terbuka yang disebut **RFC (*Request for Comments*)** melalui situs resmi `www.ietf.org`.
   - **ITU (*International Telecommunications Union*):** Badan khusus di bawah naungan Perserikatan Bangsa-Bangsa (PBB) yang berbasis di Jenewa, bertugas menetapkan regulasi spektrum frekuensi radio global dan standar telekomunikasi internasional (ITU-T).
   - **Komite IEEE 802 (*Institute of Electrical and Electronics Engineers*):** Menetapkan standar internasional untuk arsitektur Jaringan Area Lokal (LAN) dan Jaringan Area Metropolitan (MAN). Contoh paling tersohor mencakup:
     - **IEEE 802.3:** Standar kabel Ethernet berkecepatan tinggi.
     - **IEEE 802.11:** Standar transmisi nirkabel Wi-Fi (*Wireless Local Area Network*).
     - **IEEE 802.15:** Standar jaringan nirkabel personal (*Wireless Personal Area Network* / Bluetooth & Zigbee).
   - **Konsorsium Industri Global:** Aliansi industri yang memvalidasi interoperabilitas praktis produk komersial, seperti **Wi-Fi Alliance**, **World Wide Web Consortium (W3C)** untuk standar markup web, dan **MPLS Forum**.

## **10. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul Pertemuan 1 ini meletakkan landasan konseptual, arsitektural, matematis, dan historis dari disiplin **Komunikasi Data dan Jaringan Komputer**. Ruang lingkup bahasan mencakup pemilahan fundamental antara layanan transfer data dasar (*services*) dan aplikasi perangkat lunak (*applications*), dikotomi elemen fisik jaringan (*equipment* vs *facilities*), telaah evolusi komparatif dari tiga generasi jaringan komunikasi (Telegraf, Telepon, dan Internet), formalisasi matematis atas krisis topologi $N^2$ dan reduksinya melalui sentral telepon *circuit switching*, digitalisasi transmisi suara berbasis teorema Nyquist-Shannon (PCM 64 kbps, T-1 TDM 1.544 Mbps, hingga serat optik DWDM 1.6 Tbps), kelahiran jaringan komputer dari era terminal *time-sharing* hingga revolusi *packet switching* ARPANET dan LAN Ethernet CSMA/CD, sintesis tumpukan protokol Internet (IP, TCP, UDP, DNS), serta analisis dinamika industri telekomunikasi yang diatur oleh konvergensi optik, runtuhnya paradigma kepercayaan, Segitiga Emas keberhasilan layanan, Hukum Moore, Efek Jaringan Metcalfe, dinamika Kurva-S, dan regulasi badan standarisasi global.

---

### **Ringkasan per Subbab**

- **Subbab 1.1 – 1.4 (Konsep Layanan & Komputasi):** Mendefinisikan jaringan sebagai himpunan peralatan dan fasilitas penyedia layanan transfer informasi yang diabstraksikan sebagai awan (*cloud*). Membedah pemisahan ortogonal antara layanan komunikasi dasar (*datagram, reliable byte stream, real-time voice*) dan aplikasi tingkat tinggi (Web, E-mail, SMS). Membandingkan model terpusat Klien-Server dengan model terdistribusi *Peer-to-Peer* (P2P) *transient overlay networks*.
- **Subbab 2.1 – 2.3 (Komponen Inti & Topologi Hierarki):** Mendekonstruksi sakelar (*switch*) ke dalam fungsi perutean (*routing*) dan penerusan (*forwarding*), serta peranan multiplexer dalam menggabungkan kanal ke saluran *trunk*. Memetakan hierarki topologi jaringan metropolitan (MAN) dan tulang punggung nasional (WAN), serta merangkum enam fungsi esensial sistem komunikasi.
- **Subbab 3.1 – 3.6 (Evolusi Tiga Pilar Historis):** Melacak jejak digital awal telegraf berbasis *message switching (store-and-forward)*. Menguraikan transduksi akustik-listrik analog Bell dan membuktikan secara formal mengapa topologi *full-mesh* memicu krisis kuadratik $C(N) = \frac{N(N-1)}{2}$ yang menyebabkan bencana kongesti kabel di New York 1888. Menjelaskan solusi *circuit switching* sentral telepon (CO) yang memangkas kabel menjadi $\mathcal{O}(N)$, evolusi dari operator manual ke sakelar otomatis elektromekanik Strowger 1888 dengan penomoran desimal hierarkis, serta struktur berjenjang Central Office, Tandem, dan Toll Switch.
- **Subbab 4.1 – 4.4 (Digitalisasi Transmisi Telepon):** Memformulasikan modulasi PCM melalui Teorema Pencuplikan Nyquist ($f_s \ge 2B = 8000\text{ Hz}$, $8\text{ bit/sampel} \implies 64\text{ kbps}$ kanal DS0). Menurunkan struktur frame T-1 Carrier ($193\text{ bit/frame} \times 8000 = 1.544\text{ Mbps}$). Menguraikan era sakelar digital dan telepon seluler digital, hingga ledakan transmisi optik DWDM ($160 \times \text{OC-192} = 1.6\text{ Tbps}$).
- **Subbab 5.1 – 5.5 (Evolusi Jaringan Komputer Awal):** Membedah arsitektur mainframe *time-sharing* dengan dumb terminal melalui modem PSTN. Menganalisis protokol *polling* terpusat pada saluran bersama *multidrop line* guna menghindari tabrakan data. Menguraikan inovasi *statistical multiplexer* berbasis antrean *store-and-forward*, pembingkaian frame dengan alamat terminal, proteksi galat berbasis polinomial CRC dan pensinyalan ACK/NAK, serta batas kerapuhan topologi pohon.
- **Subbab 6.1 – 6.4 (Revolusi ARPANET & Packet Switching):** Menjelaskan pembagian pesan menjadi paket-paket kecil mandiri berbatas MTU guna mengeliminasi latensi transmisi interaktif dan membuktikan secara analitis efek *pipeline parallelism* ($D_{\text{packet}} \ll D_{\text{message}}$). Menguraikan perutean adaptif terdistribusi *next-hop*, pemisahan tiga pilar kendali (Error Control hop-by-hop, Congestion Control switch-to-switch, Flow Control host-to-host), serta ekspansi node geografis dan peluncuran Telnet, FTP, dan E-mail.
- **Subbab 7.1 – 7.3 (LAN & Inovasi Ethernet):** Menguraikan interkoneksi workstation lokal kabel koaksial dan alamat MAC 48-bit global pada NIC. Membedah algoritma kendali akses media CSMA/CD (*Listen Before Talking, Listen While Talking, Jamming Signal, dan Binary Exponential Backoff*).
- **Subbab 8.1 – 8.7 (Arsitektur Internet & TCP/IP):** Membedah konsep *internetworking* menggunakan router/gateway berprinsip *best-effort*. Menganalisis pengalamatan IPv4 32-bit hierarkis (Net ID + Host ID) dan penyederhanaan tabel rute. Menguraikan hierarki pohon DNS. Membandingkan secara mendalam protokol lapisan transport TCP (*reliable byte stream, connection-oriented*) vs UDP (*unacknowledged datagram, lightweight*), integrasi soket ke OS, serta katalog lengkap sepuluh elemen arsitektur jaringan komputer.
- **Subbab 9.1 – 9.9 (Tren, Ekonomi, & Regulasi):** Menganalisis dikotomi *Packet Switching* di tepi (*edge*) vs *Optical Circuit Switching* di inti (*core*). Memaparkan ledakan multimedia digital, runtuhnya asumsi kepercayaan (*End of Trust*) dan kebutuhan firewall/kriptografi, utilisasi kapasitas idle pada jaringan P2P overlay, serta disiplin OAM & Billing. Membedah Segitiga Emas Keberhasilan Layanan (Teknologi, Pasar, Regulasi), Hukum Moore mikroprosesor, Efek Jaringan Hukum Metcalfe ($V \propto N^2$), dinamika Kurva-S difusi inovasi, serta lanskap deregulasi dan peran badan standarisasi dunia (IETF, ITU, IEEE 802).

---

### **Poin Kunci Matematis & Teoretis**

1. **Kompleksitas Topologi Full-Mesh vs Circuit Switching Central Office:**
   - Jumlah sambungan fisik pada topologi full-mesh tumbuh secara kuadratik:
     $$C_{\text{Mesh}}(N) = \frac{N(N - 1)}{2} = \mathcal{O}(N^2)$$
   - Sentral telepon (*Central Office*) mereduksi jumlah saluran lokal menjadi linier:
     $$C_{\text{CO}}(N) = N = \mathcal{O}(N)$$
2. **Kapasitas Kanal Suara Digital Nyquist-Shannon (PCM DS0):**
   - Frekuensi pencuplikan minimum untuk pita suara $B = 4000\text{ Hz}$:
     $$f_s = 2 B = 2 \times 4000 = 8000\text{ sampel/detik}$$
   - Laju data kanal PCM dengan resolusi kuantisasi $n = 8\text{ bit/sampel}$:
     $$R_{\text{PCM}} = 8000\text{ sampel/s} \times 8\text{ bit/sampel} = 64\text{ kbps} = 64 \times 10^3\text{ bps}$$
3. **Laju Data Sistem Multiplexing T-1 Carrier (TDM):**
   - Ukuran frame T-1 menggabungkan 24 kanal suara 8-bit dan 1 framing bit:
     $$\text{Ukuran Frame} = (24 \times 8) + 1 = 192 + 1 = 193\text{ bit}$$
   - Laju transmisi total pada laju 8000 frame per detik:
     $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/s} = 1.544 \times 10^6\text{ bps} = 1.544\text{ Mbps}$$
4. **Kapasitas Agregat Sistem Serat Optik DWDM:**
   - Satu gelombang OC-192 membawa $R_{\text{OC-192}} = 10\text{ Gbps}$.
   - Sistem DWDM dengan 160 panjang gelombang pada sehelai serat optik tunggal:
     $$R_{\text{DWDM}} = 160 \times 10\text{ Gbps} = 1.6\text{ Tbps} = 1.6 \times 10^{12}\text{ bps}$$
5. **Reduksi Latensi Pipelining Transmisi Packet Switching:**
   - Pesan berukuran $M\text{ bit}$ melalui $H\text{ hop}$ saluran berkapasitas $R\text{ bps}$:
     - *Message Switching:* $D_{\text{message}} = H \cdot \frac{M}{R}$
     - *Packet Switching ($P$ paket, ukuran $L = M/P$):*
       $$D_{\text{packet}} = (H + P - 1) \cdot \frac{L}{R} \ll D_{\text{message}}$$
6. **Hukum Moore pada Peningkatan Transistor:**
   - Pertumbuhan eksponensial komponen pemrosesan per chip:
     $$N_{\text{transistor}}(t) = N_0 \cdot 2^{\frac{t - t_0}{2}}$$
7. **Hukum Metcalfe pada Nilai Ekonomi Utilitas Jaringan:**
   - Nilai jaringan proporsional terhadap kuadrat jumlah node terhubung:
     $$V(N) = k \cdot N(N - 1) \approx k \cdot N^2$$
8. **Model Kurva-S Rogers untuk Penetrasi Layanan Baru:**
   - Fungsi pertumbuhan logistik adopsi pasar:
     $$P(t) = \frac{K}{1 + e^{-r(t - t_0)}}$$

---

### **Tabel Komparasi Komprehensif**

#### **Tabel 1: Komparasi Tiga Pilar Arsitektur Jaringan Historis**

| Dimensi Parameter | Jaringan Telegraf (1840-an) | Jaringan Telepon (1870-an) | Jaringan Komputer & Internet (1970-an) |
| :--- | :--- | :--- | :--- |
| **Sifat Sinyal Asal** | Digital diskret (Kode Morse/Baudot) | Analog kontinu (Gelombang suara $V(t)$) | Digital diskret (Bit biner sistem komputer) |
| **Paradigma Pensaklaran** | *Message Switching* (Simpan-dan-teruskan) | *Circuit Switching* (Sirkuit fisik kontinu) | *Packet Switching* (Paket independen berbatas MTU) |
| **Tipe Koneksi** | Nirkoneksi antar-pesan | Berorientasi koneksi (*Connection-oriented*) | Nirkoneksi di IP (*Datagram*), Koneksi di TCP |
| **Media Transmisi Awal** | Kawat tembaga tunggal dengan tanah | Sepasang kawat tembaga (*Twisted pair*) | Kabel koaksial, serat optik, radio, satelit |
| **Intervensi Node Perantara** | Operator manusia membaca dan meneruskan | Sakelar manual $\to$ Sakelar Strowger $\to$ Digital | Router komputer membaca header dan merutekan |
| **Skalabilitas Perutean** | Terbatas pada jaringan menara/kawat kota | Penomoran desimal hierarkis (Area-CO-Station) | Pengalamatan IP hierarkis 32-bit (Net ID + Host ID) |
| **Toleransi Galat** | Operator manusia mengoreksi kata | Telinga manusia menoleransi derau statis | Menuntut verifikasi matematis CRC dan ARQ |
| **Aplikasi Utama** | Telegram teks singkat | Percakapan audio dua arah real-time | Web, E-mail, Transfer Berkas, Multimedia, Cloud |

---

#### **Tabel 2: Komparasi Paradigma Pensaklaran (Switching Paradigms)**

| Kriteria Evaluasi | Message Switching | Circuit Switching | Packet Switching |
| :--- | :--- | :--- | :--- |
| **Pembentukan Jalur (*Setup*)** | Tidak ada | Wajib dilakukan (*Call Setup Phase*) | Tidak ada (pada mode Datagram IP) |
| **Jalur Fisik Selama Transmisi** | Berpindah hop-demi-hop | Terdedikasi eksklusif ujung-ke-ujung | Dinamis dan independen per paket |
| **Alokasi Bandwidth Saluran** | Dinamis berdasarkan ukuran pesan | Statis terpesan (terbuang jika *idle*) | Dinamis dan dibagi secara statistik (*Stat-Mux*) |
| **Ukuran Unit Transmisi** | Arbitrer (bisa sangat besar tanpa batas) | Aliran kontinu tak terbatas | Terbatas pada ukuran paket maksimum (*MTU*) |
| **Kebutuhan Memori di Node** | Raksasa (harus menampung pesan utuh) | Nol (sinyal listrik langsung dialirkan) | Ringan (hanya menampung buffer beberapa paket) |
| **Latensi Pesan Interaktif** | Sangat buruk (*Head-of-Line Blocking*) | Sangat rendah setelah koneksi terbangun | Rendah berkat transmisi paralel (*pipelining*) |
| **Ketahanan Kegagalan Node** | Rendah (pesan tertahan di node mati) | Panggilan putus seketika jika link putus | Tinggi (paket berikutnya memutar lewat rute lain) |

---

#### **Tabel 3: Komparasi Protokol Lapisan Transport Internet (TCP vs UDP)**

| Karakteristik Teknis | Transmission Control Protocol (TCP) | User Datagram Protocol (UDP) |
| :--- | :--- | :--- |
| **Model Layanan** | Aliran Byte Andal (*Reliable Byte Stream*) | Datagram Usaha Terbaik (*Best-Effort Datagram*) |
| **Orientasi Koneksi** | Berorientasi koneksi (*Three-Way Handshake*) | Nirkoneksi (*Connectionless*, langsung kirim) |
| **Ukuran Header Minimum** | $20\text{ byte}$ | $8\text{ byte}$ |
| **Jaminan Pengiriman Bit** | $100\%$ terjamin bebas galat dan tak hilang | Tidak ada jaminan (paket bisa hilang) |
| **Urutan Paket (*Ordering*)** | Terjamin urut sempurna (*Sequence Numbers*) | Tidak terjamin (paket bisa tiba acak) |
| **Mekanisme Umpan Balik** | Konfirmasi kumulatif (*ACK*) & batas waktu (RTO) | Tidak ada konfirmasi sama sekali |
| **Pengendalian Aliran (*Flow*)** | Ada (*Sliding Window Flow Control*) | Tidak ada |
| **Pengendalian Kongesti** | Ada (*Slow Start, Congestion Avoidance*) | Tidak ada (aplikasi memancarkan sekehendak hati) |
| **Overhead Komputasi & Jeda** | Tinggi (pengelolaan state dan buffer transmisi) | Sangat minimal, latensi pemrosesan mendekati nol |
| **Aplikasi Pengguna Utama** | HTTP/HTTPS (Web), SMTP (Email), FTP, SSH | DNS, VoIP (RTP), Streaming Live, DHCP, Game Online |

---

#### **Tabel 4: Komparasi Hierarki Transmisi Digital (Dari Telegraf Hingga Optik)**

| Teknologi Transmisi | Era Dekade | Media Transmisi | Laju Bit Nominal | Kanal Suara Ekivalen |
| :--- | :--- | :--- | :--- | :--- |
| **Telegraf Manual Morse** | 1850-an | Kawat tembaga tunggal | $\approx 1\text{--}5\text{ bps}$ | $0.0001\times$ |
| **Telegrafi Baudot** | 1870-an | Kawat tembaga ganda | $\approx 100\text{ bps}$ | $0.0015\times$ |
| **Modem Analog V.34 / V.90** | 1980-an–1990-an | Saluran suara telepon (PSTN) | $28.8\text{--}56\text{ kbps}$ | Menumpang 1 kanal |
| **PCM DS0 (Digital Voice)** | 1960-an | Kanal digital internal | $64\text{ kbps}$ | $1\text{ kanal suara}$ |
| **T-1 Carrier (Bell System)** | 1961 | Pasangan kawat tembaga terpilin | $1.544\text{ Mbps}$ | $24\text{ kanal suara}$ |
| **E-1 Carrier (Eropa/ITU)** | 1960-an | Pasangan kawat tembaga terpilin | $2.048\text{ Mbps}$ | $30\text{ kanal suara}$ |
| **Ethernet LAN Awal (10BASE5)** | 1980-an | Kabel koaksial tebal 50-ohm | $10\text{ Mbps}$ | Data paket komputer |
| **SONET OC-3 / SDH STM-1** | 1990-an | Serat optik tunggal | $155.52\text{ Mbps}$ | $2{,}016\text{ kanal suara}$ |
| **SONET OC-192 / STM-64** | Akhir 1990-an | Serat optik monomode | $10\text{ Gbps}$ | $129{,}024\text{ kanal suara}$ |
| **DWDM Optik (160 Panjang Gelombang)** | Era 2000-an | Sehelai serat optik kaca tunggal | $\mathbf{1.6\text{ Tbps}}$ | $\mathbf{25{,}000{,}000\text{ kanal suara}}$ |

---

### **Kesimpulan Bab**
Evolusi arsitektur jaringan komunikasi mengajarkan bahwa desain jaringan selalu merupakan hasil kompromi antara kapabilitas teknologi fisik, kebutuhan aplikasi masyarakat, dan batasan ekonomi. Transisi dari sirkuit fisik analog ke paket digital terdistribusi membuktikan bahwa arsitektur yang fleksibel, berbasis standar terbuka, dan mampu memisahkan logika aplikasi dari infrastruktur fisik (seperti protokol TCP/IP) akan selalu memenangkan persaingan evolusioner. Namun, seiring transmisi optik menembus batas terabit dan ancaman keamanan siber menjadi endemik, arsitektur masa depan terus bertransformasi menuju integrasi dinamis: pensaklaran paket di tepi untuk fleksibilitas mutlak, pensaklaran sirkuit optik di inti untuk kapasitas tanpa batas, serta penguatan benteng kriptografis di seluruh tingkatan lapisan protokol.

---

## **11. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep berikut merangkum sintesis holistik seluruh materi **Pertemuan 1**, menghubungkan landasan dasar layanan, komponen inti, evolusi tiga pilar sejarah, revolusi packet switching ARPANET, Ethernet, Internetworking TCP/IP, hingga pilar pendorong ekonomi dan regulasi telekomunikasi:

```mermaid
flowchart TD
    classDef header fill:#1e3a8a,stroke:#1e40af,stroke-width:2px,color:#ffffff,font-weight:bold
    classDef foundation fill:#eff6ff,stroke:#3b82f6,stroke-width:1.5px,color:#1e3a8a
    classDef history fill:#fef3c7,stroke:#f59e0b,stroke-width:1.5px,color:#92400e
    classDef arpanet fill:#ecfdf5,stroke:#10b981,stroke-width:1.5px,color:#065f46
    classDef internet fill:#f3e8ff,stroke:#a855f7,stroke-width:1.5px,color:#6b21a8
    classDef driver fill:#ffe4e6,stroke:#f43f5e,stroke-width:1.5px,color:#9f1239

    Root["<b>PENGANTAR LAYANAN & JARINGAN KOMUNIKASI</b><br/>(MK KDJK - IPB University)<br/>Leon-Garcia & Widjaja"]:::header

    %% Cabang 1: Konsep & Komponen Dasar
    Root --> C1["<b>1. Fondasi Layanan & Jaringan</b><br/>&bull; Abstraksi Cloud<br/>&bull; Equipment vs Facilities<br/>&bull; Services vs Applications<br/>&bull; Client-Server vs P2P Overlay"]:::foundation
    C1 --> C1_1["<b>Komponen Inti & Hierarki</b><br/>&bull; Switch: Routing & Forwarding<br/>&bull; Multiplexer: Aggregation to Trunk<br/>&bull; Hierarki: Metropolitan & Nasional<br/>&bull; 6 Fungsi Esensial Jaringan"]:::foundation

    %% Cabang 2: Evolusi Historis
    Root --> C2["<b>2. Tiga Pilar Arsitektur Historis</b><br/>&bull; Telegraf: Sinyal Digital Awal<br/>&bull; Telepon: Transduksi Suara Bell<br/>&bull; Jaringan Komputer Modern"]:::history

    C2 --> C2_Telegrap["<b>Pilar 1: Jaringan Telegraf</b><br/>&bull; Kode Biner Morse & Baudot<br/>&bull; Chappe Optical Semaphore<br/>&bull; Message Switching (Store-and-Forward)"]:::history

    C2 --> C2_Telepon["<b>Pilar 2: Jaringan Telepon</b><br/>&bull; Masalah N^2: C = N(N-1)/2<br/>&bull; Kongesti Tiang New York 1888<br/>&bull; Solusi Circuit Switching: O(N)<br/>&bull; Operator Manual Switchboard<br/>&bull; Sakelar Otomatis Rotary Strowger 1888<br/>&bull; Penomoran Desimal Hierarkis<br/>&bull; Hierarki: CO, Tandem, Toll"]:::history

    C2_Telepon --> C2_Digitalisasi["<b>Digitalisasi Telepon & Optik</b><br/>&bull; Teorema Nyquist: fs = 2B = 8000 Hz<br/>&bull; PCM DS0: 8-bit x 8000 = 64 kbps<br/>&bull; T-1 TDM: 193 bit/frame = 1.544 Mbps<br/>&bull; Digital Switching & Seluler 2G<br/>&bull; DWDM Optik: 160 x OC-192 = 1.6 Tbps"]:::history

    %% Cabang 3: Jaringan Komputer & ARPANET
    Root --> C3["<b>3. Jaringan Komputer & ARPANET</b><br/>&bull; Terminal Time-Sharing & Modem<br/>&bull; MAC Multidrop Line & Polling<br/>&bull; Statistical Multiplexing Frame<br/>&bull; Deteksi CRC & Sinyal ACK/NAK<br/>&bull; Keterbatasan Topologi Pohon"]:::arpanet

    C3 --> C3_Arpanet["<b>Revolusi Packet Switching</b><br/>&bull; Segmentasi Pesan ke Paket (MTU)<br/>&bull; Pipelining: D_packet << D_message<br/>&bull; Perutean Terdistribusi (Next-Hop)<br/>&bull; Tiga Pilar Pengendalian Protokol:<br/>  - Error: Hop-by-hop switch<br/>  - Congestion: Subnet switch-to-switch<br/>  - Flow: Host-to-host end-to-end<br/>&bull; Aplikasi: Telnet, FTP, Email"]:::arpanet

    %% Cabang 4: LAN & Internetworking TCP/IP
    Root --> C4["<b>4. LAN Ethernet & Internet TCP/IP</b><br/>&bull; Workstation 1980-an & Kabel Koaksial<br/>&bull; Ethernet CSMA/CD & MAC 48-bit<br/>&bull; Binary Exponential Backoff"]:::internet

    C4 --> C4_Internet["<b>Arsitektur Internet (TCP/IP)</b><br/>&bull; Router: Gateway Jaringan Heterogen<br/>&bull; Layanan IP: Best-Effort Datagram<br/>&bull; Alamat Hierarkis: Net ID + Host ID<br/>&bull; Notasi Dotted Decimal & DNS Tree<br/>&bull; Lapisan Transport Antar-Proses:<br/>  - TCP: Reliable Byte Stream, 3-Way Handshake<br/>  - UDP: Lightweight Datagram, Low Latency<br/>&bull; Integrasi Socket API ke Kernel OS"]:::internet

    %% Cabang 5: Tren, Ekonomi & Regulasi
    Root --> C5["<b>5. Tren, Ekonomi & Regulasi</b><br/>&bull; Konvergensi: Packet di Edge vs Optical Circuit di Core<br/>&bull; Runtuhnya Kepercayaan (End of Trust): Firewall & TLS<br/>&bull; P2P Transient Overlay: Utilisasi Idle Resource<br/>&bull; Sistem OAM & Billing"]:::driver

    C5 --> C5_Drivers["<b>Segitiga Emas Keberhasilan Layanan</b><br/>&bull; Pilar Teknologi: Hukum Moore N(t) = N0 * 2^(t/2)<br/>&bull; Pilar Pasar: Hukum Metcalfe V = k * N^2<br/>&bull; Model Pertumbuhan Kurva-S Rogers<br/>&bull; Pilar Regulasi: Deregulasi & Spektrum Radio<br/>&bull; Standarisasi Dunia: IETF, ITU, IEEE 802"]:::driver
```

> [!tip] Cara Membaca Peta Konsep
> 1. **Titik Pusat (Biru Tua):** Mewakili tema besar kuliah perdana mengenai integrasi layanan dan jaringan komunikasi.
> 2. **Cabang Fondasi (Biru Muda):** Pelajari terlebih dahulu pemisahan konseptual antara *Services* dan *Applications*, serta komponen *Switch* dan *Multiplexer*.
> 3. **Cabang Historis (Kuning/Emas):** Ikuti alur logis krisis topologi $N^2$ pada jaringan analog Bell yang memaksa penemuan *Circuit Switching*, sentral CO, sakelar Strowger, hingga digitalisasi PCM/TDM dan serat optik.
> 4. **Cabang ARPANET (Hijau Muda):** Pahami bagaimana masalah latensi pada interaksi komputer melahirkan konsep *Packet Switching*, perutean terdistribusi *next-hop*, dan 3 tingkat kendali.
> 5. **Cabang Internet (Ungu):** Cermati peran router dalam menyatukan jaringan heterogen serta komparasi penting protokol transport TCP vs UDP.
> 6. **Cabang Pendorong Industri (Merah Muda):** Hayati Segitiga Emas keberhasilan layanan, di mana Hukum Moore (teknologi), Hukum Metcalfe & Kurva-S (pasar), dan standar IETF/ITU/IEEE (regulasi) bersinergi membentuk dunia digital saat ini.

---

## **12. Tag & Link Terkait**

- **Internal Vault Links:**
  - [[Sesi UTS_Analgor]] — Analisis Kompleksitas Algoritme dan Notasi Asimtotik ($\mathcal{O}, \Omega, \Theta$)
  - [[K1-K7]] — Infrastruktur Teknologi Informasi dan Manajemen Basis Data Perusahaan
  - [[AI]] — Kecerdasan Buatan dan Sistem Komputasi Cerdas Terdistribusi
- **Topical Tags:**
  - `#komunikasi-data`
  - `#jaringan-komputer`
  - `#kdjk`
  - `#arsitektur-jaringan`
  - `#packet-switching`
  - `#circuit-switching`
  - `#tcp-ip`
  - `#ethernet`
  - `#arpanet`
  - `#teorema-nyquist`
  - `#hukum-moore`
  - `#hukum-metcalfe`
  - `#semester-5`
  - `#ipb-university`

---

# **📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan kedua ini mengupas secara mendalam paradigma **Aplikasi dan Arsitektur Berlapis (*Applications and Layered Architectures*)** berdasarkan silabus komprehensif Alberto Leon-Garcia dan Indra Widjaja. Pembahasan diawali dengan rasionalitas pemisahan fungsi komunikasi ke dalam tingkatan modular (*layering*), dekonstruksi komparatif antara **Model Referensi 7-Lapis OSI** dan **Tumpukan Protokol Internet TCP/IP**, serta formalisasi matematis mekanisme enkapsulasi, pembagian unit data (SDU/PDU), segmentasi, dan multiplexing. Selanjutnya, dibedah alur kolaborasi antar-lapisan secara nyata melalui studi kasus interkoneksi multi-jaringan (*internetworking*), pemetaan alamat tiga tingkat (Nama Host, IP 32-bit, dan MAC 48-bit), serta penelusuran forensik paket menggunakan penganalisis protokol Ethereal (Wireshark). Modul ini kemudian menguraikan implementasi pemrograman antarmuka **Soket Berkeley (*Berkeley Sockets API*)** dalam bahasa C untuk mode berorientasi aliran (TCP) dan datagram (UDP), sebelum membedah protokol aplikasi esensial (Telnet, FTP dengan model dua koneksinya, HTTP/1.0 dan HTTP/1.1 persisten beserta manajemen cookie/caching), dan ditutup dengan pembedahan perkakas diagnostik jaringan TCP/IP (Ping, Traceroute, Ipconfig, Netstat, dan Tcpdump).

---

## **📑 Daftar Isi**

- [[#1. Protokol, Layanan, dan Prinsip Berlapis (Protocols, Services, and Layering)]]
  - [[#1.1 Kompleksitas Komunikasi Mesin dan Rasionalitas Pemisahan Lapisan (Layering)]]
  - [[#1.2 Studi Kasus Aplikasi Penjelajahan Web (Web Browsing End-to-End Walkthrough)]]
  - [[#1.3 Definisi Formal Protokol Komunikasi]]
  - [[#1.4 Lapisan-Lapisan Inti: Aplikasi, Transport, dan Jaringan]]
  - [[#1.5 Interaksi Proses Klien-Server HTTP di Atas Lapisan Transport TCP]]
  - [[#1.6 Arsitektur Sistem Penamaan Domain (DNS): Basis Data Terdistribusi]]
  - [[#1.7 Karakteristik Protokol Transport UDP: Datagram Ringan Tanpa Garansi]]
  - [[#1.8 Sintesis Hubungan Berlapis (Hierarchical Layer Dependency)]]
- [[#2. Model Referensi 7-Lapis OSI (OSI Reference Model)]]
  - [[#2.1 Latar Belakang Historis OSI: Dari Arsitektur Monolitik Menuju Standar Terbuka ISO]]
  - [[#2.2 Taksonomi Lengkap Tujuh Lapisan OSI (The 7-Layer Hierarchy)]]
  - [[#2.3 Mekanisme Enkapsulasi: Header, Muatan Data (Payload), dan Trailer (FCS/CRC)]]
  - [[#2.4 Pandangan Terpadu OSI: Protokol Peer, Entitas Lapisan, dan PDU]]
  - [[#2.5 Titik Akses Layanan (SAP) dan Unit Data Layanan (SDU)]]
  - [[#2.6 Primitif Interaksi Antar-Lapisan: Request, Indication, Response, Confirm]]
  - [[#2.7 Layanan Berorientasi Koneksi vs Nirkoneksi]]
  - [[#2.8 Segmentasi dan Rekonstruksi (Segmentation & Reassembly)]]
  - [[#2.9 Multiplexing dan Demultiplexing Antar-Lapisan Berbasis Tag Identifikasi]]
- [[#3. Arsitektur TCP/IP dan Kolaborasi Antar-Lapisan (TCP/IP Architecture & Layer Collaboration)]]
  - [[#3.1 Filosofi Perancangan Internetworking: Arsitektur Jaringan dari Jaringan]]
  - [[#3.2 Pendekatan Protokol IP: Hop-by-Hop Packet Forwarding Melintasi Router]]
  - [[#3.3 Arsitektur Jam Pasir Tumpukan Protokol TCP/IP (The Hourglass Architecture)]]
  - [[#3.4 Skema Pengalamatan Tiga Tingkat: Nama Domain, IP Logis, dan MAC Fisik]]
  - [[#3.5 Topologi Studi Kasus Lengkap Internetwork Multi-LAN]]
  - [[#3.6 Penelusuran Paket 1: Pengiriman Intra-LAN (Workstation ke Server)]]
  - [[#3.7 Penelusuran Paket 2: Perutean Antar-LAN (Server ke PC Melintasi Router dan PPP)]]
  - [[#3.8 Bagaimana Lapisan-Lapisan Bekerja Bersama (How Layers Work Together)]]
  - [[#3.9 Analisis Forensik Paket Menggunakan Penganalisis Jaringan Ethereal (Wireshark)]]
- [[#4. Antarmuka Pemrograman Aplikasi Soket Berkeley (Berkeley Sockets API)]]
  - [[#4.1 Konsep Abstraksi Soket: Titik Ujung Komunikasi Jaringan]]
  - [[#4.2 Dikotomi Ruang Pengguna (User Space) vs Ruang Kernel (Kernel Space)]]
  - [[#4.3 Alur Pemanggilan Fungsi Soket Berorientasi Aliran (Mode TCP Stream)]]
  - [[#4.4 Dekonstruksi Kode Program C: TCP Echo Client & Server]]
  - [[#4.5 Alur Pemanggilan Fungsi Soket Nirkoneksi (Mode UDP Datagram)]]
  - [[#4.6 Dekonstruksi Kode Program C: UDP Echo Client & Server dan Pengukuran RTT]]
- [[#5. Protokol Lapisan Aplikasi dan Utilitas Diagnostik IP (Application Protocols & IP Utilities)]]
  - [[#5.1 Protokol Telnet (RFC 854) dan Terminal Maya Jaringan (Network Virtual Terminal / NVT)]]
  - [[#5.2 Protokol Transfer Berkas (FTP - RFC 959): Arsitektur Dua Koneksi TCP]]
  - [[#5.3 Protokol Transfer Hiperteks (HTTP - RFC 1945 & RFC 2616)]]
  - [[#5.4 Utilitas Diagnostik Jaringan TCP/IP: Ping, Traceroute, Ipconfig, Netstat, dan Tcpdump]]
- [[#6. Rangkuman Bab]]
  - [[#Tujuan & Ruang Lingkup]]
  - [[#Ringkasan per Subbab]]
  - [[#Poin Kunci]]
  - [[#Tabel Perbandingan]]
  - [[#Kesimpulan Bab]]
- [[#7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]
- [[#8. Tag & Link Terkait]]

---

## **1. Protokol, Layanan, dan Prinsip Berlapis (Protocols, Services, and Layering)**

### **1.1 Kompleksitas Komunikasi Mesin dan Rasionalitas Pemisahan Lapisan (Layering)**

Proses pertukaran data antara dua atau lebih komputer yang terhubung melintasi satu atau banyak jaringan fisik merupakan proses rekayasa yang teramat rumit (*highly complex*). Sistem harus menangani berbagai masalah teknis secara simultan: konversi sinyal fisik elektrik/optik, pendeteksian kerusakan bit akibat derau (*noise*), pengaturan hak akses media bersama, perutean paket melintasi rute acak yang dinamis, pencegahan luapan penyangga (*buffer overflow*), hingga pengenalan format karakter dan representasi data aplikasi.

Jika seluruh fungsi komunikasi tersebut diimplementasikan ke dalam satu program tunggal yang monolitik (*monolithic architecture*), perangkat lunak jaringan akan menjadi:
- **Sangat Mahal & Sulit Dirancang:** Setiap perubahan kecil pada media fisik (misal berpindah dari kabel tembaga ke Wi-Fi) akan menuntut perombakan total kode aplikasi tingkat tinggi.
- **Kaku & Sulit Diuji (*Inflexible & Hard to Test*):** Debugging kesalahan menjadi mimpi buruk rekayasa karena antarmuka fungsi saling bertumpukan tanpa batas yang jelas.
- **Cepat Usang (*Quickly Obsolete*):** Tidak mampu beradaptasi dengan perkembangan teknologi baru yang muncul secara bertahap.

Untuk mengatasi dilema ini, diadopsi prinsip **Pemisahan Lapisan (*Layering*)**:

> [!info] Prinsip Pemisahan Lapisan (Layering Principle)
> *Layering* mempartisi keseluruhan proses komunikasi yang kompleks menjadi beberapa kelompok fungsi modular yang lebih kecil, terdefinisi secara presisi, dan mudah dikelola (*manageable groups*). 
> 
> Setiap lapisan mematuhi dua aturan relasional fundamental:
> 1. **Penyedia Layanan (*Service Provider*):** Setiap lapisan ke-$n$ menyediakan suatu **layanan (*service*)** tertentu kepada lapisan di atasnya (lapisan ke-$(n+1)$).
> 2. **Pengguna Protokol (*Protocol Operator*):** Setiap lapisan ke-$n$ mengeksekusi sekumpulan aturan dan format pertukaran pesan yang disebut **protokol (*protocol*)** untuk berinteraksi dengan lapisan yang setara (*peer layer*) pada mesin lawan.

---

### **1.2 Studi Kasus Aplikasi Penjelajahan Web (Web Browsing End-to-End Walkthrough)**

Untuk memahami secara konkret bagaimana lapisan, layanan, dan protokol saling berkolaborasi, mari bedah peristiwa berantai (*chain of events*) yang dipicu melintasi Internet saat seorang pengguna mengeklik tautan URL:

$$\mathtt{http://www.nytimes.com/}$$

Di balik antarmuka peramban (*web browser*), sistem mengeksekusi tiga fase orkestrasi protokol berlapis yang sangat teratur:

#### **Fase 1: Resolusi Alamat Melalui Domain Name System (DNS)**

URL $\mathtt{http://www.nytimes.com/}$ memuat nama mesin komputer tujuan ($\mathtt{www.nytimes.com}$), namun router di jaringan Internet tidak dapat merutekan paket berbasis nama teks alfabetis; router membutuhkan **Alamat IP numerik 32-bit**.

![[kdjk-ch2-dns-query-resolution-01.png]]

> [!abstract] Dekonstruksi Interaksi: Kueri dan Resolusi Alamat DNS
> Ilustrasi di atas memperlihatkan langkah awal sebelum komunikasi data dapat dimulai:
> 1. Perangkat lunak browser secara transparan memanggil subsistem resolver sistem operasi untuk mengaktifkan protokol **Domain Name System (DNS)**.
> 2. Klien memancarkan pesan pertanyaan (*DNS Query*): *"Berapakah Alamat IP dari $\mathtt{www.nytimes.com}$?"* melintasi awan Internet menuju Server DNS.
> 3. Server DNS menelusuri basis data terdistribusinya dan mengirimkan balasan (*DNS Response*) yang memuat alamat IP target:
>    $$\mathtt{www.nytimes.com} \longrightarrow \mathbf{64.15.247.200}$$
> 4. Kueri DNS ini ditransmisikan menggunakan layanan datagram tanpa koneksi ringan pada protokol transport **UDP melalui Port Terkenal 53 (*Well-Known Port 53*)**.

---

#### **Fase 2: Pembentukan Koneksi Transport TCP (Three-Way Handshake)**

Aplikasi penjelajahan web menuntut transfer teks HTML, skrip, dan citra tanpa cacat. Protokol aplikasi HTTP tidak dapat mentoleransi kehilangan satu byte pun, sehingga HTTP mensyaratkan **Layanan Aliran Byte Andal (*Reliable Byte Stream Service*)** dari protokol **Transmission Control Protocol (TCP)**.

![[kdjk-ch2-tcp-connection-setup-02.png]]

> [!abstract] Dekonstruksi Protokol: Pembentukan Asosiasi Koneksi TCP End-to-End
> Diagram di atas memodelkan fase pembentukan sirkuit logis (*association setup*):
> 1. **Server HTTP:** Berada dalam status siaga pasif (*passive open*), mendengarkan permintaan masuk pada **Port Terkenal 80 (*Well-Known Port 80*)**.
> 2. **Klien HTTP:** Mengalokasikan sebuah **Nomor Port Efemeral (*Ephemeral Port Number*)** dinamis berjangka pendek dari sistem operasinya, misalnya **Port 1127**.
> 3. **Jabat Tangan Tiga Arah (*Three-Way Handshake*):**
>    - Klien mengirimkan segmen kendali `TCP Connection Request` (`SYN`) dari soket $\mathtt{128.100.11.13:1127}$ ke soket $\mathtt{64.15.247.200:80}$.
>    - Server merespons dengan segmen konfirmasi dan permintaan balik `ACK, TCP Connection Request` (`SYN-ACK`).
>    - Klien membalas dengan segmen konfirmasi akhir `ACK`.
> 4. Asosiasi koneksi dua arah (*full-duplex*) kini resmi ditegakkan dengan identitas unik 4-tupel:
>    
>    $$\text{Conn}_{\text{ID}} = (\text{IP}_{\text{klien}}: 128.100.11.13,\ \text{Port}_{\text{klien}}: 1127,\ \text{IP}_{\text{server}}: 64.15.247.200,\ \text{Port}_{\text{server}}: 80)$$

---

#### **Fase 3: Pertukaran Pesan Aplikasi HTTP (Request GET & Response 200 OK)**

Setelah saluran TCP siap, protokol lapisan aplikasi **HyperText Transfer Protocol (HTTP)** mulai mentransfer muatan dokumen sesungguhnya.

![[kdjk-ch2-http-request-response-03.png]]

> [!abstract] Dekonstruksi Alur: Pertukaran Pesan HTTP Melintasi Saluran TCP Andal
> Gambar di atas memperlihatkan transaksi tingkat aplikasi:
> 1. **Permintaan Klien (*Client Request*):** Klien memancarkan pesan teks ASCII:
>    $$\mathtt{GET\ /\ HTTP/1.1\backslash r\backslash nHost:\ www.nytimes.com\backslash r\backslash n\dots}$$
> 2. **Pemrosesan Server:** Server HTTP membaca dokumen berkas `index.html` dari media simpannya.
> 3. **Tanggapan Server (*Server Response*):** Server membalas dengan kode status sukses dan berkas konten:
>    $$\mathtt{HTTP/1.1\ 200\ OK\backslash r\backslash nContent\text{-}Type:\ text/html\backslash r\backslash n\dots\ [Data\ Dokumen\ HTML]}$$
> 4. **Rendering Browser:** Peramban web klien menerima muatan dokumen, mem-parsing tag HTML, dan me-render visual halaman surat kabar New York Times di layar monitor pengguna.

---

### **1.3 Definisi Formal Protokol Komunikasi**

Dari studi kasus di atas, kita dapat merumuskan definisi formal dari protokol:

> [!info] Definisi Formal Protokol Komunikasi (Communication Protocol)
> **Protokol** adalah himpunan aturan dan konvensi baku yang mengatur bagaimana dua atau lebih entitas komputasi yang berkomunikasi saling berinteraksi.
> 
> Protokol menetapkan tiga dimensi spesifikasi keteknikan:
> 1. **Sintaksis (*Syntax*):** Format dan struktur pesan yang diizinkan untuk dikirim dan diterima (misalnya penempatan field header, panjang bit, kode operasi).
> 2. **Semantik (*Semantics*):** Makna interpretatif dari setiap field informasi, serta tindakan (*actions*) yang wajib dieksekusi oleh mesin penerima saat suatu peristiwa terjadi (misalnya menerima pesan tertentu atau mendeteksi kedaluwarsa pewaktu/*timer expiry*).
> 3. **Pewaktuan (*Timing*):** Urutan sekuensial pertukaran pesan dan penyesuaian laju transmisi data.
> 
> **Tujuan Hakiki Protokol:** Tujuan tunggal keberadaan suatu protokol pada lapisan ke-$n$ adalah untuk **menyediakan layanan (*service*) yang andal dan terdefinisi kepada lapisan ke-$(n+1)$ di atasnya**.

---

### **1.4 Lapisan-Lapisan Inti: Aplikasi, Transport, dan Jaringan**

Tumpukan arsitektur komunikasi Internet secara garis besar membagi fungsi perangkat lunak ke dalam tiga tingkatan inti:

```
+--------------------------------------------------------------------------+
| Lapisan Aplikasi (Application Layer): Layanan bagi program aplikasi      |
| -> Contoh: HTTP (Web), DNS (Resolusi Nama), SMTP (Surel), FTP (Berkas)   |
+--------------------------------------------------------------------------+
                                    |
                                    v (Memanggil Layanan Transport)
+--------------------------------------------------------------------------+
| Lapisan Transport (Transport Layer): Komunikasi proses-ke-proses ujung   |
| -> Contoh: TCP (Aliran byte andal), UDP (Datagram usaha terbaik)         |
+--------------------------------------------------------------------------+
                                    |
                                    v (Memanggil Layanan Jaringan)
+--------------------------------------------------------------------------+
| Lapisan Jaringan (Network Layer): Komunikasi simpul-ke-simpul (host-host)|
| -> Contoh: Internet Protocol (IP - Pengalamatan global & perutean)       |
+--------------------------------------------------------------------------+
```

1. **Lapisan Aplikasi (*Application Layer*):** Menjalankan protokol-protokol tingkat tinggi yang melayani kebutuhan langsung pengguna dan proses aplikasi bisnis (HTTP, DNS, SMTP, Telnet).
2. **Lapisan Transport (*Transport Layer*):** Menyediakan fasilitas komunikasi ujung-ke-ujung (*end-to-end*) antar-proses aplikasi spesifik yang sedang berjalan pada dua komputer berbeda melintasi jaringan. Protokol transport membedakan proses menggunakan **nomor port**.
3. **Lapisan Jaringan (*Network Layer*):** Menyediakan fasilitas pengiriman paket data dari simpul komputer asal ke simpul komputer tujuan (*node-to-node / host-to-host*) melintasi jaringan fisik yang heterogen melalui perutean berbasis **Alamat IP**.

---

### **1.5 Interaksi Proses Klien-Server HTTP di Atas Lapisan Transport TCP**

Secara konseptual, aplikasi peramban web menganggap bahwa klien HTTP dan server HTTP berbicara secara langsung satu sama lain (*virtual peer communication*). Namun secara fisik, pesan HTTP harus diturunkan ke lapisan transport TCP di bawahnya.

![[kdjk-ch2-http-client-server-process-04.png]]
![[kdjk-ch2-http-over-tcp-services-05.png]]

> [!abstract] Dekonstruksi Abstraksi: Aliran Byte TCP Sebagai Pipa Transparan HTTP
> Diagram di atas mendemonstrasikan hubungan ketergantungan antar-lapisan:
> 1. **Proses Tingkat Aplikasi:** Klien HTTP menghasilkan string teks permintaan `GET`. Klien menganggap pesan tersebut melompat secara instan melintasi garis horizontal putus-putus ke Server HTTP.
> 2. **Realisasi Lapisan Transport:** Kenyataannya, pesan `GET` diserahkan ke subsistem **TCP lokal melalui Port 1127**.
> 3. **Segmentasi dan Pengiriman Aliran Byte (*Byte Stream Pipeline*):**
>    - TCP membungkus data `GET` ke dalam segmen dengan header TCP yang memuat penanda port asal `1127` dan port tujuan `80`.
>    - TCP menjamin byte-byte pesan disalurkan melintasi jaringan Internet secara terurut dan bebas galat.
> 4. **Penyerahan ke Aplikasi Server:** Di sisi penerima, modul TCP mengekstrak data dari segmen, merekonstruksi aliran byte asli, dan menyerahkannya ke proses Server HTTP yang mendengarkan di **Port 80**. Server memproses permintaan, menghasilkan pesan tanggapan `Response`, dan mengalirkannya kembali melalui pipa TCP sebaliknya.

---

### **1.6 Arsitektur Sistem Penamaan Domain (DNS): Basis Data Terdistribusi**

DNS bukan sekadar protokol kueri biasa, melainkan **arsitektur basis data terdistribusi berskala global (*hierarchical distributed database*)** yang menjamin ketersediaan informasi miliaran host di Internet tanpa titik kegagalan tunggal.

![[kdjk-ch2-dns-hierarchical-resolution-06.png]]

> [!abstract] Dekonstruksi Alur Resolusi DNS: Interaksi Server Lokal, Root, dan Authoritative
> Gambar di atas memetakan enam langkah sekuensial resolusi nama rekursif/iteratif saat pengguna meminta domain baru:
> 1. **Langkah 1 (Klien ke Server Nama Lokal):** Komputer pengguna mengirimkan kueri DNS ke **Server Nama Lokal (*Local Name Server*)** yang dikelola oleh penyedia jasa internet (ISP) atau departemen universitasnya. Server lokal bertugas menyelesaikan nama-nama yang sering diakses melalui mekanisme *caching*.
> 2. **Langkah 2 (Kontak ke Server Akar):** Jika nama tidak ditemukan di cache lokal, Server Nama Lokal menghubungi salah satu dari **13 Server Nama Akar Dunia (*13 Global Root Name Servers*)**.
> 3. **Langkah 3 & 4 (Rujukan ke Server TLD / Otoritatif):** Server Akar membaca akhiran domain (`.com`) dan mengembalikan rujukan alamat IP dari **Server Nama Otoritatif (*Authoritative Name Server*)** yang mengelola zona domain tersebut.
> 4. **Langkah 5 (Kueri ke Server Otoritatif):** Server Nama Lokal mengontak Server Otoritatif yang memegang catatan resmi (*DNS Record*) dari $\mathtt{nytimes.com}$. Setiap mesin di Internet wajib mendaftarkan alamatnya pada minimal dua server otoritatif untuk redundansi.
> 5. **Langkah 6 (Jawaban Final ke Klien):** Server Otoritatif membalas dengan alamat IP numerik asli ($\mathbf{64.15.247.200}$), yang kemudian disimpan di cache server lokal dan diserahkan ke komputer pengguna.

---

### **1.7 Karakteristik Protokol Transport UDP: Datagram Ringan Tanpa Garansi**

Jika HTTP membutuhkan keandalan mutlak dari TCP, mengapa DNS memilih beroperasi di atas **User Datagram Protocol (UDP)**?

Karakteristik teknis UDP dirancang untuk kebutuhan yang sangat spesifik:
- **Nirkoneksi (*Connectionless*):** Tidak ada fase jabat tangan pembentukan koneksi awal. Kueri DNS dapat segera dipancarkan ke jaringan tanpa penundaan waktu tunda jabat tangan (*zero RTT setup delay*).
- **Format Ringan (*Minimal Overhead*):** Header UDP hanya berukuran $8\text{ byte}$ (dibandingkan header TCP yang berukuran minimal $20\text{ byte}$).
- **Transmisi Datagram Tunggal Mandiri (*Self-Contained Datagrams*):** Setiap kueri DNS dan balasannya umumnya berukuran sangat kecil (di bawah 512 byte) dan muat di dalam satu datagram tunggal. Jika paket hilang akibat derau saluran, aplikasi DNS cukup mengirim ulang kueri secara mandiri setelah batas waktu habis.

---

### **1.8 Sintesis Hubungan Berlapis (Hierarchical Layer Dependency)**

Pola interaksi antara lapisan, protokol, dan layanan dalam arsitektur komunikasi dapat dirangkum ke dalam hukum dependensi berjenjang:

```
[Aplikasi Klien]                [Aplikasi Server]
  HTTP / DNS                      HTTP / DNS
      |                               |
      v (Memanfaatkan Layanan)        v
[Protokol Transport]            [Protokol Transport]
  TCP (Stream) / UDP (Datagram)   TCP / UDP
      |                               |
      v (Memanfaatkan Layanan)        v
[Lapisan Jaringan]              [Lapisan Jaringan]
  Internet Protocol (IP)          Internet Protocol (IP)
```

- **Setiap lapisan dibangun di atas fondasi layanan lapisan di bawahnya:**
  - Protokol aplikasi **HTTP** dibangun di atas layanan aliran byte andal **TCP**.
  - Protokol aplikasi **DNS** dibangun di atas layanan datagram ringan **UDP**.
  - Baik protokol transport **TCP maupun UDP** dibangun di atas layanan pengiriman paket tanpa koneksi usaha terbaik dari **Internet Protocol (IP)**.

## **2. Model Referensi 7-Lapis OSI (OSI Reference Model)**

### **2.1 Latar Belakang Historis OSI: Dari Arsitektur Monolitik Menuju Standar Terbuka ISO**

Pada dekade 1970-an, industri komputer mengalami pertumbuhan yang pesat namun terfragmentasi parah. Setiap vendor komputer raksasa merancang arsitektur jaringan berlapis miliknya sendiri yang bersifat tertutup dan proprietari (*proprietary layered architectures*):
- IBM mengembangkan **Systems Network Architecture (SNA)**.
- Digital Equipment Corporation (DEC) mengembangkan **DECnet**.
- Xerox mengembangkan **Xerox Network Systems (XNS)**.

**Krisis Interkonektivitas:** Komputer buatan IBM sama sekali tidak dapat saling bertukar data dengan komputer buatan DEC atau Xerox. Korporasi pengguna terkunci pada satu vendor (*vendor lock-in*), dan biaya integrasi jaringan melonjak tak terkendali.

Merespons krisis fragmentasi global ini, Organisasi Internasional untuk Standarisasi (**ISO - International Organization for Standardization**) meluncurkan inisiatif internasional untuk merancang kerangka kerja terbuka multi-vendor yang disebut **Interkoneksi Sistem Terbuka (*Open Systems Interconnection* / OSI)**. Hasil perumusannya adalah **Model Referensi 7-Lapis OSI (*7-Layer OSI Reference Model*)**.

> [!important] Relevansi Epistemologis Model OSI di Era Modern
> Meskipun implementasi protokol tumpukan OSI secara komersial akhirnya dikalahkan (*preempted*) oleh penyebaran protokol TCP/IP yang lebih praktis dan telah terintegrasi ke kernel UNIX BSD, **Model Referensi OSI tetap menjadi kerangka konseptual paling universal dalam ilmu komputer**. Terminologi baku OSI—seperti SAP, SDU, PDU, enkapsulasi, peer protocol, serta pembagian hierarki 7 lapisan—menjadi bahasa formal yang digunakan oleh akademisi dan rekayasawan di seluruh dunia dalam mendesain dan menganalisis setiap protokol jaringan baru hingga hari ini.

---

### **2.2 Taksonomi Lengkap Tujuh Lapisan OSI (The 7-Layer Hierarchy)**

Model OSI membagi arsitektur komunikasi menjadi **tujuh lapisan abstrak** (sering dihafal dengan jembatan keledai bahasa Inggris: *"**P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way"* untuk urutan lapisan 1 hingga 7):

![[kdjk-ch2-osi-7-layer-reference-model-07.png]]

> [!abstract] Dekonstruksi Arsitektur: Tujuh Lapisan OSI, Protokol End-to-End, dan Node Perantara
> Diagram di atas membedakan secara tegas batas keterlibatan sistem dalam komunikasi jaringan:
> 1. **Protokol Ujung-ke-Ujung (*End-to-End Protocols* - Lapisan 4 hingga 7):**
>    - Lapisan Transport, Session, Presentation, dan Application hanya berjalan pada **Sistem Ujung Komunikasi (*Communicating End Systems / Hosts*)**.
>    - Simpul perantara di dalam inti jaringan (*intermediate router / switches*) sama sekali tidak mengeksekusi lapisan 4 ke atas; router bersikap transparan terhadap isi muatan lapisan-lapisan ini.
> 2. **Protokol Lompatan Simpul (*Hop-by-Hop Node Protocols* - Lapisan 1 hingga 3):**
>    - Lapisan Fisik, Lapisan Tautan Data, dan Lapisan Jaringan wajib dieksekusi di **setiap simpul jaringan (*One or More Network Nodes / Routers*)** di sepanjang jalur perambatan paket guna menangani penerusan fisik dan perutean.

Berikut adalah dekonstruksi fungsi terperinci dari ketujuh lapisan OSI:

#### **1. Lapisan Fisik (Physical Layer - Lapisan 1)**
Bertanggung jawab atas transmisi bit-bit mentah (*raw bits: 0 and 1*) melintasi media transmisi fisik.
- **Spesifikasi Mekanikal:** Dimensi fisik konektor kabel, jumlah pin soket (misal konektor RJ-45, jack DB-9).
- **Spesifikasi Elektrikal & Optik:** Tegangan voltase sinyal biner ($+5\text{V}$ atau $0\text{V}$), modulasi frekuensi gelombang mikro, panjang gelombang cahaya laser nanometer, durasi waktu per bit (*bit time*).
- **Spesifikasi Prosedural & Fungsional:** Prosedur aktivasi, pemeliharaan impedansi, dan pemutusan sambungan sirkuit fisik (kabel tembaga UTP, serat optik monomode, radio seluler).

---

#### **2. Lapisan Tautan Data (Data Link Layer - Lapisan 2)**
Mengubah fasilitas transmisi fisik mentah yang rentan derau menjadi sambungan data yang andal antar-dua simpul yang terhubung langsung (*direct connection*).

![[kdjk-ch2-datalink-layer-framing-08.png]]

> [!abstract] Dekonstruksi Fungsi Lapisan Tautan Data: Pembingkaian dan Kendali Tautan
> Skema di atas menunjukkan bagaimana lapisan tautan data mengemas aliran bit:
> - **Pembingkaian (*Framing*):** Mengelompokkan aliran bit fisik kontinu menjadi blok-blok diskret berbatas yang disebut **Bingkai (*Frames*)**.
> - **Pendeteksian & Koreksi Galat (*Error Detection & ARQ*):** Menghitung nilai bit paritas matematis (CRC). Jika frame rusak saat merambat di kabel, lapisan tautan data meminta pengiriman ulang (*retransmission*).
> - **Pengendalian Akses Media (*Medium Access Control* / MAC):** Mengatur stasiun mana yang berhak menggunakan media jika saluran fisik digunakan bersama (*broadcast medium / LAN*).
> - **Pengendalian Aliran Lokal (*Hop-by-Hop Flow Control*):** Mencegah pengirim membanjiri buffer penerima langsung.

---

#### **3. Lapisan Jaringan (Network Layer - Lapisan 3)**
Bertanggung jawab atas pengiriman satuan data yang disebut **Paket (*Packets*)** melintasi berbagai saluran dan melintasi jaringan-jaringan fisik yang berbeda (*internetworking*).

![[kdjk-ch2-internetworking-mesh-gateways-09.png]]

> [!abstract] Dekonstruksi Skema: Lapisan Jaringan dan Perutean Melintasi Jaringan Heterogen
> Ilustrasi di atas memperlihatkan jaringan mesh multi-jaringan:
> - **Pengalamatan Skalabel (*Scalable Addressing*):** Menetapkan skema alamat logis unik global (Alamat IP) yang dapat diskalakan hingga miliaran mesin.
> - **Perutean Terdistribusi (*Distributed Routing*):** Simpul router secara terkoordinasi mengeksekusi algoritma graf untuk menentukan lintasan rute optimal melintasi Internet.
> - **Penerusan Simpul (*Forwarding*):** Memindahkan paket dari antarmuka masukan ke antarmuka keluaran yang tepat di dalam router.
> - **Pengendalian Kongesti (*Congestion Control*):** Mengelola lonjakan lalu lintas data agar buffer antrean router tidak kolaps.
> - **Internetworking:** Menghubungkan jaringan yang berlainan teknologi fisik (misal menjembatani Ethernet LAN kabel dengan jaringan ATM atau seluler).

---

#### **4. Lapisan Transport (Transport Layer - Lapisan 4)**
Menyediakan fasilitas transfer data ujung-ke-ujung (*end-to-end*) antar-proses aplikasi spesifik yang berjalan pada dua mesin berbeda di jaringan.

![[kdjk-ch2-transport-layer-end-to-end-10.png]]

> [!abstract] Dekonstruksi Logika: Batas Komunikasi End-to-End Lapisan Transport
> Diagram di atas mendemonstrasikan bahwa lapisan transport membentuk koneksi virtual langsung antara host pengirim dan host penerima, melompati seluruh simpul router perantara:
> - **Multiplexing Berbasis Port (*Port Multiplexing*):** Memungkinkan puluhan aplikasi berbeda pada satu komputer berbagi satu antarmuka jaringan fisik yang sama tanpa saling mengganggu.
> - **Model Layanan Ganda:** Menyediakan pilihan antara transfer aliran byte terurut andal (*segments* via TCP) atau transfer blok tunggal mandiri tanpa koneksi (*datagrams* via UDP).
> - **Segmentasi dan Rekonstruksi:** Memotong pesan aplikasi yang panjang menjadi ukuran segmen transport yang sesuai dan menyatukannya kembali di ujung penerima.

---

#### **5. Lapisan Sesi (Session Layer - Lapisan 5) & 6. Lapisan Presentasi (Presentation Layer - Lapisan 6)**
Dalam konsep awal OSI:
- **Lapisan Sesi (*Session Layer*):** Mengelola dialog antar-aplikasi (*session dialog management*), sinkronisasi arah komunikasi (dupleks penuh vs separuh dupleks), serta penetapan titik pemeriksaan (*checkpoints*) untuk pemulihan kegagalan transfer data besar.
- **Lapisan Presentasi (*Presentation Layer*):** Menangani representasi data bebas-mesin (*machine-independent data syntax*), konversi format teks (ASCII ke EBCDIC), kompresi data, dan enkripsi kriptografis.

![[kdjk-ch2-osi-presentation-session-collapse-11.png]]

> [!abstract] Evolusi Arsitektur: Penyerapan Lapisan Sesi dan Presentasi ke Lapisan Aplikasi
> Diagram di atas memperlihatkan fenomena penyederhanaan arsitektur di dunia nyata:
> - Dalam tumpukan protokol Internet (TCP/IP), fungsi Lapisan Sesi dan Presentasi terbukti terlalu spesifik dan jarang diimplementasikan sebagai lapisan generik terpisah dalam kernel sistem operasi.
> - **Konvergensi Modern:** Fungsi sesi dan presentasi **diserap dan disatukan secara langsung ke dalam Lapisan Aplikasi (*Incorporated into Application Layer*)**. Contohnya, format enkripsi TLS/HTTPS dan negosiasi sesi MIME dikelola langsung oleh peramban web dan pustaka aplikasi, bukan oleh lapisan sistem operasi tersendiri.

---

#### **7. Lapisan Aplikasi (Application Layer - Lapisan 7)**
Lapisan puncak yang berinteraksi langsung dengan pengguna dan program aplikasi perangkat lunak. Lapisan ini memuat protokol-protokol layanan Internet yang populer: HTTP untuk penjelajahan web, DNS untuk resolusi nama, SMTP untuk surat elektronik, dan FTP untuk pertukaran berkas.

---

### **2.3 Mekanisme Enkapsulasi: Header, Muatan Data (Payload), dan Trailer (FCS/CRC)**

Setiap kali data bergerak turun melintasi tumpukan lapisan, data tersebut mengalami proses **Enkapsulasi (*Encapsulation*)**:

![[kdjk-ch2-headers-trailers-encapsulation-12.png]]

> [!abstract] Dekonstruksi Alur: Penambahan Header dan Trailer Melintasi Tumpukan Protokol
> Ilustrasi di atas memvisualisasikan bagaimana data aplikasi dibungkus secara berjenjang dari atas ke bawah:
> 
> 1. **Lapisan Aplikasi:** Menghasilkan data mentah aplikasi (**APP DATA**). Lapisan aplikasi menambahkan kepala aplikasi (**AH - Application Header**) $\implies$ `[AH | APP DATA]`.
> 2. **Lapisan Transport:** Menerima blok data di atas, memperlakukannya sebagai muatan data pasif (*payload*), lalu menambahkan kepala transport (**TH - Transport Header**) yang memuat nomor port sumber dan tujuan $\implies$ `[TH | AH | APP DATA]`.
> 3. **Lapisan Jaringan:** Membungkus segmen transport dengan menambahkan kepala jaringan (**NH - Network Header**) yang memuat alamat IP asal dan tujuan $\implies$ `[NH | TH | AH | APP DATA]`.
> 4. **Lapisan Tautan Data:** Membungkus paket IP dengan menambahkan kepala tautan data (**DH - Data Link Header**) di depan (memuat Alamat MAC fisik), serta **ekor tautan data (*Trailer / CRC*)** di belakang yang memuat kode deteksi galat $\implies$ `[DH | NH | TH | AH | APP DATA | CRC]`.
> 5. **Lapisan Fisik:** Mengonversi seluruh rentetan bingkai tersebut menjadi aliran bit biner diskret (*stream of bits*) yang dipancarkan ke kawat transmisi.
> 
> Di sisi penerima, proses sebaliknya berlangsung: **Dekapsulasi (*Decapsulation*)**, di mana setiap lapisan memeriksa dan mencopot headernya masing-masing sebelum menyerahkan muatan bersih ke lapisan di atasnya.

---

### **2.4 Pandangan Terpadu OSI: Protokol Peer, Entitas Lapisan, dan PDU**

Model OSI merumuskan interaksi horizontal antar-mesin menggunakan konsep **Protokol Peer (*Peer-to-Peer Protocol*)**:

![[kdjk-ch2-osi-peer-protocol-pdu-13.png]]

> [!abstract] Dekonstruksi Formal: Entitas Lapisan, Protokol Peer, dan Pertukaran PDU
> Diagram di atas memodelkan komunikasi horizontal antara dua mesin:
> 1. **Entitas Lapisan ke-$n$ (*Layer-$n$ Entity*):** Modul perangkat lunak atau perangkat keras aktif yang menjalankan fungsi lapisan ke-$n$ pada suatu mesin.
> 2. **Proses Mitra (*Peer Processes*):** Entitas lapisan ke-$n$ pada Mesin A dan entitas lapisan ke-$n$ pada Mesin B yang berada pada tingkatan hierarki yang sama.
> 3. **Protokol Lapisan ke-$n$ (*Layer-$n$ Peer Protocol*):** Bahasa aturan interaksi horizontal yang digunakan oleh kedua proses mitra untuk berkoordinasi.
> 4. **Unit Data Protokol (*Protocol Data Unit* / PDU):** Satuan paket data terstruktur yang dipertukarkan antar-proses mitra lapisan ke-$n$ (**$n$-PDU**). Struktur formal $n$-PDU terdiri atas:
>    
>    $$n\text{-PDU} = \text{Header}_n \mathbin{\Vert} \text{Payload}_n \mathbin{\Vert} \text{Trailer}_n$$
>    
>    Di mana simbol $\mathbin{\Vert}$ merepresentasikan penggabungan rentetan bit (*concatenation*).

---

### **2.5 Titik Akses Layanan (SAP) dan Unit Data Layanan (SDU)**

Komunikasi horizontal antar-proses mitra pada kenyataannya tidak berlangsung secara magis melompati udara. Komunikasi horizontal tersebut merupakan **komunikasi maya (*virtual communication*)** yang harus direalisasikan melalui interaksi vertikal antar-lapisan bertetangga di dalam satu mesin lokal.

![[kdjk-ch2-osi-sap-sdu-pdu-model-14.png]]

> [!abstract] Dekonstruksi Antarmuka Vertikal: SAP, SDU, dan Hubungan Struktural dengan PDU
> Gambar di atas membedah interaksi vertikal antara lapisan ke-$(n+1)$ dan lapisan ke-$n$:
> 
> 1. **Titik Akses Layanan (*Service Access Point* / SAP):**
>    - Merupakan antarmuka batas logis (*logical interface port*) tempat lapisan ke-$n$ menawarkan layanannya kepada entitas lapisan ke-$(n+1)$ di atasnya.
>    - Secara analogi rekayasa: Jika lapisan ke-$n$ adalah sistem pos surat, maka SAP adalah kotak pos atau alamat loket tempat pengguna menyerahkan surat.
>    - Pada arsitektur TCP/IP: Port TCP/UDP bertindak sebagai SAP bagi lapisan aplikasi; Nomor Protokol IP bertindak sebagai SAP bagi lapisan transport.
> 2. **Unit Data Layanan (*Service Data Unit* / SDU):**
>    - Merupakan blok data murni yang diserahkan oleh lapisan ke-$(n+1)$ menuruni SAP menuju lapisan ke-$n$ (**$n$-SDU**).
> 3. **Pembentukan PDU oleh Lapisan ke-$n$:**
>    - Entitas lapisan ke-$n$ mengambil $n$-SDU tersebut, memperlakukannya sebagai muatan data pasif yang tidak boleh diubah, lalu menempelkan **Header Protokol Lapisan ke-$n$ ($H$)** di depannya.
>    - Hubungan matematis pembentukan PDU dirumuskan secara presisi sebagai:
>      
>      $$n\text{-PDU} = H_n \mathbin{\Vert} n\text{-SDU}$$
>    - $n$-PDU inilah yang kemudian diserahkan ke lapisan $(n-1)$ di bawahnya sebagai $(n-1)$-SDU baru, berulang hingga mencapai media fisik kawat.

---

### **2.6 Primitif Interaksi Antar-Lapisan: Request, Indication, Response, Confirm**

Interaksi vertikal antara pengguna layanan (*Layer $N+1$ User*) dan penyedia layanan (*Layer $N$ Provider*) distandarisasi ke dalam **empat primitif layanan (*Service Primitives*)**:

![[kdjk-ch2-interlayer-primitives-request-confirm-15.png]]

> [!abstract] Dekonstruksi Alur: Empat Primitif Interaksi Antar-Lapisan OSI
> Diagram urutan di atas memetakan transaksi pemanggilan layanan antar-sistem:
> 1. **Permintaan (*Request*):** Entitas lapisan $N+1$ pada Sistem A memanggil primitif `Request` ke penyedia lapisan $N$ lokal untuk meminta suatu tindakan (misal: membuka koneksi atau mengirim data).
> 2. **Indikasi (*Indication*):** Penyedia lapisan $N$ pada Sistem B menerima pesan dari jaringan, lalu memanggil primitif `Indication` untuk memberi tahu entitas lapisan $N+1$ lokal bahwa ada permintaan yang tiba dari Sistem A.
> 3. **Tanggapan (*Response*):** Entitas lapisan $N+1$ pada Sistem B memanggil primitif `Response` ke penyedia lapisan $N$ lokal untuk menyetujui atau merespons permintaan tersebut.
> 4. **Konfirmasi (*Confirm*):** Penyedia lapisan $N$ pada Sistem A memanggil primitif `Confirm` ke entitas lapisan $N+1$ Sistem A untuk memberitahukan bahwa tindakan yang diminta sebelumnya telah sukses diselesaikan oleh pihak penerima.

---

### **2.7 Layanan Berorientasi Koneksi vs Nirkoneksi**

Layanan yang disediakan oleh suatu lapisan ke-$n$ dapat diklasifikasikan ke dalam dua kategori ortogonal:

1. **Layanan Berorientasi Koneksi (*Connection-Oriented Service*):**
   - Membutuhkan tiga fase operasi sekuensial yang ketat:
     1. **Pembentukan Koneksi (*Connection Setup*):** Menegosiasikan parameter dan menginisialisasi informasi status (*state information*) antara kedua SAP.
     2. **Transfer Data (*SDU Transfer*):** Pengiriman data terurut dengan jaminan konfirmasi.
     3. **Pemutusan Koneksi (*Connection Release*):** Menutup sirkuit logis dan membebaskan memori penyangga.
   - Contoh: Protokol TCP pada lapisan transport, sirkuit virtual ATM pada lapisan jaringan.
2. **Layanan Nirkoneksi (*Connectionless Service*):**
   - Transfer SDU dilakukan secara seketika (*immediate transfer*) tanpa pembentukan koneksi awal. Setiap paket membawa alamat tujuan lengkap dan dirutekan secara mandiri.
   - Bersifat *best-effort*: tanpa jaminan pencegahan paket hilang atau salah urutan.
   - Contoh: Protokol UDP pada lapisan transport, Protokol IP pada lapisan jaringan.

> [!important] Independensi Paradigma Antar-Lapisan
> Suatu lapisan **tidak harus** memiliki tipe layanan yang sama dengan lapisan di bawahnya:
> - Protokol **TCP** (berorientasi koneksi) beroperasi dengan sangat sukses di atas protokol **IP** (nirkoneksi)!
> - Sebaliknya, protokol **IP** (nirkoneksi) dapat beroperasi di atas jaringan **ATM** (berorientasi koneksi virtual)!

---

### **2.8 Segmentasi dan Rekonstruksi (Segmentation & Reassembly)**

Dalam implementasi fisik, suatu lapisan ke-$(n-1)$ sering kali menetapkan batasan ukuran blok data maksimum (**Maximum Transmission Unit / MTU**) yang sanggup dihantarkannya (misalnya batas MTU Ethernet adalah 1500 byte).

Jika entitas lapisan ke-$n$ menerima $n$-SDU dari lapisan atas yang ukurannya jauh melampaui kapasitas MTU lapisan $(n-1)$, lapisan ke-$n$ harus menjalankan **Segmentasi dan Rekonstruksi (*Segmentation & Reassembly*)**:

![[kdjk-ch2-segmentation-reassembly-sdu-pdu-16.png]]

> [!abstract] Dekonstruksi Matematis: Segmentasi SDU Menjadi Rangkaian PDU
> Diagram di atas membedah pembagian unit data:
> 1. **Sisi Pengirim (*Segmentation*):**
>    - Sebuah $n$-SDU berukuran raksasa dipecah menjadi beberapa fragmen data yang lebih kecil.
>    - Setiap fragmen dibungkus dengan header lapisan $n$ tersendiri (memuat nomor urutan fragmen dan flag penanda), menghasilkan beberapa $n$-PDU independen yang masing-masing memenuhi batas ukuran lapisan $(n-1)$.
> 2. **Sisi Penerima (*Reassembly*):**
>    - Entitas lapisan ke-$n$ di sisi penerima mengumpulkan seluruh rangkaian $n$-PDU yang tiba, memeriksa nomor urut, lalu menyatukannya kembali (*reassembling*) menjadi $n$-SDU asli yang utuh sebelum diserahkan ke lapisan $(n+1)$.
>    - Formulasi dekomposisi data dirumuskan sebagai:
>      
>      $$n\text{-SDU} = \bigcup_{i=1}^k \text{Muatan}(\text{PDU}_{n, i})$$

---

### **2.9 Multiplexing dan Demultiplexing Antar-Lapisan Berbasis Tag Identifikasi**

Dalam komputer modern, puluhan aplikasi berjalan serentak. Sangat tidak efisien jika setiap aplikasi harus memiliki saluran fisik atau entitas lapisan bawah tersendiri. Diterapkanlah prinsip **Multiplexing Antar-Lapisan**:

![[kdjk-ch2-multiplexing-layer-users-tag-17.png]]

> [!abstract] Dekonstruksi Mekanisme: Berbagi Layanan Bersama Berbasis Tag Identifikasi
> Gambar di atas memperlihatkan bagaimana satu entitas lapisan ke-$n$ melayani beberapa pengguna lapisan ke-$(n+1)$ secara simultan:
> - **Kebutuhan Tag Multiplexing (*Multiplexing Tag / ID*):**
>   Agar lapisan ke-$n$ di sisi penerima mengetahui kepada entitas pengguna $(n+1)$ mana suatu data harus diserahkan (*demultiplexing*), setiap $n$-PDU wajib menyertakan **label pengenal (*tag / identifier*)** pada headernya.
> - **Realisasi Nyata:**
>   - Pada Lapisan Transport: **Nomor Port** bertindak sebagai tag pembeda aplikasi (Port 80 untuk HTTP, Port 25 untuk SMTP).
>   - Pada Lapisan Jaringan (IP): Field **Protocol ID** pada header IP bertindak sebagai tag penanda protokol transport (Nilai `6` untuk TCP, Nilai `17` untuk UDP).
>   - Pada Lapisan Tautan Data (Ethernet): Field **EtherType** bertindak sebagai tag penanda protokol jaringan (Nilai `0x0800` untuk IPv4, Nilai `0x0806` untuk ARP).

## **3. Arsitektur TCP/IP dan Kolaborasi Antar-Lapisan (TCP/IP Architecture & Layer Collaboration)**

### **3.1 Filosofi Perancangan Internetworking: Arsitektur Jaringan dari Jaringan**

Keberhasilan luar biasa Internet berakar pada visi arsitektur yang berani: **membangun sebuah "Jaringan dari Jaringan-Jaringan" (*A Network of Networks*)** yang sanggup beroperasi di atas teknologi fisik yang sangat beraneka ragam dan berkembang secara bebas (*diverse, coexisting network technologies*).

![[kdjk-ch2-internetworking-ubiquitous-connectivity-18.png]]
![[kdjk-ch2-stream-vs-datagram-service-mesh-19.png]]

> [!abstract] Dekonstruksi Paradigma: Konektivitas Ubikuitas Melintasi Jaringan Heterogen
> Diagram di atas memodelkan bagaimana Internetwork merajut subnet-subnet terpisah (Net 1 hingga Net 5):
> 1. **Konektivitas Universal Tanpa Batas (*Ubiquitous Connectivity*):** Setiap komputer host ($H$) di penjuru dunia mana pun dapat bertukar informasi dengan host lain melalui pengalihan paket IP universal (*IP packet transfer*).
> 2. **Skala Ekonomi Raksasa (*Huge Economies of Scale*):** Biaya transmisi data per megabyte anjlok drastis karena seluruh infrastruktur global digunakan bersama oleh miliaran pengguna dan jutaan aplikasi.
> 3. **Penyediaan Dua Layanan Universal:**
>    - **Layanan Aliran Andal (*Reliable Stream Service* - Garis Biru):** Disediakan oleh TCP untuk aplikasi kritis seperti Web, Surel, dan Keuangan.
>    - **Layanan Datagram Pengguna (*User Datagram Service* - Garis Kuning):** Disediakan oleh UDP untuk transaksi kilat dan streaming audio/video.
> 4. **Independensi Teknologi Bawah & Kebebasan Aplikasi Atas:**
>    - Aplikasi baru (seperti P2P, video conference, kecerdasan buatan) dapat langsung diluncurkan di lapisan atas tanpa perlu meminta izin operator telekomunikasi.
>    - Teknologi transmisi fisik baru (seperti serat optik DWDM, Wi-Fi 6, 5G NR) dapat dipasang di lapisan bawah tanpa merusak aplikasi yang sudah berjalan di atasnya.

---

### **3.2 Pendekatan Protokol IP: Hop-by-Hop Packet Forwarding Melintasi Router**

Dalam filosofi Internet, protokol **Internet Protocol (IP)** bertindak sebagai perekat universal tunggal yang mengikat seluruh dunia.

![[kdjk-ch2-ip-packet-forwarding-hop-by-hop-20.png]]

> [!abstract] Dekonstruksi Mekanisme: Penerusan Paket IP Simpul-demi-Simpul (Hop-by-Hop)
> Skema di atas menguraikan alur perjalanan paket dari Host A ke Host B:
> 
> $$\text{Host A IP} \longrightarrow \text{Router}_1 \longrightarrow \text{Router}_2 \longrightarrow \dots \longrightarrow \text{Router}_k \longrightarrow \text{Host B IP}$$
> 
> 1. Host A membungkus data aplikasi ke dalam paket IP dan menyerahkannya ke antarmuka jaringan lokalnya (Net 2).
> 2. Paket ditangkap oleh Router gerbang terdekat.
> 3. **Logika Perutean Router:** Lapisan IP pada setiap router mengevaluasi alamat IP tujuan, memeriksa tabel perutean internalnya, lalu memutuskan simpul berikutnya (**next-hop router**) yang harus dituju.
> 4. Antarmuka jaringan router membungkus kembali paket IP tersebut ke dalam format bingkai fisik subnet perantara (misal Net 1, Net 4) dan meneruskannya ke router berikutnya.
> 5. Proses ini berulang simpul demi simpul (*hop-by-hop*) hingga paket tiba dengan selamat di antarmuka Host B.

---

### **3.3 Arsitektur Jam Pasir Tumpukan Protokol TCP/IP (The Hourglass Architecture)**

Arsitektur tumpukan protokol TCP/IP sering digambarkan sebagai **Bentuk Jam Pasir (*The Hourglass Architecture*)**, di mana seluruh keanekaragaman aplikasi dan teknologi fisik bertumpu pada satu titik penyempitan sentral:

![[kdjk-ch2-tcp-ip-protocol-suite-hourglass-21.png]]

> [!abstract] Dekonstruksi Model Jam Pasir Tumpukan Protokol TCP/IP
> Diagram di atas membedah empat tingkatan tumpukan TCP/IP:
> 
> 1. **Puncak Jam Pasir (Aplikasi Terdistribusi):** Sangat lebar dan terus berkembang tanpa batas—mencakup HTTP, SMTP, DNS, RTP, SSH, BitTorrent.
> 2. **Leher Atas (Lapisan Transport):** Mengerucut ke dua protokol standar: **TCP** (layanan aliran andal) dan **UDP** (layanan datagram tanpa koneksi).
> 3. **Titik Pinggang Penyempitan Sentral (Lapisan Antarjaringan / IP):** 
>    - Titik paling sempit dan mutlak di mana hanya ada **Internet Protocol (IP)**, didukung oleh protokol kendali bantu **ICMP** (*Internet Control Message Protocol*) dan **ARP** (*Address Resolution Protocol*).
>    - Seluruh data di Internet—apa pun aplikasinya—**wajib berwujud paket IP**. Prinsip desain ini menjamin bahwa seluruh komponen jaringan dunia hanya perlu memahami satu bahasa penerusan paket tunggal.
> 4. **Dasar Jam Pasir (Antarmuka Jaringan Fisik):** Kembali melebar secara masif—mencakup ratusan teknologi fisik heterogen: Ethernet LAN, Wi-Fi, saluran serial PPP, DSL, kabel koaksial, serat optik SONET, dan jaringan seluler.

---

### **3.4 Skema Pengalamatan Tiga Tingkat: Nama Domain, IP Logis, dan MAC Fisik**

Untuk mengidentifikasi entitas komputasi secara presisi melintasi lapisan abstraksi, arsitektur Internet menerapkan **tiga tingkatan pengalamatan**:

```
[Tingkat 1: Nama Simbolis Ramah Manusia]
  leongarcia@comm.utoronto.ca  /  www.nytimes.com
       |
       v (Diterjemahkan oleh Protokol DNS)
[Tingkat 2: Alamat Logis Jaringan Global (Lapisan 3)]
  Alamat IPv4 32-bit: 128.100.10.13  (Net ID + Host ID)
       |
       v (Diterjemahkan oleh Protokol ARP)
[Tingkat 3: Alamat Fisik Antarmuka Perangkat Keras (Lapisan 2)]
  Alamat MAC 48-bit: 00:90:27:96:68:07 (24-bit OUI Vendor + 24-bit Serial)
```

1. **Nama Simbolis (*Internet Names*):** Ditujukan untuk kemudahan ingatan manusia (*memorization*), berstruktur hierarkis, dan sepenuhnya terlepas dari lokasi geografis atau topologi fisik mesin.
2. **Alamat Logis IP (*Logical IP Addresses*):** Alamat biner 32-bit unik global yang melekat pada setiap sambungan fisik antarmuka jaringan. Terbagi atas **Net ID** (untuk perutean antar-subnet) dan **Host ID** (untuk identifikasi komputer lokal). Dituliskan dalam notasi desimal bertitik (*dotted-decimal notation*):
   $$\text{Format: } \mathtt{int1.int2.int3.int4} \quad (\text{di mana } \mathtt{int}j \text{ adalah nilai desimal oktet ke-}j)$$
3. **Alamat Fisik Perangkat Keras (*Physical / MAC Addresses*):** Alamat 48-bit yang dibakar secara permanen ke dalam chip ROM kartu antarmuka jaringan (NIC). Terdiri atas 12 digit heksadesimal:
   - **24-bit Pertama (*OUI - Organizationally Unique Identifier*):** Kode identitas pabrikan pembuat NIC yang dialokasikan oleh IEEE (misalnya `00:90:27` untuk vendor Intel).
   - **24-bit Kedua:** Nomor seri unik kartu jaringan yang ditetapkan oleh pabrikan.

---

### **3.5 Topologi Studi Kasus Lengkap Internetwork Multi-LAN**

Mari bedah topologi jaringan nyata yang disajikan dalam kuliah Leon-Garcia & Widjaja untuk mengamati bagaimana pengalamatan IP, pengalamatan MAC, dan perutean bekerja sama:

![[kdjk-ch2-example-internet-topology-addressing-22.png]]

> [!abstract] Dekonstruksi Topologi Contoh Internetwork: Dua Subnet dan Satu Router
> Gambar di atas memperlihatkan interkoneksi dua subnet berbeda:
> 
> 1. **Subnet 1 (Ethernet LAN dengan Net ID = 1):**
>    - **Server:** Alamat IP $(1,1)$, Alamat Fisik MAC = $s$.
>    - **Workstation:** Alamat IP $(1,2)$, Alamat Fisik MAC = $w$.
>    - **Router (Antarmuka Ethernet):** Alamat IP $(1,3)$, Alamat Fisik MAC = $r$.
> 2. **Subnet 2 (Tautan Serial Point-to-Point PPP dengan Net ID = 2):**
>    - **Router (Antarmuka Serial):** Alamat IP $(2,1)$, Alamat Fisik = tidak ada (karena protokol PPP adalah saluran titik-ke-titik langsung yang tidak membutuhkan pengalamatan MAC siar).
>    - **Personal Computer (PC):** Alamat IP $(2,2)$, Alamat Fisik = tidak ada.

![[kdjk-ch2-ip-ethernet-frame-encapsulation-23.png]]

> [!abstract] Struktur Enkapsulasi Paket IP ke Dalam Bingkai Ethernet
> Diagram di atas memperlihatkan bagaimana paket IP dibungkus oleh antarmuka Ethernet:
> - **Header Ethernet:** Memuat Alamat MAC Sumber (*Source Physical Address*), Alamat MAC Tujuan (*Destination Physical Address*), dan penanda tipe protokol (*EtherType*, misal `0x0800` untuk IP).
> - **Muatan Data:** Paket IP utuh (Header IP + Payload IP).
> - **Trailer Ethernet:** *Frame Check Sequence* (FCS/CRC-32) untuk verifikasi integritas data bit.

---

### **3.6 Penelusuran Paket 1: Pengiriman Intra-LAN (Workstation ke Server)**

Skenario pertama: Komputer **Workstation $(1,2)$** ingin mengirimkan paket data ke **Server $(1,1)$** yang berada di dalam satu subnet Ethernet yang sama.

![[kdjk-ch2-intra-lan-packet-delivery-24.png]]

> [!abstract] Dekonstruksi Alur 4 Langkah: Transmisi Paket di Dalam Subnet Lokal yang Sama
> Alur eksekusi sekuensial berlangsung sebagai berikut:
> 
> 1. **Langkah 1 (Penyusunan Paket IP):** Lapisan IP pada Workstation menyusun paket IP dengan alamat sumber $(1,2)$ dan alamat tujuan $(1,1)$.
> 2. **Langkah 2 (Pengecekan Tabel Rute Lokal):**
>    - Workstation memeriksa tabel perutean lokal miliknya. Karena alamat tujuan $(1,1)$ memiliki Net ID yang sama ($\text{Net ID} = 1$), workstation menyimpulkan bahwa komputer tujuan terhubung langsung pada media kabel yang sama (*same local network*).
>    - Workstation tidak perlu melibatkan router. Workstation melihat tabel ARP untuk memetakan IP $(1,1)$ ke alamat fisik MAC server, yaitu $s$.
> 3. **Langkah 3 (Enkapsulasi dan Penyiaran Frame):**
>    - Paket IP dibungkus ke dalam Frame Ethernet dengan alamat MAC sumber $w$ dan alamat MAC tujuan $s$:
>      $$\text{Frame Ethernet} = [\ \text{MAC Dest: } s\ \vert\ \text{MAC Src: } w\ \vert\ \text{IP Pkt: } (1,2) \to (1,1)\ \vert\ \text{CRC}\ ]$$
>    - Frame dipancarkan ke kabel koaksial Ethernet bersama. Meskipun router $(1,3)$ mendengar sinyal tersebut, NIC router mengabaikannya karena alamat MAC tujuan adalah $s$.
> 4. **Langkah 4 (Penerimaan dan Dekapsulasi di Server):**
>    - NIC Server mengenali alamat MAC $s$ miliknya, menyalin frame ke buffer, memeriksa CRC, memeriksa field tipe protokol (`IP`), lalu melepaskan header Ethernet dan menyerahkan paket IP murni ke lapisan IP Server.

---

### **3.7 Penelusuran Paket 2: Perutean Antar-LAN (Server ke PC Melintasi Router dan PPP)**

Skenario kedua: Komputer **Server $(1,1)$** ingin mengirimkan paket data ke **PC $(2,2)$** yang berada di subnet berbeda melintasi tautan serial PPP.

![[kdjk-ch2-inter-lan-packet-routing-ppp-25.png]]

> [!abstract] Dekonstruksi Alur 8 Langkah: Perutean Paket Lintas-Jaringan Heterogen
> Alur eksekusi sekuensial yang sangat penting ini mendemonstrasikan hakikat perutean Internet:
> 
> 1. **Langkah 1 (Penyusunan Paket IP Asal):** Server menyusun paket IP dengan alamat sumber $(1,1)$ dan alamat tujuan akhir $(2,2)$.
> 2. **Langkah 2 (Deteksi Subnet Berbeda & Pemilihan Gateway):**
>    - Server memeriksa tabel peruteannya dan mendapati bahwa alamat tujuan memiliki $\text{Net ID} = 2$.
>    - Karena $\text{Net ID} \ne 1$, server tidak dapat mengirimkan frame langsung ke PC. Tabel rute server menyatakan bahwa paket untuk Net ID 2 harus diarahkan ke **Default Gateway / Router $(1,3)$**.
>    - Server membungkus paket IP $(1,1) \to (2,2)$ ke dalam Frame Ethernet dengan alamat MAC tujuan diarahkan ke **MAC Router ($r$)**:
>      $$\text{Frame Ethernet} = [\ \text{MAC Dest: } r\ \vert\ \text{MAC Src: } s\ \vert\ \text{IP Pkt: } (1,1) \to (2,2)\ \vert\ \text{CRC}\ ]$$
> 3. **Langkah 3 & 4 (Penangkapan oleh NIC Router):**
>    - Frame disiarkan ke kabel Ethernet. NIC Router mendeteksi alamat MAC tujuannya adalah $r$. NIC router memverifikasi CRC, membuang header Ethernet, dan menyerahkan paket IP ke lapisan IP Router.
> 4. **Langkah 5 (Inspeksi Lapisan IP Router):**
>    - Lapisan IP router membaca header paket IP. Alamat tujuan adalah $(2,2)$.
>    - Router mencari rute di tabel peruteannya: *"Tujuan $(2,2)$ terhubung langsung ke antarmuka serial nomor 2 melalui tautan PPP!"*
> 5. **Langkah 6 & 7 (Transmutasi Format ke Frame PPP):**
>    - Router membungkus paket IP $(1,1) \to (2,2)$ yang sama ke dalam **Bingkai PPP (*Point-to-Point Protocol Frame*)**. Perhatikan bahwa header Ethernet telah dibuang dan digantikan oleh header serial PPP!
>    - Frame PPP ditransmisikan melintasi kabel serial menuju PC.
> 6. **Langkah 8 (Penerimaan di PC):**
>    - Modul PPP pada PC menerima frame, memverifikasi integritasnya, mengekstrak paket IP, dan menyerahkannya ke lapisan IP PC. Tujuan akhir tercapai!

---

### **3.8 Bagaimana Lapisan-Lapisan Bekerja Bersama (How Layers Work Together)**

Sintesis kolaborasi menyeluruh dari lapisan aplikasi hingga tautan data diilustrasikan dalam arsitektur terpadu di bawah ini:

![[kdjk-ch2-how-layers-work-together-stack-26.png]]
![[kdjk-ch2-multi-layer-encapsulation-hierarchy-27.png]]

> [!abstract] Dekonstruksi Komparatif: Kolaborasi Soket, Segmen, Paket, dan Bingkai
> Diagram di atas merangkum pembagian kerja vertikal:
> 
> 1. **Lapisan Aplikasi (HTTP):**
>    - Beroperasi pada tingkat proses-ke-proses (*process-to-process*).
>    - Membuka soket klien (IP Klien, Port Efemeral) menuju soket server (IP Server, Port 80) untuk mentransfer teks dokumen HTTP.
> 2. **Lapisan Transport (TCP):**
>    - Membungkus permintaan HTTP ke dalam segmen TCP dengan menyisipkan Header TCP yang memuat **Nomor Port Sumber dan Port Tujuan**.
> 3. **Lapisan Jaringan (IP):**
>    - Menerima segmen TCP, membungkusnya ke dalam paket IP dengan menyisipkan Header IP yang memuat **Alamat IP Sumber dan Alamat IP Tujuan**, serta penanda tipe protokol (`0x06` untuk TCP).
> 4. **Lapisan Tautan Data (Ethernet):**
>    - Menerima paket IP, membungkusnya ke dalam frame Ethernet dengan menyisipkan Header Ethernet yang memuat **Alamat MAC Sumber dan Alamat MAC Tujuan**, serta penanda EtherType (`0x0800` untuk IPv4) di depan, dan ekor **FCS (CRC-32)** di belakang.

---

### **3.9 Analisis Forensik Paket Menggunakan Penganalisis Jaringan Ethereal (Wireshark)**

Untuk memverifikasi kebenaran teoretis arsitektur berlapis ini, kita dapat menggunakan perangkat lunak penganalisis protokol jaringan (*network packet analyzer*) sumber terbuka **Ethereal** (yang kini dikenal sebagai **Wireshark**).

![[kdjk-ch2-ethereal-analyzer-three-panes-28.png]]

> [!abstract] Anatomi Antarmuka Tiga Panel Penganalisis Paket Ethereal
> Antarmuka grafis penganalisis paket dibagi menjadi tiga jendela pemantauan (*panes*):
> 1. **Panel Atas (*Top Pane - Packet Sequence*):** Menampilkan daftar urutan ringkas seluruh bingkai/paket yang tertangkap oleh kartu jaringan secara kronologis (Nomor Frame, Waktu Relatif, Alamat Sumber, Alamat Tujuan, Protokol, dan Ringkasan Info).
> 2. **Panel Tengah (*Middle Pane - Protocol Tree Encapsulation*):** Menampilkan struktur hierarki pohon enkapsulasi dari suatu frame yang sedang dipilih, memungkinkan penelaahan field demi field dari setiap lapisan protokol (Ethernet II, IPv4, TCP/UDP, HTTP/DNS).
> 3. **Panel Bawah (*Bottom Pane - Hex & ASCII Dump*):** Menampilkan muatan byte biner fisik sesungguhnya yang meluncur di kabel kawat, disajikan berdampingan dalam representasi bilangan heksadesimal (kiri) dan karakter teks ASCII (kanan).

---

#### **Bedah Forensik Panel Atas: Urutan Kronologis Transaksi Web**

![[kdjk-ch2-ethereal-top-pane-packet-sequence-29.png]]

> [!abstract] Dekonstruksi Panel Atas: Jejak 8 Frame Transaksi Web Lengkap
> Analisis baris demi baris pada tangkapan layar di atas membuktikan alur kerja yang dipelajari pada Bab 1:
> - **Frame 1 (Waktu 0.000000s):** Kueri DNS dari $\mathtt{128.100.11.13}$ ke server DNS $\mathtt{128.100.100.128}$ via UDP: *"Standard query A $\mathtt{www.nytimes.com}$"*.
> - **Frame 2 (Waktu 0.129976s):** Balasan DNS dari server: *"Standard query response A 64.15.247.200"*. Resolusi alamat IP berhasil diselesaikan dalam $130\text{ ms}$!
> - **Frame 3 (Waktu 0.131524s):** Klien $\mathtt{128.100.11.13:1127}$ mengirim segmen `TCP SYN` ke server $\mathtt{64.15.247.200:80}$ (`Seq=3638689752`).
> - **Frame 4 (Waktu 0.168286s):** Server membalas dengan segmen `TCP SYN, ACK` (`Seq=1396200325, Ack=3638689753`).
> - **Frame 5 (Waktu 0.168320s):** Klien membalas dengan segmen `TCP ACK` (`Seq=3638689753, Ack=1396200326`). Jabat tangan tiga arah TCP tuntas dalam $37\text{ ms}$!
> - **Frame 6 (Waktu 0.168688s):** Klien mengirimkan permintaan aplikasi `HTTP GET / HTTP/1.1`.
> - **Frame 7 (Waktu 0.205439s):** Server mengirimkan segmen `TCP ACK` untuk mengonfirmasi penerimaan permintaan GET.
> - **Frame 8 (Waktu 0.236676s):** Server memancarkan balasan aplikasi `HTTP/1.1 200 OK` yang memuat berkas halaman web.

---

#### **Bedah Forensik Panel Tengah: Dekonstruksi Lapisan Enkapsulasi Frame 6**

Saat kita mengeklik **Frame 6** (pesan HTTP GET), panel tengah membuktikan realitas teori enkapsulasi berlapis:

![[kdjk-ch2-ethereal-middle-pane-ethernet-header-30.png]]

> [!abstract] Dekonstruksi Lapisan 2 (Ethernet II Header pada Frame 6)
> - **Header Frame Ethernet:** Memakan $14\text{ byte}$ pertama.
> - **Alamat MAC Sumber:** `00:90:27:96:b8:07` (Kartu NIC Intel milik klien).
> - **Alamat MAC Tujuan:** `00:e0:52:ea:b5:00` (Kartu antarmuka router gerbang terdekat / Foundry Networks).
> - **Type Field:** `IP (0x0800)` $\implies$ Menunjukkan kepada driver penerima bahwa muatan di dalam bingkai ini adalah paket protokol IPv4.

![[kdjk-ch2-ethereal-middle-pane-ip-header-fields-31.png]]

> [!abstract] Dekonstruksi Lapisan 3 (IPv4 Header pada Frame 6)
> - **Versi:** `4` (IPv4).
> - **Header Length:** `20 bytes` (ukuran standar tanpa opsi tambahan).
> - **Total Length:** `689 bytes` (ukuran paket IP keseluruhan).
> - **Time to Live (TTL):** `128` (batas lompatan router maksimum sebelum paket dimusnahkan).
> - **Protocol Type Field:** `TCP (0x06)` $\implies$ Menunjukkan kepada lapisan IP bahwa muatan data di dalam paket ini wajib diserahkan ke protokol TCP.
> - **Source IP Address:** `128.100.11.13` (Komputer Workstation Klien).
> - **Destination IP Address:** `64.15.247.200` (Komputer Web Server New York Times).

![[kdjk-ch2-ethereal-middle-pane-tcp-segment-http-32.png]]

> [!abstract] Dekonstruksi Lapisan 4 & Lapisan 7 (TCP Segment & HTTP Request pada Frame 6)
> 1. **Lapisan Transport (TCP):**
>    - **Source Port:** `1127` (Port efemeral dinamis klien).
>    - **Destination Port:** `80` (Port terkenal server HTTP).
>    - **Sequence Number:** `3638689753`.
>    - **Acknowledgement Number:** `1396200326`.
>    - **Header Length:** `20 bytes`.
>    - **Flags:** `0x0018 (PSH, ACK)` $\implies$ Menginstruksikan modul TCP penerima untuk segera mendorong (*push*) data ini ke aplikasi.
> 2. **Lapisan Aplikasi (HTTP Request Payload):**
>    - Teks permintaan mentah: `GET / HTTP/1.1\r\n`.
>    - Header agen: `User-Agent: Mozilla/4.0 ...\r\n`.
>    - Header host: `Host: www.nytimes.com\r\n`.
>    - Header koneksi: `Connection: Keep-Alive\r\n`.

## **4. Antarmuka Pemrograman Aplikasi Soket Berkeley (Berkeley Sockets API)**

Bagaimana pemrogram perangkat lunak membangun aplikasi jaringan yang berinteraksi dengan tumpukan protokol TCP/IP? Sistem operasi menyediakan sebuah **Antarmuka Pemrograman Aplikasi (*Application Programming Interface* / API)** standar yang menjembatani kode aplikasi dengan implementasi protokol di dalam kernel. Standar de-facto yang diadopsi oleh seluruh sistem operasi modern (Linux, UNIX, Windows Winsock, macOS) adalah **Berkeley UNIX Sockets API** yang pertama kali diperkenalkan pada sistem operasi BSD 4.2 UNIX pada tahun 1983.

---

### **4.1 Konsep Abstraksi Soket: Titik Ujung Komunikasi Jaringan**

> [!info] Abstraksi Soket Jaringan (Network Socket Abstraction)
> Secara konseptual, **Soket (*Socket*)** adalah abstraksi titik ujung komunikasi dua arah (*bidirectional communication endpoint*) yang diciptakan oleh aplikasi untuk "mencolokkan diri" (*plug into*) ke dalam infrastruktur jaringan.
> 
> Dari sudut pandang filosofi desain UNIX di mana *"segala sesuatu adalah berkas"* (*everything is a file*), soket diperlakukan mirip seperti sebuah berkas (*file*). Begitu soket berhasil dibuka, aplikasi cukup membaca data (*read*) dan menulis data (*write*) ke sebuah **Deskriptor Soket (*Socket Descriptor* / `sd`)**, yaitu bilangan bulat non-negatif sederhana, tanpa perlu memikirkan kompleksitas penyusunan header biner, penghitungan CRC, atau perutean kabel di bawahnya.

![[kdjk-ch2-berkeley-socket-architecture-user-kernel-33.png]]

---

### **4.2 Dikotomi Ruang Pengguna (User Space) vs Ruang Kernel (Kernel Space)**

Diagram di atas mendemonstrasikan pemisahan hak akses memori pada sistem operasi modern:
1. **Ruang Pengguna (*User Space*):** Tempat proses aplikasi berjalan (Aplikasi 1 pada Klien, Aplikasi 2 pada Server). Aplikasi hanya memegang bilangan bulat integer kecil yang disebut **Deskriptor Soket (*Descriptor*)**.
2. **Batas Antarmuka Soket (*Socket Interface Barrier*):** Garis batas sistem panggilan (*system call boundary*) yang memisahkan aplikasi dari kernel.
3. **Ruang Kernel (*Kernel Space*):** Tempat struktur data struktur internal soket berada. Di dalam kernel, soket terikat (**bound**) pada sebuah **Nomor Port** tertentu dan alamat IP tertentu, serta memiliki antrean memori penyangga pengiriman (*send buffer*) dan penerimaan (*receive buffer*).
4. **Protokol Komunikasi Bawah (*Underlying Communication Protocols*):** Kernel secara otomatis mengeksekusi logika mesin status TCP, perutean IP, dan kendali kartu jaringan untuk mengalirkan data melintasi media fisik kabel atau gelombang nirkabel.

---

### **4.3 Alur Pemanggilan Fungsi Soket Berorientasi Aliran (Mode TCP Stream)**

Komunikasi TCP menuntut pembentukan koneksi sebelum pertukaran data dapat berlangsung. Perbedaan peran antara Server (pembukaan pasif / *passive open*) dan Klien (pembukaan aktif / *active open*) digambarkan dalam mesin status berikut:

![[kdjk-ch2-tcp-socket-call-flow-state-machine-34.png]]

> [!abstract] Dekonstruksi Alur Eksekusi Pemanggilan Fungsi Soket TCP (Stream Mode)
> Diagram alur di bawah memetakan koordinasi panggilan sistem operasi antara Server dan Klien:

```mermaid
sequenceDiagram
    autonumber
    participant Server as Server (Passive Open)
    participant KernelS as Kernel Server
    participant KernelC as Kernel Client
    participant Client as Client (Active Open)
    
    Note over Server: socket() -> bind() -> listen()
    Server->>KernelS: accept() [BLOCKING]
    Note over Client: socket()
    Client->>KernelC: connect() [Memulai SYN]
    KernelC->>KernelS: TCP 3-Way Handshake (SYN -> SYN-ACK -> ACK)
    KernelS-->>Server: accept() kembali membawa new_sd!
    KernelC-->>Client: connect() kembali sukses (0)
    
    Client->>KernelC: write(sd, sbuf)
    KernelC->>KernelS: Segmen Data TCP
    KernelS-->>Server: read(new_sd, buf) [Menerima Data]
    
    Server->>KernelS: write(new_sd, buf) [Kirim Balik / Echo]
    KernelS->>KernelC: Segmen Data TCP
    KernelC-->>Client: read(sd, rbuf) [Menerima Balasan]
    
    Server->>KernelS: close(new_sd)
    Client->>KernelC: close(sd) [TCP Graceful FIN/ACK Teardown]
```
---

### **4.4 Dekonstruksi Kode Program C: TCP Echo Client & Server**

Mari bedah kode sumber C nyata yang dianalisis dalam slide kuliah untuk memahami sintaksis pemanggilan soket TCP:

#### **1. Kode Sisi Server TCP (`tcp_server.c`)**
```c
/* Membuat socket aliran TCP */
if ((sd = socket(AF_INET, SOCK_STREAM, 0)) == -1) {
    fprintf(stderr, "Can't create a socket\n");
    exit(1);
}

/* Mengikat alamat lokal dan port ke socket */
bzero((char *)&server, sizeof(struct sockaddr_in));
server.sin_family = AF_INET;
server.sin_port = htons(port);              /* Konversi host to network short */
server.sin_addr.s_addr = htonl(INADDR_ANY);  /* Siaga pada seluruh interface IP */
if (bind(sd, (struct sockaddr *)&server, sizeof(server)) == -1) {
    fprintf(stderr, "Can't bind name to socket\n");
    exit(1);
}

/* Menetapkan antrean koneksi masuk hingga maksimal 5 permintaan */
listen(sd, 5);

while (1) {
    client_len = sizeof(client);
    /* accept() memblokir proses hingga ada koneksi masuk, mengembalikan new_sd */
    if ((new_sd = accept(sd, (struct sockaddr *)&client, &client_len)) == -1) {
        fprintf(stderr, "Can't accept client\n");
        exit(1);
    }
    
    /* Membaca aliran byte dari new_sd */
    while ((n = read(new_sd, bp, bytes_to_read)) > 0) {
        bp += n;
        bytes_to_read -= n;
    }
    
    /* Menggema (echo) data kembali ke klien melalui new_sd */
    write(new_sd, buf, BUFLEN);
    
    /* Menutup socket koneksi spesifik klien ini */
    close(new_sd);
    /* Socket asli sd tetap hidup dan kembali ke atas untuk listen() klien baru */
}
close(sd);
```

#### **2. Kode Sisi Klien TCP (`tcp_client.c`)**
```c
/* Membuat socket TCP */
if ((sd = socket(AF_INET, SOCK_STREAM, 0)) == -1) {
    fprintf(stderr, "Can't create a socket\n");
    exit(1);
}

/* Mengisi struktur alamat server tujuan */
bzero((char *)&server, sizeof(struct sockaddr_in));
server.sin_family = AF_INET;
server.sin_port = htons(port);
hp = gethostbyname(host); /* Resolusi DNS nama host ke alamat biner */
bcopy(hp->h_addr, (char *)&server.sin_addr, hp->h_length);

/* connect() menginisialisasi TCP 3-Way Handshake ke server */
if (connect(sd, (struct sockaddr *)&server, sizeof(server)) == -1) {
    fprintf(stderr, "Can't connect\n");
    exit(1);
}

/* Mengirimkan data string ke server */
write(sd, sbuf, BUFLEN);

/* Membaca balasan echo dari server */
while ((n = read(sd, bp, bytes_to_read)) > 0) {
    bp += n;
    bytes_to_read -= n;
}
printf("Receive: %s\n", rbuf);

/* Menutup koneksi TCP secara anggun */
close(sd);
```

---

### **4.5 Alur Pemanggilan Fungsi Soket Nirkoneksi (Mode UDP Datagram)**

Berbeda dengan TCP, protokol UDP beroperasi secara nirkoneksi. Tidak ada fungsi `listen()`, `accept()`, maupun `connect()` wajib.

![[kdjk-ch2-udp-socket-call-flow-diagram-35.png]]

> [!abstract] Dekonstruksi Alur Eksekusi Pemanggilan Fungsi Soket UDP (Datagram Mode)
> Diagram alur di atas menunjukkan operasi transfer langsung:
> 1. **Server UDP:**
>    - Memanggil `socket(AF_INET, SOCK_DGRAM, 0)`.
>    - Memanggil `bind()` untuk mendaftarkan nomor port lokalnya (misal Port 5000).
>    - Langsung memanggil `recvfrom()` dan tertidur (*blocks*) menunggu kedatangan datagram pertama dari klien mana pun.
> 2. **Klien UDP:**
>    - Memanggil `socket(AF_INET, SOCK_DGRAM, 0)`.
>    - Tidak perlu mengikat port lokal (kernel otomatis memberikan port efemeral).
>    - Langsung memanggil `sendto()` dengan mencantumkan alamat IP dan port tujuan pada setiap pemanggilan.
> 3. **Preservasi Batas Pesan (*Message Boundaries Preserved*):**
>    - Berbeda dengan TCP yang memperlakukan data sebagai aliran byte tanpa batas, **satu pemanggilan `recvfrom()` pada UDP mengembalikan tepat satu datagram lengkap dari satu pemanggilan `sendto()`**. Jika buffer penerima lebih kecil dari ukuran datagram yang tiba, sisa byte akan dibuang seketika (*truncated*).

---

### **4.6 Dekonstruksi Kode Program C: UDP Echo Client & Server dan Pengukuran RTT**

Dalam slide kuliah, program klien UDP dilengkapi dengan pengukuran waktu tunda bolak-balik (**Round-Trip Time / RTT**):

```c
/* Mengukur RTT menggunakan panggilan sistem gettimeofday */
gettimeofday(&start, NULL); /* Catat waktu mulai transmisi */

/* Mengirimkan datagram mandiri langsung ke server */
sendto(sd, sbuf, data_size, 0, (struct sockaddr *)&server, server_len);

/* Menunggu dan menerima datagram balasan */
recvfrom(sd, rbuf, MAXLEN, 0, (struct sockaddr *)&server, &server_len);

gettimeofday(&end, NULL); /* Catat waktu tiba balasan */

/* Kalkulasi keterlambatan bolak-balik dalam milidetik */
d = (end.tv_sec - start.tv_sec) * 1000;
d += ((end.tv_usec - start.tv_usec + 500) / 1000);
printf("Round-Trip Delay: %ld ms\n", d);
```

---

## **5. Protokol Lapisan Aplikasi dan Utilitas Diagnostik IP (Application Protocols & IP Utilities)**

Lapisan aplikasi memuat protokol-protokol tingkat tinggi yang membangun peradaban Internet modern. Berikut adalah dekonstruksi arsitektur dari protokol-protokol utama beserta perkakas diagnostiknya:

---

### **5.1 Protokol Telnet (RFC 854) dan Terminal Maya Jaringan (Network Virtual Terminal / NVT)**

Protokol **Telnet** (beroperasi di atas TCP pada **Port Terkenal 23**) dirancang untuk menyediakan fasilitas komunikasi berorientasi byte dua arah yang memungkinkan pengguna di satu mesin komputer masuk dan berinteraksi dengan mesin remote seolah-olah terminalnya tersambung langsung secara lokal.

![[kdjk-ch2-telnet-nvt-client-server-model-36.png]]

> [!abstract] Dekonstruksi Model NVT: Abstraksi Terminal Maya Universal
> Pada era 1970-an, setiap vendor memiliki jenis terminal fisik dengan kombinasi kode escape keyboard yang berbeda-beda. Telnet memecahkan masalah heterogenitas ini melalui konsep **Network Virtual Terminal (NVT)**:
> 1. **Penyebut Persekutuan Terkecil (*Lowest Common Denominator*):** NVT adalah model terminal imajiner universal yang disepakati bersama.
> 2. **Pemetaan Karakter Dua Arah:** Klien Telnet memetakan kode penekanan tombol lokal ke format NVT; Server Telnet memetakan format NVT ke karakteristik sistem operasi lokalnya.
> 3. **Fungsi Kontrol Server:** NVT mendefinisikan perintah kontrol darurat seperti Interrupt Process (`IP`), Abort Output (`AO`), Are You There (`AYT`), Erase Character (`EC`), dan Erase Line (`EL`).
> 4. **Pemanfaatan Praktis Rekayasawan:** Program telnet dapat digunakan sebagai alat debugging universal untuk "berbicara" langsung dengan server web HTTP (`telnet host 80`) atau server email SMTP (`telnet host 25`) menggunakan perintah teks manual.

---

### **5.2 Protokol Transfer Berkas (FTP - RFC 959): Arsitektur Dua Koneksi TCP**

Protokol **File Transfer Protocol (FTP)** dirancang khusus untuk memindahkan berkas antar-mesin yang memiliki sistem berkas dan struktur penyimpanan berbeda. Ciri paling unik dan legendaris dari arsitektur FTP adalah **pemisahan ke dalam dua koneksi TCP paralel yang independen**:

![[kdjk-ch2-ftp-two-connections-architecture-37.png]]

> [!abstract] Dekonstruksi Arsitektur FTP: Koneksi Kontrol vs Koneksi Data
> Diagram di atas membedah model komputasi FTP:
> 1. **Koneksi Kontrol (*Control Connection* - Port Terkenal 21):**
>    - Dibangun terlebih dahulu menggunakan protokol Telnet dan tetap hidup (*persists*) sepanjang sesi login pengguna.
>    - Dipertukarkan antar **Penafsir Protokol (*Protocol Interpreters* / PI)**.
>    - Hanya menyalurkan string perintah teks (seperti `USER`, `PASS`, `CWD`, `QUIT`) dan kode balasan numerik 3-digit status. **Tidak ada muatan berkas yang pernah dikirim melalui koneksi ini!**
> 2. **Koneksi Data (*Data Connection* - Port 20 / Dinamis):**
>    - Dipertukarkan antar **Proses Transfer Data (*Data Transfer Processes* / DTP)**.
>    - **Bersifat Fana (*Ephemeral*):** Setiap kali pengguna meminta transfer berkas (`RETR`, `STOR`) atau daftar direktori (`LIST`), sebuah koneksi data TCP baru diciptakan khusus untuk tugas tersebut, lalu **segera ditutup (*closed*)** begitu berkas selesai disalurkan.

---

#### **Bedah Forensik Ethereal pada Sesi FTP**

![[kdjk-ch2-ftp-trace-control-connection-setup-38.png]]

> [!abstract] Jejak Paket 1: Pembentukan Koneksi Kontrol FTP (Port 1421 ke Port 21)
> Tangkapan layar di atas memperlihatkan Klien ($\mathtt{192.168.1.132:1421}$) melakukan jabat tangan TCP ke Server ($\mathtt{128.100.132.23:21}$). Server membalas dengan pesan pembuka `Response: 220 pweb.ns.utoronto.ca FTP server ready`. Klien kemudian mengirim perintah otentikasi `Request: USER sirikang` dan server merespons `Response: 331 Password required for sirikang`.

![[kdjk-ch2-ftp-trace-data-connection-ls-39.png]]

> [!abstract] Jejak Paket 2: Pembentukan Koneksi Data untuk Perintah `ls` (NLST)
> Pada frame 31, pengguna mengetikkan `ls`. Server FTP merespons dengan membuka **Koneksi Data TCP baru dari Port 20 menuju port klien 1422**. Seluruh isi daftar teks direktori (12 byte) ditransfer melintasi port 20, dan koneksi data tersebut langsung ditutup dengan pertukaran segmen `FIN, ACK` pada frame 38-42.

![[kdjk-ch2-ftp-trace-data-connection-get-file-40.png]]

> [!abstract] Jejak Paket 3: Pembentukan Koneksi Data Baru untuk Pengunduhan `get index.html` (RETR)
> Pada frame 47, pengguna meminta berkas `get index.html`. Server FTP segera membuka **Koneksi Data TCP baru ketiga pada port yang berbeda (Port 1423)**. Berkas sebesar 125 byte disalurkan melintasi koneksi baru ini, mengonfirmasi secara absolut bahwa setiap transfer berkas melahirkan koneksi data tersendiri.

---

### **5.3 Protokol Transfer Hiperteks (HTTP - RFC 1945 & RFC 2616)**

Protokol **HyperText Transfer Protocol (HTTP)** adalah protokol aplikasi tulang punggung World Wide Web.

#### **Karakteristik Fundamental:**
1. **Nirstatus (*Stateless*):** Server HTTP tidak menyimpan informasi status apa pun mengenai interaksi masa lalu dengan klien. Setiap transaksi permintaan/tanggapan dieksekusi secara mandiri.
2. **HTTP 1.0 vs HTTP 1.1 Persisten:**
   - **HTTP 1.0 (Non-Persistent):** Membuka koneksi TCP baru untuk setiap objek tunggal (HTML, gambar, CSS). Jika sebuah halaman memuat 10 gambar, browser harus melakukan 11 kali jabat tangan TCP beruntun yang memboroskan latensi RTT:
     
     $$T_{\text{non-persistent}} = \sum_{i=1}^{N_{\text{obj}}} \left( 2 \cdot \text{RTT} + \frac{L_i}{R} \right)$$
     
   - **HTTP 1.1 (Persistent Default):** Menggunakan satu koneksi TCP tunggal yang tetap terbuka untuk mengambil seluruh objek halaman web secara beruntun (*pipelining*), memangkas waktu tunda secara dramatis:
     
     $$T_{\text{persistent}} = 2 \cdot \text{RTT} + \sum_{i=1}^{N_{\text{obj}}} \frac{L_i}{R}$$

---

#### **Format Pesan Permintaan (Request) & Tanggapan (Response) HTTP**

```
[Format Pesan Request HTTP]
<Method> <URL> <HTTP-Version>\r\n          <-- Request Line
<Header-Name>: <Header-Value>\r\n          <-- Headers (Host, User-Agent, dll.)
\r\n                                       <-- Baris Kosong Pemisah
<Entity Body / Form Data>                  <-- Muatan (Opsional pada POST/PUT)

[Format Pesan Response HTTP]
<HTTP-Version> <Status-Code> <Message>\r\n <-- Status Line (e.g. HTTP/1.1 200 OK)
<Header-Name>: <Header-Value>\r\n          <-- Headers (Content-Type, Set-Cookie)
\r\n                                       <-- Baris Kosong Pemisah
<Entity Body / Berkas Dokumen HTML>        <-- Muatan Berkas Sebenarnya
```

![[kdjk-ch2-http-response-trace-headers-cookies-41.png]]

> [!abstract] Dekonstruksi Pesan Tanggapan HTTP/1.1 200 OK
> Tangkapan layar Ethereal di atas memperlihatkan status line: `HTTP/1.1 200 OK\r\n`, informasi software web server: `Server: Netscape-Enterprise/4.1\r\n`, timestamp transmisi, jenis MIME konten: `Content-type: text/html\r\n`, dan perintah penutupan saluran: `Connection: close\r\n`.

---

#### **Server Proksi Web (*Proxy Server*) dan Caching**

Untuk mengurangi kemacetan bandwidth saluran tulang punggung (*backbone*) dan memangkas waktu tunggu pemuatan dokumen bagi pengguna, penyedia jasa internet (ISP) menggelar **Server Proksi Web (*Web Proxy Server*)**:
- Peramban web klien dikonfigurasi untuk pertama kali mengarahkan seluruh permintaan GET ke server proksi ISP lokal.
- Jika objek yang diminta sudah tersimpan di memori cache proksi (*cache hit*), proksi langsung mengembalikan berkas tersebut seketika kepada klien tanpa menyentuh server asal di belahan benua lain.
- Jika objek belum ada (*cache miss*), proksi mengambil berkas dari server asal, menyimpannya di cache lokal untuk pengguna lain di masa depan, lalu meneruskannya ke klien.

---

#### **Cookie dan Manajemen Sesi Web (*Web Sessions*)**

Karena HTTP bersifat nirstatus (*stateless*), aplikasi modern seperti toko daring (*online shopping cart*) atau portal perbankan membutuhkan mekanisme untuk melacak identitas sesi pengguna melintasi beberapa klik halaman yang berbeda. Solusinya adalah teknologi **Cookie**:

![[kdjk-ch2-http-cookie-24-hex-id-trace-42.png]]

> [!abstract] Dekonstruksi Mekanisme Header Cookie: Identifikasi Klien 24 Digit Heksadesimal
> Gambar di atas memperlihatkan field header HTTP:
> 
> $$\mathtt{Cookie:\ RMID=80e7478f5a393db9fc19f2c4;\ NYT\text{-}S=1002xv091grjagxb2AZ90xq41qdEe\dots}$$
> 
> 1. Ketika pengguna pertama kali mengakses situs web, server menghasilkan nomor identifikasi unik (*Unique Client ID*) yang berupa string heksadesimal acak sepanjang 24 digit (misalnya `80e7478f5a393db9fc19f2c4`).
> 2. Server menyisipkan header `Set-Cookie:` pada pesan tanggapannya.
> 3. Peramban klien menyimpan string ID ini di dalam berkas penyimpanan cookie lokal beserta batas tanggal kedaluwarsanya (*expiration date*).
> 4. Pada setiap klik tautan berikutnya ke situs yang sama, peramban klien secara otomatis menyematkan header `Cookie: [ID]` pada pesan permintaannya. Server mencocokkan ID tersebut dengan basis data internalnya untuk mengenali profil keranjang belanja atau status login pengguna.

---

### **5.4 Utilitas Diagnostik Jaringan TCP/IP**

Sistem operasi menyediakan perkakas baris perintah (*command-line utilities*) esensial untuk mendiagnosis kesehatan, konektivitas, dan statistik jaringan:

#### **1. PING (Packet Internet Groper)**
- **Fungsi:** Menguji apakah suatu host tujuan dapat dijangkau (*reachable*) melintasi jaringan dan mengukur latensi waktu tunda bolak-balik (**Round-Trip Time / RTT**).
- **Mekanisme Protokol:** Beroperasi di atas protokol kendali lapisan jaringan **ICMP (*Internet Control Message Protocol*)**. PING memancarkan pesan **ICMP Echo Request (Tipe 8)** dengan nomor urutan. Komputer tujuan wajib merespons dengan memancarkan balik pesan **ICMP Echo Reply (Tipe 0)**.
- **Keluaran Statistik:** Menampilkan persentase paket hilang (*packet loss*), serta waktu tempuh minimum, maksimum, dan rata-rata (*Average RTT*).

---

#### **2. TRACEROUTE (Traceroute / Tracert)**
- **Fungsi:** Memetakan dan menampilkan secara transparan seluruh rute rantai router perantara (*hop-by-hop routers*) yang dilalui oleh paket dari host lokal menuju host target di belahan dunia lain.

![[kdjk-ch2-traceroute-hop-by-hop-route-trace-43.png]]

> [!abstract] Dekonstruksi Alur Kerja Traceroute: Pemanfaatan Cerdas Field TTL & ICMP Time Exceeded
> Tangkapan layar di atas menampilkan penelusuran rute nyata dari komputer rumahan (*Home Network*) melintasi jaringan kabel ISP Rogers, tulang punggung transit Hydro One dan Shaw Net, hingga bermuara di server Universitas Toronto ($\mathtt{www.comm.utoronto.ca}$):
> 
> **Mekanisme Rekayasa Traceroute:**
> 1. Traceroute memanfaatkan field **Time-to-Live (TTL)** pada header paket IP. Setiap kali paket melintasi sebuah router, router wajib mengurangi nilai TTL sebesar 1 ($\text{TTL} = \text{TTL} - 1$). Jika $\text{TTL} = 0$, router wajib memusnahkan paket tersebut dan mengirimkan pesan kesalahan **ICMP Time Exceeded (Tipe 11)** kembali ke pengirim.
> 2. **Lompatan 1:** Traceroute mengirim paket probe UDP dengan nilai $\mathbf{\text{TTL} = 1}$. Router pertama di rumah ($\mathtt{192.168.2.1}$) mengurangi TTL menjadi 0, membuang paket, dan mengirimkan pesan ICMP Time Exceeded. Traceroute mencatat alamat IP dan latensi router pertama tersebut ($1\text{ ms}$).
> 3. **Lompatan 2:** Traceroute mengirim paket probe dengan nilai $\mathbf{\text{TTL} = 2}$. Router pertama meneruskannya dengan $\text{TTL}=1$, dan router kedua ($\mathtt{10.202.128.1}$) membuangnya saat $\text{TTL}=0$, mengungkapkan identitas hop kedua.
> 4. Proses berlanjut dengan $\text{TTL} = 3, 4, 5, \dots$ secara bertahap hingga hop ke-17 di mana server tujuan akhir tercapai (yang membalas dengan pesan ICMP Port Unreachable karena probe dikirim ke port acak yang tidak aktif), menyelesaikan penelusuran rute secara sempurna!

---

#### **3. IPCONFIG (Interface Configuration)**
- **Fungsi:** Perkakas bawaan Microsoft Windows untuk menampilkan status dan konfigurasi seluruh antarmuka jaringan TCP/IP yang terpasang pada komputer.
- **Informasi yang Ditampilkan:** Alamat IPv4 lokal, Subnet Mask, Default Gateway, Alamat Fisik MAC kartu jaringan, dan alamat Server DNS.
- **Perintah Kunci:** `ipconfig /all` untuk rincian menyeluruh; `ipconfig /release` dan `ipconfig /renew` untuk melepaskan dan meminta pembaruan sewa alamat IP secara dinamis dari server DHCP.

---

#### **4. NETSTAT (Network Statistics)**
- **Fungsi:** Menginspeksi status aktif koneksi jaringan, tabel perutean host, antarmuka driver, serta statistik performa protokol tumpukan TCP/IP.

![[kdjk-ch2-netstat-protocol-statistics-report-44.png]]

> [!abstract] Dekonstruksi Laporan Statistik Protokol Netstat
> Laporan diagnostik di atas membeberkan kesehatan metrik jaringan internal host:
> - **IPv4 Statistics:** Jumlah paket diterima ($71{,}271$), tidak ada header galat, tidak ada paket terbuang.
> - **ICMPv4 Statistics:** Jumlah pesan echo request dan reply yang diproses sistem.
> - **TCP Statistics:** Jumlah pembukaan aktif (*Active Opens* = $798$), pembukaan pasif (*Passive Opens* = $17$), percobaan koneksi gagal ($13$), total segmen yang diterima ($64{,}443$), segmen terkirim ($63{,}724$), dan jumlah segmen yang ditransmisikan ulang akibat galat (*Segments Retransmitted* = $80$).

---

#### **5. TCPDUMP dan Penganalisis Protokol Jaringan (Ethereal / Wireshark)**
- **Fungsi:** Menangkap (*sniffing*) seluruh bingkai data yang melintasi antarmuka kartu jaringan secara fisik dengan mengaktifkan mode tanpa pandang bulu (*promiscuous mode*).
- **Kemampuan Analisis:** Menerapkan filter logika untuk memilah aliran protokol tertentu, memeriksa byte mentah hingga tingkat bit biner, serta mendiagnosis kesalahan konfigurasi dan celah keamanan sistem jaringan.

## **6. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Bab 2 ini menetapkan prinsip perancangan modular dalam sistem telekomunikasi melalui dekonstruksi arsitektur berlapis, menghubungkan konsep abstrak penyedia layanan dan protokol ke dalam implementasi praktis tumpukan TCP/IP dan pemrograman soket. Ruang lingkup bahasan mencakup pembandingan komparatif Model Referensi 7-Lapis OSI dengan arsitektur jam pasir TCP/IP, formalisasi mekanisme enkapsulasi dan pembagian unit data (SDU/PDU), penelusuran paket melintasi jaringan heterogen dan analisis forensik Ethereal, perancangan perangkat lunak jaringan menggunakan Berkeley Sockets API dalam bahasa C, hingga telaah operasional protokol aplikasi (Telnet, FTP, HTTP) dan utilitas diagnostik sistem (Ping, Traceroute, Ipconfig, Netstat, Tcpdump).

---

### **Ringkasan per Subbab**

#### **Subbab 2.1: Protocols, Services & Layering**
Subbab ini menguraikan bahwa komunikasi antar-mesin yang rumit harus dipartisi ke dalam kelompok fungsi modular yang terdefinisi secara presisi melalui prinsip *layering*. Setiap lapisan ke-$n$ mengeksekusi protokol komunikasi tertentu untuk menyediakan kapabilitas layanan pertukaran data yang terdefinisi kepada lapisan ke-$(n+1)$ di atasnya. Studi kasus penjelajahan web membuktikan bagaimana aplikasi HTTP memanfaatkan layanan aliran byte andal TCP yang dibangun di atas transmisi paket IP nirkoneksi, didukung oleh resolusi nama alamat terdistribusi DNS.

#### **Subbab 2.2: OSI Reference Model**
Subbab ini memaparkan model standar internasional 7-lapis ISO/OSI yang membedakan secara tegas protokol ujung-ke-ujung (Lapisan 4–7 pada host) dengan protokol lompatan simpul (Lapisan 1–3 pada router perantara). Diuraikan pandangan terpadu OSI mengenai entitas lapisan, titik akses layanan (SAP), transformasi unit data layanan (SDU) menjadi unit data protokol (PDU) melalui penambahan header protokol, serta empat primitif interaksi vertikal (Request, Indication, Response, Confirm). Pembahasan juga membuktikan bahwa lapisan sesi dan presentasi pada praktiknya diserap langsung ke dalam lapisan aplikasi pada arsitektur Internet modern.

#### **Subbab 2.3: TCP/IP Architecture & Layer Collaboration**
Subbab ini membedah arsitektur jam pasir Internetwork di mana protokol IP bertindak sebagai titik penyempitan universal yang mengikat keanekaragaman aplikasi di atasnya dengan ratusan teknologi transmisi fisik di bawahnya. Melalui topologi multi-LAN nyata, ditelusuri perbedaan mendasar antara pengiriman intra-LAN (di mana pengirim langsung membungkus paket IP ke frame fisik tujuan) dengan perutean antar-LAN (di mana pengirim membungkus paket IP ke frame fisik router gerbang). Verifikasi empiris dilakukan melalui penganalisis paket Ethereal yang membeberkan secara forensik field header Ethernet II, IPv4, TCP, dan payload HTTP.

#### **Subbab 2.4: Berkeley Sockets API**
Subbab ini menguraikan antarmuka pemrograman aplikasi standar sistem operasi yang mengabstraksikan soket jaringan sebagai deskriptor berkas integer di ruang pengguna. Dipaparkan alur mesin status lengkap untuk komunikasi berorientasi aliran TCP (siklus `socket`, `bind`, `listen`, `accept`, `read`, `write`, `close` pada server pasif dan `socket`, `connect`, `write`, `read`, `close` pada klien aktif) serta komunikasi datagram tanpa koneksi UDP (panggilan mandiri `sendto` dan `recvfrom`). Analisis kode C membuktikan bagaimana struktur alamat `sockaddr_in` dan fungsi jaringan digunakan untuk membangun aplikasi echo dan mengukur keterlambatan RTT.

#### **Subbab 2.5: Application Layer Protocols & IP Utilities**
Subbab ini mendekonstruksi arsitektur operasional protokol aplikasi klasik: Telnet berbasis abstraksi Network Virtual Terminal (NVT); FTP yang menerapkan pemisahan inovatif antara koneksi kontrol permanen (Port 21) dan koneksi data fana (Port 20 / dinamis) per berkas; serta HTTP yang bersifat nirstatus namun diperkaya oleh manajemen sesi cookie 24 digit heksadesimal, operasi persisten HTTP 1.1, dan akselerasi server proksi caching. Pembahasan ditutup dengan mekanisme teknis utilitas diagnostik jaringan: pengujian RTT oleh Ping (ICMP Echo), pemetaan rute hop-by-hop oleh Traceroute (eksploitasi cerdas field IP TTL dan ICMP Time Exceeded), inspeksi antarmuka Ipconfig, laporan statistik protokol Netstat, serta penangkapan frame mentah oleh Tcpdump.

---

### **Poin Kunci**

> [!important] Poin Kunci Teoretis & Matematis Bab 2
> 1. **Relasi Formal Enkapsulasi Unit Data (SDU ke PDU):**
>    Data murni yang diserahkan oleh lapisan atas ($n\text{-SDU}$) dibungkus oleh lapisan ke-$n$ dengan menyisipkan header protokol ($H_n$) dan trailer ($T_n$):
>    $$\text{PDU}_n = H_n \mathbin{\Vert} \text{SDU}_n \mathbin{\Vert} T_n$$
> 2. **Formulasi Matematis Segmentasi & Rekonstruksi:**
>    Bila ukuran SDU melampaui MTU lapisan bawah, SDU didekomposisi menjadi $k$ fragmen PDU independen yang disatukan kembali di penerima:
>    $$\text{SDU}_n = \bigcup_{i=1}^k \text{Muatan}(\text{PDU}_{n, i})$$
> 3. **Identitas Unik 4-Tupel Asosiasi Koneksi TCP:**
>    Setiap koneksi aliran TCP di seluruh dunia dibedakan secara unik oleh kombinasi empat parameter:
>    $$\text{Conn}_{\text{ID}} = (\text{IP}_{\text{sumber}},\ \text{Port}_{\text{sumber}},\ \text{IP}_{\text{tujuan}},\ \text{Port}_{\text{tujuan}})$$
> 4. **Pengukuran Waktu Tunda Bolak-Balik (Round-Trip Time / RTT):**
>    Keterlambatan jaringan pada pengujian Ping dan Klien UDP dihitung melalui selisih timestamp mikrosekon:
>    $$\Delta t = t_{\text{tanggapan}} - t_{\text{transmisi}} = 2 \cdot t_{\text{propagasi}} + t_{\text{pemrosesan}} + t_{\text{antrean}}$$
> 5. **Analisis Komparatif Latensi Pemuatan Objek Web HTTP:**
>    Untuk mengambil $N_{\text{obj}}$ objek web melintasi saluran berkapasitas $R\text{ bps}$:
>    - *HTTP 1.0 (Non-Persistent):* $T_{\text{non-persistent}} = \sum_{i=1}^{N_{\text{obj}}} \left( 2 \cdot \text{RTT} + \frac{L_i}{R} \right)$
>    - *HTTP 1.1 (Persistent Pipelined):* $T_{\text{persistent}} = 2 \cdot \text{RTT} + \sum_{i=1}^{N_{\text{obj}}} \frac{L_i}{R}$
> 6. **Hierarki Tiga Tingkat Pengalamatan Internet:**
>    Nama Simbolis FQDN (dipecahkan oleh DNS) $\longrightarrow$ Alamat Logis IPv4 32-bit (Net ID + Host ID) $\longrightarrow$ Alamat Fisik MAC 48-bit (OUI Vendor 24-bit + Serial Pabrikan 24-bit).
> 7. **Mekanisme Pelacakan Rute Traceroute Berbasis TTL:**
>    Setiap paket probe dengan nilai $\text{TTL} = k$ akan dipaksa kedaluwarsa ($\text{TTL} = 0$) tepat di router ke-$k$, memicu pengiriman pesan kesalahan **ICMP Time Exceeded (Tipe 11)** yang membocorkan alamat IP router tersebut ke pengirim.

---

### **Tabel Perbandingan**

#### **Tabel 1: Komparasi Arsitektural Model OSI 7-Lapis vs Model Internet TCP/IP**

| Parameter Komparasi | Model Referensi 7-Lapis OSI (ISO) | Model Tumpukan Internet TCP/IP (IETF) |
| :--- | :--- | :--- |
| **Jumlah Lapisan** | 7 Lapisan (Physical, Data Link, Network, Transport, Session, Presentation, Application) | 4–5 Lapisan (Network Interface, Internet, Transport, Application) |
| **Filosofi Desain** | Teoretis formal sebelum implementasi protokol dibangun | Praktis pragmatis (protokol dibuat dan diuji terlebih dahulu) |
| **Lapisan Presentasi & Sesi** | Berdiri mandiri sebagai lapisan generik terpisah | Ditiadakan dan diserap langsung ke dalam Lapisan Aplikasi |
| **Lapisan Jaringan (Layer 3)** | Mendukung mode Connectionless dan Connection-Oriented (CONS) | Hanya mendukung mode Connectionless Datagram murni (IP) |
| **Lapisan Transport (Layer 4)** | Hanya berorientasi koneksi penuh (TP0 hingga TP4) | Mendukung Connection-Oriented (TCP) dan Connectionless (UDP) |
| **Penerimaan Pasar Dunia** | Gagal secara komersial; dipertahankan sebagai model konsep akademik | Sukses mendominasi 100% infrastruktur telekomunikasi global |

---

#### **Tabel 2: Komparasi Pemrograman Soket Mode Aliran TCP vs Mode Datagram UDP**

| Kriteria Evaluasi | Soket TCP (`SOCK_STREAM`) | Soket UDP (`SOCK_DGRAM`) |
| :--- | :--- | :--- |
| **Tipe Layanan** | Berorientasi aliran byte andal (*Byte stream*) | Datagram mandiri tanpa koneksi (*Packet/Datagram*) |
| **Panggilan Sistem Server** | `socket()`, `bind()`, `listen()`, `accept()`, `read()`, `write()`, `close()` | `socket()`, `bind()`, `recvfrom()`, `sendto()`, `close()` |
| **Panggilan Sistem Klien** | `socket()`, `connect()`, `write()`, `read()`, `close()` | `socket()`, `sendto()`, `recvfrom()`, `close()` |
| **Perilaku Deskriptor Soket** | `accept()` melahirkan `new_sd` baru untuk klien, `sd` asli tetap siaga | Menggunakan satu deskriptor tunggal untuk seluruh klien |
| **Preservasi Batas Pesan** | Tidak ada batas pesan (aliran byte kontinu saling menyatu) | Batas pesan terjaga utuh (*1 sendto = 1 recvfrom*) |
| **Overhead & Kecepatan** | Ada penundaan jabat tangan 3-way, overhead memori kernel | Tanpa setup, transmisi seketika, konsumsi memori minimal |

---

#### **Tabel 3: Komparasi Protokol Lapisan Aplikasi (Telnet vs FTP vs HTTP)**

| Karakteristik Teknis | Telnet (RFC 854) | File Transfer Protocol (RFC 959) | HyperText Transfer Protocol (RFC 2616) |
| :--- | :--- | :--- | :--- |
| **Fungsi Utama** | Terminal maya interaktif remote | Pengunduhan dan pengunggahan berkas | Pengambilan dokumen web hiperteks |
| **Jumlah Koneksi TCP** | 1 Koneksi tunggal (Port 23) | **2 Koneksi paralel** (Port 21 Kontrol & Port 20 Data) | 1 Koneksi tunggal (Port 80) |
| **Format Komunikasi** | Aliran karakter byte NVT | Perintah teks ASCII dan balasan kode 3-digit | Baris teks ASCII (Request/Response) dan konten MIME |
| **Sifat Status Koneksi** | State-dependent (sesi login aktif) | State-dependent (direktori kerja terlacak) | **Stateless murni** (dibantu oleh Cookie) |
| **Masa Hidup Koneksi** | Tetap hidup sepanjang sesi interaktif | Koneksi kontrol tetap hidup; koneksi data fana | Non-persistent (1.0) atau Persistent (1.1) |

---

#### **Tabel 4: Komparasi HTTP 1.0 Non-Persistent vs HTTP 1.1 Persistent**

| Dimensi Performa | HTTP 1.0 (RFC 1945) | HTTP 1.1 (RFC 2616) |
| :--- | :--- | :--- |
| **Kebijakan Koneksi TCP** | *Non-Persistent* (1 objek web = 1 koneksi TCP baru) | *Persistent by Default* (Banyak objek dalam 1 TCP) |
| **Overhead Jabat Tangan** | Setiap berkas gambar membayar $2 \times \text{RTT}$ koneksi | Jabat tangan TCP hanya terjadi sekali di awal sesi |
| **Penyaluran Beruntun (*Pipelining*)** | Tidak didukung (harus menunggu respons sebelum request baru) | Didukung (klien dapat mengirim banyak GET sekaligus) |
| **Beban Server Web** | Server kewalahan mengelola ribuan soket TCP dalam status `TIME_WAIT` | Memangkas jumlah soket aktif dan konsumsi memori server |
| **Kecepatan Rendering Halaman** | Lambat dan tersendat pada halaman kaya grafis | Jauh lebih cepat dan mulus berkat utilisasi jendela TCP |

---

### **Kesimpulan Bab**
Setelah mempelajari Bab 2 ini, pembaca diharapkan mampu menguasai arsitektur berlapis sebagai prinsip rekayasa yang memecahkan kompleksitas komunikasi modern, memahami secara presisi bagaimana data dienkapasulasi dari unit SDU menjadi frame fisik, melacak pergerakan paket melintasi router dan subnet berbeda menggunakan analisis penganalisis paket, mengimplementasikan program klien-server menggunakan Berkeley Sockets API untuk protokol TCP dan UDP dalam bahasa C, serta mendiagnosis anomali jaringan menggunakan perkakas diagnostik berbasis ICMP dan pemantau soket sistem operasi.

---

## **7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep berikut merangkum sintesis holistik seluruh materi **Pertemuan 2**, menghubungkan prinsip pemisahan lapisan modular, studi kasus penelusuran web end-to-end, taksonomi 7-lapis model OSI, mekanisme enkapsulasi SDU/PDU, arsitektur jam pasir TCP/IP, penelusuran paket intra dan antar-LAN, pemrograman soket jaringan Berkeley (TCP & UDP), protokol aplikasi terpopuler, hingga perkakas diagnostik jaringan:

```mermaid
flowchart TD
    classDef header fill:#1e3a8a,stroke:#1e40af,stroke-width:2px,color:#ffffff,font-weight:bold
    classDef foundation fill:#eff6ff,stroke:#3b82f6,stroke-width:1.5px,color:#1e3a8a
    classDef osi fill:#fef3c7,stroke:#f59e0b,stroke-width:1.5px,color:#92400e
    classDef tcpip fill:#ecfdf5,stroke:#10b981,stroke-width:1.5px,color:#065f46
    classDef sockets fill:#f3e8ff,stroke:#a855f7,stroke-width:1.5px,color:#6b21a8
    classDef app fill:#ffe4e6,stroke:#f43f5e,stroke-width:1.5px,color:#9f1239

    Root["<b>APLIKASI DAN ARSITEKTUR BERLAPIS</b><br/>(MK KDJK - IPB University)<br/>Leon-Garcia & Widjaja - Bab 2"]:::header

    %% Cabang 1: Protokol, Layanan & Prinsip Berlapis
    Root --> C1["<b>1. Protokol, Layanan & Prinsip Berlapis</b><br/>&bull; Reduksi Kompleksitas Desain Modular<br/>&bull; Independensi Antar-Lapisan<br/>&bull; Definisi Formal: Sintaksis & Semantik<br/>&bull; Taksonomi: App, Transport, Network"]:::foundation

    C1 --> C1_Web["<b>Studi Kasus: Web Browsing End-to-End</b><br/>&bull; Fase 1: Resolusi DNS Port 53 UDP<br/>&bull; Fase 2: TCP 3-Way Handshake Port 80<br/>&bull; Fase 3: Transaksi HTTP GET & 200 OK<br/>&bull; Ketergantungan Hierarkis Lapisan"]:::foundation

    C1 --> C1_DNS["<b>Arsitektur DNS Terdistribusi</b><br/>&bull; Basis Data Pohon Hierarkis Global<br/>&bull; Server Nama Lokal ISP (Resolver)<br/>&bull; 13 Server Nama Akar (Root A-M)<br/>&bull; Server TLD & Otoritatif Domain<br/>&bull; Karakteristik UDP: Ringan & Tanpa Garansi"]:::foundation

    %% Cabang 2: Model Referensi 7-Lapis OSI
    Root --> C2["<b>2. Model Referensi 7-Lapis OSI</b><br/>&bull; Standar Terbuka ISO 1970-an<br/>&bull; Arsitektur Konseptual Berlapis<br/>&bull; Protokol Peer & Entitas Lapisan<br/>&bull; Layanan Connection-Oriented vs Connectionless"]:::osi

    C2 --> C2_Layers["<b>Taksonomi 7 Lapisan OSI</b><br/>&bull; L1 Fisik: Transmisi Bit Mentah<br/>&bull; L2 Tautan Data: Framing & MAC<br/>&bull; L3 Jaringan: Perutean Paket Hop-by-Hop<br/>&bull; L4 Transport: End-to-End Byte Stream<br/>&bull; L5 Sesi: Manajemen Dialog Inter-Host<br/>&bull; L6 Presentasi: Enkripsi & Format Data<br/>&bull; L7 Aplikasi: Antarmuka Proses Pengguna"]:::osi

    C2 --> C2_Enkap["<b>Mekanisme Enkapsulasi & Primitif</b><br/>&bull; Relasi SDU vs PDU: SDU + Header = PDU<br/>&bull; Service Access Point (SAP) Antar-Lapisan<br/>&bull; Primitif: Request, Indication, Response, Confirm<br/>&bull; Segmentasi & Rekonstruksi (MTU Bound)<br/>&bull; Multiplexing & Demultiplexing via Tag/Port<br/>&bull; Trailer FCS: Deteksi Galat Siklik CRC"]:::osi

    %% Cabang 3: Arsitektur TCP/IP & Kolaborasi Antar-Lapisan
    Root --> C3["<b>3. Arsitektur TCP/IP & Kolaborasi Lapisan</b><br/>&bull; Filosofi Jaringan dari Jaringan<br/>&bull; Model Jam Pasir: IP sebagai Titik Sempit<br/>&bull; Desentralisasi & Forwarding Best-Effort<br/>&bull; Alamat 3 Tingkat: Domain, IP 32-bit, MAC 48-bit"]:::tcpip

    C3 --> C3_Trace["<b>Penelusuran Paket Inter/Intra-LAN</b><br/>&bull; Intra-LAN: MAC Tujuan Langsung Host<br/>&bull; Inter-LAN: MAC Tujuan = Default Gateway Router<br/>&bull; Transmutasi Media: Ethernet Frame ke HDLC/PPP<br/>&bull; IP TTL Decrement & Checksum Recalculation<br/>&bull; Dekapsulasi & Multiplexing Port di Host Tujuan"]:::tcpip

    C3 --> C3_Forensik["<b>Analisis Forensik Wireshark / Ethereal</b><br/>&bull; Panel Atas: Urutan Kronologis Frame<br/>&bull; Panel Tengah: Dekonstruksi Hierarki Enkapsulasi<br/>&bull; Panel Bawah: Payload Heksadesimal & ASCII<br/>&bull; Verifikasi Header: Frame -> IP -> TCP/UDP -> HTTP"]:::tcpip

    %% Cabang 4: Berkeley Sockets API
    Root --> C4["<b>4. Berkeley Sockets API</b><br/>&bull; Abstraksi Titik Ujung Komunikasi OS<br/>&bull; File Descriptor Bilangan Bulat Integer<br/>&bull; Jembatan User Space ke Kernel Space<br/>&bull; Struktur Data sockaddr_in & Port"]:::sockets

    C4 --> C4_TCP["<b>Mode TCP Stream (Byte-Stream)</b><br/>&bull; Server: socket() -> bind() -> listen() -> accept()<br/>&bull; Klien: socket() -> connect() Aktif<br/>&bull; Pertukaran Data: read()/write() & send()/recv()<br/>&bull; Penutupan Anggun: close() 4-Way FIN Handshake<br/>&bull; Garansi: Andal, Urut, Bebas Duplikasi"]:::sockets

    C4 --> C4_UDP["<b>Mode UDP Datagram (Connectionless)</b><br/>&bull; Operasi Langsung: sendto() & recvfrom()<br/>&bull; Tanpa Handshake: Overhead Rendah & Cepat<br/>&bull; Preservasi Batas Pesan (Message Boundary)<br/>&bull; Pengukuran RTT Presisi (Round-Trip Time)<br/>&bull; Sangat Cocok untuk DNS, Streaming, VoIP, Game"]:::sockets

    %% Cabang 5: Protokol Aplikasi & Utilitas Diagnostik IP
    Root --> C5["<b>5. Protokol Aplikasi & Utilitas IP</b><br/>&bull; Lapisan Teratas Tumpukan TCP/IP<br/>&bull; Protokol Standar RFC IETF<br/>&bull; Port Terkenal (Well-Known Ports 0-1023)<br/>&bull; Diagnostik & Pemantauan Sistem Jaringan"]:::app

    C5 --> C5_Protocols["<b>Protokol Lapisan Aplikasi Utama</b><br/>&bull; Telnet (RFC 854): Terminal Maya NVT (Port 23)<br/>&bull; FTP (RFC 959): 2 Koneksi (Kontrol 21 & Data 20)<br/>&bull; HTTP (RFC 1945/2616): Web Stateless (Port 80)<br/>&bull; HTTP 1.0 (Non-Persistent) vs 1.1 (Persistent/Pipelined)<br/>&bull; Proxy Caching & Header Cookie (State Management)"]:::app

    C5 --> C5_Utils["<b>Utilitas Diagnostik TCP/IP</b><br/>&bull; Ping: Uji Keterjangkauan via ICMP Echo<br/>&bull; Traceroute: Pemetaan Hop via IP TTL Exceeded<br/>&bull; Ipconfig/Ifconfig: Konfigurasi IP, Subnet, Gateway<br/>&bull; Netstat: Monitoring Soket Aktif & Port Listening<br/>&bull; Tcpdump / Wireshark: Packet Sniffing & Capture"]:::app
```

> [!tip] Cara Membaca Peta Konsep
> 1. **Titik Pusat (Biru Tua):** Mewakili tema besar Bab 2 mengenai aplikasi dan arsitektur berlapis (*Applications and Layered Architectures*).
> 2. **Cabang Fondasi (Biru Muda):** Pahami alasan pemisahan lapisan melalui studi kasus web browsing 3-fase dan arsitektur DNS terdistribusi sebelum melangkah ke model referensi formal.
> 3. **Cabang OSI Model (Kuning/Emas):** Pelajari taksonomi 7-lapis standar ISO, mekanisme enkapsulasi SDU/PDU, SAP, serta 4 primitif interaksi vertikal antar-lapisan.
> 4. **Cabang TCP/IP (Hijau Zamrud):** Amati bagaimana Internet menyederhanakannya menjadi arsitektur jam pasir (IP sebagai leher sempit), perutean paket melintasi router intra/inter-LAN, dan verifikasi forensik paket di Wireshark.
> 5. **Cabang Sockets API (Ungu):** Pelajari jembatan pemrograman antara *User Space* dan *Kernel Space* untuk mode TCP Stream yang andal dan mode UDP Datagram yang ringan.
> 6. **Cabang Aplikasi & Diagnostik (Merah Muda):** Tuntaskan pada protokol aplikasi standar (Telnet, FTP, HTTP) serta alat diagnostik administrator jaringan (Ping, Traceroute, Netstat, Tcpdump).

---

## **8. Tag & Link Terkait**

- **Internal Vault Links:**
  - [[Sesi UTS_KDJK]] — Basis Pengetahuan Komprehensif Komunikasi Data dan Jaringan Komputer
  - [[Sesi UTS_Analgor]] — Analisis Kompleksitas Algoritme dan Graf Perutean Terdistribusi
  - [[K1-K7]] — Infrastruktur Komputasi Klien-Server dan Manajemen Basis Data Perusahaan
  - [[AI]] — Agen Komputasi Terdistribusi dan Sistem Cerdas Jaringan
- **Topical Tags:**
  - `#komunikasi-data`
  - `#jaringan-komputer`
  - `#kdjk`
  - `#osi-model`
  - `#tcp-ip`
  - `#berkeley-sockets`
  - `#http-protocol`
  - `#ftp-protocol`
  - `#dns-architecture`
  - `#wireshark-ethereal`
  - `#traceroute`
  - `#icmp`
  - `#semester-5`
  - `#ipb-university`

---

# **📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ketiga ini mengupas secara komprehensif **Dasar-dasar Sistem Komunikasi Data Bagian 1** merujuk pada kurikulum Departemen Ilmu Komputer IPB University dan literatur klasik Alberto Leon-Garcia & Indra Widjaja. Pembahasan difokuskan pada lima pilar fundamental: (1) **Deret dan Transformasi Sinyal**, mencakup analisis Fourier domain waktu vs domain frekuensi, spektrum harmonik, proses konversi analog-ke-digital (ADC/PCM) dan rekonstruksi digital-ke-analog (DAC/sinc); (2) **Karakteristik Sinyal Analog & Digital**, membedakan kontinum gelombang sinusoidal dengan pulsa tegangan diskret, serta keunggulan mutlak regenerator digital atas akumulasi derau penguat analog; (3) **Representasi Informasi Digital**, menguraikan sifat data blok vs aliran (*stream*), formulasi waktu transmisi total satu arah ($t_{\text{prop}} + L/R$), teori kompresi *lossless* vs *lossy*, serta studi kasus multimedia citra RGB, suara telepon PCM 64 kbps, dan video digital; (4) **Karakteristik Kanal Komunikasi**, menelaah model sistem transmisi pemancar-kanal-penerima, kanal lolos-rendah ideal ($W_c$), respons impuls, pelebaran dispersif, fenomena dering pulsa (*ringing*), dan interferensi antar-simbol (ISI); serta (5) **Keterbatasan Fundamental pada Transmisi Digital**, membedah Kriteria Laju Nyquist bebas ISI ($2 W_c$ pulsa/detik), pensinyalan multi-level, sifat derau termal Gaussian AWGN, dan pembuktian Teorema Kapasitas Kanal Shannon ($C = W_c \log_2(1+\text{SNR})$) beserta evaluasi numerik keandalan transmisi data.

---

## **📑 Daftar Isi**

- [[#1. Deret dan Transformasi Sinyal (Fourier Series, Transform, and Signal Conversion)|1. Deret dan Transformasi Sinyal (Fourier Series, Transform, and Signal Conversion)]]
  - [[#1.1 Domain Waktu vs Domain Frekuensi: Representasi Ganda Sinyal|1.1 Domain Waktu vs Domain Frekuensi: Representasi Ganda Sinyal]]
  - [[#1.2 Deret Fourier untuk Sinyal Periodik dan Spektrum Harmonik|1.2 Deret Fourier untuk Sinyal Periodik dan Spektrum Harmonik]]
  - [[#1.3 Transformasi Fourier untuk Sinyal Aperiodik dan Pulsa Digital|1.3 Transformasi Fourier untuk Sinyal Aperiodik dan Pulsa Digital]]
  - [[#1.4 Transformasi Analog-ke-Digital (ADC): Pencuplikan, Kuantisasi, dan PCM|1.4 Transformasi Analog-ke-Digital (ADC): Pencuplikan, Kuantisasi, dan PCM]]
  - [[#1.5 Transformasi Digital-ke-Analog (DAC): Rekonstruksi Lolos-Rendah dan Interpolasi Sinc|1.5 Transformasi Digital-ke-Analog (DAC): Rekonstruksi Lolos-Rendah dan Interpolasi Sinc]]
- [[#2. Karakteristik Sinyal Analog & Digital (Analog vs Digital Signals)|2. Karakteristik Sinyal Analog & Digital (Analog vs Digital Signals)]]
  - [[#2.1 Kontras Fisik: Gelombang Kontinu vs Pulsa Tegangan Diskret|2.1 Kontras Fisik: Gelombang Kontinu vs Pulsa Tegangan Diskret]]
  - [[#2.2 Taksonomi Gangguan Transmisi: Atenuasi, Distorsi, dan Derau Kanal|2.2 Taksonomi Gangguan Transmisi: Atenuasi, Distorsi, dan Derau Kanal]]
  - [[#2.3 Kegagalan Transmisi Jarak Jauh Analog: Akumulasi Derau Penguat (Repeaters)|2.3 Kegagalan Transmisi Jarak Jauh Analog: Akumulasi Derau Penguat (Repeaters)]]
  - [[#2.4 Keunggulan Regenerator Digital: Peremajaan Sinyal Bebas Cacat|2.4 Keunggulan Regenerator Digital: Peremajaan Sinyal Bebas Cacat]]
- [[#3. Representasi Informasi Digital (Digital Representation of Information)|3. Representasi Informasi Digital (Digital Representation of Information)]]
  - [[#3.1 Bit, Bilangan Biner, dan Ukuran Kandungan Informasi|3.1 Bit, Bilangan Biner, dan Ukuran Kandungan Informasi]]
  - [[#3.2 Informasi Berbasis Blok (Block) vs Aliran Kontinu (Stream)|3.2 Informasi Berbasis Blok (Block) vs Aliran Kontinu (Stream)]]
  - [[#3.3 Waktu Transmisi Total Satu Arah (Total Transmission Time)|3.3 Waktu Transmisi Total Satu Arah (Total Transmission Time)]]
  - [[#3.4 Teori dan Rasio Kompresi Data: Lossless vs Lossy|3.4 Teori dan Rasio Kompresi Data: Lossless vs Lossy]]
  - [[#3.5 Studi Kasus Kompresi Citra Berwarna (Color Image RGB)|3.5 Studi Kasus Kompresi Citra Berwarna (Color Image RGB)]]
  - [[#3.6 Digitalisasi Sinyal Suara dan Audio (PCM dan Pemadatan Spektrum)|3.6 Digitalisasi Sinyal Suara dan Audio (PCM dan Pemadatan Spektrum)]]
  - [[#3.7 Sinyal Video Digital: Laju Bingkai, Resolusi Spasial, dan Standar Kompresi|3.7 Sinyal Video Digital: Laju Bingkai, Resolusi Spasial, dan Standar Kompresi]]
- [[#4. Karakteristik Kanal Komunikasi (Communication Channel Characteristics)|4. Karakteristik Kanal Komunikasi (Communication Channel Characteristics)]]
  - [[#4.1 Model Blok Sistem Transmisi: Pemancar, Kanal Fisik, dan Penerima|4.1 Model Blok Sistem Transmisi: Pemancar, Kanal Fisik, dan Penerima]]
  - [[#4.2 Kanal Lolos-Rendah (Low-Pass Filter) Ideal dan Lebar Pita (Bandwidth)|4.2 Kanal Lolos-Rendah (Low-Pass Filter) Ideal dan Lebar Pita (Bandwidth)]]
  - [[#4.3 Respons Impuls Saluran, Pelebaran Dispersif, dan Dering Pulsa (Pulse Ringing)|4.3 Respons Impuls Saluran, Pelebaran Dispersif, dan Dering Pulsa (Pulse Ringing)]]
  - [[#4.4 Interferensi Antar-Simbol (Inter-Symbol Interference - ISI)|4.4 Interferensi Antar-Simbol (Inter-Symbol Interference - ISI)]]
- [[#5. Keterbatasan Fundamental pada Transmisi Digital (Fundamental Limits)|5. Keterbatasan Fundamental pada Transmisi Digital (Fundamental Limits)]]
  - [[#5.1 Sinyal Biner Digital dan Kriteria Laju Nyquist Bebas ISI|5.1 Sinyal Biner Digital dan Kriteria Laju Nyquist Bebas ISI]]
  - [[#5.2 Pensinyalan Multi-Level (Multilevel Signaling) pada Kanal Bebas Derau|5.2 Pensinyalan Multi-Level (Multilevel Signaling) pada Kanal Bebas Derau]]
  - [[#5.3 Derau Termal Gaussian (AWGN) dan Penurunan Akurasi Deteksi|5.3 Derau Termal Gaussian (AWGN) dan Penurunan Akurasi Deteksi]]
  - [[#5.4 Rasio Sinyal terhadap Derau (SNR) dan Pengaruhnya terhadap Keandalan|5.4 Rasio Sinyal terhadap Derau (SNR) dan Pengaruhnya terhadap Keandalan]]
  - [[#5.5 Teorema Kapasitas Kanal Shannon (Shannon's Channel Capacity Law)|5.5 Teorema Kapasitas Kanal Shannon (Shannon's Channel Capacity Law)]]
  - [[#5.6 Studi Kasus Numerik dan Tabel Sistem Transmisi Digital Riil|5.6 Studi Kasus Numerik dan Tabel Sistem Transmisi Digital Riil]]
- [[#6. Rangkuman Bab (Chapter Summary)|6. Rangkuman Bab (Chapter Summary)]]
  - [[#6.1 Tujuan dan Ruang Lingkup Materi|6.1 Tujuan dan Ruang Lingkup Materi]]
  - [[#6.2 Ringkasan Komprehensif per Sub Pokok Bahasan|6.2 Ringkasan Komprehensif per Sub Pokok Bahasan]]
  - [[#6.3 Poin Kunci dan Formulasi Matematis Inti|6.3 Poin Kunci dan Formulasi Matematis Inti]]
  - [[#6.4 Tabel Perbandingan Komprehensif|6.4 Tabel Perbandingan Komprehensif]]
  - [[#6.5 Kesimpulan Bab|6.5 Kesimpulan Bab]]
- [[#7. Peta Konsep (Concept Map)|7. Peta Konsep (Concept Map)]]
- [[#8. Tag dan Link Terkait|8. Tag dan Link Terkait]]

---

## **1. Deret dan Transformasi Sinyal (Fourier Series, Transform, and Signal Conversion)**

### **1.1 Domain Waktu vs Domain Frekuensi: Representasi Ganda Sinyal**

Dalam ilmu komunikasi data, sinyal listrik atau elektromagnetik dapat dipandang dari dua perspektif fundamental:
1. **Domain Waktu (*Time Domain*):** Menggambarkan perubahan nilai tegangan atau arus sinyal $s(t)$ sebagai fungsi kontinu dari waktu $t$. Sudut pandang ini memperlihatkan bentuk fisik gelombang secara langsung sebagaimana tampak pada layar osiloskop.
2. **Domain Frekuensi (*Frequency Domain*):** Menguraikan sinyal menjadi komponen-komponen sinusoidal penyusunnya, menunjukkan seberapa besar daya (*amplitudo*) yang terkandung pada setiap frekuensi $f$. Sudut pandang ini diukur menggunakan *spectrum analyzer*.

Kedua domain ini tidak saling bertentangan, melainkan merupakan dua sisi mata uang dari entitas fisik yang sama. Jembatan matematis yang menghubungkan kedua dunia ini dirumuskan oleh matematikawan Prancis Jean-Baptiste Joseph Fourier melalui **Deret Fourier (*Fourier Series*)** dan **Transformasi Fourier (*Fourier Transform*)**.

---

### **1.2 Deret Fourier untuk Sinyal Periodik dan Spektrum Harmonik**

Teorema Fourier menyatakan bahwa: **Sembarang sinyal periodik $x(t)$ dengan periode $T_0$ dapat diuraikan secara eksak menjadi penjumlahan tak hingga dari gelombang sinusoidal (kosinus dan sinus) yang berfrekuensi harmonik kelipatan bulat dari frekuensi fundamental $f_0 = 1/T_0$**:

$$x(t) = a_0 + \sum_{n=1}^\infty \left[ a_n \cos(2\pi n f_0 t) + b_n \sin(2\pi n f_0 t) \right]$$

Di mana:
- $T_0$: Periode dasar gelombang (*fundamental period*) dalam satuan detik ($\text{s}$).
- $f_0 = \frac{1}{T_0}$: Frekuensi fundamental (*fundamental frequency*) dalam satuan Hertz ($\text{Hz}$).
- $a_0$: Nilai rata-rata sinyal atau komponen arus searah (DC Component):
  $$a_0 = \frac{1}{T_0} \int_{0}^{T_0} x(t) dt$$
- $a_n$ dan $b_n$: Koefisien Fourier yang menentukan amplitudo harmonik ke-$n$ ($n = 1, 2, 3, \dots$):
  $$a_n = \frac{2}{T_0} \int_{0}^{T_0} x(t) \cos(2\pi n f_0 t) dt, \quad b_n = \frac{2}{T_0} \int_{0}^{T_0} x(t) \sin(2\pi n f_0 t) dt$$

#### **Dekomposisi Gelombang Persegi Biner Digital**
Sebagai contoh konkret, sebuah gelombang pulsa persegi simetris dengan periode $T_0$ dan amplitudo $\pm A$ yang merepresentasikan aliran bit digital periodik `...1 0 1 0...` dapat diuraikan ke dalam deret Fourier hanya dengan komponen harmonik ganjil ($n = 1, 3, 5, \dots$):

$$x_{\text{square}}(t) = \frac{4A}{\pi} \left[ \sin(2\pi f_0 t) + \frac{1}{3}\sin(6\pi f_0 t) + \frac{1}{5}\sin(10\pi f_0 t) + \frac{1}{7}\sin(14\pi f_0 t) + \dots \right]$$

> [!important] Implikasi Rekayasa Komunikasi Data
> - **Harmonik Pertama ($f_0$):** Menyumbang sekitar $81\%$ dari total energi gelombang persegi.
> - **Harmonik Lebih Tinggi ($3f_0, 5f_0, \dots$):** Diperlukan untuk membentuk sudut-sudut tajam dan sisi naik/turun yang tegak lurus pada pulsa biner.
> - Jika suatu media transmisi memiliki lebar pita yang sempit dan memotong (*cut-off*) frekuensi harmonik tinggi di atas $3f_0$, pulsa persegi akan kehilangan sudut tajamnya dan bermutasi menjadi gelombang bergelombang halus yang mirip sinusoidal, memicu distorsi dan potensi galat pencuplikan bit di penerima!

---

### **1.3 Transformasi Fourier untuk Sinyal Aperiodik dan Pulsa Digital**

Ketika sinyal tidak periodik—seperti pulsa digital tunggal berdurasi $T$ detik yang membawa satu bit informasi—periode $T_0$ mendekati tak hingga ($T_0 \to \infty$). Spektrum frekuensi tidak lagi berbentuk garis-garis diskret harmonik $n f_0$, melainkan menyatu menjadi spektrum kontinu $X(f)$ melalui **Transformasi Fourier**:

$$X(f) = \int_{-\infty}^\infty x(t) e^{-j 2\pi f t} dt$$

Sebaliknya, sinyal dalam domain waktu dapat direkonstruksi kembali dari domain frekuensi melalui **Transformasi Fourier Balik (*Inverse Fourier Transform*)**:

$$x(t) = \int_{-\infty}^\infty X(f) e^{j 2\pi f t} df$$

Untuk sebuah pulsa tegangan persegi tunggal dengan amplitudo $A$ dan durasi $T$ detik:
$$x(t) = \begin{cases} A, & -\frac{T}{2} \le t \le \frac{T}{2} \\ 0, & \text{lainnya} \end{cases}$$

Transformasi Fourier-nya menghasilkan spektrum fungsi sinc:
$$X(f) = A T \frac{\sin(\pi f T)}{\pi f T} = A T \text{sinc}(f T)$$

Spektrum ini membuktikan secara matematis bahwa sebuah pulsa digital sederhana secara teoretis memiliki komponen frekuensi yang merentang hingga tak hingga ($\pm \infty$). Inilah sebabnya mengapa tidak ada media fisik nyata yang mampu meneruskan pulsa persegi sempurna tanpa mengalami distorsi!

---

### **1.4 Transformasi Analog-ke-Digital (ADC): Pencuplikan, Kuantisasi, dan PCM**

Proses mendigitalkan sinyal analog kontinu (seperti suara manusia dari mikrofon) menjadi deretan bit biner diskret dikenal sebagai **Konversi Analog-ke-Digital (*Analog-to-Digital Conversion* - ADC)**. Proses ini dilakukan melalui arsitektur standar **Pulse Code Modulation (PCM)** yang terdiri dari tiga tahapan utama:

![[kdjk-ch3-analog-signal-sampling-quantization-04.png]]

> [!abstract] Dekonstruksi Visual Tiga Tahap ADC (PCM)
> Diagram di atas memvisualisasikan metamorfosis sinyal analog menjadi aliran biner:
> 1. **Pencuplikan (*Sampling*):** Mengambil nilai amplitudo sesaat dari gelombang analog kontinu pada interval waktu periodik $T_s = 1/f_s$. Hasilnya adalah sinyal *Pulse Amplitude Modulation* (PAM) yang diskret dalam waktu namun masih kontinu dalam amplitudo.
> 2. **Kuantisasi (*Quantization*):** Membulatkan nilai amplitudo PAM kontinu ke tingkatan diskret terdekat dari himpunan $L = 2^b$ tingkatan kuantisasi yang telah ditentukan.
> 3. **Pengkodean (*Encoding*):** Mengubah indeks tingkatan kuantisasi terpilih menjadi kode biner sepanjang $b$ bit.

#### **1. Teorema Pencuplikan Nyquist (Sampling Theorem)**
Harry Nyquist membuktikan bahwa agar sebuah sinyal analog kontinu $x(t)$ yang dibatasi pita frekuensinya (*band-limited*) pada frekuensi tertinggi $f_{\max}$ dapat direkonstruksi kembali secara sempurna tanpa kehilangan informasi, laju pencuplikan minimum $f_s$ harus memenuhi:

$$f_s \ge 2 f_{\max}$$

Di mana:
- $f_s$: Laju pencuplikan (*sampling rate*) dalam satuan cuplikan per detik (*samples/second* atau $\text{Hz}$).
- $f_{\max}$: Frekuensi komponen tertinggi yang terkandung di dalam sinyal analog ($\text{Hz}$).
- $2 f_{\max}$: Dikenal sebagai **Laju Nyquist (*Nyquist Rate*)**.
- Interval antar-cuplikan maksimum adalah $T_s = \frac{1}{f_s} \le \frac{1}{2 f_{\max}}$.

Jika $f_s < 2 f_{\max}$, akan terjadi fenomena **Aliasing**, di mana komponen frekuensi tinggi melipat dan menyusup ke dalam pita frekuensi rendah, menimbulkan distorsi nada yang tidak dapat dihilangkan.

#### **2. Kuantisasi dan Derau Kuantisasi (Quantization Noise)**
Jika rentang dinamis tegangan sinyal adalah $V_{\text{peak-to-peak}} = 2V_{\max}$ dan dibagi rata ke dalam $L = 2^b$ tingkatan kuantisasi seragam, maka ukuran langkah kuantisasi (*step size*) adalah:

$$\Delta = \frac{2 V_{\max}}{L} = \frac{2 V_{\max}}{2^b}$$

Setiap kali nilai cuplikan dibulatkan ke tingkat terdekat, terjadi kesalahan pembulatan sebesar:
$$e_q = x_{\text{kuantisasi}} - x_{\text{asli}}, \quad \text{di mana } -\frac{\Delta}{2} \le e_q \le +\frac{\Delta}{2}$$

Kesalahan acak ini berlaku layaknya derau tambahan yang disebut **Derau Kuantisasi (*Quantization Noise*)**. Daya derau kuantisasi rata-rata untuk kuantisasi seragam adalah:
$$N_q = \sigma_q^2 = \frac{\Delta^2}{12}$$

Rasio Daya Sinyal terhadap Derau Kuantisasi (*Signal-to-Quantization-Noise Ratio* - SQNR) untuk sinyal sinusoidal penuh dirumuskan dalam desibel sebagai:

$$\text{SQNR}_{\text{dB}} = 10 \log_{10}\left(\frac{S}{N_q}\right) \approx 6.02 b + 1.76 \quad [\text{dB}]$$

> [!tip] Kaidah Praktis 6 dB per Bit
> Setiap penambahan $1$ bit kuantisasi ($b \leftarrow b + 1$) akan menggandakan jumlah tingkatan $L$, memperkecil derau separuhnya, dan menaikkan kualitas SQNR sebesar **sekitar $6\text{ dB}$**!
> - Suara telepon ($b = 8\text{ bit}$): $\text{SQNR} \approx 6.02(8) + 1.76 \approx 49.92\text{ dB}$.
> - Audio CD berkualitas tinggi ($b = 16\text{ bit}$): $\text{SQNR} \approx 6.02(16) + 1.76 \approx 98.08\text{ dB}$.

---

### **1.5 Transformasi Digital-ke-Analog (DAC): Rekonstruksi Lolos-Rendah dan Interpolasi Sinc**

Setelah data biner tiba di penerima, data harus diubah kembali menjadi gelombang analog agar dapat didengar oleh telinga manusia atau dilihat di monitor. Proses ini disebut **Konversi Digital-ke-Analog (*Digital-to-Analog Conversion* - DAC)**.

#### **Mekanisme Rekonstruksi Matematis:**
1. Deretan bit biner diubah kembali menjadi urutan pulsa tegangan diskret impuls $x_s(t) = \sum_{n=-\infty}^\infty x[n] \delta(t - n T_s)$.
2. Pulsa impuls ini dilewatkan melalui **Filter Rekonstruksi Lolos-Rendah Ideal (*Low-Pass Reconstruction Filter*)** dengan frekuensi pemotongan tepat pada $f_c = f_s / 2$.
3. Respons impuls dari filter ideal tersebut adalah fungsi sinc:
   $$h(t) = \text{sinc}\left(\frac{t}{T_s}\right) = \frac{\sin(\pi t / T_s)}{\pi t / T_s}$$
4. Berdasarkan konvolusi domain waktu, sinyal analog kontinu asli direkonstruksi secara sempurna melalui rumus interpolasi Whittaker-Shannon:

$$x(t) = \sum_{n=-\infty}^\infty x[n] \text{sinc}\left(\frac{t - n T_s}{T_s}\right)$$

Fungsi sinc bertindak sebagai pelicin (*interpolator*) sempurna: bernilai $x[n]$ tepat pada instan cuplikan $t = n T_s$, dan memberikan kurva transisi mulus di antara cuplikan tanpa menambahkan komponen frekuensi baru di atas $f_s/2$.

---

## **2. Karakteristik Sinyal Analog & Digital (Analog vs Digital Signals)**

### **2.1 Kontras Fisik: Gelombang Kontinu vs Pulsa Tegangan Diskret**

Perbedaan mendasar antara sistem komunikasi analog dan digital terletak pada sifat fisik sinyal yang mengalir di saluran:

![[kdjk-ch3-speech-signal-analog-waveform-03.png]]
![[kdjk-ch3-digital-binary-pulse-train-10.png]]

> [!abstract] Dekonstruksi Perbandingan Sinyal Analog vs Digital
> 1. **Sinyal Analog (Grafik Pertama):**
>    - Bersifat kontinu dalam waktu dan kontinu dalam amplitudo.
>    - Gelombang akustik suara berfluktuasi mulus mengikuti dinamika pita suara.
>    - Setiap lekukan halus gelombang membawa makna informasi; jika amplitudo bergeser sedikit saja akibat derau, kualitas informasi langsung rusak.
> 2. **Sinyal Digital (Grafik Kedua):**
>    - Bersifat diskret dalam waktu dan diskret dalam amplitudo.
>    - Menggunakan deretan pulsa tegangan persegi terdefinisi (misal $+A$ untuk '1' dan $-A$ untuk '0').
>    - Penerima hanya berkepentingan untuk mendeteksi status logika diskret, bukan mengukur lekukan gelombang secara presisi analog.

---

### **2.2 Taksonomi Gangguan Transmisi: Atenuasi, Distorsi, dan Derau Kanal**

Saat merambat melalui media fisik kabel atau ruang bebas, sinyal selalu mengalami degradasi:

![[kdjk-ch3-transmission-impairments-channel-06.png]]

> [!abstract] Dekonstruksi Tiga Gangguan Transmisi Utama
> 1. **Atenuasi (*Attenuation*):** Penurunan kekuatan daya sinyal secara eksponensial seiring bertambahnya jarak bentangan kabel. Jika sinyal terlalu lemah, penerima tidak mampu membedakannya dari derau latar belakang.
> 2. **Distorsi (*Distortion*):** Perubahan bentuk gelombang asli yang disebabkan oleh respons media yang tidak seragam terhadap berbagai frekuensi:
>    - *Distorsi Amplitudo:* Frekuensi yang berbeda diredam dengan besaran yang berbeda.
>    - *Distorsi Tunda/Fasa (Delay Distortion / Dispersion):* Kecepatan rambat gelombang berbeda untuk frekuensi yang berbeda, menyebabkan komponen harmonik tiba dengan keterlambatan fasa yang tidak sinkron, memicu pelebaran pulsa.
> 3. **Derau (*Noise*):** Energi listrik acak yang tidak diinginkan yang menyusup ke dalam saluran dari lingkungan eksternal.

#### **Taksonomi Derau Saluran:**
- **Derau Termal (*Thermal Noise*):** Agitasi elektron acak tak terhindarkan pada semua konduktor fisik bersuhu di atas $0\text{ K}$.
- **Derau Impuls (*Impulse Noise*):** Lonjakan tegangan tajam berdurasi singkat akibat kilat petir, sakelar relai daya, atau motor listrik.
- **Bicara Silang (*Crosstalk*):** Gandengan induktif atau kapasitif antar kabel kawat berdampingan.
- **Derau Intermodulasi (*Intermodulation Noise*):** Percampuran frekuensi harmonik pada komponen penguat yang non-linear.

---

### **2.3 Kegagalan Transmisi Jarak Jauh Analog: Akumulasi Derau Penguat (Repeaters)**

Dalam sistem transmisi analog jarak jauh, redaman sinyal harus dikompensasi dengan memasang serangkaian stasiun penguat (*amplifiers / analog repeaters*) secara berkala:

![[kdjk-ch3-analog-long-distance-repeater-distortion-07.png]]

> [!abstract] Dekonstruksi Kelemahan Sistem Analog: Akumulasi Derau Tak Terpulihkan
> Skema di atas mendemonstrasikan kelemahan fatal sistem analog:
> 1. Penguat analog bersifat **buta (*blind amplifier*)**: tidak mampu memisahkan mana gelombang suara asli dan mana tegangan derau yang menyusup di jalan.
> 2. **Akumulasi Derau Monotonik:** Penguat memperkuat sinyal asli **sekaligus memperkuat derau dan distorsi** yang sudah ada. Setiap segmen kabel baru menambahkan lapisan derau baru.
> 3. Rasio SNR merosot terus-menerus sebanding dengan jumlah penguat. Jangkauan komunikasi analog menjadi sangat terbatas (*distance-limited*).
> 4. *Analogi:* Menyalin kaset pita audio analog dari satu kaset ke kaset lain berulang 20 kali; salinan ke-20 akan dipenuhi suara mendesis (*hiss*) yang menenggelamkan lagu aslinya.

---

### **2.4 Keunggulan Regenerator Digital: Peremajaan Sinyal Bebas Cacat**

Sistem transmisi digital memecahkan krisis transmisi jarak jauh melalui penggunaan **Regenerator Digital (*Digital Regenerators*)**:

![[kdjk-ch3-analog-vs-digital-transmission-waveform-08.png]]
![[kdjk-ch3-digital-regenerator-long-distance-09.png]]

> [!abstract] Dekonstruksi Keunggulan: Detektor Ambang dan Peremajaan Sinyal Bersih
> 1. **Penerima Ambang Sederhana (*Simple Threshold Receiver*):**
>    Penerima digital tidak peduli apakah puncak gelombang tergores derau atau terdistorsi; penerima hanya perlu menjawab satu pertanyaan biner sederhana:
>    $$\text{"Apakah pulsa yang tiba saat dicuplik berada di atas atau di bawah ambang batas } 0\text{ volt?"}$$
> 2. **Peremajaan Sinyal Bersih (*Regeneration Like The First Time*):**
>    - Di setiap stasiun regenerator digital, pulsa yang terdistorsi dibaca status logikanya (0 atau 1).
>    - Selama derau tidak cukup besar untuk melompati ambang batas keputusan, regenerator berhasil mengekstrak urutan biner asli dengan probabilitas galat mendekati nol ($P_e \to 0$).
>    - Regenerator kemudian **menciptakan kembali pulsa persegi baru yang 100% bersih, tajam, dan bebas derau**, lalu memancarkannya ke segmen berikutnya.
> 3. *Analogi:* Menyalin file MP3 digital antar komputer sebanyak 1.000 kali; salinan ke-1.000 akan memiliki kualitas yang identik sempurna dengan file master aslinya!

---

## **3. Representasi Informasi Digital (Digital Representation of Information)**

### **3.1 Bit, Bilangan Biner, dan Ukuran Kandungan Informasi**

Unit terkecil dari informasi digital adalah **bit (*binary digit*)**, yang hanya memiliki dua kemungkinan status keadaan: `0` atau `1`. Representasi biner ini ideal untuk perangkat elektronik komputer karena sangat mudah diimplementasikan menggunakan sakelar transistor semi-konduktor (keadaan mati / *off* vs menyala / *on*).

Secara teoritis, menurut teori informasi Claude Shannon, kandungan informasi (*entropy*) $I$ dari suatu kejadian dengan probabilitas kemunculan $P$ dirumuskan sebagai:

$$I = \log_2\left(\frac{1}{P}\right) = -\log_2(P) \quad [\text{bit}]$$

Untuk sebuah simbol biner yang memiliki probabilitas kemunculan sama besar ($P(0) = P(1) = 0.5$):
$$I = \log_2\left(\frac{1}{0.5}\right) = \log_2(2) = 1\text{ bit}$$

Sebuah blok biner sepanjang $k$ bit mampu merepresentasikan $2^k$ status keadaan atau simbol yang berbeda:
- $1\text{ byte} = 8\text{ bit} \implies 2^8 = 256$ kombinasi (cukup untuk seluruh karakter teks ASCII).
- $16\text{ bit} \implies 2^{16} = 65{,}536$ kombinasi (standar karakter Unicode dasar dan kuantisasi audio CD).

![[kdjk-ch3-digital-networks-services-01.png]]

> [!abstract] Dekonstruksi Layanan Jaringan Digital
> Ilustrasi di atas memperlihatkan spektrum aplikasi digital modern: seluruh ragam konten—mulai dari teks dokumen, surat elektronik, data transaksi finansial, citra medis, percakapan suara telepon, hingga streaming video interaktif—seluruhnya dilebur menjadi aliran bit biner terpadu (`0` dan `1`) yang mengalir melintasi infrastruktur jaringan data global yang sama.

---

### **3.2 Informasi Berbasis Blok (Block) vs Aliran Kontinu (Stream)**

Berdasarkan karakteristik temporal dan toleransi keterlambatan (*delay tolerance*), informasi digital terbagi menjadi dua kategori utama:

| Karakteristik | Informasi Berbasis Blok (*Block-Oriented*) | Aliran Kontinu (*Stream-Oriented*) |
| :--- | :--- | :--- |
| **Definisi Fisik** | Pesan memiliki awal dan akhir yang terdefinisi dengan ukuran data yang pasti. | Data mengalir secara terus-menerus dan teratur dalam waktu nyata (*real-time*). |
| **Contoh Aplikasi** | Berkas teks, dokumen PDF, citra diam (JPEG), laman web (HTML), email. | Percakapan suara telepon (VoIP), siaran langsung audio, streaming video, telekonferensi. |
| **Sensitivitas Keterlambatan (*Delay Sensitivity*)** | **Rendah (Toleran Penundaan / Elastic):** Tidak masalah jika file tiba beberapa detik lebih lambat. | **Sangat Tinggi (Intoleran Penundaan / Inelastic):** Menuntut latensi rendah ($< 150\text{ ms}$) dan jitter minimal. |
| **Sensitivitas Galat (*Error Sensitivity*)** | **Sangat Tinggi (Zero Error Tolerance):** Satu bit salah dapat membuat program gagal dieksekusi atau file korup. | **Moderat (Toleran Kehilangan Minor):** Telinga/mata manusia menoleransi kehilangan $1\%$ paket suara tanpa kehilangan makna. |
| **Mekanisme Kendali** | Protokol berbasis retransmisi (ARQ / TCP). | Protokol berbasis aliran ringan tanpa retransmisi (UDP / RTP) dengan buffering adaptif. |

---

### **3.3 Waktu Transmisi Total Satu Arah (Total Transmission Time)**

Waktu yang diperlukan untuk mengirimkan sebuah blok informasi digital berukuran $L$ bit melintasi saluran komunikasi fisik sepanjang $d$ meter dengan laju transmisi $R$ bit/detik ditentukan oleh dua komponen independen:

$$t_{\text{total}} = t_{\text{prop}} + t_{\text{trans}} = \frac{d}{v} + \frac{L}{R} \quad [\text{detik}]$$

Di mana:
- $t_{\text{prop}} = \frac{d}{v}$: **Waktu Tunda Propagasi (*Propagation Delay*)**
  - Waktu yang dibutuhkan oleh ujung gelombang pertama untuk merambat secara fisik menempuh jarak $d$ meter dari pemancar ke penerima.
  - $d$: Jarak fisik bentangan media transmisi ($\text{meter}$).
  - $v$: Kecepatan rambat gelombang elektromagnetik di dalam media ($\text{m/s}$). Pada kabel tembaga atau serat optik, $v \approx \frac{2}{3} c \approx 2 \times 10^8\text{ m/s}$ (sekitar $5\ \mu\text{s}$ per kilometer).
- $t_{\text{trans}} = \frac{L}{R}$: **Waktu Tunda Transmisi / Emisi (*Transmission / Packet Emission Delay*)**
  - Waktu yang dibutuhkan oleh perangkat pemancar untuk memompa seluruh $L$ bit informasi ke dalam kabel.
  - $L$: Panjang blok data informasi dalam satuan bit ($\text{bit}$).
  - $R$: Laju transmisi data (*data bit rate / bandwidth*) dalam satuan bit per detik ($\text{bps}$).

> [!example] Studi Kasus Numerik Waktu Transmisi Total
> **Kasus A: Pengiriman File 1 Megabyte Melintasi Tautan Satelit Geostasioner**
> - Jarak satelit GEO bolak-balik: $d = 72{,}000\text{ km} = 7.2 \times 10^7\text{ m}$ (kecepatan $v = c = 3 \times 10^8\text{ m/s}$).
> - Ukuran file: $L = 1\text{ MB} = 8 \times 10^6\text{ bit}$.
> - Laju transmisi link: $R = 10\text{ Mbps} = 10^7\text{ bps}$.
> 
> $$t_{\text{prop}} = \frac{7.2 \times 10^7}{3 \times 10^8} = 0.24\text{ detik} = 240\text{ ms}$$
> $$t_{\text{trans}} = \frac{8 \times 10^6}{10^7} = 0.8\text{ detik} = 800\text{ ms}$$
> $$t_{\text{total}} = 0.24 + 0.8 = 1.04\text{ detik}$$
> 
> **Kasus B: Pengiriman Paket Kecil 64 Byte Melintasi Jaringan LAN Kampus**
> - Jarak kabel LAN: $d = 200\text{ meter}$ ($v = 2 \times 10^8\text{ m/s}$).
> - Ukuran paket: $L = 64\text{ byte} = 512\text{ bit}$.
> - Laju LAN Gigabit: $R = 1\text{ Gbps} = 10^9\text{ bps}$.
> 
> $$t_{\text{prop}} = \frac{200}{2 \times 10^8} = 10^{-6}\text{ detik} = 1\ \mu\text{s}$$
> $$t_{\text{trans}} = \frac{512}{10^9} = 0.512\ \mu\text{s}$$
> $$t_{\text{total}} = 1\ \mu\text{s} + 0.512\ \mu\text{s} = 1.512\ \mu\text{s}$$

---

### **3.4 Teori dan Rasio Kompresi Data: Lossless vs Lossy**

Untuk menghemat konsumsi lebar pita saluran ($R$) dan mempercepat waktu transmisi ($L/R$), ukuran data $L$ dapat dipadatkan menggunakan teknik **Kompresi Data (*Data Compression*)**:

$$\text{Rasio Kompresi} = \frac{\text{Ukuran Data Sebelum Kompresi}}{\text{Ukuran Data Setelah Kompresi}} = \frac{B_{\text{uncompressed}}}{B_{\text{compressed}}}$$

Terdapat dua paradigma utama kompresi:
1. **Kompresi Tanpa Kehilangan (*Lossless Compression*):**
   - **Prinsip:** Menghilangkan redundansi statistik representasi data biner tanpa membuang informasi sedikit pun. Data hasil dekompresi dijamin identik secara matematis $100\%$ bit-per-bit dengan data asli.
   - **Batas Teoretis:** Dibatasi oleh Entropi Shannon $H(X) = -\sum P(x) \log_2 P(x)$.
   - **Rasio Tipikal:** $2:1$ hingga $4:1$.
   - **Algoritma Standar:** Huffman Coding, Lempel-Ziv-Welch (LZW, ZIP/GZIP), Deflate, FLAC (audio lossless), PNG (citra lossless).
   - **Aplikasi Mutlak:** Berkas kode eksekutabel (.exe), dokumen teks/database, rekam medis pasien.
2. **Kompresi Berkehilangan (*Lossy Compression*):**
   - **Prinsip:** Membuang rincian data informasi yang berada di luar ambang sensitivitas persepsi manusia (mengeksploitasi keterbatasan psikoakustik telinga dan psikovisual mata). Data yang didekompresi tidak identik secara matematis dengan aslinya, namun terdengar atau terlihat praktis tidak dapat dibedakan oleh panca indera manusia.
   - **Rasio Tipikal:** $10:1$ hingga $100:1$ atau lebih tinggi!
   - **Algoritma Standar:** JPEG (Transformasi Kosinus Diskrit / DCT untuk foto), MP3 / AAC (Transformasi Subband Psikoakustik untuk audio), MPEG-2 / H.264 / H.265 (Kompensasi Gerak Antar-Bingkai untuk video).

---

### **3.5 Studi Kasus Kompresi Citra Berwarna (Color Image RGB)**

Sebuah citra foto digital berwarna direpresentasikan sebagai kisi piksel dua dimensi dengan tinggi $H$ piksel dan lebar $W$ piksel:

![[kdjk-ch3-color-image-rgb-decomposition-02.png]]

> [!abstract] Dekonstruksi Matriks Citra Digital RGB
> Seperti diilustrasikan di atas:
> 1. Setiap titik spasial piksel diuraikan menjadi tiga komponen warna primer: **Red (R)**, **Green (G)**, dan **Blue (B)**.
> 2. Masing-masing komponen warna dikuantisasi menggunakan $B = 8\text{ bit}$ ($2^8 = 256$ tingkatan intensitas, dari $0$ hingga $255$).
> 3. Total kedalaman warna per piksel adalah $3 \times 8 = 24\text{ bit/piksel}$ (*TrueColor*).

#### **Kalkulasi Kuantitatif Kebutuhan Data Mentah Citra:**
Ukuran berkas citra mentah tak terkompresi dirumuskan sebagai:
$$B_{\text{citra}} = 3 \times H \times W \times B \quad [\text{bit}] = \frac{3 \times H \times W \times B}{8} \quad [\text{byte}]$$

Misalkan sebuah foto resolusi tinggi berukuran $H = 2000\text{ piksel}$ dan $W = 3000\text{ piksel}$ ($6\text{ Megapiksel}$):
$$B_{\text{citra}} = 3 \times 2000 \times 3000 \times 8\text{ bit} = 144 \times 10^6\text{ bit} = 18\text{ Megabyte (MB)!}$$

Jika foto mentah $18\text{ MB}$ ini dikirimkan melalui modem saluran telepon dial-up lama berkecepatan $56\text{ kbps}$:
$$t_{\text{trans}} = \frac{144 \times 10^6\text{ bit}}{56 \times 10^3\text{ bps}} \approx 2571\text{ detik} \approx 42.8\text{ menit!}$$

Melalui algoritma kompresi **JPEG** dengan rasio kompresi $15:1$, ukuran file menyusut drastis menjadi $1.2\text{ MB}$, memangkas waktu transmisi menjadi hanya sekitar $2.8\text{ menit}$ tanpa penurunan kualitas visual yang berarti.

---

### **3.6 Digitalisasi Sinyal Suara dan Audio (PCM dan Pemadatan Spektrum)**

Sinyal suara percakapan manusia memiliki spektrum akustik antara $100\text{ Hz}$ hingga $7000\text{ Hz}$. Namun, studi psikoakustik sentral telepon membuktikan bahwa pita frekuensi antara $300\text{ Hz}$ hingga $3400\text{ Hz}$ (lebar pita efektif $\approx 4\text{ kHz}$) sudah lebih dari cukup untuk menghasilkan percakapan telepon yang dapat dipahami secara jelas beserta pengenalan identitas penuturnya.

#### **Standar PCM Suara Telepon (ITU-T G.711):**
1. **Penyaringan Lolos-Rendah (*Anti-Aliasing Filter*):** Sinyal dibatasi pita frekuensinya pada $f_{\max} = 4000\text{ Hz}$.
2. **Pencuplikan Nyquist:** $f_s = 2 \times f_{\max} = 2 \times 4000 = 8000\text{ cuplikan/detik}$ (interval $T_s = 125\ \mu\text{s}$).
3. **Kuantisasi Logaritmik Non-Seragam:** Menggunakan $b = 8\text{ bit/cuplikan}$ ($L = 256$ tingkatan kuantisasi) dengan kompresi kurva logaritmik $\mu$-Law (Amerika Utara/Jepang) atau A-Law (Eropa/Indonesia) untuk menjaga rasio SNR tetap konstan pada suara bisikan maupun teriakan.
4. **Laju Bit Standar Kanal Suara Digital:**
   $$R_{\text{voice}} = 8000\text{ cuplikan/detik} \times 8\text{ bit/cuplikan} = 64{,}000\text{ bps} = 64\text{ kbps}$$
   Angka $64\text{ kbps}$ inilah yang menjadi unit pembangun dasar hierarki transmisi telepon digital global (kanal DS0 / time-slot E1/T1).

#### **Komparasi Kanal Suara Telepon vs Audio CD Beresolusi Tinggi:**

| Parameter Digitalisasi | Kanal Suara Telepon (ITU G.711) | Audio Cakram Padat (CD-DA) |
| :--- | :--- | :--- |
| **Lebar Pita Sinyal ($f_{\max}$)** | $4\text{ kHz}$ ($300 - 3400\text{ Hz}$) | $20\text{ kHz}$ (Batas pendengaran manusia) |
| **Laju Pencuplikan ($f_s$)** | $8\text{ kHz}$ ($8000\text{ cuplikan/detik}$) | $44.1\text{ kHz}$ ($44{,}100\text{ cuplikan/detik}$) |
| **Resolusi Kuantisasi ($b$)** | $8\text{ bit/cuplikan}$ | $16\text{ bit/cuplikan}$ (Linier seragam) |
| **Kanal Suara** | $1\text{ kanal (Mono)}$ | $2\text{ kanal (Stereo: Kiri & Kanan)}$ |
| **Kualitas SQNR Teoretis** | $\approx 48\text{ dB}$ | $\approx 96\text{ dB}$ (Sangat jernih) |
| **Laju Bit Data Mentah** | **$64\text{ kbps}$** | **$1.411\text{ Mbps}$** ($2 \times 44.1\text{k} \times 16$) |

---

### **3.7 Sinyal Video Digital: Laju Bingkai, Resolusi Spasial, dan Standar Kompresi**

Video digital adalah ilusi optik gerak yang dibangun dari deretan bingkai citra (*frames*) diam yang diproyeksikan secara berurutan dengan laju pergantian yang melampaui ambang batas persistensi penglihatan mata manusia (*flicker fusion threshold*, $\approx 24 - 30\text{ bingkai/detik}$).

Laju bit data mentah video digital dirumuskan sebagai:
$$R_{\text{video}} = H \times W \times \text{Kedalaman Warna (bpp)} \times \text{Laju Bingkai (fps)} \quad [\text{bps}]$$

#### **Komparasi Spektrum Laju Bit Video Digital:**
1. **Video Konferensi QCIF ($176 \times 144$ piksel):**
   - Format warna 4:2:0 ($12\text{ bit/piksel}$), $30\text{ fps}$.
   - Laju data mentah: $176 \times 144 \times 12 \times 30 \approx 9.12\text{ Mbps}$.
   - Dikompresi via H.261/H.263/H.264 menjadi: **$64 - 128\text{ kbps}$** (Rasio $\sim 70:1$).
2. **Televisi Standar NTSC/PAL ($720 \times 480$ piksel):**
   - Format 4:2:0 ($12\text{ bit/piksel}$), $30\text{ fps}$.
   - Laju data mentah: $720 \times 480 \times 12 \times 30 \approx 124.4\text{ Mbps}$.
   - Dikompresi via MPEG-2 (DVD Video) menjadi: **$4 - 6\text{ Mbps}$** (Rasio $\sim 25:1$).
3. **High Definition TV / Full HD 1080p ($1920 \times 1080$ piksel):**
   - Format warna $24\text{ bit/piksel}$ (RGB TrueColor), $60\text{ fps}$.
   - Laju data mentah: $1920 \times 1080 \times 24 \times 60 \approx 2.986\text{ Gbps}$!
   - Dikompresi via H.264/AVC atau H.265/HEVC menjadi: **$5 - 15\text{ Mbps}$** (Rasio kompresi spektakuler $> 200:1$).

---

## **4. Karakteristik Kanal Komunikasi (Communication Channel Characteristics)**

### **4.1 Model Blok Sistem Transmisi: Pemancar, Kanal Fisik, dan Penerima**

Setiap sistem transmisi data dapat diabstraksikan ke dalam model blok universal tiga serangkai:

![[kdjk-ch3-transmission-system-model-05.png]]

> [!abstract] Dekonstruksi Model Sistem Transmisi
> 1. **Pemancar (*Transmitter / Tx*):** Mengubah deretan simbol bit digital menjadi bentuk gelombang tegangan atau optik fisik yang sesuai dengan karakteristik saluran.
> 2. **Kanal Transmisi (*Physical Channel*):** Media fisik yang membentang antara Tx dan Rx. Kanal bertindak sebagai filter linier yang memberikan respons atenuasi dan keterlambatan frekuensi, sembari menyisipkan derau acak aditif ($n(t)$).
> 3. **Penerima (*Receiver / Rx*):** Memfilter sinyal yang tiba, menyinkronkan jam, mencuplik gelombang, dan menjalankan aturan keputusan ambang untuk merekonstruksi kembali estimasi urutan bit biner yang dipancarkan.

---

### **4.2 Kanal Lolos-Rendah (Low-Pass Filter) Ideal dan Lebar Pita (Bandwidth)**

Setiap saluran fisik memiliki batas kemampuan frekuensi yang dapat dilewatkan. Model matematis paling mendasar untuk saluran komunikasi kabel pita-dasar adalah **Kanal Lolos-Rendah Ideal (*Ideal Low-Pass Channel*)**:

![[kdjk-ch3-ideal-lowpass-channel-bandwidth-12.png]]

> [!abstract] Dekonstruksi Respons Frekuensi Kanal Low-Pass Ideal
> Grafik respons transfer amplitudo $|H(f)|$ di atas mendefinisikan batas spektral:
> - **Pita Lewat (*Passband* $0 \le |f| \le W_c$):** Respons amplitudo $|H(f)| \approx 1$, artinya harmonik sinyal pada rentang frekuensi ini dapat merambat tanpa redaman.
> - **Pita Henti (*Stopband* $|f| > W_c$):** Respons amplitudo $|H(f)| \approx 0$, artinya komponen frekuensi tinggi di atas batas $W_c$ Hz diserap dan diblokir total oleh saluran.
> - **Lebar Pita Saluran ($W_c$):** Rentang frekuensi operasional efektif saluran, diukur dalam satuan Hertz ($\text{Hz} = 1/\text{detik}$).

---

### **4.3 Respons Impuls Saluran, Pelebaran Dispersif, dan Dering Pulsa (Pulse Ringing)**

Berdasarkan teori sistem linier, respons saluran terhadap pulsa sempit (impuls Dirac $\delta(t)$) adalah Transformasi Fourier balik dari fungsi transfer kanal lolos-rendah idealnya:

$$h(t) = \mathcal{F}^{-1}\{H(f)\} = \int_{-W_c}^{W_c} 1 \cdot e^{j 2\pi f t} df = 2 W_c \frac{\sin(2\pi W_c t)}{2\pi W_c t} = 2 W_c \text{sinc}(2 W_c t)$$

Ketika sebuah pulsa tegangan persegi yang sangat sempit dan tajam diumpankan ke saluran fisik riil, fenomena fisik dispersi terjadi:

![[kdjk-ch3-pulse-transmission-channel-dispersion-11.png]]

> [!abstract] Dekonstruksi Fenomena Dispersi dan Dering Pulsa
> Diagram di atas memperlihatkan perubahan drastis bentuk pulsa:
> 1. **Pelebaran Pulsa dalam Waktu (*Time Dispersion*):** Akibat hilangnya komponen frekuensi tinggi pada pita henti, pulsa masukan yang tajam melebar melintasi durasi aslinya.
> 2. **Dering Pulsa (*Pulse Ringing*):** Respons fungsi sinc memunculkan osilasi ekor gelombang bergelombang yang mereda secara perlahan di kedua sisi pulsa utama.

---

### **4.4 Interferensi Antar-Simbol (Inter-Symbol Interference - ISI)**

Jika kita berupaya memompa data dengan kecepatan setinggi mungkin dengan cara mempersempit interval antar-pulsa ($T \to 0$), ekor dering dari pulsa sebelumnya belum sempat mereda saat pulsa berikutnya tiba. 

Ekor-ekor gelombang dari pulsa masa lalu dan pulsa masa depan saling bertumpuk (*spillover*) dan mengotori nilai tegangan pulsa saat ini pada instan pencuplikan detektor penerima. Fenomena destruktif ini dinamakan **Interferensi Antar-Simbol (*Inter-Symbol Interference* - ISI)**. ISI merupakan musuh utama transmisi digital berkecepatan tinggi yang membatasi laju pensinyalan maksimum pada sembarang kanal pita terbatas!

---

## **5. Keterbatasan Fundamental pada Transmisi Digital (Fundamental Limits)**

### **5.1 Sinyal Biner Digital dan Kriteria Laju Nyquist Bebas ISI**

Bagaimana cara memancarkan pulsa secepat mungkin tanpa memicu bencana ISI? Jawaban monumental ini dirumuskan oleh **Harry Nyquist** pada tahun 1928:

#### **Kriteria Nyquist untuk Transmisi Bebas ISI:**
Melalui kanal lolos-rendah ideal dengan lebar pita $W_c$ Hz, laju transmisi pulsa maksimum teoretis yang dapat dicapai **tanpa menimbulkan interferensi antar-simbol (zero ISI)** pada instan pencuplikan adalah tepat dua kali lebar pita saluran:

$$r_{\max} = 2 W_c \quad [\text{pulsa/detik atau baud}]$$

Di mana:
- $r_{\max}$: Laju pensinyalan pulsa maksimum (*maximum pulse signaling rate*).
- $W_c$: Lebar pita fisik saluran (*channel bandwidth*) dalam Hertz ($\text{Hz}$).

Interval waktu pencuplikan minimum antar-pulsa adalah:
$$T = \frac{1}{2 W_c} \quad [\text{detik}]$$

Bentuk pulsa yang memenuhi kriteria Nyquist ini adalah pulsa sinc:
$$p(t) = \text{sinc}(2 W_c t) = \frac{\sin(2\pi W_c t)}{2\pi W_c t}$$

Fungsi $p(t)$ memiliki keistimewaan matematis mutlak:
$$p(k T) = p\left(\frac{k}{2 W_c}\right) = \begin{cases} 1, & k = 0 \text{ (Puncak Pulsa Saat Ini)} \\ 0, & k = \pm 1, \pm 2, \pm 3, \dots \text{ (Titik Cuplik Pulsa Lain)} \end{cases}$$

Tepat pada saat penerima mencuplik tegangan untuk pulsa ke-$k$, kontribusi ekor dering dari seluruh pulsa lainnya di saluran **bernilai tepat nol**!

Jika pensinyalan bersifat biner (2 tingkat tegangan, $\pm A$), setiap pulsa membawa 1 bit informasi. Maka laju bit maksimum Nyquist biner adalah:
$$R_{\text{biner}} = 1\text{ bit/pulsa} \times 2 W_c\text{ pulsa/detik} = 2 W_c \quad [\text{bps}]$$

---

### **5.2 Pensinyalan Multi-Level (Multilevel Signaling) pada Kanal Bebas Derau**

Untuk melipatgandakan laju bit melampaui $2 W_c$ bps tanpa memperlebar lebar pita media, kita dapat menggunakan $M$ tingkatan amplitudo tegangan diskret (*multilevel signaling*):

![[kdjk-ch3-multilevel-signaling-zero-isi-waveform-14.png]]

> [!abstract] Dekonstruksi Pensinyalan 4-Level Bebas ISI
> Grafik di atas mendemonstrasikan transmisi 4-level ($M = 4$):
> 1. Tersedia 4 tingkatan tegangan diskret: $\{-1\text{ V}, -1/3\text{ V}, +1/3\text{ V}, +1\text{ V}\}$.
> 2. Masing-masing tingkatan memetakan pasangan 2 bit informasi: $\{00, 01, 10, 11\}$.
> 3. Setiap pulsa kini membawa $m = \log_2(4) = 2\text{ bit}$ data.
> 4. Pada instan pencuplikan $t = 0, 1, 2, 3$, gelombang komposit tepat melintasi nilai tegangan simbol tanpa interferensi ekor pulsa tetangga!

#### **Formulasi Umum Laju Bit Nyquist Multi-Level:**
Untuk pensinyalan dengan $M$ tingkatan diskret ($M = 2^m$):

$$R = 2 W_c \log_2(M) = 2 m W_c \quad [\text{bps}]$$

Di mana:
- $R$: Laju bit data (*bit rate*) dalam bit per detik ($\text{bps}$).
- $W_c$: Lebar pita saluran ($\text{Hz}$).
- $M$: Jumlah tingkatan sinyal diskret ($M \ge 2$).
- $m = \log_2(M)$: Jumlah bit per pulsa simbol.

Efisiensi spektral maksimum adalah $\eta = \frac{R}{W_c} = 2 \log_2(M)\text{ bps/Hz}$.

---

### **5.3 Derau Termal Gaussian (AWGN) dan Penurunan Akurasi Deteksi**

Jika formula Nyquist mengindikasikan bahwa laju data dapat dinaikkan tanpa batas hanya dengan memperbanyak tingkatan sinyal $M$, mengapa kita tidak bisa mencapai kecepatan tak hingga pada saluran telepon 3 kHz? Penghambat mutlaknya adalah **Derau Termal Acak (*Thermal Noise*)**.

Derau termal memiliki distribusi amplitudo Gaussian (kurva lonceng normal):

![[kdjk-ch3-gaussian-noise-distribution-bell-curve-16.png]]

> [!abstract] Dekonstruksi Statistik Derau Gaussian
> Fungsi Kerapatan Probabilitas (*Probability Density Function* - PDF) tegangan derau:
> $$f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\frac{x^2}{2\sigma^2}}$$
> - Rata-rata $\mu = 0$ volt.
> - Variansi $\sigma^2$ menyatakan daya rata-rata derau ($N = \sigma^2$).
> - Ekor kurva lonceng membentang hingga $\pm \infty$, yang berarti selalu ada peluang munculnya lonjakan tegangan derau yang sangat tinggi.

Ketika jumlah tingkat $M$ dinaikkan pada batas daya pancar yang terbatas, jarak pemisah antar tingkat tegangan menyusut drastis:

![[kdjk-ch3-noise-limits-multilevel-accuracy-15.png]]

> [!abstract] Dekonstruksi Batasan Deteksi: Jarak Pemisah Simbol vs Amplitudo Derau
> - **$M = 4$ (Empat Tingkat Sinyal):** Jarak pemisah antar-ambang keputusan lebar. Amplitudo derau tipikal berada jauh di bawah ambang keputusan $\implies$ deteksi akurat bebas galat.
> - **$M = 8$ (Delapan Tingkat Sinyal):** Jarak pemisah ambang keputusan menyusut separuhnya. Fluktuasi derau yang sama kini dengan mudah melompati ambang batas, memicu ledakan kesalahan bit (*bit errors*) di penerima!

---

### **5.4 Rasio Sinyal terhadap Derau (SNR) dan Pengaruhnya terhadap Keandalan**

Kualitas kanal ditentukan oleh metrik **Rasio Sinyal terhadap Derau (*Signal-to-Noise Ratio* - SNR)**:

![[kdjk-ch3-signal-to-noise-ratio-waveforms-13.png]]
![[kdjk-ch3-channel-noise-reliability-error-rate-17.png]]

> [!abstract] Dekonstruksi Perilaku Gelombang terhadap SNR
> - **SNR Tinggi (*High SNR*):** Daya sinyal jauh lebih dominan ($S \gg N$). Gelombang mempertahankan bentuk pulsa yang jelas, menghasilkan transmisi praktis bebas galat (*virtually error-free*).
> - **SNR Rendah (*Low SNR*):** Daya derau sebanding dengan sinyal. Bentuk gelombang terdistorsi hebat, menyebabkan penerima sering salah menebak tingkat logika (*error-prone*).

#### **Formulasi Matematis SNR:**
Rasio daya sinyal rata-rata $S$ terhadap daya derau rata-rata $N$ dalam rasio linier:
$$\text{SNR} = \frac{S}{N} = \frac{P_{\text{signal}}}{P_{\text{noise}}}$$

Dinyatakan dalam skala logaritmik desibel ($\text{dB}$):
$$\text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR}) = 10 \log_{10}\left(\frac{S}{N}\right)$$

Konversi dari desibel ke linier:
$$\text{SNR} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$$

---

### **5.5 Teorema Kapasitas Kanal Shannon (Shannon's Channel Capacity Law)**

Pada tahun 1948, Claude Shannon membuktikan hukum paling fundamental dalam teori informasi: batas laju transmisi data maksimum teoretis di mana data dapat ditransmisikan dengan **keandalan sembarang (*arbitrarily reliable*, laju galat bit $\text{BER} \to 0$)** melalui kanal pita terbatas $W_c$ Hz yang terganggu derau Gaussian putih aditif (AWGN):

$$C = W_c \log_2(1 + \text{SNR}) \quad [\text{bps}]$$

Di mana:
- $C$: Kapasitas kanal Shannon maksimum (*channel capacity*) dalam bit per detik ($\text{bps}$).
- $W_c$: Lebar pita saluran (*bandwidth*) dalam Hertz ($\text{Hz}$).
- $\text{SNR}$: Rasio daya sinyal terhadap derau dalam **skala linier** ($S/N$, bukan dB!).

> [!important] Teorema Pengkodean Kanal Bersuara Shannon (*Noisy-Channel Coding Theorem*)
> 1. Jika laju transmisi data $R < C$, selalu ada skema pengkodean saluran (*channel coding*) yang memungkinkan transmisi data berlangsung dengan laju galat bit mendekati nol secara sembarang ($\text{BER} \to 0$).
> 2. Jika laju transmisi data $R > C$, maka komunikasi yang andal **secara fisik mustahil dicapai**, betapapun canggih algoritma koreksi galat yang digunakan!

Rumus konversi logaritma basis 2:
$$\log_2(x) = \frac{\log_{10}(x)}{\log_{10}(2)} \approx 3.3219 \log_{10}(x)$$

---

### **5.6 Studi Kasus Numerik dan Tabel Sistem Transmisi Digital Riil**

> [!example] Studi Kasus 1: Kapasitas Kanal Telepon Standar 3.4 kHz pada SNR 40 dB
> **Soal:**
> Sebuah saluran telepon memiliki lebar pita $W_c = 3400\text{ Hz}$ dan rasio derau $\text{SNR}_{\text{dB}} = 40\text{ dB}$. Hitung kapasitas kanal Shannon-nya!
> 
> **Penyelesaian:**
> 1. Ubah SNR ke skala linier:
>    $$\text{SNR} = 10^{40/10} = 10^4 = 10{,}000$$
> 2. Substitusikan ke rumus Shannon:
>    $$C = 3400 \times \log_2(1 + 10{,}000) = 3400 \times \log_2(10{,}001)$$
> 3. Hitung logaritma:
>    $$\log_2(10{,}001) = \frac{\log_{10}(10{,}001)}{\log_{10}(2)} \approx \frac{4.000043}{0.30103} \approx 13.2877$$
> 4. Hitung kapasitas:
>    $$C = 3400 \times 13.2877 \approx 45{,}178\text{ bps} \approx 45.2\text{ kbps}$$

> [!example] Studi Kasus 2: Komparasi Laju Nyquist 8-Level vs Batas Shannon pada Kanal 3 kHz (SNR 20 dB)
> **Soal:**
> Kanal suara berlebar pita $W_c = 3000\text{ Hz}$ menggunakan pensinyalan $8\text{-level}$. Saluran memiliki $\text{SNR}_{\text{dB}} = 20\text{ dB}$.
> 1. Hitung laju bit berdasarkan kriteria Nyquist 8-level!
> 2. Hitung kapasitas kanal teoretis Shannon!
> 3. Apakah komunikasi data tersebut dapat dijamin keandalannya?
> 
> **Penyelesaian:**
> 1. **Laju Nyquist ($M = 8 \implies m = \log_2(8) = 3\text{ bit/pulsa}$):**
>    $$R = 2 W_c \log_2(M) = 2 \times 3000 \times 3 = 18{,}000\text{ bps} = 18\text{ kbps}$$
> 2. **Kapasitas Shannon ($\text{SNR} = 10^{20/10} = 100$):**
>    $$C = 3000 \times \log_2(1 + 100) = 3000 \times \log_2(101)$$
>    $$\log_2(101) = \frac{\log_{10}(101)}{\log_{10}(2)} \approx \frac{2.00432}{0.30103} \approx 6.6582$$
>    $$C = 3000 \times 6.6582 \approx 19{,}975\text{ bps} \approx 20\text{ kbps}$$
> 3. **Evaluasi Keandalan:**
>    Karena $R = 18\text{ kbps} < C = 20\text{ kbps}$, transmisi secara fisik **mungkin dilakukan dengan keandalan sangat tinggi ($\text{BER} \to 0$)** dengan pengkodean kanal yang tepat.

#### **Tabel Spektrum dan Laju Bit Sistem Transmisi Riil:**

| Kanal Transmisi | Lebar Pita Fisik ($W_c$) | Laju Data Operasional ($R$) | Keterangan Sistem |
| :--- | :--- | :--- | :--- |
| **Kanal Suara PSTN** | $3.1\text{ kHz}$ ($300-3400\text{ Hz}$) | $33.6 - 56\text{ kbps}$ | Terbatas filter analog sentral telepon |
| **Kabel Pasangan Tembaga (DSL)** | $1\text{ MHz}$ | $1 - 6\text{ Mbps}$ | Modulasi DMT multi-kanal |
| **Kabel Koaksial TV Kabel** | $500 - 750\text{ MHz}$ | $30 - 40\text{ Mbps}$ per kanal $6\text{ MHz}$ | Modulasi 64-QAM / 256-QAM DOCSIS |
| **Radio Wi-Fi 5 GHz (802.11a/n)** | $300\text{ MHz}$ ($11\text{ kanal}$) | $54\text{ Mbps} - 450\text{ Mbps}$ | Modulasi adaptif OFDM |
| **Serat Optik Kaca Silika** | $> 15\text{ THz}$ (Jendela $1550\text{ nm}$) | Multi-Terabit/detik ($> 100\text{ Gbps}/\lambda$) | Atenuasi $0.2\text{ dB/km}$ dengan teknologi DWDM |

---

## **6. Rangkuman Bab (Chapter Summary)**

### **6.1 Tujuan dan Ruang Lingkup Materi**
Modul perkuliahan **Pertemuan 3: Dasar-dasar Sistem Komunikasi Data Bagian 1** membekali pemahaman mendalam tentang prinsip fisik dan hukum matematika yang mengatur sinyal dan kanal transmisi digital:
1. Pemahaman dekomposisi Fourier untuk analisis spektral sinyal dalam domain waktu dan frekuensi.
2. Penguasaan tahapan konversi sinyal analog-ke-digital (pencuplikan Nyquist, kuantisasi SQNR, dan PCM) serta rekonstruksi DAC melalui interpolasi sinc.
3. Karakterisasi keunggulan mutlak transmisi digital atas analog melalui eliminasi akumulasi derau oleh regenerator digital.
4. Perhitungan waktu transmisi total satu arah ($t_{\text{prop}} + L/R$) dan rasio kompresi citra/suara/video.
5. Pemahaman karakteristik kanal low-pass ($W_c$), respons impuls sinc, dispersi, dan penanggulangan ISI.
6. Penerapan Kriteria Laju Nyquist ($2 W_c$ pulsa/detik) dan Teorema Kapasitas Kanal Shannon ($C = W_c \log_2(1+\text{SNR})$).

---

### **6.2 Ringkasan Komprehensif per Sub Pokok Bahasan**

1. **Deret dan Transformasi Sinyal:** Sinyal periodik diuraikan menjadi komponen harmonik sinusoidal melalui Deret Fourier, sedangkan pulsa aperiodik dianalisis menggunakan Transformasi Fourier kontinu yang menghasilkan spektrum sinc. Transformasi analog-ke-digital (ADC) memerlukan pencuplikan minimal pada Laju Nyquist ($f_s \ge 2 f_{\max}$) untuk mencegah aliasing, dilanjutkan kuantisasi dengan kenaikan SQNR sekitar $6\text{ dB/bit}$. Rekonstruksi analog (DAC) memanfaatkan filter lolos-rendah ideal dan interpolasi Whittaker-Shannon.
2. **Karakteristik Sinyal Analog & Digital:** Sinyal analog kontinu rentan terhadap degradasi redaman, distorsi dispersi, dan derau kanal. Pada transmisi analog jarak jauh, penggunaan penguat (*amplifiers*) memicu akumulasi derau tak terpulihkan. Sebaliknya, transmisi digital mengandalkan regenerator digital berbasis logika ambang yang memperbarui dan meremajakan pulsa biner secara bersih $100\%$ di setiap segmen pengulang.
3. **Representasi Informasi Digital:** Informasi digital dikelompokkan ke dalam blok pesan diskret (berkas data, toleran penundaan) dan aliran kontinu (suara/video, sensitif latensi). Waktu transmisi total dihitung dari penjumlahan waktu tunda propagasi fisik ($d/v$) dan waktu emisi paket ($L/R$). Kompresi *lossless* mempertahankan akurasi biner sempurna, sedangkan kompresi *lossy* mengeksploitasi keterbatasan persepsi manusia untuk menghasilkan rasio kompresi tinggi pada multimedia.
4. **Karakteristik Kanal Komunikasi:** Saluran fisik mentransmisikan sinyal melalui respons filter lolos-rendah ($W_c$). Pemotongan frekuensi harmonik tinggi memicu respons impuls sinc yang melebar dalam domain waktu dan menghasilkan ekor dering (*ringing*). Ekor gelombang pulsa yang saling tumpang tindih menimbulkan interferensi antar-simbol (ISI) pada instan pencuplikan penerima.
5. **Keterbatasan Fundamental Transmisi Digital:** Nyquist membuktikan bahwa laju pensinyalan maksimum bebas ISI pada kanal pita $W_c$ Hz adalah $2 W_c$ pulsa/detik, yang dapat ditingkatkan kapasitas bitnya menjadi $2 W_c \log_2(M)$ bps melalui pensinyalan multi-level. Namun, kehadiran derau termal Gaussian AWGN mempersempit margin ambang deteksi. Claude Shannon merumuskan batas kapasitas teoretis mutlak $C = W_c \log_2(1+\text{SNR})$ bps; transmisi bebas galat secara sembarang hanya mungkin jika laju operasional $R < C$.

---

### **6.3 Poin Kunci dan Formulasi Matematis Inti**

1. **Deret Fourier Sinyal Periodik:**
   $$x(t) = a_0 + \sum_{n=1}^\infty \left[ a_n \cos(2\pi n f_0 t) + b_n \sin(2\pi n f_0 t) \right]$$
2. **Transformasi Fourier Pulsa:**
   $$X(f) = \int_{-\infty}^\infty x(t) e^{-j 2\pi f t} dt \implies \mathcal{F}\{\text{rect}(t/T)\} = T \text{sinc}(f T)$$
3. **Teorema Pencuplikan Nyquist:**
   $$f_s \ge 2 f_{\max}$$
4. **Rasio Sinyal terhadap Derau Kuantisasi:**
   $$\text{SQNR}_{\text{dB}} \approx 6.02 b + 1.76 \quad [\text{dB}]$$
5. **Waktu Transmisi Total Satu Arah:**
   $$t_{\text{total}} = t_{\text{prop}} + t_{\text{trans}} = \frac{d}{v} + \frac{L}{R} \quad [\text{detik}]$$
6. **Laju Pensinyalan Nyquist Bebas ISI:**
   $$r_{\max} = 2 W_c \quad [\text{pulsa/detik}]$$
7. **Laju Bit Nyquist Multi-Level:**
   $$R = 2 W_c \log_2(M) = 2 m W_c \quad [\text{bps}]$$
8. **Fungsi Kerapatan Probabilitas Derau Gaussian:**
   $$f(x) = \frac{1}{\sqrt{2\pi}\sigma} e^{-\frac{x^2}{2\sigma^2}}$$
9. **Rasio Sinyal terhadap Derau (SNR):**
   $$\text{SNR} = \frac{S}{N}, \quad \text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR})$$
10. **Teorema Kapasitas Kanal Shannon:**
    $$C = W_c \log_2(1 + \text{SNR}) \quad [\text{bps}]$$

---

### **6.4 Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Fundamental Sinyal Analog vs Sinyal Digital**

| Dimensi Perbandingan | Transmisi Sinyal Analog | Transmisi Sinyal Digital |
| :--- | :--- | :--- |
| **Bentuk Fisik Gelombang** | Gelombang kontinu mulus dalam waktu dan amplitudo | Deretan pulsa tegangan diskret bertingkat |
| **Sensitivitas Amplitudo** | Sangat rentan; distorsi kecil merusak informasi | Kebal; hanya membaca logika ambang batas |
| **Perangkat Pengulang Jarak Jauh**| Penguat Analog (*Amplifiers / Repeaters*) | Regenerator Digital (*Digital Regenerators*) |
| **Karakteristik Derau Jarak Jauh**| **Akumulasi Derau Monotonik** (SNR turun terus) | **Peremajaan Bebas Derau** ($100\%$ pulsa baru di tiap hop) |
| **Kebutuhan Lebar Pita** | Relatif sempit (hanya sesuai spektrum suara/sinyal) | Lebih lebar (memerlukan harmonik pulsa diskret) |
| **Pemrosesan & Enkripsi** | Sangat sulit dienkripsi atau diproses dengan DSP | Sangat mudah dikompresi, dienkripsi, dan diproses chip |

#### **Tabel 2: Perbandingan Informasi Berbasis Blok vs Aliran Kontinu**

| Parameter Operasional | Informasi Berbasis Blok (*Block*) | Aliran Kontinu (*Stream*) |
| :--- | :--- | :--- |
| **Sifat Aliran Data** | Paket terisolasi dengan ukuran pasti | Aliran tanpa henti dalam durasi panggilan/sesi |
| **Toleransi Keterlambatan** | Elastis (dapat ditunda tanpa merusak isi) | Ketat / Real-Time (latensi $< 150\text{ ms}$, jitter minimal) |
| **Toleransi Kesalahan Bit** | Nol toleransi (harus $100\%$ bebas galat) | Toleran kesalahan minor (packet loss $1-2\%$ tertoleransi) |
| **Protokol Lapisan Transport**| TCP (Handshake, ACK, Retransmisi) | UDP / RTP (Tanpa ACK, latensi minimal) |
| **Jenis Kompresi Unggulan** | Kompresi Lossless (ZIP, PNG, GZIP) | Kompresi Lossy (MP3, AAC, H.264, H.265) |

#### **Tabel 3: Komparasi Teorema Nyquist vs Teorema Shannon**

| Kriteria Komparasi | Teorema Nyquist (1928) | Teorema Shannon (1948) |
| :--- | :--- | :--- |
| **Asumsi Kondisi Kanal** | Kanal ideal **Bebas Derau (*Noiseless Channel*)** | Kanal riil **Berderau Gaussian (*AWGN Channel*)** |
| **Fokus Batasan Fisik** | Keterbatasan lebar pita ($W_c$) terhadap ISI | Keterbatasan daya sinyal terhadap derau ($S/N$) |
| **Formulasi Matematis** | $R_{\max} = 2 W_c \log_2(M)\text{ bps}$ | $C = W_c \log_2(1 + \text{SNR})\text{ bps}$ |
| **Peran Parameter $M$** | Bebas diperbesar untuk menaikkan bit rate | Dibatasi oleh jarak pemisah ambang terhadap derau |
| **Implikasi Praktis** | Menentukan laju pensinyalan simbol maksimum | Menentukan batas mutlak keandalan komunikasi data |

---

### **6.5 Kesimpulan Bab**
Pemahaman tentang deret dan transformasi sinyal, model saluran transmisi, serta batas fundamental Nyquist dan Shannon merupakan landasan konseptual paling kokoh dalam arsitektur telekomunikasi. Sistem digital terbukti unggul secara mutlak atas analog berkat kemampuan regenerator digital yang mampu meremajakan sinyal bebas cacat melintasi ribuan kilometer. Batas kecepatan transmisi pada media apa pun dipagari oleh dua dinding kokoh: lebar pita frekuensi yang membatasi laju pulsa bebas interferensi simbol (Nyquist), dan rasio sinyal terhadap derau yang membatasi kapasitas informasi andal maksimum (Shannon).

---

## **7. Peta Konsep (Concept Map)**

```mermaid
mindmap
  root((Sistem Komunikasi Data 1))
    Deret dan Transformasi Sinyal
      Domain Waktu dan Frekuensi
        Sinyal Sesaat Domain Waktu
        Spektrum Amplitudo Domain Frekuensi
      Analisis Fourier
        Deret Fourier Sinyal Periodik
        Spektrum Harmonik Frekuensi Ganjil
        Transformasi Fourier Pulsa Sinc
      Konversi Sinyal
        Pencuplikan Teorema Nyquist
        Kuantisasi dan Derau SQNR
        Pengkodean PCM Suara Telepon
        Rekonstruksi Interpolasi Sinc DAC
    Karakteristik Sinyal
      Sinyal Analog vs Digital
        Gelombang Kontinu Amplitudo Mulus
        Pulsa Tegangan Logika Diskret
      Gangguan Saluran Fisik
        Atenuasi Eksponensial Redaman
        Distorsi Amplitudo dan Fasa
        Derau Termal dan Impuls
      Penguat vs Regenerator
        Akumulasi Penguat Analog Buta
        Peremajaan Bersih Regenerator Digital
    Representasi Informasi Digital
      Format Pesan
        Blok Diskret Bebas Galat
        Aliran Kontinu Waktu Nyata
      Waktu Transmisi Total
        Waktu Tunda Propagasi Fisik
        Waktu Tunda Emisi Paket
      Kompresi Multimedia
        Metode Lossless Reversibel Sempurna
        Metode Lossy Ambang Persepsi
        Citra RGB Audio PCM Video
    Karakteristik Kanal Komunikasi
      Model Sistem Transmisi
        Pemancar Saluran dan Penerima
      Respons Saluran
        Kanal Lolos Rendah Ideal
        Respons Impuls Gelombang Sinc
        Pelebaran Dispersi dan Dering
        Interferensi Antar Simbol ISI
    Keterbatasan Fundamental Transmisi
      Kriteria Laju Nyquist
        Laju Bebas Interferensi Simbol
        Pensinyalan Multi Tingkat Amplitudo
      Derau dan Keandalan
        Distribusi Derau Termal Gaussian
        Rasio Sinyal Terhadap Derau
      Teorema Kapasitas Shannon
        Batas Teoretis Kapasitas Maksimum
        Evaluasi Keandalan Laju Transmisi
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Sistem Komunikasi Data 1** yang mencakup transformasi sinyal, sifat kanal, dan batas fundamental transmisi.
> - **Cabang Utama (Level 1):** Mengurai 5 sub pokok bahasan: (1) Deret dan Transformasi Sinyal, (2) Karakteristik Sinyal, (3) Representasi Informasi Digital, (4) Karakteristik Kanal Komunikasi, dan (5) Keterbatasan Fundamental Transmisi.
> - **Cabang Rincian (Level 2 & Level 3):** Membedah konsep matematis, fenomena fisik kanal, dan formulasi teoritis secara hierarkis.

---

## **8. Tag dan Link Terkait**

#komunikasi-data #transformasi-fourier #adc-dac #pcm #karakteristik-sinyal #kanal-transmisi #nyquist #shannon #batas-fundamental #semester-5 #ipb-university

- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data (Bagian 1)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data (Bagian 2)]]
- [[K1-K7|Catatan Sistem Informasi]]
- [[AI|Catatan Kecerdasan Artifisial]]
# **📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan keempat ini mengupas secara komprehensif **Dasar-dasar Sistem Komunikasi Data Bagian 2** merujuk pada kurikulum Departemen Ilmu Komputer IPB University dan literatur klasik Alberto Leon-Garcia & Indra Widjaja. Modul ini menyajikan empat pilar rekayasa implementasi sistem komunikasi: (1) **Pengkodean Saluran/Kanal (*Line Coding*)**, menelaah kriteria ketiadaan DC, pemulihan jam mandiri, efisiensi spektral, variasi skema NRZ, NRZI, Bipolar AMI (B8ZS/HDB3), Manchester, Differential Manchester, kerapatan spektral daya (PSD), dan kode blok $m\text{B}n\text{B}$ (4B5B, 8B10B, 64B66B); (2) **Modem & Modulasi Digital**, menguraikan kebutuhan modulasi passband frekuensi pembawa, modulasi biner ASK, FSK, BPSK, prinsip demodulasi koheren via perkalian kosinus dan filter lolos-rendah, serta Quadrature Amplitude Modulation (QAM) dan diagram konstelasi sinyal ortogonal (4-QAM/QPSK, 16-QAM, hingga konstelasi melingkar); (3) **Properti Berbagai Media Transmisi**, membedah spektrum elektromagnetik, hukum atenuasi kabel vs nirkabel, kabel twisted pair Cat 5e/6 & ADSL, kabel koaksial & jaringan HFC DOCSIS, fisika refleksi internal total (TIR) serat optik kaca silika, komparasi multimode vs single-mode, 3 jendela redaman optik ($850/1310/1550\text{ nm}$), multiplexing multi-terabit WDM/DWDM kisi ITU, serta alokasi radio nirkabel ISM dan satelit geostasioner GEO; (4) **Deteksi dan Koreksi Kesalahan**, membedah ruang kata sandi (*codeword space*), titik buta kanal, paritas 1D/2D, Internet Checksum komplemen satu 16-bit (RFC 1071), pembagian polinomial biner modulo-2 Cyclic Redundancy Check (CRC) dengan implementasi sirkuit register geser LFSR, serta Kode Hamming SEC dengan matriks paritas $H$ dan decoding vektor sindrom; serta ditutup dengan (5) **Transmisi Antarmuka Serial dan Sinkronisasi Jam**, merinci antarmuka fisik EIA RS-232 (DTE/DCE), fenomena *clock drift*, pembingkaian asinkron UART (Start/Stop bits), dan transmisi sinkron berkecepatan tinggi dengan pemulihan jam otomatis Phase-Locked Loop (PLL).

---

## **📑 Daftar Isi**

- [[#1. Pengkodean Saluran/Kanal (Line Coding)|1. Pengkodean Saluran/Kanal (Line Coding)]]
  - [[#1.1 Definisi, Tujuan, dan Kriteria Perancangan Line Coding|1.1 Definisi, Tujuan, dan Kriteria Perancangan Line Coding]]
  - [[#1.2 Taksonomi dan Karakteristik Gelombang Skema Line Coding|1.2 Taksonomi dan Karakteristik Gelombang Skema Line Coding]]
  - [[#1.3 Analisis Kerapatan Spektral Daya (Power Spectral Density - PSD)|1.3 Analisis Kerapatan Spektral Daya (Power Spectral Density - PSD)]]
  - [[#1.4 Kode Blok mBnB (Block Codes: 4B5B, 8B10B, dan 64B66B)|1.4 Kode Blok mBnB (Block Codes: 4B5B, 8B10B, dan 64B66B)]]
- [[#2. Modem & Modulasi Digital (Modems and Digital Modulation)|2. Modem & Modulasi Digital (Modems and Digital Modulation)]]
  - [[#2.1 Urgensi Modulasi Passband dan Model Matematis Gelombang Pembawa|2.1 Urgensi Modulasi Passband dan Model Matematis Gelombang Pembawa]]
  - [[#2.2 Modulasi Biner Dasar: ASK, FSK, dan PSK|2.2 Modulasi Biner Dasar: ASK, FSK, dan PSK]]
  - [[#2.3 Contoh Modulasi Baseband-ke-Passband dan Demodulasi Koheren|2.3 Contoh Modulasi Baseband-ke-Passband dan Demodulasi Koheren]]
  - [[#2.4 Modulasi Amplitudo Kuadratur (QAM) dan Diagram Konstelasi Sinyal|2.4 Modulasi Amplitudo Kuadratur (QAM) dan Diagram Konstelasi Sinyal]]
  - [[#2.5 Konstelasi Melingkar dan Desain Konstelasi Tingkat Tinggi|2.5 Konstelasi Melingkar dan Desain Konstelasi Tingkat Tinggi]]
- [[#3. Properti Berbagai Media Transmisi (Properties of Transmission Media)|3. Properti Berbagai Media Transmisi (Properties of Transmission Media)]]
  - [[#3.1 Spektrum Elektromagnetik dan Hukum Rambat Gelombang|3.1 Spektrum Elektromagnetik dan Hukum Rambat Gelombang]]
  - [[#3.2 Kabel Pasangan Kawat Terpilin (Twisted Pair) dan Teknologi DSL|3.2 Kabel Pasangan Kawat Terpilin (Twisted Pair) dan Teknologi DSL]]
  - [[#3.3 Kabel Koaksial dan Jaringan HFC (Hybrid Fiber-Coax)|3.3 Kabel Koaksial dan Jaringan HFC (Hybrid Fiber-Coax)]]
  - [[#3.4 Transmisi Serat Optik: Fisika Perambatan dan Refleksi Internal Total|3.4 Transmisi Serat Optik: Fisika Perambatan dan Refleksi Internal Total]]
  - [[#3.5 Karakteristik Serat Multimode vs Single-Mode|3.5 Karakteristik Serat Multimode vs Single-Mode]]
  - [[#3.6 Jendela Transmisi Optik dan Atenuasi Silika|3.6 Jendela Transmisi Optik dan Atenuasi Silika]]
  - [[#3.7 Wavelength-Division Multiplexing (WDM) dan Dense WDM (DWDM)|3.7 Wavelength-Division Multiplexing (WDM) dan Dense WDM (DWDM)]]
  - [[#3.8 Spektrum Gelombang Radio dan Komunikasi Nirkabel / Satelit|3.8 Spektrum Gelombang Radio dan Komunikasi Nirkabel / Satelit]]
- [[#4. Deteksi dan Koreksi Kesalahan (Error Detection and Correction)|4. Deteksi dan Koreksi Kesalahan (Error Detection and Correction)]]
  - [[#4.1 Model Sistem Pengendalian Kesalahan: ARQ vs FEC|4.1 Model Sistem Pengendalian Kesalahan: ARQ vs FEC]]
  - [[#4.2 Konsep Ruang Kata Sandi (Codeword Space) dan Titik Buta Kanal|4.2 Konsep Ruang Kata Sandi (Codeword Space) dan Titik Buta Kanal]]
  - [[#4.3 Pemeriksaan Paritas Satu Dimensi (Single Parity Check)|4.3 Pemeriksaan Paritas Satu Dimensi (Single Parity Check)]]
  - [[#4.4 Matriks Paritas Dua Dimensi (Two-Dimensional Parity Check)|4.4 Matriks Paritas Dua Dimensi (Two-Dimensional Parity Check)]]
  - [[#4.5 Internet Checksum (RFC 1071 dan Aritmatika 1's Complement)|4.5 Internet Checksum (RFC 1071 dan Aritmatika 1's Complement)]]
  - [[#4.6 Kode Polinomial dan Cyclic Redundancy Check (CRC)|4.6 Kode Polinomial dan Cyclic Redundancy Check (CRC)]]
  - [[#4.7 Implementasi Perangkat Keras CRC dengan Rangkaian Register Geser (LFSR)|4.7 Implementasi Perangkat Keras CRC dengan Rangkaian Register Geser (LFSR)]]
  - [[#4.8 Desain Polinomial Generator Standar Industri|4.8 Desain Polinomial Generator Standar Industri]]
  - [[#4.9 Kode Hamming Pengoreksi Kesalahan Tunggal (Single Error Correction - SEC)|4.9 Kode Hamming Pengoreksi Kesalahan Tunggal (Single Error Correction - SEC)]]
  - [[#4.10 Matriks Paritas H, Vektor Sindrom, dan Penguraian Kesalahan|4.10 Matriks Paritas H, Vektor Sindrom, dan Penguraian Kesalahan]]
  - [[#4.11 Jarak Minimum Hamming dan Evaluasi Kinerja Probabilitas|4.11 Jarak Minimum Hamming dan Evaluasi Kinerja Probabilitas]]
- [[#5. Transmisi Antarmuka Serial dan Sinkronisasi Jam (Serial Interface & Synchronization)|5. Transmisi Antarmuka Serial dan Sinkronisasi Jam (Serial Interface & Synchronization)]]
  - [[#5.1 Standarisasi Antarmuka Serial RS-232 (DTE vs DCE dan Jalur Sinyal)|5.1 Standarisasi Antarmuka Serial RS-232 (DTE vs DCE dan Jalur Sinyal)]]
  - [[#5.2 Masalah Sinkronisasi Jam dan Akumulasi Pergeseran Waktu (Clock Drift)|5.2 Masalah Sinkronisasi Jam dan Akumulasi Pergeseran Waktu (Clock Drift)]]
  - [[#5.3 Transmisi Asinkron: Pembingkaian Karakter dan Start/Stop Bits|5.3 Transmisi Asinkron: Pembingkaian Karakter dan Start/Stop Bits]]
  - [[#5.4 Transmisi Sinkron dan Rangkaian Pemulihan Jam Phase-Locked Loop (PLL)|5.4 Transmisi Sinkron dan Rangkaian Pemulihan Jam Phase-Locked Loop (PLL)]]
- [[#6. Rangkuman Bab (Chapter Summary)|6. Rangkuman Bab (Chapter Summary)]]
  - [[#6.1 Tujuan dan Ruang Lingkup Materi|6.1 Tujuan dan Ruang Lingkup Materi]]
  - [[#6.2 Ringkasan Komprehensif per Sub Pokok Bahasan|6.2 Ringkasan Komprehensif per Sub Pokok Bahasan]]
  - [[#6.3 Poin Kunci dan Formulasi Matematis Inti|6.3 Poin Kunci dan Formulasi Matematis Inti]]
  - [[#6.4 Tabel Perbandingan Komprehensif|6.4 Tabel Perbandingan Komprehensif]]
  - [[#6.5 Kesimpulan Bab|6.5 Kesimpulan Bab]]
- [[#7. Peta Konsep (Concept Map)|7. Peta Konsep (Concept Map)]]
- [[#8. Tag dan Link Terkait|8. Tag dan Link Terkait]]

## **1. Pengkodean Saluran/Kanal (Line Coding)**

### **1.1 Definisi, Tujuan, dan Kriteria Perancangan Line Coding**

Dalam transmisi baseband pita-dasar (seperti jaringan lokal kabel LAN atau interkoneksi antarchip komputer), sinyal digital biner tidak dimodulasi ke frekuensi radio tinggi, melainkan langsung dialirkan melalui kabel tembaga atau serat optik. Proses pengubahan deretan bit informasi biner $\{0, 1\}$ menjadi pulsa-pulsa tegangan listrik diskret yang siap ditransmisikan ke media fisik disebut **Penyandian Saluran (*Line Coding*)**.

Dalam memilih atau merancang skema *line coding*, terdapat enam kriteria rekayasa utama yang harus dipenuhi:
1. **Ketiadaan Komponen DC (*Zero DC Component*):**
   Banyak media transmisi (seperti transformator kopling kabel LAN dan repeater saluran) tidak dapat melewatkan arus searah (DC). Adanya komponen DC akan menyebabkan pemborosan daya dan fenomena **pergeseran garis-dasar (*baseline wander*)**, di mana level tegangan rata-rata melayang sehingga mengacaukan ambang deteksi penerima.
2. **Kemudahan Pemulihan Jam (*Clock / Timing Recovery*):**
   Penerima harus mengetahui persis kapan harus mencuplik (*sample*) sinyal yang masuk. Sinyal yang dikirim harus memiliki transisi level tegangan yang cukup rapat agar penerima dapat mengekstrak denyut jam (*clock recovery*) secara mandiri (*self-clocking*), bahkan saat mengirimkan rentetan bit '0' atau '1' yang sangat panjang.
3. **Efisiensi Spektral dan Kebutuhan Lebar Pita (*Bandwidth Efficiency*):**
   Spektrum sinyal yang dihasilkan harus seringkas mungkin agar tidak melampaui lebar pita fisik kabel, serta meminimalkan interferensi frekuensi radio.
4. **Efisiensi Konsumsi Daya (*Power Efficiency*):**
   Daya listrik rata-rata yang dibutuhkan untuk memancarkan sinyal harus sekecil mungkin pada rasio SNR yang diberikan.
5. **Kemampuan Deteksi Kesalahan Inheren (*Error Detection*):**
   Beberapa skema pengkodean memiliki struktur kode khusus yang memungkinkan penerima mendeteksi adanya pelanggaran aturan pensinyalan (misalnya pelanggaran polaritas AMI) sebagai indikasi awal terjadinya galat saluran.
6. **Kekebalan terhadap Pembalikan Polaritas (*Immunity to Polarity Inversion*):**
   Kabel twisted pair sering kali salah pasang secara terbalik polaritasnya ($+ \leftrightarrow -$). Skema diferensial mampu membaca data dengan benar tanpa terpengaruh polaritas kabel yang tertukar.

---

### **1.2 Taksonomi dan Karakteristik Gelombang Skema Line Coding**

Perhatikan perbandingan bentuk gelombang dari berbagai skema penyandian saluran standar untuk pola urutan bit masukan yang sama: `1 0 1 0 1 1 0 0 1`:

![[kdjk-ch3-line-coding-schemes-waveforms-comparison-18.png]]

> [!abstract] Dekonstruksi Skema Line Coding: Analisis Gelombang Komparatif
> Diagram di atas menyandingkan 6 metode penyandian saluran dasar untuk urutan bit `1 0 1 0 1 1 0 0 1`:
> 1. **Unipolar NRZ:** Bit 1 direpresentasikan oleh pulsa tegangan $+A$, sedangkan bit 0 direpresentasikan oleh tegangan $0\text{ V}$.
> 2. **Polar NRZ:** Bit 1 direpresentasikan oleh $+A/2$ (atau $+A$), sedangkan bit 0 direpresentasikan oleh $-A/2$ (atau $-A$).
> 3. **NRZ-Inverted (NRZI):** Menggunakan teknik pengkodean diferensial. Bit 1 ditandai dengan **adanya transisi tegangan** di awal interval bit, sedangkan bit 0 ditandai dengan **ketiadaan transisi**.
> 4. **Bipolar AMI (*Alternate Mark Inversion*):** Menggunakan 3 tingkatan tegangan $\{-A, 0, +A\}$. Bit 0 dipetakan ke $0\text{ V}$, sedangkan bit 1 dipetakan secara bergantian antara pulsa positif $+A$ dan pulsa negatif $-A$.
> 5. **Manchester:** Menggunakan transisi tegangan tepat di tengah interval bit. Bit 1 melompat dari tinggi ke rendah ($+A/2 \to -A/2$), sedangkan bit 0 melompat dari rendah ke tinggi ($-A/2 \to +A/2$).
> 6. **Differential Manchester:** Selalu memiliki transisi di tengah bit untuk penyinkronan jam. Logika bit ditentukan oleh keberadaan transisi di awal interval: bit 0 ada transisi di batas awal, sedangkan bit 1 tidak ada transisi di batas awal.

Mari kita bedah karakteristik matematis dan teknis dari masing-masing skema tersebut secara mendalam:

#### **1. Unipolar Non-Return-to-Zero (Unipolar NRZ)**
- **Aturan Pemetaan:** Bit '1' $\to +A$ volt; Bit '0' $\to 0$ volt.
- **Daya Rata-Rata:** Dengan asumsi probabilitas kemunculan bit seimbang ($P(0) = P(1) = 0.5$):
  $$P_{\text{avg}} = 0.5 \times A^2 + 0.5 \times 0^2 = \frac{A^2}{2}$$
- **Kelebihan:** Sangat sederhana untuk diimplementasikan secara perangkat keras digital.
- **Kelemahan Fatal:**
  - Memiliki komponen DC yang sangat masif ($\mu_v = A/2$), memboroskan daya untuk arus statis.
  - Jika terjadi rentetan bit '0' atau '1' yang panjang, tegangan tetap konstan $\implies$ penerima kehilangan sinkronisasi jam (*clock loss*).

#### **2. Polar Non-Return-to-Zero (Polar NRZ)**
- **Aturan Pemetaan:** Bit '1' $\to +A/2$ volt; Bit '0' $\to -A/2$ volt (atau $\pm A$).
- **Daya Rata-Rata:**
  $$P_{\text{avg}} = 0.5 \times \left(\frac{A}{2}\right)^2 + 0.5 \times \left(-\frac{A}{2}\right)^2 = \frac{A^2}{4}$$
- **Kelebihan:** Konsumsi daya rata-rata hanya separuh dari unipolar NRZ. Jika proporsi bit '0' dan '1' seimbang, komponen DC bernilai nol.
- **Kelemahan Fatal:** Tetap rentan terhadap hilangnya denyut jam jika terdapat rangkaian bit '0' atau '1' berurutan tanpa perubahan tegangan.

#### **3. NRZ-Inverted (NRZI / Differential Encoding)**
- **Aturan Pemetaan:**
  - Bit '1': Terjadi transisi level tegangan (dari tinggi ke rendah atau sebaliknya) pada permulaan interval bit.
  - Bit '0': Tidak ada transisi level tegangan; tegangan mempertahankan kondisi sebelumnya.
- **Kelebihan:** Kebal terhadap pembalikan polaritas kabel tembaga. Informasi tidak dibawa oleh tingkat tegangan absolut, melainkan oleh dinamika transisi.
- **Kelemahan:** Rangkaian bit '0' berturut-turut tetap tidak menghasilkan transisi sama sekali, sehingga memicu kegagalan pemulihan jam. Digunakan luas pada standar USB dan FDDI.

#### **4. Bipolar AMI (Alternate Mark Inversion)**
- **Aturan Pemetaan:** Menggunakan 3 tingkatan logika (*ternary signaling*):
  - Bit '0': Tegangan tepat $0\text{ V}$.
  - Bit '1': Bergantian antara pulsa $+A$ dan $-A$ secara berkala.
- **Kelebihan Luar Biasa:**
  - **Zero DC Component:** Karena setiap pulsa $+A$ selalu diimbangi oleh pulsa $-A$ berikutnya, nilai rata-rata tegangan sinyal jangka panjang dijamin tepat nol. Tidak ada masalah *baseline wander*!
  - **Efisiensi Spektral Tinggi:** Bandwidth yang dibutuhkan jauh lebih sempit dibandingkan Manchester.
  - **Pendeteksian Kesalahan Bawaan:** Jika dua pulsa positif atau dua pulsa negatif muncul berturut-turut tanpa diselingi pulsa berlawanan (*bipolar violation*), penerima langsung mendeteksi adanya galat saluran fisik!
- **Kelemahan & Solusi:** Deretan panjang bit '0' menghasilkan garis datar $0\text{ V}$ tanpa transisi jam. Masalah ini dipecahkan oleh operator telekomunikasi T-carrier (T1/E1) dengan teknik penggantian kode:
  - **B8ZS (Bipolar with 8-Zero Substitution):** Di Amerika Utara, 8 buah bit nol berturut-turut digantikan dengan pola pelanggaran polaritas khusus yang dapat dikenali penerima.
  - **HDB3 (High Density Bipolar 3):** Di Eropa, maksimal 3 bit nol berturut-turut yang diizinkan sebelum pulsa pelanggaran disisipkan.

#### **5. Manchester Encoding (Bi-Phase)**
- **Aturan Pemetaan:**
  - Bit '1': Paruh pertama $+A/2$, paruh kedua $-A/2$ (transisi turun / *falling edge* di tengah bit).
  - Bit '0': Paruh pertama $-A/2$, paruh kedua $+A/2$ (transisi naik / *rising edge* di tengah bit).
- **Kelebihan:**
  - **Self-Clocking Sempurna:** Setiap interval bit dijamin memiliki tepat satu transisi tegangan di tengah slot waktu, terlepas dari apa pun pola datanya! Sinkronisasi jam penerima tidak akan pernah hilang.
  - **Bebas Komponen DC:** Setiap interval bit memiliki durasi positif dan negatif yang sama persis, sehingga nilai rata-rata tegangan selalu nol.
- **Kelemahan:** Membutuhkan laju modulasi dua kali lipat ($2\text{ baud/bit}$), yang berarti **kebutuhan lebar pita saluran digandakan menjadi dua kali lipat** dibandingkan NRZ.
- **Standar Penggunaan:** Protokol Ethernet klasik 10 Mbps (10Base-T, IEEE 802.3).

#### **6. Differential Manchester**
- **Aturan Pemetaan:**
  - Transisi di tengah interval bit selalu ada dan hanya berfungsi sebagai denyut sinkronisasi jam.
  - Logika data ditentukan di batas awal interval bit:
    - Bit '0': Terdapat transisi tegangan di batas awal interval.
    - Bit '1': Tidak ada transisi tegangan di batas awal interval.
- **Kelebihan:** Menggabungkan keunggulan self-clocking sempurna Manchester dengan kekebalan terhadap pembalikan polaritas kabel.
- **Standar Penggunaan:** Jaringan Token Ring IBM (IEEE 802.5).

---

### **1.3 Analisis Kerapatan Spektral Daya (Power Spectral Density - PSD)**

Perilaku distribusi daya frekuensi dari masing-masing skema pengkodean saluran digambarkan melalui kurva kerapatan spektral daya (*Power Spectral Density* - PSD) terhadap frekuensi ternormalisasi $f T$:

![[kdjk-ch3-line-coding-power-spectral-density-19.png]]

> [!abstract] Dekonstruksi Spektrum Frekuensi Line Coding: Analisis Kurva PSD
> Kurva di atas memplot kerapatan daya ternormalisasi terhadap variabel frekuensi $f T$:
> 1. **Kurva NRZ (Garis Oranye):**
>    - Puncak daya maksimum berada tepat pada frekuensi nol ($f = 0$), menunjukkan adanya komponen DC yang sangat masif.
>    - Daya meluruh dan mencapai titik nol pertamanya pada $f T = 1$ ($f = 1/T = R$).
>    - Konsentrasi energi pada frekuensi sangat rendah membuatnya rentan distorsi pada transformator isolasi AC.
> 2. **Kurva Bipolar AMI (Garis Hijau):**
>    - Kerapatan daya bernilai **tepat nol pada frekuensi $f = 0$**, membuktikan ketiadaan komponen DC secara sempurna.
>    - Spektrum energi terkonsentrasi rapat dengan puncak pada $f T = 0.5$ ($f = R/2$), dan meluruh ke nol pada $f T = 1$.
>    - Sangat hemat lebar pita dan cocok untuk saluran transmisi jarak jauh.
> 3. **Kurva Manchester (Garis Biru):**
>    - Juga bernilai tepat nol pada $f = 0$ (bebas DC).
>    - Namun, puncak energinya terdorong ke frekuensi yang lebih tinggi (sekitar $f T \approx 0.8$), dan baru meluruh ke nol pada $f T = 2$ ($f = 2R$).
>    - Membutuhkan lebar pita dua kali lipat lebih lebar dari NRZ dan Bipolar untuk laju bit data yang sama.

---

### **1.4 Kode Blok $m\text{B}n\text{B}$ (Block Codes: 4B5B, 8B10B, dan 64B66B)**

Untuk mengatasi dilema antara kebutuhan sinkronisasi jam dan efisiensi lebar pita saluran pada jaringan berkecepatan tinggi, para insinyur mengembangkan teknik **Penyandian Blok $m\text{B}n\text{B}$ (*Block Coding*)**. 

Pada skema Manchester, efisiensi saluran turun menjadi $50\%$ karena overhead penggandaan baud ($1\text{B}2\text{B}$, overhead $100\%$). Kode blok memetakan sekelompok $m$ bit data informasi ke dalam sekelompok $n$ bit saluran fisik ($n > m$):

$$\text{Overhead Spektral} = \frac{n - m}{m} \times 100\%$$

#### **Mekanisme Kerja Kode 4B5B (Fast Ethernet 100Base-FX)**
- **Prinsip Operasi:** Setiap blok 4 bit data masukan ($2^4 = 16$ kombinasi) dipetakan ke dalam pola 5 bit saluran ($2^5 = 32$ kombinasi).
- **Pembatasan Panjang Run (*Run-Length Limitation*):** Dari 32 kombinasi 5 bit yang tersedia, dipilih 16 kombinasi khusus yang dijamin memiliki **maksimal satu angka '0' di awal/akhir dan tidak pernah memiliki lebih dari dua angka '0' berurutan**.
- **Sinergi dengan NRZI:** Pola 5 bit ini kemudian disalurkan menggunakan modulasi NRZI (di mana bit '1' menghasilkan transisi tegangan). Karena bit '0' dibatasi tidak pernah berderet panjang, transisi tegangan dijamin selalu terjadi secara berkala untuk sinkronisasi jam!
- **Efisiensi:** Overhead hanya $\frac{5-4}{4} = 25\%$ (jauh lebih efisien dibanding Manchester yang overhead-nya $100\%$). Untuk menghasilkan laju data 100 Mbps, saluran hanya perlu beroperasi pada 125 Mbaud.
- **Simbol Kontrol Khusus:** Sisa 16 kombinasi 5 bit yang tidak dipakai untuk data dimanfaatkan sebagai simbol kontrol jaringan, seperti *Start-of-Stream Delimiter* (SSD / J-K), *End-of-Stream Delimiter* (ESD / T-R), dan *Idle*.

#### **Kode 8B10B dan 64B66B pada Jaringan Modern**
- **Kode 8B10B:** Memetakan 8 bit data ke 10 bit simbol fisik (overhead $25\%$). Menjamin transisi jam yang rapat serta menjaga keseimbangan jumlah bit 1 dan 0 (*Disparity Balance*) untuk memastikan nol DC. Digunakan pada Gigabit Ethernet (1000Base-X), PCIe, SATA, dan USB 3.0.
- **Kode 64B66B:** Memetakan 64 bit data ke 66 bit saluran (overhead hanya $2/64 \approx 3.125\%$). Digunakan pada 10 Gigabit Ethernet (10GbE) dan standar serat optik berkecepatan ultra-tinggi untuk memaksimalkan efisiensi kapasitas serat optik.

## **2. Modem & Modulasi Digital (Modems and Digital Modulation)**

### **2.1 Urgensi Modulasi Passband dan Model Matematis Gelombang Pembawa**

Dalam penyandian saluran baseband (*line coding*), sinyal digital dialirkan langsung dalam bentuk pulsa persegi dengan energi yang terkonsentrasi di sekitar frekuensi nol (DC). Namun, pada kenyataannya, banyak saluran komunikasi fisik yang bersifat **pita-lewat (*bandpass / passband*)**:
- **Saluran Radio Nirkabel:** Gelombang elektromagnetik hanya dapat dipancarkan dan diterima secara efisien oleh antena berdimensi fisik proporsional terhadap panjang gelombang ($\text{Ukuran Antena} \approx \lambda/4$). Sinyal pita dasar berfrekuensi rendah membutuhkan antena berukuran ratusan kilometer, yang tentu saja mustahil dibangun!
- **Saluran Telepon PSTN Analog:** Jaringan telepon tradisional dirancang dengan filter yang hanya melewatkan frekuensi suara antara $300\text{ Hz}$ hingga $3400\text{ Hz}$. Komponen DC dan frekuensi di bawah $300\text{ Hz}$ diblokir total oleh transformator isolasi sentral telepon.

Untuk mengatasi batasan fisik ini, digunakan perangkat **Modem (*Modulator-Demodulator*)**. Modem bertugas melakukan **Modulasi Digital (*Digital Modulation*)**, yaitu memetakan deretan bit biner ke dalam parameter gelombang sinusoidal frekuensi tinggi yang disebut **Gelombang Pembawa (*Carrier Wave*)**:

$$s(t) = A(t) \cos(2\pi f_c t + \theta(t))$$

Di mana:
- $A(t)$: Amplitudo sesaat gelombang pembawa (*carrier amplitude*).
- $f_c$: Frekuensi pembawa (*carrier frequency*) dalam satuan Hertz ($\text{Hz}$), di mana $f_c \gg \text{lebar pita sinyal data}$.
- $\theta(t)$: Sudut fase sesaat gelombang pembawa (*carrier phase*) dalam satuan radian.

Terdapat tiga parameter fundamental pada gelombang sinusoidal yang dapat divariasikan oleh data biner: **Amplitudo ($A$)**, **Frekuensi ($f$)**, dan **Fase ($\theta$)**.

---

### **2.2 Modulasi Biner Dasar: ASK, FSK, dan PSK**

Berdasarkan parameter pembawa yang diubah oleh bit informasi, terdapat tiga skema modulasi digital biner dasar:

![[kdjk-ch3-digital-modulation-ask-fsk-waveforms-20.png]]
![[kdjk-ch3-phase-modulation-psk-waveform-21.png]]

> [!abstract] Dekonstruksi Bentuk Gelombang Modulasi Biner (ASK, FSK, PSK)
> Kedua grafik di atas memperlihatkan respon gelombang terhadap deretan bit masukan `1 1 1 0 0 1`:
> 1. **Amplitude Shift Keying (ASK / OOK):** Sinyal pembawa dipancarkan saat bit 1, dan dimatikan total ($0\text{ V}$) saat bit 0. Amplitudo berubah diskret, frekuensi dan fase konstan.
> 2. **Frequency Shift Keying (FSK):** Gelombang sinusoidal dipancarkan terus-menerus dengan amplitudo konstan, namun frekuensinya melompat antara frekuensi tinggi $f_1$ (saat bit 1) dan frekuensi lebih rendah $f_0$ (saat bit 0).
> 3. **Phase Shift Keying (PSK / BPSK):** Amplitudo dan frekuensi dijaga konstan persis. Setiap kali data biner berganti antara 1 dan 0, fase gelombang berbalik $180^\circ$ ($\pi\text{ radian}$), menciptakan diskontinuitas sudut tajam pada batas interval bit.

Mari kita formulasikan karakteristik matematis masing-masing teknik:

#### **1. Amplitude Shift Keying (ASK)**
Sering disebut sebagai *On-Off Keying* (OOK) dalam bentuk binernya:
$$s(t) = \begin{cases} A \cos(2\pi f_c t), & \text{untuk bit '1'} \\ 0, & \text{untuk bit '0'} \end{cases}$$
- **Kelebihan:** Deteksi demodulasi sangat sederhana (cukup menggunakan detektor selubung dioda dan perata tegangan). Digunakan luas pada komunikasi serat optik intensitas langsung (IM/DD) dan remote kendali nirkabel murah.
- **Kelemahan:** Sangat rentan terhadap derau fluktuasi amplitudo saluran dan redaman jarak jauh.

#### **2. Frequency Shift Keying (FSK)**
Memetakan logika biner ke dua frekuensi pembawa diskret:
$$s(t) = \begin{cases} A \cos(2\pi f_1 t), & \text{untuk bit '1'} \\ A \cos(2\pi f_0 t), & \text{untuk bit '0'} \end{cases}$$
- **Kelebihan:** Amplitudo gelombang konstan ($A$), sehingga kebal terhadap fluktuasi redaman saluran dan dapat menggunakan penguat daya non-linear berdaya tinggi tanpa distorsi. Digunakan pada standar modem awal Bell 103 (300 bps) dan transmisi radio paging.
- **Kelemahan:** Membutuhkan lebar pita transmisi yang jauh lebih lebar karena harus mengakomodasi dua pita frekuensi terpisah ($|f_1 - f_0|$).

#### **3. Phase Shift Keying (PSK / Binary PSK - BPSK)**
Memetakan data biner ke pergeseran fase gelombang sinusoidal:
$$s(t) = \begin{cases} A \cos(2\pi f_c t), & \text{untuk bit '1' (fase } \theta = 0\text{)} \\ A \cos(2\pi f_c t + \pi) = -A \cos(2\pi f_c t), & \text{untuk bit '0' (fase } \theta = \pi\text{)} \end{cases}$$
- **Sifat Matematis:** BPSK secara matematis ekuivalen dengan mengalikan gelombang pembawa $\cos(2\pi f_c t)$ dengan pulsa polar biner $x(t) \in \{+A, -A\}$:
  $$s(t) = x(t) \cos(2\pi f_c t)$$
- **Kelebihan:** Memberikan efisiensi daya dan ketahanan terhadap derau Gaussian (BER terendah pada daya yang sama) terbaik di antara ketiga skema biner dasar.

---

### **2.3 Contoh Modulasi Baseband-ke-Passband dan Demodulasi Koheren**

Proses pemindahan spektrum sinyal baseband ke frekuensi passband dan pemulihannya kembali di penerima diilustrasikan secara visual di bawah ini:

![[kdjk-ch3-modulation-baseband-to-passband-signal-22.png]]

> [!abstract] Dekonstruksi Modulator: Konversi Baseband ke Passband
> Pada pemancar:
> 1. Sinyal informasi biner `1 1 1 0 0 1` dibentuk menjadi gelombang pulsa baseband polar $x(t)$ dengan level $+A$ dan $-A$.
> 2. Sinyal $x(t)$ dikalikan secara analog dengan osilator gelombang pembawa lokal $\cos(2\pi f_c t)$.
> 3. Hasilnya adalah sinyal termodulasi passband $s(t) = x(t) \cos(2\pi f_c t)$, di mana fasa sinusoidal berbalik $180^\circ$ saat polaritas pulsa masukan melompat dari $+A$ ke $-A$.

Pada sisi penerima, bagaimana sinyal informasi baseband diekstraksi kembali dari gelombang frekuensi tinggi tersebut? Jawabannya adalah melalui **Demodulasi Koheren (*Coherent Demodulation*)**:

![[kdjk-ch3-demodulation-coherent-multiplication-smoothing-23.png]]

> [!abstract] Dekonstruksi Demodulator Koheren: Perkalian dan Penyaringan Lolos-Rendah
> Tahapan demodulasi koheren berjalan melalui langkah-langkah matematis presisi:
> 1. **Perkalian Frekuensi Pembawa Lokal:** Sinyal yang diterima $s(t) = x(t) \cos(2\pi f_c t)$ dikalikan kembali dengan gelombang pembawa lokal yang disinkronkan fasanya secara presisi $\cos(2\pi f_c t)$:
>    $$r(t) = s(t) \cos(2\pi f_c t) = x(t) \cos^2(2\pi f_c t)$$
> 2. **Identitas Trigonometri:**
>    $$\cos^2(\alpha) = \frac{1 + \cos(2\alpha)}{2}$$
>    Maka sinyal hasil perkalian menjadi:
>    $$r(t) = x(t) \left[ \frac{1 + \cos(4\pi f_c t)}{2} \right] = \frac{1}{2} x(t) + \frac{1}{2} x(t) \cos(4\pi f_c t)$$
> 3. **Penyaringan Lolos-Rendah (*Low-Pass Filter Smoothing*):**
>    - Suku pertama $\frac{1}{2} x(t)$ adalah komponen pita-dasar asli berfrekuensi rendah.
>    - Suku kedua $\frac{1}{2} x(t) \cos(4\pi f_c t)$ adalah komponen harmonik frekuensi tinggi yang berpusat pada dua kali frekuensi pembawa ($2 f_c$).
>    - Filter lolos-rendah memblokir suku harmonik tinggi $2 f_c$ dan meloloskan suku pertama, sehingga bentuk gelombang baseband asli $x(t)$ dipulihkan kembali dengan sempurna!
> 4. Sinyal baseband yang telah dihaluskan (*smoothed*) kemudian dilewatkan ke pembanding ambang (*threshold detector*) untuk merekonstruksi urutan bit asli `1 1 1 0 0 1`.

---

### **2.4 Modulasi Amplitudo Kuadratur (QAM) dan Diagram Konstelasi Sinyal**

Untuk meningkatkan laju bit tanpa memperlebar alokasi lebar pita frekuensi, digunakan modulasi **Quadrature Amplitude Modulation (QAM)**. QAM memanfaatkan fakta bahwa fungsi kosinus dan sinus saling ortogonal ($\int \cos(\omega t) \sin(\omega t) dt = 0$).

Dua pembawa sinusoidal berfrekuensi sama tetapi berbeda fase $90^\circ$ (kuadratur) dimodulasi secara independen oleh dua aliran data terpisah:
$$s(t) = A_k \cos(2\pi f_c t) + B_k \sin(2\pi f_c t)$$

Di mana:
- $A_k$: Komponen In-Phase (I).
- $B_k$: Komponen Quadrature (Q).

Secara ekuivalen, sinyal QAM dapat dipandang sebagai sebuah gelombang sinusoidal tunggal yang amplitudo dan fasanya dimodulasi secara serentak:
$$s(t) = \sqrt{A_k^2 + B_k^2} \cos\left(2\pi f_c t - \tan^{-1}\left(\frac{B_k}{A_k}\right)\right)$$

Setiap pasangan nilai amplitudo $(A_k, B_k)$ memetakan sebuah titik koordinat diskret pada bidang Cartesian dua dimensi. Kumpulan titik-titik ini disebut **Diagram Konstelasi Sinyal (*Signal Constellation*)**:

![[kdjk-ch3-signal-constellations-4qam-16qam-24.png]]

> [!abstract] Dekonstruksi Diagram Konstelasi Persegi: 4-QAM (QPSK) dan 16-QAM
> Diagram di atas memvisualisasikan dua skema konstelasi populer:
> 1. **4-QAM / QPSK (4 Titik Sinyal):**
>    - Memiliki 4 titik koordinat simetris pada kuadran: $(\pm A, \pm A)$.
>    - Setiap simbol merepresentasikan $m = \log_2(4) = 2\text{ bit}$ per interval simbol $T$.
>    - Memiliki jarak pemisah antar-titik yang lebar $\implies$ sangat tahan terhadap gangguan derau kanal.
> 2. **16-QAM (16 Titik Sinyal Persegi):**
>    - Menggunakan kisi matriks $4 \times 4$ dengan koordinat $A_k, B_k \in \{-3, -1, +1, +3\}$.
>    - Setiap simbol mengangkut $m = \log_2(16) = 4\text{ bit}$ informasi dalam satu kali pengiriman pulsa.
>    - Laju bit menjadi $4 \times$ laju baud simbol, melipatgandakan efisiensi spektral!
>    - Namun, jarak antar-titik menjadi jauh lebih rapat, menuntut rasio SNR saluran yang jauh lebih tinggi agar titik-titik konstelasi tidak saling tumpang tindih akibat derau.

---

### **2.5 Konstelasi Melingkar dan Desain Konstelasi Tingkat Tinggi**

Selain susunan kisi matriks persegi (*rectangular grid*), titik-titik sinyal dapat disusun dalam lintasan melingkar (*circular constellation*):

![[kdjk-ch3-circular-signal-constellations-amp-phase-25.png]]

> [!abstract] Dekonstruksi Konstelasi Melingkar: Variasi Amplitudo dan Sudut Fase
> Diagram di atas mendemonstrasikan dua varian geometri konstelasi:
> 1. **8-PSK (Melingkar Tunggal):**
>    - Kedelapan titik sinyal diletakkan pada lingkaran beradius sama (amplitudo konstan $\sqrt{A_k^2 + B_k^2} = R$).
>    - Informasi dikodekan murni pada 8 sudut fase berbeda ($\Delta \theta = 45^\circ$).
>    - Menghasilkan $m = \log_2(8) = 3\text{ bit/simbol}$.
>    - Keunggulan: Penguat daya pemancar dapat beroperasi pada efisiensi puncak karena tidak ada fluktuasi selubung amplitudo.
> 2. **16-Titik Melingkar Konsentris (Ring QAM):**
>    - Titik-titik sinyal didistribusikan pada dua lingkaran konsentris dengan radius (amplitudo) berbeda.
>    - Lingkaran dalam memuat 4 atau 8 fase, dan lingkaran luar memuat sisanya.
>    - Setiap simbol membawa 4 bit data dengan optimasi jarak Euclidean minimum terhadap batas daya rata-rata penguat.

Standar telekomunikasi modern memanfaatkan konstelasi yang jauh lebih padat:
- **64-QAM:** $m = 6\text{ bit/simbol}$ (dipakai pada WiFi 802.11a/g, modem DOCSIS 2.0).
- **256-QAM:** $m = 8\text{ bit/simbol}$ (dipakai pada TV kabel digital, DOCSIS 3.0, 4G LTE-Advanced).
- **1024-QAM / 4096-QAM:** $m = 10 - 12\text{ bit/simbol}$ (dipakai pada WiFi 6/7 dan 5G mmWave).

---

## **3. Properti Berbagai Media Transmisi (Properties of Transmission Media)**

Kinerja sistem komunikasi digital pada akhirnya ditentukan oleh sifat-sifat fisik dari media transmisi yang membentang antara pemancar dan penerima. Media transmisi diklasifikasikan menjadi dua kelompok besar:
1. **Media Terpandu (*Guided Media*):** Gelombang elektromagnetik dipandu merambat di dalam struktur fisik material (kabel kawat terpilin, kabel koaksial, serat optik).
2. **Media Tak Terpandu (*Unguided Media / Wireless*):** Gelombang elektromagnetik merambat bebas menembus ruang hampa udara atau atmosfer bumi (gelombang radio, microwave, inframerah).

---

### **3.1 Spektrum Elektromagnetik dan Hukum Rambat Gelombang**

Seluruh sistem telekomunikasi beroperasi dengan mengeksploitasi radiasi spektrum gelombang elektromagnetik:

![[kdjk-ch3-electromagnetic-spectrum-communications-26.png]]

> [!abstract] Dekonstruksi Spektrum Gelombang Elektromagnetik dalam Telekomunikasi
> Sumbu frekuensi logaritmik di atas merentang dari frekuensi daya rendah hingga spektrum sinar gamma:
> - **Frekuensi Suara Telepon Analog:** $10^2 - 10^4\text{ Hz}$ ($0.1 - 10\text{ kHz}$).
> - **Kabel Tembaga & DSL:** $10^5 - 10^7\text{ Hz}$ ($100\text{ kHz} - 10\text{ MHz}$).
> - **Gelombang Seluler & TV:** $10^8 - 10^9\text{ Hz}$ ($100\text{ MHz} - 1\text{ GHz}$).
> - **WiFi & Microwave:** $10^9 - 10^{10}\text{ Hz}$ ($1 - 10\text{ GHz}$).
> - **Jendela Transmisi Serat Optik:** $10^{14} - 10^{15}\text{ Hz}$ (spektrum inframerah dekat, $\sim 200\text{ THz}$).

#### **Hubungan Kecepatan Rambat, Frekuensi, dan Panjang Gelombang**
Kecepatan rambat gelombang elektromagnetik di dalam medium material dirumuskan sebagai:

$$v = \frac{c}{\sqrt{\epsilon_r}} = \lambda f$$

Di mana:
- $v$: Kecepatan rambat gelombang di dalam media ($\text{m/s}$).
- $c \approx 3 \times 10^8\text{ m/s}$: Kecepatan cahaya dalam ruang hampa udara.
- $\epsilon_r$: Konstanta dielektrik relatif medium material ($\epsilon_r \approx 2.1$ untuk plastik/kaca silika $\implies v \approx 2 \times 10^8\text{ m/s} = \frac{2}{3} c$).
- $\lambda$: Panjang gelombang fisik (*wavelength*) dalam satuan meter ($\text{m}$).
- $f$: Frekuensi gelombang dalam satuan Hertz ($\text{Hz}$).

#### **Diferensiasi Redaman: Media Terpandu vs Nirkabel**
- **Media Terpandu (Kabel):** Redaman daya bersifat **eksponensial terhadap jarak** akibat disipasi panas resistif konduktor:
  $$P(d) = P_0 10^{-\frac{\alpha d}{10}}$$
  Di mana $\alpha$ adalah koefisien atenuasi kabel dalam satuan $\text{dB/km}$. Redaman linier dalam desibel sebanding langsung dengan panjang bentangan kabel.
- **Media Nirkabel (Radio Ruang Bebas):** Gelombang menyebar secara radial ke segala arah, sehingga kerapatan daya melemah mengikuti hukum kuadrat terbalik (*inverse-square law*):
  $$P(d) \propto \frac{P_0}{d^n}$$
  Di mana $n = 2$ pada ruang hampa bebas (*Friis free-space loss*), dan $n = 3 - 4$ pada lingkungan perkotaan yang dipenuhi pantulan gedung (*multipath path loss*).

---

### **3.2 Kabel Pasangan Kawat Terpilin (Twisted Pair) dan Teknologi DSL**

Kabel pasangan kawat terpilin (*Twisted Pair*) merupakan media terpandu tertua dan paling banyak terpasang di dunia. Kabel ini terdiri dari dua kawat tembaga berisolator yang dipilin satu sama lain dalam pola heliks.

![[kdjk-ch3-twisted-pair-attenuation-vs-frequency-27.png]]

> [!abstract] Dekonstruksi Karakteristik Redaman Twisted Pair
> Grafik di atas memplot redaman daya per kilometer terhadap kenaikan frekuensi:
> 1. **Peningkatan Redaman Seiring Frekuensi:** Redaman melonjak drastis dari beberapa $\text{dB/km}$ pada frekuensi suara ($1\text{ kHz}$) hingga mencapai lebih dari $20 - 40\text{ dB/km}$ pada frekuensi di atas $1\text{ MHz}$.
> 2. **Pengaruh Ketebalan Kawat (Gauge):** Kawat yang lebih tebal (22-gauge) memiliki resistansi lebih kecil sehingga redamannya lebih rendah dibanding kawat yang lebih tipis (26-gauge).
> 3. **Alasan Fisik Pemilinan (*Twisting*):** Dua kawat yang dipilin secara rapat memastikan bahwa radiasi elektromagnetik eksternal menginduksi tegangan derau yang sama besar pada kedua kawat. Penerima diferensial (*differential receiver*) hanya mengukur selisih tegangan ($V_+ - V_-$), sehingga derau eksternal saling menghilangkan (*common-mode rejection*)!

#### **Standarisasi Kategori Kabel UTP (Unshielded Twisted Pair)**
- **Kategori 3 (Cat 3):** Kawat telepon lama, lebar pita tersertifikasi hingga $16\text{ MHz}$, laju data maksimal $10\text{ Mbps}$ (10Base-T) dengan panjang jangkauan $100\text{ meter}$.
- **Kategori 5 / 5e (Cat 5e):** Kawat dipilin jauh lebih rapat (sekitar 3-4 pilinan per inci), lebar pita hingga $100\text{ MHz}$, mendukung laju data $100\text{ Mbps}$ (100Base-TX) dan Gigabit Ethernet (1000Base-T) hingga $100\text{ meter}$.
- **Kategori 6 / 6a (Cat 6a):** Dilengkapi pemisah fisik silang (*internal spline*) antarpasang, lebar pita hingga $250 - 500\text{ MHz}$, mendukung $10\text{ Gbps}$ (10GBase-T).
- **Shielded Twisted Pair (STP):** Setiap pasangan dibungkus lapisan pelindung foil logam untuk meniadakan interferensi elektromagnetik (EMI) pada lingkungan industri.

#### **Teknologi ADSL (Asymmetric Digital Subscriber Line)**
Memanfaatkan infrastruktur kabel telepon tembaga lokal yang sudah terpasang ke rumah-rumah dengan membagi spektrum menjadi tiga pita terpisah:
- **$0 - 4\text{ kHz}$:** Sinyal suara telepon tradisional (POTS), dipisahkan oleh filter *splitter*.
- **$25 - 138\text{ kHz}$:** Aliran unggah (*upstream data*), laju $16\text{ kbps} - 1\text{ Mbps}$.
- **$138\text{ kHz} - 1.1\text{ MHz}$:** Aliran unduh (*downstream data*), laju $1.5\text{ Mbps} - 8\text{ Mbps}$ (ADSL2+ hingga $24\text{ Mbps}$).

---

### **3.3 Kabel Koaksial dan Jaringan HFC (Hybrid Fiber-Coax)**

Kabel koaksial (*Coaxial Cable*) terdiri dari konduktor tembaga silindris di bagian tengah, dikelilingi lapisan dielektrik isolator, dibungkus anyaman pelindung konduktor logam luar, dan dilapisi jaket pelindung eksternal. Struktur silindris simetris ini memberikan pelindung elektromagnetik yang sangat superior dibandingkan twisted pair.

![[kdjk-ch3-coaxial-cable-attenuation-curves-28.png]]

> [!abstract] Dekonstruksi Redaman Kabel Koaksial
> Kurva karakteristik redaman di atas menunjukkan bahwa:
> - Redaman kabel koaksial meningkat sebanding dengan akar kuadrat frekuensi ($\alpha \propto \sqrt{f}$) akibat **efek kulit (*skin effect*)**, di mana arus frekuensi tinggi terkonsentrasi hanya pada permukaan tipis konduktor tembaga.
> - Namun, lebar pita operasional kabel koaksial sangat lebar, mampu menghantarkan frekuensi hingga $750 - 1000\text{ MHz}$ ($1\text{ GHz}$).

#### **Arsitektur Jaringan HFC (Hybrid Fiber-Coax) dan Modem Kabel**
Perusahaan TV kabel merevolusi jaringan distribusi mereka menjadi arsitektur hibrida berkecepatan tinggi:

![[kdjk-ch3-hfc-cable-network-topology-30.png]]
![[kdjk-ch3-cable-modem-spectrum-upstream-downstream-29.png]]

> [!abstract] Dekonstruksi Jaringan Kabel HFC dan Alokasi Spektrum DOCSIS
> Kedua diagram di atas menjelaskan topologi dan alokasi frekuensi internet TV kabel:
> 1. **Topologi HFC:**
>    - Serat optik membawa sinyal gabungan multi-gigabit dari sentral (*Cable Headend*) menuju node optik lingkungan (*Fiber Node*).
>    - Dari *Fiber Node*, sinyal optik diubah menjadi sinyal listrik RF dan didistribusikan ke ratusan rumah pelanggan menggunakan kabel koaksial bersama (*shared tree topology*) yang dibantu penguat dua arah (*bidirectional amplifiers*).
> 2. **Alokasi Spektrum DOCSIS (Data Over Cable Service Interface Specification):**
>    - **$5 - 42\text{ MHz}$ (Upstream Band):** Digunakan untuk transmisi data unggah pelanggan ke headend. Sangat rentan terhadap akumulasi derau interferensi rumah tangga (*ingress noise*).
>    - **$54 - 550\text{ MHz}$ (Downstream Video):** Saluran siaran televisi analog dan digital konvensional (lebar $6\text{ MHz}$ per kanal di NTSC / Amerika, $8\text{ MHz}$ di PAL / Eropa).
>    - **$550 - 750+\text{ MHz}$ (Downstream Cable Modem):** Kanal khusus downstream internet. Setiap kanal $6\text{ MHz}$ menggunakan modulasi 64-QAM atau 256-QAM untuk menghantarkan laju data $30 - 40\text{ Mbps}$ per kanal secara terbagi (*shared medium*).

---

### **3.4 Transmisi Serat Optik: Fisika Perambatan dan Refleksi Internal Total**

Serat optik (*Optical Fiber*) adalah media transmisi terpandu paling canggih dalam sejarah telekomunikasi modern, mampu mengalirkan data dengan kapasitas terabit per detik melintasi benua dan samudra.

![[kdjk-ch3-optical-fiber-system-block-diagram-31.png]]

> [!abstract] Dekonstruksi Sistem Komunikasi Serat Optik
> Diagram blok sistem di atas mencakup tiga elemen inti:
> 1. **Pemancar Optik (*Transmitter*):** Mengubah sinyal listrik biner menjadi pulsa cahaya menggunakan sumber semikonduktor berkecepatan tinggi: **LED (*Light Emitting Diode*)** untuk sistem murah jarak pendek, atau **Dioda Laser (*Injection Laser Diode* - ILD)** untuk transmisi jarak jauh berkecepatan ultra-tinggi.
> 2. **Saluran Serat Kaca (*Silica Glass Fiber*):** Media transmisi fisik berupa untaian kaca silika murni berdiameter sehelai rambut.
> 3. **Penerima Optik (*Receiver*):** Mengubah kembali kedipan foton cahaya menjadi sinyal arus listrik menggunakan sensor fotodetektor: **PIN Photodiode** atau **APD (*Avalanche Photodiode*)**.

#### **Prinsip Fisika: Refleksi Internal Total (Total Internal Reflection - TIR)**
Struktur serat optik terdiri dari silinder kaca dalam yang disebut **inti (*core*)** dengan indeks bias $n_1$, yang diselimuti oleh lapisan kaca luar konsentris yang disebut **selubung (*cladding*)** dengan indeks bias $n_2$, di mana $n_1 > n_2$:

![[kdjk-ch3-optical-fiber-total-internal-reflection-32.png]]

> [!abstract] Dekonstruksi Hukum Snellius dan Sudut Kritis Pembiasan
> Diagram optik di atas memperlihatkan perambatan berkas cahaya pada antarmuka core-cladding:
> 1. Berdasarkan **Hukum Snellius**:
>    $$n_1 \sin(\theta_1) = n_2 \sin(\theta_2)$$
> 2. Ketika seberkas cahaya merambat dari media yang lebih rapat ($n_1$) menuju media yang kurang rapat ($n_2$), berkas cahaya akan dibiaskan menjauhi garis normal ($\theta_2 > \theta_1$).
> 3. **Sudut Kritis ($\theta_c$):** Sudut datang $\theta_1$ di mana sudut bias $\theta_2$ tepat mencapai $90^\circ$:
>    $$\sin(\theta_c) = \frac{n_2}{n_1} \implies \theta_c = \sin^{-1}\left(\frac{n_2}{n_1}\right)$$
> 4. **Kondisi Refleksi Internal Total:** Jika berkas cahaya menyentuh dinding selubung dengan sudut datang **lebih besar dari sudut kritis ($\theta \ge \theta_c$)**, maka **100% energi cahaya akan dipantulkan kembali ke dalam inti tanpa ada radiasi yang bocor keluar**. Berkas cahaya terperangkap dan memantul zigzag menyusuri sepanjang kabel serat optik!

---

### **3.5 Karakteristik Serat Multimode vs Single-Mode**

Berdasarkan geometri diameter inti dan karakteristik perambatan gelombang cahayanya, serat optik terbagi menjadi dua kategori fundamental:

![[kdjk-ch3-multimode-vs-singlemode-fiber-paths-33.png]]

> [!abstract] Dekonstruksi Perbandingan: Multimode vs Single-Mode Fiber
> Perbandingan visual di atas memperlihatkan perbedaan dramatis lintasan optik:
> 1. **Serat Multimode (*Multimode Fiber* - MMF):**
>    - **Dimensi Fisik:** Diameter inti relatif besar ($50\ \mu\text{m}$ hingga $62.5\ \mu\text{m}$), jauh lebih besar daripada panjang gelombang cahaya ($\sim 1\ \mu\text{m}$).
>    - **Lintasan Cahaya Multi-Jalur:** Cahaya merambat melalui ratusan jalur refleksi berbeda yang disebut **moda gelombang (*modes*)**. Lintasan aksial lurus merambat lebih cepat, sedangkan lintasan zigzag sudut curam menempuh jarak fisik yang lebih panjang sehingga tiba lebih lambat di penerima.
>    - **Dispersi Modal (*Modal Dispersion*):** Perbedaan waktu tempuh antar-moda menyebabkan pulsa cahaya melebar (*pulse spreading*) secara drastis di ujung penerima. Fenomena ini membatasi laju data dan jarak jangkauan maksimal serat multimode (hanya $\approx 500\text{ m} - 2\text{ km}$).
>    - **Aplikasi:** Jaringan lokal LAN kampus, interkoneksi server di data center, dipasangkan dengan sumber LED murah.
> 2. **Serat Moda-Tunggal (*Single-Mode Fiber* - SMF):**
>    - **Dimensi Fisik:** Diameter inti dibuat sangat tipis ($8.3 - 10\ \mu\text{m}$), mendekati orde panjang gelombang cahaya.
>    - **Lintasan Lurus Tunggal:** Karena intinya sangat sempit, sifat gelombang elektromagnetik membatasi perambatan cahaya hanya pada **satu moda aksial lurus tunggal** sepanjang sumbu kabel.
>    - **Nol Dispersi Modal:** Ketiadaan lintasan zigzag meniadakan dispersi modal secara total! Pulsa cahaya mempertahankan bentuknya yang tajam melintasi jarak puluhan kilometer.
>    - **Aplikasi:** Jaringan tulang punggung (*backbone*) telekomunikasi antar-kota, kabel serat optik bawah laut lintas benua, transmisi multi-gigabit/terabit jarak jauh menggunakan sumber laser presisi tinggi.

---

### **3.6 Jendela Transmisi Optik dan Atenuasi Silika**

Atenuasi serat optik kaca silika tidak konstan di seluruh panjang gelombang, melainkan memperlihatkan kurva karakteristik dengan lembah redaman minimum:

![[kdjk-ch3-optical-fiber-attenuation-loss-windows-34.png]]

> [!abstract] Dekonstruksi Kurva Redaman Kaca Silika dan Jendela Transmisi Optik
> Grafik di atas memetakan redaman daya ($\text{dB/km}$) terhadap panjang gelombang cahaya ($\text{nm}$):
> 1. **Hamburan Rayleigh (*Rayleigh Scattering*):** Pada panjang gelombang pendek ($< 800\text{ nm}$), foton terhambur oleh fluktuasi mikroskopis kepadatan kaca silika ($\alpha \propto 1/\lambda^4$), menyebabkan redaman sangat tinggi.
> 2. **Puncak Serapan Air (*Water Peak*):** Terdapat lonjakan redaman tajam di sekitar $1400\text{ nm}$ yang disebabkan oleh serapan getaran molekul ion hidroksil residu ($OH^-$ ions) yang terperangkap dalam kaca saat proses manufaktur.
> 3. **Tiga Jendela Transmisi Standar Industri:**
>    - **Jendela Pertama ($850\text{ nm}$):** Redaman $\approx 2.0 - 3.0\text{ dB/km}$. Digunakan pada generasi awal serat multimode bersama pemancar GaAs LED murah.
>    - **Jendela Kedua ($1310\text{ nm}$):** Redaman $\approx 0.35 - 0.5\text{ dB/km}$. Memiliki keunggulan dispersi kromatika material bernilai nol pada serat silika standar.
>    - **Jendela Ketiga ($1550\text{ nm}$):** **Redaman terendah mutlak ($\approx 0.2\text{ dB/km}$)**. Jendela emas telekomunikasi global (Pita C: $1530-1565\text{ nm}$ dan Pita L: $1565-1625\text{ nm}$). Bertepatan tepat dengan pita penguatan penguat optik langsung EDFA (*Erbium-Doped Fiber Amplifier*).

Dengan redaman hanya $0.2\text{ dB/km}$ pada jendela $1550\text{ nm}$, sinyal cahaya dapat merambat sejauh $50\text{ km}$ dan masih mempertahankan lebih dari $10\%$ daya aslinya tanpa memerlukan satu pun stasiun repeater!

---

### **3.7 Wavelength-Division Multiplexing (WDM) dan Dense WDM (DWDM)**

Jendela optik ketiga pada rentang $1550\text{ nm}$ menyediakan rentang lebar pita frekuensi optik yang luar biasa masif: lebih dari **$25.000\text{ GHz}$ ($25\text{ THz}$)**! Untuk memanfaatkan potensi kapasitas raksasa ini tanpa terbentur batas kecepatan elektronik chip digital tunggal, dikembangkan teknologi **Wavelength-Division Multiplexing (WDM)**:

![[kdjk-ch3-wdm-multiplexing-architecture-fibers-35.png]]

> [!abstract] Dekonstruksi Arsitektur Multiplexing Panjang Gelombang (WDM)
> Diagram arsitektur di atas mendemonstrasikan prinsip kerja WDM:
> 1. Sebanyak $N$ aliran data listrik digital diubah menjadi $N$ berkas cahaya berpanjang gelombang (warna) berbeda yang presisi: $\lambda_1, \lambda_2, \dots, \lambda_N$.
> 2. Perangkat optik pasif **Multiplexer (MUX)** menggabungkan seluruh berkas cahaya multi-warna tersebut ke dalam satu untai serat optik tunggal.
> 3. Setiap panjang gelombang merambat melintasi serat secara simultan tanpa saling mengganggu, bertindak layaknya kanal sirkuit fisik independen berkecepatan puluhan gigabit per detik.
> 4. Di ujung penerima, perangkat optik prisma/kisi difraksi **Demultiplexer (DEMUX)** memisahkan kembali masing-masing warna cahaya ke detektor fotodioda yang bersangkutan.

#### **Dense Wavelength-Division Multiplexing (DWDM) dan Standarisasi Kisi ITU**
Untuk memadatkan lebih banyak kanal ke dalam satu serat, teknologi berevolusi menjadi **DWDM (*Dense WDM*)**:

![[kdjk-ch3-dwdm-itu-grid-spectrum-spacing-36.png]]

> [!abstract] Dekonstruksi Kisi Spektrum DWDM Standar ITU-T
> Grafik spektrum di atas memperlihatkan kerapatan kanal optik:
> - Badan standarisasi internasional ITU-T menetapkan kisi frekuensi baku (*ITU Grid*) dengan spasi kanal optik yang sangat rapat: **$100\text{ GHz}$ ($\Delta \lambda \approx 0.8\text{ nm}$)** atau **$50\text{ GHz}$ ($\Delta \lambda \approx 0.4\text{ nm}$)**.
> - Sebuah serat optik tunggal komersial modern dapat mengangkut **$80$ hingga $160$ kanal panjang gelombang** sekaligus.
> - Jika setiap kanal beroperasi pada $100\text{ Gbps}$, maka total kapasitas transmisi satu helai serat optik mencapai:
>   $$\text{Kapasitas Total} = 160 \times 100\text{ Gbps} = 16\text{ Terabit/detik} = 16\text{ Tbps}!$$
> - Kabel bawah laut lintas samudra modern yang membundel puluhan pasang serat optik mampu menghantarkan ratusan Terabit data per detik untuk menopang seluruh lalu lintas internet antardunia.

---

### **3.8 Spektrum Gelombang Radio dan Komunikasi Nirkabel / Satelit**

Ketika komunikasi kabel tidak memungkinkan atau mobilitas pengguna mutlak diperlukan, transmisi beralih ke gelombang radio nirkabel:

![[kdjk-ch3-radio-frequency-spectrum-allocation-37.png]]

> [!abstract] Dekonstruksi Alokasi Spektrum Frekuensi Radio Internasional
> Diagram spektrum di atas merangkum pembagian pita radio oleh ITU:
> - **VLF / LF ($3 - 300\text{ kHz}$):** Navigasi maritim dan komunikasi kapal selam menembus air laut.
> - **MF ($300\text{ kHz} - 3\text{ MHz}$):** Siaran radio AM komersial. Merambat melalui gelombang tanah (*ground wave*).
> - **HF ($3 - 30\text{ MHz}$):** Radio amatir dan gelombang pendek (*Shortwave*). Memantul bolak-balik antara permukaan bumi dan lapisan ionosfer bumi (*sky wave*), memungkinkan jangkauan antarbenua.
> - **VHF / UHF ($30\text{ MHz} - 3\text{ GHz}$):** Siaran radio FM, TV broadcast terestrial, komunikasi seluler (GSM, 3G, 4G LTE), GPS, dan pita nirkabel ISM ($2.4\text{ GHz}$). Merambat secara garis pandang (*Line-of-Sight* - LOS).
> - **SHF ($3 - 30\text{ GHz}$):** Radar militer, WiFi pita $5\text{ GHz}$, link transmisi gelombang mikro terestrial, dan transponder satelit komunikasi.
> - **EHF ($30 - 300\text{ GHz}$):** Gelombang milimeter (*mmWave*), digunakan pada 5G berkecepatan ultra-tinggi dan sensor radar otomotif.

#### **Pita Frekuensi Bebas Lisensi ISM (2.4 GHz dan 5 GHz)**
Pemerintah mengalokasikan pita *Industrial, Scientific, and Medical* (ISM) untuk dapat digunakan oleh publik tanpa memerlukan lisensi frekuensi berbayar:
- **Pita 2.4 GHz ($2.400 - 2.4835\text{ GHz}$):** Digunakan bersama oleh WiFi (802.11b/g/n), Bluetooth, telepon tanpa kabel (*cordless*), dan microwave oven. Sangat padat dan rentan interferensi bersama.
- **Pita 5 GHz ($5.150 - 5.850\text{ GHz}$):** Digunakan oleh WiFi 5/6 (802.11a/n/ac/ax). Memiliki lebar pita jauh lebih lapang dengan puluhan saluran bebas tumpang tindih, namun jangkauan sinyal dan kemampuan menembus dinding lebih lemah dibanding 2.4 GHz.

#### **Karakteristik Komunikasi Satelit Geostasioner (GEO)**
- **Ketinggian Orbit:** Satelit GEO ditempatkan pada ketinggian tepat **$35{,}786\text{ km}$** di atas garis khatulistiwa bumi.
- **Sinkronisasi Rotasi:** Pada ketinggian ini, periode revolusi satelit persis 24 jam, cocok dengan periode rotasi bumi, sehingga satelit tampak diam melayang di titik langit yang sama dilihat dari stasiun bumi.
- **Latensi Propagasi Tinggi:** Jarak bolak-balik bumi-satelit-bumi ($2 \times 36{,}000\text{ km} = 72{,}000\text{ km}$) menghasilkan penundaan waktu rambat cahaya (*propagation delay*) yang signifikan:
  $$t_{\text{prop}} \approx \frac{72{,}000\text{ km}}{300{,}000\text{ km/s}} \approx 0.24 - 0.27\text{ detik} = 240 - 270\text{ ms}$$
  Penundaan pulang-pergi (*Round-Trip Time* - RTT) komunikasi satelit mencapai lebih dari setengah detik ($> 500\text{ ms}$), menimbulkan jeda kentara pada percakapan suara interaktif dan performa protokol TCP internet.

## **4. Deteksi dan Koreksi Kesalahan (Error Detection and Correction)**

### **4.1 Model Sistem Pengendalian Kesalahan: ARQ vs FEC**

Meskipun laju transmisi telah dirancang berada di bawah kapasitas teoretis Shannon ($R < C$), lonjakan derau termal acak, derau impuls sesaat, dan interferensi elektromagnetik tetap dapat membalikkan bit logika ($0 \to 1$ atau $1 \to 0$). Oleh karena itu, arsitektur komunikasi digital modern mutlak memerlukan mekanisme **Pengendalian Kesalahan (*Error Control*)**:

![[kdjk-ch3-error-control-generic-encoder-channel-model-38.png]]

> [!abstract] Dekonstruksi Model Sistem Pengendalian Kesalahan
> Model blok di atas menggambarkan aliran umum transmisi dengan proteksi galat:
> 1. **Penyandi (*Channel Encoder*):** Mengambil blok data informasi sepanjang $k$ bit, lalu menambahkan sejumlah $n - k$ bit redundan khusus yang dihitung secara matematis. Hasilnya adalah **kata sandi (*codeword*)** dengan panjang total $n$ bit.
> 2. **Kanal Transmisi (*Noisy Channel*):** Menambahkan vektor kesalahan acak $\mathbf{e}$ ke dalam aliran data.
> 3. **Pengurai Sandi (*Decoder*):** Memeriksa hubungan matematis pada bit yang diterima. Terdapat dua paradigma respons:
>    - **Pendeteksian Kesalahan (*Error Detection*):** Decoder hanya mendeteksi apakah terjadi kerusakan bit atau tidak. Jika ditemukan kesalahan, protokol lapisan atas memicu permintaan pengiriman ulang melalui skema **ARQ (*Automatic Repeat reQuest*)**. Pendekatan ini sangat efisien untuk tautan data dua arah dengan probabilitas galat rendah (seperti protokol TCP internet atau link data HDLC).
>    - **Koreksi Kesalahan Maju (*Forward Error Correction* - FEC):** Decoder tidak hanya mendeteksi keberadaan galat, tetapi juga mampu menentukan posisi bit yang rusak dan membalikkan nilainya secara otomatis tanpa meminta transmisi ulang. Pendekatan ini mutlak digunakan pada tautan satu arah (*simplex/broadcast* seperti TV digital DVB), tautan berskala waktu tunda propagasi sangat masif (seperti transmisi radio satelit penjelajah antariksa), atau aplikasi interaktif *real-time* yang tidak menoleransi latensi retransmisi.

Mekanisme verifikasi bit pemeriksa (*check bits*) diuraikan dalam diagram alir berikut:

![[kdjk-ch3-checkbits-error-detection-flow-diagram-39.png]]

> [!abstract] Dekonstruksi Diagram Alir Pemeriksaan Bit Redundan
> 1. Pada pengirim, fungsi matematis menghitung $n - k$ bit pemeriksa (*check bits*) dari $k$ bit informasi asli.
> 2. Kedua bagian tersebut disatukan dan dikirimkan menembus saluran fisik.
> 3. Pada penerima, algoritma yang sama menghitung ulang bit pemeriksa secara independen dari bit informasi yang diterima.
> 4. Hasil perhitungan ulang dibandingkan dengan bit pemeriksa yang diterima:
>    - Jika **cocok identik**, blok informasi diasumsikan valid dan diterima (*accepted*).
>    - Jika **berbeda**, alarm galat dipicu dan frame dibuang (*rejected*).

---

### **4.2 Konsep Ruang Kata Sandi (Codeword Space) dan Titik Buta Kanal**

Mengapa kode pendeteksi galat tidak mampu menjamin keberhasilan deteksi sebesar $100\%$ mutlak? Konsep ruang vektor biner memberikan penjelasan geometrisnya:

![[kdjk-ch3-codeword-space-distance-separation-spheres-40.png]]

> [!abstract] Dekonstruksi Geometri Ruang Vektor: Codeword Space dan Blindspots
> 1. **Ruang Vektor Total ($2^n$):** Dengan panjang blok $n$ bit, terdapat $2^n$ kemungkinan urutan biner yang dapat muncul di ujung penerima.
> 2. **Himpunan Codeword Valid ($2^k$):** Karena informasi asli hanya terdiri dari $k$ bit, maka hanya ada tepat $2^k$ kombinasi biner yang merupakan kata sandi sah (*valid codewords*).
> 3. **Fraksi Kerapatan Sandi:** Rasio codeword valid terhadap seluruh kemungkinan biner adalah:
>    $$\frac{2^k}{2^n} = \frac{1}{2^{n-k}} = 2^{-(n-k)}$$
>    Semakin banyak bit pemeriksa $n-k$ yang ditambahkan, semakin langka dan terpencil sebaran codeword valid di dalam ruang biner $2^n$.
> 4. **Titik Buta Kanal (*Undetected Error / Blindspot*):**
>    - Jika derau kanal mengubah sebuah codeword valid $\mathbf{c}_1$ menjadi urutan biner yang berada di luar himpunan sandi sah (area putih), decoder akan dengan mudah mendeteksi galat.
>    - Namun, jika derau saluran kebetulan membalikkan kombinasi bit sedemikian rupa sehingga $\mathbf{c}_1$ bertransformasi tepat menjadi **codeword valid lain $\mathbf{c}_2$**, penerima akan tertipu dan menerima data yang korup tersebut tanpa menyadari terjadinya galat!

---

### **4.3 Pemeriksaan Paritas Satu Dimensi (Single Parity Check)**

Skema deteksi galat paling sederhana adalah **Pemeriksaan Paritas Tunggal (*Single Parity Check*)**. Sebuah bit tambahan $b_{k+1}$ disematkan di akhir blok $k$ bit data:
- **Even Parity (Paritas Genap):** Nilai $b_{k+1}$ dipilih sedemikian rupa sehingga jumlah total angka '1' di dalam kata sandi $n = k + 1$ bit bernilai genap:
  $$b_{k+1} = \sum_{i=1}^k b_i \pmod 2 = b_1 \oplus b_2 \oplus \dots \oplus b_k$$
- **Odd Parity (Paritas Ganjil):** Nilai $b_{k+1}$ dipilih agar jumlah total angka '1' bernilai ganjil.

#### **Kemampuan dan Batasan Deteksi**
- Mampu mendeteksi **seluruh jumlah kesalahan bit ganjil** ($1, 3, 5, \dots$ bit galat).
- **Titik Buta Fatal:** Gagal total mendeteksi kesalahan yang berjumlah genap ($2, 4, 6, \dots$ bit galat), karena pembalikan dua bit tidak akan mengubah paritas genap/ganjil dari jumlah total bit!
- Jika setiap bit memiliki probabilitas kesalahan acak independen $p$, maka probabilitas terjadinya kesalahan yang tidak terdeteksi (*undetected error probability*) dirumuskan sebagai:
  $$P_{\text{undetected}} = \sum_{j=2, 4, 6, \dots}^n \binom{n}{j} p^j (1-p)^{n-j} \approx \binom{n}{2} p^2 (1-p)^{n-2} \approx \frac{n(n-1)}{2} p^2$$
  Untuk $p \ll 1$, suku dominan adalah kemungkinan terjadinya tepat 2 bit galat.

---

### **4.4 Matriks Paritas Dua Dimensi (Two-Dimensional Parity Check)**

Untuk meningkatkan daya deteksi terhadap ledakan kesalahan, blok data disusun ke dalam matriks dua dimensi berukuran $m$ baris dan $k$ kolom:

![[kdjk-ch3-two-dimensional-parity-check-matrix-41.png]]

> [!abstract] Dekonstruksi Struktur Matriks Paritas 2D
> Pada matriks di atas:
> 1. Setiap baris dihitung bit paritas horizontalnya dan diletakkan pada kolom paling kanan (*Row Parity Bits*).
> 2. Setiap kolom dihitung bit paritas vertikalnya dan diletakkan pada baris paling bawah (*Column Parity Bits / Longitudinal Redundancy Check*).
> 3. Bit paritas sudut kanan bawah adalah paritas dari seluruh bit paritas baris (sekaligus paritas dari seluruh bit paritas kolom).

Kinerja dan pola deteksi paritas dua dimensi ditunjukkan pada diagram berikut:

![[kdjk-ch3-2d-parity-error-detecting-capability-patterns-42.png]]

> [!abstract] Dekonstruksi Pola Kesalahan 2D Parity
> 1. **Kesalahan 1 Bit:** Menyebabkan kegagalan paritas tepat pada 1 baris dan 1 kolom yang bersilangan. Titik koordinat perpotongan tersebut secara presisi menunjuk posisi bit yang rusak, sehingga **kesalahan 1 bit dapat dideteksi sekaligus dikoreksi secara otomatis**!
> 2. **Kesalahan 2 dan 3 Bit:** Dijamin selalu terdeteksi karena mustahil membalikkan paritas baris dan kolom secara bersamaan tanpa menyisakan minimal satu indikator paritas yang gagal.
> 3. **Pola Kegagalan (Titik Buta 4-Bit Persegi Panjang):**
>    Jika terjadi tepat 4 kesalahan bit yang membentuk empat sudut persegi panjang (*rectangular 4-error pattern*), maka setiap baris yang terdampak mengalami tepat 2 galat, dan setiap kolom yang terdampak juga mengalami tepat 2 galat. Paritas genap pada seluruh baris dan kolom tetap terpenuhi, sehingga kesalahan 4 bit ini **lolos tanpa terdeteksi sama sekali**!

---

### **4.5 Internet Checksum (RFC 1071 dan Aritmatika 1's Complement)**

Protokol lapisan jaringan dan transport internet (IPv4, ICMP, UDP, TCP) menggunakan algoritma **Internet Checksum** yang didefinisikan dalam RFC 1071. Algoritma ini dirancang khusus agar dapat dieksekusi dengan kecepatan sangat tinggi menggunakan instruksi perangkat lunak unit pemroses pusat (CPU) komputer standar.

#### **Prinsip Operasi Aritmatika Komplemen Satu (*1's Complement Sum*)**
1. Data biner dipotong-potong menjadi blok kata berukuran 16 bit ($b_0, b_1, b_2, \dots, b_{N-1}$).
2. Seluruh kata 16 bit dijumlahkan menggunakan aritmatika komplemen satu modulo $2^{16} - 1$.
3. **Penjumlahan Bawaan Melingkar (*End-Around Carry*):** Setiap kali penjumlahan menghasilkan bit limpahan (*carry bit*) ke posisi bit ke-17, bit limpahan tersebut dibuang dari posisi atas dan ditambahkan kembali ke bit paling tidak signifikan (LSB).
4. **Pembentukan Checksum:** Nilai checksum adalah negasi komplemen satu (inversi seluruh bit $0 \leftrightarrow 1$) dari hasil penjumlahan total:
   $$\text{Checksum} = \sim \left( \sum_{i=0}^{N-1} b_i \pmod{2^{16} - 1} \right)$$
5. **Verifikasi Penerima:** Penerima menjumlahkan seluruh kata data ditambah kata checksum yang diterima. Jika tidak ada kesalahan, hasil penjumlahan komplemen satu di penerima **harus bernilai tepat seluruhnya bit '1' ($0\text{xFFFF}$ / $-0$)**, yang membuktikan integritas paket!

> [!example] Contoh Numerik Sederhana Internet Checksum (Kata 4-bit)
> Misalkan sistem menggunakan kata 4-bit (aritmatika modulo $2^4 - 1 = 15$):
> - Kata data 1: $b_0 = 1100_2 = 12_{10}$
> - Kata data 2: $b_1 = 1010_2 = 10_{10}$
> 
> **Kalkulasi Pemancar:**
> 1. Penjumlahan biasa: $12 + 10 = 22$.
> 2. Reduksi modulo 15: $22 \pmod{15} = 7 = 0111_2$.
> 3. Nilai Checksum: $b_2 = -7 \pmod{15} = 15 - 7 = 8 = 1000_2$ (atau inversi bit dari $0111_2$ adalah $1000_2$).
> 4. Data yang dipancarkan: $b_0, b_1, b_2 = (1100, 1010, 1000)$.
> 
> **Verifikasi Penerima:**
> Penerima menjumlahkan: $b_0 + b_1 + b_2 = 12 + 10 + 8 = 30 \pmod{15} \equiv 0 \pmod{15}$.
> Dalam representasi komplemen satu biner, $0 \equiv 1111_2$ (seluruh bit 1 $\implies$ paket dinyatakan valid!).

---

### **4.6 Kode Polinomial dan Cyclic Redundancy Check (CRC)**

Standar pendeteksian kesalahan terkuat yang digunakan pada hampir seluruh protokol transmisi fisik dan tautan data modern (Ethernet, Wi-Fi, HDLC, token ring, penyimpanan hard disk/SSD, dan kompresi ZIP) adalah **Kode Polinomial (*Polynomial Codes*)**, atau lebih dikenal sebagai **Cyclic Redundancy Check (CRC)**.

#### **Aljabar Polinomial Biner dan Modulo-2 Arithmetic**
Sebuah deretan bit biner berurutan $(a_{k-1}, a_{k-2}, \dots, a_1, a_0)$ dipetakan secara matematis ke dalam bentuk polinomial dengan variabel semu $x$:
$$A(x) = a_{k-1} x^{k-1} + a_{k-2} x^{k-2} + \dots + a_1 x + a_0$$
Contoh: Deretan bit `1 1 0 0 1` setara dengan polinomial $x^4 + x^3 + 1$.

Operasi aljabar CRC dilakukan dalam bidang Galois $\text{GF}(2)$ atau **aritmatika modulo-2**:
- Penjumlahan dan pengurangan identik dan ekuivalen secara mutlak dengan operasi gerbang logika **XOR (Exclusive-OR)**:
  $$1 \oplus 1 = 0, \quad 0 \oplus 0 = 0, \quad 1 \oplus 0 = 1, \quad 0 \oplus 1 = 1$$
- Tidak ada operasi simpanan (*no carry*) saat penjumlahan, dan tidak ada operasi pinjaman (*no borrow*) saat pengurangan:
  $$A(x) + B(x) = A(x) - B(x) = A(x) \oplus B(x)$$

#### **Mekanisme Algoritma Pembagian CRC**
Proses kalkulasi CRC dianalogikan dengan pembagian bilangan biasa:

![[kdjk-ch3-binary-polynomial-division-analogy-43.png]]

> [!abstract] Dekonstruksi Analogi Pembagian Biner CRC
> 1. Tentukan sebuah **polinomial generator $g(x)$** berderajat $n - k$ yang disepakati bersama antara pemancar dan penerima, dengan koefisien bit tertinggi dan terendah bernilai 1.
> 2. Geser bit informasi asli $i(x)$ ke kiri sebanyak $n - k$ posisi dengan mengalikannya terhadap $x^{n-k}$ (menyisipkan $n - k$ buah angka nol di ekor data):
>    $$x^{n-k} i(x)$$
> 3. Bagi polinomial $x^{n-k} i(x)$ dengan polinomial generator $g(x)$ menggunakan pembagian panjang modulo-2:
>    $$\frac{x^{n-k} i(x)}{g(x)} = q(x) + \frac{r(x)}{g(x)}$$
>    Di mana $q(x)$ adalah hasil bagi (*quotient*) dan $r(x)$ adalah sisa pembagian (*remainder*) yang memiliki derajat maksimal $(n - k - 1)$.
> 4. Kalikan kedua ruas dengan $g(x)$:
>    $$x^{n-k} i(x) = q(x) g(x) \oplus r(x)$$
> 5. Tambahkan sisa bagi $r(x)$ ke kedua ruas (ingat $r(x) \oplus r(x) = 0$):
>    $$b(x) = x^{n-k} i(x) \oplus r(x) = q(x) g(x)$$
> 6. Polinomial $b(x)$ inilah yang menjadi kata sandi (*transmitted codeword*) sepanjang $n$ bit yang dikirimkan ke saluran fisik. Karena $b(x) = q(x) g(x)$, maka **kata sandi $b(x)$ dijamin habis dibagi oleh generator $g(x)$ tanpa sisa**!

Perhitungan manual pembagian modulo-2 disajikan secara rinci pada contoh berikut:

![[kdjk-ch3-crc-polynomial-division-manual-calculation-44.png]]

> [!example] Dekonstruksi Perhitungan Manual Pembagian Modulo-2
> Misalkan:
> - Data informasi 4-bit: $i = (1, 1, 0, 0) \implies i(x) = x^3 + x^2$ ($k = 4$).
> - Polinomial generator: $g(x) = x^3 + x + 1 \implies g = (1, 0, 1, 1)$, berderajat $n - k = 3$.
> - Sisipkan 3 buah nol: $x^3 i(x) \implies (1, 1, 0, 0, 0, 0, 0)$.
> 
> **Langkah Pembagian Panjang Modulo-2 (XOR):**
> ```text
>               1 1 1 0   = q (hasil bagi)
>          --------------
> 1 0 1 1 ) 1 1 0 0 0 0 0
>           1 0 1 1
>           ------- (XOR)
>             1 1 1 0
>             1 0 1 1
>             ------- (XOR)
>               1 0 1 0
>               1 0 1 1
>               ------- (XOR)
>                 0 0 1 0  = r (sisa bagi 3-bit: 0 1 0)
> ```
> 
> Sisa bagi adalah $r(x) = x \implies r = (0, 1, 0)$.
> Gabungkan data informasi dengan sisa bagi:
> $$b = (1, 1, 0, 0, 0, 1, 0) \implies b(x) = x^6 + x^5 + x$$
> 
> **Verifikasi di Sisi Penerima:**
> Ketika penerima membagi kata sandi yang diterima $b = (1, 1, 0, 0, 0, 1, 0)$ dengan pembagi $g = (1, 0, 1, 1)$, sisa bagi tepat bernilai $\mathbf{000}$. Integritas paket terverifikasi sempurna!

---

### **4.7 Implementasi Perangkat Keras CRC dengan Rangkaian Register Geser (LFSR)**

Keunggulan terbesar CRC dibanding metode lain adalah efisiensi perangkat kerasnya: pembagian polinomial biner dapat dieksekusi secara instan dan kontinu pada laju transmisi puluhan gigabit per detik menggunakan sirkuit **Linear Feedback Shift Register (LFSR)**:

![[kdjk-ch3-crc-shift-register-division-circuit-45.png]]

> [!abstract] Dekonstruksi Rangkaian Register Geser Pembagi CRC
> Rangkaian perangkat keras di atas terdiri dari:
> 1. Sebanyak $n - k$ buah register flip-flop satu-bit ($r_0, r_1, \dots, r_{n-k-1}$).
> 2. Gerbang logika XOR disisipkan di antara register tepat pada posisi indeks di mana koefisien polinomial generator bernilai $g_i = 1$.
> 3. Aliran bit masukan diumpankan secara serial sinkron dengan denyut jam (*clock*).
> 4. Jalur umpan balik (*feedback path*) secara otomatis mengurangkan (XOR) nilai generator setiap kali bit '1' bergeser keluar dari register paling kanan.
> 5. Setelah seluruh bit data dimasukkan, nilai yang tertinggal di dalam register adalah sisa bagi $r(x)$ yang langsung siap disematkan ke saluran transmisi!

---

### **4.8 Desain Polinomial Generator Standar Industri**

Kekuatan pendeteksian CRC sepenuhnya bergantung pada pemilihan struktur matematis polinomial generator $g(x)$. Berdasarkan teori kode aljabar, perancangan $g(x)$ yang baik memenuhi kriteria berikut:
1. **Pendeteksian Kesalahan Tunggal (*Single Bit Error*):**
   Pola kesalahan tunggal adalah $e(x) = x^i$. Agar $e(x)$ tidak habis dibagi $g(x)$, $g(x)$ harus memiliki minimal **dua suku tak nol** (selalu terpenuhi jika memiliki suku $x^{n-k}$ dan $1$).
2. **Pendeteksian Kesalahan Ganda (*Double Bit Errors*):**
   Pola kesalahan ganda berjarak $d$ adalah $e(x) = x^i (x^d + 1)$. Dipilih $g(x)$ yang faktornya tidak membagi $x^k + 1$ untuk nilai $k$ hingga panjang frame maksimum yang diinginkan.
3. **Pendeteksian Seluruh Jumlah Kesalahan Ganjil:**
   Jika $g(x)$ memiliki faktor $(x + 1)$, maka $g(x)$ **dijamin 100% mampu mendeteksi seluruh pola kesalahan yang melibatkan jumlah bit ganjil** ($1, 3, 5, 7, \dots$ bit rusak).
4. **Pendeteksian Kesalahan Ledakan (*Burst Errors*):**
   Sebuah ledakan kesalahan berdurasi $B$ bit memiliki bentuk $e(x) = x^i B(x)$, di mana derajat $B(x)$ adalah $B - 1$:
   - Seluruh ledakan kesalahan dengan panjang **$B \le n - k$ bit dijamin 100% terdeteksi**.
   - Untuk ledakan kesalahan dengan panjang $B = n - k + 1$, probabilitas galat tak terdeteksi hanya $\frac{1}{2^{n-k-1}}$ (misal untuk CRC-32 hanya $2^{-31} \approx 4.6 \times 10^{-10}$).
   - Untuk ledakan dengan panjang $B > n - k + 1$, probabilitas tak terdeteksi hanya $\frac{1}{2^{n-k}}$ (untuk CRC-32 hanya $2^{-32} \approx 2.3 \times 10^{-10}$).

#### **Tabel Polinomial Generator Standar Industri**

| Nama Polinomial | Derajat ($n-k$) | Persamaan Polinomial Generator $g(x)$ | Standar Penggunaan |
| :--- | :--- | :--- | :--- |
| **CRC-8** | $8$ | $x^8 + x^2 + x + 1$ | Header ATM, sensor otomotif SMBus |
| **CRC-16 (IBM)** | $16$ | $x^{16} + x^{15} + x^2 + 1$ | Protokol BISYNC, Modbus industri |
| **CRC-CCITT** | $16$ | $x^{16} + x^{12} + x^5 + 1$ | Protokol HDLC, X.25, Bluetooth |
| **CRC-32 (IEEE 802)** | $32$ | $x^{32} + x^{26} + x^{23} + x^{22} + x^{16} + x^{12} + x^{11} + x^{10} + x^8 + x^7 + x^5 + x^4 + x^2 + x + 1$ | **Ethernet 802.3, Wi-Fi 802.11, kompresi ZIP/GZIP, format citra PNG** |

---

### **4.9 Kode Hamming Pengoreksi Kesalahan Tunggal (Single Error Correction - SEC)**

Pada tahun 1950, Richard Hamming memelopori kelas kode linear sistematis pertama yang mampu melakukan koreksi kesalahan secara mandiri: **Kode Hamming**.

#### **Parameter Dasar Kode Hamming $(n, k)$**
Untuk sembarang bilangan bulat $m \ge 3$ (di mana $m$ adalah jumlah bit pemeriksa redundan):
- Panjang kata sandi total:
  $$n = 2^m - 1$$
- Jumlah bit informasi data:
  $$k = n - m = 2^m - 1 - m$$
- Efisiensi / laju sandi (*code rate*):
  $$R_c = \frac{k}{n} = \frac{2^m - 1 - m}{2^m - 1}$$

Kasus paling terkenal adalah **Kode Hamming $(7, 4)$**, di mana $m = 3$ bit paritas melindungi $k = 4$ bit informasi untuk menghasilkan kata sandi sepanjang $n = 7$ bit.

---

### **4.10 Matriks Paritas H, Vektor Sindrom, dan Penguraian Kesalahan**

Struktur matematis kode linear didefinisikan menggunakan **Matriks Pemeriksa Paritas (*Parity-Check Matrix* $H$)** berukuran $m \times n$:

![[kdjk-ch3-hamming-parity-check-matrix-equations-46.png]]

> [!abstract] Dekonstruksi Matriks Paritas Hamming (7, 4)
> Matriks $H$ berukuran $3 \times 7$ di atas memiliki konstruksi unik:
> 1. Setiap kolom matriks $H$ memuat representasi biner tak nol dari indeks bilangan 1 sampai 7:
>    $$\text{Kolom } 1 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}_2 = 1, \quad \text{Kolom } 2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix}_2 = 2, \dots, \text{Kolom } 7 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix}_2 = 7$$
> 2. Sebuah kata sandi yang sah $\mathbf{b} = [b_1, b_2, \dots, b_7]$ harus memenuhi syarat ortogonalitas aljabar terhadap matriks $H$:
>    $$H \mathbf{b}^T = \mathbf{0} \pmod 2$$
>    Persamaan matriks ini memunculkan tiga persamaan paritas simultan yang mengikat bit-bit kata sandi.

Ketika kata sandi $\mathbf{b}$ dikirimkan menembus saluran berderau, penerima menerima vektor $\mathbf{r} = \mathbf{b} \oplus \mathbf{e}$, di mana $\mathbf{e} = [e_1, e_2, \dots, e_7]$ adalah vektor kesalahan kanal. Penerima kemudian menghitung **Vektor Sindrom (*Syndrome Vector* $\mathbf{s}$)**:

![[kdjk-ch3-hamming-error-detection-syndrome-vectors-47.png]]

> [!abstract] Dekonstruksi Penguraian Sindrom: Pelokalan dan Koreksi Otomatis
> Berdasarkan hukum distributif perkalian matriks modulo-2:
> $$\mathbf{s} = H \mathbf{r}^T = H (\mathbf{b} \oplus \mathbf{e})^T = H \mathbf{b}^T \oplus H \mathbf{e}^T = \mathbf{0} \oplus H \mathbf{e}^T = H \mathbf{e}^T$$
> 1. **Kondisi Tanpa Galat:** Jika tidak ada kesalahan ($\mathbf{e} = \mathbf{0}$), maka $\mathbf{s} = \mathbf{0}$. Penerima menerima kata sandi sebagai valid.
> 2. **Kondisi Galat Tunggal pada Bit ke-$i$:**
>    Jika terjadi tepat satu bit galat pada posisi ke-$i$, maka vektor galat $\mathbf{e}$ bernilai $1$ hanya pada elemen ke-$i$ dan bernilai $0$ pada elemen lainnya.
>    Akibatnya, perkalian $H \mathbf{e}^T$ akan **mengekstrak secara persis kolom ke-$i$ dari matriks $H$**:
>    $$\mathbf{s} = \text{Kolom ke-}i \text{ dari matriks } H$$
> 3. **Koreksi Seketika:** Karena setiap kolom matriks $H$ disusun sesuai nilai biner dari indeks kolomnya ($1, 2, \dots, 7$), maka nilai desimal dari vektor sindrom $\mathbf{s}$ **langsung menunjuk ke nomor indeks bit yang rusak**!
> 4. Penerima cukup membalikkan bit pada posisi tersebut ($b_i \leftarrow b_i \oplus 1$) untuk memulihkan pesan asli secara $100\%$ tanpa cacat!

---

### **4.11 Jarak Minimum Hamming dan Evaluasi Kinerja Probabilitas**

Kemampuan pendeteksian dan pengoreksian suatu kode linear ditentukan secara mutlak oleh parameter **Jarak Hamming Minimum ($d_{\min}$)**, yaitu selisih jumlah posisi bit yang berbeda antara dua kata sandi valid mana pun:

![[kdjk-ch3-hamming-code-minimum-distance-spheres-48.png]]

> [!abstract] Dekonstruksi Geometris: Bola Keputusan Hamming
> Konsep ruang bola keputusan di atas mengilustrasikan dua teorema fundamental kode aljabar:
> 1. **Kapasitas Deteksi Kesalahan ($t_d$):**
>    Sebuah kode mampu mendeteksi hingga $t_d$ kesalahan acak jika dan hanya jika:
>    $$d_{\min} \ge t_d + 1$$
> 2. **Kapasitas Koreksi Kesalahan ($t_c$):**
>    Sebuah kode mampu mengoreksi secara mandiri hingga $t_c$ kesalahan acak jika dan hanya jika bola-bola keputusan beradius $t_c$ di sekitar setiap kata sandi tidak saling bertumpang tindih:
>    $$d_{\min} \ge 2 t_c + 1 \implies t_c = \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor$$
> 3. Untuk Kode Hamming $(7, 4)$, jarak minimumnya adalah $d_{\min} = 3$:
>    - Kapasitas deteksi: $t_d = 3 - 1 = 2\text{ bit galat}$.
>    - Kapasitas koreksi: $t_c = \lfloor (3 - 1)/2 \rfloor = 1\text{ bit galat}$.

Pohon probabilitas kinerja Kode Hamming $(7, 4)$ di bawah kanal simetris biner (*Binary Symmetric Channel* - BSC) dengan probabilitas kesalahan per-bit $p$ disajikan pada diagram berikut:

![[kdjk-ch3-hamming-code-performance-probability-tree-49.png]]

> [!abstract] Dekonstruksi Pohon Probabilitas Kinerja Kode Hamming
> Dari pohon peluang di atas:
> 1. **Peluang Nol Galat:** Sinyal tiba tanpa kesalahan sama sekali dengan probabilitas:
>    $$P_0 = (1 - p)^n = (1 - p)^7$$
> 2. **Peluang Galat Tunggal (Terkoreksi Sempurna):** Terjadi tepat satu bit kesalahan, yang berhasil dikoreksi sepenuhnya oleh decoder dengan probabilitas:
>    $$P_1 = \binom{n}{1} p (1 - p)^{n-1} = 7 p (1 - p)^6$$
> 3. **Peluang Keberhasilan Dekode Total:**
>    $$P_{\text{correct}} = P_0 + P_1 = (1 - p)^7 + 7 p (1 - p)^6$$
> 4. **Peluang Kegagalan Dekode ($> 1$ Galat):**
>    Jika terjadi 2 kesalahan atau lebih, decoder Hamming akan salah mengoreksi (*miscorrection*), dengan probabilitas:
>    $$P_{\text{error}} = 1 - P_0 - P_1 = 1 - (1 - p)^7 - 7 p (1 - p)^6 \approx \binom{7}{2} p^2 = 21 p^2$$
>    Jika probabilitas kesalahan bit kanal $p = 10^{-4}$, maka tanpa pengkodean probabilitas salah adalah $7 \times 10^{-4}$, sedangkan dengan Kode Hamming probabilitas kegagalan anjlok menjadi $21 \times (10^{-4})^2 = 2.1 \times 10^{-7}$ (meningkatkan keandalan transmisi lebih dari $3000$ kali lipat!).

---

## **5. Transmisi Antarmuka Serial dan Sinkronisasi Jam (Serial Interface & Synchronization)**

### **5.1 Standarisasi Antarmuka Serial RS-232 (DTE vs DCE dan Jalur Sinyal)**

Dalam implementasi fisik komunikasi serial antarmuka komputer, salah satu standar fisik tertua dan paling berpengaruh yang distandarisasi oleh EIA/TIA adalah **RS-232 (*Recommended Standard 232*)**:

![[kdjk-ch3-rs232-connector-pinout-dte-dce-50.png]]

> [!abstract] Dekonstruksi Antarmuka Fisik RS-232: DTE vs DCE dan Pinout Konektor
> Diagram di atas merinci arsitektur sambungan fisik RS-232:
> 1. **Klasifikasi Perangkat:**
>    - **DTE (*Data Terminal Equipment*):** Perangkat pemroses data ujung seperti komputer terminal, workstation, atau mikrokontroler (konektor tipe jantan / *male*).
>    - **DCE (*Data Circuit-Terminating Equipment*):** Perangkat komunikasi yang menghubungkan DTE ke saluran transmisi, seperti modem analog atau unit antarmuka jaringan (konektor tipe betina / *female*).
> 2. **Jalur Sinyal Kritis (Konektor DB-25 dan DB-9):**
>    - **Jalur Data:**
>      - Pin 2 (TXD - *Transmit Data*): Jalur pengiriman data serial dari DTE ke DCE.
>      - Pin 3 (RXD - *Receive Data*): Jalur penerimaan data serial dari DCE ke DTE.
>      - Pin 7 (SG - *Signal Ground*): Referensi tegangan bersama ($0\text{ V}$).
>    - **Jalur Handshaking Kendali Perangkat Keras (*Hardware Handshaking*):**
>      - Pin 4 (RTS - *Request to Send*): DTE memberi sinyal siap mengirim data ke DCE.
>      - Pin 5 (CTS - *Clear to Send*): DCE merespons bahwa ia siap menampung data dari DTE.
>      - Pin 20 (DTR - *Data Terminal Ready*): DTE aktif dan online.
>      - Pin 6 (DSR - *Data Set Ready*): DCE aktif dan siap berkomunikasi.
>      - Pin 8 (CD - *Carrier Detect*): Modem mendeteksi adanya sinyal pembawa dari link telepon lawan.
>      - Pin 22 (RI - *Ring Indicator*): Modem mendeteksi adanya nada dering panggilan masuk.
> 3. **Spesifikasi Karakteristik Listrik RS-232:**
>    - **Logika Biner '0' (*Space*):** Direpresentasikan oleh tegangan positif antara **$+3\text{ V}$ hingga $+15\text{ V}$**.
>    - **Logika Biner '1' (*Mark*):** Direpresentasikan oleh tegangan negatif antara **$-3\text{ V}$ hingga $-15\text{ V}$**.
>    - Wilayah antara $-3\text{ V}$ hingga $+3\text{ V}$ adalah zona transisi tak terdefinisi (*dead zone*).
>    - Kecepatan data tipikal berkisar antara $9600\text{ bps}$ hingga $115.2\text{ kbps}$, dengan panjang bentangan kabel maksimal yang direkomendasikan sekitar $15\text{ meter}$.

---

### **5.2 Masalah Sinkronisasi Jam dan Akumulasi Pergeseran Waktu (Clock Drift)**

Pada sisi penerima transmisi digital serial, detektor harus mencuplik (*sample*) tegangan jalur tepat di tengah-tengah setiap interval pulsa bit untuk meminimalisir risiko galat. Namun, osilator jam kristal (*quartz clock oscillator*) pada pemancar dan penerima tidak pernah beroperasi pada frekuensi yang $100\%$ identik persis:

![[kdjk-ch3-clock-synchronization-drift-timing-errors-51.png]]

> [!abstract] Dekonstruksi Masalah Clock Drift: Akumulasi Pergeseran Waktu
> Grafik waktu di atas membeberkan fenomena pergeseran jam (*clock drift*):
> 1. Jika jam penerima sedikit lebih cepat atau lebih lambat dari jam pemancar dengan selisih $\Delta T$, maka pada setiap bit berturutan, instan pencuplikan akan bergeser menjauhi pusat pulsa sebesar:
>    $$\text{Pergeseran Total} = k \times \Delta T$$
> 2. Pada bit pertama, pergeseran waktu mungkin sangat kecil dan tidak berpengaruh.
> 3. Namun, setelah melewati puluhan atau ratusan bit berurutan, pergeseran waktu terakumulasi sedemikian besar sehingga instan pencuplikan bergeser melewati batas interval bit, mencuplik bit tetangga, atau bahkan melewatkan satu bit sepenuhnya (*sample timing error*)!

---

### **5.3 Transmisi Asinkron: Pembingkaian Karakter dan Start/Stop Bits**

Untuk mencegah terjadinya kegagalan akibat pergeseran jam tanpa memerlukan mekanisme sinkronisasi frekuensi yang rumit dan mahal, digunakan metode **Transmisi Asinkron (*Asynchronous Transmission*)**:

![[kdjk-ch3-asynchronous-transmission-framing-sampling-52.png]]

> [!abstract] Dekonstruksi Pembingkaian Asinkron: Struktur Bingkai Karakter UART
> Diagram di atas mengilustrasikan mekanisme sinkronisasi per karakter:
> 1. **Kondisi Diam (*Idle State*):** Ketika tidak ada data yang dikirimkan, jalur saluran dibiarkan terus-menerus berada pada kondisi Mark (logika 1 / tegangan negatif).
> 2. **Bit Awal (*Start Bit*):** Setiap blok karakter (biasanya 7 atau 8 bit data ASCII) selalu diawali oleh tepat **1 Start Bit** berlogika 0 (tegangan positif). Transisi tegangan dari 1 ke 0 ini berfungsi sebagai pemicu alarm bagi jam lokal penerima untuk mulai berdetak dan menyinkronkan fase pencuplikan.
> 3. **Pencuplikan Karakter:** Penerima menunggu selama $1.5 T$ untuk mencuplik bit data pertama tepat di pusat pulsa, lalu mencuplik setiap interval $T$ berikutnya untuk bit-bit data selanjutnya dan bit paritas opsional.
> 4. **Bit Akhir (*Stop Bit*):** Karakter selalu ditutup dengan **1 atau 2 Stop Bit** berlogika 1 (tegangan negatif). Stop bit ini memastikan saluran kembali ke kondisi diam (1), sehingga Start Bit berikutnya (0) selalu menghasilkan transisi tegangan yang dapat dideteksi.
> 5. **Resinkronisasi Berkala:** Jam penerima direset (*resynchronized*) pada setiap awal karakter baru! Akumulasi pergeseran waktu hanya perlu bertahan selama durasi 10 bit, sehingga osilator jam murah dengan toleransi presisi rendah ($\pm 5\%$) sudah lebih dari cukup untuk beroperasi tanpa galat.
> 6. **Kelemahan Efisiensi:** Penambahan 1 start bit dan 1 stop bit pada setiap 8 bit data menghasilkan overhead sebesar $\frac{2}{10} = 20\%$ (efisiensi saluran hanya $80\%$).

---

### **5.4 Transmisi Sinkron dan Rangkaian Pemulihan Jam Phase-Locked Loop (PLL)**

Untuk mentransmisikan data berkecepatan tinggi melintasi tautan data modern (seperti Ethernet, serat optik SONET/SDH, dan antarmuka PCIe/USB), overhead $20\%$ pada transmisi asinkron tidak dapat ditoleransi. Sistem beralih ke **Transmisi Sinkron (*Synchronous Transmission*)**:

![[kdjk-ch3-synchronous-transmission-clock-recovery-pll-53.png]]

> [!abstract] Dekonstruksi Transmisi Sinkron: Pemulihan Jam Otomatis via PLL
> Karakteristik sistem transmisi sinkron:
> 1. **Blok Data Raksasa (*Frames*):** Data dikelompokkan ke dalam blok besar berisi ratusan hingga ribuan byte yang dikirimkan sebagai satu aliran bit kontinu tanpa diselingi start/stop bit individual.
> 2. **Penyandian Berisi Jam (*Self-Clocking Line Codes*):** Sinyal disandikan menggunakan kode yang kaya transisi tegangan (seperti Manchester, 8B10B, atau pengacak bit / *scrambler*) sehingga aliran data itu sendiri membawa denyut jam secara inheren.
> 3. **Rangkaian Phase-Locked Loop (PLL):**
>    Penerima menggunakan sirkuit elektronik umpan balik **Phase-Locked Loop (PLL)**. Komparator fase PLL terus-menerus membandingkan transisi tegangan sinyal yang masuk dengan osilator lokal penerima, lalu mengunci frekuensi dan fase jam penerima secara real-time.
> 4. **Efisiensi Mendekati 100%:** Karena tidak ada pemborosan bit start/stop pada setiap karakter, efisiensi pemanfaatan lebar pita transmisi meningkat mendekati $100\%$, memungkinkan aliran throughput data yang sangat masif!

---

## **6. Rangkuman Bab (Chapter Summary)**

### **6.1 Tujuan dan Ruang Lingkup Materi**
Modul perkuliahan **Pertemuan 4: Dasar-dasar Sistem Komunikasi Data Bagian 2** menyajikan aspek rekayasa terapan yang mengubah data biner digital menjadi aliran sinyal fisik yang andal, efisien, dan kebal gangguan di saluran transmisi:
1. Pemilihan dan perancangan skema penyandian saluran baseband (*line coding*) yang memenuhi kriteria ketiadaan arus searah (Zero DC) dan sinkronisasi jam mandiri (*self-clocking*).
2. Penerapan modulasi digital pita-lewat (ASK, FSK, PSK, QAM) dan penataan bidang konstelasi sinyal untuk memaksimalkan efisiensi spektral pada kanal berlebar pita terbatas.
3. Analisis karakteristik dan batasan fisik dari berbagai media transmisi terpandu (UTP Cat 5e/6, koaksial, serat optik MMF/SMF, DWDM multi-terabit) dan media tak terpandu (radio nirkabel ISM, satelit GEO).
4. Perancangan dan implementasi algoritma pendeteksian kesalahan (Paritas 1D/2D, Internet Checksum komplemen satu, pembagian polinomial CRC dengan sirkuit LFSR) serta koreksi kesalahan maju (Kode Hamming SEC berbasis sindrom).
5. Pemahaman standar antarmuka serial fisik RS-232, penanggulangan *clock drift*, pembingkaian asinkron UART, dan pemulihan denyut jam transmisi sinkron berbasis PLL.

---

### **6.2 Ringkasan Komprehensif per Sub Pokok Bahasan**

1. **Pengkodean Saluran/Kanal (Line Coding):** Pemetaan bit biner ke bentuk pulsa baseband harus menyeimbangkan kebutuhan ketiadaan komponen DC, kemudahan pemulihan jam, efisiensi lebar pita, dan deteksi galat. Skema Bipolar AMI menjamin nol komponen DC dan spektrum kompak, namun memerlukan protokol substitusi bit nol (B8ZS/HDB3) untuk mencegah hilangnya sinyal jam. Skema Manchester menyediakan transisi jam di tengah setiap bit dan bebas DC, tetapi membutuhkan bandwidth dua kali lipat ($100\%$ overhead). Kode blok $m\text{B}n\text{B}$ (4B5B, 8B10B) memberikan kompromi unggul dengan membatasi panjang run bit nol dengan overhead spektral hanya $25\%$.
2. **Modem & Modulasi Digital:** Diperlukan untuk mentransformasikan sinyal baseband ke frekuensi passband melalui manipulasi amplitudo ($A$), frekuensi ($f$), atau fasa ($\theta$) gelombang pembawa sinusoidal $s(t) = A(t)\cos(2\pi f_c t + \theta(t))$. Demodulasi koheren mengekstrak kembali sinyal baseband melalui perkalian dengan sinyal pembawa lokal yang sefase dan penyaringan perata lolos-rendah. Modulasi QAM memadukan dua pembawa kuadratur ortogonal ($I$ dan $Q$), memetakan bit ke diagram konstelasi dua dimensi (4-QAM, 16-QAM, hingga konstelasi melingkar) untuk melipatgandakan throughput data.
3. **Properti Berbagai Media Transmisi:** Media kabel mengalami redaman eksponensial sebanding jarak ($P \propto 10^{-\alpha d/10}$), sedangkan gelombang radio menyebar mengikuti hukum kuadrat terbalik ($P \propto 1/d^n$). Kabel twisted pair memanfaatkan pemilinan kawat untuk menolak derau bersama (*common-mode rejection*), digunakan pada LAN UTP dan ADSL. Kabel koaksial memiliki pelindung luar superior dan bandwidth hingga 1 GHz pada jaringan TV kabel HFC. Serat optik mentransmisikan foton cahaya melalui Refleksi Internal Total (TIR) pada antarmuka core-cladding ($n_1 > n_2$). Serat moda-tunggal (SMF) meniadakan dispersi modal dan beroperasi pada jendela redaman minimum mutlak $1550\text{ nm}$ ($0.2\text{ dB/km}$). Teknologi WDM/DWDM memadatkan hingga 160 kanal panjang gelombang dalam satu serat, menghantarkan kapasitas multi-terabit/detik. Komunikasi nirkabel memanfaatkan spektrum radio bebas lisensi ISM ($2.4\text{ GHz}$ & $5\text{ GHz}$) serta satelit orbit GEO ($35{,}786\text{ km}$, latensi propagasi $\sim 250\text{ ms}$).
4. **Deteksi dan Koreksi Kesalahan:** Pendekatan ARQ (deteksi dan retransmisi) cocok untuk saluran dua arah berlatensi rendah, sedangkan pendekatan FEC (koreksi mandiri) wajib untuk link broadcast atau latensi tinggi. Dari $2^n$ ruang vektor biner, hanya $2^k$ yang merupakan codeword valid ($2^{-(n-k)}$). Paritas 1D hanya mendeteksi galat berjumlah ganjil. Paritas 2D mampu mendeteksi 1-3 galat dan mengoreksi 1 bit galat silang (titik buta: 4 galat persegi). Internet Checksum 16-bit menjumlahkan kata dalam aritmatika komplemen satu dengan penambahan limpahan melingkar. Kode polinomial CRC membagi data dengan generator $g(x)$ via modulo-2 XOR, dengan implementasi sirkuit register geser LFSR berkecepatan gigabit. Kode Hamming $(7, 4)$ dengan $d_{\min}=3$ mampu mengoreksi 1 bit kesalahan acak melalui penguraian vektor sindrom $\mathbf{s} = H \mathbf{r}^T = H \mathbf{e}^T$.
5. **Transmisi Antarmuka Serial dan Sinkronisasi Jam:** Antarmuka EIA RS-232 mendefinisikan komunikasi antara DTE (komputer) dan DCE (modem) melalui sinyal data (TXD/RXD) dan sinyal kendali handshaking perangkat keras (RTS/CTS, DTR/DSR, CD, RI). Ketidaksempurnaan osilator jam memicu fenomena pergeseran jam (*clock drift*) yang dapat memicu kesalahan pencuplikan. Transmisi asinkron UART membatasi akumulasi pergeseran waktu dengan menyisipkan 1 Start Bit dan 1-2 Stop Bit pada setiap karakter 8-bit (overhead $20\%$). Transmisi sinkron menghantarkan bingkai data besar tanpa start/stop bit dengan memanfaatkan penyandian *self-clocking* dan rangkaian pengunci fasa Phase-Locked Loop (PLL) berefisiensi mendekati $100\%$.

---

### **6.3 Poin Kunci dan Formulasi Matematis Inti**

1. **Efisiensi Overhead Kode Blok $m\text{B}n\text{B}$:**
   $$\text{Overhead} = \frac{n - m}{m} \times 100\%$$
2. **Model Gelombang Pembawa Modulasi Passband:**
   $$s(t) = A(t) \cos(2\pi f_c t + \theta(t))$$
3. **Persamaan Sinyal Kuadratur QAM:**
   $$s(t) = A_k \cos(2\pi f_c t) + B_k \sin(2\pi f_c t) = \sqrt{A_k^2 + B_k^2} \cos\left(2\pi f_c t - \tan^{-1}\left(\frac{B_k}{A_k}\right)\right)$$
4. **Hukum Refleksi Internal Total (TIR) Serat Optik:**
   $$\sin(\theta_c) = \frac{n_2}{n_1} \implies \theta_c = \sin^{-1}\left(\frac{n_2}{n_1}\right) \quad (n_1 > n_2)$$
5. **Kapasitas Agregat DWDM:**
   $$\text{Kapasitas Total} = N_{\lambda} \times R_{\lambda} \quad [\text{bps}]$$
6. **Aljabar Pembagian Polinomial CRC Modulo-2:**
   $$x^{n-k} i(x) = q(x) g(x) \oplus r(x) \implies b(x) = x^{n-k} i(x) \oplus r(x) = q(x) g(x)$$
7. **Persamaan Sindrom Kode Hamming Linier:**
   $$\mathbf{s} = H \mathbf{r}^T = H (\mathbf{b} \oplus \mathbf{e})^T = H \mathbf{e}^T$$
8. **Teorema Jarak Hamming Minimum Deteksi dan Koreksi:**
   $$t_d \le d_{\min} - 1, \quad t_c \le \left\lfloor \frac{d_{\min} - 1}{2} \right\rfloor$$
9. **Kapasitas Deteksi dan Koreksi Hamming $(7, 4)$:**
   $$d_{\min} = 3 \implies t_d = 2\text{ bit galat}, \quad t_c = 1\text{ bit galat}$$
10. **Akumulasi Pergeseran Jam (*Clock Drift*):**
    $$\Delta t = k \times \Delta T$$

---

### **6.4 Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Skema Penyandian Saluran (Line Coding)**

| Skema Line Coding | Komponen DC | Kemampuan Pemulihan Jam | Kebutuhan Lebar Pita | Kekebalan Balik Polaritas | Aplikasi Standar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Unipolar NRZ** | Sangat Tinggi ($A^2/2$) | Buruk pada deretan 0 atau 1 | Rendah ($R/2$) | Tidak | Sirkuit logika digital internal |
| **Polar NRZ** | Nol (jika data seimbang) | Buruk pada deretan 0 atau 1 | Rendah ($R/2$) | Tidak | Transmisi serial jarak pendek |
| **NRZ-Inverted (NRZI)**| Bergantung data | Baik pada deretan 1, buruk pada 0 | Rendah ($R/2$) | **Ya (Diferensial)** | USB, FDDI optical |
| **Bipolar AMI** | **Tepat Nol ($0\text{ DC}$)** | Baik pada 1, butuh substitusi B8ZS/HDB3 | **Sangat Rendah / Rapat** | Tidak | Jalur T1/E1 PCM Telco |
| **Manchester** | **Tepat Nol ($0\text{ DC}$)** | **Sempurna (Transisi di tiap bit)** | Tinggi ($2 \times$ Nyquist / $R$) | Tidak | Ethernet 10Base-T (IEEE 802.3) |
| **Diff. Manchester** | **Tepat Nol ($0\text{ DC}$)** | **Sempurna (Transisi di tiap bit)** | Tinggi ($2 \times$ Nyquist / $R$) | **Ya (Diferensial)** | Token Ring (IEEE 802.5) |
| **Kode Blok 4B5B** | Terkendali | Baik (bersama NRZI, batas 2 nol) | Sedang (Overhead $25\%$) | Bergantung physical | Fast Ethernet 100Base-FX |
| **Kode Blok 8B10B** | **Nol DC (Disparity)**| Sangat Baik (batas 5 run length) | Sedang (Overhead $25\%$) | Ya | Gigabit Ethernet, SATA, PCIe |

#### **Tabel 2: Perbandingan Skema Modulasi Digital**

| Skema Modulasi | Parameter Pembawa | Bit per Simbol ($m$) | Efisiensi Spektral | Ketahanan Derau (Kebutuhan SNR) | Kompleksitas Penerima | Aplikasi Tipikal |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **ASK / OOK** | Amplitudo | $1$ | Sedang | Rendah (sangat rentan redaman/derau) | Sangat Sederhana (Envelope) | Serat optik IM/DD, remote nirkabel |
| **FSK** | Frekuensi | $1$ | Rendah (butuh 2 frekuensi) | Sedang (kebal fluktuasi amplitudo) | Sederhana | Modem Bell 103, radio paging |
| **BPSK** | Fase ($0, \pi$) | $1$ | Sedang | **Sangat Tinggi (Optimal untuk biner)**| Sedang (Koheren) | Komunikasi satelit, deep-space link |
| **QPSK / 4-QAM** | Amplitudo & Fase | $2$ | Baik ($2\text{ bps/Hz}$) | Tinggi | Sedang (Demodulasi I-Q) | Satelit DVB-S, seluler 3G/4G |
| **16-QAM** | Amplitudo & Fase | $4$ | Tinggi ($4\text{ bps/Hz}$) | Sedang (butuh SNR lebih tinggi) | Kompleks (Equalizer adaptif) | DOCSIS Cable modem, Wi-Fi 4 |
| **64-QAM / 256-QAM** | Amplitudo & Fase | $6 - 8$ | **Sangat Tinggi ($6 - 8\text{ bps/Hz}$)**| Rendah (butuh saluran ultra-bersih) | Sangat Kompleks | DVB-C, DOCSIS 3.0/3.1, LTE-A |

#### **Tabel 3: Perbandingan Media Transmisi Fisik**

| Media Transmisi | Rentang Lebar Pita / Frekuensi | Laju Data Tipikal | Jarak Jangkau Maksimal | Kerentanan EMI / Redaman | Keunggulan Utama |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **UTP Cat 5e / Cat 6** | $100 - 250\text{ MHz}$ | $100\text{ Mbps} - 1\text{ Gbps}$ | $100\text{ meter}$ | Sedang (redaman naik tajam pada MHz) | Sangat murah, fleksibel, mudah dipasang |
| **Kabel Koaksial** | Hingga $750 - 1000\text{ MHz}$ | Ratusan $\text{Mbps}$ (DOCSIS) | Beberapa kilometer | Rendah (pelindung konduktor luar rapat) | Bandwidth lebar, tahan interferensi luar |
| **Serat Optik Multimode** | Hingga ratusan $\text{MHz}\cdot\text{km}$ | $1 - 10\text{ Gbps}$ | $500\text{ m} - 2\text{ km}$ | **Kebal Total EMI** (terbatas dispersi modal) | Diameter core besar, transceiver LED murah |
| **Serat Optik Singlemode**| $> 25\text{ THz}$ (DWDM) | Multi-Terabit/detik | Puluhan hingga ribuan km | **Kebal Total EMI** (redaman $0.2\text{ dB/km}$) | Kapasitas terbesar di bumi, tanpa dispersi modal |
| **Gelombang Radio Nirkabel**| $2.4\text{ GHz} / 5\text{ GHz}$ (ISM) | $54\text{ Mbps} - 1\text{ Gbps}$ | Puluhan meter (indoor) | Sangat Tinggi (multipath fading, cuaca) | Mobilitas penuh, tanpa penggelaran kabel |
| **Satelit GEO** | Pita Ku / Ka ($12 - 30\text{ GHz}$) | Puluhan hingga ratusan Mbps | $35{,}786\text{ km}$ (Orbit bumi) | Tinggi (redaman hujan / rain fade) | Cakupan area geografis global, latensi tinggi |

#### **Tabel 4: Perbandingan Teknik Pengendalian Kesalahan**

| Teknik Kontrol Galat | Redundansi ($n - k$) | Kapasitas Deteksi Galat | Kapasitas Koreksi Galat | Kompleksitas Algoritma | Implementasi Utama |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Paritas Tunggal (1D)** | $1\text{ bit}$ | Seluruh galat ganjil ($1, 3, \dots$) | Tidak ada ($0\text{ bit}$) | Sangat Rendah | Komunikasi karakter serial asinkron |
| **Paritas Dua Dimensi (2D)**| $m + k + 1\text{ bit}$ | $1, 2, 3$ galat acak (gagal di 4 persegi)| $1\text{ bit}$ galat (koordinat silang) | Rendah | Komunikasi blok pita magnetik lama |
| **Internet Checksum** | $16\text{ bit}$ | Seluruh 1-bit galat, sebagian besar burst | Tidak ada ($0\text{ bit}$) | Sangat Rendah (Software CPU) | Protokol internet TCP, UDP, IPv4 |
| **CRC-32 Polinomial** | $32\text{ bit}$ | Seluruh galat ganjil, burst $\le 32$ bit | Tidak ada ($0\text{ bit}$) | Sangat Cepat (Hardware LFSR) | Ethernet 802.3, Wi-Fi 802.11, ZIP, PNG |
| **Kode Hamming (7, 4)** | $3\text{ bit}$ ($m=3$) | Hingga $2\text{ bit}$ kesalahan acak | **$1\text{ bit}$ galat mandiri (SEC)** | Sedang (Perkalian matriks $H$) | Memori RAM ECC, register satelit |

---

### **6.5 Kesimpulan Bab**
Pengkodean saluran, modulasi passband, pemilihan media fisik, serta teknik deteksi dan koreksi kesalahan adalah empat pilar rekayasa yang memungkinkan data digital melintasi dunia nyata dengan kecepatan tinggi dan keandalan tinggi. Line coding mengatasi ketiadaan DC dan timing recovery pada sinyal baseband; modulasi digital memindahkan sinyal ke frekuensi pembawa dengan diagram konstelasi ortogonal; serat optik DWDM menyediakan pipa transmisi multi-terabit lintas benua; dan kode aljabar CRC serta Hamming memastikan bahwa setiap bit yang diterima dapat diverifikasi keabsahannya dengan kepastian matematis.

---

## **7. Peta Konsep (Concept Map)**

```mermaid
mindmap
  root((Sistem Komunikasi Data 2))
    Pengkodean Saluran Line Coding
      Kriteria Perancangan
        Ketiadaan Komponen Arus Searah
        Kemudahan Pemulihan Jam
        Efisiensi Kebutuhan Bandwidth
      Variasi Skema Sandi
        Unipolar dan Polar NRZ
        Inversi Tanda Bipolar AMI
        Manchester dan Diferensial
        Sandi Blok mBnB
    Modem dan Modulasi Digital
      Modulasi Sinyal Pembawa
        Pergeseran Amplitudo ASK
        Pergeseran Frekuensi FSK
        Pergeseran Fase PSK
      Modulasi Tingkat Tinggi
        Kuadratur Amplitudo QAM
        Bidang Konstelasi Sinyal
        Demodulasi Koheren Lokal
    Properti Media Transmisi
      Media Terpandu Kabel
        Kawat Terpilin UTP STP
        Kabel Koaksial dan HFC
      Sistem Serat Optik
        Refleksi Internal Total
        Multimode dan Singlemode
        Jendela Atenuasi Silika
        Multiplexing Panjang Gelombang WDM
      Media Nirkabel
        Alokasi Spektrum Radio
        Komunikasi Satelit Geostasioner
    Deteksi dan Koreksi Kesalahan
      Mekanisme Pengendalian
        Deteksi dan Retransmisi ARQ
        Koreksi Maju FEC
      Metode Deteksi
        Paritas Satu dan Dua Dimensi
        Internet Checksum Komplemen Satu
        Polinomial Siklik CRC LFSR
      Kode Koreksi Mandiri
        Kode Hamming Linier SEC
        Vektor Sindrom dan Matriks H
        Jarak Minimum Hamming
    Transmisi Antarmuka Serial
      Standar Fisik RS232
        Perangkat DTE dan DCE
        Sinyal Data dan Handshaking
      Sinkronisasi Waktu
        Masalah Pergeseran Jam
        Asinkron Bit Start Stop
        Sinkron Loop Terkunci Fase PLL
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Sistem Komunikasi Data 2** yang mencakup pengkodean saluran, modulasi passband, properti media transmisi fisik, serta pengendalian kesalahan data.
> - **Cabang Utama (Level 1):** Mengurai 5 pilar utama: (1) Pengkodean Saluran Line Coding, (2) Modem dan Modulasi Digital, (3) Properti Media Transmisi, (4) Deteksi dan Koreksi Kesalahan, dan (5) Transmisi Antarmuka Serial.
> - **Cabang Rincian (Level 2 & Level 3):** Membedah teknik rekayasa modulasi, karakteristik kabel/optik/nirkabel, algoritma kode aljabar, dan protokol antarmuka serial secara mendalam.

---

## **8. Tag dan Link Terkait**

#komunikasi-data #line-coding #modulasi-digital #qam #media-transmisi #serat-optik #dwdm #deteksi-kesalahan #crc #hamming-code #rs232 #semester-5 #ipb-university

- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data (Bagian 1)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data (Bagian 2)]]
- [[K1-K7|Catatan Sistem Informasi]]
- [[AI|Catatan Kecerdasan Artifisial]]

---

# **📚 Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan kelima ini mengupas secara tuntas arsitektur **Sistem Transmisi dan Jaringan Telepon (*Transmission Systems and the Telephone Network*)** merujuk pada silabus Departemen Ilmu Komputer IPB University dan karya klasik Alberto Leon-Garcia & Indra Widjaja. Pembahasan diawali dengan hakikat teknik *Multiplexing* (FDM, WDM, dan TDM) yang memungkinkan konsolidasi banyak sinyal percakapan ke dalam satu link fisik bersama, dianalisis melalui kalkulasi kebutuhan lebar pita, alokasi *guard band*, hierarki pembangun jaringan telekomunikasi (*Group, Supergroup, Mastergroup*), serta struktur pembingkaian frame T-1/DS-1 ($1.544\text{ Mbps}$). Selanjutnya, dibedah evolusi teknologi pensaklaran sirkuit (*Circuit Switches*) yang mencakup sakelar pembagi ruang (*Space-Division / Crossbar*) dan pembagi waktu (*Time-Division TSI*), komparasinya dengan pensaklaran paket (*Datagram* vs *Virtual Circuit*), siklus 3-fase panggilan telepon (*setup, transfer, teardown*), serta pemisahan arsitektur jaringan pensinyalan (*Signaling Network*) berbasis Signaling System 7 (SS7: MTP 1-3, ISUP, SCCP, TCAP) dari jaringan transpor. Modul ini memuncak pada evolusi jaringan nirkabel seluler—dari arsitektur seluler dasar (BS, BSS, MSC, PSTN), transisi 3G Core Network (domain CS vs PS) menuju 4G LTE All-IP (EPC: MME, SGW, PGW, HSS), hingga terobosan revolusioner 5G (*mmWave, Massive MIMO, Network Slicing, Grant-Free Access, dan pengkodean kanal LDPC/Polar*) beserta studi kasus pelokalan seluler berbasis kode MCC, MNC, LAC, dan CID.

---

## **📑 Daftar Isi**

- [[#1. Konsep Fundamental dan Taksonomi Multiplexing|1. Konsep Fundamental dan Taksonomi Multiplexing]]
  - [[#1.1 Urgensi dan Pendorong Ekonomi Multiplexing|1.1 Urgensi dan Pendorong Ekonomi Multiplexing]]
  - [[#1.2 Model Blok Sistem Komunikasi Digital Terpadu|1.2 Model Blok Sistem Komunikasi Digital Terpadu]]
  - [[#1.3 Tiga Kategori Utama Multiplexing: FDM, WDM, dan TDM|1.3 Tiga Kategori Utama Multiplexing: FDM, WDM, dan TDM]]
- [[#2. Frequency-Division Multiplexing (FDM)|2. Frequency-Division Multiplexing (FDM)]]
  - [[#2.1 Prinsip Kerja dan Arsitektur Sistem FDM|2.1 Prinsip Kerja dan Arsitektur Sistem FDM]]
  - [[#2.2 Hierarki Blok Pembangun Telekomunikasi FDM (Telco Building Blocks)|2.2 Hierarki Blok Pembangun Telekomunikasi FDM (Telco Building Blocks)]]
  - [[#2.3 Fungsi dan Perhitungan Guard Bands (Pita Pengaman)|2.3 Fungsi dan Perhitungan Guard Bands (Pita Pengaman)]]
  - [[#2.4 Contoh Soal dan Kalkulasi Numerik Spektrum FDM|2.4 Contoh Soal dan Kalkulasi Numerik Spektrum FDM]]
- [[#3. Wavelength-Division Multiplexing (WDM)|3. Wavelength-Division Multiplexing (WDM)]]
  - [[#3.1 Prinsip WDM: FDM Versi Optik dalam Serat Kaca|3.1 Prinsip WDM: FDM Versi Optik dalam Serat Kaca]]
  - [[#3.2 Konsentrasi Kapasitas Ekstrem dan Dense WDM (DWDM)|3.2 Konsentrasi Kapasitas Ekstrem dan Dense WDM (DWDM)]]
- [[#4. Time-Division Multiplexing (TDM)|4. Time-Division Multiplexing (TDM)]]
  - [[#4.1 Prinsip Time-Division Multiplexing dan Konsep Slot Waktu|4.1 Prinsip Time-Division Multiplexing dan Konsep Slot Waktu]]
  - [[#4.2 Struktur Pembingkaian (Framing) dan Mekanisme Sinkronisasi|4.2 Struktur Pembingkaian (Framing) dan Mekanisme Sinkronisasi]]
  - [[#4.3 Contoh Soal Numerik TDM: Byte-Interleaving vs Bit-Interleaving|4.3 Contoh Soal Numerik TDM: Byte-Interleaving vs Bit-Interleaving]]
  - [[#4.4 Sistem Transmisi Digital T-1 Carrier dan Hierarki DS-1|4.4 Sistem Transmisi Digital T-1 Carrier dan Hierarki DS-1]]
  - [[#4.5 Synchronous TDM vs Statistical TDM (Multiplexing Statistik)|4.5 Synchronous TDM vs Statistical TDM (Multiplexing Statistik)]]
- [[#5. Jaringan Komunikasi dan Pensaklaran Sirkuit (Circuit Switches)|5. Jaringan Komunikasi dan Pensaklaran Sirkuit (Circuit Switches)]]
  - [[#5.1 Taksonomi Jaringan Komunikasi: Broadcast vs Switched Networks|5.1 Taksonomi Jaringan Komunikasi: Broadcast vs Switched Networks]]
  - [[#5.2 Komparasi Paradigma: Circuit Switching vs Packet Switching|5.2 Komparasi Paradigma: Circuit Switching vs Packet Switching]]
  - [[#5.3 Ragam Pensaklaran Paket: Datagram vs Virtual Circuit|5.3 Ragam Pensaklaran Paket: Datagram vs Virtual Circuit]]
  - [[#5.4 Arsitektur Sakelar Sirkuit: Space-Division vs Time-Division (TSI)|5.4 Arsitektur Sakelar Sirkuit: Space-Division vs Time-Division (TSI)]]
- [[#6. Jaringan Telepon dan Arsitektur Pensinyalan (Signaling & SS7)|6. Jaringan Telepon dan Arsitektur Pensinyalan (Signaling & SS7)]]
  - [[#6.1 Tiga Fase Komunikasi Telepon: Setup, Transfer, dan Teardown|6.1 Tiga Fase Komunikasi Telepon: Setup, Transfer, dan Teardown]]
  - [[#6.2 Dikotomi Jaringan Pensinyalan (Signaling) vs Jaringan Transpor|6.2 Dikotomi Jaringan Pensinyalan (Signaling) vs Jaringan Transpor]]
  - [[#6.3 Arsitektur dan Tumpukan Protokol Signaling System 7 (SS7)|6.3 Arsitektur dan Tumpukan Protokol Signaling System 7 (SS7)]]
- [[#7. Sistem Seluler dan Evolusi Generasi Nirkabel (From 1G to 5G)|7. Sistem Seluler dan Evolusi Generasi Nirkabel (From 1G to 5G)]]
  - [[#7.1 Arsitektur Jaringan Seluler Konvensional: BS, BSS, MSC, dan PSTN|7.1 Arsitektur Jaringan Seluler Konvensional: BS, BSS, MSC, dan PSTN]]
  - [[#7.2 Evolusi Seluler: 1G Analog, 2G Digital, hingga 3G Core Network|7.2 Evolusi Seluler: 1G Analog, 2G Digital, hingga 3G Core Network]]
  - [[#7.3 Arsitektur Jaringan 4G LTE All-IP (Evolved Packet Core)|7.3 Arsitektur Jaringan 4G LTE All-IP (Evolved Packet Core)]]
  - [[#7.4 Inovasi Fundamental Jaringan 5G (5G Service Enablers)|7.4 Inovasi Fundamental Jaringan 5G (5G Service Enablers)]]
  - [[#7.5 Studi Kasus Terapan: Identifikasi Lokasi Seluler (MCC, MNC, LAC, CID)|7.5 Studi Kasus Terapan: Identifikasi Lokasi Seluler (MCC, MNC, LAC, CID)]]
- [[#8. Rangkuman Bab (Chapter Summary)|8. Rangkuman Bab (Chapter Summary)]]
  - [[#8.1 Tujuan dan Ruang Lingkup Materi|8.1 Tujuan dan Ruang Lingkup Materi]]
  - [[#8.2 Ringkasan Komprehensif per Subbab|8.2 Ringkasan Komprehensif per Subbab]]
  - [[#8.3 Poin Kunci dan Formulasi Matematis Inti|8.3 Poin Kunci dan Formulasi Matematis Inti]]
  - [[#8.4 Tabel Perbandingan Komprehensif|8.4 Tabel Perbandingan Komprehensif]]
  - [[#8.5 Kesimpulan Bab|8.5 Kesimpulan Bab]]
- [[#9. Peta Konsep (Concept Map)|9. Peta Konsep (Concept Map)]]
- [[#10. Tag dan Link Terkait|10. Tag dan Link Terkait]]

---

## **1. Konsep Fundamental dan Taksonomi Multiplexing**

### **1.1 Urgensi dan Pendorong Ekonomi Multiplexing**

Dalam dunia telekomunikasi, media transmisi fisik—seperti bentangan kabel tembaga pasangan kawat, kabel koaksial berisolasi, kabel serat optik bawah laut, maupun gelombang radio terestrial—memiliki biaya penggelaran (*deployment cost*) dan pemeliharaan fisik yang sangat tinggi. Sebaliknya, kapasitas lebar pita (*bandwidth*) yang disediakan oleh media modern jauh melampaui kebutuhan kapasitas data dari satu percakapan suara atau satu stasiun pengguna tunggal.

Kesenjangan kapasitas ini melahirkan teknik **Multiplexing**:
> [!info] Definisi Formal Multiplexing
> **Multiplexing** adalah serangkaian teknik yang memungkinkan transmisi simultan dari beberapa aliran sinyal informasi independen melalui satu saluran transmisi fisik (*shared physical link*) secara bersamaan tanpa saling mengganggu.

Tiga tujuan utama penerapan multiplexing:
1. **Efisiensi Sumber Daya Jaringan:** Memaksimalkan pemanfaatan lebar pita saluran transmisi (*bandwidth efficiency*) dan slot waktu yang tersedia.
2. **Pendorong Ekonomi (*Cost Reduction*):** Mengeliminasi kebutuhan menggelar kabel fisik terpisah untuk setiap pelanggan, memangkas biaya modal (*CapEx*) dan operasional (*OpEx*) operator telekomunikasi secara masif.
3. **Penyederhanaan Infrastruktur:** Mengonsolidasikan ribuan sirkuit pengguna individual ke dalam pipa transmisi agregat berkecepatan tinggi antar-sentral telepon (*toll trunks*).

---

### **1.2 Model Blok Sistem Komunikasi Digital Terpadu**

Untuk mengalirkan data suara analog maupun data tekstual digital melalui media transmisi fisik, sistem komunikasi modern memadukan teknik pemformatan, pengkodean, modulasi, dan multiplexing dalam rantai pemrosesan sinyal terpadu:

![[kdjk-p5-digital-communication-system-block-01.png]]

> [!abstract] Dekonstruksi Model Sistem Komunikasi Digital
> Diagram alir di atas merinci alur transformasi sinyal dua arah dari sumber (*source*) ke tujuan (*sink*):
> 1. **Sisi Pengirim (*Transmitter*):**
>    - **Informasi Teks & Data Digital:** Melewati blok *Format* untuk dibentuk menjadi aliran bit biner (*bit stream*).
>    - **Informasi Analog (Suara/Video):** Melewati blok *Sample* (pencuplikan Laju Nyquist), *Quantize* (pembulatan tingkat tegangan), dan *Encode* (pengkodean PCM) untuk bermutasi menjadi aliran bit digital.
>    - Aliran bit kemudian disandikan oleh *Channel Encoder* untuk proteksi galat, sebelum masuk ke blok *Pulse Modulate / Carrier Modulate* dan dipancarkan ke saluran fisik (*Channel*).
> 2. **Saluran Transmisi (*Channel*):** Menghantarkan bentuk gelombang pulsa (*pulse waveforms*), memperkenalkan gangguan atenuasi, distorsi, dan derau aditif.
> 3. **Sisi Penerima (*Receiver*):**
>    - Blok *Demodulate / Detect* memulihkan kembali aliran bit biner dari gelombang yang diterima.
>    - Aliran bit didekode (*Channel Decoder*). Jika data ditujukan ke pengguna analog, sinyal dilewatkan ke konverter digital-ke-analog (DAC) dan *Low-pass filter* untuk merekonstruksi kembali gelombang suara asli.

---

### **1.3 Tiga Kategori Utama Multiplexing: FDM, WDM, dan TDM**

Berdasarkan domain dimensi fisik yang dibagi antarpengguna, teknologi multiplexing diklasifikasikan ke dalam tiga kategori utama:

![[kdjk-p5-multiplexing-categories-fdm-wdm-tdm-02.png]]

> [!abstract] Dekonstruksi Taksonomi Skema Multiplexing
> Diagram pohon di atas membagi teknik multiplexing ke dalam dua ranah sinyal:
> 1. **Multiplexing untuk Sinyal Analog & Passband:**
>    - **Frequency-Division Multiplexing (FDM):** Membagi domain spektrum frekuensi elektromagnetik menjadi kanal-kanal pita frekuensi sempit yang terpisah.
>    - **Wavelength-Division Multiplexing (WDM):** Varian FDM khusus domain optik, membagi spektrum panjang gelombang cahaya inframerah di dalam serat optik.
> 2. **Multiplexing untuk Sinyal Digital & Baseband:**
>    - **Time-Division Multiplexing (TDM):** Membagi domain waktu transmisi menjadi slot-slot waktu (*time slots*) berulang yang dialokasikan bergantian ke setiap pengguna. TDM terbagi lebih lanjut menjadi **Synchronous TDM** (alokasi slot statis) dan **Statistical / Asynchronous TDM** (alokasi slot dinamis).

---

## **2. Frequency-Division Multiplexing (FDM)**

### **2.1 Prinsip Kerja dan Arsitektur Sistem FDM**

**Frequency-Division Multiplexing (FDM)** adalah teknik analog di mana lebar pita frekuensi total yang disediakan oleh media transmisi melebihi gabungan lebar pita yang dibutuhkan oleh saluran-saluran sinyal yang akan dikirimkan.

#### **Syarat Fisik FDM:**
$$B_{\text{link}} > \sum_{i=1}^N B_i$$

Di mana:
- $B_{\text{link}}$: Lebar pita total media komunikasi fisik ($\text{Hz}$).
- $B_i$: Lebar pita yang dibutuhkan oleh saluran informasi ke-$i$ ($\text{Hz}$).
- $N$: Jumlah saluran yang digabungkan secara simultan.

Arsitektur perangkat keras sistem FDM diuraikan dalam diagram blok berikut:

![[kdjk-p5-fdm-system-architecture-03.png]]

> [!abstract] Dekonstruksi Arsitektur Perangkat Keras FDM
> 1. **Pemancar FDM (*Multiplexer*):**
>    - Setiap sumber sinyal masukan $x_i(t)$ (berlebar pita dasar baseband) dimodulasikan secara analog menggunakan osilator gelombang pembawa (*carrier signal*) dengan frekuensi berbeda: $f_{c1}, f_{c2}, \dots, f_{cN}$.
>    - Proses modulasi (biasanya menggunakan AM/SSB - *Single Sideband*) memindahkan spektrum sinyal baseband ke pita frekuensi passband yang saling berdampingan tanpa tumpang tindih.
>    - Seluruh sinyal termodulasi dijumlahkan secara analog ($\sum$) menjadi satu sinyal komposit multi-frekuensi yang dialirkan ke kabel atau link radio.
> 2. **Penerima FDM (*Demultiplexer*):**
>    - Sinyal komposit yang tiba di penerima diumpankan secara paralel ke sebuah bank **Filter Pita-Lewat (*Bandpass Filters* - BPF)**.
>    - Setiap BPF dirancang memiliki frekuensi tengah dan lebar pita yang hanya meloloskan sinyal di sekitar frekuensi pembawa tertentu ($f_{ci}$), memisahkan kembali masing-masing kanal secara bersih.
>    - Sinyal yang telah dipisahkan kemudian didemodulasikan untuk memulihkan sinyal informasi pita-dasar asli.

---

### **2.2 Hierarki Blok Pembangun Telekomunikasi FDM (Telco Building Blocks)**

Perusahaan operator telekomunikasi (seperti AT&T di Amerika Serikat dan ITU-T di level internasional) menyusun standarisasi hierarki bertingkat untuk menggabungkan ribuan kanal suara telepon analog menggunakan FDM:

![[kdjk-p5-fdm-telco-hierarchical-building-blocks-04.png]]

> [!abstract] Dekonstruksi Hierarki Telco FDM Building Blocks
> Struktur hierarki di atas mendeskripsikan penggabungan modular bertingkat:
> 1. **Voice Channel (Kanal Suara Dasar):**
>    Setiap percakapan suara telepon analog dialokasikan lebar pita standar nominal **$4\text{ kHz}$** ($300 - 3400\text{ Hz}$ suara efektif ditambah margin pengaman).
> 2. **Group (Grup Dasar):**
>    Menggabungkan **$12$ kanal suara**.
>    - Lebar pita total: $12 \times 4\text{ kHz} = 48\text{ kHz}$.
>    - Rentang frekuensi standar: **$60\text{ kHz}$ hingga $108\text{ kHz}$**.
> 3. **Supergroup (Supergrup):**
>    Menggabungkan **$5$ Groups** (total **$60$ kanal suara**).
>    - Lebar pita total: $5 \times 48\text{ kHz} = 240\text{ kHz}$.
>    - Rentang frekuensi standar: **$312\text{ kHz}$ hingga $552\text{ kHz}$**.
> 4. **Mastergroup (Mastergrup):**
>    Menggabungkan **$10$ Supergroups** (total **$600$ kanal suara**).
>    - Lebar pita total: $\approx 2.52\text{ MHz}$.
>    - Rentang frekuensi standar: **$564\text{ kHz}$ hingga $3084\text{ kHz}$** (atau $0.564 - 3.084\text{ MHz}$).
> 5. **Jumbo Group:**
>    Menggabungkan **$6$ Mastergroups** (total **$3600$ kanal suara**), dengan lebar pita mencapai $\approx 16.98\text{ MHz}$, dialirkan melintasi kabel koaksial transkontinental atau link gelombang mikro microwave.

---

### **2.3 Fungsi dan Perhitungan Guard Bands (Pita Pengaman)**

Dalam teori ideal, kanal-kanal frekuensi dapat diletakkan tepat bersentuhan satu sama lain di batas frekuensi pemotongnya. Namun, dalam implementasi fisik nyata, filter analog tidak memiliki kurva pemotongan persegi tegak lurus ideal (*brick-wall filter*). Filter riil selalu memiliki lereng transisi roll-off di mana energi sinyal meluap (*bleed*) ke luar pita.

Untuk mencegah terjadinya interferensi saluran bertetangga dan bicara silang (*crosstalk*), disisipkan pita frekuensi kosong tak terpakai di antara setiap pasang kanal yang disebut **Pita Pengaman (*Guard Bands*)**.

#### **Formulasi Umum Kebutuhan Lebar Pita FDM dengan Guard Band:**
Jika $N$ buah kanal masing-masing berlebar pita $B_{\text{channel}}$ dimultiplex bersama dengan lebar pita pengaman $B_{\text{guard}}$, maka jumlah batas pemisah antar-kanal adalah tepat $N - 1$. Lebar pita total minimum media link yang dibutuhkan adalah:

$$B_{\text{link}} = N \times B_{\text{channel}} + (N - 1) \times B_{\text{guard}}$$

Di mana:
- $B_{\text{link}}$: Lebar pita total link transmisi ($\text{Hz}$).
- $N$: Jumlah kanal yang dimultiplex ($N \ge 2$).
- $B_{\text{channel}}$: Lebar pita masing-masing kanal informasi ($\text{Hz}$).
- $B_{\text{guard}}$: Lebar pita setiap guard band antar-kanal ($\text{Hz}$).
- $N - 1$: Jumlah guard band yang disisipkan.

---

### **2.4 Contoh Soal dan Kalkulasi Numerik Spektrum FDM**

#### **Contoh 1: FDM Tiga Kanal Suara Tanpa Guard Band**
> [!example] Soal Contoh 1 (Slide 13)
> Diasumsikan bahwa sebuah kanal suara menempati lebar pita $4\text{ kHz}$. Kita perlu menggabungkan $3$ kanal suara ke dalam sebuah link transmisi dengan lebar pita $12\text{ kHz}$, merentang dari frekuensi $20\text{ kHz}$ hingga $32\text{ kHz}$. Tunjukkan konfigurasi spektrum domain frekuensinya tanpa menggunakan guard band!

**Penyelesaian:**
1. Lebar pita total link: $B_{\text{link}} = 32\text{ kHz} - 20\text{ kHz} = 12\text{ kHz}$.
2. Karena tanpa guard band, $12\text{ kHz}$ dibagi rata untuk 3 kanal: $\frac{12}{3} = 4\text{ kHz/kanal}$.
3. Pemetaan spektrum frekuensi setiap kanal:
   - **Kanal 1:** Menempati pita $20 - 24\text{ kHz}$ (frekuensi pembawa termodulasi $f_{c1} = 22\text{ kHz}$).
   - **Kanal 2:** Menempati pita $24 - 28\text{ kHz}$ (frekuensi pembawa termodulasi $f_{c2} = 26\text{ kHz}$).
   - **Kanal 3:** Menempati pita $28 - 32\text{ kHz}$ (frekuensi pembawa termodulasi $f_{c3} = 30\text{ kHz}$).

![[kdjk-p5-fdm-example1-voice-channels-spectrum-05.png]]

> [!abstract] Dekonstruksi Solusi Contoh 1: Pemindahan Spektrum Tiga Kanal Suara
> Diagram di atas memvisualisasikan pergeseran spektrum:
> - Tiga sinyal masukan analog dengan spektrum baseband $0 - 4\text{ kHz}$ dimodulasikan ke frekuensi pembawa $22\text{ kHz}, 26\text{ kHz},$ dan $30\text{ kHz}$.
> - Masing-masing menghasilkan pita samping ganda/tunggal yang mengisi slot $20-24\text{ kHz}$, $24-28\text{ kHz}$, dan $28-32\text{ kHz}$ secara berdampingan tanpa celah, memanfaatkan lebar pita link $12\text{ kHz}$ secara penuh.

---

#### **Contoh 2: FDM Lima Kanal dengan Guard Band**
> [!example] Soal Contoh 2 (Slide 16)
> Lima saluran komunikasi, masing-masing memiliki lebar pita $100\text{ kHz}$, hendak dimultiplex bersama-sama menggunakan FDM. Berapakah lebar pita minimum media transmisi (link) yang dibutuhkan jika diperlukan pita pengaman (*guard band*) sebesar $10\text{ kHz}$ di antara saluran-saluran tersebut untuk mencegah interferensi?

**Penyelesaian:**
1. Jumlah saluran: $N = 5$.
2. Lebar pita per saluran: $B_{\text{channel}} = 100\text{ kHz}$.
3. Jumlah guard band yang dibutuhkan: $N - 1 = 5 - 1 = 4\text{ buah guard band}$.
4. Lebar pita per guard band: $B_{\text{guard}} = 10\text{ kHz}$.
5. Kalkulasi lebar pita total link:
   $$B_{\text{link}} = N \times B_{\text{channel}} + (N - 1) \times B_{\text{guard}}$$
   $$B_{\text{link}} = (5 \times 100\text{ kHz}) + (4 \times 10\text{ kHz}) = 500\text{ kHz} + 40\text{ kHz} = 540\text{ kHz}$$

![[kdjk-p5-fdm-example2-guard-bands-bandwidth-06.png]]

> [!abstract] Dekonstruksi Solusi Contoh 2: Alokasi Spektrum 5 Kanal + 4 Guard Band
> Grafik di atas memperlihatkan susunan spektral:
> - Kelima blok kanal informasi ($100\text{ kHz}$ per blok) dipisahkan oleh $4$ celah guard band ($10\text{ kHz}$ per celah).
> - Total kebutuhan spektrum link melonjak dari $500\text{ kHz}$ menjadi $540\text{ kHz}$ demi mengamankan margin filtrasi penerima agar terhindar dari distorsi bicara silang.

---

## **3. Wavelength-Division Multiplexing (WDM)**

### **3.1 Prinsip WDM: FDM Versi Optik dalam Serat Kaca**

**Wavelength-Division Multiplexing (WDM)** secara konseptual identik dengan FDM, namun dioperasikan pada spektrum frekuensi optik (cahaya inframerah) di dalam media transmisi serat optik kaca silika.

![[kdjk-p5-wdm-optical-wavelength-multiplexing-07.png]]

> [!abstract] Dekonstruksi Prinsip Fisika WDM Optik
> Diagram di atas mendemonstrasikan prinsip dispersi optik WDM:
> 1. Beberapa sumber laser semikonduktor memancarkan berkas cahaya koheren dengan panjang gelombang (*warna*) yang berbeda-beda secara presisi: $\lambda_1, \lambda_2, \lambda_3, \dots, \lambda_N$.
> 2. Perangkat optik pasif **Multiplexer (MUX)** menggabungkan seluruh berkas cahaya multi-panjang-gelombang tersebut ke dalam satu inti serat optik tunggal (*shared optical fiber*).
> 3. Setiap panjang gelombang merambat melintasi serat optik secara independen tanpa saling bertabrakan, berlaku layaknya kanal sirkuit fisik berkecepatan multi-gigabit tersendiri.
> 4. Di ujung penerima, komponen prisma atau kisi difraksi optik **Demultiplexer (DEMUX)** membiaskan masing-masing berkas cahaya berdasarkan sudut pembiasan panjang gelombangnya ($\theta \propto \lambda$), mengarahkan tiap warna ke sensor fotodioda penerima yang sesuai.

Hubungan fisik antara panjang gelombang optik $\lambda$ dan frekuensi optik $f$ dirumuskan oleh persamaan gelombang elektromagnetik:
$$\lambda = \frac{c}{n \cdot f}$$
Di mana $c \approx 3 \times 10^8\text{ m/s}$ adalah kecepatan cahaya dalam ruang hampa, dan $n \approx 1.45 - 1.5$ adalah indeks bias inti kaca silika.

---

### **3.2 Konsentrasi Kapasitas Ekstrem dan Dense WDM (DWDM)**

Keunggulan utama WDM terletak pada konsentrasi kapasitas data yang sangat fantastis dalam satu helai serat optik berdiameter sehelai rambut:
- **Contoh Konsolidasi OC-48 (Slide 22):**
  Sebuah sistem WDM yang menggabungkan 16 kanal optik standar SONET OC-48 (di mana setiap kanal OC-48 membawa data $2.5\text{ Gbps}$):
  $$\text{Throughput Total} = 16 \times 2.5\text{ Gbps} = 40\text{ Gbps}!$$
- **Dense WDM (DWDM):**
  Pada sistem DWDM modern, spasi antar-panjang-gelombang dipersempit hingga $0.8\text{ nm}$ ($100\text{ GHz}$) atau $0.4\text{ nm}$ ($50\text{ GHz}$) merujuk pada standar kisi frekuensi ITU-T. Sebuah serat optik tunggal mampu mengangkut **$80$ hingga $160$ panjang gelombang**, di mana masing-masing kanal beroperasi pada $100\text{ Gbps}$, menghasilkan kapasitas agregat melampaui **$16\text{ Terabit/detik} = 16\text{ Tbps}$** per untai serat optik!

---

## **4. Time-Division Multiplexing (TDM)**

### **4.1 Prinsip Time-Division Multiplexing dan Konsep Slot Waktu**

Jika FDM membagi spektrum frekuensi, maka **Time-Division Multiplexing (TDM)** adalah teknik digital yang membagi **waktu penggunaan saluran**. 

#### **Karakteristik Fundamental TDM:**
1. **Kecepatan Media Melebihi Sumber:** Laju data yang dapat dihantarkan oleh media transmisi (*link data rate*) harus melebihi gabungan laju data dari perangkat pengirim/penerima:
   $$R_{\text{link}} \ge \sum_{i=1}^N R_i$$
2. **Alokasi Slot Waktu (*Time Slots*):** Waktu transmisi dipotong-potong menjadi interval waktu berdurasi sangat singkat yang disebut *time slot*. Setiap stasiun pengirim dialokasikan giliran untuk memancarkan sejumlah bit/byte data pada slot waktunya.
3. **Pembentukan Frame (*TDM Frames*):** Kumpulan satu siklus slot waktu dari seluruh pengguna dikelompokkan ke dalam sebuah kesatuan unit yang disebut **Frame TDM**.
4. **Alokasi Statis pada Synchronous TDM:** Slot waktu tetap dialokasikan untuk suatu kanal meskipun kanal tersebut sedang diam (*idle*) dan tidak memiliki data untuk dikirimkan.
5. **Implementasi Lapisan Tautan Data:** Konsep alokasi waktu TDM pada media berbagi nirkabel dikenal sebagai protokol **TDMA (*Time Division Multiple Access*)**.

![[kdjk-p5-tdm-time-division-multiplexing-concept-08.png]]

> [!abstract] Dekonstruksi Konsep Sakelar Komutator TDM
> Ilustrasi di atas menganalogikan TDM dengan mekanisme sakelar putar (*rotary commutator switch*):
> - Di sisi pengirim, sakelar komutator berputar dengan kecepatan konstan, mencuplik data dari input A, lalu B, lalu C, lalu D, dan menempatkannya ke saluran transmisi secara berurutan.
> - Di sisi penerima, sakelar komutator penerima berputar dengan kecepatan dan fasa yang tersinkronisasi sempurna, mendistribusikan kembali data dari slot A ke penerima A, slot B ke penerima B, dan seterusnya.

---

### **4.2 Struktur Pembingkaian (Framing) dan Mekanisme Sinkronisasi**

Tantangan teknis paling kritis pada sistem TDM adalah **sinkronisasi frame**:
- Di dalam aliran bit TDM, tidak ada karakter pemisah khusus (*delimiter / SYNC character*) di antara frame-frame yang lewat.
- Jika penerima meleset satu bit saja dalam menghitung batas frame, penerima akan salah memetakan seluruh slot data (misalnya data milik pengguna C dikira milik pengguna B).

Untuk mengatasi masalah ini, ditambahkan **Mekanisme Framing Khusus**:

![[kdjk-p5-tdm-framing-structure-synchronization-09.png]]

> [!abstract] Dekonstruksi Struktur Frame TDM dan Bit Sinkronisasi
> 1. **Penambahan Digit Framing (*Framing Bit*):** Pada setiap awal frame TDM disematkan satu atau lebih bit kontrol khusus.
> 2. **Pola Bit Sinkronisasi Terdefinisi:** Pada saluran pensinyalan framing ini, pemancar mengirimkan pola bit bolak-balik yang telah disepakati bersama dan mudah dikenali, misalnya pola `1 0 1 0 1 0...`.
> 3. **Pencarian Sinkronisasi (*Locking Process*):** Penerima memantau posisi bit pertama dari frame-frame yang tiba berturutan. Jika penerima mengamati pola `1, 0, 1, 0` yang konsisten dari frame ke frame, penerima memastikan bahwa ia telah berhasil mengunci batas awal frame (*frame synchronization locked*)!

---

### **4.3 Contoh Soal Numerik TDM: Byte-Interleaving vs Bit-Interleaving**

#### **Contoh 1: TDM Empat Kanal dengan Byte-Interleaving**
> [!example] Soal Contoh-1 TDM (Slide 27)
> Empat saluran dimultiplex menggunakan TDM. Jika setiap saluran mengirimkan data dengan kecepatan $100\text{ byte/detik}$ dan kita memultiplex $1\text{ byte}$ per saluran pada setiap frame, tentukan:
> 1. Muatan frame yang merambat pada link.
> 2. Ukuran frame (*Frame Size*).
> 3. Laju frame (*Frame Rate*).
> 4. Durasi sebuah frame (*Frame Duration*).
> 5. Laju bit untuk link transmisi (*Bit Rate of the link*).

**Penyelesaian:**
1. **Muatan Frame:** Setiap frame membawa 1 byte dari kanal 1, 1 byte dari kanal 2, 1 byte dari kanal 3, dan 1 byte dari kanal 4.
2. **Ukuran Frame (*Frame Size*):**
   $$\text{Ukuran Frame} = 4\text{ kanal} \times 1\text{ byte/kanal} = 4\text{ byte} = 4 \times 8 = 32\text{ bit}$$
3. **Laju Frame (*Frame Rate*):**
   Karena setiap saluran menghasilkan $100\text{ byte/detik}$ dan setiap frame mengambil $1\text{ byte}$ dari setiap saluran, maka sistem harus membentuk $100\text{ frame}$ setiap detiknya:
   $$\text{Laju Frame} = 100\text{ frame/detik}$$
4. **Durasi Frame (*Frame Duration* $T_f$):**
   $$T_f = \frac{1}{\text{Laju Frame}} = \frac{1}{100\text{ frame/detik}} = 0.01\text{ detik} = 10\text{ milidetik (ms)}$$
5. **Laju Bit Link (*Link Bit Rate* $R_{\text{link}}$):**
   $$R_{\text{link}} = \text{Laju Frame} \times \text{Ukuran Frame} = 100\text{ frame/detik} \times 32\text{ bit/frame} = 3200\text{ bps} = 3.2\text{ kbps}$$
   *(Verifikasi: $4\text{ kanal} \times 100\text{ byte/detik} \times 8\text{ bit/byte} = 3200\text{ bps}$)*.

![[kdjk-p5-tdm-example1-byte-interleaving-frames-10.png]]

> [!abstract] Dekonstruksi Solusi Contoh 1 TDM: Struktur Frame Byte-Interleaved
> Diagram di atas memvisualisasikan perjalanan frame pada link:
> - Setiap frame berdurasi $10\text{ ms}$ memuat 4 blok byte data ($A, B, C, D$).
> - Sebanyak 100 frame mengalir setiap detik menghasilkan kecepatan bit agregat $3.2\text{ kbps}$.

---

#### **Contoh 2: TDM Empat Kanal 100-Kbps dengan Slot 2-Bit**
> [!example] Soal Contoh-2 TDM (Slide 29)
> Sebuah multiplexer menggabungkan empat saluran berkecepatan masing-masing $100\text{ kbps}$ menggunakan slot waktu sebesar $2\text{ bit}$. Tunjukkan keluaran frame untuk empat masukan sembarang, lalu hitung:
> 1. Laju frame (*Frame Rate*).
> 2. Durasi frame (*Frame Duration*).
> 3. Laju bit link (*Bit Rate*).
> 4. Durasi sebuah bit pada link (*Bit Duration*).

**Penyelesaian:**
1. **Ukuran Frame:**
   $$\text{Ukuran Frame} = 4\text{ saluran} \times 2\text{ bit/saluran} = 8\text{ bit} = 1\text{ byte}$$
2. **Laju Frame (*Frame Rate*):**
   Setiap saluran mengirimkan data pada kecepatan $100\text{ kbps} = 100{,}000\text{ bit/detik}$. Karena setiap frame hanya mengambil $2\text{ bit}$ dari setiap saluran, maka jumlah frame yang harus dikirimkan per detik adalah:
   $$\text{Laju Frame} = \frac{100{,}000\text{ bit/detik}}{2\text{ bit/frame}} = 50{,}000\text{ frame/detik}$$
3. **Durasi Frame (*Frame Duration* $T_f$):**
   $$T_f = \frac{1}{50{,}000\text{ frame/detik}} = 0.00002\text{ detik} = 20\ \mu\text{s}$$
4. **Laju Bit Link (*Link Bit Rate* $R_{\text{link}}$):**
   $$R_{\text{link}} = 50{,}000\text{ frame/detik} \times 8\text{ bit/frame} = 400{,}000\text{ bps} = 400\text{ kbps}$$
   *(Verifikasi: $4\text{ saluran} \times 100\text{ kbps} = 400\text{ kbps}$)*.
5. **Durasi Bit pada Link ($T_b$):**
   $$T_b = \frac{1}{R_{\text{link}}} = \frac{1}{400{,}000\text{ bps}} = 2.5 \times 10^{-6}\text{ detik} = 2.5\ \mu\text{s}$$
   *(Verifikasi: Durasi frame $20\ \mu\text{s} / 8\text{ bit} = 2.5\ \mu\text{s}$ per bit)*.

![[kdjk-p5-tdm-example2-bit-interleaving-slots-11.png]]

> [!abstract] Dekonstruksi Solusi Contoh 2 TDM: Interleaving 2-Bit Slot
> Diagram waktu di atas memperlihatkan:
> - Setiap slot waktu berdurasi $5\ \mu\text{s}$ membawa 2 bit data dari satu saluran ($A_1A_2$, $B_1B_2$, $C_1C_2$, $D_1D_2$).
> - Satu frame lengkap berdurasi $20\ \mu\text{s}$ mengangkut 8 bit data ke saluran dengan interval tiap bit hanya $2.5\ \mu\text{s}$.

---

### **4.4 Sistem Transmisi Digital T-1 Carrier dan Hierarki DS-1**

Salah satu implementasi TDM paling monumental dalam sejarah industri telekomunikasi digital dunia adalah sistem **T-1 Carrier** (standar transmisi digital DS-1 di Amerika Utara dan Jepang):

#### **Parameter Operasional Sistem T-1 Carrier:**
- **Jumlah Sambungan Telepon:** Membawa **$24$ sambungan telepon digital** secara simultan.
- **Standar PCM Suara:** Setiap percakapan suara analog telah disampel pada $8000\text{ cuplikan/detik}$ dengan kuantisasi $8\text{ bit}$ per cuplikan ($64\text{ kbps}$ per kanal suara).
- **Aturan Transmisi Frame T-1:**
  - Terdiri dari **$24$ time slots**, di mana setiap slot menampung tepat **$1$ sampel PCM ($8\text{ bit}$)** untuk satu sambungan telepon.
  - Total bit data dalam frame: $24 \times 8 = 192\text{ bit}$.
  - Ditambahkan tepat **$1$ Framing Bit** di permulaan setiap frame untuk sinkronisasi penerima.
  - **Total Ukuran Frame T-1:**
    $$\text{Ukuran Frame T-1} = 1 + (24 \times 8) = 193\text{ bit/frame}$$

![[kdjk-p5-t1-carrier-framing-bit-structure-12.png]]

> [!abstract] Dekonstruksi Struktur Frame T-1 (193 Bit)
> Diagram struktur di atas memperlihatkan susunan frame T-1:
> - Dimulai dengan 1 bit framing sinkronisasi.
> - Diikuti oleh 24 slot byte secara sekuensial (Slot 1 sampai Slot 24).
> - Setiap slot mengangkut 8 bit sampel PCM dari pelanggan yang berbeda.

#### **Kalkulasi Kecepatan Transmisi Standar T-1 / DS-1:**
Karena laju pencuplikan suara adalah $8000\text{ cuplikan/detik}$, maka sistem T-1 harus memancarkan tepat **$8000\text{ frame per detik}$** (durasi frame $T_f = \frac{1}{8000} = 125\ \mu\text{s}$):

$$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/detik} = 1{,}544{,}000\text{ bps} = 1.544\text{ Mbps}$$

Angka **$1.544\text{ Mbps}$** inilah yang didefinisikan sebagai laju standar **Digital Signal 1 (DS-1)**.

#### **Hierarki Transmisi Digital T-Carrier (DS Hierarchy):**

![[kdjk-p5-ds1-hierarchy-t-carrier-system-13.png]]

> [!abstract] Dekonstruksi Hierarki T-Carrier Digital
> Tabel hierarki di atas merangkum tingkatan penskalaan DS:
> - **DS-0:** Kanal dasar $64\text{ kbps}$ (1 kanal suara tunggal).
> - **DS-1 (T-1):** $24$ kanal DS-0 $\implies \mathbf{1.544\text{ Mbps}}$.
> - **DS-2 (T-2):** $4$ kanal DS-1 = $96$ kanal DS-0 $\implies \mathbf{6.312\text{ Mbps}}$.
> - **DS-3 (T-3):** $7$ kanal DS-2 = $28$ kanal DS-1 = $672$ kanal DS-0 $\implies \mathbf{44.736\text{ Mbps}}$.
> - **DS-4 (T-4):** $6$ kanal DS-3 = $4032$ kanal DS-0 $\implies \mathbf{274.176\text{ Mbps}}$.
> 
> *(Catatan Komparasi: Di Eropa dan Indonesia berlaku hierarki E-Carrier: **E-1** membawa 32 time slots $\times$ 64 kbps = $\mathbf{2.048\text{ Mbps}}$, yang terdiri dari 30 kanal suara pengguna + 1 slot sinkronisasi frame + 1 slot pensinyalan kontrol)*.

---

### **4.5 Synchronous TDM vs Statistical TDM (Multiplexing Statistik)**

Perbandingan mendasar antara Synchronous TDM dan Statistical TDM berakar pada sifat lalu lintas data:

![[kdjk-p5-synchronous-vs-statistical-tdm-slots-14.png]]

> [!abstract] Dekonstruksi Alokasi Slot: Synchronous vs Statistical TDM
> Ilustrasi di atas memperlihatkan perbedaan efisiensi dramatis:
> 1. **Synchronous TDM (Kiri):**
>    - Slot waktu dialokasikan secara statis dan kaku untuk setiap terminal masukan ($A, B, C, D$).
>    - Jika terminal B dan C sedang diam (*idle*) tidak mengetik atau mengirim data, slot untuk B dan C **tetap dikirimkan dalam keadaan kosong (*empty slots*)**.
>    - Terjadi pemborosan kapasitas lebar pita saluran yang sangat masif saat melayani lalu lintas komputer yang bersifat *bursty* (tersendat-sendat).
> 2. **Statistical TDM / Asynchronous TDM (Kanan):**
>    - Slot waktu dialokasikan secara **dinamis hanya berdasarkan permintaan (*on-demand*)**.
>    - Multiplexer memantau jalur-jalur input, mengumpulkan data dari terminal yang aktif saja ($A$ dan $D$), dan memadatkan data tersebut ke dalam frame hingga penuh sebelum memancarkannya.
>    - **Alamat Kanal (*Address Overhead*):** Karena posisi slot tidak lagi terikat pada urutan nomor stasiun, setiap potongan data harus menyertakan header alamat pendek (misal `A1`, `D1`) agar demultiplexer di penerima tahu ke terminal mana data harus diserahkan.
>    - **Efisiensi:** Mengeliminasi slot kosong secara total. Laju bit pada link transmisi dapat dirancang jauh lebih rendah dibandingkan jumlah agregat laju bit seluruh terminal masukan, memungkinkan penghematan biaya link yang sangat signifikan!

---

## **5. Jaringan Komunikasi dan Pensaklaran Sirkuit (Circuit Switches)**

### **5.1 Taksonomi Jaringan Komunikasi: Broadcast vs Switched Networks**

Berdasarkan topologi transfer data antar-node ujung, seluruh jaringan komunikasi di dunia dikelompokkan ke dalam dua paradigma besar:

![[kdjk-p5-communication-networks-taxonomy-switched-15.png]]

> [!abstract] Dekonstruksi Taksonomi Jaringan Komunikasi
> 1. **Jaringan Siaran (*Broadcast Networks*):**
>    - Seluruh node ujung berbagi satu media komunikasi fisik bersama yang sama (*shared common channel*).
>    - Setiap transmisi dari satu pemancar akan merambat dan didengar oleh seluruh node lain di jaringan (contoh: siaran TV terestrial, siaran radio FM, jaringan satelit downlink, dan Ethernet hub/bus klasik).
> 2. **Jaringan Tersakelar (*Switched Networks*):**
>    - Terdiri dari kumpulan stasiun ujung (*end nodes*) yang saling terhubung melalui perantara serangkaian node pensaklaran (*switching nodes / switches*).
>    - Data ditransmisikan dari satu node ujung pemancar secara terarah menuju satu (atau lebih) node ujung penerima spesifik melalui rute pensaklaran yang dibentuk di dalam jaringan.

---

### **5.2 Komparasi Paradigma: Circuit Switching vs Packet Switching**

Di dalam jaringan tersakelar (*switched networks*), terdapat dua filosofi arsitektur yang saling bertolak belakang:

![[kdjk-p5-circuit-switching-vs-packet-switching-16.png]]

> [!abstract] Dekonstruksi Paradigma Circuit Switching vs Packet Switching
> Diagram di atas membandingkan alur pengiriman data:
> 1. **Pensaklaran Sirkuit (*Circuit Switching*):**
>    - Membentuk jalur sirkuit fisik terdedikasi (*dedicated path*) end-to-end melintasi sakelar-sakelar jaringan sebelum proses komunikasi data dapat dimulai.
>    - Kapasitas lebar pita saluran dicadangkan secara eksklusif selama panggilan berlangsung.
>    - Karakteristik: Menjamin nol keterlambatan antrean (*zero queuing delay*) dan nol variasi penundaan (*zero jitter*), menjadikannya ideal untuk komunikasi suara telepon tradisional dan ISDN (*Integrated Services Digital Network*). Namun, efisiensinya sangat rendah jika saluran dibiarkan hening.
> 2. **Pensaklaran Paket (*Packet Switching*):**
>    - Data informasi dipecah menjadi unit-unit blok data kecil yang disebut **paket (*packets*)**.
>    - Setiap paket dikirimkan secara independen melintasi jaringan dan bersaing memperebutkan antrean buffer sakelar/router (*store-and-forward*).
>    - Karakteristik: Efisiensi pemanfaatan sumber daya saluran sangat tinggi melalui *statistical multiplexing* dinamis (menjadi fondasi arsitektur seluruh Internet modern). Namun, paket dapat mengalami keterlambatan antrean (*queuing delay*) dan potensi kehilangan (*packet loss*) saat terjadi kongesti.

---

### **5.3 Ragam Pensaklaran Paket: Datagram vs Virtual Circuit**

Jaringan pensaklaran paket (*packet-switched networks*) beroperasi menggunakan dua mekanisme internal yang berbeda:

#### **1. Jaringan Datagram (*Datagram Packet Switching*):**
- Setiap paket (disebut *datagram*) diperlakukan sebagai entitas mandiri yang berdiri sendiri.
- Paket membawa alamat tujuan lengkap di headernya.
- Setiap router/switch memeriksa alamat tujuan paket dan membuat keputusan perutean (*routing decision*) secara independen.
- Paket-paket yang berasal dari pesan yang sama dapat menempuh rute fisik yang berbeda melintasi jaringan dan berpotensi tiba di penerima dalam urutan yang teracak (*out-of-order*).
- Contoh standar: Protokol Internet (IP / IPv4 / IPv6).

![[kdjk-p5-datagram-packet-switching-routing-17.png]]

> [!abstract] Dekonstruksi Pensaklaran Datagram (Figure 7.15)
> Diagram di atas mengilustrasikan transmisi paket datagram:
> - Paket 1 dan Paket 2 dari pengirim yang sama dirutekan secara independen melintasi switch perantara.
> - Paket 1 mengambil rute atas sementara Paket 2 mengambil rute bawah, mencerminkan fleksibilitas perutean dinamis tanpa keterikatan status koneksi.

#### **2. Jaringan Sirkuit Virtual (*Virtual-Circuit Packet Switching*):**
- Sebelum paket pertama dikirim, jaringan terlebih dahulu membentuk rute logis yang disepakati bersama (*pre-established logical path*) dari ujung ke ujung melalui fase call setup.
- Seluruh paket berikutnya akan menyusuri rute yang sama secara berurutan (*in-order delivery*).
- Paket tidak memerlukan header alamat tujuan global yang panjang, melainkan hanya membawa pengenal sirkuit virtual lokal pendek (*Virtual Circuit Identifier* - VCI).
- Contoh standar: X.25, Frame Relay, Asynchronous Transfer Mode (ATM), dan MPLS (*Multi-Protocol Label Switching*).

![[kdjk-p5-virtual-circuit-packet-switching-path-18.png]]

> [!abstract] Dekonstruksi Pensaklaran Sirkuit Virtual (Figure 7.17)
> Diagram di atas membeberkan konsep sirkuit virtual:
> - Seluruh paket mengalir mengikuti jalur yang telah dipetakan sebelumnya.
> - **Mengapa Disebut Sirkuit Virtual (*Virtual Circuit*)?**
>   Karena jalur koneksi tampak seolah-olah seperti sirkuit terdedikasi bagi pengguna, padahal secara fisik seluruh sumber daya jaringan (sakelar, memori buffer antrean, dan saluran kabel) **tetap dibagi pakai (*shared*) secara dinamis oleh paket-paket dari banyak koneksi lain secara bersamaan**, bukan dipesan secara eksklusif untuk satu sambungan tunggal!

---

### **5.4 Arsitektur Sakelar Sirkuit: Space-Division vs Time-Division (TSI)**

Di dalam jaringan pensaklaran sirkuit telepon, terdapat dua teknologi perangkat keras sakelar fundamental:

![[kdjk-p5-circuit-switches-space-division-time-division-19.png]]

> [!abstract] Dekonstruksi Dua Tipe Sakelar Sirkuit
> Diagram di atas menyandingkan dua prinsip implementasi sakelar sirkuit:
> 1. **Sakelar Pembagi Ruang (*Space-Division Switches*):**
>    - Memisahkan jalur-jalur komunikasi secara fisik di dalam ruang dimensi geometris.
>    - **Crossbar Switch:** Matriks kisi sakelar dengan $N$ jalur masukan dan $M$ jalur keluaran. Setiap titik persilangan memiliki sakelar elektronik (*crosspoint*). Untuk menghubungkan $N$ input ke $N$ output, dibutuhkan $N^2$ buah crosspoint. Jika $N = 10{,}000$, maka dibutuhkan $10^8 = 100\text{ juta crosspoints}$ (sangat mahal dan tidak efisien!).
>    - **Multistage Switches (Clos Network):** Mengurangi jumlah crosspoint dengan membagi matriks sakelar menjadi 3 tahap atau lebih (tahap input, tahap tengah, tahap output), memungkinkan pemulihan jalur alternatif (*alternate routing*) dengan biaya jauh lebih hemat.
> 2. **Sakelar Pembagi Waktu (*Time-Division Switches - Time Slot Interchange / TSI*):**
>    - Menghubungkan jalur-jalur komunikasi digital TDM dengan cara menukar posisi slot waktu data.
>    - Menggunakan memori akses acak digital **RAM Buffer**: Slot waktu yang masuk dituliskan ke memori dalam urutan sekuensial ($1, 2, 3, 4$), lalu dibaca keluar dalam urutan slot waktu yang berbeda ($3, 1, 4, 2$) berdasarkan arahan tabel memori kontrol (*Control Memory*).
>    - Data dari slot waktu sumber berhasil dipindahkan ke slot waktu tujuan tanpa memerlukan persilangan kabel fisik!

---

## **6. Jaringan Telepon dan Arsitektur Pensinyalan (Signaling & SS7)**

### **6.1 Tiga Fase Komunikasi Telepon: Setup, Transfer, dan Teardown**

Komunikasi pensaklaran sirkuit telepon konvensional beroperasi menggunakan model berorientasi koneksi (*connection-oriented*) yang wajib melewati tiga fase berurutan:

![[kdjk-p5-telephone-call-setup-transfer-teardown-20.png]]

> [!abstract] Dekonstruksi Tiga Fase Panggilan Telepon
> Diagram waktu di atas memvisualisasikan siklus hidup sebuah panggilan telepon:
> 1. **Fase Pembangunan Panggilan (*Call Setup Phase*):**
>    - Pelanggan mengangkat gagang telepon (*off-hook*), mendengar nada panggil (*dial tone*), dan menekan nomor tujuan (*dialing digits*).
>    - Pesan pensinyalan merambat melintasi sentral-sentral telepon untuk memeriksa ketersediaan rute, mengalokasikan crosspoint sakelar, dan membunyikan bel di telepon penerima (*ringing*).
>    - Fase ini membutuhkan penundaan waktu (*setup delay*).
> 2. **Fase Transfer Data (*Data / Voice Transfer Phase*):**
>    - Penerima mengangkat telepon (*answer*), sirkuit dinyatakan tersambung penuh.
>    - Percakapan suara dua arah mengalir melintasi saluran terdedikasi secara kontinu dengan penundaan rambat murni (*propagation delay*) tanpa ada risiko penundaan antrean paket.
> 3. **Fase Pemutusan Panggilan (*Call Teardown Phase*):**
>    - Salah satu pihak meletakkan gagang telepon (*on-hook*).
>    - Pesan pemutusan dikirimkan ke seluruh sakelar di sepanjang jalur untuk melepaskan alokasi slot waktu dan sakelar agar dapat digunakan kembali oleh panggilan pelanggan lain.

---

### **6.2 Dikotomi Jaringan Pensinyalan (Signaling) vs Jaringan Transpor**

Dalam jaringan telekomunikasi modern, terdapat pemisahan mutlak antara dua jenis jaringan yang beroperasi berdampingan:

![[kdjk-p5-signaling-network-vs-transport-network-21.png]]

> [!abstract] Dekonstruksi Pemisahan Jaringan Pensinyalan vs Jaringan Transpor
> 1. **Jaringan Pensinyalan (*Signaling Network*):**
>    - Jaringan paket digital berkecepatan tinggi yang bertugas mengangkut pesan-pesan kontrol untuk membangun, mengelola, merutekan, dan membubarkan koneksi panggilan.
>    - Menghubungkan komputer-komputer prosesor cerdas yang mengendalikan sentral sakelar telepon (*stored-program control switches*).
>    - Beroperasi secara independen di luar jalur suara (*Common Channel Signaling* - CCS / Out-of-Band Signaling).
> 2. **Jaringan Transpor (*Transport / Bearer Network*):**
>    - Jaringan fisik pipa transmisi (kabel serat optik, T-1, E-1) yang bertugas murni mengalirkan muatan data suara aktual (*voice traffic*) dari percakapan pelanggan.

---

### **6.3 Arsitektur dan Tumpukan Protokol Signaling System 7 (SS7)**

Standar global yang mengatur seluruh jaringan pensinyalan telekomunikasi internasional adalah **Signaling System 7 (SS7)**. SS7 diterapkan pada jaringan telepon PSTN, ISDN, jaringan seluler 2G/3G (GSM/CDMA), dan jaringan cerdas (*Intelligent Network*).

![[kdjk-p5-ss7-architecture-protocol-stack-layers-22.png]]

> [!abstract] Dekonstruksi Tumpukan Protokol Arsitektur SS7
> Diagram arsitektur di atas memetakan lapisan-lapisan SS7 terhadap model referensi OSI:
> 1. **Bagian Transfer Pesan (*Message Transfer Part* - MTP):**
>    - **MTP Level 1 (Lapisan Fisik):** Mendefinisikan antarmuka transmisi fisik digital: E-1 ($2.048\text{ Mbps}$, 32 kanal @ $64\text{ kbps}$), T-1 ($1.544\text{ Mbps}$, 24 kanal @ $64\text{ kbps}$), V.35 ($64\text{ kbps}$), DS-0 ($64\text{ kbps}$), atau DS-0A ($56\text{ kbps}$).
>    - **MTP Level 2 (Lapisan Tautan Data):** Menjamin pengiriman pesan pensinyalan bebas galat antar dua titik pensinyalan yang bertetangga menggunakan pendeteksian CRC dan retransmisi.
>    - **MTP Level 3 (Lapisan Jaringan):** Mengimplementasikan fungsi jaringan paket SS7: perutean pesan pensinyalan (*message routing*), pengalihan link cadangan, dan kendali kongesti jaringan pensinyalan melalui node khusus **Signaling Transfer Points (STP)**.
> 2. **Bagian Pengguna dan Aplikasi Lapisan Atas:**
>    - **ISUP (*ISDN User Part*) / TUP (*Telephone User Part*):** Protokol pensinyalan yang mengeksekusi kontrol panggilan dasar: pembangunan panggilan (*call setup*), manajemen dering (*call progress*), dan pelepasan panggilan (*call release*).
>    - **SCCP (*Signaling Connection Control Part*):** Menyediakan layanan transfer pesan berorientasi koneksi dan nirkoneksi tingkat lanjut. Berfungsi menerjemahkan *Global Title Translation* (GTT) ke dalam pengenal titik pensinyalan tujuan—**berfungsi analogi layaknya sistem DNS di jaringan Internet**!
>    - **TCAP (*Transaction Capabilities Application Part*):** Menyediakan layanan transaksi basis data antar-aplikasi cerdas di jaringan SS7, seperti validasi kartu kredit nirkabel, pelacakan roaming pelanggan seluler (HLR/VLR), layanan SMS, dan pencarian rute nomor bebas pulsa (*toll-free 0800*).

---

## **7. Sistem Seluler dan Evolusi Generasi Nirkabel (From 1G to 5G)**

### **7.1 Arsitektur Jaringan Seluler Konvensional: BS, BSS, MSC, dan PSTN**

Konsep dasar komunikasi seluler adalah memecah wilayah cakupan geografis yang luas ke dalam sel-sel kecil (*cells*) berbentuk heksagonal untuk memungkinkan penggunaan ulang frekuensi radio (*frequency reuse*):

![[kdjk-p5-cellular-system-architecture-bs-msc-pstn-23.png]]

> [!abstract] Dekonstruksi Arsitektur Sistem Seluler
> Diagram di atas menguraikan hierarki komponen jaringan nirkabel seluler:
> 1. **Sel (*Cell*) dan Base Station (BS / BTS):**
>    Setiap sel heksagonal dilayani oleh sebuah stasiun pemancar radio **Base Station (BS / Base Transceiver Station - BTS)** yang berkomunikasi langsung dengan perangkat ponsel pengguna (*Mobile Station* - MS) melalui gelombang radio nirkabel.
> 2. **Base Station Subsystem (BSS):**
>    Kumpulan beberapa Base Station dikendalikan oleh sebuah pengontrol stasiun pangkalan **Base Station Controller (BSC)**. BSS bertanggung jawab atas alokasi frekuensi radio dan proses perpindahan kanal saat pengguna bergerak di dalam area sel (*intra-BSS handover*).
> 3. **Mobile Switching Center (MSC):**
>    BSS dihubungkan ke sentral pensaklaran seluler **Mobile Switching Center (MSC)** melalui link transmisi kabel tetap (*fixed trunks*). MSC bertindak sebagai otak jaringan seluler: mengatur autentikasi pelanggan, mencatat tagihan (*billing*), melacak perpindahan lokasi pengguna antarsel (*handover/handoff*), dan menghubungkan panggilan ke sentral MSC lain atau ke jaringan telepon kabel publik (**PSTN**).

---

### **7.2 Evolusi Seluler: 1G Analog, 2G Digital, hingga 3G Core Network**

Evolusi sistem seluler mencerminkan transformasi berkelanjutan dari transmisi suara analog menuju jaringan data berkecepatan tinggi:
- **Generasi 1G (1980-an):** Komunikasi suara murni analog menggunakan modulasi frekuensi FM (standar AMPS di AS, NMT di Skandinavia, TACS di Inggris). Menggunakan akses ganda FDMA murni; kapasitas sangat terbatas dan rentan penyadapan radio.
- **Generasi 2G (1990-an):** Revolusi suara digital dan pesan teks singkat (SMS) berbasis standar GSM (TDMA) dan IS-95 (CDMA). Memperkenalkan enkripsi digital, kartu SIM, dan layanan data paket dasar GPRS/EDGE ($9.6 - 384\text{ kbps}$).
- **Generasi 3G (2000-an):** Layanan multimedia pita-lebar terpadu (suara dan akses internet cepat) berbasis standar UMTS/WCDMA dan CDMA2000 ($384\text{ kbps} - 21\text{ Mbps}$ dengan HSPA+).

Arsitektur jaringan inti 3G (*3G Core Network*) memisahkan domain pensaklaran suara dan data menjadi dua subsistem paralel:

![[kdjk-p5-3g-core-network-msc-sgsn-ggsn-24.png]]

> [!abstract] Dekonstruksi Arsitektur 3G Core Network: Domain CS vs PS
> Diagram arsitektur di atas merinci 4 fungsi utama jaringan inti 3G:
> 1. **Domain Pensaklaran Sirkuit (*Circuit-Switching Domain* - CS):**
>    Didedikasikan untuk melayani panggilan suara tradisional dengan link terdedikasi:
>    - **MSC (*Mobile Switching Centre*):** Mengelola pensaklaran panggilan sirkuit dan mobilitas pelanggan suara.
>    - **GMSC (*Gateway MSC*):** Bertindak sebagai gerbang perantara penghubung antara jaringan internal seluler dengan jaringan eksternal (PSTN / ISDN).
> 2. **Domain Pensaklaran Paket (*Packet-Switching Domain* - PS):**
>    Didedikasikan untuk transmisi data internet berbasis protokol IP:
>    - **SGSN (*Serving GPRS Support Node*):** Bertanggung jawab melacak lokasi fisik perangkat ponsel di area layanannya, mengelola sesi koneksi data, penagihan data paket, dan penegakan keamanan.
>    - **GGSN (*Gateway GPRS Support Node*):** Bertindak sebagai router berkinerja tinggi yang menghubungkan jaringan seluler UMTS internal dengan jaringan data paket eksternal (Internet publik). Menetapkan alamat IP dinamis ke perangkat pengguna.

---

### **7.3 Arsitektur Jaringan 4G LTE All-IP (Evolved Packet Core)**

Standar **4G LTE (*Long Term Evolution*)** melakukan perombakan revolusioner dengan mengeliminasi domain *circuit-switched* secara total dan beralih ke arsitektur **Jaringan Murni IP (*All-IP Network*)** yang dikenal sebagai **Evolved Packet Core (EPC)**:

![[kdjk-p5-lte-4g-network-architecture-all-ip-25.png]]

> [!abstract] Dekonstruksi Arsitektur Jaringan 4G LTE (All-IP EPC)
> Diagram arsitektur di atas membedah komponen-komponen inti 4G LTE:
> 1. **eNodeB (*Evolved Node B*):**
>    Stasiun pangkalan cerdas 4G yang menggabungkan fungsi BTS dan BSC langsung di menara pemancar, memangkas latensi transmisi antarmuka radio (*air interface latency* $< 10\text{ ms}$).
> 2. **MME (*Mobility Management Entity*):**
>    Node kontrol pensinyalan utama pada bidang kontrol (*Control Plane*). Bertugas mengautentikasi pengguna, melacak lokasi jelajah pengguna saat keadaan siaga (*idle tracking*), mengelola pensinyalan keamanan, dan mengontrol prosedur *handover*.
> 3. **SGW (*Serving Gateway*):**
>    Pintu gerbang pada bidang pengguna (*User Plane*) yang merutekan dan meneruskan paket data IP antara eNodeB dan jaringan inti. Bertindak sebagai jangkar mobilitas lokal (*local mobility anchor*) saat perangkat berpindah antarmenara eNodeB.
> 4. **PGW (*Packet Data Network Gateway* - PDN Gateway):**
>    Pintu gerbang penghubung antara jaringan inti seluler LTE dengan jaringan data luar (Internet publik). Melakukan alokasi alamat IP pelanggan, pemfilteran paket, dan penegakan batas kecepatan QoS.
> 5. **HSS (*Home Subscriber Server*):**
>    Basis data pusat terpadu yang memuat profil langganan, kunci kriptografi otentikasi, dan hak akses layanan dari seluruh pelanggan operator.
> 6. **Layanan Suara VoLTE (*Voice over LTE*):**
>    Karena tidak ada sirkuit suara fisik, percakapan suara dialirkan sebagai paket IP berkecepatan tinggi menggunakan subsistem **IMS (*IP Multimedia Subsystem*)**.

---

### **7.4 Inovasi Fundamental Jaringan 5G (5G Service Enablers)**

Evolusi menuju teknologi **5G (*Fifth Generation*)** dirancang untuk melayani tiga skenario penggunaan global: **eMBB** (*enhanced Mobile Broadband* hingga puluhan Gbps), **URLLC** (*Ultra-Reliable and Low-Latency Communications* dengan latensi $< 1\text{ ms}$ untuk bedah jarak jauh dan mobil otonom), serta **mMTC** (*massive Machine Type Communications* melayani 1 juta perangkat IoT per kilometer persegi).

![[kdjk-p5-5g-service-enablers-mmwave-massive-mimo-26.png]]

> [!abstract] Dekonstruksi Inovasi Pemungkin Layanan 5G (5G Service Enablers)
> Diagram teknologi di atas memetakan inovasi-inovasi pilar 5G:
> 1. **Pita Spektrum Baru (*New Bands vs Legacy Bands*):**
>    - *Legacy Bands ($< 3\text{ GHz}$ dan $700\text{ MHz}$):* Menyediakan jangkauan geografis luas dan daya tembus dinding ruangan yang superior.
>    - *New Bands / mmWave ($24 - 30+\text{ GHz}$):* Membuka spektrum frekuensi raksasa berlebar pita ratusan MHz untuk mencapai laju data multi-gigabit/detik.
> 2. **Sistem mmWave, RFIC, dan Susunan Antena (*Antenna Arrays*):**
>    Karena panjang gelombang milimeter sangat pendek ($\lambda \sim 10\text{ mm}$), puluhan hingga ratusan elemen antena mini dapat dikemas ke dalam satu modul chip semikonduktor RFIC dengan spasi setengah panjang gelombang ($\lambda/2 \approx 5\text{ mm}$), memungkinkan teknologi transmisi berkas terarah adaptif (**Beamforming**).
> 3. **Massive MIMO pada Frekuensi Sub-6 GHz:**
>    Pemanfaatan matriks antena pemancar-penerima skala besar ($64\text{T}64\text{R}$ atau $128\text{T}128\text{R}$) di menara base station untuk memfokuskan energi gelombang langsung ke setiap perangkat pengguna secara terpisah pada frekuensi yang sama (*Spatial Multiplexing*).
> 4. **Pengirisan Jaringan (*Network Slicing*):**
>    Kemampuan membagi satu infrastruktur fisik 5G menjadi beberapa jaringan virtual logis independen dengan karakteristik QoS berbeda (misalnya satu *slice* untuk video streaming 4K bandwidth tinggi, dan satu *slice* terpisah untuk sistem kendali rem mobil otonom berlatensi ultra-rendah).

#### **Mekanisme Akses Jamak: Grant-Based vs Grant-Free Multiple Access**
Untuk memenuhi tuntutan latensi ultra-rendah pada koneksi miliaran sensor IoT, 5G merevolusi prosedur akses radio:

![[kdjk-p5-5g-grant-free-vs-grant-based-access-27.png]]

> [!abstract] Dekonstruksi Prosedur Akses 5G: Grant-Based vs Grant-Free
> Perbandingan pada diagram di atas membeberkan efisiensi prosedur akses:
> 1. **Grant-Based Multiple Access (Prosedur Tradisional 4G):**
>    - Membutuhkan proses jabat tangan (*handshake*) sebanyak **$3 \sim 4\text{ langkah}$**: Perangkat mengirim permintaan alokasi (*Scheduling Request*) $\to$ Base station (eNB) membalas dengan izin transmisi (*Uplink Grant*) $\to$ Perangkat baru mengirimkan data aktual.
>    - Menimbulkan penundaan sinyal kontrol yang tidak efisien saat mengirimkan paket-paket data IoT berukuran kecil.
> 2. **Grant-Free Multiple Access (Inovasi 5G / 1-Step Access):**
>    - Perangkat diizinkan untuk **langsung memancarkan data pada langkah pertama (1 Step)** tanpa perlu menunggu izin transmisi dari base station terlebih dahulu!
>    - Memangkas latensi pensinyalan radio secara instan dan menghemat konsumsi baterai perangkat sensor IoT.

#### **Pengkodean Kanal Modern 5G: LDPC dan Polar Codes**
Untuk mengejar kapasitas kanal teoretis Shannon ($C = W_c \log_2(1+\text{SNR})$), 5G menggantikan kode konvolusional dan kode Turbo lama dengan dua standar pengkodean kelas dunia:

![[kdjk-p5-5g-channel-coding-ldpc-polar-codes-28.png]]

> [!abstract] Dekonstruksi Standar Pengkodean Kanal 5G
> 1. **LDPC (*Low-Density Parity-Check Codes*):**
>    Digunakan untuk **Kanal Data Bidang Pengguna (*User Data Channel*)** pada 5G eMBB. Kode LDPC memiliki struktur matriks paritas jarang (*sparse parity matrix*) yang memungkinkan algoritma penguraian sandi iteratif *Belief Propagation* beroperasi pada kecepatan puluhan gigabit per detik dengan efisiensi mendekati batas Shannon.
> 2. **Polar Codes (Kode Polar):**
>    Dipilih sebagai standar internasional untuk **Kanal Kendali Pensinyalan (*Control Signaling Channel*)** 5G. Kode Polar adalah kelas kode pengoreksi kesalahan pertama dalam sejarah matematika yang terbukti secara matematis mampu mencapai kapasitas kapasitas kanal Shannon secara sempurna melalui fenomena polarisasi kanal (*channel polarization*).

---

### **7.5 Studi Kasus Terapan: Identifikasi Lokasi Seluler (MCC, MNC, LAC, CID)**

Dalam aplikasi praktis telekomunikasi seluler, keberadaan infrastruktur seluler dapat dimanfaatkan sebagai penentu posisi lokasi fisik pengguna tanpa bergantung pada satelit GPS (misalnya di dalam gedung atau terowongan). 

Sebagaimana dibuktikan dalam penelitian terapan Departemen Ilmu Komputer IPB University oleh Chairil Akbar (G64060278) bertajuk *"Penentuan Lokasi Layanan Kesehatan Terdekat Berbasis Cellular Network Identification"*:

![[kdjk-p5-cell-tower-location-identification-mcc-mnc-lac-cid-29.png]]

> [!abstract] Dekonstruksi Hierarki 4 Tingkat Pengenal Menara Seluler (Cell ID)
> Setiap perangkat ponsel cerdas yang terhubung ke jaringan seluler GSM/UMTS/LTE menerima empat parameter kode identifikasi unik dari menara pemancar:
> 1. **MCC (*Mobile Country Code*):**
>    Kode numerik 3-digit yang mengidentifikasi negara asal operator jaringan (misal: **$510$ untuk Indonesia**, $502$ untuk Malaysia, $525$ untuk Singapura). Kode ini bersifat tetap (*fixed code*).
> 2. **MNC (*Mobile Network Code*):**
>    Kode numerik 2 atau 3-digit yang mengidentifikasi penyedia layanan operator seluler di dalam negara tersebut (misal di Indonesia: **$10$ untuk Telkomsel**, **$01$ untuk Indosat Ooredoo**, **$11$ untuk XL Axiata**, **$89$ untuk Tri/3**). Bersifat tetap (*fixed code*).
> 3. **LAC (*Local Area Code*):**
>    Kode bilangan bulat 16-bit ($1 - 65{,}535$) yang mengidentifikasi area wilayah cakupan kumpulan menara pangkalan yang dikendalikan oleh satu unit pengendali BSC/MSC tertentu (misal satu kota atau kecamatan). Parameter ini bersifat dinamis mengikuti pergerakan pengguna.
> 4. **CID (*Cell ID*):**
>    Kode identitas unik bilangan bulat 16-bit (pada 2G/3G) atau 28-bit (pada 4G LTE sebagai *eNodeB Cell Identity*) yang menunjuk secara presisi ke **satu sektor antena menara base station spesifik** yang sedang melayani ponsel.
> 5. **Metode Penentuan Posisi (*Cell Tower Triangulation*):**
>    Dengan mencocokkan kombinasi `(MCC, MNC, LAC, CID)` ke dalam basis data koordinat geografis menara seluler (*Cell Locator Database* seperti Google Geolocation API atau OpenCellID), perangkat lunak aplikasi dapat mengestimasi koordinat garis lintang (*latitude*) dan garis bujur (*longitude*) pengguna secara seketika untuk memetakan fasilitas layanan kesehatan darurat terdekat!

---

## **8. Rangkuman Bab (Chapter Summary)**

### **8.1 Tujuan dan Ruang Lingkup Materi**
Modul perkuliahan **Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (*Transmission Systems and the Telephone Network*)** menyajikan pemahaman arsitektur komprehensif mengenai bagaimana sistem telekomunikasi global mengonsolidasikan, menyakelar, dan mengendalikan aliran transmisi informasi suara dan data:
1. Pemahaman mendalam tentang prinsip kerja, formulasi matematis, dan batasan rekayasa dari tiga metode multiplexing utama: FDM, WDM, dan TDM.
2. Penguasaan kalkulasi numerik pembagian spektrum FDM, kebutuhan pita pengaman (*guard bands*), pembingkaian frame TDM, serta struktur sistem transmisi T-1/DS-1 ($1.544\text{ Mbps}$).
3. Karakterisasi komparatif paradigma pensaklaran sirkuit (*Circuit Switching* berbasis *Space-Division* dan *Time-Division TSI*) versus pensaklaran paket (*Datagram* dan *Virtual Circuit*).
4. Penelaahan tiga fase panggilan telepon terdedikasi (*setup, transfer, teardown*) serta pemisahan arsitektur jaringan pensinyalan Common Channel Signaling SS7 (MTP 1-3, ISUP, SCCP, TCAP) dari jaringan transpor.
5. Analisis komparatif evolusi arsitektur jaringan seluler dari 1G, 2G, 3G (domain CS vs PS), 4G LTE (Evolved Packet Core All-IP), hingga pemungkin teknologi 5G (*mmWave, Massive MIMO, Network Slicing, Grant-Free Access, LDPC/Polar Codes*).
6. Penerapan praktis identifikasi menara seluler (MCC, MNC, LAC, CID) untuk layanan berbasis lokasi.

---

### **8.2 Ringkasan Komprehensif per Subbab**

1. **Konsep Fundamental Multiplexing:** Multiplexing adalah teknik mentransmisikan beberapa sinyal simultan melalui satu media transmisi fisik bersama guna mengoptimalkan pemanfaatan bandwidth dan menekan biaya infrastruktur kabel. Sistem komunikasi digital terpadu memadukan tahap pemformatan data, pencuplikan Nyquist, kuantisasi PCM, modulasi, dan transmisi saluran.
2. **Frequency-Division Multiplexing (FDM):** Beroperasi dengan membagi lebar pita saluran analog menjadi kanal-kanal frekuensi pembawa non-overlapping ($B_{\text{link}} > \sum B_i$). Operator telekomunikasi menyusun hierarki modular *Group* (12 kanal suara, 48 kHz), *Supergroup* (60 kanal, 240 kHz), dan *Mastergroup* (600 kanal, 2.52 MHz). Pita pengaman (*guard bands*) wajib disisipkan di antara kanal untuk mencegah interferensi saluran bertetangga akibat ketidaksempurnaan lereng filter analog riil ($B_{\text{total}} = N \cdot B_{\text{ch}} + (N-1) \cdot B_{\text{guard}}$).
3. **Wavelength-Division Multiplexing (WDM):** Merupakan varian FDM pada frekuensi optik, menggabungkan berkas sinar laser aneka panjang gelombang ($\lambda_1, \dots, \lambda_N$) ke dalam satu inti serat optik silika menggunakan prisma/kisi difraksi optik. Teknologi Dense WDM (DWDM) dengan spasi kanal standar ITU-T ($100/50\text{ GHz}$) mampu menghantarkan hingga 160 kanal panjang gelombang dengan kapasitas multi-terabit/detik.
4. **Time-Division Multiplexing (TDM):** Membagi saluran digital ke dalam slot-slot waktu periodik yang dikelompokkan ke dalam frame TDM ($R_{\text{link}} \ge \sum R_i$). Ketiadaan karakter pembatas menuntut penambahan *framing bit* pada saluran kontrol. Sistem T-1 Carrier mengonsolidasikan 24 kanal suara PCM 64 kbps ditambah 1 framing bit menjadi frame 193-bit berkecepatan standar DS-1 $1.544\text{ Mbps}$. Statistical TDM meningkatkan efisiensi dengan mengalokasikan slot secara dinamis hanya untuk terminal yang aktif.
5. **Jaringan Komunikasi dan Sakelar Sirkuit:** Jaringan tersakelar (*switched networks*) membedakan pensaklaran sirkuit (saluran terdedikasi, bandwidth terjamin, tanpa antrean) dan pensaklaran paket (paket diskret, efisiensi tinggi, rentan delay antrean). Pensaklaran paket terbagi menjadi mode *Datagram* (rute independen) dan *Virtual Circuit* (jalur logis terpetakan, sumber daya fisik tetap dibagi bersama). Sakelar sirkuit direalisasikan melalui *Space-Division* (*Crossbar* matriks $N^2$ crosspoints dan *Multistage Clos*) atau *Time-Division* (*Time Slot Interchange* berbasis penukaran alamat memori RAM).
6. **Jaringan Telepon dan Arsitektur Pensinyalan:** Panggilan telepon sirkuit wajib melewati tiga fase berurutan: *Call Setup*, *Data Transfer*, dan *Call Teardown*. Sistem pensinyalan kontrol dipisahkan dari jaringan transpor suara melalui jaringan Common Channel Signaling. Protokol standar Signaling System 7 (SS7) mendefinisikan tumpukan MTP Level 1-3 untuk transportasi pesan paket andal, ISUP untuk pembentukan panggilan dasar, SCCP untuk penerjemahan alamat global (analog DNS), serta TCAP untuk transaksi basis data cerdas dan roaming.
7. **Sistem Seluler dan Evolusi Generasi Nirkabel:** Menggunakan konsep sel heksagonal dengan Base Station (BS), Base Station Subsystem (BSS), dan Mobile Switching Center (MSC) yang terhubung ke PSTN. Berevolusi dari 1G analog dan 2G digital menuju 3G (domain CS untuk suara dan domain PS berbasis SGSN/GGSN), lalu bermutasi ke 4G LTE murni All-IP (Evolved Packet Core: eNodeB, MME, SGW, PGW, HSS). Teknologi 5G menghadirkan spektrum mmWave 24-30+ GHz, susunan antena beamforming, Massive MIMO sub-6 GHz, Network Slicing, Grant-Free Access (1-step), serta pengkodean kanal kapasitas tinggi LDPC dan Polar Codes. Parameter kode MCC, MNC, LAC, dan CID memungkinkan pelokalan posisi ponsel berbasis menara seluler secara presisi.

---

### **8.3 Poin Kunci dan Formulasi Matematis Inti**

1. **Lebar Pita Total FDM dengan Guard Bands:**
   $$B_{\text{link}} = N \times B_{\text{channel}} + (N - 1) \times B_{\text{guard}} \quad [\text{Hz}]$$
2. **Kapasitas Kanal DS-1 / T-1 Carrier:**
   $$\text{Ukuran Frame T-1} = 1 + (24 \times 8) = 193 \quad [\text{bit/frame}]$$
   $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/detik} = 1{,}544{,}000\text{ bps} = 1.544 \quad [\text{Mbps}]$$
3. **Durasi Frame dan Durasi Bit T-1:**
   $$T_{\text{frame}} = \frac{1}{8000\text{ frame/s}} = 125 \quad [\mu\text{s}], \quad T_{\text{bit}} = \frac{125\ \mu\text{s}}{193\text{ bit}} \approx 0.647 \quad [\mu\text{s}]$$
4. **Relasi Frekuensi dan Panjang Gelombang WDM:**
   $$\lambda = \frac{c}{n \cdot f} \implies c \approx 3 \times 10^8\text{ m/s}$$
5. **Kebutuhan Crosspoint Sakelar Crossbar:**
   $$\text{Total Crosspoints} = N^2$$
6. **Laju Bit Agregat TDM Link:**
   $$R_{\text{link}} = \text{Frame Rate} \times \text{Frame Size} \quad [\text{bps}]$$
7. **Spasi Elemen Antena Array 5G:**
   $$d = \frac{\lambda}{2} = \frac{c}{2f} \quad [\text{meter}]$$

---

### **8.4 Tabel Perbandingan Komprehensif**

#### **Tabel 1: Perbandingan Skema Multiplexing Utama**

| Parameter | Frequency-Division Multiplexing (FDM) | Wavelength-Division Multiplexing (WDM) | Synchronous Time-Division Multiplexing (TDM) | Statistical Time-Division Multiplexing (STDM) |
| :--- | :--- | :--- | :--- | :--- |
| **Domain Pembagian** | Spektrum Frekuensi Radio/Kabel | Spektrum Panjang Gelombang Cahaya | Slot Waktu Transmisi Periodik | Slot Waktu Transmisi Dinamis |
| **Tipe Sinyal Alami**| Analog / Passband | Optik Inframerah | Digital / Baseband | Digital / Baseband |
| **Kebutuhan Fisik** | $B_{\text{link}} > \sum B_{\text{ch}} + (N-1)B_g$| Kisi optik ITU ($100/50\text{ GHz}$ spasi) | $R_{\text{link}} \ge \sum R_{\text{input}}$ | $R_{\text{link}} < \sum R_{\text{peak}}$ (Rata-rata) |
| **Efisiensi Saluran** | Sedang (ada rugi guard band) | Sangat Tinggi (Multi-Terabit) | Rendah pada lalu lintas bursty (slot kosong)| **Sangat Tinggi (Nol slot kosong)** |
| **Kebutuhan Overhead**| Pita Pengaman (*Guard Bands*)| Celah Pemisah Spektral | Bit Sinkronisasi (*Framing Bit*) | **Alamat Pengirim (*Address Header*)** |
| **Aplikasi Standar** | TV Kabel analog, Radio AM/FM | Jaringan Tulang Punggung Serat Optik | T-1 Carrier, E-1 Telco, SONET | Frame Relay, Asynchronous Multiplexers |

#### **Tabel 2: Perbandingan Paradigma Pensaklaran Jaringan**

| Dimensi Rekayasa | Pensaklaran Sirkuit (*Circuit Switching*) | Pensaklaran Paket Datagram (*Datagram Packet*) | Pensaklaran Paket Sirkuit Virtual (*Virtual Circuit*) |
| :--- | :--- | :--- | :--- |
| **Pemesanan Jalur** | Jalur fisik terdedikasi dibentuk di awal | Tidak ada pemesanan jalur (tanpa koneksi) | Jalur logis terpetakan dibentuk di awal |
| **Perutean Data** | Mengikuti jalur fisik sirkuit tetap | Setiap paket dirutekan secara independen | Seluruh paket menyusuri sirkuit virtual yang sama |
| **Pencadangan Sumber Daya**| Sumber daya link dicadangkan penuh (eksklusif) | Tidak ada pencadangan (berbagi dinamis) | Sumber daya dibagi dinamis (*statistical sharing*) |
| **Penundaan (*Delay*)** | Penundaan setup awal, nol penundaan transfer | Tidak ada penundaan setup, ada delay antrean | Penundaan setup awal, ada delay antrean minimal |
| **Urutan Paket Tiba**| Terjamin urut secara kontinu | Berpotensi teracak (*out-of-order*) | Terjamin urut (*in-order delivery*) |
| **Dampak Kegagalan Node**| Panggilan langsung terputus total | Tahan banting (paket mencari rute alternatif) | Sirkuit virtual putus, harus dinegosiasikan ulang|
| **Implementasi Utama** | Jaringan Telepon PSTN, ISDN | Protokol Internet (IP / Internet publik) | X.25, Frame Relay, ATM, MPLS |

#### **Tabel 3: Perbandingan Evolusi Generasi Seluler (1G hingga 5G)**

| Generasi | Teknologi Akses Jamak | Kecepatan Data Tipikal | Layanan Utama | Arsitektur Jaringan Inti (*Core Network*) |
| :--- | :--- | :--- | :--- | :--- |
| **1G** | FDMA Analog (FM) | $\approx 2.4\text{ kbps}$ | Panggilan Suara Analog Murni | Sirkuit Analog Terpusat |
| **2G (GSM)** | TDMA / CDMA Digital | $9.6 - 64\text{ kbps}$ (GPRS $171\text{k}$) | Suara Digital Jernih, SMS, Data Lambat | Circuit-Switched MSC + GPRS Core |
| **3G (UMTS)**| WCDMA / HSPA | $384\text{ kbps} - 21\text{ Mbps}$ | Video Call Dasar, Web Browsing Seluler | Domain CS (MSC) + Domain PS (SGSN/GGSN) |
| **4G (LTE)** | OFDMA (Downlink) / SC-FDMA | $100\text{ Mbps} - 1\text{ Gbps}$ | Video Streaming Full HD, Game Online | **All-IP Network (EPC: MME, SGW, PGW, HSS)** |
| **5G (NR)** | OFDMA Skalabel + Beamforming | $1 - 20\text{ Gbps}$ (Latensi $< 1\text{ ms}$) | eMBB, Mobil Otonom (URLLC), Miliaran IoT | **Service-Based All-IP Architecture (SBA)** |

#### **Tabel 4: Perbandingan Inovasi Akses & Pengkodean Seluler (4G vs 5G)**

| Fitur Teknologi | Arsitektur 4G LTE | Inovasi 5G New Radio (NR) | Keuntungan Terobosan 5G |
| :--- | :--- | :--- | :--- |
| **Spektrum Frekuensi** | Sub-3 GHz | Sub-6 GHz + mmWave ($24-30+\text{ GHz}$) | Ketersediaan lebar pita pita-lebar multi-gigabit |
| **Dimensi MIMO** | $2 \times 2$ hingga $8 \times 8$ MIMO | **Massive MIMO ($64\text{T}64\text{R}$ s.d. $128\text{T}128\text{R}$)** | Efisiensi spektral spasial dan penguatan sinyal terarah |
| **Prosedur Akses Jamak**| **Grant-Based ($3 \sim 4\text{ langkah}$ jabat tangan)**| **Grant-Free Access (1-Langkah Transmisi Langsung)** | Memangkas latensi sinyal dan baterai sensor IoT |
| **Pengkodean Kanal Data**| Turbo Codes | **LDPC (*Low-Density Parity-Check Codes*)** | Dekode sangat cepat pada throughput gigabit |
| **Pengkodean Kanal Kontrol**| Tail-Biting Convolutional Codes | **Polar Codes** | Secara matematis mencapai batas kapasitas Shannon |

---

### **8.5 Kesimpulan Bab**
Sistem transmisi dan jaringan telepon merupakan pondasi rekayasa yang memungkinkan miliaran percakapan suara dan aliran data mengalir melintasi dunia secara terorganisir. Melalui FDM, WDM, dan TDM, saluran fisik berkapasitas besar dapat dibagi secara adil dan efisien. Di pusat jaringan, sakelar pembagi ruang dan waktu mengalihkan koneksi secara seketika di bawah kendali jaringan pensinyalan cerdas Common Channel Signaling SS7. Fondasi sirkuit dan paket ini kemudian bermutasi secara luar biasa dalam sistem seluler nirkabel—bertransformasi dari arsitektur terpisah 1G/2G/3G menjadi jaringan murni paket All-IP pada 4G LTE, dan akhirnya memuncak pada teknologi 5G yang memadukan gelombang milimeter mmWave, Massive MIMO, Network Slicing, Grant-Free Access, serta pengkodean mutakhir LDPC dan Polar Codes untuk merealisasikan konektivitas global berlatensi sub-milidetik.

---

## **9. Peta Konsep (Concept Map)**

```mermaid
mindmap
  root((Sistem Transmisi Jaringan Telepon))
    Konsep Dasar Multiplexing
      Pendorong Ekonomi Jaringan
        Efisiensi Sumber Daya Lebar Pita
        Penghematan Biaya Penggelaran Kabel
      Kategori Utama Multiplexing
        Pembagian Frekuensi Analog FDM
        Pembagian Panjang Gelombang WDM
        Pembagian Slot Waktu Digital TDM
    Frequency Division Multiplexing
      Prinsip dan Arsitektur FDM
        Modulasi Frekuensi Pembawa Berbeda
        Penjumlahan Analog Pemancar
        Filter Pita Lewat Demultiplexer
      Hierarki Telekomunikasi FDM
        Kanal Suara Empat Kilohertz
        Grup Dua Belas Kanal Suara
        Supergrup Enam Puluh Kanal
        Mastergrup Enam Ratus Kanal
      Fungsi Pita Pengaman
        Pencegahan Interferensi Kanal Bertetangga
        Formulasi Perhitungan Lebar Pita
    Wavelength Division Multiplexing
      Prinsip Optik WDM
        Varian FDM Spektrum Cahaya
        Perambatan Multi Laser Satu Serat
        Pemisahan Berkas Pembiasan Prisma
      Kapasitas Ekstrem DWDM
        Kisi Standar Frekuensi Optik
        Throughput Agregat Multi Terabit
    Time Division Multiplexing
      Prinsip Slot Waktu TDM
        Pembagian Waktu Giliran Transmisi
        Mekanisme Komutator Sakelar Putar
      Pembingkaian dan Sinkronisasi
        Penambahan Bit Kontrol Framing
        Pola Bit Pengenal Sinkronisasi
      Sistem Digital T1 Carrier
        Konsolidasi Dua Puluh Empat Kanal
        Struktur Frame Seratus Sembilan Puluh Tiga
        Kecepatan Transmisi DS1 Standar
      Variasi Sinkron dan Statistik
        Pemborosan Slot Kosong Sinkron
        Alokasi Dinamis Berdasarkan Permintaan
    Jaringan Pensaklaran Sirkuit
      Taksonomi Jaringan Komunikasi
        Jaringan Siaran Kanal Bersama
        Jaringan Tersakelar Titik Ke Titik
      Komparasi Paradigma Pensaklaran
        Sirkuit Terdedikasi Garansi Bandwidth
        Pensaklaran Paket Fleksibel Dinamis
        Paket Datagram Rute Independen
        Sirkuit Virtual Berbagi Sumber Daya
      Arsitektur Sakelar Sirkuit
        Pembagi Ruang Matriks Crossbar
        Struktur Sakelar Bertingkat Clos
        Pembagi Waktu Memori RAM TSI
    Jaringan Telepon dan Pensinyalan
      Tiga Fase Komunikasi Telepon
        Fase Pembangunan Sirkuit Awal
        Fase Transfer Percakapan Suara
        Fase Pelepasan Pemutusan Sirkuit
      Pemisahan Jaringan Pensinyalan
        Jaringan Pensinyalan Kontrol Paket
        Jaringan Transpor Pembawa Muatan
      Arsitektur Protokol SS7
        Lapisan Transport Pesan MTP
        Kontrol Panggilan Dasar ISUP
        Penerjemahan Alamat Global SCCP
        Transaksi Basis Data Cerdas TCAP
    Sistem Seluler dan Evolusi Nirkabel
      Arsitektur Seluler Dasar
        Stasiun Pangkalan Base Station
        Subsistem Pangkalan BSS dan BSC
        Sentral Pensaklaran Bergerak MSC
      Evolusi Generasi Seluler
        Generasi Satu Suara Analog
        Generasi Dua Digital dan SMS
        Generasi Tiga Domain CS dan PS
        Generasi Empat LTE Murni IP
      Inovasi Pemungkin Layanan Lima G
        Spektrum Frekuensi Gelombang Milimeter
        Matriks Antena Skala Besar MIMO
        Pengirisan Jaringan Virtual Logis
        Akses Bebas Izin Transmisi Langsung
        Pengkodean Kanal Canggih LDPC Polar
      Identifikasi Lokasi Seluler
        Kode Negara Seluler MCC
        Kode Operator Jaringan MNC
        Kode Wilayah Lokal LAC
        Pengenal Unik Menara CID
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Sistem Transmisi Jaringan Telepon (*Transmission Systems and the Telephone Network*)** sebagai tema inti modul perkuliahan.
> - **Cabang Utama (Level 1):** Mengurai 7 pilar sistemik: (1) Konsep Dasar Multiplexing, (2) Frequency Division Multiplexing, (3) Wavelength Division Multiplexing, (4) Time Division Multiplexing, (5) Jaringan Pensaklaran Sirkuit, (6) Jaringan Telepon dan Pensinyalan, serta (7) Sistem Seluler dan Evolusi Nirkabel.
> - **Cabang Rincian (Level 2 & Level 3):** Membedah mekanisme teknis, arsitektur perangkat keras sakelar, hierarki standar industri telekomunikasi, dan evolusi protokol nirkabel modern secara bertingkat.

---

## **10. Tag dan Link Terkait**

#komunikasi-data #sistem-transmisi #jaringan-telepon #multiplexing #fdm #wdm #tdm #t1-carrier #circuit-switching #packet-switching #ss7 #cellular-network #4g-lte #5g-nr #semester-5 #ipb-university

- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data (Bagian 1)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data (Bagian 2)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)|Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)]]
- [[K1-K7|Catatan Sistem Informasi]]
- [[AI|Catatan Kecerdasan Artifisial]]

---

# **📚 Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan keenam ini membedah arsitektur **Protokol Peer-to-Peer dan Model Layanan (*Peer-to-Peer Protocols & Service Models*)** merujuk pada silabus Departemen Ilmu Komputer IPB University dan karya standar Alberto Leon-Garcia & Indra Widjaja (Chapter 5 Bagian I). Pembahasan berfokus pada mekanisme interaksi entitas sejajar antarlapisan protokol, dekonstruksi dikotomi layanan berorientasi koneksi (*connection-oriented*) versus tanpa koneksi (*connectionless*), struktur segmentasi dan pemblokiran data, serta perdebatan arsitektur kendali kesalahan *End-to-End* versus *Hop-by-Hop*. Bagian inti mengkaji formalisasi matematika keluarga protokol **Automatic Repeat Request (ARQ)**—mencakup *Stop-and-Wait*, *Go-Back-N*, dan *Selective Repeat*—melalui penurunan eksak efisiensi transmisi ($\eta$), analisis dampak *Delay-Bandwidth Product*, batasan ukuran jendela penomoran urut ($W_s \le 2^m - 1$ dan $W_s + W_r \le 2^m$), serta kepekaan terhadap laju galat bit (*Bit Error Rate*). Modul ini diakhiri dengan eksplorasi mendalam fungsi-fungsi adaptasi sistemik: pengendalian aliran (*Pacing & Window Flow Control*), pemulihan pewaktuan sinyal isokron (*Timing Recovery & Playout Buffer*), serta implementasi riil pada **TCP Reliable Stream Service** yang mencakup jabat tangan 3-arah (*three-way handshake*), pembongkaran koneksi teratur (*graceful close*), jendela penerima teriklankan ($W_A$), dan algoritma estimasi batas waktu retransmisi adaptif Jacobson.

---

## **📑 Daftar Isi**

- [[#1. Protokol Peer-to-Peer dan Model-model Layanan|1. Protokol Peer-to-Peer dan Model-model Layanan]]
  - [[#1.1 Konsep Fundamental Entitas Peer-to-Peer dan Hubungan SDU-PDU|1.1 Konsep Fundamental Entitas Peer-to-Peer dan Hubungan SDU-PDU]]
  - [[#1.2 Taksonomi Model Layanan: Connection-Oriented vs Connectionless|1.2 Taksonomi Model Layanan: Connection-Oriented vs Connectionless]]
  - [[#1.3 Karakteristik dan Batasan Ukuran serta Struktur Pesan|1.3 Karakteristik dan Batasan Ukuran serta Struktur Pesan]]
  - [[#1.4 Mekanisme Segmentasi-Reassembly dan Pemblokiran-Unblocking|1.4 Mekanisme Segmentasi-Reassembly dan Pemblokiran-Unblocking]]
  - [[#1.5 Analisis Komparatif: Pengendalian Kesalahan End-to-End vs Hop-by-Hop|1.5 Analisis Komparatif: Pengendalian Kesalahan End-to-End vs Hop-by-Hop]]
- [[#2. Protokol Automatic Repeat Request (ARQ) dan Keandalan Data|2. Protokol Automatic Repeat Request (ARQ) dan Keandalan Data]]
  - [[#2.1 Hakikat dan Elemen Fundamental Sistem ARQ|2.1 Hakikat dan Elemen Fundamental Sistem ARQ]]
  - [[#2.2 Protokol Stop-and-Wait ARQ|2.2 Protokol Stop-and-Wait ARQ]]
    - [[#2.2.1 Prinsip Operasi dan Kebutuhan Nomor Urut Frame serta ACK|2.2.1 Prinsip Operasi dan Kebutuhan Nomor Urut Frame serta ACK]]
    - [[#2.2.2 Kecukupan Penomoran Urut 1-Bit Modulo 2 dan Mesin Status Global|2.2.2 Kecukupan Penomoran Urut 1-Bit Modulo 2 dan Mesin Status Global]]
    - [[#2.2.3 Pemodelan Waktu Siklus dan Penurunan Rumus Efisiensi Stop-and-Wait|2.2.3 Pemodelan Waktu Siklus dan Penurunan Rumus Efisiensi Stop-and-Wait]]
    - [[#2.2.4 Dampak Delay-Bandwidth Product dan Bit Error Rate (BER)|2.2.4 Dampak Delay-Bandwidth Product dan Bit Error Rate (BER)]]
  - [[#2.3 Protokol Go-Back-N ARQ|2.3 Protokol Go-Back-N ARQ]]
    - [[#2.3.1 Prinsip Pipelining dan Konsep Jendela Geser (Sliding Window)|2.3.1 Prinsip Pipelining dan Konsep Jendela Geser (Sliding Window)]]
    - [[#2.3.2 Pembuktian Batas Maksimum Jendela Pengirim Ws = 2^m - 1|2.3.2 Pembuktian Batas Maksimum Jendela Pengirim Ws = 2^m - 1]]
    - [[#2.3.3 ACK Piggybacking, Nilai Timeout, dan Penurunan Efisiensi GBN|2.3.3 ACK Piggybacking, Nilai Timeout, dan Penurunan Efisiensi GBN]]
  - [[#2.4 Protokol Selective Repeat ARQ|2.4 Protokol Selective Repeat ARQ]]
    - [[#2.4.1 Retransmisi Selektif, Sinyal NAK, dan Penyanggaan Out-of-Sequence|2.4.1 Retransmisi Selektif, Sinyal NAK, dan Penyanggaan Out-of-Sequence]]
    - [[#2.4.2 Pembuktian Teorema Batas Ukuran Jendela Ws + Wr <= 2^m|2.4.2 Pembuktian Teorema Batas Ukuran Jendela Ws + Wr <= 2^m]]
    - [[#2.4.3 Penurunan Rumus Efisiensi Selective Repeat|2.4.3 Penurunan Rumus Efisiensi Selective Repeat]]
  - [[#2.5 Sintesis dan Komparasi Asimtotik Efisiensi Ketiga Protokol ARQ|2.5 Sintesis dan Komparasi Asimtotik Efisiensi Ketiga Protokol ARQ]]
- [[#3. Fungsi-fungsi Adaptasi Sistemik Jaringan|3. Fungsi-fungsi Adaptasi Sistemik Jaringan]]
  - [[#3.1 Pengendalian Aliran (Pacing and Flow Control)|3.1 Pengendalian Aliran (Pacing and Flow Control)]]
    - [[#3.1.1 Dinamika Buffer Overflow dan Skema X-ON / X-OFF|3.1.1 Dinamika Buffer Overflow dan Skema X-ON / X-OFF]]
    - [[#3.1.2 Pengendalian Aliran Berbasis Jendela dan Pengembalian Izin (Permits)|3.1.2 Pengendalian Aliran Berbasis Jendela dan Pengembalian Izin (Permits)]]
  - [[#3.2 Pemulihan Pewaktuan Sinyal Isokron (Timing Recovery)|3.2 Pemulihan Pewaktuan Sinyal Isokron (Timing Recovery)]]
    - [[#3.2.1 Layanan Sinkron, Delay Variabel, dan Peran Playout Buffer|3.2.1 Layanan Sinkron, Delay Variabel, dan Peran Playout Buffer]]
    - [[#3.2.2 Masalah Desinkronisasi Detak: Starvation vs Overflow|3.2.2 Masalah Desinkronisasi Detak: Starvation vs Overflow]]
    - [[#3.2.3 Arsitektur Pemulihan Jam Lokal dan Sinkronisasi Jam Bersama (SONET/GPS)|3.2.3 Arsitektur Pemulihan Jam Lokal dan Sinkronisasi Jam Bersama (SONET/GPS)]]
    - [[#3.2.4 Protokol Transportasi Waktu-Nyata (Real-Time Protocol / RTP)|3.2.4 Protokol Transportasi Waktu-Nyata (Real-Time Protocol / RTP)]]
  - [[#3.3 Layanan Aliran Andal dan Pengendalian Aliran TCP (TCP Reliable Stream Service)|3.3 Layanan Aliran Andal dan Pengendalian Aliran TCP (TCP Reliable Stream Service)]]
    - [[#3.3.1 Paradigma Byte Stream melalui Antarmuka Soket Sistem Operasi|3.3.1 Paradigma Byte Stream melalui Antarmuka Soket Sistem Operasi]]
    - [[#3.3.2 Adaptasi Selective Repeat dan Struktur Variabel Jendela TCP|3.3.2 Adaptasi Selective Repeat dan Struktur Variabel Jendela TCP]]
    - [[#3.3.3 Siklus Tiga Fase Koneksi TCP dan Analisis Paket Ethereal Riil|3.3.3 Siklus Tiga Fase Koneksi TCP dan Analisis Paket Ethereal Riil]]
    - [[#3.3.4 Pengendalian Aliran Jendela Teriklankan (Advertised Window Flow Control)|3.3.4 Pengendalian Aliran Jendela Teriklankan (Advertised Window Flow Control)]]
    - [[#3.3.5 Estimasi Adaptif RTT dan Penentuan Batas Waktu Retransmisi (RTO)|3.3.5 Estimasi Adaptif RTT dan Penentuan Batas Waktu Retransmisi (RTO)]]
- [[#4. Rangkuman Bab|4. Rangkuman Bab]]
- [[#5. Peta Konsep|5. Peta Konsep]]
- [[#6. Tag dan Link Terkait|6. Tag dan Link Terkait]]

---

## **1. Protokol Peer-to-Peer dan Model-model Layanan**

### **1.1 Konsep Fundamental Entitas Peer-to-Peer dan Hubungan SDU-PDU**

Dalam model arsitektur jaringan berlapis, komunikasi logis berlangsung secara horizontal antara dua entitas yang berada pada tingkatan hierarki yang setara (*peer processes*). Entitas lapisan-$n$ pada sistem transmisi lokal mengeksekusi algoritma protokol lapisan-$n$ guna menyediakan layanan transfer informasi kepada entitas lapisan di atasnya, yaitu lapisan-$(n+1)$. 

![[kdjk-p6-peer-to-peer-sdu-pdu-model-01.png]]

> [!info] Dekonstruksi Analitis Diagram Blok Entitas Peer-to-Peer
> - **Entitas Lapisan-$(n+1)$:** Merupakan konsumen layanan. Lapisan ini memanggil antarmuka layanan (*Service Access Point / SAP*) lapisan-$n$ dan menyerahkan unit data yang disebut **Service Data Unit (SDU)**.
> - **Entitas Lapisan-$n$:** Menerima SDU dari lapisan-$(n+1)$, membungkusnya (*encapsulation*) dengan menambahkan tajuk kendali (*header*) atau ekor (*trailer*) protokol lapisan-$n$, menghasilkan **Protocol Data Unit (PDU)**.
> - **Pertukaran PDU:** Entitas peer lapisan-$n$ di pemancar dan penerima saling bertukar PDU melalui fasilitas transmisi lapisan-$(n-1)$.
> - **Penyerahan Akhir:** Setelah PDU diterima oleh peer lapisan-$n$ tujuan, informasi kendali lapisan-$n$ diproses dan dilepaskan (*decapsulation*), kemudian SDU asli diserahkan secara utuh kepada entitas lapisan-$(n+1)$ penerima.

Secara formal, relasi ukuran data antara SDU dan PDU dapat dirumuskan sebagai:

$$\text{Panjang PDU}_n = \text{Panjang SDU}_{n+1} + \text{Panjang Header}_n + \text{Panjang Trailer}_n$$

Rincian variabel dan interpretasi fisis:
- $\text{Panjang PDU}_n$: Total muatan data biner yang ditransmisikan oleh protokol lapisan-$n$ ke lapisan bawahnya.
- $\text{Panjang SDU}_{n+1}$: Ukuran data murni pengguna yang diteruskan oleh lapisan di atasnya tanpa modifikasi struktur internal.
- $\text{Panjang Header}_n$ & $\text{Trailer}_n$: Beban *overhead* kendali yang memuat informasi sinkronisasi, alamat stasiun, nomor urut (*sequence number*), bendera kontrol (*control flags*), dan kode deteksi galat (*Frame Check Sequence / FCS*).

---

### **1.2 Taksonomi Model Layanan: Connection-Oriented vs Connectionless**

Model layanan (*service model*) mendefinisikan spesifikasi fungsional dan jaminan transfer informasi yang diberikan oleh lapisan-$n$ kepada lapisan-$(n+1)$. Pembedaan paling mendasar dalam rekayasa protokol telekomunikasi adalah dikotomi antara **Layanan Berorientasi Koneksi (*Connection-Oriented*)** dan **Layanan Tanpa Koneksi (*Connectionless*)**.

#### **A. Layanan Berorientasi Koneksi (Connection-Oriented Transfer Service)**

Layanan ini mengadopsi metafora sistem telepon konvensional, di mana sebuah jalur komunikasi logis harus dibentuk secara eksplisit sebelum data pertama dapat dikirimkan.

![[kdjk-p6-connection-oriented-transfer-service-02.png]]

> [!info] Tiga Fase Siklus Layanan Berorientasi Koneksi
> 1. **Fase Pembentukan Koneksi (*Connection Establishment Phase*):** Entitas peer lapisan-$(n+1)$ mengirim permintaan pembentukan saluran. Protokol lapisan-$n$ menegosiasikan parameter awal sistem (seperti ukuran jendela buffer, ukuran segmen maksimum / MSS, dan nomor urut awal) serta mengalokasikan sumber daya komputasi fisik (alokasi memori buffer pengirim dan penerima).
> 2. **Fase Transfer Pesan (*Message Transfer Phase*):** SDU dialirkan secara teratur melalui pipa logis yang telah terbentuk dengan jaminan urutan (*sequencing*), kendali aliran (*flow control*), dan pemulihan kesalahan (*error recovery*).
> 3. **Fase Pemutusan Koneksi (*Disconnect / Release Phase*):** Saluran logis ditutup dan seluruh alokasi memori buffer dibebaskan kembali ke sistem operasi. Contoh protokol: **TCP** pada transport layer dan **PPP / HDLC** pada data link layer.

#### **B. Layanan Tanpa Koneksi (Connectionless Transfer Service)**

Layanan ini mengadopsi metafora sistem pos kilat surat kabar, di mana setiap unit data diperlakukan sebagai entitas independen (*datagram*).

![[kdjk-p6-connectionless-transfer-service-03.png]]

> [!info] Karakteristik Layanan Tanpa Koneksi
> - **Nol Overhead Inisialisasi:** Tidak memerlukan fase *handshake* pembentukan koneksi; entitas pengirim dapat langsung mentransmisikan SDU begitu aplikasi memintanya.
> - **Kemandirian Paket (*Autonomous Routing*):** Setiap paket data membawa informasi alamat sumber dan tujuan yang lengkap (*full global addressing*) pada header-nya, sehingga dapat menempuh rute jaringan yang berbeda-beda.
> - **Sifat *Best-Effort*:** Jaringan tidak menjamin keteraturan urutan kedatangan paket (*packet reordering*), tidak menjamin pencegahan duplikasi, dan tidak memberikan garansi pemulihan saat paket hilang. Contoh protokol: **UDP** dan **IP**.

Tabel berikut menyajikan perbandingan analitis antara kedua paradigma layanan:

| Parameter Evaluasi | Model Berorientasi Koneksi (*Connection-Oriented*) | Model Tanpa Koneksi (*Connectionless*) |
| :--- | :--- | :--- |
| **Tahap Inisialisasi** | Wajib melalui *handshake* awal (3-arah) | Tidak ada inisialisasi; transmisi seketika |
| **Alokasi Sumber Daya** | Memori buffer dan status variabel dialokasikan di awal | Tidak ada reservasi sumber daya penyangga |
| **Struktur Header PDU** | Ringkas (hanya nomor port dan nomor urut lokal) | Panjang (wajib menyertakan alamat global lengkap) |
| **Penanganan Urutan** | Terjamin tiba berurutan (*in-sequence delivery*) | Paket dapat tiba acak di luar urutan (*out-of-order*) |
| **Latensi Pengiriman Awal**| Tinggi (terbebani durasi pembentukan sirkuit RTT) | Sangat rendah (paket perdana langsung meluncur) |
| **Sensitivitas Jalur** | Rentan putus jika simpul perantara mengalami kegagalan | Sangat tangguh; paket otomatis memutar mencari rute lain |

---

### **1.3 Karakteristik dan Batasan Ukuran serta Struktur Pesan**

Setiap model layanan memberlakukan batasan struktural terhadap jenis data yang diterimanya dari lapisan aplikasi:
1. **Bit Tunggal (*Single Bit*):** Transmisi data serial biner mentah pada lapisan fisik tanpa agregasi struktur.
2. **Blok Bita (*Block of Bytes*):** Unit data berukuran diskret dengan batas-batas yang terdefinisi kaku (misalnya paket surat suara / *voice mail* yang disimpan sebagai berkas rekaman utuh).
3. **Aliran Bita (*Byte Stream*):** Rangkaian bita kontinu tak terputus tanpa pembatas pesan eksplisit, sebagaimana dijumpai pada transmisi sampel digital percakapan telepon ($1\text{ bita}$ tiap $125\ \mu\text{s}$).

![[kdjk-p6-message-size-structure-04.png]]

> [!info] Dekonstruksi Visual Struktur Pesan
> - **Panel (a) Voice Mail:** Menunjukkan transmisi pesan berskala besar di mana seluruh sampel suara diagregasikan ke dalam satu pesan tunggal panjang ($1\text{ voice mail} = 1\text{ long message}$).
> - **Panel (b) Voice Call:** Menunjukkan transmisi panggilan suara waktu-nyata di mana sistem memproses informasi secara granular sebagai rangkaian aliran pesan bita demi bita sekuensial ($1\text{ call} = \text{sequence of 1-byte messages}$).

---

### **1.4 Mekanisme Segmentasi-Reassembly dan Pemblokiran-Unblocking**

Karena protokol lapisan-$n$ memiliki batas ukuran muatan transmisi maksimum (*Maximum Transmission Unit / MTU*), protokol harus mampu mengadaptasi ukuran pesan sembarang (*arbitrary message size*) dari lapisan atas melalui dua mekanisme komplementer:

![[kdjk-p6-segmentation-blocking-reassembly-05.png]]

> [!info] Dekonstruksi Mekanisme Adaptasi Ukuran
> 1. **Segmentasi & Reassembly (*Segmentation & Reassembly*):** Jika entitas lapisan-$(n+1)$ menyerahkan SDU yang ukurannya melampaui kapasitas MTU lapisan-$n$, lapisan-$n$ memecah pesan panjang tersebut menjadi $k$ blok data lebih kecil (*segments/fragments*). Di sisi penerima, entitas peer lapisan-$n$ mengumpulkan dan merangkai kembali seluruh fragmen ke dalam urutan yang tepat sebelum diserahkan ke lapisan-$(n+1)$.
> 2. **Pemblokiran & Unblocking (*Blocking & Unblocking*):** Sebaliknya, jika aplikasi menghasilkan pesan-pesan yang teramat singkat (misalnya ketukan tombol terminal interaktif 1 bita), mengirimkan setiap bita dalam PDU terpisah akan memicu inefisiensi akibat dominasi overhead header. Mekanisme pemblokiran menggabungkan beberapa pesan pendek ke dalam satu blok PDU besar sebelum ditransmisikan, dan memisahkannya kembali di stasiun tujuan.

---

### **1.5 Analisis Komparatif: Pengendalian Kesalahan End-to-End vs Hop-by-Hop**

Salah satu keputusan perancangan arsitektur terpenting dalam jaringan komunikasi data adalah menentukan lokasi implementasi fungsi pengendalian kesalahan (*Error Control*) dan pengendalian aliran (*Flow Control*): apakah dijalankan pada setiap lompatan fisik (*Hop-by-Hop*) atau hanya di simpul ujung komunikasi (*End-to-End*).

#### **A. Pengendalian Kesalahan pada Data Link Layer (Hop-by-Hop)**

Lapisan Data Link beroperasi di atas media transmisi fisik langsung yang menghubungkan dua sistem bertetangga (*wire-like, directly-connected*).

![[kdjk-p6-error-control-data-link-layer-06.png]]

> [!info] Dinamika Error Control Data Link
> Karena media fisik berupa kabel langsung point-to-point, frame data dapat mengalami kerusakan bit (*corrupted*) akibat derau atau hilang (*lost*), namun frame yang berhasil diterima dijamin **selalu tiba berurutan** (*arrive in order*). Pendeteksian galat via CRC dan retransmisi lokal memastikan transfer paket antarsimpul bertetangga bebas kesalahan.

#### **B. Pengendalian Kesalahan pada Transport Layer (End-to-End)**

Sebaliknya, protokol lapisan transport (seperti TCP) beroperasi di stasiun ujung (*End Systems*) melintasi jaringan *mesh* perantara multi-lompatan yang heterogen dan tidak andal.

![[kdjk-p6-error-control-transport-layer-07.png]]
![[kdjk-p6-multihop-network-error-control-08.png]]

> [!info] Kompleksitas Error Control Transport Layer
> Di dalam jaringan paket multi-hop, paket-paket data dapat menempuh jalur (*path*) yang berlainan akibat perutean dinamis. Akibatnya, segmen transport dapat mengalami penundaan antrean ekstrem (*long delays*), hilang akibat luapan buffer router (*packet drops*), atau **tiba di luar urutan aslinya (*arrive out-of-order*)**. Oleh karena itu, protokol kendali kesalahan ujung-ke-ujung menuntut mekanisme penomoran urut mutlak dan penyangga memori yang jauh lebih canggih.

#### **C. Rasional Pemilihan Pendekatan End-to-End**

![[kdjk-p6-end-to-end-vs-hop-by-hop-09.png]]

> [!important] Prinsip Argumen End-to-End (Saltzer et al.)
> - **Hop-by-Hop Tidak Menjamin Keandalan Ujung-ke-Ujung:** Sekalipun setiap link fisik menjamin transmisi bebas galat, paket tetap dapat rusak di memori internal router perantara (*router memory corruption*) atau dibuang saat terjadi kemacetan antrean sistem operasi router. Dengan demikian, verifikasi ujung-ke-ujung tetap mutlak diperlukan.
> - **Skalabilitas dan Kesederhanaan Inti Jaringan:** Menerapkan kendali kesalahan hop-by-hop di setiap router perantara membebani prosesor router dan membatasi throughput jaringan global. Mendorong kompleksitas kendali ke stasiun tepi (*smart edges*) dan mempertahankan inti jaringan tetap sederhana (*dumb and fast core*) memungkinkan Internet berkembang hingga skala raksasa.
> - **Kelebihan Hop-by-Hop:** Satu-satunya keunggulan hop-by-hop adalah pemulihan kesalahan lokal yang lebih cepat (*faster recovery*), yang sangat krusial pada media transmisi dengan tingkat kesalahan inheren tinggi, seperti link satelit atau tautan nirkabel (*wireless links*).

---

## **2. Protokol Automatic Repeat Request (ARQ) dan Keandalan Data**

### **2.1 Hakikat dan Elemen Fundamental Sistem ARQ**

> [!info] Definisi Protokol ARQ
> **Automatic Repeat Request (ARQ)** adalah kelas protokol transfer data andal yang menggabungkan deteksi kesalahan dan transmisi ulang secara otomatis guna menjamin aliran paket informasi terkirim secara lengkap, berurutan, bebas kesalahan, dan bebas duplikasi melintasi kanal komunikasi yang bising.

Sistem ARQ dibangun di atas empat pilar mekanisme dasar:
1. **Kode Pendeteksi Kesalahan (*Error-Detecting Code*):** Menggunakan kode redundansi siklik (*Cyclic Redundancy Check / CRC*) berkinerja tinggi pada setiap frame data untuk memastikan seluruh bit galat terdeteksi dengan probabilitas mendekati $100\%$.
2. **Konfirmasi Positif (*Positive Acknowledgment / ACK*):** Pesan kontrol kecil yang dikirimkan oleh stasiun penerima untuk mengabarkan bahwa frame telah tiba dalam kondisi utuh dan valid.
3. **Konfirmasi Negatif (*Negative Acknowledgment / NAK*):** Pesan kontrol yang memberitahukan secara eksplisit bahwa frame tertentu rusak atau hilang, meminta pengiriman ulang segera.
4. **Mekanisme Batas Waktu (*Timeout Mechanism*):** Pencacah waktu mundur (*timer*) yang diaktifkan oleh pengirim setiap kali sebuah frame meluncur. Jika konfirmasi ACK tidak tiba sebelum timer habis, pengirim menyimpulkan bahwa frame atau ACK telah musnah di perjalanan, lalu memicu retransmisi otomatis.

Tiga varian utama protokol ARQ yang dianalisis dalam modul ini adalah:
1. **Stop-and-Wait ARQ**
2. **Go-Back-N ARQ**
3. **Selective Repeat ARQ**

---

### **2.2 Protokol Stop-and-Wait ARQ**

#### **2.2.1 Prinsip Operasi dan Kebutuhan Nomor Urut Frame serta ACK**

Pada Stop-and-Wait ARQ, pengirim mentransmisikan satu frame informasi, menjalankan pewaktu batas (*timeout timer*), dan kemudian menghentikan transmisi (*stop*) untuk menanti (*wait*) konfirmasi penerimaan ACK dari stasiun penerima.

![[kdjk-p6-stop-and-wait-arq-architecture-10.png]]

> [!info] Dekonstruksi Arsitektur Stop-and-Wait
> - **Transmitter (Proses A):** Mengambil paket dari lapisan atas, menambahkan Header dan CRC, mengirimkan *Information Frame*, dan mengaktifkan timer. Pemancar bertransisi ke *Wait State*.
> - **Receiver (Proses B):** Memvalidasi frame via kalkulasi CRC. Jika frame bebas kesalahan, penerima mengekstrak paket data untuk lapisan atas, lalu mengembalikan *Control Frame* berisi pesan ACK.

Namun, pengiriman sederhana tanpa penomoran urut akan gagal menghadapi anomali jaringan:

![[kdjk-p6-sequence-numbers-frame-ack-loss-11.png]]

> [!important] Analisis Dua Skenario Kerusakan Kanal
> - **Kasus (a) Frame 1 Hilang:** Pemancar mengirim Frame 1, tetapi frame musnah di kanal. Timer pemancar habis (*time-out*), memicu retransmisi Frame 1. Penerima menerima Frame 1 dan mengirim ACK. Alur berjalan normal.
> - **Kasus (b) ACK Hilang:** Frame 1 tiba dengan selamat di penerima. Namun, frame konfirmasi ACK musnah di perjalanan kembali. Akibatnya, timer pemancar habis dan memicu retransmisi Frame 1. Di sisi penerima, Frame 1 diterima untuk kedua kalinya! Tanpa tanda pengenal, penerima tidak dapat membedakan apakah frame tersebut merupakan data baru atau duplikat dari data sebelumnya.
> - **Solusi 1: Nomor Urut Frame ($S_{last}$):** Menambahkan bit penomoran urut pada header frame informasi sehingga penerima dapat mendeteksi dan membuang (*discard*) frame duplikat.

![[kdjk-p6-premature-timeout-ack-sequence-12.png]]

> [!important] Kasus Timeout Prematur (Premature Time-out)
> - Jika timer pemancar diatur terlalu pendek (*premature timeout*), pemancar dapat mentransmisikan ulang Frame 0 sebelum ACK pertama tiba.
> - Ketika ACK untuk transmisi awal Frame 0 akhirnya tiba disusul ACK dari transmisi ulang Frame 0, pemancar dapat salah menafsirkan ACK kedua sebagai konfirmasi untuk Frame 1!
> - **Solusi 2: Nomor Urut pada Header ACK ($R_{next}$):** Menetapkan bahwa ACK harus secara eksplisit memuat nomor urut frame berikutnya yang diharapkan ($R_{next}$). Konfirmasi $R_{next}$ secara implisit mengonfirmasi bahwa seluruh frame sebelum $R_{next}$ telah diterima dengan sempurna.

#### **2.2.2 Kecukupan Penomoran Urut 1-Bit Modulo 2 dan Mesin Status Global**

Karena pemancar hanya dapat memiliki paling banyak satu frame yang belum terkonfirmasi (*at most one outstanding frame*), penomoran urut biner 1-bit modulo-2 ($0$ dan $1$) terbukti secara matematis sudah cukup untuk mencegah seluruh ambiguitas duplikasi.

![[kdjk-p6-stop-and-wait-1bit-state-machine-13.png]]

> [!info] Dekonstruksi Mesin Status Global $(S_{last}, R_{next})$
> Pasangan status global sistem didefinisikan sebagai $(S_{last}, R_{next})$, di mana $S_{last}$ adalah nomor urut frame terakhir yang dikirim, dan $R_{next}$ adalah nomor urut frame berikutnya yang ditunggu penerima:
> 1. Status awal $(0, 0)$: Pemancar mengirim Frame 0 ($S_{last}=0$).
> 2. Transisi ke $(0, 1)$: Frame 0 tiba bebas galat di penerima; penerima memperbarui $R_{next}=1$ dan mengirim ACK 1.
> 3. Transisi ke $(1, 1)$: ACK 1 tiba di pemancar; pemancar menerima konfirmasi dan mengirim Frame 1 ($S_{last}=1$).
> 4. Transisi ke $(1, 0)$: Frame 1 tiba bebas galat; penerima memperbarui $R_{next}=0$ dan membalas ACK 0.
> 5. Transisi kembali ke $(0, 0)$: ACK 0 tiba di pemancar, melengkapi satu siklus penuh modulo-2.

#### **2.2.3 Pemodelan Waktu Siklus dan Penurunan Rumus Efisiensi Stop-and-Wait**

Efisiensi protokol Stop-and-Wait dianalisis melalui pemodelan waktu total yang dibutuhkan untuk menuntaskan siklus pengiriman satu frame informasi.

![[kdjk-p6-stop-and-wait-efficiency-timeline-14.png]]
![[kdjk-p6-stop-and-wait-timing-model-15.png]]

Waktu total transmisi satu siklus frame ($t_0$) didefinisikan sebagai:

$$t_0 = 2 t_{prop} + 2 t_{proc} + t_f + t_{ack}$$

Substitusi durasi transmisi frame $t_f = \frac{n_f}{R}$ dan durasi transmisi ACK $t_{ack} = \frac{n_a}{R}$:

$$t_0 = 2 t_{prop} + 2 t_{proc} + \frac{n_f}{R} + \frac{n_a}{R}$$

Rincian variabel dan interpretasi fisis:
- $t_0$: Durasi total (dalam detik) dari saat bit pertama frame mulai dipancarkan hingga ACK selesai diterima dan diproses.
- $t_{prop}$: Waktu rambat (*propagation delay*) sinyal melintasi media fisik ($t_{prop} = \frac{d}{v}$, di mana $d$ adalah jarak dan $v$ adalah kecepatan rambat cahaya dalam media $\approx 2 \times 10^8\text{ m/s}$).
- $t_{proc}$: Waktu pemrosesan (*processing time*) pada perangkat keras simpul untuk memeriksa CRC dan menyusun frame balasan.
- $t_f$: Waktu transmisi frame informasi data ($n_f$ bit muatan dibagi laju data saluran $R$ bps).
- $t_{ack}$: Waktu transmisi frame kontrol ACK ($n_a$ bit muatan dibagi laju data saluran $R$ bps).

Laju transmisi data efektif murni ($R_{eff}^0$) pada kanal bebas galat adalah jumlah bit informasi murni ($n_f - n_o$) dibagi waktu total siklus ($t_0$):

$$R_{eff}^0 = \frac{n_f - n_o}{t_0}$$

Efisiensi transmisi ($\eta_0$) didefinisikan sebagai rasio laju efektif terhadap kapasitas kanal maksimum ($R$):

$$\eta_0 = \frac{R_{eff}^0}{R} = \frac{\frac{n_f - n_o}{t_0}}{R} = \frac{n_f - n_o}{t_0 \cdot R}$$

Substitusi persamaan $t_0$ ke dalam formula efisiensi menghasilkan bentuk kanonikal:

$$\eta_0 = \frac{1 - \frac{n_o}{n_f}}{1 + \frac{n_a}{n_f} + \frac{2(t_{prop} + t_{proc})R}{n_f}}$$

![[kdjk-p6-stop-and-wait-efficiency-components-16.png]]

> [!important] Tiga Faktor Penentu Penurunan Efisiensi Stop-and-Wait
> Pembagi rumus efisiensi di atas memamerkan tiga fenomena fisik utama:
> 1. **Efek Overhead Frame ($\mathbf{1 - \frac{n_o}{n_f}}$):** Reduksi kapasitas akibat bit tajuk (*header*) dan CRC ($n_o$). Jika frame terlalu kecil, rasio ini mengecil drastis.
> 2. **Efek Ukuran Frame ACK ($\mathbf{\frac{n_a}{n_f}}$):** Reduksi akibat waktu transmisi frame kontrol balasan.
> 3. **Efek Produk Tunda-Lebar Pita / Delay-Bandwidth Product ($\mathbf{\frac{2(t_{prop} + t_{proc})R}{n_f}}$):** Komponen paling destruktif pada Stop-and-Wait. Parameter $2 \cdot t_{prop} \cdot R$ merepresentasikan volume bit yang dapat ditampung pipa transmisi bolak-balik selama kanal menganggur menanti ACK.

#### **2.2.4 Dampak Delay-Bandwidth Product dan Bit Error Rate (BER)**

Tabel berikut menunjukkan keruntuhan efisiensi Stop-and-Wait ketika dihadapkan pada kanal berkecepatan tinggi ($R = 1\text{ Gbps}$) dan jarak transmisi jauh ($n_f = 10.000\text{ bit}, n_a = n_o = 200\text{ bit}$):

| $2 \times \text{Delay} \times \text{BW}$ | $1\text{ ms}\ (200\text{ km})$ | $10\text{ ms}\ (2.000\text{ km})$ | $100\text{ ms}\ (20.000\text{ km})$ | $1\text{ s}\ (200.000\text{ km})$ |
| :--- | :--- | :--- | :--- | :--- |
| **$R = 1\text{ Mbps}$** | $10^3\text{ bit} \implies \mathbf{88\%}$ | $10^4\text{ bit} \implies \mathbf{49\%}$ | $10^5\text{ bit} \implies \mathbf{9\%}$ | $10^6\text{ bit} \implies \mathbf{1\%}$ |
| **$R = 1\text{ Gbps}$** | $10^6\text{ bit} \implies \mathbf{1\%}$ | $10^7\text{ bit} \implies \mathbf{0{,}1\%}$ | $10^8\text{ bit} \implies \mathbf{0{,}01\%}$ | $10^9\text{ bit} \implies \mathbf{0{,}001\%}$ |

> [!danger] Kesimpulan Teknis Kritis
> Stop-and-Wait sama sekali **tidak layak digunakan** pada jaringan modern berkecepatan gigabit atau saluran jarak jauh (seperti link satelit) karena kanal dibiarkan menganggur hingga $99{,}999\%$ dari seluruh waktu operasi!

Pada kanal nyata yang memiliki probabilitas galat frame $P_f$, rata-rata jumlah percobaan transmisi hingga sebuah frame berhasil diterima adalah peubah acak geometrik dengan ekspektasi:

$$E[N_{trans}] = \sum_{i=1}^\infty i \cdot (1 - P_f) P_f^{i-1} = \frac{1}{1 - P_f}$$

Rata-rata waktu total pengiriman per frame menjadi:

$$E[t_{total}] = \frac{t_0}{1 - P_f}$$

Sehingga efisiensi Stop-and-Wait pada kanal bising bergalat ($\eta_{SW}$) adalah:

$$\eta_{SW} = \eta_0 (1 - P_f) = \frac{1 - \frac{n_o}{n_f}}{1 + \frac{n_a}{n_f} + \frac{2(t_{prop} + t_{proc})R}{n_f}} (1 - P_f)$$

Di mana hubungan antara probabilitas galat frame ($P_f$) dan probabilitas galat bit independen ($p$) didekati oleh:

$$1 - P_f = (1 - p)^{n_f} \approx e^{-n_f \cdot p} \quad (\text{untuk } n_f \gg 1 \text{ dan } p \ll 1)$$

Ketika nilai $n_f \cdot p \to 1$ (rata-rata terdapat 1 bit salah per frame), nilai $1 - P_f \approx e^{-1} \approx 0{,}368$, memicu keruntuhan kinerja transmisi hingga tersisa sepertiga nilai aslinya.

---

### **2.3 Protokol Go-Back-N ARQ**

#### **2.3.1 Prinsip Pipelining dan Konsep Jendela Geser (Sliding Window)**

Untuk mengatasi inefisiensi Stop-and-Wait, protokol **Go-Back-N (GBN)** menerapkan teknik saluran bertingkat (*pipelining*). Pengirim diizinkan untuk terus memancarkan frame tanpa henti selama jumlah frame yang belum terkonfirmasi tidak melampaui kapasitas **Jendela Pengirim (*Send Window* / $W_s$)**.

![[kdjk-p6-go-back-n-timeline-go-back-4-17.png]]

> [!info] Analisis Alur Waktu Go-Back-4
> - Pengirim mentransmisikan frame 0, 1, 2, 3, 4, 5, 6 secara beruntun dengan kapasitas jendela $W_s = 4$.
> - Frame 0, 1, dan 2 tiba dengan sukses dan memicu balasan ACK 1, ACK 2, dan ACK 3.
> - **Kegagalan Frame 3:** Frame 3 mengalami galat atau hilang di kanal.
> - **Kebijakan Penerima GBN ($W_r = 1$):** Penerima **menolak seluruh frame di luar urutan (*out-of-sequence*)**. Sekalipun frame 4, 5, dan 6 tiba dalam kondisi bebas galat, penerima membuang ketiga frame tersebut karena hanya menunggu frame 3 ($R_{next} = 3$).
> - **Mundur Sejumlah $N$ (*Go Back 4*):** Setelah jendela pemancar habis atau timer frame 3 kadaluarsa, pemancar dipaksa mundur kembali dan memancarkan ulang frame 3, 4, 5, dan 6.

![[kdjk-p6-window-size-covering-rtt-18.png]]

> [!important] Ukuran Jendela Harus Menutupi Round-Trip Time
> Gambar di atas membandingkan S&W (panel atas) dan GBN (panel bawah). Pada GBN, jika ukuran jendela $W_s$ dipilih cukup besar sehingga waktu transmisi $W_s$ frame melampaui waktu tunda bolak-balik ($W_s \cdot t_f \ge RTT$), ACK untuk frame pertama akan tiba tepat sebelum jendela habis, sehingga pemancar dapat terus memancarkan data tanpa pernah menganggur (*100% channel utilization*).

Struktur memori dan penomoran jendela pemancar dan penerima diatur oleh variabel penunjuk:

![[kdjk-p6-go-back-n-buffers-windows-19.png]]
![[kdjk-p6-sliding-window-modulo-operation-20.png]]

> [!info] Variabel Status Jendela Geser GBN
> - **Sisi Pemancar:**
>   - $S_{last}$: Nomor urut frame tertua yang telah dikirim namun belum menerima ACK.
>   - $S_{recent}$: Nomor urut frame terbaru yang baru saja dikirim.
>   - $S_{last} + W_s - 1$: Batas nomor urut tertinggi yang diizinkan untuk dikirim.
>   - Ketika ACK untuk $S_{last}$ tiba, $S_{last}$ dinaikkan 1 ($S_{last} \leftarrow S_{last} + 1$), dan jendela pengirim meluncur (*slides*) maju satu posisi.
> - **Sisi Penerima:**
>   - Hanya memelihara satu variabel tunggal $R_{next}$ (nomor urut frame yang diharapkan). Jendela penerima berukuran tepat 1 ($W_r = 1$).
>   - Ketika frame bebas galat dengan nomor urut $R_{next}$ tiba, penerima menaikkan $R_{next} \leftarrow R_{next} + 1$, menerima data, dan mengirimkan ACK $R_{next}$.

#### **2.3.2 Pembuktian Batas Maksimum Jendela Pengirim $W_s = 2^m - 1$**

Dalam protokol praktis, nomor urut direpresentasikan oleh medan bit berukuran $m$ bit pada tajuk frame, sehingga rentang nomor urut beroperasi secara siklis modulo $2^m$ ($0, 1, 2, \dots, 2^m - 1$).

![[kdjk-p6-gbn-max-window-size-proof-21.png]]

> [!danger] Pembuktian Mengapa Jendela GBN Tidak Boleh $W_s = 2^m$
> Misalkan sistem menggunakan $m = 2$ bit penomoran, sehingga ruang nomor urut adalah $M = 2^2 = 4$ yaitu $\{0, 1, 2, 3\}$.
> - **Skenario Kegagalan jika $W_s = 4$:**
>   1. Pemancar mengirim empat frame: 0, 1, 2, dan 3. Seluruh frame tiba dengan selamat di penerima.
>   2. Penerima menerima seluruh frame dan memperbarui $R_{next} = 0$ (karena modulo 4: $3 + 1 \equiv 0$). Penerima mengirim ACK 1, ACK 2, ACK 3, dan ACK 0.
>   3. **Bencana di Kanal:** Seluruh frame ACK tersebut musnah di jalan raya transmisi!
>   4. Pemancar mengalami timeout pada frame 0, lalu mundur 4 frame (*Go-Back-4*) dan mentransmisikan ulang frame 0 lama.
>   5. **Ambiguitas Fatal:** Penerima yang sedang menunggu frame 0 berikutnya ($R_{next} = 0$) melihat kedatangan frame dengan nomor urut 0. Penerima **tidak memiliki cara** untuk membedakan apakah frame 0 ini adalah data baru siklus berikutnya atau data lama yang diretransmisi! Penerima secara keliru menerima data lama sebagai data baru, memicu korupsi data permanen.
> - **Skenario Sukses jika $W_s = 2^m - 1 = 3$:**
>   1. Pemancar hanya diizinkan mengirim maksimum 3 frame: 0, 1, dan 2.
>   2. Penerima menerima ketiganya dan kini menunggu frame 3 ($R_{next} = 3$).
>   3. Jika seluruh ACK hilang, pemancar mengirim ulang frame 0.
>   4. Penerima menolak frame 0 karena $0 \ne R_{next}$ ($R_{next} = 3$), mendeteksi bahwa itu adalah retransmisi lama, dan membalas dengan ACK 3. Tidak terjadi ambiguitas data!

Secara formal, syarat mutlak perancangan jendela pengirim Go-Back-N adalah:

$$W_s \le 2^m - 1$$

#### **2.3.3 ACK Piggybacking, Nilai Timeout, dan Penurunan Efisiensi GBN**

Pada sistem komunikasi dua arah (*full-duplex*), overhead pengiriman frame kontrol dieliminasi melalui teknik **ACK Piggybacking**, di mana nomor konfirmasi $R_{next}$ disisipkan langsung ke dalam tajuk frame informasi arah sebaliknya.

![[kdjk-p6-ack-piggybacking-bidirectional-gbn-22.png]]

Nilai batas waktu timeout ($T_{out}$) pada GBN harus memperhitungkan waktu propagasi bolak-balik, waktu pemrosesan, dan waktu transmisi frame balasan:

$$T_{out} \ge 2 T_{prop} + T_{proc} + 2 T_f$$

![[kdjk-p6-gbn-timeout-window-size-23.png]]

Agar pemancar dapat mentransmisikan data secara berkesinambungan tanpa terhenti oleh habisnya jendela (*channel starvation*), ukuran jendela minimum harus memenuhi:

$$W_s \ge 1 + \frac{2(t_{prop} + t_{proc})R}{n_f}$$

Penurunan efisiensi GBN ($\eta_{GBN}$) pada kanal bergalat frame $P_f$ diturunkan dari ekspektasi waktu pengiriman sukses satu frame:
- Jika transmisi perdana sukses (probabilitas $1 - P_f$), waktu yang dibutuhkan adalah $t_f$.
- Jika transmisi perdana gagal (probabilitas $P_f$), seluruh jendela sebanyak $W_s$ frame harus ditransmisikan ulang, sehingga waktu yang dibutuhkan adalah $t_f + \frac{W_s \cdot t_f}{1 - P_f}$.

Rata-rata waktu total transmisi per frame:

$$E[t_{total}] = t_f (1 - P_f) + P_f \left( t_f + \frac{W_s \cdot t_f}{1 - P_f} \right) = t_f \frac{1 + (W_s - 1)P_f}{1 - P_f}$$

Sehingga efisiensi transmisi Go-Back-N adalah:

$$\eta_{GBN} = \frac{\frac{n_f - n_o}{E[t_{total}]}}{R} = \frac{1 - \frac{n_o}{n_f}}{1 + (W_s - 1)P_f} (1 - P_f)$$

Rincian variabel dan interpretasi fisis:
- $\eta_{GBN}$: Efisiensi throughput protokol Go-Back-N.
- $W_s$: Ukuran jendela pengirim (*send window size*).
- $P_f$: Probabilitas kehilangan/kerusakan frame di kanal ($P_f = 1 - (1 - p)^{n_f}$).
- Faktor $(W_s - 1)P_f$: Biaya penalti retransmisi mundur. Semakin besar ukuran jendela $W_s$ atau semakin tinggi tingkat galat $P_f$, efisiensi GBN akan anjlok tajam karena $W_s - 1$ frame bebas galat dibuang sia-sia pada setiap kegagalan frame tunggal.

---

### **2.4 Protokol Selective Repeat ARQ**

#### **2.4.1 Retransmisi Selektif, Sinyal NAK, dan Penyanggaan Out-of-Sequence**

Kelemahan fatal Go-Back-N—yakni pemborosan bandwidth akibat retransmisi seluruh frame berikutnya saat satu frame gagal—diatasi secara elegan oleh **Selective Repeat (SR) ARQ**. Pada protokol ini, penerima dilengkapi penyangga memori (*Receive Window* / $W_r > 1$) sehingga mampu menerima dan menyimpan frame bebas galat yang tiba di luar urutan.

![[kdjk-p6-selective-repeat-timeline-nak-24.png]]

> [!info] Analisis Alur Waktu Selective Repeat
> - Pemancar mengirim frame 0, 1, 2, 3, 4, 5, 6 secara beruntun.
> - **Kegagalan Frame 2:** Frame 2 rusak atau hilang di kanal.
> - **Penerimaan Out-of-Sequence:** Frame 3, 4, 5, dan 6 tiba dalam kondisi bebas galat. Penerima **tidak membuang** frame-frame tersebut, melainkan menyimpannya ke dalam penyangga penerima (*buffer receive window*).
> - **Sinyal NAK:** Begitu frame 3 tiba di luar urutan, penerima langsung mendeteksi lubang data (*data gap*) dan memancarkan sinyal **NAK 2** (*Negative Acknowledgment*).
> - **Retransmisi Tunggal:** Pemancar yang menerima NAK 2 **hanya mentransmisikan ulang frame 2**. Pemancar tidak perlu mengulang pengiriman frame 3, 4, 5, atau 6!
> - Begitu frame 2 retransmisi tiba di penerima, penerima menggabungkannya dengan frame 3-6 yang telah tersimpan di buffer, memajukan jendela penerima, dan menyerahkan seluruh rangkaian data secara berurutan ke lapisan atas.

Struktur memori dan penomoran jendela Selective Repeat:

![[kdjk-p6-selective-repeat-buffers-windows-25.png]]
![[kdjk-p6-selective-repeat-window-modulo-26.png]]

> [!info] Variabel Status Jendela Geser Selective Repeat
> - **Jendela Pengirim ($W_s$):** Memelihara buffer dari $S_{last}$ hingga $S_{last} + W_s - 1$. Frame yang telah dikirim tetapi belum menerima ACK tetap disimpan di buffer dengan timer individunya masing-masing.
> - **Jendela Penerima ($W_r$):** Memelihara rentang nomor urut dari $R_{next}$ hingga $R_{next} + W_r - 1$. Seluruh frame yang tiba dalam rentang ini diterima dan disimpan di buffer. Jendela hanya meluncur maju jika frame dengan nomor urut terendah ($R_{next}$) telah diterima dengan sukses.

#### **2.4.2 Pembuktian Teorema Batas Ukuran Jendela $W_s + W_r \le 2^m$**

Pada Selective Repeat, penentuan ukuran jendela jauh lebih ketat dibandingkan GBN karena baik pengirim maupun penerima sama-sama memiliki jendela geser independen.

![[kdjk-p6-selective-repeat-window-failure-27.png]]

> [!danger] Analisis Kegagalan jika $W_s + W_r > 2^m$
> Misalkan ruang nomor urut modulo-4 ($m = 2 \implies 2^m = 4$), dan dikonfigurasi $W_s = 3, W_r = 3$ sehingga $W_s + W_r = 6 > 4$:
> 1. Pemancar mengirim frame 0, 1, 2. Jendela pengirim kosong $\{0, 1, 2\}$.
> 2. Seluruh frame tiba dengan selamat di penerima. Jendela penerima yang awalnya $\{0, 1, 2\}$ meluncur maju 3 posisi menjadi $\{3, 0, 1\}$.
> 3. Penerima mengirim ACK 1, ACK 2, ACK 3. Seluruh ACK musnah di jalan raya transmisi!
> 4. Timer frame 0 pengirim habis, memicu retransmisi frame 0 lama.
> 5. **Bencana Ambiguitas:** Frame 0 lama tiba di penerima. Karena jendela penerima adalah $\{3, \mathbf{0}, 1\}$, nomor urut 0 berada di dalam jendela penerima! Penerima mengira frame 0 tersebut adalah data baru siklus berikutnya, menerima data duplikat, dan merusak integritas berkas!

![[kdjk-p6-selective-repeat-window-success-28.png]]

> [!important] Analisis Keberhasilan jika $W_s + W_r \le 2^m$
> Jika dikonfigurasi simetris $W_s = 2, W_r = 2$ sehingga $W_s + W_r = 4 \le 4$:
> 1. Pemancar mengirim frame 0 dan 1.
> 2. Penerima menerima keduanya; jendela penerima meluncur dari $\{0, 1\}$ menjadi $\{2, 3\}$.
> 3. Jika kedua ACK musnah, pemancar mengirim ulang frame 0 lama.
> 4. Frame 0 tiba di penerima. Karena nomor 0 berada di luar jendela penerima $\{2, 3\}$, penerima dengan tepat menolak frame 0 lama dan membalas ACK 2. Integritas data terlindungi sempurna!

![[kdjk-p6-selective-repeat-geometric-proof-29.png]]

> [!important] Teorema Geometris Ukuran Jendela Selective Repeat
> Agar tidak terjadi tumpang tindih (*overlap*) antara ruang nomor urut frame lama yang mungkin diretransmisi dan jendela penerima frame baru pada lingkaran modulo $2^m$, total ukuran jendela pengirim dan penerima tidak boleh melampaui ukuran ruang penomoran urut:
> $$W_s + W_r \le 2^m$$
> Pada implementasi praktis yang simetris di mana $W_s = W_r$, batas maksimum ukuran masing-masing jendela adalah:
> $$W_s = W_r \le 2^{m-1} = \frac{2^m}{2}$$

#### **2.4.3 Penurunan Rumus Efisiensi Selective Repeat**

Karena pada Selective Repeat setiap frame yang rusak hanya ditransmisikan ulang secara individual tanpa membatalkan frame-frame berikutnya, rata-rata waktu yang dibutuhkan untuk mengantarkan satu frame informasi hingga sukses adalah murni ekspektasi percobaan geometrik dikalikan durasi frame tunggal:

$$E[t_{total}] = \frac{t_f}{1 - P_f}$$

Sehingga efisiensi transmisi Selective Repeat ($\eta_{SR}$) adalah:

$$\eta_{SR} = \frac{\frac{n_f - n_o}{E[t_{total}]}}{R} = \left(1 - \frac{n_o}{n_f}\right) (1 - P_f)$$

Perhatikan bahwa formula efisiensi Selective Repeat **sepenuhnya independen** dari parameter waktu tunda propagasi ($t_{prop}$), laju data saluran ($R$), maupun ukuran jendela ($W_s$), asalkan kapasitas jendela $W_s$ memenuhi syarat penutupan delay-bandwidth ($W_s \ge 1 + \frac{2(t_{prop}+t_{proc})R}{n_f}$).

---

### **2.5 Sintesis dan Komparasi Asimtotik Efisiensi Ketiga Protokol ARQ**

Dengan mengasumsikan overhead frame data dan ACK dapat diabaikan ($n_o, n_a \ll n_f$) serta menormalisasi parameter produk tunda-lebar pita sebagai $L = \frac{2(t_{prop} + t_{proc})R}{n_f} = W_s - 1$, formula efisiensi ketiga protokol ARQ dapat disederhanakan ke dalam bentuk komparatif:

$$\eta_{SR} \approx 1 - P_f$$

$$\eta_{GBN} \approx \frac{1 - P_f}{1 + L \cdot P_f}$$

$$\eta_{SW} \approx \frac{1 - P_f}{1 + L}$$

![[kdjk-p6-arq-efficiency-comparison-curves-30.png]]

> [!info] Dekonstruksi Kurva Karakteristik Efisiensi ARQ
> - **Kanal Nyaris Ideal ($P_f \to 0$):**
>   Pada tingkat galat sangat rendah, $\eta_{SR} \approx \eta_{GBN} \approx 1$ ($100\%$ pemanfaatan kanal). Sebaliknya, Stop-and-Wait tertahan pada batas atas $\frac{1}{1+L}$ (misalnya hanya $9\%$ untuk $L=10$, dan $1\%$ untuk $L=100$).
> - **Kanal dengan Derau Moderat ($10^{-5} \le p \le 10^{-3}$):**
>   Selective Repeat mempertahankan efisiensi tinggi, sementara efisiensi Go-Back-N anjlok drastis akibat penalti retransmisi $W_s - 1$ frame pada setiap galat tunggal.
> - **Kanal dengan Derau Ekstrem ($P_f \to 1$):**
>   Kinerja Go-Back-N jatuh bebas dan konvergen mendekati efisiensi Stop-and-Wait ($\eta_{GBN} \approx \eta_{SW}$), karena hampir setiap frame mengalami kegagalan dan sistem praktis bertransmisi satu demi satu frame.

Tabel komparasi analitis komprehensif:

| Parameter Evaluasi | Stop-and-Wait ARQ | Go-Back-N ARQ | Selective Repeat ARQ |
| :--- | :--- | :--- | :--- |
| **Ukuran Jendela Pengirim ($W_s$)** | $1$ | $1 < W_s \le 2^m - 1$ | $1 < W_s \le 2^{m-1}$ |
| **Ukuran Jendela Penerima ($W_r$)** | $1$ | $1$ | $W_r = W_s \le 2^{m-1}$ |
| **Penyangga Out-of-Sequence** | Tidak ada | Tidak ada (dibuang langsung) | Ada (disimpan di buffer penerima) |
| **Jenis Konfirmasi Balasan** | ACK individual | ACK kumulatif & Piggybacking | ACK individual/kumulatif & NAK |
| **Kompleksitas Logika Simpul** | Sangat rendah | Rendah-Moderat | Tinggi (manajemen multi-timer) |
| **Kinerja pada $L \gg 1$** | Sangat buruk | Sangat baik jika $P_f \approx 0$ | Optimal di segala kondisi |
| **Aplikasi Industri Nyata** | TFTP, Xmodem, Bisync | HDLC, LAPB, Modem V.42 | TCP (SACK), SSCOP pada ATM |

---

## **3. Fungsi-fungsi Adaptasi Sistemik Jaringan**

### **3.1 Pengendalian Aliran (Pacing and Flow Control)**

#### **3.1.1 Dinamika Buffer Overflow dan Skema X-ON / X-OFF**

Pengendalian aliran (*Flow Control*) bertugas mencegah pengirim membanjiri penerima dengan laju data yang melampaui kapasitas pengolahan atau kapasitas penyangga penerima. Jika memori buffer penerima penuh, frame yang baru tiba akan dibuang (*buffer overflow*), memicu retransmisi ARQ yang sia-sia dan memperparah kemacetan jaringan.

![[kdjk-p6-flow-control-buffer-overflow-31.png]]

Salah satu pendekatan kendali aliran klasik pada komunikasi serial dan tautan langsung adalah skema **Stop-and-Go** berbasis kode kontrol **X-ON / X-OFF**:

![[kdjk-p6-x-on-x-off-threshold-32.png]]

> [!important] Aturan Penentuan Ambang Batas (Threshold) X-OFF
> Ketika isi penyangga penerima mencapai tingkat ambang batas (*threshold*), penerima memancarkan sinyal kendali **X-OFF** ke pengirim untuk menghentikan transmisi.
> - Selama sinyal X-OFF merambat menuju pengirim (membutuhkan waktu $T_{prop}$), pengirim terus mentransmisikan data.
> - Bit data yang telah meluncur ke saluran sebelum X-OFF diterima oleh pemancar akan terus merambat dan tiba di penyangga penerima (membutuhkan waktu tambahan $T_{prop}$).
> - Oleh karena itu, sinyal X-OFF **wajib diaktifkan** selagi sisa ruang penyangga penerima masih sanggup menampung paket biner sebesar produk tunda bolak-balik:
>
> $$\text{Sisa Kapasitas Ruang Buffer Minimal} \ge 2 \cdot T_{prop} \cdot R \quad \text{bit}$$
>
> Jika ambang batas diatur melebihi batas toleransi ini, penyangga penerima dipastikan meluap sebelum transmisi pengirim sempat terhenti! Setelah aplikasi mengosongkan buffer hingga batas aman, sinyal **X-ON** dikirimkan untuk melanjutkan transmisi.

#### **3.1.2 Pengendalian Aliran Berbasis Jendela dan Pengembalian Izin (Permits)**

Pada protokol berbasis jendela geser (*Window Flow Control*), ukuran jendela pengirim dibatasi secara ketat oleh kapasitas penyangga yang tersedia di penerima ($W_s \le \text{Buffer Tersedia}$).

![[kdjk-p6-window-flow-control-permits-33.png]]

> [!info] Mekanisme Pengembalian Izin (Return of Permits)
> Pemancar tidak pernah diizinkan mentransmisikan lebih dari $W_s$ frame. Penerimaan frame ACK yang memajukan jendela pengirim dipandang sebagai pemberian **izin transmisi (*permits*)** baru. Penerima dapat memperlambat laju transmisi pengirim (*pacing*) dengan menahan pengiriman ACK hingga akhir siklus ($t_{cycle}$), sehingga secara efektif mengatur laju transfer rata-rata tanpa perlu memutuskan koneksi.

---

### **3.2 Pemulihan Pewaktuan Sinyal Isokron (Timing Recovery)**

#### **3.2.1 Layanan Sinkron, Delay Variabel, dan Peran Playout Buffer**

Aplikasi multimedia waktu-nyata—seperti panggilan suara digital (*VoIP*) dan streaming video—menghasilkan aliran data sinkron (*isochronous stream*) di mana paket-paket informasi dibangkitkan pada interval waktu yang seragam dan memiliki relasi temporal yang ketat antar-sampel.

![[kdjk-p6-timing-recovery-synchronous-services-34.png]]

Namun, ketika aliran sinkron ini melintasi jaringan pensaklaran paket (*packet-switched network*), setiap paket mengalami variasi waktu tunda antrean (*variable transfer delay*) akibat perebutan buffer router, memicu distorsi temporal yang disebut **Jitter** (variasi waktu kedatangan antar-paket). Untuk merekonstruksi kembali sifat periodik sinyal asli di sisi pemutar (*playback*), stasiun penerima mengimplementasikan unit **Playout Buffer**:

![[kdjk-p6-playout-buffer-reconstruction-35.png]]

> [!info] Prinsip Operasi Playout Buffer
> - **Penundaan Paket Perdana Sebesar $T_{max}$:** Paket pertama yang tiba sengaja ditahan (*buffered*) selama durasi estimasi penundaan jaringan maksimum ($T_{max}$).
> - **Pemutaran Seragam:** Karena paket pertama ditunda sebesar $T_{max}$, paket-paket berikutnya yang mengalami delay lebih singkat di jaringan akan tiba di penyangga sebelum jadwal pemutarannya tiba. Penerima kemudian memutar paket-paket tersebut secara periodik dan seragam (*uniform playout*), sepenuhnya mengeliminasi jitter transmisi.
> - Nomor urut (*sequence numbers*) digunakan untuk menyusun ulang paket yang tiba acak sebelum dimasukkan ke antrean pemutaran.

#### **3.2.2 Masalah Desinkronisasi Detak: Starvation vs Overflow**

Pemutaran data yang stabil menuntut frekuensi osilator detak pemutar di penerima (*playout clock*) sinkron sempurna dengan detak pembangkit di pemancar (*transmitter clock*).

![[kdjk-p6-playout-clock-synchronization-36.png]]

> [!warning] Analisis Tiga Kondisi Desinkronisasi Detak
> 1. **Penerima Terlalu Cepat (*Receiver Too Fast*):** Frekuensi detak penerima melampaui pemancar. Playout buffer dikosongkan lebih cepat daripada laju pengisian paket baru, menyebabkan penyangga terkuras habis (**Buffer Starvation**). Akibatnya, pemutaran suara terputus-putus (*gaps/underflow*) dan paket terlambat (*late packets*) terpaksa dibuang.
> 2. **Penerima Terlalu Lambat (*Receiver Too Slow*):** Laju pembacaan penerima tertinggal di belakang laju pengiriman paket. Penyangga terisi terus-menerus hingga meluap (**Buffer Overflow**), memicu pembuangan paket dan distorsi sinyal.
> 3. **Kecepatan Tepat (*Receiver Speed Just Right*):** Detak lokal terkunci rapat dengan detak pemancar, mempertahankan volume penyangga pada tingkat keseimbangan optimal tanpa luapan maupun kekosongan.

#### **3.2.3 Arsitektur Pemulihan Jam Lokal dan Sinkronisasi Jam Bersama (SONET/GPS)**

Untuk mengatasi penyimpangan frekuensi osilator (*clock drift*), sistem komunikasi menerapkan dua pendekatan pemulihan detak:

##### **A. Pemulihan Jam Berbasis Penanda Waktu (Timestamp-based Clock Recovery)**

![[kdjk-p6-clock-recovery-architecture-37.png]]

> [!info] Dekonstruksi Rangkaian Clock Recovery
> - Pemancar menyisipkan penanda waktu (*timestamps* $t_1, t_2, t_3, \dots$) ke dalam tajuk muatan paket yang menunjukkan waktu eksak pembangkitan data.
> - Di penerima, unit komparator (*Add/Subtractor*) menghitung selisih antara timestamp yang tiba dan nilai pencacah lokal (*Counter*).
> - Sinyal galat dilewatkan melalui filter penghalus (*Smoothing Filter*) untuk meredam fluktuasi akibat jitter jaringan, lalu mengendalikan unit penyesuai frekuensi (*Voltage-Controlled Oscillator / Frequency Adjuster*) guna mengunci frekuensi counter agar mereplikasi detak pemancar secara presisi.

##### **B. Sinkronisasi Jam Melalui Jam Jaringan Bersama (Common Network Clock)**

Jika pemancar dan penerima memiliki akses langsung ke sumber rujukan detak bersama berpresisi tinggi—seperti jaringan serat optik sinkron SONET atau sistem satelit GPS—sinkronisasi dapat diselesaikan secara deterministik:

![[kdjk-p6-common-clock-synchronization-38.png]]

Misalkan dalam selang waktu di mana jam jaringan bersama berdetak sebanyak $N$ kali (*ticks*), jam lokal pemancar menghasilkan $M$ detak. Rasio frekuensi pemancar terhadap frekuensi jaringan ($f_n$) adalah:

$$\frac{f_n}{f_s} = \frac{N}{M} \implies f_s = \left(\frac{M}{N}\right) f_n$$

Pemancar mengukur dan mengirimkan deviasi frekuensinya terhadap jaringan ($\Delta f$):

$$\Delta f = f_n - f_s = f_n - \left(\frac{M}{N}\right) f_n = f_n \left(1 - \frac{M}{N}\right)$$

Penerima kemudian menyesuaikan frekuensi osilator lokalnya ($f_r$) berdasarkan parameter $\Delta f$ yang diterima:

$$f_r = f_n - \Delta f$$

Dengan mekanisme ini, frekuensi pemancar dan penerima terkunci secara identik ($f_r = f_s$), dan jitter penundaan transmisi paket dapat dieliminasi secara sempurna tanpa memerlukan estimasi statistik.

#### **3.2.4 Protokol Transportasi Waktu-Nyata (Real-Time Protocol / RTP)**

Standar industri Internet untuk transmisi multimedia sinkron diatur oleh **RTP (RFC 1889 / RFC 3550)** yang beroperasi di atas protokol UDP:
- **Muatan Header RTP:**
  1. *Payload Type Identifier:* Mengidentifikasi format pengkodean audio/video (misalnya PCM $\mu$-law, MP3, H.264, MPEG-2).
  2. *Sequence Numbers:* Memungkinkan pendeteksian paket hilang dan pemulihan urutan paket di playout buffer.
  3. *Timestamps:* Menandai waktu pengambilan sampel fisik perdana muatan data untuk rekonstruksi pewaktuan dan sinkronisasi bibir (*lip synchronization*) audio-video.
- **Batasan Tanggung Jawab:** RTP hanya menyediakan mekanisme pembawa metadata (*means to carry timestamps & sequence numbers*); implementasi algoritma pemulihan pewaktuan dan kompensasi jitter diserahkan sepenuhnya kepada aplikasi lapisan atas (*MPEG2/MP3 decoder*).

---

### **3.3 Layanan Aliran Andal dan Pengendalian Aliran TCP (TCP Reliable Stream Service)**

#### **3.3.1 Paradigma Byte Stream melalui Antarmuka Soket Sistem Operasi**

Berbeda dari protokol berbasis frame diskret, **Transmission Control Protocol (TCP)** menyediakan layanan transfer data aliran bita andal (*Reliable Byte Stream Service*) melintasi jaringan IP yang tidak andal.

![[kdjk-p6-tcp-reliable-stream-service-39.png]]

> [!info] Dekonstruksi Paradigma Byte Stream TCP
> - **Transparansi Struktur:** Aplikasi menulis aliran bita sembarang ke dalam *Send Buffer* melalui antarmuka soket OS (`write 45 bytes`, `write 15 bytes`, `write 20 bytes`).
> - **Segmentasi Dinamis:** TCP mengagregasikan bita-bita tersebut dari buffer pengirim dan membentuk segmen-segmen TCP secara independen tanpa mempedulikan batasan pesan aplikasi asli.
> - **Rekonstruksi di Penerima:** TCP penerima memverifikasi keabsahan segmen, menyusun bita ke dalam *Receive Buffer*, dan aplikasi membaca data dalam ukuran potongan bita yang bebas dipilih (`read 40 bytes`, `read 40 bytes`).
> - TCP menjamin bahwa seluruh bita yang diserahkan ke aplikasi penerima berada dalam urutan yang identik sempurna, bebas kesalahan, dan bebas duplikasi.

#### **3.3.2 Adaptasi Selective Repeat dan Struktur Variabel Jendela TCP**

TCP mengadaptasi prinsip protokol **Selective Repeat ARQ** dengan penomoran urut berbasis **indeks bita**, bukan nomor paket:
- Nomor urut pada header TCP (*Sequence Number*) adalah nomor bita pertama yang dibawa oleh muatan segmen tersebut.
- Ruang penomoran urut berukuran $32\text{ bit}$ ($2^{32} \approx 4{,}29\text{ miliar bita}$), memberikan perlindungan matematis terhadap segmen kadaluarsa yang tertunda lama di jaringan (*Maximum Segment Lifetime / MSL*).

Manajemen jendela geser TCP dikendalikan oleh seperangkat variabel dinamis:

![[kdjk-p6-tcp-window-variables-40.png]]

> [!info] Dekonstruksi Variabel Jendela Pengirim dan Penerima TCP
> - **Sisi Pengirim (*Transmitter*):**
>   - $S_{last}$: Indeks bita tertua yang telah dikirim namun belum menerima konfirmasi ACK.
>   - $S_{recent}$: Indeks bita tertinggi yang telah dipancarkan ke jaringan.
>   - $S_{last} + W_a - 1$: Indeks bita tertinggi yang diizinkan untuk dipancarkan ke saluran (dibatasi oleh jendela penerima $W_A$).
>   - $S_{last} + W_s - 1$: Indeks bita tertinggi yang boleh diterima dari aplikasi untuk dimasukkan ke buffer kirim.
> - **Sisi Penerima (*Receiver*):**
>   - $R_{last}$: Indeks bita tertinggi yang telah diterima namun belum dibaca oleh aplikasi.
>   - $R_{next}$: Indeks bita berikutnya yang diharapkan (menentukan nomor ACK yang dikembalikan).
>   - $R_{new}$: Indeks bita tertinggi yang telah diterima dengan benar (mungkin di luar urutan).
>   - $R_{last} + W_R - 1$: Kapasitas batas fisik memori buffer penerima.

#### **3.3.3 Siklus Tiga Fase Koneksi TCP dan Analisis Paket Ethereal Riil**

Siklus hidup koneksi TCP terbagi menjadi tiga fase utama: pembentukan koneksi jabat tangan 3-arah, transfer data, dan penutupan koneksi secara teratur.

![[kdjk-p6-tcp-three-phases-timeline-41.png]]

##### **A. Pembentukan Koneksi: Jabat Tangan 3-Arah (Three-Way Handshake)**

Tiga segmen kontrol dipertukarkan untuk menyepakati nomor urut awal (*Initial Sequence Number / ISN*) kedua arah:
1. **Segmen 1 (Client $\to$ Server):** Mengirimkan bit bendera `SYN = 1`, dengan `Seq_no = x`.
2. **Segmen 2 (Server $\to$ Client):** Mengonfirmasi segmen pertama dengan `ACK = 1, Ack_no = x + 1`, sekaligus meminta inisiasi koneksi balik dengan `SYN = 1, Seq_no = y`.
3. **Segmen 3 (Client $\to$ Server):** Mengonfirmasi inisiasi server dengan `ACK = 1, Ack_no = y + 1`, dan `Seq_no = x + 1`.

Dekonstruksi analitis tangkapan paket nyata (*packet capture*) menggunakan penganalisis protokol Ethereal/Wireshark:

![[kdjk-p6-tcp-handshake1-syn-capture-42.png]]

> [!info] Analisis Tangkapan Paket: Handshake Pertama (Client Request)
> - **Header IP:** Alamat sumber `65.95.113.77`, alamat tujuan `128.113.26.22`.
> - **Header TCP:** Port sumber `2743` (port klien dinamis), port tujuan `23` (layanan Telnet standar).
> - **Bendera Kontrol:** Bit `Syn: Set` bernilai `1` menandakan permintaan pembentukan koneksi baru. Bit `Acknowledgment: Not set` bernilai `0`.
> - **Nomor Urut Awal:** Klien menegosiasikan `Sequence number: 1839733355` ($x$). Jendela yang ditawarkan klien adalah `31988` bita.

![[kdjk-p6-tcp-handshake2-ack-capture-43.png]]
![[kdjk-p6-tcp-handshake2-syn-capture-44.png]]

> [!info] Analisis Tangkapan Paket: Handshake Kedua (Server Response)
> - **Arah Transmisi:** Dari server Telnet `128.113.26.22:23` kembali ke klien `65.95.113.77:2743`.
> - **Konfirmasi Penerimaan (Panel 43):** Bit `Acknowledgment: Set` bernilai `1`. Nilai `Acknowledgment number: 1839733356` ($x + 1$), secara eksplisit mengonfirmasi penerimaan bita SYN klien.
> - **Permintaan Balik (Panel 44):** Bit `Syn: Set` bernilai `1`. Server menetapkan nomor urut awal independennya sendiri: `Sequence number: 1877388864` ($y$). Server mengiklankan jendela buffer `49152` bita.

![[kdjk-p6-tcp-handshake3-ack-capture-45.png]]

> [!info] Analisis Tangkapan Paket: Handshake Ketiga (Client Final ACK)
> - **Arah Transmisi:** Dari klien `65.95.113.77:2743` ke server `128.113.26.22:23`.
> - **Konfirmasi Akhir:** Bit `Acknowledgment: Set` bernilai `1`. Nilai `Acknowledgment number: 1877388865` ($y + 1$), mengonfirmasi penerimaan bita SYN server.
> - **Status Koneksi:** Kedua saluran transmisi arah maju dan arah balik resmi terbentuk (*ESTABLISHED*).

##### **B. Fase Transfer Data dan Bendera PUSH**

![[kdjk-p6-tcp-data-transfer-push-capture-46.png]]

> [!info] Analisis Tangkapan Paket: Transfer Data Segmen Server-ke-Client
> - Segmen membawa muatan data aplikasi sebesar **12 bita** (`12 bytes of payload`) yang berisi negosiasi opsi Telnet (*Do Terminal Type, Do Terminal Speed, Do X Display Location, Do Environment Option*).
> - Nilai `Sequence number: 1877388865`, dan field `Next sequence number: 1877388877` ($1877388865 + 12$).
> - **Bendera PSH (Push: Set):** Menginstruksikan modul TCP penerima untuk tidak menahan data di buffer, melainkan segera menyerahkan (*push*) 12 bita muatan langsung ke proses aplikasi Telnet.

##### **C. Penutupan Koneksi Teratur (Graceful Close)**

TCP menerapkan pemutusan koneksi dupleks penuh secara independen pada setiap arah (*Graceful Close*), menggunakan bendera `FIN`:

![[kdjk-p6-tcp-graceful-close-client-fin-capture-47.png]]
![[kdjk-p6-tcp-graceful-close-server-ack-capture-48.png]]

> [!info] Analisis Tangkapan Paket: Penutupan Koneksi
> - **Inisiasi Klien (Panel 47):** Klien mengirim segmen dengan bit `Fin: Set` bernilai `1` dan `Sequence number: 1839733427` ($w$), menandakan klien tidak lagi memiliki data untuk dikirim.
> - **Konfirmasi Server (Panel 48):** Server membalas dengan bit `Acknowledgment: Set` bernilai `1` dan `Acknowledgment number: 1839733428` ($w + 1$), menutup saluran dari klien ke server. Saluran sebaliknya tetap terbuka hingga server mengirimkan segmen FIN-nya sendiri.

#### **3.3.4 Pengendalian Aliran Jendela Teriklankan (Advertised Window Flow Control)**

Pengendalian aliran TCP menjamin pemancar tidak mengirimkan data melebihi kapasitas buffer kosong yang dimiliki penerima melalui mekanisme **Jendela Teriklankan (*Advertised Window* / $W_A$)**.

![[kdjk-p6-tcp-window-flow-control-model-49.png]]

Kapasitas jendela teriklankan dihitung oleh penerima berdasarkan total ukuran buffer penerima ($W_R$) dikurangi volume data yang telah diterima namun belum diambil oleh aplikasi:

$$W_A = W_R - (R_{new} - R_{last})$$

Pengirim wajib membatasi jumlah bita yang meluncur di jaringan (*outstanding unacknowledged bytes*) agar tidak melampaui $W_A$:

$$(S_{recent} - S_{last}) \le W_A$$

Rincian variabel dan interpretasi fisis:
- $W_A$: Ukuran jendela kredit transmisi yang diiklankan oleh penerima pada field `window size` di header TCP.
- $W_R$: Kapasitas total fisik ruang penyangga penerima (*receiver buffer allocation*).
- $R_{new} - R_{last}$: Jumlah bita yang tertahan di memori penyangga penerima menunggu dibaca oleh aplikasi.
- $S_{recent} - S_{last}$: Beban data yang saat ini sedang transit di pipa jaringan belum menerima konfirmasi ACK.

![[kdjk-p6-tcp-window-flow-control-ladder-50.png]]

> [!info] Analisis Diagram Tangga Pengendalian Jendela TCP
> - Pada $t_0$, Host B mengiklankan jendela $W_A = 2048$ bita.
> - Host A mentransmisikan dua segmen berturut-turut masing-masing 1024 bita ($Seq = 2000$ dan $Seq = 3024$). Buffer Host B kini penuh terisi 2048 bita.
> - Host A mengirim segmen probe 128 bita; Host B menerima data tersebut namun karena aplikasi baru membaca sedikit data, Host B mereduksi jendela yang diiklankan menjadi $W_A = 512$ bita.
> - Segera setelah aplikasi Host B membaca bita dari penyangga, Host B mengirimkan ACK berikutnya dengan jendela yang kembali membesar ($W_A = 1024$), memberikan izin kepada Host A untuk memancarkan muatan berikutnya.

#### **3.3.5 Estimasi Adaptif RTT dan Penentuan Batas Waktu Retransmisi (RTO)**

Karena paket-paket TCP melintasi jaringan Internet yang dinamis di mana rute dapat berubah dan kepadatan antrean berfluktuasi secara tajam, waktu tunda bolak-balik (*Round-Trip Time / RTT*) sangat bervariasi. Menetapkan batas waktu retransmisi (*Retransmission Timeout / RTO*) secara statis akan berakibat fatal:
- Timeout terlalu singkat $\implies$ memicu retransmisi dini prematur saat paket sebenarnya masih di jalan (*false alarms*), memperparah kemacetan jaringan.
- Timeout terlalu panjang $\implies$ sistem lambat mendeteksi kehilangan paket, menurunkan throughput transmisi.

TCP mengatasi masalah ini dengan menerapkan **Estimasi RTT Adaptif** berbasis Rata-rata Bergerak Terbobot Eksponensial (*Exponentially Weighted Moving Average / EWMA*). Setiap kali ACK untuk segmen non-retransmisi tiba, TCP mencatat sampel RTT terukur ($\tau_n$) dan memperbarui estimasi rata-rata RTT ($t_{RTT}$):

$$t_{RTT}(new) = \alpha \cdot t_{RTT}(old) + (1 - \alpha) \cdot \tau_n$$

Di mana standar RFC merekomendasikan nilai bobot pemulusan:

$$\alpha = \frac{7}{8} = 0{,}875$$

Untuk mengantisipasi fluktuasi varians yang tajam, algoritma Jacobson mengestimasi deviasi rata-rata RTT ($d_{RTT}$):

$$d_{RTT}(new) = \beta \cdot d_{RTT}(old) + (1 - \beta) |\tau_n - t_{RTT}|$$

Di mana konstanta pemulusan deviasi yang direkomendasikan adalah:

$$\beta = \frac{3}{4} = 0{,}75$$

Formula akhir batas waktu retransmisi ($t_{out}$ / RTO) ditetapkan sebagai kombinasi estimasi rata-rata ditambah empat kali deviasi terukur:

$$t_{out} = t_{RTT} + 4 \cdot d_{RTT}$$

Rincian variabel dan interpretasi matematis:
- $t_{out}$: Durasi batas waktu timer retransmisi (*RTO*) yang diterapkan pada segmen berikutnya.
- $t_{RTT}$: Estimasi nilai ekspektasi (rata-rata) waktu bolak-balik segmen dan ACK.
- $d_{RTT}$: Estimasi deviasi absolut rata-rata dari variabilitas RTT.
- Faktor Pengali $4$: Merupakan batas toleransi statistik yang sangat aman ($4 \sigma$). Jika variasi RTT stabil, $d_{RTT} \to 0$ sehingga $t_{out} \approx t_{RTT}$. Sebaliknya, ketika terjadi gejolak antrean di jaringan (*high jitter*), $d_{RTT}$ melonjak dan secara otomatis memperlebar nilai $t_{out}$, mencegah terjadinya retransmisi prematur.

---

## **4. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Bab ini mengkaji fondasi analitis protokol komunikasi sejajar (*Peer-to-Peer*) dan kendali transfer data andal pada arsitektur jaringan berlapis. Ruang lingkup materi merentang dari dekonstruksi model layanan dan komparasi kendali kesalahan *End-to-End* vs *Hop-by-Hop*, formulasi matematika keluarga protokol ARQ (*Stop-and-Wait*, *Go-Back-N*, dan *Selective Repeat*), hingga implementasi fungsi-fungsi adaptasi sistemik seperti pengendalian aliran, pemulihan pewaktuan isokron (*timing recovery*), dan pengendalian aliran berbasis jendela pada protokol TCP.

### **Ringkasan per Subbab**

#### **1. Protokol Peer-to-Peer dan Model-model Layanan**
Komunikasi horizontal antarentitas sejajar mengeksekusi enkapsulasi data di mana SDU lapisan atas dibungkus menjadi PDU lapisan lokal dengan penambahan header kendali. Model layanan dibedakan menjadi *connection-oriented* yang memerlukan alokasi sumber daya dalam 3 fase versus *connectionless* yang mentransmisikan datagram secara otonom. Berdasarkan prinsip arsitektur *End-to-End*, fungsi kendali kesalahan utama ditempatkan di stasiun ujung demi menjaga skalabilitas dan kesederhanaan simpul perantara di inti jaringan.

#### **2. Protokol Automatic Repeat Request (ARQ) dan Keandalan Data**
Keandalan transfer data dijamin melalui kombinasi deteksi galat CRC, konfirmasi ACK/NAK, dan batas waktu retransmisi. Stop-and-Wait memerlukan penomoran urut 1-bit modulo-2 namun kinerjanya runtuh pada produk tunda-lebar pita tinggi. Go-Back-N mengatasi masalah ini melalui pipelining jendela pengirim $W_s \le 2^m - 1$, namun boros bandwidth karena membuang frame di luar urutan saat terjadi kegagalan. Selective Repeat mencapai efisiensi optimal $\eta_{SR} = (1 - n_o/n_f)(1 - P_f)$ dengan menyangga paket di luar urutan dan hanya mere-transmisi paket rusak, dengan syarat batas ukuran jendela $W_s + W_r \le 2^m$.

#### **3. Fungsi-fungsi Adaptasi Sistemik Jaringan**
Pengendalian aliran mencegah luapan buffer melalui skema Stop-and-Go (ambang batas $2 T_{prop} R$) atau jendela kredit transmisi. Pemulihan pewaktuan untuk layanan multimedia sinkron mengandalkan penyangga putar (*playout buffer*) sebesar $T_{max}$ dan sinkronisasi jam berbasis timestamp atau jam jaringan bersama (SONET/GPS). Pada lapisan transport, TCP mengimplementasikan layanan byte stream andal berbasis Selective Repeat, jabat tangan 3-arah, pemutusan teratur FIN, jendela teriklankan dinamis $W_A = W_R - (R_{new} - R_{last})$, serta penentuan RTO adaptif berbasis estimasi varians Jacobson ($t_{out} = t_{RTT} + 4 d_{RTT}$).

> [!important] Poin Kunci & Formula Esensial Bab 6
> 1. **Hubungan SDU dan PDU:** $\text{Panjang PDU}_n = \text{Panjang SDU}_{n+1} + \text{Panjang Header}_n + \text{Panjang Trailer}_n$.
> 2. **Waktu Siklus Stop-and-Wait:** $t_0 = 2 t_{prop} + 2 t_{proc} + \frac{n_f}{R} + \frac{n_a}{R}$.
> 3. **Efisiensi Stop-and-Wait:** $\eta_0 = \frac{1 - \frac{n_o}{n_f}}{1 + \frac{n_a}{n_f} + \frac{2(t_{prop} + t_{proc})R}{n_f}}$, dan pada kanal bising $\eta_{SW} = \eta_0 (1 - P_f)$.
> 4. **Batas Jendela Go-Back-N:** $W_s \le 2^m - 1$, dengan efisiensi $\eta_{GBN} = \frac{1 - \frac{n_o}{n_f}}{1 + (W_s - 1)P_f} (1 - P_f)$.
> 5. **Batas Jendela Selective Repeat:** $W_s + W_r \le 2^m$, dengan efisiensi optimal $\eta_{SR} = \left(1 - \frac{n_o}{n_f}\right) (1 - P_f)$.
> 6. **Ambang Batas Pengendalian Aliran:** Sisa kapasitas buffer minimal $\ge 2 \cdot T_{prop} \cdot R\text{ bit}$.
> 7. **Jendela Teriklankan TCP:** $W_A = W_R - (R_{new} - R_{last})$, dengan syarat $(S_{recent} - S_{last}) \le W_A$.
> 8. **Batas Waktu Retransmisi Adaptif (RTO):** $t_{out} = t_{RTT} + 4 \cdot d_{RTT}$ dengan bobot EWMA $\alpha = 7/8$ dan $\beta = 3/4$.

### **Tabel Komparasi Menyeluruh Protokol ARQ**

| Parameter | Stop-and-Wait ARQ | Go-Back-N ARQ | Selective Repeat ARQ |
| :--- | :--- | :--- | :--- |
| **Kapasitas Jendela Pengirim ($W_s$)** | $1$ | $2^m - 1$ | $2^{m-1}$ |
| **Kapasitas Jendela Penerima ($W_r$)** | $1$ | $1$ | $2^{m-1}$ |
| **Penyangga Penerima (*Buffer*)** | Tidak perlu | Tidak perlu | Mutlak diperlukan |
| **Formula Efisiensi Ideal ($\eta_0$)** | $\frac{1}{1 + L}$ | $\approx 1$ (jika $W_s > L$) | $\approx 1$ (jika $W_s > L$) |
| **Formula Efisiensi Kanal Bergalat** | $\frac{1 - P_f}{1 + L}$ | $\frac{1 - P_f}{1 + L \cdot P_f}$ | $1 - P_f$ |
| **Sensitivitas terhadap Error Rate** | Rendah (selalu lambat) | Sangat tinggi (anjlok saat $P_f$ naik) | Rendah (tahan derau tinggi) |
| **Kompleksitas Implementasi** | Paling sederhana | Menengah | Tinggi |

### **Kesimpulan Bab**
Setelah menguasai bab ini, pembaca memahami logika perancangan protokol sejajar antarlapisan, mampu menurunkan secara analitis batas efisiensi dan ukuran jendela keluarga protokol ARQ, serta menguasai mekanisme pengendalian aliran, pemulihan pewaktuan sinyal multimedia, dan arsitektur transfer data andal TCP di Internet.

---

## **5. Peta Konsep**

```mermaid
mindmap
  root((Protokol Peer to Peer))
    Model Layanan Protokol
      Entitas Peer dan SDU PDU
        Enkapsulasi Header dan Trailer
        Penyerahan Data ke Lapisan Atas
      Layanan Berorientasi Koneksi
        Fase Setup Transfer Disconnect
        Reservasi Sumber Daya Penyangga
      Layanan Tanpa Koneksi Datagram
        Pengiriman Mandiri Tanpa Handshake
        Informasi Alamat Global Penuh
      Struktur dan Ukuran Pesan
        Segmentasi dan Reassembly
        Pemblokiran dan Unblocking
      Prinsip End to End
        Skalabilitas Simpul Tepi Jaringan
        Kesederhanaan Inti Jaringan
    Protokol Automatic Repeat Request
      Stop and Wait ARQ
        Kebutuhan Nomor Urut Modulo Dua
        Model Waktu Siklus Transmisi
        Dampak Delay Bandwidth Product
        Efisiensi Saluran Bergalat
      Go Back N ARQ
        Prinsip Pipelining Saluran
        Batas Jendela Pengirim Maksimum
        Operasi Jendela Geser Melingkar
        Penalti Retransmisi Mundur
      Selective Repeat ARQ
        Retransmisi Tunggal Lewat NAK
        Penyanggaan Paket Out of Sequence
        Teorema Batas Jendela Gabungan
        Efisiensi Optimal Mandiri Delay
    Fungsi Adaptasi Jaringan
      Pengendalian Aliran
        Ambang Batas Sinyal XOFF
        Izin Transmisi Berbasis Jendela
      Pemulihan Pewaktuan Sinyal
        Rekonstruksi Melalui Playout Buffer
        Pencegahan Starvation dan Overflow
        Sinkronisasi Jam Bersama SONET GPS
        Protokol Real Time RTP
      Layanan Aliran Andal TCP
        Model Aliran Bita Soket
        Jabat Tangan Tiga Arah SYN ACK
        Penutupan Koneksi Teratur FIN
        Jendela Teriklankan Advertised Window
        Estimasi Waktu Retransmisi Adaptif RTO
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Protokol Peer to Peer** sebagai pilar kendali komunikasi logis horizontal pada arsitektur berlapis.
> - **Cabang Utama (Level 1):** Mengurai 3 topik besar perkuliahan: (1) Model Layanan Protokol, (2) Protokol Automatic Repeat Request (ARQ), dan (3) Fungsi Adaptasi Jaringan.
> - **Cabang Konsep (Level 2 & Level 3):** Membedah secara hierarkis detail matematis efisiensi ARQ, batas ukuran jendela modulo, skema sinkronisasi waktu, serta mekanisme operasional protokol TCP di Internet.

---

## **6. Tag dan Link Terkait**

#komunikasi-data #peer-to-peer #arq #stop-and-wait #go-back-n #selective-repeat #flow-control #timing-recovery #tcp #three-way-handshake #rto #sliding-window #semester-5 #ipb-university

- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data (Bagian 1)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data (Bagian 2)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)|Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)|Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)|Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)]]
- [[K1-K7|Catatan Sistem Informasi]]
- [[AI|Catatan Kecerdasan Artifisial]]

---

# **📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)**

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ketujuh ini menguraikan arsitektur komprehensif **Pengontrolan Data Link dan Pembagian Saluran Transmisi (*Data Link Controls and Link Sharing*)** merujuk pada kurikulum Departemen Ilmu Komputer IPB University dan buku teks standar karya Alberto Leon-Garcia & Indra Widjaja (Chapter 5 Bagian II). Eksplorasi materi terbagi ke dalam dua pilar utama. Pilar pertama membedah disiplin **Pengontrolan Lapisan Data Link (*Data Link Controls*)**, mencakup perbandingan metodologi pembingkaian frame (*Character-Oriented DLE stuffing, Bit-Oriented HDLC bit stuffing, PPP byte stuffing via XOR escape, dan Generic Framing Procedure / GFP ITU-T G.7041*), arsitektur Point-to-Point Protocol (PPP) beserta protokol negosiasi LCP/NCP dan otentikasi (PAP vs CHAP), serta protokol High-Level Data Link Control (HDLC) dengan mode transfer NRM/ABM dan anatomi medan kontrol (frame I, S, U). Pilar kedua mendekomposisi sains **Pembagian Saluran (*Link Sharing*) melalui Multiplexing Statistik**, menyelidiki trade-off fundamental antara penundaan (*delay*) dan efisiensi pemanfaatan saluran, karakterisasi empiris paket Internet (CAIDA), pemodelan antrean stokastik ($M/M/1/K$, $M/M/1$, dan $M/D/1$ dengan teorema pemotongan delay 50%), fenomena keunggulan skala agregasi bandwidth (*economy of scale*), batas teoritis goodput akibat overhead header, serta teknik interpolasi percakapan suara digital (*Digital Speech Interpolation / DSI*) berbasis kalkulasi binomial kehilangan suara (*fractional speech loss*).

---

## **📑 Daftar Isi**

- [[#1. Pengontrolan Lapisan Data Link (Data Link Controls)|1. Pengontrolan Lapisan Data Link (Data Link Controls)]]
  - [[#1.1 Karakteristik dan Taksonomi Layanan Protokol Data Link|1.1 Karakteristik dan Taksonomi Layanan Protokol Data Link]]
  - [[#1.2 Metodologi Pembingkaian Data (Framing Mechanisms)|1.2 Metodologi Pembingkaian Data (Framing Mechanisms)]]
    - [[#1.2.1 Pembingkaian Berorientasi Karakter dan DLE Byte Stuffing|1.2.1 Pembingkaian Berorientasi Karakter dan DLE Byte Stuffing]]
    - [[#1.2.2 Pembingkaian Berorientasi Bit dan HDLC Bit Stuffing|1.2.2 Pembingkaian Berorientasi Bit dan HDLC Bit Stuffing]]
    - [[#1.2.3 Pembingkaian Point-to-Point Protocol (PPP) dan Byte Stuffing Berbasis XOR|1.2.3 Pembingkaian Point-to-Point Protocol (PPP) dan Byte Stuffing Berbasis XOR]]
    - [[#1.2.4 Generic Framing Procedure (GFP ITU-T G.7041) dan Sinkronisasi Tiga Status|1.2.4 Generic Framing Procedure (GFP ITU-T G.7041) dan Sinkronisasi Tiga Status]]
  - [[#1.3 Protokol Point-to-Point (Point-to-Point Protocol / PPP)|1.3 Protokol Point-to-Point (Point-to-Point Protocol / PPP)]]
    - [[#1.3.1 Arsitektur Berlapis PPP: LCP dan Rangkaian NCP|1.3.1 Arsitektur Berlapis PPP: LCP dan Rangkaian NCP]]
    - [[#1.3.2 Format Struktur Frame PPP dan Bukti Tangkapan Paket Ethereal|1.3.2 Format Struktur Frame PPP dan Bukti Tangkapan Paket Ethereal]]
    - [[#1.3.3 Mesin Transisi Status Enam Fase Siklus Hidup PPP|1.3.3 Mesin Transisi Status Enam Fase Siklus Hidup PPP]]
    - [[#1.3.4 Protokol Otentikasi Pengguna: PAP vs CHAP Kriptografis|1.3.4 Protokol Otentikasi Pengguna: PAP vs CHAP Kriptografis]]
    - [[#1.3.5 Analisis Alur Lengkap Negosiasi Koneksi Modem ISP Riil|1.3.5 Analisis Alur Lengkap Negosiasi Koneksi Modem ISP Riil]]
  - [[#1.4 Protokol Kendali Tautan Data Tingkat Tinggi (High-Level Data Link Control / HDLC)|1.4 Protokol Kendali Tautan Data Tingkat Tinggi (High-Level Data Link Control / HDLC)]]
    - [[#1.4.1 Model Entitas Arsitektur Data Link: DLSAP, DLSDU, dan DLPDU|1.4.1 Model Entitas Arsitektur Data Link: DLSAP, DLSDU, dan DLPDU]]
    - [[#1.4.2 Mode Transfer Data: Normal Response Mode (NRM) vs Asynchronous Balanced Mode (ABM)|1.4.2 Mode Transfer Data: Normal Response Mode (NRM) vs Asynchronous Balanced Mode (ABM)]]
    - [[#1.4.3 Format Struktur Frame HDLC dan Anatomi Medan Kontrol|1.4.3 Format Struktur Frame HDLC dan Anatomi Medan Kontrol]]
    - [[#1.4.4 Tiga Kategori Frame HDLC: Information (I), Supervisory (S), dan Unnumbered (U)|1.4.4 Tiga Kategori Frame HDLC: Information (I), Supervisory (S), dan Unnumbered (U)]]
    - [[#1.4.5 Siklus Pembentukan Koneksi, Operasi Polling NRM, dan Transfer Dupleks Penuh ABM|1.4.5 Siklus Pembentukan Koneksi, Operasi Polling NRM, dan Transfer Dupleks Penuh ABM]]
    - [[#1.4.6 Pengendalian Aliran HDLC Menggunakan Frame Supervisi RNR dan RR|1.4.6 Pengendalian Aliran HDLC Menggunakan Frame Supervisi RNR dan RR]]
- [[#2. Pembagian Saluran Transmisi Melalui Multiplexing Statistik (Link Sharing)|2. Pembagian Saluran Transmisi Melalui Multiplexing Statistik (Link Sharing)]]
  - [[#2.1 Hakikat Multiplexing Statistik dan Komparasi Saluran Khusus vs Saluran Bersama|2.1 Hakikat Multiplexing Statistik dan Komparasi Saluran Khusus vs Saluran Bersama]]
  - [[#2.2 Penyanggaan Inheren pada Arsitektur Sakelar Paket|2.2 Penyanggaan Inheren pada Arsitektur Sakelar Paket]]
  - [[#2.3 Pemodelan Sistem Antrean Multiplexer dan Dekomposisi Komponen Penundaan|2.3 Pemodelan Sistem Antrean Multiplexer dan Dekomposisi Komponen Penundaan]]
  - [[#2.4 Karakteristik Statistik Paket Internet Nyata (Pengukuran Empiris CAIDA)|2.4 Karakteristik Statistik Paket Internet Nyata (Pengukuran Empiris CAIDA)]]
  - [[#2.5 Teori Antrean Matematika untuk Jaringan Komunikasi Data|2.5 Teori Antrean Matematika untuk Jaringan Komunikasi Data]]
    - [[#2.5.1 Proses Kedatangan Poisson dan Distribusi Eksponensial Waktu Layanan|2.5.1 Proses Kedatangan Poisson dan Distribusi Eksponensial Waktu Layanan]]
    - [[#2.5.2 Model Antrean Kapasitas Terbatas M/M/1/K: Rumus Luapan dan Analisis Kurva M/M/1/10|2.5.2 Model Antrean Kapasitas Terbatas M/M/1/K: Rumus Luapan dan Analisis Kurva M/M/1/10]]
    - [[#2.5.3 Model Antrean Buffer Tak Terbatas M/M/1 dan Batas Kestabilan Sistem|2.5.3 Model Antrean Buffer Tak Terbatas M/M/1 dan Batas Kestabilan Sistem]]
    - [[#2.5.4 Komparasi Analitis Antrean M/M/1 vs M/D/1: Teorema Pemotongan Delay 50%|2.5.4 Komparasi Analitis Antrean M/M/1 vs M/D/1: Teorema Pemotongan Delay 50%]]
  - [[#2.6 Efek Keunggulan Skala dalam Agregasi Lebar Pita (Economy of Scale)|2.6 Efek Keunggulan Skala dalam Agregasi Lebar Pita (Economy of Scale)]]
  - [[#2.7 Dampak Beban Overhead Tajuk terhadap Goodput Maksimum Efektif|2.7 Dampak Beban Overhead Tajuk terhadap Goodput Maksimum Efektif]]
  - [[#2.8 Burst Multiplexing dan Interpolasi Percakapan Suara Digital (DSI)|2.8 Burst Multiplexing dan Interpolasi Percakapan Suara Digital (DSI)]]
    - [[#2.8.1 Karakteristik Statistik Percakapan Manusia dan Konsep DSI Tanpa Penyangga|2.8.1 Karakteristik Statistik Percakapan Manusia dan Konsep DSI Tanpa Penyangga]]
    - [[#2.8.2 Penurunan Formula Binomial Kehilangan Suara (Fractional Speech Loss)|2.8.2 Penurunan Formula Binomial Kehilangan Suara (Fractional Speech Loss)]]
    - [[#2.8.3 Analisis Kurva Speech Loss vs Trunks dan Keuntungan Multiplexing|2.8.3 Analisis Kurva Speech Loss vs Trunks dan Keuntungan Multiplexing]]
  - [[#2.9 Pensaklaran Paket Suara (Voice over Packet Networks / VoIP)|2.9 Pensaklaran Paket Suara (Voice over Packet Networks / VoIP)]]
- [[#3. Rangkuman Bab|3. Rangkuman Bab]]
- [[#4. Peta Konsep|4. Peta Konsep]]
- [[#5. Tag dan Link Terkait|5. Tag dan Link Terkait]]

---

## **1. Pengontrolan Lapisan Data Link (Data Link Controls)**

### **1.1 Karakteristik dan Taksonomi Layanan Protokol Data Link**

Lapisan Data Link (*Data Link Layer*) beroperasi tepat di atas Lapisan Fisik, menjembatani komunikasi data antarperangkat yang terhubung langsung melalui media transmisi fisik titik-ke-titik (*point-to-point wire-like link*), jaringan wilayah lokal (*Local Area Network / LAN*), maupun sambungan jaringan wilayah luas (*Wide Area Network / WAN*).

![[kdjk-p7-data-link-protocols-services-01.png]]

> [!info] Dekonstruksi Karakteristik dan Layanan Protokol Data Link
> - **Karakteristik Lingkungan Operasi:**
>   - Beroperasi di atas sistem fisik yang terhubung langsung (*directly connected*).
>   - Frame data dapat mengalami kerusakan bit (*corrupted*) akibat derau atau hilang (*lost*), namun frame yang berhasil diterima **dijamin tiba berurutan (*no out-of-sequence frames*)** karena tidak ada jalur alternatif.
> - **Enam Layanan Inti Data Link:**
>   1. **Pembingkaian (*Framing*):** Menandai batas awal dan akhir dari setiap blok data PDU (frame).
>   2. **Pengendalian Kesalahan (*Error Control*):** Mendeteksi kesalahan bit via kode CRC/FCS dan memicu retransmisi lokal (ARQ).
>   3. **Pengendalian Aliran (*Flow Control*):** Mengatur kecepatan transmisi agar tidak membanjiri buffer stasiun penerima.
>   4. **Multipleksing (*Multiplexing*):** Memungkinkan berbagai protokol lapisan jaringan (IP, IPX, AppleTalk) berbagi satu sambungan data link yang sama melalui tanda pengenal protokol (*protocol tag*).
>   5. **Pemeliharaan Tautan (*Link Maintenance*):** Mengelola siklus aktivasi, pengujian kualitas sinyal, dan pemutusan sambungan fisik.
>   6. **Keamanan (*Security*):** Menyediakan mekanisme otentikasi identitas pengguna dan enkripsi muatan data.
> - **Standar Industri Nyata:** PPP (sambungan dial-up, modem, dan DSL), HDLC (jalur serial leased-line), Ethernet IEEE 802.3 (jaringan kabel LAN), dan Wi-Fi IEEE 802.11 (jaringan nirkabel LAN).

---

### **1.2 Metodologi Pembingkaian Data (Framing Mechanisms)**

Lapisan fisik hanya menyediakan fasilitas transmisi aliran bit kontinu (*raw physical bit stream*). Tanggung jawab utama lapisan data link adalah mengonversi aliran bit mentah tersebut menjadi blok-blok diskret yang disebut **Frame**, serta mengekstrak kembali frame menjadi aliran bit saat diterima.

![[kdjk-p7-framing-bitstream-mapping-02.png]]

Secara historis dan teknis, terdapat empat metodologi utama dalam menentukan batas-batas (*boundaries*) sebuah frame:
1. **Pencacahan Karakter (*Character Counts*):** Menyertakan sebuah medan bilangan pada tajuk frame yang menyatakan total karakter di dalam frame. *Kelemahan fatal:* jika bit pada medan pencacah mengalami galat akibat derau, stasiun penerima akan mengalami desinkronisasi batas frame secara permanen (*framing synchronization failure*).
2. **Karakter Kendali Khusus (*Control Characters*):** Menggunakan karakter kode ASCII khusus (seperti `STX`, `ETX`, `DLE`) pada transmisi berorientasi karakter.
3. **Pola Bendera Bit (*Bit Flags*):** Menggunakan pola biner unik (seperti `01111110`) yang disisipkan di awal dan akhir frame pada transmisi berorientasi bit.
4. **Pemeriksaan Redundansi Siklik (*CRC Checks & Length Indicators*):** Memadukan penunjuk panjang frame dengan proteksi kode pendeteksi galat CRC (standar modern GFP).

#### **1.2.1 Pembingkaian Berorientasi Karakter dan DLE Byte Stuffing**

Pada masa awal telekomunikasi berbasis kode ASCII (7-bit atau 8-bit), karakter-karakter yang memiliki nilai heksadesimal di bawah `0x20` ditetapkan sebagai karakter kendali tak-tercetak (*nonprintable control characters*).
- **Pembatas Standar:**
  - `STX` (*Start of Text*, `0x02`): Menandai permulaan muatan frame.
  - `ETX` (*End of Text*, `0x03`): Menandai penutupan muatan frame.

Masalah muncul saat muatan data memuat informasi biner sembarang (seperti citra, berkas biner, atau suara terkompresi) yang secara kebetulan memuat pola biner `0x03`. Penerima akan keliru menganggap pola tersebut sebagai penutup frame prematur.

Untuk mengatasinya, diciptakan teknik **Penyisipan Bita (*Byte Stuffing / Character Stuffing*)** menggunakan karakter kendali pelolosan **Data Link Escape (DLE = `0x10`)**:

![[kdjk-p7-character-oriented-framing-dle-03.png]]

> [!important] Aturan Operasi DLE Byte Stuffing
> 1. **Pembatas Frame Resmi:** Batas awal frame didefinisikan sebagai pasangan karakter `DLE STX`, dan batas akhir frame didefinisikan sebagai `DLE ETX`.
> 2. **Aturan Penyisipan di Pemancar:** Jika karakter `DLE` (`0x10`) muncul secara alami di dalam muatan data pengguna, pemancar secara otomatis menyisipkan karakter `DLE` ekstra tepat di depannya.
> 3. **Aturan Pemulihan di Penerima:**
>    - Seluruh karakter `DLE` di dalam badan frame selalu muncul **berpasangan ganda (`DLE DLE`)**. Penerima membuang satu `DLE` dan memperlakukan `DLE` kedua sebagai data murni.
>    - Jika karakter `DLE` muncul tunggal diikuti oleh `STX` atau `ETX`, penerima mengenalinya sebagai tanda batas frame resmi.

#### **1.2.2 Pembingkaian Berorientasi Bit dan HDLC Bit Stuffing**

Protokol modern berorientasi bit (*bit-oriented*) tidak mengasumsikan struktur berbasis kelipatan bita (karakter), melainkan memperlakukan muatan sebagai deretan bit acak dengan panjang sembarang (*any number of bits*).

Standar **HDLC (High-Level Data Link Control)** menetapkan sebuah pola biner unik berukuran 8 bit yang disebut **Bendera (*Flag*)**:

$$\text{Pola Flag HDLC} = \mathbf{01111110} \quad (0\text{x}7\text{E})$$

Untuk mencegah kemunculan pola flag `01111110` di dalam muatan data pengguna yang dapat memicu deteksi penutupan frame palsu, HDLC menerapkan algoritma perangkat keras **Bit Stuffing**:

![[kdjk-p7-hdlc-framing-bit-stuffing-rule-04.png]]
![[kdjk-p7-bit-stuffing-destuffing-example-05.png]]

> [!important] Algoritma Bit Stuffing dan Destuffing HDLC
> - **Di Sisi Pemancar (*Transmitter*):**
>   Pemancar memantau aliran bit muatan secara terus-menerus. Setiap kali pemancar mendeteksi **lima buah bit 1 berturut-turut (`11111`)**, pemancar secara otomatis **menyisipkan satu bit 0 ekstra** tepat setelah bit 1 kelima, terlepas dari apakah bit aslinya adalah 0 atau 1!
> - **Di Sisi Penerima (*Receiver*):**
>   Penerima memantau aliran bit yang masuk. Setiap kali mendeteksi lima bit 1 berturut-turut (`11111`), penerima segera memeriksa nilai bit ke-6:
>   1. Jika bit ke-6 bernilai `0`: Bit tersebut dipastikan merupakan bit sisipan buatan pemancar. Penerima secara otomatis **membuang (*destuffs*) bit 0 tersebut**, mengembalikan aliran data asli ke kondisi semula.
>   2. Jika bit ke-6 bernilai `1` dan bit ke-7 bernilai `0` (pola `01111110`): Penerima mendeteksi penanda **Flag resmi** (awal atau akhir frame).
>   3. Jika bit ke-6 bernilai `1` dan bit ke-7 bernilai `1` (pola `1111111`): Telah terjadi pelanggaran pembingkaian (*framing error* / sinyal *abort*), dan frame langsung dibatalkan.

#### **1.2.3 Pembingkaian Point-to-Point Protocol (PPP) dan Byte Stuffing Berbasis XOR**

**Point-to-Point Protocol (PPP)** mengadopsi format struktur frame yang mirip dengan HDLC, namun beroperasi pada lingkungan berorientasi bita (*byte-oriented*) dengan muatan berupa kelipatan bulat bita (*integer number of bytes*).

![[kdjk-p7-ppp-frame-structure-fields-06.png]]
![[kdjk-p7-ppp-frame-format-details-09.png]]

> [!info] Dekonstruksi Medan Frame PPP
> - **Flag (`01111110` / `0x7E`, 1 bita):** Penanda batas awal dan akhir frame.
> - **Address (`11111111` / `0xFF`, 1 bita):** Alamat siaran standar (*broadcast*); seluruh stasiun wajib menerima frame ini.
> - **Control (`00000011` / `0x03`, 1 bita):** Menandakan *Unnumbered Information (UI)*; PPP secara default beroperasi tanpa nomor urut data link (keandalan diserahkan ke TCP).
> - **Protocol (1 atau 2 bita):** Mengidentifikasi tipe protokol lapisan jaringan pada muatan data:
>   - `0x0021`: Protokol Internet IPv4.
>   - `0x8021`: Internet Protocol Control Protocol (IPCP).
>   - `0xC021`: Link Control Protocol (LCP).
>   - `0xC023`: Password Authentication Protocol (PAP).
>   - `0xC223`: Challenge Handshake Authentication Protocol (CHAP).
> - **Information (Panjang variabel):** Muatan data paket pengguna (default MTU = 1500 bita).
> - **Frame Check Sequence (FCS, 2 atau 4 bita):** Kode deteksi kesalahan CRC-16 (default) atau CRC-32.

Pada sambungan asinkron, PPP mencegah kemunculan pola flag `0x7E` di dalam badan frame menggunakan teknik **Penyisipan Bita Berbasis XOR (*Byte Stuffing with XOR Escape*)**:

![[kdjk-p7-ppp-byte-stuffing-escape-xor-07.png]]

> [!important] Aturan Operasi Byte Stuffing PPP
> - PPP menetapkan karakter pelolosan kontrol: **Control Escape = `0x7D` (`01111101`)**.
> - Jika bita bernilai `0x7E` atau `0x7D` muncul di dalam muatan data pengguna:
>   1. Bita tersebut digantikan oleh karakter escape `0x7D`.
>   2. Tepat di belakangnya disisipkan bita asli yang telah dikenai operasi logika bitwise XOR dengan konstanta `0x20` (`00100000` biner):
>
> $$\text{Bita Tersisip} = \text{Bita Asli} \oplus 0\text{x}20$$
>
> **Contoh Transformasi Transmisi:**
> - Bita `0x7E` diubah menjadi pasangan dua bita: `0x7D` diikuti oleh $0\text{x}7\text{E} \oplus 0\text{x}20 = \mathbf{0\text{x}5\text{E}}$.
> - Bita `0x7D` diubah menjadi pasangan dua bita: `0x7D` diikuti oleh $0\text{x}7\text{D} \oplus 0\text{x}20 = \mathbf{0\text{x}5\text{D}}$.
> - **Kerentanan Keamanan:** Ukuran frame PPP dapat menggelembung tak terduga (*unpredictable frame inflation*). Penyerang yang sengaja membanjiri muatan dengan bita `0x7D` dan `0x7E` dapat melipatgandakan kebutuhan lebar pita transmisi secara sewenang-wenang.

#### **1.2.4 Generic Framing Procedure (GFP ITU-T G.7041) dan Sinkronisasi Tiga Status**

Pada jaringan transmisi optik sinkron berkecepatan tinggi seperti **SONET/SDH**, teknik stuffing bita atau bit yang menghasilkan variasi ukuran frame tidak dapat ditoleransi. Standar **Generic Framing Procedure (GFP / ITU-T G.7041)** menggabungkan indikasi panjang frame dengan proteksi kode CRC.

![[kdjk-p7-gfp-frame-structure-08.png]]

> [!info] Dekonstruksi Medan Frame GFP
> - **Core Header (4 bita):**
>   - **Payload Length Indicator (PLI, 2 bita):** Menyatakan panjang eksak area muatan GFP dalam satuan bita (maksimum 65.535 bita). Penerima cukup mencacah bita sebanyak nilai PLI untuk menemukan akhir frame.
>   - **Core Header Error Control (cHEC, 2 bita):** Kode CRC-16 yang memproteksi medan PLI. Mampu melakukan koreksi kesalahan 1-bit (*single-bit error correction*) dan deteksi kesalahan multi-bit.
> - **Payload Header (4 hingga 64 bita):** Memuat Type Field (2B), Type Header Error Control (tHEC, 2B), dan GFP Extension Headers (GEH, 0-60B).
> - **GFP Payload Area:** Membawa paket data Ethernet (mode *Frame-mapped*) atau data perangkat penyimpanan SAN (mode *Transparent*).

Untuk menjaga kestabilan sinkronisasi batas frame di atas aliran bita optik tanpa flag fisik, GFP mengimplementasikan **Mesin Sinkronisasi Tiga Status (*Three-State Synchronization State Machine*)**:
1. **Hunt State:** Penerima memeriksa setiap blok 4 bita yang bergeser satu demi satu bita untuk melihat apakah nilai CRC-16 cocok dengan cHEC. Jika cocok, penerima berpindah ke *Pre-sync State*.
2. **Pre-sync State:** Penerima menggunakan nilai PLI tentatif untuk melompat ke posisi frame berikutnya. Jika verifikasi cHEC berhasil secara konsisten sebanyak $N$ frame berturut-turut, sistem berpindah ke *Sync State*. Jika gagal, sistem kembali ke *Hunt State*.
3. **Sync State (Status Sinkron Normal):** Penerima mengekstrak muatan data secara berkesinambungan. Jika terjadi galat 1-bit pada PLI, cHEC mengoreksinya secara otomatis. Jika terdeteksi galat tak-terkoreksi (*uncorrectable multi-bit error*), sistem kembali ke *Hunt State*.
- **Pengacakan Muatan (*Scrambling*):** Seluruh muatan GFP diacak menggunakan generator polinomial $1 + x^{43}$ untuk mencegah pola deretan bit 0 panjang yang dapat melumpuhkan sistem penguncian fase jam detak pada perangkat optik SONET.

---

### **1.3 Protokol Point-to-Point (Point-to-Point Protocol / PPP)**

#### **1.3.1 Arsitektur Berlapis PPP: LCP dan Rangkaian NCP**

PPP dirancang sebagai protokol data link multiguna yang mampu beroperasi di atas berbagai fasilitas transmisi fisik titik-ke-titik: jalur modem telepon ($30\text{ kbps}$), Packet over SONET ($600\text{ Mbps} - 10\text{ Gbps}$), hingga **PPP over Ethernet (PPPoE / RFC 2516)** pada instalasi broadband DSL.

Arsitektur modular PPP dibangun oleh tiga komponen utama:
1. **Mekanisme Pembingkaian dan Deteksi Kesalahan:** Enkapsulasi paket IP ke dalam frame mirip HDLC dengan proteksi CRC.
2. **Link Control Protocol (LCP):** Bertugas menegosiasikan opsi pembentukan saluran, menguji kelayakan jalur fisik, menegosiasikan ukuran MTU dan metode otentikasi, serta melepaskan koneksi saat sesi selesai.
3. **Keluarga Network Control Protocols (NCP):** Protokol khusus untuk setiap keluarga lapisan jaringan guna mengonfigurasi parameter lapisan-3. Pada jaringan Internet, **IP Control Protocol (IPCP / RFC 1332)** bertanggung jawab menegosiasikan dan mengalokasikan alamat IP publik secara dinamis kepada pengguna.

#### **1.3.2 Format Struktur Frame PPP dan Bukti Tangkapan Paket Ethereal**

Berikut adalah bukti tangkapan paket (*packet capture*) nyata dari frame PPP:

![[kdjk-p7-ppp-ethereal-packet-capture-10.png]]

> [!info] Analisis Tangkapan Paket Header PPP
> - Field `Address: 0xff` merepresentasikan alamat siaran (*all stations*).
> - Field `Control: 0x03` mengindikasikan frame tanpa nomor urut (*Unnumbered Information*).
> - Field `Protocol: Multilink (0x003d)` menandakan bahwa muatan membawa data protokol PPP Multilink, membuktikan kapabilitas PPP dalam mengagregasikan beberapa tautan fisik ke dalam satu sambungan logis tunggal.

#### **1.3.3 Mesin Transisi Status Enam Fase Siklus Hidup PPP**

Siklus hidup operasional sambungan PPP dari komputer rumah (*Home PC*) menuju penyedia layanan Internet (*ISP*) dikendalikan oleh mesin status transisi 6-fase:

![[kdjk-p7-ppp-phases-state-machine-11.png]]

> [!info] Dekonstruksi Enam Fase PPP
> 1. **Fase Mati (*Dead Phase*):** Tautan fisik belum aktif (belum ada sinyal pembawa / *carrier* modem).
> 2. **Fase Pembentukan (*Establish Phase*):** Sinyal pembawa terdeteksi (*carrier detected*). PC dan router ISP saling bertukar paket **LCP** untuk menegosiasikan parameter sambungan (ukuran MTU, algoritma kompresi, dan metode otentikasi yang disepakati).
> 3. **Fase Otentikasi (*Authenticate Phase*):** Identitas pengguna diverifikasi menggunakan protokol yang telah dinegosiasikan (PAP atau CHAP). Jika otentikasi gagal, koneksi langsung dibatalkan (*Failed* $\to$ *Terminate*).
> 4. **Fase Jaringan (*Network Phase*):** Setelah otentikasi sukses, paket **NCP (IPCP)** dipertukarkan untuk mengonfigurasi lapisan jaringan, termasuk pemberian alamat IP dinamis kepada PC klien.
> 5. **Fase Terbuka (*Open Phase*):** Sambungan beroperasi penuh. Aliran paket data IP pengguna ditransmisikan secara dua arah melintasi tautan data link.
> 6. **Fase Pemutusan (*Terminate Phase*):** Pengguna menutup sesi. Paket NCP merilis alokasi alamat IP kembali ke ISP, paket LCP menutup sambungan data link, modem memutuskan sambungan (*modem hangs up*), dan status kembali ke *Dead*.

#### **1.3.4 Protokol Otentikasi Pengguna: PAP vs CHAP Kriptografis**

PPP mendukung dua mekanisme otentikasi utama dengan tingkat keamanan yang sangat bertolak belakang:

##### **A. Password Authentication Protocol (PAP)**
- Penginisiasi mengirimkan *Username* dan *Password* secara langsung dalam format **teks polos (*unencrypted plaintext*)** ke server ISP.
- Server membalas dengan pesan *Authentication-Ack* atau *Authentication-Nak*.
- **Kerentanan Kritis:** Sangat rentan terhadap penyadapan pasif (*eavesdropping*) pada saluran telepon atau media perantara.

##### **B. Challenge-Handshake Authentication Protocol (CHAP)**
- Penginisiasi dan server menyimpan kunci rahasia bersama (*shared secret key*) yang tidak pernah dikirimkan melintasi jaringan.
- **Mekanisme Jabat Tangan 3-Arah CHAP:**
  1. Server mengirimkan pesan tantangan (*Challenge*) berupa nomor acak (*random nonce*) dan ID sesi.
  2. Klien menghitung tanda tangan kriptografis satu arah menggunakan fungsi hash MD5 terhadap gabungan nomor acak, ID sesi, dan kunci rahasia bersama:
     $$\text{Respons Hash} = \text{MD5}(\text{ID} + \text{Shared Secret} + \text{Random Nonce})$$
     Klien mengirimkan hasil hash tersebut sebagai respons.
  3. Server melakukan komputasi hash independen yang sama. Jika kedua nilai hash cocok, server mengirimkan konfirmasi sukses.
- **Keunggulan:** Tahan terhadap penyadapan kata sandi dan serangan putar-ulang (*replay attacks*). Server dapat mengirimkan tantangan baru secara berkala selama sesi aktif untuk memverifikasi bahwa sambungan belum dibajak.

#### **1.3.5 Analisis Alur Lengkap Negosiasi Koneksi Modem ISP Riil**

Tangkapan paket penganalisis protokol berikut memperlihatkan urutan kronologis pembentukan koneksi PPP:

![[kdjk-p7-ppp-connection-setup-capture-12.png]]

> [!info] Analisis Kronologis Tangkapan Paket PPP Dial-Up
> 1. **LCP Setup (Frame 1-9):** Pertukaran paket `PPP LCP Configuration Request`, `Configuration Reject`, dan `Configuration Ack` pada $t = 0{,}00\text{ s}$ hingga $t = 5{,}22\text{ s}$ untuk menyepakati parameter fisik dan memilih protokol otentikasi PAP (`Authentication protocol: Password Authentication Protocol (0xc023)`).
> 2. **PAP Authentication (Frame 10-11):** Pengiriman paket `PPP PAP Authenticate-Request` oleh klien pada $t = 5{,}22\text{ s}$ dan balasan verifikasi sukses `PPP PAP Authenticate-Ack` dari ISP pada $t = 5{,}42\text{ s}$.
> 3. **IP NCP Setup (Frame 12-20):** Pertukaran paket `PPP IPCP Configuration Request`, `Configuration Ack`, dan `Configuration Nak` untuk menegosiasikan kompresi header TCP/IP dan menetapkan alamat IP dinamis klien sebelum transfer data aplikasi dimulai.

---

### **1.4 Protokol Kendali Tautan Data Tingkat Tinggi (High-Level Data Link Control / HDLC)**

#### **1.4.1 Model Entitas Arsitektur Data Link: DLSAP, DLSDU, dan DLPDU**

HDLC merupakan standar internasional (ISO) yang diturunkan dari arsitektur *Synchronous Data Link Control (SDLC)* milik IBM. Konsep HDLC menjadi fondasi bagi keluarga protokol komunikasi modern seperti LAPB pada X.25, LAPD pada ISDN, dan LAPM pada pensinyalan jaringan seluler.

![[kdjk-p7-hdlc-data-link-entity-model-13.png]]

> [!info] Dekonstruksi Model Entitas Data Link HDLC
> - **Lapisan Jaringan (*Network Layer*):** Menyerahkan unit data paket yang disebut **Network Layer Protocol Data Unit (NLPDU)** atau **Data Link Service Data Unit (DLSDU)** melalui titik akses layanan **Data Link Service Access Point (DLSAP)**.
> - **Lapisan Data Link (*Data Link Layer*):** Membungkus DLSDU dengan menambahkan tajuk kendali dan ekor CRC, menghasilkan unit data frame yang disebut **Data Link Protocol Data Unit (DLPDU)**.
> - **Lapisan Fisik (*Physical Layer*):** Memetakan DLPDU ke dalam aliran bit biner untuk ditransmisikan melintasi media fisik antarsimpul.

#### **1.4.2 Mode Transfer Data: Normal Response Mode (NRM) vs Asynchronous Balanced Mode (ABM)**

HDLC mendefinisikan dua konfigurasi stasiun dan mode transfer data utama:

![[kdjk-p7-hdlc-transfer-modes-nrm-abm-14.png]]

> [!info] Dua Mode Transfer Data HDLC
> 1. **Normal Response Mode (NRM):**
>    - Digunakan pada topologi saluran multi-titik (*multidrop / multidrop polling lines*).
>    - Terdiri dari satu **Stasiun Primer (*Primary Station*)** dan beberapa **Stasiun Sekunder (*Secondary Stations*)**.
>    - Stasiun Primer memegang kendali mutlak: stasiun sekunder **hanya diizinkan mengirim data jika diminta secara eksplisit (*polled*)** oleh primer melalui perintah khusus.
> 2. **Asynchronous Balanced Mode (ABM):**
>    - Digunakan pada saluran titik-ke-titik dupleks penuh (*full-duplex point-to-point links*).
>    - Kedua stasiun bertindak sebagai **Stasiun Gabungan (*Combined Stations*)** yang setara (*balanced*), mampu memancarkan perintah (*commands*) dan respons (*responses*) secara mandiri tanpa menunggu izin polling pihak lain. Mode ini merupakan mode operasional standar pada sambungan router modern.

#### **1.4.3 Format Struktur Frame HDLC dan Anatomi Medan Kontrol**

Struktur frame HDLC memuat lima medan terdefinisi kaku:

![[kdjk-p7-hdlc-frame-format-structure-15.png]]

- **Flag (8 bit):** Pola biner `01111110` (`0x7E`) di awal dan akhir frame.
- **Address (1 atau beberapa oktet):** Mengidentifikasi stasiun sekunder tujuan (pada perintah) atau stasiun sekunder pengirim (pada respons).
- **Control (1 atau 2 oktet):** Medan paling kritis yang menentukan seluruh fungsionalitas logika protokol HDLC.
- **Information (Panjang variabel):** Memuat paket data pengguna (hanya hadir pada I-frame dan UI-frame).
- **Frame Check Sequence (FCS, 16 atau 32 bit):** Kode redundansi siklik CRC standar ITU-T.

#### **1.4.4 Tiga Kategori Frame HDLC: Information (I), Supervisory (S), dan Unnumbered (U)**

Struktur bit pada **Medan Kontrol (*Control Field*)** membedakan HDLC ke dalam tiga kategori frame:

![[kdjk-p7-hdlc-control-field-formats-16.png]]

##### **A. Information Frames (I-Frames)**
- **Struktur Bit:** Bit 1 bernilai `0`. Bit 2–4 memuat nomor urut kirim $N(S)$, bit 5 adalah bit Poll/Final ($P/F$), dan bit 6–8 memuat nomor urut konfirmasi penerimaan $N(R)$.
- **Fungsi:** Membawa data muatan pengguna lapisan atas sekaligus mengonfirmasi paket arah sebaliknya (*piggybacked positive ACK*). Nilai $N(R)$ mengonfirmasi bahwa seluruh frame hingga nomor $N(R) - 1$ telah diterima dengan benar.
- Rentang penomoran urut: 3 bit (jendela maksimum 7) atau format diperluas 7 bit (jendela maksimum 127).

##### **B. Supervisory Frames (S-Frames)**
- **Struktur Bit:** Dua bit pertama bernilai `10`. Bit 3–4 memuat kode fungsi supervisi ($SS$), bit 5 adalah bit $P/F$, dan bit 6–8 memuat nomor urut konfirmasi $N(R)$. S-frame tidak membawa muatan data informasi.
- **Empat Tipe Kode S-Frame ($SS$):**
  1. **Receive Ready (RR, $SS = 00$):** Mengonfirmasi seluruh frame hingga $N(R) - 1$ saat tidak ada data arah balik untuk *piggybacking*.
  2. **REJECT (REJ, $SS = 01$):** Sinyal NAK untuk protokol **Go-Back-N**. Mengindikasikan frame $N(R)$ rusak atau hilang; pengirim diwajibkan memancarkan ulang mulai dari frame $N(R)$ dan seluruh frame sesudahnya.
  3. **Receive Not Ready (RNR, $SS = 10$):** Mengonfirmasi frame hingga $N(R) - 1$ sekaligus **meminta penghentian sementara transmisi I-frame** akibat buffer penerima penuh (*flow control*).
  4. **Selective REJECT (SREJ, $SS = 11$):** Sinyal NAK untuk protokol **Selective Repeat**. Meminta retransmisi eksklusif hanya untuk satu frame spesifik $N(R)$.

##### **C. Unnumbered Frames (U-Frames)**
- **Struktur Bit:** Dua bit pertama bernilai `11`. Memuat 5 bit pengubah fungsi ($M$) yang terbagi di posisi bit 3–4 dan 6–8. Tidak memuat nomor urut.
- **Fungsi Utama U-Frame:**
  - **Manajemen Mode Sambungan:** `SABM` (*Set Asynchronous Balanced Mode*), `UA` (*Unnumbered Acknowledgment*), `DISC` (*Disconnect*).
  - **Transfer Data Khusus:** `UI` (*Unnumbered Information* untuk pengiriman data tanpa jaminan keandalan).
  - **Pemulihan Kegagalan Kritis:** `FRMR` (*Frame Reject* saat frame memiliki FCS valid namun memuat semantik ilegal), `RSET` (*Reset* penomoran urut), `XID` (*Exchange Identification* parameter stasiun).

#### **1.4.5 Siklus Pembentukan Koneksi, Operasi Polling NRM, dan Transfer Dupleks Penuh ABM**

##### **A. Pembentukan dan Pelepasan Koneksi Dasar**

![[kdjk-p7-hdlc-connection-setup-release-17.png]]

> [!info] Alur Pertukaran Frame Kendali Sambungan
> 1. Inisiasi: Stasiun pengirim mentransmisikan frame U `SABM` untuk meminta pembentukan saluran ABM.
> 2. Konfirmasi: Stasiun penerima menyetujui dengan membalas frame U `UA`.
> 3. Transfer Data: Pertukaran I-frame berlangsung bolak-balik.
> 4. Terminasi: Stasiun mengirim frame U `DISC` untuk menutup tautan, yang dibalas kembali dengan `UA`.

##### **B. Contoh Alur Pertukaran Mode NRM (Polling Multi-titik)**

![[kdjk-p7-hdlc-nrm-polling-exchange-18.png]]

> [!info] Analisis Diagram Waktu NRM Polling
> - Stasiun Primer A melakukan polling ke Sekunder B: `B, RR, 0, P=1` (meminta stasiun B mengirim data).
> - Stasiun B membalas dengan mengirim 3 frame informasi berturut-turut: `B, I, 0, 0`, `B, I, 1, 0`, dan frame terakhir `B, I, 2, 0, F=1` (bit Final diaktifkan menandakan transmisi stasiun B telah usai).
> - **Penanganan Galat Frame 1:** Frame 1 stasiun B mengalami kerusakan di kanal. Primer A mendeteksi galat dan mengirimkan penolakan selektif `B, SREJ, 1`.
> - Primer A kemudian mem-polling Sekunder C: `C, RR, 0, P=1`. Stasiun C tidak memiliki data untuk dikirim sehingga langsung membalas `C, RR, 0, F=1`.
> - Primer A mem-polling kembali Sekunder B dengan permintaan retransmisi selektif: `B, SREJ, 1, P=1`.
> - Stasiun B mentransmisikan ulang frame 1 (`B, I, 1, 0`), diikuti frame baru 3 dan 4 (`B, I, 4, 0, F=1`). Seluruh transaksi dikonfirmasi oleh Primer A via frame `B, I, 0, 5`.

##### **C. Contoh Alur Pertukaran Mode ABM (Full-Duplex Simultan)**

![[kdjk-p7-hdlc-abm-exchange-19.png]]

> [!info] Analisis Pertukaran Full-Duplex ABM
> - Kedua stasiun gabungan (A dan B) saling memancarkan I-frame secara simultan di mana field $N(R)$ bertindak sebagai pigybacked ACK untuk frame lawan.
> - Ketika frame 1 yang dikirim stasiun B mengalami kerusakan di jalan, stasiun A mengirim frame penolakan **`B, REJ, 1`**.
> - Karena menggunakan perintah `REJ` (Go-Back-N), stasiun B dipaksa mundur (*goes back to 1*) dan mentransmisikan ulang frame 1, 2, dan 3 secara sekuensial.

#### **1.4.6 Pengendalian Aliran HDLC Menggunakan Frame Supervisi RNR dan RR**

![[kdjk-p7-hdlc-flow-control-rnr-rr-20.png]]

> [!info] Mekanisme Kendali Aliran HDLC
> - Ketika pemancar mengirimkan frame informasi secara beruntun (`I3, I4, I5`), buffer penerima dapat terisi penuh.
> - Penerima menghentikan transmisi pemancar dengan memancarkan frame supervisi **`RNR 5`** (*Receive Not Ready*). Frame ini mengonfirmasi bahwa frame hingga nomor 4 telah diterima dengan aman, namun melarang pemancar mengirimkan I-frame berikutnya.
> - Pemancar menahan seluruh pengiriman data baru hingga penerima selesai memproses antreannya dan mengirimkan sinyal pemulihan **`RR 6`** (*Receive Ready*), mengizinkan pemancar melanjutkan pengiriman frame `I6`.

---

## **2. Pembagian Saluran Transmisi Melalui Multiplexing Statistik (Link Sharing)**

### **2.1 Hakikat Multiplexing Statistik dan Komparasi Saluran Khusus vs Saluran Bersama**

Trafik data komputer memiliki karakteristik alami yang sangat berbeda dari percakapan telepon konvensional: transmisi data bersifat sangat meletup-letup (*bursty*), di mana periode aktivitas transmisi puncak berlangsung sangat singkat dan diselingi oleh periode menganggur (*idle*) yang panjang.

Jika kanal transmisi dialokasikan secara statis menggunakan TDM konvensional atau saluran sewaan khusus (*Dedicated Lines*), sebagian besar lebar pita saluran akan terbuang sia-sia selama periode jeda tersebut:

![[kdjk-p7-statistical-multiplexing-concentrator-21.png]]
![[kdjk-p7-tradeoff-delay-efficiency-22.png]]

> [!important] Analisis Komparatif: Saluran Khusus vs Saluran Bersama
> - **Saluran Khusus (*Dedicated Lines*, Panel a):** Setiap pengguna ($A, B, C$) memiliki saluran fisik tersendiri. Keuntungannya: pengguna tidak pernah mengalami waktu tunggu akibat aktivitas pengguna lain. Kerugiannya: utilisasi saluran sangat buruk (banyak ruang kosong tak terpakai) dan biaya investasi penggelaran infrastruktur sangat mahal.
> - **Saluran Bersama (*Shared Lines*, Panel b):** Seluruh pengguna mengalirkan paket ke dalam satu pipa transmisi bersama berkecepatan tinggi melalui unit konsentrator berpenyangga (*buffer*).
> - **Trade-off Fundamental (*Delay for Efficiency*):** Pemanfaatan saluran meningkat tajam mendekati $100\%$ dengan biaya kabel yang jauh lebih hemat. Namun, efisiensi ini harus dibayar dengan kompromi penundaan waktu: paket-paket data harus **mengantre di penyangga (*buffered/delayed*)** ketika saluran output sedang sibuk melayani paket pengguna lain.

---

### **2.2 Penyanggaan Inheren pada Arsitektur Sakelar Paket**

Setiap simpul sakelar paket (*packet switch*) atau router pada hakikatnya merupakan jaringan multiplexer statistik:

![[kdjk-p7-packet-switch-output-buffers-23.png]]

> [!info] Dekonstruksi Arsitektur Sakelar Paket
> - Paket-paket yang tiba dari $N$ saluran masukan (*input lines*) diarahkan oleh matriks pensaklaran (*switch fabric*) menuju saluran keluaran (*output lines*) yang dituju.
> - Jika dua atau lebih paket dari saluran masukan yang berbeda ditujukan ke saluran keluaran yang sama pada saat yang bersamaan, terjadi konflik perebutan saluran (*output port contention*).
> - Sakelar paket menyelesaikan konflik ini dengan menyediakan **antrean penyangga pada port keluaran (*output buffers*)**. Proses multiplexing statistik berlangsung secara inheren di dalam antrean-antrean buffer ini.

---

### **2.3 Pemodelan Sistem Antrean Multiplexer dan Dekomposisi Komponen Penundaan**

Sistem multiplexer statistik dimodelkan secara matematis melalui teori antrean (*queueing theory*) dengan empat dimensi parameter operasional:

![[kdjk-p7-multiplexer-modeling-24.png]]

1. **Pola Kedatangan Paket (*Arrival Pattern*):** Distribusi statistik waktu antar-kedatangan paket (biasanya dimodelkan sebagai proses Poisson acak).
2. **Waktu Layanan (*Service Time*):** Durasi waktu yang dibutuhkan untuk mentransmisikan seluruh bit sebuah paket ke saluran keluaran ($X = L / R$, di mana $L$ adalah panjang paket dan $R$ adalah laju transmisi saluran).
3. **Disiplin Antrean (*Service Discipline*):** Aturan penentuan urutan paket yang dilayani (standar default adalah FIFO / *First-In First-Out*).
4. **Disiplin Penyangga (*Buffer Discipline*):** Kebijakan pembuangan paket saat memori buffer penuh (misalnya *Drop-Tail*).

![[kdjk-p7-delay-waiting-service-times-25.png]]
![[kdjk-p7-fluctuations-packets-system-26.png]]

> [!important] Dekomposisi Waktu Tunda Total (Total Delay)
> Penundaan total yang dialami sebuah paket di dalam multiplexer ($T$) adalah penjumlahan dua komponen waktu independen:
>
> $$T = W + X$$
>
> Di mana:
> - $W$ (**Waktu Tunggu / *Waiting Time*):** Durasi dari saat paket tiba di antrean penyangga hingga bit pertama paket mulai dipancarkan ke saluran keluaran.
> - $X$ (**Waktu Layanan / *Service Time*):** Durasi eksak transmisi bit-bit paket melintasi saluran keluaran ($X = \frac{L}{R}$).
>
> Jumlah paket di dalam sistem pada waktu $t$, dinotasikan sebagai $N(t)$, berfluktuasi secara dinamis seiring kedatangan semburan paket baru dan penyelesaian layanan paket lama.

---

### **2.4 Karakteristik Statistik Paket Internet Nyata (Pengukuran Empiris CAIDA)**

Dalam perancangan sistem jaringan, sering diasumsikan model teoretis panjang paket konstan atau eksponensial. Namun, pengukuran empiris skala besar di titik pertukaran Internet (*AIX*) oleh lembaga riset **CAIDA** membuktikan bahwa distribusi ukuran paket Internet bersifat sangat unik:

![[kdjk-p7-internet-packet-distribution-caida-27.png]]

> [!info] Fakta Empiris Distribusi Ukuran Paket Internet (CAIDA)
> - **Dominasi TCP:** Lebih dari $85\%$ trafik Internet global dikuasai oleh protokol TCP.
> - **Pola Distribusi Bimodal:**
>   - $\mathbf{\approx 40\%}$ paket berukuran minimal **40 bita**: Merupakan segmen kontrol murni tanpa data muatan (segmen TCP ACK, TCP SYN, dan TCP FIN).
>   - $\mathbf{\approx 15\%}$ paket berukuran maksimal **1500 bita**: Merupakan batas muatan maksimum jaringan lokal Ethernet (*Ethernet MTU*).
>   - $\mathbf{\approx 15\%}$ paket berukuran **552 dan 576 bita**: Merupakan standar ukuran segmen default implementasi TCP lama yang tidak mengaktifkan mekanisme *Path MTU Discovery*.
> - **Statistik Global:** Nilai rata-rata panjang paket Internet adalah $\text{Mean} = 413\text{ bita}$, dengan standar deviasi yang sangat besar $\text{Std Dev} = 509\text{ bita}$.

---

### **2.5 Teori Antrean Matematika untuk Jaringan Komunikasi Data**

#### **2.5.1 Proses Kedatangan Poisson dan Distribusi Eksponensial Waktu Layanan**

Kedatangan paket dari banyak pengguna independen dimodelkan sebagai **Proses Poisson** dengan laju rata-rata $\lambda$ paket per detik. Probabilitas kedatangan tepat $k$ paket dalam selang waktu $t$ detik dirumuskan oleh:

$$P[k\text{ kedatangan dalam selang }t] = \frac{(\lambda t)^k}{k!} e^{-\lambda t}$$

Waktu antar-kedatangan dua paket berturut-turut merupakan peubah acak kontinu yang berdistribusi eksponensial dengan rata-rata $E[\text{Interarrival}] = \frac{1}{\lambda}$.

Panjang paket $L$ sering dimodelkan berdistribusi eksponensial dengan rata-rata $E[L]$ bit, sehingga waktu layanan paket $X = L / R$ juga berdistribusi eksponensial dengan laju pelayanan rata-rata:

$$\mu = \frac{R}{E[L]} \quad \text{paket/detik}, \quad E[X] = \frac{1}{\mu}$$

Fungsi distribusi probabilitas waktu layanan eksponensial:

$$P[X > t] = e^{-\mu t}, \quad P[X \le t] = 1 - e^{-\mu t} \quad (t > 0)$$

![[kdjk-p7-exponential-distribution-curves-29.png]]

Parameter paling vital dalam seluruh analisis antrean adalah **Intensitas Trafik / Beban Saluran (*Traffic Load / Server Utilization* / $\rho$)**:

$$\rho = \frac{\lambda}{\mu} = \lambda \cdot E[X]$$

Interpretasi fisis beban $\rho$:
- Ketika $\lambda \ll \mu$ ($\rho \approx 0$): Paket tiba jarang-jarang; penyangga hampir selalu kosong sehingga penundaan sangat rendah dan kehilangan paket hampir mustahil terjadi.
- Ketika $\lambda \to \mu$ ($\rho \to 1$): Paket mulai berkerumun (*bunching up*); antrean memanjang secara eksponensial, memicu lonjakan penundaan dan luapan penyangga.
- Ketika $\lambda > \mu$ ($\rho > 1$): Laju kedatangan melampaui kapasitas pengolahan; sistem tidak stabil (*unstable*).

#### **2.5.2 Model Antrean Kapasitas Terbatas $M/M/1/K$: Rumus Luapan dan Analisis Kurva $M/M/1/10$**

Pada sistem fisik nyata, kapasitas memori buffer selalu terbatas. Model **$M/M/1/K$** merepresentasikan sistem dengan kedatangan Poisson ($M$), waktu layanan eksponensial ($M$), satu saluran keluaran ($1$), dan kapasitas total sistem paling banyak $K$ paket ($1$ paket sedang ditransmisikan di saluran, dan $K - 1$ paket mengantre di buffer).

![[kdjk-p7-m-m-1-k-queueing-model-28.png]]

Jika sebuah paket tiba saat sistem telah terisi penuh $K$ pelanggan, paket tersebut langsung dibuang. **Probabilitas Kehilangan Paket (*Loss / Overflow Probability* / $P_{loss}$)** dirumuskan oleh:

$$P_{loss} = P_K = \frac{(1 - \rho)\rho^K}{1 - \rho^{K+1}}$$

Rata-rata jumlah paket yang berada di dalam sistem ($E[N]$) adalah:

$$E[N] = \frac{\rho}{1 - \rho} - \frac{(K + 1)\rho^{K+1}}{1 - \rho^{K+1}}$$

Rata-rata waktu tunda total paket di dalam sistem ($E[T]$) diturunkan melalui **Hukum Little (*Little's Law*)**, dengan memperhitungkan bahwa laju kedatangan efektif yang berhasil memasuki sistem hanyalah paket yang tidak dibuang ($\lambda_{eff} = \lambda (1 - P_K)$):

$$E[T] = \frac{E[N]}{\lambda_{eff}} = \frac{E[N]}{\lambda(1 - P_K)}$$

Karakteristik kinerja sistem $M/M/1/K$ dianalisis melalui studi kasus sistem dengan kapasitas $K = 10$ ($M/M/1/10$):

![[kdjk-p7-m-m-1-10-delay-loss-curves-30.png]]

> [!important] Analisis Titik Kritis Kurva Kinerja $M/M/1/10$
> - **Rentang Penundaan:** Penundaan ternormalisasi $\frac{E[T]}{E[X]}$ memiliki batas minimum sebesar $1$ waktu layanan (saat sistem kosong) dan batas maksimum jenuh sebesar $10$ waktu layanan (saat buffer penuh terisi).
> - **Titik Tekuk Kritis (*Knee of the Curve* pada $\rho = 0{,}70$):**
>   Pada beban rendah ($\rho < 0{,}6$), penundaan tumbuh sangat landai dan probabilitas kehilangan paket praktis mendekati nol ($P_{loss} \approx 0$). Namun, tepat ketika beban saluran melampaui **$\mathbf{70\%}$ ($\rho \ge 0{,}70$)**, kurva penundaan dan probabilitas luapan mulai mendaki secara tajam.
> - **Rekomendasi Rekayasa Jaringan:** Praktisi jaringan selalu membatasi beban operasi router agar berada di bawah ambang batas $70\%$ beban untuk mencegah lonjakan latensi dan pembuangan paket massal.

#### **2.5.3 Model Antrean Buffer Tak Terbatas $M/M/1$ dan Batas Kestabilan Sistem**

Jika kapasitas buffer diasumsikan sangat besar hingga dapat dianggap tak terbatas ($K \to \infty$), tidak ada paket yang dibuang akibat luapan penyangga ($P_b = 0$).

![[kdjk-p7-m-m-1-queue-model-31.png]]

Syarat kestabilan mutlak sistem $M/M/1$ adalah:

$$\rho = \frac{\lambda}{\mu} < 1 \iff \lambda < \mu$$

Jika $\lambda \ge \mu$, antrean akan memanjang menuju tak terhingga secara permanen (*unstable queue*).

Rata-rata waktu tunda total di dalam sistem $M/M/1$ ($E[T_M]$) adalah:

$$E[T_M] = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu} \left[ \frac{\rho}{1 - \rho} + 1 \right]$$

Di mana:
- Rata-rata waktu tunggu antrean: $E[W_M] = \frac{1}{\mu} \left[ \frac{\rho}{1 - \rho} \right]$.
- Rata-rata waktu layanan transmisi: $E[X] = \frac{1}{\mu}$.

#### **2.5.4 Komparasi Analitis Antrean $M/M/1$ vs $M/D/1$: Teorema Pemotongan Delay 50%**

Jika panjang paket dibuat seragam/konstan (*deterministic packet length* $L = \text{konstan}$), waktu layanan menjadi bernilai tetap deterministik ($D$). Sistem ini dimodelkan sebagai antrean **$M/D/1$**.

Berdasarkan rumus Pollaczek-Khinchine untuk sistem dengan varians waktu layanan nol ($\sigma_X^2 = 0$), rata-rata waktu tunda total pada antrean $M/D/1$ ($E[T_D]$) adalah:

$$E[T_D] = \frac{1}{\mu} \left[ \frac{\rho}{2(1 - \rho)} + 1 \right]$$

Perhatikan komponen waktu tunggu di antrean untuk kedua sistem:

$$E[W_M] = \frac{\rho}{\mu(1 - \rho)}, \quad E[W_D] = \frac{\rho}{2\mu(1 - \rho)} = \mathbf{\frac{1}{2} E[W_M]}$$

![[kdjk-p7-avg-delay-m-m-1-vs-m-d-1-32.png]]

> [!important] Teorema Fundamental Variabilitas Layanan
> Memperbaiki struktur data agar memiliki ukuran paket yang konstan/deterministik ($M/D/1$) **memotong waktu tunggu antrean tepat sebesar $50\%$ ($\mathbf{\frac{1}{2}}$)** dibandingkan paket dengan ukuran variabel berdistribusi eksponensial ($M/M/1$) pada beban saluran yang sama!
> Inilah landasan filosofis di balik perancangan teknologi Asynchronous Transfer Mode (ATM) yang menggunakan sel berukuran tetap 53 bita guna menjamin latensi antrean seminimal mungkin.

---

### **2.6 Efek Keunggulan Skala dalam Agregasi Lebar Pita (Economy of Scale)**

Prinsip matematika antrean membuktikan fenomena penting dalam perancangan infrastruktur telekomunikasi: menggabungkan (*aggregating*) banyak aliran trafik ke dalam satu pipa saluran berkecepatan tinggi menghasilkan efisiensi penundaan yang jauh lebih superior dibandingkan memecah aliran ke saluran-saluran kecil yang terpisah.

Studi kasus perbandingan dua sistem transmisi pada beban operasi yang identik ($\rho = 0{,}75$):
- **Sistem Saluran Sempit ($C_1 = 100\text{ kbps}$):**
  - Panjang paket rata-rata $10.000\text{ bit} \implies X_1 = 0{,}1\text{ detik}, \mu_1 = 10\text{ pkt/s}$.
  - Laju kedatangan $\lambda_1 = 7{,}5\text{ pkt/s} \implies \rho = \frac{7{,}5}{10} = 0{,}75$.
  - Rata-rata penundaan:
    $$E[T_1] = \frac{X_1}{1 - \rho} = \frac{0{,}1}{1 - 0{,}75} = \mathbf{0{,}4\text{ detik}}$$
- **Sistem Agregasi Skala Besar ($C_2 = 10\text{ Mbps}$ / 100 kali lebih cepat):**
  - Mengagregasikan 100 aliran data serupa $\implies \lambda_2 = 750\text{ pkt/s}$.
  - Waktu layanan paket: $X_2 = \frac{10.000}{10.000.000} = 0{,}001\text{ detik}, \mu_2 = 1000\text{ pkt/s}$.
  - Beban saluran identik: $\rho = \frac{750}{1000} = 0{,}75$.
  - Rata-rata penundaan:
    $$E[T_2] = \frac{X_2}{1 - \rho} = \frac{0{,}001}{1 - 0{,}75} = \mathbf{0{,}004\text{ detik}}$$

> [!tip] Kesimpulan Hukum Skala Jaringan
> Menggabungkan aliran data ke pipa yang 100 kali lebih besar memangkas rata-rata waktu tunda paket sebesar **faktor 100 kali lipat** ($0{,}4\text{ s} \to 0{,}004\text{ s}$), sekaligus meningkatkan toleransi sistem terhadap lonjakan trafik sesaat.

---

### **2.7 Dampak Beban Overhead Tajuk terhadap Goodput Maksimum Efektif**

Pada transmisi paket data, setiap paket wajib membawa tajuk kendali protokol (minimal 20 bita header IP ditambah 20 bita header TCP = 40 bita overhead). Laju data bermanfaat murni yang diterima aplikasi di luar beban tajuk disebut sebagai **Goodput**.

Pada saluran transmisi dengan kapasitas $R = 64\text{ kbps}$ yang mentransmisikan paket berukuran total $L$ bita:
- Waktu layanan paket: $X = \frac{8L}{64.000}$ detik.
- Laju pelayanan: $\mu = \frac{64.000}{8L}$ paket/detik.
- Beban saluran: $\rho = \lambda \cdot \frac{8L}{64.000}$.
- Goodput aktual: $\text{Goodput} = \lambda \times 8(L - 40)$ bps.
- Goodput maksimum teoritis (saat $\rho \to 1 \implies \lambda \to \mu$):

$$\text{Goodput Maksimum} = \left(1 - \frac{40}{L}\right) \cdot 64.000 \quad \text{bps}$$

![[kdjk-p7-header-overhead-goodput-curves-33.png]]

> [!info] Analisis Kurva Penundaan vs Goodput untuk Variasi Ukuran Paket
> - **Paket Pendek ($L = 200\text{ bita}$):**
>   Goodput maksimum tercekik pada batas $\left(1 - \frac{40}{200}\right) \times 64 = \mathbf{51{,}2\text{ kbps}}$. Sebesar $20\%$ kapasitas saluran terbuang percuma hanya untuk mengangkut header. Namun, pada goodput rendah ($< 40\text{ kbps}$), paket pendek menghasilkan penundaan antrean yang paling kecil.
> - **Paket Panjang ($L = 1200\text{ bita}$):**
>   Overhead header hanya $\frac{40}{1200} \approx 3{,}3\%$, memungkinkan goodput puncak mencapai $\mathbf{61{,}8\text{ kbps}}$. Namun, paket yang besar membutuhkan waktu transmisi tunggal yang lebih lama, sehingga penundaan dasar pada trafik rendah lebih tinggi dibandingkan paket pendek.

---

### **2.8 Burst Multiplexing dan Interpolasi Percakapan Suara Digital (DSI)**

#### **2.8.1 Karakteristik Statistik Percakapan Manusia dan Konsep DSI Tanpa Penyangga**

Penelitian empiris pada komunikasi telepon menunjukkan bahwa dalam suatu percakapan telepon dua arah yang normal, seorang pembicara **hanya aktif berbicara kurang dari $40\%$ dari total waktu panggilan ($p < 0{,}40$)**. Sisa waktu $60\%$ dihabiskan untuk mendengarkan lawan bicara, jeda antar-kata, dan jeda bernapas (*silence intervals*).

Teknik **Digital Speech Interpolation (DSI)** atau *Burst Multiplexing* memanfaatkan celah keheningan ini untuk melipatgandakan kapasitas trunk telekomunikasi tanpa menambah kabel fisik:

![[kdjk-p7-burst-multiplexing-speech-interpolation-34.png]]

> [!info] Prinsip Operasi DSI Tanpa Penyangga (No Buffering)
> Saluran transmisi fisik (*trunks*) tidak dialokasikan secara permanen pada suatu panggilan, melainkan dialokasikan secara dinamis hanya ketika pemancar mendeteksi adanya semburan suara aktif (*talkspurt*). Karena transmisi suara waktu-nyata tidak mentolerir penundaan buffer, sistem DSI bekerja **tanpa penyangga antrean (*no buffering*)**. Jika semburan suara aktif tiba saat seluruh trunk sedang terpakai, sebagian semburan suara tersebut terpaksa dipotong dan dibuang (*speech clipping / speech loss*).

#### **2.8.2 Penurunan Formula Binomial Kehilangan Suara (Fractional Speech Loss)**

Misalkan terdapat $n$ panggilan telepon simultan yang dilayani oleh $m$ saluran trunk fisik ($m < n$). Setiap panggilan memiliki probabilitas aktif berbicara sebesar $p = 0{,}4$.

Jumlah pembicara yang aktif berbicara secara serentak ($k$) mengikuti **Distribusi Binomial**:

$$P[k\text{ pembicara aktif dari }n] = \binom{n}{k} p^k (1 - p)^{n-k} = \frac{n!}{k!(n-k)!} p^k (1 - p)^{n-k}$$

Jika jumlah pembicara aktif $k$ melampaui jumlah trunk fisik yang tersedia ($k > m$), maka sebanyak $k - m$ semburan suara tidak tertampung dan hilang. Rasio kehilangan suara aktif (*Fractional Speech Loss*) didefinisikan sebagai ekspektasi volume suara yang hilang dibagi total volume suara aktif rata-rata ($n \cdot p$):

$$\text{Fractional Speech Loss} = \frac{\sum_{k=m+1}^n (k - m) \binom{n}{k} p^k (1 - p)^{n-k}}{n \cdot p}$$

Rincian variabel dan interpretasi fisis:
- $n$: Jumlah pengguna/sambungan telepon yang dilayani oleh sistem.
- $m$: Jumlah saluran trunk transmisi fisik yang disediakan ($m < n$).
- $p$: Parameter aktivitas suara pembicara ($p \approx 0{,}4$ untuk percakapan normal).
- $(k - m)$: Kelebihan beban pembicara aktif yang tidak kebagian saluran trunk pada saat $k > m$.
- $n \cdot p$: Nilai ekspektasi (rata-rata) jumlah pembicara yang aktif berbicara pada sembarang waktu.

#### **2.8.3 Analisis Kurva Speech Loss vs Trunks dan Keuntungan Multiplexing**

Standar industri telekomunikasi internasional menetapkan bahwa degradasi suara akibat pemotongan semburan masih dapat diterima oleh telinga manusia selama rasio kehilangan suara tidak melampaui **$\mathbf{1\%}$ ($\text{Speech Loss} \le 0{,}01$)**.

![[kdjk-p7-speech-loss-vs-trunks-curves-35.png]]

Hubungan antara jumlah saluran trunk ($m$) yang dibutuhkan untuk melayani berbagai skala sambungan ($n$) pada batas toleransi kehilangan suara $1\%$ disajikan pada tabel berikut:

| Jumlah Pembicara ($n$) | Trunk yang Dibutuhkan ($m$) | Keuntungan Multiplexing ($n/m$) | Utilisasi Trunk Rata-rata |
| :--- | :--- | :--- | :--- |
| **24** | 13 | 1,85 | 0,74 (74%) |
| **32** | 16 | 2,00 | 0,80 (80%) |
| **40** | 20 | 2,00 | 0,80 (80%) |
| **48** | 23 | 2,09 | 0,83 (83%) |

> [!important] Keuntungan Multiplexing (Multiplexing Gain)
> Parameter $\text{Multiplexing Gain} = \frac{n}{m}$ menunjukkan rasio pelipatgandaan kapasitas panggilan:
> - Pada skala kecil ($n = 24$), sistem sanggup melayani hampir $2\times$ lipat panggilan dibandingkan sistem tanpa DSI.
> - Pada skala yang lebih besar ($n = 48$), sistem hanya membutuhkan $m = 23$ trunk fisik ($\text{Gain} = 2{,}09$), menghasilkan utilisasi saluran mencapai $83\%$. Hal ini membuktikan kembali berlakunya hukum skala agregasi statistik.

---

### **2.9 Pensaklaran Paket Suara (Voice over Packet Networks / VoIP)**

Teknologi modern mentranslasikan suara manusia menjadi paket data digital berukuran tetap (*packet speech multiplexing*):

![[kdjk-p7-packet-speech-multiplexing-36.png]]
![[kdjk-p7-packet-switching-of-voice-37.png]]

> [!info] Dinamika Pensaklaran Paket Suara
> - **Supresi Keheningan (*Silence Suppression*):** Terminal suara digital hanya membangkitkan paket saat pengguna aktif berbicara. Saat hening, tidak ada paket yang dihasilkan, menghemat bandwidth secara radikal.
> - **Komponen Waktu Tunda VoIP:**
>   1. **Packetization Delay:** Waktu yang dibutuhkan mikrofon dan codec untuk mengumpulkan sampel suara hingga memenuhi satu paket (misalnya 160 sampel PCM $8\text{ kHz}$ menghasilkan latensi pembentukan paket sebesar $20\text{ ms}$).
>   2. **Jitter Delay:** Variasi latensi transmisi antar-paket yang diakibatkan oleh antrean router di jaringan Internet.
> - **Strategi Penyangga Pemutaran (*Playback Strategies*):** Penerima menyisipkan penundaan adaptif menggunakan playout buffer untuk memastikan aliran suara dapat diputar kembali secara isokron tanpa terputus.

---

## **3. Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Bab ini mengkaji secara komprehensif dua domain utama pada transmisi data: teknik kendali protokol lapisan data link dan pemodelan matematis pembagian saluran (*link sharing*) melalui multiplexing statistik. Ruang lingkup bahasan mencakup taksonomi metodologi pembingkaian frame (*Character-Oriented, Bit-Oriented HDLC, PPP, dan GFP*), analisis operasional protokol PPP dan HDLC, serta dekonstruksi teoritis sistem antrean multiplexer ($M/M/1/K$, $M/M/1$, $M/D/1$), efek skala, batas goodput, dan interpolasi suara digital DSI.

### **Ringkasan per Subbab**

#### **1. Pengontrolan Lapisan Data Link (Data Link Controls)**
Lapisan Data Link mengelola transfer data pada sistem yang terhubung langsung melalui enam layanan esensial. Pembingkaian frame diimplementasikan melalui penyisipan bita (DLE stuffing pada ASCII dan XOR escape pada PPP), penyisipan bit (HDLC bit stuffing dengan aturan 5 bit 1), serta indikator panjang PLI dengan proteksi cHEC pada GFP ITU-T G.7041. Protokol PPP mengintegrasikan LCP, keluarga NCP, dan otentikasi (PAP teks polos versus CHAP kriptografis berbasis hash MD5). Protokol HDLC mengoperasikan mode transfer NRM (polling primer-sekunder) dan ABM (titik-ke-titik seimbang full-duplex) dengan tiga kategori frame: Information (I), Supervisory (S: RR, REJ, RNR, SREJ), dan Unnumbered (U: SABM, UA, DISC).

#### **2. Pembagian Saluran Transmisi Melalui Multiplexing Statistik (Link Sharing)**
Multiplexing statistik mengkonsolidasi trafik data meletup-letup (*bursty*) ke saluran bersama berkecepatan tinggi dengan mengorbankan waktu tunggu antrean buffer (*tradeoff delay for efficiency*). Pengukuran empiris CAIDA membuktikan profil bimodal ukuran paket Internet yang didominasi paket ACK 40 bita ($40\%$) dan MTU Ethernet 1500 bita ($15\%$). Model antrean terbatas $M/M/1/K$ menunjukkan bahwa penundaan dan pembuangan paket melonjak tajam setelah beban saluran melampaui $70\%$. Antrean panjang paket deterministik $M/D/1$ memotong waktu tunggu antrean sebesar $50\%$ dibandingkan $M/M/1$. Agregasi bandwidth menghasilkan efisiensi keunggulan skala di mana pipa 100 kali lebih cepat memangkas delay 100 kali lipat. Pada sinyal suara, teknik Digital Speech Interpolation (DSI) memanfaatkan keheningan percakapan ($p < 0{,}40$) untuk melipatgandakan kapasitas trunk hingga dua kali lipat dengan batas toleransi kehilangan suara $\le 1\%$.

> [!important] Poin Kunci & Formula Esensial Bab 7
> 1. **Aturan Bit Stuffing HDLC:** Pemancar wajib menyisipkan bit `0` setelah lima bit `1` berturut-turut; penerima membuang bit `0` setelah lima bit `1`.
> 2. **Byte Stuffing PPP:** Karakter `0x7E` atau `0x7D` digantikan oleh escape `0x7D` diikuti $\text{Bita Asli} \oplus 0\text{x}20$.
> 3. **Proses Kedatangan Poisson:** $P[k\text{ paket dalam selang }t] = \frac{(\lambda t)^k}{k!} e^{-\lambda t}$.
> 4. **Probabilitas Luapan Antrean $M/M/1/K$:** $P_{loss} = \frac{(1 - \rho)\rho^K}{1 - \rho^{K+1}}$.
> 5. **Rata-rata Delay Antrean $M/M/1$:** $E[T_M] = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu}\left[\frac{\rho}{1 - \rho} + 1\right]$.
> 6. **Teorema Pemotongan Delay $M/D/1$:** $E[W_D] = \frac{1}{2} E[W_M] \implies E[T_D] = \frac{1}{\mu}\left[\frac{\rho}{2(1 - \rho)} + 1\right]$.
> 7. **Batas Goodput Maksimum:** $\text{Goodput} = \left(1 - \frac{40}{L}\right) R$.
> 8. **Formula Kehilangan Suara DSI:** $\text{Speech Loss} = \frac{\sum_{k=m+1}^n (k - m) \binom{n}{k} p^k (1 - p)^{n-k}}{n \cdot p} \le 0{,}01$.

### **Tabel Komparasi Menyeluruh Teknik Pembingkaian Frame (Framing)**

| Parameter | Character-Oriented (ASCII) | Bit-Oriented (HDLC) | Byte-Oriented (PPP) | Generic Framing (GFP) |
| :--- | :--- | :--- | :--- | :--- |
| **Penanda Batas** | `DLE STX` & `DLE ETX` | Flag `01111110` (`0x7E`) | Flag `0x7E` | Penunjuk Panjang PLI (2B) |
| **Metode Pelolosan** | DLE stuffing (`DLE DLE`) | Bit stuffing (sisip `0` pasca lima `1`) | Byte stuffing (`0x7D` + XOR `0x20`) | Bebas stuffing (pencacahan bita) |
| **Unit Muatan** | Karakter bita diskret | Bit sembarang (*any bits*) | Kelipatan bulat bita | Kelipatan bulat bita |
| **Proteksi Header** | Karakter paritas | CRC-16 / CRC-32 | CRC-16 / CRC-32 | cHEC (CRC-16 berkoreksi 1-bit) |
| **Efek Ukuran Frame** | Menggelembung | Menggelembung | Menggelembung | Deterministik tetap |
| **Lingkungan Aplikasi** | Terminal asinkron lama | Jalur sinkron leased-line | Dial-up modem, DSL PPPoE | Jaringan optik sinkron SONET/SDH |

### **Kesimpulan Bab**
Setelah mempelajari bab ini, pembaca menguasai arsitektur dan mekanisme pensaklaran frame pada lapisan data link, memahami format dan prosedur protokol PPP dan HDLC, serta mampu menganalisis secara matematis trade-off penundaan antrean, efisiensi saluran, dan agregasi trafik pada jaringan multiplexing statistik modern.

---

## **4. Peta Konsep**

```mermaid
mindmap
  root((Pengontrolan Data Link dan Link Sharing))
    Pengontrolan Data Link
      Metode Pembingkaian Data
        Character Oriented DLE Stuffing
        Bit Oriented HDLC Bit Stuffing
        Byte Oriented PPP XOR Escape
        Generic Framing Procedure GFP
      Protokol Point to Point PPP
        Arsitektur Berlapis LCP NCP
        Siklus Enam Fase Status
        Otentikasi Kredensial PAP CHAP
        Aplikasi Modem Dial Up DSL
      Protokol High Level HDLC
        Entitas Layanan SAP dan PDU
        Mode Transfer NRM dan ABM
        Struktur Format Medan Kontrol
        Kategori Frame Informasi Supervisi Unnumbered
        Kendali Aliran Supervisi RNR RR
    Pembagian Saluran Link Sharing
      Prinsip Multiplexing Statistik
        Konsentrasi Trafik Meletup Bursty
        Tradeoff Delay dan Efisiensi
        Penyanggaan Port Keluaran Sakelar
      Model Antrean Sistem Jaringan
        Kedatangan Poisson dan Layanan Eksponensial
        Beban Saluran Intensitas Trafik
        Antrean Kapasitas Terbatas MM1K
        Ambang Kritis Beban Tujuh Puluh Persen
        Antrean Buffer Tak Terbatas MM1
        Keunggulan Antrean Deterministik MD1
      Karakteristik Kinerja Agregasi
        Keunggulan Skala Agregasi Bandwidth
        Batas Goodput Akibat Overhead Tajuk
        Distribusi Empiris Paket Internet CAIDA
      Interpolasi Suara Digital DSI
        Pemanfaatan Celah Keheningan Bicara
        Formula Binomial Kehilangan Suara
        Batas Toleransi Kualitas Satu Persen
        Keuntungan Multiplexing Gain Trunk
        Pensaklaran Paket Suara VoIP
```

> [!tip] Cara Membaca Peta Konsep
> - **Akar Utama (*Root Node*):** Berpusat pada **Pengontrolan Data Link dan Link Sharing** sebagai pilar integritas transmisi dan efisiensi pembagian saluran fisik.
> - **Cabang Utama (Level 1):** Mengurai 2 topik inti silabus: (1) Pengontrolan Data Link, dan (2) Pembagian Saluran Link Sharing.
> - **Cabang Konsep (Level 2 & Level 3):** Membedah secara mendalam empat mekanisme framing, arsitektur protokol PPP dan HDLC, formulasi matematika antrean stokastik ($M/M/1/K$, $M/M/1$, $M/D/1$), serta teori interpolasi suara digital DSI.

---

## **5. Tag dan Link Terkait**

#komunikasi-data #data-link-control #framing #bit-stuffing #byte-stuffing #ppp #lcp #ncp #chap #hdlc #nrm #abm #link-sharing #statistical-multiplexing #queueing-theory #poisson-process #mm1-queue #md1-queue #dsi #speech-interpolation #voip #semester-5 #ipb-university

- [[Sesi UTS_KDJK#📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)|Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi (Communication Services and Networks)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)|Pertemuan 2: Aplikasi dan Arsitektur Berlapis (Applications and Layered Architectures)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 3: Dasar-dasar Sistem Komunikasi Data - Transformasi Sinyal, Kanal, dan Batas Fundamental Transmisi|Pertemuan 3: Dasar-dasar Sistem Komunikasi Data (Bagian 1)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 4: Dasar-dasar Sistem Komunikasi Data - Pengkodean Saluran, Modulasi, Media Transmisi, dan Deteksi Kesalahan|Pertemuan 4: Dasar-dasar Sistem Komunikasi Data (Bagian 2)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)|Pertemuan 5: Sistem Transmisi dan Jaringan Telepon (Transmission Systems and the Telephone Network)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)|Pertemuan 6: Protokol Peer-to-Peer (Peer-to-Peer Protocols and Service Models)]]
- [[Sesi UTS_KDJK#📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)|Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Data Link Controls and Link Sharing)]]
- [[K1-K7|Catatan Sistem Informasi]]
- [[AI|Catatan Kecerdasan Artifisial]]
