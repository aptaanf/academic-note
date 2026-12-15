---
title: "Protokol Keamanan Jaringan: Vektor Ancaman, Serangan TCP/IP, Arsitektur Firewall, dan Kriptografi"
course: "Komunikasi Data dan Jaringan Komputer"
meeting: "K14"
tags:
  - course/kdjk
  - type/lecture-notes
  - semester-5
date_created: 2026-12-15
---

# K14: Protokol-protokol Sekuriti (Pengantar Keamanan Jaringan & Kriptografi)

> [!navigasi] Navigasi Materi
> ◀️ **Sebelumnya:** [[K13_Arsitektur_Jaringan_Lanjut_ATM_MPLS_dan_IntServ_RSVP|K13: Arsitektur Jaringan Lanjut]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K15 - Manajemen Jaringan dan QoS.pdf|K15: Manajemen Jaringan dan QoS]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan **Pertemuan ke-14 (K14)** memadukan fondasi **Pengantar Sistem Keamanan Jaringan** dan **Konsep Keamanan Jaringan & Kriptografi** untuk melindungi infrastruktur komputer serta data yang melintas di dalam maupun di luar organisasi. Pembahasan mencakup enam pilar utama: (1) terminologi dasar risiko siber, vektor serangan internal/eksternal, *Data Loss Prevention (DLP)*, *Disaster Timeline*, serta aktor ancaman; (2) klasifikasi serangan pasif dan aktif, ragam *malware* (*virus, Trojan horse, worm, ransomware, rootkit*), rekayasa sosial, dan DoS/DDoS; (3) kerentanan spesifik protokol **IP/ICMP**, **TCP/UDP** (*SYN flood, TCP reset, session hijacking, UDP flood*), dan layanan inti (**ARP poisoning**, **DNS tunneling/amplification**, **DHCP spoofing**); (4) layanan keamanan **ITU-T X.800**, triad **CIA**, dan strategi **Defense-in-Depth** (IDS/IPS, ESA/WSA); (5) jenis serta arsitektur **Firewall** (*Application Proxy, Packet Filtering, Circuit-Level*, hingga arsitektur dua lapis/DMZ); dan (6) mekanisme **Kriptografi** modern (**MD5/SHA-2**, **HMAC**, enkripsi simetris **AES/3DES/SEAL/RC4**, enkripsi asimetris **RSA/DSA/ECC**, dan pertukaran kunci **Diffie-Hellman**).

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fundamental Keamanan Jaringan, Vektor Ancaman, dan Aktor Ancaman|1. Fundamental Keamanan Jaringan, Vektor Ancaman, dan Aktor Ancaman]]
>   - [[#1.1 Paradigma Dunia Siber, Istilah Kunci Keamanan, dan Risiko|1.1 Paradigma Dunia Siber, Istilah Kunci Keamanan, dan Risiko]]
>   - [[#1.2 Vektor Serangan, Kehilangan Data (DLP), Disaster Timeline, dan Statistik Insiden|1.2 Vektor Serangan, Kehilangan Data (DLP), Disaster Timeline, dan Statistik Insiden]]
>   - [[#1.3 Studi Kasus Keamanan di Indonesia, Aktor Ancaman, dan Perkakas Keamanan|1.3 Studi Kasus Keamanan di Indonesia, Aktor Ancaman, dan Perkakas Keamanan]]
> - [[#2. Taksonomi Serangan Jaringan, Malware, dan Rekayasa Sosial|2. Taksonomi Serangan Jaringan, Malware, dan Rekayasa Sosial]]
>   - [[#2.1 Ancaman vs Serangan, Serangan Pasif vs Aktif, dan Delapan Teknik Serangan|2.1 Ancaman vs Serangan, Serangan Pasif vs Aktif, dan Delapan Teknik Serangan]]
>   - [[#2.2 Ekosistem Malware: Virus, Trojan Horse, Worm, Ransomware, dan Rootkit|2.2 Ekosistem Malware: Virus, Trojan Horse, Worm, Ransomware, dan Rootkit]]
>   - [[#2.3 Reconnaissance, Access Attacks, Social Engineering, dan DoS/DDoS|2.3 Reconnaissance, Access Attacks, Social Engineering, dan DoS/DDoS]]
> - [[#3. Kerentanan Protokol IP, TCP/UDP, dan Layanan Jaringan (ARP, DNS, DHCP)|3. Kerentanan Protokol IP, TCP/UDP, dan Layanan Jaringan (ARP, DNS, DHCP)]]
>   - [[#3.1 Kerentanan IPv4/IPv6, Serangan ICMP, Smurf Amplification, dan Address Spoofing|3.1 Kerentanan IPv4/IPv6, Serangan ICMP, Smurf Amplification, dan Address Spoofing]]
>   - [[#3.2 Kerentanan Lapisan Transport: TCP Three-Way Handshake, SYN Flood, Reset, Hijacking, dan UDP Flood|3.2 Kerentanan Lapisan Transport: TCP Three-Way Handshake, SYN Flood, Reset, Hijacking, dan UDP Flood]]
>   - [[#3.3 Eksploitasi Layanan Jaringan: ARP Cache Poisoning, Serangan DNS, dan DHCP Spoofing|3.3 Eksploitasi Layanan Jaringan: ARP Cache Poisoning, Serangan DNS, dan DHCP Spoofing]]
> - [[#4. Layanan Keamanan (CIA Triad & ITU-T X.800) dan Defense-in-Depth|4. Layanan Keamanan (CIA Triad & ITU-T X.800) dan Defense-in-Depth]]
>   - [[#4.1 Triad CIA dan Enam Aspek Layanan Keamanan ITU-T X.800|4.1 Triad CIA dan Enam Aspek Layanan Keamanan ITU-T X.800]]
>   - [[#4.2 Pendekatan Defense-in-Depth, IDS/IPS, dan Content Security Appliances|4.2 Pendekatan Defense-in-Depth, IDS/IPS, dan Content Security Appliances]]
> - [[#5. Arsitektur dan Strategi Implementasi Firewall|5. Arsitektur dan Strategi Implementasi Firewall]]
>   - [[#5.1 Konsep Dasar dan Tiga Tipe Firewall (Application Proxy, Packet Filtering, Circuit-Level)|5.1 Konsep Dasar dan Tiga Tipe Firewall (Application Proxy, Packet Filtering, Circuit-Level)]]
>   - [[#5.2 Strategi Arsitektur Firewall Tunggal vs Dua Lapis (DMZ)|5.2 Strategi Arsitektur Firewall Tunggal vs Dua Lapis (DMZ)]]
> - [[#6. Kriptografi untuk Komunikasi Jaringan yang Aman|6. Kriptografi untuk Komunikasi Jaringan yang Aman]]
>   - [[#6.1 Empat Elemen Komunikasi Aman, Fungsi Hash (MD5, SHA-1, SHA-2), dan HMAC|6.1 Empat Elemen Komunikasi Aman, Fungsi Hash (MD5, SHA-1, SHA-2), dan HMAC]]
>   - [[#6.2 Enkripsi Simetris vs Asimetris: DES, 3DES, AES, SEAL, RC4, RSA, DSA, dan ECC|6.2 Enkripsi Simetris vs Asimetris: DES, 3DES, AES, SEAL, RC4, RSA, DSA, dan ECC]]
>   - [[#6.3 Protokol Pertukaran Kunci Diffie-Hellman (DH)|6.3 Protokol Pertukaran Kunci Diffie-Hellman (DH)]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fundamental Keamanan Jaringan, Vektor Ancaman, dan Aktor Ancaman

### 1.1 Paradigma Dunia Siber, Istilah Kunci Keamanan, dan Risiko

Pertumbuhan Internet secara eksponensial memicu munculnya **Cyber World** dan **Cyber Crime**. Berbeda dengan dunia fisik, dunia siber (*Internet*) **tidak mengenal batas ruang, tidak mengenal batas waktu, dan sulit diatur oleh yurisdiksi tunggal**. Secara ekstrem, satu-satunya cara agar data aman $100\%$ adalah menempatkan komputer *stand-alone* tanpa koneksi jaringan, tanpa media eksternal (*flashdisk*/harddisk eksternal), dan mengunci rapat ruang kerjanya. Begitu sebuah komputer terhubung ke Internet, tidak ada pihak yang dapat menjamin keamanan mutlak $100\%$, sehingga organisasi harus mengelola risiko secara terstruktur.

Enam istilah keamanan inti yang wajib dipahami oleh pengelola jaringan:

| Istilah Keamanan | Definisi Teknis |
| :--- | :--- |
| **Assets (*Aset*):** | Segala sesuatu yang bernilai bagi organisasi, meliputi manusia, perangkat keras, sumber daya sistem, dan informasi/data (yang nilainya dapat berubah terhadap waktu, seperti soal ujian atau kurs mata uang). |
| **Vulnerability (*Kerentanan*):** | Kelemahan pada desain, implementasi, atau konfigurasi suatu sistem yang berpotensi dieksploitasi oleh ancaman. |
| **Threat (*Ancaman*):** | Potensi bahaya terhadap aset, data, atau fungsionalitas jaringan. |
| **Exploit (*Eksploitasi*):** | Mekanisme, kode, atau teknik yang secara aktif memanfaatkan sebuah *vulnerability*. |
| **Mitigation (*Mitigasi*):** | Langkah penanggulangan strategis, operasional, maupun teknis guna menurunkan probabilitas terjadinya atau tingkat keparahan suatu ancaman/risiko. |
| **Risk (*Risiko*):** | Probabilitas bahwa suatu *threat* akan mengeksploitasi *vulnerability* milik sebuah *asset* dan menimbulkan dampak negatif bagi organisasi (diukur dari kemungkinan kejadian dikalikan konsekuensinya). |

---

### 1.2 Vektor Serangan, Kehilangan Data (DLP), Disaster Timeline, dan Statistik Insiden

![[kdjk-k14-vektor-serangan-jaringan-08.png]]

**Analisis Teknis Vektor Serangan Jaringan (*Internal vs External Threats*):**
Diagram di atas memperlihatkan dua jalur utama (*attack vectors*) yang dimanfaatkan oleh aktor ancaman untuk mencapai sebuah *Compromised Host*:
- **Ancaman Eksternal (*External Threat*):** Berasal dari luar perimeter organisasi (Internet) dan umumnya harus terlebih dahulu menembus lapisan *firewall* atau router tepi.
- **Ancaman Internal (*Internal Threat*):** Berasal dari pengguna di dalam jaringan internal. Ancaman internal berpotensi menimbulkan **kerusakan yang jauh lebih besar** dibanding ancaman eksternal karena pengguna internal memiliki akses fisik langsung ke gedung, perangkat infrastruktur, serta segmen LAN internal tanpa terhalang *firewall* luar.

**Kehilangan Data (*Data Loss / Exfiltration*) dan Pengendalian DLP:**
Kebocoran atau hilangnya data sensitif berdampak pada kerusakan reputasi merek, hilangnya keunggulan kompetitif, hilangnya pelanggan dan pendapatan, sanksi hukum/denda perdata, serta biaya pemulihan insiden yang tinggi. Kontrol **Data Loss Prevention (DLP)** memitigasi enam vektor kebocoran utama: *Email/Social Networking* (penyadapan pesan), *Unencrypted Devices* (perangkat tanpa enkripsi), *Cloud Storage Devices* (konfigurasi akses awan lemah), *Removable Media* (transfer tak sah atau hilangnya USB drive), *Hard Copy* (dokumen sensitif tidak dihancurkan/*shredded*), dan *Improper Access Control* (kata sandi lemah atau bocor).

![[kdjk-k14-disaster-timeline-01.png]]

**Analisis Teknis *Disaster Timeline* dan Sumber Insiden (Survei CSI):**
Garis waktu di atas membagi siklus manajemen insiden menjadi dua fase krusial relatif terhadap titik **DISASTER**:
1. **Pre-Disaster (*Risk Prevention* — Hijau):** Upaya pencegahan proaktif sebelum serangan/bencana terjadi. Fase ini sangat krusial karena beberapa insiden **sukar diproteksi jika sudah terlanjur terjadi** (misalnya perusakan data oleh *cracker* atau pengacakan nomor PIN).
2. **Post-Disaster (*Disaster Recovery* — Merah):** Pemulihan sistem, pencadangan, dan kesinambungan layanan setelah insiden menimpa.

Berdasarkan data *CSI Computer Crime and Security Survey*, distribusi sumber gangguan/bencana menunjukkan bahwa ancaman tidak selalu berasal dari peretas luar: *System Downtimes or Failures* ($72\%$), *Inadvertent Errors / kesalahan tak sengaja* ($71\%$), *Viruses* ($46\%$), *Malicious Acts by Employees* ($29\%$), *Malicious Acts by Outsiders* ($19\%$), *Natural Disasters* ($17\%$), *Unknown Source* ($15\%$), dan *Industrial Espionage* ($8\%$).

---

### 1.3 Studi Kasus Keamanan di Indonesia, Aktor Ancaman, dan Perkakas Keamanan

- **Studi Kasus Lokal:**
  1. ***Typosquatting* KlikBCA:** Pelaku mendaftarkan domain "plesetan" (seperti `clickbca.com`, `bcaclick.com`, `kilkbca.com`, `cilckbca.com`) seharga terjangkau untuk menjebak nasabah yang salah ketik dari domain asli `www.klikbca.com`, sehingga pelaku memanen kode akses/PIN, nomor rekening, dan kata sandi ratusan nasabah (*cybersquatting* juga terjadi seperti calo tiket domain).
  2. **Pencurian PIN ATM/Kartu Kredit:** Penggunaan kamera nirkabel tersembunyi (*wireless camera*) untuk mengintip PIN nasabah. Pada laporan historis tahun 2004, tingginya persentase transaksi curang (*fraud*) membuat transaksi kartu kredit dan alamat IP asal Indonesia sempat diblokir di sejumlah layanan Amerika Serikat.
- **Spektrum Aktor Ancaman (*Threat Actors*):**
  - *White Hat Hackers* (peretas etis yang melaporkan celah ke pengembang sebelum dieksploitasi), *Gray Hat Hackers* (mungkin membobol tanpa motif keuntungan/kerusakan lalu mengungkap celahnya), dan *Black Hat Hackers* (kriminal tidak etis bermotif keuntungan pribadi atau perusakan).
  - Evolusi istilah modern: *Script Kiddies* (pengguna pemula yang menjalankan skrip eksploitasi jadi), *Vulnerability Broker* (penemu celah yang menjual/melaporkan ke vendor demi hadiah), *Hacktivists* (protes politik/sosial via pembobolan, mis. *Anonymous* atau *Syrian Electronic Army*), *Cyber Criminals* (ekonomi bawah tanah jual-beli *botnet*, *zero-day*, trojan perbankan), dan *State-Sponsored Hackers* (spionase/sabotase antarnegara memanfaatkan *zero-day vulnerabilities*, seperti *Stuxnet* terhadap fasilitas pengayaan nuklir Iran).
- **Kategori Perkakas Keamanan / Uji Penetrasi (*Penetration Testing Tools*):** Perkakas modern bersifat makin otomatis dan digunakan baik oleh *white hat* maupun *black hat*, meliputi *Password Crackers* (John the Ripper, Ophcrack, THC Hydra), *Wireless Hacking Tools* (Aircrack-ng, Kismet), *Network Scanners* (Nmap), *Packet Crafting* (Hping, Scapy, Netcat), *Packet Sniffers* (Wireshark, Tcpdump, Ettercap, SSLstrip), *Rootkit Detectors* (AIDE, Netfilter), *Fuzzers* (Skipfish, W3af), *Forensic Tools* (Sleuth Kit, Maltego), *Debuggers* (GDB, IDA Pro), *Hacking OS* (Kali Linux), *Encryption Tools* (VeraCrypt, OpenSSH, OpenSSL, OpenVPN), *Exploitation Frameworks* (Metasploit, Sqlmap, SET), dan *Vulnerability Scanners* (Nessus, OpenVAS).

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ▶️ **Lanjut ke Bab 2:** [[#2. Taksonomi Serangan Jaringan, Malware, dan Rekayasa Sosial|Taksonomi Serangan & Malware]]

---

## 2. Taksonomi Serangan Jaringan, Malware, dan Rekayasa Sosial

### 2.1 Ancaman vs Serangan, Serangan Pasif vs Aktif, dan Delapan Teknik Serangan

Secara konseptual, **Ancaman (*Threat*)** adalah kemungkinan bahaya akibat kelemahan sistem (bersifat potensial, baik coba-coba amatir maupun profesional), sedangkan **Serangan (*Attack*)** adalah aksi nyata yang terencana, disengaja, merusak, dan berasal dari ancaman "cerdas" yang memiliki pengetahuan metode serta teknik penghindaran deteksi.

![[kdjk-k14-serangan-pasif-snooping-eavesdropping-02.png]]

**Analisis Teknis Aspek Serangan Pasif (*Snooping* vs *Eavesdropping*):**
Gambar di atas membandingkan dua varian serangan pasif oleh pihak ketiga (**Darth**) terhadap komunikasi antara **Bob** dan **Alice** tanpa mengubah isi paket:
- **Snooping (Panel Kiri):** Darth berusaha membaca/mencuri isi pesan rahasia secara langsung dari dokumen atau paket yang dikirim Bob kepada Alice (*"read contents of message from Bob to Alice"*).
- **Eavesdropping (Panel Kanan):** Darth mendengarkan atau mengamati pola maupun percakapan lalu lintas pesan antara Bob dan Alice untuk menyimpulkan atau mencuri informasi berharga (*"observe pattern of messages from Bob to Alice"*).

Sebaliknya, **Serangan Aktif** melakukan intervensi atau modifikasi terhadap aliran informasi dan ketersediaan sistem, terdiri atas:
1. **Interception / Data Modification:** Menghentikan/menangkap informasi di tengah jalan, mengambil atau mengubah isinya, lalu meneruskannya kembali (*Man-in-the-Middle*).
2. **Denial of Service (DoS):** Melumpuhkan target (*hang*, *crash*, atau banjir trafik) sehingga pengguna sah tidak mendapat layanan.
3. **Repudiation / Penyangkalan:** Menyampaikan informasi palsu atau berpura-pura menjadi orang lain untuk mengelabui target sekaligus menyangkal jejak tindakan.

Secara operasional di jaringan, delapan tipe serangan umum meliputi: *Eavesdropping Attack*, *Data Modification Attack*, *IP Address Spoofing Attack*, *Password-Based Attacks*, *Denial of Service Attack*, *Man-in-the-Middle (MITM) Attack*, *Compromised-Key Attack* (pencurian kunci rahasia enkripsi), dan *Sniffer Attack* (penangkapan paket tidak terenkripsi).

---

### 2.2 Ekosistem Malware: Virus, Trojan Horse, Worm, Ransomware, dan Rootkit

Perangkat pengguna akhir (*end devices*) sangat rentan terhadap infeksi *malware* karena sering kali membutuhkan aksi pengguna untuk memasang celah awal:

| Kategori Malware | Mekanisme Kerja & Varian Spesifik |
| :--- | :--- |
| **Virus** *(butuh aksi manusia untuk menyebar)* | Menempelkan diri pada program, berkas, atau dokumen eksekusi. Dapat merusak/menghapus berkas, mengacaukan *booting*, mencuri info via email, atau bersembunyi (*dormant*).<br/>• **Boot sector virus:** Menyerang *boot sector*/tabel partisi.<br/>• **Firmware virus:** Menyerang *firmware* perangkat keras.<br/>• **Macro virus:** Memanfaatkan skrip makro (mis. MS Office).<br/>• **Program virus:** Menyisip ke file program eksekutabel.<br/>• **Script virus:** Menyerang penerjemah (*interpreter*) skrip OS. |
| **Trojan Horse** *(tampak berguna tapi membawa kode jahat)* | Umumnya dibundel dalam aplikasi gratis atau gim daring:<br/>• *Remote-access* (akses jarak jauh tak sah), *Data-sending* (mencuri password), *Destructive* (merusak berkas), *Proxy* (memakai PC korban sebagai peluncur serangan), *FTP* (membuka layanan transfer file ilegal), *Security software disabler* (mematikan antivirus/firewall), *DoS Trojan*, dan *Keylogger* (merekam ketikan tombol *keyboard* seperti nomor kartu kredit). |
| **Worm** | Program yang **menggandakan diri secara otomatis (*self-replicating*) melalui jaringan tanpa aksi pengguna** dengan mengeksploitasi celah perangkat lunak sah untuk melambatkan atau melumpuhkan jaringan. |
| **Ransomware** | Mengenkripsi berkas pengguna dan memblokir akses hingga korban membayar tebusan (umumnya via transfer bank atau mata uang kripto seperti Bitcoin) untuk memperoleh kunci dekripsi. |
| **Rootkit** | Memberikan hak akses tingkat administrator kepada penyerang serta memodifikasi berkas sistem, firewall, antivirus, dan perintah OS untuk menyembunyikan keberadaannya (*backdoor* guna botnet DDoS). Sering membutuhkan instalasi ulang OS total untuk pembersihan. |
| **Adware & Spyware** | **Adware** memunculkan iklan *pop-up* atau pengalihan situs paksa; **Spyware** memata-matai aktivitas penelusuran hingga mencuri data keuangan korban diam-diam. |

---

### 2.3 Reconnaissance, Access Attacks, Social Engineering, dan DoS/DDoS

Serangan jaringan dikelompokkan menjadi tiga kategori strategis: **Reconnaissance**, **Access Attacks**, dan **DoS Attacks**.

1. **Reconnaissance Attacks (*Information Gathering*):** Pemetaan awal tanpa otorisasi sebelum melancarkan serangan akses atau DoS melalui 5 langkah berurutan:
   - *Information query of a target* (mesin pencari, situs organisasi, `whois`) → *Ping sweep* (mencari alamat IP aktif) → *Port scan* (`Nmap`, `SuperScan`, `Angry IP Scanner`) → *Vulnerability scanner* (`Nessus`, `OpenVAS`, mengecek versi OS/aplikasi) → *Exploitation tools* (`Metasploit`, `Sqlmap`, `SET`).
2. **Access Attacks:** Mengeksploitasi celah otentikasi, FTP, atau web untuk masuk ke sistem dan eskalasi hak akses (*Password attacks*, *IP/MAC/DHCP Spoofing*, *Trust exploitations*, *Port redirections*, *Man-in-the-Middle*, *Buffer overflow*).

![[kdjk-k14-mitigasi-social-engineering-09.png]]

3. **Social Engineering Attacks dan Mitigasinya:** Memanipulasi psikologi manusia agar membocorkan informasi rahasia atau melakukan tindakan berbahaya, antara lain melalui *Pretexting*, *Phishing*, *Spear phishing* (tertarget), *Spam*, *Quid pro quo* (imbalan hadiah), *Baiting* (meninggalkan *flashdisk* bervirus di tempat umum), *Impersonation*, *Tailgating* (membuntuti masuk ruang aman), *Shoulder surfing* (mengintip layar/PIN), dan *Dumpster diving* (mengais tempat sampah dokumen). Diagram delapan lingkaran di atas merangkum praktik pertahanan wajib bagi setiap pengguna: tidak pernah membagikan kredensial, tidak meninggalkan catatan kredensial secara terbuka, tidak membuka email dari sumber tak tepercaya, tidak mengunggah info kerja di media sosial, tidak memakai ulang password kerja, selalu mengunci/keluar komputer saat ditinggal, selalu melaporkan orang mencurigakan, dan selalu menghancurkan dokumen rahasia sesuai kebijakan organisasi.
4. **DoS & DDoS Attacks:** Terbagi atas serangan volume trafik raksasa (*Overwhelming Quantity of Traffic*) untuk menghabiskan sumber daya CPU/bandwidth serta pengiriman paket terformat jahat (*Maliciously Formatted Packets*) yang memicu penerima *crash*. Jika dilancarkan serentak dari banyak sumber terkoordinasi (*botnet*), serangan disebut **Distributed DoS (DDoS)**.

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 1:** [[#1. Fundamental Keamanan Jaringan, Vektor Ancaman, dan Aktor Ancaman|Fundamental & Vektor Ancaman]] | ▶️ **Lanjut ke Bab 3:** [[#3. Kerentanan Protokol IP, TCP/UDP, dan Layanan Jaringan (ARP, DNS, DHCP)|Kerentanan IP, TCP/UDP & Layanan]]

---

## 3. Kerentanan Protokol IP, TCP/UDP, dan Layanan Jaringan (ARP, DNS, DHCP)

### 3.1 Kerentanan IPv4/IPv6, Serangan ICMP, Smurf Amplification, dan Address Spoofing

Kelemahan mendasar pada protokol **IPv4 maupun IPv6** adalah **IP tidak memvalidasi apakah alamat IP sumber (*source IP address*) di dalam *header* paket benar-benar berasal dari pengirim aslinya**. Celah ini membuka pintu bagi pemalsuan alamat (*IP spoofing*), *Man-in-the-Middle*, *session hijacking*, serta serangan berbasis **ICMP (ICMPv4 & ICMPv6)**.

**Lima Pesan ICMP yang Dimanfaatkan Penyerang:**
- *ICMP echo request & echo reply:* Verifikasi host aktif dan banjir DoS.
- *ICMP unreachable:* Pemetaan jaringan (*reconnaissance*) dan *port scanning*.
- *ICMP mask reply:* Memetakan *subnet mask* jaringan internal.
- *ICMP redirects:* Membujuk host target mengarahkan seluruh trafiknya melewati perangkat penyerang (serangan **MITM**).
- *ICMP router discovery:* Menyuntikkan entri rute palsu ke tabel *routing* host target.
*(Mitigasi: Terapkan filter Access Control List [ACL] ICMP secara ketat di tepi jaringan serta pantau melalui firewall dan IDS).*

![[kdjk-k14-serangan-smurf-amplifikasi-10.png]]

**Analisis Teknis Serangan Amplifikasi dan Refleksi (*Smurf Attack*):**
Gambar di atas mengilustrasikan mekanisme **Smurf Attack** yang memadukan **IP Spoofing** dengan pantulan siaran jaringan:
1. **Langkah 1:** *Threat Actor* mengirimkan sejumlah kecil paket **ICMP echo request** menuju alamat *broadcast* jaringan penguat (*amplifier network*), namun **memalsukan alamat IP sumbernya menggunakan alamat IP milik korban (`source = victim's IP`)**.
2. **Langkah 2:** Seluruh host di jaringan perantara memantulkan dan melipatgandakan **ICMP echo replies** sekaligus menuju alamat tujuan yang dipalsukan (`destination = victim's IP`), membanjiri jalur akses korban (*Victim*) hingga lumpuh. Pola amplifikasi dan refleksi modern turut memanfaatkan server terbuka berbasis **DNS** dan **NTP (*Network Time Protocol*)**.

Berdasarkan visibilitas trafik, **Address Spoofing** terbagi menjadi:
- **Non-blind spoofing:** Penyerang berada di jalur yang dapat mengamati lalu lintas bolak-balik antara host dan target, sehingga mampu menebak *sequence number* TCP, membaca status firewall, dan membajak sesi aktif.
- **Blind spoofing:** Penyerang tidak dapat melihat balasan trafik dari target; umum digunakan pada serangan banjir **DoS**.
- **MAC address spoofing:** Terjadi di dalam jaringan lokal (*Layer 2*) ketika penyerang mengubah alamat MAC kartu jaringannya agar meniru MAC perangkat target yang sah.

---

### 3.2 Kerentanan Lapisan Transport: TCP Three-Way Handshake, SYN Flood, Reset, Hijacking, dan UDP Flood

![[kdjk-k14-header-segmen-tcp-11.png]]

**Analisis Teknis Header Segmen TCP dan Enam Control Bits:**
Header TCP standar berukuran minimum **20 Byte** (terletak persis setelah *header* IP) dan memiliki field **Control Bits (6 bit)** yang mengatur siklus hidup koneksi *stateful* TCP:
- **URG:** Penanda *Urgent pointer field* aktif.
- **ACK:** Penanda nomor *Acknowledgment* valid.
- **PSH:** Fungsi *Push* agar data segera diteruskan ke aplikasi.
- **RST:** Memutus atau me-reset koneksi seketika.
- **SYN:** Menyelaraskan *sequence number* saat inisiasi koneksi.
- **FIN:** Penanda pengirim telah selesai mengirim data.

![[kdjk-k14-tcp-three-way-handshake-12.png]]

**Operasi Normal — TCP Three-Way Handshake:**
Layanan *reliable delivery* dan *flow control* TCP dimulai melalui koneksi tiga langkah (*stateful*): (1) Klien mengirim `SYN (SEQ=100, CTL=SYN)`; (2) Server membalas `SYN, ACK (SEQ=300, ACK=101, CTL=SYN,ACK)`; (3) Klien membalas `ACK (SEQ=101, ACK=301, CTL=ACK)` dan sesi menjadi *Established*.

![[kdjk-k14-serangan-tcp-syn-flood-13.png]]

**Analisis Teknis Serangan TCP SYN Flood:**
Gambar di atas menunjukkan bagaimana celah *Three-Way Handshake* dieksploitasi untuk melumpuhkan layanan:
1. **Langkah 1:** *Threat Actor* membanjiri Web Server dengan permintaan `SYN` bertubi-tubi (sering memakai IP sumber palsu).
2. **Langkah 2:** Web Server mengalokasikan memori buffer dan membalas `SYN-ACK` untuk tiap permintaan sembari menunggu `ACK` balasan, namun penyerang sengaja tidak pernah membalasnya.
3. **Langkah 3:** Tabel koneksi **half-opened** di Web Server penuh sesak, sehingga permintaan `SYN` dari **pengguna yang sah (*Valid user*)** ditolak dan server menjadi *unavailable*.

![[kdjk-k14-terminasi-tcp-four-way-14.png]]

**Terminasi Sesi 4-Arah, TCP Reset Attack, dan TCP Session Hijacking:**
- Pada operasi normal (gambar di atas), penghentian sesi memakai **4-way exchange**: `A → FIN`, `B → ACK`, `B → FIN`, `A → ACK`.
- **TCP Reset Attack:** Penyerang menyuntikkan paket palsu berisi flag **`RST`** ke salah satu atau kedua ujung koneksi untuk memutus sesi komunikasi sah secara paksa di tengah jalan.
- **TCP Session Hijacking:** Penyerang mengambil alih sesi yang sudah terotentikasi dengan memalsukan alamat IP salah satu pihak, memprediksi *next sequence number* TCP, lalu mengirim segmen **`ACK`** ke target agar dapat menyuntikkan perintah satu arah ke server korban (meski penyerang tidak dapat menerima balasan langsung).

![[kdjk-k14-header-segmen-udp-15.png]]

**Analisis Teknis Header Segmen UDP dan Serangan UDP Flood:**
Header UDP hanya berukuran tetap **8 Byte** (*Source Port, Destination Port, Length, Checksum*) karena bersifat *connectionless* tanpa *handshake*, penomoran urut, maupun retransmisi—menjadikannya sangat efisien untuk DNS, TFTP, SNMP, NFS, *streaming*, dan VoIP, namun **tidak memiliki enkripsi bawaan** secara default. Pada **UDP Flood Attack** (memakai perkakas seperti *UDP Unicorn* atau *Low Orbit Ion Cannon*), penyerang mengirim badai paket UDP (umumnya ber-IP palsu) menyapu seluruh port server target; karena banyak port berstatus tertutup (*closed*), server otomatis membalas pesan **ICMP Port Unreachable** dalam jumlah masif yang menghabiskan *bandwidth* segmen dan menyebabkan DoS.

---

### 3.3 Eksploitasi Layanan Jaringan: ARP Cache Poisoning, Serangan DNS, dan DHCP Spoofing

Layanan inti IP (*ARP, DNS, dan DHCP*) memiliki asumsi kepercayaan tinggi di jaringan lokal maupun global yang kerap menjadi sasaran manipulasi:

1. **ARP Cache Poisoning (MITM di Segmen Lokal):**
   - Setiap host boleh mengirimkan balasan ARP tanpa diminta yang disebut **Gratuitous ARP**, dan perangkat lain di *subnet* langsung memperbarui tabel cache ARP-nya tanpa memverifikasi keabsahannya.
   - Dalam skenario antara `PC-A` dan default gateway `R1` (`192.168.10.1`), penyerang mengirim dua *spoofed gratuitous ARP Replies* memakai alamat MAC miliknya sendiri untuk mengklaim IP `R1` di tabel ARP `PC-A` sekaligus mengklaim IP `PC-A` di tabel ARP `R1`. Seluruh lalu lintas kini berbelok melewati penyerang (**Passive ARP poisoning** untuk mencuri data, atau **Active ARP poisoning** untuk memodifikasi/menyuntikkan paket saat transit).

2. **Empat Ragam Serangan DNS:**
   - **DNS Open Resolver Attacks:** Resolver DNS terbuka yang menjawab pertanyaan dari luar domain administratifnya rentan terhadap **DNS Cache Poisoning** (menyuntikkan *Resource Record* palsu agar klien diarahkan ke situs jahat), **DNS Amplification & Reflection** (DoS ber-IP palsu), serta **DNS Resource Utilization Attacks** (DoS melumpuhkan layanan DNS).
   - **DNS Stealth Attacks:** Teknik penyamaran server komando (*C&C*/*phishing*) lewat **Fast Flux** (mengganti pemetaan IP dalam hitungan menit melalui jaringan *botnet* terkompromi), **Double IP Flux** (mengubah cepat pemetaan IP maupun *authoritative name server*), dan **Domain Generation Algorithms (DGA)** (malware secara acak menghasilkan nama domain baru sebagai titik temu C&C).
   - **DNS Domain Shadowing:** Penyerang mencuri kredensial akun pemilik domain asli lalu diam-diam membuat banyak subdomain ilegal yang mengarah ke server jahat tanpa disadari pemilik sah.
   - **DNS Tunneling:** Menyembunyikan trafik non-DNS (seperti perintah C&C *botnet* atau eksfiltrasi data) di dalam paket kueri/respons DNS guna menembus firewall:

```mermaid
flowchart LR
    M["Host Terkompromi<br/>Pecah & encode data<br/>ke label subdomain"] -->|"1-2. Query panjang"| Rec["Recursive DNS ISP<br/>Tidak ada di cache -> teruskan"]
    Rec -->|"3-4. Forward query"| Auth["Authoritative DNS Penyerang<br/>Terima potongan data"]
    Auth -->|"5-6. Response berisi<br/>perintah C&C terenkode"| Rec
    Rec -->|"7. Malware rangkai &<br/>eksekusi perintah"| M
```
*(Mitigasi: Administrator jaringan wajib memfilter dan menginspeksi trafik DNS, mencermati kueri berukuran jauh lebih panjang dari rata-rata maupun nama domain mencurigakan).*

3. **DHCP Spoofing Attack (*Rogue DHCP Server*):**
   - Ketika sebuah **Rogue DHCP Server** terhubung ke port switch pada subnet yang sama dan merespons pesan broadcast *DHCPDISCOVER* klien **lebih cepat** daripada server DHCP yang sah (*win the race*), klien akan menerima parameter dari server palsu melalui siklus DORA dan mengabaikan tawaran lain.
   - Dampak pemalsuan parameter meliputi: **Wrong default gateway** (mengarahkan seluruh trafik keluar melalui IP penyerang → serangan **MITM** tak terlihat), **Wrong DNS server** (mengarahkan korban ke situs *phishing* palsu), atau **Wrong IP address / invalid gateway** (memutus konektivitas korban → **DoS**).

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 2:** [[#2. Taksonomi Serangan Jaringan, Malware, dan Rekayasa Sosial|Taksonomi Serangan & Malware]] | ▶️ **Lanjut ke Bab 4:** [[#4. Layanan Keamanan (CIA Triad & ITU-T X.800) dan Defense-in-Depth|CIA Triad & Defense-in-Depth]]

---

## 4. Layanan Keamanan (CIA Triad & ITU-T X.800) dan Defense-in-Depth

### 4.1 Triad CIA dan Enam Aspek Layanan Keamanan ITU-T X.800

Sebagian besar organisasi membangun kebijakan keamanan di atas **Triad CIA** (*Confidentiality*, *Integrity*, *Availability*) dan enam aspek layanan keamanan standar menurut **Rekomendasi ITU-T X.800**:

| Aspek Layanan (ITU-T X.800) | Tujuan Keamanan & Mekanisme Proteksi | Contoh Serangan Terkait |
| :--- | :--- | :--- |
| **1. Otentikasi (*Authentication*)** | Menjamin keaslian identitas pihak yang berkomunikasi dan keaslian sumber informasi. | Situs web palsu, domain plesetan (*typosquatting*). |
| **2. Kontrol Akses (*Access Control / Authorization*)** | Mencegah penggunaan sumber daya sistem oleh pihak yang tidak berhak. | Penyalahgunaan nomor PIN milik orang lain, *repudiation*. |
| **3. Mencegah Pemalsuan (*Non-Repudiation*)** | Mencegah seseorang menyangkal telah melakukan transaksi melalui **tanda tangan digital (*digital signature*)** berbasis **Infrastruktur Kunci Publik (IKP)** dan **Certificate Authority (CA)**. | Menyangkal transaksi keuangan, menghapus *log/audit trail*. |
| **4. Kerahasiaan Data (*Data Confidentiality — C*)** | Menjamin hanya pihak berwenang yang dapat membaca informasi sensitif menggunakan algoritma enkripsi seperti **AES**. | Penyadapan (*sniffer/keylogger*), data tanpa enkripsi, tidak adanya firewall, *social engineering*, kebocoran via USB/PDA. |
| **5. Integritas Data (*Data Integrity — I*)** | Memastikan informasi tidak berubah (*tampered/modified*) selama transit atau penyimpanan memakai **fungsi hash (SHA)**, **MAC**, sertifikat digital, dan *logging*. | Pengubahan data di tengah jalan, *spoofing*, virus pengubah berkas. |
| **6. Ketersediaan Data (*Data Availability — A*)** | Menjamin pengguna sah memiliki akses berkelanjutan tanpa gangguan melalui **backup, redundansi link/gateway, DRC, BCP, dan firewall**. | Serangan **DoS** yang melumpuhkan atau memperlambat server. |

*(Perkakas pelengkap ekosistem keamanan jaringan mencakup: Firewall, Filtering routers, Virus detection/protection, Network scanning tools, Intruder Detection/Prevention Systems, Certificate Authority [CA], dan Directory Services).*

---

### 4.2 Pendekatan Defense-in-Depth, IDS/IPS, dan Content Security Appliances

Untuk mengamankan komunikasi lintas jaringan publik dan privat, organisasi menerapkan pendekatan **Pertahanan Berlapis (*Defense-in-Depth*)**, yaitu memadukan pengamanan perangkat jaringan (*hardening* router/switch) bersama kerja sama berbagai piranti keamanan: **VPN**, **ASA Firewall**, **IPS**, **ESA/WSA**, dan **AAA Server**.

![[kdjk-k14-operasi-ips-drop-paket-17.png]]

**Analisis Teknis Kerja IPS (*Intrusion Prevention System*) vs IDS:**
Meskipun **IDS (*Intrusion Detection System*)** dan **IPS** sama-sama berfungsi sebagai sensor pemeriksa pola lalu lintas menggunakan **signature**—baik **atomic signature** (pola dalam 1 paket tunggal) maupun **composite signature** (pola lintas beberapa paket)—peran IPS bersifat lebih proaktif di jalur transmisi (*inline*):
1. Penyerang mengirimkan paket berbahaya menuju laptop target.
2. Sensor IPS (*bisa berupa router Cisco IOS IPS, piranti khusus IDS/IPS, atau modul jaringan di ASA*) mencegat lalu lintas dan mencocokkannya dengan basis aturan ancaman.
3. IPS mengirimkan catatan kejadian (*log message*) ke **Management Console**.
4. Berbeda dari IDS yang hanya memberi peringatan, IPS langsung memblokir dan **membuang paket (*Drops Packet*)** sebelum mencapai target.

**Perangkat Keamanan Konten (*Content Security Devices*):**
- **Cisco Email Security Appliance (ESA):** Memantau trafik **SMTP** secara khusus dengan pembaruan intelijen ancaman *real-time* dari **Cisco Talos** setiap 3–5 menit untuk menyaring email jahat dan lampiran berbahaya.
- **Cisco Web Security Appliance (WSA):** Memitigasi ancaman berbasis web melalui pemblokiran dan penyaringan URL (*URL blacklisting & categorization*), pemindaian malware, kendali aplikasi web, kebijakan penggunaan yang diterima (*acceptable use policy*), serta inspeksi dekripsi/enkripsi lalu lintas web.

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 3:** [[#3. Kerentanan Protokol IP, TCP/UDP, dan Layanan Jaringan (ARP, DNS, DHCP)|Kerentanan IP, TCP/UDP & Layanan]] | ▶️ **Lanjut ke Bab 5:** [[#5. Arsitektur dan Strategi Implementasi Firewall|Arsitektur Firewall]]

---

## 5. Arsitektur dan Strategi Implementasi Firewall

### 5.1 Konsep Dasar dan Tiga Tipe Firewall (Application Proxy, Packet Filtering, Circuit-Level)

**Firewall** adalah sistem atau gugus sistem kontrol akses yang menegakkan kebijakan keamanan antarjaringan dengan prinsip dasar **menolak seluruh lalu lintas secara bawaan (*deny all*) dan hanya mengizinkan lalu lintas yang didefinisikan secara eksplisit (*permit explicitly*)**. Tiga konsep utama firewall meliputi **pemfilteran**, **otorisasi**, dan **ketahanan terhadap serangan**.

![[kdjk-k14-firewall-aturan-allow-deny-16.png]]

**Analisis Kebijakan Allow/Deny pada Perimeter:**
Pada gambar di atas, firewall mengizinkan (*Allow*) koneksi dari luar menuju layanan publik spesifik (*Web server, FTP server, SMTP server, internal IMAP server*) sambil menolak tegas (*Deny*) trafik berbahaya atau internal seperti alamat IP internal yang dipalsukan dari luar (*spoofing*), permintaan *ICMP echo* masuk, kueri *MS Active Directory*, *MS SQL server*, maupun *MS Domain Local Broadcasts*.

Secara teknis, terdapat **tiga tipe arsitektur firewall**:

![[kdjk-k14-firewall-level-aplikasi-proxy-03.png]]

1. **Firewall Level Aplikasi (*Application Layer Firewall / Proxy*):**
   - Klien mengirimkan permintaan koneksi ke firewall proxy, **bukan langsung ke server**. Firewall men-*decode* paket hingga lapisan aplikasi (mis. **TELNET, FTP, SMTP, HTTP**) untuk memverifikasi isi protokol sesuai kebijakan.
   - Jika lolos, firewall membuka koneksi terpisah dari sisi dalam dan meneruskan permintaan ke Server **dengan mengatasnamakan Klien** (memutus koneksi langsung antara host luar dan host dalam).

![[kdjk-k14-firewall-pemfilteran-paket-04.png]]

2. **Firewall Pemfilteran Paket (*Packet Filtering Firewall*):**
   - Bekerja pada router tepi (*Packet-filtering router*) di batas **Security Perimeter** dengan memeriksa *header* lapisan Jaringan/Transport (IP sumber, IP tujuan, port, layanan).
   - Berbeda dengan proxy, permintaan klien langsung dianalisis *on-the-fly* tanpa memutus sesi menjadi dua koneksi terpisah—lebih cepat, namun tidak memahami konteks muatan lapisan aplikasi.

![[kdjk-k14-firewall-level-circuit-05.png]]

3. **Firewall Level Circuit (*Circuit-Level Gateway*):**
   - Bekerja pada tingkat pembentukan sesi (**mengizinkan atau menolak dua koneksi TCP** antara *Outside connection* dan *Inside connection*) dengan bertindak sebagai relai sirkuit (`Out ↔ In`) tanpa melakukan inspeksi mendalam atas muatan protokol aplikasi setelah koneksi tersambung.

---

### 5.2 Strategi Arsitektur Firewall Tunggal vs Dua Lapis (DMZ)

Penempatan fisik firewall sangat menentukan apakah lalu lintas dari ISP benar-benar tersaring sebelum menyentuh server publik maupun jaringan internal:

![[kdjk-k14-arsitektur-firewall-tunggal-06.png]]

**Strategi Arsitektur Firewall #1 (Penempatan Bermasalah & Tabel Aturan Awal):**
Pada diagram **Strategi #1** di atas, posisi **Firewall** tidak memutus jalur langsung antara **Router (Link ke ISP)** dan segmen **Server Farm / Internal Network** (*External Network* langsung terhubung pada bus yang sama dengan Server Farm dan Internal Network), sehingga trafik luar dapat mengalir langsung menuju aset internal tanpa melewati pemeriksaan firewall! Tabel aturannya juga hanya mengatur lalu lintas keluar:

| No. Aturan | Alamat IP Sumber | Alamat IP Tujuan | Layanan | Tindakan |
| :---: | :--- | :--- | :--- | :--- |
| 1 | *Internal mail server* | *Mail server* | SMTP | `ACCEPT` |
| 2 | *Internal network* | *Any* | HTTP, HTTPS, FTP, Telnet, SSH | `ACCEPT` |
| 3 | *Internal DNS* | *Any* | DNS | `ACCEPT` |
| 4 | *Any* | *Any* | *Any* | `DROP` |

![[kdjk-k14-arsitektur-firewall-ganda-dmz-07.png]]

**Strategi Arsitektur Firewall #2 (Arsitektur Dua Lapis / Konsep DMZ):**
Untuk memperbaiki kelemahan #1, **Strategi #2** menerapkan pertahanan berlapis (*Dual-Firewall Perimeter*) dengan menyertakan izin akses masuk ke server publik (**Rule 1–2**) dan memisahkan **Server Farm** (zona terdedah publik/DMZ) dari **Internal Network**:
- **Firewall #1 (Lapisan Luar):** Menyaring semua trafik dari **ISP / Router** sebelum menyentuh segmen antara. Paket tak diizinkan langsung ditolak (`TOLAK/DENY`), sedangkan paket yang diizinkan (`TERIMA/ALLOW`)—misalnya lalu lintas keluar (`panah kuning`) atau akses publik sah (`panah biru`)—diteruskan ke segmen zona tengah.
- **Firewall #2 (Lapisan Dalam):** Berdiri tepat melindungi **Internal Network** dari potensi ancaman yang datang baik dari Internet maupun apabila **Server Farm** di zona tengah berhasil disusupi. Hanya lalu lintas yang diizinkan secara ketat oleh kedua filter yang dapat masuk ke *Internal Network*.

| No. Aturan | Alamat IP Sumber | Alamat IP Tujuan | Layanan | Tindakan |
| :---: | :--- | :--- | :--- | :--- |
| 1 | *Any* | *Web server* | HTTP | `ACCEPT` |
| 2 | *Any* | *Mail server* | SMTP | `ACCEPT` |
| 3 | *Mail server* | *Any* | SMTP | `ACCEPT` |
| 4 | *Internal network* | *Any* | HTTP, HTTPS, FTP, Telnet, SSH | `ACCEPT` |
| 5 | *Internal DNS* | *Any* | DNS | `ACCEPT` |
| 6 | *Any* | *Any* | *Any* | `DROP` |

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 4:** [[#4. Layanan Keamanan (CIA Triad & ITU-T X.800) dan Defense-in-Depth|CIA Triad & Defense-in-Depth]] | ▶️ **Lanjut ke Bab 6:** [[#6. Kriptografi untuk Komunikasi Jaringan yang Aman|Kriptografi Komunikasi Aman]]

---

## 6. Kriptografi untuk Komunikasi Jaringan yang Aman

### 6.1 Empat Elemen Komunikasi Aman, Fungsi Hash (MD5, SHA-1, SHA-2), dan HMAC

Kriptografi menopang **empat elemen komunikasi aman** saat data bergerak melintasi jaringan publik maupun internal:
1. **Data Integrity (*Integritas Data*):** Menjamin pesan tidak berubah saat transit (memakai fungsi *hash* **MD5** atau **SHA**).
2. **Origin Authentication (*Otentikasi Asal*):** Menjamin pesan bukan tiruan dan benar berasal dari pengirim yang diklaim (memakai **HMAC**).
3. **Data Confidentiality (*Kerahasiaan Data*):** Menjamin hanya penerima sah yang bisa membaca isi pesan (memakai **enkripsi simetris** dan **asimetris**).
4. **Data Non-Repudiation (*Anti-Penyangkalan*):** Menjamin pengirim tidak bisa membantah keabsahan pesan yang telah ia tandatangani secara unik.

![[kdjk-k14-integritas-hash-fungsi-18.png]]

**Analisis Teknis Integritas Data dengan Fungsi Hash:**
Pada contoh gambar di atas (`Pay to Alex $100.00`), pengirim menghitung nilai hash panjang-tetap (`4ehiDx67NMop9`) dan menempelkannya pada pesan plaintext. Saat transit, jika penyerang mengubah teks menjadi `Pay to Jeremy $1000.00`, penerima yang menghitung ulang hash akan memperoleh hasil berbeda (`12ehqPx67NMoX`). Ketidakcocokan hash langsung membuktikan bahwa integritas pesan telah terkompromi.

**Tiga Keluarga Fungsi Hash Utama:**
- **MD5 (`128-bit digest`):** Fungsi satu arah lama (*legacy*); sebaiknya ditinggalkan bila alternatif yang lebih kuat tersedia.
- **SHA-1 (`160-bit digest`):** Sedikit lebih lambat daripada MD5, namun telah ditemukan kelemahan kriptografis sehingga digolongkan sebagai *legacy* dan harus digantikan oleh **SHA-2**.
- **SHA-2:** Keluarga algoritma generasi modern yang direkomendasikan, terdiri atas **SHA-224 (`224 bit`)**, **SHA-256 (`256 bit`)**, **SHA-384 (`384 bit`)**, dan **SHA-512 (`512 bit`)**.

**Mengapa Hash Polos Tidak Cukup Melawan MITM:** Karena fungsi *hash* bersifat publik dan dapat dijalankan oleh siapa saja, penyerang *Man-in-the-Middle* dapat mengubah pesan **sekaligus menghitung ulang nilai hash barunya** sehingga penerima tetap menganggap pesan asli.

![[kdjk-k14-otentikasi-hmac-19.png]]

**Solusi Otentikasi Asal — *Keyed-Hash Message Authentication Code (HMAC)*:**
```mermaid
flowchart LR
    D["Data / Pesan Asli"] --> F["Fungsi Hash + Secret Key"]
    K["Pre-Shared Secret Key"] --> F
    F --> H["HMAC Digest"]
    H --> V{"Sama dengan HMAC<br/>yang diterima?"}
    V -- Ya --> OK["Integritas & Otentisitas<br/>Terverifikasi"]
    V -- Tidak --> DROP["Tolak / Buang Pesan"]
```
Dengan menggabungkan fungsi hash kriptografis bersama **Secret Key** rahasia yang hanya dimiliki oleh pengirim dan penerima sah, hanya pemilik kunci rahasia tersebut yang mampu menghitung dan memverifikasi nilai *fingerprint* HMAC (`4ehiDx67NMop9`). Serangan pemalsuan oleh penyusup MITM dapat langsung digagalkan.

---

### 6.2 Enkripsi Simetris vs Asimetris: DES, 3DES, AES, SEAL, RC4, RSA, DSA, dan ECC

![[kdjk-k14-perbandingan-enkripsi-simetris-asimetris-20.png]]

**Analisis Perbandingan Enkripsi Simetris vs Asimetris:**

| Karakteristik | Enkripsi Simetris (*Symmetric*) | Enkripsi Asimetris (*Asymmetric / Public-Key*) |
| :--- | :--- | :--- |
| **Kunci yang Dipakai** | Kunci rahasia bersama yang **sama** (*pre-shared key*) untuk enkripsi & dekripsi. | Sepasang kunci berpasangan yang **berbeda** (**Public Key** & **Private Key**). |
| **Panjang Kunci** | Pendek (**40–256 bit**; direkomendasikan **minimal 128 bit** untuk keamanan modern). | Sangat panjang (**512–4.096 bit**; minimal **1.024 bit** agar dipercaya, kecuali **ECC**). |
| **Kecepatan & Beban CPU** | **Jauh lebih cepat** dan hemat CPU. | **Jauh lebih lambat** karena berbasis persoalan matematis berat (faktorisasi bilangan besar / logaritma diskret). |
| **Kegunaan Utama** | Enkripsi trafik massal (*bulk data*) seperti terowongan **VPN**. | Pertukaran kunci, tanda tangan digital (*digital signature*), dan transaksi singkat bervolume rendah (**IKE IPsec, SSL/TLS, SSH, PGP**). |

![[kdjk-k14-enkripsi-simetris-preshared-21.png]]

**Algoritma Enkripsi Simetris Utama:**
- **DES (*Data Encryption Standard*):** Algoritma *legacy*; biasanya beroperasi sebagai *block cipher* berukuran **64-bit** per blok (berbeda dengan *stream cipher* yang mengenkripsi 1 bit/byte per waktu).
- **3DES (*Triple DES*):** Mengulang proses DES sebanyak tiga kali; cukup tepercaya bila memakai siklus ganti kunci yang pendek.
- **AES (*Advanced Encryption Standard*):** Standar populer yang jauh lebih aman dan efisien dari 3DES; menyediakan sembilan kombinasi panjang kunci (**128, 192, atau 256 bit**) terhadap panjang blok (**128, 192, atau 256 bit**).
- **SEAL (*Software-Optimized Encryption Algorithm*):** Alternatif berkecepatan tinggi berbasis perangkat lunak dengan kunci **160-bit** dan beban CPU sangat rendah.
- **Seri RC (*Rivest Ciphers*, mis. RC4):** *Stream cipher* yang banyak dimanfaatkan untuk mengamankan lalu lintas web pada protokol **SSL dan TLS**.

**Algoritma Enkripsi Asimetris Utama:**
- **Diffie-Hellman (DH) (`512, 1024, 2048, 3072, 4096 bit`):** Kesepakatan kunci (*key agreement*) berbasis logaritma diskret (mudah memangkatkan, sangat sulit mencari pangkat aslinya).
- **DSS / DSA (`512–1024 bit`):** Standar tanda tangan digital berbasis *ElGamal signature*; pembuatan tanda tangan secepat RSA, namun verifikasinya **10 hingga 40 kali lebih lambat**.
- **RSA (`512–2048 bit`):** Berbasis sulitnya memfaktorkan bilangan prima superbesar; mendukung sekaligus penandatanganan digital dan enkripsi pada e-dagang.
- **ElGamal (`512–1024 bit`):** Berbasis DH, tetapi ukuran pesan terenkripsi membengkak sekitar **dua kali ukuran asli**, sehingga hanya dipakai untuk pesan mungil seperti mengirim kunci rahasia.
- **Elliptic Curve Cryptography (ECC) (`160 bit`):** Mengadaptasi DH atau ElGamal memakai kurva eliptik sehingga mencapai tingkat keamanan tinggi dengan ukuran kunci yang **jauh lebih ringkas**.

---

### 6.3 Protokol Pertukaran Kunci Diffie-Hellman (DH)

Dalam praktik jaringan modern (**IPsec VPN, SSL/TLS, dan SSH**), protokol menggunakan pendekatan **hibrida**: **Diffie-Hellman (DH)** menurunkan kunci rahasia bersama tanpa pernah mengirimkan kunci tersebut melintasi jaringan publik, lalu kunci tersebut digunakan oleh algoritma simetris cepat seperti **AES** atau **3DES** untuk mengenkripsi aliran data utama.

![[kdjk-k14-pertukaran-kunci-diffie-hellman-22.png]]

**Analisis Teknis Analogi Pencampuran Warna pada Pertukaran Kunci Diffie-Hellman:**
1. **Kesepakatan Parameter Publik:** Alice dan Bob menyepakati warna dasar publik yang boleh diketahui siapa saja (**Kuning**, melambangkan bilangan prima publik $p$ dan generator $g$).
2. **Pemilihan Kunci Privat (*Secret Color*):** Alice memilih warna rahasia **Merah** ($a$) dan Bob memilih warna rahasia **Biru** ($b$). Nilai rahasia ini **tidak pernah dikirim** ke pihak mana pun.
3. **Pencampuran Nilai Publik (*Private Color*):**
   - Alice mencampur Kuning + Merah menghasilkan **Oranye** (secara matematis: $A = g^a \bmod p$).
   - Bob mencampur Kuning + Biru menghasilkan **Hijau** (secara matematis: $B = g^b \bmod p$).
4. **Pertukaran Hasil Campuran Melalui Saluran Terbuka:** Alice mengirim **Oranye** ($A$) kepada Bob, dan Bob mengirim **Hijau** ($B$) kepada Alice. Penyadap di tengah jalan tidak dapat memisahkan warna asli Merah atau Biru dari campuran tersebut secara efisien.
5. **Pencampuran Akhir (*Shared Secret Key*):**
   - Alice mencampur **Hijau** dari Bob dengan kunci rahasianya (**Merah**): $s = B^a \bmod p = (g^b)^a \bmod p$.
   - Bob mencampur **Oranye** dari Alice dengan kunci rahasianya (**Biru**): $s = A^b \bmod p = (g^a)^b \bmod p$.
   - Keduanya menghasilkan warna akhir **Cokelat yang identik persis** ($s = g^{ab} \bmod p$) sebagai kunci sesi rahasia bersama tanpa pernah mengirimkan kunci privat maupun kunci jadinya di jaringan!

---

> ⬆️ **Kembali ke Atas:** [[#Daftar Isi & Navigasi Cepat Bab|Daftar Isi]] | ◀️ **Bab 5:** [[#5. Arsitektur dan Strategi Implementasi Firewall|Arsitektur Firewall]] | ▶️ **Lihat Ringkasan Visual:** [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K14: Protokol Keamanan Jaringan & Kriptografi</b>"]

    Root --> B1["<b>1. Fundamental, Vektor & Aktor Ancaman</b>"]
    Root --> B2["<b>2. Taksonomi Serangan, Malware & Rekayasa Sosial</b>"]
    Root --> B3["<b>3. Kerentanan IP, TCP/UDP & Layanan Jaringan</b>"]
    Root --> B4["<b>4. Layanan Keamanan & Defense-in-Depth</b>"]
    Root --> B5["<b>5. Tipe & Arsitektur Firewall</b>"]
    Root --> B6["<b>6. Kriptografi Komunikasi Jaringan Aman</b>"]

    B1 --> B1_1["<b>Risiko & Vektor Kebocoran Data</b><br/>- Risk = peluang threat eksploitasi vulnerability asset<br/>- Internal threat lebih merusak; kontrol via DLP"]
    B1 --> B1_2["<b>Aktor Ancaman & Disaster Timeline</b><br/>- White/Gray/Black Hat, Script Kiddies, State-Sponsored<br/>- Pre-Disaster Prevention vs Post-Disaster Recovery"]

    B2 --> B2_1["<b>Pasif, Aktif & Jenis Malware</b><br/>- Pasif: Snooping, Eavesdropping; Aktif: MITM, DoS<br/>- Virus (butuh user), Worm (auto), Trojan, Ransomware, Rootkit"]
    B2 --> B2_2["<b>Tahap Serangan & Rekayasa Sosial</b><br/>- Recon (Whois/Ping/Nmap/Nessus) -> Access -> DoS/DDoS<br/>- Phishing, Pretexting, Baiting, Tailgating, Shoulder surfing"]

    B3 --> B3_1["<b>Eksploitasi IP/ICMP & TCP/UDP</b><br/>- IP spoofing & Smurf amplification lewat broadcast<br/>- TCP SYN Flood, RST attack, hijacking, UDP Flood"]
    B3 --> B3_2["<b>Eksploitasi ARP, DNS & DHCP</b><br/>- Gratuitous ARP Cache Poisoning -> MITM lokal<br/>- DNS Cache Poisoning/Tunneling & Rogue DHCP Spoofing"]

    B4 --> B4_1["<b>CIA Triad & Standar ITU-T X.800</b><br/>- Confidentiality, Integrity, Availability<br/>- Otentikasi, Kontrol Akses & Non-Repudiation (CA/IKP)"]
    B4 --> B4_2["<b>Defense-in-Depth & IPS/ESA/WSA</b><br/>- Kombinasi VPN, ASA, IPS (drop paket via signature), AAA<br/>- Cisco ESA (SMTP + Talos) & WSA (filter URL/web)"]

    B5 --> B5_1["<b>Tiga Tipe Teknologi Firewall</b><br/>- Application Proxy (decode protokol), Packet Filter, Circuit<br/>- Prinsip: deny all secara bawaan, permit eksplisit"]
    B5 --> B5_2["<b>Strategi Firewall Tunggal vs Dua Lapis</b><br/>- Strategi #1 rentan bypass antara Router & aset internal<br/>- Strategi #2: 2 firewall mengisolasi Server Farm (DMZ) & LAN"]

    B6 --> B6_1["<b>Integritas Hash & Otentikasi HMAC</b><br/>- MD5 (128b), SHA-1 (160b), SHA-2 (224-512b) cegah korupsi<br/>- HMAC gabung hash + secret key untuk cegah MITM"]
    B6 --> B6_2["<b>Enkripsi & Pertukaran Kunci DH</b><br/>- Simetris cepat (AES, 3DES, SEAL, RC4) utk bulk VPN<br/>- Asimetris (RSA, DSA, ECC) & Diffie-Hellman (g^ab mod p)"]
```

---

> [!navigasi] Navigasi Akhir Bab
> ◀️ **Sebelumnya:** [[K13_Arsitektur_Jaringan_Lanjut_ATM_MPLS_dan_IntServ_RSVP|K13: Arsitektur Jaringan Lanjut]] | 🏠 **Index Matkul:** [[Sesi UTS_KDJK|Halaman Utama KDJK]] | ▶️ **Selanjutnya:** [[K15 - Manajemen Jaringan dan QoS.pdf|K15: Manajemen Jaringan dan QoS]]
