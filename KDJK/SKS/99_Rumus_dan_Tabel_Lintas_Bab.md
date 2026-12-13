---
title: "Buku Saku: Rumus dan Tabel Perbandingan Lintas Bab KDJK"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5, cheatsheet, formulas]
---

# 📑 Buku Saku: Rumus dan Tabel Perbandingan Lintas Bab (P1–P7)

> [!abstract] Lembar Ringkas Ulang Cepat (Quick Revision Sheet)
> Dokumen ini menghimpun **seluruh formulasi matematika, konstanta standar industri, dan tabel perbandingan sistemik** dari Pertemuan 1 hingga Pertemuan 7 mata kuliah Komunikasi Data dan Jaringan Komputer (KDJK). Gunakan dokumen ini pada 45 menit terakhir sebelum ujian untuk mengunci seluruh rumus di kepala Anda!

---

## 📚 Pertemuan 1: Pengantar Layanan & Jaringan Komunikasi
*Kembali ke modul lengkap: [[P1_Pengantar_Layanan_Jaringan]]*

### Formulasi Kunci P1
1. **Laju Bit Percakapan Suara Digital Dasar (PCM Voice):**
   $$R = 2 B \times m = 2(4000\text{ Hz}) \times 8\text{ bit} = \mathbf{64\text{ kbps}} \quad (\text{Standar Kanal DS-0})$$
2. **Kebutuhan Saluran Topologi Mesh Penuh (*Full Mesh*):**
   $$\text{Jumlah Tautan Fisik} = \frac{N(N - 1)}{2}$$
   - $N$: Jumlah stasiun/simpul terminal.

### Tabel Perbandingan P1
#### Tabel 1.1: Komparasi Topologi Fisik Jaringan
| Parameter | Mesh Penuh (*Mesh*) | Bintang (*Star*) | Bus Bersama (*Bus*) | Cincin (*Ring*) |
| :--- | :--- | :--- | :--- | :--- |
| **Kebutuhan Kabel** | Maksimal: $N(N-1)/2$ | Sedang: $N$ bentangan | Minimal: 1 kabel tulang punggung | Hemat: $N$ segmen titik-ke-titik |
| **Titik Rawan Tunggal**| Tidak ada (sangat tahan) | Hub / Sakelar Pusat (*Switch*) | Kabel bus utama putus | Satu repeater/stasiun putus |
| **Isolasi Kerusakan** | Sangat mudah | Sangat mudah | Sangat sulit dilacak | Cepat terdeteksi |
| **Biaya Instalasi** | Sangat mahal (CapEx tinggi) | Terjangkau & paling populer | Murah untuk jaringan kecil | Menengah |

#### Tabel 1.2: Komparasi Paradigma Pensaklaran
| Parameter | Circuit Switching | Message Switching | Packet Switching |
| :--- | :--- | :--- | :--- |
| **Pemesanan Jalur** | Wajib reservasi sirkuit di awal | Tanpa pemesanan | Tanpa pemesanan sirkuit fisik |
| **Penyimpanan Pesan** | Nol penyimpanan di switch | Seluruh pesan disimpan di disk | Paket kecil disimpan di RAM buffer |
| **Karakteristik Tunda** | Ada delay setup, nol delay antrean | Delay antrean sangat tinggi | Delay antrean kecil & dinamis |
| **Efisiensi Saluran** | Rendah (boros saat hening) | Tinggi | **Sangat Tinggi (Multiplexing Statistik)** |

---

## 📚 Pertemuan 2: Aplikasi dan Arsitektur Berlapis
*Kembali ke modul lengkap: [[P2_Aplikasi_Arsitektur_Berlapis]]*

### Formulasi Kunci P2
1. **Pengalamatan Soket Sistem Operasi:**
   $$\text{Alamat Soket End-to-End} = (\text{Alamat IP Global}, \text{Nomor Port Transpor})$$

### Tabel Perbandingan P2
#### Tabel 2.1: Pemetaan Lapisan OSI 7-Layer vs TCP/IP
| No | Lapisan OSI (7 Layers) | PDU | Unit Alamat | Protokol Utama | Padanan TCP/IP |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 7 | **Application** | Data / Pesan | Nama Domain / URI | HTTP, DNS, FTP, SMTP | **Application Layer** (Lapisan 5) |
| 6 | **Presentation** | Data | Sintaks / Format | ASCII, JPEG, TLS/SSL | *(Menyatu di Aplikasi)* |
| 5 | **Session** | Data | ID Sesi | RPC, NetBIOS | *(Menyatu di Aplikasi)* |
| 4 | **Transport** | **Segment / Datagram**| **Nomor Port (16-bit)** | **TCP, UDP** | **Transport Layer** (Lapisan 4) |
| 3 | **Network** | **Packet / Datagram** | **Alamat IP (32/128-bit)**| **IPv4, IPv6, ICMP, OSPF** | **Internet Layer** (Lapisan 3) |
| 2 | **Data Link** | **Frame** | **Alamat MAC (48-bit)** | **Ethernet, Wi-Fi, PPP, HDLC**| **Network Interface** (Lapisan 1-2) |
| 1 | **Physical** | **Bit** | Pin / Level Voltase | RS-232, Cat6, Serat Optik | **Network Interface** (Lapisan 1-2) |

#### Tabel 2.2: Nomor Port Standar Layanan Internet (*Well-Known Ports*)
| Protokol | Port | Lapisan Transpor | Sifat Layanan | Deskripsi Fungsi |
| :--- | :---: | :---: | :--- | :--- |
| **FTP Data** | **20** | TCP | Connection-Oriented | Mengalirkan data berkas aktual |
| **FTP Control**| **21** | TCP | Connection-Oriented | Perintah kendali autentikasi klien-server |
| **SSH** | **22** | TCP | Connection-Oriented | Akses terminal terenkripsi aman |
| **Telnet** | **23** | TCP | Connection-Oriented | Terminal teks polos tak terenkripsi |
| **SMTP** | **25** | TCP | Connection-Oriented | Pengiriman email antar-server mail |
| **DNS** | **53** | **UDP (dan TCP)**| Datagram / Stream | Penerjemahan nama domain ke alamat IP |
| **DHCP** | **67 / 68**| UDP | Connectionless | Konfigurasi alamat IP otomatis |
| **HTTP** | **80** | TCP | Connection-Oriented | Web transfer dokumen HTML polos |
| **HTTPS** | **443** | TCP | Connection-Oriented | Web transfer terenkripsi TLS/SSL |

#### Tabel 2.3: Komparasi Protokol Transpor TCP vs UDP
| Parameter | TCP (*Transmission Control Protocol*) | UDP (*User Datagram Protocol*) |
| :--- | :--- | :--- |
| **Model Layanan** | Berorientasi Koneksi (*Connection-Oriented*) | Tanpa Koneksi (*Connectionless*) |
| **Jaminan Keandalan** | Andal (*Reliable* via ACK & Retransmisi) | *Best-Effort* (tidak andal) |
| **Keteraturan Urutan** | Menjamin data tiba berurutan | Tidak menjamin urutan (*out-of-order*) |
| **Kendali Aliran & Kongesti**| Ada (*Flow Control* & *Congestion Control*) | Tidak ada kendali aliran/kongesti |
| **Ukuran Header** | Minimum $20\text{ bita}$ (hingga $60\text{ bita}$) | Ringan: tepat **$8\text{ bita}$** |
| **Aplikasi Ideal** | Web (HTTP), Email (SMTP), Transfer file (FTP) | Video streaming, VoIP, Game online, DNS |

---

## 📚 Pertemuan 3: Dasar Sinyal, Kanal, dan Batas Transmisi
*Kembali ke modul lengkap: [[P3_Sinyal_Kanal_Batas_Transmisi]]*

### Formulasi Kunci P3
1. **Deret Fourier Sinyal Periodik:**
   $$x(t) = a_0 + \sum_{k=1}^\infty a_k \cos(2\pi k f_0 t) + \sum_{k=1}^\infty b_k \sin(2\pi k f_0 t)$$
2. **Kriteria Pencuplikan Nyquist (ADC Sampling Rate):**
   $$f_s \ge 2 f_{\max} = 2 B \quad [\text{cuplikan/detik atau Hz}]$$
3. **Rasio Sinyal terhadap Derau Kuantisasi (SQNR):**
   $$\text{SQNR} \approx 6.02 m + 1.76 \quad [\text{dB}]$$
   - $m$: Jumlah bit kuantisasi per cuplikan ($m = \log_2(L)$). Setiap penambahan 1 bit menaikkan SQNR sebesar $\approx 6\text{ dB}$.
4. **Dekomposisi Penundaan Transmisi vs Propagasi:**
   $$t_{\text{tx}} = \frac{L}{R} \quad [\text{detik}], \quad t_{\text{prop}} = \frac{d}{v} \quad [\text{detik}]$$
   - $L$: Ukuran paket (bit), $R$: Laju transmisi (bps), $d$: Jarak kabel (m), $v$: Kecepatan rambat ($\approx 2 \times 10^8\text{ m/s}$).
5. **Produk Tunda-Lebar Pita (Delay-Bandwidth Product):**
   $$\text{DBP} = R \times t_{\text{prop}} = R \times \frac{d}{v} \quad [\text{bit}]$$
6. **Teorema Kapasitas Kanal Bebas Derau Nyquist:**
   $$C = 2 B \log_2(M) \quad [\text{bps}]$$
   - $B$: Lebar pita kanal (Hz), $M$: Jumlah level tegangan diskret.
7. **Teorema Kapasitas Kanal Berderau Shannon:**
   $$C = B \log_2(1 + \text{SNR}) \quad [\text{bps}]$$
   - $\text{SNR} = \frac{P_{\text{signal}}}{P_{\text{noise}}}$ (rasio daya linier).
8. **Konversi SNR Desibel ke Rasio Linier:**
   $$\text{SNR}_{\text{dB}} = 10 \log_{10}(\text{SNR}) \implies \text{SNR} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$$

### Tabel Perbandingan P3
#### Tabel 3.1: Komparasi Kapasitas Nyquist vs Shannon
| Parameter Evaluasi | Formula Nyquist | Formula Shannon |
| :--- | :--- | :--- |
| **Kondisi Kanal** | Kanal ideal tanpa derau (*noiseless*) | Kanal riil didera derau termal aditif (*AWGN*) |
| **Variabel Pembatas** | Lebar pita ($B$) dan Tingkat Tegangan ($M$) | Lebar pita ($B$) dan Rasio Daya Derau ($\text{SNR}$) |
| **Sifat Batas** | Batas teknologi modulasi pemancar | **Batas fisik mutlak alam semesta (*universal upper bound*)** |
| **Kenaikan Kapasitas** | Logaritmik terhadap level diskret $M$ | Logaritmik terhadap daya sinyal SNR |

---

## 📚 Pertemuan 4: Line Coding, Modulasi, Media, dan Deteksi Error
*Kembali ke modul lengkap: [[P4_Line_Coding_Modulasi_Deteksi_Error]]*

### Formulasi Kunci P4
1. **Relasi Baud Rate ($S$) dan Bit Rate ($R$):**
   $$R = S \times \log_2(M) = S \times k \quad [\text{bps}]$$
   - $M$: Jumlah simbol konstelasi, $k$: Bit per simbol ($k = \log_2 M$).
2. **Efisiensi Overhead Kode Blok $m\text{B}n\text{B}$:**
   $$\text{Overhead} = \frac{n - m}{m} \times 100\%$$
   - 4B5B: $\frac{5-4}{4} = 25\%$; 8B10B: $\frac{10-8}{8} = 25\%$; 64B66B: $\frac{2}{64} \approx 3.125\%$.
3. **Hukum Refleksi Internal Total Serat Optik (TIR):**
   $$\sin(\theta_c) = \frac{n_2}{n_1} \implies \theta_c = \sin^{-1}\left(\frac{n_2}{n_1}\right) \quad (n_1 > n_2)$$
4. **Kapasitas Agregat DWDM:**
   $$\text{Kapasitas Total} = N_{\lambda} \times R_{\lambda} \quad [\text{bps}]$$
5. **Polinomial Pembagian CRC Modulo-2:**
   $$T(x) = D(x) \cdot x^r \oplus R(x)$$
   - $r$: Derajat generator $G(x)$ (jumlah bit $G$ dikurang 1). $R(x)$: Sisa pembagian modulo-2 (FCS).
6. **Teorema Jarak Hamming Minimum ($d_{\min}$):**
   - Mendeteksi $s$ bit galat: $d_{\min} \ge s + 1$
   - Mengoreksi $t$ bit galat: $d_{\min} \ge 2t + 1$
7. **Batas Kode Hamming Linier:**
   $$2^m \ge k + m + 1 = n + 1$$
   - Hamming $(7, 4)$: $n=7, k=4, m=3$. Sindrom $\mathbf{s} = H \mathbf{r}^T$ menyatakan desimal letak bit yang rusak!
8. **Akumulasi Pergeseran Jam (*Clock Drift*):**
   $$\Delta t = k \times \Delta T$$
9. **Efisiensi Transmisi Asinkron UART:**
   $$\text{Efisiensi} = \frac{\text{Bit Data}}{\text{Start} + \text{Data} + \text{Parity} + \text{Stop}} = \frac{8}{1 + 8 + 0 + 1} = \mathbf{80\%} \quad (\text{Overhead } 20\%)$$

### Tabel Perbandingan P4
#### Tabel 4.1: Komparasi Skema Line Coding
| Skema Line Coding | Komponen DC | Sinkronisasi Jam | Kebutuhan Lebar Pita | Kekebalan Polaritas | Aplikasi Standar |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Polar NRZ** | Nol (jika data seimbang) | Buruk pada deretan 0/1 | Rendah ($R/2$) | Tidak | Sirkuit digital serial pendek |
| **NRZ-Inverted (NRZI)**| Bergantung data | Baik pada 1, buruk pada 0| Rendah ($R/2$) | **Ya (Diferensial)** | USB, FDDI |
| **Bipolar AMI** | **Tepat Nol ($0\text{ DC}$)** | Baik pada 1, butuh B8ZS/HDB3| **Sangat Rendah / Rapat**| Tidak | T-1 / E-1 Carrier Telco |
| **Manchester** | **Tepat Nol ($0\text{ DC}$)** | **Sempurna (Transisi tiap bit)**| Tinggi ($2 \times$ Nyquist / $R$)| Tidak | Ethernet 10Base-T (802.3) |
| **Diff. Manchester** | **Tepat Nol ($0\text{ DC}$)** | **Sempurna (Transisi tiap bit)**| Tinggi ($2 \times$ Nyquist / $R$)| **Ya (Diferensial)** | Token Ring (802.5) |
| **Kode Blok 4B5B** | Terkendali | Baik (dipasangkan NRZI) | Sedang (Overhead $25\%$)| Bergantung physical | Fast Ethernet 100Base-FX |

#### Tabel 4.2: Komparasi Skema Modulasi Digital
| Skema Modulasi | Parameter Pembawa | Bit/Simbol ($k$) | Efisiensi Spektral | Ketahanan Derau | Aplikasi Tipikal |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **ASK / OOK** | Amplitudo | $1$ | Sedang | Rendah (rentan derau amplitudo) | Serat optik IM/DD, remote murah |
| **FSK** | Frekuensi | $1$ | Rendah | Sedang | Modem Bell 103, pager |
| **BPSK** | Fase ($0, \pi$) | $1$ | Sedang | **Sangat Tinggi (Optimal biner)** | Satelit militer, deep-space link |
| **QPSK / 4-QAM** | Amplitudo & Fase | $2$ | $2\text{ bps/Hz}$ | Tinggi | Satelit DVB-S, seluler 3G/4G |
| **16-QAM** | Amplitudo & Fase | $4$ | $4\text{ bps/Hz}$ | Sedang (butuh SNR lebih tinggi) | Modem kabel DOCSIS, Wi-Fi 4 |
| **64-QAM / 256-QAM**| Amplitudo & Fase | $6 - 8$ | $6 - 8\text{ bps/Hz}$| Rendah (butuh saluran sangat bersih)| DOCSIS 3.1, Wi-Fi 5/6, LTE-A |

#### Tabel 4.3: Komparasi Media Transmisi Fisik
| Media Transmisi | Lebar Pita / Frekuensi | Jarak Jangkau Maksimal | Kerentanan EMI / Redaman | Keunggulan Utama |
| :--- | :--- | :--- | :--- | :--- |
| **UTP Cat 5e / Cat 6** | $100 - 250\text{ MHz}$ | **$100\text{ meter}$** | Sedang (*common-mode rejection*) | Murah, fleksibel, mudah dipasang |
| **Kabel Koaksial** | Hingga $750 - 1000\text{ MHz}$ | Beberapa kilometer | Rendah (pelindung rapat) | Bandwidth lebar, TV kabel HFC |
| **Serat Optik MMF** | Ratusan $\text{MHz}\cdot\text{km}$ | $\le 2\text{ km}$ | **Kebal Total EMI** (dispersi modal) | Inti besar ($50\text{--}62.5\ \mu\text{m}$), LED murah |
| **Serat Optik SMF** | Multi-Terabit (DWDM) | Puluhan s.d. ribuan km | **Kebal Total EMI** ($0.2\text{ dB/km}$) | Inti kecil ($8\text{--}10\ \mu\text{m}$), tanpa dispersi modal |
| **Satelit GEO** | $12 - 30\text{ GHz}$ (Ku/Ka) | **$35{,}786\text{ km}$** | Tinggi (*rain fade*, RTT $\approx 500\text{ ms}$)| Cakupan global, siaran luas |

---

## 📚 Pertemuan 5: Sistem Transmisi, Multiplexing, Telepon, Seluler
*Kembali ke modul lengkap: [[P5_Transmisi_Multiplexing_Telepon_Seluler]]*

### Formulasi Kunci P5
1. **Lebar Pita FDM dengan Guard Bands:**
   $$B_{\text{link}} = N \times B_{\text{channel}} + (N - 1) \times B_{\text{guard}}$$
   - Sebanyak $N$ kanal membutuhkan tepat **$N - 1$ pita pengaman**.
2. **Hierarki FDM Telco:**
   - Voice Channel: $4\text{ kHz}$
   - Group: $12\text{ kanal} = 48\text{ kHz}$ ($60 - 108\text{ kHz}$)
   - Supergroup: $5\text{ grup} = 60\text{ kanal} = 240\text{ kHz}$ ($312 - 552\text{ kHz}$)
   - Mastergroup: $10\text{ supergrup} = 600\text{ kanal} \approx 2.52\text{ MHz}$ ($564 - 3084\text{ kHz}$)
3. **Parameter Sistem Transmisi T-1 / DS-1:**
   $$\text{Ukuran Frame T-1} = 1\text{ framing bit} + (24\text{ kanal} \times 8\text{ bit}) = \mathbf{193\text{ bit/frame}}$$
   $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/s} = \mathbf{1.544\text{ Mbps}}$$
   - Durasi Frame: $T_{\text{frame}} = \frac{1}{8000} = 125\ \mu\text{s}$. Durasi Bit: $T_{\text{bit}} \approx 0.647\ \mu\text{s}$.
4. **Standar E-1 Carrier (Eropa & Indonesia):**
   $$R_{\text{E-1}} = 32\text{ slot} \times 8\text{ bit} \times 8000\text{ frame/s} = 256\text{ bit} \times 8000 = \mathbf{2.048\text{ Mbps}}$$
   - 30 kanal suara pengguna + 1 slot sinkronisasi (slot 0) + 1 slot pensinyalan (slot 16).
5. **Kebutuhan Crosspoint Sakelar Crossbar:**
   $$\text{Total Crosspoints} = N^2$$
6. **Teorema Sakelar Clos Strictly Non-Blocking:**
   $$k \ge 2n - 1$$
   - $n$: Jumlah input per modul tahap pertama, $k$: Jumlah modul tahap tengah.

### Tabel Perbandingan P5
#### Tabel 5.1: Komparasi Skema Multiplexing Utama
| Parameter | FDM | WDM / DWDM | Synchronous TDM | Statistical TDM |
| :--- | :--- | :--- | :--- | :--- |
| **Domain Pembagian**| Spektrum Frekuensi Radio | Panjang Gelombang Optik | Slot Waktu Statis | Slot Waktu Dinamis |
| **Tipe Sinyal Alami**| Analog / Passband | Optik Inframerah | Digital / Baseband | Digital / Baseband |
| **Efisiensi Saluran** | Sedang (rugi guard band) | Sangat Tinggi (Multi-Tbps) | Rendah pada bursty data | **Sangat Tinggi (Nol slot kosong)**|
| **Kebutuhan Overhead**| Pita Pengaman (*Guard Bands*)| Spasi Kisi Optik ITU | Bit Sinkronisasi (*Framing*) | **Header Alamat Pengirim** |
| **Aplikasi Standar** | TV kabel, Radio FM | Tulang Punggung Serat Optik| T-1, E-1 Telco, SONET | Multiplexer Asinkron, LAN |

#### Tabel 5.2: Komparasi Evolusi Generasi Seluler (1G hingga 5G)
| Generasi | Teknologi Akses Jamak | Laju Data Tipikal | Layanan Utama | Arsitektur Inti (*Core Network*) |
| :--- | :--- | :--- | :--- | :--- |
| **1G** | FDMA Analog (FM) | $\approx 2.4\text{ kbps}$ | Suara Analog Murni | Sirkuit Analog Terpusat |
| **2G (GSM)** | TDMA / CDMA Digital | $9.6 - 64\text{ kbps}$ | Suara Digital, SMS | Circuit-Switched MSC + GPRS Core |
| **3G (UMTS)**| WCDMA / HSPA | $384\text{ kbps} - 21\text{ Mbps}$ | Video Call Dasar, Web Seluler | **Domain CS (MSC) + Domain PS (SGSN/GGSN)**|
| **4G (LTE)** | OFDMA / SC-FDMA | $100\text{ Mbps} - 1\text{ Gbps}$ | Full HD Stream, Game Online | **All-IP Network (EPC: eNodeB, MME, SGW, PGW, HSS)**|
| **5G (NR)** | OFDMA + Beamforming | $1 - 20\text{ Gbps}$ (Latensi $< 1\text{ ms}$)| eMBB, URLLC, mMTC | **Service-Based Architecture (SBA All-IP)**|

---

## 📚 Pertemuan 6: Protokol Peer-to-Peer, ARQ, dan Layanan TCP
*Kembali ke modul lengkap: [[P6_Protokol_P2P_ARQ_TCP]]*

### Formulasi Kunci P6
1. **Hubungan SDU dan PDU:**
   $$\text{Panjang PDU}_n = \text{Panjang SDU}_{n+1} + \text{Panjang Header}_n + \text{Panjang Trailer}_n$$
2. **Waktu Siklus Stop-and-Wait Transmisi ($t_0$):**
   $$t_0 = 2 t_{\text{prop}} + 2 t_{\text{proc}} + \frac{n_f}{R} + \frac{n_a}{R}$$
3. **Efisiensi Kanal Bergalat Stop-and-Wait ($\eta_{SW}$):**
   $$\eta_{SW} = \eta_0 (1 - P_f) \approx \frac{1 - P_f}{1 + L} \quad \left(\text{di mana } L = \frac{2 t_{\text{prop}} R}{n_f} = W_s - 1\right)$$
4. **Batas Jendela Go-Back-N (GBN):**
   $$W_s \le 2^m - 1, \quad W_r = 1$$
5. **Efisiensi Go-Back-N pada Kanal Bergalat ($\eta_{GBN}$):**
   $$\eta_{GBN} = \frac{1 - \frac{n_o}{n_f}}{1 + (W_s - 1)P_f} (1 - P_f) \approx \frac{1 - P_f}{1 + L \cdot P_f}$$
6. **Batas Jendela Selective Repeat (SR):**
   $$W_s + W_r \le 2^m \implies W_s = W_r \le 2^{m-1} = \frac{2^m}{2} \quad (\text{Simetris})$$
7. **Efisiensi Selective Repeat pada Kanal Bergalat ($\eta_{SR}$):**
   $$\eta_{SR} = \left(1 - \frac{n_o}{n_f}\right) (1 - P_f) \approx \mathbf{1 - P_f} \quad (\text{Bebas penalti delay } L!)$$
8. **Ambang Batas Pengendalian Aliran X-OFF:**
   $$\text{Sisa Kapasitas Ruang Buffer Minimal} \ge 2 \cdot T_{\text{prop}} \cdot R \quad [\text{bit}]$$
9. **Jendela Teriklankan TCP (*Advertised Window* - $W_A$):**
   $$W_A = W_R - (R_{\text{new}} - R_{\text{last}}), \quad \text{Syarat: } (S_{\text{recent}} - S_{\text{last}}) \le W_A$$
10. **Batas Waktu Retransmisi Adaptif Jacobson (RTO / $t_{\text{out}}$):**
    $$t_{\text{RTT}}(new) = \frac{7}{8} t_{\text{RTT}}(old) + \frac{1}{8} \tau_n, \quad d_{\text{RTT}}(new) = \frac{3}{4} d_{\text{RTT}}(old) + \frac{1}{4} |\tau_n - t_{\text{RTT}}|$$
    $$t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$$

### Tabel Perbandingan P6
#### Tabel 6.1: Komparasi Menyeluruh Protokol ARQ
| Parameter Evaluasi | Stop-and-Wait (SW) | Go-Back-N (GBN) | Selective Repeat (SR) |
| :--- | :--- | :--- | :--- |
| **Jendela Pengirim ($W_s$)** | $1$ | $\le \mathbf{2^m - 1}$ | $\le \mathbf{2^{m-1}}$ |
| **Jendela Penerima ($W_r$)** | $1$ | $1$ | $W_r = W_s \le \mathbf{2^{m-1}}$ |
| **Penyangga Out-of-Order** | Tidak ada | Tidak ada (dibuang langsung) | **Wajib Ada** (disimpan di buffer penerima) |
| **Tipe Balasan ACK** | ACK 1-bit individual | ACK kumulatif & Piggybacking | ACK individual/kumulatif & NAK |
| **Retransmisi saat Galat**| 1 frame pasca timeout | **Mundur $W_s$ frame** | **Hanya 1 frame yang rusak** |
| **Efisiensi Kanal Ideal** | $\frac{1}{1 + L}$ (sangat rendah) | $\approx 1$ (jika $W_s > L$) | $\approx 1$ (jika $W_s > L$) |
| **Efisiensi Kanal Bergalat** | $\frac{1 - P_f}{1 + L}$ | $\frac{1 - P_f}{1 + L \cdot P_f}$ | $\mathbf{1 - P_f}$ |
| **Sensitivitas Nilai $P_f$** | Rendah (selalu lambat) | **Sangat Tinggi (anjlok saat $P_f$ naik)**| Rendah (tahan derau tinggi) |

---

## 📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link
*Kembali ke modul lengkap: [[P7_Data_Link_Control_Link_Sharing]]*

### Formulasi Kunci P7
1. **Dekomposisi Penundaan Total Multiplexer:**
   $$T = W + X = W + \frac{L}{R} \quad [\text{detik}]$$
   - $W$: Waktu tunggu antrean, $X$: Waktu layanan transmisi ($L/R$).
2. **Parameter Beban Saluran Antrean ($\rho$):**
   $$\rho = \frac{\lambda}{\mu} = \lambda \cdot E[X] \quad (\text{Syarat stabil: } \rho < 1)$$
   - $\lambda$: Laju kedatangan Poisson (pkt/s), $\mu$: Laju layanan eksponensial ($\mu = R/E[L]$ pkt/s).
3. **Probabilitas Luapan Antrean Kapasitas Terbatas $M/M/1/K$:**
   $$P_{\text{loss}} = P_K = \frac{(1 - \rho)\rho^K}{1 - \rho^{K+1}}$$
   - Titik tekuk kritis: Jaga beban operasi router selalu $\rho \le 0.70$ ($70\%$).
4. **Rata-rata Waktu Tunda Antrean Buffer Tak Terbatas $M/M/1$:**
   $$E[T_M] = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu} \left[\frac{\rho}{1 - \rho} + 1\right], \quad E[W_M] = \frac{\rho}{\mu(1 - \rho)}$$
5. **Teorema Pemotongan Delay $50\%$ Antrean Deterministik $M/D/1$:**
   $$E[W_D] = \mathbf{\frac{1}{2} E[W_M]} = \frac{\rho}{2\mu(1 - \rho)}, \quad E[T_D] = \frac{1}{\mu} \left[\frac{\rho}{2(1 - \rho)} + 1\right]$$
6. **Batas Goodput Maksimum Efektif Akibat Overhead Header:**
   $$\text{Goodput Maksimum} = \left(1 - \frac{\text{Panjang Header}}{L}\right) \times R = \left(1 - \frac{40}{L}\right) \times R \quad [\text{bps}]$$
7. **Formula Binomial Kehilangan Suara DSI (*Digital Speech Interpolation*):**
   $$\text{Fractional Speech Loss} = \frac{\sum_{k=m+1}^n (k - m) \binom{n}{k} p^k (1 - p)^{n-k}}{n \cdot p} \le \mathbf{0.01\ (1\%)}$$
   - $n$: Sambungan pengguna, $m$: Saluran trunk fisik ($m < n$), $p$: Probabilitas bicara ($p \approx 0.40$). $\text{Multiplexing Gain} = n/m \approx 2\times$.

### Tabel Perbandingan P7
#### Tabel 7.1: Komparasi Teknik Pembingkaian Frame (Framing)
| Parameter | Character-Oriented (ASCII) | Bit-Oriented (HDLC) | Byte-Oriented (PPP) | Generic Framing (GFP) |
| :--- | :--- | :--- | :--- | :--- |
| **Penanda Batas** | `DLE STX` & `DLE ETX` | Flag `01111110` (`0x7E`) | Flag `0x7E` | Penunjuk Panjang PLI (2 B) |
| **Metode Pelolosan** | DLE stuffing (`DLE DLE`) | Bit stuffing (sisip `0` pasca lima `1`)| Byte stuffing (`0x7D` + XOR `0x20`)| **Bebas stuffing (pencacahan bita)**|
| **Proteksi Header** | Paritas karakter | CRC-16 / CRC-32 | CRC-16 / CRC-32 | cHEC (CRC-16 koreksi 1-bit) |
| **Efek Ukuran Frame** | Menggelembung | Menggelembung | Menggelembung | **Deterministik tetap** |
| **Lingkungan Aplikasi** | Terminal asinkron lama | Jalur leased-line sinkron | Dial-up modem, DSL PPPoE | Jaringan optik SONET/SDH |

#### Tabel 7.2: Tiga Kategori Frame Protokol HDLC
| Kategori Frame | Bit Pengenal | Medan Kontrol | Fungsi Utama | Perintah Kunci |
| :--- | :---: | :--- | :--- | :--- |
| **Information (I)**| `0` | `0 \| N(S) \| P/F \| N(R)` | Transfer data pengguna + piggybacked ACK | Data pengguna berurutan |
| **Supervisory (S)** | `10` | `10 \| SS \| P/F \| N(R)` | Kendali aliran dan ARQ tanpa muatan data | **RR** ($SS=00$, siap), **REJ** ($SS=01$, NAK GBN), **RNR** ($SS=10$, stop), **SREJ** ($SS=11$, NAK SR) |
| **Unnumbered (U)** | `11` | `11 \| M \| P/F \| M` | Manajemen sesi koneksi & pemulihan status | **SABM** (buka ABM), **UA** (konfirmasi), **DISC** (tutup sesi), **FRMR** (tolak frame rusak) |
