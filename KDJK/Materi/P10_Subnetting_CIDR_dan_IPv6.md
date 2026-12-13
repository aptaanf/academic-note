---
title: "Pengalamatan Subnet, CIDR, dan VLSM: Arsitektur Hierarki 3-Tingkat, Masking Bitwise, dan Supernetting"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "P10"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-11-09
---

# P10: Pengalamatan Subnet (Subnet Addressing), CIDR, dan VLSM

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P9_TCP_IP_Internetworking_dan_Classful_IPv4|P9: TCP/IP Internetworking & Classful IPv4]] | 🏠 **Index Matkul:** [[KDJK|Halaman Utama Mata Kuliah]] | ▶️ **Selanjutnya:** [[P11_Aplikasi_Internet_dan_Layanan_Jaringan|P11: Aplikasi Internet dan Layanan Jaringan]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan ke-10 ini membedah revolusi arsitektur pengalamatan Internet Protocol (IP) dari sistem kaku dua-tingkat (*Classful Addressing*) menuju sistem fleksibel berbasis subnetting dan agregasi tanpa kelas (*Classless Addressing*). Dekonstruksi materi diawali dengan evaluasi kelemahan struktural sistem Classful: ledakan domain siaran (*broadcast radiation*) pada jaringan datar (*flat network* Kelas B dengan $>60.000$ host), kelangkaan ekstrem ruang alamat, serta membengkaknya tabel perutean (*routing table explosion*) pada tulang punggung (*backbone*) Internet global pada era 1993. Sebagai solusi fundamental pertama, **Teknik Subnetting (RFC 950)** diperkenalkan untuk memecah *Host ID* menjadi *Subnet ID* melalui konsep *Extended Network Prefix*, mewujudkan hierarki tiga-tingkat (*Network-Subnet-Host*) yang transparan bagi router eksternal. Dokumen ini mengupas secara matematis operasi logika *bitwise AND* menggunakan **Subnet Mask** (notasi biner, desimal bertitik, heksadesimal, dan *prefix length* $/n$), tracing mendalam partisi $27$-bit ($8$ subnet dengan ukuran blok $32$), hingga implementasi topologi fisik multi-departemen. Pembahasan kemudian ditingkatkan ke ranah **Classless Inter-Domain Routing (CIDR / RFC 1518 & 1519)** untuk supernetting dan alokasi ISP yang efisien, serta prinsip perancangan adaptif **Variable Length Subnet Mask (VLSM)**.

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Tinjauan Ulang Pengalamatan Classful dan Alamat Khusus (Special IP Addresses)|1. Tinjauan Ulang Classful & Alamat Khusus]]
>   - [[#1.1 Struktur Partisi Kelas A, B, C, D, dan E|1.1 Struktur Partisi Kelas A hingga E]]
>   - [[#1.2 Taksonomi Alamat IP Khusus (Special Purpose IP Addresses)|1.2 Taksonomi Alamat IP Khusus]]
>   - [[#1.3 Analisis Latihan Mandiri Kelas: Topologi Multi-Homed Router Classful|1.3 Analisis Latihan Topologi Multi-Homed Router]]
> - [[#2. Krisis Arsitektur Classful dan Lima Masalah Fundamental Jaringan Besar|2. Krisis Classful & Lima Masalah Jaringan Besar]]
>   - [[#2.1 Krisis Jaringan Datar (The Problem of Large "Flat Networks")|2.1 Krisis Jaringan Datar (Flat Networks)]]
>   - [[#2.2 Dekonstruksi Lima Masalah Pokok Classful IP dan Matriks Solusinya|2.2 Dekonstruksi Lima Masalah Pokok & Matriks Solusi]]
> - [[#3. Konsep Fundamental dan Arsitektur Subnet Addressing (Hierarki 3-Tingkat)|3. Konsep & Arsitektur Subnet Addressing]]
>   - [[#3.1 Transformasi Hierarki Pengalamatan: Dari 2-Tingkat ke 3-Tingkat|3.1 Transformasi Hierarki: 2-Tingkat ke 3-Tingkat]]
>   - [[#3.2 Konsep Extended Network Prefix dan Peminjaman Bit|3.2 Konsep Extended Network Prefix]]
>   - [[#3.3 Prinsip Transparansi Subnet Eksternal (External Transparency)|3.3 Prinsip Transparansi Subnet Eksternal]]
>   - [[#3.4 Rencana Pengalamatan Tipikal Organisasi Kampus (Campus Addressing Plan)|3.4 Rencana Pengalamatan Tipikal Kampus]]
>   - [[#3.5 Motivasi dan Keuntungan Arsitektural Subnetting|3.5 Motivasi & Keuntungan Arsitektural Subnetting]]
> - [[#4. Mekanisme Matematis Subnet Mask dan Operasi Bitwise Logika|4. Mekanisme Subnet Mask & Operasi Bitwise]]
>   - [[#4.1 Hakikat dan Struktur Subnet Mask 32-Bit|4.1 Hakikat & Struktur Subnet Mask 32-Bit]]
>   - [[#4.2 Empat Format Representasi Subnet Mask (Biner, Desimal, Heksa, Prefix)|4.2 Empat Format Representasi Subnet Mask]]
>   - [[#4.3 Operasi Logika Bitwise AND untuk Ekstraksi Network Address|4.3 Operasi Logika Bitwise AND]]
>   - [[#4.4 Arsitektur Subnetting Fisik Tingkat Perusahaan (Enterprise Topology)|4.4 Arsitektur Subnetting Fisik Perusahaan]]
> - [[#5. Analisis Tracing dan Komparasi Studi Kasus Subnetting (16-bit, 24-bit, dan 27-bit)|5. Tracing & Komparasi Subnetting (16, 24, 27-bit)]]
>   - [[#5.1 Kasus 1: Masking 16-Bit pada Alamat Kelas A (44.132.1.20)|5.1 Kasus 1: Masking 16-Bit Kelas A]]
>   - [[#5.2 Kasus 2: Masking 24-Bit pada Alamat Kelas A (44.132.1.20)|5.2 Kasus 2: Masking 24-Bit Kelas A]]
>   - [[#5.3 Kasus 3: Tracing Lengkap Masking 27-Bit pada Alamat Kelas B (167.205.9.41)|5.3 Kasus 3: Tracing Lengkap Masking 27-Bit Kelas B]]
>   - [[#5.4 Tabel Partisi Lengkap 8 Subnet Hasil Masking 27-Bit|5.4 Tabel Partisi Lengkap 8 Subnet]]
> - [[#6. Classless Inter-Domain Routing (CIDR) dan Supernetting|6. CIDR dan Supernetting]]
>   - [[#6.1 Latar Belakang Sejarah: Krisis Kapasitas Router Backbone 1993|6.1 Latar Belakang: Krisis Router Backbone 1993]]
>   - [[#6.2 Konsep Dasar CIDR: Menghapus Konsep Kelas (Classless)|6.2 Konsep Dasar CIDR]]
>   - [[#6.3 Notasi CIDR dan Hubungan Ukuran Prefix vs Ukuran Jaringan|6.3 Notasi CIDR & Tabel Ukuran Jaringan]]
>   - [[#6.4 Studi Kasus Alokasi Blok CIDR oleh Penyedia Layanan Internet (ISP)|6.4 Studi Kasus Alokasi Blok CIDR oleh ISP]]
> - [[#7. Prinsip Perancangan Variable Length Subnet Mask (VLSM)|7. Prinsip Perancangan VLSM]]
>   - [[#7.1 Filosofi Dasar VLSM: Mengakhiri Pemborosan Subnet Statis (FLSM)|7.1 Filosofi Dasar VLSM]]
>   - [[#7.2 Metodologi Desain VLSM: Alokasi Bertahap dari Terbesar ke Terkecil|7.2 Metodologi Desain VLSM]]
>   - [[#7.3 Syarat Mutlak Protokol Perutean untuk Mendukung VLSM|7.3 Syarat Protokol Perutean Pendukung VLSM]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|📝 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Tinjauan Ulang Pengalamatan Classful dan Alamat Khusus (Special IP Addresses)

### 1.1 Struktur Partisi Kelas A, B, C, D, dan E

Dalam skema awal pengalamatan IPv4 ($32$ bit), ruang alamat dibagi secara kaku menjadi dua bagian utama: **Network Identifier (NetID)** dan **Host Identifier (HostID)**. Pembagian ini ditentukan secara implisit berdasarkan pola bit pembuka (*initial bits*) pada oktet pertama.

```text
 0                   1                   2                   3
 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1 2 3 4 5 6 7 8 9 0 1
+-+-------------------------------+-------------------------------+
|0|             NetID             |             HostID            |  Kelas A (/8)
+-+-+-----------------------------+-------------------------------+
|1 0|            NetID            |             HostID            |  Kelas B (/16)
+-+-+-+---------------------------+-------------------------------+
|1 1 0|           NetID           |             HostID            |  Kelas C (/24)
+-+-+-+-+-------------------------+-------------------------------+
|1 1 1 0|                    Multicast Address                    |  Kelas D (Multicast)
+-+-+-+-+-+-------------------------------------------------------+
|1 1 1 1 0|                   Reserved / Experimental             |  Kelas E (Eksperimen)
+-+-+-+-+-+-------------------------------------------------------+
```

| Kelas | Bit Awal (*Initial Bits*) | Bit NetID | Bit HostID | Rentang Oktet Pertama (Desimal) | Rentang Alamat Lengkap | Total Jaringan | Host Valid per Jaringan |
| :---: | :---: | :---: | :---: | :---: | :--- | :---: | :---: |
| **A** | `0` | $7$ | $24$ | $0 - 127$ ($1-126$ host) | `0.0.0.0` – `127.255.255.255` | $126$ | $2^{24}-2 = \mathbf{16.777.214}$ |
| **B** | `10` | $14$ | $16$ | $128 - 191$ | `128.0.0.0` – `191.255.255.255` | $16.384$ | $2^{16}-2 = \mathbf{65.534}$ |
| **C** | `110` | $21$ | $8$ | $192 - 223$ | `192.0.0.0` – `223.255.255.255` | $2.097.152$ | $2^8-2 = \mathbf{254}$ |
| **D** | `1110` | $-$ | $-$ | $224 - 239$ | `224.0.0.0` – `239.255.255.255` | $-$ | Multicast Group ID |
| **E** | `1111` / `11110`| $-$ | $-$ | $240 - 247$ ($240-255$) | `240.0.0.0` – `255.255.255.255` | $-$ | Riset / Eksperimental |

---

### 1.2 Taksonomi Alamat IP Khusus (Special Purpose IP Addresses)

Berdasarkan standar Internet (RFC 1122 & RFC 1812), terdapat sekumpulan nilai alamat yang dicadangkan untuk fungsi sistemik khusus dan **dilarang keras dikonfigurasikan sebagai alamat antarmuka host reguler**:

1. **HostID Seluruhnya Bernilai Bit `0` (*All Zeros Host ID*):**
   - Berfungsi sebagai **Alamat Jaringan (*Network Address*)** yang merujuk pada identitas logis jaringan itu sendiri.
   - Contoh: `158.108.0.0` (Jaringan Kelas B), `192.150.251.0` (Jaringan Kelas C).
2. **HostID Seluruhnya Bernilai Bit `1` (*All Ones Host ID*):**
   - Berfungsi sebagai **Alamat Siaran Terarah (*Directed Broadcast Address*)**.
   - Paket yang dikirim ke alamat ini akan diteruskan oleh router menuju subnet tujuan, lalu disiarkan ke seluruh host anggota subnet tersebut.
   - Contoh: `158.108.255.255` (Siaran Kelas B), `192.150.251.255` (Siaran Kelas C).
3. **Alamat `0.0.0.0` (*This Host on This Network*):**
   - Digunakan sebagai alamat IP sumber sementara oleh komputer (*diskless workstation* atau klien DHCP) saat pertama kali melakukan proses *booting* sebelum mendapatkan alamat IP resmi.
4. **Alamat `255.255.255.255` (*Limited Local Broadcast*):**
   - Digunakan untuk mengirimkan pesan siaran ke seluruh perangkat yang berada pada **jaringan lokal fisik yang sama**.
   - Paket ini **tidak akan pernah diteruskan (*forwarded*) oleh router** keluar dari segmen lokal (terisolasi dalam satu *broadcast domain*).
5. **Blok `127.0.0.0/8` (Khususnya `127.0.0.1` - *Loopback Address*):**
   - Menunjuk pada simpul lokal itu sendiri (*this node / localhost*).
   - Paket yang dikirimkan ke alamat ini langsung diputar balik di dalam tumpukan perangkat lunak (*software stack*) kernel sistem operasi tanpa pernah menyentuh perangkat keras kartu jaringan (NIC). Digunakan murni untuk diagnostik internal.

---

### 1.3 Analisis Latihan Mandiri Kelas: Topologi Multi-Homed Router Classful

Pada slide ke-7 perkuliahan, disajikan studi kasus topologi interkoneksi router untuk menguji pemahaman aturan dasar Classful:

![[kdjk-p10-in-class-exercise-classful-topology-01.png]]

> [!NOTE] Analisis Teknis Gambar 1: Studi Kasus Pengalamatan Classful Topologi Multi-Homed Router
> - **Komponen Topologi:** Terdapat $5$ host personal ($H_1, H_2, H_3, H_4, H_5$) dan $2$ router ($R_1, R_2$) yang terhubung ke jaringan luar (*Internet*).
> - **Analisis Segmen Alamat:**
>   - Seluruh antarmuka menggunakan awalan `150.100.x.x`.
>   - Oktet pertama adalah $150$. Karena berada pada rentang $128 \le 150 \le 191$, jaringan ini secara mutlak merupakan **Kelas B**.
> - **Jawaban Soal Review Slide 7:**
>   1. **Kelas Jaringan:** **Kelas B**.
>   2. **Penetapan Alamat Parameter Baku:**
>      - **Netmask Default:** `255.255.0.0` (atau prefiks `/16`).
>      - **Network Address:** `150.100.0.0` (diperoleh dengan mengosongkan 16 bit HostID).
>      - **Broadcast Address:** `150.100.255.255` (diperoleh dengan menyetel 16 bit HostID bernilai 1).
> - **Isu Kritis pada Gambar:** Perhatikan bahwa host $H_1$ dan $H_2$ berada pada segmen fisik atas (`150.100.12.128`), host $H_3$ dan $H_4$ pada segmen tengah (`150.100.12.0`), dan host $H_5$ pada segmen bawah (`150.100.15.0`). Dalam aturan Classful murni tanpa subnetting, pemisahan segmen ini tidak mungkin dilakukan secara sah karena semuanya berbagi satu NetID Kelas B yang sama! Kasus inilah yang memicu lahirnya kebutuhan **Subnetting**.

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#2. Krisis Arsitektur Classful dan Lima Masalah Fundamental Jaringan Besar|Selanjutnya: 2. Krisis Classful & Masalah Jaringan Besar]]

---

## 2. Krisis Arsitektur Classful dan Lima Masalah Fundamental Jaringan Besar

### 2.1 Krisis Jaringan Datar (The Problem of Large "Flat Networks")

Jika sebuah institusi besar diberikan satu blok alamat Kelas B (misalnya `158.108.0.0/16`), institusi tersebut secara teoretis berhak memasang hingga $65.534$ komputer host.

![[kdjk-p10-flat-network-vs-subdivided-router-02.png]]

> [!NOTE] Analisis Teknis Gambar 2: Komparasi Jaringan Datar (Flat Network) vs Jaringan Terpartisi Router
> - **Topologi Atas (Class B "Flat Network" > 60.000 Host):**
>   - Seluruh puluhan ribu komputer berada pada satu kabel/segmen siaran fisik bersama (*single collision & broadcast domain*).
>   - **Krisis Kinerja (*Performance Collapse*):** Jika satu host mengirimkan paket siaran (*broadcast* seperti pesan ARP Request), paket tersebut harus diproses oleh interupsi CPU di $60.000$ komputer lainnya. Hal ini memicu fenomena badai siaran (*broadcast storm*) yang melumpuhkan *bandwidth* jaringan.
>   - **Krisis Manajemen (*Management Nightmare*):** Kerusakan kabel atau loop fisik pada satu titik akan merobohkan konektivitas seluruh institusi.
> - **Topologi Bawah (Sub-Divided Network dengan Router):**
>   - Jaringan besar dipecah menjadi kelompok-kelompok kecil (departemen, lantai gedung, laboratorium) yang dipisahkan oleh router.
>   - Router memblokir lalu lintas siaran (*broadcast containment*), sehingga trafik lokal tetap terisolasi di dalam kelompoknya masing-masing.

---

### 2.2 Dekonstruksi Lima Masalah Pokok Classful IP dan Matriks Solusinya

Pada awal dekade 1990-an, pertumbuhan pesat Internet memicu krisis arsitektural berskala global. Dosen merangkumnya ke dalam **$5$ masalah pokok**:

```mermaid
flowchart TD
    subgraph Krisis["Krisis Desain Classful IP"]
        P1["<b>Problem 1 & 2:</b><br/>Alamat Kelas A/B Habis &<br/>Hierarki 2-Tingkat Terlalu Kaku"]
        P3["<b>Problem 3:</b><br/>Alokasi Tidak Fleksibel<br/>(Kebutuhan 2000 IP: B Overkill, C Kurang)"]
        P4["<b>Problem 4:</b><br/>Tabel Perutean Backbone Membengkak<br/>(Routing Table Explosion 1993)"]
        P5["<b>Problem 5:</b><br/>Batas Mutlak Ruang Alamat 32-Bit"]
    end

    subgraph Solusi["Solusi Arsitektural IETF"]
        S1["<b>Fix #1: Subnetting (RFC 950)</b><br/>Pecah jaringan besar internal via hierarki 3-tingkat"]
        S2["<b>Fix #2: CIDR (RFC 1518/1519)</b><br/>Hapus kelas, agregasi rute sembarang /prefix"]
        S3["<b>Fix #3: IPv6 (RFC 2460)</b><br/>Ekspansi ruang alamat ke 128-bit"]
    end

    P1 --> S1
    P3 --> S2
    P4 --> S2
    P5 --> S3
```

#### Tabel Matriks Komparasi: Masalah vs Solusi Standar Internet:

| No. | Masalah Desain Classful | Konsekuensi Nyata di Lapangan | Standar Solusi IETF | Mekanisme Penyelesaian |
| :---: | :--- | :--- | :---: | :--- |
| **1** | **Kelangkaan Alamat Jaringan Besar** | Blok Kelas A ($126$ buah) dan Kelas B ($16.384$ buah) ludes teralokasi pada awal 1990-an. Organisasi baru tidak bisa mendapat IP. | **Subnetting & CIDR** | Menghapus keharusan memberikan blok kelas penuh kepada satu entitas. |
| **2** | **Hierarki 2-Tingkat Terlalu Kaku** | Model `NetID - HostID` memaksa seluruh host institusi berada dalam satu segmen atau meminta banyak blok Kelas C yang sulit dikelola. | **Fix #1: Subnetting (RFC 950)** | Menambahkan tingkatan ketiga: **Subnet ID** di dalam ranah internal organisasi. |
| **3** | **Alokasi Alamat Sangat Tidak Fleksibel** | Perusahaan yang butuh $2.000$ alamat: Diberi Kelas B terlalu boros (*overkill*, buang $63.000$ IP), diberi Kelas C kurang (butuh $10$ blok Kelas C terpisah). | **Fix #2: CIDR (RFC 1518/1519)** | Alokasi blok kontinu sembarang prefix (misal `/21` yang pas untuk $2.048$ alamat). |
| **4** | **Ledakan Tabel Perutean (*Routing Explosion*)** | Jika $2.000.000$ jaringan Kelas C dialokasikan, router backbone global wajib menyimpan $2$ juta baris tabel rute, melampaui RAM router tahun 1993. | **Fix #2: CIDR (Supernetting)** | Agregasi banyak rute menjadi satu baris prefiks ringkas (*Route Summarization*). |
| **5** | **Batas Mutlak Ruang Alamat 32-Bit** | Total kapasitas teoretis $2^{32} \approx 4,3$ miliar alamat tidak mencukupi untuk populasi bumi dan perangkat IoT. | **Fix #3: IPv6** | Merestrukturisasi format paket ke alamat $128$ bit ($2^{128} \approx 3,4 \times 10^{38}$ alamat). |

> [!navigasi] Navigasi Subbab
> ◀️ [[#1. Tinjauan Ulang Pengalamatan Classful dan Alamat Khusus (Special IP Addresses)|Sebelumnya: 1. Tinjauan Classful & Alamat Khusus]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#3. Konsep Fundamental dan Arsitektur Subnet Addressing (Hierarki 3-Tingkat)|Selanjutnya: 3. Konsep & Arsitektur Subnet Addressing]]

---

## 3. Konsep Fundamental dan Arsitektur Subnet Addressing (Hierarki 3-Tingkat)

### 3.1 Transformasi Hierarki Pengalamatan: Dari 2-Tingkat ke 3-Tingkat

Untuk memecahkan masalah kekakuan organisasi multi-jaringan, **RFC 950** memperkenalkan metodologi pemecahan bagian *Host Number* menjadi dua sub-elemen baru:

![[kdjk-p10-subnet-addressing-3-level-hierarchy-03.png]]

> [!NOTE] Analisis Teknis Gambar 3: Evolusi Struktur Alamat Asli ke Alamat Tersubnet
> - **Format Asli (Original Class B Address):**  
>   Terdiri dari $16$ bit `NetID` dan $16$ bit `HostID` tunggal.
> - **Format Tersubnet (Subnetted Address):**  
>   Bit-bit terdepan dari `HostID` diambil alih untuk membentuk field baru bernama **Subnet ID**.
> - **Hasil Transformasi:** Terbentuk hierarki pengalamatan **3-Lapis (3-Tier Hierarchy)**:
>   $$\mathbf{\text{Alamat IPv4}} = [\text{Network Prefix}] + [\text{Subnet Number}] + [\text{Host Number (Kecil)}]$$

---

### 3.2 Konsep Extended Network Prefix dan Peminjaman Bit

Proses pengalihan bit ini secara teknis dinamakan **Peminjaman Bit Host (*Host Bit Borrowing*)**:
- "Garis pemisah" antara domain jaringan dan domain host digeser ke arah kanan dengan memodifikasi **Subnet Mask**.
- Gabungan antara `Network Prefix` asli dengan `Subnet Number` disebut sebagai **Extended Network Prefix**.

![[kdjk-p10-extended-network-prefix-structure-04.png]]

> [!NOTE] Analisis Teknis Gambar 4: Struktur Extended Network Prefix
> - **Komposisi:** $\text{Extended Network Prefix} = \text{Network Prefix} + \text{Subnet Number}$.
> - Bit-bit pada *Extended Network Prefix* ini berfungsi sebagai pemandu rute di dalam jaringan internal organisasi, sementara sisa bit *Host Number* yang lebih kecil berfungsi mengidentifikasi perangkat individual di dalam subnet bersangkutan.

---

### 3.3 Prinsip Transparansi Subnet Eksternal (External Transparency)

Salah satu keunggulan desain paling cemerlang dari teknik subnetting adalah sifatnya yang **sepenuhnya transparan terhadap dunia luar (*Invisible to External Routers*)**:

```mermaid
flowchart LR
    subgraph External["Internet Global (Dunia Luar)"]
        ExtR["Router Backbone Internet<br/>Hanya menyimpan 1 entri rute:<br/><b>128.143.0.0/16</b>"]
    end

    subgraph Border["Gerbang Institusi"]
        GW["Border Router Kampus (Gateway)"]
    end

    subgraph Internal["Jaringan Internal Kampus (Subnetted)"]
        S1["Subnet Lab Riset<br/>128.143.7.0/24"]
        S2["Subnet Perpustakaan<br/>128.143.8.0/24"]
        S3["Subnet Gedung Rektorat<br/>128.143.16.0/24"]
    end

    ExtR -->|Trafik Masuk Cukup Tahu NetID Utama| GW
    GW --> S1
    GW --> S2
    GW --> S3
```

1. **Isolasi Kompleksitas:**  
   Router-router tulang punggung Internet di luar kampus tidak perlu tahu (dan tidak boleh tahu) bahwa institusi membagi jaringannya menjadi puluhan subnet. Router global cukup mengarahkan paket ke alamat gerbang perbatasan (*Border Gateway*) kampus berdasarkan `NetID` utama.
2. **Efisiensi Memori Router Global:**  
   Jika sebuah kampus memiliki $100$ subnet internal, router Internet tetap hanya menyimpan **satu baris entri rute**, bukan $100$ entri. Hal ini berhasil mencegah ledakan tabel rute global secara signifikan pada era 1980-an hingga awal 1990-an.

---

### 3.4 Rencana Pengalamatan Tipikal Organisasi Kampus (Campus Addressing Plan)

Slide ke-20 memperlihatkan implementasi riil rencana pengalamatan kampus (berbasis topologi University of Virginia oleh Jörg Liebeherr):

![[kdjk-p10-typical-campus-addressing-plan-05.png]]

> [!NOTE] Analisis Teknis Gambar 5: Arsitektur Pengalamatan Subnet Kampus Skala Besar
> - **Alokasi Global:** Kampus memiliki satu blok alamat Kelas B resmi: `128.143.0.0/16`.
> - **Strategi Partisi Internal:** Administrator kampus meminjam $8$ bit dari HostID, memperpanjang prefiks dari $/16$ menjadi $/24$ (menggunakan subnet mask `255.255.255.0`).
> - **Segmentasi Antar-Gedung / Unit Layer-2:**
>   - Gedung A (Lab Sains): dialokasikan subnet `128.143.7.0/24`
>   - Gedung B (Pusat Komputer): dialokasikan subnet `128.143.8.0/24`
>   - Gedung C (Fakultas Teknik): dialokasikan subnet `128.143.16.0/24`
>   - Gedung D (Administrasi): dialokasikan subnet `128.143.17.0/24`
>   - Subnet departemen lain: `128.143.22.0/24`, `128.143.71.0/24`, hingga `128.143.136.0/24`.
> - Setiap segmen link fisik Layer-2 (Ethernet bus, ring FDDI) memiliki subnet address uniknya sendiri. Router kampus mengarahkan paket antarsubnet secara internal.

---

### 3.5 Motivasi dan Keuntungan Arsitektural Subnetting

Mengapa institusi wajib melakukan subnetting? Terdapat empat alasan operasional utama:
1. **Efisiensi Alokasi Alamat IP:** Mencegah pemborosan satu blok penuh Kelas B atau C untuk satu segmen fisik lokal.
2. **Pendelegasian Kekuasaan Administrasi (*Administrative Delegation*):** Administrator pusat dapat mendelegasikan pengelolaan subnet tertentu (misalnya `128.143.7.0/24`) secara independen kepada teknisi fakultas/departemen terkait.
3. **Mengatasi Perbedaan Perangkat Keras dan Batasan Fisik:** Menjembatani heterogenitas teknologi Layer-2 yang memiliki karakteristik MTU dan topologi berbeda (misal: menjembatani LAN Ethernet berkecepatan tinggi dengan tautan serial *point-to-point* jarak jauh).
4. **Reduksi Kongesti dan Kontrol Keamanan:** Memecah broadcast domain raksasa menjadi domain kecil-kecil, membatasi lalu lintas lokal yang tidak perlu, dan mempermudah penerapan filter firewall antardepartemen.

> [!navigasi] Navigasi Subbab
> ◀️ [[#2. Krisis Arsitektur Classful dan Lima Masalah Fundamental Jaringan Besar|Sebelumnya: 2. Krisis Classful & Masalah Jaringan Besar]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#4. Mekanisme Matematis Subnet Mask dan Operasi Bitwise Logika|Selanjutnya: 4. Mekanisme Subnet Mask & Bitwise AND]]

---

## 4. Mekanisme Matematis Subnet Mask dan Operasi Bitwise Logika

### 4.1 Hakikat dan Struktur Subnet Mask 32-Bit

**Subnet Mask** adalah serangkaian bilangan biner sepanjang **$32$ bit** yang bertindak sebagai filter matematis untuk:
1. Membedakan secara presisi bagian bit mana yang merepresentasikan **Network + Subnet ID** dan bagian mana yang merepresentasikan **Host ID**.
2. Menentukan apakah komputer tujuan berada pada **jaringan lokal yang sama (*on-link*)** atau berada pada **jaringan luar (*remote network*)** yang membutuhkan bantuan *Default Gateway*.

#### Aturan Standar Konstruksi Subnet Mask:
- Seluruh posisi bit yang berkorespondensi dengan **NetID dan SubnetID diset bernilai biner `1`**.
- Seluruh posisi bit yang berkorespondensi dengan **HostID diset bernilai biner `0`**.
- Nilai bit `1` pada subnet mask **wajib bersifat kontigu (berurutan tanpa jeda)** dari bit paling kiri ke kanan.

![[kdjk-p10-subnet-mask-extended-prefix-class-b-06.png]]

> [!NOTE] Analisis Teknis Gambar 6: Pemetaan Bit Subnet Mask pada Alamat Kelas B Tersubnet
> - **Blok Kelas B Standar:** Network Prefix $16$ bit (Mask: `11111111.11111111.00000000.00000000` = `255.255.0.0`).
> - **Dengan Subnetting (Extended Prefix $24$ bit):** Bit host dipinjam sebanyak $8$ bit.  
>   Mask berubah menjadi: `11111111.11111111.11111111.00000000` $\to$ **`255.255.255.0`** (atau $/24$).

---

### 4.2 Empat Format Representasi Subnet Mask (Biner, Desimal, Heksa, Prefix)

Slide ke-32 merangkum standar notasi subnet mask yang umum digunakan oleh insinyur jaringan:

![[kdjk-p10-subnet-mask-conversion-table-bin-dec-hex-07.png]]

> [!NOTE] Analisis Teknis Gambar 7: Tabel Konversi Format Notasi Subnet Mask
> Format penulisan subnet mask disajikan dalam $4$ bentuk representasi yang ekuivalen:

| Format Notasi Biner ($32$ Bit) | Notasi Desimal Bertitik (*Dotted-Decimal*) | Notasi Heksadesimal | Panjang Prefiks (*Prefix Length*) |
| :--- | :---: | :---: | :---: |
| `11111111.00000000.00000000.00000000` | `255.0.0.0` | `FF.00.00.00` | `/8` (Default Kelas A) |
| `11111111.11111111.00000000.00000000` | `255.255.0.0` | `FF.FF.00.00` | `/16` (Default Kelas B) |
| `11111111.11111111.11111111.00000000` | `255.255.255.0` | `FF.FF.FF.00` | `/24` (Default Kelas C) |
| `11111111.11111111.11111111.10000000` | `255.255.255.128` | `FF.FF.FF.80` | `/25` |
| `11111111.11111111.11111111.11000000` | `255.255.255.192` | `FF.FF.FF.C0` | `/26` |
| `11111111.11111111.11111111.11100000` | `255.255.255.224` | `FF.FF.FF.E0` | `/27` |
| `11111111.11111111.11111111.11110000` | `255.255.255.240` | `FF.FF.FF.F0` | `/28` |
| `11111111.11111111.11111111.11111000` | `255.255.255.248` | `FF.FF.FF.F8` | `/29` |
| `11111111.11111111.11111111.11111100` | `255.255.255.252` | `FF.FF.FF.FC` | `/30` (Point-to-Point) |

---

### 4.3 Operasi Logika Bitwise AND untuk Ekstraksi Network Address

Bagaimana komputer dan router mengetahui nomor subnet dari suatu alamat IP? Perangkat keras mengeksekusi operasi logika **Bitwise AND** antara Alamat IP tujuan dengan Subnet Mask lokal:

$$\mathbf{\text{Network Address}} = \mathbf{\text{IP Address}} \ \ \& \ \ \mathbf{\text{Subnet Mask}}$$

Tabel Kebenaran Operasi Gerbang Logika AND:
$$1 \ \& \ 1 = 1, \quad 1 \ \& \ 0 = 0, \quad 0 \ \& \ 1 = 0, \quad 0 \ \& \ 0 = 0$$

Konsekuensi matematis dari operasi ini:
- Setiap bit IP yang di-AND-kan dengan bit mask bernilai `1` akan **mempertahankan nilai aslinya**.
- Setiap bit IP yang di-AND-kan dengan bit mask bernilai `0` akan **dipaksa menjadi `0`** (menghapus identitas host dan menyisakan identitas jaringan murni).

Sedangkan untuk mencari **Alamat Siaran (*Broadcast Address*)**, router mengeksekusi operasi logika **Bitwise OR** dengan negasi bit (*1's complement*) dari Subnet Mask:
$$\mathbf{\text{Broadcast Address}} = \mathbf{\text{Network Address}} \ \ | \ \ (\sim\mathbf{\text{Subnet Mask}})$$

---

### 4.4 Arsitektur Subnetting Fisik Tingkat Perusahaan (Enterprise Topology)

Slide ke-33 menyajikan arsitektur fisik penerapan subnetting pada jaringan korporat:

![[kdjk-p10-physical-subnetting-enterprise-topology-08.png]]

> [!NOTE] Analisis Teknis Gambar 8: Segmentasi Fisik Departemen Terhubung Router Backbone
> - **Struktur Kluster:** Terdapat $4$ kelompok jaringan departemen yang terisolasi secara fisik:
>   - **Network Departemen A** (Workstation kluster kiri atas)
>   - **Network Departemen B** (Workstation kluster kanan atas)
>   - **Network Departemen C** (Workstation kluster kiri bawah, bus Ethernet)
>   - **Network Departemen D** (Workstation kluster kanan bawah, bus Ethernet)
> - **Pemisahan Jalur:** Masing-masing departemen memiliki media transmisi dan switch/hub lokalnya sendiri.
> - **Penyambungan ke Backbone:** Keempat departemen bermuara pada kartu-kartu antarmuka (*interfaces*) yang berbeda pada satu unit **Router Sentral Perusahaan**.
> - Router sentral ini menghubungkan jaringan backbone internal ke gerbang Internet luar, membatasi domain tabrakan (*collision domain*) dan domain siaran (*broadcast domain*) di masing-masing departemen secara sempurna.

> [!navigasi] Navigasi Subbab
> ◀️ [[#3. Konsep Fundamental dan Arsitektur Subnet Addressing (Hierarki 3-Tingkat)|Sebelumnya: 3. Konsep & Arsitektur Subnet]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#5. Analisis Tracing dan Komparasi Studi Kasus Subnetting (16-bit, 24-bit, dan 27-bit)|Selanjutnya: 5. Tracing & Komparasi Subnetting]]

---

## 5. Analisis Tracing dan Komparasi Studi Kasus Subnetting (16-bit, 24-bit, dan 27-bit)

### 5.1 Kasus 1: Masking 16-Bit pada Alamat Kelas A (44.132.1.20)

Diberikan alamat IP `44.132.1.20` (Alamat Kelas A, NetID bawaan adalah $8$ bit yaitu `44`). Organisasi menerapkan **Subnet Mask 16-bit** (`255.255.0.0` atau $/16$):

$$\begin{aligned}
\text{IP Address}   &= 44.132.1.20      &= \mathbf{00101100.10000100}.00000001.00010100_2 \\
\text{Subnet Mask}  &= 255.255.0.0     &= \mathbf{11111111.11111111}.00000000.00000000_2 \\
\hline
\text{Network Addr} &= \mathbf{44.132.0.0}   &= \mathbf{00101100.10000100}.00000000.00000000_2 \\
\text{Broadcast}    &= \mathbf{44.132.255.255} &= \mathbf{00101100.10000100}.11111111.11111111_2
\end{aligned}$$

- **Bit Subnet yang Dipinjam:** $16 - 8 = 8$ bit pada oktet ke-2.
- **Kapasitas Subnet:** $2^8 = 256$ sub-jaringan baru (dari `44.0.0.0` hingga `44.255.0.0`).
- **Kapasitas Host:** Tersisa $16$ bit host $\to 2^{16} - 2 = \mathbf{65.534}$ host valid per subnet.
- **Rentang Host Valid:** `44.132.0.1` hingga `44.132.255.254`.

---

### 5.2 Kasus 2: Masking 24-Bit pada Alamat Kelas A (44.132.1.20)

Alamat IP yang sama (`44.132.1.20`) kini diterapkan **Subnet Mask 24-bit** (`255.255.255.0` atau $/24$):

$$\begin{aligned}
\text{IP Address}   &= 44.132.1.20        &= \mathbf{00101100.10000100.00000001}.00010100_2 \\
\text{Subnet Mask}  &= 255.255.255.0      &= \mathbf{11111111.11111111.11111111}.00000000_2 \\
\hline
\text{Network Addr} &= \mathbf{44.132.1.0}     &= \mathbf{00101100.10000100.00000001}.00000000_2 \\
\text{Broadcast}    &= \mathbf{44.132.1.255}   &= \mathbf{00101100.10000100.00000001}.11111111_2
\end{aligned}$$

- **Bit Subnet yang Dipinjam:** $24 - 8 = 16$ bit (oktet ke-2 dan ke-3).
- **Kapasitas Subnet:** $2^{16} = 65.536$ sub-jaringan.
- **Kapasitas Host:** Tersisa $8$ bit host $\to 2^8 - 2 = \mathbf{254}$ host valid per subnet.
- **Rentang Host Valid:** `44.132.1.1` hingga `44.132.1.254`.

---

### 5.3 Kasus 3: Tracing Lengkap Masking 27-Bit pada Alamat Kelas B (167.205.9.41)

Slide ke-36 hingga 39 menyajikan contoh paling penting untuk ujian: pengalamatan **Kelas B (`167.205.9.41`) yang disubnetting menggunakan Mask 27-bit (`255.255.255.224`)**:

![[kdjk-p10-masking-27bit-class-b-bitwise-and-09.png]]

> [!NOTE] Analisis Teknis Gambar 9: Operasi Bitwise Masking 27-Bit Kelas B
> - **Alamat IP:** `167.205.9.41` (Kelas B default NetID $= 16$ bit: `167.205`).
> - **Subnet Mask 27-bit:** $24$ bit bernilai `1` pada 3 oktet pertama + $3$ bit bernilai `1` pada oktet ke-4.
>   $$\text{Oktet 4 Mask} = \mathbf{111}00000_2 = 128 + 64 + 32 = \mathbf{224}_{10}$$
> - **Dekomposisi Biner Oktet ke-4:**
>   - $\text{IP Oktet 4} = 41_{10} = \mathbf{001}01001_2$
>   - $\text{Mask Oktet 4} = 224_{10} = \mathbf{111}00000_2$
>   - $\text{Hasil AND} = \mathbf{001}00000_2 = \mathbf{32}_{10} \implies \mathbf{\text{Network Address: } 167.205.9.32}$
> - **Perhitungan Broadcast Address:**
>   - Set seluruh $5$ bit host terakhir bernilai `1`: $\mathbf{001}\mathbf{11111}_2 = 32 + 31 = \mathbf{63}_{10}$.
>   - $\implies \mathbf{\text{Broadcast Address: } 167.205.9.63}$.

#### Penjelasan Komputasional Parametrik (Slide 37):
1. **Pembagian Bit:**  
   $27$ bit pertama adalah bit network ($16$ bit NetID $+ 11$ bit SubnetID), sedangkan $5$ bit terakhir adalah bit host.
2. **Kombinasi Host per Subnet:**  
   Dengan $5$ bit host, terdapat $2^5 = 32$ total kombinasi angka biner.
   - Pola host `00000` $\to$ Alamat Jaringan (*Network Address*).
   - Pola host `11111` $\to$ Alamat Siaran (*Broadcast Address*).
   - Jumlah host valid yang dapat digunakan:
     $$\text{Host Valid} = 2^5 - 2 = 32 - 2 = \mathbf{30 \text{ host}}$$
3. **Ukuran Interval Blok (*Magic Number / Block Size*):**
   $$\text{Interval} = 256 - \text{Nilai Oktet Mask} = 256 - 224 = \mathbf{32}$$
   Artinya, setiap subnet melompat dengan kelipatan $32$.

---

### 5.4 Tabel Partisi Lengkap 8 Subnet Hasil Masking 27-Bit

Slide ke-38 dan 39 mendemonstrasikan bagaimana satu segmen oktet terakhir ($1 \times 256$) dipecah menjadi **$8$ subnet mandiri berukuran masing-masing $32$ alamat**:

![[kdjk-p10-subnetting-27bit-8-subnets-allocation-10.png]]

> [!NOTE] Analisis Teknis Gambar 10: Pemetaan Partisi 8 Subnet pada Masking 27-Bit
> Tabel di atas membedah alokasi lengkap kedelapan subnet:

| No. | 3 Bit Subnet | Rentang Nilai Oktet 4 | Network Address | Rentang Host Valid (*Usable Range*) | Broadcast Address |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **0** | `000` | $0 - 31$ | `167.205.9.0` | `167.205.9.1` – `167.205.9.30` | `167.205.9.31` |
| **1** | `001` | $32 - 63$ | **`167.205.9.32`** | **`167.205.9.33` – `167.205.9.62`** | **`167.205.9.63`** |
| **2** | `010` | $64 - 95$ | `167.205.9.64` | `167.205.9.65` – `167.205.9.94` | `167.205.9.95` |
| **3** | `011` | $96 - 127$ | `167.205.9.96` | `167.205.9.97` – `167.205.9.126` | `167.205.9.127` |
| **4** | `100` | $128 - 159$ | `167.205.9.128` | `167.205.9.129` – `167.205.9.158` | `167.205.9.159` |
| **5** | `101` | $160 - 191$ | `167.205.9.160` | `167.205.9.161` – `167.205.9.190` | `167.205.9.191` |
| **6** | `110` | $192 - 223$ | `167.205.9.192` | `167.205.9.193` – `167.205.9.222` | `167.205.9.223` |
| **7** | `111` | $224 - 255$ | `167.205.9.224` | `167.205.9.225` – `167.205.9.254` | `167.205.9.255` |

*Kesimpulan:* Alamat IP `167.205.9.41` jatuh tepat di dalam **Subnet 1** (`167.205.9.32/27`), dengan alamat siaran `167.205.9.63`.

> [!navigasi] Navigasi Subbab
> ◀️ [[#4. Mekanisme Matematis Subnet Mask dan Operasi Bitwise Logika|Sebelumnya: 4. Mekanisme Subnet Mask & Bitwise AND]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#6. Classless Inter-Domain Routing (CIDR) dan Supernetting|Selanjutnya: 6. CIDR & Supernetting]]

---

## 6. Classless Inter-Domain Routing (CIDR) dan Supernetting

### 6.1 Latar Belakang Sejarah: Krisis Kapasitas Router Backbone 1993

Meskipun subnetting memecahkan masalah partisi internal kampus, subnetting **tidak mampu memecahkan masalah ledakan tabel rute Internet global**:
- Pada skema classful, router backbone Internet wajib menyimpan $1$ entri perutean untuk setiap alamat jaringan yang dialokasikan.
- Jika jaringan Kelas A ($128$ entri) dan Kelas B ($16.384$ entri) masih dapat ditampung oleh memori router tahun 1990-an, ruang alamat **Kelas C memiliki $2^{21} = \mathbf{2.097.152}$ kemungkinan jaringan**.
- Pada tahun 1993, tabel perutean backbone mulai melampaui kemampuan memori fisik router (*routing table explosion*), mengancam kelangsungan operasional Internet sedunia.
- **Konsekuensi Kebijakan:** Sistem alokasi berbasis kelas (*Class-based addressing*) **wajib ditinggalkan**.

---

### 6.2 Konsep Dasar CIDR: Menghapus Konsep Kelas (Classless)

Diprakarsai melalui **RFC 1518** dan **RFC 1519** pada September 1993:
1. **Menghapus Konsep Kelas:** Tidak ada lagi batasan baku Kelas A (/8), Kelas B (/16), atau Kelas C (/24).
2. **Panjang Prefiks Sembarang (*Arbitrary Prefix Length*):** Batas *Network ID* (disebut **Prefix**) dapat ditentukan pada panjang bit mana saja ($/1$ hingga $/32$).
3. **Router Mengumumkan Pasangan (Alamat, Prefix Length):** Subnet mask tidak lagi diasumsikan secara implisit, melainkan disiarkan secara eksplisit oleh protokol perutean.
4. **Supernetting (Agregasi Rute):** Menggabungkan beberapa blok alamat kecil yang kontigu menjadi satu blok besar dengan prefiks lebih pendek, sehingga mereduksi ratusan baris tabel rute menjadi satu baris tunggal.

---

### 6.3 Notasi CIDR dan Hubungan Ukuran Prefix vs Ukuran Jaringan

Format Notasi CIDR (*Slash Notation*):
$$\mathbf{a.b.c.d / n}$$
Di mana $n$ adalah panjang prefiks jaringan dalam bit ($0 \le n \le 32$), dan sisa $(32 - n)$ bit dialokasikan untuk penomoran host.

*Contoh:* `192.0.2.0/18`  
- $18$ bit pertama adalah bagian network (*prefix*).
- $32 - 18 = 14$ bit tersedia untuk pengalamatan host $\to 2^{14} = \mathbf{16.384}$ total alamat IP.

Slide ke-43 menampilkan tabel hubungan antara panjang bit prefiks CIDR dengan jumlah alamat host yang diakomodasi:

![[kdjk-p10-cidr-prefix-vs-host-addresses-table-11.png]]

> [!NOTE] Analisis Teknis Gambar 11: Skala Ukuran Blok CIDR vs Kapasitas Alamat Host
> Tabel memperlihatkan hubungan eksponensial inversi ($2^{32-n}$):

| CIDR Prefix | Total Alamat Host ($2^{32-n}$) | Ekuivalensi Blok Tradisional |
| :---: | :---: | :--- |
| **/27** | $32$ host | $1/8$ blok Kelas C |
| **/26** | $64$ host | $1/4$ blok Kelas C |
| **/25** | $128$ host | $1/2$ blok Kelas C |
| **/24** | $256$ host | $1$ blok Kelas C penuh |
| **/23** | $512$ host | $2$ blok Kelas C kontigu |
| **/22** | $1.024$ host | $4$ blok Kelas C kontigu |
| **/21** | $2.048$ host | $8$ blok Kelas C kontigu |
| **/20** | $4.096$ host | $16$ blok Kelas C kontigu |
| **/19** | $8.192$ host | $32$ blok Kelas C kontigu |
| **/18** | $16.384$ host | $64$ blok Kelas C ($1/4$ Kelas B) |
| **/17** | $32.768$ host | $128$ blok Kelas C ($1/2$ Kelas B) |
| **/16** | $65.536$ host | $1$ blok Kelas B penuh |
| **/15** | $131.072$ host | $2$ blok Kelas B kontigu |
| **/14** | $262.144$ host | $4$ blok Kelas B kontigu |
| **/13** | $524.288$ host | $8$ blok Kelas B kontigu |

---

### 6.4 Studi Kasus Alokasi Blok CIDR oleh Penyedia Layanan Internet (ISP)

Slide ke-44 memberikan studi kasus nyata alokasi alamat oleh ISP tulang punggung (*Backbone ISP*):

![[kdjk-p10-cidr-isp-allocation-comparison-12.png]]

> [!NOTE] Analisis Teknis Gambar 12: Komparasi Efisiensi Alokasi Alamat Classful vs CIDR
> - **Kapasitas ISP:** ISP menerima alokasi blok besar dari IANA/RIR: `206.0.64.0/18` ($16.384$ alamat IP).
> - **Kebutuhan Pelanggan:** Sebuah perusahaan klien meminta alokasi alamat untuk **$800$ komputer host**.
> - **Skenario 1: Menggunakan Aturan Classful Kuno (Gagal Efisiensi):**
>   - Memberikan $1$ blok Kelas B $\to$ **Membuang $\approx 64.700$ alamat IP** secara sia-sia (*terrible waste*).
>   - Memberikan $4$ blok Kelas C terpisah ($4 \times 256 = 1.024$ IP) $\to$ **Memasukkan $4$ entri rute baru** ke dalam tabel perutean global Internet, mempercepat ledakan tabel rute.
> - **Skenario 2: Menggunakan CIDR (Solusi Sempurna):**
>   - ISP mengalokasikan **satu blok kontinu $/22$**: misal `206.0.68.0/22`.
>   - Blok $/22$ menyediakan tepat $2^{10} = 1.024$ alamat IP ($1.022$ host valid), sangat pas untuk menampung $800$ host.
>   - ISP mengumumkan ke Internet global hanya sebagai bagian dari blok besar `/18`-nya, sehingga **tidak menambah satu baris pun entri rute baru** pada router backbone global!

> [!navigasi] Navigasi Subbab
> ◀️ [[#5. Analisis Tracing dan Komparasi Studi Kasus Subnetting (16-bit, 24-bit, dan 27-bit)|Sebelumnya: 5. Tracing & Komparasi Subnetting]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#7. Prinsip Perancangan Variable Length Subnet Mask (VLSM)|Selanjutnya: 7. Prinsip Perancangan VLSM]]

---

## 7. Prinsip Perancangan Variable Length Subnet Mask (VLSM)

### 7.1 Filosofi Dasar VLSM: Mengakhiri Pemborosan Subnet Statis (FLSM)

Pada subnetting konvensional yang dinamakan **FLSM (Fixed Length Subnet Mask)**, seluruh subnet yang dibuat diwajibkan menggunakan panjang subnet mask yang sama persis.
- Contoh kelemahan FLSM: Jika satu subnet butuh $100$ host dan link serial antar-router hanya butuh $2$ host, keduanya terpaksa diberikan mask $/24$ ($254$ host). Akibatnya, pada link antar-router terjadi pemborosan $252$ alamat IP!

Solusinya adalah **VLSM (Variable Length Subnet Mask)**:
> **Definisi VLSM:**  
> Metodologi pengalokasian alamat IP di mana subnet-subnet yang berbeda di dalam jaringan organisasi yang sama dapat memiliki **panjang subnet mask yang berbeda-beda**, disesuaikan secara proporsional dengan jumlah host aktual yang dibutuhkan pada setiap segmen.

- Segmen dengan **sedikit host** (misal link point-to-point router) dialokasikan subnet mask dengan prefiks panjang / host kecil: `/30` ($4$ alamat total: $1$ Net, $2$ Host, $1$ Broadcast).
- Segmen dengan **banyak host** dialokasikan subnet mask dengan prefiks pendek / host besar: `/24` ($254$ host) atau `/25` ($126$ host).

---

### 7.2 Metodologi Desain VLSM: Alokasi Bertahap dari Terbesar ke Terkecil

Untuk mencegah tumpang-tindih alamat (*overlapping address blocks*), perancangan VLSM **wajib mematuhi algoritma bertahap**:

```mermaid
flowchart TD
    Step1["<b>Langkah 1: Inventarisasi Kebutuhan Host</b><br/>Hitung kebutuhan host riil untuk setiap subnet, termasuk +2 (Network & Broadcast)"]
    Step2["<b>Langkah 2: Urutkan Kebutuhan (Largest to Smallest)</b><br/>Urutkan segmen dari yang membutuhkan host terbanyak ke paling sedikit"]
    Step3["<b>Langkah 3: Tentukan Subnet Mask Tiap Segmen</b><br/>Cari nilai pangkat 2 terkecil: 2^h >= Kebutuhan + 2"]
    Step4["<b>Langkah 4: Alokasikan Blok Alamat Berurutan</b><br/>Mulai dari IP dasar, alokasikan blok tanpa jeda sesuai kelipatan block size"]
    Step5["<b>Langkah 5: Alokasikan Link Point-to-Point Terakhir</b><br/>Gunakan prefix /30 untuk tautan serial router-ke-router"]

    Step1 --> Step2 --> Step3 --> Step4 --> Step5
```

---

### 7.3 Syarat Mutlak Protokol Perutean untuk Mendukung VLSM

Agar skema subnetting VLSM dan CIDR dapat berjalan di jaringan nyata, router **wajib menjalankan protokol perutean tanpa kelas (*Classless Routing Protocols*)**:
1. Protokol perutean kuno berbasis kelas (**Classful:** RIPv1, IGRP) **TIDAK MENDUKUNG VLSM**, karena paket pembaruan rutenya tidak menyertakan subnet mask (mengasumsikan mask default kelas).
2. Protokol perutean modern (**Classless:** OSPF, EIGRP, RIPv2, IS-IS, dan BGP-4) **MENDUKUNG PENUH VLSM & CIDR**, karena secara eksplisit menyertakan panjang subnet mask di setiap paket *routing update*.

> [!navigasi] Navigasi Subbab
> ◀️ [[#6. Classless Inter-Domain Routing (CIDR) dan Supernetting|Sebelumnya: 6. CIDR & Supernetting]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: Bank Flashcard]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kdjk/p10

Apa perbedaan arsitektural antara hierarki pengalamatan Classful dengan Subnetted IP?::Classful menggunakan hierarki 2-tingkat (NetID dan HostID), sedangkan Subnetted IP memecah HostID menjadi hierarki 3-tingkat (Network Prefix, Subnet Number, dan Host Number).

Mengapa router di luar organisasi tidak perlu mengetahui konfigurasi subnet internal kampus?::Karena subnetting bersifat transparan secara eksternal; router luar cukup menyimpan satu entri rute Network ID utama ke border gateway kampus, sehingga menghemat memori tabel perutean global.

Sebutkan 3 masalah utama dari "Flat Network" Kelas B tanpa subnetting yang memiliki lebih dari 60.000 host!
?
1. Domain siaran (*broadcast domain*) terlalu besar sehingga memicu badai siaran (*broadcast storm*) yang membebani CPU host.
2. Penurunan performa jaringan akibat benturan paket (*collision*) pada segmen bersama.
3. Ketiadaan isolasi keamanan dan kesulitan manajemen kegagalan perangkat fisik.

Berapa jumlah subnet dan host valid yang dihasilkan dari peminjaman 3 bit host pada jaringan Kelas C (/27)?::$2^3 = 8$ subnet baru, dan masing-masing subnet menampung $2^5 - 2 = 30$ host valid.

Tuliskan rumus logika biner untuk menentukan Network Address dan Broadcast Address menggunakan Subnet Mask!
?
- $\text{Network Address} = \text{IP Address} \text{ BITWISE-AND } \text{Subnet Mask}$
- $\text{Broadcast Address} = \text{Network Address} \text{ BITWISE-OR } (\sim\text{Subnet Mask})$

Jelaskan mengapa teknik CIDR mampu mengatasi krisis ledakan tabel perutean (*routing table explosion*) pada tahun 1993!
?
1. CIDR menghapus batas kelas kaku dan memungkinkan agregasi rute (*supernetting*).
2. Ratusan blok alamat kontinu (misal kumpulan $/24$) dapat diringkas menjadi satu baris entri rute tunggal dengan prefiks lebih pendek di router tulang punggung Internet.

Dalam operasi subnetting, gabungan antara Network Prefix asli dengan bit Subnet Number yang dipinjam dari HostID dinamakan ==Extended Network Prefix==.

Subnet mask berukuran 27-bit memiliki nilai desimal bertitik ==255.255.255.224== dan nilai heksadesimal ==FF.FF.FF.E0==.

Alamat IP khusus yang seluruh bit HostID-nya diset bernilai 1 disebut ==Directed Broadcast Address==, sedangkan alamat IP yang bernilai 255.255.255.255 disebut ==Limited Local Broadcast==.

Sebutkan perbedaan mendasar antara Fixed Length Subnet Mask (FLSM) dan Variable Length Subnet Mask (VLSM)!
?
- FLSM mewajibkan seluruh subnet memiliki ukuran panjang mask yang seragam tanpa memedulikan kebutuhan host aktual.
- VLSM memungkinkan setiap subnet memiliki subnet mask yang bervariasi sesuai proporsi kebutuhan host pada segmen tersebut, mencegah pemborosan IP pada link serial.

Berapa nilai interval blok (*magic number*) pada subnet mask `255.255.255.192` (/26)?::$256 - 192 = 64$ alamat per blok subnet.

Alamat IP `167.205.9.41` dengan subnet mask `255.255.255.224` (/27) memiliki alamat network ==167.205.9.32== dan alamat broadcast ==167.205.9.63==.

Protokol perutean kuno seperti RIPv1 dan IGRP tidak mendukung VLSM karena ==tidak menyertakan informasi subnet mask di dalam paket pembaruan rute (routing update)==.

Sebuah tautan serial point-to-point yang menghubungkan dua router membutuhkan subnet mask berukuran ==/30 (255.255.255.252)== karena hanya memerlukan tepat ==2== host valid.

Alamat IP `0.0.0.0` dipesan khusus dengan makna =="this host on this network"== yang umumnya dipakai saat komputer melakukan proses booting diskless atau DHCP Discovery.

---

> [!navigasi] Navigasi Subbab
> ◀️ [[#7. Prinsip Perancangan Variable Length Subnet Mask (VLSM)|Sebelumnya: 7. Prinsip Perancangan VLSM]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: Latihan Soal Evaluasi]]

---

## 📝 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Karakteristik Subnetting Transparan)
Dalam arsitektur jaringan kampus yang menerapkan subnetting hierarki 3-tingkat berbasis RFC 950, bagaimanakah router tulang punggung (*backbone router*) Internet di luar kampus memproses paket yang ditujukan ke salah satu workstation di laboratorium kampus?
A. Router luar memeriksa tabel rute internal kampus dan langsung memilih antarmuka subnet laboratorium yang bersangkutan.  
B. Router luar hanya memeriksa porsi Network Prefix asli (/16) dan meneruskan paket ke border gateway kampus tanpa mengetahui pembagian subnet internal.  
C. Router luar membuang paket jika paket tersebut tidak memuat label VLAN IEEE 802.1Q di dalam header IP-nya.  
D. Router luar mengirimkan pesan ICMP Router Discovery untuk menanyakan nomor SubnetID yang aktif kepada host pengirim.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** B. Router luar hanya memeriksa porsi Network Prefix asli (/16) dan meneruskan paket ke border gateway kampus tanpa mengetahui pembagian subnet internal.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Salah satu prinsip fundamental dari RFC 950 adalah **External Transparency** (transparansi eksternal).
> - Struktur subnetting merupakan domain kebijakan administratif internal kampus. Router di luar kampus tidak perlu membebani memorinya dengan menghafal tabel subnet masing-masing fakultas.
> - Router Internet publik hanya melihat alamat jaringan induk (*Classful Network Address*, misal `128.143.0.0/16`) dan merutekannya menuju gerbang perbatasan (*border gateway*) kampus. Pemecahan paket ke subnet laboratorium baru dilakukan secara internal oleh router kampus.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A salah:** Router luar tidak memiliki akses informasi terhadap topologi internal kampus.
> - **Opsi C & D salah:** Tag VLAN beroperasi di Layer 2 (bukan urusan router internet publik), dan ICMP Router Discovery bukan mekanisme resolusi rute subnet.

---

### Soal 2 (Konseptual: Alamat IP Khusus)
Manakah di antara pernyataan berikut mengenai fungsi alamat IP khusus yang **paling tepat dan sesuai standar RFC**?
A. Alamat `255.255.255.255` akan diteruskan oleh router ke seluruh jaringan Internet global untuk mencari server DHCP.  
B. Alamat `127.0.0.1` memancarkan frame siaran fisik melalui kartu NIC untuk menguji kualitas kabel UTP yang terpasang.  
C. Alamat dengan seluruh bit HostID bernilai `0` mewakili entitas jaringan secara keseluruhan dan tidak dapat dilekatkan pada kartu jaringan komputer.  
D. Alamat `0.0.0.0` dialokasikan khusus sebagai alamat broadcast sekunder pada jaringan Kelas A.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** C. Alamat dengan seluruh bit HostID bernilai `0` mewakili entitas jaringan secara keseluruhan dan tidak dapat dilekatkan pada kartu jaringan komputer.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Berdasarkan aturan baku pengalamatan IP, alamat dengan HostID bernilai *all-zeros* merupakan **Network Address (Alamat Jaringan)** yang berfungsi sebagai penunjuk entitas subnet pada tabel perutean.
> - **Opsi A salah:** Alamat `255.255.255.255` adalah *Limited Local Broadcast* yang **dilarang diteruskan oleh router** keluar dari segmen lokal fisik.
> - **Opsi B salah:** Paket loopback `127.0.0.1` diproses murni di dalam kernel OS tanpa pernah menyentuh kartu fisik NIC atau kabel.
> - **Opsi D salah:** `0.0.0.0` berarti *this host on this network*, bukan broadcast.

---

### Soal 3 (Konseptual: Latar Belakang CIDR)
Faktor pendorong paling kritis yang mendasari konsorsium IETF meratifikasi Classless Inter-Domain Routing (CIDR) melalui RFC 1518 dan 1519 pada September 1993 adalah:
A. Keberhasilan peluncuran satelit komunikasi antariksa yang membutuhkan pengalamatan optik.  
B. Ancaman kepunahan memori router tulang punggung (*backbone*) Internet global akibat pertumbuhan eksponensial entri jaringan Kelas C (*Routing Table Explosion*).  
C. Keharusan enkripsi data pada seluruh paket data yang melintasi jaringan publik.  
D. Kegagalan total kabel jaringan Ethernet 10Base-T dalam mendukung protokol transfer file FTP.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** B. Ancaman kepunahan memori router tulang punggung (*backbone*) Internet global akibat pertumbuhan eksponensial entri jaringan Kelas C (*Routing Table Explosion*).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Pada awal dekade 1990-an, ruang alamat Kelas B telah habis. Organisasi dialihkan untuk meminta beberapa blok Kelas C.
> - Karena ada $2^{21} \approx 2$ juta kemungkinan jaringan Kelas C, router backbone Internet dibanjiri jutaan entri rute independen. Kapasitas RAM dan CPU router perantara pada masa itu tidak sanggup menampung tabel rute sebesar itu (*Routing Table Explosion*).
> - CIDR mengatasi hal ini melalui **Supernetting / Route Aggregation**, di mana ribuan rute Kelas C dapat diringkas menjadi segelintir rute berprefiks sembarang (/18, /19, /20).

---

### Soal 4 (Konseptual: Evaluasi Protokol Pendukung VLSM)
Seorang administrator jaringan memutuskan untuk menerapkan skema Variable Length Subnet Mask (VLSM) pada jaringan korporatnya. Namun, setelah router dikonfigurasikan, rute antarsubnet tidak pernah muncul pada tabel perutean router tetangga. Protokol perutean manakah yang kemungkinan besar menjadi penyebab kegagalan tersebut karena **tidak mendukung VLSM**?
A. OSPFv2 (Open Shortest Path First)  
B. RIPv1 (Routing Information Protocol versi 1)  
C. EIGRP (Enhanced Interior Gateway Routing Protocol)  
D. BGP-4 (Border Gateway Protocol versi 4)

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. RIPv1 (Routing Information Protocol versi 1)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - RIPv1 adalah protokol perutean **Classful (berbasis kelas)**. Format paket pembaruan (*routing update*) pada RIPv1 **tidak memuat field Subnet Mask**.
> - Ketika router penerima mendapatkan informasi rute dari RIPv1, router tersebut terpaksa mengasumsikan subnet mask default berdasarkan kelas alamat (misal oktet pertama $1-126 \to /8$, $128-191 \to /16$, $192-223 \to /24$). Akibatnya, seluruh partisi subnet VLSM yang tidak seragam akan rusak atau diabaikan.
> - Sebaliknya, OSPF, EIGRP, RIPv2, dan BGP-4 adalah protokol **Classless** yang selalu menyertakan panjang subnet mask secara eksplisit di setiap paket pembaruan rute.

---

### Soal 5 (Hitungan & Tracing: Penentuan Parameter Subnet Mask 26-Bit)
Diberikan sebuah alamat host `198.51.100.140` dengan subnet mask `/26`. Hitunglah:
1. Subnet mask dalam format desimal bertitik (*dotted-decimal*).
2. Alamat Jaringan (*Network Address*) tempat host tersebut berada.
3. Alamat Siaran (*Broadcast Address*) dari subnet tersebut.
4. Rentang alamat host yang valid (*usable host range*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> 1. Subnet Mask: `255.255.255.192`.
> 2. Network Address: `198.51.100.128`.
> 3. Broadcast Address: `198.51.100.191`.
> 4. Rentang Host Valid: `198.51.100.129` s/d `198.51.100.190` ($62$ host).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Konversi Mask `/26`:**
>    - $26$ bit biner bernilai `1` dan $6$ bit biner bernilai `0`.
>    - Oktet 4: `11000000_2 = 128 + 64 = 192` $\to$ **`255.255.255.192`**.
> 2. **Hitung Ukuran Blok (*Magic Number*):**
>    $$\text{Interval Blok} = 256 - 192 = 64$$
>    Subnet-subnet yang terbentuk melompat setiap kelipatan $64$:
>    - Subnet 0: `0` s/d `63`
>    - Subnet 1: `64` s/d `127`
>    - Subnet 2: `128` s/d `191`
>    - Subnet 3: `192` s/d `255`
> 3. **Penentuan Posisi Host:**
>    - Nilai oktet terakhir host adalah $140$.
>    - Angka $140$ berada pada rentang $128 \le 140 \le 191$ (Subnet 2).
>    - Maka, $\text{Network Address} = \mathbf{198.51.100.128}$.
>    - $\text{Broadcast Address} = \mathbf{198.51.100.191}$.
>    - $\text{Host Valid} = \mathbf{198.51.100.129} \text{ s/d } \mathbf{198.51.100.190}$ (Total $2^6 - 2 = 62$ host).

---

### Soal 6 (Hitungan & Tracing: Operasi Logika Bitwise AND Manual)
Lakukan pembuktian matematis formal menggunakan operasi logika **Bitwise AND** biner antara alamat IP `172.16.45.85` dengan Subnet Mask `255.255.240.0` (/20). Tentukan Network Address dan Broadcast Address-nya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** Network Address $= \mathbf{172.16.32.0}$, Broadcast Address $= \mathbf{172.16.47.255}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Ubah ke Representasi Biner 32-Bit:**
>    $$\begin{aligned}
>    \text{IP}   &= 172.16.45.85 &= 10101100.00010000.\mathbf{00101101}.01010101_2 \\
>    \text{Mask} &= 255.255.240.0 &= 11111111.11111111.\mathbf{11110000}.00000000_2
>    \end{aligned}$$
> 
> 2. **Eksekusi Bitwise AND pada Oktet ke-3 dan ke-4:**
>    - Oktet 1: $172 \ \& \ 255 = 172$
>    - Oktet 2: $16 \ \& \ 255 = 16$
>    - Oktet 3:
>      $$\begin{array}{r@{\quad}l}
>      00101101 & (45) \\
>      11110000 & (240) \\
>      \hline
>      00100000 & (\mathbf{32}_{10})
>      \end{array}$$
>    - Oktet 4: $85 \ \& \ 0 = 0$
>    $$\implies \mathbf{\text{Network Address: } 172.16.32.0}$$
> 
> 3. **Eksekusi Perhitungan Broadcast Address:**
>    - Subnet mask memiliki $12$ bit host bernilai `0` ($4$ bit di oktet 3 dan $8$ bit di oktet 4).
>    - Set seluruh $12$ bit host tersebut menjadi `1`:
>      - Oktet 3: $0010\mathbf{1111}_2 = 32 + 15 = \mathbf{47}_{10}$.
>      - Oktet 4: $\mathbf{11111111}_2 = \mathbf{255}_{10}$.
>    $$\implies \mathbf{\text{Broadcast Address: } 172.16.47.255}$$

---

### Soal 7 (Hitungan & Tracing: Partisi Subnetting 28-Bit)
Sebuah laboratorium komputer diberikan satu blok jaringan `192.168.50.0/24`. Koordinator laboratorium diminta membagi jaringan tersebut secara merata menjadi beberapa subnet dengan kapasitas masing-masing minimal $12$ host komputer. Tentukan:
1. Panjang prefiks baru (/n) dan nilai subnet mask desimalnya.
2. Jumlah subnet yang terbentuk.
3. Jumlah host valid per subnet.
4. Network Address dan Broadcast Address untuk subnet ke-3 (indeks 2).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. Prefiks baru: `/28` (Subnet mask: `255.255.255.240`).
> 2. Jumlah subnet: $16$ subnet.
> 3. Jumlah host valid per subnet: $14$ host.
> 4. Subnet ke-3 (indeks 2): Network $= \mathbf{192.168.50.32}$, Broadcast $= \mathbf{192.168.50.47}$.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Mencari Bit Host ($h$):**
>    Syarat kapasitas: $2^h - 2 \ge 12 \implies 2^h \ge 14$.
>    - Nilai $h = 3 \to 2^3 - 2 = 6$ (tidak cukup).
>    - Nilai $h = 4 \to 2^4 - 2 = 14$ host valid (memenuhi syarat).
> 2. **Menentukan Panjang Prefiks Baru:**
>    $$\text{Prefix Baru} = 32 - h = 32 - 4 = \mathbf{/28}$$
>    Subnet Mask Oktet 4: $11110000_2 = 128 + 64 + 32 + 16 = \mathbf{240}_{10} \implies \mathbf{255.255.255.240}$.
> 3. **Jumlah Subnet Terbentuk:**
>    Bit subnet yang dipinjam dari $/24$ ke $/28$ adalah $s = 28 - 24 = 4$ bit.
>    $$\text{Jumlah Subnet} = 2^4 = \mathbf{16 \text{ subnet}}$$
> 4. **Ukuran Blok Subnet:**
>    $$\text{Interval} = 256 - 240 = 16$$
>    - Subnet 1 (indeks 0): `192.168.50.0/28` ($0 - 15$)
>    - Subnet 2 (indeks 1): `192.168.50.16/28` ($16 - 31$)
>    - Subnet 3 (indeks 2): `192.168.50.32/28` ($32 - 47$)
>    Maka untuk Subnet ke-3:
>    - $\text{Network Address} = \mathbf{192.168.50.32}$
>    - $\text{Broadcast Address} = \mathbf{192.168.50.47}$ (Host valid: `.33` s/d `.46`).

---

### Soal 8 (Hitungan & Tracing: Agregasi Rute CIDR / Supernetting)
Sebuah router Internet perbatasan menerima pengumuman empat rute jaringan Kelas C yang kontigu dari sebuah ISP regional:
- Rute 1: `200.10.0.0/24`
- Rute 2: `200.10.1.0/24`
- Rute 3: `200.10.2.0/24`
- Rute 4: `200.10.3.0/24`

Lakukan agregasi rute (*route summarization*) menjadi satu entri rute CIDR supernet tunggal! Tuliskan langkah pencocokan bit-bitnya!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Rute Supernet teragregasi adalah **`200.10.0.0/22`**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Ubah Oktet ke-3 yang Berbeda ke Format Biner:**
>    - Jaringan 1: `200 . 10 .` $\mathbf{000000}00$ `. 0`
>    - Jaringan 2: `200 . 10 .` $\mathbf{000000}01$ `. 0`
>    - Jaringan 3: `200 . 10 .` $\mathbf{000000}10$ `. 0`
>    - Jaringan 4: `200 . 10 .` $\mathbf{000000}11$ `. 0`
> 
> 2. **Hitung Kesamaan Bit Paling Kiri (*Common Prefix Match*):**
>    - Oktet 1 dan 2 identik ($16$ bit bersama: `200.10`).
>    - Pada oktet ke-3, perhatikan $6$ bit pertama: seluruhnya bernilai identik yaitu `000000`.
>    - Bit ke-7 dan ke-8 mulai bervariasi (`00, 01, 10, 11`).
> 
> 3. **Hitung Panjang Prefiks Baru:**
>    $$\text{Prefix Baru} = 16 \text{ bit (oktet 1 & 2)} + 6 \text{ bit (oktet 3)} = \mathbf{22 \text{ bit}}$$
> 
> 4. **Hasil Supernet:**
>    Alamat awal dengan $22$ bit prefix adalah `200.10.0.0` dengan notasi **/22**.
>    Tabel rute router global kini cukup memuat **$1$ baris (`200.10.0.0/22`)** alih-alih $4$ baris terpisah.

---

### Soal 9 (Kasus & Desain: Perancangan Skema VLSM Jaringan Kampus)
Departemen Ilmu Komputer IPB University memiliki alokasi blok jaringan `10.120.0.0/22` ($1.024$ alamat IP) dan diminta merancang skema pengalamatan berbasis VLSM untuk $4$ kebutuhan segmen:
- Segmen A (Gedung Kuliah Bersama): membutuhkan $450$ host.
- Segmen B (Laboratorium Komputasi): membutuhkan $200$ host.
- Segmen C (Ruang Dosen & Administrasi): membutuhkan $100$ host.
- Segmen D (Link Router-ke-Router Point-to-Point): membutuhkan $2$ host.

Susunlah alokasi subnet yang efisien, bebas tumpang tindih (*non-overlapping*), dari kebutuhan terbesar ke terkecil!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> - Segmen A (450 host): `10.120.0.0/23` (Kapasitas $510$ host valid, rentang `.0.1` – `.1.254`, Broadcast `.1.255`).
> - Segmen B (200 host): `10.120.2.0/24` (Kapasitas $254$ host valid, rentang `.2.1` – `.2.254`, Broadcast `.2.255`).
> - Segmen C (100 host): `10.120.3.0/25` (Kapasitas $126$ host valid, rentang `.3.1` – `.3.126`, Broadcast `.3.127`).
> - Segmen D (2 host): `10.120.3.128/30` (Kapasitas $2$ host valid, rentang `.3.129` – `.3.130`, Broadcast `.3.131`).
> 
> **Langkah Pengerjaan & Analisis Desain:**
> 1. **Urutkan Kebutuhan dari Terbesar ke Terkecil:**
>    - **Segmen A ($450$ host):** Butuh $2^h - 2 \ge 450 \implies h = 9$ ($2^9 = 512$).  
>      Prefix: $32 - 9 = \mathbf{/23}$. Alokasikan mulai dari awal blok: `10.120.0.0/23` (mencakup `10.120.0.0` s/d `10.120.1.255`).
>    - **Segmen B ($200$ host):** Butuh $2^h - 2 \ge 200 \implies h = 8$ ($2^8 = 256$).  
>      Prefix: $32 - 8 = \mathbf{/24}$. Alamat IP berikutnya yang tersedia adalah `10.120.2.0/24` (mencakup `10.120.2.0` s/d `10.120.2.255`).
>    - **Segmen C ($100$ host):** Butuh $2^h - 2 \ge 100 \implies h = 7$ ($2^7 = 128$).  
>      Prefix: $32 - 7 = \mathbf{/25}$. Alamat IP berikutnya yang tersedia adalah `10.120.3.0/25` (mencakup `10.120.3.0` s/d `10.120.3.127`).
>    - **Segmen D ($2$ host link router):** Butuh $2^h - 2 \ge 2 \implies h = 2$ ($2^2 = 4$).  
>      Prefix: $32 - 2 = \mathbf{/30}$. Alamat IP berikutnya yang tersedia adalah `10.120.3.128/30` (mencakup `10.120.3.128` s/d `10.120.3.131`).
> 2. **Sisa Alamat Cadangan:** Masih tersisa blok dari `10.120.3.132` hingga `10.120.3.255` untuk ekspansi masa depan tanpa membuang alamat.

---

### Soal 10 (Kasus & Desain: Analisis Troubleshooting Salah Subnetting)
Dua komputer dihubungkan ke switch yang sama:
- Komputer 1: IP `192.168.10.62`, Subnet Mask `255.255.255.192` (/26).
- Komputer 2: IP `192.168.10.65`, Subnet Mask `255.255.255.192` (/26).

Kedua komputer tidak memiliki gateway router. Pengguna Komputer 1 mencoba melakukan perintah `ping 192.168.10.65` namun selalu gagal (*Request Timed Out*). Analisislah penyebab mendasar kegagalan tersebut secara matematis!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:** Kedua komputer berada pada **Subnet ID yang berbeda secara logis**, sehingga Komputer 1 menganggap Komputer 2 berada di luar jaringan lokal dan tidak akan mengirimkan ARP Request langsung ke switch, melainkan mencari gateway router yang tidak ada.
> 
> **Langkah Pengerjaan & Analisis Matematis:**
> 1. **Hitung Interval Blok Mask `/26` (`255.255.255.192`):**
>    $$\text{Interval} = 256 - 192 = 64$$
> 2. **Analisis Komputer 1 (`192.168.10.62`):**
>    - Angka $62$ berada pada rentang $0 \le 62 \le 63$.
>    - $\text{Network Address} = \mathbf{192.168.10.0/26}$.
>    - $\text{Broadcast Address} = \mathbf{192.168.10.63/26}$.
> 3. **Analisis Komputer 2 (`192.168.10.65`):**
>    - Angka $65$ berada pada rentang $64 \le 65 \le 127$.
>    - $\text{Network Address} = \mathbf{192.168.10.64/26}$.
>    - $\text{Broadcast Address} = \mathbf{192.168.10.127/26}$.
> 4. **Kesimpulan Teknis:**
>    - Meskipun secara fisik kedua komputer tercolok ke switch yang sama, Komputer 1 berada di **Subnet 0** sedangkan Komputer 2 berada di **Subnet 1**.
>    - Ketika Komputer 1 mengeksekusi bitwise AND terhadap IP tujuan (`192.168.10.65 & 255.255.255.192 = 192.168.10.64`), hasilnya berbeda dengan Network ID miliknya (`192.168.10.0`).
>    - Komputer 1 menganggap tujuan berada di jaringan remote. Karena tidak ada Default Gateway yang dikonfigurasi, paket langsung dibatalkan (*dropped*). Solusinya adalah mengubah mask kedua PC menjadi `/24` atau memindahkan salah satu IP ke subnet yang sama.

---

> [!navigasi] Navigasi Subbab
> ◀️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: Bank Flashcard]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ▶️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P10: Subnet Addressing, CIDR, dan VLSM</b>"]

    Root --> B1["<b>1. Evaluasi & Krisis Classful</b>"]
    Root --> B2["<b>2. Arsitektur Subnetting (RFC 950)</b>"]
    Root --> B3["<b>3. Matematika Subnet Mask</b>"]
    Root --> B4["<b>4. Studi Kasus Partisi Subnet</b>"]
    Root --> B5["<b>5. CIDR & Supernetting</b>"]
    Root --> B6["<b>6. Metodologi Desain VLSM</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Krisis Flat Network</b><br/>- Kelas B (>60.000 host) picu broadcast storm<br/>- Ketiadaan isolasi kongesti dan performa drop"]
    B1 --> B1_2["<b>5 Masalah Pokok Classful</b><br/>- Kelangkaan alamat A & B, hierarki 2-tingkat kaku<br/>- Alokasi tidak fleksibel, ledakan tabel rute 1993, batas 32-bit"]
    B1 --> B1_3["<b>Alamat Khusus IP</b><br/>- Host all-0s: Network ID, Host all-1s: Directed Broadcast<br/>- 0.0.0.0: Booting/DHCP, 127.0.0.1: Loopback, 255.255.255.255: Local Broadcast"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Hierarki 3-Tingkat</b><br/>- Memecah HostID menjadi SubnetID + HostID kecil<br/>- Menghasilkan Extended Network Prefix"]
    B2 --> B2_2["<b>External Transparency</b><br/>- Struktur subnet transparan bagi router luar<br/>- Router Internet cukup menyimpan 1 baris NetID utama kampus"]
    B2 --> B2_3["<b>Keuntungan Subnetting</b><br/>- Efisiensi alokasi IP, delegasi administrasi lokal<br/>- Kontrol broadcast domain dan adaptasi link heterogen"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Struktur Subnet Mask</b><br/>- 32-bit filter biner: bit 1 untuk Net/Subnet, bit 0 untuk Host<br/>- Format: Biner, Dotted-Decimal, Heksadesimal, Prefix /n"]
    B3 --> B3_2["<b>Operasi Logika Bitwise AND</b><br/>- Network Address = IP & Subnet Mask<br/>- Broadcast Address = Network Address | (~Subnet Mask)"]
    B3 --> B3_3["<b>Konsep Block Size / Magic Number</b><br/>- Interval lompatan subnet = 256 - nilai oktet mask<br/>- Mempermudah pemetaan batas rentang host tanpa konversi biner penuh"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Kasus Masking 16 & 24 Bit</b><br/>- IP Kelas A (44.132.1.20) dengan mask /16 -> 65.534 host<br/>- IP Kelas A dengan mask /24 -> 254 host valid"]
    B4 --> B4_2["<b>Kasus Masking 27-Bit (/27)</b><br/>- Mask 255.255.255.224 pada IP Kelas B (167.205.9.41)<br/>- 3 bit subnet (8 subnet), 5 bit host (30 host valid)"]
    B4 --> B4_3["<b>Penentuan Subnet Riil</b><br/>- Block size = 32; IP .41 jatuh pada rentang 32-63<br/>- Net: 167.205.9.32, Broadcast: 167.205.9.63"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Arsitektur CIDR (RFC 1518/1519)</b><br/>- Menghapus konsep kelas (Classless)<br/>- Panjang prefix sembarang (/1 s/d /32) disiarkan eksplisit"]
    B5 --> B5_2["<b>Supernetting & Route Aggregation</b><br/>- Meringkas banyak blok rute kontigu jadi 1 entri<br/>- Menyelamatkan router backbone dari routing table explosion"]
    B5 --> B5_3["<b>Alokasi ISP Efisien</b><br/>- Kebutuhan 800 host cukup dialokasikan 1 blok /22 (1.024 IP)<br/>- Menggantikan alokasi boros Kelas B atau 4 rute Kelas C"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>Filosofi VLSM</b><br/>- Subnet mask bervariasi sesuai kebutuhan riil host<br/>- Mengakhiri pemborosan subnet statis FLSM"]
    B6 --> B6_2["<b>Metodologi Largest to Smallest</b><br/>- Urutkan kebutuhan dari subnet terbesar ke terkecil<br/>- Tautan serial point-to-point router dialokasikan mask /30"]
    B6 --> B6_3["<b>Syarat Protokol Classless</b><br/>- Wajib menggunakan OSPF, EIGRP, RIPv2, atau BGP<br/>- Protokol classful (RIPv1, IGRP) dilarang karena tanpa mask"]
```

---

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P9_TCP_IP_Internetworking_dan_Classful_IPv4|P9: TCP/IP Internetworking & Classful IPv4]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[KDJK|Halaman Utama Mata Kuliah]] | ▶️ **Selanjutnya:** [[P11_Aplikasi_Internet_dan_Layanan_Jaringan|P11: Aplikasi Internet dan Layanan Jaringan]]

