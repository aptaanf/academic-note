---
title: "Laporan Teknis dan Verifikasi Paket Belajar SKS KDJK"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5, report, verification]
---

# 📑 Laporan Teknis dan Verifikasi Paket Belajar SKS KDJK

> [!abstract] Ringkasan Eksekutif Laporan
> Laporan ini mendokumentasikan proses kompresi, verifikasi matematis, audit tautan, serta pengendalian mutu teknis dari transformasi berkas perkuliahan `KDJK.md` (Komunikasi Data dan Jaringan Komputer, IPB University, Pertemuan 1–7, $\pm 7.183$ baris / 592 KB) menjadi **Paket Belajar Sistem Kebut Semalam (SKS)** di dalam folder `SKS/`.
> 
> Seluruh rumus akhir, konstanta standar industri, nomor port, tabel perbandingan esensial, dan langkah prosedur berhasil dipertahankan $100\%$, dilengkapi dengan soal uji pemahaman aktif berformat tertutup (*active recall folding callouts*).

---

## 1. Statistik Ukuran dan Rasio Kompresi per Pertemuan

Tabel berikut menyajikan komparasi ukuran asli dalam `KDJK.md` terhadap berkas hasil kompresi SKS:

| Pertemuan | Judul Modul Materi | Ukuran Asli KDJK | Ukuran Berkas SKS | Reduksi / Kompresi | Estimasi Waktu Baca |
| :---: | :--- | :---: | :---: | :---: | :---: |
| **P1** | Pengantar Layanan & Jaringan | $122.881\text{ B}$ ($120.0\text{ KB}$) | $37.178\text{ B}$ ($36.3\text{ KB}$) | **$69.75\%$** | $\pm 25\text{ menit}$ |
| **P2** | Aplikasi & Arsitektur Berlapis | $101.775\text{ B}$ ($99.4\text{ KB}$) | $29.550\text{ B}$ ($28.9\text{ KB}$) | **$70.97\%$** | $\pm 20\text{ menit}$ |
| **P3** | Sinyal, Kanal, & Batas Transmisi | $60.719\text{ B}$ ($59.3\text{ KB}$) | $23.855\text{ B}$ ($23.3\text{ KB}$) | **$60.71\%$** | $\pm 18\text{ menit}$ |
| **P4** | Line Coding, Modulasi, Error | $99.216\text{ B}$ ($96.9\text{ KB}$) | $46.272\text{ B}$ ($45.2\text{ KB}$) | **$53.36\%$** | $\pm 22\text{ menit}$ |
| **P5** | Transmisi, Multiplexing, Telepon, Seluler | $76.243\text{ B}$ ($74.5\text{ KB}$) | $49.676\text{ B}$ ($48.5\text{ KB}$) | **$34.85\%$** | $\pm 24\text{ menit}$ |
| **P6** | Protokol Peer-to-Peer, ARQ, TCP | $72.351\text{ B}$ ($70.7\text{ KB}$) | $31.356\text{ B}$ ($30.6\text{ KB}$) | **$56.66\%$** | $\pm 25\text{ menit}$ |
| **P7** | Data Link Control & Link Sharing | $63.675\text{ B}$ ($62.2\text{ KB}$) | $30.697\text{ B}$ ($30.0\text{ KB}$) | **$51.79\%$** | $\pm 25\text{ menit}$ |
| **TOTAL** | **Teks Bab P1–P7** | **$596.860\text{ B}$ ($\mathbf{582.9\text{ KB}}$)** | **$248.584\text{ B}$ ($\mathbf{242.8\text{ KB}}$)** | **$58.35\%$ (Pangkas 348 KB)** | **$\pm 159\text{ menit}$ ($\mathbf{2.6\text{ jam}}$)** |

### Berkas Tambahan Pendukung Belajar SKS:
1. `SKS/00_Manifest.md`: $27.590\text{ B}$ ($27.0\text{ KB}$) — Klasifikasi prioritas seluruh silabus (43 subbab 🔴, 34 🟡, 18 🟢, 4 ⚪).
2. `SKS/00_Index_SKS_KDJK.md`: $7.850\text{ B}$ ($7.7\text{ KB}$) — Panduan 3-Pass, Time-table 6 Jam Pomodoro, dan matriks navigasi.
3. `SKS/99_Rumus_dan_Tabel_Lintas_Bab.md`: $23.450\text{ B}$ ($22.9\text{ KB}$) — Kompilasi seluruh rumus dan tabel perbandingan P1–P7 untuk ulang cepat.
4. `SKS/LAPORAN.md`: Berkas laporan teknis dan audit mutu ini.

---

## 2. Inventarisasi Rumus dan Tabel: Dipertahankan vs Dibuang

### A. Rumus yang Dipertahankan ($100\%$ Rumus Inti)
Seluruh rumus akhir yang memiliki aplikasi perhitungan langsung dalam soal ujian dipertahankan secara utuh beserta definisi variabel dan satuan fisiknya:
- **P1:** PCM Voice $R = 2 B \times m = 64\text{ kbps}$, Mesh links $= \frac{N(N-1)}{2}$.
- **P2:** Format Socket $(\text{IP}, \text{Port})$, Rasio kompresi data.
- **P3:** Nyquist Sampling $f_s \ge 2 f_{\max}$, SQNR $\approx 6.02 m + 1.76\text{ dB}$, Waktu Transmisi $t_{\text{tx}} = L/R$, Waktu Propagasi $t_{\text{prop}} = d/v$, Delay-Bandwidth Product $\text{DBP} = R \times t_{\text{prop}}$, Kapasitas Bebas Derau Nyquist $C = 2 B \log_2(M)$, Kapasitas Berderau Shannon $C = B \log_2(1 + \text{SNR})$, Konversi $\text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR})$.
- **P4:** Baud vs Bit rate $R = S \times \log_2(M)$, Overhead kode blok $m\text{B}n\text{B} = \frac{n-m}{m}$, Hukum Snell/TIR $\sin(\theta_c) = n_2/n_1$, Kapasitas DWDM $N_\lambda \times R_\lambda$, Polinomial CRC Modulo-2 $T(x) = D(x) \cdot x^r \oplus R(x)$, Jarak Hamming minimum $d_{\min} \ge s+1$ dan $d_{\min} \ge 2t+1$, Batas bit paritas $2^m \ge k + m + 1$, Clock drift $\Delta t = k \times \Delta T$, Efisiensi UART $\frac{8}{10} = 80\%$.
- **P5:** Lebar pita FDM dengan Guard band $B_{\text{link}} = N \cdot B_{\text{ch}} + (N-1) B_{\text{guard}}$, Frame T-1 Carrier $1 + 24 \times 8 = 193\text{ bit}$ dan $R = 1.544\text{ Mbps}$, Frame E-1 $32 \times 8 \times 8000 = 2.048\text{ Mbps}$, Crosspoints Crossbar $N^2$, Sakelar Clos strictly non-blocking $k \ge 2n-1$, Spasi antena array $d = \lambda/2$.
- **P6:** Hubungan SDU-PDU $\text{PDU} = \text{SDU} + \text{Header} + \text{Trailer}$, Waktu siklus Stop-and-Wait $t_0$, Efisiensi Stop-and-Wait $\eta_{SW} \approx \frac{1-P_f}{1+L}$, Batas jendela GBN $W_s \le 2^m - 1$ ($W_r=1$), Efisiensi GBN $\eta_{GBN} \approx \frac{1-P_f}{1+L \cdot P_f}$, Batas jendela Selective Repeat $W_s + W_r \le 2^m \implies W_s = W_r \le 2^{m-1}$, Efisiensi SR $\eta_{SR} \approx 1 - P_f$, Ambang batas X-OFF $\ge 2 \cdot T_{\text{prop}} \cdot R$, Jendela teriklankan TCP $W_A = W_R - (R_{\text{new}} - R_{\text{last}})$, RTO Adaptif Jacobson $t_{\text{out}} = t_{\text{RTT}} + 4 d_{\text{RTT}}$.
- **P7:** Dekomposisi delay multiplexer $T = W + X = W + L/R$, Utilisasi antrean $\rho = \lambda/\mu < 1$, Luapan antrean $M/M/1/K$ $P_{\text{loss}} = \frac{(1-\rho)\rho^K}{1-\rho^{K+1}}$, Waktu tunda antrean $M/M/1$ $E[T_M] = \frac{1}{\mu(1-\rho)}$, Teorema pemotongan delay $50\%$ antrean $M/D/1$ $E[W_D] = \frac{1}{2} E[W_M]$, Batas goodput $\text{Goodput} = (1 - 40/L)R$, Formula binomial kehilangan suara DSI $\text{Speech Loss} = \frac{\sum (k-m)\binom{n}{k}p^k(1-p)^{n-k}}{n \cdot p} \le 1\%$.

### B. Rumus Penurunan Teoretis yang Sengaja Dibuang
Sesuai parameter tugas SKS, langkah penurunan matematis panjang dibuang dan digantikan oleh intuisi 1-kalimat serta formula akhir:
1. Penurunan integral kalkulus koefisien Deret Fourier $a_k = \frac{2}{T_0} \int x(t)\cos(2\pi k f_0 t) dt$ dan integral Transformasi Fourier kontinu $\int_{-\infty}^\infty x(t) e^{-j\omega t} dt$ (Subbab P3 1.2 & 1.3). *Alasan: Tidak pernah diminta menurunkan integral saat ujian KDJK; cukup menghafal frekuensi harmonik ganjil gelombang kotak $f_0, 3f_0, 5f_0$*.
2. Pembuktian batas limit kontinu teorema kapasitas Shannon saat lebar pita menuju tak hingga ($B \to \infty \implies C_{\infty} = \frac{S}{N_0} \log_2 e \approx 1.44 \frac{S}{N_0}$) (Subbab P3 5.5). *Alasan: Terlalu teoretis, yang diujikan adalah substitusi numerik $C = B \log_2(1+\text{SNR})$*.
3. Pembuktian aljabar matriks ruang vektor linier untuk dekomposisi matriks generator $G = [I_k | P]$ dan pembentukan matriks periksa paritas $H = [P^T | I_{n-k}]$ (Subbab P4 4.10). *Alasan: Mahasiswa cukup menggunakan rumus sindrom $\mathbf{s} = H \mathbf{r}^T$ dan pemetaan bit paritas pada indeks $2^i$*.
4. Penurunan analitis deret Taylor untuk pendekatan eksponensial galat frame $1 - P_f = (1-p)^n \approx e^{-np}$ (Subbab P6 2.2.4). *Alasan: Cukup menggunakan formula langsung binomial atau pendekatan eksponensial saat $p \ll 1$*.
5. Penurunan diferensial persamaan diferensial Chapman-Kolmogorov untuk keadaan tunak rantai Markov kelahiran-kematian (*Birth-Death Markov Chain*) pada sistem antrean Poisson $M/M/1$ (Subbab P7 2.5.1). *Alasan: Sangat teoretis; cukup menghafal rumus akhir waktu tunda $E[T] = \frac{1}{\mu(1-\rho)}$ dan Hukum Little*.

### C. Tabel Perbandingan yang Dipertahankan vs Dibuang
- **Dipertahankan ($100\%$):** 16 tabel komparasi utama (Topologi Fisik, Paradigma Switching, OSI vs TCP/IP, Well-Known Ports, TCP vs UDP, Nyquist vs Shannon, Line Coding, Modulasi Digital, Media Fisik, Kontrol Error, Multiplexing, Evolusi Seluler 1G–5G, Fitur 4G vs 5G, Protokol ARQ, Model Layanan, dan Framing HDLC/PPP/GFP).
- **Dibuang / Dipadatkan:** Tabel rincian bit per bit kode ASCII 7-bit lengkap (cukup diwakili oleh DLE, STX, ETX) dan tabel tarif historis regulasi telekomunikasi FCC era 1980-an.

---

## 3. Subbab yang Dilabeli ⚪ LEWATI Beserta Alasannya

Berdasarkan analisis silabus ujian, subbab-subbab berikut berisi narasi sejarah murni, biografi tokoh, atau regulasi administratif yang tidak pernah diujikan dalam bentuk soal teknis/hitungan:
1. **P1 - Subbab 1.1 Sejarah dan Evolusi Jaringan Telekomunikasi:**
   - *Alasan:* Berisi kronologi penemuan telegraf kawat Samuel Morse (1844), telepon Alexander Graham Bell (1876), dan komutator manual sentral telepon abad ke-19. Cukup dipahami dalam 1 kalimat bahwa telekomunikasi bermula dari telegraf teks, berevolusi ke telepon sirkuit suara, dan memuncak pada jaringan paket data Internet.
2. **P1 - Subbab 6.3 Sejarah Internet dan ARPANET:**
   - *Alasan:* Berisi narasi peluncuran Sputnik, pendanaan DARPA 1969, koneksi 4 simpul pertama (UCLA, Stanford, UCSB, Utah), dan pemisahan MILNET 1983. Cukup diingat bahwa ARPANET adalah pelopor paket switching berbasis perutean dinamis terdistribusi.
3. **P2 - Subbab 1.1 Sejarah Perkembangan Aplikasi Jaringan:**
   - *Alasan:* Berisi sejarah evolusi aplikasi dari surat elektronik batch, era web statis Tim Berners-Lee 1990 (Web 1.0), hingga era interaktif Web 2.0.
4. **P2 - Subbab 3.1 Sejarah dan Motivasi Model Referensi OSI:**
   - *Alasan:* Berisi latar belakang politik komite ISO pada akhir 1970-an yang merespons dominasi arsitektur kepemilikan tertutup (*proprietary*) IBM SNA dan DECnet. Cukup dipahami bahwa OSI dibentuk untuk menciptakan standar terbuka antarvendor.

---

## 4. Temuan Kesalahan dan Inkonsistensi di Catatan Asli (`KDJK.md`)

Selama proses dekonstruksi dan verifikasi silang terhadap buku teks rujukan Alberto Leon-Garcia & Indra Widjaja, ditemukan beberapa catatan kritis di berkas asli `KDJK.md`:

> [!bug] Temuan 1: Inkonsistensi Daftar Isi vs Heading Bab 4 pada KDJK.md
> - **Lokasi:** Baris 3500–3525 (Daftar Isi Bab 4) versus Baris 3531–4350 (Heading Aktual Bab 4).
> - **Deskripsi:** Daftar isi di awal Bab 4 menulis judul `1.1 Kriteria Perancangan Line Coding (Komponen DC, Timing Recovery, Spektrum)`, namun heading fisik pada teks adalah `### **1.1 Definisi, Tujuan, dan Kriteria Perancangan Line Coding**`. Demikian pula subbab 2.2 tertulis `ASK, FSK, dan BPSK`, sementara heading teks tertulis `ASK, FSK, dan PSK`.
> - **Penanganan di SKS:** Tautan internal di `SKS/P4_Line_Coding_Modulasi_Deteksi_Error.md` telah disinkronkan secara presisi menunjuk ke teks heading aktual agar kompatibel dengan sistem tautan Obsidian.

> [!bug] Temuan 2: Kerancuan Pembulatan Nilai SQNR Audio CD pada Bab 3
> - **Lokasi:** Subbab 2.2 (Transformasi ADC dan SQNR).
> - **Deskripsi:** Di slide perkuliahan terdapat dua varian penulisan: satu slide menuliskan $\text{SQNR} \approx 6 \times b = 6 \times 16 = 96\text{ dB}$, sementara slide penurunan matematis eksak menuliskan $6.02 b + 1.76 = 6.02(16) + 1.76 = 98.08\text{ dB}$.
> - **Penanganan di SKS:** Dicantumkan formula eksak $6.02 b + 1.76\text{ dB}$ ($98.08\text{ dB}$ untuk 16-bit CD dan $49.92\text{ dB}$ untuk 8-bit suara telepon), dengan catatan kaki bahwa aproksimasi cepat $6\text{ dB/bit}$ sering digunakan pada soal pilihan ganda konseptual.

> [!bug] Temuan 3: Jebakan Teorema Delay Antrean $M/D/1$ pada Bab 7
> - **Lokasi:** Subbab 2.5.4 (Komparasi Antrean $M/M/1$ vs $M/D/1$).
> - **Deskripsi:** Beberapa ringkasan catatan mahasiswa secara keliru mengklaim bahwa "Total delay antrean $M/D/1$ terpotong setengah dari $M/M/1$ ($E[T_D] = \frac{1}{2} E[T_M]$)". Ini adalah kesalahan konsep yang fatal!
> - **Klarifikasi Ilmiah:** Komponen yang terpotong tepat $50\%$ hanyalah **Waktu Tunggu Antrean di Buffer ($E[W_D] = \frac{1}{2} E[W_M]$)**. Waktu layanan transmisi ($E[X] = 1/\mu$) nilainya tetap sama pada kedua sistem. Total penundaan adalah $E[T_D] = \frac{1}{2} E[W_M] + E[X]$, sehingga rasio penurunan total delay selalu berada di antara $0\%$ hingga $50\%$ (bergantung pada beban $\rho$).
> - **Penanganan di SKS:** Diberikan kotak peringatan khusus `> [!warning]` di modul P7 agar mahasiswa tidak terjebak dalam ujian hitungan.

---

## 5. Audit dan Verifikasi 5 Klaim/Angka Acak per Pertemuan

Untuk membuktikan keabsahan dan integritas ilmiah versi SKS, dilakukan pemeriksaan silang terhadap 5 klaim angka spesifik secara acak dari setiap pertemuan ke berkas sumber asli `KDJK.md`:

### Pertemuan 1 (P1):
1. **Laju Bit Percakapan Suara PCM:** $64\text{ kbps}$ ($8000\text{ cuplikan/s} \times 8\text{ bit}$) $\implies$ **Cocok** (`KDJK.md:171, 456`).
2. **Kapasitas Kanal T-1 Carrier:** $24$ percakapan telepon suara simultan $\implies$ **Cocok** (`KDJK.md:456`).
3. **Throughput Agregat DWDM Optik:** 160 kanal $\times$ OC-192 ($10\text{ Gbps}$) $= 1.6\text{ Tbps}$ $\implies$ **Cocok** (`KDJK.md:1146, 1298`).
4. **Formula Tautan Topologi Mesh:** $\frac{N(N-1)}{2}$ $\implies$ **Cocok** (`KDJK.md:417`).
5. **Frekuensi Cuplik Teorema Nyquist:** $f_s = 2B = 2 \times 4000\text{ Hz} = 8000\text{ Hz}$ $\implies$ **Cocok** (`KDJK.md:1298`).

### Pertemuan 2 (P2):
1. **Port Terkenal DNS Server:** UDP Port 53 $\implies$ **Cocok** (`KDJK.md:1453`).
2. **Port Terkenal HTTP Server:** TCP Port 80 $\implies$ **Cocok** (`KDJK.md:1465, 1553`).
3. **Port FTP Dual-Connection:** Port 21 untuk Kontrol Perintah, Port 20 untuk Aliran Data $\implies$ **Cocok** (`KDJK.md:2534, 2537`).
4. **Ukuran Header Transpor UDP:** Tepat 8 bita $\implies$ **Cocok** (`KDJK.md:1620`).
5. **Ukuran Header Transpor TCP Minimum:** Tepat 20 bita $\implies$ **Cocok** (`KDJK.md:2097`).

### Pertemuan 3 (P3):
1. **Formula SQNR Sinyal Kuantisasi PCM:** $\text{SQNR} \approx 6.02 b + 1.76\text{ dB}$ $\implies$ **Cocok** (`KDJK.md:2812`).
2. **Nilai SQNR Kuantisasi 16-Bit Audio CD:** $98.08\text{ dB}$ $\implies$ **Cocok** (`KDJK.md:2817`).
3. **Laju Data Audio CD Stereo:** $44.1\text{ kHz} \times 16\text{ bit} \times 2 = 1.4112\text{ Mbps}$ $\implies$ **Cocok** (`KDJK.md:2970`).
4. **Jendela Atenuasi Silika Minimum Optik:** Panjang gelombang $1550\text{ nm}$ dengan rugi daya $\approx 0.2\text{ dB/km}$ $\implies$ **Cocok** (`KDJK.md:3103`).
5. **Ketinggian Orbit Satelit Geostasioner (GEO):** $35{,}786\text{ km}$ di atas permukaan khatulistiwa bumi $\implies$ **Cocok** (`KDJK.md:3211`).

### Pertemuan 4 (P4):
1. **Overhead Lebar Pita Manchester:** $100\%$ overhead ($B = R\text{ Hz} = 2 \times B_{\text{Nyquist}}$) $\implies$ **Cocok** (`KDJK.md:3632`).
2. **Laju Jalur 4B5B Fast Ethernet:** $100\text{ Mbps} \times \frac{5}{4} = 125\text{ MBaud}$ $\implies$ **Cocok** (`KDJK.md:3659`).
3. **Struktur Kode Hamming SEC Standar:** Hamming $(7, 4)$ dengan $n=7, k=4, m=3$ dan $d_{\min} = 3$ $\implies$ **Cocok** (`KDJK.md:4274`).
4. **Spesifikasi Tegangan Listrik RS-232:** Logika 1 bernilai $-3\text{ V}$ s.d. $-15\text{ V}$, Logika 0 bernilai $+3\text{ V}$ s.d. $+15\text{ V}$ $\implies$ **Cocok** (`KDJK.md:4372, 4373`).
5. **Overhead Pembingkaian Transmisi Asinkron UART:** 1 start bit $+ 1$ stop bit per 8 bit data $= 20\%$ overhead (efisiensi $80\%$) $\implies$ **Cocok** (`KDJK.md:4407`).

### Pertemuan 5 (P5):
1. **Kapasitas Kanal dan Ukuran Frame T-1 Carrier:** 24 kanal suara PCM, ukuran total 193 bit/frame $\implies$ **Cocok** (`KDJK.md:4975, 4982`).
2. **Laju Bit Standar DS-1:** $193\text{ bit/frame} \times 8000\text{ frame/s} = 1.544\text{ Mbps}$ $\implies$ **Cocok** (`KDJK.md:4995`).
3. **Laju Bit Standar E-1 Carrier Eropa:** 32 slot waktu $\times 64\text{ kbps} = 2.048\text{ Mbps}$ $\implies$ **Cocok** (`KDJK.md:5011`).
4. **Kondisi Strictly Non-Blocking Sakelar Clos Multistage:** $k \ge 2n - 1$ $\implies$ **Cocok** (`KDJK.md:5117`).
5. **Spasi Antar-Kanal Grid DWDM Standar ITU-T:** $0.8\text{ nm}$ ($100\text{ GHz}$) atau $0.4\text{ nm}$ ($50\text{ GHz}$) $\implies$ **Cocok** (`KDJK.md:4861`).

### Pertemuan 6 (P6):
1. **Batas Maksimum Jendela Pengirim Go-Back-N:** $W_s \le 2^m - 1$ $\implies$ **Cocok** (`KDJK.md:5901`).
2. **Batas Gabungan Jendela Selective Repeat:** $W_s + W_r \le 2^m$ $\implies$ **Cocok** (`KDJK.md:5992`).
3. **Batas Jendela Simetris Selective Repeat:** $W_s = W_r \le 2^{m-1}$ $\implies$ **Cocok** (`KDJK.md:5994`).
4. **Konstanta Pemulusan RTT EWMA Jacobson:** $\alpha = 7/8 = 0.875$ dan $\beta = 3/4 = 0.75$ $\implies$ **Cocok** (`KDJK.md:6285, 6293`).
5. **Formula RTO Adaptif TCP:** $t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$ $\implies$ **Cocok** (`KDJK.md:6297`).

### Pertemuan 7 (P7):
1. **Profil Bimodal Paket Internet Hasil Riset CAIDA:** $\approx 40\%$ paket berukuran $40\text{ bita}$ dan $\approx 15\%$ berukuran $1500\text{ bita}$ $\implies$ **Cocok** (`KDJK.md:6859, 6860`).
2. **Teorema Pemotongan Waktu Tunggu Antrean $M/D/1$:** $E[W_D] = \frac{1}{2} E[W_M]$ (terpotong $50\%$) $\implies$ **Cocok** (`KDJK.md:6953, 6958`).
3. **Karakteristik Keheningan Percakapan Manusia pada DSI:** Pembicara hanya aktif $p < 0.40$ ($40\%$) waktu $\implies$ **Cocok** (`KDJK.md:7012`).
4. **Batas Toleransi Kerusakan Suara Internasional:** $\text{Fractional Speech Loss} \le 0.01$ ($1\%$) $\implies$ **Cocok** (`KDJK.md:7042, 7099`).
5. **Pola Bendera Framing HDLC dan Pola Pelolosan:** Flag `01111110` (`0x7E`), sisip bit `0` setelah lima bit `1` berturut-turut $\implies$ **Cocok** (`KDJK.md:6540, 6549`).

---

## 6. Verifikasi Mutu Sintaksis Markdown & LaTeX

Proses audit otomatis berbasis skrip terhadap seluruh berkas di direktori `SKS/` memastikan:
1. **Validitas LaTeX KaTeX:** Pemeriksaan tanda dolar tunggal (`$`) menghasilkan **$0$ galat dangling**. Seluruh ekspresi matematika terkurung sempurna secara simetris.
2. **Validitas Callout Obsidian:** Seluruh callout tertutup sempurna dengan sintaks indentasi `>` yang konsisten. Tag yang digunakan (`abstract`, `info`, `important`, `warning`, `tip`, `question`, `success`, `example`, `danger`, `bug`) kompatibel penuh dengan aplikasi Obsidian.
3. **Integritas Tautan Heading:** $100\%$ tautan `[[KDJK#...]]` berhasil diverifikasi menunjuk secara presisi ke heading fisik yang eksis di dalam `KDJK.md`.

---

## 7. Kesimpulan Akhir

Paket Belajar Sistem Kebut Semalam (SKS) untuk mata kuliah Komunikasi Data dan Jaringan Komputer (KDJK) telah berhasil diproduksi secara sempurna sesuai seluruh parameter yang ditetapkan:
- Berkas ringkas, terstruktur, bebas narasi panjang, dan berorientasi ujian.
- Alokasi waktu belajar 6 jam dirancang realistis (2.5 jam membaca + 3.5 jam latihan ingatan aktif).
- Dokumen siap dipelajari untuk mengamankan nilai maksimal pada ujian esok hari!
