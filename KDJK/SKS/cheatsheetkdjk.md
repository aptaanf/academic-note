---
title: "Cheatsheet & Rangkuman Kilat KDJK (Pertemuan 1 - 7)"
course: "Komunikasi Data dan Jaringan Komputer (KDJK)"
source: "Silabus Leon-Garcia & Widjaja / MK KDJK Ilmu Komputer IPB University"
tags:
  - semester-5
  - kdjk
  - cheatsheet
  - rangkuman
  - uts
---

# ⚡ Cheatsheet & Rangkuman Kilat: Komunikasi Data dan Jaringan Komputer (KDJK)

> [!abstract] Intisari Cepat untuk Ujian & Responsi
> Cheatsheet komprehensif ini merangkum **Pertemuan 1 hingga 7** mata kuliah Komunikasi Data dan Jaringan Komputer (KDJK). Dirancang khusus untuk persiapan cepat menghadapi UTS/responsi: berisi tabel komparasi, prinsip kerja protokol, rumus-rumus perhitungan vital, dan jebakan soal yang sering muncul.

---

## 📑 Daftar Isi
- [Tabel Rumus & Formula Emas Ujian](#-tabel-rumus--formula-emas-ujian)
- [Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi](#-pertemuan-1-pengantar-layanan--jaringan-komunikasi)
  - [1.1 Dikotomi Esensial & Taksonomi Jaringan](#11-dikotomi-esensial--taksonomi-jaringan)
  - [1.2 Topologi & Masalah Konektivitas N-Kuadrat](#12-topologi--masalah-konektivitas-n-kuadrat)
  - [1.3 Enam Fungsi Esensial Jaringan](#13-enam-fungsi-esensial-jaringan)
  - [1.4 Hukum-Hukum Ekonomi Jaringan](#14-hukum-hukum-ekonomi-jaringan)
- [Pertemuan 2: Aplikasi dan Arsitektur Berlapis](#-pertemuan-2-aplikasi-dan-arsitektur-berlapis)
  - [2.1 Enkapsulasi, PDU, dan Primitif Layanan](#21-enkapsulasi-pdu-dan-primitif-layanan)
  - [2.2 Komparasi Model OSI 7-Layer vs TCP/IP](#22-komparasi-model-osi-7-layer-vs-tcpip)
  - [2.3 Alamat & Port Numbers](#23-alamat--port-numbers)
  - [2.4 Siklus Hidup Berkeley Sockets API](#24-siklus-hidup-berkeley-sockets-api)
  - [2.5 Protokol Aplikasi & Utilitas Diagnostik IP](#25-protokol-aplikasi--utilitas-diagnostik-ip)
- [Pertemuan 3: Sinyal, Kanal, dan Batas Fundamental Transmisi](#-pertemuan-3-sinyal-kanal-dan-batas-fundamental-transmisi)
  - [3.1 Karakteristik Sinyal & Analisis Fourier](#31-karakteristik-sinyal--analisis-fourier)
  - [3.2 Pelemahan, Derau, dan Rasio Desibel (dB)](#32-pelemahan-derau-dan-rasio-desibel-db)
  - [3.3 Teorema Sampling Nyquist & PCM](#33-teorema-sampling-nyquist--pcm)
  - [3.4 Teorema Kapasitas Kanal (Nyquist vs Shannon)](#34-teorema-kapasitas-kanal-nyquist-vs-shannon)
- [Pertemuan 4: Pengkodean Saluran, Modulasi, Media, & Deteksi Kesalahan](#-pertemuan-4-pengkodean-saluran-modulasi-media--deteksi-kesalahan)
  - [4.1 Pengkodean Saluran (Line Coding)](#41-pengkodean-saluran-line-coding)
  - [4.2 Modulasi Digital & Hubungan Baud vs Bit Rate](#42-modulasi-digital--hubungan-baud-vs-bit-rate)
  - [4.3 Karakteristik Media Transmisi](#43-karakteristik-media-transmisi)
  - [4.4 Deteksi & Koreksi Kesalahan (Paritas, Checksum, CRC, Hamming)](#44-deteksi--koreksi-kesalahan-paritas-checksum-crc-hamming)
  - [4.5 Transmisi Serial Asinkron vs Sinkron](#45-transmisi-serial-asinkron-vs-sinkron)
- [Pertemuan 5: Sistem Transmisi & Jaringan Telepon](#-pertemuan-5-sistem-transmisi--jaringan-telepon)
  - [5.1 Ragam Multiplexing: FDM, WDM, TDM](#51-ragam-multiplexing-fdm-wdm-tdm)
  - [5.2 Hirarki TDM Carrier: T-1 (DS1) vs E-1](#52-hirarki-tdm-carrier-t-1-ds1-vs-e-1)
  - [5.3 Arsitektur Sakelar Sirkuit (Space vs Time Division)](#53-arsitektur-sakelar-sirkuit-space-vs-time-division)
  - [5.4 Jaringan Telepon, Pensinyalan SS7, dan Seluler (1G - 5G)](#54-jaringan-telepon-pensinyalan-ss7-dan-seluler-1g---5g)
- [Pertemuan 6: Protokol Peer-to-Peer & ARQ](#-pertemuan-6-protokol-peer-to-peer--arq)
  - [6.1 Entitas P2P, Model Layanan, & Kontrol Kesalahan](#61-entitas-p2p-model-layanan--kontrol-kesalahan)
  - [6.2 Tiga Protokol ARQ: Stop-and-Wait, Go-Back-N, Selective Repeat](#62-tiga-protokol-arq-stop-and-wait-go-back-n-selective-repeat)
  - [6.3 Tabel Perbandingan Lengkap Protokol ARQ](#63-tabel-perbandingan-lengkap-protokol-arq)
  - [6.4 Pengendalian Aliran & Layanan Andal TCP](#64-pengendalian-aliran--layanan-andal-tcp)
- [Pertemuan 7: Data Link Control & Link Sharing](#-pertemuan-7-data-link-control--link-sharing)
  - [7.1 Mekanisme Framing Data Link](#71-mekanisme-framing-data-link)
  - [7.2 Protokol PPP dan HDLC](#72-protokol-ppp-dan-hdlc)
  - [7.3 Dekomposisi Penundaan Paket (Packet Delay)](#73-dekomposisi-penundaan-paket-packet-delay)
  - [7.4 Teori Antrean M/M/1 & Multiplexing Statistik](#74-teori-antrean-mm1--multiplexing-statistik)
  - [7.5 Efisiensi Header, Goodput, & VoIP/DSI](#75-efisiensi-header-goodput--voipdsi)

---

# 📐 Tabel Rumus & Formula Emas Ujian

Gunakan tabel ini untuk menghafal cepat sebelum masuk ruang ujian:

| Topik / Konsep | Rumus Utama | Keterangan Variabel & Catatan Penting |
| :--- | :--- | :--- |
| **Konektivitas Full-Mesh** | $L = \frac{N(N-1)}{2} \approx \mathcal{O}(N^2)$ | $N$: Jumlah host/sentral. $L$: Jumlah kabel link fisik. |
| **Atenuasi / Penguatan** | $A_{\text{dB}} = 10 \log_{10}\left(\frac{P_{\text{in}}}{P_{\text{out}}}\right)$ | Jika $P_{\text{out}} < P_{\text{in}}$, nilai dB positif (atenuasi). |
| **Konversi SNR (dB ke Linier)** | $\frac{S}{N} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$ | Misal $\text{SNR} = 30\text{ dB} \implies S/N = 10^3 = 1000$. |
| **Kapasitas Nyquist (Noiseless)** | $C = 2B \log_2(M)$ | $B$: Bandwidth (Hz), $M$: Jumlah level diskret sinyal. Hasil dalam bps. |
| **Kapasitas Shannon (Noisy)** | $C = B \log_2\left(1 + \frac{S}{N}\right)$ | $S/N$: Rasio daya linier (BUKAN dalam dB!). Batas teoretis mutlak. |
| **Laju Bit vs Laju Baud** | $R = S \times \log_2(M) = S \times k$ | $R$: Bit rate (bps), $S$: Baud/Symbol rate (baud), $k$: bit per simbol ($M=2^k$). |
| **Frekuensi Sampling Nyquist** | $f_s \ge 2 f_{\max}$ | $f_{\max}$: Frekuensi komponen tertinggi sinyal analog. |
| **Bit Rate Suara PCM** | $R_{\text{voice}} = f_s \times n_b = 8000 \times 8 = 64\text{ kbps}$ | Standar kanal suara telepon digital (DS0). |
| **SQNR Teoretis (Kuantisasi PCM)** | $\text{SQNR} \approx 6.02 n_b + 1.76\text{ dB}$ | Aturan praktis: Tiap penambahan 1 bit kuantisasi menaikkan SQNR $\approx 6\text{ dB}$. |
| **Jarak Hamming Minimal ($d_{\min}$)** | Deteksi: $d_{\min} \ge s + 1$<br>Koreksi: $d_{\min} \ge 2t + 1$ | $s$: Bit error yang dideteksi, $t$: Bit error yang dikoreksi. |
| **Sistem T-1 Carrier** | $R = 193 \text{ bit} \times 8000\text{ frame/s} = 1.544\text{ Mbps}$ | 24 kanal suara $\times 8\text{ bit} + 1\text{ bit framing} = 193\text{ bit/frame}$. |
| **Sistem E-1 Carrier** | $R = 256 \text{ bit} \times 8000\text{ frame/s} = 2.048\text{ Mbps}$ | 32 kanal $\times 8\text{ bit} = 256\text{ bit/frame}$ (30 suara, 1 framing, 1 signaling). |
| **Switch Clos Non-blocking** | $k \ge 2n - 1$ | $n$: Input per sakelar tahap 1, $k$: Jumlah sakelar tahap 2 (*middle*). |
| **Frequency Reuse Seluler** | $\frac{D}{R} = \sqrt{3K}$ | $D$: Jarak antar sel ko-kanal, $R$: Jari-jari sel, $K$: Ukuran cluster ($3,4,7,12$). |
| **Parameter Normalisasi Delay ($a$)** | $a = \frac{t_{\text{prop}}}{T_f} = \frac{t_{\text{prop}} \times R}{L_f}$ | $t_{\text{prop}} = d / v$, $T_f = L_f / R$. Jika $a \gg 1$, Stop-and-Wait sangat tidak efisien! |
| **Efisiensi Stop-and-Wait (SW)** | $\eta_{\text{SW}} = \frac{1 - P_f}{1 + 2a}$ | Tanpa error ($P_f = 0$): $\eta_{\text{SW}} = \frac{1}{1 + 2a}$. |
| **Batas Jendela Go-Back-N (GBN)** | $W_S \le 2^m - 1, \quad W_R = 1$ | $m$: Jumlah bit nomor urut frame (modulo $2^m$). |
| **Efisiensi Ideal GBN ($P_f = 0$)** | $\eta_{\text{GBN}} = \min\left(1, \frac{W_S}{1 + 2a}\right)$ | Jendela penuh jika $W_S \ge 1 + 2a$ sehingga $\eta = 100\%$. |
| **Batas Jendela Selective Repeat** | $W_S + W_R \le 2^m \implies W_S = W_R \le 2^{m-1}$ | Jika $m=3$ (mod 8), $W_S = W_R \le 4$. |
| **Efisiensi Selective Repeat** | $\eta_{\text{SR}} = 1 - P_f \quad (\text{jika } W_S \ge 1 + 2a)$ | Tidak ada pemborosan transmisi ulang frame valid! |
| **Dekomposisi Penundaan Total** | $D_{\text{total}} = d_{\text{proc}} + d_{\text{queue}} + d_{\text{trans}} + d_{\text{prop}}$ | $d_{\text{trans}} = \frac{L}{R}$ (detik), $d_{\text{prop}} = \frac{d}{v}$ (detik, $v \approx 2 \times 10^8\text{ m/s}$). |
| **Intensitas Trafik Antrean M/M/1** | $\rho = \frac{\lambda}{\mu} < 1$ | $\lambda$: Laju kedatangan (paket/s), $\mu$: Laju layanan ($\mu = R / \bar{L}$). |
| **Waktu Sistem M/M/1 ($W$)** | $W = \frac{1}{\mu - \lambda} = \frac{1}{\mu(1 - \rho)}$ | Waktu total dalam sistem (antre + transmisi). Jika $\rho \to 1 \implies W \to \infty$. |
| **Jumlah Paket dalam Sistem ($N$)** | $N = \frac{\rho}{1 - \rho} = \lambda W$ | Rumus Little: $N = \lambda W$. |
| **Goodput Efektif** | $\text{Goodput} = \frac{L_{\text{payload}}}{L_{\text{payload}} + L_{\text{header}}} \times R$ | Mengukur throughput data murni pengguna tanpa beban overhead. |

---

# 🌐 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi

## 1.1 Dikotomi Esensial & Taksonomi Jaringan
- **Layanan (*Services*) vs Aplikasi (*Applications*):**
  - *Service*: Kemampuan transfer data tingkat rendah yang disediakan infrastruktur jaringan (misal: *best-effort datagram transfer*, *reliable byte stream*).
  - *Application*: Perangkat lunak di tingkat pengguna akhir yang memanfaatkan layanan tersebut (misal: Web browser, email, video conference).
- **Peralatan (*Equipment*) vs Fasilitas (*Facilities*):**
  - *Equipment*: Perangkat keras komputasi/pensaklaran (Router, Switch, PBX, Host).
  - *Facilities*: Media fisik transmisi data (Kabel tembaga, serat optik, menara microwave, satelit).

### 🏷️ Taksonomi 4 Kategori Jaringan Komunikasi (Langganan Kuis/UTS)
1. **Circuit-Switching:** Membangun jalur sirkuit fisik terdedikasi sebelum transfer data. Contoh: **PSTN (Jaringan Telepon Konvensional)**.
2. **Virtual-Circuit Switching:** Mengirim paket melalui sirkuit virtual (*connection-oriented*) dengan pertukaran label/identifier koneksi. Contoh: **X.25, Frame Relay (DLCI), ATM (VPI/VCI)**.
3. **Packet Datagram Switching:** Tiap paket ditransmisikan mandiri (*connectionless*), dapat mengambil rute berbeda, *best-effort*. Contoh: **IP (Internet Protocol)**.
4. **Broadcast (Shared Medium):** Menggunakan media fisik bersama; transmisi dari satu node disiarkan ke seluruh node dalam segmen. Contoh: **Ethernet (IEEE 802.3), Token Ring (IEEE 802.5), FDDI, Wi-Fi (IEEE 802.11)**.

---

## 1.2 Topologi & Masalah Konektivitas N-Kuadrat
- **Masalah $N^2$ (*The $N^2$ Problem*):**
  - Menghubungkan $N$ pengguna secara langsung (*Full-Mesh*) membutuhkan link sebanyak:
    $$L = \frac{N(N-1)}{2} = \mathcal{O}(N^2)$$
  - Untuk $N = 1.000.000$ pelanggan telepon, butuh $\approx 500$ miliar kabel! Mustahil secara fisik dan finansial.
- **Solusi Sentral Telepon & Topologi Hierarkis:**
  - Menghubungkan setiap rumah ke **Sentral Telepon (*Central Office / Local Switch*)** mereduksi kompleksitas kabel menjadi $\mathcal{O}(N)$.
  - **Tingkatan Hierarki Jaringan:**
    1. *Access Network*: Menghubungkan rumah/kantor ke Central Office (*Local Loop*).
    2. *Metropolitan Area Network (MAN)*: Menghubungkan antar-Central Office dalam kota via *Tandem Switch* (sering berbentuk cincin/ring).
    3. *National Backbone Network (WAN)*: Menghubungkan antar-kota/negara via *Toll Switch / Gateway Switch* berkecepatan terabit.

> [!WARNING] Jebakan Soal UTS!
> **Pertanyaan:** *"Berikut ini merupakan contoh topologi jaringan, KECUALI..."*
> **Pilihan:** Mesh, Star, Ring, Bus, Internet.
> **Jawaban:** **Internet**! Internet adalah kumpulan/interkoneksi jaringan (*network of networks*), BUKAN nama bentuk topologi dasar jaringan.

---

## 1.3 Enam Fungsi Esensial Jaringan
Setiap jaringan komunikasi wajib menjalankan 6 fungsi fundamental:
1. **User Access Interface:** Antarmuka fisik dan logika penghubung perangkat pengguna ke ingress jaringan.
2. **Signaling (Pensinyalan):** Kontrol untuk membangun, memantau, dan memutuskan koneksi (*call setup/teardown*).
3. **Switching (Pensaklaran):** Pemindahan sinyal/paket dari port masukan ke port keluaran di dalam simpul.
4. **Multiplexing:** Menggabungkan banyak sinyal pengguna ke dalam satu pipa transmisi berkecepatan tinggi.
5. **Signal Transmission:** Propagasi gelombang fisik melintasi media transmisi (termasuk amplifikasi/regenerasi).
6. **Error & Flow Control:** Deteksi/koreksi bit rusak dan regulasi laju pengiriman agar buffer tidak meluap.

---

## 1.4 Hukum-Hukum Ekonomi Jaringan
- **Hukum Moore:** Kerapatan transistor pada sirkuit terpadu berlipat ganda setiap $\approx 18 - 24$ bulan, menurunkan biaya pemrosesan/memori.
- **Hukum Metcalfe:** Nilai suatu jaringan proporsional terhadap kuadrat jumlah penggunanya:
  $$V \propto N^2$$
- **Kurva-S (S-Curve):** Siklus adopsi teknologi baru (Fase lambat $\to$ Akselerasi eksponensial $\to$ Kejenuhan pasar).

---

# 📦 Pertemuan 2: Aplikasi dan Arsitektur Berlapis

## 2.1 Enkapsulasi, PDU, dan Primitif Layanan
- **Enkapsulasi Data:**
  - Setiap lapisan $(N)$ menerima **SDU (*Service Data Unit*)** dari lapisan atasnya $(N+1)$.
  - Lapisan $(N)$ menambahkan informasi kontrol berupa header/trailer **PCI (*Protocol Control Information*)**.
  - Gabungan SDU dan PCI menjadi unit data lapisan tersebut:
    $$\text{PDU}_{(N)} = \text{SDU}_{(N)} + \text{PCI}_{(N)}$$
  - $\text{PDU}_{(N)}$ ini kemudian diturunkan dan diperlakukan sebagai $\text{SDU}_{(N-1)}$ oleh lapisan di bawahnya.
- **Empat Primitif Layanan (*Service Primitives*):**
  1. `Request`: Entitas pemanggil meminta layanan dimulai.
  2. `Indication`: Lapisan penyedia memberitahu entitas tujuan bahwa ada permintaan.
  3. `Response`: Entitas tujuan merespons permintaan.
  4. `Confirm`: Lapisan penyedia memberitahu entitas pemanggil bahwa respons telah tiba.

---

## 2.2 Komparasi Model OSI 7-Layer vs TCP/IP

| No | Lapisan OSI (7 Lapis) | Satuan Data (PDU) | Fungsi Utama Lapisan | Protokol / Contoh Padanan | Lapisan TCP/IP (4/5 Lapis) |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **7** | **Application** | Data | Antarmuka pengguna dan aplikasi jaringan | HTTP, DNS, SMTP, FTP, SSH | **Application** |
| **6** | **Presentation** | Data | Enkripsi, kompresi, konversi format data | TLS/SSL, JPEG, ASCII, MPEG | *(Digabung di App)* |
| **5** | **Session** | Data | Pengelolaan sesi dialog dan checkpointing | NetBIOS, RPC, PPTP | *(Digabung di App)* |
| **4** | **Transport** | Segment (TCP) / Datagram (UDP) | Komunikasi proses-ke-proses (*end-to-end*), kendali aliran & kesalahan | TCP, UDP | **Transport** |
| **3** | **Network** | Packet / Datagram | Pengalamatan logis (IP) dan perutean (*routing*) antar-jaringan | IPv4, IPv6, ICMP, OSPF, BGP | **Internet / Network** |
| **2** | **Data Link** | Frame | Transfer node-ke-node fisik, deteksi error, framing, MAC address | Ethernet (802.3), Wi-Fi, PPP, HDLC | **Network Access** *(atau Data Link + Physical)* |
| **1** | **Physical** | Bit | Transmisi bit mentah sinyal elektrik/optik pada kabel/gelombang | RJ-45, Kabel UTP, RS-232, Serat Optik | |

---

## 2.3 Alamat & Port Numbers
- **Tiga Tingkatan Alamat:**
  1. *Physical Address (MAC Address)*: 48-bit (6 oktet), heksadesimal (contoh: `00:1A:2B:3C:4D:5E`). Berlaku lokal di Data Link.
  2. *Logical Address (IP Address)*: 32-bit (IPv4) atau 128-bit (IPv6). Berlaku global di Lapisan Network.
  3. *Port Number*: 16-bit ($0 - 65535$). Mengidentifikasi proses/aplikasi spesifik di Lapisan Transport.
- **Kategori Port Number:**
  - **Well-Known Ports ($0 - 1023$):** Layanan standar sistem (HTTP: 80, HTTPS: 443, DNS: 53, SSH: 22, Telnet: 23, SMTP: 25, DHCP: 67/68).
  - **Registered Ports ($1024 - 49151$):** Aplikasi terdaftar (MySQL: 3306, PostgreSQL: 5432, HTTP-Proxy: 8080).
  - **Dynamic / Ephemeral Ports ($49152 - 65535$):** Port acak sementara yang dialokasikan OS untuk sisi klien.

---

## 2.4 Siklus Hidup Berkeley Sockets API

```mermaid
sequenceDiagram
    autonumber
    participant S as Server (TCP)
    participant C as Client (TCP)
    Note over S: socket() -> bind() -> listen()
    Note over S: accept() [BLOCKING]
    Note over C: socket()
    C->>S: connect() [SYN, SYN-ACK, ACK Handshake]
    Note over S: accept() returns new connected socket
    C->>S: write() / send() [Data Request]
    S->>C: read() / recv() -> write() / send() [Data Reply]
    C->>S: close() [FIN Handshake]
    Note over S: close()
```

- **Perbedaan TCP vs UDP Sockets:**
  - **TCP (Stream Socket - `SOCK_STREAM`):** Berorientasi koneksi. Server wajib memanggil `bind()` $\to$ `listen()` $\to$ `accept()`.
  - **UDP (Datagram Socket - `SOCK_DGRAM`):** Nirkoneksi. Tidak ada `listen()` dan `accept()`. Menggunakan fungsi `sendto()` dan `recvfrom()` dengan menyertakan alamat tujuan pada tiap paket.

---

## 2.5 Protokol Aplikasi & Utilitas Diagnostik IP
- **HTTP (Hypertext Transfer Protocol):**
  - Bersifat *stateless*. HTTP 1.0 (Non-persistent: 1 koneksi TCP per objek). HTTP 1.1 (Persistent & Pipelining: 1 koneksi untuk banyak objek). HTTP/2 (Multiplexing stream). HTTP/3 (Berjalan di atas QUIC/UDP).
  - Status Code Vital: `200 OK`, `301 Moved Permanently`, `400 Bad Request`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`, `503 Service Unavailable`.
- **DNS (Domain Name System):** Berjalan di port 53 (UDP untuk query cepat, TCP untuk zone transfer).
  - *Query Rekursif*: Server DNS resolver menelusuri ke root/TLD hingga mendapatkan jawaban final untuk klien.
  - *Query Iteratif*: Server DNS hanya mengembalikan rujukan (*referral*) ke server DNS berikutnya.
  - Tipe Record: `A` (IPv4), `AAAA` (IPv6), `CNAME` (Alias nama), `MX` (Mail server), `NS` (Name server).
- **DHCP (Dynamic Host Configuration Protocol):** Mekanisme **DORA** (semua via UDP broadcast port 67/68):
  1. **D**iscover: Klien mencari server DHCP.
  2. **O**ffer: Server menawarkan alamat IP.
  3. **R**equest: Klien meminta sewa (*lease*) IP tersebut.
  4. **A**cknowledge: Server mengonfirmasi dan memberikan konfigurasi (IP, Subnet, Gateway, DNS).
- **Utilitas Diagnostik:**
  - `ping`: Memanfaatkan protokol **ICMP Type 8 (Echo Request)** dan **ICMP Type 0 (Echo Reply)** untuk menguji latensi dan keterjangkauan host.
  - `traceroute` / `tracert`: Mengirim paket dengan nilai **TTL (*Time to Live*) inkremental** (mulai dari TTL=1, 2, 3...). Setiap router di jalur mengurangi TTL sebesar 1. Saat TTL=0, router membuang paket dan mengirim kembali **ICMP Type 11 (Time Exceeded)**, mengungkap IP setiap hop sepanjang rute.

---

# 📶 Pertemuan 3: Sinyal, Kanal, dan Batas Fundamental Transmisi

## 3.1 Karakteristik Sinyal & Analisis Fourier
- **Sinyal Sinusoidal Kontinu:**
  $$s(t) = A \sin(2\pi f t + \phi)$$
  - $A$: Amplitudo puncak (Volt), $f = \frac{1}{T}$: Frekuensi (Hz), $T$: Periode (detik), $\phi$: Fasa (radian).
  - Panjang Gelombang: $\lambda = \frac{v}{f}$ (dimana $v$ adalah kecepatan rambat medium $\approx 2 \times 10^8\text{ m/s}$ pada tembaga/optik, $3 \times 10^8\text{ m/s}$ di ruang hampa).
- **Deret Fourier:** Sinyal periodik apa pun dengan periode $T_0$ dapat didekomposisi menjadi penjumlahan gelombang sinus dan cosinus harmonik:
  $$x(t) = a_0 + \sum_{n=1}^{\infty} \left[ a_n \cos(2\pi n f_0 t) + b_n \sin(2\pi n f_0 t) \right], \quad f_0 = \frac{1}{T_0}$$
- **Bandwidth Spektral ($B$):** Lebar rentang frekuensi yang dilewatkan oleh kanal:
  $$B = f_{\max} - f_{\min}\quad\text{(Hz)}$$

---

## 3.2 Pelemahan, Derau, dan Rasio Desibel (dB)
- **Atenuasi Daya ($A_{\text{dB}}$):**
  $$A_{\text{dB}} = 10 \log_{10}\left(\frac{P_{\text{in}}}{P_{\text{out}}}\right)$$
  - Jika dinyatakan sebagai penguatan (*gain*): $G_{\text{dB}} = 10 \log_{10}\left(\frac{P_{\text{out}}}{P_{\text{in}}}\right) = -A_{\text{dB}}$.
  - Pelemahan tegangan/arus: Gunakan faktor $20 \log_{10}(V_{\text{out}} / V_{\text{in}})$.
- **Signal-to-Noise Ratio (SNR):**
  $$\text{SNR}_{\text{dB}} = 10 \log_{10}\left(\frac{S}{N}\right) \iff \frac{S}{N} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$$

---

## 3.3 Teorema Sampling Nyquist & PCM
- **Kriteria Sampling Nyquist:** Agar sinyal analog kontinu dengan bandwidth frekuensi maksimum $f_{\max}$ dapat direkonstruksi sempurna tanpa distorsi *aliasing*, laju pencuplikan (*sampling rate*) $f_s$ harus memenuhi:
  $$f_s \ge 2 f_{\max}$$
- **Pulse Code Modulation (PCM) pada Telepon Digital:**
  - Suara manusia dibatasi filter pita: $f_{\max} = 4\text{ kHz}$ ($300 - 3400\text{ Hz}$).
  - Frekuensi sampling: $f_s = 2 \times 4000 = 8000\text{ sampel/detik}$.
  - Kuantisasi per sampel: $n_b = 8\text{ bit}$ ($2^8 = 256$ tingkat tegangan diskret).
  - Laju bit satu kanal suara standar (DS0):
    $$R = 8000 \times 8 = 64\text{ kbps}$$
- **Kualitas Kuantisasi (SQNR):**
  $$\text{SQNR} \approx 6.02 n_b + 1.76\text{ dB}$$
  *(Tiap penambahan 1 bit resolusi kuantisasi meningkatkan kualitas suara sekitar $6\text{ dB}$)*.

---

## 3.4 Teorema Kapasitas Kanal (Nyquist vs Shannon)

> [!IMPORTANT] Dua Rumus Paling Sering Muncul di Soal Ujian!
> Pahami kapan menggunakan rumus Nyquist dan kapan menggunakan rumus Shannon:

### 1. Teorema Kapasitas Nyquist (Untuk Kanal Ideal / Bebas Derau / *Noiseless*)
Jika kanal tidak memiliki derau (*noiseless*), laju transmisi data maksimum hanya dibatasi oleh bandwidth kanal ($B$) dan jumlah level sinyal diskret ($M$):
$$C = 2B \log_2(M) \quad\text{bps}$$
- $B$: Bandwidth kanal dalam Hertz (Hz).
- $M$: Jumlah level tegangan/simbol diskret yang berbeda ($M \ge 2$).

### 2. Teorema Kapasitas Shannon-Hartley (Untuk Kanal Nyata / Berderau / *Noisy*)
Pada kanal nyata yang dipengaruhi derau termal Gaussian putih (*Additive White Gaussian Noise / AWGN*), batas teoretis kecepatan data mutlak adalah:
$$C = B \log_2\left(1 + \frac{S}{N}\right) \quad\text{bps}$$
- $\frac{S}{N}$: Rasio daya sinyal terhadap derau dalam bentuk **SKALA LINIER** (bukan nilai dB!).

### 💡 Trik Soal Ujian: Menentukan Jumlah Level Sinyal ($M$) Minimal
Jika sebuah soal memberikan bandwidth $B$ dan $\text{SNR}_{\text{dB}}$, lalu menanyakan *"Berapa jumlah level sinyal $M$ yang harus dirancang agar mencapai kapasitas Shannon?"*:
1. Hitung dulu kapasitas Shannon: $C = B \log_2(1 + S/N)$.
2. Samakan dengan rumus Nyquist: $C = 2B \log_2(M) \implies \log_2(M) = \frac{C}{2B} \implies M = 2^{\frac{C}{2B}}$.

---

# 🛠️ Pertemuan 4: Pengkodean Saluran, Modulasi, Media, & Deteksi Kesalahan

## 4.1 Pengkodean Saluran (Line Coding)
Teknik merepresentasikan bit biner ('0' dan '1') ke dalam bentuk pulsa gelombang listrik digital pada kabel transmisi:

| Skema Line Coding | Aturan Representasi Bit | Komponen DC? | Self-Clocking? | Catatan Khusus & Penggunaan |
| :--- | :--- | :---: | :---: | :--- |
| **Unipolar NRZ** | 1 = Tegangan positif ($+V$), 0 = Nol Volt ($0\text{V}$) | Ada (Tinggi) | Tidak | Boros daya, rentan distorsi DC baseline wander. |
| **Polar NRZ-L** | 1 = Tegangan negatif ($-V$), 0 = Positif ($+V$) | Ada | Tidak | Sederhana, tapi jika urutan bit '0'/'1' panjang, clock hilang. |
| **Polar NRZ-I** | 1 = Ada transisi tegangan, 0 = Tidak ada transisi | Ada | Tidak | Menggunakan transisi untuk mendeteksi bit '1' (diferensial). |
| **RZ (Return-to-Zero)**| Pulsa kembali ke $0\text{V}$ di pertengahan durasi bit | Ada | Ya | Butuh bandwidth $2\times$ lebih besar karena banyak transisi. |
| **Manchester (802.3)**| **0 = Rendah ke Tinggi ($\uparrow$)**, **1 = Tinggi ke Rendah ($\downarrow$)** | **Tidak ada** | **Ya (Sempurna)** | Digunakan pada Ethernet klasik 10BASE-T. Bandwidth $2\times$. |
| **Diff. Manchester** | Transisi di awal bit = 0; Tidak ada transisi di awal = 1. Selalu ada transisi di tengah bit sebagai clock. | Tidak ada | Ya | Digunakan pada Token Ring (IEEE 802.5). |
| **AMI (Bipolar)** | 0 = $0\text{V}$, 1 = Bergantian antara $+V$ dan $-V$ | Tidak ada | Sebagian | Rentan desinkronisasi jika deretan bit '0' panjang. |

### 🔄 Teknik Scrambling (Mengatasi Deretan Bit 0 pada AMI)
- **B8ZS (Bipolar with 8-Zero Substitution - Standar T-1 Amerika Utara):**
  - Jika muncul 8 buah bit nol berurutan (`00000000`), diganti dengan pola intensional yang melanggar aturan AMI (*Bipolar Violation / BPV*): `000VB0VB`.
- **HDB3 (High-Density Bipolar 3 - Standar E-1 Eropa):**
  - Menggantikan deretan 4 buah bit nol berurutan (`0000`) dengan `000V` atau `B00V` tergantung paritas pulsa non-nol sebelumnya.

---

## 4.2 Modulasi Digital & Hubungan Baud vs Bit Rate
- **Tiga Metode Modulasi Dasar:**
  1. **ASK (*Amplitude Shift Keying*):** Memvariasikan amplitudo gelombang pembawa (*carrier*). Sangat rentan terhadap derau.
  2. **FSK (*Frequency Shift Keying*):** Memvariasikan frekuensi gelombang pembawa ($f_1$ untuk bit 1, $f_0$ untuk bit 0).
  3. **PSK (*Phase Shift Keying*):** Memvariasikan pergeseran fasa (BPSK: 2 fasa $= 1\text{ bit/simbol}$; QPSK: 4 fasa $= 2\text{ bit/simbol}$).
- **QAM (*Quadrature Amplitude Modulation*):** Kombinasi modulasi amplitudo dan fasa secara simultan. Sangat efisien secara spektral (misal: 16-QAM membawa 4 bit/simbol, 64-QAM membawa 6 bit/simbol, 256-QAM membawa 8 bit/simbol).
- **Rumus Laju Simbol (Baud Rate) vs Laju Bit (Bit Rate):**
  $$R = S \times \log_2(M) = S \times k \quad\text{bps}$$
  - $S$: Baud rate (jumlah simbol sinyal yang ditransmisikan per detik).
  - $M$: Jumlah kondisi/simbol sinyal yang mungkin ($M = 2^k$).
  - $k = \log_2(M)$: Jumlah bit informasi yang terkandung dalam 1 simbol.

---

## 4.3 Karakteristik Media Transmisi
- **Guided Media (Media Terpandu):**
  - *Twisted Pair (UTP/STP)*: Lilitan kabel membatalkan interferensi elektromagnetik (EMI). Kategori Cat 5e (100 MHz, 1 Gbps), Cat 6 (250 MHz, 1 Gbps/10 Gbps jarak pendek), Cat 6a (500 MHz, 10 Gbps). Jarak maksimal segmen: **100 meter**.
  - *Coaxial Cable*: Inti tembaga dilapisi isolator dan pelindung anyaman logam. Karakteristik impedansi: $50\ \Omega$ (Data digital / Baseband) dan $75\ \Omega$ (TV kabel / Broadband).
  - *Fiber Optic*:
    - **Single-Mode Fiber (SMF)**: Inti sangat kecil ($8 - 10\ \mu\text{m}$), sumber cahaya Laser, hanya 1 mode sinar, dispersi modal nihil, jarak sangat jauh (puluhan kilometer), redaman sangat rendah.
    - **Multi-Mode Fiber (MMF)**: Inti lebih besar ($50 - 62.5\ \mu\text{m}$), sumber cahaya LED, banyak mode pantulan, terjadi dispersi modal, jarak pendek ($< 500\text{ m}$).
- **Unguided Media (Nirkabel):**
  - Radio (Omnidirectional), Microwave (Line-of-Sight gelombang mikro terestrial dan satelit GEO/MEO/LEO), Infrared (Ruang tertutup, tidak menembus dinding).

---

## 4.4 Deteksi & Koreksi Kesalahan (Paritas, Checksum, CRC, Hamming)

### 1. Parity Check
- *Even Parity*: Menambahkan bit paritas agar total jumlah bit bernilai '1' berjumlah **genap**.
- *Odd Parity*: Menambahkan bit paritas agar total bit '1' berjumlah **ganjil**.
- Kelemahan: Hanya mampu mendeteksi jumlah bit error ganjil; error 2 bit atau genap akan lolos!

### 2. Internet Checksum 16-Bit
- Data dibagi menjadi deretan kata 16-bit.
- Semua kata dijumlahkan menggunakan aritmetika **1's Complement Addition** (*end-around carry*: jika ada carry-out dari bit ke-16, tambahkan kembali ke bit paling belakang).
- Hasil akhir dibalik (*inversi/NOT*) untuk menjadi Checksum.

### 3. Cyclic Redundancy Check (CRC)
Menggunakan **Aritmetika Polinomial Modulo-2** (Operasi bit XOR murni: tanpa simpanan *carry* atau pinjaman *borrow*).

> [!TIP] Langkah Algoritma CRC Pengirim:
> 1. Diberikan data biner $D$ berukuran $k$ bit dan generator polinomial $G(x)$ berderajat $r$ (panjang biner generator adalah $r+1$ bit).
> 2. Tambahkan deretan $r$ buah bit '0' di belakang bit data $D$ (menjadi $D \cdot 2^r$).
> 3. Lakukan pembagian biner Modulo-2 ($D \cdot 2^r$ dibagi $G$).
> 4. Sisa pembagian (*remainder*) $R$ pasti berukuran tepat $r$ bit. Inilah **FCS (*Frame Check Sequence*)**.
> 5. Frame yang ditransmisikan adalah: $T = D \text{ digabung } R$.
> 
> *Di sisi Penerima:* Bagi seluruh frame yang diterima $T'$ dengan generator $G$. Jika sisa pembagian sama dengan nol (`0`), data diterima tanpa error!

### 4. Jarak Hamming (*Hamming Distance*) & Kode Hamming
- **Jarak Hamming Minimal ($d_{\min}$):** Jumlah posisi bit yang berbeda antara dua kata sandi yang valid.
  - Untuk **mendeteksi** $s$ bit error: Wajib memenuhi $d_{\min} \ge s + 1$.
  - Untuk **mengoreksi** $t$ bit error: Wajib memenuhi $d_{\min} \ge 2t + 1$.
- **Hamming Code $(n, k)$:**
  - Bit paritas ditempatkan pada posisi bit yang merupakan **pangkat dua**: $1, 2, 4, 8, 16, \dots$ ($2^i$).
  - Bit data ditempatkan pada posisi sisanya: $3, 5, 6, 7, 9, 10, 11, \dots$.

---

## 4.5 Transmisi Serial Asinkron vs Sinkron
- **Transmisi Asinkron:** Mengirim data karakter per karakter.
  - Saluran *idle* berada pada kondisi *Mark* (Logika 1).
  - Tiap karakter diawali **Start Bit** (1 bit '0'), diikuti 5–8 bit data, bit paritas opsional, dan diakhiri **Stop Bit** (1, 1.5, atau 2 bit '1').
  - Efisiensi rendah karena beban *framing* overhead $20 - 30\%$.
- **Transmisi Sinkron:** Mengirim blok data besar (*frame*) secara kontinu tanpa spasi start/stop antar karakter; sinkronisasi dilakukan di tingkat blok menggunakan bit clock terpadu atau sinyal preamble.

---

# ☎️ Pertemuan 5: Sistem Transmisi & Jaringan Telepon

## 5.1 Ragam Multiplexing: FDM, WDM, TDM
- **FDM (*Frequency-Division Multiplexing*):** Membagi spektrum lebar pita ke dalam beberapa saluran frekuensi yang lebih sempit. Wajib menyertakan pita pelindung (**Guard Band**) antar-kanal untuk mencegah interferensi lintas saluran (*cross-talk*). Bersifat analog.
- **WDM (*Wavelength-Division Multiplexing*):** FDM pada media serat optik, menggabungkan banyak berkas cahaya dengan panjang gelombang ($\lambda$) berbeda.
  - *DWDM (Dense WDM)*: Spasi kanal sangat sempit ($\Delta \lambda \le 0.8\text{ nm}$), mendukung ratusan panjang gelombang per serat.
  - *CWDM (Coarse WDM)*: Spasi kanal lebih longgar ($\Delta \lambda \approx 20\text{ nm}$), biaya perangkat keras lebih murah.
- **TDM (*Time-Division Multiplexing*):** Membagi satu saluran berkecepatan tinggi ke dalam slot-slot waktu (*time slots*). Bersifat digital.
  - *Synchronous TDM*: Slot waktu dialokasikan secara statis dan berulang untuk setiap pengguna (jika pengguna tidak kirim data, slot kosong terbuang).
  - *Statistical / Asynchronous TDM*: Slot waktu dialokasikan secara dinamis hanya untuk pengguna yang aktif mengirim data (butuh header pengalamatan di setiap slot).

---

## 5.2 Hirarki TDM Carrier: T-1 (DS1) vs E-1

> [!IMPORTANT] Angka Wajib Hafal untuk Ujian Telekomunikasi!

### Standar T-1 (AT&T / DS1 - Amerika Utara & Jepang)
- Terdiri dari **24 kanal suara PCM** (masing-masing 8 bit per sampel).
- Struktur 1 Frame:
  $$\text{Ukuran Frame} = (24 \times 8\text{ bit}) + 1\text{ bit framing} = 192 + 1 = 193\text{ bit}$$
- Laju sampling suara: $8000\text{ sampel/detik}$ (durasi 1 frame $= \frac{1}{8000}\text{ s} = 125\ \mu\text{s}$).
- Laju Transmisi Data T-1:
  $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/s} = 1.544\text{ Mbps}$$

### Standar E-1 (CEPT / ITU - Eropa & Indonesia)
- Terdiri dari **32 slot waktu PCM** (masing-masing 8 bit):
  - Slot 0: Sinkronisasi dan *Framing*.
  - Slot 16: *Signaling* (pensinyalan panggilan).
  - Slot 1–15 & 17–31 (30 slot): Saluran data/suara pengguna murni.
- Struktur 1 Frame:
  $$\text{Ukuran Frame} = 32 \times 8\text{ bit} = 256\text{ bit}$$
- Laju Transmisi Data E-1:
  $$R_{\text{E-1}} = 256\text{ bit/frame} \times 8000\text{ frame/s} = 2.048\text{ Mbps}$$

---

## 5.3 Arsitektur Sakelar Sirkuit (Space vs Time Division)
- **Space-Division Switching:** Jalur fisik dipisahkan secara spasial di dalam matriks sakelar.
  - *Crossbar Switch*: Matriks sakelar titik silang (*crosspoint*). Kompleksitas $N \times N = N^2$ sakelar. Jika $N=1000$, butuh 1 juta crosspoint!
  - *Multistage Switching (Clos Network 3-Tahap)*: Mereduksi jumlah crosspoint.
    - Syarat **Strictly Non-Blocking** (panggilan baru selalu dapat disambungkan tanpa terhalang panggilan yang sedang berlangsung):
      $$k \ge 2n - 1$$
      *(di mana $n$ adalah jumlah masukan per switch tahap pertama, dan $k$ adalah jumlah switch pada tahap tengah)*.
- **Time-Division Switching (Time-Slot Interchange / TSI):** Mengubah urutan slot waktu dari aliran TDM menggunakan memori RAM berkecepatan tinggi.

---

## 5.4 Jaringan Telepon, Pensinyalan SS7, dan Seluler (1G - 5G)
- **Tiga Fase Panggilan Telepon:** Call Setup $\to$ Data Transfer $\to$ Call Teardown.
- **Pensinyalan SS7 (*Signaling System No. 7*):**
  - Menggunakan konsep **Common Channel Signaling (CCS) / Out-of-band**: Jalur pensinyalan kontrol dipisahkan sepenuhnya dari jalur transmisi suara pengguna untuk mencegah pembajakan nada (*blue-box fraud*) dan meningkatkan efisiensi pembangunan sirkuit.
- **Konsep Seluler & Frequency Reuse:**
  - Wilayah layanan dibagi menjadi sel-sel heksagonal. Frekuensi yang sama digunakan kembali pada sel yang berjarak aman $D$.
  - Rasio Penggunaan Kembali Frekuensi:
    $$\frac{D}{R} = \sqrt{3K}$$
    - $R$: Radius sel, $K$: Ukuran cluster ($K = i^2 + ij + j^2$, nilai tipikal: $3, 4, 7, 12$).
- **Evolusi Generasi Nirkabel:**
  - **1G**: Analog, FDMA, hanya suara (AMPS, NMT).
  - **2G**: Digital, TDMA/CDMA, suara jernih + SMS + enkripsi (GSM). Paket data awal: GPRS (2.5G) dan EDGE (2.75G).
  - **3G**: Pita lebar digital, CDMA/WCDMA (UMTS), akses internet mobile hingga Mbps.
  - **4G LTE**: Arsitektur All-IP (*Evolved Packet Core / EPC*), modulasi OFDMA, kecepatan ratusan Mbps.
  - **5G**: Tiga pilar layanan utama:
    1. **eMBB** (*Enhanced Mobile Broadband*): Kecepatan multi-Gbps untuk streaming 4K/VR.
    2. **URLLC** (*Ultra-Reliable Low-Latency Communication*): Latensi $< 1\text{ ms}$ untuk mobil otonom dan bedah jarak jauh.
    3. **mMTC** (*Massive Machine-Type Communication*): Mendukung jutaan sensor IoT per kilometer persegi.

---

# 🔄 Pertemuan 6: Protokol Peer-to-Peer & ARQ

## 6.1 Entitas P2P, Model Layanan, & Kontrol Kesalahan
- **Model Layanan Jaringan:**
  - *Connection-Oriented*: Memerlukan pembentukan koneksi (*handshake*), menjamin keterurutan data, umumnya menyertakan kontrol aliran dan pemulihan error.
  - *Connectionless*: Setiap paket dikirim mandiri tanpa reservasi rute (*best-effort*), tidak menjamin keterurutan, overhead ringan.
- **End-to-End vs Hop-by-Hop Error Control:**
  - *Hop-by-hop*: Deteksi/koreksi error dilakukan di setiap link perantara (bagus untuk link fisik dengan tingkat noise tinggi seperti nirkabel).
  - *End-to-end*: Dilakukan hanya oleh host pengirim dan penerima akhir (mengurangi beban pemrosesan router perantara).

---

## 6.2 Tiga Protokol ARQ: Stop-and-Wait, Go-Back-N, Selective Repeat

### Parameter Normalisasi Penundaan Kanal ($a$)
Parameter kunci penentu performa semua protokol transfer data:
$$a = \frac{t_{\text{prop}}}{T_f} = \frac{t_{\text{prop}} \times R}{L_f}$$
- $t_{\text{prop}} = \frac{d}{v}$: Waktu propagasi tempuh sinyal melintasi media (detik).
- $T_f = \frac{L_f}{R}$: Waktu transmisi frame data ke dalam kabel (detik).

---

### 1. Stop-and-Wait (SW) ARQ
- **Mekanisme:** Pengirim mengirim 1 frame, lalu berhenti menunggu sinyal ACK sebelum mengirim frame berikutnya. Jika timer kedaluwarsa sebelum menerima ACK, kirim ulang frame tersebut.
- **Ukuran Jendela:** $W_S = 1, W_R = 1$.
- **Nomor Urut Frame:** Cukup **1 bit** (bergantian antara `0` dan `1`).
- **Efisiensi Transmisi ($\eta$):**
  - Tanpa error ($P_f = 0$):
    $$\eta_{\text{SW}} = \frac{T_f}{T_f + 2 t_{\text{prop}}} = \frac{1}{1 + 2a}$$
  - Dengan probabilitas kerusakan frame $P_f$:
    $$\eta_{\text{SW}} = \frac{1 - P_f}{1 + 2a}$$
- *Karakteristik:* Sangat boros bandwidth jika nilai $a$ besar (misalnya saluran satelit atau saluran serat optik berkecepatan tinggi).

---

### 2. Go-Back-N (GBN) ARQ
- **Mekanisme:** Pengirim boleh mengirim frame terus-menerus hingga sebanyak $W_S$ frame tanpa menunggu ACK (*pipelining*).
- **Perilaku Penerima:** Penerima hanya memiliki buffer berukuran 1 ($W_R = 1$). Penerima hanya menerima frame yang tiba **tepat berurutan**. Jika ada satu frame hilang/rusak ($i$), penerima membuang semua frame berikutnya ($i+1, i+2, \dots$) dan mengirim ACK kumulatif untuk frame terakhir yang valid.
- **Retransmisi Pengirim:** Begitu timer frame $i$ habis, pengirim harus memutar mundur jendelanya dan **mengirim ulang seluruh $N$ frame** mulai dari frame $i$ sampai frame terakhir di jendela!
- **Batasan Jendela Pengirim ($W_S$):**
  Untuk penomoran frame berbasis modulo $M = 2^m$:
  $$W_S \le 2^m - 1$$
  *(Jika dilanggar, penerima tidak bisa membedakan apakah frame baru yang datang merupakan frame baru atau frame duplikat lama!)*
- **Efisiensi Transmisi ($\eta$):**
  - Tanpa error:
    $$\eta_{\text{GBN}} = \begin{cases} 1, & \text{jika } W_S \ge 1 + 2a \\ \frac{W_S}{1 + 2a}, & \text{jika } W_S < 1 + 2a \end{cases}$$
  - Dengan probabilitas error $P_f$:
    $$\eta_{\text{GBN}} = \frac{1 - P_f}{1 + (W_S - 1) P_f} \times \eta_{\text{ideal}}$$

---

### 3. Selective Repeat (SR) ARQ
- **Mekanisme:** Pengirim mengirim hingga $W_S$ frame secara kontinu. Penerima memiliki buffer penyimpanan ($W_R > 1$) dan mampu menerima frame yang tiba tidak berurutan (*out-of-order*).
- **Retransmisi Pengirim:** Penerima mengirimkan **NAK Negatif / SACK Selektif** khusus untuk frame yang hilang/rusak. Pengirim **hanya mentransmisikan ulang frame spesifik yang rusak** tersebut!
- **Batasan Ukuran Jendela ($W_S$ dan $W_R$):**
  $$W_S + W_R \le 2^m \implies \text{Untuk desain simetris } (W_S = W_R): \quad W_S \le 2^{m-1}$$
- **Efisiensi Transmisi ($\eta$):**
  - Jika jendela mencukupi ($W_S \ge 1 + 2a$):
    $$\eta_{\text{SR}} = 1 - P_f$$
  *(Performa independen dari nilai $a$, sangat tangguh pada link berkualitas buruk)*.

---

## 6.3 Tabel Perbandingan Lengkap Protokol ARQ

| Parameter Komparasi | Stop-and-Wait (SW) | Go-Back-N (GBN) | Selective Repeat (SR) |
| :--- | :---: | :---: | :---: |
| **Jendela Pengirim ($W_S$)** | $1$ | $\le 2^m - 1$ | $\le 2^{m-1}$ |
| **Jendela Penerima ($W_R$)** | $1$ | $1$ | $W_R = W_S \le 2^{m-1}$ |
| **Jumlah Bit Seq ($m$) minimal** | $1\text{ bit}$ (mod 2) | $m \ge \lceil \log_2(W_S + 1) \rceil$ | $m \ge \lceil \log_2(2 W_S) \rceil$ |
| **Buffer pada Penerima** | Tidak butuh (1 frame) | Tidak butuh (1 frame) | **Wajib butuh** memori buffer ($W_R$) |
| **Perlakuan Paket Out-of-order**| Ditolak / Dibuang | **Dibuang seluruhnya** | **Disimpan sementara di buffer** |
| **Tipe Acknowledgment** | ACK individual | ACK kumulatif | ACK individual / SACK selektif |
| **Tindakan saat Timeout/Rusak** | Retransmit 1 frame | Retransmit **semua frame** di jendela | Retransmit **hanya frame yang rusak** |
| **Efisiensi saat Saluran Berderau** | Sangat Buruk | Buruk (boros retransmisi) | **Sangat Baik** ($\approx 1 - P_f$) |
| **Kompleksitas Logika & Memori**| Paling Sederhana | Sederhana | Paling Kompleks |

---

## 6.4 Pengendalian Aliran & Layanan Andal TCP
- **TCP Three-Way Handshake (Membangun Koneksi):**
  1. Klien kirim: `SYN` (Seq = $x$).
  2. Server balas: `SYN-ACK` (Seq = $y$, Ack = $x+1$).
  3. Klien kirim: `ACK` (Seq = $x+1$, Ack = $y+1$).
- **TCP Teardown (Pemutusan Koneksi Empat Langkah):**
  `FIN` $\to$ `ACK` $\to$ `FIN` $\to$ `ACK` (diakhiri fase `TIME_WAIT` selama $2\text{MSL}$ di sisi inisiator).
- **Mekanisme Sliding Window TCP:** Berbasis jumlah **byte**, bukan jumlah segmen frame! Besaran jendela dikontrol oleh nilai `Advertised Window` ($W_{\text{adv}}$) dari penerima agar buffer penerima tidak meluap (*flow control*).
- **Empat Algoritma Pengendalian Kongesti TCP:**
  1. **Slow Start:** Jendela kongesti ($cwnd$) dimulai dari $1\text{ MSS}$, tumbuh secara **eksponensial** (berlipat ganda setiap RTT) hingga menyentuh ambang batas *Slow Start Threshold* ($ssthresh$).
  2. **Congestion Avoidance (AIMD):** Begitu $cwnd \ge ssthresh$, kenaikan $cwnd$ diubah menjadi **linier** (+1 MSS per RTT - *Additive Increase*).
  3. **Fast Retransmit:** Begitu pengirim menerima **3 buah Duplicate ACK yang identik**, pengirim menyimpulkan 1 paket hilang di tengah jalan dan langsung mentransmisikan ulang paket tersebut **tanpa menunggu timer RTO habis**!
  4. **Fast Recovery:** Setelah Fast Retransmit, alih-alih me-reset $cwnd$ ke 1 MSS, nilai $ssthresh$ dipotong setengah ($ssthresh = cwnd/2$) dan $cwnd$ disetel ke $ssthresh$ untuk melanjutkan penambahan linier (*Multiplicative Decrease*).

---

# 🔗 Pertemuan 7: Data Link Control & Link Sharing

## 7.1 Mekanisme Framing Data Link
Lapisan Data Link bertugas memecah aliran bit mentah dari Lapisan Fisik menjadi unit-unit diskret yang disebut **Frame**:

1. **Character Count (Penghitungan Karakter):**
   - Header frame menyertakan angka integer penunjuk total panjang karakter frame tersebut.
   - *Kelemahan Fatal:* Jika terjadi kesalahan 1 bit saja pada kolom hitungan panjang, penerima akan kehilangan sinkronisasi batas frame (*desynchronization*) dan tidak bisa memulihkan diri!
2. **Byte Stuffing / Character Stuffing (Berorientasi Karakter):**
   - Batas frame ditandai karakter kontrol: `DLE STX` (*Start of Text*) dan `DLE ETX` (*End of Text*).
   - Jika data payload pengguna secara tidak sengaja memuat karakter `DLE`, pengirim akan menyisipkan byte `DLE` ekstra di depannya (`DLE DLE`). Penerima menghapus `DLE` kedua (*destuffing*).
3. **Bit Stuffing (Berorientasi Bit - Digunakan pada HDLC & PPP):**
   - Batas frame ditandai oleh pola bit unik Flag: `01111110` (enam buah bit '1' diapit dua buah bit '0').
   
   > [!TIP] Aturan Main Bit Stuffing (Soal Favorit Ujian):
   > - **Pengirim:** Pindai data bit. Setiap kali mendeteksi deretan **LIMA BUAH BIT '1' BERURUTAN** (`11111`), pengirim **WAJIB MENYISIPKAN SATU BIT '0'** tepat di belakangnya, apa pun nilai bit selanjutnya!
   > - **Penerima:** Jika menerima deretan lima buah bit '1' berurutan (`11111`):
   >   - Jika bit ke-6 adalah `'0'`: Hapus bit `'0'` tersebut (itu adalah bit *stuffing*).
   >   - Jika bit ke-6 adalah `'1'` dan bit ke-7 adalah `'0'`: Itu adalah pola **Flag batas frame** (`01111110`)!
   >   - Jika bit ke-6 dan ke-7 adalah `'1'`: Terjadi kesalahan transmisi (*abort frame*).

---

## 7.2 Protokol PPP dan HDLC
- **Point-to-Point Protocol (PPP):**
  - Standar internet untuk komunikasi serial point-to-point.
  - Komponen:
    1. *HDLC-like Framing* (Flag `0x7E`).
    2. **LCP (*Link Control Protocol*):** Membangun, menguji, mengonfigurasi, dan memutuskan tautan data link.
    3. **NCP (*Network Control Protocol*):** Mengonfigurasi protokol lapisan jaringan di atasnya (misal: IPCP untuk negosiasi alamat IP).
  - Mekanisme Autentikasi:
    - **PAP (*Password Authentication Protocol*):** 2-Way Handshake, kata sandi dikirim dalam teks polos (*plaintext* - tidak aman!).
    - **CHAP (*Challenge Handshake Authentication Protocol*):** 3-Way Handshake, menggunakan fungsi hash satu arah (MD5) dan *nonce challenge*; password tidak pernah dikirim melintasi kabel!
- **High-Level Data Link Control (HDLC):**
  - Protokol berorientasi bit dengan 3 tipe format frame:
    1. **Information Frame (I-Frame):** Membawa data pengguna + *piggybacked ACK* ($N(S)$ = nomor kirim, $N(R)$ = nomor terima berikutnya). Bit pertama: `0`.
    2. **Supervisory Frame (S-Frame):** Kontrol aliran dan kesalahan (tidak membawa data payload). Bit awal: `10`.
       - `RR` (*Receive Ready*): Siap menerima / ACK.
       - `RNR` (*Receive Not Ready*): Buffer penuh, jeda pengiriman.
       - `REJ` (*Reject*): NAK untuk Go-Back-N.
       - `SREJ` (*Selective Reject*): NAK untuk Selective Repeat.
    3. **Unnumbered Frame (U-Frame):** Perintah konfigurasi link. Bit awal: `11`.
       - `SABM` (*Set Asynchronous Balanced Mode*): Inisiasi koneksi.
       - `DISC` (*Disconnect*): Memutus koneksi.
       - `UA` (*Unnumbered Acknowledgment*): Konfirmasi balasan.

---

## 7.3 Dekomposisi Penundaan Paket (Packet Delay)
Waktu penundaan total (*end-to-end delay*) suatu paket melintasi satu hop router:
$$D_{\text{total}} = d_{\text{proc}} + d_{\text{queue}} + d_{\text{trans}} + d_{\text{prop}}$$

1. **Processing Delay ($d_{\text{proc}}$):** Waktu yang dibutuhkan router untuk memeriksa header paket, memverifikasi bit CRC, dan mencari rute di tabel routing ($\approx$ mikrodetik).
2. **Queuing Delay ($d_{\text{queue}}$):** Waktu tunggu paket di dalam buffer antrean sebelum saluran transmisi bebas. Bersifat dinamis tergantung kepadatan trafik.
3. **Transmission Delay ($d_{\text{trans}}$):** Waktu yang dibutuhkan untuk mendorong seluruh bit paket ke dalam saluran fisik:
   $$d_{\text{trans}} = \frac{L}{R} \quad\text{(detik)}$$
   - $L$: Panjang paket (bit).
   - $R$: Bandwidth / kapasitas link (bps).
4. **Propagation Delay ($d_{\text{prop}}$):** Waktu tempuh 1 bit sinyal fisik merambat melintasi media dari pengirim ke penerima:
   $$d_{\text{prop}} = \frac{d}{v} \quad\text{(detik)}$$
   - $d$: Jarak fisik link (meter).
   - $v$: Kecepatan rambat gelombang dalam media ($\approx 2 \times 10^8\text{ m/s}$ pada serat/tembaga; $3 \times 10^8\text{ m/s}$ di ruang hampa).

> [!CAUTION] Jangan Tertukar antara Transmission Delay dan Propagation Delay!
> - **Transmission Delay ($L/R$):** Bergantung pada **ukuran paket** dan **kecepatan link (lebar pipa)**.
> - **Propagation Delay ($d/v$):** Bergantung pada **jarak fisik kabel** dan **kecepatan cahaya di medium**.

---

## 7.4 Teori Antrean M/M/1 & Multiplexing Statistik
- **Model Antrean M/M/1:** Antrean dengan proses kedatangan Poisson ($\lambda$ paket/s) dan waktu pelayanan berdistribusi eksponensial ($\mu$ paket/s, dimana $\mu = R / \bar{L}$).
- **Intensitas Trafik / Utilisasi Server ($\rho$):**
  $$\rho = \frac{\lambda}{\mu}$$
  - Syarat sistem stabil: $\rho < 1$.
- **Rata-rata Waktu Tinggal di Sistem ($W$):**
  $$W = \frac{1}{\mu - \lambda} = \frac{1}{\mu(1 - \rho)}$$
- **Rata-rata Jumlah Paket dalam Sistem ($N$):**
  $$N = \frac{\rho}{1 - \rho} = \lambda W \quad\text{(Hukum Little)}$$
- **Fenomena Antrean Eksponensial:**
  Jika utilisasi saluran mendekati kapasitas penuh ($\rho \to 1$), waktu tunda $W$ dan antrean paket $N$ akan melonjak menuju tak terhingga ($\infty$)! Inilah alasan mengapa link jaringan didesain untuk beroperasi pada utilisasi $\rho \le 0.7 - 0.8$.

---

## 7.5 Efisiensi Header, Goodput, & VoIP/DSI
- **Beban Overhead Header:**
  Tiap lapis protokol menambahkan header (Data Link $\approx 18$ byte, IP $= 20$ byte, TCP $= 20$ byte, Total overhead $\approx 58$ byte).
- **Goodput (Laju Data Pengguna Efektif):**
  $$\text{Goodput} = \frac{\text{Ukuran Payload Data Murni}}{\text{Ukuran Payload} + \text{Ukuran Header}} \times \text{Laju Bit Fisik}$$
  - Jika ukuran paket data sangat kecil (misal suara VoIP: payload 20 byte dengan header 58 byte), efisiensinya sangat buruk ($< 30\%$).
- **Digital Speech Interpolation (DSI):**
  - Dalam percakapan manusia normal, masing-masing pihak hanya berbicara sekitar $40\%$ dari total waktu (sisanya $60\%$ adalah jeda hening/mendengarkan).
  - DSI memanfaatkan *statistical multiplexing* untuk mematikan alokasi slot saat seseorang hening, sehingga satu pipa transmisi berkapasitas $N$ saluran dapat melayani hingga $2\times$ sampai $2.5\times$ percakapan simultan secara statistik.

---
*Cheatsheet ini disarikan secara terstruktur dari buku teks Data Networks (Leon-Garcia & Widjaja) dan materi kuliah KDJK Ilmu Komputer IPB University.*
