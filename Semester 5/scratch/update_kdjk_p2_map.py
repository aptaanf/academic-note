# -*- coding: utf-8 -*-
"""
Update Bab 2 Peta Konsep in KDJK.md to match the visual style of Bab 1 (flowchart TD with color cards).
"""
import sys

sys.stdout.reconfigure(encoding='utf-8')

def main():
    file_path = "KDJK.md"
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Verify CRLF
    has_crlf = "\r\n" in text

    # Target slice in Bab 2
    old_target = """## **7. Peta Konsep**

```mermaid
mindmap
  root((Aplikasi dan Arsitektur Berlapis))
    Protocols Services Layering
      Pemisahan Fungsi Modular
        Mereduksi Kompleksitas Desain
        Independensi Antar Lapisan
      Studi Kasus Web Browsing
        Resolusi DNS Port 53 UDP
        Jabat Tangan TCP Port 80
        Transaksi HTTP GET dan Status
      Definisi Protokol Komunikasi
        Aturan Sintaksis dan Semantik
        Penyedia Layanan Lapisan Atas
      Taksonomi Lapisan Inti
        Aplikasi Layanan Pengguna
        Transport Komunikasi Proses
        Jaringan Pengiriman Host
      Arsitektur DNS Terdistribusi
        Server Nama Lokal ISP
        Tiga Belas Server Akar
        Server Otoritatif Domain
    OSI Reference Model
      Tujuh Lapisan Standar ISO
        Fisik Transmisi Bit Mentah
        Tautan Data Pembingkaian Frame
        Jaringan Perutean Paket IP
        Transport Aliran Byte Segmen
        Sesi Presentasi Diserap Aplikasi
        Aplikasi Antarmuka Pengguna
      Mekanisme Enkapsulasi Data
        Penambahan Header dan Trailer
        Penyematan Kode Galat CRC
      Konsep PDU dan SDU
        Unit Data Layanan SDU
        Unit Data Protokol PDU
        Titik Akses Layanan SAP
      Primitif Interaksi Vertikal
        Request dan Indication
        Response dan Confirm
      Segmentasi dan Multiplexing
        Pembagian SDU Melampaui MTU
        Tag Identifikasi Port Protokol
    TCPIP Architecture Collaboration
      Filosofi Internetworking
        Jaringan dari Jaringan
        Konektivitas Ubikuitas Global
      Arsitektur Jam Pasir
        Protokol IP Titik Sempit
        Kebebasan Aplikasi dan Fisik
      Skema Pengalamatan Tiga Tingkat
        Nama Simbolis Domain FQDN
        Alamat Logis IP 32 Bit
        Alamat Fisik MAC 48 Bit
      Penelusuran Paket Jaringan
        Intra LAN Alamat MAC Tujuan
        Inter LAN Alamat MAC Router
        Transmutasi Ethernet Menuju PPP
      Analisis Forensik Ethereal
        Panel Atas Sekuens Frame
        Panel Tengah Hierarki Enkapsulasi
        Panel Bawah Dump Heksadesimal
    Berkeley Sockets API
      Abstraksi Titik Ujung Soket
        Deskriptor Bilangan Bulat Integer
        Batas Ruang Pengguna dan Kernel
      Mode Aliran TCP Stream
        Server Socket Bind Listen Accept
        Klien Socket Connect Aktif
        Siklus Baca Tulis Read Write
        Penutupan Anggun Fungsi Close
      Mode Datagram UDP
        Komunikasi Nirkoneksi Ringan
        Fungsi Kirim Terima Sendto Recvfrom
        Preservasi Batas Pesan Datagram
        Pengukuran Keterlambatan Waktu RTT
    Application Protocols Utilities
      Protokol Telnet RFC 854
        Terminal Maya NVT Universal
        Debugging Manual Port Server
      Protokol FTP RFC 959
        Koneksi Kontrol Permanen Port 21
        Koneksi Data Fana Port 20
        Perintah Teks dan Kode Balasan
      Protokol HTTP Web
        Sifat Nirstatus Protokol Stateless
        Perbedaan HTTP 10 dan 11 Persisten
        Struktur Baris Request dan Response
        Server Proksi Web dan Caching
        Manajemen Sesi Menggunakan Cookie
      Utilitas Diagnostik Sistem
        Ping Evaluasi RTT ICMP Echo
        Traceroute Pelacakan Rute IP TTL
        Ipconfig Informasi Antarmuka Windows
        Netstat Laporan Statistik Protokol
        Tcpdump Penyadapan Frame Kartu Jaringan
```

> [!tip] Cara Membaca Peta Konsep
> 1. **Mulai dari Cabang Protocols Services Layering:** Pahami alasan dasar pemisahan lapisan melalui studi kasus web browsing dan arsitektur DNS sebelum melangkah ke model referensi formal.
> 2. **Lanjutkan ke Cabang OSI Reference Model dan TCPIP Architecture Collaboration:** Pelajari bagaimana 7 lapisan OSI mendefinisikan terminologi enkapsulasi (SDU/PDU/SAP), lalu amati bagaimana Internet menyederhanakannya menjadi model jam pasir TCP/IP yang memadukan alamat IP 32-bit dan alamat MAC 48-bit.
> 3. **Masuk ke Cabang Berkeley Sockets API:** Hayati bagaimana teori lapisan transport diimplementasikan dalam kode program C untuk mode TCP dan UDP.
> 4. **Tuntaskan di Cabang Application Protocols Utilities:** Pelajari bagaimana protokol aplikasi (Telnet, FTP, HTTP) beroperasi di atas soket tersebut dan bagaimana perkakas diagnostik (Ping, Traceroute, Netstat) memverifikasi kesehatan jaringan."""

    # Normalizing line endings for search
    norm_text = text.replace("\r\n", "\n")
    norm_target = old_target.replace("\r\n", "\n")

    assert norm_target in norm_text, "Target mindmap block not found in KDJK.md!"

    new_replacement = """## **7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)**

Peta konsep berikut merangkum sintesis holistik seluruh materi **Pertemuan 2**, menghubungkan prinsip pemisahan lapisan modular, studi kasus penelusuran web end-to-end, taksonomi 7-lapis model OSI, mekanisme enkapsulasi SDU/PDU, arsitektur jam pasir TCP/IP, penelusuran paket intra dan antar-LAN, pemrograman soket jaringan Berkeley (TCP & UDP), protokol aplikasi terpopuler, hingga perkakas diagnostik jaringan:

```mermaid
flowchart TD
    classDef header fill:#1e3a8a,stroke:#1e40af,stroke-width:2px,color:#ffffff,font-weight:bold
    classDef foundation fill:#eff6ff,stroke:#3b82f6,stroke-width:1.5px,color:#1e3a8a
    classDef osi fill:#fef3c7,stroke:#f59e0b,stroke-width:1.5px,color:#92400e
    classDef tcpip fill:#ecfdf5,stroke:#10b981,stroke-width:1.5px,color:#065f46
    classDef sockets fill:#f3e8ff,stroke:#a855f7,stroke-width:1.5px,color:#6b21a8
    classDef app fill:#ffe4e6,stroke:#f43f5e,stroke-width:1.5px,color:#9f1239

    Root["<b>APLIKASI DAN ARSITEKTUR BERLAPIS</b><br/>(MK KDJK - IPB University)<br/>Leon-Garcia & Widjaja - Bab 2"]:::header

    %% Cabang 1: Protokol, Layanan & Prinsip Berlapis
    Root --> C1["<b>1. Protokol, Layanan & Prinsip Berlapis</b><br/>&bull; Reduksi Kompleksitas Desain Modular<br/>&bull; Independensi Antar-Lapisan<br/>&bull; Definisi Formal: Sintaksis & Semantik<br/>&bull; Taksonomi: App, Transport, Network"]:::foundation

    C1 --> C1_Web["<b>Studi Kasus: Web Browsing End-to-End</b><br/>&bull; Fase 1: Resolusi DNS Port 53 UDP<br/>&bull; Fase 2: TCP 3-Way Handshake Port 80<br/>&bull; Fase 3: Transaksi HTTP GET & 200 OK<br/>&bull; Ketergantungan Hierarkis Lapisan"]:::foundation

    C1 --> C1_DNS["<b>Arsitektur DNS Terdistribusi</b><br/>&bull; Basis Data Pohon Hierarkis Global<br/>&bull; Server Nama Lokal ISP (Resolver)<br/>&bull; 13 Server Nama Akar (Root A-M)<br/>&bull; Server TLD & Otoritatif Domain<br/>&bull; Karakteristik UDP: Ringan & Tanpa Garansi"]:::foundation

    %% Cabang 2: Model Referensi 7-Lapis OSI
    Root --> C2["<b>2. Model Referensi 7-Lapis OSI</b><br/>&bull; Standar Terbuka ISO 1970-an<br/>&bull; Arsitektur Konseptual Berlapis<br/>&bull; Protokol Peer & Entitas Lapisan<br/>&bull; Layanan Connection-Oriented vs Connectionless"]:::osi

    C2 --> C2_Layers["<b>Taksonomi 7 Lapisan OSI</b><br/>&bull; L1 Fisik: Transmisi Bit Mentah<br/>&bull; L2 Tautan Data: Framing & MAC<br/>&bull; L3 Jaringan: Perutean Paket Hop-by-Hop<br/>&bull; L4 Transport: End-to-End Byte Stream<br/>&bull; L5 Sesi: Manajemen Dialog Inter-Host<br/>&bull; L6 Presentasi: Enkripsi & Format Data<br/>&bull; L7 Aplikasi: Antarmuka Proses Pengguna"]:::osi

    C2 --> C2_Enkap["<b>Mekanisme Enkapsulasi & Primitif</b><br/>&bull; Relasi SDU vs PDU: SDU + Header = PDU<br/>&bull; Service Access Point (SAP) Antar-Lapisan<br/>&bull; Primitif: Request, Indication, Response, Confirm<br/>&bull; Segmentasi & Rekonstruksi (MTU Bound)<br/>&bull; Multiplexing & Demultiplexing via Tag/Port<br/>&bull; Trailer FCS: Deteksi Galat Siklik CRC"]:::osi

    %% Cabang 3: Arsitektur TCP/IP & Kolaborasi Antar-Lapisan
    Root --> C3["<b>3. Arsitektur TCP/IP & Kolaborasi Lapisan</b><br/>&bull; Filosofi Jaringan dari Jaringan<br/>&bull; Model Jam Pasir: IP sebagai Titik Sempit<br/>&bull; Desentralisasi & Forwarding Best-Effort<br/>&bull; Alamat 3 Tingkat: Domain, IP 32-bit, MAC 48-bit"]:::tcpip

    C3 --> C3_Trace["<b>Penelusuran Paket Inter/Intra-LAN</b><br/>&bull; Intra-LAN: MAC Tujuan Langsung Host<br/>&bull; Inter-LAN: MAC Tujuan = Default Gateway Router<br/>&bull; Transmutasi Media: Ethernet Frame ke HDLC/PPP<br/>&bull; IP TTL Decrement & Checksum Recalculation<br/>&bull; Dekapsulasi & Multiplexing Port di Host Tujuan"]:::tcpip

    C3 --> C3_Forensik["<b>Analisis Forensik Wireshark / Ethereal</b><br/>&bull; Panel Atas: Urutan Kronologis Frame<br/>&bull; Panel Tengah: Dekonstruksi Hierarki Enkapsulasi<br/>&bull; Panel Bawah: Payload Heksadesimal & ASCII<br/>&bull; Verifikasi Header: Frame -> IP -> TCP/UDP -> HTTP"]:::tcpip

    %% Cabang 4: Berkeley Sockets API
    Root --> C4["<b>4. Berkeley Sockets API</b><br/>&bull; Abstraksi Titik Ujung Komunikasi OS<br/>&bull; File Descriptor Bilangan Bulat Integer<br/>&bull; Jembatan User Space ke Kernel Space<br/>&bull; Struktur Data sockaddr_in & Port"]:::sockets

    C4 --> C4_TCP["<b>Mode TCP Stream (Byte-Stream)</b><br/>&bull; Server: socket() -> bind() -> listen() -> accept()<br/>&bull; Klien: socket() -> connect() Aktif<br/>&bull; Pertukaran Data: read()/write() & send()/recv()<br/>&bull; Penutupan Anggun: close() 4-Way FIN Handshake<br/>&bull; Garansi: Andal, Urut, Bebas Duplikasi"]:::sockets

    C4 --> C4_UDP["<b>Mode UDP Datagram (Connectionless)</b><br/>&bull; Operasi Langsung: sendto() & recvfrom()<br/>&bull; Tanpa Handshake: Overhead Rendah & Cepat<br/>&bull; Preservasi Batas Pesan (Message Boundary)<br/>&bull; Pengukuran RTT Presisi (Round-Trip Time)<br/>&bull; Sangat Cocok untuk DNS, Streaming, VoIP, Game"]:::sockets

    %% Cabang 5: Protokol Aplikasi & Utilitas Diagnostik IP
    Root --> C5["<b>5. Protokol Aplikasi & Utilitas IP</b><br/>&bull; Lapisan Teratas Tumpukan TCP/IP<br/>&bull; Protokol Standar RFC IETF<br/>&bull; Port Terkenal (Well-Known Ports 0-1023)<br/>&bull; Diagnostik & Pemantauan Sistem Jaringan"]:::app

    C5 --> C5_Protocols["<b>Protokol Lapisan Aplikasi Utama</b><br/>&bull; Telnet (RFC 854): Terminal Maya NVT (Port 23)<br/>&bull; FTP (RFC 959): 2 Koneksi (Kontrol 21 & Data 20)<br/>&bull; HTTP (RFC 1945/2616): Web Stateless (Port 80)<br/>&bull; HTTP 1.0 (Non-Persistent) vs 1.1 (Persistent/Pipelined)<br/>&bull; Proxy Caching & Header Cookie (State Management)"]:::app

    C5 --> C5_Utils["<b>Utilitas Diagnostik TCP/IP</b><br/>&bull; Ping: Uji Keterjangkauan via ICMP Echo<br/>&bull; Traceroute: Pemetaan Hop via IP TTL Exceeded<br/>&bull; Ipconfig/Ifconfig: Konfigurasi IP, Subnet, Gateway<br/>&bull; Netstat: Monitoring Soket Aktif & Port Listening<br/>&bull; Tcpdump / Wireshark: Packet Sniffing & Capture"]:::app
```

> [!tip] Cara Membaca Peta Konsep
> 1. **Titik Pusat (Biru Tua):** Mewakili tema besar Bab 2 mengenai aplikasi dan arsitektur berlapis (*Applications and Layered Architectures*).
> 2. **Cabang Fondasi (Biru Muda):** Pahami alasan pemisahan lapisan melalui studi kasus web browsing 3-fase dan arsitektur DNS terdistribusi sebelum melangkah ke model referensi formal.
> 3. **Cabang OSI Model (Kuning/Emas):** Pelajari taksonomi 7-lapis standar ISO, mekanisme enkapsulasi SDU/PDU, SAP, serta 4 primitif interaksi vertikal antar-lapisan.
> 4. **Cabang TCP/IP (Hijau Zamrud):** Amati bagaimana Internet menyederhanakannya menjadi arsitektur jam pasir (IP sebagai leher sempit), perutean paket melintasi router intra/inter-LAN, dan verifikasi forensik paket di Wireshark.
> 5. **Cabang Sockets API (Ungu):** Pelajari jembatan pemrograman antara *User Space* dan *Kernel Space* untuk mode TCP Stream yang andal dan mode UDP Datagram yang ringan.
> 6. **Cabang Aplikasi & Diagnostik (Merah Muda):** Tuntaskan pada protokol aplikasi standar (Telnet, FTP, HTTP) serta alat diagnostik administrator jaringan (Ping, Traceroute, Netstat, Tcpdump)."""

    # Also update the TOC in Pertemuan 2
    old_toc = "- [[#7. Peta Konsep]]"
    new_toc = "- [[#7. Peta Konsep & Mind Mapping Bab (Visual Knowledge Graph)]]"
    
    norm_text = norm_text.replace(old_toc, new_toc)
    norm_text = norm_text.replace(norm_target, new_replacement)

    # Restore CRLF if original had CRLF
    if has_crlf:
        final_text = norm_text.replace("\n", "\r\n")
    else:
        final_text = norm_text

    with open(file_path, "wb") as f:
        f.write(final_text.encode("utf-8"))

    print("Successfully updated Bab 2 Peta Konsep in KDJK.md!")

if __name__ == "__main__":
    main()
