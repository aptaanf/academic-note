---
title: "Pertemuan 4: Line Coding, Modulasi, Media Transmisi, dan Deteksi Kesalahan"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5]
---

# 📚 Pertemuan 4: Line Coding, Modulasi, Media Transmisi, dan Deteksi Kesalahan

> [!info] Peta Kilat Pertemuan 4 · ⏱ Estimasi Baca: ±22 menit
> Pertemuan ini adalah jembatan rekayasa fisik: bagaimana aliran bit diubah menjadi sinyal fisik yang tahan derau dan dipulihkan tanpa galat.
> 1. **Line Coding (Subbab 1):** Sinyal *baseband* dibentuk agar bebas DC (*Zero DC*) dan membawa detak jam (*self-clocking*).
> 2. **Modulasi Digital (Subbab 2):** Bit ditumpangkan ke gelombang sinusoidal pembawa (*passband*) via ASK, FSK, PSK, hingga QAM untuk melipatgandakan laju data.
> 3. **Media Transmisi (Subbab 3):** Karakteristik kabel tembaga (UTP/Koaksial), serat optik (TIR, SMF/MMF, jendela atenuasi, DWDM), nirkabel ISM, dan satelit GEO.
> 4. **Deteksi & Koreksi Error (Subbab 4):** Dari paritas sederhana dan Internet Checksum, hingga aljabar modulo-2 CRC dan koreksi mandiri Kode Hamming SEC.
> 5. **Antarmuka Serial & Sinkronisasi (Subbab 5):** Standar RS-232, penanganan *clock drift* via asinkron UART (start/stop bit) vs transmisi sinkron berbasis PLL.

> [!important] 10 Hal Wajib Hafal Pertemuan 4
> 1. **Manchester vs AMI:** Manchester punya transisi di tengah setiap bit (pasti *self-clocking*, bebas DC), tapi makan lebar pita $2\times$ Nyquist ($100\%$ overhead). AMI bebas DC dan hemat pita, tapi butuh substitusi bit nol (B8ZS/HDB3) agar detak jam tidak hilang.
> 2. **Baud Rate vs Bit Rate:** Laju bit $R = S \times \log_2(M) = S \times k$. Laju baud $S$ adalah simbol/detik; bit rate $R$ adalah bit/detik.
> 3. **QAM:** Menggabungkan 2 pembawa ortogonal ($I$ in-phase dan $Q$ kuadratur: $\cos$ dan $\sin$). Tiap simbol 16-QAM membawa 4 bit; 64-QAM membawa 6 bit; 256-QAM membawa 8 bit.
> 4. **Hukum Refleksi Internal Total (TIR):** Terjadi jika $n_1 > n_2$ dan sudut datang $\theta_1 > \theta_c$, dengan $\sin(\theta_c) = \frac{n_2}{n_1}$.
> 5. **SMF vs MMF:** MMF berinti besar ($50\text{--}62.5\ \mu\text{m}$), didera *modal dispersion*, jangkauan pendek ($\le 2\text{ km}$). SMF berinti sangat kecil ($8\text{--}10\ \mu\text{m}$), bebas *modal dispersion*, memakai laser pada jendela redaman minimum $1550\text{ nm}$ ($0.2\text{ dB/km}$).
> 6. **Batas Deteksi & Koreksi Hamming:** Untuk mendeteksi $s$ galat bit: $d_{\min} \ge s + 1$. Untuk mengoreksi $t$ galat bit: $d_{\min} \ge 2t + 1$.
> 7. **Kode Hamming (7, 4):** Memiliki $d_{\min} = 3 \implies$ mampu deteksi 2 galat ($s=2$) dan koreksi tunggal 1 galat ($t=1$). Bit paritas ditaruh di indeks $2^i$ ($1, 2, 4$). Sindrom $\mathbf{s} = H \mathbf{r}^T$ menyatakan desimal letak bit yang rusak!
> 8. **CRC Modulo-2:** Data digeser $r$ bit ($D \cdot 2^r$), lalu dibagi generator $G$ berderajat $r$ via operasi XOR biner (tanpa *borrow*). Sisa pembagian $R$ ($r$ bit) ditempelkan sebagai FCS.
> 9. **RS-232 Logika Terbalik:** Biner '0' (*Space*) $= +3\text{ V}$ hingga $+15\text{ V}$; Biner '1' (*Mark*) $= -3\text{ V}$ hingga $-15\text{ V}$. Jarak tegangan $-3\text{ V}$ s.d. $+3\text{ V}$ adalah *dead zone*.
> 10. **Asinkron UART:** Setiap karakter 8-bit dibungkus 1 Start Bit (0) dan 1 Stop Bit (1), menghasilkan *overhead* $\frac{2}{10} = 20\%$ (efisiensi $80\%$). Resinkronisasi terjadi di awal tiap karakter.

---

## 🔴 1.1 Kriteria Perancangan Line Coding  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> *Line coding* mengubah bit biner menjadi level tegangan pulsa listrik/cahaya *baseband*. Desain yang baik wajib memenuhi: ketiadaan komponen DC, kemampuan pemulihan detak jam (*timing recovery*), efisiensi spektral bandwidth, dan deteksi galat fisik.

- **Ketiadaan Komponen DC (*Zero DC Component*):** Trafo kopling dan kapasitor isolasi saluran transmisi memblokir arus searah ($0\text{ Hz}$). Sinyal dengan DC tinggi memicu *baseline wander* (ambang putus detektor bergeser).
- **Kemampuan Pemulihan Jam (*Self-Clocking / Timing Recovery*):** Penerima butuh transisi level tegangan ($0 \to 1$ atau $1 \to 0$) untuk mengunci fase osilator pencuplik data. Deretan bit 0 atau 1 panjang tidak boleh membuat sinyal datar!
- **Efisiensi Spektral Lebar Pita:** Bandwidth sinyal harus sekecil mungkin agar tidak terpotong oleh tapis lolos rendah (*low-pass*) kanal kabel.

> [!warning] Jebakan & Sering Tertukar
> - *Baseline wander* bukan karena derau luar, melainkan karena komponen DC sinyal diblokir oleh transformator/kapasitor kopling saluran, menyebabkan tegangan referensi nol melayang (*drift*).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa keberadaan komponen DC pada sinyal digital merugikan pada saluran transmisi bertransformator kopling?
> > [!success]- Jawaban
> > Transformator dan kapasitor bersifat memblokir sinyal DC ($0\text{ Hz}$). Komponen DC sinyal akan tertahan, mengakibatkan tegangan referensi nol bergeser secara dinamis (*baseline wander*), yang menyebabkan penerima salah memutuskan nilai bit (bit error rate naik).
> 2. Sebuah skema pengkodean menghasilkan level konstan tinggi selama 500 bit berturut-turut. Apa akibat fatalnya pada penerima?
> > [!success]- Jawaban
> > Akibat fatalnya adalah kegagalan pemulihan jam (*timing recovery failure*). Tanpa adanya transisi tegangan, osilator penerima mengalami *clock drift* dan kehilangan sinkronisasi batas bit, sehingga pencuplikan bit berikutnya meleset.

Detail lengkap: [[KDJK#1.1 Definisi, Tujuan, dan Kriteria Perancangan Line Coding|baca versi asli]]

---

## 🔴 1.2 Skema Line Coding Tradisional (NRZ, NRZI, AMI)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Membandingkan skema dasar: Unipolar/Polar NRZ (sederhana tapi buruk jam & DC), NRZI (transisi tiap '1', kebal balik polaritas kabel), dan Bipolar AMI (3 level, nol mutlak DC, tapi deretan '0' butuh substitusi B8ZS/HDB3).

- **Unipolar NRZ:** Bit 1 $= +V$, Bit 0 $= 0\text{ V}$. Spektrum DC tinggi ($V^2/2$). Buruk pada deretan 0/1 panjang.
- **Polar NRZ:** Bit 1 $= +V$, Bit 0 $= -V$. Bebas DC hanya jika probabilitas 0 dan 1 simetris. Masih rentan hilang detak jam pada rentetan bit sama.
- **NRZ-Inverted (NRZI):**
  - Bit 1 $=$ **Ada transisi** di awal bit.
  - Bit 0 $=$ **Tidak ada transisi**.
  - Sifat: Kebal terhadap kabel terbalik polaritas (*polarity inversion immune*). Bagus pada rentetan '1', rentan hilang jam pada rentetan '0'.
- **Bipolar AMI (*Alternate Mark Inversion*):**
  - Bit 0 $= 0\text{ V}$.
  - Bit 1 $=$ Bergantian antara $+V$ dan $-V$.
  - Sifat: **Tepat Nol DC** secara matematis! Kebutuhan bandwidth sangat hemat/rapat.
  - Masalah: Deretan '0' panjang membuat sinyal $0\text{ V}$ terus-menerus (kehilangan *clock*).
  - Solusi Substitusi Telco: **B8ZS** (Amerika Utara, ganti 8 nol dengan pola polaritas terlanggar / *bipolar violation*) dan **HDB3** (Eropa, maksimal 3 nol berturut-turut).

> [!important] Aturan Pengkodean
> - **AMI:** $0 \to 0\text{ V}$, $1 \to \text{inversi polaritas } (\dots, +V, -V, +V, -V)$. Pelanggaran aturan inversi (*bipolar violation*) langsung menandakan adanya bit galat!

> [!warning] Jebakan & Sering Tertukar
> - Di NRZI, bit **1** yang menghasilkan transisi, sedangkan bit **0** mempertahankan level sebelumnya. Jangan terbalik!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Aliran data biner `0 1 1 0 1 0` dikodekan dengan Bipolar AMI. Jika bit 1 pertama berkutub $+V$, sebutkan level tegangan untuk seluruh bit tersebut!
> > [!success]- Jawaban
> > Urutan level: `0` $\to 0\text{ V}$, `1` $\to +V$, `1` $\to -V$, `0` $\to 0\text{ V}$, `1` $\to +V$, `0` $\to 0\text{ V}$.
> 2. Mengapa skema NRZI digunakan pada media fisik seperti USB dan FDDI dibandingkan Polar NRZ standar?
> > [!success]- Jawaban
> > Karena NRZI berbasis keberadaan transisi (diferensial), skema ini kebal terhadap pembalikan polaritas kabel fisik (jika kabel kawat positif dan negatif tertukar, data tetap dapat didekodekan secara benar).

Detail lengkap: [[KDJK#1.2 Taksonomi dan Karakteristik Gelombang Skema Line Coding|baca versi asli]]

---

## 🔴 1.3 Skema Manchester dan Differential Manchester  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Skema dengan transisi wajib tepat di tengah setiap interval bit. Menjamin pemulihan jam $100\%$ dan bebas DC, tetapi membayar harga mahal: lebar pita berlipat dua ($2 \times$ Nyquist / $100\%$ *overhead*). Dipakai pada Ethernet klasik 10Base-T.

- **Manchester (Standar IEEE 802.3 Ethernet):**
  - Bit **0** $=$ Transisi dari **Rendah ke Tinggi** (*Low-to-High* / $\uparrow$).
  - Bit **1** $=$ Transisi dari **Tinggi ke Rendah** (*High-to-Low* / $\downarrow$).
  - Transisi tengah bit berfungsi ganda: merepresentasikan data DAN membawa detak jam (*clock*).
- **Differential Manchester (IEEE 802.5 Token Ring):**
  - Transisi di **tengah bit** SELALU ada (hanya sebagai detak jam).
  - Bit **0** $=$ **Ada transisi** di awal interval bit.
  - Bit **1** $=$ **Tidak ada transisi** di awal interval bit.
  - Sifat: Kebal pembalikan polaritas kabel.

> [!important] Karakteristik Spektral Manchester
> - Karena setiap bit memiliki setidaknya satu transisi (bahkan dua saat bit sama berulang), frekuensi baud sinyal $= 2 \times$ laju bit:
>   $$B_{\text{req}} = 2 \times B_{\text{NRZ}} = R\text{ Hz}$$
> - Overhead lebar pita $= 100\%$. Tidak cocok untuk jaringan modern di atas 10 Mbps.

> [!tip] Jembatan Keledai (Bantuan Mengingat)
> **0 = O**rang naik (**Low $\to$ High**), **1 = T**urun (**High $\to$ Low**). (Aturan IEEE 802.3).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Berapakah lebar pita transmisi minimum yang dibutuhkan untuk mengirimkan data 10 Mbps menggunakan pengkodean Manchester dibandingkan Polar NRZ?
> > [!success]- Jawaban
> > Polar NRZ membutuhkan bandwidth Nyquist minimum $B = R/2 = 5\text{ MHz}$. Manchester membutuhkan $B = R = 10\text{ MHz}$ (dua kali lipat lebar pita Polar NRZ).
> 2. Apa fungsi transisi di tengah interval bit pada Differential Manchester?
> > [!success]- Jawaban
> > Fungsinya murni untuk penyelarasan detak jam (*clock synchronization*), bukan untuk menentukan bit data (data ditentukan oleh ada atau tidaknya transisi di *awal* interval bit).

Detail lengkap: [[KDJK#1.3 Analisis Kerapatan Spektral Daya (Power Spectral Density - PSD)|baca versi asli]]

---

## 🔴 1.4 Pengkodean Blok mBnB (4B5B, 8B10B, 64B66B)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Solusi kompromi cerdas: memetakan $m$ bit data menjadi $n$ bit kode ($n > m$). Membatasi rentetan bit nol/satu tanpa melipatgandakan lebar pita seperti Manchester. 4B5B hanya menambah *overhead* $25\%$.

- **Prinsip Kerja:** Dari $2^n$ kemungkinan kode, dipilih $2^m$ kode yang memiliki banyak transisi dan disparitas DC seimbang. Sisa kode digunakan untuk kontrol khusus (*delimiter, error*).
- **4B5B (Fast Ethernet 100Base-FX):**
  - 4 bit data ($16$ kombinasi) dipetakan ke 5 bit kode ($32$ kombinasi).
  - Menjamin tidak ada lebih dari 3 bit nol berturut-turut.
  - Dipasangkan dengan **NRZI**: karena 0 dibatasi, NRZI tidak akan pernah kehilangan transisi bit 1!
  - Overhead spektral: $\frac{5-4}{4} = 25\%$ (jauh lebih hemat dari Manchester $100\%$).
- **8B10B (Gigabit Ethernet, PCIe, SATA):**
  - 8 bit data dipetakan ke 10 bit kode. Menggunakan konsep *Running Disparity* (RD+ / RD-) untuk menjamin ketiadaan arus searah (Zero DC). Overhead $= 25\%$.
- **64B66B (10 Gigabit Ethernet):**
  - Overhead dipangkas habis menjadi hanya $\frac{2}{64} \approx 3.125\%$.

> [!important] Rumus Efisiensi Overhead
> $$\text{Overhead} = \frac{n - m}{m} \times 100\%$$
> - Laju sinyal pada kabel Fast Ethernet 100 Mbps dengan 4B5B $= 100 \times \frac{5}{4} = 125\text{ MBaud}$.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika Fast Ethernet mentransmisikan data payload sebesar 100 Mbps menggunakan kode blok 4B5B, berapakah laju bit (baud line rate) aktual di media transmisi?
> > [!success]- Jawaban
> > Laju aktual $= 100\text{ Mbps} \times \frac{5}{4} = 125\text{ Mbps}$ (atau 125 MBaud saat dipetakan ke NRZI).
> 2. Mengapa skema 4B5B dipasangkan dengan NRZI pada Fast Ethernet 100Base-FX, dan bukan dibiarkan menggunakan NRZ murni?
> > [!success]- Jawaban
> > 4B5B menjamin deretan bit 0 maksimal 3 buah. Ketika disalurkan ke NRZI (di mana bit 1 memicu transisi), keberadaan bit 1 yang melimpah menjamin tersedianya transisi tegangan konstan untuk *timing recovery*, sekaligus menghemat bandwidth kabel optik.

Detail lengkap: [[KDJK#1.4 Kode Blok $m\text{B}n\text{B}$ (Block Codes: 4B5B, 8B10B, dan 64B66B)|baca versi asli]]

---

## 🟡 2.1 Kebutuhan Modulasi dan Model Sinyal Pembawa  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Saluran transmisi nirkabel/kabel tertentu tidak melewatkan sinyal DC (*baseband*). Modulasi menumpangkan bit ke gelombang sinusoidal berfrekuensi tinggi (*passband*) $s(t) = A(t)\cos(2\pi f_c t + \theta(t))$.

- Tiga parameter gelombang pembawa yang dapat dimanipulasi:
  1. **Amplitudo ($A$):** Menghasilkan Amplitude Shift Keying (ASK).
  2. **Frekuensi ($f$):** Menghasilkan Frequency Shift Keying (FSK).
  3. **Fase ($\theta$):** Menghasilkan Phase Shift Keying (PSK).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa transmisi data nirkabel melalui antena membutuhkan modulasi ke frekuensi tinggi (*carrier*) alih-alih memancarkan sinyal baseband secara langsung?
> > [!success]- Jawaban
> > Ukuran fisik antena berbanding lurus dengan panjang gelombang ($\lambda = c/f$, ukuran antena tipikal $\lambda/4$ atau $\lambda/2$). Sinyal baseband berfrekuensi rendah membutuhkan antena berukuran kilometer, sedangkan frekuensi tinggi (GHz) hanya membutuhkan antena berukuran beberapa sentimeter.

Detail lengkap: [[KDJK#2.1 Urgensi Modulasi Passband dan Model Matematis Gelombang Pembawa|baca versi asli]]

---

## 🔴 2.2 Modulasi Biner Dasar (ASK, FSK, BPSK)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Membandingkan tiga modulasi biner dasar (1 bit/simbol): ASK/OOK (mudah tapi rentan derau amplitudo), FSK (kebal fluktuasi amplitudo tapi boros pita), dan BPSK (kebal derau optimal, membalik fase $180^\circ$).

- **ASK (*Amplitude Shift Keying*) / OOK (*On-Off Keying*):**
  - Bit 1 $= A\cos(2\pi f_c t)$, Bit 0 $= 0\text{ V}$.
  - Sifat: Rangkaian sederhana, namun **sangat rentan terhadap redaman dan derau saluran**.
  - Aplikasi: Transmisi serat optik intensitas modulasi (IM/DD) dan remote kendali nirkabel murah.
- **FSK (*Frequency Shift Keying*):**
  - Bit 1 $= A\cos(2\pi f_1 t)$, Bit 0 $= A\cos(2\pi f_2 t)$.
  - Sifat: Amplitudo konstan membuatnya tahan terhadap derau amplitudo saluran, namun memakan lebar pita lebih besar (butuh 2 frekuensi terpisah).
  - Aplikasi: Modem Bell 103 lawas (300 bps), radio pager.
- **BPSK (*Binary Phase Shift Keying*):**
  - Bit 1 $= A\cos(2\pi f_c t)$ (fase $0^\circ$).
  - Bit 0 $= -A\cos(2\pi f_c t) = A\cos(2\pi f_c t + \pi)$ (fase $180^\circ$).
  - Sifat: **Ketahanan derau terbaik di antara seluruh modulasi biner** (jarak antar simbol maksimal pada daya yang sama). Membutuhkan demodulasi koheren di penerima.
  - Aplikasi: Deep-space communication, link satelit militer.

> [!warning] Jebakan & Sering Tertukar
> - FSK memiliki bandwidth lebih lebar dari ASK dan BPSK karena melibatkan pergeseran frekuensi ($\Delta f$), bukan hanya modulasi satu frekuensi pembawa.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Dari ketiga modulasi biner (ASK, FSK, BPSK), manakah yang paling tahan terhadap gangguan derau interferensi amplitudo pada daya pancar yang sama? Jelaskan alasannya!
> > [!success]- Jawaban
> > BPSK. Karena informasi disimpan dalam pergeseran fase $180^\circ$ dengan amplitudo konstan, jarak Euclidean antar-simbol di ruang sinyal bernilai maksimal ($2A$), sehingga memerlukan lonjakan derau paling besar untuk memicu salah deteksi.
> 2. Apa nama varian khusus dari ASK di mana bit 0 direpresentasikan dengan ketiadaan gelombang pembawa ($A=0$)?
> > [!success]- Jawaban
> > OOK (*On-Off Keying*).

Detail lengkap: [[KDJK#2.2 Modulasi Biner Dasar: ASK, FSK, dan PSK|baca versi asli]]

---

## 🔴 2.3 Modulasi Tingkat Tinggi (QPSK, M-ary PSK, QAM)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Mengelompokkan $k$ bit ke dalam 1 simbol ($M = 2^k$) untuk melipatgandakan laju data pada lebar pita terbatas. QAM menggabungkan dua pembawa kuadratur ortogonal ($I$ dan $Q$) untuk mencapai kepadatan spektral hingga $\ge 8\text{ bps/Hz}$.

- **Baud Rate ($S$) vs Bit Rate ($R$):**
  $$R = S \times \log_2(M) = S \times k \quad [\text{bps}]$$
- **QPSK (*Quadrature Phase Shift Keying* / 4-QAM):**
  - Membawa $k = 2\text{ bit/simbol}$ dengan 4 sudut fase: $45^\circ, 135^\circ, 225^\circ, 315^\circ$.
  - Bit rate $= 2 \times$ baud rate.
- **QAM (*Quadrature Amplitude Modulation*):**
  - Memadukan modulasi amplitudo dan fase menggunakan 2 sinyal pembawa sinusoidal yang saling ortogonal:
    $$s(t) = A_k \cos(2\pi f_c t) + B_k \sin(2\pi f_c t)$$
  - **16-QAM:** $M=16 \implies k=4\text{ bit/simbol}$. Efisiensi spektral $= 4\text{ bps/Hz}$.
  - **64-QAM:** $M=64 \implies k=6\text{ bit/simbol}$. Efisiensi spektral $= 6\text{ bps/Hz}$.
  - **256-QAM:** $M=256 \implies k=8\text{ bit/simbol}$. Efisiensi spektral $= 8\text{ bps/Hz}$ (dipakai di kabel TV DOCSIS 3.0 dan Wi-Fi).

> [!important] Hubungan Simbol, Bit, dan Kebutuhan SNR
> - Semakin tinggi $M$ (mis. 256-QAM vs 16-QAM), titik konstelasi semakin rapat berdekatan. Saluran membutuhkan **SNR yang jauh lebih tinggi** (saluran harus sangat bersih dari derau) agar titik tidak saling tertukar!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Saluran komunikasi beroperasi pada laju modulasi $2400\text{ Baud}$. Berapakah kapasitas bit rate data jika digunakan modulasi 16-QAM?
> > [!success]- Jawaban
> > Pada 16-QAM, $M=16 \implies k = \log_2(16) = 4\text{ bit/simbol}$.  
> > Maka laju bit $R = 2400 \times 4 = 9600\text{ bps}$.
> 2. Mengapa operator telekomunikasi tidak langsung menggunakan 1024-QAM pada seluruh sambungan nirkabel seluler?
> > [!success]- Jawaban
> > Karena titik-titik pada konstelasi 1024-QAM berjarak sangat rapat. Sedikit derau atau interferensi nirkabel akan menggeser simbol melewati batas keputusan deteksi. Modulasi setinggi ini membutuhkan nilai SNR saluran yang sangat tinggi, yang mustahil dicapai pada jarak jauh atau kondisi seluler berhalangan.

Detail lengkap: [[KDJK#2.3 Contoh Modulasi Baseband-ke-Passband dan Demodulasi Koheren|baca versi asli]]

---

## 🟡 2.4 Demodulasi Koheren dan Diagram Konstelasi  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Demodulasi koheren mengalikan sinyal yang diterima dengan sinyal pembawa lokal berfase identik, lalu menyaring frekuensi tinggi $2f_c$ dengan LPF. Diagram konstelasi adalah visualisasi 2D ruang sinyal ($I$ vs $Q$) untuk menganalisis margin derau.

- **Prinsip Demodulasi Koheren:**
  $$\cos(2\pi f_c t) \times \cos(2\pi f_c t) = \frac{1 + \cos(4\pi f_c t)}{2}$$
  - Suku $\cos(4\pi f_c t)$ dibuang oleh *Low-Pass Filter* (LPF), menyisakan suku $\frac{1}{2}$ (data *baseband* asli).
- **Diagram Konstelasi:**
  - Sumbu horizontal $= I$ (*In-phase* / $\cos$).
  - Sumbu vertikal $= Q$ (*Quadrature* / $\sin$).
  - Jarak Euclidean antar titik menentukan kekebalan terhadap galat.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Komponen apa yang dihasilkan setelah proses perkalian demodulasi koheren sebelum masuk ke Low-Pass Filter (LPF)?
> > [!success]- Jawaban
> > Dihasilkan komponen DC/baseband ($\frac{1}{2}$) dan komponen sinusoidal berfrekuensi ganda ($2f_c$). LPF bertugas menapis frekuensi ganda tersebut dan meloloskan sinyal baseband asli.

Detail lengkap: [[KDJK#2.4 Modulasi Amplitudo Kuadratur (QAM) dan Diagram Konstelasi Sinyal|baca versi asli]]

---

## 🟡 3.1 Media Terpandu Kabel (UTP, STP, Koaksial)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Kabel tembaga mentransmisikan arus listrik: UTP memanfaatkan pemilinan kawat untuk menolak derau medan elektromagnetik bersama (*common-mode rejection*), sedangkan Koaksial menggunakan pelindung jala logam silinder konsentris dengan lebar pita hingga 1 GHz.

- **UTP (*Unshielded Twisted Pair*):**
  - 8 kawat (4 pasang) dipilin dengan laju lilitan berbeda per pasangan untuk mencegah *crosstalk*.
  - Sinyal ditransmisikan secara diferensial: penerima hanya menghitung selisih $V_+ - V_-$, meniadakan derau bersama yang mengenai kedua kawat secara bersamaan.
  - Batas jarak standar LAN: **$100\text{ meter}$**.
- **Kabel Koaksial:**
  - Konduktor inti tembaga dikelilingi isolator dielektrik, anyaman pelindung logam luar, dan jaket plastik.
  - Karakteristik: Tahan interferensi elektromagnetik jauh lebih baik dibanding UTP. Dipakai pada jaringan TV kabel HFC (*Hybrid Fiber-Coaxial*) standar DOCSIS.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa pemilinan pasangan kawat pada kabel UTP mampu meredam derau elektromagnetik luar?
> > [!success]- Jawaban
> > Pemilinan kawat memastikan kedua kawat terpapar interferensi luar dengan intensitas dan fasa yang hampir sama. Ketika penerima melakukan penerimaan diferensial ($V_+ - V_-$), tegangan derau bersama tersebut saling meniadakan secara alami (*common-mode rejection*).

Detail lengkap: [[KDJK#3.1 Spektrum Elektromagnetik dan Hukum Rambat Gelombang|baca versi asli]]

---

## 🔴 3.2 Sistem Transmisi Serat Optik (TIR, MMF, SMF, DWDM)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Foton cahaya meluncur di dalam inti silika melalui Refleksi Internal Total (TIR). MMF dibatasi dispersi modal, sedangkan SMF berinti sangat kecil meniadakan dispersi modal dan beroperasi pada jendela atenuasi terendah $1550\text{ nm}$ ($0.2\text{ dB/km}$) dengan kapasitas multi-terabit via DWDM.

- **Hukum Refleksi Internal Total (*Total Internal Reflection* - TIR):**
  - Cahaya merambat dari medium lebih rapat ($n_1$) ke medium kurang rapat ($n_2$), di mana $n_{\text{core}} > n_{\text{cladding}}$.
  - Sudut kritis:
    $$\sin(\theta_c) = \frac{n_2}{n_1} \implies \theta_c = \sin^{-1}\left(\frac{n_2}{n_1}\right)$$
  - TIR terjadi hanya jika sudut datang $\theta_1 > \theta_c$.
- **Multimode Fiber (MMF) vs Singlemode Fiber (SMF):**
  - **MMF:** Diameter inti besar ($50\ \mu\text{m}$ atau $62.5\ \mu\text{m}$). Banyak berkas cahaya merambat dengan sudut berbeda $\implies$ mengalami **dispersi modal** (*modal dispersion*: pulsa melebar seiring jarak). Jarak maksimal $\le 2\text{ km}$, sumber cahaya LED murah.
  - **SMF:** Diameter inti sangat kecil ($8\text{--}10\ \mu\text{m}$), mendekati panjang gelombang cahaya. Hanya 1 moda berkas lurus yang merambat $\implies$ **Bebas dispersi modal**! Jarak tempuh puluhan hingga ribuan kilometer, sumber cahaya laser semikonduktor mahal.
- **Jendela Transmisi Serat Optik:**
  - $850\text{ nm}$ (Jendela 1, MMF, atenuasi tinggi $\sim 2\text{--}3\text{ dB/km}$).
  - $1310\text{ nm}$ (Jendela 2, SMF, dispersi kromatik mendekati nol, atenuasi $\sim 0.35\text{ dB/km}$).
  - **$1550\text{ nm}$** (Jendela 3, SMF, **atenuasi minimum absolut $\approx 0.2\text{ dB/km}$**).
- **DWDM (*Dense Wavelength Division Multiplexing*):**
  - Mentransmisikan puluhan hingga $\ge 80\text{--}160$ panjang gelombang cahaya independen pada satu utas serat optik fisik secara simultan. Grid ITU: jarak kanal $0.8\text{ nm}$ ($100\text{ GHz}$) atau $0.4\text{ nm}$ ($50\text{ GHz}$). Menghantarkan kapasitas total puluhan terabit per detik!

> [!important] Rumus Kapasitas Agregat DWDM
> $$\text{Kapasitas Agregat} = N_{\lambda} \times R_{\lambda}$$
> Contoh: 80 kanal dengan laju 100 Gbps per kanal $\implies$ total kapasitas $= 80 \times 100\text{ Gbps} = 8\text{ Tbps}$.

> [!warning] Jebakan & Sering Tertukar
> - SMF bukan berarti "tanpa dispersi sama sekali", melainkan bebas dari *dispersi modal*. SMF tetap mengalami *dispersi kromatik* (kecepatan warna berbeda).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Indeks bias inti serat optik $n_1 = 1.50$ dan cladding $n_2 = 1.45$. Berapakah sudut kritis $\theta_c$ agar terjadi pemantulan internal total?
> > [!success]- Jawaban
> > $\sin(\theta_c) = \frac{n_2}{n_1} = \frac{1.45}{1.50} \approx 0.9667 \implies \theta_c = \sin^{-1}(0.9667) \approx 75.16^\circ$. Sudut datang harus $> 75.16^\circ$.
> 2. Mengapa serat optik single-mode (SMF) mampu menjangkau jarak transmisi yang jauh lebih panjang dibanding multimode (MMF)?
> > [!success]- Jawaban
> > Karena diameter inti SMF sangat kecil ($8\text{--}10\ \mu\text{m}$) sehingga cahaya hanya merambat dalam satu lintasan (moda tunggal). Hal ini meniadakan dispersi modal (pelebaran pulsa akibat perbedaan panjang lintasan), memungkinkan pulsa tetap tajam melintasi jarak puluhan hingga ribuan kilometer.

Detail lengkap: [[KDJK#3.2 Kabel Pasangan Kawat Terpilin (Twisted Pair) dan Teknologi DSL|baca versi asli]]

---

## 🟡 3.3 Media Tak Terpandu Nirkabel dan Satelit  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Gelombang radio menyebar di udara bebas mengikuti hukum kuadrat terbalik ($P \propto 1/d^n$). Pita ISM ($2.4\text{ GHz}$ & $5\text{ GHz}$) bebas lisensi untuk Wi-Fi/Bluetooth. Satelit GEO mengorbit pada $35.786\text{ km}$ dengan latensi propagasi RTT $\approx 500\text{ ms}$.

- **Pita ISM (*Industrial, Scientific, and Medical*):**
  - $2.4\text{ GHz}$ (jangkauan lebih luas, rentan interferensi microwave/Bluetooth) vs $5\text{ GHz}$ (kanal lebih bersih dan lebar, jangkauan lebih pendek).
- **Satelit Geostasioner (GEO):**
  - Ketinggian orbit: **$35{,}786\text{ km}$** di atas khatulistiwa. Kecepatan orbit sama dengan rotasi bumi (tampak diam dari bumi).
  - Waktu tunda perambatan (*one-way propagation delay*):
    $$t_{\text{prop}} \approx \frac{35{,}786 \times 10^3\text{ m}}{3 \times 10^8\text{ m/s}} \approx 120\text{--}140\text{ ms} \implies \text{RTT} \ge 250\text{--}500\text{ ms}$$
  - Sifat: Cakupan luas (3 satelit melingkupi hampir seluruh bumi), tetapi latensi tinggi tidak ramah untuk aplikasi interaktif real-time.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa aplikasi voice calling dan game online real-time terasa tersendat jika melewati tautan satelit GEO?
> > [!success]- Jawaban
> > Karena jarak orbit GEO sangat tinggi ($35{,}786\text{ km}$), waktu tempuh bolak-balik (RTT) sinyal cahaya/radio mencapai $\approx 500\text{ ms}$. Latensi setengah detik ini melampaui batas toleransi interaksi manusia real-time ($< 150\text{ ms}$).

Detail lengkap: [[KDJK#3.3 Kabel Koaksial dan Jaringan HFC (Hybrid Fiber-Coax)|baca versi asli]]

---

## 🟡 4.1 Taksonomi Kontrol Kesalahan (ARQ vs FEC)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Menghadapi bit galat akibat derau: ARQ (*Automatic Retransmit reQuest*) mendeteksi galat lalu meminta kirim ulang (hemat bit redundansi, cocok untuk RTT rendah); FEC (*Forward Error Correction*) menyisipkan bit koreksi mandiri (overhead tinggi, wajib untuk latensi tinggi atau link siaran satu arah).

- **ARQ (*Detection + Retransmission*):**
  - Menggunakan bit paritas/CRC ringan untuk mendeteksi keberadaan galat.
  - Jika rusak, penerima mengirim NAK atau pemancar mengalami *timeout*.
  - Cocok: Saluran terestrial dua arah berlatensi rendah.
- **FEC (*Forward Error Correction*):**
  - Mengirimkan kode koreksi (seperti Hamming atau Reed-Solomon) yang memungkinkan penerima menemukan dan membalik bit yang rusak secara mandiri tanpa kirim ulang.
  - Cocok: Sambungan satu arah (*broadcast*), transmisi satelit / ruang angkasa dalam, atau tautan dengan latensi propagation ekstrem.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Pada wahana antariksa antarbintang yang menjelajah keluar tata surya, mengapa teknik FEC wajib digunakan dibandingkan ARQ?
> > [!success]- Jawaban
> > Karena waktu propagasi bolak-balik (RTT) komunikasi antariksa membutuhkan waktu berjam-jam atau berhari-hari. Jika menggunakan ARQ, proses menunggu kirim ulang akan mematikan throughput dan membahayakan transmisi data telemetri kritis.

Detail lengkap: [[KDJK#4.1 Model Sistem Pengendalian Kesalahan: ARQ vs FEC|baca versi asli]]

---

## 🔴 4.2 Deteksi Kesalahan Sederhana (Paritas 1D/2D, Internet Checksum)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Paritas 1D (1 bit) hanya mendeteksi galat berjumlah ganjil ($50\%$ blind spot). Paritas 2D menyusun data dalam matriks baris-kolom: mampu mendeteksi 1–3 galat dan mengoreksi 1 galat silang (titik buta: 4 galat persegi panjang). Internet Checksum 16-bit menjumlahkan kata komplemen satu dengan penambahan limpahan melingkar (*end-around carry*).

- **Paritas 1D (Ganjil / Genap):**
  - Menambah 1 bit agar total bit '1' selalu ganjil atau genap.
  - Titik buta: Tidak mampu mendeteksi jika terjadi **galat genap** ($2, 4, 6$ bit berbalik).
- **Paritas Dua Dimensi (2D Parity Check):**
  - Data disusun dalam matriks $m$ baris $\times k$ kolom. Tiap baris diberi bit paritas, dan di bawah dibuat 1 baris paritas kolom.
  - **Koreksi:** Jika tepat 1 bit rusak, persilangan baris dan kolom yang gagal paritas menunjuk tepat ke letak bit yang rusak!
  - Titik buta: 4 bit galat yang membentuk pola persegi panjang simetris tidak akan terdeteksi.
- **Internet Checksum (RFC 1071 - TCP/IP):**
  - Data dibagi menjadi deretan kata 16-bit.
  - Seluruh kata dijumlahkan menggunakan **aritmatika komplemen satu (*one's complement sum*)**.
  - Setiap bit limpahan (*carry-out*) dari bit ke-16 harus ditambahkan kembali ke bit paling belakang (*end-around carry*).
  - Nilai checksum adalah inversi (NOT bitwise) dari hasil penjumlahan akhir.
  - Pada penerima: Penjumlahan seluruh kata ditambah kata checksum harus menghasilkan `0xFFFF` (semua bit 1).

> [!warning] Jebakan & Sering Tertukar
> - Pada Internet Checksum, jangan lupa menambahkan *carry-out* kembali ke LSB (*end-around carry*) sebelum membalik seluruh bit menjadi checksum!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Diberikan data 2 blok 16-bit: `0x66A5` dan `0x8F0C`. Hitunglah nilai Internet Checksum 16-bit-nya!
> > [!success]- Jawaban
> > 1. Jumlahkan: `0x66A5 + 0x8F0C = 0x155B1`.  
> > 2. Terdapat carry `1`: lakukan *end-around carry*: `0x55B1 + 1 = 0x55B2`.  
> > 3. Dalam biner: `0x55B2 = 0101 0101 1011 0010`.  
> > 4. Ambil komplemen satu (inversi bit): `1010 1010 0100 1101 = 0xAA4D`.  
> > Maka Internet Checksum $= \text{0xAA4D}$.
> 2. Sebutkan kelemahan spesifik dari paritas dua dimensi (2D) yang menyebabkan kegagalan deteksi kesalahan!
> > [!success]- Jawaban
> > Paritas 2D gagal mendeteksi galat jika terdapat 4 bit yang berbalik dan posisinya membentuk empat sudut dari sebuah persegi panjang di dalam matriks data.

Detail lengkap: [[KDJK#4.2 Konsep Ruang Kata Sandi (Codeword Space) dan Titik Buta Kanal|baca versi asli]]

---

## 🔴 4.3 Kode Polinomial Siklik: Cyclic Redundancy Check (CRC)  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Standar emas deteksi galat perangkat keras (Ethernet CRC-32). Deretan bit dianggap koefisien polinomial. Data digeser $r$ bit ($D \cdot 2^r$) lalu dibagi generator $G$ berderajat $r$ menggunakan pembagian biner modulo-2 (XOR tanpa pinjam). Sisa pembagian $R$ ($r$ bit) ditempelkan sebagai Frame Check Sequence (FCS).

- **Aturan Pembagian Modulo-2:**
  - Operasi pengurangan dan penjumlahan adalah identik: **XOR ($\oplus$)**. Tidak ada *borrow* (pinjam) atau *carry*.
  - Jika bit terdepan adalah `1`, kurangkan (XOR) dengan generator $G$. Jika `0`, kurangkan dengan deretan bit `0`.
- **Langkah Algoritma Pengirim:**
  1. Tentukan derajat generator $G(x)$, yaitu $r$ (panjang bit $G$ adalah $r+1$).
  2. Tambahkan $r$ buah bit nol di ujung belakang data $D$.
  3. Bagi $(D \cdot 2^r)$ dengan $G$ menggunakan pembagian panjang modulo-2.
  4. Sisa pembagian $R$ (panjang $r$ bit) adalah bit CRC/FCS.
  5. Kirim pesan gabungan: $T = D \cdot 2^r \oplus R$.
- **Verifikasi Penerima:**
  - Penerima membagi pesan yang diterima $T$ dengan generator $G$ yang sama.
  - Jika sisa pembagian $= 0$, data dinyatakan utuh (*valid*). Jika sisa $\neq 0$, frame dibuang (*corrupted*).

> [!important] Rumus Polinomial CRC
> $$T(x) = D(x) \cdot x^r \oplus R(x)$$
> Di mana derajat $R(x) < r$, dan $T(x) \pmod{G(x)} = 0$.

> [!warning] Jebakan & Sering Tertukar
> - Derajat generator $r$ adalah pangkat tertinggi polinomial, yang sama dengan **(jumlah bit generator dikurang 1)**. Jika generator $G = 1101$, maka panjangnya 4 bit, sehingga derajatnya $r = 3$ bit! Jangan menambahkan 4 bit nol!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Diberikan data biner $D = 10100011$ dan polinomial generator $G = 110101$ (derajat $r = 5$). Berapa banyak bit nol yang harus disisipkan di belakang $D$ sebelum pembagian dimulai?
> > [!success]- Jawaban
> > Sebanyak $r = 5$ bit nol (karena panjang generator adalah 6 bit, derajatnya adalah $6 - 1 = 5$).
> 2. Data $D = 1011$ dan generator $G = 1001$ ($r=3$). Hitunglah sisa pembagian CRC (FCS) yang akan dikirimkan!
> > [!success]- Jawaban
> > 1. Tambahkan 3 nol ke data: $1011000$.  
> > 2. Pembagian modulo-2 dengan $1001$:  
> >    - $1011 \oplus 1001 = 0010$, turunkan 0 $\to 0100$.  
> >    - $0100$ (bit awal 0), turunkan 0 $\to 1000$.  
> >    - $1000 \oplus 1001 = 0001$, turunkan 0 $\to 0010$.  
> >    - Sisa akhir ($3$ bit) $= 011$ (Mari kita cek cermat:  
> >      $1011000$:  
> >      $\underline{1001\dots} \to 0010000$  
> >      Geser ke bit 1: $10000$:  
> >      $\underline{10010} \to 00010$, turunkan bit terakhir $0 \to 00100 \dots$  
> >      Mari hitung modulo-2 langkah demi langkah:  
> >      $1011000 \oplus 1001000 = 0010000 = 10000$.  
> >      $10000 \oplus 10010 = 00010 = 10$.  
> >      Turunkan bit nol terakhir: $100 \to 3$ bit sisa adalah $100$ atau $011$?  
> >      Karena $10000 \oplus 10010 = 00010$, lalu ada 0 terakhir $\to$ sisa adalah $011$ jika ada bit lain. Dengan $1011000$:  
> >      Langkah 1: $1011 \oplus 1001 = 010$.  
> >      Langkah 2: Turunkan 0 $\to 0100$.  
> >      Langkah 3: Turunkan 0 $\to 1000$.  
> >      Langkah 4: $1000 \oplus 1001 = 001$.  
> >      Langkah 5: Turunkan 0 $\to 010$.  
> >      Sisa 3 bit $= 010$.  
> >      Frame yang dikirim $= 1011010$.

Detail lengkap: [[KDJK#4.3 Pemeriksaan Paritas Satu Dimensi (Single Parity Check)|baca versi asli]]

---

## 🔴 4.4 Kode Koreksi Kesalahan Hamming Linier (SEC)  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Kode koreksi mandiri satu bit galat (*Single Error Correction* - SEC). Bit paritas ditaruh di posisi perpangkatan 2 ($1, 2, 4, \dots$). Sindrom $\mathbf{s} = H \mathbf{r}^T$ mengidentifikasi letak bit yang salah secara desimal! Jika $\mathbf{s} = 0$, data bersih; jika $\mathbf{s} = k$, bit ke-$k$ terbalik dan langsung dibalikkan kembali oleh penerima.

- **Teorema Jarak Hamming Minimum ($d_{\min}$):**
  - Deteksi galat hingga $s$ bit: $d_{\min} \ge s + 1$.
  - Koreksi galat hingga $t$ bit: $d_{\min} \ge 2t + 1$.
- **Struktur Kode Hamming $(7, 4)$:**
  - $n = 7\text{ bit total}$, $k = 4\text{ bit data}$, $m = n - k = 3\text{ bit paritas}$.
  - $d_{\min} = 3 \implies$ mampu koreksi $t = 1\text{ bit}$ dan deteksi $s = 2\text{ bit}$.
  - Posisi bit paritas: indeks $1, 2, 4$ ($2^0, 2^1, 2^2$).
  - Posisi bit data: indeks $3, 5, 6, 7$.
- **Penentuan Bit Paritas (Even Parity):**
  - $p_1$ (indeks dengan bit LSB 1: $1, 3, 5, 7$): $p_1 = d_3 \oplus d_5 \oplus d_7$.
  - $p_2$ (indeks dengan bit ke-2 bernilai 1: $2, 3, 6, 7$): $p_2 = d_3 \oplus d_6 \oplus d_7$.
  - $p_4$ (indeks dengan bit ke-3 bernilai 1: $4, 5, 6, 7$): $p_4 = d_5 \oplus d_6 \oplus d_7$.
- **Vektor Sindrom $\mathbf{s} = [s_3, s_2, s_1]$:**
  - $s_1 = r_1 \oplus r_3 \oplus r_5 \oplus r_7$
  - $s_2 = r_2 \oplus r_3 \oplus r_6 \oplus r_7$
  - $s_3 = r_4 \oplus r_5 \oplus r_6 \oplus r_7$
  - Nilai desimal sindrom $(s_3 s_2 s_1)_2$ secara magis menunjukkan **nomor urut bit yang mengalami kesalahan**!

> [!important] Rumus Batas Hamming
> $$2^m \ge n + 1 = (k + m + 1)$$
> Untuk data 4 bit ($k=4$), dibutuhkan $m=3$ bit paritas karena $2^3 = 8 \ge 4 + 3 + 1 = 8$.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Pada Kode Hamming (7, 4), kata sandi yang diterima penerima menghasilkan vektor sindrom $\mathbf{s} = (s_3, s_2, s_1) = (1, 0, 1)_2$. Di manakah letak kesalahan bit dan apa tindakan penerima?
> > [!success]- Jawaban
> > Nilai biner $(101)_2$ adalah desimal 5. Artinya bit pada posisi ke-5 ($r_5$) mengalami kerusakan (terbalik). Penerima langsung membalik bit ke-5 tersebut ($0 \to 1$ atau $1 \to 0$) untuk memulihkan pesan asli.
> 2. Berapakah jarak Hamming minimum ($d_{\min}$) yang dibutuhkan sebuah kode saluran agar dapat mengoreksi 2 bit kesalahan acak sekaligus?
> > [!success]- Jawaban
> > Syarat koreksi $t$ bit adalah $d_{\min} \ge 2t + 1$. Untuk $t=2$, dibutuhkan $d_{\min} \ge 2(2) + 1 = 5$.

Detail lengkap: [[KDJK#4.4 Matriks Paritas Dua Dimensi (Two-Dimensional Parity Check)|baca versi asli]]

---

## 🟡 5.1 Standarisasi Antarmuka Serial RS-232  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Standar antarmuka fisik antara terminal DTE (*komputer*) dan modem DCE (*komunikator*). Menggunakan level tegangan terbalik (logika 0 positif, logika 1 negatif) dan jabat tangan sinyal perangkat keras (RTS/CTS, DTR/DSR).

- **Klasifikasi Perangkat:**
  - **DTE (*Data Terminal Equipment*):** Pemroses data (PC), konektor jantan (*male*).
  - **DCE (*Data Circuit-Terminating Equipment*):** Modem, konektor betina (*female*).
- **Pin Kritis DB-9 / DB-25:**
  - Pin 2: TXD (*Transmit Data*), Pin 3: RXD (*Receive Data*), Pin 5: SG (*Signal Ground*).
  - Jabat tangan kendali: RTS (*Request to Send*) $\to$ CTS (*Clear to Send*); DTR (*Data Terminal Ready*) $\to$ DSR (*Data Set Ready*).
- **Karakteristik Tegangan Terbalik RS-232:**
  - Logika **'0' (*Space*)**: $+3\text{ V}$ hingga $+15\text{ V}$.
  - Logika **'1' (*Mark*)**: $-3\text{ V}$ hingga $-15\text{ V}$.
  - Rentang $-3\text{ V}$ hingga $+3\text{ V}$ adalah zona transisi tak terdefinisi (*dead zone*).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika sebuah multimeter mengukur tegangan $-10\text{ V}$ pada pin TXD sebuah kabel RS-232 yang sedang mengirim data, nilai logika biner apakah yang sedang ditransmisikan?
> > [!success]- Jawaban
> > Logika biner '1' (*Mark*), karena RS-232 mendefinisikan tegangan negatif antara $-3\text{ V}$ s.d. $-15\text{ V}$ sebagai logika 1.

Detail lengkap: [[KDJK#5.1 Standarisasi Antarmuka Serial RS-232 (DTE vs DCE dan Jalur Sinyal)|baca versi asli]]

---

## 🟡 5.2 Masalah Sinkronisasi Jam dan Clock Drift  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Osilator kristal pemancar dan penerima memiliki selisih frekuensi kecil ($\Delta T$). Pergeseran waktu terakumulasi seiring banyaknya bit ($\Delta t = k \times \Delta T$), menyebabkan titik cuplik meleset melewati batas interval bit jika tidak di-reset secara berkala.

- Pencuplikan optimal harus terjadi tepat di tengah-tengah interval pulsa ($T/2$).
- Pada laju ratusan atau ribuan bit berturut-turut tanpa resinkronisasi, pergeseran waktu mengakibatkan *sample timing error* (mencuplik bit tetangga atau kehilangan satu bit).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa transmisi data serial jarak jauh tidak dapat membiarkan aliran jutaan bit mengalir bebas tanpa mekanisme sinkronisasi jam sama sekali?
> > [!success]- Jawaban
> > Karena ketidaksempurnaan osilator kristal pemancar dan penerima menyebabkan akumulasi pergeseran waktu (*clock drift*) sebanding dengan jumlah bit $k$. Titik pencuplikan penerima perlahan akan meleset dari pusat pulsa bit dan akhirnya keluar dari batas interval bit, memicu kesalahan data masif.

Detail lengkap: [[KDJK#5.2 Masalah Sinkronisasi Jam dan Akumulasi Pergeseran Waktu (Clock Drift)|baca versi asli]]

---

## 🔴 5.3 Transmisi Asinkron (UART, Start/Stop)  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Mengatasi *clock drift* murah meriah: membungkus setiap karakter 8-bit dengan 1 Start Bit (0) dan 1 Stop Bit (1). Jam penerima di-reset pada setiap karakter baru, membatasi akumulasi pergeseran hanya selama 10 bit. Biayanya: overhead $20\%$ (efisiensi $80\%$).

- **Kondisi Saluran:**
  - *Idle State* (Diam): Saluran bertegangan Mark (logika 1).
  - **Start Bit (1 bit):** Transisi ke logika 0 (tegangan positif). Memicu jam lokal penerima untuk mulai menghitung waktu.
  - Pencuplikan: Penerima menunggu $1.5 T$ untuk mencuplik bit data pertama di pusat pulsa, lalu tiap interval $T$ untuk bit berikutnya.
  - **Stop Bit (1 atau 2 bit):** Logika 1 (tegangan negatif). Mengembalikan saluran ke kondisi diam agar Start Bit berikutnya terdeteksi jelas.
- **Efisiensi Saluran:**
  $$\text{Efisiensi} = \frac{\text{Bit Data}}{\text{Total Bit}} = \frac{8}{1 + 8 + 0 + 1} = \frac{8}{10} = 80\% \quad (\text{Overhead } 20\%)$$

> [!warning] Jebakan & Sering Tertukar
> - Start bit selalu bernilai **0**, sedangkan Stop bit selalu bernilai **1**. Jangan tertukar!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Berapakah efisiensi transmisi asinkron UART yang menggunakan 1 Start Bit, 7 bit data ASCII, 1 bit Paritas, dan 2 Stop Bit?
> > [!success]- Jawaban
> > Total bit per karakter $= 1 (\text{start}) + 7 (\text{data}) + 1 (\text{paritas}) + 2 (\text{stop}) = 11\text{ bit}$.  
> > Efisiensi transmisi data полезный $= \frac{7}{11} \times 100\% \approx 63.64\%$.
> 2. Mengapa osilator jam murah dengan toleransi kesalahan $\pm 5\%$ dapat bekerja baik pada transmisi serial asinkron UART?
> > [!success]- Jawaban
> > Karena jam penerima diresinkronisasi pada setiap karakter baru (saat transisi Start Bit). Akumulasi pergeseran waktu hanya bertahan selama interval bingkai karakter pendek ($\approx 10\text{ bit}$), sehingga pergeseran total tidak sempat melampaui batas setengah pulsa bit.

Detail lengkap: [[KDJK#5.3 Transmisi Asinkron: Pembingkaian Karakter dan Start/Stop Bits|baca versi asli]]

---

## 🟡 5.4 Transmisi Sinkron dan PLL  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Menghilangkan pemborosan overhead $20\%$ UART untuk jaringan gigabit. Mengirim data dalam bingkai raksasa ribuan byte secara kontinu tanpa start/stop bit individual. Jam pemancar diekstrak langsung dari sinyal via sirkuit elektronik Phase-Locked Loop (PLL). Efisiensi mendekati $100\%$.

- Karakteristik:
  1. Data dikirim dalam frame besar (ratusan/ribuan byte).
  2. Menggunakan pengkodean *self-clocking* (Manchester, 8B10B, atau scrambler).
  3. **Rangkaian Phase-Locked Loop (PLL):** Komparator fase sirkuit PLL penerima terus membandingkan transisi tegangan sinyal yang masuk dengan osilator lokal, mengunci fase dan frekuensi secara real-time.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa peran vital dari sirkuit Phase-Locked Loop (PLL) pada transmisi sinkron berkecepatan gigabit?
> > [!success]- Jawaban
> > Sirkuit PLL berfungsi mengekstrak denyut detak jam (*clock recovery*) secara real-time dari transisi tegangan sinyal data yang masuk, dan mengunci osilator penerima pada frekuensi dan fase yang sama persis dengan pemancar.

Detail lengkap: [[KDJK#5.4 Transmisi Sinkron dan Rangkaian Pemulihan Jam Phase-Locked Loop (PLL)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 4

> [!question]- 1. Manakah pernyataan yang BENAR mengenai perbandingan pengkodean saluran Manchester dan Bipolar AMI?
> A. AMI membutuhkan lebar pita dua kali lipat lebih besar dibanding Manchester  
> B. Manchester bebas komponen DC dan memiliki transisi jam di tengah setiap bit  
> C. AMI menghasilkan transisi jam konstan bahkan pada rentetan bit nol yang panjang  
> D. Manchester lebih hemat lebar pita dibandingkan Polar NRZ  
> > [!success]- Jawaban: B
> > Manchester menjamin transisi di tengah setiap bit sehingga sempurna untuk *clock recovery* dan bebas DC, tetapi memakan bandwidth $2 \times$ Nyquist. AMI hemat bandwidth dan bebas DC, tetapi deretan bit nol tidak menghasilkan transisi (butuh B8ZS/HDB3).

> [!question]- 2. Jika modem 64-QAM mentransmisikan simbol pada laju 1200 Baud, berapakah laju data bit per detik (bps) yang dihasilkan?
> A. 2400 bps  
> B. 4800 bps  
> C. 7200 bps  
> D. 9600 bps  
> > [!success]- Jawaban: C
> > Pada 64-QAM, jumlah bit per simbol $k = \log_2(64) = 6\text{ bit}$.  
> > Laju bit $R = S \times k = 1200\text{ Baud} \times 6\text{ bit/simbol} = 7200\text{ bps}$.

> [!question]- 3. Mengapa jendela panjang gelombang $1550\text{ nm}$ dipilih sebagai standar utama untuk transmisi serat optik jarak jauh antar-benua (DWDM)?
> > [!success]- Jawaban
> > Karena pada panjang gelombang $1550\text{ nm}$, material silika serat optik mencapai nilai **atenuasi (redaman) minimum absolut**, yaitu hanya sekitar $0.2\text{ dB/km}$, memungkinkan jarak transmisi terjauh sebelum membutuhkan penguat optik.

> [!question]- 4. Jika sebuah skema pengkodean kanal linier memiliki jarak Hamming minimum $d_{\min} = 4$, berapakah kapasitas deteksi kesalahan ($s$) dan koreksi kesalahan ($t$) maksimalnya?
> > [!success]- Jawaban
> > - Deteksi galat: $s = d_{\min} - 1 = 4 - 1 = 3\text{ bit galat}$.  
> > - Koreksi galat: $t = \lfloor \frac{d_{\min} - 1}{2} \rfloor = \lfloor \frac{3}{2} \rfloor = 1\text{ bit galat}$.  
> > (Catatan: Ini adalah skema SEC-DED: *Single Error Correction, Double Error Detection*).

> [!question]- 5. Pada transmisi serial UART 8N1 (8 data bits, No parity, 1 stop bit) dengan laju 9600 baud, berapakah jumlah karakter ASCII yang dapat dikirimkan maksimal dalam 1 detik?
> > [!success]- Jawaban
> > Setiap karakter membutuhkan 1 Start bit + 8 Data bits + 1 Stop bit $= 10\text{ bit}$.  
> > Kapasitas karakter per detik $= \frac{9600\text{ bit/detik}}{10\text{ bit/karakter}} = 960\text{ karakter/detik}$.

---

## ✅ Checklist Pemahaman Pertemuan 4
- [ ] Mampu membedakan karakteristik DC, *timing*, dan *bandwidth* antara Polar NRZ, NRZI, AMI, dan Manchester.
- [ ] Menguasai perhitungan efisiensi dan *overhead* kode blok $m\text{B}n\text{B}$ (4B5B dan 8B10B).
- [ ] Memahami hubungan Baud rate dan Bit rate pada modulasi bertingkat (BPSK, QPSK, 16-QAM, 64-QAM).
- [ ] Mengetahui hukum Snell/TIR serat optik dan perbedaan fundamental MMF vs SMF serta 3 jendela transmisi.
- [ ] Mampu menghitung pembagian polinomial CRC modulo-2 untuk menentukan FCS pengirim dan verifikasi penerima.
- [ ] Menguasai Kode Hamming (7, 4): letak bit paritas ($2^i$), perhitungan sindrom $\mathbf{s}$, dan batas jarak minimum $d_{\min}$.
- [ ] Memahami level tegangan terbalik RS-232 dan efisiensi pembingkaian karakter transmisi asinkron UART.
