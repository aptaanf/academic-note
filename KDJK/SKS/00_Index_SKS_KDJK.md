---
title: "Panduan Belajar SKS KDJK (Sistem Kebut Semalam)"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5, index]
---

# ⚡ Panduan Belajar SKS KDJK: Sistem Kebut Semalam (Ujian Besok!)

> [!abstract] Misi Belajar Kilat 6 Jam
> Waktu Anda terbatas, tetapi ujian Komunikasi Data dan Jaringan Komputer (KDJK) menuntut pemahaman eksak: rumus kapasitas kanal, teknik modulasi & line coding, perhitungan CRC/Hamming, protokol ARQ, pensaklaran sirkuit/paket, hingga arsitektur 4G/5G.
> 
> Paket belajar SKS ini dirancang khusus untuk memotong 80% narasi panjang dan mempertahankan 100% rumus akhir, angka standar, tabel perbandingan, dan mekanisme kritis.

---

## 🎯 Strategi Belajar 3-Pass (Three-Pass Method)

Untuk memaksimalkan retensi memori jangka pendek menjadi ingatan aktif dalam 6 jam, **JANGAN** membaca catatan secara linier dari halaman pertama seperti membaca novel. Terapkan metode 3-Pass berikut:

```mermaid
flowchart TD
    P1["Pass 1: Peta Mental Global (±20 Menit)\nBaca '10 Hal Wajib Hafal' P1 s.d. P7"] --> B1["Jeda 5 Menit"]
    B1 --> P2["Pass 2: Bedah Inti 🔴 & 🟡 (±160 Menit)\nPelajari Rumus, Tabel, & Kerjakan Cek Pemahaman"]
    P2 --> B2["Jeda 15 Menit (Makan/Istirahat)"]
    B2 --> P3["Pass 3: Uji Aktif & Kuis Kilat (±70 Menit)\nKerjakan Kuis Kilat P1-P7 & 99 Rumus Lintas Bab"]
    P3 --> B3["Pass 4: Review Buffer & Tidur (±45 Menit)\nUlangi Kesalahan, Lalu Wajib Tidur!"]
```

### 1. Pass 1: Bangun Kerangka Mental (⏱ 20 Menit)
- Buka setiap file pertemuan ([[P1_Pengantar_Layanan_Jaringan|P1]] hingga [[P7_Data_Link_Control_Link_Sharing|P7]]).
- Baca **HANYA** callout `> [!info] Peta Kilat` dan `> [!important] 10 Hal Wajib Hafal`.
- **Target:** Mengetahui "apa saja yang ada" sehingga otak Anda tidak kaget saat menyelam ke dalam detail teknis.

### 2. Pass 2: Bedah Subbab 🔴 Wajib lalu 🟡 Penting (⏱ 160 Menit)
- Pelajari subbab berlabel 🔴 WAJIB terlebih dahulu (rumus, tabel perbandingan, dan mekanisme rawan tertukar).
- Lanjutkan ke subbab 🟡 PENTING (definisi dan konsep sebab-akibat yang sering keluar sebagai soal uraian).
- **Skim** subbab 🟢 (cukup baca `[!abstract]`), dan **lewati** ⚪.
- **Wajib:** Setiap kali menjumpai callout `> [!question]- Cek Pemahaman`, **TUTUP JAWABAN DULU!** Coba jawab dalam hati atau coret di kertas sebelum membuka solusi.

### 3. Pass 3: Uji Aktif Kuis Kilat (⏱ 70 Menit)
- Kerjakan seluruh `## ⚡ Kuis Kilat Akhir Pertemuan` (5 soal per pertemuan $\times 7 = 35$ soal).
- Catat soal yang salah atau ragu-ragu.
- Buka [[99_Rumus_dan_Tabel_Lintas_Bab|99_Rumus_dan_Tabel_Lintas_Bab.md]] untuk memastikan semua persamaan dan angka penting sudah nempel di kepala.

### 4. Pass 4: Buffer Mengulang Kesalahan & Istirahat (⏱ 45 Menit)
- Buka kembali subbab yang tadi salah saat pengerjaan Kuis Kilat.
- Cek seluruh checklist pemahaman `- [ ]` di akhir setiap file.
- **TIDUR CUKUP (Minimal 4–5 Jam):** Otak butuh fase tidur REM untuk mengonsolidasikan formula matematika dan nomor urut protokol ke memori jangka pendek. Bergadang semalaman tanpa tidur akan membuat Anda *blank* saat menghitung CRC atau batas jendela Hamming besok!

---

## ⏰ Jadwal Waktu Belajar 6 Jam (Time Table Pomodoro)

Gunakan pembagian blok 25–30 menit dengan jeda istirahat terencana:

| Blok Waktu | Durasi | Target Materi | Fokus Utama |
| :---: | :---: | :--- | :--- |
| **00:00 – 00:25** | 25 mnt | **Pass 1: Peta Mental P1–P7** | Baca 10 Hal Wajib Hafal dari seluruh pertemuan P1 s.d. P7 |
| *00:25 – 00:30* | 5 mnt | *Jeda Singkat 1* | Minum air putih, peregangan mata |
| **00:30 – 01:00** | 30 mnt | **P1 & P2: Layanan & Arsitektur** | Topologi, multiplexing vs switching, OSI 7-layer, Sockets, HTTP/FTP, DNS/Ping |
| *01:00 – 01:05* | 5 mnt | *Jeda Singkat 2* | Tarik napas, rileks |
| **01:05 – 01:35** | 30 mnt | **P3: Batas Fundamental & Kanal** | Fourier, ADC (Nyquist & SQNR PCM), tunda transmisi vs propagasi, ISI, Nyquist vs Shannon |
| *01:35 – 01:40* | 5 mnt | *Jeda Singkat 3* | Jalan-jalan kecil |
| **01:40 – 02:15** | 35 mnt | **P4: Line Coding, Modulasi, Error** | Manchester vs AMI, QAM ($R = S \times k$), TIR serat optik, CRC modulo-2, Hamming SEC, RS-232/UART |
| *02:15 – 02:30* | 15 mnt | *Istirahat Panjang* | Makan camilan ringan, cuci muka |
| **02:30 – 03:05** | 35 mnt | **P5: Transmisi & Jaringan Seluler** | Guard band FDM, Frame T-1 ($193\text{ b}, 1.544\text{ M}$), Crossbar vs TSI, SS7, 4G EPC All-IP, 5G NR |
| *03:05 – 03:10* | 5 mnt | *Jeda Singkat 4* | Minum air |
| **03:10 – 03:45** | 35 mnt | **P6: Protokol P2P, ARQ, & TCP** | End-to-End argument, GBN ($W_s \le 2^m-1$), SR ($W_s=W_r \le 2^{m-1}$), TCP 3-Way Handshake, RTO Jacobson |
| *03:45 – 03:50* | 5 mnt | *Jeda Singkat 5* | Peregangan |
| **03:50 – 04:20** | 30 mnt | **P7: Data Link Control & Sharing** | Bit stuffing HDLC, PPP XOR escape, antrean $M/M/1$ vs $M/D/1$ (potong delay 50%), goodput, DSI |
| *04:20 – 04:30* | 10 mnt | *Jeda Singkat 6* | Istirahat sejenak sebelum evaluasi |
| **04:30 – 05:15** | 45 mnt | **Pass 3: Eksekusi Kuis Kilat** | Kerjakan seluruh 35 soal Kuis Kilat di akhir setiap bab (evaluasi aktif) |
| **05:15 – 06:00** | 45 mnt | **Pass 4: Formula Review & Buffer** | Buka [[99_Rumus_dan_Tabel_Lintas_Bab]], ulangi soal yang salah, lalu **SEGERA TIDUR**! |

---

## 📊 Matriks Pertemuan × Prioritas × Estimasi Waktu

Gunakan tabel navigasi cepat ini untuk langsung menuju file modul yang Anda butuhkan:

| Pertemuan | Judul Modul SKS | Subbab 🔴 | Subbab 🟡 | Subbab 🟢 | Est. Baca | Tautan Berkas |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: |
| **P1** | Pengantar Layanan & Jaringan | 5 subbab | 5 subbab | 5 subbab | ±25 mnt | [[P1_Pengantar_Layanan_Jaringan]] |
| **P2** | Aplikasi & Arsitektur Berlapis | 4 subbab | 5 subbab | 2 subbab | ±20 mnt | [[P2_Aplikasi_Arsitektur_Berlapis]] |
| **P3** | Sinyal, Kanal, & Batas Transmisi | 6 subbab | 2 subbab | 2 subbab | ±18 mnt | [[P3_Sinyal_Kanal_Batas_Transmisi]] |
| **P4** | Line Coding, Modulasi, Deteksi Error | 8 subbab | 6 subbab | 0 subbab | ±22 mnt | [[P4_Line_Coding_Modulasi_Deteksi_Error]] |
| **P5** | Transmisi, Multiplexing, Telepon, Seluler | 8 subbab | 8 subbab | 2 subbab | ±24 mnt | [[P5_Transmisi_Multiplexing_Telepon_Seluler]] |
| **P6** | Protokol Peer-to-Peer, ARQ, TCP | 6 subbab | 4 subbab | 1 subbab | ±25 mnt | [[P6_Protokol_P2P_ARQ_TCP]] |
| **P7** | Data Link Control & Link Sharing | 6 subbab | 4 subbab | 1 subbab | ±25 mnt | [[P7_Data_Link_Control_Link_Sharing]] |
| **TOTAL** | **Paket Lengkap SKS KDJK** | **43** | **34** | **18** | **±159 mnt** | *(2.5 jam baca + 3.5 jam latihan)* |

---

## 📂 Navigasi Berkas Paket Belajar SKS

1. **Daftar Klasifikasi Prioritas Silabus:**
   - [[00_Manifest|00_Manifest.md]]: Tabel pemetaan prioritas (🔴/🟡/🟢/⚪) seluruh subpokok bahasan P1–P7 dengan alasan teknisnya.
2. **Modul Pertemuan Ringkas & Latihan:**
   - [[P1_Pengantar_Layanan_Jaringan|P1: Pengantar Layanan dan Jaringan Komunikasi]]
   - [[P2_Aplikasi_Arsitektur_Berlapis|P2: Aplikasi dan Arsitektur Protokol Berlapis]]
   - [[P3_Sinyal_Kanal_Batas_Transmisi|P3: Sinyal, Transformasi Kanal, dan Batas Transmisi]]
   - [[P4_Line_Coding_Modulasi_Deteksi_Error|P4: Line Coding, Modulasi Digital, Media, dan Deteksi Error]]
   - [[P5_Transmisi_Multiplexing_Telepon_Seluler|P5: Sistem Transmisi, Multiplexing, Telepon, dan Seluler 4G/5G]]
   - [[P6_Protokol_P2P_ARQ_TCP|P6: Protokol Peer-to-Peer, ARQ, dan Layanan TCP]]
   - [[P7_Data_Link_Control_Link_Sharing|P7: Pengontrolan Data Link dan Pembagian Link]]
3. **Senjata Pamungkas Ulang Cepat:**
   - [[99_Rumus_dan_Tabel_Lintas_Bab|99_Rumus_dan_Tabel_Lintas_Bab.md]]: Seluruh formula matematika, konstanta standar, dan tabel perbandingan P1–P7 dalam satu dokumen ringkas!
4. **Laporan Teknis & Audit:**
   - [[Semester 5/SKS/KDJK/LAPORAN|LAPORAN.md]]: Laporan kompresi ukuran, verifikasi formula, temuan kesalahan di catatan asli, dan audit akurasi.
