---
title: "IPv4 Classless, Subnetting (FLSM/VLSM), dan Classless Inter-Domain Routing (CIDR)"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K11"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K11: IPv4 Classless, Subnetting, dan CIDR

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[K10_TCP_IP_Arsitektur_Protokol_Internet_dan_IPv6|K10: Arsitektur TCP/IP, Protokol Internet, dan IPv6]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K12_Layanan_Jaringan_DHCP_dan_Aplikasi_Internet|K12: Layanan Jaringan dan Aplikasi-aplikasi Internet]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-11 (K11)** membedah evolusi sistem pengalamatan IPv4 dari skema kaku dua-tingkat (*Classful Addressing*) menuju arsitektur fleksibel **Subnetting** dan **Classless Inter-Domain Routing (CIDR)**. Pembahasan diawali dengan evaluasi alamat IP khusus (*special IP addresses*) serta lima krisis struktural sistem *Classful*—mulai dari banjir *broadcast* pada *flat network* hingga meledaknya ukuran tabel perutean *backbone* Internet pada tahun 1993. Selanjutnya, dijabarkan mekanisme **Subnetting (RFC 950)** dengan hierarki tiga-tingkat (*Network – Subnet – Host*) melalui *Extended Network Prefix*, rumus matematis jumlah subnet, kapasitas host, dan ukuran blok, serta *tracing* lengkap operasi *bitwise* untuk masking $16$-bit, $24$-bit, dan $27$-bit (`167.205.9.41/27`). Bagian akhir mengupas **CIDR (RFC 1518 & 1519)** untuk agregasi rute (*supernetting*) dan alokasi blok alamat ISP yang efisien, konsep **Variable Length Subnet Mask (VLSM)** versus **Fixed Length Subnet Mask (FLSM)**, serta pembahasan lengkap seluruh *Assignments* perkuliahan (termasuk studi kasus alokasi FLSM Departemen ILKOM IPB).

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Tinjauan Ulang Classful IPv4 dan Lima Masalah Struktural|1. Tinjauan Ulang Classful IPv4 dan Lima Masalah Struktural]]
>   - [[#1.1 Alamat IP Khusus dan Pembahasan Latihan Kelas|1.1 Alamat IP Khusus dan Pembahasan Latihan Kelas]]
>   - [[#1.2 Krisis Jaringan Datar dan Lima Masalah Pokok Classful|1.2 Krisis Jaringan Datar dan Lima Masalah Pokok Classful]]
> - [[#2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix|2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix]]
>   - [[#2.1 Transformasi Hierarki 2-Tingkat ke 3-Tingkat|2.1 Transformasi Hierarki 2-Tingkat ke 3-Tingkat]]
>   - [[#2.2 Transparansi Eksternal, Addressing Plan, dan Keuntungan Subnetting|2.2 Transparansi Eksternal, Addressing Plan, dan Keuntungan Subnetting]]
>   - [[#2.3 Topologi Fisik Subnetting Enterprise dan Motivasi Implementasi|2.3 Topologi Fisik Subnetting Enterprise dan Motivasi Implementasi]]
> - [[#3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting|3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting]]
>   - [[#3.1 Struktur 32-Bit Subnet Mask dan Empat Format Representasi|3.1 Struktur 32-Bit Subnet Mask dan Empat Format Representasi]]
>   - [[#3.2 Rumus Matematis Subnetting dan Anatomi Blok Subnet|3.2 Rumus Matematis Subnetting dan Anatomi Blok Subnet]]
>   - [[#3.3 Tracing Kasus 1 dan 2: Masking 16-Bit dan 24-Bit pada Kelas A|3.3 Tracing Kasus 1 dan 2: Masking 16-Bit dan 24-Bit pada Kelas A]]
>   - [[#3.4 Tracing Lengkap Kasus 3: Masking 27-Bit pada Kelas B dan Partisi 8 Subnet|3.4 Tracing Lengkap Kasus 3: Masking 27-Bit pada Kelas B dan Partisi 8 Subnet]]
> - [[#4. Classless Inter-Domain Routing (CIDR) dan Supernetting|4. Classless Inter-Domain Routing (CIDR) dan Supernetting]]
>   - [[#4.1 Krisis Tabel Routing Backbone 1993 dan Konsep Dasar CIDR|4.1 Krisis Tabel Routing Backbone 1993 dan Konsep Dasar CIDR]]
>   - [[#4.2 Notasi Prefix CIDR dan Hubungan Ukuran Prefix vs Kapasitas Alamat|4.2 Notasi Prefix CIDR dan Hubungan Ukuran Prefix vs Kapasitas Alamat]]
>   - [[#4.3 Studi Kasus Alokasi Blok CIDR oleh ISP|4.3 Studi Kasus Alokasi Blok CIDR oleh ISP]]
> - [[#5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan|5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan]]
>   - [[#5.1 Konsep Variable Length Subnet Mask (VLSM) vs FLSM|5.1 Konsep Variable Length Subnet Mask (VLSM) vs FLSM]]
>   - [[#5.2 Pembahasan Lengkap Assignment #1, #2, dan #3 (FLSM Departemen ILKOM IPB)|5.2 Pembahasan Lengkap Assignment #1, #2, dan #3 (FLSM Departemen ILKOM IPB)]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Tinjauan Ulang Classful IPv4 dan Lima Masalah Struktural

### 1.1 Alamat IP Khusus dan Pembahasan Latihan Kelas

Pada pengalamatan IPv4, lima jenis alamat khusus (*special IP addresses*) dicadangkan untuk fungsi sistem dan perutean sehingga tidak boleh diberikan kepada *interface host* biasa:

| Alamat / Pola | Makna Teknis & Fungsi | Contoh |
| :--- | :--- | :--- |
| **HostID semua `0` (`all 0s`)** | **Network Address:** Merujuk pada identitas jaringan secara keseluruhan | `158.108.0.0` (Kelas B), `192.150.251.0` (Kelas C) |
| **HostID semua `1` (`all 1s`)** | **Directed Broadcast Address:** Mengirim paket ke seluruh *host* pada suatu jaringan spesifik | `158.108.255.255`, `192.150.251.255` |
| **`0.0.0.0`** | **"This host on this network" / Default Route:** Umumnya dipakai perangkat tanpa *storage* (*diskless workstation*) saat proses *booting* atau penunjuk *default route* | `0.0.0.0` |
| **`255.255.255.255`** | **Limited Broadcast Address:** Mengirim *broadcast* ke setiap *host* di jaringan lokal saja (tidak diteruskan melintasi router) | `255.255.255.255` |
| **`127.x.x.x`** | **Local Loopback ("this node"):** Paket tidak pernah keluar dari *host* lokal ke media fisik; dipakai menguji perangkat lunak jaringan | `127.0.0.1` |

![[kdjk-k11-latihan-topologi-classful-01.png]]

> [!NOTE] Analisis Teknis Diagram: Pembahasan Latihan Kelas (Topologi `150.100.x.x`)
> - **Topologi Jaringan:** Router **R1** terhubung ke Internet melalui antarmuka `150.100.0.1`, serta melayani dua segmen bus lokal: bus atas (`150.100.12.128` dengan `R1=150.100.12.129`, `H1=150.100.12.154`, `H2=150.100.12.176`) dan bus tengah (`150.100.12.0` dengan `R1=150.100.12.4`, `H3=150.100.12.24`, `H4=150.100.12.55`, `R2=150.100.12.1`). Router **R2** menghubungkan bus tengah ke bus bawah (`150.100.15.0` dengan `R2=150.100.15.54`, `H5=150.100.15.11`).
> - **Jawaban Latihan Berdasarkan Aturan Classful:**
>   1. **Kelas Jaringan:** Oktet pertama `150` berada pada rentang `128–191` (`2 bit` awal `10`) $\Rightarrow$ **Kelas B**.
>   2. **Alamat Classful Induk:**
>      - **Netmask:** `255.255.0.0` (`/16`).
>      - **Network Address:** `150.100.0.0`.
>      - **Broadcast Address:** `150.100.255.255`.
> - **Catatan Transisi ke Subnetting:** Perhatikan bahwa secara internal di balik `R1`, administrator telah memecah blok `150.100.0.0/16` menjadi sub-jaringan lebih kecil (seperti `150.100.12.0`, `150.100.12.128`, dan `150.100.15.0`) agar ketiga segmen fisik dapat dipisahkan oleh router `R1` dan `R2`.

---

### 1.2 Krisis Jaringan Datar dan Lima Masalah Pokok Classful

Pada jaringan datar (*flat network*) berskala besar—misalnya satu jaringan Kelas B utuh yang menampung lebih dari $60.000$ *host* dalam satu domain siaran tunggal—manajemen jaringan menjadi sangat sulit dan kinerjanya runtuh akibat lalu lintas *broadcast*. Solusinya adalah membagi jaringan besar menjadi sub-jaringan (*sub-divided network*) lebih kecil yang dipisahkan oleh router.

![[kdjk-k11-masalah-jaringan-datar-02.png]]

> [!NOTE] Analisis Teknis Diagram: Perbandingan Flat Network vs Sub-Divided Network
> - **Bagian Atas (*Class B Flat Network*):** Seluruh *host* dari `158.108.1.1` hingga `158.108.254.254` ($>60.000$ perangkat) berada di satu segmen kabel logis yang sama. Setiap siaran ARP atau *broadcast* aplikasi membanjiri seluruh perangkat sekaligus.
> - **Bagian Bawah (*Sub-Divided Network*):** Blok `158.108.0.0/16` dibagi menggunakan router pusat menjadi empat segmen terpisah (`158.108.1.x`, `158.108.2.x`, `158.108.3.x`, `158.108.4.x`), sehingga trafik *broadcast* terisolasi di masing-masing segmen.

**Lima Masalah Pokok Sistem Classful & Solusi Arsitekturalnya:**

| No. | Masalah Struktural Classful | Penjelasan Dampak | Solusi (*Fix*) |
| :-: | :--- | :--- | :--- |
| **1** | Terlalu sedikit *network address* untuk jaringan besar | Alamat Kelas A ($126$ network) dan Kelas B ($16.384$ network) cepat habis | **CIDR & IPv6** |
| **2** | Hierarki 2-tingkat tidak sesuai untuk jaringan besar (Kelas A & B) | Satu organisasi punya banyak LAN fisik, tetapi tidak mungkin mengelola $>60.000$ host dalam satu LAN datar | **Fix #1: Subnetting** |
| **3** | Tidak fleksibel (*Granularity Mismatch*) | Perusahaan butuh $2.000$ alamat: Kelas B ($65.534$) terlalu boros (*overkill*), sedangkan Kelas C ($254$) terlalu kecil sehingga butuh $10$ blok Kelas C | **Fix #2: CIDR** |
| **4** | Tabel *routing* membengkak (*Routing Table Explosion*) | Router *backbone* harus mencatat 1 entri per *network address*; pada 1993 ukuran tabel mulai melampaui kapasitas router akibat $2^{21}$ blok Kelas C | **Fix #2: CIDR** |
| **5** | Kapasitas alamat 32-bit tidak lagi mencukupi | Pertumbuhan Internet global & IoT melampaui batas $4{,}3$ miliar alamat IPv4 | **Fix #3: IPv6** (128-bit) |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix|Selanjutnya: 2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix]]

---

## 2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix

### 2.1 Transformasi Hierarki 2-Tingkat ke 3-Tingkat

Pada pertengahan 1980-an, ketika organisasi besar dan kampus beralih dari *mainframe* tunggal ke jaringan berbagai *workstation* yang tersebar di banyak LAN lokal, muncul kebutuhan akan satu tingkat hierarki tambahan di dalam organisasi. **Teknik Subnetting** bekerja dengan cara **memindahkan "garis pemisah" antara bit-bit *network* dan bit-bit *host* ke arah kanan**, yakni meminjam sejumlah bit dari bagian *HostID* untuk dialihkan menjadi **Subnet ID (*Subnet Number*)**.

![[kdjk-k11-hierarki-3-tingkat-subnetting-03.png]]

![[kdjk-k11-extended-network-prefix-04.png]]

> [!NOTE] Analisis Teknis Diagram: Transformasi dari 2-Layer ke 3-Layer Hierarchy (Extended Network Prefix)
> - **Gambar Pertama (Struktur Kelas B):** Pada *Original address* (2 tingkat), bit `10` + `Net ID` ($16\text{ bit}$) langsung diikuti oleh `Host ID` ($16\text{ bit}$). Setelah dilakukan *subnetting*, bagian `Host ID` dipecah menjadi **`Subnet ID`** dan **`Host ID` yang lebih kecil**.
> - **Gambar Kedua (*Extended Network Prefix*):** Gabungan antara `network prefix` asli dengan `subnet number` membentuk **`extended network prefix`**. Dari sudut pandang router internal organisasi, seluruh bit *extended network prefix* berperan sebagai identitas jaringan/subnet lokal.

---

### 2.2 Transparansi Eksternal, Addressing Plan, dan Keuntungan Subnetting

Jika organisasi memiliki banyak jaringan lokal yang dikelola independen, mengalokasikan satu blok Kelas C untuk tiap jaringan (Solusi 1) akan menyulitkan pengelolaan dan memaksa dunia luar mencatat setiap jaringan tersebut di tabel *routing*. Sebaliknya, dengan **Subnetting (Solusi 2)**:
- **Subnet dapat dialokasikan secara bebas** di dalam internal organisasi.
- **Secara internal**, setiap subnet diperlakukan sebagai jaringan fisik yang terpisah oleh router internal.
- **Secara eksternal (Transparansi Subnet):** Struktur subnet **tidak terlihat** dari luar organisasi. Router di Internet luar cukup menyimpan **satu entri rute tunggal** untuk *network prefix* induk organisasi tersebut (misalnya `128.143.0.0/16`).

![[kdjk-k11-addressing-plan-organisasi-05.png]]

> [!NOTE] Analisis Teknis Diagram: Addressing Plan Tipikal Organisasi Kampus (128.143.0.0/16)
> - **Alokasi Eksternal:** Organisasi hanya diumumkan ke Internet luar (awan di kiri) sebagai satu blok induk **`128.143.0.0/16`**.
> - **Alokasi Internal per Lapisan-2 (Ethernet / FDDI):** Di balik *border router*, administrator mengalokasikan *subnet* `/24` tersendiri bagi setiap segmen fisik: lingkaran tulang punggung (`128.143.7.0/24`) serta cabang-cabang LAN departemen (`128.143.71.0/24`, `128.143.16.0/24`, `128.143.8.0/24`, `128.143.17.0/24`, `128.143.22.0/24`, dan `128.143.136.0/24`).
> - **Implikasi Teknis:** Menghemat penggunaan alamat IP publik sekaligus mengurangi kompleksitas tabel *routing* pada router eksternal.

**Enam Motivasi & Keuntungan Utama Subnetting:**
1. **Efisiensi (Penghematan) Penggunaan IP Address:** Tidak menghabiskan seluruh blok Kelas B atau C untuk tiap segmen fisik kecil.
2. **Hierarki 3-Layer:** Mempermudah manajemen melalui struktur `Network -> Subnet -> Host`.
3. **Mengurangi Kompleksitas Router Eksternal:** Router di luar organisasi tidak perlu mengetahui detail topologi subnet internal.
4. **Pendelegasian Wewenang Administrasi:** Manajemen rentang IP tiap subnet dapat didelegasikan ke masing-masing divisi/departemen.
5. **Mengatasi Perbedaan Perangkat Keras & Topologi Fisik:** Memisahkan jaringan dengan teknologi berbeda (mis. Ethernet vs FDDI) atau keterbatasan jarak/jumlah node.
6. **Mengurangi Kongesti Jaringan & Mendukung Tautan *Point-to-Point*:** Memperkecil domain siaran (*broadcast*) serta memungkinkan alokasi subnet kecil khusus untuk tautan *point-to-point* antar-router. (Catatan: panjang *subnet mask* antar-subnetwork **tidak harus sama**, yang melahirkan konsep VLSM).

---

### 2.3 Topologi Fisik Subnetting Enterprise dan Motivasi Implementasi

![[kdjk-k11-subnetting-secara-fisik-07.png]]

> [!NOTE] Analisis Teknis Diagram: Implementasi Subnetting Secara Fisik pada Jaringan Perusahaan
> - **Empat Segmen Departemen Independen:** Perusahaan membagi jaringannya menjadi *Network Departemen A*, *Network Departemen B*, *Network Departemen C*, dan *Network Departemen D* (masing-masing terdiri atas beberapa *workstation* dan sebuah *server* lokal di atas bus *Ethernet* atau *switch*).
> - **Network Backbone Perusahaan & Router:** Keempat departemen dihubungkan melalui *switch* tulang punggung (*Network Backbone Perusahaan*) menuju **Router** utama yang menjadi gerbang keluar **Ke Internet**.
> - **Implikasi Teknis:** Setiap departemen menempati *subnet* IP yang terpisah sehingga lalu lintas lokal departemen tetap terisolasi dan hanya trafik lintas-departemen atau menuju Internet yang melewati router.

> [!navigasi] Navigasi Subbab
> [[#1. Tinjauan Ulang Classful IPv4 dan Lima Masalah Struktural|Sebelumnya: 1. Tinjauan Ulang Classful IPv4 dan Lima Masalah Struktural]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting|Selanjutnya: 3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting]]

---

## 3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting

### 3.1 Struktur 32-Bit Subnet Mask dan Empat Format Representasi

**Subnet Mask** adalah angka biner 32-bit (dibagi atas 4 segmen/oktet sama seperti alamat IPv4) yang digunakan oleh router dan *host* untuk:
1. Membedakan bagian **NetID (Extended Network Prefix)** dan **HostID** (menentukan awal bit *host number*).
2. Menentukan apakah alamat tujuan berada pada **jaringan lokal** atau **jaringan luar**.

Aturan pengisian bit pada *subnet mask*:
- Seluruh bit yang berkorespondensi dengan *NetID + SubnetID* diset bernilai **`1`**.
- Seluruh bit yang berkorespondensi dengan *HostID* diset bernilai **`0`**.

![[kdjk-k11-extended-prefix-subnet-mask-06.png]]

> [!NOTE] Analisis Teknis Diagram: Pemetaan Extended Network Prefix (24 Bit) terhadap Bit Subnet Mask
> - **Baris 1 (*Class B Default*):** Prefix jaringan awal sepanjang **16 bit** (`10` + 14 bit network) dan sisa 16 bit untuk *host*.
> - **Baris 2 (*With Subnetting*):** Sebanyak **8 bit** dipinjam dari bagian *host* menjadi **`subnet`**, sehingga terbentuk **Extended Network Prefix sepanjang 24 bit** (`16 + 8 = 24 bit`), menyisakan 8 bit untuk *host*.
> - **Baris 3 (*Subnet Mask 255.255.255.0*):** Diwujudkan dalam 24 bit `1` berturut-turut (`11111111.11111111.11111111`) diikuti 8 bit `0` (`00000000`).

**Tabel Empat Format Representasi Subnet Mask (Biner, Desimal, Heksadesimal, Prefix):**

| Tingkat / Prefix | Format Biner (32-Bit) | Desimal Bertitik | Heksadesimal | Keterangan Umum |
| :---: | :--- | :---: | :---: | :--- |
| **`/8`** (8 bit) | `11111111.00000000.00000000.00000000` | `255.0.0.0` | `FF.00.00.00` | Default Kelas A |
| **`/16`** (16 bit) | `11111111.11111111.00000000.00000000` | `255.255.0.0` | `FF.FF.00.00` | Default Kelas B |
| **`/24`** (24 bit) | `11111111.11111111.11111111.00000000` | `255.255.255.0` | `FF.FF.FF.00` | Default Kelas C / Subnet umum |
| **`/25`** (25 bit) | `11111111.11111111.11111111.10000000` | `255.255.255.128` | `FF.FF.FF.80` | 2 subnet @ 126 host |
| **`/26`** (26 bit) | `11111111.11111111.11111111.11000000` | `255.255.255.192` | `FF.FF.FF.C0` | 4 subnet @ 62 host |
| **`/27`** (27 bit) | `11111111.11111111.11111111.11100000` | `255.255.255.224` | `FF.FF.FF.E0` | 8 subnet @ 30 host |

---

### 3.2 Rumus Matematis Subnetting dan Anatomi Blok Subnet

Misalkan suatu jaringan dengan *prefix* awal $p_0$ di-*subnet* menggunakan *extended network prefix* baru $p$ ($p_0 < p < 32$):

$$s = p - p_0, \qquad h = 32 - p$$

$$N_{\text{subnet}} = 2^s, \qquad B_{\text{size}} = 2^h, \qquad N_{\text{host}} = 2^h - 2$$

$$\text{Network Address} = A_{\text{IP}} \mathbin{\&} M, \qquad \text{Broadcast Address} = \text{Network Address} \mathbin{|} (\sim M)$$

*Keterangan:*
- $p_0$ : Panjang *prefix* jaringan awal (mis. $8$ untuk Kelas A, $16$ untuk Kelas B, $24$ untuk Kelas C, atau *prefix* blok CIDR induk).
- $p$ : Panjang *extended network prefix* setelah *subnetting* (jumlah bit `1` pada *subnet mask* $M$).
- $s$ : Jumlah bit yang dipinjam sebagai *Subnet ID*.
- $h$ : Jumlah bit tersisa untuk *Host ID*.
- $N_{\text{subnet}}$ : Jumlah total blok *subnet* yang terbentuk.
- $B_{\text{size}}$ : Ukuran blok total alamat pada setiap *subnet* (sering disebut *block size* / kelipatan antar-subnet).
- $N_{\text{host}}$ : Jumlah alamat *host* valid yang dapat dipakai di tiap *subnet* (dikurangi $2$ karena kombinasi semua `0` = *Network Address* dan semua `1` = *Broadcast Address*).
- $\sim M$ : Komplemen bitwise dari *subnet mask* $M$ (*wildcard mask*).

---

### 3.3 Tracing Kasus 1 dan 2: Masking 16-Bit dan 24-Bit pada Kelas A

Uji kasus menggunakan alamat Kelas A **`44.132.1.20`** (secara *classful* murni memiliki *Network Address* `44.0.0.0` dan *Broadcast Address* `44.255.255.255`):

1. **Kasus 1 — Masking 16-Bit (`255.255.0.0` / `/16`):**

![[kdjk-k11-masking-16bit-kelas-a-08.png]]

> [!NOTE] Analisis Teknis Diagram: Masking 16-Bit pada Alamat Kelas A (`44.132.1.20/16`)
> - **Biner IP `44.132.1.20`:** `00101100.10000100.00000001.00010100`
> - **Subnet Mask `255.255.0.0`:** `11111111.11111111.00000000.00000000` (meminjam $s = 16 - 8 = 8$ bit untuk *subnet*, tersisa $h = 16$ bit *host*).
> - **Network Address (`AND`):** Dua oktet pertama tetap `44.132`, dua oktet terakhir menjadi `0.0` $\Rightarrow$ **`44.132.0.0`**.
> - **Broadcast Address (bit *host* diset `1`):** Dua oktet terakhir menjadi `11111111.11111111` (`255.255`) $\Rightarrow$ **`44.132.255.255`**.

2. **Kasus 2 — Masking 24-Bit (`255.255.255.0` / `/24`):**

![[kdjk-k11-masking-24bit-kelas-a-09.png]]

> [!NOTE] Analisis Teknis Diagram: Masking 24-Bit pada Alamat Kelas A (`44.132.1.20/24`)
> - **Subnet Mask `255.255.255.0`:** `11111111.11111111.11111111.00000000` (meminjam $s = 24 - 8 = 16$ bit untuk *subnet*, tersisa $h = 8$ bit *host*).
> - **Network Address (`AND`):** Tiga oktet pertama tetap `44.132.1`, oktet keempat menjadi `0` $\Rightarrow$ **`44.132.1.0`**.
> - **Broadcast Address:** Oktet keempat diset `11111111` (`255`) $\Rightarrow$ **`44.132.1.255`** (menampung $2^8 - 2 = 254$ *host* valid).

---

### 3.4 Tracing Lengkap Kasus 3: Masking 27-Bit pada Kelas B dan Partisi 8 Subnet

Diberikan alamat IP Kelas B **`167.205.9.41`** dengan *subnet mask* **27 bit (`/27`, `255.255.255.224`)**.

![[kdjk-k11-masking-27bit-kelas-b-10.png]]

> [!NOTE] Analisis Teknis Diagram: Tracing Bitwise Masking 27-Bit untuk `167.205.9.41/27`
> - **Komposisi Bit:** $27$ bit pertama adalah bit *network + subnet*, sedangkan $h = 32 - 27 = 5$ bit terakhir adalah bit *host*.
> - **Oktet Keempat IP (`41`):** Dalam biner 8-bit adalah `00101001` (`32 + 8 + 1`).
> - **Oktet Keempat Mask (`224`):** Dalam biner 8-bit adalah `11100000` (`128 + 64 + 32`).
> - **Network Address (`AND`):** `00101001 AND 11100000 = 00100000` $= \mathbf{32}$ $\Rightarrow$ **`167.205.9.32`**.
> - **Broadcast Address (5 bit terakhir diset `1`):** `00111111` ($32 + 31 = 63$) $\Rightarrow$ **`167.205.9.63`**.
> - **Kapasitas Tiap Subnet:** Terdapat $2^5 = 32$ kombinasi bit *host*; karena `00000` adalah *Network Address* dan `11111` adalah *Broadcast Address*, setiap subnetwork menampung $32 - 2 = \mathbf{30}$ **host valid** (`167.205.9.33 – 167.205.9.62`).

Dengan mempartisi oktet keempat (*Byte Akhir*) menggunakan 3 bit *subnet* (`000` hingga `111`) dan 5 bit *host* (`xxxxx`), satu segmen `/24` (`1 × 256` alamat) dipecah tepat menjadi **8 subnet** berukuran masing-masing **32 alamat** (`8 × 32`):

![[kdjk-k11-partisi-8-subnet-27bit-11.png]]

> [!NOTE] Analisis Teknis Diagram: Tabel Partisi 8 Subnet Hasil Masking 27-Bit pada `167.205.9.xxx`
> - **Pola Bit Oktet Keempat:** 3 bit teratas (`000` s.d. `111`) menentukan indeks subnet (0–7), sedangkan 5 bit terbawah (`xxxxx`) menentukan rentang alamat di dalam blok berukuran $32$ (*step* kelipatan $32$).

| Subnet ke- | 3 Bit Subnet | Network Address | Range IP Host Valid ($30$ Host) | Broadcast Address | Rentang Byte Akhir |
| :-: | :---: | :--- | :--- | :--- | :---: |
| **0** | `000` | `167.205.9.0` | `167.205.9.1 – 167.205.9.30` | `167.205.9.31` | `0–31` |
| **1** | `001` | `167.205.9.32` | `167.205.9.33 – 167.205.9.62` | `167.205.9.63` | `32–63` |
| **2** | `010` | `167.205.9.64` | `167.205.9.65 – 167.205.9.94` | `167.205.9.95` | `64–95` |
| **3** | `011` | `167.205.9.96` | `167.205.9.97 – 167.205.9.126` | `167.205.9.127` | `96–127` |
| **4** | `100` | `167.205.9.128` | `167.205.9.129 – 167.205.9.158` | `167.205.9.159` | `128–159` |
| **5** | `101` | `167.205.9.160` | `167.205.9.161 – 167.205.9.190` | `167.205.9.191` | `160–191` |
| **6** | `110` | `167.205.9.192` | `167.205.9.193 – 167.205.9.222` | `167.205.9.223` | `192–223` |
| **7** | `111` | `167.205.9.224` | `167.205.9.225 – 167.205.9.254` | `167.205.9.255` | `224–255` |

> [!navigasi] Navigasi Subbab
> [[#2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix|Sebelumnya: 2. Konsep Subnetting: Hierarki 3-Tingkat dan Extended Network Prefix]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Classless Inter-Domain Routing (CIDR) dan Supernetting|Selanjutnya: 4. Classless Inter-Domain Routing (CIDR) dan Supernetting]]

---

## 4. Classless Inter-Domain Routing (CIDR) dan Supernetting

### 4.1 Krisis Tabel Routing Backbone 1993 dan Konsep Dasar CIDR

Pada awal 1990-an, meskipun *subnetting* internal berhasil dilakukan, router *backbone* IP masih wajib menyimpan satu entri tabel *routing* untuk setiap *network address* Kelas A, B, atau C:
- $2^7 = 128$ jaringan Kelas A dan $2^{14} = 16.384$ jaringan Kelas B masih dapat ditampung oleh router.
- Namun untuk jaringan Kelas C yang berjumlah hingga $2^{21} = 2.097.152$ jaringan, ledakan entri rute pada **tahun 1993** membuat ukuran tabel *routing* global mulai melampaui kapasitas memori dan pemrosesan router *backbone*.
- **Konsekuensi:** Pengalokasian IP berbasis kelas (*class-based addressing*) harus ditinggalkan.

Solusi yang distandarkan pada **RFC 1518** dan **RFC 1519** adalah **CIDR (*Classless Inter-Domain Routing*)** atau **Supernetting**, dengan dua tujuan utama:
1. **Restrukturisasi pengalokasian alamat IP** agar sesuai ukuran kebutuhan nyata organisasi (meningkatkan efisiensi).
2. **Routing hierarkis (agregasi rute)** untuk meminimumkan jumlah entri pada tabel *routing* global.

**Prinsip Kerja CIDR:**
- **Meninggalkan konsep kelas (A/B/C):** Panjang bagian *Network ID* (**prefix**) pada alamat IP dibuat sembarang ($/p$ untuk $0 \le p \le 32$).
- **Prefix menggantikan batas kelas implisit:** Router selalu mempromosikan pasangan **IP address dan panjang prefix-nya** (notasi *slash*), misalnya `192.0.2.0/18`, di mana `18` bit pertama adalah bagian *network* (*prefix*) dan $32 - 18 = 14$ bit sisanya tersedia untuk alamat *host* spesifik.

---

### 4.2 Notasi Prefix CIDR dan Hubungan Ukuran Prefix vs Kapasitas Alamat

Pada skema CIDR, jumlah total alamat dalam sebuah blok dengan panjang *prefix* $/p$ diberikan oleh:

$$N_{\text{total}}(p) = 2^{32 - p}$$

*Keterangan:*
- $p$ : Panjang *CIDR prefix* (bit). Setiap pengurangan 1 bit pada panjang *prefix* ($p \rightarrow p - 1$) akan **menggandakan** ukuran blok alamat (setara menggabungkan dua blok bersebelahan atau *supernetting*), contohnya kebutuhan $1.000$ alamat dipenuhi secara presisi oleh blok kontinu $2^{10} = 1.024$ alamat pada *prefix* **`/22`** ($32 - 22 = 10$ bit).

![[kdjk-k11-cidr-ukuran-prefix-jaringan-12.png]]

> [!NOTE] Analisis Teknis Diagram: Tabel Pemetaan CIDR Block Prefix (`/27` s.d. `/13`) terhadap Kapasitas Alamat
> - **Rentang Tabel:** Mulai dari `/27` ($2^5 = 32$ alamat), `/24` ($2^8 = 256$ alamat, setara 1 Kelas C), `/22` ($1.024$ alamat, setara 4 blok Kelas C), `/20` ($4.096$ alamat, setara 16 blok Kelas C), `/16` ($65.536$ alamat, setara 1 Kelas B), hingga `/13` ($524.288$ alamat, setara 8 blok Kelas B).
> - **Implikasi Teknis:** Dengan menggabungkan misalnya 4 jaringan `/24` yang berurutan menjadi satu blok `/22`, entri di tabel *routing* router *backbone* berkurang dari 4 baris menjadi hanya 1 baris (*route aggregation / supernetting*).

---

### 4.3 Studi Kasus Alokasi Blok CIDR oleh ISP

Suatu *Backbone ISP* memperoleh blok alamat besar lalu merelokasikan sub-bloknya kepada pelanggan sesuai kebutuhan:
- **Blok Induk ISP:** `206.0.64.0/18` $\rightarrow$ merepresentasikan $2^{32-18} = 2^{14} = \mathbf{16.384}$ alamat IP (`206.0.64.0` s.d. `206.0.127.255`).
- **Kebutuhan Pelanggan (*Client*):** Membutuhkan **$800$ alamat *host***.
- **Perbandingan Metode Alokasi:**
  1. **Dengan *Classful Addressing*:** ISP harus memberikan **1 blok Kelas B** ($65.536$ alamat $\rightarrow$ membuang percuma $\sim 64.700$ alamat!) **ATAU** memberikan **4 blok Kelas C individual** ($4 \times 254 = 1.016$ host $\rightarrow$ menyuntikkan **4 rute baru** terpisah ke tabel *routing* Internet global!).
  2. **Dengan *CIDR*:** Karena $2^9 - 2 = 510 < 800 \le 2^{10} - 2 = 1.022$, ISP cukup mengalokasikan **1 blok `/22`** dari ruang alamatnya, misalnya **`206.0.68.0/22`**, yang menyediakan tepat $2^{10} = \mathbf{1.024}$ alamat IP dengan hanya **1 entri rute** (yang bahkan sudah teragregasi ke dalam `206.0.64.0/18` milik ISP).

> [!navigasi] Navigasi Subbab
> [[#3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting|Sebelumnya: 3. Mekanisme Subnet Mask, Operasi Bitwise, dan Tracing Subnetting]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan|Selanjutnya: 5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan]]

---

## 5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan

### 5.1 Konsep Variable Length Subnet Mask (VLSM) vs FLSM

Pada praktiknya, perancangan subnetting dapat menggunakan dua pendekatan:
1. **FLSM (*Fixed Length Subnet Mask*):** Seluruh *subnet* menggunakan panjang *subnet mask* yang **sama rata** (ukuran tiap blok seragam), ditentukan berdasarkan kebutuhan *host* dari segmen yang **paling besar**. Kelebihannya sederhana, tetapi menimbulkan pemborosan alamat pada segmen yang jumlah *host*-nya kecil (misalnya link *point-to-point* antar-router yang hanya butuh 2 alamat IP).
2. **VLSM (*Variable Length Subnet Mask*):** Panjang *subnet mask* dibuat **bervariasi** mengikuti kebutuhan nyata masing-masing segmen (*subnet* kecil memakai *mask* panjang seperti `/30`, *subnet* besar memakai *mask* lebih pendek seperti `/26`). Dalam perancangan VLSM, alokasi wajib diurutkan dari kebutuhan *host* **terbesar ke terkecil** agar batas blok biner tidak saling tumpang tindih (*overlapping*).

```mermaid
flowchart LR
    REQ["Daftar Kebutuhan Host<br/>Tiap Segmen Jaringan"] --> CHOICE{"Pilih Metode<br/>Subnetting"}
    CHOICE -->|"FLSM (Seragam)"| F1["Cari kebutuhan host terbesar N_max"]
    F1 --> F2["Pilih h terkecil: 2^h - 2 >= N_max"]
    F2 --> F3["Terapkan prefix p = 32 - h<br/>untuk SEMUA subnet"]
    CHOICE -->|"VLSM (Adaptif)"| V1["Urutkan segmen dari<br/>host TERBESAR ke TERKECIL"]
    V1 --> V2["Hitung prefix p_i = 32 - h_i<br/>sesuai kebutuhan tiap segmen"]
    V2 --> V3["Alokasikan blok berurutan<br/>tanpa tumpang tindih"]
```

---

### 5.2 Pembahasan Lengkap Assignment #1, #2, dan #3 (FLSM Departemen ILKOM IPB)

**Assignment #1 (Slide 8):**
- *Pertanyaan:* Kelas apakah alamat IP `128.211.0.0/16`?
- *Jawaban:* Oktet pertama `128` berada dalam rentang `128–191` (`2 bit` awal `10`) dengan panjang prefix `/16` $\Rightarrow$ **Kelas B**.

**Assignment #2 (Slide 8):**
- *Pertanyaan:* Diberikan alokasi alamat IP `150.100.0.0/16`, lakukan subnetting untuk *network prefix* `/25` (`150.100.0.0/25`), lalu tentukan *Subnet mask*, *Alamat Broadcast*, dan *Alamat Network*!
- *Penyelesaian:*
  - Prefix induk $p_0 = 16$, prefix baru $p = 25 \Rightarrow$ meminjam $s = 25 - 16 = 9$ bit *subnet* ($2^9 = 512$ subnet), menyisakan $h = 32 - 25 = 7$ bit *host* (ukuran blok $= 2^7 = 128$, host valid $= 126$ per subnet).
  - **Subnet Mask (`/25`):** `11111111.11111111.11111111.10000000` $=$ **`255.255.255.128`**.
  - **Alamat Network (Subnet pertama untuk `150.100.0.0/25`):** **`150.100.0.0`**.
  - **Alamat Broadcast (Subnet pertama):** **`150.100.0.127`** (rentang host valid: `150.100.0.1 – 150.100.0.126`).

**Assignment #3 (Slide 9–10 — Studi Kasus FLSM Departemen Ilmu Komputer FMIPA IPB):**
- *Diketahui:* Blok induk dari soal no. 2 adalah `150.100.0.0/16`, dengan 4 unit kerja di ILKOM:
  - **Net A (Departemen ILKOM):** $27$ *hosts*
  - **Net B (Divisi CSN):** $13$ *hosts*
  - **Net C (Divisi SEIS):** $6$ *hosts*
  - **Net D (Divisi CIO):** $2$ *hosts*
- *Diminta:* Gunakan metode **Subnetting FLSM (*Fixed Length Subnet Mask*)** untuk seluruh jaringan.

**Langkah Penyelesaian FLSM:**
1. **Menentukan Bit Host ($h$) Berdasarkan Kebutuhan Terbesar:**
   Kebutuhan terbesar adalah Net A (Departemen ILKOM) sebanyak $27$ *hosts* (ditambah $1$ antarmuka *gateway* router di tiap segmen sehingga $27+1=28$ atau tetap memakai $27$ *host* — keduanya sama-sama membutuhkan $2^h - 2 \ge 27 \text{ (atau } 28)$):
   - $h = 4 \Rightarrow 2^4 - 2 = 14 < 27$ (tidak cukup).
   - **$h = 5 \Rightarrow 2^5 - 2 = 30 \ge 27$** (memenuhi!).
   Maka panjang *prefix* seragam untuk seluruh jaringan adalah $p = 32 - 5 = \mathbf{/27}$.

2. **Topologi Jaringan (Jawaban 3.a):**
```mermaid
flowchart TB
    R(("Router ILKOM"))
    R ---|"Net A (/27)"| SA["Departemen ILKOM<br/>(27 hosts) | 150.100.0.0/27"]
    R ---|"Net B (/27)"| SB["Divisi CSN<br/>(13 hosts) | 150.100.0.32/27"]
    R ---|"Net C (/27)"| SC["Divisi SEIS<br/>(6 hosts) | 150.100.0.64/27"]
    R ---|"Net D (/27)"| SD["Divisi CIO<br/>(2 hosts) | 150.100.0.96/27"]
```

3. **Subnet Mask yang Digunakan (Jawaban 3.b):**
   Prefix `/27` memiliki 27 bit `1` dan 5 bit `0`:
   $$\text{Biner: } \texttt{11111111.11111111.11111111.11100000} \implies \mathbf{255.255.255.224}$$

4. **Jumlah Subnet yang Dapat Dibentuk (Jawaban 3.c):**
   Dari blok induk `/16` menuju `/27`, jumlah bit *subnet* yang dipinjam adalah $s = 27 - 16 = 11$ bit:
   $$N_{\text{subnet}} = 2^{11} = \mathbf{2.048 \text{ subnet}}$$

5. **Jumlah Host yang Dapat Diakomodasi per Subnet (Jawaban 3.d):**
   Dengan $h = 5$ bit *host*:
   $$N_{\text{host}} = 2^5 - 2 = \mathbf{30 \text{ host per subnet}} \quad (\text{ukuran blok } = 2^5 = 32 \text{ alamat})$$

6. **Tabel Alokasi IP Menggunakan 4 Blok Subnet Pertama (`0, 32, 64, 96`) (Jawaban 3.e):**

| Network | Alamat Network | Alamat Broadcast | Range IP untuk Host |
| :--- | :--- | :--- | :--- |
| **ILKOM (Net A)** | `150.100.0.0/27` | `150.100.0.31` | `150.100.0.1 – 150.100.0.30` |
| **Divisi CSN (Net B)** | `150.100.0.32/27` | `150.100.0.63` | `150.100.0.33 – 150.100.0.62` |
| **Divisi SEIS (Net C)** | `150.100.0.64/27` | `150.100.0.95` | `150.100.0.65 – 150.100.0.94` |
| **Divisi CIO (Net D)** | `150.100.0.96/27` | `150.100.0.127` | `150.100.0.97 – 150.100.0.126` |

*(Catatan: karena soal 3.e membebaskan pemilihan blok subnet, blok manapun dari kelipatan $32$ pada rentang `150.100.0.0/16` dapat dipilih selama tidak saling tumpang tindih.)*

> [!navigasi] Navigasi Subbab
> [[#4. Classless Inter-Domain Routing (CIDR) dan Supernetting|Sebelumnya: 4. Classless Inter-Domain Routing (CIDR) dan Supernetting]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K11: IPv4 Classless, Subnetting, dan CIDR</b>"]

    Root --> B1["<b>1. Krisis Classful & Alamat Khusus</b>"]
    Root --> B2["<b>2. Konsep & Hierarki Subnetting</b>"]
    Root --> B3["<b>3. Subnet Mask & Tracing Bitwise</b>"]
    Root --> B4["<b>4. CIDR & Supernetting</b>"]
    Root --> B5["<b>5. FLSM vs VLSM</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Alamat IP Khusus</b><br/>- Host all-0s = Network; all-1s = Directed Broadcast<br/>- 0.0.0.0 (boot/default), 255.255.255.255 (lokal), 127.x (loopback)"]
    B1 --> B1_2["<b>5 Masalah Classful</b><br/>- Flat network boros & penuh broadcast storm<br/>- Tidak fleksibel & ledakan tabel routing backbone 1993"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Hierarki 3-Tingkat</b><br/>- Pecah HostID menjadi SubnetID + HostID lebih kecil<br/>- NetID + SubnetID membentuk Extended Network Prefix"]
    B2 --> B2_2["<b>Transparansi & Keuntungan</b><br/>- Struktur subnet internal tak terlihat router luar<br/>- Efisiensi IP, isolasi broadcast, dukung link P2P"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Formula Subnetting</b><br/>- Jumlah subnet = 2^s; Block size = 2^h; Host valid = 2^h - 2<br/>- Network = IP AND Mask; Broadcast = Net OR (~Mask)"]
    B3 --> B3_2["<b>Tracing /27 (167.205.9.41)</b><br/>- 27 bit prefix, 5 bit host -> 8 subnet x 32 alamat (30 host)<br/>- Net = 167.205.9.32, Broadcast = 167.205.9.63"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>CIDR (RFC 1518 & 1519)</b><br/>- Hapus kelas A/B/C; panjang prefix dibuat sembarang (/p)<br/>- Kapasitas blok = 2^(32-p), misal /22 = 1.024 alamat"]
    B4 --> B4_2["<b>Supernetting & Agregasi ISP</b><br/>- Gabung banyak rute kecil menjadi satu entri prefix besar<br/>- ISP 206.0.64.0/18 alokasi 206.0.68.0/22 untuk 800 host"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>FLSM (Mask Seragam)</b><br/>- Semua subnet pakai prefix sama dari kebutuhan terbesar<br/>- Contoh ILKOM IPB (maks 27 host) -> seragam /27"]
    B5 --> B5_2["<b>VLSM (Mask Adaptif)</b><br/>- Tiap subnet pakai prefix sesuai kebutuhan host masing-masing<br/>- Dialokasikan berurutan dari kebutuhan terbesar ke terkecil"]
```

> [!navigasi] Navigasi Subbab
> [[#5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan|Sebelumnya: 5. VLSM vs FLSM dan Pembahasan Assignments Perkuliahan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[Sesi UTS_KDJK|Halaman Utama Mata Kuliah]]
