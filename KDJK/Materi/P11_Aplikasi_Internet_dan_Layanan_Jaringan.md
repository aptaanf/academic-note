---
title: "Layanan Jaringan dan Protokol Aplikasi Internet: Arsitektur Konfigurasi Dinamis (DHCP), Resolusi Nama Global (DNS), Translasi Alamat dan Sesi (NAT/PAT), Layanan Transfer Berkas (FTP/TFTP/SMB), Arsitektur Surel (SMTP/POP3/IMAP), serta Protokol Web Modern (HTTP, HTTP/2, dan HTTPS)"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "P11"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-11-17
---

# P11: Layanan Jaringan dan Protokol Aplikasi Internet

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P10_Subnetting_CIDR_dan_IPv6|P10: Pengalamatan Subnet, CIDR, dan VLSM]] | 🏠 **Index Matkul:** [[KDJK|Halaman Utama Mata Kuliah]] | ▶️ **Selanjutnya:** [[P12_Keamanan_Jaringan_dan_Kriptografi|P12: Keamanan Jaringan dan Kriptografi]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ke-11 ini membedah arsitektur operasional **Layanan Jaringan (*Network Services*)** dan protokol lapisan aplikasi (*Application Layer*) yang mentransformasikan infrastruktur perutean paket IP mentah menjadi platform layanan digital end-to-end yang fungsional. Eksplorasi materi diawali dengan mekanisme bootstrap konfigurasi host otomatis melalui **Dynamic Host Configuration Protocol (DHCPv4/DHCPv6)** beserta siklus sewa (*lease lifecycle*) dan pertukaran pesan DORA. Pembahasan berlanjut ke sistem penamaan hierarkis global **Domain Name System (DNS)**, membedah resolusi rekursif versus iteratif, struktur Resource Record (RR), mekanisme cache dan Time-to-Live (TTL), hingga Dynamic DNS (DDNS) dan protokol identifikasi WHOIS/RDAP. Untuk menjembatani keterbatasan ruang alamat IPv4, modul ini mengupas tuntas arsitektur **Network Address Translation (NAT)** dan **Port Address Translation (PAT / NAT Overload)** dengan membedah taksonomi empat kuadran alamat Cisco (*Inside/Outside Local/Global*), modifikasi header paket, rekalkulasi checksum, serta batas konkurensi port efemeral. Pada domain transfer berkas dan kolaborasi, dipelajari perbedaan arsitektur dual-channel **FTP (File Transfer Protocol)** mode aktif/pasif, protokol nir-koneksi **TFTP (Trivial File Transfer Protocol)** berbasis lockstep ARQ di atas UDP, serta mekanisme berbagi sumber daya terotentikasi **Server Message Block (SMB)**. Selanjutnya, modul ini menganalisis ekosistem **Surat Elektronik (Surel/Email)** berbasis paradigma simpan-dan-teruskan (*store-and-forward*), membedakan peran relay **SMTP** dari protokol penarikan kotak surat **POP3** dan sinkronisasi multi-klien tersentralisasi **IMAP**. Puncak materi membahas evolusi web dari **HTTP/1.1** (struktur URL, metode RESTful, kode status numerik), lompatan performa biner dan *stream multiplexing* pada **HTTP/2**, hingga pengamanan saluran komunikasi end-to-end melalui **HTTPS (HTTP over TLS)** dengan negosiasi ALPN serta implikasi forensik jaringan pada analisis lalu lintas Wireshark.

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Kerangka Kerja Layanan Jaringan dan Arsitektur Klien-Server|1. Kerangka Layanan Jaringan & Model Klien-Server]]
>   - [[#1.1 Posisi Lapisan Aplikasi dalam Model OSI dan TCP/IP|1.1 Posisi Lapisan Aplikasi (Layer 7 OSI)]]
>   - [[#1.2 Paradigma Komunikasi Klien-Server vs Peer-to-Peer|1.2 Model Klien-Server vs Peer-to-Peer]]
>   - [[#1.3 Taksonomi Protokol Layanan, Port Terkenal, dan Protokol Transport|1.3 Taksonomi Protokol & Port Terkenal]]
>   - [[#1.4 Kaitan Fundamental Layanan Jaringan dengan P9 dan P10|1.4 Kaitan Fundamental dengan P9 & P10]]
> - [[#2. Dynamic Host Configuration Protocol (DHCP)|2. Dynamic Host Configuration Protocol (DHCP)]]
>   - [[#2.1 Filosofi Pengalamatan IP: Statis vs Dinamis dan Konsep IP Pool|2.1 Pengalamatan Statis vs Dinamis & IP Pool]]
>   - [[#2.2 Siklus Hidup Masa Sewa (Lease Lifecycle) dan Timer Pembaruan T1/T2|2.2 Siklus Sewa & Timer Pembaruan T1/T2]]
>   - [[#2.3 Dekonstruksi Operasi Empat-Langkah DORA (Discover, Offer, Request, Acknowledge)|2.3 Dekonstruksi Empat-Langkah DORA]]
>   - [[#2.4 Mekanisme DHCP Relay Agent dan Penerusan Broadcast Lintas Subnet|2.4 DHCP Relay Agent & giaddr]]
>   - [[#2.5 Anatomi Struktur Pesan dan Header DHCPv4 (BOOTP Compatible)|2.5 Anatomi Header Pesan DHCPv4]]
>   - [[#2.6 Model Matematis Kapasitas Pool Alamat IP dan Timer Sewa|2.6 Model Matematis Kapasitas Pool & Timer]]
> - [[#3. Domain Name System (DNS) dan Resolusi Nama Global|3. Domain Name System (DNS) & Resolusi Nama Global]]
>   - [[#3.1 Peran Fundamental DNS sebagai Basis Data Terdistribusi Global|3.1 Urgensi DNS & Basis Data Terdistribusi]]
>   - [[#3.2 Struktur Hierarki Pohon Domain Global dan FQDN|3.2 Hierarki Pohon Domain & FQDN]]
>   - [[#3.3 Mekanisme Resolusi Nama: Kueri Rekursif vs Iteratif dan Caching Resolver|3.3 Resolusi Rekursif vs Iteratif & Caching]]
>   - [[#3.4 Anatomi Format Pesan DNS dan Header 12-Byte|3.4 Anatomi Format Pesan DNS (12-Byte Header)]]
>   - [[#3.5 Taksonomi Resource Records (RR) Utama: A, AAAA, CNAME, MX, NS, PTR, SOA|3.5 Taksonomi Resource Records Utama]]
>   - [[#3.6 Dynamic DNS (DDNS) dan Koreksi Miskonsepsi Batas 512 Byte|3.6 Dynamic DNS (DDNS) & Koreksi Batas 512 Byte]]
>   - [[#3.7 Protokol WHOIS dan RDAP dalam Investigasi Intelijen Keamanan Siber|3.7 Protokol WHOIS & RDAP]]
>   - [[#3.8 Prosedur Praktikum Wireshark: Inspeksi Kueri dan Respon UDP Port 53|3.8 Praktikum Wireshark: Kueri DNS UDP]]
> - [[#4. Network Address Translation (NAT) dan Port Address Translation (PAT)|4. Network Address Translation (NAT) & PAT]]
>   - [[#4.1 Latar Belakang Kelangkaan Alamat IPv4 dan Ruang Alamat Privat RFC 1918|4.1 Kelangkaan IPv4 & Alamat Privat RFC 1918]]
>   - [[#4.2 Prinsip Operasi Border Router pada Stub Network dan Alokasi NAT Pool|4.2 Operasi Border Router & NAT Pool]]
>   - [[#4.3 Arsitektur Empat Kuadran Alamat NAT Standar Cisco|4.3 Empat Kuadran Alamat NAT Standar Cisco]]
>   - [[#4.4 Port Address Translation (PAT / NAT Overload) dan State Tracking|4.4 PAT / NAT Overload & Pemetaan Sesi]]
>   - [[#4.5 Model Matematis Kapasitas Sesi Konkuren PAT dan Batasan Arsitektural NAT|4.5 Model Matematis Sesi PAT & Batasan Arsitektural]]
> - [[#5. Layanan Transfer dan Berbagi Berkas: FTP, TFTP, dan SMB|5. Transfer & Berbagi Berkas: FTP, TFTP, SMB]]
>   - [[#5.1 File Transfer Protocol (FTP): Arsitektur Kanal Ganda Kontrol dan Data|5.1 FTP: Arsitektur Kanal Kontrol & Data]]
>   - [[#5.2 Mode FTP Aktif vs Mode FTP Pasif dan Implikasinya terhadap Firewall/NAT|5.2 Mode Aktif vs Pasif & Implikasi Firewall/NAT]]
>   - [[#5.3 Trivial File Transfer Protocol (TFTP): Protokol Ringan di Atas UDP|5.3 TFTP: Protokol Ringan di Atas UDP]]
>   - [[#5.4 Server Message Block (SMB): Berbagi Berkas, Printer, dan Layanan IPC|5.4 SMB: Berbagi Berkas, Printer, & IPC]]
>   - [[#5.5 Komparasi Matriks Fitur Protokol Berkas dan Analisis Sesi Wireshark|5.5 Komparasi Fitur & Praktikum Wireshark]]
> - [[#6. Arsitektur Layanan Surel: Model Store-and-Forward dan Protokol Inti|6. Arsitektur Layanan Surel: SMTP, POP3, IMAP]]
>   - [[#6.1 Paradigma Asinkronus Simpan-dan-Teruskan (Store-and-Forward)|6.1 Paradigma Simpan-dan-Teruskan]]
>   - [[#6.2 Simple Mail Transfer Protocol (SMTP): Mekanisme Pengiriman dan Relaying|6.2 SMTP: Pengiriman & Relaying Pesan]]
>   - [[#6.3 Post Office Protocol Version 3 (POP3): Paradigma Download-and-Delete|6.3 POP3: Paradigma Download-and-Delete]]
>   - [[#6.4 Internet Message Access Protocol (IMAP): Sinkronisasi Kotak Surat Terpusat|6.4 IMAP: Sinkronisasi Kotak Surat Terpusat]]
>   - [[#6.5 Komparasi Menyeluruh dan Alur Transaksi Email End-to-End|6.5 Komparasi Menyeluruh Protokol Email]]
> - [[#7. Layanan Web: Anatomi URL, Protokol HTTP, HTTP/2, dan Keamanan HTTPS|7. Layanan Web: HTTP, HTTP/2, dan HTTPS]]
>   - [[#7.1 Konsep Hypertext Transfer Protocol (HTTP) vs Hypertext Markup Language (HTML)|7.1 Konsep Protokol HTTP vs Bahasa HTML]]
>   - [[#7.2 Anatomi Komprehensif Uniform Resource Locator (URL)|7.2 Anatomi Komprehensif URL]]
>   - [[#7.3 Siklus Permintaan-Respon, Struktur Header, dan Metode Operasi HTTP|7.3 Siklus Request-Response & 6 Metode Utama]]
>   - [[#7.4 Taksonomi Kode Status HTTP (1xx, 2xx, 3xx, 4xx, 5xx)|7.4 Taksonomi Kode Status HTTP]]
>   - [[#7.5 Evolusi HTTP/2: Binary Framing Layer, Stream Multiplexing, dan HPACK|7.5 Evolusi HTTP/2 & Stream Multiplexing]]
>   - [[#7.6 Mengamankan Web: Arsitektur HTTPS, Enkripsi TLS, dan Negosiasi ALPN|7.6 HTTPS, Enkripsi TLS, & Negosiasi ALPN]]
>   - [[#7.7 Praktikum Wireshark: Inspeksi Komparatif Plaintext HTTP vs Terenkripsi HTTPS|7.7 Praktikum Wireshark: HTTP vs HTTPS]]
> - [[#8. Integrasi Layanan Jaringan, Skenario End-to-End, dan Metodologi Troubleshooting|8. Integrasi Layanan & Troubleshooting]]
>   - [[#8.1 Skenario Komprehensif: Dari Bootstrap Host hingga Rendering Web|8.1 Skenario Bootstrap Host hingga Web Render]]
>   - [[#8.2 Matriks Diagnostik dan Metodologi Pelacakan Gangguan Sistematis|8.2 Matriks Diagnostik Gangguan Jaringan]]
>   - [[#8.3 Pemetaan Komprehensif Slide Modul dan Standar RFC Terkait|8.3 Pemetaan Slide & Standar RFC]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|📝 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Kerangka Kerja Layanan Jaringan dan Arsitektur Klien-Server

### 1.1 Posisi Lapisan Aplikasi dalam Model OSI dan TCP/IP

Dalam hierarki arsitektur protokol jaringan, lapisan fisik (*Physical*), tautan data (*Data Link*), internet (*Network*), dan transpor (*Transport*) bekerja sama untuk menyediakan pipa komunikasi data logis yang andal antartitik akhir (*end-to-end*). Namun demikian, pipa transmisi biner ini tidak memiliki nilai guna praktis bagi pengguna manusia tanpa keberadaan **Layanan Jaringan (*Network Services*)** yang beroperasi pada **Lapisan Aplikasi (*Application Layer*)**.

Pada model referensi **OSI 7-Lapisan**, fungsi aplikasi dipecah menjadi tiga lapisan teratas:
1. **Lapisan 7 (Application):** Berinteraksi langsung dengan aplikasi perangkat lunak pengguna, mendefinisikan antarmuka komunikasi, pertukaran pesan, dan semantik perintah.
2. **Lapisan 6 (Presentation):** Menangani enkripsi, kompresi, dan format representasi data (seperti ASCII, EBCDIC, JPEG, atau biner).
3. **Lapisan 5 (Session):** Membangun, mengelola, menyinkronkan, dan mengakhiri sesi dialog antaraplikasi.

Sebaliknya, arsitektur **TCP/IP 4-Lapisan** menggabungkan ketiga fungsi teratas tersebut menjadi satu lapisan tunggal terpadu: **Application Layer**. Seluruh protokol yang dibahas dalam modul ini—mulai dari konfigurasi pengalamatan (DHCP), resolusi alamat (DNS), transfer berkas (FTP/TFTP/SMB), surel (SMTP/POP3/IMAP), hingga peramban web (HTTP/HTTPS)—berada di lapisan aplikasi ini, memanfaatkan layanan lapisan transpor di bawahnya (TCP atau UDP).

### 1.2 Paradigma Komunikasi Klien-Server vs Peer-to-Peer

Sebagian besar layanan jaringan fundamental beroperasi menggunakan paradigma **Klien-Server (*Client-Server Model*)**:
- **Server:** Sebuah sistem komputasi (host) yang menjalankan proses *daemon/service* yang mendengarkan (*listening*) permintaan pada nomor port jaringan tertentu secara pasif dan terus-menerus. Server memiliki alamat IP yang statis atau terdaftar pada DNS, memiliki redundansi tinggi, dan menyediakan sumber daya bagi banyak entitas.
- **Klien (*Client*):** Host pengguna akhir yang menginisiasi kontak secara aktif ke server untuk meminta layanan (*request*). Klien biasanya menggunakan alamat IP dinamis dan nomor port efemeral (*ephemeral/dynamic port*) yang dialokasikan otomatis oleh sistem operasi saat sesi dimulai.

Perbedaan kunci antara model Klien-Server terpusat dan model *Peer-to-Peer (P2P)* terletak pada asimetri peran: pada Klien-Server, peran host terdefinisi secara kaku dan terpusat, memudahkan kontrol akses dan pemantauan keamanan, namun menciptakan potensi *single point of failure* jika server tidak dirancang dengan arsitektur terdistribusi atau berkluster.

### 1.3 Taksonomi Protokol Layanan, Port Terkenal, dan Protokol Transport

Setiap layanan jaringan diidentifikasi secara unik pada lapisan transpor melalui kombinasi alamat IP dan **Nomor Port (*Port Number*)**. IANA (*Internet Assigned Numbers Authority*) membagi ruang port $16$-bit ($0$ hingga $65.535$) menjadi tiga kategori utama:
1. **Well-Known Ports ($0 - 1.023$):** Dicadangkan untuk layanan sistem operasi dan protokol standar internet.
2. **Registered Ports ($1.024 - 49.151$):** Didaftarkan oleh vendor perangkat lunak untuk aplikasi tertentu.
3. **Dynamic / Private / Ephemeral Ports ($49.152 - 65.535$):** Digunakan oleh sistem operasi klien untuk port sumber sesi keluar.

Berikut adalah taksonomi lengkap protokol layanan jaringan yang dibahas dalam modul ini:

| Nama Layanan / Protokol | Lapisan Transport | Nomor Port Standar | Pola Komunikasi | Karakteristik Utama & Pembeda Kritis |
| :--- | :---: | :---: | :---: | :--- |
| **DHCPv4** (Server / Client) | UDP | Server: 67, Klien: 68 | Broadcast / Unicast | Menyediakan konfigurasi IP otomatis; bukan layanan resolusi nama. |
| **DNS** (Domain Name System) | UDP & TCP | 53 | Request-Response | UDP untuk kueri standar ($\le 512$ byte); TCP untuk Zone Transfer dan respons besar. |
| **NAT / PAT** | Network/Transport | N/A (Inspeksi Port) | In-line Translation | Bukan protokol aplikasi murni; translasi alamat/port pada batas router stub. |
| **FTP** (File Transfer Protocol) | TCP | 21 (Kontrol), 20/Efemeral (Data) | Dual-Channel | Memisahkan jalur perintah kontrol dan jalur pengiriman muatan data. |
| **TFTP** (Trivial File Transfer) | UDP | 69 (Inisiasi) | Lockstep Stop-and-Wait | Sangat ringan, tanpa otentikasi/enkripsi; transfer blok 512 byte di atas UDP. |
| **SMB** (Server Message Block) | TCP | 445 (Langsung), 139 (NetBIOS) | Request-Response Sesi | Berbagi berkas, printer, dan RPC/Named Pipes pada sistem operasi modern. |
| **SMTP** (Simple Mail Transfer) | TCP | 25 (Relay), 587 (Submission) | Store-and-Forward Push | Protokol pendorong email antar-server; tidak digunakan untuk membaca kotak surat. |
| **POP3** (Post Office Protocol v3)| TCP | 110 (Plain), 995 (POP3S) | Pull (Download-Delete) | Mengunduh surat ke penyimpanan lokal klien; minim sinkronisasi multi-perangkat. |
| **IMAP** (Internet Message Access) | TCP | 143 (Plain), 993 (IMAPS) | Sync (Server-Centric) | Manajemen surat terpusat di server; sinkronisasi hierarki folder real-time. |
| **HTTP** (Hypertext Transfer) | TCP | 80 | Request-Response Teks | Protokol stateless untuk transfer dokumen web; teks polos tanpa enkripsi. |
| **HTTPS** (HTTP over TLS) | TCP | 443 | Secure Request-Response | Lapisan enkripsi TLS/SSL di bawah HTTP; menjamin kerahasiaan dan integritas. |

### 1.4 Kaitan Fundamental Layanan Jaringan dengan P9 dan P10

Pemahaman materi P11 merupakan kulminasi dari prinsip internetworking yang telah dibangun pada pertemuan sebelumnya:
- **Korelasi dengan P9 (TCP/IP Architecture & Encapsulation):** Setiap pesan layanan jaringan (seperti format pesan DHCP atau kueri DNS) mengalami proses enkapsulasi bertahap: Payload Aplikasi $\to$ Segmen TCP / Datagram UDP $\to$ Paket IP $\to$ Bingkai (*Frame*) Data Link. Kegagalan komunikasi aplikasi sering kali berakar pada ketidaksesuaian ukuran payload terhadap MTU (*Maximum Transmission Unit*) yang memicu fragmentasi IP.
- **Korelasi dengan P10 (Subnetting, CIDR, dan Default Gateway):** Layanan aplikasi tidak dapat berfungsi sebelum parameter lapisan jaringan terkonfigurasi secara valid. DHCP bertugas mendistribusikan parameter matematis subnetting hasil kalkulasi P10 (seperti *Subnet Mask* $/24$, *Network Address*, dan IP *Default Gateway*). Jika klien salah menerima *Subnet Mask* dari DHCP, operasi bitwise AND lokal akan menghasilkan identifikasi subnet yang salah, menyebabkan kegagalan pencarian gateway router dan pemutusan akses ke server DNS maupun internet global.

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#2. Dynamic Host Configuration Protocol (DHCP)|Selanjutnya: 2. Dynamic Host Configuration Protocol (DHCP)]]

---

## 2. Dynamic Host Configuration Protocol (DHCP)

### 2.1 Filosofi Pengalamatan IP: Statis vs Dinamis dan Konsep IP Pool

Agar dapat berpartisipasi dalam jaringan berbasis protokol TCP/IP, setiap host komputer wajib memiliki sekurang-kurangnya empat parameter konfigurasi logis:
1. **Alamat IPv4 Unik (*Unicast IP Address*)**
2. **Subnet Mask (atau Panjang Prefiks $/n$)**
3. **Default Gateway (Alamat IP antarmuka router lokal)**
4. **Domain Name System (DNS) Server IP Address**

Terdapat dua metodologi fundamental dalam penetapan parameter tersebut:
- **Pengalamatan Statis (*Static Addressing*):** Administrator jaringan mengonfigurasi keempat parameter tersebut secara manual pada kartu jaringan (*Network Interface Card / NIC*) host. Metodologi ini wajib diterapkan pada perangkat infrastruktur kritis yang alamatnya harus selalu permanen dan terprediksi, seperti Server Basis Data, Server Web, Antarmuka Router, dan Manajemen Switch. Kelemahan fatalnya adalah rentan terhadap kesalahan manusia (*human error*), risiko duplikasi alamat IP (*IP conflict*), dan beban operasional ekstrem pada jaringan berskala besar.
- **Pengalamatan Dinamis (*Dynamic Addressing*):** Host meminta konfigurasi jaringan secara otomatis saat pertama kali tersambung ke media transmisi melalui protokol **DHCP (Dynamic Host Configuration Protocol / RFC 2131)**.

Server DHCP mengelola sekumpulan alamat IP yang dialokasikan untuk subnet tertentu yang disebut **IP Address Pool (Rentang Alamat)**. Ketika host baru tersambung, server DHCP meminjamkan satu alamat IP dari pool tersebut untuk periode waktu tertentu yang disebut **Masa Sewa (*Lease Time*)**. Pada jaringan rumahan (*Home Network*), fungsi server DHCP umumnya diintegrasikan langsung ke dalam perangkat *Integrated Router* / Access Point nirkabel. Pada jaringan skala menengah hingga korporat besar (*Enterprise Network*), layanan DHCP dijalankan oleh server berbasis sistem operasi khusus (seperti Windows Server DHCP Service atau ISC DHCP/Kea pada Linux) yang terpasang pada subnet manajemen tersentralisasi.

### 2.2 Siklus Hidup Masa Sewa (Lease Lifecycle) dan Timer Pembaruan T1/T2

Konsep fundamental DHCP adalah bahwa alamat IP **tidak diberikan secara permanen**, melainkan **disewa (*leased*)**. Hal ini mencegah pemborosan alamat IP ketika host meninggalkan jaringan tanpa melepaskan konfigurasi (*stale leases*).

Siklus hidup sewa DHCP diatur oleh tiga batasan waktu matematis:
1. **Timer Pembaruan Sewa ($T_1$ - Renewal Timer):** Ditetapkan secara default sebesar $50\%$ dari total durasi sewa ($0.50 \times T_{\text{lease}}$). Ketika waktu $T_1$ tercapai, klien mengirimkan pesan `DHCPREQUEST` secara **unicast** langsung ke server DHCP asal yang menerbitkan sewa untuk memperpanjang durasi penggunaan alamat.
2. **Timer Pengikatan Ulang ($T_2$ - Rebind Timer):** Ditetapkan secara default sebesar $87.5\%$ dari total durasi sewa ($0.875 \times T_{\text{lease}}$). Jika server DHCP asal gagal merespon hingga waktu $T_2$ (misalnya server mati atau link terputus), klien beralih ke mode darurat dengan memancarkan pesan `DHCPREQUEST` secara **broadcast** ke seluruh jaringan lokal, meminta server DHCP mana pun yang aktif untuk memperbarui sewanya.
3. **Timer Kedaluwarsa Sewa ($T_{\text{expire}}$ - Lease Expiry):** Jika hingga $100\%$ masa sewa tercapai tidak ada server DHCP yang memberikan konfirmasi `DHCPACK`, klien wajib segera menghentikan penggunaan alamat IP tersebut, menghapus parameter perutean, dan memulai kembali proses penemuan dari awal (`DHCPDISCOVER`).

### 2.3 Dekonstruksi Operasi Empat-Langkah DORA (Discover, Offer, Request, Acknowledge)

Proses perolehan konfigurasi IP dinamis awal melibatkan pertukaran empat pesan pesan standar yang disingkat **DORA**:

![[kdjk-p11-dhcp-dora-01.png]]

**Analisis Teknis Diagram — Transaksi DHCP DORA (Slide 6):**
- **Komponen & Antarmuka:** Diagram memperlihatkan interaksi sekuensial vertikal antara satu unit *DHCP Client* di sisi kiri dan satu unit *DHCP Server* di sisi kanan melintasi media broadcast jaringan lokal. Sumbu vertikal merepresentasikan kronologi waktu pertukaran paket dari atas ke bawah.
- **Alur Transmisi Sinyal & Paket:**
  1. `DHCPDISCOVER` (Oranye, Klien $\to$ Server): Klien memancarkan broadcast mencari server.
  2. `DHCPOFFER` (Hijau, Server $\to$ Klien): Server merespon dengan penawaran alamat IP cadangan beserta parameter sewa.
  3. `DHCPREQUEST` (Oranye, Klien $\to$ Server): Klien mengonfirmasi secara publik penerimaan tawaran tersebut dan menolak tawaran dari server lain.
  4. `DHCPACK` (Hijau, Server $\to$ Klien): Server mengesahkan transaksi, mengikat alamat IP di basis data sewa, dan mengaktifkan parameter pada klien.
- **Kesimpulan Teknis:** Transaksi DORA memisahkan tahap *penjajakan konfigurasi* (Discover-Offer) dari tahap *komitmen alokasi legal* (Request-Ack). Selama status masih berada pada tahap `DHCPOFFER`, klien **dilarang keras** menggunakan alamat IP tersebut untuk transmisi data.

Rincian mekanis keempat tahapan tersebut meliputi:
1. **DHCPDISCOVER:** Karena klien belum memiliki alamat IP, kartu jaringan memancarkan datagram UDP dengan alamat IP Sumber: `0.0.0.0`, IP Tujuan: `255.255.255.255` (*Limited Broadcast*), Port Sumber UDP: `68`, Port Tujuan UDP: `67`, serta MAC Address Sumber: MAC NIC Klien dan MAC Tujuan: `FF:FF:FF:FF:FF:FF`.
2. **DHCPOFFER:** Server DHCP yang menerima broadcast memeriksa tabel pool. Jika tersedia alamat IP valid, server mencadangkannya sementara dan mengirimkan pesan penawaran yang memuat alamat IP yang ditawarkan (*Your IP Address / yiaddr*), Subnet Mask, Default Gateway, Durasi Lease, dan *Server Identifier IP*.
3. **DHCPREQUEST:** Jika terdapat lebih dari satu server DHCP yang memberikan penawaran `DHCPOFFER`, klien umumnya memilih penawaran yang tiba pertama kali. Klien kemudian memancarkan `DHCPREQUEST` secara **broadcast**. Pesan ini memuat informasi *Server Identifier* dari server terpilih. Broadcast ini berfungsi ganda: memberi tahu server terpilih bahwa tawarannya diterima, sekaligus memberi tahu server DHCP lain bahwa penawarannya ditolak sehingga alamat IP cadangannya dapat segera dikembalikan ke pool.
4. **DHCPACK (Acknowledge):** Server terpilih menerima konfirmasi, mencatat alamat MAC klien dan masa sewa ke dalam tabel pengikatan (*binding table*), lalu mengirimkan pesan `DHCPACK`. Setelah menerima `DHCPACK`, klien memverifikasi alamat tersebut menggunakan *Gratuitous ARP* untuk mendeteksi apakah ada host lain yang menggunakan IP tersebut secara ilegal. Jika tidak ada konflik, parameter IP resmi diaktifkan.
5. **DHCPNAK (Negative Acknowledgment):** Jika penawaran alamat IP sudah tidak lagi valid (misalnya klien berpindah ke subnet baru namun meminta alamat lama, atau masa sewa telah diambil host lain akibat keterlambatan respon), server merespon dengan `DHCPNAK`. Klien yang menerima `DHCPNAK` wajib membatalkan konfigurasi dan mengulang siklus DORA dari langkah `DHCPDISCOVER`.
6. **DHCPRELEASE:** Ketika host dimatikan secara tertib (*graceful shutdown*), klien dapat mengirimkan pesan unicast `DHCPRELEASE` ke server untuk membatalkan sewa lebih awal sehingga alamat IP dapat segera dimanfaatkan oleh perangkat lain.

```mermaid
flowchart TD
    Start["Host Tersambung ke Jaringan"] --> DORA1["1. DHCPDISCOVER<br/>(Src: 0.0.0.0:68 -> Dst: 255.255.255.255:67)<br/>Broadcast L2/L3 Mencari Server"]
    DORA1 --> DORA2["2. DHCPOFFER<br/>(Server Menawarkan Calon IP & Parameter)<br/>Alamat Dicadangkan Sementara"]
    DORA2 --> DORA3["3. DHCPREQUEST<br/>(Klien Memilih Server & Mengirim Broadcast)<br/>Notifikasi Penerimaan & Penolakan Server Lain"]
    DORA3 --> Check{"Apakah Penawaran Masih Valid?"}
    Check -- "Ya (IP Tersedia)" --> DORA4["4. DHCPACK<br/>(Server Mengesahkan Sewa)<br/>Konfigurasi IP Aktif pada Klien"]
    Check -- "Tidak (Kedaluwarsa/Konflik)" --> NAK["DHCPNAK<br/>(Server Menolak Permintaan)"]
    NAK --> DORA1
    DORA4 --> TimerT1["Timer T1 Tercapai (50% Lease)"]
    TimerT1 --> RenewReq["Unicast DHCPREQUEST ke Server Asal"]
    RenewReq -- "ACK Diterima" --> DORA4
    RenewReq -- "Tidak Ada Respon (Server Down)" --> TimerT2["Timer T2 Tercapai (87.5% Lease)"]
    TimerT2 --> RebindReq["Broadcast DHCPREQUEST ke Seluruh Server"]
    RebindReq -- "ACK Diterima" --> DORA4
    RebindReq -- "Timeout (100% Lease)" --> Release["IP Expired / Lepas Konfigurasi"]
    Release --> DORA1
```

### 2.4 Mekanisme DHCP Relay Agent dan Penerusan Broadcast Lintas Subnet

Secara default, router memblokir seluruh paket *broadcast* IPv4 (`255.255.255.255`) demi mencegah terjadinya badai siaran (*broadcast storm*). Konsekuensinya, jika server DHCP berada pada subnet terpusat yang berbeda dengan subnet klien, paket `DHCPDISCOVER` yang dipancarkan klien tidak akan pernah mencapai server.

Untuk mengatasi batasan arsitektural ini tanpa harus menempatkan satu server DHCP fisik di setiap subnet, router dikonfigurasi dengan fitur **DHCP Relay Agent** (pada perangkat Cisco menggunakan perintah antarmuka `ip helper-address <IP_DHCP_Server>`):
1. Antarmuka router lokal menerima broadcast `DHCPDISCOVER` pada port UDP 67.
2. Router bertindak sebagai perantara (*proxy/relay*), mengubah paket broadcast tersebut menjadi paket **unicast**.
3. Router mengisi field **Gateway IP Address (`giaddr`)** dalam header DHCP dengan alamat IP antarmuka masuk router itu sendiri.
4. Server DHCP yang menerima paket memeriksa field `giaddr`. Berdasarkan alamat IP antarmuka router tersebut, server dapat mengetahui secara presisi dari subnet mana klien berasal, lalu mengalokasikan alamat IP yang tepat dari pool subnet bersangkutan.

### 2.5 Anatomi Struktur Pesan dan Header DHCPv4 (BOOTP Compatible)

Format pesan DHCPv4 diturunkan langsung dari spesifikasi **BOOTP (Bootstrap Protocol / RFC 951 & RFC 2131)**, sehingga keduanya mempertahankan kompatibilitas biner. Seluruh transaksi dienkapsulasi di dalam protokol transport **UDP** dengan ukuran header dasar tetap sebesar $236$ byte, diikuti oleh area opsi variabel.

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|   OP (1B)     |  HTYPE (1B)   |   HLEN (1B)   |   HOPS (1B)   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Transaction ID (4B)                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         SECS (2B)             |           FLAGS (2B)          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          ciaddr (4B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          yiaddr (4B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          siaddr (4B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          giaddr (4B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                                                               |
|                          chaddr (16B)                         |
|                                                               |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          sname (64B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                          file (128B)                          |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                     DHCP Options (Variabel)                   |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

Rincian definisi dan peran teknis setiap field pesan DHCPv4:
- **Operation Code (`OP` - 1 Byte):** Menyatakan tipe pesan; bernilai `1` untuk `BOOTREQUEST` (dikirim oleh klien) dan `2` untuk `BOOTREPLY` (dikirim oleh server).
- **Hardware Type (`HTYPE` - 1 Byte):** Menyatakan jenis antarmuka perangkat keras jaringan (misalnya nilai `1` untuk Ethernet $10/100/1000$ Mbps).
- **Hardware Address Length (`HLEN` - 1 Byte):** Panjang alamat fisik MAC dalam byte (bernilai `6` untuk MAC address Ethernet).
- **Hops (`HOPS` - 1 Byte):** Digunakan oleh DHCP Relay Agent untuk menghitung berapa kali paket telah melompati router perantara (mencegah loop penerusan; jika melebihi ambang batas, misal 16, paket dibuang).
- **Transaction Identifier (`XID` - 4 Byte):** Bilangan acak 32-bit yang dibangkitkan oleh klien untuk mengorelasikan permintaan dengan respon server yang sesuai secara unik.
- **Seconds (`SECS` - 2 Byte):** Jumlah detik yang telah berlalu sejak klien pertama kali memulai proses perolehan atau pembaruan konfigurasi.
- **Flags (`FLAGS` - 2 Byte):** Bit kontrol; bit paling signifikan adalah **Broadcast Flag**. Jika bernilai `1`, server wajib membalas pesan melalui broadcast lapisan data link (karena stack IP klien belum mampu menerima frame unicast).
- **Client IP Address (`ciaddr` - 4 Byte):** Alamat IP klien saat ini; hanya diisi saat klien berada dalam status BOUND, RENEW, atau REBIND (bernilai `0.0.0.0` pada status INIT saat DORA awal).
- **Your IP Address (`yiaddr` - 4 Byte):** Alamat IP yang ditawarkan dan ditetapkan oleh server kepada klien.
- **Server IP Address (`siaddr` - 4 Byte):** Alamat IP server bootstrap berikutnya yang digunakan pada proses *network booting* (PXE).
- **Gateway IP Address (`giaddr` - 4 Byte):** Alamat IP antarmuka router yang menjalankan fungsi DHCP Relay Agent. Field ini **bukan** default gateway klien, melainkan identitas subnet asal paket.
- **Client Hardware Address (`chaddr` - 16 Byte):** Alamat fisik MAC klien (hanya 6 byte pertama yang digunakan untuk Ethernet, sisanya diberi padding biner nol).
- **Server Name (`sname` - 64 Byte):** Nama host server DHCP opsional berformat string ASCII null-terminated.
- **Boot File Name (`file` - 128 Byte):** Nama berkas citra boot (*boot image file*) pada server TFTP untuk keperluan diskless client booting.
- **DHCP Options (Panjang Variabel):** Bagian yang menampung parameter konfigurasi tambahan. Dimulai dengan nilai *Magic Cookie* 4-byte (`0x63825363`), diikuti oleh tuple *Type-Length-Value (TLV)*:
  - *Option 53:* DHCP Message Type (`1=Discover, 2=Offer, 3=Request, 4=Decline, 5=Ack, 6=Nak, 7=Release`).
  - *Option 1:* Subnet Mask (misal `255.255.255.0`).
  - *Option 3:* Router / Default Gateway IP.
  - *Option 6:* DNS Domain Name Server IPs.
  - *Option 51:* IP Address Lease Time (durasi waktu sewa dalam detik).
  - *Option 54:* Server Identifier (Alamat IP Server DHCP penyedia sewa).
  - *Option 255:* End Option (penanda akhir blok opsi).

### 2.6 Model Matematis Kapasitas Pool Alamat IP dan Timer Sewa

Ketersediaan alamat IP pada pool DHCP dapat dimodelkan secara matematis untuk menjamin keandalan sistem administrasi jaringan:

$$A = P - (L + R + D)$$

*Keterangan Variabel:*
- $A$ : Jumlah alamat IP yang tersedia (*Available IP Pool*) untuk dialokasikan ke klien baru.
- $P$ : Total alamat IP terkonfigurasi dalam rentang pool subnet bersangkutan.
- $L$ : Jumlah sewa aktif (*Active Leases*) yang sedang terikat ke alamat MAC klien.
- $R$ : Jumlah reservasi alamat statis (*Static DHCP Reservations*) berbasis MAC address.
- $D$ : Jumlah alamat yang ditandai konflik (*Declined / Conflicted Addresses*) akibat respon deteksi ARP.

Model kalkulasi waktu kedaluwarsa sewa (*Lease Expiry Timing*):

$$T_{\text{expire}} = T_{\text{ack}} + T_{\text{lease}}$$
$$T_1 = T_{\text{ack}} + (0.50 \times T_{\text{lease}})$$
$$T_2 = T_{\text{ack}} + (0.875 \times T_{\text{lease}})$$

*Keterangan Variabel:*
- $T_{\text{expire}}$ : Titik waktu absolut di mana hak guna alamat IP host berakhir.
- $T_{\text{ack}}$ : Titik waktu diterimanya paket `DHCPACK` oleh klien.
- $T_{\text{lease}}$ : Durasi sewa yang ditetapkan server (dalam satuan detik).
- $T_1$ : Titik waktu inisiasi perpanjangan sewa secara unicast ke server asal.
- $T_2$ : Titik waktu darurat inisiasi pengikatan ulang secara broadcast ke seluruh server jaringan.

> [!navigasi] Navigasi Subbab
> ◀️ [[#1. Kerangka Kerja Layanan Jaringan dan Arsitektur Klien-Server|Sebelumnya: 1. Kerangka Layanan Jaringan]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#3. Domain Name System (DNS) dan Resolusi Nama Global|Selanjutnya: 3. Domain Name System (DNS)]]

---

## 3. Domain Name System (DNS) dan Resolusi Nama Global

### 3.1 Peran Fundamental DNS sebagai Basis Data Terdistribusi Global

Meskipun perangkat perutean (*router* dan *switch*) memproses pengalamatan biner berbasis IP address (seperti `198.133.219.25` atau `2001:db8::1`) dengan kecepatan kabel (*wire-speed*), pengguna manusia memiliki keterbatasan kognitif dalam menghafal deretan angka biner atau heksadesimal tersebut. Manusia mengandalkan nama alfanumerik yang memiliki makna semantik (seperti `www.cisco.com` atau `mail.google.com`).

**Domain Name System (DNS / RFC 1034 & RFC 1035)** adalah sistem basis data terdistribusi dan hierarkis berskala global yang memetakan nama domain ramah manusia (*human-readable domain names*) ke alamat numerik lapisan jaringan (*machine-readable IP addresses*), serta menyediakan layanan pemetaan balik (*reverse lookup* dari IP ke nama domain) dan informasi penanganan surat (*Mail Exchanger / MX*).

Karakteristik arsitektural utama DNS:
- **Terdistribusi (*Distributed Database*):** Tidak ada satu server tunggal pun di dunia yang menyimpan seluruh pemetaan domain internet. Beban kueri dibagi secara hierarkis ke jutaan server nama di seluruh planet.
- **Skalabilitas Ekstrem:** Mekanisme *caching* berlapis pada klien, penyedia jasa internet (ISP), dan resolver publik mereduksi hingga $>90\%$ kueri berulang agar tidak membebani server akar (*root servers*).
- **Ketahanan Tinggi (*Resilience*):** Struktur terdistribusi menjamin kegagalan satu server nama pada level bawah tidak melumpuhkan fungsionalitas resolusi internet global.

### 3.2 Struktur Hierarki Pohon Domain Global dan FQDN

Struktur penamaan DNS diorganisasikan menyerupai pohon terbalik (*inverted tree*) dengan **Root Zone** berada pada puncak hierarki tertinggi:

![[kdjk-p11-dns-hierarchy-02.png]]

**Analisis Teknis Diagram — Hierarki Domain DNS (Slide 10):**
- **Komponen & Arsitektur Pohon:** Diagram mengilustrasikan struktur pendelegasian otoritas bertingkat dari atas ke bawah:
  1. *Root Level Domain*: Puncak pohon yang direpresentasikan oleh karakter titik (`.`).
  2. *Top-Level Domain (TLD)*: Terbagi menjadi dua kategori utama, yaitu *Generic TLD* (`.com`, `.edu`, `.net`, `.org`) dan *Country-Code TLD* (`.au`, `.co`, `.id`, `.uk`).
  3. *Second-Level Domain*: Domain entitas organisasi atau korporasi yang didaftarkan pada registrar resmi (contoh: `cisco.com`).
  4. *Subdomain & Host Level*: Cabang departemen internal atau host spesifik (contoh: `www.cisco.com`, `ftp.cisco.com`, `mail.cisco.com`).
- **Alur Pendelegasian Otoritas:** Setiap server pada tingkat atas menyimpan penunjuk pendelegasian (*delegation pointer / NS record*) yang mengarahkan kueri ke server yang berwenang di tingkat bawahnya.
- **Kesimpulan Teknis:** Penamaan DNS dibaca dari kanan ke kiri (dari level tertinggi menuju level terendah). Kedalaman cabang hierarki merepresentasikan pembagian administratif, bukan jarak fisik router di lapangan.

Istilah kunci dalam sistem penamaan domain:
- **Fully Qualified Domain Name (FQDN):** Nama domain absolut yang secara tuntas mendefinisikan lokasi host dalam hierarki pohon DNS. FQDN diakhiri dengan titik penutup yang merepresentasikan root zone (contoh: `www.cisco.com.`).
- **Zone (Zona):** Segmen ruang nama DNS yang otoritas pengelolaannya didelegasikan secara administratif kepada satu entitas organisasi tertentu. Satu zona dikelola oleh sekurang-kurangnya satu **Primary (Master) DNS Server** dan beberapa **Secondary (Slave) DNS Server** demi redundansi.

### 3.3 Mekanisme Resolusi Nama: Kueri Rekursif vs Iteratif dan Caching Resolver

Ketika sebuah aplikasi pengguna (seperti peramban web) hendak mengakses sebuah FQDN, proses penerjemahan nama menjadi alamat IP melalui serangkaian tahapan:

![[kdjk-p11-dns-resolution-03.png]]

**Analisis Teknis Diagram — Proses Resolusi Kueri DNS Terdistribusi (Slide 11):**
- **Komponen & Partisipan:** Diagram memperlihatkan interaksi antara empat entitas resolusi:
  1. *Client DNS Resolver (Stub Resolver)* pada komputer pengguna.
  2. *DNS Recursive Resolver (Local DNS Server / ISP Resolver)*.
  3. *Root DNS Servers* dan *Top-Level Domain Servers* (`.com`, `.org`, `.br`, `.uk`).
  4. *Secondary-Level Domain / Authoritative Servers* (penyimpan record asli zona).
- **Alur Transmisi Kueri:**
  - Panah Hijau (Klien $\leftrightarrow$ Recursive Resolver): Menggambarkan kueri rekursif (*Recursive Query*), di mana klien menuntut jawaban tuntas (alamat IP atau pesan kegagalan pasti).
  - Panah Oranye (Recursive Resolver $\leftrightarrow$ Server Otoritatif Bertingkat): Menggambarkan kueri iteratif (*Iterative Query*), di mana resolver menjelajahi hierarki pendelegasian dari Root $\to$ TLD $\to$ Authoritative Server.
- **Kesimpulan Teknis:** Resolver lokal bertindak sebagai agen perantara cerdas yang menanggung seluruh beban kueri iteratif global, lalu mengembalikan jawaban tunggal ke klien sekaligus menyimpan record ke cache lokal.

Tahapan resolusi resolusi nama secara kronologis (Merekonsiliasi Slide 11–14):
1. **Pemeriksaan Cache Klien:** Sistem operasi klien memeriksa *DNS Resolver Cache* lokal dan berkas statis `hosts`. Jika pemetaan ditemukan dan masa berlakunya masih aktif, alamat IP langsung diserahkan ke browser tanpa menghasilkan lalu lintas jaringan.
2. **Pengiriman Kueri Rekursif:** Jika tidak ditemukan di cache lokal, klien mengirimkan paket *Recursive Query* ke alamat IP Server DNS lokal yang telah dikonfigurasi melalui DHCP.
3. **Penelusuran Kueri Iteratif oleh Resolver Lokal:**
   - Resolver memeriksa cache miliknya sendiri. Jika *cache miss*, resolver menghubungi salah satu dari **13 Kelompok Server DNS Root Global** (huruf `a.root-servers.net` hingga `m.root-servers.net`).
   - Server Root merespon dengan *Referral / NS Record* yang mengarah ke Server TLD yang berwenang (misal TLD Server `.com`).
   - Resolver lokal menghubungi Server TLD `.com`. Server TLD merespon dengan referensi ke Server Otoritatif pemilik domain (misal Authoritative DNS Server `cisco.com`).
   - Resolver lokal menghubungi Authoritative DNS Server `cisco.com`. Server otoritatif mencari basis data zonanya dan mengembalikan jawaban absolut (*Authoritative Answer*) berupa Resource Record tipe A yang memuat alamat IP `198.133.219.25`.
4. **Pemberian Respon ke Klien dan Penyimpanan Cache:** Resolver lokal menyimpan record tersebut ke dalam cache memorinya selama durasi waktu yang ditentukan oleh parameter **Time-to-Live (TTL)**, lalu menyerahkan alamat IP tersebut ke komputer klien.
5. **Koneksi Aplikasi (Koreksi Fatal Slide 14):** Klien menggunakan alamat IP numerik tersebut untuk membuka koneksi transport TCP port 80/443 langsung ke server web tujuan. *(Catatan Koreksi Akademis: Slide 14 mencantumkan pengulangan "Server DNS mencocokkan FQDN", padahal langkah ke-5 sesungguhnya adalah inisiasi koneksi data IP oleh klien ke server web tujuan, bukan pengulangan fungsi DNS).*

> [!important] Zone Transfer (AXFR / IXFR)
> Proses replikasi data zona secara menyeluruh (*Authoritative Zone Transfer / AXFR*) atau inkremental (*IXFR*) antara Primary DNS Server dan Secondary DNS Server dilakukan menggunakan protokol transport **TCP port 53**. Penggunaan TCP menjamin keutuhan dan keandalan data konfigurasi basis data zona yang berukuran besar.

### 3.4 Anatomi Format Pesan DNS dan Header 12-Byte

Seluruh komunikasi protokol DNS—baik kueri klien, respon server, pesan kesalahan, maupun zone transfer—menggunakan satu format format pesan tunggal terpadu:

![[kdjk-p11-dns-message-04.png]]

**Analisis Teknis Diagram — Struktur Pesan DNS (Slide 15):**
- **Tata Letak Header:** Diagram memperlihatkan pesan DNS yang dienkapsulasi di dalam UDP Datagram. Header UDP berukuran 8 byte, diikuti oleh *DNS Fixed Header* berukuran tetap **12 Byte**.
- **Bagian-Bagian Pesan (*Sections*):** Setelah fixed header 12-byte, terdapat 4 seksi dinamis berukuran variabel:
  1. *Question Section:* Membawa nama domain target, tipe RR yang dicari, dan kelas kueri.
  2. *Answer Section:* Berisi Resource Records (RR) yang menjadi jawaban langsung atas kueri.
  3. *Authority Section:* Membawa Resource Records yang mengidentifikasi server nama yang berwenang atas domain tersebut.
  4. *Additional Info Section:* Membawa informasi tambahan (seperti alamat IP dari server nama yang tercantum di Authority Section) demi mengoptimalkan efisiensi resolusi.

Dekonstruksi biner dari **DNS Fixed Header (12 Byte / 96 Bit)**:

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|       Transaction ID (16 bit) |QR|   Opcode  |AA|TC|RD|RA| Z |RCODE|
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|       QDCOUNT (16 bit)        |       ANCOUNT (16 bit)        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|       NSCOUNT (16 bit)        |       ARCOUNT (16 bit)        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

Rincian fungsi bit kontrol (Flags):
- **Transaction ID (16 bit):** Pengenal numerik untuk mencocokkan kueri dengan respon.
- **QR (*Query/Response Flag* - 1 bit):** `0` = Kueri, `1` = Respon.
- **Opcode (4 bit):** Jenis kueri (`0` = Kueri Standar/QUERY, `1` = IQUERY, `2` = STATUS).
- **AA (*Authoritative Answer* - 1 bit):** Bernilai `1` jika server yang merespon adalah pemegang otoritas resmi atas domain bersangkutan.
- **TC (*Truncation Flag* - 1 bit):** Bernilai `1` jika ukuran respon melebihi batas transmisi transport (512 byte pada UDP klasik), menginstruksikan klien untuk mengulang kueri menggunakan koneksi TCP port 53.
- **RD (*Recursion Desired* - 1 bit):** Diset oleh klien menjadi `1` jika menginginkan server melakukan resolusi rekursif tuntas.
- **RA (*Recursion Available* - 1 bit):** Diset oleh server menjadi `1` jika server mendukung layanan resolusi rekursif.
- **Z (3 bit):** Dicadangkan untuk pengembangan masa depan (wajib bernilai nol).
- **RCODE (*Response Code* - 4 bit):** Status eksekusi (`0` = No Error, `1` = Format Error, `2` = Server Failure, `3` = Name Error / NXDOMAIN - nama domain tidak ditemukan, `5` = Refused).
- **Penghitung Bagian (QDCOUNT, ANCOUNT, NSCOUNT, ARCOUNT - masing-masing 16 bit):** Menyatakan jumlah entri record pada Seksi Pertanyaan, Seksi Jawaban, Seksi Otoritas, dan Seksi Tambahan.

### 3.5 Taksonomi Resource Records (RR) Utama

Data dalam zona DNS disimpan dalam bentuk **Resource Records (RR)** dengan format generik:
`[Name]  [TTL]  [Class]  [Type]  [RDATA]`

Berikut adalah taksonomi record DNS paling krusial:
- **A (IPv4 Address):** Memetakan nama host ke alamat IPv4 32-bit (contoh: `cisco.com. IN A 198.133.219.25`).
- **AAAA (IPv6 Address):** Memetakan nama host ke alamat IPv6 128-bit (contoh: `cisco.com. IN AAAA 2001:420:1101:1::a`).
- **CNAME (Canonical Name):** Menetapkan alias dari satu nama domain ke nama kanonikal resmi lainnya (contoh: `ftp.cisco.com. IN CNAME www.cisco.com.`).
- **MX (Mail Exchanger):** Mengarahkan pengiriman email domain ke server pengelola surat, dilengkapi dengan nilai prioritas numerik/preferensi (contoh: `cisco.com. IN MX 10 inbound.cisco.com.`).
- **NS (Name Server):** Menyatakan delegasi server nama yang berwenang mengelola zona bersangkutan (contoh: `cisco.com. IN NS ns1.cisco.com.`).
- **PTR (Pointer Record):** Digunakan pada *Reverse DNS Lookup* dalam domain khusus `in-addr.arpa` untuk memetakan alamat IP menjadi FQDN (contoh: `25.219.133.198.in-addr.arpa. IN PTR www.cisco.com.`).
- **SOA (Start of Authority):** Record pertama dalam setiap berkas zona; mendefinisikan parameter otoritas global, alamat email administrator, nomor serial zona (*serial number* untuk sinkronisasi), serta timer refresh/retry/expire bagi server sekunder.
- **TXT (Text Record):** Menyimpan data teks sembarang; modern ini digunakan untuk validasi keamanan email anti-spoofing seperti **SPF (Sender Policy Framework)**, **DKIM**, dan **DMARC**.

### 3.6 Dynamic DNS (DDNS) dan Koreksi Miskonsepsi Batas 512 Byte

![[kdjk-p11-ddns-update-05.png]]

**Analisis Teknis Diagram — Arsitektur Dynamic DNS / DDNS (Slide 17):**
- **Komponen Sistem:** Diagram memperlihatkan server/router pelanggan di sisi atas-kiri yang terhubung ke internet melalui IP publik dinamis (`203.0.113.2`), penyedia layanan DDNS terpusat (*DDNS Provider*), dan pengguna akhir (klien).
- **Mekanisme Pembaruan:** Ketika ISP mengubah alokasi IP publik pelanggan menjadi `203.0.113.11`, agen perangkat lunak pada router/server mendeteksi perubahan tersebut dan mengirimkan permintaan pembaruan (*Dynamic Update*) berotentikasi ke server DDNS provider.
- **Dampak pada Resolusi:** Server DDNS segera memperbarui pemetaan record A untuk subdomain pengguna (`myhost.ddns-provider.com`), sehingga klien yang melakukan kueri DNS berikutnya akan menerima alamat IP baru tersebut.
- **Kesimpulan Teknis:** DDNS memecahkan masalah hosting layanan di balik koneksi broadband internet rumahan/UKM yang tidak memiliki alokasi IP publik statis.

> [!warning] Koreksi Akademis Kritis: Miskonsepsi Slide 15 terkait Batas 512 Byte & DDNS
> Pada slide presentasi halaman 15, tertulis pernyataan: *"Jika respons DNS melebihi 512 byte, DNS Dinamis (DDNS) digunakan"*. **Pernyataan ini salah secara teknis dan merupakan kekeliruan fatal dalam penyusunan slide asli Cisco.**
> - **Fakta Teknis yang Benar:** Batasan $512$ byte adalah batas muatan UDP untuk protokol DNS klasik tanpa ekstensi ([RFC 1035](https://www.rfc-editor.org/rfc/rfc1035.html)). Jika sebuah respon DNS melebihi $512$ byte (misalnya respon yang memuat banyak record A, data DNSSEC, atau TXT panjang), server DNS akan menyetel **Truncation Flag (`TC = 1`)** pada header paket. Klien yang menerima flag TC akan mengulangi kueri tersebut menggunakan protokol **TCP port 53** ([RFC 7766](https://www.rfc-editor.org/rfc/rfc7766.html)), atau menggunakan ekstensi **EDNS0 (Extension Mechanisms for DNS / [RFC 6891](https://www.rfc-editor.org/rfc/rfc6891.html))** yang memperbesar batas buffer UDP hingga $4.096$ byte.
> - **Fungsi Sebenarnya DDNS:** *Dynamic DNS* ([RFC 2136](https://www.rfc-editor.org/rfc/rfc2136.html)) sama sekali tidak ada hubungannya dengan ukuran respon paket kueri! DDNS adalah protokol untuk **memperbarui Resource Record pada server DNS secara dinamis dan otomatis** ketika alamat IP host berubah secara berkala.

Model matematis peluruhan cache Time-to-Live (TTL Decay):

$$T_{\text{remaining}} = \max\left(0, T_{\text{initial}} - \Delta t\right)$$

*Keterangan Variabel:*
- $T_{\text{remaining}}$ : Nilai TTL yang tersisa pada cache resolver lokal saat kueri pengguna tiba.
- $T_{\text{initial}}$ : Nilai TTL awal yang ditetapkan oleh Authoritative Name Server pada Resource Record (dalam detik).
- $\Delta t$ : Selisih waktu sejak Resource Record disimpan ke dalam cache lokal hingga kueri baru dieksekusi ($t_{\text{query}} - t_{\text{cached}}$). Jika $T_{\text{remaining}} > 0$, terjadi *Cache Hit* dan resolver merespon instan tanpa kueri keluar; jika $T_{\text{remaining}} = 0$, record dihapus (*Cache Eviction*) dan resolver wajib mengulang kueri iteratif.

### 3.7 Protokol WHOIS dan RDAP dalam Investigasi Intelijen Keamanan Siber

**WHOIS ([RFC 3912](https://www.rfc-editor.org/rfc/rfc3912.html))** adalah protokol berbasis teks berorientasi transaksi yang berjalan di atas protokol transport **TCP port 43**. WHOIS digunakan untuk mengidentifikasi informasi legal dan administratif di balik sebuah nama domain internet, blok alamat IP, atau Autonomous System Number (ASN).

Data yang dikembalikan oleh server basis data WHOIS (dikelola oleh ICANN, Registry, dan Registrar) mencakup:
- Identitas Pemilik Domain (*Registrant Name, Organization, Contact Details*).
- Tanggal Pendaftaran (*Creation Date*), Pembaruan Terakhir (*Updated Date*), dan Kedaluwarsa (*Registry Expiration Date*).
- Registrar Resmi yang melayani pendaftaran.
- Authoritative Name Server resmi yang ditunjuk untuk domain tersebut.

Peran dalam Operasi Keamanan Siber (*SOC / Threat Intelligence*):
1. **Identifikasi Infrastruktur Command and Control (C2):** Domain berbahaya yang digunakan oleh malware sering kali baru didaftarkan beberapa hari sebelum serangan dilancarkan (*newly registered domains*). Analisis WHOIS mempermudah deteksi domain anomali.
2. **Investigasi Serangan Phishing:** Analis keamanan menggunakan WHOIS untuk mengidentifikasi registrar dan penyedia hosting yang menampung situs web tiruan, lalu mengajukan permohonan pemutusan (*takedown request*).
3. **Evolusi ke RDAP:** Saat ini, protokol WHOIS klasik berbasis teks polos port 43 secara bertahap digantikan oleh **RDAP (Registration Data Access Protocol / [RFC 7480](https://www.rfc-editor.org/rfc/rfc7480.html))**. RDAP menggunakan transport HTTP/RESTful, menghasilkan output terstruktur berformat JSON, serta mendukung kontrol akses berotentikasi untuk mematuhi regulasi privasi global (seperti GDPR).

### 3.8 Prosedur Praktikum Wireshark: Inspeksi Kueri dan Respon UDP Port 53

Pada praktikum analisis paket jaringan (Slide 19), siswa menggunakan Wireshark untuk merekam dan menganalisis interaksi kueri DNS:
- **Display Filter Utama:** `dns` (untuk menyaring seluruh lalu lintas DNS), atau `udp.port == 53 || tcp.port == 53`.
- **Elemen Analisis Kritis pada Paket Kueri (Client $\to$ Server):**
  - Periksa *User Datagram Protocol*: Port Sumber acak efemeral (misal 54321), Port Tujuan 53.
  - Periksa *Transaction ID* (misal `0x1a2b`).
  - Periksa Flags: Pastikan bit `QR = 0` (Query) dan bit `RD = 1` (Recursion Desired).
  - Periksa *Queries Section*: Memuat nama domain target (misal `www.cisco.com`), Tipe: `A (Host Address)`, Kelas: `IN (Internet)`.
- **Elemen Analisis Kritis pada Paket Respon (Server $\to$ Klien):**
  - Periksa *Transaction ID*: Wajib persis identik dengan ID paket kueri (`0x1a2b`) untuk memastikan integritas sesi.
  - Periksa Flags: Bit `QR = 1` (Response), bit `RA = 1` (Recursion Available), bit `RCODE = 0` (No Error).
  - Periksa *Answers Section*: Memuat pasangan nama, tipe, nilai TTL (misal $300$ detik), dan alamat IPv4 resolusi (`198.133.219.25`).

> [!navigasi] Navigasi Subbab
> ◀️ [[#2. Dynamic Host Configuration Protocol (DHCP)|Sebelumnya: 2. DHCP]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#4. Network Address Translation (NAT) dan Port Address Translation (PAT)|Selanjutnya: 4. NAT dan PAT]]

---

## 4. Network Address Translation (NAT) dan Port Address Translation (PAT)

### 4.1 Latar Belakang Kelangkaan Alamat IPv4 dan Ruang Alamat Privat RFC 1918

Ruang alamat IPv4 32-bit secara teoritis hanya menyediakan $2^{32} \approx 4.294.967.296$ alamat unik. Ledakan perangkat komputasi, ponsel pintar, dan perangkat IoT pada dekade 1990-an menyebabkan ancaman kelangkaan alamat IPv4 publik (*IPv4 address exhaustion*). Sebagai solusi jangka panjang, **IPv6** dirancang dengan ruang alamat 128-bit. Namun, sebagai solusi transisi jangka menengah yang sangat sukses menyelamatkan kelangsungan internet, IETF menerbitkan **RFC 1918 (Address Allocation for Private Internets)** bersama mekanisme **Network Address Translation (NAT / [RFC 1631](https://www.rfc-editor.org/rfc/rfc1631.html) & [RFC 3022](https://www.rfc-editor.org/rfc/rfc3022.html))**.

RFC 1918 mencadangkan tiga blok alamat IP khusus yang **tidak dapat dirutekan di internet publik (*non-routable on the public internet*)**:

| Blok Kelas Tradisional | Panjang Prefiks CIDR | Rentang Alamat IP Privat | Total Alamat IP | Ruang Lingkup Penggunaan Tipikal |
| :---: | :---: | :---: | :---: | :--- |
| **Kelas A** | `10.0.0.0/8` | `10.0.0.0` s/d `10.255.255.255` | $16.777.216$ | Jaringan korporat besar, perbankan, dan data center multinasional. |
| **Kelas B** | `172.16.0.0/12`| `172.16.0.0` s/d `172.31.255.255`| $1.048.576$ | Kampus universitas besar dan institusi skala menengah. |
| **Kelas C** | `192.168.0.0/16`| `192.168.0.0` s/d `192.168.255.255`| $65.536$ | Jaringan perumahan (SOHO), laboratorium, dan kantor kecil. |

Router tulang punggung internet (*Internet Backbone Routers*) dikonfigurasi untuk langsung membuang (*drop*) setiap paket yang memiliki alamat IP sumber atau tujuan dari rentang RFC 1918. Oleh karena itu, host beralamat privat yang hendak berkomunikasi dengan server internet publik wajib melalui proses translasi alamat pada router perbatasan.

### 4.2 Prinsip Operasi Border Router pada Stub Network dan Alokasi NAT Pool

Proses translasi alamat dilakukan oleh **Router Perbatasan (*Border Router*)** yang menghubungkan **Stub Network** dengan jaringan ISP publik. *Stub Network* adalah jaringan lokal yang hanya memiliki satu tautan keluar (*single exit point*) menuju internet global.

Mekanisme operasional router NAT:
1. Router NAT mengelola satu atau lebih alamat IPv4 publik yang sah yang disewakan oleh ISP. Kumpulan alamat publik ini disebut **NAT Pool**.
2. Ketika host privat mengirim paket menuju server internet, paket melintasi router NAT dari antarmuka dalam (*Inside Interface*) menuju antarmuka luar (*Outside Interface*).
3. Router memodifikasi header paket IP: mengganti alamat IP Sumber privat host dengan salah satu alamat IP publik dari pool.
4. Router menghitung ulang *IP Header Checksum*.
5. Router mencatat relasi pemetaan tersebut ke dalam **Tabel Translasi NAT (*NAT Translation Table*)**.
6. Ketika balasan dari server luar tiba di antarmuka luar, router memeriksa tabel translasi, mengganti alamat IP Tujuan publik kembali ke alamat IP privat host internal asli, menghitung ulang checksum, dan meneruskan paket ke subnet lokal.

### 4.3 Arsitektur Empat Kuadran Alamat NAT Standar Cisco

Untuk mencegah kebingungan dalam perancangan dan diagnosis translasi jaringan, Cisco mendefinisikan taksonomi formal **Empat Kuadran Alamat NAT**:

![[kdjk-p11-nat-translation-06.png]]

**Analisis Teknis Diagram — Topologi dan Tabel Translasi NAT Dasar (Slide 23):**
- **Komponen Topologi:** Diagram memperlihatkan PC internal (`192.168.10.10`), Router R2 (berfungsi sebagai NAT-enabled border router), dan Web Server publik di internet (`209.165.201.1`).
- **Dekonstruksi Tabel Translasi NAT:**
  - *Inside Local:* `192.168.10.10` (Alamat riil PC pada jaringan privat LAN).
  - *Inside Global:* `209.165.200.226` (Alamat publik sah yang dipinjamkan oleh router R2 untuk mewakili PC di internet).
  - *Outside Local:* `209.165.201.1` (Alamat server target sebagaimana terlihat dari dalam LAN internal).
  - *Outside Global:* `209.165.201.1` (Alamat publik sah server target sebagaimana dikonfigurasi di internet).
- **Kesimpulan Teknis:** Dalam implementasi standar di mana host luar tidak mengalami translasi, nilai *Outside Local* persis identik dengan *Outside Global*. Modifikasi hanya terjadi pada pasangan *Inside Local* menjadi *Inside Global* saat paket keluar, dan sebaliknya saat paket masuk.

Matriks definisi presisi empat kuadran alamat NAT:

| Istilah Kuadran Alamat | Lokasi Fisik Host | Sudut Pandang Jaringan | Definisi Teknis Operasional |
| :--- | :---: | :---: | :--- |
| **Inside Local** | Internal (Privat) | Terlihat dari Dalam | Alamat IP riil yang dikonfigurasikan pada host internal di dalam jaringan privat LAN (umumnya rentang RFC 1918). |
| **Inside Global** | Internal (Privat) | Terlihat dari Luar | Alamat IP publik sah yang dialokasikan oleh ISP untuk merepresentasikan host internal ke internet publik. |
| **Outside Local** | Eksternal (Publik) | Terlihat dari Dalam | Alamat IP host luar sebagaimana terlihat dan dijangkau oleh host internal jaringan privat. |
| **Outside Global** | Eksternal (Publik) | Terlihat dari Luar | Alamat IP publik sah yang dikonfigurasikan secara riil pada host luar di internet oleh pemiliknya. |

### 4.4 Port Address Translation (PAT / NAT Overload) dan State Tracking

Jika sebuah organisasi memiliki $500$ komputer privat tetapi ISP hanya memberikan $1$ alamat IP publik, teknologi **Static NAT** (pemetaan 1-ke-1 permanen) dan **Dynamic NAT** (pemetaan 1-ke-1 bergantian dari pool) tidak dapat melayani seluruh host secara simultan.

Solusi revolusioner yang paling banyak diterapkan di dunia adalah **Port Address Translation (PAT)**, yang dalam terminologi Cisco disebut **NAT Overload**:

![[kdjk-p11-pat-sessions-07.png]]

**Analisis Teknis Diagram — Port Address Translation / PAT Overload (Slide 24):**
- **Skenario Multisesi:** Diagram memperlihatkan PC1 (`192.168.10.10`) dan PC2 (`192.168.10.11`) terhubung ke switch yang sama, mengakses server web publik internet secara bersamaan melalui satu router batas R2 dengan satu alamat publik *Inside Global* (`209.165.200.226`).
- **Mekanisme Diferensiasi Sesi Berbasis Port:**
  - PC1 menginisiasi sesi dengan Port Sumber TCP `1555`. Router R2 memetakan paket ini ke `209.165.200.226:1555`.
  - PC2 menginisiasi sesi dengan Port Sumber TCP `1331`. Router R2 memetakan paket ini ke `209.165.200.226:1331`.
  - Jika terjadi tabrakan (*port collision*) di mana kedua PC kebetulan memilih port sumber yang sama, router PAT akan menulis ulang nomor port sumber global menjadi nomor port efemeral baru yang unik.
- **Kesimpulan Teknis:** PAT memetakan ribuan sesi IP privat ke dalam satu alamat IP publik tunggal dengan memanfaatkan bidang nomor port lapisan transpor ($16$ bit) sebagai pembeda sesi yang unik.

Tabel Translasi Status PAT (*PAT State Tracking Table*):

| Protokol | Inside Local IP:Port | Inside Global IP:Port | Outside Local IP:Port | Outside Global IP:Port | Status Sesi |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **TCP** | `192.168.10.10:51234` | `203.0.113.5:60001` | `198.51.100.20:80` | `198.51.100.20:80` | ESTABLISHED |
| **TCP** | `192.168.10.11:51234` | `203.0.113.5:60002` | `198.51.100.20:80` | `198.51.100.20:80` | ESTABLISHED |
| **UDP** | `192.168.10.15:49152` | `203.0.113.5:60003` | `8.8.8.8:53` | `8.8.8.8:53` | ACTIVE |
| **ICMP** | `192.168.10.20:ID#42` | `203.0.113.5:ID#42` | `1.1.1.1:ID#42` | `1.1.1.1:ID#42` | ACTIVE |

> [!note] Penanganan Paket Tanpa Nomor Port (ICMP)
> Protokol ICMP (seperti perintah `ping`) berada pada lapisan internet dan tidak memiliki nomor port TCP/UDP. Agar PAT dapat melacak sesi balasan *Echo Reply*, router memanfaatkan bidang **ICMP Query Identifier (ID)** dan *Sequence Number* pada header ICMP sebagai padanan nomor port logis.

### 4.5 Model Matematis Kapasitas Sesi Konkuren PAT dan Batasan Arsitektural NAT

Secara teoritis, ruang nomor port transport terdiri atas $16$ bit ($2^{16} = 65.536$ nilai port). Karena port $0 - 1.023$ adalah port well-known, router PAT umumnya mencadangkan port $\ge 1.024$ untuk alokasi sesi dinamis.

Model kapasitas sesi konkuren teoritis maksimum:

$$S_{\max} = N_{\text{IP}} \times (65.536 - P_{\text{reserved}})$$

*Keterangan Variabel:*
- $S_{\max}$ : Batas teoritis kapasitas sesi konkuren simultan yang dapat ditampung oleh router PAT.
- $N_{\text{IP}}$ : Jumlah alamat IPv4 publik yang dialokasikan dalam pool *Inside Global*.
- $P_{\text{reserved}}$ : Jumlah port yang tidak dialokasikan untuk alokasi dinamis (minimal $1.024$ port well-known).

Jika router memiliki $N_{\text{IP}} = 1$ dan menggunakan port $1.024 - 65.535$, maka kapasitas maksimum teoritis adalah $64.512$ sesi konkuren per protokol transport. Namun demikian, dalam praktik industri, batas nyata (*practical limit*) jauh lebih rendah (sekitar $4.000 - 10.000$ sesi) akibat kendala:
1. **Keterbatasan Memori Router (RAM Exhaustion):** Setiap entri sesi PAT mengonsumsi sekitar $160 - 320$ byte memori state router.
2. **Pola Koneksi Perangkat Lunak Modern:** Satu peramban web modern dapat membuka $10 - 30$ koneksi TCP paralel secara simultan untuk mengunduh satu halaman web penuh, memicu penipisan port (*port exhaustion*) jika banyak host aktif bersamaan.

Batasan Arsitektural & Masalah yang Ditimbulkan NAT:
- **Pelanggaran Prinsip End-to-End Internet:** NAT merusak filosofi dasar arsitektur internet asli di mana setiap host memiliki keterjangkauan dua arah langsung (*direct bidirectional reachability*).
- **Hambatan Inbound Connections:** Host luar tidak dapat menginisiasi koneksi ke host internal di balik NAT tanpa konfigurasi manual **Port Forwarding (Static PAT)**.
- **Kerusakan Protokol Bersarang (*Payload Inspection Issues*):** Protokol seperti **FTP Aktif** dan **VoIP (SIP/H.323)** menyematkan alamat IP dan port lapisan transport di dalam *payload* data aplikasi. Router NAT biasa tidak dapat membaca payload ini tanpa modul cerdas **Application Layer Gateway (ALG)**, yang jika tidak ada akan menyebabkan kegagalan transmisi suara atau transfer data.
- **Inkompatibilitas dengan IPsec:** Protokol otentikasi IPsec AH (*Authentication Header*) melakukan hashing kriptografis terhadap seluruh paket termasuk header IP. Modifikasi alamat IP oleh router NAT menyebabkan pemeriksaan integritas hash pada penerima selalu gagal (*checksum failure*), menuntut penggunaan protokol enkapsulasi tambahan seperti *NAT-Traversal (NAT-T via UDP 4500)*.

> [!navigasi] Navigasi Subbab
> ◀️ [[#3. Domain Name System (DNS) dan Resolusi Nama Global|Sebelumnya: 3. DNS]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#5. Layanan Transfer dan Berbagi Berkas: FTP, TFTP, dan SMB|Selanjutnya: 5. Layanan Transfer Berkas]]

---

## 5. Layanan Transfer dan Berbagi Berkas: FTP, TFTP, dan SMB

### 5.1 File Transfer Protocol (FTP): Arsitektur Kanal Ganda Kontrol dan Data

**File Transfer Protocol (FTP / [RFC 959](https://www.rfc-editor.org/rfc/rfc959.html))** adalah salah satu protokol aplikasi tertua di internet yang dirancang untuk menyalin berkas secara andal antarmesin klien dan server melalui media jaringan TCP/IP.

Ciri khas arsitektur paling menonjol dari FTP adalah penggunaan **Dua Saluran Koneksi Terpisah (*Dual-Channel Architecture*)**:

![[kdjk-p11-ftp-connections-08.png]]

**Analisis Teknis Diagram — Kanal Ganda FTP (Slide 26):**
- **1. Control Connection (Saluran Kontrol):** Klien membuka koneksi TCP pertama ke server pada **TCP Port 21**. Saluran ini bersifat persisten selama sesi berlangsung, digunakan eksklusif untuk otentikasi pengguna (`USER`, `PASS`), navigasi direktori (`CWD`, `PWD`), pengiriman perintah manipulasi berkas, dan penerimaan kode status numerik 3-digit dari server. Saluran ini **tidak pernah** mengangkut byte data berkas mentah.
- **2. Data Connection (Saluran Data):** Dibuka secara terpisah setiap kali ada permintaan transmisi berkas (`RETR` untuk mengunduh, `STOR` untuk mengunggah) atau permintaan pembacaan direktori (`LIST`). Begitu transfer satu berkas tuntas, saluran data ini langsung ditutup oleh salah satu pihak (*transient connection*).

### 5.2 Mode FTP Aktif vs Mode FTP Pasif dan Implikasinya terhadap Firewall/NAT

Perbedaan mendasar antara FTP Mode Aktif dan Pasif terletak pada **pihak mana yang menginisiasi saluran data**:

#### A. FTP Mode Aktif (*Active Mode*)
1. Klien membuka koneksi kontrol dari port efemeral $N$ ke server port $21$.
2. Klien memilih port efemeral kedua $N+1$ untuk menerima data, lalu mengirimkan perintah `PORT IP,N+1` melalui saluran kontrol ke server.
3. **Server menginisiasi koneksi data secara aktif** dari port sumber **TCP 20** menuju port tujuan $N+1$ pada klien.
- **Konflik Firewall/NAT:** Firewall atau router PAT di sisi klien memblokir paket SYN yang datang dari server (TCP port 20) karena dianggap sebagai serangan intrusi masuk yang tidak diundang (*unsolicited inbound traffic*). Akibatnya, koneksi kontrol berhasil login, namun perintah transfer berkas atau `ls` selalu membeku (*hang*) dan timeout.

#### B. FTP Mode Pasif (*Passive Mode*)
1. Klien membuka koneksi kontrol dari port efemeral $N$ ke server port $21$.
2. Klien mengirimkan perintah `PASV` melalui saluran kontrol.
3. Server merespon dengan kode status `227 Entering Passive Mode (IP, Port_P)` yang menginstruksikan klien nomor port efemeral $P$ yang telah dibuka server untuk saluran data.
4. **Klien menginisiasi koneksi data secara aktif** dari port efemeral $N+1$ menuju alamat IP dan port efemeral $P$ milik server.
- **Kompatibilitas:** Mode pasif sepenuhnya *firewall-friendly* di sisi klien karena seluruh koneksi (baik kontrol maupun data) diinisiasi secara *outbound* oleh klien.

> [!caution] Kerentanan Keamanan FTP Biasa
> FTP klasik mentransmisikan nama pengguna, kata sandi, dan data berkas mentah dalam bentuk teks polos (*plaintext*) tanpa enkripsi. Siapa pun yang menyadap lalu lintas jaringan dapat mengekstraksi kredensial. Protokol modern menggantikannya dengan **SFTP (SSH File Transfer Protocol)** yang berjalan terenkripsi di atas SSH (TCP port 22), atau **FTPS (FTP over TLS)** yang mengenkripsi kanal kontrol dan data FTP klasik.

### 5.3 Trivial File Transfer Protocol (TFTP): Protokol Ringan di Atas UDP

**Trivial File Transfer Protocol (TFTP / [RFC 1350](https://www.rfc-editor.org/rfc/rfc1350.html))** adalah protokol transfer berkas sederhana yang dirancang khusus untuk lingkungan komputasi dengan sumber daya perangkat keras dan memori terbatas:
- **Transport Lapisan Bawah:** Menggunakan protokol transport **UDP** yang *connectionless* dan ringan.
- **Port Inisiasi:** Klien mengirimkan paket kueri awal (*Read Request / RRQ* atau *Write Request / WRQ*) ke **UDP Port 69** pada server. Server merespon menggunakan port efemeral baru yang disebut **Transfer Identifier (TID)**, dan seluruh sisa transaksi berlangsung antarnomor port TID tersebut.
- **Mekanisme Stop-and-Wait Lockstep ARQ:** Karena UDP tidak menjamin pengiriman paket yang andal, TFTP menerapkan mekanisme reliabilitas sendiri pada lapisan aplikasi:
  - Berkas dipecah menjadi blok-blok berukuran tepat **512 Byte**.
  - Server mengirimkan paket `DATA (Block #1)`, lalu **wajib berhenti dan menunggu** hingga menerima paket `ACK (Block #1)` dari klien sebelum diizinkan mengirim `DATA (Block #2)`.
  - Jika ukuran paket `DATA` yang diterima klien bernilai $< 512$ byte, klien menyimpulkan bahwa transfer berkas telah selesai sempurna.

Karakteristik & Batasan TFTP:
- **Nir-Otentikasi & Nir-Enkripsi:** Tidak memiliki mekanisme verifikasi username/password dan tidak memiliki kontrol hak akses direktori.
- **Penggunaan Ideal:** Pembaruan *firmware* perangkat jaringan (router/switch Cisco), pencadangan berkas konfigurasi *running-config*, dan *Preboot Execution Environment (PXE)* untuk mengunduh kernel sistem operasi pada mesin tanpa cakram (*diskless workstation*).

Model Matematis Waktu Transfer TFTP (Stop-and-Wait):

$$N_{\text{blocks}} = \left\lceil \frac{S_{\text{file}}}{512} \right\rceil$$
$$T_{\text{transfer}} \approx N_{\text{blocks}} \times \left( \text{RTT} + T_{\text{trans\_data}} + T_{\text{trans\_ack}} + 2 T_{\text{proc}} \right)$$

*Keterangan Variabel:*
- $S_{\text{file}}$ : Ukuran berkas total dalam satuan byte.
- $N_{\text{blocks}}$ : Jumlah blok data 512-byte yang harus ditransmisikan.
- $\text{RTT}$ : Round-Trip Time media jaringan antara klien dan server.
- $T_{\text{trans\_data}}, T_{\text{trans\_ack}}$ : Waktu serialisasi paket data dan ack pada tautan transmisi.
- $T_{\text{proc}}$ : Waktu pemrosesan disk I/O dan pembentukan paket oleh host. Efisiensi TFTP sangat buruk pada jaringan dengan latensi (RTT) tinggi akibat ketergantungan pada konfirmasi *lockstep* per blok.

### 5.4 Server Message Block (SMB): Berbagi Berkas, Printer, dan Layanan IPC

**Server Message Block (SMB)** adalah protokol client/server yang menyediakan mekanisme akses dan manipulasi sumber daya terpusat melintasi jaringan lokal:

![[kdjk-p11-smb-resources-09.png]]

**Analisis Teknis Diagram — Arsitektur Berbagi Sumber Daya SMB (Slide 27):**
- **Komponen & Antarmuka:** Diagram memperlihatkan komputer klien berinteraksi dengan server SMB melalui siklus pertukaran pesan *SMB Requests* dan *SMB Responses*.
- **Cakupan Sumber Daya Bersama (*Shared Resources*):** Server SMB memetakan antarmuka jaringan ke subsistem internal server:
  - *File systems:* Partisi cakram lokal (seperti `C:\Local Disk\`) diekspos sebagai folder jaringan bersama (*network share*).
  - *Printers:* Antrean pencetakan dokumen dikelola terpusat untuk banyak klien.
  - *Mail slots & Named Pipes:* Mekanisme *Inter-Process Communication (IPC)* antarmesin.
  - *APIs:* Layanan panggilan prosedur jarak jauh (*Remote Procedure Call / RPC*).
- **Kesimpulan Teknis:** Berbeda dari FTP yang hanya memindahkan berkas secara utuh, SMB memungkinkan klien membuka, membaca, mengunci (*file locking*), dan menulis sebagian byte data berkas secara langsung di sisi server seolah-olah media penyimpanan tersebut terpasang lokal pada PC klien.

Evolusi Dialek dan Port Transport SMB:
1. **NetBIOS over TCP/IP (NBT):** Pada era lawas (Windows 95/98/NT), SMB membutuhkan lapisan NetBIOS yang berjalan di atas port UDP 137 (Name Service), UDP 138 (Datagram), dan **TCP 139 (Session Service)**.
2. **Direct SMB over IP:** Mulai dari era Windows 2000 hingga modern, SMB beroperasi langsung di atas protokol transport **TCP Port 445**, meniadakan overhead NetBIOS.
3. **Evolusi Dialek:**
   - *SMB 1.0 (CIFS):* Protokol lawas, sangat boros lalu lintas jaringan (*chatty*), dan rentan terhadap eksploitasi serangan siber terkenal (*EternalBlue / WannaCry Ransomware*). Dialek ini kini wajib dinonaktifkan.
   - *SMB 2.0 / 2.1:* Meringkas ratusan perintah menjadi puluhan opcode, mendukung pipelining perintah, dan meningkatkan performa secara signifikan.
   - *SMB 3.0 / 3.1.1:* Standar enterprise modern; mengintegrasikan enkripsi data end-to-end berbasis algoritma **AES-128-GCM**, pengikatan multikanal (*SMB Multichannel*), dan failover transparan pada kluster server data center.

### 5.5 Komparasi Matriks Fitur Protokol Berkas dan Analisis Sesi Wireshark

| Parameter Evaluasi | File Transfer Protocol (FTP) | Trivial File Transfer (TFTP) | Server Message Block (SMB) |
| :--- | :--- | :--- | :--- |
| **Lapisan Transpor** | TCP (Port 21 Kontrol, 20/Efemeral Data)| UDP (Port 69 inisiasi, Port TID transfer)| TCP (Port 445 langsung, Port 139 NetBIOS)|
| **Model Koneksi** | Kanal ganda (*Control* vs *Data*) | Kanal tunggal nir-koneksi | Kanal tunggal berorientasi sesi persisten |
| **Mekanisme Transfer** | *Stream transfer* berkas utuh | *Lockstep Stop-and-Wait* blok 512B | Pembacaan/penulisan blok acak langsung (*I/O*)|
| **Otentikasi Pengguna** | Ya (Username & Password) | Tidak ada (Buka akses penuh) | Ya (NTLM, Kerberos, Active Directory) |
| **Dukungan Enkripsi** | Tidak ada bawaan (Dukungan via FTPS/SFTP)| Tidak ada | Ya (Enkripsi native AES-128-GCM pada SMB 3.x)|
| **Manipulasi Direktori** | Buat, hapus, navigasi dasar | Tidak ada fungsi direktori | Penuh (Pencarian, metadata file system, ACL)|
| **Kasus Penggunaan** | Unggah web, pemindahan berkas batch | Booting PXE, flashing firmware router | Folder kerja kantor, printer, storage cluster|

Pemeriksaan Sesi dengan Wireshark (Slide 29):
- **Inspeksi Sesi FTP:** Terapkan filter `ftp || ftp-data`. Amati jabat tangan 3-arah TCP port 21, pertukaran perintah plaintext (`USER`, `PASS`, `PORT`/`PASV`, `RETR`), diikuti oleh handshake TCP kedua pada port data saat transfer berkas berlangsung.
- **Inspeksi Sesi TFTP:** Terapkan filter `tftp`. Amati paket pertama menuju port UDP 69 yang memuat opcode `Read Request (1)` atau `Write Request (2)`, diikuti oleh paket respon dari server yang mengubah port sumber UDP ke nomor TID acak (misal UDP port 58921). Amati pertukaran paket `Data Packet (Opcode 3, Block n)` yang diselingi oleh `Acknowledgment (Opcode 4, Block n)`.

> [!navigasi] Navigasi Subbab
> ◀️ [[#4. Network Address Translation (NAT) dan Port Address Translation (PAT)|Sebelumnya: 4. NAT dan PAT]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#6. Arsitektur Layanan Surel: Model Store-and-Forward dan Protokol Inti|Selanjutnya: 6. Arsitektur Layanan Surel]]

---

## 6. Arsitektur Layanan Surel: Model Store-and-Forward dan Protokol Inti

### 6.1 Paradigma Asinkronus Simpan-dan-Teruskan (Store-and-Forward)

Sistem surat elektronik (Surel / *Email*) dirancang untuk memfasilitasi komunikasi tekstual dan pertukaran lampiran data yang bersifat **asinkronus**. Tidak seperti protokol komunikasi panggilan suara atau pesan instan yang menuntut kedua belah pihak online secara bersamaan, email mengadopsi model **Simpan-dan-Teruskan (*Store-and-Forward*)**:

![[kdjk-p11-email-architecture-10.png]]

**Analisis Teknis Diagram — Arsitektur Sistem Surel Terpadu (Slide 31):**
- **Tiga Blok Entitas Komputasi:**
  1. *Pengirim (Sender / MUA):* Klien yang menyusun pesan dan mengirimkannya ke server email penyedia jasanya (ISP A Mail Server).
  2. *Mail Server Perantara (MTA):* Dua server email independen yang berkomunikasi melintasi batas jaringan internet global melalui saluran seimbang.
  3. *Penerima (Recipient / MUA):* Klien yang mengambil surat dari kotak surat server email miliknya (ISP B Mail Server).
- **Distribusi Protokol pada Lintasan Sinyal:**
  - *Panah Oranye (Push Protocol - SMTP):* Digunakan pada rute Klien Pengirim $\to$ Server Email Asal, dan rute Server Email Asal $\to$ Server Email Tujuan.
  - *Panah Hijau (Pull Protocol - POP3 atau IMAP):* Digunakan pada rute Server Email Tujuan $\to$ Klien Penerima.
- **Kesimpulan Teknis:** Arsitektur email tidak pernah menggunakan satu protokol tunggal untuk seluruh siklus hidupnya. Protokol pengiriman (*push*) dipisahkan secara struktural dari protokol penarikan kotak surat (*pull*).

Komponen Fungsional Sistem Surel:
- **Mail User Agent (MUA):** Aplikasi klien yang digunakan pengguna untuk membaca, menyusun, dan mengelola email (contoh: Microsoft Outlook, Mozilla Thunderbird, Apple Mail).
- **Mail Transfer Agent (MTA):** Perangkat lunak server yang bertugas merutekan dan meneruskan email antar-server menggunakan SMTP (contoh: Postfix, Sendmail, Exim, Microsoft Exchange).
- **Mail Delivery Agent (MDA):** Perangkat lunak yang menerima email dari MTA dan menyimpannya secara fisik ke dalam kotak surat (*mailbox*) akun pengguna di server lokal (contoh: Dovecot, Procmail).

### 6.2 Simple Mail Transfer Protocol (SMTP): Mekanisme Pengiriman dan Relaying

**Simple Mail Transfer Protocol (SMTP / [RFC 5321](https://www.rfc-editor.org/rfc/rfc5321.html))** adalah protokol berbasis teks berorientasi koneksi yang beroperasi di atas protokol transport **TCP**:
- **Alokasi Port Standar:**
  - **TCP Port 25:** Digunakan secara ketat untuk transmisi relai surat antarpeladen (*Server-to-Server Relay*). ISP residensial modern umumnya memblokir port 25 keluar dari komputer klien demi mencegah penyebaran spam oleh botnet.
  - **TCP Port 587 (Submission):** Digunakan oleh MUA klien untuk menyerahkan surat baru ke server email asal, dilengkapi dengan otentikasi wajib (*SMTP-AUTH*) dan negosiasi enkripsi via perintah `STARTTLS`.
  - **TCP Port 465 (SMTPS):** Protokol SMTP yang dibungkus langsung di dalam lapisan keamanan SSL/TLS sejak awal koneksi.

Mekanisme Transaksi Protokol SMTP:
Format pesan SMTP memisahkan antara **Envelope** (informasi perutean pengiriman) dan **Message Content** (yang terdiri atas *Message Header* seperti `From:`, `To:`, `Subject:` dan *Message Body* yang dipisahkan oleh baris kosong CRLF).

```text
S: 220 mail.example.com ESMTP Postfix
C: EHLO client.materi.edu
S: 250-mail.example.com Hello client.materi.edu
S: 250-SIZE 10485760
S: 250 OK
C: MAIL FROM:<ani@materi.edu>
S: 250 2.1.0 Ok
C: RCPT TO:<budi@cisco.com>
S: 250 2.1.5 Ok
C: DATA
S: 354 End data with <CR><LF>.<CR><LF>
C: From: Ani <ani@materi.edu>
C: To: Budi <budi@cisco.com>
C: Subject: Modul 10 KDJK
C: 
C: Halo Budi, berikut materi layanan jaringan.
C: .
S: 250 2.0.0 Ok: queued as 4A8B9F102C
C: QUIT
S: 221 2.0.0 Bye
```

Penanganan Antrean dan Kegagalan Pengiriman (*Mail Queue & NDR*):
Ketika server email pengirim hendak meneruskan surat ke domain tujuan (`cisco.com`), server melakukan kueri DNS untuk mencari Resource Record tipe **MX (Mail Exchanger)** bagi domain `cisco.com`. Jika server tujuan tidak dapat dijangkau (misalnya server mati atau link terputus), server pengirim memasukkan pesan tersebut ke dalam antrean lokal (*Mail Spool/Queue*) dan mencoba mengirimkannya kembali secara berkala (misal setiap 15 menit). Jika setelah batas waktu kedaluwarsa maksimal (umumnya $3 - 5$ hari) surat tetap gagal terkirim, server membangkitkan laporan kegagalan otomatis yang disebut **Non-Delivery Report (NDR / Bounce Message)** dan mengembalikannya ke kotak surat pengirim asli.

### 6.3 Post Office Protocol Version 3 (POP3): Paradigma Download-and-Delete

**Post Office Protocol Version 3 (POP3 / [RFC 1939](https://www.rfc-editor.org/rfc/rfc1939.html))** adalah protokol lapisan aplikasi sederhana yang digunakan oleh MUA untuk mengunduh pesan email dari server kotak surat menuju komputer lokal:
- **Port Transport:** **TCP Port 110** (teks polos) dan **TCP Port 995** (POP3S terenkripsi TLS).
- **Filosofi Operasional:** Dirancang pada era awal internet ketika pengguna terhubung melalui koneksi dial-up yang mahal dan terputus-putus. Klien terhubung ke server, mengunduh seluruh pesan email baru ke dalam cakram keras lokal komputer, lalu **menghapus pesan tersebut dari server**.
- **Siklus Hidup Sesi POP3:**
  1. *Authorization State:* Klien melakukan otentikasi menggunakan perintah `USER <username>` dan `PASS <password>`.
  2. *Transaction State:* Klien menanyakan status kotak surat (`STAT`), membaca daftar pesan (`LIST`), dan mengunduh konten pesan (`RETR <msg_number>`). Klien menandai pesan yang hendak dihapus dengan perintah `DELE <msg_number>`.
  3. *Update State:* Ketika klien menerbitkan perintah `QUIT`, server secara permanen menghapus seluruh pesan yang telah ditandai `DELE` dari media penyimpanan server dan menutup koneksi TCP.

Kelemahan Fatal POP3 di Era Modern:
Meskipun aplikasi klien modern menyediakan opsi konfigurasi opsional *"Leave a copy of messages on the server"*, POP3 pada hakikatnya adalah protokol satu arah (*one-way retrieval*). POP3 **tidak memiliki kemampuan sinkronisasi status pesan** (seperti status pesan sudah dibaca/belum, pesan dibalas, atau draf) dan tidak mendukung pembuatan folder terpusat di server. Jika seorang pengguna mengunduh email di laptop menggunakan POP3 biasa, email tersebut akan lenyap dan tidak dapat dibaca dari ponsel pintar miliknya.

### 6.4 Internet Message Access Protocol (IMAP): Sinkronisasi Kotak Surat Terpusat

**Internet Message Access Protocol (IMAP / [RFC 3501](https://www.rfc-editor.org/rfc/rfc3501.html) & [RFC 9051](https://www.rfc-editor.org/rfc/rfc9051.html))** dirancang untuk mengatasi seluruh keterbatasan fungsional POP3 dengan mengubah filosofi penanganan surat menjadi **Akses Berbasis Server Terpusat (*Server-Centric Synchronization*)**:
- **Port Transport:** **TCP Port 143** (teks polos dengan opsi STARTTLS) dan **TCP Port 993** (IMAPS terenkripsi SSL/TLS).
- **Filosofi Operasional:** Seluruh pesan email, lampiran, dan struktur hierarki folder (*Inbox, Sent, Archive, Trash*) disimpan dan dikelola secara permanen di server email. Klien email bertindak sebagai penampil (*viewer/cache mirror*).

Keunggulan Arsitektural IMAP:
1. **Sinkronisasi Multi-Perangkat Real-Time:** Tindakan apa pun yang dilakukan pengguna (membaca pesan, menandai bintang, memindahkan email ke subfolder, atau menghapus email) langsung disinkronkan secara dua arah ke server. Seluruh perangkat lain (ponsel, tablet, laptop, dan webmail) akan melihat status kotak surat yang persis identik secara seketika.
2. **Pengunduhan Parsial (*Partial Fetching / Header-Only Download*):** Klien IMAP dapat meminta server hanya mengirimkan daftar header email (pengirim, tanggal, subjek) tanpa mengunduh badan email atau lampiran berukuran besar. Muatan lampiran (misalnya berkas PDF 50 MB) hanya diunduh ketika pengguna secara eksplisit mengklik berkas tersebut, sangat menghemat *bandwidth* pada perangkat mobile.
3. **Pencarian Sisi Server (*Server-Side Search*):** Klien dapat mendelegasikan kueri pencarian teks email yang rumit ke mesin pencari server, menghemat daya komputasi dan memori lokal klien.

### 6.5 Komparasi Menyeluruh dan Alur Transaksi Email End-to-End

| Fitur / Parameter | Simple Mail Transfer Protocol (SMTP) | Post Office Protocol v3 (POP3) | Internet Message Access Protocol (IMAP) |
| :--- | :--- | :--- | :--- |
| **Peran Fungsional** | Pengiriman & Perutean Surat (*Push/Relay*)| Pengambilan Surat ke Lokal (*Pull*)| Sinkronisasi Kotak Surat Terpusat (*Sync*)|
| **Port Standar** | TCP 25 (Relay), TCP 587 (Submission) | TCP 110 (Plain), TCP 995 (POP3S) | TCP 143 (Plain), TCP 993 (IMAPS) |
| **Lokasi Penyimpanan Master**| Antrean server (*Spool*) saat transit| Penyimpanan lokal komputer klien | Penyimpanan terpusat di server mail |
| **Manajemen Folder** | Tidak ada konsep folder | Hanya membaca folder Inbox utama | Hierarki folder multi-level di server |
| **Status Pesan (Flags)** | Tidak ada pelacakan status | Tidak disinkronkan ke server | Sinkronisasi penuh (`\Seen`, `\Flagged`)|
| **Dukungan Multi-Device** | Tidak relevan (Hanya transmisi) | Sangat buruk (Risiko inkonsistensi) | Sangat baik (Didesain untuk multi-perangkat)|
| **Beban Penyimpanan Server**| Sangat rendah (Pesan segera diteruskan)| Sangat rendah (Pesan dihapus berkala)| Tinggi (Membutuhkan kapasitas storage besar)|

```mermaid
sequenceDiagram
    autonumber
    actor Pengirim as Pengirim (MUA)
    participant ServerA as Server Email Asal (MTA A)
    participant DNS as Server DNS
    participant ServerB as Server Email Tujuan (MTA B)
    actor Penerima as Penerima (MUA)

    Note over Pengirim, ServerA: 1. Penyerahan Surat Baru (Submission)
    Pengirim->>ServerA: Koneksi TCP Port 587 (SMTP-AUTH + STARTTLS)
    Pengirim->>ServerA: EHLO, MAIL FROM, RCPT TO, DATA
    ServerA-->>Pengirim: 250 OK: queued as ID#102

    Note over ServerA, DNS: 2. Resolusi Mail Exchanger Domain Tujuan
    ServerA->>DNS: Kueri DNS: MX cisco.com?
    DNS-->>ServerA: Respon DNS: MX 10 inbound.cisco.com (IP: 198.133.219.25)

    Note over ServerA, ServerB: 3. Relai Antarpeladen (Server-to-Server Relay)
    ServerA->>ServerB: Koneksi TCP Port 25 (SMTP Relay)
    ServerA->>ServerB: EHLO, MAIL FROM, RCPT TO, DATA
    ServerB-->>ServerA: 250 Message accepted for delivery
    Note over ServerB: MDA Menyimpan Surat ke Mailbox Akun Budi

    Note over Penerima, ServerB: 4. Sinkronisasi & Pembacaan Kotak Surat
    Penerima->>ServerB: Koneksi TCP Port 993 (IMAPS)
    Penerima->>ServerB: LOGIN, SELECT Inbox, FETCH Headers
    ServerB-->>Penerima: Daftar Surat Baru (Header, Subject, Status)
    Penerima->>ServerB: FETCH Body (Saat Surat Diklik Pengguna)
    ServerB-->>Penerima: Muatan Teks dan Lampiran Surat
```

> [!navigasi] Navigasi Subbab
> ◀️ [[#5. Layanan Transfer dan Berbagi Berkas: FTP, TFTP, dan SMB|Sebelumnya: 5. Layanan Transfer Berkas]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#7. Layanan Web: Anatomi URL, Protokol HTTP, HTTP/2, dan Keamanan HTTPS|Selanjutnya: 7. Layanan Web]]

---

## 7. Layanan Web: Anatomi URL, Protokol HTTP, HTTP/2, dan Keamanan HTTPS

### 7.1 Konsep Hypertext Transfer Protocol (HTTP) vs Hypertext Markup Language (HTML)

Sering terjadi kerancuan konseptual di kalangan mahasiswa antara istilah **HTTP** dan **HTML**:
- **Hypertext Transfer Protocol (HTTP / [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html)):** Adalah protokol komunikasi lapisan aplikasi yang menetapkan aturan, sintaks, format pesan, dan metode bagaimana klien (peramban web) meminta sumber daya web dan bagaimana server web merespon permintaan tersebut melalui jaringan TCP/IP. HTTP adalah pipa pengangkut pesan.
- **Hypertext Markup Language (HTML):** Adalah format bahasa markah standar yang mendefinisikan struktur logis, semantik teks, formulir, dan penyematan tautan multimedia dari dokumen halaman web yang dikirimkan melalui HTTP. Browser membaca kode HTML mentah dan merendernya (*rendering engine*) menjadi antarmuka visual grafis yang dapat diinteraksikan oleh pengguna.

### 7.2 Anatomi Komprehensif Uniform Resource Locator (URL)

Untuk mengidentifikasi dan menemukan sumber daya web secara presisi di internet, digunakan format pengalamatan terpadu **Uniform Resource Locator (URL / [RFC 3986](https://www.rfc-editor.org/rfc/rfc3986.html))**:

![[kdjk-p11-http-url-11.png]]

**Analisis Teknis Diagram — Anatomi Komponen URL (Slide 38):**
- **Dekomposisi Sintaksis:** Diagram membedah contoh URL kompleks: `http://example.com:8080/sounds/?docid=973285&format=mp4#00m00s` menjadi 6 segmen fundamental:
  1. *Scheme / Protocol (`http`):* Menentukan protokol lapisan aplikasi yang digunakan untuk berkomunikasi.
  2. *Domain / Host (`example.com`):* Nama domain FQDN atau alamat IP dari server yang meng-host sumber daya.
  3. *Port Eksplisit (`:8080`):* Nomor port transport TCP non-standar yang dibuka oleh server web (jika tidak ditulis, browser otomatis menggunakan port default: 80 untuk HTTP, 443 untuk HTTPS).
  4. *Path (`/sounds/`):* Jalur hierarkis virtual yang memetakan lokasi sumber daya pada sistem berkas atau router virtual server.
  5. *Query String (`?docid=973285&format=mp4`):* Parameter data dinamis yang diawali karakter tanda tanya (`?`), berupa pasangan kunci-nilai (*key-value pairs*) yang dipisahkan karakter ampersand (`&`), dikirimkan ke skrip backend server untuk pemrosesan dinamis.
  6. *Fragment Identifier (`#00m00s`):* Penanda jangkar internal yang diawali karakter pagar (`#`).
- **Implikasi Jaringan Kritis:** Fragment identifier diproses **sepenuhnya di sisi klien** oleh browser untuk menggulir halaman ke titik waktu atau heading tertentu. Bagian fragmen **tidak pernah dikirimkan** oleh browser di dalam baris permintaan HTTP menuju server.

### 7.3 Siklus Permintaan-Respon, Struktur Header, dan Metode Operasi HTTP

Komunikasi HTTP beroperasi menggunakan siklus **Permintaan-Respon (*Request-Response Cycle*)**:

![[kdjk-p11-http-messages-12.png]]

**Analisis Teknis Diagram — Operasi Pesan HTTP (Slide 39):**
- **Interaksi Sekuensial:** Diagram memperlihatkan komputer klien di sisi kanan mengetikkan URL `http://www.cisco.com/` ke bilah alamat browser. Klien mengirimkan pesan *HTTP Request* menuju *HTTP Server* di sisi kiri, dan server membalas dengan paket data *File Requested (HTML code)*.
- **Struktur Baris Permintaan:** Kotak ungu memperlihatkan dekonstruksi baris permintaan pertama:
  `Host : www.cisco.com`
  `GET /index.html HTTP/1.1`
- **Kesimpulan Teknis:** Setiap transaksi HTTP bersifat *stateless* (tidak menyimpan status sesi secara otomatis antarpermintaan), menuntut penggunaan mekanisme eksternal seperti *Cookies* atau *Authorization Headers* untuk mengelola sesi login pengguna.

Format Pesan HTTP/1.1:
1. **HTTP Request Structure:**
   - *Request Line:* `[Metode] [Request-URI] [Versi_HTTP]\r\n` (Contoh: `GET /index.html HTTP/1.1`).
   - *Request Headers:* Pasangan nama dan nilai (seperti `Host: www.cisco.com`, `User-Agent: Mozilla/5.0`, `Accept: text/html`).
   - *Empty Line (CRLF):* Satu baris kosong pemisah mutlak (`\r\n`).
   - *Optional Message Body:* Memuat data yang dikirim klien (misal data formulir atau payload JSON pada metode POST).
2. **HTTP Response Structure:**
   - *Status Line:* `[Versi_HTTP] [Kode_Status] [Reason_Phrase]\r\n` (Contoh: `HTTP/1.1 200 OK`).
   - *Response Headers:* Metadata server (seperti `Date:`, `Server: Apache`, `Content-Type: text/html`, `Content-Length: 4521`).
   - *Empty Line (CRLF).*
   - *Response Body:* Konten dokumen HTML mentah, citra gambar biner, atau respons data.

Taksonomi Enam Metode HTTP Utama (Slide 39) beserta Karakteristik Keamanan & Idempotensi:

| Metode | Deskripsi Semantik & Operasi | Aman (*Safe*)? | Idempoten (*Idempotent*)? | Skenario Penggunaan Tipikal |
| :---: | :--- | :---: | :---: | :--- |
| **GET** | Meminta representasi dari sumber daya target yang ditentukan oleh URI. | **Ya** | **Ya** | Menampilkan halaman web, mengunduh gambar/dokumen. |
| **POST** | Mengirimkan data entitas ke server untuk diproses oleh sumber daya target. | **Tidak** | **Tidak** | Mengirimkan formulir pendaftaran, memposting komentar, transaksi pembayaran. |
| **PUT** | Membuat atau mengganti representasi target secara menyeluruh dengan muatan baru.| **Tidak** | **Ya** | Memperbarui berkas profil pengguna secara utuh di server basis data. |
| **DELETE** | Menghapus representasi sumber daya target yang ditentukan oleh URI. | **Tidak** | **Ya** | Menghapus berkas dokumen atau membatalkan akun pengguna. |
| **OPTIONS** | Meminta informasi kapabilitas opsi komunikasi dan metode yang didukung server.| **Ya** | **Ya** | Mekanisme *Pre-flight request* pada kebijakan CORS peramban web modern. |
| **CONNECT** | Membangun terowongan dua arah (*tunneling*) menuju server target. | **Tidak** | **Tidak** | Pembentukan terowongan SSL/TLS melalui server HTTP Forward Proxy. |

> [!note] Definisi Safe & Idempotent
> - **Safe (Aman):** Eksekusi metode tersebut tidak mengubah status (*state*) sumber daya pada server (hanya operasi baca / read-only).
> - **Idempotent:** Menjalankan permintaan yang persis sama sebanyak $1$ kali atau $N$ kali berturut-turut akan menghasilkan status akhir sumber daya pada server yang persis identik. Metode POST **tidak idempoten** karena mengklik tombol bayar 2 kali dapat menghasilkan 2 transaksi tagihan terpisah.

### 7.4 Taksonomi Kode Status HTTP

Kode respon numerik 3-digit diklasifikasikan ke dalam 5 kategori berdasarkan digit pertama:

| Kelompok | Kategori Pesan | Makna Arsitektural | Contoh Kode Status Paling Krusial |
| :---: | :--- | :--- | :--- |
| **1xx** | *Informational* | Permintaan telah diterima dan proses sedang berlangsung. | **100 Continue:** Klien harus melanjutkan pengiriman badan permintaan.<br/>**101 Switching Protocols:** Server menyetujui pengalihan ke WebSocket. |
| **2xx** | *Success* | Tindakan yang diminta klien berhasil dipahami dan diterima. | **200 OK:** Permintaan berhasil diselesaikan secara sempurna.<br/>**201 Created:** Sumber daya baru berhasil dibuat di server.<br/>**202 Accepted:** Permintaan diterima untuk diproses, namun pemrosesan belum tuntas (asinkronus). |
| **3xx** | *Redirection* | Klien harus mengambil tindakan lanjutan untuk memenuhi permintaan.| **301 Moved Permanently:** Sumber daya dipindah permanen ke URL baru.<br/>**302 Found:** Pengalihan sementara ke lokasi lain.<br/>**304 Not Modified:** Salinan cache lokal klien masih valid; tidak ada data baru yang dikirim. |
| **4xx** | *Client Error* | Terjadi kesalahan sintaksis atau otorisasi dari pihak klien. | **400 Bad Request:** Sintaks permintaan salah/rusak.<br/>**401 Unauthorized:** Membutuhkan otentikasi login.<br/>**403 Forbidden:** Server memahami permintaan, namun menolak akses (hak akses ditolak).<br/>**404 Not Found:** Server tidak menemukan sumber daya pada URI yang diminta. |
| **5xx** | *Server Error* | Server mengalami kegagalan internal saat memproses permintaan valid.| **500 Internal Server Error:** Terjadi crash/bug pada skrip aplikasi backend server.<br/>**502 Bad Gateway:** Server gateway/proxy menerima respon tidak valid dari server hulu (*upstream*).<br/>**503 Service Unavailable:** Server kelebihan beban (*overloaded*) atau sedang dalam pemeliharaan (*maintenance*). |

### 7.5 Evolusi HTTP/2: Binary Framing Layer, Stream Multiplexing, dan HPACK

Pada standar lama **HTTP/1.1 ([RFC 2616](https://www.rfc-editor.org/rfc/rfc2616.html))**, komunikasi web mengalami kendala performa berat yang disebut **Head-of-Line (HoL) Blocking pada Lapisan Aplikasi**:
- Satu koneksi TCP hanya dapat memproses satu transaksi *Request-Response* dalam satu waktu secara serial.
- Jika sebuah halaman web modern memuat $100$ objek (skrip JS, berkas CSS, gambar), browser terpaksa membuka hingga $6$ koneksi TCP paralel secara simultan ke satu host (*domain sharding*), memicu overhead jabat tangan TCP dan lonjakan konsumsi memori server.

Untuk melipatgandakan performa transmisi web, IETF menetapkan spesifikasi **HTTP/2 ([RFC 7540](https://www.rfc-editor.org/rfc/rfc7540.html) & [RFC 9113](https://www.rfc-editor.org/rfc/rfc9113.html))**:

![[kdjk-p11-http2-multiplexing-13.png]]

**Analisis Teknis Diagram — HTTP/1.1 vs HTTP/2 Multiplexing (Slide 42):**
- **Panel Atas (HTTP/1.1 - Independent Streams / Multi-Connection):** Untuk mengunduh tiga objek (`resource.html`, `resource.png`, `resource.js`), browser terpaksa membuka 3 koneksi TCP terpisah. Setiap koneksi mengalami latensi jabat tangan 3-arah dan mekanisme *slow-start* tersendiri.
- **Panel Bawah (HTTP/2 - Multiplexed Streams / Single TCP Connection):** Ketiga objek dipecah menjadi frame-frame biner kecil yang disisipkan dan dikirimkan secara bersamaan (*interleaved multiplexing*) melintasi **hanya satu koneksi TCP tunggal**.
- **Kesimpulan Teknis:** HTTP/2 melenyapkan kebutuhan membuka banyak koneksi TCP paralel, memangkas latensi RTT jaringan, dan mengoptimalkan pemanfaatan bandwidth secara radikal.

Empat Fitur Kunci HTTP/2:
1. **Binary Framing Layer (Protokol Biner):** HTTP/2 menggantikan format teks ASCII berkarakter pemisah CRLF dengan lapisan pembingkaian biner. Pesan dipecah menjadi frame-frame bertipe (*HEADERS frame, DATA frame, SETTINGS frame*) yang jauh lebih cepat diparsing oleh mesin prosesor dan tidak rentan kesalahan interpretasi spasi.
2. **Stream Multiplexing:** Banyak aliran kueri (*streams*) independen dan berarah ganda dapat berjalan bersamaan melintasi satu soket TCP tanpa saling memblokir. Setiap stream memiliki *Stream ID* unik numerik.
3. **Kompresi Header (HPACK Algorithm / [RFC 7541](https://www.rfc-editor.org/rfc/rfc7541.html)):** Header HTTP yang berulang (seperti User-Agent dan Cookie yang identik di setiap permintaan) dikompresi menggunakan pengkodean Huffman dan tabel indeks kamus bersama (*shared indexing table*), mereduksi ukuran overhead header hingga $>85\%$.
4. **Server PUSH:** Server web dapat secara proaktif mengirimkan sumber daya web (seperti berkas `style.css` dan `app.js`) ke cache browser klien bahkan sebelum klien selesai memparsip dokumen HTML utama dan meminta berkas tersebut.

Model matematis efisiensi pengurangan koneksi transport HTTP/2:

$$\Delta C = C_{\text{HTTP/1.1}} - C_{\text{HTTP/2}} = M - 1$$
$$\eta_{\text{conn}} = \frac{M - 1}{M} \times 100\%$$

*Keterangan Variabel:*
- $\Delta C$ : Pengurangan jumlah koneksi TCP paralel yang harus dibuka dan dikelola oleh sistem operasi.
- $M$ : Jumlah objek web yang diminta secara bersamaan pada satu domain target.
- $\eta_{\text{conn}}$ : Persentase efisiensi penghematan soket koneksi TCP transport.

### 7.6 Mengamankan Web: Arsitektur HTTPS, Enkripsi TLS, dan Negosiasi ALPN

Protokol HTTP biasa mentransmisikan seluruh data dalam bentuk teks biner terbuka tanpa proteksi kriptografis pada **TCP Port 80**. Siapa pun yang berada pada jalur transmisi (seperti penyerang pada Wi-Fi publik, router perantara, atau ISP nakal) dapat melakukan serangan penyadapan (*eavesdropping*), pembajakan sesi (*session hijacking via stolen cookies*), dan injeksi konten (*man-in-the-middle content injection*).

**HTTP Secure (HTTPS / [RFC 2818](https://www.rfc-editor.org/rfc/rfc2818.html))** mengamankan seluruh transaksi web dengan menyisipkan lapisan keamanan **Transport Layer Security (TLS / [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html) untuk TLS 1.3)** tepat di antara lapisan aplikasi HTTP dan lapisan transpor TCP pada **TCP Port 443**.

Tiga Pilar Layanan Keamanan Kriptografis HTTPS:
1. **Kerahasiaan (*Confidentiality*):** Seluruh aliran data permintaan dan respon (termasuk path URL, query string, cookie login, formulir password, dan dokumen HTML) dienkripsi menggunakan algoritma sandi simetris berkecepatan tinggi (seperti **AES-256-GCM** atau **ChaCha20-Poly1305**).
2. **Integritas Data (*Data Integrity*):** Menggunakan kode otentikasi pesan kriptografis (*Message Authentication Code / HMAC atau AEAD*) untuk menjamin paket tidak dimodifikasi, disisipi skrip jahat, atau dirusak selama transit di jaringan.
3. **Otentikasi Identitas Server (*Authentication*):** Server web menyajikan **Sertifikat Digital X.509** yang diterbitkan dan ditandatangani secara kriptografis oleh otoritas sertifikat tepercaya global (*Certificate Authority / CA*). Browser memverifikasi keabsahan rantai kepercayaan (*trust chain*) untuk memastikan pengguna benar-benar terhubung ke server resmi bank atau korporasi yang sah, bukan server palsu penyerang.

Application-Layer Protocol Negotiation (ALPN):
Dalam lingkungan terenkripsi TLS, browser dan server tidak dapat mengetahui apakah pihak lawan mendukung HTTP/1.1 atau HTTP/2 tanpa mendekripsi data. Ekstensi TLS **ALPN (Application-Layer Protocol Negotiation / [RFC 7301](https://www.rfc-editor.org/rfc/rfc7301.html))** memecahkan masalah ini dengan menyematkan daftar protokol aplikasi yang didukung langsung di dalam pesan jabat tangan awal *TLS ClientHello* (misalnya menawarkan string `h2` untuk HTTP/2 dan `http/1.1`). Server memilih `h2` dalam respon *ServerHello*, sehingga begitu jabat tangan TLS tuntas, komunikasi biner HTTP/2 langsung dapat dieksekusi tanpa jeda putaran waktu (*zero additional RTT*).

### 7.7 Praktikum Wireshark: Inspeksi Komparatif Plaintext HTTP vs Terenkripsi HTTPS

Pada praktikum analisis paket (Slide 44), siswa membandingkan karakteristik inspeksi lalu lintas web:
- **Analisis Paket HTTP (Port 80):** Terapkan display filter `http`. Wireshark mampu mendekonstruksi seluruh pohon protokol hingga ke detail terdalam: Request Method (`GET`), Request URI (`/login.php`), Header Cookie, dan respon HTML body terlihat secara terbuka dalam format teks ASCII yang dapat dibaca langsung oleh analis keamanan.
- **Analisis Paket HTTPS (Port 443):** Terapkan display filter `tls` atau `tcp.port == 443`.
  - Tahap awal jabat tangan TLS terlihat: *Client Hello* menyajikan parameter cipher suite dan nama server tujuan melalui ekstensi **Server Name Indication (SNI)** dalam teks terbuka (kecuali jika jaringan mengaktifkan *Encrypted Client Hello / ECH*).
  - Sertifikat digital server (*Certificate*) dapat diinspeksi untuk memverifikasi penerbit CA dan masa berlaku.
  - Begitu pertukaran kunci kriptografis asimetris tuntas (*Change Cipher Spec / Handshake Finished*), seluruh paket berikutnya hanya berlabel **Application Data Protocol: Hypertext Transfer Protocol**. Muatan payload tampak sebagai deretan biner teracak tanpa pola (*ciphertext*). URL path, parameter query, header, dan konten dokumen tidak dapat diurai tanpa memiliki kunci privat (*pre-master secret key*).

> [!navigasi] Navigasi Subbab
> ◀️ [[#6. Arsitektur Layanan Surel: Model Store-and-Forward dan Protokol Inti|Sebelumnya: 6. Arsitektur Layanan Surel]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#8. Integrasi Layanan Jaringan, Skenario End-to-End, dan Metodologi Troubleshooting|Selanjutnya: 8. Integrasi Layanan]]

---

## 8. Integrasi Layanan Jaringan, Skenario End-to-End, dan Metodologi Troubleshooting

### 8.1 Skenario Komprehensif: Dari Bootstrap Host hingga Rendering Web

Untuk memahami keterkaitan organis antarprotokol yang telah dibahas secara terisolasi pada subbab-subbab sebelumnya, perhatikan skenario terpadu berikut: Seorang mahasiswa menyalakan laptop di laboratorium komputer kampus, menyambungkan kabel Ethernet, membuka peramban web, dan mengetikkan alamat `https://portal.kampus.ac.id/login.php`.

Urutan kronologis orkestrasi layanan jaringan:
1. **Fase Inisiasi Lapisan Fisik & Tautan:** Antarmuka Ethernet melakukan negosiasi autonegotiation ($1$ Gbps, Full Duplex) dan mendeteksi tautan aktif (*carrier detect*).
2. **Fase Bootstrap Konfigurasi (DHCP):**
   - Laptop belum memiliki konfigurasi logis. Klien memancarkan `DHCPDISCOVER` broadcast UDP port 67.
   - Router perbatasan (berperan sebagai DHCP Relay Agent atau DHCP Server lokal) membalas dengan `DHCPOFFER`, menawarkan IP `10.120.4.55/24`, Default Gateway `10.120.4.1`, dan DNS Server `10.120.1.10`.
   - Laptop mengirimkan `DHCPREQUEST` broadcast, dan server mengesahkan melalui `DHCPACK`. Laptop menjalankan Gratuitous ARP untuk memastikan tidak ada konflik alamat IP.
3. **Fase Resolusi Nama Domain (DNS):**
   - Browser mengekstrak komponen host FQDN `portal.kampus.ac.id`. Cache lokal browser dan OS kosong.
   - Laptop mengirimkan `DNS Query` (tipe A) ke server DNS lokal `10.120.1.10` via UDP port 53.
   - Server DNS lokal melakukan resolusi (melalui cache otoritatif internal kampus) dan mengembalikan respon `DNS Response: portal.kampus.ac.id IN A 10.120.1.50` (atau IP publik `203.0.113.80` jika portal berada di cloud internet luar).
4. **Fase Penentuan Rute dan Resolusi MAC (ARP & Routing):**
   - Laptop mengeksekusi operasi bitwise AND antara IP tujuan dan subnet mask miliknya (`10.120.4.55 & 255.255.255.0 = 10.120.4.0`). Karena tujuan berada di luar subnet lokal, laptop wajib meneruskan paket ke Default Gateway (`10.120.4.1`).
   - Laptop memancarkan `ARP Request` untuk mencari MAC address dari IP `10.120.4.1`. Gateway membalas dengan `ARP Reply`.
5. **Fase Translasi Sesi Jaringan (PAT / NAT Overload):**
   - Paket melintasi router perbatasan menuju internet publik. Router PAT menulis ulang IP sumber `10.120.4.55` menjadi IP publik *Inside Global* `203.0.113.2`, dan mengubah port sumber efemeral menjadi port unik global pada tabel translasi.
6. **Fase Pembangunan Saluran Aman (TCP & TLS Handshake):**
   - Klien melakukan jabat tangan 3-arah TCP (*SYN $\to$ SYN-ACK $\to$ ACK*) menuju port 443 server portal.
   - Klien dan server mengeksekusi jabat tangan TLS 1.3: memverifikasi sertifikat digital X.509, menyepakati algoritma enkripsi via ALPN (`h2`), dan menghasilkan kunci sesi simetris bersama.
7. **Fase Transaksi Aplikasi Web (HTTP/2):**
   - Klien mengirimkan stream kueri HTTP/2 `HEADERS frame (GET /login.php)` dan `SETTINGS frame` terenkripsi.
   - Server memproses kueri dan mengembalikan respon `HEADERS frame (200 OK)` diikuti rangkaian `DATA frames` yang memuat kode dokumen HTML.
8. **Fase Rendering Dokumen:** Peramban web mengeksekusi *HTML parser*, mengunduh aset gambar dan skrip pendukung melalui stream multiplexing yang sama, lalu menampilkan formulir login secara visual kepada mahasiswa.

```mermaid
flowchart TD
    A["Laptop Dinyalakan & Kabel Terhubung"] --> B["DHCP: Broadcast DORA<br/>(Dapatkan IP, Mask, Gateway, DNS)"]
    B --> C["Ketik URL di Browser<br/>https://portal.kampus.ac.id"]
    C --> D{"Apakah IP Ada di Cache DNS?"}
    D -- "Tidak (Cache Miss)" --> E["DNS Query UDP Port 53<br/>(Resolver Cari Record A)"]
    E --> F["Dapatkan IP Tujuan"]
    D -- "Ya (Cache Hit)" --> F
    F --> G{"Tujuan Satu Subnet?"}
    G -- "Tidak (Luar Subnet)" --> H["ARP Request Default Gateway<br/>(Kirim Paket ke Router)"]
    G -- "Ya" --> I["ARP Request IP Tujuan"]
    H --> J{"Melintasi Router PAT?"}
    J -- "Ya" --> K["PAT: Tulis Ulang IP & Port Sumber<br/>(Catat ke Tabel Translasi)"]
    J -- "Tidak" --> L["Routing Standar"]
    K --> M["TCP Handshake Port 443<br/>(SYN -> SYN-ACK -> ACK)"]
    L --> M
    M --> N["TLS Handshake & ALPN<br/>(Verifikasi Sertifikat & Negosiasi h2)"]
    N --> O["HTTP/2 Stream Multiplexing<br/>(Kirim GET, Terima 200 OK & Data HTML)"]
    O --> P["Browser Render Halaman Web Selesai"]
```

### 8.2 Matriks Diagnostik dan Metodologi Pelacakan Gangguan Sistematis

Sebagai seorang analis keamanan siber (*CyberOps Associate*) atau insinyur jaringan, pendekatan penelusuran gangguan (*troubleshooting*) wajib dilakukan secara ilmiah dan berstruktur piramida dari lapisan terbawah menuju lapisan teratas:

| Gejala Gangguan Jaringan | Lapisan Terdampak | Titik Kegagalan Potensial | Prosedur Diagnostik & Bukti Wireshark | Solusi Tindakan Remediasi |
| :--- | :---: | :--- | :--- | :--- |
| Host memperoleh IP `169.254.x.x` (APIPA). | Network (L3) / DHCP | Server DHCP mati, pool habis, atau router memblokir broadcast DORA. | Wireshark: Klien mengirim `DHCPDISCOVER`, namun tidak pernah ada respon `DHCPOFFER`. | Periksa layanan server DHCP, tambah kapasitas pool, atau konfigurasi `ip helper-address` pada router. |
| Akses via IP sukses, tetapi akses via nama domain gagal total. | Application (L7) / DNS | Konfigurasi IP DNS server salah, port UDP 53 diblokir firewall, atau DNS crash. | Klien mengirim `DNS Query`, respon time-out, atau server membalas dengan respon `RCODE = 3 (NXDOMAIN)`. | Perbaiki konfigurasi DNS pada DHCP option 6, uji via utilitas `nslookup`/`dig`, periksa delegasi NS zona. |
| Koneksi lokal LAN lancar, namun seluruh akses internet putus. | Network (L3) / Routing / NAT | Default gateway salah konfigurasi, link ISP down, atau NAT pool kehabisan port. | Paket keluar tiba di router, namun tabel translasi NAT penuh (*NAT table exhaustion*), atau gateway unreachable. | Periksa rute default (`0.0.0.0/0`), pantau utilisasi tabel PAT, verifikasi masa sewa IP publik ISP. |
| Sesi login FTP sukses, namun perintah `dir`/`ls` atau unduh berkas macet. | Application (L7) / FTP | Klien menggunakan FTP Mode Aktif di balik router NAT/firewall inspeksi. | Wireshark: Kanal kontrol TCP 21 aktif (`230 Login successful`), namun server mengirim `TCP SYN` port 20 yang di-drop klien. | Alihkan konfigurasi klien FTP ke **Mode Pasif (Passive Mode)**, atau buka rentang port pasif pada firewall. |
| Pengguna menerima email baru di PC, namun email hilang di ponsel. | Application (L7) / Email | Aplikasi klien PC dikonfigurasi menggunakan POP3 mode unduh-dan-hapus. | Tidak ada anomali paket; server POP3 mengeksekusi perintah `DELE` saat status update sesi ditutup. | Migrasikan konfigurasi seluruh aplikasi klien dari **POP3 menuju protokol IMAP (Port 993)**. |
| Peramban memunculkan pesan peringatan *"Security Certificate Error"*. | Transport/App (TLS) | Sertifikat kedaluwarsa, nama domain tidak cocok (*CN mismatch*), atau jam sistem PC salah.| Wireshark: *TLS Alert (Level: Fatal, Description: Bad Certificate)* dikirim oleh klien ke server. | Perbarui sertifikat SSL/TLS, sesuaikan jam dan tanggal CMOS komputer klien via protokol NTP. |
| Peramban menampilkan kode status `403 Forbidden`. | Application (L7) / HTTP | Klien tidak memiliki izin akses berkas pada server web (*file permissions*). | Wireshark: Server mengirim respon status line `HTTP/1.1 403 Forbidden`. Ini membuktikan jaringan bawah sehat. | Periksa hak akses direktori (*chmod/chown*), verifikasi otentikasi login, atau periksa konfigurasi web server. |

### 8.3 Pemetaan Komprehensif Slide Modul dan Standar RFC Terkait

Dokumen catatan akademis ini disusun secara komprehensif berdasarkan materi presentasi kuliah resmi Cisco CyberOps Associate v1.0 Modul 10, dengan rujukan silang terhadap standar dokumen **Request for Comments (RFC)** resmi dari IETF:

| Rentang Slide Presentasi | Topik Pembahasan Utama | Rujukan Standar Internet Resmi (RFC IETF) |
| :---: | :--- | :--- |
| **Slide 1 – 3** | Judul Modul, Tujuan Instruksional, dan Taksonomi Layanan | Model Referensi Arsitektur TCP/IP (RFC 1122) |
| **Slide 4 – 7** | Dynamic Host Configuration Protocol (DHCP) & Format DORA | RFC 2131 (DHCPv4), RFC 1542 (BOOTP Relay), RFC 8415 (DHCPv6) |
| **Slide 8 – 19** | Domain Name System (DNS), Format Pesan, DDNS, WHOIS, Lab | RFC 1034 & 1035 (DNS Concepts & Specs), RFC 7766 (DNS over TCP), RFC 6891 (EDNS0), RFC 2136 (DDNS), RFC 3912 (WHOIS) |
| **Slide 20 – 24** | Network Address Translation (NAT) & Port Address Translation (PAT)| RFC 1918 (Private IP Space), RFC 1631 & 3022 (Traditional NAT & PAT) |
| **Slide 25 – 29** | File Transfer and Sharing Services: FTP, TFTP, SMB, Lab | RFC 959 (FTP), RFC 1350 (TFTP), Spesifikasi Protokol Microsoft MS-SMB2 |
| **Slide 30 – 34** | Email Services: Model Store-and-Forward, SMTP, POP3, IMAP | RFC 5321 (SMTP), RFC 1939 (POP3), RFC 3501 & 9051 (IMAPv4) |
| **Slide 35 – 44** | Web Services: URL, Operasi HTTP, Status Codes, HTTP/2, HTTPS, Lab | RFC 3986 (URI/URL), RFC 9110 (HTTP Semantics), RFC 9113 (HTTP/2), RFC 8446 (TLS 1.3), RFC 7301 (ALPN) |
| **Slide 45 – 48** | Ringkasan Modul dan Evaluasi Akhir | CyberOps Associate v1.0 Module 10 Summary |

> [!navigasi] Navigasi Subbab
> ◀️ [[#7. Layanan Web: Anatomi URL, Protokol HTTP, HTTP/2, dan Keamanan HTTPS|Sebelumnya: 7. Layanan Web]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kdjk/p11

Apa fungsi fundamental utama dari layanan DHCPv4 dalam jaringan komputer?::Mengotomatiskan penetapan parameter konfigurasi jaringan kepada host (alamat IP, subnet mask, default gateway, DNS server) untuk jangka waktu masa sewa tertentu.

Sebutkan secara berurutan empat tahapan pesan pertukaran konfigurasi awal pada DHCP!::DHCPDISCOVER, DHCPOFFER, DHCPREQUEST, dan DHCPACK (disingkat DORA).

Apa perbedaan peran teknis antara pesan DHCPOFFER dan DHCPACK?::DHCPOFFER adalah penawaran sewa alamat cadangan sementara dari server, sedangkan DHCPACK adalah pengesahan komitmen hukum final yang mengikat alamat IP di basis data sewa dan mengaktifkannya pada klien.

Apa peran penting field giaddr (Gateway IP Address) pada header DHCPv4?::Mencatat alamat IP antarmuka router yang menjalankan fungsi DHCP Relay Agent agar server DHCP terpusat mengetahui dari subnet mana klien berasal.

Berapa nilai timer T1 dan T2 pada siklus masa sewa DHCP (RFC 2131)?::$T_1 = 0.50 \times T_{\text{lease}}$ (pembaruan sewa secara unicast ke server asal) dan $T_2 = 0.875 \times T_{\text{lease}}$ (pengikatan ulang darurat secara broadcast ke seluruh server).

Apa perbedaan mendasar antara Recursive Query dan Iterative Query pada proses resolusi DNS?
?
1. **Recursive Query:** Klien (stub resolver) meminta server DNS lokal untuk mencarikan jawaban tuntas hingga selesai; beban pencarian sepenuhnya ditanggung oleh resolver lokal.
2. **Iterative Query:** Server DNS lokal menelusuri hierarki pendelegasian secara mandiri dari Root $\to$ TLD $\to$ Authoritative Server, di mana setiap server yang ditanya mengembalikan alamat referensi server berikutnya jika belum memegang jawaban langsung.

Jelaskan fungsi dari Truncation Flag (TC bit) pada header paket DNS fixed 12-byte!::Menandakan bahwa ukuran data respon melebihi batas 512 byte pada UDP klasik, menginstruksikan klien untuk mengulang kueri menggunakan protokol transport TCP port 53.

Apa koreksi ilmiah terhadap pernyataan slide bahwa kueri DNS di atas 512 byte menggunakan Dynamic DNS (DDNS)?::Pernyataan tersebut salah kaprah; ukuran kueri di atas 512 byte ditangani oleh TCP port 53 atau ekstensi EDNS0, sedangkan DDNS berfungsi memperbarui Resource Record secara otomatis saat IP host dinamis berubah.

Definisikan perbedaan antara Inside Local IP dan Inside Global IP dalam arsitektur NAT Cisco!::Inside Local adalah alamat IP privat asli yang dikonfigurasikan pada host internal di dalam LAN, sedangkan Inside Global adalah alamat IP publik sah yang dialokasikan router untuk merepresentasikan host internal ke internet luar.

Bagaimana mekanisme Port Address Translation (PAT / NAT Overload) membedakan ribuan sesi yang menggunakan satu alamat IP publik yang sama?::PAT menambahkan nomor port sumber unik lapisan transpor (TCP/UDP ephemeral port) atau ICMP Query ID ke dalam tabel translasi status untuk memetakan paket balasan ke host privat asal.

Mengapa FTP Mode Aktif sering mengalami kegagalan transmisi data ketika klien berada di balik firewall atau router NAT?
?
1. Klien membuka koneksi kontrol ke port 21, lalu memberitahu server port efemeral miliknya melalui perintah `PORT`.
2. Server secara aktif menginisiasi koneksi data dari port 20 menuju port klien tersebut (*inbound connection*).
3. Firewall/NAT klien memblokir paket masuk tersebut karena dianggap lalu lintas intrusi yang tidak diminta (*unsolicited traffic*). Solusinya adalah menggunakan FTP Mode Pasif (`PASV`).

Apa perbedaan mendasar antara paradigma penanganan surat POP3 dan IMAP?
?
1. **POP3 (Download-and-Delete):** Mengunduh pesan ke penyimpanan lokal klien dan menghapusnya dari server; tidak mendukung sinkronisasi status baca atau folder lintas perangkat.
2. **IMAP (Server-Centric Synchronization):** Pesan dan hierarki folder disimpan permanen di server; seluruh perubahan disinkronkan secara dua arah dan real-time ke seluruh perangkat pengguna.

Apakah segmen Fragment Identifier (#anchor) pada URL dikirimkan ke server web dalam baris permintaan HTTP?::Tidak; fragmen hanya diproses di sisi klien oleh peramban web untuk navigasi internal halaman dan tidak pernah dikirimkan ke server.

Sebutkan 4 fitur revolusioner pada protokol HTTP/2 yang membedakannya dari HTTP/1.1!
?
1. **Binary Framing Layer:** Menggantikan teks ASCII polos dengan frame biner terstruktur.
2. **Stream Multiplexing:** Menjalankan banyak kueri independen secara paralel melintasi satu soket TCP tunggal.
3. **Kompresi Header HPACK:** Mereduksi overhead transmisi header yang berulang.
4. **Server PUSH:** Server secara proaktif mengirimkan aset sebelum diminta eksplisit oleh klien.

Dalam arsitektur HTTPS, protokol apa yang menegosiasikan penggunaan HTTP/2 sebelum saluran data terbuka?::Ekstensi TLS yang disebut ==Application-Layer Protocol Negotiation (ALPN)==.

> [!navigasi] Navigasi Subbab
> ◀️ [[#8. Integrasi Layanan Jaringan, Skenario End-to-End, dan Metodologi Troubleshooting|Sebelumnya: 8. Integrasi Layanan]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 📝 Latihan Soal Evaluasi Bab]]

---

## 📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Dinamika Protokol DHCP)
Sebuah laptop baru terhubung ke jaringan kabel gedung perkuliahan. Laptop memancarkan paket `DHCPDISCOVER` dan menerima dua buah respon `DHCPOFFER` dari Server DHCP-A dan Server DHCP-B yang berada pada jaringan yang sama. Setelah laptop memancarkan paket `DHCPREQUEST`, laptop menerima respon `DHCPNAK` dari Server DHCP-B dan `DHCPACK` dari Server DHCP-A. Manakah pernyataan teknis yang paling tepat menggambarkan kondisi laptop tersebut?

A. Laptop mengalami tabrakan alamat IP (*IP conflict*) dan kartu jaringan otomatis dimatikan (*shutdown*).  
B. Laptop sah menggunakan konfigurasi dari Server DHCP-A karena `DHCPACK` mengonfirmasi sewa, sedangkan `DHCPNAK` Server B diabaikan karena Server B bukan server terpilih.  
C. Laptop wajib membatalkan seluruh konfigurasi dan mengulang proses penemuan dari tahap `DHCPDISCOVER` karena menerima paket `DHCPNAK`.  
D. Laptop mengabaikan kedua server dan mengalokasikan alamat IP statis secara otomatis melalui APIPA (`169.254.0.0/16`).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: B.** Laptop sah menggunakan konfigurasi dari Server DHCP-A.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Pada fase `DHCPREQUEST`, klien menyertakan opsi **Server Identifier** yang menunjuk Server A sebagai pihak terpilih. Server B melihat bahwa tawarannya tidak dipilih, namun jika Server B keliru merespon atau menganggap kueri klien tidak valid untuk pool miliknya sehingga mengeluarkan `DHCPNAK`, klien yang telah menerima `DHCPACK` yang valid dari server terpilih (Server A) akan mengikat parameter dari Server A tersebut. Klien hanya membatalkan sewa dan mengulang ke status INIT (`DHCPDISCOVER`) jika server terpilih yang menerbitkan penolakan `DHCPNAK`.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena deteksi konflik IP dilakukan melalui *Gratuitous ARP* setelah menerima ACK, bukan ditentukan oleh NAK server non-terpilih.
> - Opsi C adalah jebakan umum: NAK hanya memicu restart jika berasal dari server yang dituju dalam pesan Request.
> - Opsi D salah karena APIPA hanya digunakan jika tidak ada server DHCP sama sekali yang merespon setelah batas waktu timeout tercapai.

---

### Soal 2 (Konseptual: Mekanisme Batas Ukuran Pesan DNS)
Sebuah workstation mengirimkan kueri DNS untuk domain korporat yang menerapkan teknologi DNSSEC dengan puluhan record kunci kriptografis TXT dan RRSIG. Paket respon yang diterima oleh workstation memiliki ukuran $1.280$ byte, dengan bit flag `TC` bernilai `1` pada header DNS. Berdasarkan standar protokol DNS resmi (RFC 1035 dan RFC 7766), tindakan teknis apa yang dilakukan oleh resolver klien?

A. Klien mengaktifkan protokol Dynamic DNS (DDNS) untuk meminta pembaruan alamat IP baru.  
B. Klien membuang paket tersebut dan melaporkan kesalahan `RCODE = 1 (Format Error)`.  
C. Klien segera membuka koneksi transport berbasis TCP pada port 53 ke server DNS untuk mengulang kueri dan mengambil respon lengkap.  
D. Klien memotong data respon menjadi blok 512 byte dan memproses record yang berhasil diterima saja.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: C.** Klien segera membuka koneksi transport berbasis TCP pada port 53.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Standar DNS klasik membatasi ukuran muatan datagram UDP maksimal sebesar $512$ byte. Jika respon melebihi batas tersebut, server memotong muatan data dan menyetel **Truncation Flag (`TC = 1`)** pada header fixed 12-byte. Sesuai RFC 7766, klien yang mendeteksi flag `TC = 1` diwajibkan untuk menginisiasi koneksi **TCP Port 53** ke server DNS tersebut, karena TCP mendukung transmisi segmen data berukuran besar tanpa batas 512 byte dengan jaminan keutuhan data.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A adalah distractor yang menguji pemahaman terhadap miskonsepsi pada slide 15 Cisco (yang keliru mengaitkan batas 512 byte dengan DDNS). DDNS berfungsi memperbarui data zona, bukan mengatasi keterbatasan ukuran transport.
> - Opsi B salah karena flag TC bukan indikasi kerusakan format paket.
> - Opsi D salah karena data yang terpotong tidak dapat diverifikasi integritas kriptografisnya.

---

### Soal 3 (Konseptual: Komparasi Protokol Surel)
Seorang staf eksekutif perusahaan mengeluhkan bahwa ketika ia membaca email baru melalui laptopnya di kantor, email tersebut ditandai telah dibaca. Namun ketika ia membuka aplikasi email di ponsel pintarnya saat perjalanan, email tersebut masih berstatus *belum dibaca (unread)*, dan draf surat penting yang ia buat di laptop tidak muncul di ponselnya. Berdasarkan arsitektur protokol email, apa penyebab mendasar permasalahan tersebut?

A. Server email pengirim menggunakan protokol SMTP port 25 yang tidak mendukung sinkronisasi status.  
B. Aplikasi email pada ponsel atau laptop dikonfigurasi menggunakan protokol POP3 alih-alih protokol IMAP.  
C. Router perbatasan kantor memblokir port TCP 587 sehingga email tidak terdistribusi ke cloud.  
D. Server DNS lokal gagal menyelesaikan Resource Record MX dari penyedia layanan email.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: B.** Aplikasi dikonfigurasi menggunakan protokol POP3 alih-alih IMAP.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Protokol POP3 dirancang sebagai mekanisme penarikan surat satu arah (*download-and-delete/retain*) yang berorientasi pada penyimpanan lokal satu perangkat (*client-side storage*). POP3 tidak memiliki arsitektur untuk menyinkronkan status penanda pesan (*flags* seperti `\Seen`) maupun struktur folder/draf ke server. Sebaliknya, **IMAP (Port 143/993)** menyimpan seluruh pesan, status baca, dan folder draf secara terpusat di server mail, sehingga perubahan di laptop akan disinkronkan secara real-time ke ponsel pintar.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah karena SMTP hanya bertugas mendorong surat dari pengirim ke server, bukan mengelola kotak surat pengguna akhir.
> - Opsi C salah karena port 587 digunakan untuk pengiriman surat keluar (*submission*), bukan pembacaan inbox.
> - Opsi D salah karena surat telah berhasil sampai di inbox laptop, membuktikan resolusi MX telah sukses.

---

### Soal 4 (Konseptual: Semantik Metode HTTP dan Kode Status)
Sebuah aplikasi web perbankan menerima permintaan transaksi transfer dana dari nasabah. Server menerima data formulir, melakukan validasi awal, memasukkan instruksi transaksi tersebut ke dalam antrean pemrosesan kluster perbankan (*message broker*), namun eksekusi debet rekening sesungguhnya masih menunggu giliran pemrosesan dalam beberapa detik ke depan. Metode HTTP apa yang wajib digunakan oleh browser dan kode status HTTP apa yang paling tepat dikembalikan oleh server?

A. Metode `GET` dengan kode status `200 OK`.  
B. Metode `PUT` dengan kode status `201 Created`.  
C. Metode `POST` dengan kode status `202 Accepted`.  
D. Metode `OPTIONS` dengan kode status `100 Continue`.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: C.** Metode `POST` dengan kode status `202 Accepted`.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **Analisis Metode:** Operasi transfer dana adalah operasi yang **tidak aman (*unsafe*)** dan **tidak idempoten (*non-idempotent*)** karena pengulangan pengiriman data yang sama akan menghasilkan mutasi perubahan dana yang berbeda. Metode yang wajib digunakan untuk pemrosesan entitas data baru yang tidak idempoten adalah **`POST`**.
> - **Analisis Kode Status:** Karena pemrosesan transfer belum selesai saat respon HTTP dikirimkan (masih mengantre di backend), server tidak boleh mengembalikan kode 200 OK (yang mengindikasikan penyelesaian tuntas). Kode status standar untuk permintaan yang telah diterima dan disahkan untuk diproses namun eksekusinya belum tuntas adalah **`202 Accepted`**.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A salah fatal: `GET` bersifat aman dan idempoten, jika digunakan untuk transfer dana akan menyebabkan data sensitif terekspos di URL dan rentan dieksekusi berulang kali oleh pre-fetching browser.
> - Opsi B salah karena `PUT` bersifat idempoten dan `201 Created` mensyaratkan sumber daya baru telah selesai dibuat seketika.
> - Opsi D salah karena `OPTIONS` hanya menanyakan kapabilitas server dan `100 Continue` adalah respon sementara sebelum badan data dikirim.

---

### Soal 5 (Hitungan & Tracing: Kapasitas Pool DHCP dan Timer Sewa)
Sebuah server DHCP melayani subnet laboratorium komputer dengan alokasi blok jaringan `192.168.100.0/24`. Administrator mengonfigurasi pool dinamis dengan mengecualikan (*excluding*) alamat `192.168.100.1` hingga `192.168.100.30` untuk antarmuka router, switch, dan printer jaringan, serta mengecualikan alamat broadcast. Administrator juga menetapkan $15$ reservasi alamat statis berbasis MAC address di dalam pool. Durasi masa sewa (*lease time*) dikonfigurasi sebesar $8$ jam.
1. Hitung total kapasitas pool efektif ($P$) dan berapa alamat IP yang tersedia ($A$) jika saat ini terdapat $140$ host yang sedang memiliki sewa aktif ($L$) dan $2$ alamat terdeteksi konflik ARP ($D$)!
2. Jika sebuah workstation menerima paket `DHCPACK` tepat pada pukul **08:15:00 WIB**, hitung secara presisi titik waktu workstation tersebut mulai mengirimkan kueri unicast pembaruan sewa ($T_1$), titik waktu kueri broadcast darurat ($T_2$), dan titik waktu alamat IP kedaluwarsa ($T_{\text{expire}}$) jika server tidak merespon!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> 1. Kapasitas Pool Efektif $P = \mathbf{224}$ alamat; Alamat IP Tersedia $A = \mathbf{67}$ alamat.
> 2. $T_1 = \mathbf{12:15:00\text{ WIB}}$; $T_2 = \mathbf{15:15:00\text{ WIB}}$; $T_{\text{expire}} = \mathbf{16:15:00\text{ WIB}}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Menghitung Ukuran Pool Efektif ($P$):**
>    - Subnet `/24` memiliki total $256$ alamat ($0 - 255$).
>    - Alamat network: `.0` ($1$ alamat).
>    - Alamat broadcast: `.255` ($1$ alamat).
>    - Alamat yang dikecualikan: `.1` s/d `.30` ($30$ alamat).
>    $$P = 256 - 1 (\text{net}) - 1 (\text{bcast}) - 30 (\text{excluded}) = 224 \text{ alamat pool}$$
> 
> 2. **Menghitung Alamat Tersedia ($A$):**
>    Formula matematis: $A = P - (L + R + D)$
>    - Sewa aktif: $L = 140$
>    - Reservasi statis: $R = 15$
>    - Konflik: $D = 2$
>    $$A = 224 - (140 + 15 + 2) = 224 - 157 = \mathbf{67 \text{ alamat tersedia}}$$
> 
> 3. **Menghitung Titik Waktu Timer ($T_{\text{lease}} = 8 \text{ jam} = 480 \text{ menit}$):**
>    - Waktu awal $T_{\text{ack}} = \text{08:15:00 WIB}$.
>    - **Timer $T_1$ (Renewal - 50% Lease):**
>      $$\Delta T_1 = 0.50 \times 8 \text{ jam} = 4 \text{ jam}$$
>      $$T_1 = \text{08:15:00} + 04:00:00 = \mathbf{12:15:00\text{ WIB}}$$
>    - **Timer $T_2$ (Rebind - 87.5% Lease):**
>      $$\Delta T_2 = 0.875 \times 8 \text{ jam} = 7 \text{ jam}$$
>      $$T_2 = \text{08:15:00} + 07:00:00 = \mathbf{15:15:00\text{ WIB}}$$
>    - **Timer $T_{\text{expire}}$ (Expiration - 100% Lease):**
>      $$T_{\text{expire}} = \text{08:15:00} + 08:00:00 = \mathbf{16:15:00\text{ WIB}}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> Mahasiswa sering lupa memperhitungkan bahwa reservasi statis ($R$) mengurangi kapasitas pool dinamis bebas, atau salah menghitung timer $T_2$ dengan mengalikan $87.5\%$ dari sisa waktu (seharusnya dari total masa sewa awal).

---

### Soal 6 (Hitungan & Tracing: Tabel Translasi PAT dan Kapasitas Sesi)
Sebuah perusahaan memiliki alokasi NAT Pool yang terdiri atas $N_{\text{IP}} = 2$ alamat IPv4 publik sah: `203.0.113.10` dan `203.0.113.11`. Router perbatasan menerapkan PAT (*NAT Overload*) dengan rentang port efemeral dinamis yang dialokasikan dari nomor port $10.000$ hingga $65.000$.
Tabel translasi PAT saat ini mencatat entri aktif berikut:
- **Baris 1:** Protokol TCP, Inside Local `192.168.1.50:49200`, Inside Global `203.0.113.10:10001`, Outside Local `198.51.100.25:443`, Outside Global `198.51.100.25:443`.
- **Baris 2:** Protokol TCP, Inside Local `192.168.1.51:49200`, Inside Global `203.0.113.10:10002`, Outside Local `198.51.100.25:443`, Outside Global `198.51.100.25:443`.

1. Sebuah paket balasan dari server web tiba di antarmuka luar router dengan header: `IP Sumber: 198.51.100.25`, `IP Tujuan: 203.0.113.10`, `Port Sumber TCP: 443`, `Port Tujuan TCP: 10002`. Tentukan ke alamat IP dan port mana router meneruskan paket tersebut ke jaringan lokal!
2. Hitung batas kapasitas sesi konkuren teoritis maksimum ($S_{\max}$) yang dapat ditampung oleh router PAT tersebut jika seluruh port dalam rentang konfigurasi dialokasikan penuh untuk protokol TCP!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> 1. Diteruskan ke host internal: **`192.168.1.51:49200`**.
> 2. Kapasitas maksimum $S_{\max} = \mathbf{110.002\text{ sesi konkuren}}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Tracing Paket Masuk (Inbound Translation):**
>    - Router memeriksa *Destination IP* (`203.0.113.10`) dan *Destination Port* (`10002`).
>    - Router mencocokkan nilai tersebut pada kolom *Inside Global* di tabel PAT.
>    - Pasangan `203.0.113.10:10002` cocok dengan **Baris 2**.
>    - Baris 2 menunjuk ke *Inside Local* `192.168.1.51:49200`.
>    - Router menulis ulang IP tujuan menjadi `192.168.1.51`, port tujuan menjadi `49200`, menghitung ulang TCP & IP Checksum, lalu meneruskan frame ke switch LAN.
> 
> 2. **Menghitung Kapasitas Sesi Konkuren Maksimum ($S_{\max}$):**
>    - Jumlah IP publik dalam pool: $N_{\text{IP}} = 2$.
>    - Rentang port per IP: dari $10.000$ hingga $65.000$ inklusif.
>      $$P_{\text{ports\_per\_IP}} = 65.000 - 10.000 + 1 = 55.001 \text{ port}$$
>    - Formula: $S_{\max} = N_{\text{IP}} \times P_{\text{ports\_per\_IP}}$
>      $$S_{\max} = 2 \times 55.001 = \mathbf{110.002 \text{ sesi konkuren}}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> Meskipun kedua host lokal (`.50` dan `.51`) memiliki port sumber lokal yang persis identik (`49200`), router PAT membedakannya melalui alokasi port global yang berbeda (`10001` vs `10002`). Kesalahan hitungan rentang port sering terjadi jika mahasiswa lupa menambahkan $+1$ pada interval inklusif ($65.000 - 10.000 = 55.000$ adalah salah, yang benar $55.001$).

---

### Soal 7 (Hitungan & Tracing: Peluruhan TTL DNS Caching)
Authoritative DNS Server untuk domain `akademik.itb.ac.id` menerbitkan Resource Record tipe A dengan konfigurasi TTL awal sebesar $T_{\text{initial}} = 600$ detik ($10$ menit):
`akademik.itb.ac.id.  600  IN  A  167.205.10.25`

Kronologi kejadian:
- **Pukul 09:00:00 WIB:** Mahasiswa A mengeksekusi kueri DNS untuk `akademik.itb.ac.id`. Resolver DNS ISP mengalami *cache miss*, melakukan kueri iteratif ke authoritative server, menyimpan record ke cache lokal, dan merespon Mahasiswa A.
- **Pukul 09:06:40 WIB:** Mahasiswa B mengirimkan kueri DNS identik untuk `akademik.itb.ac.id` ke server DNS ISP yang sama.
- **Pukul 09:12:00 WIB:** Mahasiswa C mengirimkan kueri DNS identik untuk `akademik.itb.ac.id` ke server DNS ISP yang sama.

1. Tentukan nilai TTL yang tercantum pada paket respon DNS yang diterima Mahasiswa B, dan jelaskan apakah server DNS ISP melakukan kueri iteratif keluar ke internet untuk melayani Mahasiswa B!
2. Jelaskan apa yang terjadi saat kueri Mahasiswa C tiba pada pukul 09:12:00 WIB!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. Respon Mahasiswa B: TTL $= \mathbf{200\text{ detik}}$; Server DNS ISP **tidak melakukan kueri keluar (*Cache Hit*)**.
> 2. Pada kueri Mahasiswa C: Record cache telah **kedaluwarsa (*Cache Expired / Evicted*)**, sehingga server DNS ISP **wajib mengulang kueri keluar ke Authoritative Server**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Kueri Mahasiswa B (09:06:40 WIB):**
>    - Waktu awal record masuk cache: $t_{\text{cached}} = \text{09:00:00}$.
>    - Selang waktu berlalu ($\Delta t$):
>      $$\Delta t = \text{09:06:40} - \text{09:00:00} = 6 \text{ menit } 40 \text{ detik} = (6 \times 60) + 40 = 400 \text{ detik}$$
>    - Sisa TTL:
>      $$T_{\text{remaining}} = T_{\text{initial}} - \Delta t = 600 - 400 = \mathbf{200 \text{ detik}}$$
>    - Karena $T_{\text{remaining}} > 0$, terjadi peristiwa **Cache Hit**. Server DNS ISP langsung menjawab kueri Mahasiswa B menggunakan data memori lokal dengan menyertakan nilai TTL sisa ($200$ detik) tanpa membebani internet luar.
> 
> 2. **Analisis Kueri Mahasiswa C (09:12:00 WIB):**
>    - Selang waktu berlalu ($\Delta t$):
>      $$\Delta t = \text{09:12:00} - \text{09:00:00} = 12 \text{ menit} = 720 \text{ detik}$$
>    - Karena $\Delta t = 720 > T_{\text{initial}} = 600$, sisa TTL bernilai $\le 0$.
>    - Terjadi peristiwa **Cache Miss / Eviction**: Record lama telah dihapus dari memori resolver. Server DNS ISP wajib menginisiasi kueri baru ke server otoritatif `itb.ac.id`, mendapatkan record baru dengan TTL segar ($600$ detik), menyimpannya kembali ke cache, dan menyerahkannya ke Mahasiswa C.
> 
> **Analisis Jebakan & Opsi Lain:**
> Jebakan umum adalah mengira server DNS mengembalikan nilai TTL awal yang statis ($600$ detik) kepada klien kedua. Server DNS yang patuh terhadap standar RFC wajib mengembalikan nilai TTL yang telah meluruh (*decayed TTL*) agar resolver hilir tidak menyimpan cache melebihi batas waktu yang diizinkan otoritas domain.

---

### Soal 8 (Hitungan & Tracing: URL Parsing dan Waktu Transfer TFTP)
Diberikan URL transmisi konfigurasi perangkat jaringan:
`tftp://admin.router.net:6969/firmware/c2900-universalk9-mz.SPA.157-3.M3.bin`

Ukuran berkas citra firmware tersebut adalah $S_{\text{file}} = 33.554.432$ byte ($32$ MB). Jaringan pengunduhan memiliki karakteristik Round-Trip Time $\text{RTT} = 2$ ms ($0.002$ detik), waktu transmisi per paket diabaikan karena bandwidth gigabit tinggi, dan rata-rata waktu pemrosesan disk/stack I/O per blok adalah $T_{\text{proc}} = 0.5$ ms ($0.0005$ detik).
1. Dekonstruksi seluruh komponen URL di atas (Skema, Host, Port Eksplisit, dan Path Berkas)!
2. Hitung berapa jumlah blok data TFTP ($N_{\text{blocks}}$) yang terbentuk jika TFTP menggunakan ukuran blok standar RFC 1350 ($512$ byte per blok)!
3. Hitung estimasi total waktu transmisi pengunduhan berkas firmware tersebut hingga tuntas berdasarkan model Stop-and-Wait Lockstep ARQ!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> 1. Dekonstruksi URL: Skema $= \mathbf{tftp}$; Host $= \mathbf{admin.router.net}$; Port $= \mathbf{6969}$; Path $= \mathbf{/firmware/c2900-universalk9-mz.SPA.157-3.M3.bin}$.
> 2. Jumlah blok data: $N_{\text{blocks}} = \mathbf{65.536\text{ blok}}$.
> 3. Total waktu transmisi: $T_{\text{transfer}} \approx \mathbf{196.61\text{ detik}} \approx \mathbf{3.28\text{ menit}}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Dekomposisi URL:**
>    - Skema / Protokol: `tftp`
>    - Host FQDN: `admin.router.net`
>    - Port Layanan: `6969` (Port eksplisit non-standar, menggantikan port default UDP 69).
>    - Path File: `/firmware/c2900-universalk9-mz.SPA.157-3.M3.bin` (Tidak memiliki query string maupun fragment).
> 
> 2. **Menghitung Jumlah Blok ($N_{\text{blocks}}$):**
>    Standar TFTP menetapkan ukuran payload maksimal per blok data adalah $512$ byte:
>    $$N_{\text{blocks}} = \left\lceil \frac{S_{\text{file}}}{512} \right\rceil = \frac{33.554.432}{512} = \mathbf{65.536 \text{ blok}}$$
>    *(Catatan teknis: Karena panjang berkas kelipatan tepat 512, TFTP akan mengirimkan 1 blok tambahan berukuran 0 byte di akhir sebagai penanda EOF, sehingga total $65.537$ blok; untuk kalkulasi matematis waktu transmisi utama digunakan $65.536$ blok).*
> 
> 3. **Menghitung Waktu Transmisi Model Stop-and-Wait ARQ:**
>    Pada TFTP, setiap blok data wajib menunggu konfirmasi ACK sebelum blok berikutnya dikirim. Waktu per siklus blok:
>    $$T_{\text{block}} = \text{RTT} + 2 T_{\text{proc}} = 0.002 \text{ s} + (2 \times 0.0005 \text{ s}) = 0.003 \text{ detik}$$
>    Total waktu transfer:
>    $$T_{\text{transfer}} = N_{\text{blocks}} \times T_{\text{block}} = 65.536 \times 0.003 \text{ s} = \mathbf{196.608 \text{ detik}} \approx \mathbf{3\text{ menit } 16.6\text{ detik}}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> Angka ini membuktikan kelemahan fatal arsitektur TFTP klasik: meskipun bandwidth jaringan sangat besar, mekanisme *lockstep stop-and-wait* menghasilkan transfer berkas $32$ MB memakan waktu $>3$ menit akibat latensi RTT. Hal inilah yang mendorong standarisasi opsi *TFTP Blocksize Extension (RFC 2348)* dan *Windowsize Extension (RFC 7440)* di industri.

---

### Soal 9 (Kasus & Desain: Arsitektur Transfer Berkas Terisolasi dan Kolaborasi)
Sebuah perguruan tinggi sedang merancang infrastruktur laboratorium komputasi baru dengan dua kebutuhan sistem yang bertolak belakang:
- **Kebutuhan A:** Sebanyak $80$ unit komputer desktop laboratorium tanpa cakram keras fisik (*diskless thin-client*) harus melakukan proses booting sistem operasi Linux secara bersamaan setiap pagi melintasi jaringan VLAN praktikum lokal yang terisolasi.
- **Kebutuhan B:** Para dosen dan asisten praktikum memerlukan direktori penyimpanan bersama untuk mengoreksi laporan tugas mahasiswa, di mana berkas dapat dibuka, diedit sebagian, dan disimpan kembali secara langsung menggunakan aplikasi pengolah kata di sistem operasi Windows tanpa perlu mengunduh dan mengunggah berkas secara berulang, serta wajib dilindungi otentikasi akun Active Directory.

Rancanglah rekomendasi protokol transfer berkas yang paling tepat untuk masing-masing kebutuhan (A dan B), evaluasi arsitektur transport dan keamanannya, serta jelaskan apa resiko kritis jika Kebutuhan B dipaksakan menggunakan protokol dari Kebutuhan A!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> - Kebutuhan A: Menggunakan **TFTP (Trivial File Transfer Protocol)** melalui mekanisme PXE Boot di atas UDP Port 69.
> - Kebutuhan B: Menggunakan **SMB 3.x (Server Message Block)** di atas TCP Port 445 terintegrasi dengan Active Directory.
> 
> **Langkah Pengerjaan & Analisis Desain Arsitektur:**
> 1. **Rasionalisasi Desain Kebutuhan A (Diskless Booting):**
>    - Saat komputer tanpa harddisk menyala, kartu jaringan mengeksekusi instruksi dari ROM chip berbasis **PXE (Preboot Execution Environment)**.
>    - Firmware PXE memiliki keterbatasan ruang memori yang ekstrem (hanya beberapa kilobyte stack memori), sehingga tidak mampu menjalankan stack protokol TCP yang kompleks atau mekanisme negosiasi SSL/TLS.
>    - **TFTP** sangat ideal karena implementasi kodenya sangat ringkas, berjalan di atas UDP nir-koneksi, dan beroperasi pada VLAN praktikum lokal yang terisolasi secara fisik/logis sehingga ketiadaan otentikasi/enkripsi tidak menjadi celah keamanan.
> 
> 2. **Rasionalisasi Desain Kebutuhan B (Kolaborasi Dokumen):**
>    - Kebutuhan manipulasi berkas langsung di sisi server (*in-place partial read/write*) secara native didukung oleh **SMB**.
>    - SMB menyediakan fitur *file locking* (mencegah tabrakan saat dua asisten membuka berkas laporan yang sama), mendukung integrasi otentikasi terpusat berbasis Kerberos pada Windows Active Directory, serta dialek **SMB 3.1.1** mengamankan data dengan enkripsi *AES-128-GCM*.
> 
> 3. **Analisis Risiko Jika Kebutuhan B Menggunakan Protokol Kebutuhan A (TFTP):**
>    - *Risiko Keamanan Ekstrem:* TFTP tidak memiliki modul otentikasi (siapa pun di jaringan dapat mengunduh atau menimpa berkas laporan tugas tanpa jejak/log audit).
>    - *Ketidakmampuan Fungsional:* TFTP hanya mampu memindahkan berkas utuh (*stream transfer*). Pengguna terpaksa mengunduh seluruh dokumen ke RAM lokal, mengedit, lalu mengunggahnya kembali; tidak ada dukungan penguncian berkas (*file locking*) yang dapat memicu korupsi data (*data corruption*) jika dua orang mengedit bersamaan.

---

### Soal 10 (Kasus & Desain: Troubleshooting Komprehensif Web Server di Balik PAT & DDNS)
Sebuah perusahaan rintisan (*startup*) menempatkan server aplikasi internal beralamat IP privat `192.168.1.100` di kantor operasional. Kantor tersebut menggunakan koneksi internet broadband dengan $1$ alamat IP publik dinamis yang berubah sewaktu-waktu dari ISP.
Untuk mempublikasikan server agar dapat diakses oleh publik luar, arsitek jaringan menerapkan konfigurasi berikut:
1. Mendaftarkan domain `api.startup.co.id` pada penyedia **Dynamic DNS (DDNS)**, di mana router kantor secara berkala memperbarui record A domain tersebut ke IP publik ISP.
2. Mengonfigurasi **Port Forwarding (Static PAT)** pada router kantor: memetakan paket masuk TCP Port `443` pada antarmuka publik luar menuju IP privat `192.168.1.100` Port `443`.
3. Memasang sertifikat SSL/TLS resmi pada server aplikasi web.

Namun saat pengujian, muncul dua kendala:
- **Kasus 1:** Pengguna dari internet luar berhasil mengakses `https://api.startup.co.id`, namun para karyawan kantor yang terhubung ke jaringan Wi-Fi lokal internal kantor gagal mengakses alamat tersebut dengan pesan kesalahan *"Connection Timed Out"*, meskipun akses menggunakan IP lokal `https://192.168.1.100` berhasil sempurna.
- **Kasus 2:** Setelah ISP melakukan pembaruan jaringan dan mengubah alamat IP publik kantor, seluruh pengguna luar tiba-tiba tidak dapat mengakses server selama hampir $15$ menit, padahal agen DDNS pada router kantor telah sukses mengirimkan notifikasi pembaruan alamat IP baru ke penyedia DDNS.

Analisislah akar masalah teknis dari kedua kasus tersebut secara ilmiah, dan berikan solusi arsitektural yang permanen!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> - Kasus 1 disebabkan oleh ketiadaan fitur **NAT Hairpinning (NAT Loopback)** pada router kantor. Solusi: Mengaktifkan NAT Loopback pada router, atau menerapkan **Split-Horizon DNS**.
> - Kasus 2 disebabkan oleh **DNS Caching Time-to-Live (TTL)** pada resolver ISP pengguna luar. Solusi: Menurunkan nilai TTL record DNS ke angka rendah ($60$ detik).
> 
> **Langkah Pengerjaan & Analisis Pemecahan Masalah:**
> 1. **Analisis Akar Masalah Kasus 1 (Kegagalan Akses Klien Internal via FQDN):**
>    - Ketika karyawan di LAN mengetikkan `api.startup.co.id`, DNS mengembalikan alamat IP publik kantor.
>    - Klien LAN mengirimkan paket dengan IP Sumber: `192.168.1.50` dan IP Tujuan: `IP_Publik_Kantor`.
>    - Router menerima paket dari antarmuka dalam (*Inside*) menuju alamat antarmuka luarnya sendiri (*Outside*). Router standar tidak mengizinkan paket keluar dari LAN lalu berputar kembali masuk ke LAN (*hairpin*) tanpa aturan translasi ganda.
>    - Akibatnya, paket di-drop atau server membalas langsung ke IP lokal klien sehingga klien menolak paket balasan karena mengharapkan balasan dari IP publik (*TCP session mismatch*).
>    - **Solusi Arsitektural:**
>      - *Opsi 1 (NAT Hairpinning):* Mengonfigurasi router agar melakukan translasi alamat sumber dan tujuan secara simultan untuk paket LAN yang menuju ke IP publik luar.
>      - *Opsi 2 (Split-Horizon DNS - Praktik Terbaik Enterprise):* Mengonfigurasi server DNS internal lokal agar memetakan `api.startup.co.id` langsung ke IP privat `192.168.1.100` untuk kueri yang berasal dari dalam kantor, sementara DNS publik tetap memetakan ke IP publik luar.
> 
> 2. **Analisis Akar Masalah Kasus 2 (Jeda Akses 15 Menit Pasca-Perubahan IP DDNS):**
>    - Meskipun agen DDNS router berhasil memperbarui basis data server otoritatif DDNS dalam beberapa detik, resolver DNS milik ISP para pengguna internet luar telah menyimpan record IP lama di dalam memori cache mereka.
>    - Resolver ISP tidak akan meminta data baru ke server DDNS sampai masa berlakunya (**Time-to-Live / TTL**) habis. Jika TTL record A disetel sebesar $900$ detik ($15$ menit), pengguna luar akan terus diarahkan ke alamat IP lama ISP yang sudah mati selama $15$ menit tersebut.
>    - **Solusi Arsitektural:**
>      - Menyetel nilai TTL record DNS pada dashboard penyedia DDNS ke angka yang sangat rendah (misalnya $60$ detik). Hal ini memaksa resolver ISP di seluruh dunia untuk memperbarui cache pemetaan setiap $1$ menit, meminimalkan waktu henti (*downtime*) saat terjadi pergantian IP publik dinamis.

> [!navigasi] Navigasi Subbab
> ◀️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P11: Layanan Jaringan dan Protokol Aplikasi Internet</b>"]

    Root --> B1["<b>1. Kerangka Layanan & Klien-Server</b>"]
    Root --> B2["<b>2. Konfigurasi Dinamis (DHCP)</b>"]
    Root --> B3["<b>3. Sistem Resolusi Nama (DNS)</b>"]
    Root --> B4["<b>4. Translasi Alamat & Port (NAT/PAT)</b>"]
    Root --> B5["<b>5. Transfer Berkas (FTP/TFTP/SMB)</b>"]
    Root --> B6["<b>6. Arsitektur Surel (SMTP/POP3/IMAP)</b>"]
    Root --> B7["<b>7. Protokol Web (HTTP/HTTP2/HTTPS)</b>"]
    Root --> B8["<b>8. Integrasi & Troubleshooting</b>"]

    %% Cabang 1: Kerangka Layanan
    B1 --> B1_1["<b>Lapisan Aplikasi TCP/IP</b><br/>- Menggabungkan Layer 5, 6, 7 OSI<br/>- Berinteraksi langsung dengan proses software"]
    B1 --> B1_2["<b>Model Asimetris Klien-Server</b><br/>- Server listening pasif pada well-known port<br/>- Klien aktif inisiasi dari ephemeral port"]
    B1 --> B1_3["<b>Taksonomi Transport & Port</b><br/>- Pemetaan TCP/UDP untuk integritas vs latensi<br/>- Keterkaitan mutlak dengan fondasi subnet P10"]

    %% Cabang 2: DHCP
    B2 --> B2_1["<b>Konsep Pool & Masa Sewa</b><br/>- Alokasi IP dinamis terkontrol via pool<br/>- Timer sewa T1 (50% unicast) dan T2 (87.5% broadcast)"]
    B2 --> B2_2["<b>Empat Langkah DORA & Relay</b><br/>- Discover -> Offer -> Request -> Acknowledge<br/>- DHCP Relay Agent melintasi batas router via giaddr"]
    B2 --> B2_3["<b>Header BOOTP & Opsi TLV</b><br/>- Struktur tetap 236B dengan field XID dan chaddr<br/>- DHCP Options bawa mask, gateway, DNS, lease time"]

    %% Cabang 3: DNS
    B3 --> B3_1["<b>Hierarki Terdistribusi Global</b><br/>- Pohon domain terbalik: Root -> TLD -> SLD -> Host<br/>- FQDN absolut diakhiri karakter titik root"]
    B3 --> B3_2["<b>Resolusi Rekursif vs Iteratif</b><br/>- Kueri rekursif klien ke resolver lokal<br/>- Kueri iteratif resolver ke server otoritatif bertingkat"]
    B3 --> B3_3["<b>Format Pesan & DDNS/WHOIS</b><br/>- Header 12B dengan flag QR, AA, TC, RD, RA<br/>- DDNS untuk update IP dinamis; WHOIS/RDAP untuk forensik"]

    %% Cabang 4: NAT & PAT
    B4 --> B4_1["<b>RFC 1918 & Stub Network</b><br/>- Alamat privat: 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16<br/>- Border router menengahi LAN dengan internet publik"]
    B4 --> B4_2["<b>Empat Kuadran Alamat Cisco</b><br/>- Inside Local (privat) vs Inside Global (publik)<br/>- Outside Local vs Outside Global target internet"]
    B4 --> B4_3["<b>PAT Overload & Batas Sesi</b><br/>- Multiplexing ribuan host ke 1 IP via ephemeral port<br/>- Rewriting header IP/port dan rekalkulasi checksum"]

    %% Cabang 5: Transfer Berkas
    B5 --> B5_1["<b>FTP Dual-Channel</b><br/>- TCP 21 untuk kontrol perintah, TCP 20/efemeral untuk data<br/>- Mode Pasif (PASV) ramah firewall/NAT"]
    B5 --> B5_2["<b>TFTP Stop-and-Wait Lockstep</b><br/>- Berjalan ringan di atas UDP port 69<br/>- Blok 512B untuk PXE boot dan firmware router"]
    B5 --> B5_3["<b>SMB Akses Sumber Daya</b><br/>- Operasi in-place berkas, printer, dan IPC via TCP 445<br/>- Dialek modern SMB 3.x terenkripsi AES-128-GCM"]

    %% Cabang 6: Surel
    B6 --> B6_1["<b>Paradigma Store-and-Forward</b><br/>- Komunikasi asinkronus MUA, MTA, dan MDA<br/>- Pemisahan tegas protokol push dari protokol pull"]
    B6 --> B6_2["<b>SMTP Relay Antar-Server</b><br/>- Transmisi pendorong via TCP 25 dan 587 submission<br/>- Resolusi MX record dan penanganan antrean NDR"]
    B6 --> B6_3["<b>POP3 vs IMAP</b><br/>- POP3: Download-and-delete berorientasi 1 perangkat<br/>- IMAP: Sinkronisasi kotak surat terpusat multi-perangkat"]

    %% Cabang 7: Web
    B7 --> B7_1["<b>Anatomi URL & Semantik HTTP</b><br/>- Dekonstruksi scheme, host, port, path, query, fragmen<br/>- Metode GET, POST, PUT, DELETE serta taksonomi status 1xx-5xx"]
    B7 --> B7_2["<b>Evolusi HTTP/2</b><br/>- Binary framing layer lenyapkan parsing teks ASCII<br/>- Stream multiplexing atasi HoL blocking dalam 1 koneksi TCP"]
    B7 --> B7_3["<b>Keamanan HTTPS & TLS</b><br/>- Enkripsi, integritas data, dan otentikasi X.509 CA di port 443<br/>- Ekstensi ALPN negosiasikan protokol aplikasi dalam handshake"]

    %% Cabang 8: Integrasi & Troubleshooting
    B8 --> B8_1["<b>Skenario End-to-End</b><br/>- Orkestrasi: DORA -> DNS -> ARP -> PAT -> TLS -> Web<br/>- Ketergantungan struktural rantai protokol"]
    B8 --> B8_2["<b>Metodologi Diagnostik Piramida</b><br/>- Pelacakan berurutan dari L1 hingga L7 aplikasi<br/>- Inspeksi bukti paket Wireshark: DHCP NAK, DNS TC, HTTP 403"]
```

---

> [!navigasi] Navigasi Materi
> ◀️ [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Sebelumnya: Latihan Soal Evaluasi Bab]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[KDJK|Halaman Utama Mata Kuliah]]
