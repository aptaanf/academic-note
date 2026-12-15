---
title: "Jaringan Packet Switching: Topologi, Layanan End-to-End, Forwarding Datagram, dan Algoritma Perutean"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K9"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K9: Jaringan Packet Switching dan Algoritma Perutean

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[Sesi UTS_KDJK|Sesi UTS (Pertemuan 1–7)]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K10_TCP_IP_Arsitektur_Protokol_Internet_dan_IPv6|K10: Arsitektur TCP/IP, Protokol Internet, dan IPv6]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-9 (K9)** membahas arsitektur **Jaringan *Packet Switching*** yang menjadi tulang punggung Internet modern dan jaringan telekomunikasi berbasis paket. Pembahasan dimulai dari pergeseran paradigma dari *circuit switching* menuju *packet switching*, taksonomi jaringan komunikasi, fungsi transfer informasi (blok tunggal versus sekuensial), serta peran protokol *end-to-end* pada lapisan transport dalam menjembatani layanan jaringan (*connectionless datagram* dan *connection-oriented virtual circuit*). Selanjutnya, diuraikan mekanisme pengalamatan hierarkis **CIDR** dengan aturan **Longest Prefix Match (LPM)**, pemisahan fungsi *data plane* (**IP forwarding** *hop-by-hop*) dan *control plane* (**algoritma routing**), serta organisasi jaringan global ke dalam **Autonomous System (AS)** menggunakan protokol **IGP** (*RIP*, *OSPF*, *IS-IS*) dan **EGP** (*BGP*). Bagian akhir membedah secara matematis dan algoritmis dua pendekatan *shortest path routing* utama: **Link-State Routing (Algoritma Dijkstra)** dan **Distance Vector Routing (Persamaan Bellman-Ford)** beserta *tracing* lengkap studi kasus tabel perutean.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Taksonomi Jaringan dan Topologi Jaringan Paket|1. Taksonomi Jaringan dan Topologi Jaringan Paket]]
>   - [[#1.1 Circuit Switching vs Packet Switching|1.1 Circuit Switching vs Packet Switching]]
>   - [[#1.2 Klasifikasi Jaringan Komunikasi|1.2 Klasifikasi Jaringan Komunikasi]]
>   - [[#1.3 Fungsi Esensial Jaringan dan Pola Transfer Informasi|1.3 Fungsi Esensial Jaringan dan Pola Transfer Informasi]]
>   - [[#1.4 Komunikasi End-to-End pada Lapisan Transport|1.4 Komunikasi End-to-End pada Lapisan Transport]]
> - [[#2. Layanan Jaringan: Datagram vs Virtual Circuit|2. Layanan Jaringan: Datagram vs Virtual Circuit]]
>   - [[#2.1 Layanan Connectionless (Datagram Network)|2.1 Layanan Connectionless (Datagram Network)]]
>   - [[#2.2 Layanan Connection-Oriented (Virtual Circuit Network)|2.2 Layanan Connection-Oriented (Virtual Circuit Network)]]
>   - [[#2.3 Empat Kelas Layanan Jaringan dan Matriks Perbandingan|2.3 Empat Kelas Layanan Jaringan dan Matriks Perbandingan]]
> - [[#3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram|3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram]]
>   - [[#3.1 Agregasi Rute CIDR dan Aturan Longest Prefix Match|3.1 Agregasi Rute CIDR dan Aturan Longest Prefix Match]]
>   - [[#3.2 Pemisahan Fungsi Router: IP Forwarding vs Routing Algorithm|3.2 Pemisahan Fungsi Router: IP Forwarding vs Routing Algorithm]]
>   - [[#3.3 Tracing Hop-by-Hop Forwarding Datagram dan Prinsip Utama IP|3.3 Tracing Hop-by-Hop Forwarding Datagram dan Prinsip Utama IP]]
> - [[#4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP|4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP]]
>   - [[#4.1 Konsep Domain dan Autonomous System (AS)|4.1 Konsep Domain dan Autonomous System (AS)]]
>   - [[#4.2 Intra-Domain Routing (IGP) vs Inter-Domain Routing (EGP)|4.2 Intra-Domain Routing (IGP) vs Inter-Domain Routing (EGP)]]
>   - [[#4.3 Komponen Algoritma Routing dan Perbandingan Pendekatan Dasar|4.3 Komponen Algoritma Routing dan Perbandingan Pendekatan Dasar]]
> - [[#5. Link-State Routing dan Algoritma Dijkstra|5. Link-State Routing dan Algoritma Dijkstra]]
>   - [[#5.1 Siklus Operasi Link-State Routing Protocol|5.1 Siklus Operasi Link-State Routing Protocol]]
>   - [[#5.2 Formalisasi Matematis, Notasi, dan Pseudocode Algoritma Dijkstra|5.2 Formalisasi Matematis, Notasi, dan Pseudocode Algoritma Dijkstra]]
>   - [[#5.3 Tracing Algoritma Dijkstra: Graf 6 Simpul (A hingga F)|5.3 Tracing Algoritma Dijkstra: Graf 6 Simpul (A hingga F)]]
>   - [[#5.4 Tracing Algoritma Dijkstra: Graf Berbobot (Simpul 1 hingga 6)|5.4 Tracing Algoritma Dijkstra: Graf Berbobot (Simpul 1 hingga 6)]]
> - [[#6. Distance Vector Routing dan Persamaan Bellman-Ford|6. Distance Vector Routing dan Persamaan Bellman-Ford]]
>   - [[#6.1 Karakteristik Algoritma dan Struktur Distance Table|6.1 Karakteristik Algoritma dan Struktur Distance Table]]
>   - [[#6.2 Persamaan Bellman-Ford, Pseudocode, dan Fenomena Routing Loop|6.2 Persamaan Bellman-Ford, Pseudocode, dan Fenomena Routing Loop]]
>   - [[#6.3 Tracing Distance Table Node E Menjadi Routing Table|6.3 Tracing Distance Table Node E Menjadi Routing Table]]
>   - [[#6.4 Tracing Konvergensi Topologi Tiga Simpul (X, Y, Z)|6.4 Tracing Konvergensi Topologi Tiga Simpul (X, Y, Z)]]
>   - [[#6.5 Analisis Komparatif Menyeluruh: Link-State vs Distance Vector|6.5 Analisis Komparatif Menyeluruh: Link-State vs Distance Vector]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Taksonomi Jaringan dan Topologi Jaringan Paket

### 1.1 Circuit Switching vs Packet Switching

Dalam rekayasa sistem komunikasi data, mekanisme pemindahan informasi melewati simpul-simpul perantara (*switches* atau *routers*) terbagi atas dua paradigma besar:

1. **Circuit Switching (*Pengalihan Sirkit*):**
   Jaringan terlebih dahulu membangun (*establish*) atau "menyewa" sebuah kanal atau sirkuit fisik/logis yang bersifat terdedikasi (*dedicated channel*) antara pengirim dan penerima sebelum transmisi data berlangsung. Sumber daya kanal tersebut dicadangkan secara eksklusif selama seluruh durasi sesi komunikasi—meskipun tidak ada bit data yang sedang dikirimkan (periode hening). Contoh klasik: jaringan telepon tradisional (*Public Switched Telephone Network* / PSTN) dan ISDN.
2. **Packet Switching (*Pengalihan Paket*):**
   Data dipecah menjadi unit-unit diskret berukuran terbatas yang disebut **paket** (*packet*). Jaringan **tidak perlu** memesan atau mendedikasikan saluran khusus terlebih dahulu sebelum mengirim. Setiap paket dilewatkan melalui saluran mana saja yang tersedia secara dinamis (*statistical sharing*) berdasarkan kondisi antrean dan tabel perutean di tiap simpul. Contoh utama: jaringan **IP** (Internet) dan **ATM** (*Asynchronous Transfer Mode*).

Pada jaringan *packet switching*, total waktu tunda transmisi *end-to-end* untuk satu paket berukuran $L$ bit melewati $H$ tautan (*hops*) dengan kapasitas tautan $R$ bps, tunda propagasi $d_{\text{prop}}$, tunda pemrosesan $d_{\text{proc}}$, dan tunda antrean $d_{\text{queue}}$ di tiap router dimodelkan oleh persamaan:

$$T_{\text{total}} = \sum_{i=1}^{H} \left( d_{\text{proc},i} + d_{\text{queue},i} + \frac{L}{R_i} + d_{\text{prop},i} \right)$$

*Keterangan:*
- $T_{\text{total}}$ : Total waktu tunda (*end-to-end delay*) yang dialami satu paket dari sumber ke tujuan (detik).
- $H$ : Jumlah lompatan tautan (*hops*) yang dilalui paket.
- $L$ : Ukuran paket termasuk *header* dan *payload* (bit).
- $R_i$ : Laju transmisi (*transmission rate* / *bandwidth*) pada tautan ke-$i$ (bps), sehingga $\frac{L}{R_i}$ adalah waktu tunda transmisi (*transmission delay*).
- $d_{\text{proc},i}$ : Waktu pemrosesan *header* dan pencarian tabel perutean di simpul ke-$i$ (detik).
- $d_{\text{queue},i}$ : Waktu tunggu paket di dalam *buffer* antrean keluaran simpul ke-$i$ akibat berbagi tautan (detik).
- $d_{\text{prop},i}$ : Waktu rambat sinyal fisik sepanjang media transmisi ke-$i$ sebesar $\frac{d_i}{v_i}$ (detik), dengan $d_i$ jarak fisik dan $v_i$ kecepatan rambat gelombang di media.

---

### 1.2 Klasifikasi Jaringan Komunikasi

Secara hierarkis, arsitektur jaringan komunikasi dikelompokkan berdasarkan metode pembagian media dan mekanisme pengalihannya.

![[kdjk-k9-klasifikasi-jaringan-komunikasi-01.png]]

> [!NOTE] Analisis Teknis Diagram: Klasifikasi Jaringan Komunikasi
> - **Tingkat 1 (Akar Taksonomi):** *Communication Network* terbagi menjadi dua cabang utama:
>   1. **Broadcast Communication Network:** Seluruh simpul berbagi satu media transmisi bersama sehingga pesan yang dipancarkan oleh satu pengirim dapat diterima oleh semua simpul pada domain siaran tersebut. Contoh protokolnya meliputi *Ethernet*, *Token Ring*, dan *FDDI*.
>   2. **Switched Communication Network:** Informasi dialirkan melalui jaringan simpul pengalih (*switching nodes*) dari sumber menuju tujuan spesifik.
> - **Tingkat 2 (Cabang *Switched*):** Terpecah menjadi **Circuit-Switched Communication Network** (contoh: *PSTN*, *ISDN*) yang mengunci jalur terdedikasi, dan **Packet-Switched Communication Network** yang membagi aliran data menjadi paket-paket dan berbagi tautan secara dinamis.
> - **Tingkat 3 (Cabang *Packet-Switched*):** Terbagi lagi menjadi dua arsitektur operasional:
>   1. **Datagram Network:** Beroperasi tanpa koneksi (*connectionless*), di mana setiap paket dirutekan secara independen berdasarkan alamat tujuan penuh (contoh utama: protokol **IP**).
>   2. **Virtual Circuit Network:** Beroperasi berorientasi koneksi (*connection-oriented*), di mana jalur logis ditetapkan terlebih dahulu menggunakan pengenal sirkuit virtual sebelum paket mengalir (contoh: **ATM**, **Frame Relay**, **X.25**).
> - **Implikasi Teknis:** Pemahaman taksonomi ini menegaskan posisi protokol IP sebagai jaringan *switched* berbasis *packet switching* tipe *datagram*, yang memisahkan kompleksitas keandalan dari inti jaringan ke ujung (*end-system*).

---

### 1.3 Fungsi Esensial Jaringan dan Pola Transfer Informasi

Fungsi esensial (*essential network function*) sebuah jaringan komunikasi adalah **mentransfer informasi di antara para pengguna yang terhubung pada jaringan atau internetwork**, sekaligus **mendukung proses bisnis organisasi** (*company's business processes*). Dalam praktiknya, informasi yang ditransfer dapat berbentuk dua pola utama:

1. **Blok Informasi Tunggal (*Single Block of Information*):**
   Data dikirimkan dalam satu kesatuan diskret yang berdiri sendiri (misalnya satu pesan kueri DNS atau satu datagram tunggal). Isu kritis pada pola ini mencakup:
   - Apakah blok berhasil dikirimkan secara benar dan utuh ke tujuan (*correct delivery*)?
   - Berapa besar tunda (*delay*) yang dialami saat melintasi jaringan?
2. **Sekuens Blok Informasi (*Sequence of Blocks of Information*):**
   Data berupa aliran berurutan dari banyak blok yang memiliki keterkaitan temporal (*temporally related*), seperti aliran paket suara, video *streaming*, atau transfer berkas besar. Selain ketepatan isi dan *delay*, pola ini memunculkan dua isu tambahan yang krusial:
   - Bagaimana memastikan seluruh blok diterima dalam **urutan yang tepat** (*in-sequence delivery*)?
   - Bagaimana menjaga agar **hubungan temporal antar-blok** tetap terpelihara dengan baik (*unimpaired temporal relation* / meminimalkan variasi tunda atau *jitter*)?

![[kdjk-k9-transfer-informasi-blok-sekuensial-02.png]]

> [!NOTE] Analisis Teknis Diagram: Transfer Blok Tunggal vs Sekuens Blok Berbasis Waktu
> - **Jalur Atas (Blok Tunggal):** Satu blok informasi berwarna hijau masuk ke dalam awan jaringan (*Network*) pada waktu $t_0$ dan keluar di sisi penerima pada waktu $t_1$. Selisih waktu $\Delta t = t_1 - t_0$ merepresentasikan total *network delay*. Karena hanya ada satu blok, parameter evaluasinya cukup berupa integritas data dan besarnya $t_1 - t_0$.
> - **Jalur Bawah (Sekuens Blok Terkait Waktu):** Empat blok berwarna oranye dikirimkan oleh sumber dengan selang waktu antar-blok yang seragam (periodik). Setelah melewati antrean dan rute jaringan di dalam awan *Network*, keempat blok tiba di penerima dengan jarak antar-waktu yang tidak lagi seragam (blok ke-2 dan ke-3 merapat, sedangkan blok ke-3 dan ke-4 merenggang).
> - **Implikasi Teknis:** Distorsi jarak waktu antar-paket akibat antrean dinamis di jaringan (*packet delay variation* atau *jitter*) harus diredam di sisi penerima (misalnya memakai *playout buffer* pada aplikasi audio/video *real-time*) atau dikendalikan oleh protokol lapisan transport.

---

### 1.4 Komunikasi End-to-End pada Lapisan Transport

Karena jaringan *packet switching* (seperti IP) hanya beroperasi secara *hop-by-hop* pada tiga lapisan terbawah (*Physical*, *Data Link*, dan *Network*), jaminan keandalan aliran pesan untuk aplikasi diselesaikan oleh **protokol transport yang beroperasi secara *end-to-end*** di antara *end system* pengirim dan penerima.

![[kdjk-k9-komunikasi-end-to-end-03.png]]

> [!NOTE] Analisis Teknis Diagram: Arsitektur Komunikasi End-to-End
> - **Komponen Sisi Ujung (*End System* $\alpha$ dan $\beta$):** Memiliki tumpukan protokol penuh mulai dari aplikasi (*Messages*), *Transport layer* (*Segments*), *Network layer*, *Data link layer*, hingga *Physical layer*.
> - **Komponen Perantara (Router di Tengah):** Dua simpul perantara di bagian tengah hanya mengimplementasikan tiga lapisan terbawah (*Network*, *Data link*, dan *Physical layer*). Simpul perantara tidak membaca maupun memproses *header* lapisan transport.
> - **Antarmuka Layanan (*Network Service*):** Garis horizontal putus-putus memisahkan *Network service* di bawah dengan *Transport layer* di atasnya. Lapisan jaringan menyediakan layanan transfer paket melintasi banyak *hop*, sedangkan lapisan transport berkomunikasi secara logis antar-ujung (panah horizontal *Segments*) untuk menangani pemecahan pesan, urutan segmen, kontrol kesalahan, dan kontrol aliran.
> - **Implikasi Teknis:** Prinsip desain *end-to-end* ini memungkinkan inti jaringan (*core routers*) tetap sederhana dan berkecepatan tinggi karena fungsi pemulihan kesalahan dan pengendalian aliran tidak dibebankan ke setiap router perantara pada jaringan *datagram*.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Layanan Jaringan: Datagram vs Virtual Circuit|Selanjutnya: 2. Layanan Jaringan: Datagram vs Virtual Circuit]]

---

## 2. Layanan Jaringan: Datagram vs Virtual Circuit

Dalam arsitektur jaringan paket, antarmuka layanan jaringan (*network service*) kepada lapisan di atasnya diklasifikasikan ke dalam dua paradigma utama: **Connectionless** (*nir-koneksi*) dan **Connection-Oriented** (*berorientasi koneksi*).

### 2.1 Layanan Connectionless (Datagram Network)

Layanan *connectionless* beroperasi menyerupai sistem layanan pos:
- **Mekanisme Sederhana:** Tidak ada fase pembentukan koneksi (*no connection setup*) sebelum pengiriman data.
- **Pengiriman Seketika:** Pengirim dapat langsung mengirimkan permintaan atau paket kapan saja melalui primitif `SEND()`, dan penerima menerima melalui primitif `RECV()`.
- **Independensi Paket:** Setiap paket (*datagram*) membawa alamat tujuan lengkap secara mandiri dan dapat menempuh jalur berbeda menuju tujuan yang sama.
- **Tanggung Jawab Kontrol:** Pengendalian kesalahan (*error control*), pengurutan (*sequencing*), dan pengendalian aliran (*flow control*) **tidak** ditangani oleh jaringan, melainkan didelegasikan sepenuhnya ke **lapisan transport pada sistem ujung** (*end-system transport layer*).

---

### 2.2 Layanan Connection-Oriented (Virtual Circuit Network)

Layanan *connection-oriented* beroperasi menyerupai sambungan telepon:
- **Lebih Kompleks Namun Lebih Andal:** Membutuhkan tiga fase operasional yang jelas:
  1. **Connection Setup (*Pembentukan Koneksi*):** Pengirim wajib membangun sirkuit virtual terlebih dahulu sebelum mengirim data. Pada fase *call setup* ini, parameter penggunaan dan **Quality of Service (QoS)** dapat dinegosiasikan, serta sumber daya jaringan (*buffer* dan *bandwidth*) dapat dialokasikan untuk menjamin aliran data pengguna tertangani sesuai kebutuhan.
  2. **Data Transfer:** Pengirim memanggil `SEND()` dan penerima memanggil `RECV()` secara berurutan mengikuti jalur sirkuit virtual yang sudah ditetapkan (ditandai oleh *Virtual Circuit Identifier* / VCI).
  3. **Connection Release (*Penutupan Koneksi*):** Koneksi ditutup atau dilepas (*close / terminate*) setelah komunikasi selesai untuk membebaskan sumber daya yang dipesan.
- **Tanggung Jawab Kontrol:** *Error control*, *sequencing*, dan *flow control* ditangani langsung oleh protokol atau layanan jaringan yang bersangkutan.

---

### 2.3 Empat Kelas Layanan Jaringan dan Matriks Perbandingan

Secara ringkas, jaringan komunikasi modern menawarkan empat varian layanan utama:
1. **Best-effort connectionless service:** Pengiriman datagram tanpa jaminan urutan, keandalan, maupun batas *delay* (contoh: IP standar).
2. **Low-delay connectionless service:** Pengiriman datagram tanpa koneksi yang diprioritaskan agar waktu tundanya rendah.
3. **Connection-oriented reliable stream service:** Pengiriman aliran *byte* terurut bebas galat setelah pembentukan koneksi (contoh: TCP di atas IP atau X.25).
4. **Connection-oriented transfer of packets with delay and bandwidth guarantees:** Pengiriman paket berorientasi koneksi dengan garansi ketat terhadap batas *delay* dan *bandwidth* minimum (contoh: layanan ATM CBR/VBR atau RSVP/IntServ).

| Dimensi Perbandingan | Datagram (*Connectionless*) | Virtual Circuit (*Connection-Oriented*) | Circuit Switching (Pembanding UTS) |
| :--- | :--- | :--- | :--- |
| **Setup Koneksi** | Tidak ada (*immediate send*) | Wajib sebelum transfer data (*call setup*) | Wajib (*dedicated physical/TDM path*) |
| **Informasi Alamat di Paket** | Alamat tujuan penuh (*full destination address*) | Nomor sirkuit virtual lokal (*VCI / label*) | Tidak perlu alamat per paket (menggunakan *timeslot*/jalur fisik) |
| **Informasi Status di Router** | Tidak menyimpan status koneksi per aliran | Menyimpan tabel pemetaan VCI tiap koneksi aktif | Menyimpan reservasi sirkuit fisik di setiap sentral |
| **Rute Paket dalam Satu Aliran** | Bisa berbeda-beda per paket (*dynamic*) | Tetap mengikuti jalur yang disepakati saat *setup* | Jalur fisik tunggal dan tetap |
| **Urutan Kedatangan Paket** | Dapat tiba tidak berurutan (*out-of-order*) | Dijamin berurutan (*in-sequence*) | Terjamin berurutan |
| **Dampak Kegagalan Simpul/Link** | Paket dialihkan otomatis ke rute alternatif | Sirkuit virtual putus; perlu *setup* ulang | Panggilan terputus total |
| **Penanganan QoS & Kongesti** | Sulit (*best-effort*); bergantung lapisan atas | Dapat dinegosiasikan saat *setup* | Kapasitas dan *delay* konstan terjamin |
| **Contoh Teknologi** | IP (Internet), UDP | ATM, Frame Relay, X.25, MPLS | PSTN, ISDN |

> [!navigasi] Navigasi Subbab
> [[#1. Taksonomi Jaringan dan Topologi Jaringan Paket|Sebelumnya: 1. Taksonomi Jaringan dan Topologi Jaringan Paket]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram|Selanjutnya: 3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram]]

---

## 3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram

Jika mekanisme perutean mengalami kegagalan, konsekuensi langsungnya di sisi pengguna adalah: paket IP tidak dapat mencapai *host* tujuan, komunikasi antar-komputer terputus, dan proses kerja atau layanan jaringan tidak terselesaikan. Untuk mencegah meledaknya ukuran tabel perutean di Internet global, digunakan pengalamatan hierarkis berbasis **CIDR (*Classless Inter-Domain Routing*)**.

### 3.1 Agregasi Rute CIDR dan Aturan Longest Prefix Match

CIDR memungkinkan skema **perutean hierarkis (*hierarchical routing*)** di mana router *backbone* tidak perlu menyimpan entri alamat untuk setiap organisasi atau jaringan kecil secara individual, melainkan cukup mengagregasi blok alamat yang memiliki awalan (*prefix*) jaringan identik ke dalam satu entri rute.

![[kdjk-k9-cidr-hierarki-routing-04.png]]

> [!NOTE] Analisis Teknis Diagram: Hierarki Topologi Pengalamatan CIDR
> - **Struktur Hierarki 4 Tingkat:**
>   - **Tingkat 1 (*Internet Backbone*):** Terhubung langsung ke penyedia layanan besar (**ISP X**).
>   - **Tingkat 2 (**ISP X**):** Memegang tiga blok agregat alamat: `206.0.64.0/18`, `204.188.0.0/15`, dan `209.88.232.0/21`.
>   - **Tingkat 3 (*Pelanggan ISP X*):** **Company X** mendapat delegasi `206.0.68.0/22` (subset dari `206.0.64.0/18`), sedangkan **ISP y** mendapat delegasi `209.88.237.0/24` (subset dari `209.88.232.0/21`).
>   - **Tingkat 4 (*Pelanggan ISP y*):** **Organization z1** memegang `209.88.237.192/26` dan **Organization z2** memegang `209.88.237.0/26` (keduanya merupakan partisi dari `/24` milik ISP y).
> - **Implikasi Teknis:** Karena blok pelanggan berada di dalam rentang prefix penyedia di atasnya (*supernet*), router di lapisan atas cukup mengetahui blok agregat induk.

![[kdjk-k9-cidr-agregasi-prefix-05.png]]

> [!NOTE] Analisis Teknis Diagram: Isolasi Pengetahuan Rute & Penerusan Berbasis Prefix CIDR
> - **Abstraksi di *Backbone*:** Router *backbone* sama sekali tidak mengetahui keberadaan internal *Company X*, *ISP y*, maupun *Organization z1/z2*. *Backbone* cukup meneruskan seluruh paket yang cocok dengan prefix besar `206.0.64.0/18`, `204.188.0.0/15`, atau `209.88.232.0/21` menuju **ISP X**.
> - **Abstraksi di *ISP X*:** ISP X tidak perlu mengetahui sub-jaringan *z1* dan *z2*. ISP X hanya mencocokkan `206.0.68.0/22` ke *Company X* dan `209.88.237.0/24` ke *ISP y*.
> - **Penerusan di *ISP y*:** ISP y memecah prefix `/24` miliknya menjadi rute spesifik `/26`, yakni `209.88.237.192/26` menuju *Organization z1* dan `209.88.237.0/26` menuju *Organization z2*.
> - **Implikasi Teknis (*Longest Prefix Match*):** Apabila suatu entri tabel perutean memiliki kecocokan ganda (misalnya `209.88.232.0/21` dan `209.88.237.0/24`), router wajib memilih entri dengan **prefix terpanjang** (*Longest Prefix Match* / LPM), yaitu `/24` dibanding `/21`, karena panjang prefix yang lebih besar menunjukkan rute yang paling spesifik.

Secara formal, aturan pencarian tabel perutean (*routing table lookup*) dengan **Longest Prefix Match** dinyatakan sebagai:

$$r^* = \arg\max_{r \in \mathcal{R}} \left\{ \ell(r) \;\middle|\; \big(A_{\text{dest}} \mathbin{\&} M(\ell(r))\big) = P(r) \right\}$$

*Keterangan:*
- $r^*$ : Entri rute terpilih pada tabel perutean.
- $\mathcal{R}$ : Himpunan seluruh entri rute dalam tabel perutean router.
- $\ell(r)$ : Panjang *network prefix* (dalam bit, $0 \le \ell(r) \le 32$ untuk IPv4) pada entri rute $r$.
- $A_{\text{dest}}$ : Alamat IP tujuan 32-bit pada *header* paket yang masuk.
- $M(\ell(r))$ : *Subnet mask* 32-bit dengan $\ell(r)$ bit awal bernilai `1` dan sisanya `0`.
- $P(r)$ : Alamat *network prefix* milik entri rute $r$.

---

### 3.2 Pemisahan Fungsi Router: IP Forwarding vs Routing Algorithm

Pada perutean paket IP (*IP packet routing*), terdapat dua fungsi yang dipisahkan secara arsitektural di dalam sistem operasi router:

1. **IP Forwarding (*Data Plane* — Fungsi Penerusan Paket):**
   - **Tugas:** Menentukan bagaimana meneruskan paket yang baru tiba dari suatu *interface input* ke *interface output* (*next-hop*) yang tepat berdasarkan tabel perutean lokal.
   - **Eksekutor:** Dilaksanakan langsung oleh modul protokol **IP di dalam *OS Kernel*** agar pemrosesan berlangsung sangat cepat per paket.
2. **Routing Algorithm (*Control Plane* — Fungsi Pembentukan Rute):**
   - **Tugas:** Menentukan bagaimana cara mencari jalur optimal, bertukar informasi keterjangkauan (*reachability*) dengan router lain, dan mengisi/memperbarui (*setup*) entri tabel perutean.
   - **Eksekutor:** Dijalankan oleh **proses *user-level*** (*routing daemon* seperti `ospfd`, `bgpd`, atau `routed`) yang beroperasi secara periodik maupun *event-driven*.

```mermaid
flowchart LR
    P["Paket Masuk<br/>(Input Interface)"] --> FWD["IP Forwarding (OS Kernel)<br/>Data Plane: Lookup LPM"]
    RT[("Tabel Perutean<br/>(Routing Table)")] --> FWD
    FWD --> OUT["Kirim ke Next-Hop<br/>(Output Interface)"]
    ALG["Algoritma Routing (User-Level)<br/>Control Plane: OSPF / RIP / BGP"] -->|"Update / Setup Rute"| RT
    NBR["Pesan Kontrol Router Tetangga<br/>(LSA / Distance Vector)"] <--> ALG
```

---

### 3.3 Tracing Hop-by-Hop Forwarding Datagram dan Prinsip Utama IP

Dalam jaringan *datagram*, penerusan paket dilakukan secara **hop-by-hop**: tidak ada satu router pun yang perlu menyimpan rute lengkap dari sumber hingga tujuan akhir. Setiap router hanya mengetahui **langkah berikutnya (*next hop*)** yang membawa paket IP semakin dekat ke tujuan.

![[kdjk-k9-forwarding-datagram-06.png]]

> [!NOTE] Analisis Teknis Diagram: Tracing Hop-by-Hop Forwarding Datagram dari X ke E
> - **Topologi Jaringan (6 Simpul):** Simpul **X** terhubung ke **C**; **C** terhubung ke **A** dan **D**; **A** terhubung ke **B** dan **C**; **B** terhubung ke **A**, **D**, dan **E**; **D** terhubung ke **C** dan **B**; dan **E** terhubung ke **B**.
> - **Tabel Forwarding Tiap Simpul (Kolom `TO` $\rightarrow$ `NEXT HOP`):**
>   - **Simpul X:** `A->C`, `B->C`, `C->C`, `D->C`, `E->C`, `X->-`.
>   - **Simpul C:** `A->A`, `B->D`, `C->-`, `D->D`, `E->D`, `X->X`.
>   - **Simpul D:** `A->B`, `B->B`, `C->C`, `D->-`, `E->B`, `X->C`.
>   - **Simpul B:** `A->A`, `B->-`, `C->D`, `D->D`, `E->E`, `X->D`.
>   - **Simpul A:** `A->-`, `B->B`, `C->C`, `D->C`, `E->B`, `X->C`.
>   - **Simpul E:** `A->B`, `B->B`, `C->B`, `D->B`, `E->-`, `X->B`.
> - **Alur Perjalanan Paket Tujuan E dari Sumber X (kotak abu-abu bertuliskan `E`):**
>   1. **Di X:** Membaca baris `TO = E` $\rightarrow$ `NEXT HOP = C`. Paket diteruskan ke **C**.
>   2. **Di C:** Membaca baris `TO = E` $\rightarrow$ `NEXT HOP = D`. Paket diteruskan ke **D**.
>   3. **Di D:** Membaca baris `TO = E` $\rightarrow$ `NEXT HOP = B`. Paket diteruskan ke **B**.
>   4. **Di B:** Membaca baris `TO = E` $\rightarrow$ `NEXT HOP = E`. Paket diserahkan ke tujuan akhir **E**.
> - **Implikasi Teknis:** Setiap simpul hanya melihat alamat tujuan `E` dan mencocokkannya dengan tabel lokalnya sendiri tanpa mengetahui daftar hop sebelumnya ataupun hop setelah *next-hop*.

**Empat Prinsip Utama IP Forwarding:**
1. Setiap datagram IP selalu memuat **alamat IP dari *host* tujuan**.
2. **Network prefix** dari alamat IP secara unik mengidentifikasi satu jaringan fisik yang merupakan bagian dari Internet yang lebih besar.
3. Semua *host* dan router yang memiliki *network prefix* yang sama terhubung pada jaringan fisik yang sama dan dapat berkomunikasi secara langsung dengan mengirimkan *frame* pada lapisan MAC (*Data Link*).
4. Setiap jaringan fisik di Internet terhubung ke paling sedikit satu router, yang juga terhubung ke paling sedikit satu jaringan fisik lainnya.

**Urutan Pencarian Tabel Routing (Baik di Host maupun Router):**
Meskipun *host* dan router sama-sama memiliki tabel perutean, ***host* tidak meneruskan paket dari satu *interface* ke *interface* lain** (fungsi *forwarding* dinonaktifkan). Untuk setiap paket IP yang diproses, *lookup* tabel perutean dilakukan dengan prioritas berurutan:
1. Mencari **matching host address** (*host-specific route*, `/32`).
2. Mencari **matching network address** (*network-specific route* sesuai *Longest Prefix Match*).
3. Mencari **default entry** (*default gateway*, `0.0.0.0/0`).

> [!navigasi] Navigasi Subbab
> [[#2. Layanan Jaringan: Datagram vs Virtual Circuit|Sebelumnya: 2. Layanan Jaringan: Datagram vs Virtual Circuit]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP|Selanjutnya: 4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP]]

---

## 4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP

### 4.1 Konsep Domain dan Autonomous System (AS)

Untuk mengelola perutean dalam skala Internet global yang terdiri atas jutaan jaringan, Internet dibagi ke dalam wilayah-wilayah administratif yang disebut **Autonomous System (AS)**:
- **Domain:** Kumpulan router (misalnya di dalam jaringan kampus) yang menjalankan **protokol perutean yang sama**.
- **Autonomous System (AS):** Satu atau lebih domain jaringan yang berada di bawah **satu entitas administrasi tunggal** (*single administration*) dan memiliki kebijakan perutean tersendiri. Setiap AS diidentifikasi secara unik secara global oleh **Autonomous System Number (ASN)**.
- **Contoh AS:**
  - Jaringan kampus IPB University: **ASN IPB = `17553`**.
  - Jaringan *backbone* komersial (misalnya MCI / Telkom).
  - Internet Service Provider (ISP) Regional.

![[kdjk-k9-autonomous-system-07.png]]

> [!NOTE] Analisis Teknis Diagram: Interkoneksi Antar-Autonomous System
> - **Komponen Internal AS 1 dan AS 2:** Masing-masing AS terdiri atas beberapa segmen LAN *Ethernet* (digambarkan sebagai silinder abu-abu) yang saling dihubungkan oleh router-router internal (*intra-AS routers*).
> - **Router Perbatasan (*Border / Gateway Router*):** Terdapat tautan khusus yang menghubungkan satu router di tepi **Autonomous System 1** dengan satu router di tepi **Autonomous System 2**.
> - **Implikasi Teknis:** Kebijakan perutean internal di dalam AS 1 dapat dipilih secara independen dari AS 2. Kedua AS hanya perlu bersepakat menggunakan protokol *inter-domain* pada router perbatasannya untuk bertukar informasi keterjangkauan prefix antar-AS.

---

### 4.2 Intra-Domain Routing (IGP) vs Inter-Domain Routing (EGP)

Perutean pada Internet dilaksanakan dengan mekanisme yang berbeda di dalam sebuah AS (*intra-domain*) dibandingkan antar-AS (*inter-domain*):

```mermaid
flowchart LR
    subgraph AS1["Autonomous System 1 (misal: IPB ASN 17553)"]
        R1["Router Internal A"] <-->|"IGP: OSPF / RIP / IS-IS"| R2["Router Internal B"]
        R2 <-->|"IGP"| BR1["Border Router AS 1"]
    end
    subgraph AS2["Autonomous System 2 (misal: ISP Backbone)"]
        BR2["Border Router AS 2"] <-->|"IGP"| R3["Router Internal C"]
    end
    BR1 <-->|"EGP: BGP (Inter-Domain Routing)"| BR2
```

| Aspek | Intra-Domain Routing | Inter-Domain Routing |
| :--- | :--- | :--- |
| **Cakupan Operasi** | Di dalam satu Autonomous System (AS) saja; mengabaikan jaringan Internet di luar AS | Di antara berbagai AS yang saling terhubung (*interconnected AS*) |
| **Kategori Protokol** | **Interior Gateway Protocol (IGP)** | **Exterior Gateway Protocol (EGP)** |
| **Router Pelaksana** | Seluruh router internal di dalam AS tersebut | Normalnya dijalankan oleh *dedicated border/gateway router* pada tiap AS yang menangani trafik *inter-domain* |
| **Fokus Optimasi** | Performa teknis & rute biaya terpendek (*cost* / *hop count* / *delay*) | Kebijakan bisnis, kesepakatan *peering/transit*, dan keterjangkauan prefix antar-organisasi |
| **Contoh Protokol Populer** | **RIP** (sederhana, lama), **OSPF** (lebih baik, modern), **IS-IS**, **IGRP** | **EGP** (historis), **BGP** (*Border Gateway Protocol*, standar modern) |

---

### 4.3 Komponen Algoritma Routing dan Perbandingan Pendekatan Dasar

Setiap algoritma perutean pada dasarnya memiliki **tiga komponen fungsional**:
1. **Prosedur Pertukaran Informasi:** Mekanisme untuk mengirimkan dan menerima informasi keterjangkauan (*reachability information*) mengenai jaringan ke router lain.
2. **Prosedur Kalkulasi Rute Optimal:** Mekanisme menghitung lintasan terbaik menggunakan algoritma jalur terpendek (*shortest path algorithm*). Tujuannya adalah: *diberikan suatu graf jaringan di mana setiap tautan (link) memiliki nilai biaya (cost), temukan lintasan dengan total biaya paling rendah antara dua simpul jaringan*.
3. **Prosedur Konvergensi Topologi:** Mekanisme mendeteksi serta mempromosikan perubahan topologi (tautan putus, router baru bergabung, atau perubahan *cost*) hingga seluruh router mencapai kondisi konsisten.

Terdapat **dua pendekatan dasar** *shortest path routing* di Internet, yakni **Distance Vector** dan **Link State**:

| Pendekatan | Mekanisme Pertukaran Informasi | Protokol di Internet |
| :--- | :--- | :--- |
| **Distance Vector Routing** | Tiap simpul hanya mengetahui *cost* ke tetangga langsung, lalu secara periodik mengirim daftar (*vector*) jarak estimasinya hanya ke tetangga langsung | **RIP**, **GGP**, **EGP**, **IGRP** |
| **Link State Routing** | Tiap simpul mengukur *cost* ke tetangga langsungnya, mem-*broadcast* informasi *link state* tersebut ke **semua** simpul di jaringan (*flooding*), lalu tiap simpul menghitung tabel perutean secara independen | **OSPF**, **IS-IS** |

![[kdjk-k9-distance-vector-kegagalan-node-08.png]]

> [!NOTE] Analisis Teknis Diagram: Keterbatasan Distance Vector Saat Terjadi Kegagalan Simpul
> - **Mekanisme Rute *Hop-by-Hop*:** Pada jaringan $\{A, B, C, D, E, F\}$, masing-masing simpul hanya menyimpan instruksi *next-hop* untuk mencapai tujuan $F$:
>   - Simpul $A$: untuk mencapai $F$, pergi ke $B$.
>   - Simpul $B$: untuk mencapai $F$, pergi ke $D$.
>   - Simpul $D$: untuk mencapai $F$, pergi ke $E$.
>   - Simpul $E$: langsung ke $F$.
> - **Skenario Kegagalan:** Ketika simpul **D mengalami kegagalan (*node down*, tanda silang merah X)**, simpul $A$ dan $B$ awalnya belum mengetahui kondisi seluruh peta. Keputusan perutean menjadi keliru (paket tetap diarahkan menuju $D$ yang mati) dan jalur alternatif (melalui $C \rightarrow E \rightarrow F$) baru dapat dipakai setelah algoritma *distance vector* selesai melakukan konvergensi ulang (*re-converged*) secara bertahap antar-tetangga.

![[kdjk-k9-link-state-peta-global-09.png]]

> [!NOTE] Analisis Teknis Diagram: Keunggulan Peta Global pada Link State Routing
> - **Visibilitas Topologi Utuh:** Berbeda dengan *distance vector*, pada *link state routing* setiap simpul ($A, B, C, E, F$) memiliki salinan lengkap peta topologi jaringan (ditunjukkan oleh ikon graf mini di dekat masing-masing simpul).
> - **Respon Terhadap Kegagalan:** Ketika simpul **D gagal (*fail*)** dan tautan $B-D$ terputus (tanda silang merah), informasi perubahan status tautan disebarluaskan ke seluruh jaringan. Begitu peta diperbarui, setiap simpul dapat langsung mengkalkulasi ulang rute terpendek baru secara mandiri (misalnya $A \rightarrow B \rightarrow C \rightarrow E \rightarrow F$).
> - **Tantangan Utama:** Seluruh simpul wajib memiliki pandangan topologi (*link state database*) yang konsisten satu sama lain; ketidaksinkronan peta antar-simpul dapat menyebabkan *routing loop* sementara.

**Analogi Geografis di Kota Bogor (Kampus IPB Dramaga ke Kampus IPB Baranangsiang):**
- **Tipe Arahan *Distance Vector* (Seperti Petunjuk Lisan *Turn-by-Turn*):**
  1. Keluar pintu gerbang utama IPB Dramaga $\rightarrow$ 2. Belok kiri ke Terminal Bubulak $\rightarrow$ 3. Menuju Jalan Baru / Sindang Barang / Gunung Batu / Semplak $\rightarrow$ 4. Belok ke Sempur atau BTM $\rightarrow$ 5. Sampai tujuan Kampus Baranangsiang (BS).
  *Kelemahan:* Arahan bekerja sempurna jika seluruh ruas beroperasi normal, tetapi pengemudi langsung tersesat jika Terminal Bubulak tiba-tiba ditutup dan tidak mengetahui jalan memutar alternatif (misalnya berbelok via Terminal Laladon lalu menyambung ke langkah 3–5).
- **Tipe Arahan *Link State* (Seperti Membawa Peta Lengkap):**
  Pengemudi memegang peta jalan Kota Bogor secara utuh. Jika salah satu persimpangan atau terminal ditutup, rute terpendek alternatif dapat dihitung ulang seketika pada setiap belokan.

> [!navigasi] Navigasi Subbab
> [[#3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram|Sebelumnya: 3. Pengalamatan Hierarkis CIDR dan Mekanisme Forwarding Datagram]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Link-State Routing dan Algoritma Dijkstra|Selanjutnya: 5. Link-State Routing dan Algoritma Dijkstra]]

---

## 5. Link-State Routing dan Algoritma Dijkstra

### 5.1 Siklus Operasi Link-State Routing Protocol

Pada *Link-State Routing*, setiap router menjalankan lima langkah operasional secara berurutan untuk membangun tabel peruteannya secara independen:
1. **Menemukan Tetangga (*Neighbor Discovery*):** Mengidentifikasi router yang terhubung langsung pada tautan lokal (misalnya melalui paket *Hello* pada OSPF).
2. **Mengukur Biaya Tautan (*Link Cost Measurement*):** Mengukur metrik biaya (*delay*, *inverse bandwidth*, atau metrik administratif) ke setiap tetangga langsung.
3. **Menyebarkan Paket Link-State (*LSA Flooding*):** Membentuk *Link-State Advertisement* (LSA) yang berisi daftar tetangga beserta biayanya, lalu mem-*broadcast* paket tersebut ke **semua** simpul lain dalam domain menggunakan teknik **flooding** (meneruskan salinan LSA ke seluruh *interface* keluar selain *interface* datangnya LSA).
4. **Membangun Peta Global (*Link-State Database* / LSDB):** Mengumpulkan seluruh LSA sehingga tiap router memiliki basis data topologi dan biaya tautan yang identik dan lengkap.
5. **Menghitung Lintasan Terpendek (*Shortest Path Calculation*):** Menjalankan **Algoritma Dijkstra** pada LSDB lokal untuk menghasilkan tabel perutean (*IP Routing Table*) menuju setiap tujuan, dengan jaminan konvergensi yang pasti.

![[kdjk-k9-link-state-operasi-lsa-10.png]]

> [!NOTE] Analisis Teknis Diagram: Arsitektur Internal Operasi Link State Routing
> - **Aliran Masuk (*Received LSAs*):** Router menerima paket LSA dari router-router lain dan menyimpannya ke dalam **Link State Database (LSDB)** (kotak kuning).
> - **Mekanisme Penyebaran (*Flooding*):** LSDB segera meneruskan LSA baru keluar ke *interface* lainnya (*LSAs are flooded to other interfaces*, tiga panah ke bawah) agar seluruh router di jaringan memiliki salinan peta yang konsisten.
> - **Pemrosesan Lokal (*Dijkstra's Algorithm*):** Berdasarkan peta utuh di dalam LSDB, prosesor router menjalankan algoritma Dijkstra (panah kanan) untuk mengisi dan memutakhirkan **IP Routing Table** (kotak merah muda) milik router tersebut.

```mermaid
flowchart LR
    D["1. Temukan Tetangga<br/>& Ukur Link Cost"] --> B["2. Bentuk LSA &<br/>Broadcast via Flooding"]
    B --> DB[("3. Sinkronisasi<br/>Link State Database (LSDB)")]
    DB --> DJ["4. Eksekusi<br/>Algoritma Dijkstra"]
    DJ --> RT[("5. Hasilkan<br/>IP Routing Table")]
```

---

### 5.2 Formalisasi Matematis, Notasi, dan Pseudocode Algoritma Dijkstra

Algoritma Dijkstra bersifat **terpusat secara informasi** (*global topology known to all nodes* via *link-state broadcast*) dan bekerja secara **iteratif**: setelah $k$ iterasi, simpul sumber telah mengetahui lintasan biaya terendah (*least-cost path*) secara pasti menuju $k$ simpul tujuan terdekat.

**Notasi Matematis:**
- $c(i, j)$ : Biaya tautan (*link cost*) langsung dari simpul $i$ ke simpul $j$. Jika $i$ dan $j$ bukan tetangga langsung, maka $c(i, j) = \infty$.
- $D(v)$ : Estimasi biaya lintasan saat ini (*current path cost*) dari simpul sumber (*source*) ke simpul tujuan $v$.
- $p(v)$ : Simpul pendahulu (*predecessor node*) sebelum $v$ di sepanjang lintasan terpendek saat ini menuju $v$.
- $N$ : Himpunan simpul yang lintasan biaya terendahnya dari sumber telah **diketahui secara pasti** (*permanently settled*).

**Persamaan Relaksasi (*Edge Relaxation*):**
Saat simpul $w$ baru ditambahkan ke dalam $N$, estimasi jarak setiap tetangga $v \notin N$ yang bertetangga langsung dengan $w$ diperbarui menggunakan aturan:

$$D(v) = \min\Big( D(v),\; D(w) + c(w, v) \Big)$$

*Keterangan:*
- $D(v)$ di sisi kiri : Nilai estimasi biaya terbaru dari simpul sumber ke simpul $v$.
- $D(v)$ di sisi kanan : Nilai estimasi biaya lama ke $v$ sebelum mempertimbangkan jalur melalui $w$.
- $D(w)$ : Biaya lintasan terpendek yang sudah pasti dari sumber menuju simpul $w$.
- $c(w, v)$ : Biaya tautan langsung dari simpul $w$ ke simpul $v$. Jika $D(w) + c(w, v) < D(v)$, maka $D(v)$ diperbarui dan pendahulunya dicatat menjadi $p(v) = w$.

**Pseudocode Algoritma Dijkstra (Sumber = $A$):**

```text
1  Initialization:
2    N = {A}
3    for all nodes v:
4      if v adjacent to A:
5        then D(v) = c(A, v), p(v) = A
6        else D(v) = infinity
7
8  Loop:
9    find w not in N such that D(w) is a minimum
10   add w to N
11   update D(v) for all v adjacent to w and not in N:
12     D(v) = min( D(v), D(w) + c(w, v) )
13     /* new cost to v is either old cost to v or known
14        shortest path cost to w plus cost from w to v */
15 until all nodes in N
```

**Kompleksitas Waktu:**
Untuk jaringan dengan $n = |V|$ simpul:
- Implementasi standar tanpa *priority queue* (pencarian linear nilai $\min D(w)$ pada setiap dari $n$ iterasi) membutuhkan $\frac{n(n+1)}{2}$ perbandingan sehingga kompleksitas waktunya adalah $\mathcal{O}(n^2)$.
- Implementasi menggunakan *binary min-heap* menurunkan kompleksitas menjadi $\mathcal{O}(|E| \log |V|)$.

---

### 5.3 Tracing Algoritma Dijkstra: Graf 6 Simpul (A hingga F)

Berikut adalah *tracing* lengkap pencarian jalur terpendek dari simpul sumber **$A$** ke seluruh simpul lain $\{B, C, D, E, F\}$ pada graf berbobot dengan himpunan sisi:
$$c(A,B)=2,\; c(A,C)=5,\; c(A,D)=1,\; c(B,C)=3,\; c(B,D)=2,\; c(C,D)=3,\; c(C,E)=1,\; c(C,F)=5,\; c(D,E)=1,\; c(E,F)=2$$

![[kdjk-k9-dijkstra-contoh-tabel-graf-12.png]]

> [!NOTE] Analisis Teknis Diagram: Tabel Iterasi dan Pohon Jalur Terpendek Dijkstra
> - **Bagian Atas (Tabel Eksekusi):** Menampilkan evolusi himpunan $N$ (*start N*) dari langkah `0` hingga `5` beserta pasangan nilai $D(v), p(v)$ untuk masing-masing simpul tujuan.
> - **Bagian Bawah (Graf Jaringan & Garis Merah):** Topologi 6 router $\{A, B, C, D, E, F\}$ dengan bobot biaya di setiap tautan. Garis tebal berwarna **merah** menandai cabang-cabang pohon rentang terpendek (*Shortest Path Tree*) yang berakar di $A$: $(A, B)$, $(A, D)$, $(D, E)$, $(E, C)$, dan $(E, F)$.

**Tabel Tracing Lengkap Step-by-Step:**

| Step | $N$ (Sudah Pasti) | $D(B), p(B)$ | $D(C), p(C)$ | $D(D), p(D)$ | $D(E), p(E)$ | $D(F), p(F)$ | Simpul Dipilih ($w$ min) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | $\{A\}$ | $2, A$ | $5, A$ | **$1, A$** | $\infty$ | $\infty$ | Pilih **$D$** ($D(D)=1$) |
| **1** | $\{A, D\}$ | $2, A$ | $\min(5, 1+3)=4, D$ | — | **$\min(\infty, 1+1)=2, D$** | $\infty$ | Pilih **$E$** (seri $2$ dengan $B$) |
| **2** | $\{A, D, E\}$ | **$2, A$** | $\min(4, 2+1)=3, E$ | — | — | $\min(\infty, 2+2)=4, E$ | Pilih **$B$** ($D(B)=2$) |
| **3** | $\{A, D, E, B\}$ | — | **$3, E$** | — | — | $4, E$ | Pilih **$C$** ($D(C)=3$) |
| **4** | $\{A, D, E, B, C\}$ | — | — | — | — | **$4, E$** | Pilih **$F$** ($D(F)=4$) |
| **5** | $\{A, D, E, B, C, F\}$ | — | — | — | — | — | **Selesai** |

**Hasil Akhir Lintasan Terpendek dan Tabel Forwarding dari Simpul $A$:**
- Menuju **$B$**: lintasan $A \rightarrow B$, biaya $= 2$ (*Next Hop*: $B$).
- Menuju **$C$**: lintasan $A \rightarrow D \rightarrow E \rightarrow C$, biaya $= 1 + 1 + 1 = 3$ (*Next Hop*: $D$).
- Menuju **$D$**: lintasan $A \rightarrow D$, biaya $= 1$ (*Next Hop*: $D$).
- Menuju **$E$**: lintasan $A \rightarrow D \rightarrow E$, biaya $= 1 + 1 = 2$ (*Next Hop*: $D$).
- Menuju **$F$**: lintasan $A \rightarrow D \rightarrow E \rightarrow F$, biaya $= 1 + 1 + 2 = 4$ (*Next Hop*: $D$).

---

### 5.4 Tracing Algoritma Dijkstra: Graf Berbobot (Simpul 1 hingga 6)

Pada ilustrasi graf berbobot klasik di slide perkuliahan, kita mencari lintasan terpendek dari simpul asal **$1$** (berlabel $a$, jarak awal $0$) menuju simpul tujuan **$5$** (berlabel $b$).

![[kdjk-k9-dijkstra-ilustrasi-awal-11.png]]

> [!NOTE] Analisis Teknis Diagram: Inisialisasi Graf 6 Simpul (1 sampai 6)
> - **Keadaan Awal (Step 0):** Simpul **1 ($a$)** memiliki jarak inisial `0` (berwarna kuning), sedangkan simpul **2, 3, 4, 5 ($b$), dan 6** masih berlabel tak hingga `∞` (merah) karena belum dieksplorasi.
> - **Struktur Bobot Sisi:** $c(1,2)=7$, $c(1,3)=9$, $c(1,6)=14$, $c(2,3)=10$, $c(2,4)=15$, $c(3,4)=11$, $c(3,6)=2$, $c(4,5)=6$, $c(5,6)=9$.

**Penelusuran Lengkap dari Simpul $1$ ke $5$:**

| Step | $N$ | $D(2), p(2)$ | $D(3), p(3)$ | $D(4), p(4)$ | $D(5), p(5)$ | $D(6), p(6)$ | Keterangan Relaksasi |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| **0** | $\{1\}$ | **$7, 1$** | $9, 1$ | $\infty$ | $\infty$ | $14, 1$ | Pilih **$2$** ($D(2)=7$) |
| **1** | $\{1, 2\}$ | — | **$9, 1$** | $22, 2$ | $\infty$ | $14, 1$ | $D(3)=\min(9, 7+10)=9$; $D(4)=7+15=22$. Pilih **$3$** |
| **2** | $\{1, 2, 3\}$ | — | — | $20, 3$ | $\infty$ | **$11, 3$** | $D(4)=\min(22, 9+11)=20$; $D(6)=\min(14, 9+2)=11$. Pilih **$6$** |
| **3** | $\{1, 2, 3, 6\}$ | — | — | **$20, 3$** | $20, 6$ | — | $D(5)=\min(\infty, 11+9)=20$. Pilih **$4$** (atau **$5$**) |
| **4** | $\{1, 2, 3, 6, 4\}$ | — | — | — | **$20, 6$** | — | $D(5)=\min(20, 20+6)=20$. Pilih **$5$** |
| **5** | $\{1, 2, 3, 6, 4, 5\}$ | — | — | — | — | — | **Selesai** |

**Kesimpulan Lintasan Optimal ke Simpul $5$ ($b$):**
Jalur terpendek dari simpul $1$ ke simpul $5$ adalah **$1 \rightarrow 3 \rightarrow 6 \rightarrow 5$** dengan total biaya minimum sebesar $9 + 2 + 9 = \mathbf{20}$.

> [!navigasi] Navigasi Subbab
> [[#4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP|Sebelumnya: 4. Arsitektur Perutean Global: Autonomous System, IGP, dan EGP]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#6. Distance Vector Routing dan Persamaan Bellman-Ford|Selanjutnya: 6. Distance Vector Routing dan Persamaan Bellman-Ford]]

---

## 6. Distance Vector Routing dan Persamaan Bellman-Ford

### 6.1 Karakteristik Algoritma dan Struktur Distance Table

Berbeda dengan *Link-State* yang membutuhkan peta global, **Distance Vector Routing** memiliki empat sifat operasional utama:
1. **Terdistribusi (*Distributed*):** Setiap simpul hanya berkomunikasi dan bertukar informasi vektor jarak (*distance vector*) dengan **tetangga yang terhubung langsung** (*directly-attached neighbors*), tanpa pernah mengetahui peta topologi utuh.
2. **Iteratif (*Iterative*):** Proses pertukaran dan pembaruan berlangsung terus-menerus hingga tidak ada lagi simpul yang bertukar informasi perubahan jarak.
3. **Asinkron (*Asynchronous*):** Simpul-simpul tidak perlu melakukan iterasi atau pertukaran informasi secara serentak dalam langkah yang terkunci (*no lock-step required*).
4. **Berhenti Sendiri (*Self-Terminating*):** Tidak memerlukan sinyal kontrol eksternal untuk berhenti; begitu tidak ada vektor biaya minimum yang berubah, pengiriman pesan berhenti secara alami.

**Struktur Data *Distance Table* pada Simpul $X$:**
Setiap simpul $X$ memelihara sebuah matriks dua dimensi (*Distance Table*) dengan:
- **Baris:** Setiap kemungkinan simpul tujuan $Y$ di dalam jaringan.
- **Kolom:** Setiap tetangga langsung $Z$ yang terhubung ke simpul $X$.
- **Elemen Sel $D^X(Y, Z)$:** Estimasi biaya lintasan terpendek dari simpul $X$ menuju tujuan $Y$ **dengan melewati tetangga $Z$ sebagai *next hop***.

---

### 6.2 Persamaan Bellman-Ford, Pseudocode, dan Fenomena Routing Loop

Perhitungan nilai sel pada *Distance Table* didasarkan pada **Persamaan Bellman-Ford** (pemrograman dinamis):

$$D^X(Y, Z) = c(X, Z) + \min_{w \in N(Z)} \big\{ D^Z(Y, w) \big\}$$

*Keterangan:*
- $D^X(Y, Z)$ : Jarak estimasi dari simpul $X$ ke tujuan $Y$ melalui tetangga langsung $Z$.
- $c(X, Z)$ : Biaya tautan langsung dari simpul $X$ ke tetangga $Z$.
- $N(Z)$ : Himpunan seluruh tetangga langsung milik simpul $Z$.
- $\min_{w \in N(Z)} \{ D^Z(Y, w) \}$ : Biaya lintasan terpendek yang saat ini diketahui oleh $Z$ untuk mencapai tujuan $Y$ (nilai inilah yang dikirimkan $Z$ ke $X$ sebagai *distance vector* miliknya).

**Siklus Operasi *Event-Driven* pada Setiap Simpul $X$:**

```mermaid
flowchart TD
    W["Wait: Menunggu perubahan link cost c(X,V)<br/>atau pesan vector baru dari tetangga V"] --> C{"Jenis Event?"}
    C -->|"c(X,V) berubah sebesar d"| U1["Untuk semua tujuan y:<br/>D^X(y,V) = D^X(y,V) + d"]
    C -->|"Update dari V untuk tujuan Y (newval)"| U2["D^X(Y,V) = c(X,V) + newval"]
    U1 --> CHK{"Apakah min_w D^X(Y,w)<br/>berubah untuk suatu Y?"}
    U2 --> CHK
    CHK -->|"Ya"| SND["Kirim nilai baru min_w D^X(Y,w)<br/>ke seluruh tetangga langsung"] --> W
    CHK -->|"Tidak"| W
```

**Pseudocode Algoritma Distance Vector (di setiap simpul $X$):**

```text
1  Initialization:
2    for all adjacent nodes v:
3      D^X(*, v) = infinity       /* '*' berarti untuk semua baris tujuan */
4      D^X(v, v) = c(X, v)
5    for all destinations y:
6      send min_w D^X(y, w) to each neighbor   /* w adalah semua tetangga X */
7
8  loop
9    wait (until I see a link cost change to neighbor V
10         or until I receive update from neighbor V)
11
12   if (c(X, V) changes by d)
13     /* ubah biaya ke semua tujuan via tetangga V sebesar d (positif/negatif) */
14     for all destinations y: D^X(y, V) = D^X(y, V) + d
15
16   else if (update received from V wrt destination Y)
17     /* V mengirim nilai baru min_w D^V(Y, w) sebagai "newval" */
18     for the single destination Y: D^X(Y, V) = c(X, V) + newval
19
20   if we have a new min_w D^X(Y, w) for any destination Y
21     send new value of min_w D^X(Y, w) to all neighbors
22 forever
```

---

### 6.3 Tracing Distance Table Node E Menjadi Routing Table

Diberikan graf 5 simpul $\{A, B, C, D, E\}$ dengan biaya tautan:
$$c(A,B)=7,\; c(A,E)=1,\; c(B,C)=1,\; c(B,E)=8,\; c(C,D)=2,\; c(D,E)=2$$

![[kdjk-k9-distance-table-contoh-node-e-13.png]]

> [!NOTE] Analisis Teknis Diagram: Konstruksi Distance Table pada Simpul E
> - **Tetangga Langsung Simpul $E$:** Simpul $E$ memiliki 3 tetangga langsung, yakni **$A$, $B$, dan $D$**, sehingga tabel $D^E()$ memiliki 3 kolom (`via A`, `via B`, `via D`) dan 4 baris tujuan (`A, B, C, D`).
> - **Contoh Kalkulasi Sel Bellman-Ford pada Simpul $E$:**
>   1. **$D^E(C, D)$ (menuju $C$ via $D$):**
>      $$D^E(C, D) = c(E, D) + \min_w \{ D^D(C, w) \} = 2 + 2 = 4$$
>      (Rute optimal: $E \rightarrow D \rightarrow C$).
>   2. **$D^E(A, D)$ (menuju $A$ via $D$ — *Loop!*):**
>      $$D^E(A, D) = c(E, D) + \min_w \{ D^D(A, w) \} = 2 + 3 = 5$$
>      Di sini rute terbaik $D$ menuju $A$ adalah $D \rightarrow E \rightarrow A$ (biaya $2+1=3$). Jika $E$ memilih lewat $D$ untuk ke $A$, paket berputar membentuk *loop* $E \rightarrow D \rightarrow E \rightarrow A$. Namun karena $D^E(A, A) = 1$ jauh lebih kecil dari $5$, $E$ memilih kolom $A$ bukan $D$.
>   3. **$D^E(A, B)$ (menuju $A$ via $B$ — *Loop!*):**
>      $$D^E(A, B) = c(E, B) + \min_w \{ D^B(A, w) \} = 8 + 6 = 14$$
>      Rute terbaik $B$ ke $A$ adalah $B \rightarrow C \rightarrow D \rightarrow E \rightarrow A$ (biaya $1+2+2+1=6$), sehingga lewat $B$ kembali memutar melalui $E$.
> - **Nilai Minimum per Baris (Lingkaran Merah):**
>   - Tujuan $A$: $\min(1, 14, 5) = \mathbf{1}$ (via **$A$**).
>   - Tujuan $B$: $\min(7, 8, 5) = \mathbf{5}$ (via **$D$**, yaitu $E \rightarrow D \rightarrow C \rightarrow B = 2+2+1=5$, mengalahkan jalur langsung $E \rightarrow B = 8$!).
>   - Tujuan $C$: $\min(6, 9, 4) = \mathbf{4}$ (via **$D$**).
>   - Tujuan $D$: $\min(4, 11, 2) = \mathbf{2}$ (via **$D$**).

![[kdjk-k9-distance-table-ke-routing-table-14.png]]

> [!NOTE] Analisis Teknis Diagram: Ekstraksi Routing Table dari Distance Table Node E
> - **Mekanisme Konversi:** Untuk setiap baris tujuan $Y$, router $E$ mengambil nilai terkecil pada baris tersebut di *Distance Table* lalu menuliskan pasangan `(Outgoing link to use, cost)` ke dalam **Routing Table**.
> - **Catatan Koreksi Slide Perkuliahan (Slide 43):** Pada gambar tabel sebelah kanan (*Routing table*), baris tujuan **D** tertulis `(D, 4)` karena kekeliruan penulisan dari baris C di atasnya. Mengacu pada *Distance Table* di sebelah kiri (di mana nilai yang dilingkari merah pada baris D adalah **2** melalui kolom **D**), entri yang benar secara matematis pada *Routing Table* simpul $E$ untuk tujuan $D$ adalah **`(D, 2)`**.

---

### 6.4 Tracing Konvergensi Topologi Tiga Simpul (X, Y, Z)

Diberikan graf segitiga dengan 3 simpul $\{X, Y, Z\}$ dan biaya tautan:
$$c(X, Y) = 2,\quad c(Y, Z) = 1,\quad c(X, Z) = 7$$

![[kdjk-k9-distance-vector-tracing-xyz-15.png]]

![[kdjk-k9-distance-vector-perhitungan-x-16.png]]

> [!NOTE] Analisis Teknis Diagram: Pertukaran Distance Vector & Perhitungan Bellman-Ford di Simpul X
> - **Fase Inisialisasi ($t = 0$, Kolom Kiri):** Setiap simpul hanya mengisi biaya langsung ke tetangganya dan mengisi $\infty$ untuk entri via tetangga lain:
>   - $X$ mengetahui: ke $Y$ via $Y = 2$, ke $Z$ via $Z = 7$. Vektor minimum yang dikirim $X$: $(Y:2,\; Z:7)$.
>   - $Y$ mengetahui: ke $X$ via $X = 2$, ke $Z$ via $Z = 1$. Vektor minimum yang dikirim $Y$: $(X:2,\; Z:1)$.
>   - $Z$ mengetahui: ke $X$ via $X = 7$, ke $Y$ via $Y = 1$. Vektor minimum yang dikirim $Z$: $(X:7,\; Y:1)$.
> - **Iterasi ke-1 ($t = 1$, Kolom Tengah & Gambar Kedua):** Simpul $X$ menerima vektor minimum dari $Z$ dan $Y$, lalu menghitung ulang menggunakan Bellman-Ford:
>   $$D^X(Y, Z) = c(X, Z) + \min_w \{ D^Z(Y, w) \} = 7 + 1 = 8$$
>   $$D^X(Z, Y) = c(X, Y) + \min_w \{ D^Y(Z, w) \} = 2 + 1 = 3$$
>   Karena $3 < 7$, biaya minimum $X$ menuju $Z$ berubah dari $7$ menjadi **$3$** melalui **$Y$**. Pada saat bersamaan, $Z$ menghitung $D^Z(X, Y) = c(Z, Y) + \min_w D^Y(X, w) = 1 + 2 = 3$, sehingga jarak minimum $Z$ ke $X$ juga turun dari $7$ menjadi **$3$** melalui **$Y$**. Sementara pada $Y$, $D^Y(X, Z) = 1+7=8$ dan $D^Y(Z, X) = 2+7=9$, sehingga vektor minimum $Y$ $(X:2,\; Z:1)$ **tidak berubah**.

**Penyelesaian Lengkap Iterasi ke-2 ($t = 2$, Kolom Kanan yang Kosong pada Slide 47):**
Karena pada $t=1$ vektor minimum $X$ berubah menjadi $(Y:2,\; Z:3)$ dan vektor minimum $Z$ berubah menjadi $(X:3,\; Y:1)$ (sedangkan $Y$ tidak mengirim ulang karena vektornya tetap), maka pada iterasi $t = 2$:

1. **Pada Simpul $X$** (menerima vektor baru dari $Z$: $(X:3, Y:1)$):
   - $D^X(Y, Z) = c(X, Z) + 1 = 7 + 1 = 8$, tetap via $Y$ dengan min $= 2$.
   - $D^X(Z, Y) = 3$, tetap via $Y$ dengan min $= 3$.
   - Vektor minimum $X$: $(Y:2,\; Z:3)$ $\rightarrow$ **Tidak berubah**.
2. **Pada Simpul $Y$** (menerima vektor baru dari $X$: $(Y:2, Z:3)$ dan dari $Z$: $(X:3, Y:1)$):
   - $D^Y(X, Z) = c(Y, Z) + \min_w D^Z(X, w) = 1 + 3 = 4$ (turun dari $8$ menjadi $4$, tetapi tetap $> 2$).
   - $D^Y(Z, X) = c(Y, X) + \min_w D^X(Z, w) = 2 + 3 = 5$ (turun dari $9$ menjadi $5$, tetapi tetap $> 1$).
   - Vektor minimum $Y$: $(X:2,\; Z:1)$ $\rightarrow$ **Tidak berubah**.
3. **Pada Simpul $Z$** (menerima vektor baru dari $X$: $(Y:2, Z:3)$):
   - $D^Z(X, Y) = 3$, tetap via $Y$ dengan min $= 3$.
   - $D^Z(Y, X) = c(Z, X) + \min_w D^X(Y, w) = 7 + 2 = 9$, tetap via $Y$ dengan min $= 1$.
   - Vektor minimum $Z$: $(X:3,\; Y:1)$ $\rightarrow$ **Tidak berubah**.

Karena seluruh vektor biaya minimum di $X, Y,$ dan $Z$ tidak lagi mengalami perubahan pada akhir $t = 2$, pertukaran pesan berhenti dan jaringan telah mencapai **konvergensi penuh**.

---

### 6.5 Analisis Komparatif Menyeluruh: Link-State vs Distance Vector

| Kriteria Evaluasi | Link-State Routing (Dijkstra) | Distance Vector Routing (Bellman-Ford) |
| :--- | :--- | :--- |
| **Pengetahuan Topologi** | Global: setiap simpul memiliki peta topologi lengkap (LSDB) | Lokal: tiap simpul hanya tahu jarak ke tetangga langsung dan estimasi dari tetangga |
| **Kompleksitas Pesan (*Message Complexity*)** | Dengan $n$ simpul dan $E$ tautan, membutuhkan penyebaran $\mathcal{O}(n \cdot |E|)$ pesan LSA via *flooding* ke semua simpul | Pertukaran hanya terjadi antar-tetangga langsung, tergantung pada jumlah iterasi konvergensi |
| **Kecepatan Konvergensi** | Cepat ($\mathcal{O}(n^2)$ komputasi lokal), namun dapat terjadi osilasi bila *link cost* berubah sesuai beban trafik | Relatif lebih lambat; rentan terhadap masalah *routing loop* dan *count-to-infinity* saat tautan putus |
| **Ketahanan (*Robustness*) jika Router Salah** | Terisolasi lebih baik: simpul yang bermasalah hanya dapat merusak iklan tautan miliknya sendiri karena tiap simpul menghitung tabelnya sendiri | Kesalahan kalkulasi di satu simpul dapat merambat ke seluruh jaringan (*ripple effect*) karena tabel dibangun dari klaim tetangga |
| **Konsumsi Memori & CPU** | Lebih tinggi (menyimpan LSDB lengkap + menjalankan Dijkstra) | Lebih rendah (hanya menyimpan *distance table* vektor tetangga) |
| **Contoh Protokol** | OSPF, IS-IS | RIP, IGRP |

> [!navigasi] Navigasi Subbab
> [[#5. Link-State Routing dan Algoritma Dijkstra|Sebelumnya: 5. Link-State Routing dan Algoritma Dijkstra]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K9: Jaringan Packet Switching & Algoritma Perutean</b>"]

    Root --> B1["<b>1. Taksonomi & Topologi Paket</b>"]
    Root --> B2["<b>2. Layanan Jaringan End-to-End</b>"]
    Root --> B3["<b>3. CIDR & IP Forwarding</b>"]
    Root --> B4["<b>4. Arsitektur AS, IGP & EGP</b>"]
    Root --> B5["<b>5. Link-State (Dijkstra)</b>"]
    Root --> B6["<b>6. Distance Vector (Bellman-Ford)</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Circuit vs Packet Switching</b><br/>- Circuit: kanal terdedikasi sebelum transfer<br/>- Packet: tanpa reservasi jalur, berbagi link dinamis"]
    B1 --> B1_2["<b>Pola Transfer Informasi</b><br/>- Single block: fokus keutuhan & total delay<br/>- Sequence of blocks: menjaga urutan & jitter"]
    B1 --> B1_3["<b>End-to-End Transport</b><br/>- Router inti cukup lapis 1–3<br/>- Lapisan transport tangani keandalan di ujung"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Connectionless (Datagram)</b><br/>- Tanpa setup, langsung SEND()/RECV()<br/>- Kontrol error & aliran di lapis transport (IP)"]
    B2 --> B2_2["<b>Connection-Oriented (VC)</b><br/>- 3 fase: Setup, Transfer, Release<br/>- Negosiasi QoS & reservasi (ATM, Frame Relay)"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>CIDR & Longest Prefix Match</b><br/>- Agregasi prefix kurangi tabel backbone<br/>- Lookup memilih prefix terpanjang paling spesifik"]
    B3 --> B3_2["<b>Data Plane vs Control Plane</b><br/>- Forwarding di OS Kernel (hop-by-hop)<br/>- Algoritma routing di proses user-level"]
    B3 --> B3_3["<b>Prioritas Lookup Tabel</b><br/>- 1. Host address -> 2. Network address -> 3. Default<br/>- Host punya tabel tapi tidak mem-forward paket"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Autonomous System (AS)</b><br/>- Wilayah administrasi tunggal (mis. ASN IPB 17553)<br/>- Terdiri atas 1 atau lebih domain routing"]
    B4 --> B4_2["<b>Intra-Domain vs Inter-Domain</b><br/>- IGP (RIP, OSPF) beroperasi di dalam AS<br/>- EGP (BGP) hubungkan border router antar-AS"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Operasi Protokol Link-State</b><br/>- Ukur cost tetangga lalu flooding LSA ke semua node<br/>- Tiap node bangun LSDB identik & hitung lokal"]
    B5 --> B5_2["<b>Relaksasi Dijkstra</b><br/>- D(v) = min(D(v), D(w) + c(w,v)) secara iteratif<br/>- Pilih node belum tetap dengan D(w) minimum"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>Persamaan Bellman-Ford</b><br/>- D^X(Y,Z) = c(X,Z) + min_w D^Z(Y,w)<br/>- Terdistribusi, asinkron, self-terminating"]
    B6 --> B6_2["<b>Distance Table ke Routing Table</b><br/>- Pilih min per baris tujuan sebagai next-hop<br/>- Rentan routing loop sementara sebelum konvergen"]
```

> [!navigasi] Navigasi Subbab
> [[#6. Distance Vector Routing dan Persamaan Bellman-Ford|Sebelumnya: 6. Distance Vector Routing dan Persamaan Bellman-Ford]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[Sesi UTS_KDJK|Halaman Utama Mata Kuliah]]
