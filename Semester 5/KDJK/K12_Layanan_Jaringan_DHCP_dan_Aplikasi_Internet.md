---
title: "Layanan Jaringan: DHCP, DNS, NAT/PAT, Transfer Berkas, Email, dan HTTP/HTTPS"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K12"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K12: Layanan Jaringan dan Aplikasi-aplikasi Internet

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[K11_IPv4_Classless_Subnetting_dan_CIDR|K11: IPv4 Classless, Subnetting, dan CIDR]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K13_Arsitektur_Jaringan_Lanjut_ATM_MPLS_dan_IntServ_RSVP|K13: Arsitektur Jaringan Lanjut]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-12 (K12)** membahas ekosistem **Layanan Jaringan (*Network Services*)** dan **Aplikasi-aplikasi Internet** yang bekerja di atas arsitektur TCP/IP untuk mengaktifkan fungsionalitas jaringan secara menyeluruh. Pembahasan mencakup enam layanan inti: (1) **DHCP** sebagai mekanisme otomasi konfigurasi alamat IPv4 melalui siklus pertukaran pesan DORA; (2) **DNS** sebagai sistem resolusi nama domain terdistribusi global beserta **Dynamic DNS (DDNS)** dan **WHOIS**; (3) **NAT & PAT (*NAT Overload*)** untuk menjembatani ruang alamat privat ke publik dan memetakan banyak sesi dengan nomor port; (4) **Layanan Transfer & Berbagi Berkas** (**FTP**, **TFTP**, dan **SMB**); (5) **Arsitektur Layanan Surel (*Email*)** berbasis paradigma *store-and-forward* menggunakan **SMTP**, **POP3**, dan **IMAP**; serta (6) **Layanan Web** mulai dari anatomi **URL**, metode dan kode status **HTTP/1.1**, optimasi *multiplexing* pada **HTTP/2**, hingga enkripsi saluran melalui **HTTPS (SSL/TLS & ALPN)**.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Dynamic Host Configuration Protocol (DHCP)|1. Dynamic Host Configuration Protocol (DHCP)]]
>   - [[#1.1 Pengalamatan Dinamis vs Statis, IP Pool, dan Periode Sewa|1.1 Pengalamatan Dinamis vs Statis, IP Pool, dan Periode Sewa]]
>   - [[#1.2 Operasi Pertukaran Pesan DHCP (DORA dan DHCPNAK)|1.2 Operasi Pertukaran Pesan DHCP (DORA dan DHCPNAK)]]
>   - [[#1.3 Format Pesan DHCPv4|1.3 Format Pesan DHCPv4]]
> - [[#2. Domain Name System (DNS) dan Resolusi Nama Global|2. Domain Name System (DNS) dan Resolusi Nama Global]]
>   - [[#2.1 Konsep Dasar dan Hirarki Domain DNS|2.1 Konsep Dasar dan Hirarki Domain DNS]]
>   - [[#2.2 Proses Pencarian DNS: Cache, Recursive Query, dan Lima Langkah Resolusi|2.2 Proses Pencarian DNS: Cache, Recursive Query, dan Lima Langkah Resolusi]]
>   - [[#2.3 Format Pesan DNS dan Bagian Resource Record|2.3 Format Pesan DNS dan Bagian Resource Record]]
>   - [[#2.4 DNS Dinamis (DDNS) dan Protokol WHOIS|2.4 DNS Dinamis (DDNS) dan Protokol WHOIS]]
> - [[#3. Network Address Translation (NAT) dan Port Address Translation (PAT)|3. Network Address Translation (NAT) dan Port Address Translation (PAT)]]
>   - [[#3.1 Ruang Alamat IPv4 Privat, Stub Network, dan NAT Pool|3.1 Ruang Alamat IPv4 Privat, Stub Network, dan NAT Pool]]
>   - [[#3.2 Cara Kerja NAT dan Empat Kuadran Alamat|3.2 Cara Kerja NAT dan Empat Kuadran Alamat]]
>   - [[#3.3 Port Address Translation (PAT / NAT Overload)|3.3 Port Address Translation (PAT / NAT Overload)]]
> - [[#4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)|4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)]]
>   - [[#4.1 File Transfer Protocol (FTP) dan Trivial FTP (TFTP)|4.1 File Transfer Protocol (FTP) dan Trivial FTP (TFTP)]]
>   - [[#4.2 Server Message Block (SMB) dan Komparasi Protokol Berkas|4.2 Server Message Block (SMB) dan Komparasi Protokol Berkas]]
> - [[#5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP|5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP]]
>   - [[#5.1 Paradigma Store-and-Forward dan Alur Pengiriman Surel|5.1 Paradigma Store-and-Forward dan Alur Pengiriman Surel]]
>   - [[#5.2 Simple Mail Transfer Protocol (SMTP)|5.2 Simple Mail Transfer Protocol (SMTP)]]
>   - [[#5.3 Pengambilan Pesan: POP3 vs IMAP|5.3 Pengambilan Pesan: POP3 vs IMAP]]
> - [[#6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS|6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS]]
>   - [[#6.1 Anatomi URL dan Empat Langkah Pembukaan Halaman Web|6.1 Anatomi URL dan Empat Langkah Pembukaan Halaman Web]]
>   - [[#6.2 Operasi HTTP, Enam Metode Permintaan, dan Kode Status|6.2 Operasi HTTP, Enam Metode Permintaan, dan Kode Status]]
>   - [[#6.3 Peningkatan Kinerja pada HTTP/2 dan Keamanan HTTPS|6.3 Peningkatan Kinerja pada HTTP/2 dan Keamanan HTTPS]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Dynamic Host Configuration Protocol (DHCP)

### 1.1 Pengalamatan Dinamis vs Statis, IP Pool, dan Periode Sewa

Dalam jaringan IPv4, konfigurasi parameter jaringan ke perangkat ujung (*host*) dapat dilakukan melalui dua metode:
1. **Pengalamatan Statis (*Static Addressing*):** Administrator jaringan memasukkan informasi alamat IP, *subnet mask*, *default gateway*, dan alamat server DNS secara manual ke setiap perangkat. Cocok untuk server atau perangkat infrastruktur yang alamatnya tidak boleh berubah.
2. **Pengalamatan Dinamis (*Dynamic Addressing* — DHCP):** **Dynamic Host Configuration Protocol (DHCP)** mengotomatiskan penetapan alamat IPv4, *subnet mask*, *default gateway*, dan parameter jaringan lainnya saat perangkat terhubung ke jaringan.

**Mekanisme Pool dan Lease:**
- Ketika sebuah *host* terhubung ke jaringan, server DHCP memilih satu alamat IPv4 yang masih tersedia dari rentang alamat terkonfigurasi yang disebut **IP Pool** dan menetapkannya kepada *host* tersebut.
- Alamat diberikan hanya untuk durasi waktu tertentu yang dapat dikonfigurasi, disebut **periode sewa (*lease period*)**. Apabila *host* keluar dari jaringan atau masa sewa habis tanpa diperbarui, alamat IP dikembalikan ke *pool* agar dapat digunakan perangkat lain.

![[kdjk-k12-topologi-dhcp-enterprise-rumah-01.png]]

> [!NOTE] Analisis Teknis Diagram: Penempatan Server DHCP pada Berbagai Skala Jaringan
> - **Jaringan Menengah ke Besar (*Corporate Network*, kiri bawah):** Server DHCP berupa **server berbasis PC lokal** (*Local DHCP Server*) yang melayani banyak klien (*DHCP Clients*) di balik *switch* lokal.
> - **Jaringan Rumah dan Bisnis Kecil (*Home and Small Business Network*, kanan bawah):** Fungsi **DHCP Server** tertanam langsung di dalam **router lokal** (Wi-Fi router) yang menghubungkan perangkat klien rumah ke ISP.
> - **Jaringan ISP & Pekerja *Mobile* (atas):** *Mobile worker* atau router pelanggan dapat memperoleh alamat IP publik/akses dari *Router DHCP Server* atau *ISP DHCP Server* milik penyedia layanan.

---

### 1.2 Operasi Pertukaran Pesan DHCP (DORA dan DHCPNAK)

Transaksi perolehan sewa alamat IPv4 oleh klien DHCP menggunakan siklus empat pesan utama (**DORA**) ditambah satu mekanisme penolakan (`DHCPNAK`):

![[kdjk-k12-operasi-dhcp-dora-02.png]]

> [!NOTE] Analisis Teknis Diagram: Siklus Pertukaran Pesan DHCP (DORA)
> 1. **`DHCPDISCOVER` (Client $\rightarrow$ Broadcast):** Ketika perangkat terhubung ke jaringan, klien memancarkan pesan *broadcast* untuk menemukan seluruh server DHCP yang tersedia di segmen lokal.
> 2. **`DHCPOFFER` (Server $\rightarrow$ Client):** Server DHCP yang tersedia membalas dengan menawarkan sebuah alamat IPv4 beserta parameter jaringan dan durasi sewa (*lease*).
> 3. **`DHCPREQUEST` (Client $\rightarrow$ Broadcast/Server):** Klien memilih salah satu tawaran sewa dan mengirimkan pesan `DHCPREQUEST` yang secara eksplisit mengidentifikasi server serta alamat IP yang diterima.
> 4. **`DHCPACK` atau `DHCPNAK` (Server $\rightarrow$ Client):**
>    - Jika alamat IPv4 yang diminta masih tersedia dan valid, server mengembalikan pesan **`DHCPACK`** (*Acknowledgement*) sehingga konfigurasi resmi berlaku.
>    - Jika penawaran sudah tidak valid (misalnya kedaluwarsa atau sudah dipakai host lain), server merespons dengan **`DHCPNAK`** (*Negative Acknowledgement*), dan proses pemilihan wajib diulang kembali dari pengiriman **`DHCPDISCOVER`** baru.

```mermaid
sequenceDiagram
    participant C as DHCP Client
    participant S as DHCP Server
    C->>S: 1. DHCPDISCOVER (Broadcast)
    S-->>C: 2. DHCPOFFER (Tawaran IP & Lease)
    C->>S: 3. DHCPREQUEST (Konfirmasi Pilihan Server)
    alt Alamat Masih Valid & Tersedia
        S-->>C: 4a. DHCPACK (Sewa Resmi Diberikan)
    else Tawaran Tidak Valid / Konflik
        S-->>C: 4b. DHCPNAK (Ditolak -> Ulangi dari DHCPDISCOVER)
    end
```

---

### 1.3 Format Pesan DHCPv4

Seluruh transaksi DHCPv4 menggunakan satu format pesan baku yang **dienkapsulasi di dalam protokol transport UDP** (port server `67` dan port klien `68`). Enam belas bidang (*fields*) yang tercakup dalam struktur pesan DHCPv4 meliputi:

| Kelompok Bidang | Daftar Bidang (*Fields*) pada Struktur Pesan DHCPv4 |
| :--- | :--- |
| **Identitas & Tipe Transaksi** | Kode Operasi (`OP`), Jenis Perangkat Keras (*Hardware Type*), Panjang Alamat Perangkat Keras, *Hop*, Pengenal Transaksi (*Transaction ID*), Detik (*Seconds*), *Flags* (Bendera) |
| **Pengalamatan IP & Fisik** | Alamat IP Klien (*Client IP*), Alamat IP Anda (*Your IP*), Alamat IP Server (*Server IP*), Alamat IP *Gateway* (*Relay Agent IP*), Alamat Perangkat Keras Klien (*Client MAC*) |
| **Boot & Ekstensi Parameter** | Nama Server (*Server Host Name*), Nama File *Boot* (*Boot File Name*), **Opsi DHCP** (*Options* — membawa *subnet mask*, *default gateway*, DNS server, dan waktu sewa) |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Domain Name System (DNS) dan Resolusi Nama Global|Selanjutnya: 2. Domain Name System (DNS) dan Resolusi Nama Global]]

---

## 2. Domain Name System (DNS) dan Resolusi Nama Global

### 2.1 Konsep Dasar dan Hirarki Domain DNS

**Domain Name System (DNS)** adalah sistem hierarki global server terdistribusi yang menyimpan basis data pemetaan antara **nama domain yang mudah diingat manusia** (mis. `www.cisco.com`) dan **alamat IP numerik** yang dibutuhkan perangkat jaringan. Selain fungsionalitas utama, lalu lintas DNS yang mencurigakan juga dimanfaatkan analis keamanan untuk mendeteksi aktivitas berbahaya melalui analisis protokol dan pemantauan kueri DNS.

![[kdjk-k12-dns-resolusi-nama-03.png]]

> [!NOTE] Analisis Teknis Diagram: Peran DNS dalam Mengatasi Nama Menjadi Alamat IP
> - Pengguna mengetikkan alamat mudah dibaca manusia (`http://www.cisco.com/`) pada peramban (*Client*).
> - Sebelum dapat mengalamatkan paket ke server web tersebut, komputer klien mengirimkan kueri ke **DNS Server** (*"What is the IP address for www.cisco.com?"*) melintasi jaringan.

Struktur penamaan DNS disusun dalam bentuk pohon hierarki terbalik (*inverted tree*) dari tingkat tertinggi ke terendah:

![[kdjk-k12-dns-hirarki-domain-04.png]]

> [!NOTE] Analisis Teknis Diagram: Hirarki Domain DNS Empat Tingkat
> 1. **Root Level Domain (`.`):** Puncak hierarki global DNS yang mengelola petunjuk ke server-server TLD.
> 2. **Top-Level Domain (TLD):** Dibagi menjadi *generic TLD* yang mewakili jenis organisasi (`.com`, `.org`, `.net`, `.edu`) serta *country-code TLD* yang mewakili negara asal (`.au` Australia, `.id` Indonesia, `.uk`, `.br`).
> 3. **Second-Level Domain:** Nama organisasi yang terdaftar langsung di bawah TLD, contohnya **`cisco.com`**.
> 4. **Subdomain / Host (Third/Fourth Level):** Divisi atau layanan spesifik di bawah domain tingkat kedua, seperti `www.cisco.com`, `ftp.cisco.com`, dan `mail.cisco.com`.

---

### 2.2 Proses Pencarian DNS: Cache, Recursive Query, dan Lima Langkah Resolusi

Untuk menerjemahkan nama domain menjadi alamat IP secara efisien:
- **Pemeriksaan Cache Lokal:** *Resolver* terlebih dahulu memeriksa **cache DNS lokalnya**. Jika tidak ditemukan, kueri dikirimkan ke server DNS yang ditunjuk.
- **Recursive Queries & Caching:** Jika server DNS lokal belum memiliki pemetaan tersebut, server meminta ke server DNS tingkat lebih tinggi (mulai dari *root* hingga server otoritatif *top-level domain*). Mekanisme di mana server DNS mencarikan jawaban hingga tuntas atas nama klien disebut **recursive query**. *Caching DNS server* dapat menjawab kueri secara langsung dari memori sementaranya tanpa perlu meneruskan ke tingkat atas apabila data masih valid.
- **Transfer Zona (*Zone Transfer*):** Apabila suatu server DNS memerlukan salinan penuh data sebuah zona domain, ia meminta pengiriman data dari **server otoritatif** zona tersebut (*DNS zone transfer*).

![[kdjk-k12-dns-recursive-query-05.png]]

> [!NOTE] Analisis Teknis Diagram: Interaksi Klien, Recursive Resolver, TLD, dan Root Server
> - *Client DNS Resolver* mengirim *DNS Query* ke *DNS Recursive Resolver* (`dns.xyxco.com`).
> - Apabila tidak ada di *cache*, *Recursive Resolver* berinteraksi dengan **Top-Level Domain Servers** (`.com`, `.org`, `.br`, `.uk`) serta **Root DNS Server (`.`)** hingga memperoleh jawaban.
> - Jawaban yang berasal dari *cache* (bukan langsung dari server otoritatif zona asal) ditandai sebagai ***non-authoritative response***.

**Lima Langkah Resolusi DNS Saat Mengakses Situs Web (Slide 12–14):**

```mermaid
sequenceDiagram
    participant U as Client / Browser
    participant D as DNS Server
    participant W as Web Server (www.cisco.com)
    Note over U: Langkah 1: Pengguna ketik FQDN http://www.cisco.com/ di browser
    U->>D: Langkah 2: Kirim DNS Query untuk www.cisco.com
    Note over D: Langkah 3: Server DNS mencocokkan FQDN -> 198.133.219.25
    D-->>U: Langkah 4: Kirim DNS Query Response (198.133.219.25)
    U->>W: Langkah 5: Client mengirim paket langsung ke IP 198.133.219.25
```

*(Catatan klarifikasi slide 14: pada teks slide 14 tertulis pengulangan kalimat Langkah 3 "Server DNS mencocokkan FQDN...", namun diagram resmi pada slide 14 menunjukkan **Langkah 5** adalah saat **Client menggunakan alamat IP hasil resolusi `198.133.219.25` untuk mengirimkan permintaan langsung ke server tujuan `www.cisco.com`**).*

---

### 2.3 Format Pesan DNS dan Bagian Resource Record

DNS menggunakan **UDP port 53** untuk permintaan (*queries*) dan tanggapan (*responses*), dengan satu format pesan tunggal (**DNS message**) yang seragam untuk seluruh jenis kueri, respons, pesan galat, dan transfer *Resource Record* (RR).

![[kdjk-k12-dns-format-pesan-512b-06.png]]

> [!NOTE] Analisis Teknis Diagram: Struktur Pesan DNS di Atas UDP Datagram
> - **Enkapsulasi UDP:** *UDP Header* ($8\text{ bytes}$) membungkus *DNS Message* (batas tradisional hingga **$512\text{ bytes}$** dengan UDP standar).
> - **DNS Fixed Header ($12\text{ bytes}$):** Berisi ID transaksi, *flags* (Query/Response, Recursion), serta jumlah entri di masing-masing dari keempat bagian berikutnya.
> - **Empat Bagian (*Sections*) Berukuran Variabel:**
>   1. **Question (*Pertanyaan*):** Nama domain (*FQDN*) yang ingin diselesaikan, kelas domain, dan tipe kueri (mis. `A`, `AAAA`, `MX`).
>   2. **Answer (*Menjawab*):** Berisi **Resource Record (RR)** jawaban, termasuk alamat IP hasil resolusi sesuai jenis RR yang diminta.
>   3. **Authority (*Wewenang*):** Berisi RR server nama otoritatif (*NS*) untuk domain tersebut.
>   4. **Additional (*Tambahan*):** Relevan pada respons kueri saja; berisi RR pelengkap (*glue records*) agar resolusi lanjutan lebih efisien.
> - *(Catatan teknis terkait pernyataan slide 15 mengenai batas 512 byte: pada teks slide disebutkan "Jika respons DNS melebihi 512 byte, DNS Dinamis (DDNS) digunakan" — secara standar IETF/RFC, apabila respons DNS melampaui batas 512 byte pada UDP tradisional, protokol beralih menggunakan **TCP port 53** atau ekstensi **EDNS0**, sedangkan **DDNS** berfungsi untuk pembaruan otomatis pemetaan IP dinamis sebagaimana dijelaskan pada Subbab 2.4).*

---

### 2.4 DNS Dinamis (DDNS) dan Protokol WHOIS

**1. Dynamic DNS (DDNS):**
DDNS memungkinkan pengguna atau organisasi mendaftarkan nama domain/subdomain ke alamat IP publik yang berubah-ubah secara dinamis (misalnya router rumah dengan IP dinamis dari ISP).

![[kdjk-k12-ddns-pembaruan-ip-07.png]]

> [!NOTE] Analisis Teknis Diagram: Alur Pembaruan Pemetaan pada Dynamic DNS (DDNS)
> - Awalnya, `myhost.ddns-provider.com` mengarah ke alamat lama `203.0.113.2`.
> - Ketika alamat IP publik berubah secara dinamis menjadi **`203.0.113.11`**, perangkat host/router segera melapor ke **DDNS Server** (`ddns-provider.com`) (*Host informs DDNS provider of change to IP*).
> - Penyedia DDNS langsung memperbarui catatan pemetaan di *resolver* tingkat kedua/ISP sehingga saat *User* berikutnya melakukan kueri DNS, diperoleh pemetaan alamat terbaru (`203.0.113.11`).

**2. Protokol WHOIS:**
- **WHOIS** adalah protokol berbasis **TCP** (port `43`) yang digunakan untuk mengidentifikasi **pemilik dan data registrasi suatu domain Internet** melalui kueri dalam bentuk *FQDN* (misalnya lewat layanan web **ICANN Lookup** yang juga mendukung protokol penerusnya, **RDAP**).
- Dalam keamanan siber, WHOIS menjadi titik awal investigasi untuk melacak pemilik atau lokasi sumber daya Internet yang berpotensi berbahaya.

> [!navigasi] Navigasi Subbab
> [[#1. Dynamic Host Configuration Protocol (DHCP)|Sebelumnya: 1. Dynamic Host Configuration Protocol (DHCP)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Network Address Translation (NAT) dan Port Address Translation (PAT)|Selanjutnya: 3. Network Address Translation (NAT) dan Port Address Translation (PAT)]]

---

## 3. Network Address Translation (NAT) dan Port Address Translation (PAT)

### 3.1 Ruang Alamat IPv4 Privat, Stub Network, dan NAT Pool

Karena alamat IPv4 privat (RFC 1918) tidak dapat dirutekan di Internet publik, organisasi menggunakan **NAT (*Network Address Translation*)** untuk menerjemahkan alamat privat internal menjadi alamat IPv4 publik. Dengan NAT, **satu atau beberapa alamat IPv4 publik dapat dibagi bersama oleh ribuan perangkat internal** yang masing-masing memakai alamat privat unik—sekaligus menghemat pemakaian alamat IPv4 publik (meskipun solusi permanen untuk kelangkaan IPv4 dan keterbatasan NAT adalah migrasi ke **IPv6**).

![[kdjk-k12-nat-konsep-private-public-08.png]]

![[kdjk-k12-nat-stub-network-pool-09.png]]

> [!NOTE] Analisis Teknis Diagram: NAT Router di Perbatasan Stub Network dan NAT Pool
> - **Stub Network (*Jaringan Rintisan*):** Jaringan internal yang hanya memiliki **satu titik keluar** (*exit point*) menuju Internet.
> - **NAT-Enabled Border Router (*R2*):** Dikonfigurasi dengan satu atau sekumpulan alamat IPv4 publik valid yang disebut **NAT Pool**. Ketika *PC1* (`192.168.10.10`) atau *PC2* (`192.168.11.10`) di balik *R1* mengirim paket ke luar (*Server* `209.165.201.1`), paket diteruskan ke *border router* **R2** untuk ditranslasikan alamat sumber privatnya sebelum memasuki Internet publik.

---

### 3.2 Cara Kerja NAT dan Empat Kuadran Alamat

Saat *PC1* (`192.168.10.10`) menghubungi server web publik (`209.165.201.1`), router NAT *R2* mencatat pemetaan di dalam **NAT Table** menggunakan empat kategori istilah alamat:

![[kdjk-k12-nat-empat-kuadran-tabel-10.png]]

> [!NOTE] Analisis Teknis Diagram: Pemetaan Empat Istilah Alamat pada NAT Table
> - **Inside Local (`192.168.10.10`):** Alamat privat asli milik perangkat internal (*PC1*) sebagaimana terlihat dari jaringan dalam.
> - **Inside Global (`209.165.200.226`):** Alamat IP publik yang merepresentasikan *PC1* saat paket keluar melewati *R2* menuju jaringan luar.
> - **Outside Local (`209.165.201.1`):** Alamat perangkat tujuan (server web) sebagaimana terlihat oleh perangkat di jaringan dalam.
> - **Outside Global (`209.165.201.1`):** Alamat IP publik asli dari perangkat tujuan di Internet luar.

---

### 3.3 Port Address Translation (PAT / NAT Overload)

**Port Address Translation (PAT)**—juga dikenal sebagai **NAT Overload**—memungkinkan **banyak alamat IPv4 privat dipetakan secara bersamaan ke SATU (atau sedikit) alamat IPv4 publik** dengan menambahkan nomor port sumber unik untuk membedakan tiap sesi.

![[kdjk-k12-pat-nat-overload-tabel-11.png]]

> [!NOTE] Analisis Teknis Diagram: Mekanisme PAT / NAT Overload pada Dua Klien Simultan
> - **Sisi Inside (Privat):** *PC1* (`192.168.10.10`) memulai sesi TCP dengan port sumber `1555` menuju server `209.165.201.1:80`, sedangkan *PC2* (`192.168.10.11`) memulai sesi dengan port sumber `1331` menuju server `209.165.202.129:80`.
> - **Translasi di Router *R2* (NAT Table with Overload):** Kedua host dipetakan ke **alamat IP publik yang sama** (`209.165.200.226`), namun dibedakan oleh **port sumber unik** (`209.165.200.226:1555` dan `209.165.200.226:1331`).
> - **Identifikasi Sesi untuk Beragam Protokol:** Untuk **TCP/UDP**, PAT menggunakan nomor port sumber unik; sedangkan untuk protokol **ICMP** (yang tidak memiliki port), PAT menggunakan nilai **Query ID** khusus guna membedakan tiap sesi balasan ke host internal yang tepat.

Dengan kapasitas ruang port TCP/UDP sebesar 16-bit ($2^{16} = 65.536$ port, dengan port efemeral dan port tereservasi sesuai sistem), secara teoritis satu IP publik pada PAT dapat menampung hingga puluhan ribu sesi aktif bersamaan ($N_{\text{sesi, maks}} \le 65.535$ per alamat publik).

> [!navigasi] Navigasi Subbab
> [[#2. Domain Name System (DNS) dan Resolusi Nama Global|Sebelumnya: 2. Domain Name System (DNS) dan Resolusi Nama Global]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)|Selanjutnya: 4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)]]

---

## 4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)

### 4.1 File Transfer Protocol (FTP) dan Trivial FTP (TFTP)

**1. File Transfer Protocol (FTP):**
FTP dirancang untuk melakukan transfer berkas andal antara klien dan server—klien dapat mengunggah (*push*) maupun mengunduh (*pull*) berkas dari server FTP dengan membuka **dua koneksi TCP terpisah**:

![[kdjk-k12-ftp-control-data-connection-12.png]]

> [!NOTE] Analisis Teknis Diagram: Arsitektur Dua Koneksi FTP (Control vs Data Connection)
> 1. **Control Connection (Koneksi Kontrol — TCP Port 21):** Klien membuka koneksi pertama ke server khusus untuk pertukaran perintah kontrol (*commands* seperti login, navigasi direktori, `Get Data`) dan respons status.
> 2. **Data Connection (Koneksi Data — TCP Port 20 / Port Ephemeral):** Klien membuka koneksi kedua secara terpisah khusus untuk mengalirkan isi berkas yang diunduh atau diunggah berdasarkan perintah yang dikirim lewat koneksi kontrol.

**2. Trivial File Transfer Protocol (TFTP):**
TFTP adalah protokol transfer berkas yang jauh lebih ringan dan sederhana dibanding FTP (tanpa autentikasi maupun fitur manajemen direktori kompleks) yang berjalan di atas **UDP port 69** (*well-known port*).

---

### 4.2 Server Message Block (SMB) dan Komparasi Protokol Berkas

**Server Message Block (SMB)** adalah protokol berbagi sumber daya jaringan (*file and print sharing*) berbasis model **client/server request-response** yang menjadi tulang punggung jaringan Microsoft (digunakan misalnya saat menyalin berkas antar-PC lewat *Windows Explorer*).

![[kdjk-k12-smb-shared-resources-13.png]]

> [!NOTE] Analisis Teknis Diagram: Berbagi Sumber Daya Jaringan pada Protokol SMB
> - **Pertukaran Pesan:** Klien mengirimkan *SMB Requests* dan server membalas dengan *SMB Responses* untuk memulai, mengautentikasi, dan mengakhiri sesi, mengendalikan akses berkas serta printer, hingga mengirim/menerima pesan antaraplikasi.
> - **Sumber Daya Bersama (*Shared Resources*):** Server menyediakan empat kategori sumber daya bersama bagi klien di jaringan: **File systems** (direktori/drive lokal seperti `C:\_Cisco`), **Printers**, **Mail slots**, dan **APIs**.

| Fitur Perbandingan | FTP | TFTP | SMB |
| :--- | :--- | :--- | :--- |
| **Protokol Transport & Port** | **TCP** (Port `21` kontrol, `20` data) | **UDP** (Port `69`) | **TCP** (umumnya port `445`) |
| **Arsitektur Koneksi** | Kanal ganda (*Control* + *Data*) | Sesi tunggal nir-koneksi | *Client/Server Request-Response* persisten |
| **Autentikasi & Keamanan** | Ada (*username/password*, standar *plaintext*) | Tidak ada | Ada (terintegrasi autentikasi OS / sesi) |
| **Fungsi Utama** | *Upload/download* berkas utuh | Transfer ringan (*booting* / *firmware*) | Berbagi *file system*, *printer*, *mail slots*, API |

*(Catatan Praktikum Lab Slide 29: pada analisis Wireshark, tangkapan sesi FTP digunakan untuk membedah bidang dan operasi **header TCP**, sedangkan tangkapan sesi TFTP digunakan untuk membedah bidang dan operasi **header UDP**).*

> [!navigasi] Navigasi Subbab
> [[#3. Network Address Translation (NAT) dan Port Address Translation (PAT)|Sebelumnya: 3. Network Address Translation (NAT) dan Port Address Translation (PAT)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP|Selanjutnya: 5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP]]

---

## 5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP

### 5.1 Paradigma Store-and-Forward dan Alur Pengiriman Surel

**Email (Surat Elektronik)** bekerja menggunakan paradigma **simpan-dan-teruskan (*store-and-forward*)** untuk mengirim, menyimpan, dan mengambil pesan elektronik melintasi jaringan. Klien email berkomunikasi dengan *mail server* menggunakan **tiga protokol aplikasi terpisah**: **SMTP** (untuk pengiriman dan *relay*), serta **POP3** atau **IMAP** (untuk pengambilan pesan oleh klien penerima).

![[kdjk-k12-email-arsitektur-store-forward-14.png]]

> [!NOTE] Analisis Teknis Diagram: Arsitektur End-to-End Pengiriman dan Pengambilan Email
> - **Pengiriman (*Sender $\rightarrow$ ISP A Mail Server $\rightarrow$ ISP B Mail Server*):** *Sender* mengirimkan email ke `recipient@cisco.com` menuju *Mail Server ISP A* menggunakan **SMTP**. *Mail Server ISP A* meneruskan (*relay*) pesan melintasi Internet ke *Mail Server ISP B* juga menggunakan **SMTP**.
> - **Pengambilan (*ISP B Mail Server $\rightarrow$ Recipient*):** *Recipient* menarik email dari kotak masuk (*mailbox*) miliknya di *Mail Server ISP B* menggunakan protokol **IMAP** atau **POP3**.

```mermaid
flowchart LR
    S["Sender<br/>(Mail Client)"] -->|"SMTP (TCP 25)"| SA["Mail Server Pengirim<br/>(ISP A)"]
    SA -->|"SMTP Relay (TCP 25)"| SB["Mail Server Penerima<br/>(ISP B Mailbox)"]
    SB -->|"POP3 (TCP 110) / IMAP"| R["Recipient<br/>(Mail Client)"]
```

---

### 5.2 Simple Mail Transfer Protocol (SMTP)

**SMTP** mengatur proses pengiriman dan penerusan (*forwarding/relay*) email:
- **Struktur Pesan:** Format pesan SMTP wajib memuat **header pesan** (pengirim, penerima, subjek) dan **badan pesan** (*body*).
- **Port Layanan:** Proses klien SMTP terhubung ke proses server SMTP pada *well-known port* **TCP port `25`**.
- **Mekanisme Antrean (*Queue*) & *Relay*:**
  - Jika penerima merupakan akun lokal pada server tersebut, server langsung meletakkan pesan ke *mailbox* lokal.
  - Jika penerima berada di domain lain, server meneruskan pesan melalui SMTP ke server email tujuan.
  - Apabila pengiriman gagal sementara, server menyimpan pesan di **antrean (*queue*)** dan mencoba mengirim ulang secara berkala; jika tetap tidak terkirim hingga melewati batas waktu kedaluwarsa (*expiration timeout*), pesan dikembalikan ke pengirim dengan status ***undeliverable***.

---

### 5.3 Pengambilan Pesan: POP3 vs IMAP

| Aspek Perbandingan | POP3 (*Post Office Protocol v3*) | IMAP (*Internet Message Access Protocol*) |
| :--- | :--- | :--- |
| **Port & Transport** | Server mendengarkan pasif pada **TCP port `110`** | Berbasis **TCP** (port standar `143` / `993` IMAPS) |
| **Nasib Pesan di Server** | Diunduh ke klien lalu **dihapus dari server** (*download-and-delete*) | **Salinan** diunduh ke klien; **pesan asli tetap disimpan di server** hingga dihapus secara manual |
| **Manajemen Folder / Hierarki** | Pengaturan hanya di sisi lokal perangkat klien | Pengguna dapat membuat **hierarki folder langsung di server** untuk menyusun email |
| **Sinkronisasi Multi-Perangkat** | Tidak tersinkronisasi (pesan terikat pada perangkat pengunduh) | **Tersinkronisasi penuh** (penghapusan/perubahan status di klien ikut disinkronkan ke server dan perangkat lain) |
| **Siklus Sesi** | Koneksi TCP $\rightarrow$ *greeting* server $\rightarrow$ tukar perintah/tanggapan $\rightarrow$ tutup koneksi | Koneksi persisten dengan sinkronisasi direktori kotak surat server |

> [!navigasi] Navigasi Subbab
> [[#4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)|Sebelumnya: 4. Layanan Transfer dan Berbagi Berkas (FTP, TFTP, dan SMB)]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS|Selanjutnya: 6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS]]

---

## 6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS

### 6.1 Anatomi URL dan Empat Langkah Pembukaan Halaman Web

Saat pengguna mengetikkan alamat web atau **Uniform Resource Locator (URL)** ke peramban (*browser*), klien membangun koneksi ke *web server* melalui **HTTP (*Hypertext Transfer Protocol*)** dan menampilkan dokumen **HTML (*Hypertext Markup Language*)** dalam **empat langkah**:
1. **Langkah 1 (Parsing URL):** Browser menafsirkan bagian URL `http://www.cisco.com/index.html` menjadi protokol/skema (`http`), nama server (`www.cisco.com`), dan berkas spesifik yang diminta (`index.html`).
2. **Langkah 2 (HTTP Request):** Klien mengirim permintaan HTTP **`GET`** ke server untuk meminta berkas `index.html`.
3. **Langkah 3 (HTTP Response):** Server membalas dengan kode status (mis. `HTTP/1.1 200 OK`) beserta kode sumber **HTML** halaman web tersebut.
4. **Langkah 4 (Rendering):** Browser menguraikan kode HTML dan memformat tampilan visual halaman di jendela browser.

Secara lengkap, sebuah URL HTTP dapat memuat skema, domain, port spesifik, *path*, *query string*, hingga *fragment*:

![[kdjk-k12-http-anatomi-url-15.png]]

> [!NOTE] Analisis Teknis Diagram: Anatomi Lengkap Komponen URL HTTP
> Contoh URL: `http://example.com:8080/sounds/?docid=973285&format=mp4#00m00s`
> - **Scheme / Protocol (`http`):** Menentukan protokol aplikasi yang dipakai.
> - **Domain (`example.com`):** Nama *host/server* tujuan (diselesaikan ke IP lewat DNS).
> - **Port (`:8080`):** Menentukan port TCP spesifik di server yang menangani permintaan HTTP (jika tidak ditulis, *default*-nya port `80`).
> - **Path (`/sounds/`):** Lokasi direktori atau sumber daya di server.
> - **Query (`?docid=973285&format=mp4`):** Diawali karakter **`?`**, berisi pasangan `nama=nilai` yang dipisahkan `&` untuk mengirim parameter ke server.
> - **Fragment (`#00m00s`):** Diawali karakter **`#`**, merujuk ke bagian bawahan/posisi tertentu di dalam sumber daya yang diminta (mis. menit `00m00s` pada berkas audio MP4).

---

### 6.2 Operasi HTTP, Enam Metode Permintaan, dan Kode Status

**HTTP** adalah protokol *request/response* yang beroperasi secara standar pada **TCP port `80`**. Protokol HTTP standar bersifat fleksibel namun **tidak aman** karena seluruh muatan dikirim dalam bentuk teks terbuka (*plaintext*).

![[kdjk-k12-http-request-operasi-16.png]]

> [!NOTE] Analisis Teknis Diagram: Operasi HTTP Request antara Client dan Server
> - Browser mengekstrak URL dan membentuk pesan *HTTP Request* menggunakan metode **`GET /index.html HTTP/1.1`** disertai header **`Host: www.cisco.com`** (*Fully Qualified Domain Name* / FQDN) lalu mengirimkannya ke *HTTP Server* pada port TCP `80`.

**Enam Metode Permintaan (*HTTP Request Methods*) Utama:**
1. **`GET`:** Mengambil atau meminta data/sumber daya dari server.
2. **`POST`:** Mengirimkan data baru untuk diproses oleh sumber daya di server (misalnya formulir web).
3. **`PUT`:** Mengunggah atau memperbarui/mengganti sumber daya tertentu pada URI yang ditunjuk.
4. **`DELETE`:** Menghapus sumber daya yang ditentukan di server.
5. **`OPTIONS`:** Menanyakan opsi atau metode komunikasi yang didukung oleh server target.
6. **`CONNECT`:** Membentuk terowongan (*tunnel*) komunikasi menuju server melalui perantara *proxy* (umumnya dipakai untuk lalu lintas terenkripsi TLS).

**Lima Kelompok Kode Status Numerik HTTP (`1xx`–`5xx`):**

| Kelompok | Contoh Kode & Status | Makna Operasional |
| :--- | :--- | :--- |
| **`1xx` — *Informational*** | `100 Continue` | Klien dapat melanjutkan pengiriman badan permintaan karena server telah memverifikasi bagian awal permintaan |
| **`2xx` — *Success*** | `200 OK`<br/>`202 Accepted` | `200`: Permintaan berhasil dipenuhi.<br/>`202`: Permintaan telah diterima untuk diproses, namun pemrosesan belum selesai |
| **`3xx` — *Redirection*** | — | Pengalihan (*redirect*): klien perlu mengambil tindakan tambahan ke URL lain untuk menyelesaikan permintaan |
| **`4xx` — *Client Error*** | `403 Forbidden`<br/>`404 Not Found` | `403`: Server memahami permintaan, tetapi menolak akses karena pemohon tidak berwenang.<br/>`404`: Sumber daya tidak ditemukan di server (URL salah atau kedaluwarsa) |
| **`5xx` — *Server Error*** | — | Kesalahan terjadi di sisi server saat memproses permintaan yang valid |

---

### 6.3 Peningkatan Kinerja pada HTTP/2 dan Keamanan HTTPS

**1. HTTP/2:**
Dirancang untuk meningkatkan kinerja HTTP dengan mengatasi masalah latensi pada **HTTP/1.1**, sambil tetap mempertahankan format semantik *header* dan kode status yang sama.

![[kdjk-k12-http2-multiplexed-streams-17.png]]

> [!NOTE] Analisis Teknis Diagram: Perbandingan Independent Streams (HTTP/1.1) vs Multiplexed Streams (HTTP/2)
> - **HTTP/1.1 (*Independent Streams*, atas):** Untuk mengambil tiga sumber daya (`resource.html`, `resource.png`, `resource.js`), browser harus membuka beberapa sesi TCP paralel secara terpisah atau mengantrekan permintaan (*head-of-line blocking*).
> - **HTTP/2 (*Multiplexed Streams*, bawah):** Seluruh sumber daya dikirimkan secara bersamaan (*multiplexed*) melalui **satu sesi TCP tunggal** (*catatan visual slide 42: label di bawah PC pada bagian bawah diagram masih tertulis "HTTP 1.1" karena kesalahan label salin-tempel di gambar asli, namun diagram tersebut merepresentasikan **HTTP/2***).
> - **Empat Fitur Kunci HTTP/2 (Penting bagi Analis Keamanan Siber):**
>   1. **Multiplexing:** Banyak aliran (*streams*) permintaan dan respons berjalan serentak dalam 1 koneksi TCP.
>   2. **Server PUSH:** Server dapat langsung mendorong sumber daya terkait (mis. CSS/JS) ke klien sebelum diminta eksplisit.
>   3. **Protokol Biner (*Binary Framing*):** Menggantikan format teks biasa pada HTTP/1.1 agar parsing lebih cepat dan ringkas.
>   4. **Kompresi Header (*HPACK*):** Memperkecil ukuran *header* HTTP yang berulang untuk menekan latensi.

**2. Mengamankan HTTP — HTTPS (HTTP Secure):**
- **HTTPS** menggabungkan mekanisme *request-response* HTTP dengan **autentikasi dan enkripsi** guna melindungi kerahasiaan informasi sensitif yang melintasi Internet.
- Aliran data HTTP dienkripsi menggunakan **SSL (*Secure Sockets Layer*)** atau penerusnya **TLS (*Transport Layer Security*)** sebelum ditransportasikan melintasi jaringan (TCP port `443`).
- Standar **HTTP/2 over TLS (HTTPS/2)** secara spesifik mensyaratkan penggunaan ekstensi **ALPN (*Application-Layer Protocol Negotiation*)** pada **TLS 1.2 atau versi yang lebih baru**.
- *(Catatan Praktikum Lab Slide 44: pada Wireshark, lalu lintas HTTP terbaca sebagai plaintext, sedangkan lalu lintas HTTPS menunjukkan jabat tangan TLS dan payload terenkripsi).*

> [!navigasi] Navigasi Subbab
> [[#5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP|Sebelumnya: 5. Arsitektur Layanan Surel (Email): SMTP, POP3, dan IMAP]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K12: Layanan Jaringan dan Aplikasi-aplikasi Internet</b>"]

    Root --> B1["<b>1. DHCP (Konfigurasi Otomatis)</b>"]
    Root --> B2["<b>2. DNS (Resolusi Nama)</b>"]
    Root --> B3["<b>3. NAT & PAT (Translasi Alamat)</b>"]
    Root --> B4["<b>4. Transfer & Berbagi Berkas</b>"]
    Root --> B5["<b>5. Layanan Surel (Email)</b>"]
    Root --> B6["<b>6. Layanan Web (HTTP/HTTPS)</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Fungsi & Lease Pool</b><br/>- Otomasi IPv4, mask, gateway dari IP pool<br/>- Alokasi berlaku selama periode sewa (lease)"]
    B1 --> B1_2["<b>Siklus DORA (UDP)</b><br/>- DISCOVER -> OFFER -> REQUEST -> ACK<br/>- Jika tawaran tidak valid: kirim DHCPNAK & ulangi"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Hirarki & Resolusi DNS</b><br/>- Pohon: Root -> TLD -> Second-Level -> Subdomain<br/>- Cek cache lokal -> recursive query -> UDP port 53"]
    B2 --> B2_2["<b>DDNS & Protokol WHOIS</b><br/>- DDNS perbarui pemetaan IP publik yang dinamis<br/>- WHOIS (TCP) lacak data registrasi domain via FQDN"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>NAT Empat Kuadran</b><br/>- Terjemahkan IP privat ke publik di border router<br/>- Inside/Outside Local vs Inside/Outside Global"]
    B3 --> B3_2["<b>PAT (NAT Overload)</b><br/>- Petakan banyak IP privat ke 1 IP publik<br/>- Bedakan tiap sesi dengan port sumber TCP/UDP unik"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>FTP & TFTP</b><br/>- FTP: 2 koneksi TCP (Control + Data)<br/>- TFTP: transfer ringan tanpa login via UDP port 69"]
    B4 --> B4_2["<b>SMB (Server Message Block)</b><br/>- Request-response berbagi file, printer, mail slots<br/>- Tulang punggung jaringan Windows Explorer"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Pengiriman SMTP (TCP 25)</b><br/>- Store-and-forward antar mail server via antrean<br/>- Gagal melewati batas waktu -> status undeliverable"]
    B5 --> B5_2["<b>Pengambilan POP3 vs IMAP</b><br/>- POP3 (TCP 110): unduh & hapus dari server<br/>- IMAP: salinan diunduh, folder & hapus tersinkron di server"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>URL, Metode & Kode Status</b><br/>- URL: scheme, domain, port, path, query (?), fragment (#)<br/>- 6 metode (GET..CONNECT); status 1xx–5xx di TCP 80"]
    B6 --> B6_2["<b>HTTP/2 & HTTPS (TLS)</b><br/>- HTTP/2: multiplexing 1 TCP, Server PUSH, biner, kompresi header<br/>- HTTPS: enkripsi SSL/TLS + ALPN (TLS 1.2+) untuk keamanan"]
```

> [!navigasi] Navigasi Subbab
> [[#6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS|Sebelumnya: 6. Layanan Web: URL, HTTP/1.1, HTTP/2, dan HTTPS]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[Sesi UTS_KDJK|Halaman Utama Mata Kuliah]]
