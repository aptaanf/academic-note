================================================================================
MATERI PRESENTASI & SKRIP BICARA - FILE TRANSFER & SHARING SERVICES
MATA KULIAH : KOMUNIKASI DATA DAN JARINGAN KOMPUTER (KDJK)
MODUL       : PERTEMUAN 11 - LAYANAN JARINGAN (TOPIC 10.4)
SLIDE ACUAN : CISCO CYBEROPS ASSOCIATE V1.0 (SLIDE 25 - 29)
================================================================================

--------------------------------------------------------------------------------
SLIDE 1: PENGANTAR FILE TRANSFER & SHARING SERVICES
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Header: Topik 10.4 - File Transfer and Sharing Services
- Layout: 2 Kolom (Kiri: Problem/Kebutuhan Jaringan, Kanan: 3 Protokol Utama)
- Visual Icon: Ikon Berkas (File), Kabel Jaringan, Server Penyimpanan, Printer

[TEKS TAMPILAN SLIDE]
Judul: File Transfer & Sharing Services: Mengapa Butuh Protokol Khusus?

1. Latar Belakang & Kebutuhan Fundamental:
   - Jaringan komputer pada dasarnya dibangun untuk pertukaran informasi dan efisiensi sumber daya bersama.
   - Karakteristik data berbeda: ada pemindahan berkas utuh (*bulk transfer*), pembaruan sistem tanpa OS (*bootstrap*), dan manipulasi dokumen langsung (*in-place sharing*).

2. Tiga Protokol Utama di Modul Ini:
   - FTP  (File Transfer Protocol) : Pemindahan berkas besar & andal via TCP dual-channel.
   - TFTP (Trivial File Transfer Protocol) : Transfer ringan & cepat via UDP tanpa otentikasi.
   - SMB  (Server Message Block) : Berbagi berkas, printer, dan layanan antarsistem operasi.

[NASKAH PEMBICARA / SPEAKER NOTES]
"Selamat pagi/siang rekan-rekan dan Dosen pengampu. 

Hari ini saya akan membawakan topik 10.4, yaitu File Transfer and Sharing Services. 

Kalau kita tarik ke sejarahnya, alasan utama jaringan komputer diciptakan sebenarnya sangat sederhana: bagaimana dua komputer bisa saling berkirim berkas dan berbagi perangkat keras secara efisien tanpa harus bolak-balik mencolokkan media simpan fisik. 

Namun di lapangan, kebutuhan transfer berkas itu sangat beragam. Memindahkan berkas laporan puluhan gigabyte tentu butuh mekanisme yang berbeda dibanding perangkat router yang mau booting sistem dari jaringan, atau rekan sekantor yang mau mengedit dokumen di folder bersama. 

Oleh karena itu, modul ini membedah tiga protokol utama yang memiliki karakteristik arsitektur sangat berbeda: FTP, TFTP, dan SMB. Mari kita bedah satu per satu, mulai dari FTP."


--------------------------------------------------------------------------------
SLIDE 2: FILE TRANSFER PROTOCOL (FTP) - ARSITEKTUR DUAL-CONNECTION
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Visual Utama: Gambar dari slide 26 (![[kdjk-p11-ftp-connections-08.png]])
- Diagram panah dua jalur: Jalur Kontrol (TCP 21) dan Jalur Data (TCP 20 / Ephemeral)
- Callout Alert: "Active Mode vs Passive Mode" & "Isu Keamanan Plaintext"

[TEKS TAMPILAN SLIDE]
Judul: File Transfer Protocol (FTP) – Pemisahan Kontrol & Data

1. Karakteristik Dasar (RFC 959):
   - Protokol transfer berkas berbasis Klien-Server.
   - Mendukung otentikasi pengguna (Username & Password).
   - Operasi: PUSH (mengunggah / upload) dan PULL (mengunduh / download).

2. Arsitektur Kanal Ganda (*Dual-Channel Connection*):
   - 1. Control Connection (TCP Port 21):
     * Klien membuka koneksi pertama ke server.
     * Khusus lalu lintas perintah (*commands* seperti USER, PASS, LIST, RETR, QUIT) dan kode status respons.
     * Bersifat persisten selama sesi aktif; TIDAK membawa data berkas mentah.
   - 2. Data Connection (TCP Port 20 / Efemeral):
     * Dibuka secara terpisah setiap kali ada pengiriman data berkas atau daftar direktori.
     * Langsung ditutup begitu satu transfer selesai.

3. Mode Operasi & Tantangan Firewall/NAT:
   - Active Mode  : Server menginisiasi koneksi data dari port 20 ke klien -> Sering diblokir firewall/NAT klien.
   - Passive Mode (`PASV`) : Klien yang menginisiasi kedua koneksi (kontrol & data) -> Ramah firewall.

[NASKAH PEMBICARA / SPEAKER NOTES]
"Protokol pertama adalah FTP atau File Transfer Protocol. 

Ciri khas paling unik dari FTP yang membedakannya dari protokol web seperti HTTP adalah penggunaan arsitektur dua saluran koneksi terpisah, atau dual-channel.

Bisa kita lihat pada diagram:
Saluran pertama disebut Control Connection pada TCP port 21. Saluran ini dibuka oleh klien untuk mengirimkan perintah teks seperti login username-password, navigasi folder, atau instruksi unduh. Saluran kontrol ini tetap terbuka selama kita login, tapi dia tidak pernah mengalirkan isi berkasnya.

Begitu kita klik download atau ketik perintah RETR, barulah dibuka saluran kedua, yaitu Data Connection. 

Nah, di sini ada jebakan ujian yang sering keluar: perbedaan Active Mode dan Passive Mode. 
Pada mode aktif, server yang mencoba menghubungi klien untuk membuka jalur data. Kalau klien berada di balik router NAT atau firewall, koneksi masuk dari server ini pasti diblokir! 
Solusinya adalah Passive Mode: klien yang berinisiatif membuka saluran kontrol DAN saluran data ke port pasif yang disiapkan server.

Catatan kritis dari sisi keamanan siber: FTP klasik mentransmisikan kredensial dan berkas dalam bentuk plaintext tanpa enkripsi, sehingga saat ini industri telah beralih ke SFTP atau FTPS."


--------------------------------------------------------------------------------
SLIDE 3: TRIVIAL FILE TRANSFER PROTOCOL (TFTP) - RINGAN DI ATAS UDP
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Visual: Diagram pertukaran paket Stop-and-Wait (Klien kueri UDP 69 -> Server merespon via TID Port -> Blok 512B DATA -> ACK)
- Kotak Perbandingan: "FTP vs TFTP"
- Badge Highlight: "UDP Port 69", "512 Byte Block Size", "No Authentication"

[TEKS TAMPILAN SLIDE]
Judul: Trivial File Transfer Protocol (TFTP) – Sederhana & Nir-Koneksi

1. Karakteristik Teknis (RFC 1350):
   - Protokol transfer berkas ultra-ringan berbasis transport UDP.
   - Menggunakan nomor porta terkenal UDP 69 untuk permintaan awal (*Request*).
   - Setelah inisiasi, transfer berlanjut menggunakan nomor port efemeral yang disebut *Transfer Identifier (TID)*.

2. Mekanisme Operasional:
   - Nir-Otentikasi & Nir-Enkripsi: Tidak ada login username/password; tidak ada fitur navigasi direktori (`ls`/`cd`).
   - Stop-and-Wait Lockstep ARQ pada Lapisan Aplikasi:
     * Berkas dipecah menjadi blok-blok berukuran tetap 512 Byte.
     * Server mengirim Data Block #1 -> Menunggu ACK #1 dari klien.
     * Jika paket data berukuran < 512 Byte, itu menandakan akhir berkas (EOF).

3. Skenario Penggunaan Utama:
   - Network Booting (PXE / Preboot Execution Environment) untuk komputer tanpa harddisk (*diskless clients*).
   - Flashing firmware & backup konfigurasi perangkat jaringan (Router dan Switch Cisco).

[NASKAH PEMBICARA / SPEAKER NOTES]
"Sekarang kita beralih ke saudara kecilnya FTP, yaitu TFTP atau Trivial File Transfer Protocol. Sesuai namanya, 'trivial' artinya sangat sederhana.

Kalau FTP berjalan di atas TCP yang rumit dan butuh memori besar, TFTP sengaja dirancang agar bisa berjalan di atas perangkat dengan memori mikrokontroler sangat minim. Makanya, TFTP berjalan di atas UDP port 69!

Karena UDP tidak menjamin sampainya data, TFTP membuat mekanisme keandalan sendiri di lapisan aplikasi yang disebut Stop-and-Wait: berkas dipecah per 512 byte. Server kirim blok 1, dia harus ngerem dan nunggu paket ACK blok 1 dari klien, baru boleh kirim blok 2. 

Kelemahannya jelas: tidak ada sistem login, tidak bisa browsing folder, dan tidak ada enkripsi. 
Lalu untuk apa protokol seperti ini dipakai? 
TFTP sangat krusial dalam lingkungan jaringan terisolasi: misalnya saat menyalakan komputer lab tanpa harddisk lewat PXE Boot, atau saat seorang network engineer melakukan backup konfigurasi dan upgrade firmware pada router Cisco."


--------------------------------------------------------------------------------
SLIDE 4: SERVER MESSAGE BLOCK (SMB) - BERBAGI SUMBER DAYA BERSAMA
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Visual Utama: Gambar dari slide 27 & 28 (![[kdjk-p11-smb-resources-09.png]])
- Ilustrasi: Windows Explorer menyalin berkas langsung melintasi jaringan
- Blok Cabang: File Systems, Printers, Mail slots, APIs / RPC

[TEKS TAMPILAN SLIDE]
Judul: Server Message Block (SMB) – Layanan Berbagi Sumber Daya

1. Definisi & Paradigma:
   - Protokol client/server berorientasi *request-response* untuk berbagi struktur sumber daya jaringan bersama.
   - Menjadi tulang punggung andalan (*backbone*) jaringan Microsoft Windows.

2. Kapabilitas Sumber Daya yang Dibagikan (*Shared Resources*):
   - Sistem Berkas (*File Systems*): Membaca, mengedit, dan mengunci berkas langsung di server.
   - Layanan Pencetakan (*Printers*): Mengelola antrean cetak dokumen bersama.
   - Komunikasi Antar-Proses: *Mailslots* dan *Named Pipes* (RPC / Remote Procedure Call).

3. Interaksi dengan Pengguna:
   - Terintegrasi penuh dengan Windows Explorer: Pengguna menyalin atau membuka berkas di PC lain seolah-olah membuka drive cakram lokal (`C:\`).
   - Otentikasi & Kontrol Akses: Mendukung hak akses pengguna (NTLM, Kerberos, Active Directory).

4. Alokasi Port Jaringan:
   - Direct Host over IP (Modern): TCP Port 445.
   - NetBIOS over TCP/IP (Warisan/Legacy): TCP Port 139.

[NASKAH PEMBICARA / SPEAKER NOTES]
"Protokol ketiga di bagian ini adalah SMB atau Server Message Block. 

Kalau FTP dan TFTP tujuannya hanya memindahkan file dari titik A ke titik B, SMB jauh lebih maju. SMB adalah protokol berbagi sumber daya terpusat yang dirancang khusus untuk ekosistem kerja perkantoran, terutama pada lingkungan Microsoft Windows.

Dengan SMB, server tidak hanya membagikan berkas, tapi juga antrean printer bersama, hingga komunikasi antarmuka sistem. 

Ciri khas paling nyata dari SMB adalah integrasinya dengan Windows Explorer. Saat kita membuka folder bersama di jaringan kampus atau kantor, kita bisa membuka berkas Word, mengedit beberapa kalimat di dalamnya, lalu menekan tombol Save secara langsung di server tanpa perlu men-download dan meng-upload ulang berkas tersebut secara manual! 

SMB modern beroperasi langsung di atas TCP port 445 dan sudah mendukung sistem keamanan Active Directory serta enkripsi data yang sangat kuat di versi SMB 3."


--------------------------------------------------------------------------------
SLIDE 5: MATRIKS KOMPARASI: FTP vs TFTP vs SMB
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Format: Tabel Perbandingan 3 Protokol
- Pewarnaan baris: Highlight hijau untuk kelebihan, oranye untuk karakteristik khas
- Kunci Evaluasi: Transport, Port, Keamanan, Cara Kerja, Best Use Case

[TEKS TAMPILAN SLIDE]
Judul: Matriks Komparasi Protokol Transfer & Berbagi Berkas

| Parameter | File Transfer Protocol (FTP) | Trivial File Transfer (TFTP) | Server Message Block (SMB) |
| :--- | :--- | :--- | :--- |
| **Lapisan Transpor** | **TCP** (Port 21 Kontrol, 20 Data) | **UDP** (Port 69 Inisiasi) | **TCP** (Port 445 / Port 139) |
| **Model Koneksi** | Kanal Ganda (*Control* & *Data*) | Nir-Koneksi (*Connectionless*) | Berorientasi Sesi Persisten |
| **Mekanisme Kerja** | Transfer berkas utuh (*stream*) | *Lockstep Stop-and-Wait* 512B | Akses langsung per byte (*I/O in-place*) |
| **Otentikasi Akun** | Ada (Username & Password) | **Tidak Ada** (Bebas / Anonim) | Ada (Windows ACL / Active Directory) |
| **Keamanan / Enkripsi** | Plaintext (Butuh FTPS/SFTP) | Tidak ada enkripsi | Enkripsi kuat (AES-GCM pada SMB 3.x) |
| **Kelebihan Utama** | Andal untuk berkas berukuran besar | Implementasi kode sangat ringan | Terintegrasi GUI OS & dukung printer |
| **Skenario Ideal** | Pengelolaan web & arsip data | Booting PXE & firmware flashing | Kolaborasi folder kerja kantor/LAN |

[NASKAH PEMBICARA / SPEAKER NOTES]
"Untuk merangkum perbedaan arsitektural ketiganya, mari kita perhatikan tabel matriks komparasi ini. Ini adalah kesimpulan yang sangat bagus untuk diingat saat ujian:

Pertama, dari lapisan transpor: FTP menggunakan TCP kanal ganda port 21 dan 20. TFTP menggunakan UDP port 69. Sedangkan SMB modern menggunakan TCP port 445.

Kedua, dari cara kerjanya: FTP memindahkan berkas utuh secara streaming. TFTP memindahkan blok kecil 512 byte dengan konfirmasi per langkah. Sementara SMB mengizinkan kita memanipulasi sebagian isi berkas langsung di server.

Ketiga, dari sisi use case: 
Gunakan FTP saat butuh memindahkan berkas besar antar-server secara andal. 
Gunakan TFTP saat perangkat kita belum punya sistem operasi penuh dan butuh firmware kecil lewat jaringan. 
Dan gunakan SMB saat kita ingin bekerja kolaboratif di jaringan lokal kantor dengan hak akses pengguna yang teratur."


--------------------------------------------------------------------------------
SLIDE 6: LAB WIRESHARK & RINGKASAN KEAMANAN SIBER
--------------------------------------------------------------------------------
[PETUNJUK VISUAL & LAYOUT SLIDE]
- Visual: Mockup tangkapan layar Wireshark menyaring paket `ftp` dan `tftp`
- 2 Kolom Poin Lab (Sisi Kiri: Lab FTP, Sisi Kanan: Lab TFTP)
- Footer Banner: "Cybersecurity Insight: Mengapa Plaintext Berbahaya?"

[TEKS TAMPILAN SLIDE]
Judul: Praktikum Wireshark & Sudut Pandang Keamanan Siber

1. Praktikum Wireshark (Slide 29):
   - Analisis Sesi FTP (TCP Capture):
     * Amati TCP 3-Way Handshake pada port 21.
     * Identifikasi perintah teks terbuka (`USER`, `PASS`).
     * Amati pembukaan port data terpisah saat transfer berlangsung.
   - Analisis Sesi TFTP (UDP Capture):
     * Amati paket `Read Request (RRQ)` pertama menuju UDP Port 69.
     * Amati peralihan port server ke port acak (TID).
     * Analisis opcode paket UDP: Opcode 3 (DATA Block n) diselingi Opcode 4 (ACK Block n).

2. Catatan Kritis Analis Keamanan Siber (*CyberOps Perspective*):
   - FTP & TFTP klasik adalah protokol warisan tanpa enkripsi bawaan.
   - Siapa pun yang menjalankan *packet sniffer* (seperti Wireshark) pada jalur transmisi dapat membaca isi data berkas dan password dengan mudah.
   - Rekomendasi Hardening Modern:
     * Gantikan FTP dengan **SFTP** (Port 22) atau **FTPS**.
     * Batasi akses TFTP hanya pada segmen VLAN manajemen terisolasi.
     * Selalu aktifkan penandatanganan paket (*SMB Signing*) dan enkripsi SMB 3.x untuk mencegah serangan man-in-the-middle.

[NASKAH PEMBICARA / SPEAKER NOTES]
"Sebagai penutup presentasi saya pada slide 29, kita diperkenalkan pada praktikum Wireshark untuk membuktikan teori tadi secara nyata. 

Dalam praktikum ini, kita diajak menginspeksi dua dunia yang berbeda:
Pada sesi FTP, kita bisa melihat jabat tangan tiga arah TCP port 21 dan bagaimana perintah USER serta PASS terlihat telanjang dalam format teks ASCII. 
Sedangkan pada sesi TFTP, kita melihat paket UDP port 69 yang kemudian berpindah ke port TID acak, disusul pertukaran paket DATA dan ACK yang berurutan.

Pelajaran paling berharga bagi kita calon analis keamanan siber adalah: protokol warisan seperti FTP dan TFTP tidak boleh dibiarkan melintasi jaringan publik tanpa pengamanan. Selalu gunakan alternatif terenkripsi seperti SFTP, isolasi lalu lintas TFTP hanya di VLAN manajemen internal, dan pastikan fitur enkripsi SMB diaktifkan.

Demikian materi mengenai File Transfer and Sharing Services. Saya kembalikan ke moderator atau rekan presenter berikutnya. Terima kasih!"
================================================================================
