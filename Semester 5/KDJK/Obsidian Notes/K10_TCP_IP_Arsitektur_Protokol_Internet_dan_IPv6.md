---
title: "TCP/IP: Arsitektur TCP/IP, Protokol Internet (IPv4), dan IPv6"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K10"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K10: Arsitektur TCP/IP, Protokol Internet (IPv4), dan IPv6

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[K9_Jaringan_Packet_Switching|K9: Jaringan Packet Switching]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K11_IPv4_Classless_Subnetting_dan_CIDR|K11: IPv4 Classless, Subnetting, dan CIDR]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-10 (K10)** membedah arsitektur **TCP/IP (*Transmission Control Protocol / Internet Protocol*)**, **Protokol Internet (IPv4)**, serta transisi menuju **IPv6**. Pembahasan diawali dari motivasi *internetworking* untuk menyatukan teknologi LAN/WAN yang heterogen, perbedaan semantik *Internet* dan *internet*, perbandingan model referensi **OSI 7-lapisan** terhadap tumpukan **TCP/IP**, serta fondasi lapisan akses Ethernet (IEEE 802.2/802.3). Selanjutnya, diuraikan prinsip kerja **IPv4** sebagai layanan *best-effort, connectionless, datagram-based*, anatomi *header* 20-*byte* (RFC 791 dan DSCP/ECN), kalkulasi *Header Checksum* 16-bit *1's complement*, batasan **Maximum Transmission Unit (MTU)** beserta prosedur fragmentasi dan *reassembly*, hingga sistem pengalamatan **IPv4 Classful** (Kelas A–E), operasi *bitwise AND*, ruang alamat privat (**RFC 1918**), konsep *Default Gateway*, serta utilitas diagnostik (`ping`, `tracert`, `ipconfig`, `netstat`). Bagian penutup mengupas **IPv6** secara komprehensif: pemicu transisi akibat habisnya ruang IPv4 dan ledakan *Internet of Things* (IoT), notasi heksadesimal 128-bit (*hextet*), dua aturan kompresi alamat (*omit leading zeros* dan *double colon* `::`), serta konsep *prefix length* dan *Interface ID* `/64`.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fundamental Internetworking dan Arsitektur TCP/IP|1. Fundamental Internetworking dan Arsitektur TCP/IP]]
>   - [[#1.1 Motivasi Internetworking dan Cakupan Spasial Jaringan|1.1 Motivasi Internetworking dan Cakupan Spasial Jaringan]]
>   - [[#1.2 Konsep Internetworking: Internet vs internet|1.2 Konsep Internetworking: Internet vs internet]]
>   - [[#1.3 Model Referensi OSI vs TCP/IP Protocol Suite|1.3 Model Referensi OSI vs TCP/IP Protocol Suite]]
>   - [[#1.4 Konkatenasi Jaringan Heterogen dan Lapisan Ethernet|1.4 Konkatenasi Jaringan Heterogen dan Lapisan Ethernet]]
> - [[#2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum|2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum]]
>   - [[#2.1 Karakteristik Model Layanan IP (Best-Effort, Connectionless, Datagram)|2.1 Karakteristik Model Layanan IP (Best-Effort, Connectionless, Datagram)]]
>   - [[#2.2 Anatomi Format Header IPv4 (RFC 791 dan DiffServ/ECN)|2.2 Anatomi Format Header IPv4 (RFC 791 dan DiffServ/ECN)]]
>   - [[#2.3 Algoritma Header Checksum dan Siklus Pemrosesan Router|2.3 Algoritma Header Checksum dan Siklus Pemrosesan Router]]
> - [[#3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram|3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram]]
>   - [[#3.1 Enkapsulasi PDU dan Tiga Tingkat Pengalamatan TCP/IP|3.1 Enkapsulasi PDU dan Tiga Tingkat Pengalamatan TCP/IP]]
>   - [[#3.2 Maximum Transmission Unit (MTU) dan Overhead Protokol|3.2 Maximum Transmission Unit (MTU) dan Overhead Protokol]]
>   - [[#3.3 Strategi Fragmentasi, Reassembly, dan Tracing Matematis|3.3 Strategi Fragmentasi, Reassembly, dan Tracing Matematis]]
> - [[#4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat|4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat]]
>   - [[#4.1 Struktur 32-Bit IPv4, Notasi Dotted-Decimal, dan Logical AND|4.1 Struktur 32-Bit IPv4, Notasi Dotted-Decimal, dan Logical AND]]
>   - [[#4.2 Dekonstruksi Kelas IPv4 (Kelas A hingga E) dan Distribusi Ruang Alamat|4.2 Dekonstruksi Kelas IPv4 (Kelas A hingga E) dan Distribusi Ruang Alamat]]
>   - [[#4.3 Aturan Baku Pengalamatan, Krisis Classful, dan Broadcast Domain|4.3 Aturan Baku Pengalamatan, Krisis Classful, dan Broadcast Domain]]
>   - [[#4.4 Alamat IP Privat (RFC 1918) vs IP Publik dan Peran NAT|4.4 Alamat IP Privat (RFC 1918) vs IP Publik dan Peran NAT]]
> - [[#5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan|5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan]]
>   - [[#5.1 Keputusan Forwarding Host, Default Gateway, dan Host Routing Table|5.1 Keputusan Forwarding Host, Default Gateway, dan Host Routing Table]]
>   - [[#5.2 Studi Kasus Topologi Multi-Jaringan dan Pembahasan Assignment|5.2 Studi Kasus Topologi Multi-Jaringan dan Pembahasan Assignment]]
>   - [[#5.3 Konfigurasi Klien TCP/IP dan Utilitas Pengujian Jaringan|5.3 Konfigurasi Klien TCP/IP dan Utilitas Pengujian Jaringan]]
> - [[#6. Protokol Internet Generasi Berikutnya: IPv6|6. Protokol Internet Generasi Berikutnya: IPv6]]
>   - [[#6.1 Motivasi Transisi IPv6: Deplesi IPv4, NAT, dan Era IoT|6.1 Motivasi Transisi IPv6: Deplesi IPv4, NAT, dan Era IoT]]
>   - [[#6.2 Format Pengalamatan IPv6 128-Bit (Hextet dan Preferred Format)|6.2 Format Pengalamatan IPv6 128-Bit (Hextet dan Preferred Format)]]
>   - [[#6.3 Dua Aturan Kompresi Alamat IPv6|6.3 Dua Aturan Kompresi Alamat IPv6]]
>   - [[#6.4 IPv6 Prefix Length, Interface ID, dan Komparasi IPv4 vs IPv6|6.4 IPv6 Prefix Length, Interface ID, dan Komparasi IPv4 vs IPv6]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fundamental Internetworking dan Arsitektur TCP/IP

### 1.1 Motivasi Internetworking dan Cakupan Spasial Jaringan

Setiap teknologi jaringan fisik dirancang untuk memenuhi himpunan kendala dan kebutuhan yang spesifik:
- **Teknologi LAN (*Local Area Network*):** Dioptimalkan untuk komunikasi berkecepatan tinggi melintasi jarak geografis yang pendek (gedung atau laboratorium).
- **Teknologi WAN (*Wide Area Network*):** Dioptimalkan untuk menyediakan konektivitas melintasi wilayah geografis yang sangat luas (antarkota hingga antarbenua).

Karena **tidak ada satu teknologi jaringan tunggal yang optimal untuk semua kebutuhan**, organisasi berskala besar membutuhkan banyak jaringan fisik yang berbeda dan harus menghubungkannya menjadi satu kesatuan. Berdasarkan cakupan spasialnya (*spatial scope*), jaringan komputer diklasifikasikan dalam lapisan konsentris dari skala terkecil hingga terbesar.

![[kdjk-k10-cakupan-spasial-jaringan-01.png]]

> [!NOTE] Analisis Teknis Diagram: Taksonomi Jaringan Berdasarkan Cakupan Spasial
> - **Spektrum Cakupan (Dalam ke Luar):**
>   1. **Nano** (*Nanoscale Network*): Komunikasi antarkomponen berskala nanometer.
>   2. **BAN** (*Body Area Network*): Sensor medis/perangkat yang menempel di tubuh manusia.
>   3. **PAN** (*Personal Area Network*): Jaringan pribadi berjarak sangat dekat (Bluetooth, perangkat *wearable*).
>   4. **LAN** (*Local Area Network*): Jaringan dalam satu ruangan atau gedung.
>   5. **CAN** (*Campus Area Network*): Kumpulan LAN yang saling terhubung dalam satu kawasan kampus atau kompleks korporasi.
>   6. **MAN** (*Metropolitan Area Network*): Jaringan berkecepatan tinggi lintas area perkotaan.
>   7. **RAN** (*Regional Area Network*): Jaringan berskala provinsi/wilayah regional.
>   8. **WAN** (*Wide Area Network*): Jaringan cakupan nasional hingga global.
> - **Kategori Akses Organisasi:**
>   - **Intranet (*intra* = di dalam):** Jaringan internal privat milik satu organisasi.
>   - **Extranet (*extra* = di luar):** Perluasan terkendali dari intranet kepada mitra bisnis eksternal.
>   - **Internet (*inter* = di antara):** Sistem global antarjaringan yang menghubungkan jaringan-jaringan di seluruh dunia.

---

### 1.2 Konsep Internetworking: Internet vs internet

Istilah **Internetworking** dibentuk dari *inter* ("antar" / *between*) dan *networking* (bukan *internet-working* maupun *international-network*). Secara formal, *internetworking* adalah **konsep menginterkoneksikan berbagai tipe jaringan komputer yang heterogen** (*working among heterogeneous networks*) sehingga setiap pasangan *host* yang terhubung dapat saling bertukar paket melalui layanan komunikasi universal yang independen terhadap perangkat keras di bawahnya.

Istilah TCP/IP sering dirujuk dengan padanan historis maupun teknis seperti *DoD Technology*, *ARPA Project Networks (ARPANET)*, *TCP/IP Protocol Suite*, *Internetworking*, hingga *Internet* (pertama kali disingkat sebagai *internet* dari *internetwork* pada spesifikasi TCP pertama, **RFC 675**, oleh Vint Cerf, Yogen Dalal, dan Carl Sunshine pada tahun 1974).

| Istilah | Makna Teknis & Cakupan |
| :--- | :--- |
| **internet** (*lowercase* `i`) | Sekumpulan jaringan heterogen apa pun yang saling terhubung (*network of networks*)—misalnya interkoneksi jaringan internal antara dua organisasi atau beberapa jaringan lokal (*Net 1* s.d. *Net 5*) melalui *gateway/router* ($G$). |
| **Internet** (*capital* `I`) | Sistem jaringan komputer global terbesar di planet ini yang menggunakan *Internet protocol suite (TCP/IP)* secara terbuka, menghubungkan jaringan privat, publik, akademik, bisnis, dan pemerintah di seluruh dunia dengan pengelolaan alamat IP & nama DNS terkoordinasi. |

**Tiga Tujuan Utama Internetworking:**
1. Membangun *network of networks* yang beroperasi di atas beragam teknologi jaringan yang hadir bersamaan, menyediakan konektivitas merata (*ubiquitous connectivity*) lewat transfer paket IP, dan meraih skala ekonomi besar.
2. Menyediakan layanan komunikasi universal (*Reliable Stream Service* via TCP dan *User Datagram Service* via UDP) yang bebas dari ketergantungan teknologi fisik jaringan di bawahnya.
3. Memungkinkan penyebaran cepat aplikasi terdistribusi (Email, WWW, P2P): teknologi jaringan fisik baru dapat ditambahkan dan teknologi lama dapat dipensiunkan di lapisan bawah tanpa perlu menulis ulang aplikasi di lapisan atas.

---

### 1.3 Model Referensi OSI vs TCP/IP Protocol Suite

Model referensi **OSI (*Open Systems Interconnection*)** mendefinisikan 7 lapisan dengan pemisahan ketat antarlapisan dan antarmuka vertikal (`7-6 interface` hingga `2-1 interface`), di mana simpul perantara (*intermediate nodes* / router) hanya memproses lapisan 1 hingga 3 (*Physical*, *Data Link*, *Network*), sementara lapisan 4 hingga 7 berkomunikasi secara logis antar-ujung (*peer-to-peer*).

![[kdjk-k10-model-referensi-osi-02.png]]

> [!NOTE] Analisis Teknis Diagram: Model Referensi OSI 7-Lapisan
> - **Ujung Pengirim & Penerima (*Device A* dan *Device B*):** Menjalankan seluruh 7 lapisan mulai dari *Physical* (Lapisan 1) hingga *Application* (Lapisan 7).
> - **Simpul Perantara (*Intermediate Nodes*):** Hanya mengimplementasikan Lapisan 1 (*Physical*), Lapisan 2 (*Data Link*), dan Lapisan 3 (*Network*) untuk meneruskan paket antarjaringan fisik (*1st*, *2nd*, *3rd hop*).
> - **Implikasi Teknis:** Lapisan 4–7 (*Transport* hingga *Application*) bersifat *end-to-end*—protokol sejawat pada Lapisan 4–7 di *Device A* berinteraksi secara logis langsung dengan lapisan sejawatnya di *Device B*.

Dalam implementasi **TCP/IP Protocol Suite**, fungsi Lapisan 5 (*Session*), Lapisan 6 (*Presentation*), dan Lapisan 7 (*Application*) OSI digabung ke dalam satu lapisan aplikasi (**Applications**), sementara Lapisan 1 (*Physical*) dan Lapisan 2 (*Data Link*) diabstraksikan ke lapisan antarmuka jaringan (**Network Interface**).

![[kdjk-k10-arsitektur-tcp-ip-03.png]]

![[kdjk-k10-tcp-ip-protocol-suite-04.png]]

> [!NOTE] Analisis Teknis Diagram: Arsitektur 4-Lapisan TCP/IP dan Interaksi Protokol
> - **Lapisan Aplikasi (*Applications*):** Menampung protokol aplikasi terdistribusi seperti `HTTP`, `SMTP`, `DNS`, `RTP`, `FTP`, `TFTP`, `SNMP`, dan `NFS/RPC`.
> - **Lapisan Transport (*Transport Layer*):** Menyediakan dua layanan komunikasi dasar di atas IP:
>   1. **TCP (*Reliable Stream Service*):** Digunakan aplikasi yang menuntut keandalan dan urutan data (HTTP, SMTP, FTP).
>   2. **UDP (*User Datagram Service*):** Digunakan aplikasi yang mengutamakan kesederhanaan atau *low latency* (DNS, RTP, TFTP, SNMP).
> - **Lapisan Internet (*Internet Layer*):** Berpusat pada **IP** sebagai "pinggang sempit" (*narrow waist*) penyedia transfer paket *best-effort connectionless*, didampingi protokol pendukung:
>   - **ICMP** (*Internet Control Message Protocol*, RFC 792): Pelaporan galat dan diagnostik (saling berinteraksi dengan IP).
>   - **IGMP** (*Internet Group Management Protocol*, RFC 1112): Manajemen grup *multicast*.
>   - **ARP** (*Address Resolution Protocol*) & **RARP**: Resolusi antara alamat logis IP dan alamat fisik *Network Interface*.
> - **Lapisan Antarmuka Jaringan (*Network Interface*):** Menjembatani beragam teknologi jaringan fisik (*Ethernet*, *FDDI*, *PPP*, Wi-Fi) agar dapat membawa paket IP secara seragam.

---

### 1.4 Konkatenasi Jaringan Heterogen dan Lapisan Ethernet

Dengan pendekatan IP, satu aliran komunikasi antara *Host 1 (H1)* dan *Host 8 (H8)* dapat melintasi kombinasi teknologi tautan data yang sama sekali berbeda (*concatenation of networks*) melalui router-router perantara ($R1, R2, R3$).

![[kdjk-k10-konkatenasi-jaringan-ip-05.png]]

> [!NOTE] Analisis Teknis Diagram: Konkatenasi Jaringan Heterogen dan Tumpukan Protokol per Hop
> - **Rute Topologi Atas ($H1 \rightarrow H8$):** *H1* terhubung ke *Network 2 (Ethernet)* $\rightarrow$ Router *R1* $\rightarrow$ *Network 3 (FDDI)* $\rightarrow$ Router *R2* $\rightarrow$ *Network 4 (Point-to-Point / PPP)* $\rightarrow$ Router *R3* $\rightarrow$ *Network 1 (Ethernet)* $\rightarrow$ *H8*.
> - **Tumpukan Protokol Bawah:**
>   - **Host ujung ($H1$ & $H8$):** Menjalankan tumpukan `TCP / IP / ETH`.
>   - **Router perantara:** Hanya memproses hingga lapisan **IP** dan mengonversi enkapsulasi Lapisan 2 sesuai media masing-masing sisi: $R1$ menjembatani `ETH <-> FDDI`, $R2$ menjembatani `FDDI <-> PPP`, dan $R3$ menjembatani `PPP <-> ETH`.

Pada segmen jaringan kabel lokal, teknologi standar yang paling dominan adalah **Ethernet** (didefinisikan pada standar **IEEE 802.2 LLC** dan **IEEE 802.3 MAC/Physical**), yang beroperasi pada Lapisan 1 dan Lapisan 2 dengan dukungan laju data mulai dari 10 Mbps hingga 100 Gbps ($100.000\text{ Mbps}$).

![[kdjk-k10-ethernet-frame-fields-14.png]]

> [!NOTE] Analisis Teknis Diagram: Struktur Medan Frame Ethernet (IEEE 802.3)
> - **Komponen Frame:**
>   1. *Preamble and SFD* ($8\text{ bytes}$): Sinkronisasi *clock* dan penanda awal *frame*.
>   2. *Destination MAC Address* ($6\text{ bytes}$ / 48 bit): Alamat fisik penerima (12 digit heksadesimal; 24 bit pertama mengidentifikasi vendor/OUI seperti Intel `00:90:27`, 24 bit kedua nomor seri NIC).
>   3. *Source MAC Address* ($6\text{ bytes}$): Alamat fisik pengirim.
>   4. *Type / Length* ($2\text{ bytes}$): Mengidentifikasi protokol lapisan atas (misalnya `0x0800` untuk IPv4) atau panjang payload.
>   5. *Data (Payload)* ($46\text{–}1500\text{ bytes}$): Paket IPv4/IPv6 yang dienkapsulasi.
>   6. *FCS (Frame Check Sequence)* ($4\text{ bytes}$): CRC untuk deteksi galat bit pada tingkat *frame*.
> - **Batasan Ukuran Frame:** Ukuran standar *frame* Ethernet dihitung dari *Destination MAC* hingga *FCS* adalah **$64\text{ hingga }1518\text{ bytes}$**.
>   - *Frame* $< 64\text{ bytes}$ disebut **collision fragment** atau **runt frame** dan otomatis dibuang oleh stasiun penerima.
>   - *Frame* dengan payload $> 1500\text{ bytes}$ disebut **jumbo frame** atau **baby giant frame**.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum|Selanjutnya: 2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum]]

---

## 2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum

**Internet Protocol (IP)** adalah protokol utama pada tumpukan TCP/IP (bagian dari Internet STD nomor 5 bersama ICMP RFC 792 dan IGMP RFC 1112; didefinisikan pada RFC 791, 950, 919, 922, dan 2474). Tiga fungsi inti IP meliputi: (1) **Pengalamatan** (*addressing*), (2) **Fragmentasi datagram** antarjaringan, dan (3) **Pengiriman datagram** (*datagram transmission*) melintasi jaringan.

### 2.1 Karakteristik Model Layanan IP (Best-Effort, Connectionless, Datagram)

Desain layanan IP sengaja dibuat minimal untuk menjaga agar router tetap sederhana dan mudah beradaptasi terhadap kegagalan elemen jaringan:
1. **Reliability (*Best-Effort Delivery Service* / *Unreliable*):** Jaringan berusaha semaksimal mungkin mengirim paket, namun tidak menjamin paket pasti sampai; paket dapat **hilang (*lost*)** maupun **terduplikasi**.
2. **Connection (*Connectionless*):** Tidak ada proses *handshake* (pemberitahuan atau reservasi koneksi) sebelum pengiriman paket.
3. **Transmission Services (*Datagram-Based Delivery*):** Setiap paket data dikirimkan secara bebas dan independen satu sama lain.

**Konsekuensi Langsung di Jaringan:**
- Jalur yang ditempuh antar-paket dalam satu aliran dapat berbeda.
- Waktu tempuh (*delay*) tiap paket tidak sama dan bisa cukup besar.
- Paket dapat tiba di tujuan dalam urutan yang teracak (*out-of-order*).
- Protokol lapisan lebih tinggi (seperti **TCP**) wajib menangani pemulihan paket hilang, pengurutan ulang, dan deduplikasi bila aplikasi memerlukannya.

![[kdjk-k10-transmisi-paket-antarjaringan-08.png]]

> [!NOTE] Analisis Teknis Diagram: Transmisi Paket IP Melintasi Internet secara Hop-by-Hop
> - **Alur Perjalanan Paket (Garis Merah Putus-Putus):** Komputer sumber di kiri meletakkan paket ke jaringan lokal yang diteruskan ke router tepi ($R$). Setiap router memeriksa alamat tujuan lalu mengirimkan paket ke router terdekat berikutnya (*next hop*) melalui awan internetwork hingga tiba di *host* server di sisi kanan.
> - **Implikasi Teknis:** Karena keputusan *next-hop* diambil secara independen oleh tiap $R$, perubahan kondisi tautan di tengah jaringan dapat mengarahkan paket berikutnya ke jalur yang berbeda tanpa memberi tahu pengirim.

---

### 2.2 Anatomi Format Header IPv4 (RFC 791 dan DiffServ/ECN)

Ukuran minimum *header* IPv4 adalah **$20\text{ bytes}$** (lima baris kata 32-bit tanpa opsi), dan dapat bertambah hingga maksimum $60\text{ bytes}$ jika field *Options* digunakan (maksimal $40\text{ bytes}$).

![[kdjk-k10-format-header-ipv4-06.png]]

![[kdjk-k10-ipv4-header-ds-ecn-15.png]]

> [!NOTE] Analisis Teknis Diagram: Struktur Field 32-Bit Header IPv4 (RFC 791 & Pembaruan DiffServ)
> - **Baris 1 (Bit 0–31):**
>   - **Version ($4\text{ bit}$):** Versi protokol IP yang digunakan; bernilai `4` (`0100`) untuk IPv4.
>   - **IHL / Internet Header Length ($4\text{ bit}$):** Panjang *header* dalam satuan *32-bit words* ($4\text{ byte}$). Nilai minimumnya adalah `5` ($5 \times 4 = 20\text{ bytes}$) dan maksimumnya `15` ($15 \times 4 = 60\text{ bytes}$).
>   - **Type of Service / Differentiated Services ($8\text{ bit}$):** Pada RFC 791 digunakan untuk prioritas paket (TOS). Pada implementasi modern (*DiffServ*, RFC 2474), 8 bit ini dipecah menjadi **DSCP ($6\text{ bit}$)** untuk klasifikasi QoS dan **ECN ($2\text{ bit}$)** untuk notifikasi kongesti eksplisit.
>   - **Total Length ($16\text{ bit}$):** Total panjang paket IP (*header* + *data*) dalam *byte*, sehingga ukuran maksimum teoritis datagram IPv4 adalah $2^{16}-1 = 65.535\text{ bytes}$.
> - **Baris 2 (Bit 0–31):**
>   - **Identification ($16\text{ bit}$):** Pengenal unik datagram agar fragmen-fragmen yang berasal dari datagram yang sama dapat dirakit kembali di tujuan.
>   - **Flags ($3\text{ bit}$):** Bit kontrol fragmentasi (Bit 0 selalu `0`; Bit 1 = `DF`/*Don't Fragment*; Bit 2 = `MF`/*More Fragments*).
>   - **Fragment Offset ($13\text{ bit}$):** Posisi awal fragmen relatif terhadap payload datagram asli dalam satuan blok **$8\text{ bytes}$** ($64\text{ bit}$).
> - **Baris 3 (Bit 0–31):**
>   - **Time to Live / TTL ($8\text{ bit}$):** Batas maksimum jumlah *hop* router yang boleh dilalui paket. Setiap router mengurangi TTL sebesar 1; jika mencapai `0` sebelum tiba di tujuan, router membuang paket dan mengirim pesan kesalahan **ICMP Time Exceeded** ke pengirim (mencegah paket berputar selamanya pada *routing loop*).
>   - **Protocol ($8\text{ bit}$):** Mengidentifikasi protokol lapisan atas penerima payload di tujuan, misalnya `ICMP = 1`, `TCP = 6`, `UDP = 17`.
>   - **Header Checksum ($16\text{ bit}$):** Verifikasi integritas *header* IPv4 (hanya memeriksa *header*, bukan payload).
> - **Baris 4 & 5 (masing-masing $32\text{ bit}$):** **Source IP Address** dan **Destination IP Address**.
> - **Baris 6 (Opsional, 0–$40\text{ bytes}$):** **Options** (fitur khusus seperti *security level*, *record route*, atau *timestamp* di tiap router) diikuti **Padding** agar panjang *header* tetap kelipatan 32 bit.

---

### 2.3 Algoritma Header Checksum dan Siklus Pemrosesan Router

Karena nilai **TTL** berkurang di setiap router dan fragmentasi dapat mengubah *Flags*, *Offset*, serta *Total Length*, maka **Header Checksum wajib dihitung ulang di setiap router**. Oleh sebab itu, algoritmanya dirancang ringan agar mudah dieksekusi di perangkat lunak maupun perangkat keras.

Misalkan *header* IP terdiri atas $L$ kata 16-bit (*16-bit words*): $b_0, b_1, b_2, \dots, b_{L-1}$ (dengan $b_{\text{checksum}}$ diisi sementara dengan `0` saat perhitungan). Nilai *checksum* $b_L$ dihitung menggunakan penjumlahan *16-bit 1's complement*:

$$x = \left( \sum_{i=0}^{L-1} b_i \right) \bmod \left(2^{16} - 1\right)$$

$$b_L = (-x) \bmod \left(2^{16} - 1\right)$$

Sehingga di pihak penerima atau router berikutnya, seluruh kata 16-bit termasuk *checksum* $b_L$ wajib memenuhi identitas verifikasi:

$$\left( \sum_{i=0}^{L-1} b_i + b_L \right) \bmod \left(2^{16} - 1\right) \equiv 0$$

*Keterangan:*
- $L$ : Jumlah kata 16-bit pada *header* IPv4 (untuk *header* standar 20 *byte*, $L = 10$ kata, sehingga ada 9 kata data *header* dan 1 kata *checksum*).
- $b_i$ : Nilai bilangan bulat tak bertanda dari kata 16-bit ke-$i$ dalam *header*.
- $2^{16} - 1 = 65535$ : Modulus aritmatika *16-bit 1's complement* (di mana setiap *carry* keluar di atas bit ke-16 ditambahkan kembali ke bit paling kanan / *end-around carry*; catatan: pada slide 64 perkuliahan sempat tertulis `2^15-1` karena kesalahan tik pangkat, yang tepat untuk lebar 16-bit adalah $2^{16}-1$).
- Aturan Khusus Nol: Jika hasil penjumlahan menghasilkan nilai `0` (`0x0000`), digunakan representasi semua bit `1` (`0xFFFF`), karena nilai `0x0000` dicadangkan sebagai penanda bahwa *checksum* tidak dihitung.

**Tiga Langkah Pemrosesan Header IP di Setiap Router:**
```mermaid
flowchart LR
    S1["1. Validasi Header<br/>Hitung checksum & cek<br/>Version, IHL, Total Length"] --> S2["2. Routing Lookup<br/>Cari Destination IP di<br/>tabel rute -> tentukan Next-Hop"]
    S2 --> S3["3. Pembaruan Header<br/>Kurangi TTL (-1) & hitung<br/>ulang Header Checksum"]
    S3 --> S4["4. Enkapsulasi & Kirim<br/>Bungkus frame L2 baru<br/>ke interface keluar"]
```

![[kdjk-k10-wireshark-capture-ipv4-07.png]]

> [!NOTE] Analisis Teknis Diagram: Inspeksi Header IPv4 Nyata pada Capture Ethereal/Wireshark
> - **Daftar Paket Atas (Frame #6):** Menunjukkan paket TCP `SYN` dari `128.100.11.13` (port `1085`) menuju `64.236.24.20` (port `80`).
> - **Panel Tengah (Dekode Header IPv4):**
>   - `Version: 4`, `Header length: 20 bytes` (`IHL = 5`), `Differentiated Services Field: 0x00`, `Total Length: 48`.
>   - `Identification: 0x52a5`, `Flags: 0x04` (*Don't fragment: Set*, *More fragments: Not set*), `Fragment offset: 0`.
>   - `Time to live: 128`, `Protocol: TCP (0x06)`, `Header checksum: 0xc3b1 (correct)`.
>   - `Source: 128.100.11.13`, `Destination: 64.236.24.20`.
> - **Panel Bawah (Hex Dump):** Menunjukkan *byte* mentah `45 00 00 30 ...` pada offset ke-14 setelah 14-*byte* *Ethernet Header*, di mana `4` adalah *Version* dan `5` adalah *IHL* ($5 \times 4 = 20\text{ bytes}$).

> [!navigasi] Navigasi Subbab
> [[#1. Fundamental Internetworking dan Arsitektur TCP/IP|Sebelumnya: 1. Fundamental Internetworking dan Arsitektur TCP/IP]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram|Selanjutnya: 3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram]]

---

## 3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram

### 3.1 Enkapsulasi PDU dan Tiga Tingkat Pengalamatan TCP/IP

Ketika data aplikasi dikirimkan turun melalui tumpukan protokol TCP/IP, setiap lapisan menambahkan *header* (dan *trailer* pada lapisan *Data Link*) sehingga membentuk **Protocol Data Unit (PDU)** dengan penamaan dan jenis alamat yang berbeda di tiap tingkatan.

![[kdjk-k10-tiga-tingkat-pengalamatan-tcpip-10.png]]

> [!NOTE] Analisis Teknis Diagram: Pemetaan Lapisan TCP/IP, Implementasi, dan Tiga Tingkat Pengalamatan
> - **L5–L7 (*Applications*):** Diimplementasikan sebagai program aplikasi (`Email`, `Web`, `Remote`). PDU disebut **Message** (misalnya *HTTP Request*). Pengidentifikasi untuk manusia berupa **Domain Name / Hostname** (seperti `hsrkom@ipb.ac.id`) yang diterjemahkan ke alamat IP oleh **DNS**.
> - **L4 (*Transport* — *End-to-End Delivery*):** Diimplementasikan pada sistem operasi sebagai modul TCP/UDP. Menambahkan *TCP/UDP Header* berisi **Service Address (*Port Number*, mis. HTTP `80`)**; PDU disebut **Segment**.
> - **L3 (*Internet*):** Diimplementasikan di **Operating System (OS)**. Menambahkan *IP Header* berisi **Logical Address (*Source & Destination IP Address*, 32-bit / 4-byte, mis. `172.17.1.212`)** serta tipe protokol transport; PDU disebut **Packet (Datagram)**.
> - **L1–L2 (*Datalink / Network Interface*):** Diimplementasikan di perangkat keras **NIC (*Ethernet card*)**. Menambahkan *Ethernet Header* berisi **Physical Address (*MAC Address*, 48-bit / 6-byte, mis. `00-16-36-4B-08-B7`)** serta *network protocol type*, dan *trailer* **FCS** di bagian belakang; PDU disebut **Frame**.
> - **Keuntungan Pemisahan Alamat Fisik (MAC) vs Alamat Logis (IP):** (1) *Routing* antarjaringan menjadi sederhana karena berbasis *network prefix* pada IP, dan (2) konfigurasi tetap tahan terhadap perubahan perangkat keras jaringan (*NIC* yang diganti tidak merusak struktur topologi IP).

---

### 3.2 Maximum Transmission Unit (MTU) dan Overhead Protokol

**MTU (*Maximum Transmission Unit*)** adalah jumlah maksimum *byte* data (payload) yang dapat dibawa oleh sebuah *frame* pada teknologi perangkat keras jaringan tertentu. Jika ukuran datagram IP melebihi MTU tautan keluar ($\text{Ukuran Datagram} > \text{MTU}$), datagram tidak dapat langsung dienkapsulasi ke dalam satu *frame* teknologi tersebut.

| Protokol / Teknologi | Overhead Header/Trailer (Bytes) | Ukuran Frame Maksimum (Bytes) | Rincian Komponen Frame |
| :--- | :---: | :---: | :--- |
| **Ethernet II** | $18$ | $1518$ | $6$ src MAC + $6$ dst MAC + $2$ Type + $4$ CRC (sehingga MTU payload = $1500$ B) |
| **IEEE 802.3** | $21$ | $1521$ | $6$ src + $6$ dst + $2$ Length + $3$ LLC + $4$ CRC |
| **IEEE 802.5 Token Ring** | $28$ | $4472$ / $7900$ | $6$ src + $6$ dst + $4$ misc + $3$ LLC + $5$ 802.2 SAP + $4$ CRC |
| **FDDI (RFC 1390)** | $28$ | $4500$ | $3$ LLC + $5$ SNAP + $4$ src + $4$ dst + $4$ misc + $8$ FCS |
| **ATM (RFC 1483 / AAL-5)** | $8$ | $53$ | $5$ B *cell header*; $8$ B AAL-5 multiprotocol ($4$ CRC + $2$ len + $1$ CPI + $1$ CPCS-UU) |
| **Frame Relay (RFC 1490)** | $8$ | N/A | $2$ flags + $2$ Q.922 addr + $1$ control + $1$ NLPID + $2$ FCS |
| **PPP (RFC 1662)** | $10$ | N/A | $8$ HDLC *framing* + $2$ PPP protocol |
| **HDLC** | $8$ | N/A | $1$ flag + $1$ addr + $1$ control + $4$ CRC + $1$ flag |
| **TCP (RFC 793)** | $20$ | $65535$ | $8$ seq/ack + $4$ ports + $2$ window + $6$ kontrol/lainnya |
| **IPv4 (RFC 791)** | $20$ | $65535$ | $8$ IP addr (src+dst) + $12$ field kontrol/checksum |

---

### 3.3 Strategi Fragmentasi, Reassembly, dan Tracing Matematis

Apabila sebuah router menerima datagram berukuran $S_{\text{total}}$ yang melebihi MTU jaringan berikutnya ($\text{MTU}_{\text{next}}$), router memecah datagram tersebut menjadi beberapa fragmen (**IP Fragmentation**).

**Enam Aturan Strategi Fragmentasi IP:**
1. Fragmentasi hanya dilakukan jika diperlukan ($\text{Ukuran Datagram} > \text{MTU}$).
2. Usahakan mencegah fragmentasi di *source host* (misalnya dengan *Path MTU Discovery*).
3. **Re-fragmentasi dimungkinkan:** Fragmen yang sudah terpecah dapat dipecah lagi oleh router berikutnya apabila bertemu tautan dengan MTU yang lebih kecil lagi.
4. **Fragmen adalah datagram mandiri (*self-contained*):** Setiap fragmen membawa *header* IP lengkapnya sendiri dan dapat menempuh rute berbeda.
5. **Penundaan Reassembly:** Router perantara **tidak** merakit kembali fragmen; *reassembly* ditunda hingga tiba di *destination host*.
6. **Tidak ada pemulihan fragmen hilang di lapisan IP:** Jika satu fragmen saja hilang, seluruh datagram gagal dirakit ulang dan diserahkan pemulihannya ke lapisan transport (TCP).

**Persamaan Matematis Pemotongan Payload Fragmen:**
Agar nilai *Fragment Offset* (satuan $8\text{ bytes}$) selalu berupa bilangan bulat, panjang payload data pada setiap fragmen non-terakhir $D_{\text{frag}}$ harus merupakan **kelipatan 8 *byte*** terbesar yang masih muat bersama *header* IP ($H_{\text{IP}}$, umumnya $20\text{ bytes}$):

$$D_{\text{frag}} = \left\lfloor \frac{\text{MTU}_{\text{next}} - H_{\text{IP}}}{8} \right\rfloor \times 8$$

$$\text{Fragment Offset}_k = \frac{\text{Byte Awal Payload Fragmen ke-}k}{8}$$

*Keterangan:*
- $D_{\text{frag}}$ : Ukuran data (*payload*) maksimum tiap fragmen non-terakhir (kelipatan $8\text{ bytes}$).
- $\text{MTU}_{\text{next}}$ : Ukuran MTU jaringan keluar pada router (bytes).
- $H_{\text{IP}}$ : Panjang *header* IPv4 (umumnya $20\text{ bytes}$).

![[kdjk-k10-proses-fragmentasi-ip-09.png]]

> [!NOTE] Analisis Teknis Diagram: Proses Fragmentasi Datagram 1400 Byte Melewati Tautan PPP
> - **Skenario Topologi ($H1 \rightarrow R1 \rightarrow R2 \rightarrow R3 \rightarrow H8$):**
>   - **H1 $\rightarrow$ R1 (Ethernet, MTU $\ge 1500$)** dan **R1 $\rightarrow$ R2 (FDDI, MTU $= 4500$):** Datagram utuh dengan `1400 data bytes` (`Ident = x`, `MF = 0`, `Offset = 0`) mengalir tanpa dipecah.
>   - **R2 $\rightarrow$ R3 (Tautan PPP):** Misalkan batas payload PPP pada skenario ini mengakomodasi $512\text{ data bytes}$ per fragmen (kelipatan 8). Router **R2** memecah `1400 data bytes` menjadi **3 fragmen**:
>     1. **Fragmen 1:** `Ident = x`, `MF = 1` (*More Fragments*), `Offset = 0` ($0\text{ byte}$), Data = **$512\text{ bytes}$** (byte `0..511`).
>     2. **Fragmen 2:** `Ident = x`, `MF = 1`, `Offset = 512` (dalam satuan byte; atau nilai field $= 512 / 8 = 64$), Data = **$512\text{ bytes}$** (byte `512..1023`).
>     3. **Fragmen 3:** `Ident = x`, `MF = 0` (*fragmen terakhir*), `Offset = 1024` (nilai field $= 1024 / 8 = 128$), Data = **$376\text{ bytes}$** ($1400 - 512 - 512 = 376\text{ bytes}$).
>   - **R3 $\rightarrow$ H8 (Ethernet):** Meskipun Ethernet memiliki MTU lebih besar ($1500\text{ bytes}$), router **R3 tidak merakit ulang** ketiga fragmen tersebut. Ketiganya diteruskan terpisah dan baru digabungkan kembali di *destination host* **$H8$**.

**Contoh Tambahan (Ilustrasi MTU Slide 51 & 54):**
Jika *Net 1* memiliki $\text{MTU} = 1500\text{ bytes}$ dan *Net 2* memiliki $\text{MTU} = 1000\text{ bytes}$:
- Arah $H_1 \rightarrow R \rightarrow H_2$: Paket $1500\text{ bytes}$ dari $H_1$ melampaui $\text{MTU}=1000$ di *Net 2*, sehingga router $R$ **memfragmentasi** paket menjadi dua bagian (misalnya hingga batas $1000\text{ bytes}$ untuk bagian pertama dan sisa $500\text{ bytes}$ + header untuk bagian kedua).
- Arah sebaliknya $H_2 \rightarrow R \rightarrow H_1$: Paket dari $H_2$ maksimal berukuran $1000\text{ bytes} \le 1500\text{ bytes}$, sehingga langsung diteruskan oleh $R$ **tanpa fragmentasi**.

> [!navigasi] Navigasi Subbab
> [[#2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum|Sebelumnya: 2. Protokol Internet (IPv4): Model Layanan, Header, dan Checksum]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat|Selanjutnya: 4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat]]

---

## 4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat

### 4.1 Struktur 32-Bit IPv4, Notasi Dotted-Decimal, dan Logical AND

Setiap *interface* jaringan pada Internet memiliki alamat IPv4 logis sepanjang **$32\text{ bit}$** (RFC 1166) yang terbagi menjadi dua bagian hierarkis:
1. **Network ID (*NetID / Network Prefix*):** Mengidentifikasikan jaringan tempat perangkat berada. Semua perangkat pada jaringan yang sama memiliki pola bit *NetID* yang identik.
2. **Host ID (*Host Number*):** Mengidentifikasikan antarmuka perangkat secara unik di dalam jaringan tersebut. Perangkat dengan lebih dari satu koneksi fisik ke jaringan berbeda (*multi-homed host* atau router) memiliki alamat IP terpisah untuk tiap antarmuka.

**Dua Format Penulisan IPv4:**
- **Biner (32-bit dipisah per 8 bit / oktet):** Contoh `10000000.10000111.01000100.00000101` atau `11000000.10101000.00000011.11111101`.
- **Desimal Bertitik (*Dotted-Decimal Notation*):** $\text{int}_1.\text{int}_2.\text{int}_3.\text{int}_4$ dengan nilai tiap oktet berada pada rentang $[0 \dots 255]$, contoh `128.135.68.5`.

Untuk memisahkan bagian *Network* dan *Host* dari suatu alamat IPv4 $A$, sistem menggunakan **Subnet Mask** $M$ (deretan bit `1` berurutan diikuti bit `0` berurutan) melalui operasi **Bitwise Logical AND** ($1 \mathbin{\&} 1 = 1$, selainnya $0$):

$$\text{Network Address} = A_{\text{IPv4}} \mathbin{\&} M_{\text{subnet}}$$

*Keterangan:*
- $A_{\text{IPv4}}$ : Alamat IPv4 32-bit milik *host*.
- $M_{\text{subnet}}$ : *Subnet mask* 32-bit (juga dapat ditulis dengan *slash notation* / *prefix length* `/n`, di mana $n$ adalah jumlah bit `1`, misalnya `255.255.255.0` $= /24$).

![[kdjk-k10-operasi-logical-and-ipv4-16.png]]

> [!NOTE] Analisis Teknis Diagram: Operasi Bitwise Logical AND untuk Ekstraksi Network Address
> - **Input:** Alamat IPv4 *host* `192.168.10.10` (`11000000.10101000.00001010.00001010`) dan *Subnet Mask* `255.255.255.0` (`/24`: `11111111.11111111.11111111.00000000`).
> - **Proses Bit-by-Bit:** Tiga oktet pertama di-AND-kan dengan `255` (`11111111`) sehingga nilainya dipertahankan tetap `192.168.10`, sedangkan oktet keempat di-AND-kan dengan `0` (`00000000`) sehingga menjadi `00000000` (`0`).
> - **Output:** Diperoleh **Network Address** `192.168.10.0` (diwakili oleh 24 bit pertama sebagai identitas jaringan).

---

### 4.2 Dekonstruksi Kelas IPv4 (Kelas A hingga E) dan Distribusi Ruang Alamat

Pada awal standarisasi Internet (tahun 1980-an), skema **Classful Addressing** membagi ruang alamat 32-bit menjadi lima kelas (**A, B, C, D, E**) yang dikenali langsung dari bit-bit awal oktet pertamanya:

![[kdjk-k10-struktur-bit-classful-ipv4-12.png]]

![[kdjk-k10-distribusi-ruang-alamat-classful-18.png]]

> [!NOTE] Analisis Teknis Diagram: Partisi Bit Classful (A–E) dan Distribusi Ruang Alamat IPv4
> - **Identifikasi Kelas dari Bit Awal (MSB):**
>   - **Class A:** Bit ke-0 adalah `0` $\rightarrow$ NetID $8\text{ bit}$, HostID $24\text{ bit}$, menguasai **$50\%$** seluruh ruang alamat IPv4 ($2^{31}$ alamat).
>   - **Class B:** Dua bit awal `10` $\rightarrow$ NetID $16\text{ bit}$, HostID $16\text{ bit}$, menguasai **$25\%$** ruang alamat.
>   - **Class C:** Tiga bit awal `110` $\rightarrow$ NetID $24\text{ bit}$, HostID $8\text{ bit}$, menguasai **$12{,}5\%$** ruang alamat.
>   - **Class D:** Empat bit awal `1110` $\rightarrow$ $28\text{ bit}$ alamat grup *Multicast* ($6{,}25\%$).
>   - **Class E:** Empat bit awal `1111` (secara formal `11110` pada dokumen awal, rentang `240–255`) $\rightarrow$ $28\text{ bit}$ cadangan eksperimental ($6{,}25\%$).

**Tabel Karakteristik Lengkap Classful IPv4:**

| Kelas | Bit Awal | Format (NetID `n` / HostID `h`) | Panjang NetID / HostID | Rentang Oktet Pertama | Jumlah Network | Jumlah Host per Network ($2^h - 2$) | Fungsi / Keterangan |
| :---: | :---: | :--- | :---: | :---: | :---: | :---: | :--- |
| **A** | `0` | `0nnnnnnn.hhhhhhhh.hhhhhhhh.hhhhhhhh` | $8$ bit / $24$ bit (`/8`) | `1 – 126` (`0` & `127` dicadangkan) | $126$ ($2^7 - 2$) | $16.777.214$ ($2^{24}-2$) | Jaringan sangat besar, jumlah jaringan sedikit |
| **B** | `10` | `10nnnnnn.nnnnnnnn.hhhhhhhh.hhhhhhhh` | $16$ bit / $16$ bit (`/16`) | `128 – 191` | $16.384$ ($2^{14}$) | $65.534$ ($2^{16}-2$) | Jaringan skala menengah-besar |
| **C** | `110` | `110nnnnn.nnnnnnnn.nnnnnnnn.hhhhhhhh` | $24$ bit / $8$ bit (`/24`) | `192 – 223` | $2.097.152$ ($2^{21}$) | $254$ ($2^8-2$) | Banyak jaringan berskala kecil |
| **D** | `1110` | `1110mmmm.mmmmmmmm.mmmmmmmm.mmmmmmmm` | — | `224 – 239` | — | — | Grup *Multicast* (RFC 1112, MBone/konferensi) |
| **E** | `1111` | `1111rrrr.rrrrrrrr.rrrrrrrr.rrrrrrrr` | — | `240 – 255` | — | — | Cadangan riset & eksperimental |

*(Catatan klarifikasi slide perkuliahan: pada slide 87–90 tertulis angka `65.532` untuk host Kelas B dan rentang `224–247` / `248–255` untuk Kelas D/E, sedangkan nilai baku sesuai $2^{16}-2$ dan standar RFC pada slide tambahan 17 adalah **$65.534$ host** untuk Kelas B, **`224–239`** untuk Kelas D, dan **`240–255`** untuk Kelas E.)*

**Contoh Pembacaan NetID dan HostID Classful (Slide 77 & 96–99):**
- `26.104.0.19` (oktet pertama `26` $\in [1, 126]$ $\rightarrow$ **Kelas A**, `/8`): *Host* `104.0.19` pada *network* `26`.
- `128.66.12.1` (oktet pertama `128` $\in [128, 191]$ $\rightarrow$ **Kelas B**, `/16`): *Host* `12.1` pada *network* `128.66`.
- `128.143.137.144/16` (*ellington.cs.virginia.edu*): *NetID* `128.143.0.0`, *HostID* `137.144`, *Netmask* `255.255.0.0` (`ffff0000`).
- `192.178.16.1` (oktet pertama `192` $\in [192, 223]$ $\rightarrow$ **Kelas C**, `/24`): *Host* `1` pada *network* `192.178.16`.

---

### 4.3 Aturan Baku Pengalamatan, Krisis Classful, dan Broadcast Domain

**Lima Aturan Baku Pengalamatan IPv4:**
1. **Network ID tidak boleh `127`:** Blok `127.0.0.0/8` (umumnya `127.0.0.1`) dicadangkan sebagai alamat **loopback** untuk menguji tumpukan protokol lokal perangkat itu sendiri.
2. **HostID tidak boleh semua bit `1` (mis. `255`):** Alamat dengan seluruh bit *HostID* diset `1` dicadangkan sebagai **Broadcast Address** yang mewakili seluruh anggota jaringan.
3. **HostID tidak boleh semua bit `0`:** Alamat dengan seluruh bit *HostID* diset `0` dicadangkan sebagai **Network Address** (identitas jaringan, tidak menunjuk ke *host* tunggal).
4. **HostID harus unik dalam satu jaringan:** Tidak boleh ada dua perangkat atau lebih memiliki alamat IP yang sama pada jaringan yang sama.
5. Konsekuensi dari aturan 2 dan 3, pada jaringan `/24` (atau *subnet* standar) oktet/bagian *HostID* tidak boleh bernilai seluruhnya `0` maupun seluruhnya `1`.

**Masalah Struktural Sistem Classful & Solusi Subnetting:**
- **Pemborosan Alamat (*Address Wastefulness*):** Organisasi yang membutuhkan 500 host terlalu besar untuk Kelas C (maksimal 254 host), sehingga terpaksa meminta Kelas B (65.534 host) dan membuang $>65.000$ alamat. Akibatnya ruang alamat IPv4 cepat habis (*address exhaustion*).
- **Domain Siaran Raksasa (*Large Broadcast Domain*):** Menggabungkan ratusan hingga ribuan host dalam satu jaringan datar tanpa router memicu banjir lalu lintas *broadcast* yang menurunkan kinerja jaringan dan perangkat.

![[kdjk-k10-subnetting-broadcast-domain-17.png]]

> [!NOTE] Analisis Teknis Diagram: Pembatasan Broadcast Domain Melalui Subnetting
> - **Gambar Atas (*A Large Broadcast Domain*):** *LAN 1* (`172.16.0.0/16`) menampung **400 pengguna** dalam satu domain siaran tunggal yang terhubung ke port `G0/0` router *R1*. Setiap paket *broadcast* (seperti ARP) membebani ke-400 perangkat sekaligus.
> - **Gambar Bawah (*Communication between Networks*):** Jaringan dipecah (*subnetting*) menjadi dua subnet lebih kecil di balik router *R1*: *LAN 1* (`172.16.0.0/24`, 200 pengguna via `G0/0`) dan *LAN 2* (`172.16.1.0/24`, 200 pengguna via `G0/1`). Karena router tidak meneruskan *broadcast* Lapisan 2 lintas *interface*, trafik *broadcast* berkurang separuhnya dan performa jaringan meningkat (pengelompokan subnet dapat didasarkan pada lokasi geografis, departemen, atau jenis perangkat).

---

### 4.4 Alamat IP Privat (RFC 1918) vs IP Publik dan Peran NAT

Untuk menekan laju kehabisan alamat publik, **IANA** melalui **RFC 1918** mencadangkan tiga blok alamat **IP Privat** yang bebas digunakan di jaringan internal organisasi manapun tanpa registrasi unik:

| Kategori | Rentang Alamat Privat (RFC 1918) | Prefix CIDR | Kapasitas Alamat |
| :--- | :--- | :---: | :---: |
| Blok Kelas A Privat | `10.0.0.0 – 10.255.255.255` | `10.0.0.0/8` | $2^{24} = 16.777.216$ alamat |
| Blok Kelas B Privat | `172.16.0.0 – 172.31.255.255` | `172.16.0.0/12` | $2^{20} = 1.048.576$ alamat |
| Blok Kelas C Privat | `192.168.0.0 – 192.168.255.255` | `192.168.0.0/16` | $2^{16} = 65.536$ alamat |

![[kdjk-k10-private-ip-tidak-dirutekan-19.png]]

> [!NOTE] Analisis Teknis Diagram: Penolakan Alamat IP Privat oleh Router ISP dan Kebutuhan NAT
> - **Alur Diagram:** Tiga jaringan internal menggunakan blok IP privat (`10.0.0.0/8`, `172.16.0.0/16`, `192.168.0.0/24`) dan mencoba mengirim paket langsung keluar ke Internet melalui router *ISP1*, *ISP2*, dan *ISP3*.
> - **Tindakan Router ISP (Tanda Silang Merah `X`):** Alamat privat **tidak unik secara global** dan **dilarang dirutekan di Internet publik**. Router ISP mendeteksi alamat sumber privat pada *header* IPv4 lalu langsung membuang (*discard*) paket tersebut.
> - **Solusi:** Agar *host* dengan IP privat tetap dapat mengakses Internet, router perbatasan harus menjalankan **NAT (*Network Address Translation*)** untuk menerjemahkan alamat IP privat internal menjadi alamat **IP Publik** (*registered IP*, yang dikelola secara global oleh RIR seperti **ARIN**, **RIPE NCC**, **APNIC**, **LACNIC**, **AfriNIC**).

> [!navigasi] Navigasi Subbab
> [[#3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram|Sebelumnya: 3. Enkapsulasi PDU, MTU, dan Fragmentasi Datagram]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan|Selanjutnya: 5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan]]

---

## 5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan

### 5.1 Keputusan Forwarding Host, Default Gateway, dan Host Routing Table

Setiap perangkat pengirim (*source host*) dapat mengirimkan paket ke tiga kategori tujuan: (1) **dirinya sendiri** (*loopback* `127.0.0.1`), (2) ***local host*** pada jaringan yang sama, atau (3) ***remote host*** pada jaringan berbeda.

```mermaid
flowchart TD
    S["Host Sumber ingin kirim paket ke Dst IP"] --> A["Hitung Network Address lokal:<br/>My_IP AND My_Mask"]
    A --> B["Hitung Network tujuan:<br/>Dst_IP AND My_Mask"]
    B --> C{"Net_Lokal == Net_Tujuan?"}
    C -->|"Ya (Local Host)"| L["Kirim langsung di LAN via MAC tujuan<br/>(resolusi via ARP)"]
    C -->|"Tidak (Remote Host)"| R{"Default Gateway<br/>terkonfigurasi?"}
    R -->|"Ya"| GW["Kirim frame L2 ke MAC Default Gateway<br/>(Router meneruskan ke jaringan luar)"]
    R -->|"Tidak / Down"| ERR["Paket gagal keluar jaringan lokal"]
```

![[kdjk-k10-default-gateway-host-route-20.png]]

> [!NOTE] Analisis Teknis Diagram: Peran Default Gateway pada Jaringan Lokal
> - **Topologi:** *PC1* (`192.168.10.10/24`) dan *PC2* (`192.168.10.15/24`) berada pada rute jaringan lokal `192.168.10.0/24` (*Direct Connection*), sedangkan antarmuka lokal router *R1* menggunakan alamat `192.168.10.1`.
> - **Mekanisme Konfigurasi:** Pada IPv4, alamat *default gateway* (`192.168.10.1`) diberikan secara dinamis via **DHCP** atau dikonfigurasi manual (sedangkan pada IPv6 diiklankan langsung oleh router via *Router Advertisement*). Konfigurasi *default gateway* menciptakan entri **default route** (`0.0.0.0/0`) di dalam *routing table* PC (yang pada Windows dapat diperiksa menggunakan perintah `route print` atau `netstat -r`).

---

### 5.2 Studi Kasus Topologi Multi-Jaringan dan Pembahasan Assignment

![[kdjk-k10-topologi-classful-router-11.png]]

> [!NOTE] Analisis Teknis Diagram: Konsep Multi-Homed Router dan Pemetaan Tabel Network–Node
> - **Topologi Kiri:** Dua segmen bus *Ethernet* (**Network 1** dan **Network 2**) dihubungkan oleh satu router pusat, sementara antarmuka ketiga router mengarah ke **Network 3**.
> - **Tabel Kanan (Relasi `Network` $\leftrightarrow$ `Node`):**
>   - **Network 1:** Memuat node `1` (antarmuka router `1.1`), `2` (host `1.2`), dan `3` (host `1.3`).
>   - **Network 2:** Memuat node `1` (antarmuka router `2.1`), `2` (host `2.2`), dan `3` (host `2.3`).
>   - **Network 3:** Memuat node `1` (antarmuka router `3.1`).
> - **Implikasi Teknis:** Satu router tunggal memiliki **tiga identitas alamat IP berbeda** (`1.1`, `2.1`, `3.1`), masing-masing sesuai dengan identitas jaringan fisik tempat antarmuka tersebut terhubung.

![[kdjk-k10-studi-kasus-tiga-jaringan-13.png]]

> [!NOTE] Analisis Teknis Diagram: Studi Kasus Penentuan NetID dan HostID pada Tiga Segmen Kelas C
> - **Analisis Topologi (Slide 100–104):** Dua router menghubungkan tiga segmen jaringan independen yang masing-masing bertipe **Kelas C (`/24`)** karena oktet pertamanya `203` ($\in [192, 223]$):
>   - **Segmen A (Kiri):** Alamat `203.130.224.0/24` $\rightarrow$ *NetID* = `203.130.224`, *HostID* valid = `1 s.d. 254` ($254$ host).
>   - **Segmen B (Tengah, tautan antar-router):** Alamat `203.130.240.0/24` $\rightarrow$ *NetID* = `203.130.240`, *HostID* valid = `1 s.d. 254` (digunakan oleh 2 *interface* router yang saling berhadapan).
>   - **Segmen C (Kanan):** Alamat `203.130.236.0/24` $\rightarrow$ *NetID* = `203.130.236`, *HostID* valid = `1 s.d. 254`.

**Pembahasan Assignment #1 (Slide 105 — Klasifikasi IP Publik vs IP Privat RFC 1918):**

| No. | Alamat IP | Klasifikasi | Alasan Teknis |
| :-: | :--- | :---: | :--- |
| 1 | `202.230.12.2` | **PUBLIK** | Di luar 3 blok RFC 1918 (Kelas C publik) |
| 2 | `8.8.8.8` | **PUBLIK** | Kelas A publik (Google Public DNS) |
| 3 | `10.8.8.8` | **PRIVAT** | Berada pada blok `10.0.0.0/8` (`10.0.0.0 – 10.255.255.255`) |
| 4 | `8.8.4.4` | **PUBLIK** | Kelas A publik (Google Public DNS) |
| 5 | `192.167.8.1` | **PUBLIK** | Hati-hati jebakan: oktet kedua `167`, bukan `168`! |
| 6 | `192.168.3.3` | **PRIVAT** | Berada pada blok `192.168.0.0/16` |
| 7 | `1.1.1.3` | **PUBLIK** | Kelas A publik |
| 8 | `172.16.16.8` | **PRIVAT** | Berada pada blok `172.16.0.0/12` (`172.16.0.0 – 172.31.255.255`) |
| 9 | `172.17.16.8` | **PRIVAT** | Oktet kedua `17` $\in [16, 31]$, sehingga masih di dalam `172.16.0.0/12` |
| 10 | `191.108.3.3` | **PUBLIK** | Kelas B publik (di luar `172.16–172.31` dan `192.168`) |

**Pembahasan Assignment #2 (Slide 106 — Penentuan Kelas, NetID, dan HostID):**
1. `216.239.38.120` $\rightarrow$ Oktet pertama `216` $\in [192, 223]$ $\Rightarrow$ **Kelas C**, *Network* = `216.239.38.0`, *HostID* = `120`.
2. `8.8.8.8` $\rightarrow$ Oktet pertama `8` $\in [1, 126]$ $\Rightarrow$ **Kelas A**, *Network* = `8.0.0.0`, *HostID* = `8.8.8`.
3. `190.130.17.5` $\rightarrow$ Oktet pertama `190` $\in [128, 191]$ $\Rightarrow$ **Kelas B**, *Network* = `190.130.0.0`, *HostID* = `17.5`.

---

### 5.3 Konfigurasi Klien TCP/IP dan Utilitas Pengujian Jaringan

Pada studi kasus konfigurasi klien (*Windows 9x*, slide 107–116), parameter wajib yang diisikan pada properti TCP/IP meliputi **IP Address** (mis. `10.0.0.31`), **Subnet Mask** (mis. `255.0.0.0`), **Default Gateway** (mis. `10.2.2.4`), serta identitas host/domain (*Computer Name*, *Workgroup*, *Domain*). Setelah konfigurasi diterapkan, verifikasi bertahap dilakukan menggunakan utilitas jaringan:

| Utilitas (Windows / Linux) | Fungsi Diagnostik | Contoh Skenario Pengujian Berjenjang (Slide 119–122) |
| :--- | :--- | :--- |
| **`ping`** | Menguji keterjangkauan host dan RTT berbasis ICMP Echo Request/Reply | 1. `ping 127.0.0.1` $\rightarrow$ uji tumpukan TCP/IP lokal (*loopback*; gagal memunculkan `Destination host unreachable`).<br/>2. `ping 10.0.0.31` $\rightarrow$ uji fungsi kartu jaringan (**NIC**).<br/>3. `ping 10.2.2.4` $\rightarrow$ uji konektivitas jaringan ke *gateway*/jaringan `10.2.2.0/8`. |
| **`tracert` / `traceroute`** | Melacak urutan *hop* router dari sumber ke tujuan | Mengidentifikasi di router mana paket terputus atau mengalami lonjakan *delay*. |
| **`ipconfig` / `ifconfig`** | Menampilkan konfigurasi alamat IP, *subnet mask*, dan *default gateway* tiap adapter | Memverifikasi parameter alamat lokal host sudah sesuai subnet. |
| **`netstat` / `route print`** | Menampilkan koneksi aktif, statistik protokol, dan *host routing table* (`netstat -r`) | Memeriksa apakah *default route* (`0.0.0.0`) sudah terpasang ke *gateway* yang benar. |

> [!navigasi] Navigasi Subbab
> [[#4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat|Sebelumnya: 4. Pengalamatan IPv4: Classful, Operasi Bitwise, dan IP Privat]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#6. Protokol Internet Generasi Berikutnya: IPv6|Selanjutnya: 6. Protokol Internet Generasi Berikutnya: IPv6]]

---

## 6. Protokol Internet Generasi Berikutnya: IPv6

### 6.1 Motivasi Transisi IPv6: Deplesi IPv4, NAT, dan Era IoT

**IPv6** dirancang sebagai penerus IPv4 karena tiga faktor pendorong utama:
1. **Kehabisan Ruang Alamat IPv4 (*IPv4 Exhaustion*):** Ruang 32-bit IPv4 hanya menyediakan $2^{32} \approx 4{,}3\text{ miliar}$ alamat. Seluruh *Regional Internet Registry* (RIR) telah memasuki fase deplesi stok IPv4 publik.
2. **Keterbatasan NAT:** Pemakaian NAT untuk menghemat IPv4 menambah kompleksitas *state* di router perbatasan dan mengganggu konektivitas *end-to-end* sejati.
3. **Ledakan *Internet of Things* (IoT):** Internet modern tidak lagi hanya melayani komputer, tablet, dan *smartphone*, tetapi juga miliaran perangkat bersensor—mulai dari kendaraan, perangkat biomedis, peralatan rumah tangga, hingga pemantau ekosistem—yang membutuhkan pengalamatan skala masif.

Dengan panjang alamat **$128\text{ bit}$**, kapasitas total ruang alamat IPv6 mencapai:

$$N_{\text{IPv6}} = 2^{128} \approx 3{,}4 \times 10^{38} \text{ alamat } (\approx 340\text{ undecillion alamat})$$

*Keterangan:*
- $N_{\text{IPv6}}$ : Total kombinasi alamat unik yang disediakan arsitektur IPv6 (bandingkan dengan $2^{32} = 4.294.967.296$ pada IPv4).

![[kdjk-k10-rir-ipv4-exhaustion-ipv6-21.png]]

> [!NOTE] Analisis Teknis Diagram: Peta Tanggal Habisnya Stok IPv4 pada Lima RIR Dunia
> - **LACNIC** (Amerika Latin & Karibia): April 2011.
> - **RIPE NCC** (Eropa, Timur Tengah, Asia Tengah): September 2012.
> - **APNIC** (Asia-Pasifik, termasuk Indonesia): Juni 2014.
> - **ARIN** (Amerika Utara): Juli 2015.
> - **AfriNIC** (Afrika): Proyeksi habis 2020.
> - **Implikasi Teknis:** Habisnya alokasi IPv4 di kelima RIR mendorong operator seluler, ISP utama, dan penyedia konten (*YouTube*, *Facebook*, *Netflix*, *Microsoft*, *LinkedIn*) melakukan migrasi menuju IPv6.

---

### 6.2 Format Pengalamatan IPv6 128-Bit (Hextet dan Preferred Format)

Alamat IPv6 sepanjang **128 bit** ditulis sebagai untai angka **heksadesimal** (tidak peka huruf besar/kecil, `a–f` atau `A–F`). Karena setiap 1 digit heksadesimal merepresentasikan **$4\text{ bit}$**, maka 128 bit terdiri atas **$32\text{ digit heksadesimal}$**.

Dalam **Preferred Format** (format penuh), ke-32 digit heksadesimal tersebut dibagi menjadi **8 segmen 16-bit** yang disebut **hextet** (masing-masing berisi 4 digit heksadesimal `0000` hingga `ffff`) dan dipisahkan dengan tanda titik dua (`:`):

$$\underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}} : \underbrace{x}_{16\text{ bit}}$$

![[kdjk-k10-ipv6-format-hextet-128bit-22.png]]

> [!NOTE] Analisis Teknis Diagram: Dekomposisi Alamat IPv6 128-Bit Menjadi Hextet dan Bit Biner
> - **Tingkat Atas:** Alamat IPv6 utuh tersusun atas 8 blok `X` yang dipisahkan titik dua (`:`).
> - **Tingkat Tengah:** Setiap `X` (**1 hextet**) bernilai antara `0000` hingga `ffff` dalam heksadesimal.
> - **Tingkat Bawah:** 1 *hextet* ($4\text{ digit heksadesimal}$) tepat setara dengan **$4 \times 4 = 16\text{ digit biner}$** (`0000 0000 0000 0000` hingga `1111 1111 1111 1111`).
> - **Contoh Preferred Format (Slide 30):** `2001:0db8:0000:1111:0000:0000:0000:0200`, `fe80:0000:0000:0000:0000:0000:0000:0001` (*link-local*), `0000:0000:0000:0000:0000:0000:0000:0001` (*loopback*), `0000:0000:0000:0000:0000:0000:0000:0000` (*unspecified*).

---

### 6.3 Dua Aturan Kompresi Alamat IPv6

Agar alamat IPv6 sepanjang 32 karakter heksadesimal mudah dibaca dan ditulis (*compressed format*), berlaku **dua aturan kompresi standar**:

1. **Rule 1 — *Omit Leading Zeros* (Menghilangkan Angka `0` di Awal Hextet):**
   Angka `0` di depan (*leading zeros*) pada setiap *hextet* boleh dihilangkan, **namun angka `0` di belakang (*trailing zeros*) TIDAK boleh dihapus** karena akan menimbulkan ambiguitas nilai. Jika satu *hextet* berisi `0000`, disisakan satu angka `0`.
   - `01ab` $\rightarrow$ `1ab`
   - `09f0` $\rightarrow$ `9f0`
   - `0a00` $\rightarrow$ `a00` (dua nol di belakang tetap dipertahankan!)
   - `00ab` $\rightarrow$ `ab`
   - *Contoh Penuh:* `2001:0db8:0000:1111:0000:0000:0000:0200` $\xrightarrow{\text{Rule 1}}$ `2001:db8:0:1111:0:0:0:200`
2. **Rule 2 — *Double Colon* (`::`):**
   Tanda titik dua ganda (`::`) dapat menggantikan **satu rangkaian berurutan** (*single contiguous string*) yang terdiri atas satu atau lebih *hextet* bernilai nol semua (`0000` / `0`).
   - **Batasan Mutlak:** Tanda `::` **hanya boleh digunakan SATU KALI** dalam satu alamat IPv6 (jika muncul dua kali seperti `2001:db8::abcd::1234`, menjadi tidak valid/ambigu karena jumlah *hextet* yang terkompresi tidak dapat ditentukan secara unik).
   - *Contoh Lanjutan:* `2001:db8:0:1111:0:0:0:200` $\xrightarrow{\text{Rule 2}}$ **`2001:db8:0:1111::200`**.
   - *Contoh Lain:* `2001:db8:cafe:1:0:0:0:1` $\rightarrow$ **`2001:db8:cafe:1::1`**.

---

### 6.4 IPv6 Prefix Length, Interface ID, dan Komparasi IPv4 vs IPv6

Berbeda dengan IPv4 yang mengenal *dotted-decimal subnet mask*, IPv6 hanya menggunakan **prefix length** dalam notasi garis miring (`/<panjang>`), dengan rentang **`/0` hingga `/128`**. Untuk sebagian besar jaringan LAN modern, sangat direkomendasikan menggunakan pembagian seimbang **`/64`**, yakni **64 bit Network Prefix** dan **64 bit Interface ID**.

![[kdjk-k10-ipv6-prefix-length-interface-id-23.png]]

> [!NOTE] Analisis Teknis Diagram: Pembagian Alamat IPv6 64-Bit Prefix dan 64-Bit Interface ID
> - **Contoh:** Alamat `2001:db8:a::/64` (bentuk penuh: `2001:0db8:000a:0000:0000:0000:0000:0000`).
> - **64 Bit Pertama (*Prefix*):** `2001:0db8:000a:0000` (4 *hextet* awal) mengidentifikasi jaringan/subnet.
> - **64 Bit Kedua (*Interface ID*):** `0000:0000:0000:0000` (4 *hextet* akhir) mengidentifikasi antarmuka spesifik pada jaringan tersebut (setara peran *HostID* pada IPv4).

**Tabel Perbandingan IPv4 vs IPv6:**

| Dimensi Perbandingan | IPv4 | IPv6 |
| :--- | :--- | :--- |
| **Panjang Alamat** | $32\text{ bit}$ ($4\text{ bytes}$) | $128\text{ bit}$ ($16\text{ bytes}$) |
| **Kapasitas Alamat** | $2^{32} \approx 4{,}3 \times 10^9$ | $2^{128} \approx 3{,}4 \times 10^{38}$ ($\approx 340$ undecillion) |
| **Format Notasi** | Desimal bertitik (*dotted-decimal*), mis. `192.168.10.10` | 8 *hextet* heksadesimal dipisah `:`, mis. `2001:db8:0:1111::200` |
| **Penanda Bagian Jaringan** | *Subnet mask* (`255.255.255.0`) atau *prefix* (`/24`) | Hanya *prefix length* (`/0`–`/128`), standar LAN `/64` |
| **Penentuan *Local vs Remote* di Host** | Menggunakan *bitwise AND* alamat IP dengan *subnet mask* lokal | Router lokal mengiklankan *network prefix* via *Router Advertisement* |
| **Kebutuhan NAT** | Wajib secara luas karena alamat publik habis | Tidak dibutuhkan untuk mengatasi kelangkaan alamat (tiap perangkat bisa beralamat publik) |

> [!navigasi] Navigasi Subbab
> [[#5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan|Sebelumnya: 5. Default Gateway, Studi Kasus Topologi, dan Diagnostik Jaringan]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K10: Arsitektur TCP/IP, Protokol Internet (IPv4), dan IPv6</b>"]

    Root --> B1["<b>1. Fundamental & Arsitektur TCP/IP</b>"]
    Root --> B2["<b>2. Protokol IPv4: Layanan & Header</b>"]
    Root --> B3["<b>3. Enkapsulasi, MTU & Fragmentasi</b>"]
    Root --> B4["<b>4. Pengalamatan Classful & Privat</b>"]
    Root --> B5["<b>5. Default Gateway & Diagnostik</b>"]
    Root --> B6["<b>6. Protokol Internet IPv6</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Internetworking (Internet vs internet)</b><br/>- Menyatukan LAN/WAN heterogen dengan antarmuka seragam<br/>- RFC 675: internet (grup jaringan) vs Internet (global)"]
    B1 --> B1_2["<b>OSI 7-Layer vs TCP/IP 4-Layer</b><br/>- TCP/IP gabung L5-L7 jadi Application & L1-L2 jadi Net Interface<br/>- Narrow waist IP didukung ICMP, IGMP, ARP, RARP"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Model Layanan IPv4</b><br/>- Best-effort (unreliable), connectionless, datagram-based<br/>- Paket bisa hilang, terduplikasi, atau tiba tak berurutan"]
    B2 --> B2_2["<b>Header IPv4 & Checksum</b><br/>- Min 20 byte: Version, IHL, DSCP/ECN, TTL, Protocol, Src/Dst<br/>- Checksum 16-bit 1's complement dihitung ulang di tiap router"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Enkapsulasi & 3 Tingkat Alamat</b><br/>- L4 Segment (Port) -> L3 Packet (IP) -> L2 Frame (MAC + FCS)<br/>- Pemisahan IP & MAC membuat routing sederhana & tahan ganti NIC"]
    B3 --> B3_2["<b>MTU & Fragmentasi IP</b><br/>- Jika Datagram > MTU, router pecah dg payload kelipatan 8 byte<br/>- Gunakan Ident, Flags (DF/MF), Offset; reassembly di tujuan"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Classful A–E & Bitwise AND</b><br/>- A (/8), B (/16), C (/24), D (Multicast), E (Experimental)<br/>- Network Address = IPv4 AND Subnet Mask"]
    B4 --> B4_2["<b>Masalah Classful & IP Privat</b><br/>- Boros alamat & broadcast domain besar diatasi subnetting<br/>- Blok RFC 1918 (10/8, 172.16/12, 192.168/16) butuh NAT ke publik"]

    %% Kartu Penjelas Subbab 5
    B5 --> B5_1["<b>Default Gateway & Routing Host</b><br/>- Host cek subnet lokal via AND; tujuan jauh dikirim ke Gateway<br/>- Tabel rute host dilihat lewat route print atau netstat -r"]
    B5 --> B5_2["<b>Pengujian Bertahap Klien</b><br/>- ping 127.0.0.1 (stack lokal) -> ping IP NIC -> ping gateway<br/>- Didampingi tracert/traceroute dan ipconfig/ifconfig"]

    %% Kartu Penjelas Subbab 6
    B6 --> B6_1["<b>Motivasi & Struktur 128-Bit IPv6</b><br/>- Atasi habisnya IPv4 di RIR, isu NAT, dan lonjakan IoT<br/>- 8 hextet heksadesimal (16 bit/hextet), total 2^128 alamat"]
    B6 --> B6_2["<b>Kompresi & Prefix Length</b><br/>- Rule 1: hapus leading zero; Rule 2: :: dipakai maks 1 kali<br/>- Standar LAN /64: 64-bit Prefix + 64-bit Interface ID"]
```

> [!navigasi] Navigasi Subbab
> [[#6. Protokol Internet Generasi Berikutnya: IPv6|Sebelumnya: 6. Protokol Internet Generasi Berikutnya: IPv6]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[Sesi UTS_KDJK|Halaman Utama Mata Kuliah]]
