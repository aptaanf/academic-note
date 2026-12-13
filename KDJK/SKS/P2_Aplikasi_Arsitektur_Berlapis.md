---
title: "SKS P2: Aplikasi dan Arsitektur Berlapis"
course: "KDJK"
tags:
  - course/kdjk
  - type/sks
  - semester-5
---

# ⚡ SKS P2: Aplikasi dan Arsitektur Berlapis

> [!info] Peta Kilat Pertemuan 2
> Modul ini membedah prinsip perancangan modular jaringan: diawali dengan pemisahan fungsi (**layering**) dan dekonstruksi **Model 7-Lapis OSI** (PDU, SDU, SAP, 4 primitif layanan) vs **Arsitektur Jam Pasir TCP/IP**. Pembahasan berlanjut ke pengalamatan 3 tingkat (Domain, IP 32-bit, MAC 48-bit) dan penelusuran paket (**perubahan header MAC per hop vs keabadian IP end-to-end**). Modul kemudian membedah siklus pemanggilan **Berkeley Sockets API** (TCP stream vs UDP datagram), protokol aplikasi inti (**FTP dua koneksi, HTTP stateless/cookie/persistent**), serta utilitas diagnostik (**Ping ICMP Echo & Traceroute TTL**).
> ⏱ **Estimasi waktu baca total:** ±22 menit.

> [!important] 10 Hal Wajib Hafal Pertemuan 2
> 1. **Relasi Enkapsulasi Formal:** $n\text{-PDU} = \text{Header}_n \mathbin{\Vert} n\text{-SDU} \mathbin{\Vert} \text{Trailer}_n$. Muatan data murni lapisan atas adalah SDU bagi lapisan di bawahnya.
> 2. **Empat Primitif Layanan:** `Request` (minta layanan), `Indication` (beri tahu pihak tujuan), `Response` (tanggapan tujuan), `Confirm` (konfirmasi kembali ke peminta).
> 3. **Hierarki 7-Lapis OSI:** Physical (bit), Data Link (frame), Network (packet), Transport (segment/datagram), Session, Presentation, Application. Lapisan 1–3 ada di setiap router (*hop-by-hop*); Lapisan 4–7 hanya ada di host (*end-to-end*).
> 4. **Arsitektur Jam Pasir TCP/IP:** IP adalah leher sempit (*narrow waist*) pemersatu seluruh ragam aplikasi atas dan teknologi fisik bawah.
> 5. **Pengalamatan 3 Tingkat:** Nama Domain (manusia) $\to$ Alamat IP 32-bit (perutean global) $\to$ Alamat MAC 48-bit (transmisi fisik lokal, 24-bit OUI pabrikan + 24-bit serial).
> 6. **Perilaku Header pada Router:** Saat melintasi router, **Alamat MAC berubah di setiap hop**, tetapi **Alamat IP Sumber dan Tujuan tetap abadi** dari ujung ke ujung.
> 7. **Demultiplexing Tag:** Port (Lapisan Transport), Protocol ID pada header IP (`0x06` = TCP, `0x11` = UDP), EtherType pada frame Ethernet (`0x0800` = IPv4, `0x0806` = ARP).
> 8. **Siklus Socket TCP:** Server: `socket()` $\to$ `bind()` $\to$ `listen()` $\to$ `accept()` (blocking). Klien: `socket()` $\to$ `connect()` (memicu SYN 3-way handshake).
> 9. **FTP Dua Koneksi TCP:** Koneksi Kontrol (**Port 21**, permanen sepanjang sesi) vs Koneksi Data (**Port 20 / dinamis**, fana/ditutup setiap kali transfer berkas selesai).
> 10. **Mekanisme Traceroute:** Mengirim paket dengan nilai **TTL bertahap** ($1, 2, 3\dots$). Router membuang paket saat $\text{TTL} = 0$ dan membalas dengan pesan **ICMP Type 11 (Time Exceeded)**.

---

## 🟡 1.1 Kompleksitas Mesin & Rasionalitas Pemisahan Lapisan  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Komunikasi komputer terlalu kompleks untuk arsitektur monolitik. **Pemisahan lapisan (*layering*)** membagi fungsi menjadi modul independen: lapisan ke-$n$ menyediakan **layanan** bagi lapisan di atasnya menggunakan **protokol** untuk berkoordinasi dengan entitas selevel.

Detail lengkap: [[KDJK#1.1 Kompleksitas Komunikasi Mesin dan Rasionalitas Pemisahan Lapisan (Layering)|baca versi asli]]

---

## 🟡 1.2 Studi Kasus Web Browsing End-to-End Walkthrough  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Tiga fase berantai saat membuka URL web:
> 1. **Resolusi DNS (UDP Port 53):** Menerjemahkan nama host alfabetis ke IP 32-bit.
> 2. **TCP Three-Way Handshake (Port 80):** Klien (port efemeral) dan server bertukar `SYN` $\to$ `SYN-ACK` $\to$ `ACK`.
> 3. **Pertukaran HTTP:** Klien mengirim `GET /`, server merespons `200 OK` berisi kode HTML.

Detail lengkap: [[KDJK#1.2 Studi Kasus Aplikasi Penjelajahan Web (Web Browsing End-to-End Walkthrough)|baca versi asli]]

---

## 🟡 1.3 Definisi Formal Protokol Komunikasi  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> **Protokol** adalah himpunan aturan baku interaksi antar-entitas komputasi dengan 3 dimensi wajib:
> - **Sintaksis (*Syntax*):** Format dan struktur biner pesan (tata letak field header).
> - **Semantik (*Semantics*):** Makna dari setiap bit informasi dan aksi kontrol yang harus dieksekusi.
> - **Pewaktuan (*Timing*):** Urutan sekuensial pertukaran pesan dan kendali laju.

> [!question]- Cek Pemahaman
> 1. Sebutkan dan jelaskan secara ringkas 3 elemen kunci dari suatu protokol komunikasi!
> > [!success]- Jawaban
> > **Sintaksis** (format/struktur pesan), **Semantik** (arti informasi dan tindakan reaksi mesin), serta **Pewaktuan** (urutan kirim dan penyesuaian kecepatan).

Detail lengkap: [[KDJK#1.3 Definisi Formal Protokol Komunikasi|baca versi asli]]

---

## 🟡 1.4 Lapisan-Lapisan Inti: Aplikasi, Transport, Jaringan  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> - **Aplikasi:** Protokol tingkat program pengguna (HTTP, DNS, SMTP).
> - **Transport:** Komunikasi ujung-ke-ujung proses-ke-proses menggunakan **Nomor Port** (TCP, UDP).
> - **Jaringan:** Komunikasi simpul-ke-simpul host-to-host melintasi router menggunakan **Alamat IP**.

Detail lengkap: [[KDJK#1.4 Lapisan-Lapisan Inti: Aplikasi, Transport, dan Jaringan|baca versi asli]]

---

## 🟡 1.5 Interaksi Proses HTTP di Atas TCP  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Aplikasi web menganggap komunikasi berlangsung peer-to-peer. Realitas fisiknya: pesan HTTP diserahkan ke soket TCP lokal, dipecah menjadi segmen berurutan, dan dialirkan transparan melintasi Internet.

Detail lengkap: [[KDJK#1.5 Interaksi Proses Klien-Server HTTP di Atas Lapisan Transport TCP|baca versi asli]]

---

## 🟡 1.6 Arsitektur DNS: Basis Data Terdistribusi  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> DNS adalah pohon terdistribusi global: Klien $\to$ **Local Name Server (Cache)** $\to$ **13 Root Servers** $\to$ **TLD Server** (`.com`/`.id`) $\to$ **Authoritative Name Server** (pemegang record resmi). Menghilangkan titik kegagalan tunggal (*SPoF*).

Detail lengkap: [[KDJK#1.6 Arsitektur Sistem Penamaan Domain (DNS): Basis Data Terdistribusi|baca versi asli]]

---

## 🟡 1.7 Karakteristik UDP: Datagram Ringan  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> DNS memilih **UDP** karena: nirkoneksi (nol RTT setup delay), header sangat ringkas (**hanya 8 byte** dibanding TCP 20 byte), dan transaksi kueri/jawaban muat dalam 1 datagram mandiri ($< 512$ byte).

Detail lengkap: [[KDJK#1.7 Karakteristik Protokol Transport UDP: Datagram Ringan Tanpa Garansi|baca versi asli]]

---

## 🟢 1.8 Sintesis Hubungan Berlapis
> [!abstract] Inti (TL;DR)
> Dependensi tumpukan: HTTP di atas TCP; DNS di atas UDP; TCP dan UDP keduanya di atas IP.

---

## ⚪ 2.1 Latar Belakang Historis OSI
> [!abstract] Inti (1 Baris)
> ISO merumuskan standar terbuka OSI (1970-an) untuk mengatasi fragmentasi jaringan proprietari tertutup antar-vendor (IBM SNA, DECnet).

---

## 🔴 2.2 Taksonomi Lengkap 7 Lapisan OSI  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Tujuh lapisan ISO/OSI: **Physical, Data Link, Network, Transport, Session, Presentation, Application**. Lapisan 1–3 ada di setiap router perantara (*hop-by-hop*); Lapisan 4–7 murni berjalan di host ujung (*end-to-end*).

| No | Lapisan OSI | PDU | Fungsi Utama & Cakupan | Sifat Keterlibatan |
| :---: | :--- | :--- | :--- | :---: |
| **7** | **Application** | Data | Antarmuka pengguna dan program jaringan (HTTP, DNS) | **End-to-End** (Host saja) |
| **6** | **Presentation** | Data | Konversi sintaks, kompresi, enkripsi (diserap ke App pada TCP/IP) | **End-to-End** |
| **5** | **Session** | Data | Pengelolaan dialog sesi, checkpoint pemulihan (diserap ke App) | **End-to-End** |
| **4** | **Transport** | Segment / Datagram | Komunikasi proses-ke-proses, port, kendali aliran/error (TCP, UDP) | **End-to-End** |
| **3** | **Network** | Packet | Pengalamatan logis (IP), perutean (*routing*), penerusan (*forwarding*) | **Hop-by-Hop** (Router & Host) |
| **2** | **Data Link** | Frame | Framing, MAC address, deteksi error (CRC), kontrol media kabel | **Hop-by-Hop** |
| **1** | **Physical** | Bit | Transmisi bit mentah sinyal listrik/cahaya, voltase, konektor | **Hop-by-Hop** |

> [!tip] Jembatan Keledai
> *(Bantuan mengingat, bukan dari catatan)*
> Dari Lapis 1 ke 7: **P**lease **D**o **N**ot **T**hrow **S**ausage **P**izza **A**way (Physical, Data link, Network, Transport, Session, Presentation, Application).

> [!question]- Cek Pemahaman
> 1. Manakah lapisan OSI yang dieksekusi oleh router perantara di inti jaringan?
> > [!success]- Jawaban
> > Hanya **Lapisan 1 (Physical), Lapisan 2 (Data Link), dan Lapisan 3 (Network)**. Lapisan 4 hingga 7 bersifat *end-to-end* dan transparan bagi router.
> 2. Mengapa Lapisan Sesi dan Presentasi tidak ditemukan sebagai lapisan terpisah pada tumpukan TCP/IP?
> > [!success]- Jawaban
> > Karena fungsinya terlalu spesifik sehingga diserap langsung ke dalam Lapisan Aplikasi (misal: TLS/HTTPS dikelola langsung oleh browser/pustaka aplikasi).

Detail lengkap: [[KDJK#2.2 Taksonomi Lengkap Tujuh Lapisan OSI (The 7-Layer Hierarchy)|baca versi asli]]

---

## 🔴 2.3 Mekanisme Enkapsulasi & Dekapsulasi  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Data turun tumpukan protokol: tiap lapisan menambahkan **Header** (dan **Trailer** pada Data Link). Data naik: tiap lapisan mencopot header miliknya.

```
App Layer:       [AH | Data Aplikasi]
Transport:       [TH | AH | Data Aplikasi]                          -> Segment
Network:         [NH | TH | AH | Data Aplikasi]                     -> Packet
Data Link:       [DH | NH | TH | AH | Data Aplikasi | CRC Trailer]  -> Frame
Physical:        01101001011001...                                  -> Bits
```

> [!important] Rumus Pembentukan PDU
> $$n\text{-PDU} = \text{Header}_n \mathbin{\Vert} n\text{-SDU} \mathbin{\Vert} \text{Trailer}_n$$
> - $n\text{-SDU}$: Blok data murni kiriman dari lapisan $(n+1)$.
> - $n\text{-PDU}$: Paket data terstruktur lengkap lapisan $n$.

> [!question]- Cek Pemahaman
> 1. Apa perbedaan antara PDU Lapisan Jaringan dan PDU Lapisan Data Link?
> > [!success]- Jawaban
> > PDU Lapisan Jaringan adalah **Packet** (berisi Header IP + payload); PDU Lapisan Data Link adalah **Frame** (membungkus paket dengan Header MAC di depan dan Trailer CRC/FCS di belakang).

Detail lengkap: [[KDJK#2.3 Mekanisme Enkapsulasi: Header, Muatan Data (Payload), dan Trailer (FCS/CRC)|baca versi asli]]

---

## 🟡 2.4 Protokol Peer, Entitas Lapisan, dan PDU  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Komunikasi horizontal antar-entitas selevel disebut **Protokol Peer** menggunakan unit **PDU**. Interaksi horizontal ini terjadi secara semu (*virtual*) melalui saluran fisik vertikal lokal.

Detail lengkap: [[KDJK#2.4 Pandangan Terpadu OSI: Protokol Peer, Entitas Lapisan, dan PDU|baca versi asli]]

---

## 🔴 2.5 SAP (Service Access Point) dan SDU  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> **SAP** adalah antarmuka loket/pintu logis tempat lapisan $n$ menawarkan jasanya ke lapisan $(n+1)$. Data yang diserahkan melintasi SAP disebut **SDU**.

- **SAP (*Service Access Point*):** Alamat loket interaksi vertikal.
  - Pada TCP/IP: **Nomor Port** adalah SAP lapisan transport bagi aplikasi; **Protocol ID** adalah SAP lapisan IP bagi protokol transport.
- **SDU (*Service Data Unit*):** Muatan data murni yang diserahkan melintasi SAP:
  $$(n-1)\text{-SDU} = n\text{-PDU}$$

> [!question]- Cek Pemahaman
> 1. Nyatakan hubungan kesetaraan antara PDU lapisan transport dan SDU lapisan jaringan!
> > [!success]- Jawaban
> > Segmen TCP ($4\text{-PDU}$) yang diserahkan menuruni tumpukan protokol menjadi muatan murni ($3\text{-SDU}$) bagi lapisan jaringan IP.

Detail lengkap: [[KDJK#2.5 Titik Akses Layanan (SAP) dan Unit Data Layanan (SDU)|baca versi asli]]

---

## 🔴 2.6 Primitif Interaksi Antar-Lapisan  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Empat transaksi pemanggilan fungsi vertikal: **Request** $\to$ **Indication** $\to$ **Response** $\to$ **Confirm**.

```mermaid
sequenceDiagram
    autonumber
    participant U1 as Pengguna Layanan A (N+1)
    participant P1 as Penyedia Layanan A (N)
    participant P2 as Penyedia Layanan B (N)
    participant U2 as Pengguna Layanan B (N+1)
    
    U1->>P1: 1. Request
    P1->>P2: [Transmisi Paket Jaringan]
    P2->>U2: 2. Indication
    U2->>P2: 3. Response
    P2->>P1: [Transmisi Paket Balasan]
    P1->>U1: 4. Confirm
```

> [!question]- Cek Pemahaman
> 1. Primitif manakah yang dipanggil oleh penyedia layanan penerima untuk memberi tahu entitas atasnya bahwa ada permintaan koneksi masuk?
> > [!success]- Jawaban
> > Primitif **Indication**.

Detail lengkap: [[KDJK#2.6 Primitif Interaksi Antar-Lapisan: Request, Indication, Response, Confirm|baca versi asli]]

---

## 🔴 2.7 Layanan Connection-Oriented vs Connectionless  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Connection-oriented memiliki 3 fase (Setup $\to$ Data $\to$ Teardown) dan terurut; Connectionless mentransfer paket mandiri seketika tanpa jaminan. Paradigma tiap lapisan bersifat **independen**!

- **Independensi Paradigma Antar-Lapisan:**
  - Protokol berorientasi koneksi (**TCP**) berjalan sukses di atas jaringan nirkoneksi (**IP**).
  - Protokol nirkoneksi (**IP**) dapat berjalan di atas jaringan sirkuit virtual (**ATM**).

> [!question]- Cek Pemahaman
> 1. Apakah suatu protokol lapisan atas yang *connection-oriented* wajib berjalan di atas lapisan bawah yang juga *connection-oriented*? Berikan contohnya!
> > [!success]- Jawaban
> > **Tidak wajib.** Contohnya TCP bersifat *connection-oriented*, namun beroperasi di atas protokol IP yang bersifat murni *connectionless*.

Detail lengkap: [[KDJK#2.7 Layanan Berorientasi Koneksi vs Nirkoneksi|baca versi asli]]

---

## 🟡 2.8 Segmentasi dan Rekonstruksi (Segmentation & Reassembly)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Jika ukuran SDU melebihi batas fisik **MTU (*Maximum Transmission Unit*)** lapisan bawah (misal 1500 byte di Ethernet), lapisan pemroses memecahnya menjadi beberapa PDU berfragmen bernomor urut dan menyatukannya kembali di tujuan.

Detail lengkap: [[KDJK#2.8 Segmentasi dan Rekonstruksi (Segmentation & Reassembly)|baca versi asli]]

---

## 🔴 2.9 Multiplexing & Demultiplexing Antar-Lapisan  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Penerima memilah aliran data bersama (*demuxing*) menggunakan **Tag/ID pengenal** unik pada setiap header protokol.

| Lapisan Protokol | Field Penanda (*Tag / ID*) | Contoh Nilai Standar |
| :--- | :--- | :--- |
| **Transport Layer** | **Port Number (16-bit)** | Port 80 (HTTP), Port 443 (HTTPS), Port 53 (DNS) |
| **Network Layer (IP)** | **Protocol Field (8-bit)** | `0x06` / 6 = **TCP**, `0x11` / 17 = **UDP**, `0x01` = **ICMP** |
| **Data Link (Ethernet)**| **EtherType (16-bit)** | `0x0800` = **IPv4**, `0x0806` = **ARP**, `0x86DD` = **IPv6** |

> [!question]- Cek Pemahaman
> 1. Bagaimana lapisan IP mengetahui apakah muatan paketnya harus diserahkan ke TCP atau UDP?
> > [!success]- Jawaban
> > Melalui field **Protocol** pada header IP (jika bernilai `6` diserahkan ke TCP; jika `17` diserahkan ke UDP).

Detail lengkap: [[KDJK#2.9 Multiplexing dan Demultiplexing Antar-Lapisan Berbasis Tag Identifikasi|baca versi asli]]

---

## 🟢 3.1 Filosofi Internetworking & 🟡 3.2 IP Forwarding
> [!abstract] Inti (TL;DR)
> Internet menghubungkan jaringan heterogen via router. Router mengevaluasi alamat IP tujuan dan meneruskan paket secara **hop-by-hop** melintasi antarmuka yang tepat.

---

## 🟡 3.3 Arsitektur Jam Pasir (The Hourglass Architecture)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Model jam pasir TCP/IP: Bagian atas lebar (banyak aplikasi), leher atas (TCP & UDP), **leher sempit sentral (*narrow waist*) hanya ada Internet Protocol (IP)**, bagian dasar melebar (ratusan teknologi kabel/nirkabel fisik). Semua data di Internet wajib menjadi paket IP!

Detail lengkap: [[KDJK#3.3 Arsitektur Jam Pasir Tumpukan Protokol TCP/IP (The Hourglass Architecture)|baca versi asli]]

---

## 🔴 3.4 Skema Pengalamatan Tiga Tingkat  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Tiga format identitas: Nama Domain (simbolis), Alamat IP 32-bit (logis hierarkis), dan Alamat MAC 48-bit (fisik heksadesimal).

1. **Internet Domain Name:** Format teks ramah manusia (contoh: `www.ipb.ac.id`), diterjemahkan oleh DNS.
2. **Alamat IP Logis (IPv4):** 32-bit (4 oktet desimal bertitik, misal `128.100.11.13`), terdiri atas **Net ID** (perutean global) dan **Host ID** (komputer lokal). Diterjemahkan ke MAC oleh **ARP**.
3. **Alamat MAC Fisik (Lapisan 2):** 48-bit (6 oktet heksadesimal, misal `00:90:27:96:b8:07`).
   - **24-bit Pertama:** **OUI (*Organizationally Unique Identifier*)** kode vendor dari IEEE (misal `00:90:27` untuk Intel).
   - **24-bit Kedua:** Nomor seri unik dari pabrik.

> [!question]- Cek Pemahaman
> 1. Apa perbedaan peran mendasar antara Alamat IP dan Alamat MAC?
> > [!success]- Jawaban
> > Alamat IP digunakan untuk perutean global antar-jaringan yang berbeda (tidak berubah end-to-end); Alamat MAC digunakan untuk pengalamatan fisik lokal di dalam satu media kabel/segmen yang sama (berubah di setiap hop router).

Detail lengkap: [[KDJK#3.4 Skema Pengalamatan Tiga Tingkat: Nama Domain, IP Logis, dan MAC Fisik|baca versi asli]]

---

## 🟡 3.6 Penelusuran Paket: Intra-LAN  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Jika Net ID tujuan sama dengan pengirim, pengirim tahu host ada di kabel yang sama. Pengirim memeriksa tabel ARP lokal, lalu membungkus paket IP langsung ke frame Ethernet dengan MAC tujuan host target. **Router tidak terlibat!**

Detail lengkap: [[KDJK#3.6 Penelusuran Paket 1: Pengiriman Intra-LAN (Workstation ke Server)|baca versi asli]]

---

## 🔴 3.7 Penelusuran Paket: Antar-LAN Melintasi Router  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Jika Net ID berbeda, paket harus melalui router. Perhatikan: **Alamat MAC tujuan frame diubah ke MAC router**, namun **alamat IP tujuan tetap alamat host akhir**.

```
Host A (1,1) -> Router (1,3 | 2,1) -> Host B (2,2)

Hop 1 (Ethernet LAN 1):
[MAC Dst: MAC_Router | MAC Src: MAC_A | IP Src: 1,1 | IP Dst: 2,2 | Data]

Router menerima, mencopot header Ethernet, membaca IP Dst (2,2), lalu enkapsulasi ulang:

Hop 2 (Serial PPP LAN 2):
[PPP Header | IP Src: 1,1 | IP Dst: 2,2 | Data]
```

> [!warning] Poin Ujian Paling Vital!
> - Alamat IP sumber dan tujuan **TIDAK PERNAH BERUBAH** sepanjang perjalanan dari pengirim asli ke penerima akhir.
> - Alamat MAC (fisik) **SELALU BERGANTI-GANTI DI SETIAP LOMPATAN (HOP)** router!

> [!question]- Cek Pemahaman
> 1. Host A mengirim paket ke Host B di subnet berbeda melalui Router R. Saat frame meluncur di kabel antara Host A dan Router R, berapakah MAC tujuan dan IP tujuannya?
> > [!success]- Jawaban
> > MAC tujuan adalah **MAC Router R**, sedangkan IP tujuan adalah **IP Host B**.

Detail lengkap: [[KDJK#3.7 Penelusuran Paket 2: Perutean Antar-LAN (Server ke PC Melintasi Router dan PPP)|baca versi asli]]

---

## 🟡 3.9 Analisis Forensik Wireshark  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Wireshark memiliki 3 panel: **Top Pane** (urutan kronologis paket), **Middle Pane** (pohon hierarki enkapsulasi frame $\to$ IP $\to$ TCP $\to$ App), dan **Bottom Pane** (dump biner hex & ASCII murni).

Detail lengkap: [[KDJK#3.9 Analisis Forensik Paket Menggunakan Penganalisis Jaringan Ethereal (Wireshark)|baca versi asli]]

---

## 🟡 4.1 Abstraksi Soket: Titik Ujung Komunikasi  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> **Soket (*Socket*)** adalah abstraksi titik ujung komunikasi dua arah yang diperlakukan seperti berkas (*file descriptor* integer). Aplikasi memanggil `read()` dan `write()` tanpa mengurus perutean biner di bawahnya.

Detail lengkap: [[KDJK#4.1 Konsep Abstraksi Soket: Titik Ujung Komunikasi Jaringan|baca versi asli]]

---

## 🔴 4.3 Alur Pemanggilan Fungsi Soket TCP Stream  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Urutan sistem panggilan TCP di bahasa C. Server berada pada *passive open* dan terblokir di `accept()`; Klien memanggil `connect()` untuk memulai 3-way handshake.

```mermaid
sequenceDiagram
    autonumber
    participant S as Server TCP (Passive)
    participant C as Klien TCP (Active)
    Note over S: socket() -> bind() -> listen()
    S->>S: accept() [TERBLOKIR MENUNGGU]
    Note over C: socket()
    C->>S: connect() [Kirim SYN]
    S-->>C: SYN-ACK -> ACK Handshake Selesai
    Note over S: accept() selesai, kembali membawa new_sd!
    C->>S: write() [Kirim Data]
    S->>C: read() lalu write() [Balas Echo]
    C->>S: close() [Kirim FIN]
    Note over S: close(new_sd)
```

- `socket()`: Menciptakan deskriptor soket.
- `bind()`: Mengikat soket ke IP lokal dan Port tertentu.
- `listen()`: Menetapkan antrean koneksi masuk (*backlog*).
- `accept()`: Memblokir proses hingga klien datang; mengembalikan **deskriptor baru (`new_sd`)** khusus untuk sesi klien tersebut.
- `connect()`: Sisi klien memicu jabat tangan 3 langkah TCP ke server.

> [!question]- Cek Pemahaman
> 1. Mengapa fungsi `accept()` pada server TCP mengembalikan deskriptor soket baru (`new_sd`)?
> > [!success]- Jawaban
> > Agar soket baru (`new_sd`) didedikasikan melayani komunikasi data klien tersebut, sementara soket awal (`sd`) tetap bebas untuk mendengarkan (`listen`) permintaan klien baru lainnya.

Detail lengkap: [[KDJK#4.3 Alur Pemanggilan Fungsi Soket Berorientasi Aliran (Mode TCP Stream)|baca versi asli]]

---

## 🔴 4.5 Alur Pemanggilan Fungsi Soket UDP Datagram  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> UDP nirkoneksi: tidak ada `listen()`, `accept()`, maupun `connect()`. Server dan klien langsung bertukar datagram mandiri menggunakan `sendto()` dan `recvfrom()`.

- **Preservasi Batas Pesan (*Message Boundaries Preserved*):** Satu pemanggilan `recvfrom()` mengembalikan tepat satu pesan utuh dari satu pemanggilan `sendto()`. Tidak seperti TCP yang berupa aliran byte tanpa batas potongan.

> [!question]- Cek Pemahaman
> 1. Sebutkan dua fungsi socket API yang ada pada pemrograman TCP tetapi TIDAK digunakan pada pemrograman UDP!
> > [!success]- Jawaban
> > Fungsi `listen()` dan `accept()`.

Detail lengkap: [[KDJK#4.5 Alur Pemanggilan Fungsi Soket Nirkoneksi (Mode UDP Datagram)|baca versi asli]]

---

## 🟢 5.1 Protokol Telnet (Port 23)
> [!abstract] Inti (TL;DR)
> Telnet memakai model **Network Virtual Terminal (NVT)** universal untuk menjembatani heterogenitas keyboard/terminal. Kelemahan: plaintext tanpa enkripsi (kini digantikan SSH Port 22).

---

## 🔴 5.2 Protokol FTP: Arsitektur Dua Koneksi TCP  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> FTP memisahkan saluran menjadi **dua koneksi TCP independen**: Koneksi Kontrol (Port 21, permanen) dan Koneksi Data (Port 20 / dinamis, fana per berkas).

| Koneksi FTP | Port Standar | Sifat & Peran Operasional |
| :--- | :---: | :--- |
| **Koneksi Kontrol** | **Port 21** | Terbuka sepanjang sesi login; hanya mengirim perintah teks (`USER`, `PASS`, `CWD`, `QUIT`) dan kode status numerik. **Tidak pernah membawa berkas!** |
| **Koneksi Data** | **Port 20** (atau dinamis) | Dibuka sesaat (*ephemeral*) hanya saat perintah transfer berkas (`RETR`, `STOR`) atau daftar isi (`LIST`/`ls`) dieksekusi, lalu **langsung ditutup**. |

> [!question]- Cek Pemahaman
> 1. Jika seorang pengguna mengunduh 3 buah file terpisah dalam 1 sesi login FTP, berapa total koneksi TCP yang dibuka selama sesi tersebut?
> > [!success]- Jawaban
> > **4 koneksi TCP**: 1 koneksi kontrol (Port 21) yang bertahan sepanjang sesi, ditambah 3 koneksi data terpisah (1 koneksi data per pengunduhan file).

Detail lengkap: [[KDJK#5.2 Protokol Transfer Berkas (FTP - RFC 959): Arsitektur Dua Koneksi TCP|baca versi asli]]

---

## 🔴 5.3 Protokol HTTP: Stateless, Persistent, & Cookie  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> HTTP bersifat **Stateless**. HTTP 1.0 (non-persistent: 1 koneksi per objek, boros RTT); HTTP 1.1 (persistent default: 1 koneksi pipa untuk banyak objek). Manajemen sesi diatasi dengan **Cookie 24-digit heksadesimal**.

- **HTTP 1.0 vs HTTP 1.1:**
  - *Non-Persistent (1.0):* Waktu unduh $N$ objek $= \sum (2\text{ RTT} + L_i/R)$.
  - *Persistent (1.1):* Menghemat handshake: Waktu unduh $= 2\text{ RTT} + \sum (L_i/R)$.
- **Status Codes Penting:**
  - `200 OK`: Sukses.
  - `301 Moved Permanently`: Pengalihan URL permanen.
  - `400 Bad Request`: Sintaks permintaan klien salah.
  - `404 Not Found`: Berkas/halaman tidak ditemukan di server.
  - `500 Internal Server Error`: Kesalahan program di sisi server.
- **Cookie:** Server menyematkan header `Set-Cookie: [24-hex ID]` pada respons pertama. Klien menyimpannya dan melampirkan header `Cookie: [ID]` pada setiap permintaan berikutnya untuk menjaga status login/keranjang belanja.

> [!question]- Cek Pemahaman
> 1. Berapa kali TCP handshake yang dibutuhkan untuk mengambil 1 halaman HTML yang memuat 4 gambar pada HTTP 1.0 vs HTTP 1.1?
> > [!success]- Jawaban
> > Pada **HTTP 1.0**: 5 kali handshake (1 HTML + 4 gambar). Pada **HTTP 1.1**: hanya **1 kali handshake** koneksi persistent.

Detail lengkap: [[KDJK#5.3 Protokol Transfer Hiperteks (HTTP - RFC 1945 & RFC 2616)|baca versi asli]]

---

## 🔴 5.4 Utilitas Diagnostik Jaringan TCP/IP  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> - **Ping:** Menguji keterjangkauan & RTT via **ICMP Echo Request (Tipe 8)** dan **Echo Reply (Tipe 0)**.
> - **Traceroute:** Memetakan rute router hop-by-hop dengan sengaja mengirim paket probe ber-**TTL inkremental** ($1, 2, 3\dots$) untuk memicu balasan **ICMP Time Exceeded (Tipe 11)**.
> - **Ipconfig:** Memeriksa IP, Netmask, Gateway, MAC, dan sewa DHCP (`/release`, `/renew`).
> - **Netstat:** Memantau koneksi aktif TCP, tabel routing, dan statistik segmen error/retransmisi.

> [!warning] Cara Kerja Unik Traceroute
> Saat probe dengan $\text{TTL} = k$ mencapai router ke-$k$, router mengurangi TTL menjadi 0, membuang paket, dan mengirimkan pesan **ICMP Type 11 (Time Exceeded)**. Alamat IP sumber dari pesan kesalahan inilah yang mengungkap identitas router tersebut!

> [!question]- Cek Pemahaman
> 1. Protokol dan pesan ICMP apakah yang dimanfaatkan oleh utilitas Traceroute untuk mengungkap alamat router ke-3 di jalur transmisi?
> > [!success]- Jawaban
> > Traceroute mengirim paket dengan **TTL = 3**; saat tiba di router ke-3, TTL menjadi 0 sehingga router membalas dengan **ICMP Type 11 (Time Exceeded)**.

Detail lengkap: [[KDJK#5.4 Utilitas Diagnostik Jaringan TCP/IP|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 2

> [!question]- Soal 1 (Pilihan Ganda - PDU dan Lapisan OSI)
> Pasangan lapisan OSI dan nama satuan data (PDU) yang TEPAT adalah:
> A. Data Link - Packet
> B. Network - Frame
> C. Transport - Segment
> D. Application - Bit
> > [!success]- Jawaban
> > **C. Transport - Segment**. (Data Link = Frame, Network = Packet, Physical = Bit).

> [!question]- Soal 2 (Konsep - Perutean Paket Lintas Subnet)
> Sebuah paket dikirim dari Host X di Jakarta ke Server Y di Tokyo melalui 8 router perantara. Berapa kali alamat IP tujuan dan alamat MAC tujuan mengalami perubahan selama perjalanan?
> > [!success]- Jawaban
> > - **Alamat IP tujuan:** Berubah **0 kali** (tetap sama dari ujung ke ujung).
> > - **Alamat MAC tujuan:** Berubah **9 kali** (di setiap hop segmen fisik link).

> [!question]- Soal 3 (Isian Singkat - Socket API)
> Pada program server TCP, sebutkan secara berurutan 4 fungsi pemanggilan sistem soket sebelum server dapat mulai membaca data dari klien!
> > [!success]- Jawaban
> > `socket()` $\to$ `bind()` $\to$ `listen()` $\to$ `accept()`.

> [!question]- Soal 4 (Analisis Protokol - FTP)
> Mengapa perancang protokol FTP memutuskan untuk memisahkan koneksi kontrol dan koneksi data ke port TCP yang berbeda?
> > [!success]- Jawaban
> > Agar perintah kontrol (seperti membatalkan transfer `ABOR` atau memantau status) dapat dikirimkan secara independen kapan saja tanpa terhambat (*head-of-line blocking*) oleh aliran transfer data file berukuran besar.

> [!question]- Soal 5 (Diagnostik Jaringan - ICMP)
> Pesan ICMP tipe berapakah yang digunakan berturut-turut oleh: (a) Ping Request, (b) Ping Reply, dan (c) Traceroute hop error?
> > [!success]- Jawaban
> > (a) **Tipe 8** (Echo Request), (b) **Tipe 0** (Echo Reply), dan (c) **Tipe 11** (Time Exceeded).

---

## ✅ Checklist Penguasaan Pertemuan 2
- [ ] 🟡 1.1 Prinsip Layering & Modularitas
- [ ] 🟡 1.2 Tiga Fase Interaksi Web (DNS -> TCP -> HTTP)
- [ ] 🟡 1.3 Tiga Elemen Protokol (Sintaks, Semantik, Pewaktuan)
- [ ] 🟡 1.6 Arsitektur DNS Terdistribusi (Root, TLD, Otoritatif)
- [ ] 🔴 2.2 Model 7-Lapis OSI (Urutan, PDU, End-to-End vs Hop-by-Hop)
- [ ] 🔴 2.3 Enkapsulasi & Dekapsulasi ($n\text{-PDU} = H_n \mathbin{\Vert} n\text{-SDU} \mathbin{\Vert} T_n$)
- [ ] 🔴 2.5 Konsep SAP dan Hubungan SDU-PDU
- [ ] 🔴 2.6 Empat Primitif Layanan (Request, Indication, Response, Confirm)
- [ ] 🔴 2.7 Layanan Connection-Oriented vs Connectionless
- [ ] 🔴 2.9 Multiplexing Tag (Port, Protocol ID, EtherType)
- [ ] 🟡 3.3 Arsitektur Jam Pasir (Hourglass) TCP/IP
- [ ] 🔴 3.4 Pengalamatan Tiga Tingkat (Domain, IP 32-bit, MAC 48-bit)
- [ ] 🔴 3.7 Penelusuran Paket: Perubahan MAC per hop vs Keabadian IP
- [ ] 🟡 3.9 Tiga Panel Antarmuka Wireshark
- [ ] 🔴 4.3 Siklus Fungsi Socket TCP (`socket`, `bind`, `listen`, `accept`, `connect`)
- [ ] 🔴 4.5 Siklus Fungsi Socket UDP (`sendto`, `recvfrom`)
- [ ] 🔴 5.2 FTP Dua Koneksi (Port 21 Kontrol vs Port 20 Data)
- [ ] 🔴 5.3 HTTP (Stateless, 1.0 vs 1.1 Persistent, Cookie ID, Status Codes)
- [ ] 🔴 5.4 Diagnostik Jaringan (Ping ICMP 8/0, Traceroute TTL & ICMP 11)
