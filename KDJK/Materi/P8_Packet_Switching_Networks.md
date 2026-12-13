---
title: "Jaringan Packet-Switching: Taksonomi, Layanan End-to-End, CIDR, dan Algoritma Perutean (Dijkstra vs Distance Vector)"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "P8"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-10-27
---

# P8: Jaringan Packet-Switching dan Algoritma Perutean (Routing Algorithms)

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[P7_Protokol_MAC_dan_LAN|P7: Protokol MAC dan LAN]] | 🏠 **Index Matkul:** [[KDJK|Daftar Materi KDJK]] | ▶️ **Selanjutnya:** [[P9_TCP_IP_Internetworking_dan_Classful_IPv4|P9: TCP/IP Internetworking & Classful IPv4]]

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Taksonomi Jaringan Komunikasi: Circuit Switching vs. Packet Switching|1. Taksonomi Jaringan Komunikasi: Circuit Switching vs. Packet Switching]]
>   - [[#1.1 Perbandingan Karakteristik: Circuit Switching vs. Packet Switching|1.1 Perbandingan Karakteristik Circuit vs Packet Switching]]
> - [[#2. Layanan Jaringan End-to-End dan Arsitektur Protokol Transport|2. Layanan Jaringan End-to-End & Lapisan Transport]]
>   - [[#2.1 Pola Transfer Informasi: Blok Tunggal vs. Sekuensial|2.1 Pola Transfer Informasi]]
>   - [[#2.2 Model Komunikasi End-to-End (Lapisan Transport vs Lapisan Jaringan)|2.2 Model Komunikasi End-to-End vs Hop-by-Hop]]
>   - [[#2.3 Dua Paradigma Layanan Jaringan (Network Service)|2.3 Paradigma Layanan: Connectionless vs Connection-Oriented]]
> - [[#3. Pengalamatan CIDR dan Skema Perutean Hierarki|3. Pengalamatan CIDR & Perutean Hierarki]]
>   - [[#3.1 Aturan Pencarian Rute: Longest Prefix Match (LPM)|3.1 Aturan Longest Prefix Match (LPM)]]
> - [[#4. Arsitektur Router: IP Forwarding (Data Plane) vs Routing (Control Plane)|4. Arsitektur Router: IP Forwarding vs Routing]]
>   - [[#4.2 Analisis Topologi Forwarding Datagram|4.2 Analisis Topologi Forwarding Datagram]]
> - [[#5. Konsep Autonomous System (AS) dan Skala Perutean Global|5. Konsep Autonomous System (AS) & Skala Global]]
>   - [[#5.1 Perbedaan Intra-Domain vs. Inter-Domain Routing|5.1 Intra-Domain (IGP) vs. Inter-Domain (EGP)]]
> - [[#6. Algoritma Perutean Jalur Terpendek 1: Link-State Routing (Dijkstra)|6. Link-State Routing (Algoritma Dijkstra)]]
>   - [[#6.1 Siklus Operasi Link-State Protocol|6.1 Siklus Operasi Link-State]]
>   - [[#6.2 Notasi dan Mekanisme Formal Algoritma Dijkstra|6.2 Notasi & Relaksasi Dijkstra]]
>   - [[#6.3 Tracing Komprehensif Algoritma Dijkstra (Graf 6 Simpul)|6.3 Tracing Lengkap Graf 6 Simpul]]
> - [[#7. Algoritma Perutean Jalur Terpendek 2: Distance Vector Routing (Bellman-Ford)|7. Distance Vector Routing (Bellman-Ford)]]
>   - [[#7.1 Karakteristik Operasional Distance Vector|7.1 Karakteristik Operasional]]
>   - [[#7.2 Persamaan Matematis Bellman-Ford|7.2 Persamaan Matematis Bellman-Ford]]
>   - [[#7.3 Tracing Distance Vector pada Topologi Tiga Simpul ($X, Y, Z$)|7.3 Tracing Distance Vector Topologi 3 Simpul]]
> - [[#8. Analisis Perbandingan Menyeluruh: Link State vs. Distance Vector|8. Analisis Perbandingan: Link State vs Distance Vector]]
>   - [[#8.1 Analogi Geografis di Kota Bogor|8.1 Analogi Geografis Kota Bogor]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

Dalam evolusi teknologi telekomunikasi dan jaringan komputer, arsitektur perpindahan data terbagi menjadi dua paradigma fundamental: *Circuit Switching* (yang mendasari jaringan telepon tradisional / PSTN) dan *Packet Switching* (yang mendasari jaringan Internet modern / IP dan ATM). 

Pada modul ini, fokus utama diletakkan pada arsitektur **Packet-Switching Networks**, peranan protokol transport *end-to-end*, pengalamatan hierarkis CIDR, pemisahan fungsi *IP forwarding* vs *routing*, konsep *Autonomous System* (AS), serta implementasi algoritma pencarian rute terpendek (*shortest path routing*): **Link State (Dijkstra)** dan **Distance Vector (Bellman-Ford)**.

---

## 1. Taksonomi Jaringan Komunikasi: Circuit Switching vs. Packet Switching

Jaringan komunikasi secara garis besar diklasifikasikan ke dalam dua kategori arsitektur utama: jaringan *Switched* (beralih) dan jaringan *Broadcast* (penyiaran).

![[kdjk-p8-network-classification-01.png]]

> [!NOTE] Analisis Teknis Gambar 1: Taksonomi Komprehensif Jaringan Komunikasi
> - **Tingkat 1 (Akar):** *Communication Network* terbagi menjadi *Broadcast Communication Network* (contoh: Ethernet, Token Ring, FDDI, media nirkabel di mana satu kanal dibagi bersama) dan *Switched Communication Network* (menggunakan simpul perantara / *switch*).
> - **Tingkat 2 (Kategori Switched):** Terbagi menjadi *Circuit-Switched Communication Network* (contoh: PSTN, ISDN) dan *Packet-Switched Communication Network*.
> - **Tingkat 3 (Kategori Packet-Switched):** Didekomposisi menjadi dua pendekatan switching:
>   1. **Datagram Network:** Bersifat nir-koneksi (*connectionless*), paket diperlakukan independen (contoh utama: Protokol IP pada Internet).
>   2. **Virtual Circuit Network:** Memerlukan pembentukan sirkuit virtual logis sebelum transfer data (contoh: ATM, Frame Relay, X.25).

---

### 1.1 Perbandingan Karakteristik: Circuit Switching vs. Packet Switching

```mermaid
flowchart LR
    subgraph CS["Circuit Switching (PSTN / ISDN)"]
        A1["Call Setup (Reservasi Sirkit)"] --> B1["Dedicated Channel (Monopoli Bandwidth)"]
        B1 --> C1["Call Teardown (Pelepasan Jalur)"]
    end
    subgraph PS["Packet Switching (IP / Datagram)"]
        A2["Segmentasi Data menjadi Paket"] --> B2["Independent Forwarding (Hop-by-Hop)"]
        B2 --> C2["Dynamic Reassembly di Host Tujuan"]
    end
```

| Parameter Perbandingan | Circuit Switching (*Materi UTS*) | Packet Switching (*Materi UAS*) |
| :--- | :--- | :--- |
| **Kebutuhan Saluran Khusus** | **Ya.** Saluran (*dedicated channel*) dibangun secara eksklusif selama durasi komunikasi. | **Tidak.** Tidak memerlukan saluran khusus. Paket data dikirim melalui saluran transmisi mana pun yang tersedia secara dinamis. |
| **Efisiensi Utilisasi Bandwidth** | Rendah (*wasted idle capacity* saat tidak ada data yang dikirimkan, seperti jeda hening dalam telepon). | Tinggi (*statistical multiplexing* memungkinkan berbagai aliran trafik berbagi kanal transmisi fisik yang sama). |
| **Fase Pembentukan Koneksi** | Membutuhkan fase *Call Setup* sebelum transmisi dan *Call Release/Teardown* setelahnya. | Pada jaringan datagram: tidak ada setup (*connectionless*), paket dapat langsung dikirimkan kapan saja. |
| **Rute Perjalanan Paket** | Seluruh data mengikuti satu sirkuit fisik tetap yang telah dibangun di awal. | Paket-paket data dapat menempuh rute yang berbeda-beda (*multipath*) tergantung kondisi kepadatan antrean router. |
| **Keterurutan Paket (*Sequencing*)** | Terjamin tiba secara berurutan (*in-order*) karena menempuh jalur fisik tunggal. | Berpotensi tiba tidak berurutan (*out-of-order*) di sisi penerima, sehingga membutuhkan nomor urut (*sequence number*). |
| **Toleransi Terhadap Gangguan (*Fault Tolerance*)** | Rendah. Jika satu tautan (*link*) putus, seluruh panggilan langsung terputus total. | Tinggi. Router dapat secara dinamis mengalihkan paket berikutnya ke jalur alternatif lain jika terjadi kegagalan tautan. |

> [!navigasi] Navigasi Subbab
> ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Layanan Jaringan End-to-End dan Arsitektur Protokol Transport|Selanjutnya: 2. Layanan End-to-End & Lapisan Transport]]

---

## 2. Layanan Jaringan End-to-End dan Arsitektur Protokol Transport

Fungsi esensial dari suatu jaringan komunikasi adalah **mentransfer informasi antar pengguna** yang terhubung dan mendukung proses bisnis aplikasi.

### 2.1 Pola Transfer Informasi: Blok Tunggal vs. Sekuensial
1. **Transfer Blok Tunggal (*Single Block of Information*):**
   - Mengirimkan satu unit pesan mandiri (misalnya: pesan DNS query, sensor ping).
   - Isu utama: Keberhasilan pengiriman paket ke tujuan tanpa korupsi (*delivered correctly*) dan total penundaan (*delay*) melintasi jaringan.
2. **Transfer Sekuensial Blok (*Sequence of Blocks of Information*):**
   - Mengirimkan rangkaian aliran data berkesinambungan yang terikat secara temporal (misalnya: transfer berkas besar, *video streaming*, panggilan VoIP).
   - Isu krusial tambahan:
     - **Penyusunan Urutan yang Benar (*Right Sequence*):** Menjamin paket yang datang acak disusun kembali sesuai urutan aslinya.
     - **Integritas Relasi Temporal (*Unimpaired Temporal Relation*):** Meminimalkan fluktuasi waktu kedatangan paket (*jitter*) agar aliran audio/video tidak terputus-putus.

---

### 2.2 Model Komunikasi End-to-End (Lapisan Transport vs Lapisan Jaringan)

![[kdjk-p8-end-to-end-layers-02.png]]

> [!NOTE] Analisis Teknis Gambar 2: Paradigma Komunikasi End-to-End vs Hop-by-Hop
> - **End-to-End Transport Protocol (Host $\alpha$ ke Host $\beta$):** Lapisan Transport (*Transport Layer*) hanya beroperasi pada sistem ujung (*End Systems*). Komunikasi berlangsung secara logis langsung antarmesin (*end-to-end*) menggunakan unit data segmen (*segments*) atau pesan (*messages*).
> - **Hop-by-Hop Network Service:** Lapisan Jaringan (*Network Layer*), *Data Link Layer*, dan *Physical Layer* hadir di setiap simpul router perantara di dalam awan jaringan. Router perantara tidak memproses lapisan transport; router hanya bertugas meneruskan paket dari satu tautan fisik ke tautan fisik berikutnya (*hop-by-hop*).

---

### 2.3 Dua Paradigma Layanan Jaringan (Network Service)

Lapisan jaringan dapat menawarkan dua bentuk layanan dasar kepada lapisan transport di atasnya:

#### A. Layanan Nir-Koneksi (Connectionless Service)
- **Mekanisme Sederhana:** Tidak ada proses negosiasi atau pembangunan koneksi di awal (*no connection setup*).
- **Asinkron:** Pengirim dapat mengirimkan permintaan kapan saja menggunakan antarmuka primitif `SEND()`, dan penerima menangkap dengan `RECV()`.
- **Tanggung Jawab End-System:** Deteksi dan perbaikan kesalahan (*error control*), penataan urutan paket (*sequencing*), dan kendali laju aliran data (*flow control*) **dibebankan sepenuhnya kepada sistem ujung pada lapisan transport** (contoh: TCP menangani kelemahan IP).

#### B. Layanan Berorientasi Koneksi (Connection-Oriented Service)
- **Prosedur Tiga Fase:**
  1. *Connection Setup:* Negosiasi parameter dan alokasi sumber daya.
  2. *Data Transfer:* Pengiriman data melalui primitif `SEND()` dan `RECV()`.
  3. *Connection Release:* Penutupan dan pelepasan saluran (*teardown*).
- **Jaminan Kualitas (QoS):** Selama fase setup, parameter pemakaian, kuota *bandwidth*, dan batas penundaan (*delay guarantees*) dapat dinegosiasikan dengan router jaringan untuk memastikan aliran data pengguna ditangani sesuai spesifikasi.
- **Kendali Internal:** Kontrol kesalahan, pengurutan, dan kendali aliran ditangani langsung oleh protokol layanan jaringan.

#### 4 Penawaran Layanan Jaringan (*Network Offers*):
1. *Best-effort connectionless service* (contoh: Layanan IP Internet standar).
2. *Low-delay connectionless service* (prioritas tinggi untuk pesan kendali).
3. *Connection-oriented reliable stream service* (aliran data andal berurutan).
4. *Connection-oriented transfer of packets with delay and bandwidth guarantees* (misalnya: ATM dengan jaminan CBR/VBR).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Taksonomi Jaringan Komunikasi: Circuit Switching vs. Packet Switching|Sebelumnya: 1. Taksonomi Jaringan]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Pengalamatan CIDR dan Skema Perutean Hierarki|Selanjutnya: 3. Pengalamatan CIDR]]

---

## 3. Pengalamatan CIDR dan Skema Perutean Hierarki

Untuk mengatasi ledakan jumlah entri dalam tabel routing global (*routing table explosion*) pada era pengalamatan berkelas (*classful IPv4* Class A, B, C), diperkenalkan mekanisme **CIDR (Classless Inter-Domain Routing)**.

![[kdjk-p8-cidr-hierarchical-routing-03.png]]

> [!NOTE] Analisis Teknis Gambar 3: Agregasi Rute Hierarkis Berbasis CIDR
> - **Tingkat Backbone Internet:** Router *Internet Backbone* tidak perlu mengetahui keberadaan perusahaan individual (seperti Company X) atau organisasi kecil (Organization z1, z2). Backbone hanya mencatat rute agregat milik ISP induk:
>   - Menuju ISP X: Prefix `/18` (`206.0.64.0/18`), `/15` (`204.188.0.0/15`), dan `/21` (`209.88.232.0/21`).
> - **Tingkat Penyedia Regional (ISP X):** ISP X memecah prefix miliknya:
>   - Mengirimkan subnet `/22` (`206.0.68.0/22`) ke Company X.
>   - Mengirimkan subnet `/24` (`209.88.237.0/24`) ke ISP tingkat bawah (ISP y).
> - **Tingkat Organisasi Lokal (ISP y):** ISP y mendistribusikan subnet yang lebih spesifik (`/26`):
>   - `209.88.237.192/26` diteruskan ke Organization z1.
>   - `209.88.237.0/26` diteruskan ke Organization z2.
> - **Efisiensi:** Struktur hierarki ini menyusutkan ukuran tabel routing backbone dari jutaan entri menjadi hanya beberapa ribu blok agregat (*route summarization*).

### 3.1 Aturan Pencarian Rute: Longest Prefix Match (LPM)
Ketika sebuah router menerima paket IP, router akan mencocokkan alamat IP tujuan paket tersebut dengan entri-entri pada tabel peruteannya. Apabila sebuah alamat tujuan cocok dengan lebih dari satu entri rute, maka router **wajib memilih entri yang memiliki prefix mask terpanjang (paling spesifik)**.

$$\text{Panjang Prefix Terpanjang} \iff \text{Subnet Mask Paling Spesifik (Contoh: /26 lebih diprioritaskan daripada /24 atau /18)}$$

Jika tidak ditemukan rute spesifik yang cocok, paket akan diarahkan ke **Default Route / Gateway** (`0.0.0.0/0`).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Layanan Jaringan End-to-End dan Arsitektur Protokol Transport|Sebelumnya: 2. Layanan End-to-End]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Arsitektur Router: IP Forwarding (Data Plane) vs Routing (Control Plane)|Selanjutnya: 4. Arsitektur Router]]

---

## 4. Arsitektur Router: IP Forwarding (Data Plane) vs Routing (Control Plane)

Dalam arsitektur perutean paket IP modern, terdapat pemisahan tegas antara dua fungsi utama router:

```mermaid
flowchart TD
    subgraph ControlPlane["Control Plane (User-Level Process)"]
        RA["<b>Routing Algorithm</b><br/>Menghitung topologi, bertukar informasi rute via protokol (OSPF, BGP, RIP)"]
    end
    subgraph DataPlane["Data Plane (OS Kernel / Hardware ASIC)"]
        RT["<b>Routing / Forwarding Table</b>"]
        IPF["<b>IP Forwarding</b><br/>Menerima paket di antarmuka input -> Cocokkan alamat -> Teruskan ke antarmuka output"]
    end
    RA -->|Membangun & Memperbarui| RT
    RT -->|Mengatur Keputusan Arah| IPF
```

1. **IP Forwarding (Data Plane):**
   - **Tugas:** Memindahkan paket dari antarmuka input (*input interface*) ke antarmuka output (*output interface*) yang sesuai pada router lokal.
   - **Lokasi Eksekusi:** Berjalan di dalam **OS Kernel** atau perangkat keras switching khusus (*hardware ASICs/TCAM*) untuk mencapai performa jutaan paket per detik (*wire-speed*).
   - **Sifat Operasi:** Beroperasi atas dasar **hop-by-hop**. Tidak ada satu pun router yang perlu mengetahui rute lengkap dari ujung ke ujung; router hanya bertugas membawa paket satu lompatan (*hop*) lebih dekat ke tujuannya.
2. **Routing Algorithm (Control Plane):**
   - **Tugas:** Menentukan jalur terpendek atau paling optimal secara keseluruhan melintasi jaringan dan membangun tabel routing (*routing table setup*).
   - **Lokasi Eksekusi:** Berjalan sebagai **proses pada tingkat pengguna (*user-level process / daemon*)** seperti proses `routed` atau `ospfd`.

---

### 4.2 Analisis Topologi Forwarding Datagram

![[kdjk-p8-datagram-forwarding-topology-04.png]]

> [!NOTE] Analisis Teknis Gambar 4: Topologi Jaringan dan Tabel Forwarding Hop-by-Hop
> - **Topologi Jaringan:** Terdiri dari 6 node: $A, B, C, D, E, X$.
> - **Tabel Forwarding Mandiri:** Setiap node memiliki tabel independen yang hanya memetakan kolom `TO` (Host Tujuan) ke kolom `NEXT HOP` (Lompatan Berikutnya):
>   - Pada Node $A$: Untuk menuju tujuan $B$, diteruskan ke *next hop* $B$; menuju $C$ via $C$; menuju $D$ via $C$; menuju $X$ via $C$.
>   - Pada Node $B$: Menuju $A$ via $A$; menuju $C$ via $D$; menuju $D$ via $D$; menuju $E$ via $E$; menuju $X$ via $D$.
>   - Pada Node $C$: Menuju $A$ via $A$; menuju $B$ via $D$; menuju $D$ via $D$; menuju $E$ via $D$; menuju $X$ via $X$.
> - **Prinsip Kunci:** Node $A$ tidak perlu tahu bahwa untuk mencapai $D$ jalurnya adalah $A \rightarrow C \rightarrow D$. Node $A$ cukup mengetahui bahwa untuk menuju $D$, paket harus diserahkan ke tetangga langsungnya yaitu $C$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Pengalamatan CIDR dan Skema Perutean Hierarki|Sebelumnya: 3. Pengalamatan CIDR]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Konsep Autonomous System (AS) dan Skala Perutean Global|Selanjutnya: 5. Autonomous System]]

---

## 5. Konsep Autonomous System (AS) dan Skala Perutean Global

Internet tersusun atas ribuan jaringan independen yang dihubungkan bersama. Suatu wilayah jaringan yang berada di bawah kendali administratif tunggal dan menerapkan kebijakan perutean yang seragam disebut sebagai **Autonomous System (AS)**.

- **Nomor Registrasi Unik (ASN):** Setiap AS di dunia memiliki nomor unik (*Autonomous System Number*).  
  *Contoh Riil:* **Jaringan Kampus Institut Pertanian Bogor (IPB)** memiliki nomor registrasi resmi **`ASN IPB = 17553`**.

![[kdjk-p8-autonomous-system-topology-05.png]]

> [!NOTE] Analisis Teknis Gambar 5: Struktur Hirarkis Autonomous System
> - Diagram menampilkan dua wilayah otonom terpisah: **Autonomous System 1** dan **Autonomous System 2**.
> - Di dalam masing-masing AS, terdapat beberapa segmen jaringan fisik (Ethernet) yang dihubungkan oleh router-router internal.
> - Komunikasi antar kedua AS dijembatani oleh *border/gateway router* khusus yang menjalankan protokol pertukaran rute eksternal.

---

### 5.1 Perbedaan Intra-Domain vs. Inter-Domain Routing

| Karakteristik | Intra-Domain Routing (Interior / IGP) | Inter-Domain Routing (Exterior / EGP) |
| :--- | :--- | :--- |
| **Ruang Lingkup Operasi** | Perutean di dalam batas **satu** Autonomous System yang sama. | Perutean **antar** Autonomous System yang berbeda di seluruh Internet global. |
| **Visibilitas Internet** | Mengabaikan kondisi dan rute jaringan di luar batas AS-nya. | Mengasumsikan Internet sebagai kumpulan interkoneksi graf antarsimpul AS. |
| **Fokus Optimasi** | Efisiensi teknis murni (mencari rute dengan *metric cost*, penundaan terendah, atau *hop* minimum). | Kebijakan politik dan komersial (*policy-based routing*, perjanjian transit/peering antar-ISP). |
| **Protokol Standar** | - **RIP** (*Routing Information Protocol* - sederhana, lama)<br>- **OSPF** (*Open Shortest Path First* - modern, berbasis Link State)<br>- **IS-IS** (*Intermediate System to Intermediate System*) | - **EGP** (*Exterior Gateway Protocol* - protokol generasi pertama, sudah usang)<br>- **BGP / BGP-4** (*Border Gateway Protocol* - standar de facto Internet modern) |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Arsitektur Router: IP Forwarding (Data Plane) vs Routing (Control Plane)|Sebelumnya: 4. Arsitektur Router]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Algoritma Perutean Jalur Terpendek 1: Link-State Routing (Dijkstra)|Selanjutnya: 6. Link-State (Dijkstra)]]

---

## 6. Algoritma Perutean Jalur Terpendek 1: Link-State Routing (Dijkstra)

Algoritma *Link-State* bekerja dengan prinsip transparansi penuh: **setiap router di dalam jaringan memiliki peta topologi lengkap yang identik dari seluruh jaringan**.

### 6.1 Siklus Operasi Link-State Protocol
1. **Pemberitahuan Tetangga:** Setiap router secara periodik mendeteksi router tetangga langsungnya dan mengukur nilai biaya (*cost/delay*) menuju tetangga tersebut.
2. **Penyebaran LSA (*Flooding*):** Informasi status tautan tersebut dikemas ke dalam paket **LSA (Link State Advertisement)** dan disebarkan ke seluruh router di dalam jaringan menggunakan teknik **flooding**.
3. **Penyusunan Basis Data:** Setiap router menghimpun seluruh LSA yang diterima ke dalam sebuah basis data topologi lokal bernama **Link State Database (LSDB)**.
4. **Kalkulasi Rute:** Menggunakan LSDB yang lengkap, setiap router menjalankan **Algoritma Dijkstra** secara independen untuk menghitung pohon lintasan terpendek (*shortest path tree*) dengan dirinya sendiri sebagai akar (*source*), menghasilkan entri pada tabel perutean IP (*IP Routing Table*).

![[kdjk-p8-link-state-operation-06.png]]

> [!NOTE] Analisis Teknis Gambar 6: Rantai Pemrosesan Protokol Link-State
> Alur data bergerak dari kiri ke kanan:  
> Paket LSA yang diterima (*Received LSAs*) dimasukkan ke dalam basis data topologi (*Link State Database*) sembari diflooding ulang ke antarmuka lain (*LSAs flooded to other interfaces*). Selanjutnya, algoritma Dijkstra (*Dijkstra's Algorithm*) memproses data LSDB tersebut untuk mengkalkulasi jalur biaya terendah dan memetakan hasilnya ke dalam tabel perutean (*IP Routing Table*).

---

### 6.2 Notasi dan Mekanisme Formal Algoritma Dijkstra

- $c(i, j)$ : Biaya tautan (*link cost*) langsung dari simpul $i$ ke simpul $j$. Jika $i$ dan $j$ bukan tetangga langsung, maka $c(i, j) = \infty$.
- $D(v)$ : Akumulasi biaya lintasan terpendek saat ini dari simpul sumber (*source* $A$) menuju simpul tujuan $v$.
- $p(v)$ : Simpul pendahulu (*predecessor*) dari $v$ sepanjang lintasan terpendek saat ini.
- $N'$ : Himpunan simpul yang jalur biaya terendahnya dari sumber telah diketahui secara pasti dan permanen.

#### Persamaan Relaksasi Dijkstra
Pada setiap langkah iterasi, setelah memilih simpul $w \notin N'$ yang memiliki nilai $D(w)$ minimum, simpul $w$ dimasukkan ke dalam himpunan $N'$, lalu seluruh tetangga $v$ dari $w$ ($v \notin N'$) diperbarui nilainya menggunakan aturan relaksasi:

$$D(v) = \min\Big( D(v), \; D(w) + c(w, v) \Big)$$

---

### 6.3 Tracing Komprehensif Algoritma Dijkstra (Graf 6 Simpul)

![[kdjk-p8-dijkstra-graph-and-table-07.png]]

> [!NOTE] Analisis Teknis Gambar 7: Graf Jaringan Uji dan Tabel Penelusuran Dijkstra
> - **Topologi Graf:** Terdiri dari 6 simpul ($A, B, C, D, E, F$) dengan bobot biaya tautan:  
>   $c(A,B)=2, c(A,D)=1, c(B,C)=3, c(B,D)=2, c(C,E)=1, c(C,F)=5, c(D,E)=1, c(E,F)=2$.
> - **Simpul Sumber (*Source*):** Simpul $A$.

#### Tabel Penelusuran Langkah demi Langkah (Step-by-Step Trace Table)

| Step | Himpunan $N'$ | $D(B), p(B)$ | $D(C), p(C)$ | $D(D), p(D)$ | $D(E), p(E)$ | $D(F), p(F)$ | Simpul Terpilih (Min $D(w)$) |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Inisialisasi (0)** | $\{A\}$ | $2, A$ | $5, A$ *(via rute tak langsung / direct non-existent set to inf or edge)* $\rightarrow \infty$ | **$1, A$** | $\infty$ | $\infty$ | Pilih simpul **$D$** ($D(D) = 1$) |
| **1** | $\{A, D\}$ | $2, A$ | $\min(\infty, 1 + c(D,C)) = 4, D$ *(via rute $D \to E \to C$ or intermediate)* | $1, A$ | **$2, D$** ($1 + 1$) | $\infty$ | Pilih simpul **$E$** atau $B$ ($D(E) = 2, D(B) = 2$) |
| **2** | $\{A, D, E\}$ | **$2, A$** | $\min(4, 2 + c(E,C)) = 3, E$ ($2 + 1$) | $1, A$ | $2, D$ | $4, E$ ($2 + 2$) | Pilih simpul **$B$** ($D(B) = 2$) |
| **3** | $\{A, D, E, B\}$ | $2, A$ | **$3, E$** | $1, A$ | $2, D$ | $4, E$ | Pilih simpul **$C$** ($D(C) = 3$) |
| **4** | $\{A, D, E, B, C\}$ | $2, A$ | $3, E$ | $1, A$ | $2, D$ | **$4, E$** | Pilih simpul **$F$** ($D(F) = 4$) |
| **5 (Selesai)** | $\{A, D, E, B, C, F\}$ | $2, A$ | $3, E$ | $1, A$ | $2, D$ | $4, E$ | Seluruh simpul telah masuk ke $N'$ |

*Hasil Rute Terpendek dari Simpul A:*
- Menuju $D$: Biaya = $1$ (Lintasan: $A \to D$)
- Menuju $B$: Biaya = $2$ (Lintasan: $A \to B$)
- Menuju $E$: Biaya = $2$ (Lintasan: $A \to D \to E$)
- Menuju $C$: Biaya = $3$ (Lintasan: $A \to D \to E \to C$)
- Menuju $F$: Biaya = $4$ (Lintasan: $A \to D \to E \to F$)

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Konsep Autonomous System (AS) dan Skala Perutean Global|Sebelumnya: 5. Autonomous System]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Algoritma Perutean Jalur Terpendek 2: Distance Vector Routing (Bellman-Ford)|Selanjutnya: 7. Distance Vector (Bellman-Ford)]]

---

## 7. Algoritma Perutean Jalur Terpendek 2: Distance Vector Routing (Bellman-Ford)

Berbeda dengan Link State yang bersifat terpusat (*centralized knowledge*), algoritma **Distance Vector** bersifat **terdistribusi (*distributed*)**, **iteratif (*iterative*)**, dan **asinkron (*asynchronous*)**.

### 7.1 Karakteristik Operasional Distance Vector
- **Pengetahuan Terbatas (*Local View*):** Setiap simpul hanya mengetahui biaya tautan ke tetangga-tetangga langsungnya (*directly-attached neighbors*).
- **Pertukaran Informasi Periodik:** Secara berkala, setiap simpul mengirimkan salinan vektor estimasi jaraknya (*distance vector*) hanya kepada tetangga-tetangga langsungnya.
- **Konvergensi Bertahap:** Melalui pertukaran berkala ini, nilai estimasi diperbarui berulang kali hingga seluruh tabel perutean mencapai kondisi stabil (*converged*).

---

### 7.2 Persamaan Matematis Bellman-Ford

Struktur data tabel jarak pada simpul $X$ didefinisikan sebagai $D^X(Y, Z)$, yang menyatakan biaya dari simpul $X$ menuju simpul tujuan $Y$, jika menggunakan tetangga $Z$ sebagai lompatan pertama (*next hop*).

Nilai ini dikalkulasikan menggunakan **Persamaan Bellman-Ford**:

$$D^X(Y, Z) = c(X, Z) + \min_w \left\{ D^Z(Y, w) \right\}$$

*Keterangan Variabel:*
- $D^X(Y, Z)$ : Estimasi biaya dari simpul $X$ menuju tujuan $Y$ melalui tetangga $Z$.
- $c(X, Z)$ : Biaya langsung (*direct link cost*) dari simpul $X$ ke tetangga langsung $Z$.
- $\min_w \left\{ D^Z(Y, w) \right\}$ : Biaya termurah dari tetangga $Z$ menuju tujuan $Y$, dihitung atas seluruh tetangga $w$ milik simpul $Z$.

Setelah menghitung biaya melalui seluruh kemungkinan tetangga $Z$, rute terbaik dari $X$ menuju $Y$ adalah nilai minimumnya:
$$D^X(Y) = \min_Z \left\{ D^X(Y, Z) \right\}$$

---

### 7.3 Tracing Distance Vector pada Topologi Tiga Simpul ($X, Y, Z$)

![[kdjk-p8-distance-vector-3node-example-08.png]]

> [!NOTE] Analisis Teknis Gambar 8: Pembentukan dan Pembaruan Distance Table 3 Simpul
> - **Topologi Segitiga:** 3 simpul: $X, Y, Z$ dengan biaya langsung:  
>   $c(X, Y) = 2, \quad c(Y, Z) = 1, \quad c(X, Z) = 7$.
> - **Kalkulasi Jalur Alternatif pada Simpul $X$:**
>   - Menuju tujuan $Y$ lewat tetangga $Z$:  
>     $$D^X(Y, Z) = c(X, Z) + \min_w \{D^Z(Y, w)\} = 7 + 1 = 8$$
>   - Menuju tujuan $Z$ lewat tetangga $Y$:  
>     $$D^X(Z, Y) = c(X, Y) + \min_w \{D^Y(Z, w)\} = 2 + 1 = 3$$
> - **Keputusan Routing pada Simpul $X$:**
>   - Untuk menuju $Y$: Biaya langsung via $Y$ adalah $2$, sedangkan via $Z$ adalah $8$. $\implies$ **Pilih rute langsung ke $Y$ dengan biaya $2$**.
>   - Untuk menuju $Z$: Biaya langsung via $Z$ adalah $7$, sedangkan via $Y$ adalah $3$. $\implies$ **Pilih rute melalui tetangga $Y$ dengan biaya $3$** (mereduksi biaya dari $7$ menjadi $3$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Algoritma Perutean Jalur Terpendek 1: Link-State Routing (Dijkstra)|Sebelumnya: 6. Link-State (Dijkstra)]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#8. Analisis Perbandingan Menyeluruh: Link State vs. Distance Vector|Selanjutnya: 8. Komparasi LS vs DV]]

---

## 8. Analisis Perbandingan Menyeluruh: Link State vs. Distance Vector

| Aspek Penilaian | Link State (OSPF / IS-IS) | Distance Vector (RIP / IGRP) |
| :--- | :--- | :--- |
| **Pengetahuan Topologi** | **Global.** Setiap simpul mengetahui peta topologi lengkap dan seluruh bobot tautan di jaringan. | **Lokal.** Simpul hanya mengetahui biaya tautan ke tetangga langsung dan vektor jarak tetangga. |
| **Metode Penyebaran Informasi** | Menggunakan mekanisme **flooding LSA** ke seluruh simpul dalam jaringan (*global broadcast*). | Hanya bertukar pesan vektor jarak dengan **tetangga langsung** (*neighbor exchange*). |
| **Kecepatan Konvergensi** | **Cepat.** Ketika terjadi perubahan status tautan, informasi segera diflooding dan rute langsung dihitung ulang. | **Lambat.** Memerlukan propagasi bertingkat hop-by-hop. Berisiko mengalami *routing loops* dan fenomena *count-to-infinity*. |
| **Ketahanan terhadap Kegagalan Simpul** | **Tinggi (*Robust*).** Kerusakan kalkulasi pada satu simpul tidak merusak LSDB simpul lain karena simpul menghitung rute secara independen. | **Rendah.** Jika satu simpul menyebarkan vektor jarak yang salah/korup, kesalahan tersebut akan menular ke seluruh jaringan. |
| **Kebutuhan Memori & CPU** | Lebih tinggi (membutuhkan memori untuk menyimpan LSDB dan CPU untuk kalkulasi Dijkstra). | Sangat rendah (tabel routing ringkas dan komputasi sederhana). |

---

### 8.1 Analogi Geografis di Kota Bogor

Untuk mempermudah pemahaman intuitif perbedaan kedua algoritma, pertimbangkan analogi perjalanan dari **Kampus IPB Dramaga ke Kampus IPB Baranangsiang**:

```mermaid
flowchart TD
    subgraph DV["Analogi Distance Vector: Bertanya Arah"]
        A1["Keluar gerbang Dramaga"] --> B1["Tanya warga di simpang: 'Mau ke Baranangsiang belok mana?'"]
        B1 --> C1["Diberi tahu: 'Belok kiri ke arah Bubulak'"]
        C1 --> D1["Jika Terminal Bubulak tiba-tiba ditutup, pengemudi bingung & tersesat sampai ada info baru!"]
    end
    subgraph LS["Analogi Link State: Membawa Peta Lengkap (Google Maps)"]
        A2["Membawa peta topologi lengkap seluruh jalan Kota Bogor di dalam mobil"]
        A2 --> B2["Mengetahui seluruh rute alternatif: via Laladon, Yasmin, Sempar, BTM"]
        B2 --> C2["Jika Terminal Bubulak ditutup, pengemudi langsung menghitung rute baru seketika via Laladon!"]
    end
```

> [!navigasi] Navigasi Subbab
> ⬅️ [[#7. Algoritma Perutean Jalur Terpendek 2: Distance Vector Routing (Bellman-Ford)|Sebelumnya: 7. Distance Vector]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kdjk/p8

Apa perbedaan fundamental antara Circuit Switching dan Packet Switching terkait pengalokasian saluran komunikasi?::Circuit Switching membangun saluran khusus (*dedicated channel*) selama durasi komunikasi, sedangkan Packet Switching tidak memerlukan saluran khusus dan mengirimkan data secara dinamis melalui kanal mana pun yang tersedia.

Sebutkan dua jenis jaringan pertukaran paket (*packet-switched networks*) beserta contoh protokolnya!::1. Datagram Network (contoh: Protokol IP pada Internet); 2. Virtual Circuit Network (contoh: ATM, Frame Relay, X.25).

Pada transfer data sekuensial yang berkesinambungan, dua isu krusial apa yang wajib ditangani selain keutuhan paket?::Penerimaan blok dalam urutan yang benar (*right sequence*) dan menjaga kestabilan hubungan temporal antarpaket (*unimpaired temporal relation / low jitter*).

Mengapa pada layanan nir-koneksi (*connectionless*) fungsi error control, sequencing, dan flow control dibebankan ke transport layer end-system?::Karena lapisan jaringan (*network layer*) bekerja secara sederhana tanpa fase setup dan tidak memelihara status koneksi (*stateless*), sehingga keandalan harus dijamin oleh sistem ujung.

Apa yang dimaksud dengan aturan *Longest Prefix Match* (LPM) dalam pencarian tabel perutean IP?::Prinsip di mana router memilih entri rute yang memiliki subnet mask paling panjang/spesifik ketika sebuah alamat IP tujuan cocok dengan lebih dari satu entri pada tabel routing.

Jelaskan pemisahan peran antara *IP Forwarding* dan *Routing Algorithm* pada sebuah router!::IP Forwarding berjalan di OS kernel/hardware (data plane) untuk meneruskan paket dari input ke output interface secara hop-by-hop; sedangkan Routing Algorithm berjalan di user space (control plane) untuk menghitung rute optimal dan membangun tabel routing.

Apakah router dalam jaringan datagram perlu mengetahui rute lengkap dari host sumber hingga host tujuan?::Tidak perlu; IP forwarding bekerja atas dasar *hop-by-hop*, di mana setiap router hanya bertanggung jawab meneruskan paket satu lompatan lebih dekat ke tujuan.

Apa definisi dari *Autonomous System* (AS) dalam arsitektur Internet dan sebutkan ASN resmi milik Kampus IPB?::Autonomous System adalah sekumpulan jaringan dan router di bawah kendali administratif tunggal yang menerapkan kebijakan routing seragam; ASN resmi Kampus IPB adalah 17553.

Apa perbedaan antara protokol perutean IGP (*Interior Gateway Protocol*) dan EGP (*Exterior Gateway Protocol*)?::IGP digunakan untuk perutean di dalam satu Autonomous System (contoh: RIP, OSPF), sedangkan EGP digunakan untuk perutean antar Autonomous System yang berbeda di Internet (contoh: BGP-4).

Bagaimana cara protokol perutean *Link-State* menyebarkan informasi status tautan ke seluruh jaringan?::Menggunakan mekanisme *flooding*, di mana paket LSA (Link State Advertisement) dipancarkan ke seluruh router sehingga semua simpul memiliki salinan basis data topologi (*LSDB*) yang identik.

Algoritma apa yang digunakan oleh protokol Link-State untuk menghitung jalur terpendek dari LSDB?::Algoritma Dijkstra (*Shortest Path Algorithm*).

Tuliskan rumus Persamaan Bellman-Ford yang digunakan dalam algoritma Distance Vector!::$D^X(Y, Z) = c(X, Z) + \min_w \{D^Z(Y, w)\}$, yang menyatakan biaya dari simpul $X$ ke $Y$ via tetangga $Z$ adalah biaya langsung $c(X, Z)$ ditambah estimasi biaya termurah dari $Z$ ke $Y$.

Sebutkan tiga sifat operasional utama dari algoritma perutean Distance Vector!::1. Terdistribusi (*distributed*); 2. Asinkron (*asynchronous*); 3. Iteratif (*iterative*).

Dalam analogi lalu lintas Kota Bogor, protokol ==Link-State== diibaratkan seperti pengemudi yang membawa peta jalan lengkap dan dapat menghitung ulang rute seketika saat jalan ditutup, sedangkan protokol ==Distance Vector== diibaratkan seperti pengemudi yang hanya bertanya arah belokan pada warga di setiap persimpangan jalan.

Ketika sebuah node mengalami kegagalan pada jaringan Distance Vector, fenomena lambatnya konvergensi pembaruan rute dapat memicu terjadinya masalah ==count-to-infinity / routing loops==.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#8. Analisis Perbandingan Menyeluruh: Link State vs. Distance Vector|Sebelumnya: 8. Komparasi LS vs DV]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual - Karakteristik Jaringan Datagram)
Dalam jaringan komunikasi pertukaran paket (*packet-switched*), setiap datagram IP yang dikirimkan oleh host sumber dapat menempuh rute fisik yang berbeda-beda untuk mencapai host tujuan yang sama. Karakteristik ini merepresentasikan sifat dari...
A. *Virtual circuit network*  
B. *Circuit-switched network*  
C. *Datagram network*  
D. *Connection-oriented stream service*

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** C. *Datagram network*  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Pada *datagram network* (seperti Internet Protocol / IP), setiap paket diperlakukan sebagai entitas mandiri yang memuat alamat IP tujuan lengkap di dalam header-nya. Setiap router membuat keputusan *forwarding* secara independen berdasarkan kondisi tabel routing saat itu. Akibatnya, paket-paket dari aliran pesan yang sama dapat menempuh rute yang berlainan tergantung fluktuasi kepadatan tautan (*dynamic multipath routing*).
> 
> **Analisis Jebakan & Opsi Lain:**  
> - Opsi A keliru karena pada *virtual circuit* (seperti ATM/X.25), seluruh paket wajib mengikuti jalur sirkuit logis yang sama yang telah dibangun pada fase setup.
> - Opsi B keliru karena *circuit switching* mengunci satu kanal fisik tunggal untuk seluruh sesi komunikasi.
> - Opsi D keliru karena merupakan karakteristik layanan transport berorientasi koneksi (seperti TCP stream), bukan tipe jaringan pertukaran paketnya.

---

### Soal 2 (Konseptual - Peran Autonomous System)
Institut Pertanian Bogor terdaftar di registri perutean Internet global dengan nomor **ASN 17553**. Hal ini menandakan bahwa jaringan kampus IPB beroperasi sebagai...
A. Sebuah penyedia layanan kabel fisik bawah laut (*Tier-1 Carrier*)  
B. Sebuah *Autonomous System* yang memiliki domain administratif dan kebijakan perutean mandiri  
C. Sebuah jaringan berbasis *Circuit Switching* murni  
D. Sub-jaringan lokal yang dilarang terhubung ke jaringan *Internet Backbone*

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** B. Sebuah *Autonomous System* yang memiliki domain administratif dan kebijakan perutean mandiri  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Autonomous System (AS) didefinisikan sebagai wilayah jaringan Internet yang dikelola di bawah satu administrasi teknis tunggal (dalam hal ini Tim IT IPB). ASN (Autonomous System Number) 17553 diberikan secara resmi oleh RIR (*Regional Internet Registry*, yaitu APNIC/IDNIC) agar router gerbang IPB dapat berkomunikasi dan bertukar rute dengan penyedia ISP lain di seluruh dunia menggunakan protokol BGP (*Border Gateway Protocol*).
> 
> **Analisis Jebakan & Opsi Lain:**  
> - Opsi A keliru karena ASN 17553 adalah *Enterprise / University AS*, bukan operator infrastruktur fisik Tier-1.
> - Opsi C keliru karena jaringan IPB sepenuhnya berbasis *packet switching* (TCP/IP).
> - Opsi D bertentangan dengan fakta bahwa ASN digunakan justru untuk interkoneksi global ke backbone Internet.

---

### Soal 3 (Konseptual - Taksonomi Protokol Perutean)
Diberikan empat protokol perutean berikut:
1. RIP (*Routing Information Protocol*)
2. OSPF (*Open Shortest Path First*)
3. BGP (*Border Gateway Protocol*)
4. IS-IS (*Intermediate System to Intermediate System*)

Pasangan protokol yang keduanya tergolong ke dalam kategori **Link-State Intra-Domain Routing Protocol (IGP)** adalah...
A. 1 dan 3  
B. 1 dan 2  
C. 2 dan 4  
D. 3 dan 4

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** C. 2 dan 4  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> - **OSPF** (Open Shortest Path First) dan **IS-IS** adalah dua protokol standar industri yang beroperasi di dalam satu AS (Intra-domain / IGP) dengan menerapkan prinsip algoritma **Link-State** (berbasis flooding LSA dan kalkulasi pohon Dijkstra).
> - RIP adalah protokol intra-domain (IGP) namun berbasis **Distance Vector**.
> - BGP adalah protokol **Inter-domain (EGP)** berbasis *Path Vector*.
> Maka pasangan protokol yang sama-sama *Link-State* dan *IGP* adalah 2 dan 4.

---

### Soal 4 (Konseptual - Perbandingan Arsitektur Router)
Pernyataan manakah di bawah ini yang mendeskripsikan secara tepat perbedaan arsitektural antara fungsi *IP Forwarding* dan fungsi *Routing Algorithm* pada sebuah router?
A. *IP Forwarding* dijalankan oleh proses *user-level*, sedangkan *Routing Algorithm* dieksekusi langsung oleh prosesor kartu jaringan (NIC).  
B. *IP Forwarding* bertugas memindahkan paket dari antarmuka input ke output pada OS kernel, sedangkan *Routing Algorithm* bertugas membangun tabel perutean melalui pertukaran informasi antar-router pada level pengguna.  
C. *IP Forwarding* menghitung lintasan terpendek menggunakan algoritma Dijkstra, sedangkan *Routing Algorithm* mencocokkan alamat IP tujuan.  
D. *IP Forwarding* hanya aktif pada protokol Link State, sedangkan *Routing Algorithm* hanya aktif pada protokol Distance Vector.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. *IP Forwarding* bertugas memindahkan paket dari antarmuka input ke output pada OS kernel, sedangkan *Routing Algorithm* bertugas membangun tabel perutean melalui pertukaran informasi antar-router pada level pengguna.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> - **Forwarding (Data Plane):** Aksi lokal hop-by-hop memindahkan datagram dari interface input ke interface output router berdasarkan isi tabel perutean. Wajib berjalan sangat cepat pada level kernel OS atau perangkat keras switching.
> - **Routing (Control Plane):** Aksi terdistribusi tingkat jaringan untuk menentukan rute menyeluruh dari sumber ke tujuan dengan menjalankan protokol perutean (daemon OSPF/RIP/BGP pada level pengguna / user space) yang kemudian mengupdate tabel perutean.

---

### Soal 5 (Hitungan - Algoritma Dijkstra Lintasan Terpendek)
Diberikan sebuah topologi jaringan dengan 5 simpul ($S, A, B, C, D$) dan bobot biaya tautan langsung sebagai berikut:
- $c(S, A) = 3, \quad c(S, B) = 5$
- $c(A, B) = 1, \quad c(A, C) = 6$
- $c(B, C) = 2, \quad c(B, D) = 7$
- $c(C, D) = 3$
- Tautan tak langsung bernilai $\infty$.

Gunakan Algoritma Dijkstra untuk menentukan akumulasi biaya lintasan terpendek $D(D)$ dan urutan simpul pada lintasan terpendek dari simpul sumber $S$ menuju simpul tujuan $D$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** Biaya minimum $D(D) = 9$, dengan lintasan terpendek: $S \to A \to B \to C \to D$.  
> 
> **Langkah Pengerjaan Bertahap (Dijkstra Execution):**  
> 1. **Inisialisasi (Step 0):**  
>    $N' = \{S\}$.  
>    $D(A) = 3$ (pendahulu: $S$), $D(B) = 5$ (pendahulu: $S$), $D(C) = \infty$, $D(D) = \infty$.  
>    Simpul non-$N'$ dengan nilai terkecil adalah $A$ ($D(A) = 3$).
> 2. **Step 1 (Tambah $A$ ke $N'$ $\implies N' = \{S, A\}$):**  
>    Perbarui tetangga $A$ yang belum di $N'$ ($B$ dan $C$):  
>    - $D(B) = \min(5, D(A) + c(A, B)) = \min(5, 3 + 1) = \mathbf{4}$ (pendahulu diperbarui: $A$).  
>    - $D(C) = \min(\infty, D(A) + c(A, C)) = \min(\infty, 3 + 6) = \mathbf{9}$ (pendahulu: $A$).  
>    Simpul non-$N'$ terkecil saat ini adalah $B$ ($D(B) = 4$).
> 3. **Step 2 (Tambah $B$ ke $N'$ $\implies N' = \{S, A, B\}$):**  
>    Perbarui tetangga $B$ yang belum di $N'$ ($C$ dan $D$):  
>    - $D(C) = \min(9, D(B) + c(B, C)) = \min(9, 4 + 2) = \mathbf{6}$ (pendahulu diperbarui: $B$).  
>    - $D(D) = \min(\infty, D(B) + c(B, D)) = \min(\infty, 4 + 7) = \mathbf{11}$ (pendahulu: $B$).  
>    Simpul non-$N'$ terkecil saat ini adalah $C$ ($D(C) = 6$).
> 4. **Step 3 (Tambah $C$ ke $N'$ $\implies N' = \{S, A, B, C\}$):**  
>    Perbarui tetangga $C$ yang belum di $N'$ ($D$):  
>    - $D(D) = \min(11, D(C) + c(C, D)) = \min(11, 6 + 3) = \mathbf{9}$ (pendahulu diperbarui: $C$).  
>    Simpul non-$N'$ terakhir adalah $D$ ($D(D) = 9$).
> 5. **Step 4 (Tambah $D$ ke $N'$):** Seluruh simpul telah masuk ke $N'$.  
>    Rekonstruksi lintasan dari tujuan $D$ mundur ke belakang:  
>    $D \leftarrow C \leftarrow B \leftarrow A \leftarrow S$.  
>    Total biaya lintasan = $3 + 1 + 2 + 3 = 9$.

---

### Soal 6 (Hitungan - Persamaan Bellman-Ford Distance Vector)
Pada simpul $X$, terdapat informasi biaya tautan langsung ke dua tetangganya: $c(X, A) = 4$ dan $c(X, B) = 2$.  
Simpul $X$ menerima vektor jarak (*distance vector*) terbaru dari $A$ dan $B$ menuju simpul tujuan $Y$:
- Vektor dari $A$: Jarak termurah dari $A$ ke $Y$ adalah $\min_w \{D^A(Y, w)\} = 5$.
- Vektor dari $B$: Jarak termurah dari $B$ ke $Y$ adalah $\min_w \{D^B(Y, w)\} = 8$.

Hitung nilai estimasi jarak $D^X(Y, A)$ dan $D^X(Y, B)$, lalu tentukan *next hop* dan biaya terbaik yang dipilih oleh simpul $X$ untuk menuju simpul $Y$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** $D^X(Y, A) = 9$ dan $D^X(Y, B) = 10$. Simpul $X$ memilih *next hop* melalui simpul $A$ dengan biaya total $9$.  
> 
> **Langkah Pengerjaan & Landasan Teori:**  
> Gunakan Persamaan Bellman-Ford: $D^X(Y, Z) = c(X, Z) + \min_w \{D^Z(Y, w)\}$
> 1. **Hitung biaya menuju tujuan $Y$ jika melalui tetangga $A$ ($Z = A$):**
>    $$D^X(Y, A) = c(X, A) + \min_w \{D^A(Y, w)\} = 4 + 5 = 9$$
> 2. **Hitung biaya menuju tujuan $Y$ jika melalui tetangga $B$ ($Z = B$):**
>    $$D^X(Y, B) = c(X, B) + \min_w \{D^B(Y, w)\} = 2 + 8 = 10$$
> 3. **Keputusan Perutean Simpul $X$:**
>    $$D^X(Y) = \min\big(D^X(Y, A), \; D^X(Y, B)\big) = \min(9, 10) = 9$$
>    Meskipun biaya fisik langsung ke $B$ lebih murah ($2 < 4$), jalur keseluruhan menuju $Y$ melalui $A$ lebih pendek ($9 < 10$). Maka entri tabel routing simpul $X$ untuk tujuan $Y$ adalah:  
>    `Destination: Y | Next Hop: A | Cost: 9`.

---

### Soal 7 (Hitungan - Longest Prefix Match CIDR)
Tabel perutean pada sebuah router inti memiliki 4 entri prefix berikut:
- **Entri 1:** `202.155.0.0/16` $\to$ Antarmuka `eth0`
- **Entri 2:** `202.155.32.0/19` $\to$ Antarmuka `eth1`
- **Entri 3:** `202.155.40.0/21` $\to$ Antarmuka `eth2`
- **Entri 4:** `0.0.0.0/0` (Default Gateway) $\to$ Antarmuka `eth3`

Jika router tersebut menerima paket dengan alamat IP tujuan **`202.155.45.130`**, tentukan antarmuka manakah yang dipilih oleh router untuk meneruskan paket tersebut berdasarkan aturan *Longest Prefix Match* (LPM)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:** Paket diteruskan melalui antarmuka **`eth2`** (karena cocok dengan Entri 3 dengan prefix terpanjang `/21`).  
> 
> **Langkah Pengerjaan Bertahap:**  
> Konversikan oktet ke-3 dari alamat tujuan ($45$) ke dalam biner 8-bit:
> $$45_{10} = 00101101_2$$
> Uji kecocokan prefix dari mask terpanjang ke terpendek:
> 1. **Uji Entri 3 (`202.155.40.0/21`):**  
>    Prefix `/21` berarti 16 bit pertama cocok (`202.155`), dan $21 - 16 = 5$ bit pertama pada oktet ke-3 harus cocok dengan basis $40_{10}$.  
>    - $40_{10} = \mathbf{00101}000_2$ (5 bit pertama: $\mathbf{00101}$).  
>    - Alamat tujuan $45_{10} = \mathbf{00101}101_2$ (5 bit pertama: $\mathbf{00101}$).  
>    $\implies$ **COCOK!** Rentang IP subnet ini adalah `202.155.40.0` s.d. `202.155.47.255`. Karena $45$ berada dalam rentang $[40, 47]$, entri ini valid dengan panjang prefix **21 bit**.
> 2. **Uji Entri 2 (`202.155.32.0/19`):**  
>    Prefix `/19` membutuhkan 3 bit pertama pada oktet ke-3 cocok dengan $32_{10} = \mathbf{001}00000_2$.  
>    - Alamat tujuan $45_{10} = \mathbf{001}01101_2$ (3 bit pertama: $\mathbf{001}$).  
>    $\implies$ **COCOK**, namun panjang prefix hanya **19 bit**.
> 3. **Uji Entri 1 (`202.155.0.0/16`):**  
>    $\implies$ **COCOK**, namun panjang prefix hanya **16 bit**.
> 
> **Keputusan LPM:** Router memilih entri dengan prefix terpanjang yang cocok, yaitu `/21` (Entri 3). Maka paket diteruskan ke antarmuka **`eth2`**.

---

### Soal 8 (Hitungan - Fenomena Count-to-Infinity pada Distance Vector)
Diberikan topologi garis sederhana dengan tiga simpul: $A \xleftrightarrow{c=1} B \xleftrightarrow{c=1} C$.  
Pada kondisi stabil (*converged*), simpul $B$ mencatat jarak ke $A$ adalah $1$ (via $A$), dan simpul $C$ mencatat jarak ke $A$ adalah $2$ (via $B$).  
Tiba-tiba tautan fisik antara $A$ dan $B$ terputus ($c(A, B) = \infty$).  
1. Berapakah nilai estimasi jarak ke $A$ yang dihitung oleh $B$ pada putaran update pertama jika tidak ada mekanisme pencegahan loop?
2. Jelaskan mengapa fenomena *count-to-infinity* terjadi pada skenario tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Pada update pertama, simpul $B$ menghitung jarak ke $A$ sebesar $3$ (melalui tetangga $C$).  
> 
> **Langkah Pengerjaan & Analisis Fenomena:**  
> 1. Ketika tautan $A-B$ putus ($c(A, B) = \infty$), simpul $B$ mencari rute alternatif ke $A$ melalui satu-satunya tetangga yang tersisa, yaitu $C$.
> 2. Simpul $B$ memeriksa nilai vektor jarak terakhir dari $C$, di mana $C$ melaporkan bahwa jaraknya ke $A$ adalah $2$ ($D^C(A) = 2$).
> 3. Simpul $B$ tidak mengetahui bahwa rute milik $C$ tersebut sebenarnya melewati simpul $B$ sendiri. Maka $B$ menerapkan rumus:
>    $$D^B(A, C) = c(B, C) + D^C(A) = 1 + 2 = 3$$
> 4. Pada putaran berikutnya, $B$ mengirimkan vektor $D^B(A) = 3$ ke $C$. Simpul $C$ memperbarui nilainya menjadi $D^C(A) = 1 + 3 = 4$.
> 5. Nilai jarak ini akan terus memantul bolak-balik ($3, 4, 5, 6, \dots$) bertambah satu demi satu hingga mencapai batas tak hingga ($\infty$, pada protokol RIP dibatasi nilai $16$). Inilah yang disebut fenomena **count-to-infinity** akibat ketiadaan informasi topologi global pada algoritma Distance Vector.

---

### Soal 9 (Evaluasi Desain - Pemilihan Protokol Jaringan Kampus Berskala Besar)
Sebuah perguruan tinggi memiliki kampus terpadu dengan 40 gedung perkuliahan, 150 buah router, serta tautan serat optik berkecepatan tinggi dengan kebutuhan rekonvergensi instan saat terjadi pemutusan kabel bawah tanah. Tim administrator jaringan mempertimbangkan dua opsi protokol IGP:
- **Opsi A:** Mengimplementasikan protokol RIPv2 (Distance Vector).
- **Opsi B:** Mengimplementasikan protokol OSPF (Link State) dengan pembagian area berhierarki (*multi-area OSPF*).

Lakukan evaluasi teknis dan tentukan opsi mana yang wajib dipilih berdasarkan skalabilitas, batas lompatan (*hop count*), dan kecepatan pemulihan jaringan!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:** Opsi B (OSPF) mutlak dipilih.  
> 
> **Analisis Evaluasi Teknis & Trade-off:**  
> 1. **Batasan Skalabilitas (*Hop Count Limit*):**  
>    - RIPv2 memiliki batas maksimal $15$ hop ($16 = \text{unreachable}$). Pada jaringan kampus besar dengan 40 gedung dan 150 router, diameter jaringan dapat dengan mudah melebihi 15 hop, sehingga gedung-gedung yang jauh tidak akan dapat dijangkau oleh RIPv2.
>    - OSPF tidak memiliki batasan hop count; rute dihitung berdasarkan metrik bobot (*cost*) berbasis *bandwidth*.
> 2. **Kecepatan Konvergensi (*Convergence Time*):**  
>    - RIPv2 mengirimkan update secara periodik (setiap 30 detik). Ketika serat optik putus, pemulihan rute memerlukan waktu beberapa menit dan rentan mengalami *routing loop*.
>    - OSPF segera memancarkan *Triggered LSA flooding* seketika setelah antarmuka mendeteksi sinyal *carrier loss*, memungkinkan seluruh jaringan berkonvergensi kembali dalam hitungan milidetik.
> 3. **Hierarki & Pemakaian Sumber Daya:**  
>    OSPF mendukung segmentasi area (*Backbone Area 0* dan *Non-backbone Areas*), yang melokalisasi banjir LSA di dalam masing-masing gedung sehingga tidak membebani memori router di gedung lain.

---

### Soal 10 (Evaluasi Desain - BGP Peering dan Kebijakan Inter-Domain)
Dua buah Internet Service Provider komersial (ISP Alpha dan ISP Beta) ingin saling menghubungkan jaringan mereka. ISP Alpha tidak ingin trafik dari pelanggan ISP Beta menggunakan infrastruktur jaringan milik ISP Alpha untuk menuju ke Internet bebas tanpa membayar (*no transit traffic*), namun mengizinkan pertukaran trafik langsung antarpelanggan kedua ISP (*peering only*).
Evaluasi mengapa protokol OSPF tidak dapat digunakan untuk kebutuhan ini, dan jelaskan bagaimana BGP memenuhi kebutuhan kebijakan tersebut!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:** OSPF tidak mendukung perutean berbasis kebijakan (*policy-based routing*), sedangkan BGP dirancang khusus dengan atribut filter rute antar-AS.  
> 
> **Langkah Pengerjaan & Analisis Kebijakan:**  
> 1. **Kelemahan OSPF pada Level Antar-Domain:**  
>    OSPF adalah protokol Link-State yang membagikan seluruh informasi topologi ke semua simpul tanpa filter. Begitu dua jaringan digabung dengan OSPF, seluruh router akan menghitung rute murni berdasarkan lintasan biaya terpendek matematis (*shortest path*). ISP Alpha tidak memiliki mekanisme untuk mencegah paket ISP Beta melintasi jaringannya jika rute melalui Alpha lebih pendek.
> 2. **Keunggulan BGP (*Policy-Based Routing*):**  
>    - BGP beroperasi antar-AS independen. BGP tidak membagikan topologi fisik internal, melainkan hanya mengumumkan daftar jangkauan alamat (*reachability advertisements*) beserta atribut jalur (*AS-Path*).
>    - Untuk menerapkan aturan *peering only*, ISP Alpha cukup mengonfigurasi filter BGP: **Alpha hanya mengumumkan rute milik pelanggannya sendiri kepada Beta, dan menolak mengumumkan rute Internet global kepada Beta**. Dengan demikian, router milik Beta tidak akan pernah mengarahkan trafik Internet luar melintasi jaringan Alpha.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P8: Packet-Switching Networks & Routing Algorithms</b>"]

    Root --> B1["<b>1. Paradigma Switching & Layanan Jaringan</b>"]
    Root --> B2["<b>2. Arsitektur Router & Pengalamatan CIDR</b>"]
    Root --> B3["<b>3. Konsep Skala Global: Autonomous System</b>"]
    Root --> B4["<b>4. Algoritma Perutean Jalur Terpendek</b>"]

    %% Cabang 1: Paradigma & Layanan
    B1 --> B1_1["<b>Circuit vs Packet Switching</b><br/>- Circuit: Saluran khusus, monopoli bandwidth, setup/teardown<br/>- Packet: Statistical multiplexing, dinamis, tanpa kanal khusus<br/>- Kategori paket: Datagram (IP) vs Virtual Circuit (ATM)"]
    B1 --> B1_2["<b>Layanan Transport End-to-End</b><br/>- Connectionless: Sederhana, kirim kapan saja, kontrol di transport host<br/>- Connection-oriented: Setup/transfer/release, jaminan urutan & QoS"]

    %% Cabang 2: Arsitektur Router & CIDR
    B2 --> B2_1["<b>Pemisahan Peran Router</b><br/>- IP Forwarding (Data Plane): OS kernel, aksi lokal hop-by-hop<br/>- Routing Algorithm (Control Plane): User daemon, hitung rute global"]
    B2 --> B2_2["<b>Agregasi CIDR & Aturan LPM</b><br/>- Skema hierarki menyusutkan ukuran tabel routing backbone<br/>- Longest Prefix Match: Router wajib memilih subnet mask paling spesifik"]

    %% Cabang 3: Autonomous System
    B3 --> B3_1["<b>Definisi AS & Domain Tunggal</b><br/>- Wilayah Internet di bawah kendali administratif seragam<br/>- Identifikasi resmi unik: Contoh ASN Kampus IPB = 17553"]
    B3 --> B3_2["<b>Intra-domain vs Inter-domain</b><br/>- IGP (Intra-AS): Fokus efisiensi teknis (RIP, OSPF, IS-IS)<br/>- EGP (Inter-AS): Fokus kebijakan komersial & peering (BGP-4)"]

    %% Cabang 4: Algoritma Perutean
    B4 --> B4_1["<b>Link State (Algoritma Dijkstra)</b><br/>- Setiap router memiliki peta topologi lengkap via LSA flooding<br/>- Relaksasi $D(v) = \min(D(v), D(w) + c(w,v))$<br/>- Konvergensi cepat, tahan kerusakan, namun butuh CPU/memori lebih"]
    B4 --> B4_2["<b>Distance Vector (Bellman-Ford)</b><br/>- Pengetahuan lokal, pertukaran vektor periodik antar-tetangga<br/>- Persamaan $D^X(Y,Z) = c(X,Z) + \min_w \{D^Z(Y,w)\}$<br/>- Sederhana namun rentan count-to-infinity & konvergensi lambat"]
```

> [!navigasi] Navigasi Bab Selesai
> ⬅️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Sebelumnya: 🎯 Latihan Soal]] | ⬆️ [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[KDJK|Halaman Utama KDJK]]
