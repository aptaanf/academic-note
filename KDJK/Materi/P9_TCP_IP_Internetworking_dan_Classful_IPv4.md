---
title: "TCP/IP Internetworking: Konsep, Arsitektur, Protokol IP, dan Pengalamatan Classful IPv4"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "P9"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-11-02
---

# P9: TCP/IP Internetworking, Protokol IP, dan Pengalamatan Classful IPv4

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P8_Packet_Switching_Networks|P8: Jaringan Packet-Switching dan Algoritma Perutean]] | 🏠 **Index Matkul:** [[KDJK|Halaman Utama Mata Kuliah]] | ▶️ **Selanjutnya:** [[P10_Subnetting_CIDR_dan_IPv6|P10: Subnetting, CIDR, dan IPv6]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-9 ini membedah fondasi fundamental dari **Internetworking** dan **TCP/IP Protocol Suite** sebagai arsitektur komunikasi yang mendasari jaringan Internet global. Pembahasan diawali dengan latar belakang filosofis perlunya internetworking untuk menjembatani heterogenitas perangkat keras jaringan lokal (*LAN*) dan luas (*WAN*), disusul dengan komparasi arsitektural antara model referensi OSI 7-lapisan dan TCP/IP 4/5-lapisan. Selanjutnya, diuraikan prinsip kerja protokol utama **Internet Protocol (IP)** yang mengusung paradigma *best-effort, connectionless, datagram-based packet transfer*, dekonstruksi struktur field header IPv4 20-byte, serta perhitungan matematis *Header Checksum* berbasis aritmatika *1's complement*. Masalah perbedaan kapasitas fisik media transmisi dijembatani melalui mekanisme **Maximum Transmission Unit (MTU)**, fragmentasi datagram pada router, serta penundaan *reassembly* di host tujuan. Dokumen ini kemudian mengkaji secara komprehensif sistem pengalamatan hierarkis **Classful IPv4** (Kelas A hingga E), aturan penetapan alamat jaringan/host, krisis pemborosan dan kelangkaan alamat (*address exhaustion*), alokasi **IP Privat (RFC 1918)**, studi kasus perutean multi-subnet, serta diakhiri dengan prosedur diagnostik praktis (*ping*, *traceroute*, *ipconfig*, *netstat*) dan penanganan galat jaringan.

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Konsep Dasar Internetworking dan Taksonomi Lingkup Spasial Jaringan|1. Konsep Dasar Internetworking & Lingkup Spasial Jaringan]]
>   - [[#1.1 Motivasi Internetworking: Heterogenitas dan Skalabilitas|1.1 Motivasi Internetworking: Heterogenitas dan Skalabilitas]]
>   - [[#1.2 Taksonomi Jaringan Berdasarkan Cakupan Geografis (Spatial Scope)|1.2 Taksonomi Jaringan Berdasarkan Cakupan Geografis]]
>   - [[#1.3 Perbedaan Semantik Formal: Internet vs. internet|1.3 Perbedaan Semantik Formal: Internet vs. internet]]
>   - [[#1.4 Paradigma Intranet, Extranet, dan Internet Terbuka|1.4 Paradigma Intranet, Extranet, dan Internet Terbuka]]
> - [[#2. Arsitektur TCP/IP Protocol Suite dan Komparasi Model OSI|2. Arsitektur TCP/IP Protocol Suite & Komparasi Model OSI]]
>   - [[#2.1 Pemetaan Model OSI 7-Lapisan terhadap TCP/IP|2.1 Pemetaan Model OSI terhadap TCP/IP]]
>   - [[#2.2 Arsitektur Protokol TCP/IP dan Dua Layanan Transport Utama|2.2 Arsitektur Protokol TCP/IP & Dua Layanan Transport]]
>   - [[#2.3 Protokol Pendukung Lapisan Internet: ICMP, IGMP, ARP, dan RARP|2.3 Protokol Pendukung Lapisan Internet]]
>   - [[#2.4 Pendekatan Internet Protocol (IP) dan Konkatenasi Antar-Jaringan|2.4 Pendekatan Internet Protocol & Konkatenasi Jaringan]]
> - [[#3. Mekanisme Enkapsulasi, Protocol Data Unit (PDU), dan Tingkat Pengalamatan|3. Enkapsulasi, PDU, dan Tingkat Pengalamatan]]
>   - [[#3.1 Siklus Hidup Data: Enkapsulasi dan Dekapsulasi PDU|3.1 Siklus Hidup Data: Enkapsulasi dan Dekapsulasi PDU]]
>   - [[#3.2 Tiga Tingkat Pengalamatan dalam TCP/IP (MAC, IP, dan Port)|3.2 Tiga Tingkat Pengalamatan dalam TCP/IP]]
>   - [[#3.3 Hubungan Implementasi Perangkat Keras vs. Perangkat Lunak|3.3 Hubungan Perangkat Keras vs Perangkat Lunak]]
> - [[#4. Model Layanan Internet Protocol (IP) dan Format Header IPv4|4. Model Layanan IP dan Format Header IPv4]]
>   - [[#4.1 Tiga Karakteristik Utama Model Layanan IP|4.1 Tiga Karakteristik Utama Model Layanan IP]]
>   - [[#4.2 Dekonstruksi Struktur Field Header IPv4 (RFC 791)|4.2 Dekonstruksi Struktur Field Header IPv4]]
>   - [[#4.3 Mekanisme dan Algoritma Perhitungan Header Checksum (1's Complement Sum)|4.3 Algoritma Perhitungan Header Checksum]]
>   - [[#4.4 Siklus Pemrosesan Header IP pada Setiap Hop Router|4.4 Siklus Pemrosesan Header IP pada Router]]
> - [[#5. Maximum Transmission Unit (MTU), Fragmentasi, dan Reassembly Datagram|5. MTU, Fragmentasi, dan Reassembly Datagram]]
>   - [[#5.1 Hakikat Batasan Fisik Perangkat Keras: Konsep MTU|5.1 Hakikat Batasan Fisik Perangkat Keras: MTU]]
>   - [[#5.2 Perbandingan Overhead Header dan MTU Berbagai Teknologi Jaringan|5.2 Perbandingan Overhead Header dan MTU]]
>   - [[#5.3 Strategi dan Aturan Fragmentasi IP|5.3 Strategi dan Aturan Fragmentasi IP]]
>   - [[#5.4 Analisis Tracing Matematis Proses Fragmentasi|5.4 Analisis Tracing Matematis Proses Fragmentasi]]
> - [[#6. Pengalamatan Classful IPv4: Format, Struktur Kelas, dan Aturan Alokasi|6. Pengalamatan Classful IPv4]]
>   - [[#6.1 Anatomi Alamat IPv4 (32-Bit Dotted-Decimal Notation)|6.1 Anatomi Alamat IPv4 (Dotted-Decimal Notation)]]
>   - [[#6.2 Badan Pengelola dan Registrasi Alamat Global (IANA & RIR)|6.2 Badan Pengelola dan Registrasi Alamat Global]]
>   - [[#6.3 Dekonstruksi Kelas Alamat IPv4: Kelas A hingga E|6.3 Dekonstruksi Kelas Alamat IPv4: Kelas A hingga E]]
>   - [[#6.4 Aturan Baku Pengalamatan IP (Addressing Rules)|6.4 Aturan Baku Pengalamatan IP]]
> - [[#7. Masalah Classful IP, Krisis Kehabisan Alamat, dan Alokasi Private IP (RFC 1918)|7. Masalah Classful IP dan Alokasi Private IP (RFC 1918)]]
>   - [[#7.1 Masalah Efisiensi Alokasi dan Gejala Address Exhaustion|7.1 Masalah Efisiensi Alokasi & Address Exhaustion]]
>   - [[#7.2 Solusi Penyelamat: Alokasi Ruang Alamat IP Privat (RFC 1918)|7.2 Solusi Penyelamat: Alokasi IP Privat (RFC 1918)]]
>   - [[#7.3 Perbandingan Karakteristik IP Publik vs. IP Privat|7.3 Perbandingan IP Publik vs IP Privat]]
> - [[#8. Studi Kasus Topologi Subnetting Router dan Bedah Assignment Kuliah|8. Studi Kasus Topologi Subnetting & Bedah Assignment]]
>   - [[#8.1 Parsing dan Dekomposisi Alamat IP Contoh Perkuliahan|8.1 Parsing dan Dekomposisi Alamat IP]]
>   - [[#8.2 Studi Kasus Interkoneksi Tiga Jaringan Melalui Multi-Homed Router|8.2 Studi Kasus Interkoneksi Multi-Homed Router]]
>   - [[#8.3 Pembahasan Assignment #1: Klasifikasi Alamat Publik vs. Privat|8.3 Pembahasan Assignment #1 (Publik vs Privat)]]
>   - [[#8.4 Pembahasan Assignment #2: Penentuan Kelas, NetID, dan HostID|8.4 Pembahasan Assignment #2 (Kelas, NetID, HostID)]]
> - [[#9. Studi Kasus Implementasi Klien (Windows 9x) dan Utilitas Pengujian Jaringan|9. Implementasi Klien Windows 9x & Pengujian Jaringan]]
>   - [[#9.1 Konfigurasi Parameter Klien TCP/IP|9.1 Konfigurasi Parameter Klien TCP/IP]]
>   - [[#9.2 Taksonomi Perangkat Diagnostik Jaringan (ping, tracert, ipconfig, netstat)|9.2 Taksonomi Perangkat Diagnostik Jaringan]]
>   - [[#9.3 Prosedur Diagnostik Bertahap (Sistematika Uji Loopback ke Remote)|9.3 Prosedur Diagnostik Bertahap]]
>   - [[#9.4 Analisis Kode Galat Pengujian Jaringan|9.4 Analisis Kode Galat Pengujian Jaringan]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|📝 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Konsep Dasar Internetworking dan Taksonomi Lingkup Spasial Jaringan

### 1.1 Motivasi Internetworking: Heterogenitas dan Skalabilitas
Di dunia nyata, tidak ada satu pun teknologi jaringan fisik tunggal yang mampu memenuhi seluruh kebutuhan komunikasi data (*no single networking technology is best for all needs*). Setiap teknologi perangkat keras dirancang dengan batasan desain (*constraints*) dan optimasi tertentu:
- **Teknologi Local Area Network (LAN):** Seperti Ethernet ($802.3$) dan Wi-Fi ($802.11$), dioptimalkan untuk menyediakan kecepatan transfer data yang sangat tinggi (*high-speed*) pada jarak geografis yang terbatas (ruangan, gedung, atau kampus).
- **Teknologi Wide Area Network (WAN):** Seperti Frame Relay, ATM, leased-lines, dan transmisi kabel laut/satelit, dioptimalkan untuk transmisi jarak jauh (*large areas* / lintas benua), namun memiliki biaya per bit yang tinggi, latensi perambatan yang lebih besar, serta *throughput* yang dibatasi oleh infrastruktur telekomunikasi publik.

Sebuah organisasi skala menengah hingga besar yang memiliki kebutuhan operasional yang beragam pasti memerlukan berbagai jenis jaringan fisik yang berbeda. Masalah mendasar muncul: **bagaimana menghubungkan sistem-sistem jaringan yang heterogen dan tidak kompatibel (*incompatible*) tersebut agar dapat saling berkomunikasi secara universal?**

Jawabannya adalah **Internetworking**:
> **Definisi Formal Internetworking:**  
> Suatu konsep dan metodologi arsitektural untuk menginterkoneksikan berbagai jenis jaringan komputer yang berbeda (*heterogeneous networks*) sedemikian rupa sehingga setiap pasangan host yang terhubung pada jaringan-jaringan tersebut dapat saling bertukar paket data secara transparan, universal, dan independen terhadap perangkat keras yang mendasarinya.

Internetworking memisahkan dua ranah:
1. **Perangkat Lunak (Software):** Protokol lapisan atas yang berjalan pada seluruh komputer terhubung menyediakan layanan universal (*universal service*), antarmuka pemrograman terpadu (*API/Socket*), serta format pengalamatan logis yang seragam.
2. **Perangkat Keras (Hardware):** Seluruh komputer, kartu antarmuka jaringan (*NIC*), kabel, gelombang radio, dan router perantara menyediakan koneksi fisik dan transmisi bit data nyata.

---

### 1.2 Taksonomi Jaringan Berdasarkan Cakupan Geografis (Spatial Scope)

Jaringan komputer diklasifikasikan ke dalam hierarki lingkaran konsentris berdasarkan jangkauan fisik / wilayah spasial yang dilayaninya:

![[kdjk-p9-network-types-spatial-scope-01.png]]

> [!NOTE] Analisis Teknis Gambar 1: Spektrum Taksonomi Jaringan Komputer Berdasarkan Skala Spasial
> - **Struktur Konsentris:** Diagram di atas mengilustrasikan pembagian jaringan dari skala mikro hingga makro global.
> - **Tingkatan Spasial Fisik:**
>   - **Nano-network:** Komunikasi antar-nanomesin pada tingkat molekuler/mikroskopis ($< 1 \text{ mm}$).
>   - **BAN (Body Area Network):** Jaringan perangkat sensor biomedis di sekeliling tubuh manusia ($\approx 1 \text{ meter}$).
>   - **PAN (Personal Area Network):** Jaringan nirkabel pribadi (contoh: Bluetooth, ZigBee, koneksi smartphone ke earphone/smartwatch, radius $\approx 10 \text{ meter}$).
>   - **LAN (Local Area Network):** Menghubungkan host dalam satu ruangan, kantor, atau gedung laboratorium ($\approx 100 \text{ meter} - 1 \text{ km}$).
>   - **CAN (Campus Area Network):** Menggabungkan beberapa LAN dalam satu area kampus universitas atau kompleks industri terpadu.
>   - **MAN (Metropolitan Area Network):** Melingkupi satu kawasan kota madya atau distrik perkotaan ($\approx 10 - 50 \text{ km}$).
>   - **RAN (Regional Area Network):** Jaringan yang melayani cakupan satu provinsi atau kawasan regional geografi tertentu.
>   - **WAN (Wide Area Network):** Jaringan yang menjangkau negara, benua, hingga komunikasi satelit antariksa ($> 1000 \text{ km}$).
> - **Domain Akses Logis:**
>   - **Intranet:** Jaringan internal privat organisasi (*intra* = di dalam).
>   - **Extranet:** Jaringan privat yang diperluas secara aman ke pihak eksternal tepercaya seperti mitra bisnis, vendor, atau pelanggan (*extra* = di luar).
>   - **Internet:** Jaringan global interkoneksi publik sedunia (*inter* = di antara / antar-jaringan).

---

### 1.3 Perbedaan Semantik Formal: Internet vs. internet

Dalam literatur resmi rekayasa jaringan (khususnya dokumen RFC IETF), penulisan kata "Internet" dengan huruf kapital memiliki makna teknis yang berbeda secara substansial dibandingkan dengan huruf kecil:

```mermaid
flowchart TD
    subgraph Small_i["internet (Huruf Kecil 'i')"]
        A["Koleksi sembarang dua atau lebih jaringan fisik"] --> B["Dihubungkan oleh router/gateway bersama"]
        B --> C["Bisa berupa jaringan privat lokal antara dua perusahaan<br/>(Contoh: Koneksi tertutup Microsoft & Google)"]
    end
    subgraph Big_I["Internet (Huruf Besar 'I')"]
        D["Sistem jaringan global publik terbesar di bumi"] --> E["Mengimplementasikan TCP/IP Protocol Suite"]
        E --> F["Pengalamatan IP dan nama domain (DNS) diatur secara terpusat oleh IANA/ICANN"]
    end
```

| Parameter | `internet` (Huruf Kecil / *Generic Internetwork*) | `Internet` (Huruf Kapital / *Global Internet*) |
| :--- | :--- | :--- |
| **Definisi Etimologis** | Singkatan dari *internetwork* (berasal dari kata *inter* yang berarti "antar/di antara" dan *network*). | Entitas jaringan global spesifik yang menghubungkan jutaan jaringan komputer di seluruh dunia. |
| **Kepemilikan & Akses** | Dapat dimiliki oleh dua organisasi privat atau lebih (misal: *interkoneksi leased-line antarkantor*). Akses bersifat privat/terbatas. | Bersifat publik, terbuka untuk siapa saja di seluruh dunia (*open, public network*). |
| **Regulasi Pengalamatan** | Bebas menggunakan penomoran IP privat atau pengalamatan internal tanpa perlu mendaftar ke badan global. | Pengalamatan IP publik dan domain DNS wajib dikoordinasikan dan dialokasikan oleh otoritas resmi (IANA/ICANN, RIR). |
| **Sejarah Penamaan** | Dicetuskan pertama kali pada spesifikasi formal TCP dalam **RFC 675** (Desember 1974) oleh Vint Cerf, Yogen Dalal, dan Carl Sunshine. | Mulai distandarkan secara masif pada awal tahun 1980-an ketika ARPANET beralih dari protokol NCP ke TCP/IP (1 Januari 1983). |

---

### 1.4 Paradigma Intranet, Extranet, dan Internet Terbuka

1. **Intranet (*Inside*):**  
   Infrastruktur jaringan yang menggunakan teknologi Internet (IP, HTTP, SMTP) yang diproteksi secara ketat di dalam dinding api (*firewall*) organisasi. Hanya karyawan sah yang dapat mengakses server file, basis data internal, dan sistem operasional perusahaan.
2. **Extranet (*Outside*):**  
   Bagian dari intranet yang diberikan otorisasi akses khusus kepada entitas luar yang berkolaborasi dengan perusahaan (seperti mitra rantai pasok, distributor, perbankan, atau klien korporat) melalui kanal terenkripsi VPN (*Virtual Private Network*).
3. **Internet (*Between*):**  
   Infrastruktur komunikasi global tanpa batas yang menghubungkan institusi akademik, komersial, militer, pemerintahan, dan pengguna rumahan melalui protokol standar TCP/IP.

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#2. Arsitektur TCP/IP Protocol Suite dan Komparasi Model OSI|Selanjutnya: 2. Arsitektur TCP/IP Suite & Komparasi OSI]]

---

## 2. Arsitektur TCP/IP Protocol Suite dan Komparasi Model OSI

### 2.1 Pemetaan Model OSI 7-Lapisan terhadap TCP/IP

Model OSI (*Open Systems Interconnection*) diciptakan oleh ISO sebagai kerangka referensi teoretis 7-lapisan, sedangkan model TCP/IP dikembangkan oleh DARPA (*Department of Defense - DoD*) berbasis implementasi riil praktis yang tangguh.

```mermaid
flowchart LR
    subgraph OSI["Model Referensi OSI (7 Layer)"]
        L7["7. Application"]
        L6["6. Presentation"]
        L5["5. Session"]
        L4["4. Transport"]
        L3["3. Network"]
        L2["2. Data Link"]
        L1["1. Physical"]
    end

    subgraph TCPIP["Model Protokol TCP/IP (4/5 Layer)"]
        T4["Application Layer<br/>(HTTP, SMTP, FTP, DNS, SNMP, TFTP, NFS)"]
        T3["Transport Layer<br/>(TCP, UDP)"]
        T2["Internet Layer<br/>(IP, ICMP, IGMP, ARP, RARP)"]
        T1["Network Interface / Subnetwork Layer<br/>(Ethernet, Wi-Fi, PPP, FDDI, ATM)"]
    end

    L7 --> T4
    L6 --> T4
    L5 --> T4
    L4 --> T3
    L3 --> T2
    L2 --> T1
    L1 --> T1
```

- Pada arsitektur TCP/IP, fungsi lapisan **Sesi (Session)** dan **Presentasi (Presentation)** pada model OSI tidak diwujudkan sebagai lapisan terpisah, melainkan dilebur langsung ke dalam pustaka aplikasi (*Application Layer*).
- Dua lapisan terbawah OSI (Data Link dan Physical) dikelompokkan dalam TCP/IP sebagai **Network Interface Layer** (atau *Link Layer* / *Underlying Network*), karena arsitektur Internet dirancang agnostik terhadap teknologi transmisi fisik.

---

### 2.2 Arsitektur Protokol TCP/IP dan Dua Layanan Transport Utama

Model TCP/IP menyediakan dua layanan komunikasi transport ujung-ke-ujung (*End-to-End*) yang mendasar:

![[kdjk-p9-tcp-ip-protocol-suite-architecture-02.png]]

> [!NOTE] Analisis Teknis Gambar 2: Struktur Tumpukan Protokol TCP/IP (Hourglass Architecture)
> - **Model Jam Pasir (*Hourglass Model*):** Protokol Internet (IP) menempati posisi leher sempit (*narrow waist*) di tengah arsitektur. Apapun protokol aplikasinya di atas dan apapun teknologi fisik jaringan di bawah, seluruh aliran trafik **wajib** melewati lapisan IP tunggal.
> - **Dua Layanan Transport di Lapisan 4:**
>   1. **Reliable Stream Service (TCP - Transmission Control Protocol):**  
>      Menyediakan transfer data berbasis aliran bita (*byte-stream*), berorientasi koneksi (*connection-oriented*), dengan jaminan keutuhan, bebas galat (*error-free*), terurut rapi (*in-order*), serta dilengkapi kendali aliran (*flow control*) dan kendali kongesti (*congestion control*). Digunakan oleh HTTP (Web), SMTP (Email), FTP (File Transfer).
>   2. **User Datagram Service (UDP - User Datagram Protocol):**  
>      Menyediakan transfer pesan mandiri (*datagram*) nir-koneksi (*connectionless*), tanpa jaminan tiba (*unreliable*), tanpa nomor urut, dan tanpa kendali laju. Menawarkan latensi minimal dan overhead paling rendah. Digunakan oleh DNS (pencarian nama domain), RTP (transmisi multimedia / VoIP / video konferensi), SNMP, dan TFTP.
> - **Lapisan Bawah (Diverse Network Technologies):** IP dapat meluncur di atas berbagai antarmuka heterogen (*Network Interface 1, 2, 3*) seperti Ethernet, FDDI, PPP, atau Token Ring.

---

### 2.3 Protokol Pendukung Lapisan Internet: ICMP, IGMP, ARP, dan RARP

Lapisan Internet bukan hanya menjalankan protokol IP, tetapi didukung oleh sekumpulan protokol kendali dan resolusi alamat:
1. **ICMP (Internet Control Message Protocol - RFC 792):**  
   Mekanisme pelaporan kesalahan dan umpan balik diagnostik operasional bagi IP (misalnya: paket kedaluwarsa via *TTL Exceeded*, rute tak sampai via *Destination Unreachable*, atau pengujian konektivitas via *Echo Request/Reply*).
2. **IGMP (Internet Group Management Protocol - RFC 1112):**  
   Protokol manajemen keanggotaan grup transmisi ganda (*IP Multicast*), memungkinkan router mengetahui host lokal mana saja yang berlangganan aliran multicast tertentu.
3. **ARP (Address Resolution Protocol - RFC 826):**  
   Menerjemahkan alamat logis 32-bit (IP Address) menjadi alamat fisik 48-bit (MAC Address) pada jaringan siaran lokal (*LAN*).
4. **RARP (Reverse Address Resolution Protocol - RFC 903):**  
   Kebalikan dari ARP; digunakan oleh komputer tanpa disk (*diskless workstation*) saat *booting* untuk mengetahui alamat IP logisnya sendiri berdasarkan alamat fisik MAC perangkat keras yang tertanam di NIC.

---

### 2.4 Pendekatan Internet Protocol (IP) dan Konkatenasi Antar-Jaringan

Prinsip perutean paket IP beroperasi secara bertahap antar-simpul (*hop-by-hop forwarding*). Paket bergerak dari host sumber melintasi rangkaian router perantara:
$$\text{Host A (IP)} \longrightarrow \text{Router } 1 \longrightarrow \text{Router } 2 \longrightarrow \dots \longrightarrow \text{Router } N \longrightarrow \text{Host B (IP)}$$

Setiap router perantara hanya bertugas memeriksa alamat IP tujuan (*Destination IP Address*), mencocokkannya dengan tabel perutean (*routing table*), dan menentukan simpul hop berikutnya (*next hop*).

![[kdjk-p9-concatenation-networks-protocol-stack-04.png]]

> [!NOTE] Analisis Teknis Gambar 3: Konkatenasi Jaringan Heterogen dan Transformasi Lapisan Taut Data
> - **Topologi Multi-Hop:** Diagram memperlihatkan komunikasi dari Host $H_1$ (pada Jaringan Ethernet 2) menuju Host $H_8$ (pada Jaringan Ethernet 1) melalui rantai router $R_1, R_2, R_3$.
> - **Teknologi Link yang Dilewati:**
>   - Segmen 1 ($H_1 \to R_1$): Ethernet (ETH)
>   - Segmen 2 ($R_1 \to R_2$): FDDI (Fiber Distributed Data Interface)
>   - Segmen 3 ($R_2 \to R_3$): Point-to-Point Protocol (PPP)
>   - Segmen 4 ($R_3 \to H_8$): Ethernet (ETH)
> - **Tumpukan Protokol (*Protocol Stack*):**
>   - Host Ujung ($H_1$ dan $H_8$) mengimplementasikan tumpukan protokol lengkap: **Application $\to$ TCP $\to$ IP $\to$ Data Link (ETH)**.
>   - Simpul Perantara / Router ($R_1, R_2, R_3$) hanya mengimplementasikan hingga **Lapisan Internet (IP)**. Router tidak memproses header TCP apalagi data aplikasi!
>   - **Transduksi Antarmuka:** Di Router $R_1$, frame Ethernet dilepas (*decapsulated*), paket IP diekstrak dan diperiksa rutenya, lalu paket IP dibungkus ulang (*re-encapsulated*) ke dalam format frame FDDI untuk diteruskan ke $R_2$.

> [!navigasi] Navigasi Subbab
> ◀️ [[#1. Konsep Dasar Internetworking dan Taksonomi Lingkup Spasial Jaringan|Sebelumnya: 1. Konsep Dasar Internetworking]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#3. Mekanisme Enkapsulasi, Protocol Data Unit (PDU), dan Tingkat Pengalamatan|Selanjutnya: 3. Enkapsulasi, PDU, dan Pengalamatan]]

---

## 3. Mekanisme Enkapsulasi, Protocol Data Unit (PDU), dan Tingkat Pengalamatan

### 3.1 Siklus Hidup Data: Enkapsulasi dan Dekapsulasi PDU

Ketika aplikasi pengguna (misalnya peramban web melakukan `HTTP GET`) mengirimkan data, informasi tersebut turun melintasi setiap lapisan protokol dan mengalami proses **Enkapsulasi** (penambahan informasi kendali berupa *header* dan *trailer*).

![[kdjk-p9-encapsulation-pdu-layers-03.png]]

> [!NOTE] Analisis Teknis Gambar 4: Hierarki Enkapsulasi Protokol dan Nomenklatur PDU
> - **Lapisan Aplikasi (L5/L7):** Menghasilkan data pesan murni dengan PDU bernama **Message** (contoh: *HTTP Request*).
> - **Lapisan Transport (L4):** Membungkus pesan aplikasi dengan **TCP Header** (berisi nomor port sumber dan tujuan) menghasilkan PDU bernama **Segment**.
> - **Lapisan Internet (L3):** Membungkus segmen transport dengan **IP Header** (berisi alamat IP sumber dan tujuan, tipe protokol) menghasilkan PDU bernama **Packet** atau **Datagram**.
> - **Lapisan Antarmuka Jaringan (L2/L1):** Membungkus paket IP dengan **Ethernet Header** (alamat MAC sumber & tujuan, tipe protokol) di awal serta **Frame Check Sequence (FCS / CRC-32)** di akhir trailer, menghasilkan PDU bernama **Frame**.
> - Di sisi penerima, proses dibalik secara simetris (**Dekapsulasi**): trailer dan header diperiksa integritasnya, dilepas satu per satu, dan beban muatan (*payload*) diteruskan ke lapisan atas yang sesuai.

---

### 3.2 Tiga Tingkat Pengalamatan dalam TCP/IP (MAC, IP, dan Port)

Dalam arsitektur TCP/IP, komunikasi yang sukses menuntut tiga lapisan identifikasi alamat yang independen namun saling berkolaborasi:

```mermaid
flowchart TD
    subgraph A3["Alamat Port (L4 - Transport)"]
        P["16-bit Port Number<br/>(Contoh: HTTP Port 80, DNS 53, SMTP 25)<br/>Mengidentifikasi proses aplikasi spesifik di dalam host"]
    end
    subgraph A2["Alamat IP (L3 - Internet)"]
        I["32-bit Logical IP Address<br/>(Contoh: 172.17.1.212)<br/>Mengidentifikasi antarmuka logis host secara global & menentukan rute"]
    end
    subgraph A1["Alamat Fisik / MAC (L2 - Datalink)"]
        M["48-bit Physical Hardware Address<br/>(Contoh: 00-16-36-4B-08-B7)<br/>Mengidentifikasi kartu fisik NIC pada jaringan lokal / segmen hop"]
    end

    P --> I --> M
```

1. **Alamat Fisik (MAC Address / L2 - 6 Byte / 48 Bit):**
   - Ditetapkan secara permanen (*burned-in*) ke dalam chip Network Interface Card (NIC).
   - Format: 12 digit heksadesimal dipisahkan tanda titik dua atau tanda hubung (misal: `00:90:27:96:68:07`).
   - Struktur bit:
     - 24 bit pertama ($3$ oktet pertama): **OUI (Organizationally Unique Identifier)** yang dialokasikan oleh IEEE untuk produsen kartu jaringan (misal: `00:90:27` untuk vendor Intel).
     - 24 bit kedua ($3$ oktet terakhir): Nomor seri unik perangkat (*device serial number*).
2. **Alamat Logis (IP Address / L3 - 4 Byte / 32 Bit):**
   - Dikonfigurasikan secara dinamis (via DHCP) atau statis oleh administrator jaringan.
   - Bersifat global, hierarkis, dan independen terhadap lokasi fisik perangkat keras.
   - Berfungsi sebagai dasar pengambilan keputusan perutean (*routing decision*) dari ujung ke ujung.
3. **Alamat Layanan (Port Address / L4 - 2 Byte / 16 Bit):**
   - Rentang nilai: $0$ hingga $65.535$.
   - Berfungsi melakukan demultiplexing data kepada proses perangkat lunak / soket aplikasi spesifik yang berjalan di dalam sistem operasi host.

---

### 3.3 Hubungan Implementasi Perangkat Keras vs. Perangkat Lunak

Tabel pembagian tanggung jawab sistem dalam menangani ketiga jenis pengalamatan:

![[kdjk-p9-addressing-layers-implementation-08.png]]

> [!NOTE] Analisis Teknis Gambar 5: Pemetaan Lapisan Protokol ke Implementasi Sistem Komputer
> - **Lapisan L1 & L2 (Datalink & Fisik):** Dijalankan pada tingkat **Perangkat Keras (Hardware)**, yaitu modul fisik **NIC (Network Interface Card / Ethernet Card)**. Bertanggung jawab terhadap pensinyalan fisik, framing, dan verifikasi MAC address.
> - **Lapisan L3 (Internet):** Dijalankan di dalam kernel **Sistem Operasi (OS)**. Mengelola tumpukan protokol IP, tabel perutean lokal, pemecahan/penggabungan fragmen, dan protokol kendali ICMP.
> - **Lapisan L4 (Transport):** Dijalankan di dalam kernel **Sistem Operasi (OS)**. Mengatur soket pengiriman data ujung-ke-ujung (*E2E Delivery*), *flow control*, dan pembukaan/penutupan koneksi TCP.
> - **Lapisan L5, L6, L7 (Aplikasi):** Berjalan di tingkat **Ruang Pengguna (User-Space Applications)** seperti Browser Web, Klien Email, SSH, atau Server Basis Data. Mengidentifikasi layanan melalui Port Number.

Keuntungan pemisahan model alamat fisik dan logis ini adalah:
1. **Penyederhanaan Perutean:** Router internet global hanya perlu memeriksa prefiks jaringan logis (NetID), tidak perlu menghafal puluhan juta MAC address perangkat keras yang acak.
2. **Kekebalan Terhadap Perubahan Perangkat Keras:** Kartu jaringan (NIC) komputer dapat diganti kapan saja tanpa perlu mengubah konfigurasi pengalamatan IP sistem secara keseluruhan.

> [!navigasi] Navigasi Subbab
> ◀️ [[#2. Arsitektur TCP/IP Protocol Suite dan Komparasi Model OSI|Sebelumnya: 2. Arsitektur TCP/IP Suite]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#4. Model Layanan Internet Protocol (IP) dan Format Header IPv4|Selanjutnya: 4. Model Layanan IP & Header IPv4]]

---

## 4. Model Layanan Internet Protocol (IP) dan Format Header IPv4

### 4.1 Tiga Karakteristik Utama Model Layanan IP

Protokol IP merupakan pilar inti dari seluruh komunikasi Internet. Model layanan IP didefinisikan oleh tiga pilar filosofis:

1. **Best-Effort Delivery Service (Unreliable):**
   - Protokol IP tidak memberikan jaminan mutlak bahwa paket pasti akan sampai ke tujuan.
   - Paket data berpotensi **hilang (*lost*)**, rusak akibat derau transmisi (*corrupted*), atau mengalami **duplikasi (*duplicated*)**.
   - IP tidak mengirimkan *acknowledgment* (ACK) balik ke pengirim dan tidak melakukan transmisi ulang paket yang hilang.
2. **Connectionless:**
   - Tidak ada proses jabat tangan (*handshake*) pendahuluan untuk menegosiasikan sirkuit sebelum data dikirimkan.
   - Host sumber dapat langsung memancarkan paket kapan saja.
3. **Datagram-based Delivery Service:**
   - Setiap paket diperlakukan sebagai entitas mandiri yang bebas dan terisolasi dari paket lainnya.
   - **Konsekuensi Teknis Langsung:**
     - **Jalur Berbeda (*Multipath Routing*):** Paket-paket berurutan dari satu sesi yang sama dapat melintasi rute router yang berbeda-beda tergantung kondisi kepadatan lalu lintas sesaat.
     - **Waktu Tempuh Variatif (*Jitter*):** Setiap paket memiliki latensi (*delay*) perambatan yang tidak sama.
     - **Tiba Tidak Berurutan (*Out-of-Order Delivery*):** Paket kedua bisa mendahului paket pertama di sisi penerima.
     - **Toleransi Kerusakan Tinggi (*Fault Tolerance*):** Mempertahankan rancangan router tetap sederhana (*keep routers simple*) dan menjamin kelangsungan transmisi meskipun beberapa simpul perantara mengalami kegagalan. Jaminan keandalan (*reliability*) diserahkan sepenuhnya ke lapisan transport atas (TCP).

---

### 4.2 Dekonstruksi Struktur Field Header IPv4 (RFC 791)

Format datagram IPv4 memiliki panjang minimum $20$ oktet (bita) tanpa *Options*, dan dapat membesar hingga maksimum $60$ oktet dengan *Options*:

![[kdjk-p9-ipv4-packet-header-format-05.png]]

> [!NOTE] Analisis Teknis Gambar 6: Format Diagram 32-Bit Header Datagram IPv4
> Header IPv4 diorganisasikan dalam barisan kata $32$-bit ($4$ byte per baris). Setiap baris memiliki komponen teknis yang presisi:

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|Version|  IHL  |Type of Service|          Total Length         |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|         Identification        |Flags|      Fragment Offset    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|  Time to Live |    Protocol   |        Header Checksum        |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                       Source IP Address                       |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Destination IP Address                     |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
|                    Options (if any)           |    Padding    |
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+
```

Rincian Fungsi Setiap Field Header:
1. **Version ($4$ bit):**  
   Menyatakan versi protokol IP. Untuk IPv4, nilainya adalah biner `0100` ($4_{10}$).
2. **Internet Header Length / IHL ($4$ bit):**  
   Menyatakan panjang header IP dalam satuan **kata $32$-bit ($4$ byte)**.  
   Nilai minimum valid adalah $5$ ($5 \times 4\text{ byte} = 20\text{ byte}$). Nilai maksimum adalah $15$ ($15 \times 4\text{ byte} = 60\text{ byte}$).
3. **Type of Service / TOS ($8$ bit):**  
   Secara tradisional menentukan prioritas paket (*precedence*), penundaan, keandalan, dan *throughput*. Pada standar modern (RFC 2474), field ini didefinisikan ulang sebagai **Differentiated Services Code Point (DSCP)** dan **Explicit Congestion Notification (ECN)** untuk QoS (*Quality of Service*).
4. **Total Length ($16$ bit):**  
   Menyatakan panjang total datagram secara keseluruhan (Header + Payload Data) dalam satuan **byte**.  
   Kapasitas maksimum teoretis:
   $$\text{Max Total Length} = 2^{16} - 1 = 65.535 \text{ byte}$$
   Panjang data payload maksimum yang dapat diangkut adalah:
   $$\text{Max Data} = 65.535 - 20 = 65.515 \text{ byte}$$
5. **Identification ($16$ bit):**  
   Nomor identitas unik yang diberikan host pengirim untuk menandai seluruh fragmen yang berasal dari datagram induk yang sama.
6. **Flags ($3$ bit):**  
   Bit kendali fragmentasi:
   - *Bit 0:* Dipesan (*Reserved*), wajib bernilai $0$.
   - *Bit 1 (DF - Don't Fragment):* Jika bernilai $1$, router dilarang keras memecah paket ini. Jika paket melebihi MTU link keluar, paket dibuang dan router mengirimkan pesan ICMP *Fragmentation Needed*.
   - *Bit 2 (MF - More Fragments):* Bernilai $1$ jika masih ada fragmen lanjutan di belakangnya; bernilai $0$ pada fragmen terakhir (atau paket utuh tanpa fragmentasi).
7. **Fragment Offset ($13$ bit):**  
   Menunjukkan posisi relatif data fragmen terhadap awal datagram asli yang belum terpecah. Dinyatakan dalam satuan **blok $8$ oktet ($64$ bit)**.
8. **Time to Live / TTL ($8$ bit):**  
   Batas masa hidup paket di jaringan untuk mencegah paket berputar selamanya dalam lingkaran tanpa ujung (*routing loops*).  
   Setiap kali paket melintasi satu router (*hop*), nilai TTL diturunkan satu:
   $$\text{TTL}_{\text{baru}} = \text{TTL}_{\text{lama}} - 1$$
   Jika nilai TTL mencapai $0$ sebelum tiba di tujuan, router wajib **membuang (*discard*) paket tersebut** dan mengirimkan pesan balik **ICMP Time Exceeded (Type 11, Code 0)** ke host pengirim.
9. **Protocol ($8$ bit):**  
   Menyatakan jenis protokol lapisan transport penerima data IP di host tujuan:
   - Nilai $1$ : **ICMP**
   - Nilai $2$ : **IGMP**
   - Nilai $6$ : **TCP**
   - Nilai $17$ : **UDP**
10. **Header Checksum ($16$ bit):**  
    Field kendali integritas untuk mendeteksi korupsi bit pada **header IP saja** (tidak melindungi data muatan). Wajib dihitung ulang di setiap router karena nilai field TTL selalu berubah.
11. **Source IP Address ($32$ bit):** Alamat IP host pemancar paket.
12. **Destination IP Address ($32$ bit):** Alamat IP host penerima akhir paket.
13. **Options & Padding (Variabel, $0 - 40$ byte):** Fitur khusus (keamanan, *source routing*, *timestamp*). Padding diisi bit `0` untuk memastikan panjang header berakhir tepat pada kelipatan $32$ bit.

---

### 4.3 Mekanisme dan Algoritma Perhitungan Header Checksum (1's Complement Sum)

Standar Internet menggunakan algoritma penjumlahan **1's complement sum dari kata $16$-bit** karena sifatnya yang sangat efisien dan mudah diimplementasikan secara komputasional pada perangkat lunak maupun perangkat keras router.

#### Prosedur Algoritma Checksum di Sisi Pengirim:
1. Bagi seluruh header IP yang berukuran $L$ kata $16$-bit menjadi deretan kata biner: $b_0, b_1, b_2, \dots, b_{L-1}$.
2. Set nilai field *Header Checksum* mula-mula sama dengan nol ($0x0000$).
3. Jumlahkan seluruh kata $16$-bit tersebut dengan operasi modulo $2^{16} - 1$:
   $$x = \left(\sum_{i=0}^{L-1} b_i\right) \pmod{2^{16} - 1}$$
4. Nilai Checksum ($b_L$) adalah hasil negasi bit (*1's complement*) dari $x$:
   $$b_L = \sim x \equiv (-x) \pmod{2^{16} - 1}$$
5. Tempatkan nilai $b_L$ ke dalam field *Header Checksum*.
6. Jika hasil checksum yang dihitung bernilai $0x0000$, simpan sebagai $0xFFFF$ (seluruh bit 1), karena nilai all-zeros dipesan khusus untuk menandakan bahwa checksum tidak dihitung.

#### Prosedur Verifikasi di Sisi Penerima / Router:
Penerima menjumlahkan seluruh kata $16$-bit pada header, termasuk field checksum yang diterima ($b_L$). Header dikatakan valid dan bebas kesalahan jika dan hanya jika:
$$\left(\sum_{i=0}^{L-1} b_i + b_L\right) \pmod{2^{16} - 1} = 0 \quad (\text{atau bernilai bit } 0xFFFF)$$

---

### 4.4 Siklus Pemrosesan Header IP pada Setiap Hop Router

Setiap kali paket IP tiba di antarmuka masukan sebuah router, router menjalankan $3$ langkah terstruktur:
1. **Validasi Header:** Hitung ulang *Header Checksum*. Periksa validitas field dasar (apakah *Version* $= 4$, *IHL* $\ge 5$, dan *Total Length* sesuai ukuran frame fisik). Jika checksum salah, paket langsung dibuang tanpa notifikasi.
2. **Pencarian Rute (*Next-Hop Lookup*):** Konsultasikan alamat IP tujuan (*Destination Address*) ke dalam tabel perutean (*routing table*) menggunakan prinsip *Longest Prefix Match* untuk menentukan antarmuka keluaran dan alamat router berikutnya (*next hop*).
3. **Pembaruan Field (*Field Updating*):**
   - Turunkan nilai TTL: $\text{TTL} \leftarrow \text{TTL} - 1$.
   - Jika $\text{TTL} = 0$, buang paket dan picu transmisi balik ICMP *Time Exceeded*.
   - Hitung ulang *Header Checksum* untuk merefleksikan perubahan nilai TTL baru.
   - Enkapsulasi paket ke dalam frame layer-2 dari antarmuka keluar, lalu pancarkan.

> [!navigasi] Navigasi Subbab
> ◀️ [[#3. Mekanisme Enkapsulasi, Protocol Data Unit (PDU), dan Tingkat Pengalamatan|Sebelumnya: 3. Enkapsulasi, PDU, dan Pengalamatan]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#5. Maximum Transmission Unit (MTU), Fragmentasi, dan Reassembly Datagram|Selanjutnya: 5. MTU, Fragmentasi, dan Reassembly]]

---

## 5. Maximum Transmission Unit (MTU), Fragmentasi, dan Reassembly Datagram

### 5.1 Hakikat Batasan Fisik Perangkat Keras: Konsep MTU

Setiap teknologi perangkat keras taut data (*Data Link*) memiliki batasan kapasitas fisik maksimum mengenai berapa banyak bita data muatan (*payload*) yang dapat dimuat di dalam satu frame. Batasan ini dinamakan **Maximum Transmission Unit (MTU)**.

Karakteristik Mutlak MTU:
- Perangkat keras jaringan **tidak dirancang** untuk menerima atau mentransmisikan frame yang ukurannya melampaui nilai MTU fisiknya.
- Syarat kelolosan paket tanpa fragmentasi:
  $$\text{Ukuran Datagram IP (Header + Data)} \le \text{MTU}$$
- Jika ukuran datagram IP melampaui MTU link keluaran ($\text{Datagram Size} > \text{MTU}$):
  - Datagram **tidak dapat dienkapsulasi** secara utuh ke dalam frame layer-2.
  - Router wajib memecah datagram menjadi beberapa fragmen mandiri (**Fragmentasi**), atau membuang paket jika bit DF (*Don't Fragment*) diset aktif.

---

### 5.2 Perbandingan Overhead Header dan MTU Berbagai Teknologi Jaringan

Tabel berikut menyajikan rincian overhead informasi kontrol dan batas ukuran muatan dari berbagai protokol link fisik:

![[kdjk-p9-header-overhead-mtu-protocols-table-06.png]]

> [!NOTE] Analisis Teknis Gambar 7: Komparasi Kapasitas Frame dan Overhead Protokol Jaringan
> Tabel di atas memperlihatkan disparitas kapasitas muatan fisik antar-teknologi:

| Protokol | Overhead Header (Byte) | Ukuran Frame Maksimum (Byte) | MTU Efektif (Kapasitas IP Payload) | Deskripsi Komponen Kontrol |
| :--- | :---: | :---: | :---: | :--- |
| **Ethernet** | $18$ | $1518$ | **$1500$** | 6 source MAC, 6 destination MAC, 2 Type, 4 CRC |
| **IEEE 802.3** | $21$ | $1521$ | **$1492$ / $1500$** | 6 source, 6 destination, 2 Length, 3 LLC, 4 CRC |
| **IEEE 802.5 (Token Ring)**| $28$ | $4472 \text{ \& } 7900$ | $\approx 4444$ | 6 source, 6 dest, 4 misc, 3 LLC, 5 SNAP, 4 CRC |
| **FDDI (RFC 1390)** | $28$ | $4500$ | **$4352$ / $4472$** | 3 LLC, 5 SNAP, 4 source, 4 dest, 4 misc, 8 FCS |
| **ATM (RFC 1483)** | $8$ | $53$ | **$48$** (Cell payload) | 4 CRC, 2 length, 1 CPI, 1 CPCS-UU (AAL-5) |
| **PPP (RFC 1662)** | $10$ | Fleksibel | Default $1500$ | 8 HDLC framing, 2 PPP protocol ID |
| **HDLC** | $8$ | Fleksibel | Fleksibel | 1 Flag, 1 Address, 1 Control, 4 CRC, 1 Flag |
| **IP (RFC 791)** | $20$ | $65.535$ | Sesuai MTU Link | 8 IP addr, 12 kontrol lain (Versi, IHL, Total Len) |
| **TCP (RFC 793)** | $20$ | $65.535$ | Sesuai MSS IP | 8 seq/ack, 4 ports, 2 window, 6 kontrol |

---

### 5.3 Strategi dan Aturan Fragmentasi IP

Internet Protocol mengimplementasikan strategi fragmentasi terdistribusi yang sangat elegan:

1. **Fragmentasi Terjadi Saat Diperlukan (*On-Demand Fragmentation*):**  
   Router memecah paket hanya ketika mendeteksi bahwa antarmuka keluaran memiliki MTU lebih kecil dari ukuran paket datagram yang datang.
2. **Pencegahan Fragmentasi di Sumber (*Path MTU Discovery*):**  
   Sistem modern berusaha menemukan nilai MTU terkecil di sepanjang lintasan (PMTU) agar host pengirim langsung memancarkan segmen TCP yang pas tanpa membebani router.
3. **Re-Fragmentasi Dimungkinkan:**  
   Fragmen yang sudah terpecah di Router 1 dapat dipecah kembali menjadi sub-fragmen yang lebih kecil di Router 2 jika menemui link dengan MTU yang lebih sempit lagi.
4. **Fragmen adalah Datagram Mandiri (*Self-Contained Datagrams*):**  
   Setiap fragmen dilengkapi dengan salinan header IP lengkap yang memuat alamat sumber, alamat tujuan, bit kontrol, dan offset datanya sendiri.
5. **Penundaan Reassembly Hingga Tiba di Host Tujuan (*Destination Reassembly*):**  
   **Router perantara dilarang keras menggabungkan kembali fragmen-fragmen!** Reassembly hanya boleh dilakukan oleh host penerima akhir (*destination host*).
   *Alasan Arsitektural:*
   - Router perantara tidak boleh dibebani dengan penyimpanan status memori (*stateless design*).
   - Jalur transmisi bersifat dinamis (*multipath*); fragmen 1 dan fragmen 2 dari datagram yang sama bisa menempuh jalur router fisik yang berbeda, sehingga router perantara belum tentu menerima semua fragmen.
6. **Tidak Ada Pemulihan Fragmen Parsial (*No Fragment Recovery*):**  
   Jika satu fragmen hilang di tengah jalan, seluruh datagram induk dianggap gagal dan dibuang di host tujuan saat *reassembly timer* kedaluwarsa. Lapisan transport (TCP) yang bertanggung jawab meminta pengiriman ulang keseluruhan blok data.

---

### 5.4 Analisis Tracing Matematis Proses Fragmentasi

Aturan Pembagian Fragmen:
- Panjang data payload pada setiap fragmen (kecuali fragmen terakhir) **wajib merupakan kelipatan $8$ bita ($64$ bit)**.
- Nilai field *Fragment Offset* dihitung berdasarkan rumus:
  $$\text{Fragment Offset} = \frac{\text{Posisi Bita Awal Data}}{8}$$

Mari bedah contoh konkret yang terdapat pada slide perkuliahan:
- Sebuah datagram IP memiliki beban muatan data sebesar $1400$ byte (ditambah header IP $20$ byte = total $1420$ byte).
- Datagram melintasi link transmisi PPP yang hanya memiliki kapasitas payload data maksimum $512$ byte.

![[kdjk-p9-fragmentation-process-datagram-offset-07.png]]

> [!NOTE] Analisis Teknis Gambar 8: Tracing Matematis Pemecahan Datagram 1400 Byte ke Link MTU 512
> Diagram di atas mendemonstrasikan proses dekomposisi datagram induk $1400$ bita menjadi $3$ fragmen independen:

#### Tabel Tracing Parameter Fragmentasi:

| Parameter Header IP | Datagram Asli (Host $H_1$) | Fragmen 1 (Keluar Router $R_2$) | Fragmen 2 (Keluar Router $R_2$) | Fragmen 3 (Keluar Router $R_2$) |
| :--- | :---: | :---: | :---: | :---: |
| **Total Length** | $1420$ byte ($20 + 1400$) | $532$ byte ($20 + 512$) | $532$ byte ($20 + 512$) | $396$ byte ($20 + 376$) |
| **Data Payload** | $1400$ byte | $512$ byte | $512$ byte | $376$ byte |
| **Rentang Bita Data** | Bita $0 - 1399$ | Bita $0 - 511$ | Bita $512 - 1023$ | Bita $1024 - 1399$ |
| **Identification** | $x$ | $x$ (Identik) | $x$ (Identik) | $x$ (Identik) |
| **Flags (MF Bit)** | $0$ | **$1$** (Ada kelanjutan) | **$1$** (Ada kelanjutan) | **$0$** (Fragmen Terakhir) |
| **Fragment Offset** | $0$ | $0 / 8 =$ **$0$** | $512 / 8 =$ **$64$** (ditulis $512$ byte) | $1024 / 8 =$ **$128$** (ditulis $1024$ byte) |

*Verifikasi Konsistensi Data:*
$$\text{Total Data Muatan} = 512 + 512 + 376 = 1400 \text{ byte (Sempurna)}$$

> [!navigasi] Navigasi Subbab
> ◀️ [[#4. Model Layanan Internet Protocol (IP) dan Format Header IPv4|Sebelumnya: 4. Model Layanan IP & Header IPv4]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#6. Pengalamatan Classful IPv4: Format, Struktur Kelas, dan Aturan Alokasi|Selanjutnya: 6. Pengalamatan Classful IPv4]]

---

## 6. Pengalamatan Classful IPv4: Format, Struktur Kelas, dan Aturan Alokasi

### 6.1 Anatomi Alamat IPv4 (32-Bit Dotted-Decimal Notation)

Alamat IPv4 adalah pengenal logis sepanjang **$32$ bit** yang dilekatkan pada **antarmuka jaringan (*interface*)**, bukan pada mesin fisiknya. Sebuah mesin komputer atau router yang memiliki lebih dari satu kartu antarmuka fisik (*multi-homed host*) wajib memiliki alamat IP yang berbeda pada setiap antarmukanya.

Format Penulisan Alamat IPv4:
1. **Representasi Biner:**  
   Terdiri dari $32$ deret angka $0$ dan $1$ yang dikelompokkan ke dalam $4$ oktet ($8$ bit per oktet), dipisahkan oleh tanda titik:
   $$10000000.10001111.10001001.10010000_2$$
2. **Notasi Desimal Bertitik (*Dotted-Decimal Notation*):**  
   Setiap oktet ($8$ bit) dikonversi ke nilai integer desimal dalam rentang rentang $[0 \dots 255]$:
   $$\text{Oktet 1} = 10000000_2 = 128_{10}$$
   $$\text{Oktet 2} = 10001111_2 = 143_{10}$$
   $$\text{Oktet 3} = 10001001_2 = 137_{10}$$
   $$\text{Oktet 4} = 10010000_2 = 144_{10}$$
   $$\implies \mathbf{128.143.137.144}$$

Secara hierarkis, seluruh alamat IP dibagi menjadi dua bagian logis:
$$\text{Alamat IP} = [\text{Network Prefix / NetID}] + [\text{Host Number / HostID}]$$
- **Network ID (NetID):** Mengidentifikasikan domain fisik jaringan tempat perangkat berada. Seluruh host pada segmen link fisik yang sama wajib memiliki NetID yang identik.
- **Host ID (HostID):** Mengidentifikasikan antarmuka perangkat spesifik di dalam domain jaringan tersebut secara unik.

---

### 6.2 Badan Pengelola dan Registrasi Alamat Global (IANA & RIR)

Berdasarkan **RFC 1166**, pengalokasian alamat IP dan nomor otonomi global dikoordinasikan secara terpusat oleh **IANA (Internet Assigned Numbers Authority)** di bawah pengawasan **ICANN**. IANA mendelegasikan blok-blok alamat ke lima pendaftar regional (*Regional Internet Registry - RIR*):
- **ARIN:** Melayani wilayah Amerika Utara.
- **RIPE NCC:** Melayani kawasan Eropa, Timur Tengah, dan Asia Tengah.
- **APNIC:** Melayani kawasan Asia-Pasifik (termasuk Indonesia melalui IDNIC/APJII).
- **LACNIC:** Melayani kawasan Amerika Latin dan Karibia.
- **AFRINIC:** Melayani kawasan benua Afrika.

---

### 6.3 Dekonstruksi Kelas Alamat IPv4: Kelas A hingga E

Pada awal standarisasi Internet (awal 1980-an), ruang alamat IPv4 dipartisi menjadi $5$ kelas arsitektural (*Classful Addressing*) berdasarkan bit-bit paling kiri (*high-order bits*):

![[kdjk-p9-classful-ip-address-structures-a-e-10.png]]

> [!NOTE] Analisis Teknis Gambar 9: Struktur Bit dan Pembagian NetID vs HostID Kelas A, B, C, D, E
> Diagram di atas membedah alokasi bit kunci pada setiap kelas IPv4:

```text
Class A:  0nnnnnnn . hhhhhhhh . hhhhhhhh . hhhhhhhh  (NetID: 8 bit,  HostID: 24 bit)
Class B:  10nnnnnn . nnnnnnnn . hhhhhhhh . hhhhhhhh  (NetID: 16 bit, HostID: 16 bit)
Class C:  110nnnnn . nnnnnnnn . nnnnnnnn . hhhhhhhh  (NetID: 24 bit, HostID: 8 bit)
Class D:  1110mmmm . mmmmmmmm . mmmmmmmm . mmmmmmmm  (Multicast Group: 28 bit)
Class E:  1111rrrr . rrrrrrrr . rrrrrrrr . rrrrrrrr  (Reserved Experimental: 28 bit)
```

#### Tabel Komparasi Menyeluruh Spesifikasi Kelas IPv4:

| Karakteristik Teknis | Kelas A | Kelas B | Kelas C | Kelas D | Kelas E |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Pola Bit Pertama** | `0` ($1$ bit) | `10` ($2$ bit) | `110` ($3$ bit) | `1110` ($4$ bit) | `1111` ($4$ bit) |
| **Panjang NetID** | $8$ bit ($/8$) | $16$ bit ($/16$) | $24$ bit ($/24$) | Tidak ada (Grup) | Tidak ada (Dipesan) |
| **Panjang HostID** | $24$ bit | $16$ bit | $8$ bit | Tidak ada | Tidak ada |
| **Rentang Oktet Pertama** | $1 - 126$ ($0$ & $127$ khusus) | $128 - 191$ | $192 - 223$ | $224 - 239$ | $240 - 255$ |
| **Rentang IP Lengkap** | `1.0.0.0` s/d `126.255.255.255` | `128.0.0.0` s/d `191.255.255.255` | `192.0.0.0` s/d `223.255.255.255` | `224.0.0.0` s/d `239.255.255.255` | `240.0.0.0` s/d `255.255.255.255` |
| **Jumlah Jaringan Valid** | $2^{7} - 2 = \mathbf{126}$ | $2^{14} = \mathbf{16.384}$ | $2^{21} = \mathbf{2.097.152}$ | Tidak berlaku | Tidak berlaku |
| **Jumlah Host per Jaringan**| $2^{24} - 2 = \mathbf{16.777.214}$ | $2^{16} - 2 = \mathbf{65.534}$ | $2^{8} - 2 = \mathbf{254}$ | Multicast Group | Eksperimental |
| **Default Subnet Mask** | `255.0.0.0` | `255.255.0.0` | `255.255.255.0` | Tidak ada | Tidak ada |
| **Tujuan Penggunaan** | Organisasi raksasa dunia | Perusahaan skala menengah | Jaringan LAN kecil | Konferensi video/MBone | Laboratorium riset |

---

### 6.4 Aturan Baku Pengalamatan IP (Addressing Rules)

Terdapat $5$ aturan mutlak yang tidak boleh dilanggar dalam menetapkan alamat IP pada perangkat host:

1. **NetID Tidak Boleh Bernilai $127$:**  
   Blok `127.0.0.0/8` (khususnya `127.0.0.1`) dialokasikan khusus untuk antarmuka **Loopback**. Paket yang dikirim ke loopback tidak pernah dipancarkan ke kartu jaringan fisik, melainkan langsung dikembalikan oleh kernel OS ke tumpukan protokol lokal untuk pengujian diri sendiri (*self-diagnostics*).
2. **NetID Tidak Boleh Bernilai $0$:**  
   Alamat dengan NetID $0$ (misal: `0.0.0.0`) berarti *"jaringan ini (*this network*)"*, digunakan oleh host saat pertama kali melakukan proses *bootstrapping* (DHCP Discovery) sebelum memiliki alamat sah.
3. **HostID Tidak Boleh Seluruhnya Bit $0$ (All Zeros):**  
   Dipesan khusus sebagai **Alamat Jaringan (*Network Address*)** yang mewakili seluruh entitas subnet tersebut dan tidak boleh diberikan kepada antarmuka host (contoh: `192.168.1.0`).
4. **HostID Tidak Boleh Seluruhnya Bit $1$ (All Ones / $255$):**  
   Dipesan khusus sebagai **Alamat Siaran Terarah (*Directed Broadcast Address*)**. Setiap paket yang ditujukan ke alamat ini akan digandakan dan dikirimkan ke seluruh host anggota jaringan tersebut (contoh: `192.168.1.255`).
5. **HostID Wajib Unik di Dalam Satu Jaringan:**  
   Dua perangkat yang terhubung dalam satu segmen jaringan fisik dilarang keras memiliki IP yang sama, karena akan menimbulkan konflik IP (*IP address conflict*) yang merusak tabel ARP dan memutus koneksi.

> [!navigasi] Navigasi Subbab
> ◀️ [[#5. Maximum Transmission Unit (MTU), Fragmentasi, dan Reassembly Datagram|Sebelumnya: 5. MTU, Fragmentasi, dan Reassembly]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#7. Masalah Classful IP, Krisis Kehabisan Alamat, dan Alokasi Private IP (RFC 1918)|Selanjutnya: 7. Masalah Classful IP & Private IP]]

---

## 7. Masalah Classful IP, Krisis Kehabisan Alamat, dan Alokasi Private IP (RFC 1918)

### 7.1 Masalah Efisiensi Alokasi dan Gejala Address Exhaustion

Meskipun sistem Classful mempermudah perutean awal, skema ini mengandung cacat desain struktural yang fatal: **kekakuan partisi ukuran jaringan (*inflexible granurality*)**.

![[kdjk-p9-classful-address-space-allocation-pie-09.png]]

> [!NOTE] Analisis Teknis Gambar 10: Distribusi Persentase Ruang Alamat IPv4 Global
> Diagram lingkaran di atas memperlihatkan ketimpangan partisi ruang alamat IPv4:
> - **Kelas A:** Menyedot **$50\%$** dari seluruh ruang alamat bumi ($2^{31}$ alamat), namun hanya dialokasikan kepada $126$ organisasi awal (seperti universitas Ivy League, IBM, Apple, DoD). Sebagian besar alamat ini tidak pernah digunakan (*idle/wasted*).
> - **Kelas B:** Menyedot **$25\%$** ruang alamat ($2^{30}$ alamat). Ini adalah kelas yang paling diburu karena kapasitas $65.534$ host sangat cocok untuk korporasi. Akibatnya, pada awal tahun 1990-an, ruang alamat Kelas B **habis total (*exhausted*)**.
> - **Kelas C:** Hanya mendapat porsi **$12,5\%$** ($2^{29}$ alamat). Namun, kapasitas $254$ host per jaringan terlalu kecil untuk sebagian besar organisasi modern, sehingga perusahaan terpaksa meminta beberapa blok Kelas C sekaligus, yang memicu ledakan jumlah entri tabel perutean (*routing table explosion*).
> - **Kelas D ($6,25\%$) & Kelas E ($6,25\%$):** Dialokasikan untuk multicast dan cadangan eksperimental yang tidak dapat digunakan untuk host biasa.

---

### 7.2 Solusi Penyelamat: Alokasi Ruang Alamat IP Privat (RFC 1918)

Untuk membendung laju kepunahan alamat IPv4 sebelum IPv6 siap digelar secara massal, IANA mempublikasikan **RFC 1918 (Address Allocation for Private Internets)** pada Februari 1996 (oleh Y. Rekhter dkk.). Standar ini mencadangkan **tiga blok alamat khusus** yang tidak boleh dirutekan di Internet publik (*unregistered & non-routable*):

$$\mathbf{10.0.0.0/8} \quad \Big| \quad \mathbf{172.16.0.0/12} \quad \Big| \quad \mathbf{192.168.0.0/16}$$

#### Tabel Rincian Blok Alamat IP Privat (RFC 1918):

| Kelas Referensi | Blok Alamat CIDR | Rentang Alamat IP Lengkap | Total Kapasitas Alamat | Jumlah Jaringan Ekuivalen |
| :--- | :---: | :---: | :---: | :--- |
| **Kelas A Privat** | `10.0.0.0/8` | `10.0.0.0` s/d `10.255.255.255` | $2^{24} = 16.777.216$ | $1$ blok tunggal Kelas A penuh |
| **Kelas B Privat** | `172.16.0.0/12`| `172.16.0.0` s/d `172.31.255.255` | $2^{20} = 1.048.576$ | $16$ blok Kelas B kontigu (`172.16` s/d `172.31`) |
| **Kelas C Privat** | `192.168.0.0/16`| `192.168.0.0` s/d `192.168.255.255` | $2^{16} = 65.536$ | $256$ blok Kelas C kontigu (`192.168.0` s/d `.255`)|

---

### 7.3 Perbandingan Karakteristik IP Publik vs. IP Privat

```mermaid
flowchart LR
    subgraph PrivateNet["Jaringan Internal (Private IP - RFC 1918)"]
        H1["Host A<br/>192.168.1.10"]
        H2["Host B<br/>10.0.0.5"]
    end
    subgraph Border["Gateway Perbatasan"]
        NAT["Router NAT / Firewall<br/>Translasi Alamat IP Privat ke Publik"]
    end
    subgraph PublicNet["Internet Global (Public IP)"]
        Server["Web Server Publik<br/>202.159.123.2"]
    end

    H1 --> NAT
    H2 --> NAT
    NAT -->|Koneksi Publik yang Sah| Server
```

| Parameter Perbandingan | Alamat IP Privat (*Private IP*) | Alamat IP Publik (*Public IP*) |
| :--- | :--- | :--- |
| **Sifat Registrasi** | Tidak terdaftar (*unregistered*), bebas digunakan tanpa izin IANA. | Terdaftar resmi (*registered*), disewa dari ISP atau RIR (APNIC/ARIN). |
| **Aksesibilitas Internet** | **Tidak dapat dirutekan (*non-routable*)** di backbone Internet publik. Router ISP akan langsung membuang paket ber-IP privat. | Dapat dirutekan secara global (*globally routable*) melintasi seluruh router Internet. |
| **Keunikan Alamat** | Hanya unik di dalam jaringan lokal organisasi. Boleh dipakai berulang kali oleh jutaan jaringan privat berbeda di seluruh dunia. | Wajib unik secara global di seluruh muka bumi; tidak boleh ada dua antarmuka yang memakai IP publik yang sama. |
| **Mekanisme Akses Web**| Wajib melewati perangkat **NAT (Network Address Translation)** pada router perbatasan untuk meminjam satu IP publik saat keluar ke Internet. | Dapat langsung berkomunikasi dua arah ke seluruh host lain di Internet tanpa translasi. |

Solusi komprehensif jangka panjang yang kemudian dihadirkan untuk mengatasi krisis Classful adalah:
1. **Subnetting (RFC 950):** Membagi HostID menjadi SubnetID untuk efisiensi internal organisasi.
2. **CIDR (Classless Inter-Domain Routing - RFC 1518/1519):** Membuang sistem kelas kaku dan menggunakan prefiks sembarang (`/length`), memungkinkan agregasi rute supernetting.
3. **IPv6 (128-bit):** Memperluas kapasitas alamat hingga $2^{128} \approx 3,4 \times 10^{38}$ alamat unik, memecahkan masalah kehabisan alamat untuk selamanya.

> [!navigasi] Navigasi Subbab
> ◀️ [[#6. Pengalamatan Classful IPv4: Format, Struktur Kelas, dan Aturan Alokasi|Sebelumnya: 6. Pengalamatan Classful IPv4]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#8. Studi Kasus Topologi Subnetting Router dan Bedah Assignment Kuliah|Selanjutnya: 8. Studi Kasus Topologi & Assignment]]

---

## 8. Studi Kasus Topologi Subnetting Router dan Bedah Assignment Kuliah

### 8.1 Parsing dan Dekomposisi Alamat IP Contoh Perkuliahan

Mari bedah contoh penguraian alamat IP yang disajikan pada slide perkuliahan 96–99:

1. **Alamat `26.104.0.19`:**
   - *Oktet Pertama:* $26$. Karena berada dalam rentang $1 - 126$, alamat ini adalah **Kelas A**.
   - *NetID:* `26.0.0.0` (8 bit pertama = $26$).
   - *HostID:* `104.0.19` (24 bit berikutnya).
   - *Interpretasi:* Host bernomor identitas `104.0.19` yang berada di dalam jaringan besar nomor `26`.
2. **Alamat `128.66.12.1`:**
   - *Oktet Pertama:* $128$. Berada dalam rentang $128 - 191$, maka tergolong **Kelas B**.
   - *NetID:* `128.66.0.0` (16 bit pertama = `128.66`).
   - *HostID:* `12.1` (16 bit berikutnya).
   - *Interpretasi:* Host bernomor `12.1` yang beroperasi di dalam jaringan `128.66`.
3. **Alamat `192.178.16.1`:**
   - *Oktet Pertama:* $192$. Berada dalam rentang $192 - 223$, maka tergolong **Kelas C**.
   - *NetID:* `192.178.16.0` (24 bit pertama = `192.178.16`).
   - *HostID:* `1` (8 bit terakhir).
   - *Interpretasi:* Host nomor `1` di dalam jaringan lokal `192.178.16`.

---

### 8.2 Studi Kasus Interkoneksi Tiga Jaringan Melalui Multi-Homed Router

Pada slide 100–104, disajikan studi kasus arsitektur jaringan yang menghubungkan workstation dan server melalui dua router:

![[kdjk-p9-case-study-router-subnet-topology-11.png]]

> [!NOTE] Analisis Teknis Gambar 11: Arsitektur Interkoneksi Multi-Subnet Router 3Com
> - **Tiga Segmen Jaringan Fisik:**
>   - **Subnet A (Kiri):** Memiliki alokasi alamat `203.130.224.0/24`. Seluruh komputer klien di kluster kiri terhubung ke segmen ini.
>   - **Subnet B (Tengah / Inter-Router Link):** Menghubungkan antarmuka internal antara Router 1 dan Router 2, dialokasikan blok `203.130.240.0/24`.
>   - **Subnet C (Kanan):** Memiliki alokasi alamat `203.130.236.0/24`. Seluruh workstation di kluster kanan terhubung ke segmen ini.
> - **Peran Multi-Homed Router:**
>   - Router 1 memiliki dua interface: Interface kiri (`203.130.224.x`) sebagai gateway Subnet A, dan Interface kanan (`203.130.240.x`) menghadap ke Subnet B.
>   - Router 2 memiliki dua interface: Interface kiri (`203.130.240.y`) menghadap ke Subnet B, dan Interface kanan (`203.130.236.x`) sebagai gateway Subnet C.
> - Seluruh subnet ini merupakan **Kelas C** murni ($/24$ dengan subnet mask `255.255.255.0`), di mana setiap subnet menyediakan rentang alamat host valid dari $1$ hingga $254$.

---

### 8.3 Pembahasan Assignment #1: Klasifikasi Alamat Publik vs. Privat

Soal pada Slide 105 meminta penentuan status PUBLIK atau PRIVAT dari 10 alamat IP:

| No. | Alamat IP yang Diuji | Status | Landasan Teori / Justifikasi RFC 1918 |
| :---: | :--- | :---: | :--- |
| **1** | `202.230.12.2` | **PUBLIK** | Oktet pertama $202$ (Kelas C). Tidak masuk dalam rentang privat `192.168.0.0/16`. |
| **2** | `8.8.8.8` | **PUBLIK** | IP Anycast Google Public DNS. Berada di Kelas A di luar blok `10.0.0.0/8`. |
| **3** | `10.8.8.8` | **PRIVAT** | Berada tepat di dalam blok Kelas A privat RFC 1918 (`10.0.0.0` s/d `10.255.255.255`). |
| **4** | `8.8.4.4` | **PUBLIK** | IP Sekunder Google Public DNS (Kelas A publik). |
| **5** | `192.167.8.1` | **PUBLIK** | **Jebakan Ujian!** Oktet kedua adalah $167$, bukan $168$. Rentang privat Kelas C hanya `192.168.x.x`. |
| **6** | `192.168.3.3` | **PRIVAT** | Berada di dalam blok Kelas C privat RFC 1918 (`192.168.0.0` s/d `192.168.255.255`). |
| **7** | `1.1.1.3` | **PUBLIK** | Blok Cloudflare Public DNS (Kelas A publik, rentang `1.0.0.0/8`). |
| **8** | `172.16.16.8` | **PRIVAT** | Masuk dalam blok Kelas B privat RFC 1918 (`172.16.0.0` s/d `172.31.255.255`). |
| **9** | `172.17.16.8` | **PRIVAT** | Masuk dalam blok Kelas B privat RFC 1918 (karena $17$ berada di antara $16$ dan $31$). |
| **10**| `191.108.3.3` | **PUBLIK** | Oktet pertama $191$ (Kelas B publik). Blok privat Kelas B hanya dimulai pada oktet pertama $172$. |

---

### 8.4 Pembahasan Assignment #2: Penentuan Kelas, NetID, dan HostID

Soal pada Slide 106 meminta penentuan kelas, bagian network, dan bagian host dari 3 alamat IP:

1. **Alamat `216.239.38.120`:**
   - *Analisis Bit Awal:* Oktet pertama $216$ dalam biner adalah `11011000` (dimulai dengan bit `110`).
   - *Kelas:* **Kelas C**.
   - *Alamat Network (NetID):* `216.239.38.0` (atau prefiks `216.239.38`).
   - *Alamat Host (HostID):* `120` (atau bita terakhir dari alamat).
2. **Alamat `8.8.8.8`:**
   - *Analisis Bit Awal:* Oktet pertama $8$ dalam biner adalah `00001000` (dimulai dengan bit `0`).
   - *Kelas:* **Kelas A**.
   - *Alamat Network (NetID):* `8.0.0.0` (atau prefiks `8`).
   - *Alamat Host (HostID):* `8.8.8` (24 bit terakhir).
3. **Alamat `190.130.17.5`:**
   - *Analisis Bit Awal:* Oktet pertama $190$ dalam biner adalah `10111110` (dimulai dengan bit `10`).
   - *Kelas:* **Kelas B**.
   - *Alamat Network (NetID):* `190.130.0.0` (atau prefiks `190.130`).
   - *Alamat Host (HostID):* `17.5` (16 bit terakhir).

> [!navigasi] Navigasi Subbab
> ◀️ [[#7. Masalah Classful IP, Krisis Kehabisan Alamat, dan Alokasi Private IP (RFC 1918)|Sebelumnya: 7. Masalah Classful IP & Private IP]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#9. Studi Kasus Implementasi Klien (Windows 9x) dan Utilitas Pengujian Jaringan|Selanjutnya: 9. Implementasi Klien & Diagnostik]]

---

## 9. Studi Kasus Implementasi Klien (Windows 9x) dan Utilitas Pengujian Jaringan

### 9.1 Konfigurasi Parameter Klien TCP/IP

Pada sistem operasi klien (seperti Windows 98 / Windows 9x yang menjadi studi kasus historis di slide 107–116), terdapat lima parameter pokok yang wajib dikonfigurasikan agar komputer dapat berpartisipasi dalam jaringan internetwork:

1. **IP Address:** Identitas logis unik perangkat (contoh di slide: `10.0.0.31`).
2. **Subnet Mask:** Penentu batas pemisah antara bit network dan bit host (contoh di slide: `255.0.0.0` untuk Kelas A).
3. **Default Gateway:** Alamat IP dari antarmuka router terdekat yang berada dalam subnet lokal yang sama (contoh di slide: `10.2.2.4`). Gateway berfungsi sebagai pintu keluar bagi seluruh paket yang alamat tujuannya berada di luar subnet lokal.
4. **DNS Server Configuration:** Alamat server penamaan yang bertugas menerjemahkan nama host ramah manusia (*FQDN* seperti `ipb.ac.id`) menjadi alamat IP numerik.
5. **Computer Identification (NetBIOS/Domain):** Nama komputer (*Computer Name: hsrkom*), kelompok kerja (*Workgroup: UPT_Puskom*), dan Domain validasi pengguna Windows NT (*Domain: ARJUNA*).

---

### 9.2 Taksonomi Perangkat Diagnostik Jaringan (ping, tracert, ipconfig, netstat)

Administrator jaringan mengandalkan sekumpulan perangkat lunak utilitas berbasis CLI (*Command Line Interface*) untuk memantau status dan memecahkan masalah konektivitas:

```mermaid
flowchart TD
    U["Utilitas Diagnostik Jaringan"]
    U --> U1["<b>ping</b> (Packet Internet Groper)<br/>Memeriksa kelangsungan koneksi end-to-end via ICMP Echo"]
    U --> U2["<b>tracert / traceroute</b><br/>Memetakan setiap router hop di lintasan via kenaikan TTL bertahap"]
    U --> U3["<b>ipconfig / ifconfig</b><br/>Inspeksi konfigurasi IP, subnet mask, gateway, dan MAC address"]
    U --> U4["<b>netstat</b> (Network Statistics)<br/>Melihat soket aktif, port terbuka, dan tabel perutean lokal"]
```

---

### 9.3 Prosedur Diagnostik Bertahap (Sistematika Uji Loopback ke Remote)

Untuk mengisolasi titik kegagalan secara ilmiah, pengujian konektivitas jaringan **wajib dilakukan secara bertahap dari arah dalam (lokal) ke luar (jauh)**:

```mermaid
flowchart LR
    Step1["1. Ping Loopback<br/>(127.0.0.1)"] -->|Berhasil| Step2["2. Ping IP Lokal NIC<br/>(10.0.0.31)"]
    Step2 -->|Berhasil| Step3["3. Ping Gateway Router<br/>(10.2.2.4)"]
    Step3 -->|Berhasil| Step4["4. Ping Host Remote<br/>(IP Publik / FQDN)"]
```

![[kdjk-p9-network-testing-ping-loopback-win98-12.png]]

> [!NOTE] Analisis Teknis Gambar 12: Eksekusi Diagnostik Loopback Ping pada Klien Windows 98
> - **Perintah:** `C:\WINDOWS> ping 127.0.0.1`
> - **Parameter Uji:** Mengirimkan $4$ paket ICMP Echo Request masing-masing berukuran $32$ bita data.
> - **Indikator Keberhasilan:**
>   - Menerima $4$ jawaban (`Reply from 127.0.0.1: bytes=32 time<10ms TTL=128`).
>   - Statistik: `Packets: Sent = 4, Received = 4, Lost = 0 (0% loss)`.
> - **Kesimpulan Teknis:** Tumpukan protokol perangkat lunak TCP/IP (*TCP/IP protocol stack*) pada sistem operasi komputer lokal telah terinstal dan berfungsi dengan sempurna.

1. **Langkah 1 — Uji Tumpukan Perangkat Lunak Lokal (`ping 127.0.0.1`):**  
   Jika gagal ($100\%$ loss), berarti instalasi driver TCP/IP pada OS rusak (*corrupted*).
2. **Langkah 2 — Uji Antarmuka Fisik NIC (`ping [IP_Sendiri]` misal `ping 10.0.0.31`):**  
   Menguji apakah kartu antarmuka fisik (NIC) bekerja dan kabel terhubung ke port.
3. **Langkah 3 — Uji Jalur LAN ke Default Gateway (`ping [IP_Gateway]` misal `ping 10.2.2.4`):**  
   Menguji integritas switch lokal, kabel jaringan fisik penghubung ke router, serta kebenaran konfigurasi IP Gateway.
4. **Langkah 4 — Uji Konektivitas Luar / Remote (`ping [IP_Tujuan_Luar]`):**  
   Menguji perutean antarnetwork global dan konektivitas ISP keluar.

---

### 9.4 Analisis Kode Galat Pengujian Jaringan

Terdapat dua pesan kegagalan utama saat melakukan perintah `ping`:

1. **`Destination Host Unreachable`:**
   - **Penyebab:** Router lokal tidak menemukan rute untuk meneruskan paket ke subnet tujuan, atau router terakhir gagal memetakan alamat IP tujuan ke MAC address fisik via ARP (tuan rumah tujuan sedang mati atau terputus dari switch).
   - **Ciri Khas:** Dihasilkan oleh router perantara yang mengirimkan pesan ICMP Type 3.
2. **`Request Timed Out`:**
   - **Penyebab:** Paket ICMP Echo Request berhasil dikirimkan, namun komputer pengirim tidak menerima balasan ICMP Echo Reply dalam batas waktu ambang (*timeout threshold*, biasanya $4000$ ms).
   - **Penyebab Umum:** Host tujuan memblokir protokol ICMP menggunakan *Personal Firewall*, atau paket terjebak dalam *routing loop* hingga TTL habis, atau terjadi kemacetan parah di salah satu antarmuka jaringan.

> [!navigasi] Navigasi Subbab
> ◀️ [[#8. Studi Kasus Topologi Subnetting Router dan Bedah Assignment Kuliah|Sebelumnya: 8. Studi Kasus Topologi & Assignment]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: Bank Flashcard]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kdjk/p9

Apa perbedaan mendasar antara definisi "Internet" (huruf kapital) dan "internet" (huruf kecil)?::"Internet" mengacu pada sistem jaringan komputer publik global yang menggunakan TCP/IP dan diatur oleh IANA, sedangkan "internet" adalah singkatan generik dari *internetwork* yang berarti kumpulan sembarang dua atau lebih jaringan fisik yang saling terhubung.

Mengapa protokol IP disebut mengusung model layanan "Best-Effort Delivery"?::Karena IP tidak memberikan jaminan mutlak paket akan sampai, tidak mengirimkan konfirmasi (ACK), tidak memulihkan paket hilang, dan mentoleransi duplikasi atau paket out-of-order demi menjaga router tetap sederhana.

Sebutkan 3 komponen pengalamatan wajib pada komunikasi TCP/IP beserta perannya!
?
1. Alamat Fisik / MAC ($48$ bit - Layer 2): Mengidentifikasi kartu perangkat keras (NIC) pada segmen jaringan lokal yang sama.
2. Alamat Logis / IP ($32$ bit - Layer 3): Mengidentifikasi antarmuka perangkat secara global untuk perutean ujung-ke-ujung (*end-to-end*).
3. Alamat Layanan / Port ($16$ bit - Layer 4): Mengidentifikasi proses atau aplikasi spesifik di dalam sistem operasi host.

Berapa ukuran minimum dan maksimum dari header IPv4?::$20$ byte (tanpa *Options*, saat nilai field IHL $= 5$) hingga maksimum $60$ byte (dengan *Options* maksimum $40$ byte, saat IHL $= 15$).

Apa fungsi field Time to Live (TTL) pada header IPv4 dan apa yang terjadi jika nilainya 0?::TTL membatasi masa hidup paket untuk mencegah *routing loops*. Setiap router menurunkan nilai TTL sebesar $1$. Jika TTL mencapai $0$, paket dibuang dan router mengirimkan pesan ICMP *Time Exceeded* ke pengirim.

Jelaskan mengapa fragmentasi IP ditunda reassembly-nya hingga tiba di host tujuan akhir!
?
1. Menjaga arsitektur router tetap *stateless* dan berkinerja tinggi tanpa membebani memori router perantara untuk menampung fragmen.
2. Fragmen-fragmen individual dapat melintasi rute yang berbeda-beda (*multipath routing*), sehingga router perantara belum tentu menerima seluruh fragmen secara lengkap.

Dalam jaringan komputer, satuan unit data PDU pada Lapisan Transport disebut ==Segment==, pada Lapisan Internet disebut ==Packet (atau Datagram)==, dan pada Lapisan Antarmuka Jaringan disebut ==Frame==.

Rumus perhitungan field Fragment Offset pada fragmentasi IP adalah ==Posisi Awal Data dibagi 8==, karena offset dinyatakan dalam satuan blok 8 oktet (64 bit).

Berapa rentang nilai oktet pertama dan default subnet mask untuk alamat IPv4 Kelas B?::Rentang oktet pertama adalah $128$ hingga $191$ (dimulai dengan bit `10`), dengan default subnet mask `255.255.0.0` ($/16$).

Sebutkan 3 blok alamat IP Privat yang dicadangkan oleh RFC 1918!
?
1. Kelas A Privat: `10.0.0.0/8` (Rentang: `10.0.0.0` s/d `10.255.255.255`).
2. Kelas B Privat: `172.16.0.0/12` (Rentang: `172.16.0.0` s/d `172.31.255.255`).
3. Kelas C Privat: `192.168.0.0/16` (Rentang: `192.168.0.0` s/d `192.168.255.255`).

Mengapa alamat IP dengan HostID yang seluruh bitnya diset bernilai 1 tidak boleh diberikan kepada host tunggal?::Karena alamat tersebut dipesan khusus sebagai Alamat Siaran Terarah (*Directed Broadcast Address*) yang merepresentasikan seluruh anggota host dalam subnet bersangkutan.

Ketika melakukan pengujian jaringan bertahap, perintah `ping 127.0.0.1` bertujuan untuk menguji ==keutuhan dan fungsi tumpukan perangkat lunak protokol TCP/IP lokal pada sistem operasi==.

Pesan galat ==Destination Host Unreachable== menandakan router tidak menemukan rute ke tujuan atau gagal melakukan resolusi ARP lokal, sedangkan ==Request Timed Out== menandakan paket terkirim namun respons tidak kunjung diterima sebelum batas waktu habis (misal karena diblokir firewall).

Protokol pada lapisan Internet yang bertugas memetakan alamat IP 32-bit ke alamat fisik MAC 48-bit pada jaringan siaran lokal adalah ==ARP (Address Resolution Protocol)==.

Algoritma perhitungan Header Checksum IPv4 menggunakan metode penjumlahan ==1's complement sum dari kata 16-bit==, di mana pada penerima hasil penjumlahan seluruh kata beserta checksum harus menghasilkan nilai ==0x0000 (atau bit biner bernilai 1 seluruhnya)==.

---

> [!navigasi] Navigasi Subbab
> ◀️ [[#9. Studi Kasus Implementasi Klien (Windows 9x) dan Utilitas Pengujian Jaringan|Sebelumnya: 9. Implementasi Klien & Diagnostik]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: Latihan Soal Evaluasi]]

---

## 📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Karakteristik Layanan IP)
Protokol Internet (IP) beroperasi pada Lapisan Jaringan dan menerapkan paradigma layanan *connectionless* serta *best-effort delivery*. Manakah pernyataan berikut yang secara akurat menjelaskan konsekuensi teknis langsung dari kombinasi kedua paradigma tersebut?
A. Setiap datagram dijamin tiba di tujuan secara terurut (*in-order*) karena menempuh sirkuit virtual yang telah dipesan sebelumnya.  
B. Router akan membuang paket jika buffer penuh tanpa memberikan kompensasi transmisi ulang di Lapisan Jaringan, dan paket-paket yang berurutan dapat menempuh jalur fisik yang berbeda-beda.  
C. Router perantara akan mengirimkan pesan konfirmasi positif (*ACK*) kembali ke host pengirim untuk setiap paket yang berhasil diteruskan ke hop berikutnya.  
D. Jika terjadi kerusakan pada salah satu fragmen datagram, router penerima fragmen tersebut akan meminta pengirim mentransmisikan ulang hanya fragmen yang rusak tersebut.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** B. Router akan membuang paket jika buffer penuh tanpa memberikan kompensasi transmisi ulang di Lapisan Jaringan, dan paket-paket yang berurutan dapat menempuh jalur fisik yang berbeda-beda.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. Paradigma *Best-Effort Delivery* berarti protokol IP tidak menjamin keandalan pengiriman: jika terjadi *congestion* atau galat bit pada media fisik, router berhak membuang paket (*packet drop*) tanpa kewajiban melakukan transmisi ulang (*unreliable*). Jaminan keandalan diserahkan kepada protokol lapisan atas (TCP).
> 2. Paradigma *Connectionless* berarti setiap datagram diperlakukan sebagai entitas independen yang diproses secara terpisah. Akibatnya, dua paket yang dikirimkan secara berurutan dapat dirutekan melalui jalur yang berlainan (*multipath*), sehingga dapat tiba di host tujuan dengan variasi latensi (*jitter*) serta berpotensi tidak berurutan (*out-of-order*).
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A salah:** Itu adalah karakteristik jaringan *Virtual Circuit* / *Connection-Oriented* (seperti ATM atau X.25), bukan IP datagram.
> - **Opsi C salah:** IP sama sekali tidak mengenal mekanisme ACK hop-by-hop.
> - **Opsi D salah:** Router perantara tidak pernah meminta retransmisi fragmen; jika satu fragmen hilang, seluruh datagram dibuang di tujuan akhir.

---

### Soal 2 (Konseptual: Regulasi dan Semantik Istilah)
Berdasarkan dokumen sejarah standarisasi Internet (RFC 675 dan RFC 1166), apakah perbedaan struktural antara penggunaan istilah `Internet` (dengan awalan huruf kapital) dan `internet` (dengan awalan huruf kecil)?
A. `Internet` merujuk pada jaringan komputer yang menggunakan kabel serat optik, sedangkan `internet` merujuk pada jaringan lokal nirkabel.  
B. `Internet` merujuk pada sistem jaringan global terbuka yang menggunakan TCP/IP dan ruang alamat terkoordinasi IANA, sedangkan `internet` merujuk pada sembarang interkoneksi antara dua atau lebih jaringan fisik yang berbeda.  
C. `Internet` adalah nama dagang komersial yang dipatenkan oleh ARPANET, sedangkan `internet` adalah protokol pertukaran surat elektronik internal.  
D. `Internet` adalah jaringan intranet yang dilindungi enkripsi, sedangkan `internet` adalah jaringan publik tanpa firewall.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** B. `Internet` merujuk pada sistem jaringan global terbuka yang menggunakan TCP/IP dan ruang alamat terkoordinasi IANA, sedangkan `internet` merujuk pada sembarang interkoneksi antara dua atau lebih jaringan fisik yang berbeda.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Istilah `internet` (huruf kecil) berasal dari konsep generik *internetworking* (interkoneksi antarjaringan komputer yang heterogen). Hubungan privat leased-line antara kampus IPB dan kantor Pemda Bogor sudah dapat disebut sebagai sebuah *internet*.
> - Istilah `Internet` (huruf kapital) secara spesifik merujuk pada infrastruktur jaringan global publik sedunia yang menggunakan tumpukan protokol TCP/IP, di mana pengalokasian alamat IP dan nama domain dikelola secara resmi oleh IANA/ICANN.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A, C, dan D mencampuradukkan media transmisi fisik, status hak cipta, dan terminologi keamanan yang sama sekali tidak relevan dengan definisi resmi RFC.

---

### Soal 3 (Konseptual: Aturan Alokasi Alamat IP)
Dalam perancangan pengalamatan IPv4 pada suatu segmen LAN, seorang teknisi dilarang memberikan alamat `172.20.10.255/24` kepada antarmuka komputer workstation. Mengapa penetapan alamat tersebut dilarang?
A. Karena alamat tersebut merupakan alamat loopback perangkat lunak.  
B. Karena seluruh bit pada bagian HostID bernilai 1, yang dipesan sebagai *Directed Broadcast Address* bagi subnet bersangkutan.  
C. Karena oktet pertama bernilai 172 yang merupakan alamat multicast kelas D.  
D. Karena seluruh bit pada bagian NetID bernilai 0, yang menandakan rute default.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** B. Karena seluruh bit pada bagian HostID bernilai 1, yang dipesan sebagai *Directed Broadcast Address* bagi subnet bersangkutan.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. Notasi $/24$ menunjukkan bahwa $24$ bit pertama adalah NetID (`172.20.10`), sedangkan $8$ bit terakhir adalah HostID.
> 2. Nilai oktet terakhir adalah $255_{10} = 11111111_2$ (seluruh bit HostID bernilai 1).
> 3. Berdasarkan aturan baku pengalamatan IP, alamat dengan HostID bernilai all-1s dipesan khusus sebagai alamat siaran terarah (*Directed Broadcast Address*) untuk mengirimkan pesan ke seluruh host dalam subnet tersebut secara simultan, sehingga tidak boleh dilekatkan pada host personal.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A salah:** Alamat loopback berada pada blok `127.0.0.0/8`.
> - **Opsi C salah:** Alamat multicast (Kelas D) berada pada rentang oktet pertama $224 - 239$, sedangkan $172$ adalah Kelas B.
> - **Opsi D salah:** NetID bernilai `172.20.10`, bukan bernilai 0.

---

### Soal 4 (Konseptual: Analisis Ruang Alamat RFC 1918)
Dari daftar alamat IPv4 berikut, manakah kelompok yang **seluruhnya** merupakan alamat IP Privat yang sah menurut RFC 1918?
A. `10.1.2.3`, `172.32.1.1`, dan `192.168.1.1`  
B. `10.254.1.1`, `172.16.50.1`, dan `192.167.10.1`  
C. `10.0.0.1`, `172.25.100.4`, dan `192.168.254.254`  
D. `172.15.1.1`, `192.168.0.1`, dan `127.0.0.1`

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** C. `10.0.0.1`, `172.25.100.4`, dan `192.168.254.254`
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Tiga blok privat RFC 1918:
> - Blok A: `10.0.0.0` s/d `10.255.255.255`
> - Blok B: `172.16.0.0` s/d `172.31.255.255`
> - Blok C: `192.168.0.0` s/d `192.168.255.255`
> 
> Mari uji opsi C:
> - `10.0.0.1` $\to$ masuk dalam blok `10.0.0.0/8` (Sah privat).
> - `172.25.100.4` $\to$ oktet kedua $25$, berada dalam rentang $16 \le 25 \le 31$ (Sah privat).
> - `192.168.254.254` $\to$ masuk dalam blok `192.168.0.0/16` (Sah privat).
> 
> **Analisis Jebakan & Opsi Lain:**
> - Pada Opsi A: `172.32.1.1` adalah **IP Publik** karena oktet kedua $32 > 31$.
> - Pada Opsi B: `192.167.10.1` adalah **IP Publik** karena oktet kedua $167 \ne 168$.
> - Pada Opsi D: `172.15.1.1` adalah **IP Publik** ($15 < 16$), dan `127.0.0.1` adalah alamat khusus loopback, bukan alokasi RFC 1918.

---

### Soal 5 (Hitungan & Tracing: Fragmentasi Datagram IP)
Sebuah paket IPv4 dengan total panjang (*Total Length*) sebesar $2420$ byte dan ukuran header $20$ byte (tanpa Options) harus melintasi jaringan taut data dengan nilai MTU sebesar $700$ byte. Tentukan:
1. Jumlah fragmen yang terbentuk.
2. Nilai *Total Length*, *Data Payload*, *MF Flag*, dan *Fragment Offset* untuk setiap fragmen!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** Terbentuk 4 fragmen dengan rincian parameter:
> - Fragmen 1: Total Length $= 692$ byte, Data $= 672$ byte, $\text{MF} = 1$, $\text{Offset} = 0$.
> - Fragmen 2: Total Length $= 692$ byte, Data $= 672$ byte, $\text{MF} = 1$, $\text{Offset} = 84$.
> - Fragmen 3: Total Length $= 692$ byte, Data $= 672$ byte, $\text{MF} = 1$, $\text{Offset} = 168$.
> - Fragmen 4: Total Length $= 404$ byte, Data $= 384$ byte, $\text{MF} = 0$, $\text{Offset} = 252$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Hitung Beban Muatan Data Asli:**
>    $$\text{Total Data} = \text{Total Length} - \text{Header Length} = 2420 - 20 = 2400 \text{ byte}$$
> 2. **Kapasitas Payload Maksimum per Fragmen (MTU $= 700$ byte):**
>    $$\text{Maks Payload Teoretis} = \text{MTU} - 20 = 700 - 20 = 680 \text{ byte}$$
>    *Aturan Mutlak:* Ukuran data fragmen (kecuali fragmen terakhir) wajib merupakan **kelipatan $8$ bita**.
>    $$\lfloor 680 / 8 \rfloor \times 8 = 85 \times 8 = \mathbf{672 \text{ byte}}$$
>    Jadi, setiap fragmen perantara hanya boleh membawa maksimum $672$ byte data.
> 3. **Perhitungan Dekomposisi Fragmen:**
>    - **Fragmen 1:**
>      - Data yang diangkut: $672$ byte (Bita $0$ s/d $671$).
>      - $\text{Total Length} = 672 + 20 = 692$ byte.
>      - $\text{MF Flag} = 1$ (karena sisa data masih $2400 - 672 = 1728$ byte).
>      - $\text{Fragment Offset} = 0 / 8 = \mathbf{0}$.
>    - **Fragmen 2:**
>      - Data yang diangkut: $672$ byte (Bita $672$ s/d $1343$).
>      - $\text{Total Length} = 672 + 20 = 692$ byte.
>      - $\text{MF Flag} = 1$ (sisa data masih $1728 - 672 = 1056$ byte).
>      - $\text{Fragment Offset} = 672 / 8 = \mathbf{84}$.
>    - **Fragmen 3:**
>      - Data yang diangkut: $672$ byte (Bita $1344$ s/d $2015$).
>      - $\text{Total Length} = 672 + 20 = 692$ byte.
>      - $\text{MF Flag} = 1$ (sisa data masih $1056 - 672 = 384$ byte).
>      - $\text{Fragment Offset} = 1344 / 8 = \mathbf{168}$.
>    - **Fragmen 4 (Fragmen Terakhir):**
>      - Sisa data yang diangkut: $384$ byte (Bita $2016$ s/d $2399$).
>      - $\text{Total Length} = 384 + 20 = 404$ byte.
>      - $\text{MF Flag} = 0$ (fragmen terakhir).
>      - $\text{Fragment Offset} = 2016 / 8 = \mathbf{252}$.
> 4. **Verifikasi:** Total data $= 672 + 672 + 672 + 384 = 2400$ byte. Nilai offset $252 \times 8 = 2016$ (cocok).

---

### Soal 6 (Hitungan & Tracing: Perhitungan Header Checksum IPv4)
Diberikan sebuah header IPv4 berukuran 20-byte yang direpresentasikan dalam format heksadesimal 16-bit sebagai berikut (field Checksum mula-mula diset `0x0000`):
- Kata 1: `0x4500` (Version 4, IHL 5, TOS 0)
- Kata 2: `0x003C` (Total Length 60 byte)
- Kata 3: `0x1C46` (Identification)
- Kata 4: `0x4000` (Flags DF=1, Offset 0)
- Kata 5: `0x4006` (TTL 64, Protocol TCP 6)
- Kata 6: `0x0000` (Field Checksum awal)
- Kata 7: `0xC0A8` (Source IP: 192.168.x.x)
- Kata 8: `0x010A` (Source IP: x.x.1.10)
- Kata 9: `0xAC10` (Dest IP: 172.16.x.x)
- Kata 10: `0x020F` (Dest IP: x.x.2.15)

Hitung nilai *Header Checksum* biner 16-bit yang harus dituliskan pada Kata 6!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** Nilai Header Checksum adalah `0xB327`.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Sesuai RFC 791, algoritma Checksum menjumlahkan seluruh kata $16$-bit dalam format aritmatika *1's complement sum*, kemudian membalik bit hasilnya (*bitwise NOT*).
> 
> 1. **Penjumlahan Heksadesimal Bertahap:**
>    $$\begin{aligned}
>    \text{Kata 1} + \text{Kata 2} &= 0x4500 + 0x003C = 0x453C \\
>    0x453C + \text{Kata 3} &= 0x453C + 0x1C46 = 0x6182 \\
>    0x6182 + \text{Kata 4} &= 0x6182 + 0x4000 = 0xA182 \\
>    0xA182 + \text{Kata 5} &= 0xA182 + 0x4006 = 0xE188 \\
>    0xE188 + \text{Kata 7} &= 0xE188 + 0xC0A8 = 0x1A230 \quad (\text{Muncul carry 1}) \\
>    \end{aligned}$$
>    Lakukan *End-Around Carry* (tambahkan carry ke LSB):
>    $$0xA230 + 1 = 0xA231$$
> 
>    Lanjutkan penjumlahan sisa kata:
>    $$\begin{aligned}
>    0xA231 + \text{Kata 8} &= 0xA231 + 0x010A = 0xA33B \\
>    0xA33B + \text{Kata 9} &= 0xA33B + 0xAC10 = 0x14F4B \quad (\text{Muncul carry 1}) \\
>    \end{aligned}$$
>    Lakukan *End-Around Carry*:
>    $$0x4F4B + 1 = 0x4F4C$$
> 
>    Tambahkan kata terakhir:
>    $$0x4F4C + \text{Kata 10} = 0x4F4C + 0x020F = \mathbf{0x4CD8}$$
> 
> 2. **Operasi 1's Complement (Bitwise Inversion / NOT):**
>    $$\text{Checksum} = \sim 0x4CD8 = 0xFFFF - 0x4CD8 = \mathbf{0xB327}$$
> 
> 3. **Verifikasi:**
>    $$0x4CD8 + 0xB327 = 0xFFFF \equiv 0 \pmod{2^{16}-1} \quad (\text{Valid} \ \checkmark)$$

---

### Soal 7 (Hitungan & Tracing: Dekomposisi Header dari Hex Dump)
Perhatikan baris tangkapan paket Wireshark berikut yang menampilkan 20 byte pertama dari header IPv4:
`45 00 00 28 5a 23 40 00 80 06 b2 a1 c0 a8 01 05 08 08 08 08`
Ekstrak dan tentukan informasi berikut:
1. Nilai IHL dan panjang header dalam byte.
2. Total panjang paket (*Total Length*).
3. Nilai TTL (*Time to Live*) dan Protokol Transport yang dibawa.
4. Alamat IP Sumber dan Alamat IP Tujuan dalam notasi dotted-decimal.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. $\text{IHL} = 5$ (Panjang header $= 20$ byte).
> 2. $\text{Total Length} = 40$ byte (Data payload $= 20$ byte).
> 3. $\text{TTL} = 128$, $\text{Protokol} = 6$ (TCP).
> 4. $\text{Source IP} = 192.168.1.5$, $\text{Destination IP} = 8.8.8.8$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Byte 0 (`0x45`): Nibble tinggi $= 4$ (IPv4), Nibble rendah $= 5$ (IHL).  
>   $\text{Panjang Header} = 5 \times 4\text{ byte} = 20\text{ byte}$.
> - Byte 2 & 3 (`0x00 0x28`): $\text{Total Length} = 0x0028_{16} = 40_{10}$ byte.
> - Byte 8 (`0x80`): $\text{TTL} = 0x80_{16} = 128_{10}$.
> - Byte 9 (`0x06`): $\text{Protocol} = 0x06_{16} = 6$ (menunjukkan muatan TCP).
> - Byte 12 s/d 15 (`0xc0 0xa8 0x01 0x05`):  
>   $0xc0 = 192$, $0xa8 = 168$, $0x01 = 1$, $0x05 = 5 \implies \mathbf{192.168.1.5}$.
> - Byte 16 s/d 19 (`0x08 0x08 0x08 0x08`):  
>   $0x08 = 8 \implies \mathbf{8.8.8.8}$ (Google Public DNS).

---

### Soal 8 (Hitungan & Tracing: Penentuan Parameter Jaringan Classful)
Sebuah institusi pendidikan diberikan sebuah blok alamat IP publik kelas B: `150.107.0.0`. Tentukan:
1. Subnet mask default dari blok tersebut dalam biner dan dotted-decimal.
2. Jumlah bit NetID dan bit HostID.
3. Jumlah host maksimum yang dapat terhubung secara valid di dalam jaringan tersebut.
4. Alamat Network dan Alamat Broadcast dari jaringan tersebut.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> 1. Default Mask: `11111111.11111111.00000000.00000000` (`255.255.0.0` atau `/16`).
> 2. Bit NetID $= 16$ bit, Bit HostID $= 16$ bit.
> 3. Jumlah host valid $= 65.534$ host.
> 4. Alamat Network $= 150.107.0.0$, Alamat Broadcast $= 150.107.255.255$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. Alamat berawalan $150$ berada dalam batas $128 \le 150 \le 191$, yang secara mutlak merupakan **Kelas B**.
> 2. Kelas B memiliki alokasi 16 bit NetID dan 16 bit HostID.
> 3. Rumus jumlah host maksimum yang dapat dialokasikan pada subnet dengan $H$ bit HostID:
>    $$\text{Host Valid} = 2^H - 2 = 2^{16} - 2 = 65.536 - 2 = \mathbf{65.534 \text{ host}}$$
>    *Pengurangan 2:* Alamat pertama (`150.107.0.0`) adalah ID Network, dan alamat terakhir (`150.107.255.255`) adalah Broadcast.

---

### Soal 9 (Kasus & Desain: Perancangan Subnet Multi-Homed Router)
Sebuah gedung laboratorium komputer IPB University memiliki tiga ruangan praktikum: Ruang Riset (40 PC), Ruang Multimedia (120 PC), dan Ruang Server (10 Server). Ketiga ruangan dihubungkan oleh sebuah router sentral yang memiliki 3 antarmuka ethernet. Jika administrator memiliki alokasi blok Kelas C privat `192.168.10.0/24`:
1. Mengapa alokasi Kelas C tunggal tersebut dapat atau tidak dapat memenuhi kebutuhan ketiga ruangan jika menggunakan skema Classful standar tanpa subnetting?
2. Jika administrator mengimplementasikan Classful IP terpisah untuk masing-masing ruangan, tentukan konfigurasi NetID, Gateway, dan rentang IP yang ideal untuk ketiga segmen tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> 1. Tidak dapat memenuhi jika menggunakan skema Classful murni tanpa subnetting, karena setiap interface router membatasi domain siaran (broadcast domain) yang berbeda, sehingga membutuhkan NetID yang berbeda pula.
> 2. Administrator harus mengalokasikan 3 blok jaringan Kelas C terpisah:
>    - Segmen Ruang Multimedia: `192.168.10.0/24` (Gateway: `192.168.10.1`, Host: `192.168.10.2` - `.254`).
>    - Segmen Ruang Riset: `192.168.11.0/24` (Gateway: `192.168.11.1`, Host: `192.168.11.2` - `.254`).
>    - Segmen Ruang Server: `192.168.12.0/24` (Gateway: `192.168.12.1`, Host: `192.168.12.2` - `.254`).
> 
> **Langkah Pengerjaan & Analisis Desain:**
> - Dalam aturan perutean IP, router berfungsi memisahkan jaringan fisik. Setiap antarmuka router wajib berada pada **Network ID yang berbeda**.
> - Jika hanya ada satu blok Kelas C standar (`/24`), seluruh host harus berada dalam satu NetID yang sama. Hal ini bertentangan dengan topologi 3 port router fisik. Oleh karena itu, dalam konteks materi Classful IP (sebelum materi Subnetting VLSM diajarkan di P10), solusi yang sah adalah menugaskan blok jaringan privat Kelas C yang berbeda untuk setiap antarmuka router.

---

### Soal 10 (Kasus & Desain: Analisis Troubleshooting Kerusakan Jaringan)
Seorang mahasiswa di laboratorium melaporkan bahwa komputernya (`IP: 192.168.1.15`, `Netmask: 255.255.255.0`, `Gateway: 192.168.1.1`) tidak dapat membuka situs web kampus. Teknisi melakukan investigasi bertahap:
1. `ping 127.0.0.1` $\to$ **Reply 0% loss**.
2. `ping 192.168.1.15` $\to$ **Reply 0% loss**.
3. `ping 192.168.1.1` $\to$ **Destination Host Unreachable**.
4. Komputer teman di sebelahnya (`192.168.1.16`) dapat mengakses internet dengan lancar.

Berdasarkan data diagnostik di atas, analisislah di mana letak persis kerusakan sistem tersebut dan berikan langkah konkret perbaikannya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:** Kerusakan terjadi pada koneksi fisik layer 1/2 antara komputer mahasiswa dengan switch lokal (kabel UTP putus/longgar, port switch rusak, atau kesalahan konfigurasi VLAN pada port switch).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Uji 1 Sukses (`127.0.0.1`):** Menandakan tumpukan perangkat lunak protokol TCP/IP di dalam OS Windows berfungsi dengan normal.
> 2. **Uji 2 Sukses (`192.168.1.15`):** Menandakan driver NIC terpasang dengan benar dan OS mengenali alamat IP lokalnya.
> 3. **Uji 3 Gagal (`Destination Host Unreachable` ke Gateway `192.168.1.1`):** Menandakan komputer pengirim gagal mengirimkan frame keluar ke gateway lokal. Pesan ini muncul karena protokol ARP gagal memetakan IP `192.168.1.1` ke MAC address gateway (tidak ada respons ARP Reply yang diterima kembali oleh NIC).
> 4. **Komputer Sebelah Sukses:** Membuktikan bahwa router gateway dalam kondisi hidup dan internet ISP berfungsi normal. Masalah terlokalisir secara eksklusif pada jalur fisik komputer mahasiswa tersebut ke switch.
> 
> **Langkah Perbaikan Konkret:**
> - Periksa lampu indikator LED Link/Act pada port NIC komputer dan port switch.
> - Pasang ulang atau ganti kabel patch cord UTP (RJ-45) dari komputer mahasiswa ke stopkontak dinding / switch.
> - Pindahkan ke port switch lain yang terbukti aktif.

---

> [!navigasi] Navigasi Subbab
> ◀️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: Bank Flashcard]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P9: TCP/IP Internetworking, Protokol IP, dan Pengalamatan Classful IPv4</b>"]

    Root --> B1["<b>1. Fondasi Internetworking</b>"]
    Root --> B2["<b>2. Arsitektur TCP/IP Suite</b>"]
    Root --> B3["<b>3. Protokol IP & Format Header</b>"]
    Root --> B4["<b>4. MTU & Fragmentasi Datagram</b>"]
    Root --> B5["<b>5. Pengalamatan Classful IPv4</b>"]
    Root --> B6["<b>6. Private IP & Diagnostik Klien</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Motivasi Internetworking</b><br/>- Menjembatani heterogenitas LAN dan WAN<br/>- Software sediakan layanan universal, hardware sediakan transmisi"]
    B1 --> B1_2["<b>Taksonomi Spasial Jaringan</b><br/>- BAN, PAN, LAN, CAN, MAN, WAN<br/>- Domain akses: Intranet, Extranet, dan Internet Global"]
    B1 --> B1_3["<b>Semantik Internet vs internet</b><br/>- 'Internet': Sistem global publik berbasis TCP/IP & IANA<br/>- 'internet': Sembarang interkoneksi 2+ jaringan fisik"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Model Berlapis & Hourglass</b><br/>- IP sebagai 'narrow waist' di tengah tumpukan<br/>- Pemetaan 7 layer OSI menjadi 4 layer TCP/IP"]
    B2 --> B2_2["<b>Layanan Transport L4</b><br/>- TCP: Reliable, byte-stream, connection-oriented<br/>- UDP: Unreliable datagram, connectionless, low-latency"]
    B2 --> B2_3["<b>Protokol Pendukung L3</b><br/>- ICMP: Pelaporan galat & diagnostik operasional<br/>- ARP & RARP: Resolusi alamat logis IP ke MAC fisik"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Model Layanan IP</b><br/>- Best-effort delivery: Unreliable, no ACK, paket bisa hilang<br/>- Datagram: Bebas, multipath routing, jitter, out-of-order"]
    B3 --> B3_2["<b>Struktur Header IPv4</b><br/>- Ukuran minimum 20 byte hingga maksimum 60 byte (IHL 5-15)<br/>- TTL cegah routing loop; Protocol ID tentukan L4"]
    B3 --> B3_3["<b>Header Checksum 16-Bit</b><br/>- Aritmatika 1's complement sum modulo 2^16 - 1<br/>- Wajib dihitung ulang di setiap hop router karena TTL berkurang"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Konsep MTU Fisik</b><br/>- Kapasitas payload maksimum frame perangkat keras<br/>- Ethernet: 1500 byte, FDDI: 4352 byte, ATM: 48 byte"]
    B4 --> B4_2["<b>Aturan Fragmentasi</b><br/>- Router pecah paket jika Datagram > MTU<br/>- Data muatan wajib kelipatan 8 oktet (Fragment Offset)"]
    B4 --> B4_3["<b>Destination Reassembly</b><br/>- Router perantara dilarang reassembly (stateless design)<br/>- Penggabungan fragmen ditunda hingga tiba di host tujuan"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Anatomi Alamat IPv4</b><br/>- 32-bit identifier pada interface jaringan (Dotted-Decimal)<br/>- Partisi hierarkis: Network ID (NetID) + Host ID (HostID)"]
    B5 --> B5_2["<b>Partisi Kelas A s/d E</b><br/>- Kelas A: Bit 0 (1-126), /8, 16M host (50% ruang alamat)<br/>- Kelas B: Bit 10 (128-191), /16, 65K host (25% ruang alamat)<br/>- Kelas C: Bit 110 (192-223), /24, 254 host (12.5% ruang alamat)"]
    B5 --> B5_3["<b>Aturan Baku Pengalamatan</b><br/>- NetID 127 dicadangkan untuk Loopback lokal<br/>- HostID all-0s untuk Alamat Jaringan, all-1s untuk Broadcast"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>Alokasi Private IP (RFC 1918)</b><br/>- 10.0.0.0/8, 172.16.0.0/12, 192.168.0.0/16<br/>- Unregistered, non-routable di Internet, hemat alamat via NAT"]
    B6 --> B6_2["<b>Perangkat Diagnostik CLI</b><br/>- ping (ICMP Echo), tracert (peta hop via kenaikan TTL)<br/>- ipconfig (cek konfigurasi L2/L3), netstat (soket L4)"]
    B6 --> B6_3["<b>Sistematika Uji Bertahap</b><br/>- 1. Loopback 127.0.0.1 -> 2. IP Sendiri -> 3. Gateway -> 4. Remote<br/>- Bedakan Destination Host Unreachable vs Request Timed Out"]
```

---

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P8_Packet_Switching_Networks|P8: Jaringan Packet-Switching dan Algoritma Perutean]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[KDJK|Halaman Utama Mata Kuliah]] | ▶️ **Selanjutnya:** [[P10_Subnetting_CIDR_dan_IPv6|P10: Subnetting, CIDR, dan IPv6]]

