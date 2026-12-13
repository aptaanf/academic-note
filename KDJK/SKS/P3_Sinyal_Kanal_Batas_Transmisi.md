---
title: "SKS P3: Sinyal, Kanal, dan Batas Fundamental Transmisi"
course: "KDJK"
tags:
  - course/kdjk
  - type/sks
  - semester-5
---

# ⚡ SKS P3: Sinyal, Kanal, dan Batas Fundamental Transmisi

> [!info] Peta Kilat Pertemuan 3
> Modul ini membedah sifat fisik sinyal dan batas teoretis transmisi: diawali dengan dekomposisi **Deret Fourier** (domain waktu vs frekuensi), tahapan konversi **ADC / PCM** (sampling Nyquist $f_s \ge 2 f_{\max}$, kuantisasi $\Delta$, dan hukum 6 dB/bit SQNR), serta komparasi kerusakan sinyal analog vs **regenerator digital**. Selanjutnya dirumuskan waktu transmisi total ($t_{\text{prop}} + L/R$) dan digitalisasi suara telepon (64 kbps) vs CD audio (1.411 Mbps). Modul berpuncak pada fenomena **ISI (*Inter-Symbol Interference*)** dan dua hukum kapasitas kanal paling fundamental: **Kapasitas Nyquist (kanal bebas derau)** dan **Kapasitas Shannon (kanal berderau AWGN)**.
> ⏱ **Estimasi waktu baca total:** ±25 menit.

> [!important] 10 Hal Wajib Hafal Pertemuan 3
> 1. **Dua Rumus Kapasitas Kanal:**
>    - Bebas derau (Nyquist): $C = \mathbf{2 W_c \log_2(M)}\text{ bps}$.
>    - Berderau (Shannon): $C = \mathbf{W_c \log_2(1 + S/N)}\text{ bps}$.
> 2. **Konversi SNR Desibel ke Linier:** $\frac{S}{N} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$. Ingat: Rumus Shannon **wajib skala linier**!
> 3. **Laju Sampling Nyquist Minimum:** $f_s \ge \mathbf{2 f_{\max}}$ ($2 f_{\max}$ disebut *Nyquist Rate*). Jika $f_s < 2 f_{\max}$ terjadi cacat *aliasing*.
> 4. **Aturan 6 dB per Bit (SQNR):** $\text{SQNR}_{\text{dB}} \approx \mathbf{6.02 b + 1.76\text{ dB}}$. Tiap penambahan 1 bit kuantisasi menaikkan mutu sinyal $\approx 6\text{ dB}$.
> 5. **Waktu Transmisi Total Satu Arah:** $t_{\text{total}} = t_{\text{prop}} + t_{\text{trans}} = \frac{\mathbf{d}}{\mathbf{v}} + \frac{\mathbf{L}}{\mathbf{R}}$ ($v \approx 2 \times 10^8\text{ m/s}$ pada tembaga/optik, $3 \times 10^8\text{ m/s}$ di ruang hampa).
> 6. **Standar Suara Telepon vs CD Audio:** Telepon: $f_s = 8\text{ kHz}, 8\text{ bit, mono} \implies \mathbf{64\text{ kbps}}$. CD: $f_s = 44.1\text{ kHz}, 16\text{ bit, stereo} \implies \mathbf{1.411\text{ Mbps}}$.
> 7. **Laju Simbol Nyquist Bebas ISI:** Melalui kanal lolos-rendah ideal $W_c$ Hz, laju pulsa maksimum bebas ISI adalah $\mathbf{r_{\max} = 2 W_c\text{ baud}}$ dengan pulsa berbentuk fungsi $\text{sinc}(2 W_c t)$.
> 8. **Keunggulan Regenerator Digital:** Penguat analog memperkuat sinyal + derau secara akumulatif; regenerator digital membaca bit lalu **memancarkan ulang pulsa persegi 100% bersih**.
> 9. **Deret Fourier Pulsa Persegi:** Memuat frekuensi fundamental $f_0$ dan **harmonik ganjil saja** ($3f_0, 5f_0, 7f_0\dots$). Harmonik pertama menyumbang $\approx 81\%$ energi gelombang.
> 10. **Trade-off Level Sinyal ($M$):** Menambah $M$ menaikkan laju bit $R = 2 W_c \log_2(M)$, tetapi mempersempit jarak batas tegangan antar-simbol sehingga menjadi sangat rentan derau termal Gaussian (AWGN).

---

## 🟡 1.1 Domain Waktu vs Domain Frekuensi  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Sinyal dapat direpresentasikan ganda: **Domain Waktu** $s(t)$ (tegangan vs waktu di osiloskop) dan **Domain Frekuensi** $S(f)$ (distribusi daya komponen harmonik di *spectrum analyzer*). Keduanya dihubungkan oleh Deret dan Transformasi Fourier.

Detail lengkap: [[KDJK#1.1 Domain Waktu vs Domain Frekuensi: Representasi Ganda Sinyal|baca versi asli]]

---

## 🔴 1.2 Deret Fourier untuk Sinyal Periodik  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Sembarang sinyal periodik dengan periode $T_0$ dapat didekomposisi menjadi penjumlahan gelombang sinus/kosinus harmonik kelipatan bulat dari $f_0 = 1/T_0$.

> [!important] Rumus Deret Fourier
> $$x(t) = a_0 + \sum_{n=1}^\infty \left[ a_n \cos(2\pi n f_0 t) + b_n \sin(2\pi n f_0 t) \right], \quad f_0 = \frac{1}{T_0}$$
> - **Komponen Pulsa Persegi Biner Simetris ($\pm A$):**
>   $$x_{\text{square}}(t) = \frac{4A}{\pi} \left[ \sin(2\pi f_0 t) + \frac{1}{3}\sin(6\pi f_0 t) + \frac{1}{5}\sin(10\pi f_0 t) + \dots \right]$$
>   *(Hanya memiliki komponen harmonik ganjil: $n = 1, 3, 5\dots$. Harmonik fundamental $f_0$ membawa $81\%$ energi).*

> [!question]- Cek Pemahaman
> 1. Mengapa pemotongan harmonik frekuensi tinggi oleh kabel transmisi menyebabkan pulsa persegi digital menjadi tumpul dan membundar?
> > [!success]- Jawaban
> > Karena sudut tajam dan sisi vertikal pulsa persegi dibentuk oleh penjumlahan harmonik berfrekuensi tinggi ($3f_0, 5f_0, \dots$); jika harmonik ini diserap kabel, bentuk pulsa bermutasi mendekati gelombang sinusoidal halus.

Detail lengkap: [[KDJK#1.2 Deret Fourier untuk Sinyal Periodik dan Spektrum Harmonik|baca versi asli]]

---

## 🟡 1.3 Transformasi Fourier Sinyal Aperiodik & Pulsa Sinc  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Pulsa tunggal berdurasi $T$ detik memiliki spektrum kontinu berbentuk **fungsi sinc**: $\mathcal{F}\{\text{rect}(t/T)\} = A T \text{sinc}(f T)$. Karena spektrum sinc membentang hingga $\pm \infty$, tidak ada kabel fisik riil yang mampu menghantarkan pulsa persegi tanpa distorsi!

Detail lengkap: [[KDJK#1.3 Transformasi Fourier untuk Sinyal Aperiodik dan Pulsa Digital|baca versi asli]]

---

## 🔴 1.4 Transformasi ADC: Sampling, Kuantisasi, PCM  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Tiga langkah konversi gelombang analog ke biner digital: **Sampling** (pencuplikan $f_s \ge 2 f_{\max}$), **Kuantisasi** (pembulatan ke $L = 2^b$ tingkat), dan **Encoding** (pengkodean ke biner $b$ bit).

> [!important] Rumus Kunci ADC / PCM
> 1. **Kriteria Sampling Nyquist (Cegah Aliasing):**
>    $$f_s \ge 2 f_{\max} \iff T_s \le \frac{1}{2 f_{\max}}$$
> 2. **Ukuran Langkah Kuantisasi Seragam ($\Delta$):**
>    $$\Delta = \frac{2 V_{\max}}{L} = \frac{2 V_{\max}}{2^b}$$
> 3. **Daya Derau Kuantisasi Rata-Rata:**
>    $$N_q = \frac{\Delta^2}{12}$$
> 4. **Rasio Sinyal terhadap Derau Kuantisasi (SQNR):**
>    $$\text{SQNR}_{\text{dB}} \approx \mathbf{6.02 b + 1.76\text{ dB}}$$
>    *(Kaidah Praktis: Setiap penambahan 1 bit resolusi kuantisasi menaikkan SQNR sebesar $\approx 6\text{ dB}$).*

> [!question]- Cek Pemahaman
> 1. Sinyal sensor analog memiliki rentang frekuensi $0 - 500\text{ Hz}$. Berapakah interval waktu maksimum antar-cuplikan agar sinyal dapat direkonstruksi sempurna?
> > [!success]- Jawaban
> > $f_s \ge 2(500) = 1000\text{ Hz}$. Interval waktu maksimum $T_s = \frac{1}{1000} = \mathbf{1\text{ ms}}$ ($0.001\text{ detik}$).
> 2. Sebuah sistem PCM ditingkatkan resolusi kuantisasinya dari 8 bit menjadi 12 bit. Berapa kenaikan rasio SQNR-nya dalam desibel?
> > [!success]- Jawaban
> > Kenaikan bit $= 12 - 8 = 4\text{ bit}$. Kenaikan $\text{SQNR} \approx 4 \times 6.02\text{ dB} = \mathbf{\approx 24.08\text{ dB}}$.

Detail lengkap: [[KDJK#1.4 Transformasi Analog-ke-Digital (ADC): Pencuplikan, Kuantisasi, dan PCM|baca versi asli]]

---

## 🟢 1.5 Transformasi DAC: Rekonstruksi Lolos-Rendah & Interpolasi Sinc
> [!abstract] Inti (TL;DR)
> Mengembalikan deretan pulsa diskret ke gelombang analog kontinu menggunakan filter lolos-rendah ideal ($f_c = f_s/2$) melalui interpolasi Whittaker-Shannon: $x(t) = \sum x[n] \text{sinc}((t - n T_s)/T_s)$.

---

## 🟢 2.1 Kontras Fisik: Sinyal Analog vs Digital
> [!abstract] Inti (TL;DR)
> Sinyal analog kontinu dalam waktu dan amplitudo (setiap perubahan lekukan membawa data, rentan derau). Sinyal digital diskret dalam waktu dan amplitudo (penerima hanya menguji batas ambang logika '0' atau '1').

---

## 🔴 2.2 Taksonomi Gangguan Transmisi  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Tiga gangguan saluran transmisi: **Atenuasi** (pelemahan daya eksponensial terhadap jarak), **Distorsi** (amplitudo & dispersi tunda/fasa yang melebarkan pulsa), dan **Derau** (termal, impuls, crosstalk, intermodulasi).

| Jenis Gangguan | Penyebab Fisik | Dampak pada Transmisi Data |
| :--- | :--- | :--- |
| **Atenuasi** | Resistansi konduktor tembaga / penyerapan optik | Daya sinyal menyusut seiring jarak, sinyal tenggelam di bawah noise. |
| **Distorsi Tunda (Dispersi)**| Kecepatan rambat harmonik berbeda di media | Pulsa melebar dalam waktu, memicu tumpang tindih antar-pulsa (**ISI**). |
| **Derau Termal (AWGN)** | Agitasi termal elektron acak ($k T B$) | Derau putih tak terhindarkan dengan distribusi Gaussian normal. |
| **Derau Impuls** | Kilatan petir, relai sakelar, induksi motor | Lonjakan pulsa voltase tajam singkat pembalik bit acak (*burst errors*). |

Detail lengkap: [[KDJK#2.2 Taksonomi Gangguan Transmisi: Atenuasi, Distorsi, dan Derau Kanal|baca versi asli]]

---

## 🟡 2.3 Kegagalan Analog vs 🟡 2.4 Keunggulan Regenerator Digital  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> - **Analog (Gagal Jarak Jauh):** Penguat (*amplifier*) bersifat buta; ia memperkuat sinyal asli **sekaligus memperkuat derau**. Derau terakumulasi tanpa bisa dipulihkan.
> - **Digital (Unggul Mutlak):** Memakai **Regenerator Digital**. Selama derau tidak melompati ambang deteksi, regenerator membaca bit lalu **menciptakan kembali pulsa persegi baru yang 100% bersih bebas derau**.

> [!question]- Cek Pemahaman
> 1. Mengapa transmisi digital dapat menempuh jarak ribuan kilometer tanpa degradasi kualitas, sementara transmisi analog mengalami penurunan kualitas yang parah?
> > [!success]- Jawaban
> > Karena pada transmisi digital digunakan regenerator yang mendeteksi logika bit dan meremajakan (*generate fresh*) bentuk pulsa baru yang bersih di setiap hop, memutus rantai akumulasi derau.

Detail lengkap: [[KDJK#2.4 Keunggulan Regenerator Digital: Peremajaan Sinyal Bebas Cacat|baca versi asli]]

---

## 🟢 3.1 Bit & Kandungan Informasi
> [!abstract] Inti (TL;DR)
> Bit adalah unit informasi Shannon: $I = \log_2(1/P)$. Simbol dengan peluang 0.5 membawa 1 bit informasi. $k$ bit menghasilkan $2^k$ status.

---

## 🟡 3.2 Informasi Blok vs Aliran Kontinu  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> - **Blok (File, Dokumen, Web):** Ukuran pasti, **toleran keterlambatan** (*elastic*), namun **intoleran kesalahan** (*zero error tolerance* $\implies$ butuh TCP/ARQ).
> - **Aliran (Suara, Video):** Terus-menerus, **sangat sensitif latensi/jitter** (*inelastic*), namun **toleran kehilangan paket kecil** ($\implies$ butuh UDP/RTP).

Detail lengkap: [[KDJK#3.2 Informasi Berbasis Blok (Block) vs Aliran Kontinu (Stream)|baca versi asli]]

---

## 🔴 3.3 Waktu Transmisi Total Satu Arah  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Waktu tempuh total paket dari pengirim ke penerima adalah penjumlahan **waktu rambat propagasi** ($d/v$) dan **waktu pompa transmisi** ($L/R$).

> [!important] Rumus Waktu Transmisi Total
> $$t_{\text{total}} = t_{\text{prop}} + t_{\text{trans}} = \frac{d}{v} + \frac{L}{R} \quad [\text{detik}]$$
> - $d$: Jarak fisik kabel/saluran (meter).
> - $v$: Kecepatan rambat gelombang di medium ($\approx 2 \times 10^8\text{ m/s}$ pada tembaga/optik, $3 \times 10^8\text{ m/s}$ di udara/vakum).
> - $L$: Ukuran paket data (bit).
> - $R$: Kapasitas laju data saluran / bandwidth (bps).

> [!warning] Jangan Tertukar!
> - $t_{\text{prop}} = d/v$: Ditentukan oleh **jarak dan fisika medium**, TIDAK peduli seberapa besar ukuran paket atau lebar bandwidth.
> - $t_{\text{trans}} = L/R$: Ditentukan oleh **panjang paket dan kapasitas link**, TIDAK peduli seberapa jauh jaraknya.

> [!question]- Cek Pemahaman
> 1. Sebuah paket berukuran $1000\text{ byte}$ dikirim melalui kabel serat optik sepanjang $1000\text{ km}$ ($v = 2 \times 10^8\text{ m/s}$) dengan kecepatan link $1\text{ Gbps}$. Hitung waktu tunda propagasi, waktu tunda transmisi, dan waktu totalnya!
> > [!success]- Jawaban
> > $L = 1000 \times 8 = 8000\text{ bit}$. $d = 1.000.000\text{ m}$. $R = 10^9\text{ bps}$.
> > $t_{\text{prop}} = \frac{10^6}{2 \times 10^8} = 0.005\text{ s} = \mathbf{5\text{ ms}}$.
> > $t_{\text{trans}} = \frac{8000}{10^9} = 0.000008\text{ s} = \mathbf{8\ \mu\text{s}}$ ($0.008\text{ ms}$).
> > $t_{\text{total}} = 5\text{ ms} + 0.008\text{ ms} = \mathbf{5.008\text{ ms}}$.

Detail lengkap: [[KDJK#3.3 Waktu Transmisi Total Satu Arah (Total Transmission Time)|baca versi asli]]

---

## 🟡 3.4 Kompresi Data: Lossless vs Lossy  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> - **Lossless:** Rekonstruksi biner 100% identik tanpa kehilangan informasi (ZIP, PNG, FLAC). Rasio $2:1 - 4:1$. Dibatasi oleh Entropi Shannon. Wajib untuk teks/database/program.
> - **Lossy:** Membuang rincian tak terdeteksi indra manusia (JPEG, MP3, MP4 H.264). Rasio tinggi ($10:1 - 100:1$). Khusus untuk multimedia.

Detail lengkap: [[KDJK#3.4 Teori dan Rasio Kompresi Data: Lossless vs Lossy|baca versi asli]]

---

## 🟢 3.5 Kasus Citra RGB & 🟢 3.7 Video Digital
> [!abstract] Inti (TL;DR)
> - **Citra RGB 24-bit TrueColor:** Ukuran mentah $= 3 \times H \times W \times 8\text{ bit}$. Foto 6 Megapiksel $= 18\text{ MB}$.
> - **Video Digital:** $R = H \times W \times \text{bpp} \times \text{fps}$. Full HD 1080p mentah $= \approx 3\text{ Gbps}$, dikompresi H.264 menjadi $5 - 15\text{ Mbps}$ (rasio $> 200:1$).

---

## 🔴 3.6 Digitalisasi Suara Telepon (DS0) vs Audio CD  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Suara telepon membatasi pita pada 4 kHz ($8000\text{ cuplikan/s} \times 8\text{ bit} = \mathbf{64\text{ kbps}}$). Audio CD mencuplik hingga 20 kHz ($44.1\text{ kHz} \times 16\text{ bit} \times 2\text{ kanal} = \mathbf{1.411\text{ Mbps}}$).

| Parameter | Suara Telepon (ITU G.711 / DS0) | Audio Cakram Padat (CD-DA) |
| :--- | :--- | :--- |
| **Bandwidth Maksimum ($f_{\max}$)** | **$4\text{ kHz}$** ($300 - 3400\text{ Hz}$) | **$20\text{ kHz}$** (Batas telinga manusia) |
| **Laju Pencuplikan ($f_s$)** | **$8\text{ kHz}$** ($8000\text{ cuplikan/s}$) | **$44.1\text{ kHz}$** ($44.100\text{ cuplikan/s}$) |
| **Resolusi Kuantisasi ($b$)** | **$8\text{ bit}$** ($\mu$-law / A-law) | **$16\text{ bit}$** (Linier seragam) |
| **Jumlah Kanal** | $1\text{ kanal}$ (Mono) | $2\text{ kanal}$ (Stereo: Kiri & Kanan) |
| **Kualitas SQNR Teoretis** | $\approx 50\text{ dB}$ | $\approx 98\text{ dB}$ |
| **Laju Bit Mentah** | **$64\text{ kbps}$** | **$1.411\text{ Mbps}$** ($44.100 \times 16 \times 2$) |

> [!question]- Cek Pemahaman
> 1. Hitung laju bit mentah dari sistem audio stereo berkualitas CD!
> > [!success]- Jawaban
> > $R = 44.100\text{ sampel/s} \times 16\text{ bit/sampel} \times 2\text{ kanal} = \mathbf{1.411.200\text{ bps}} \approx \mathbf{1.411\text{ Mbps}}$.

Detail lengkap: [[KDJK#3.6 Digitalisasi Sinyal Suara dan Audio (PCM dan Pemadatan Spektrum)|baca versi asli]]

---

## 🟡 4.2 Kanal Low-Pass Ideal ($W_c$) & 🔴 4.4 Masalah ISI  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Kanal lolos-rendah ideal melewatkan frekuensi $|f| \le W_c$ dan memotong frekuensi di atasnya. Respons impulsnya adalah fungsi **$\text{sinc}(2 W_c t)$** yang memiliki ekor bergelombang (*ringing*). Ekor yang saling bertumpuk saat pulsa dipompa terlalu cepat memicu **Inter-Symbol Interference (ISI)** yang merusak pembacaan bit di penerima.

Detail lengkap: [[KDJK#4.4 Interferensi Antar-Simbol (Inter-Symbol Interference - ISI)|baca versi asli]]

---

## 🔴 5.1 Kriteria Laju Nyquist Bebas ISI  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Melalui kanal lolos-rendah ideal berlebar pita $W_c$ Hz, laju pulsa maksimum teoretis tanpa menimbulkan ISI adalah tepat **dua kali bandwidth kanal**.

> [!important] Rumus Laju Pulsa Nyquist
> $$r_{\max} = 2 W_c \quad [\text{pulsa/detik atau baud}]$$
> - Interval waktu pencuplikan minimum: $T = \frac{1}{2 W_c}\text{ detik}$.
> - Menggunakan pulsa $p(t) = \text{sinc}(2 W_c t)$, nilai ekor dari semua pulsa lain tepat berharga **nol** pada saat pencuplikan pulsa aktif!

Detail lengkap: [[KDJK#5.1 Sinyal Biner Digital dan Kriteria Laju Nyquist Bebas ISI|baca versi asli]]

---

## 🔴 5.2 Pensinyalan Multi-Level Kanal Bebas Derau  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Pada kanal ideal bebas derau (*noiseless*), laju data dapat ditingkatkan dengan menggunakan $M$ tingkatan amplitudo tegangan diskret ($M = 2^m$), di mana tiap pulsa membawa $m = \log_2(M)$ bit.

> [!important] Rumus Kapasitas Nyquist
> $$C_{\text{Nyquist}} = 2 W_c \log_2(M) \quad [\text{bps}]$$
> - $W_c$: Bandwidth kanal dalam Hertz (Hz).
> - $M$: Jumlah tingkatan simbol diskret sinyal ($M \ge 2$).
> - $m = \log_2(M)$: Jumlah bit per simbol pulsa.
> - **Efisiensi Spektral Maksimum:** $\eta = \frac{C}{W_c} = 2 \log_2(M)\text{ bps/Hz}$.

> [!question]- Cek Pemahaman
> 1. Sebuah kanal bebas derau memiliki bandwidth $4\text{ kHz}$. Jika digunakan pensinyalan 16 level ($M=16$), berapakah kapasitas kanal maksimumnya?
> > [!success]- Jawaban
> > $m = \log_2(16) = 4\text{ bit/simbol}$.
> > $C = 2 \times 4000 \times \log_2(16) = 8000 \times 4 = \mathbf{32.000\text{ bps}} = \mathbf{32\text{ kbps}}$.

Detail lengkap: [[KDJK#5.2 Pensinyalan Multi-Level (Multilevel Signaling) pada Kanal Bebas Derau|baca versi asli]]

---

## 🟡 5.3 Derau Gaussian & 🔴 5.4 Konversi SNR  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Derau termal AWGN memiliki kurva lonceng normal. Menambah level $M$ mempersempit jarak antar-level tegangan sehingga fluktuasi derau memicu kesalahan bit. Kualitas kanal diukur dengan rasio daya **SNR**.

> [!important] Rumus Konversi SNR
> $$\text{SNR} = \frac{S}{N} = \frac{P_{\text{sinyal}}}{P_{\text{derau}}}$$
> $$\text{SNR}_{\text{dB}} = 10 \log_{10}\left(\frac{S}{N}\right) \iff \frac{S}{N} = 10^{\frac{\text{SNR}_{\text{dB}}}{10}}$$
> - **Contoh Konversi Cepat Ujian:**
>   - $\text{SNR} = 10\text{ dB} \implies S/N = 10^1 = 10$
>   - $\text{SNR} = 20\text{ dB} \implies S/N = 10^2 = 100$
>   - $\text{SNR} = 30\text{ dB} \implies S/N = 10^3 = 1.000$
>   - $\text{SNR} = 40\text{ dB} \implies S/N = 10^4 = 10.000$

Detail lengkap: [[KDJK#5.4 Rasio Sinyal terhadap Derau (SNR) dan Pengaruhnya terhadap Keandalan|baca versi asli]]

---

## 🔴 5.5 Teorema Kapasitas Kanal Shannon  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Claude Shannon (1948) merumuskan batas teoretis mutlak laju transmisi data yang dapat dicapai dengan keandalan sembarang ($\text{BER} \to 0$) pada kanal berderau Gaussian (AWGN).

> [!important] Rumus Kapasitas Shannon-Hartley
> $$C_{\text{Shannon}} = W_c \log_2\left(1 + \frac{S}{N}\right) \quad [\text{bps}]$$
> - $W_c$: Bandwidth kanal dalam Hertz (Hz).
> - $\frac{S}{N}$: Rasio daya sinyal terhadap derau dalam **SKALA LINIER** (bukan dB!).
> - Jika laju operasional $R < C$, transmisi bebas galat secara fisik mungkin dicapai; jika $R > C$, komunikasi andal secara fisik **mustahil** dicapai!

> [!warning] Jebakan Klasik Ujian!
> Jangan pernah memasukkan nilai $\text{SNR}_{\text{dB}}$ langsung ke dalam tanda kurung rumus Shannon! Selalu konversikan dulu $\text{SNR}_{\text{dB}}$ menjadi nilai linier $S/N = 10^{\text{SNR}_{\text{dB}}/10}$.

Detail lengkap: [[KDJK#5.5 Teorema Kapasitas Kanal Shannon (Shannon's Channel Capacity Law)|baca versi asli]]

---

## 🔴 5.6 Studi Kasus Numerik & Integrasi Nyquist-Shannon  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Soal ujian sering menanyakan: diberikan kanal berderau dengan bandwidth $W_c$ dan $\text{SNR}_{\text{dB}}$, berapakah level sinyal $M$ yang harus dirancang agar mencapai kapasitas teoritis?

> [!example] Prosedur Solusi Standar Ujian
> **Kasus:** Kanal dengan $W_c = 3000\text{ Hz}$ dan $\text{SNR}_{\text{dB}} = 30\text{ dB}$.
> 1. **Hitung SNR Linier:** $S/N = 10^{30/10} = 10^3 = 1000$.
> 2. **Hitung Kapasitas Shannon:**
>    $$C = 3000 \times \log_2(1 + 1000) = 3000 \times \log_2(1001) \approx 3000 \times 9.967 = \mathbf{29.901\text{ bps}} \approx \mathbf{30\text{ kbps}}$$
> 3. **Menentukan Level Sinyal $M$ yang Diizinkan (Kaitkan dengan Nyquist):**
>    $$C_{\text{Nyquist}} \le C_{\text{Shannon}} \implies 2 W_c \log_2(M) \le 29.901$$
>    $$\log_2(M) \le \frac{29.901}{2 \times 3000} = \frac{29.901}{6000} \approx 4.98 \implies M \le 2^{4.98} \approx 31.6$$
>    Karena $M$ harus berupa bilangan berpangkat dua ($2^m$), maka level sinyal aman yang dapat dipilih adalah **$M = 16$** ($m = 4\text{ bit/simbol}$), menghasilkan laju riil $R = 2(3000)(4) = 24\text{ kbps} < 30\text{ kbps}$.

> [!question]- Cek Pemahaman
> 1. Sebuah saluran memiliki bandwidth $1\text{ MHz}$ dan $\text{SNR}_{\text{dB}} = 10\text{ dB}$. Berapakah kapasitas Shannon-nya?
> > [!success]- Jawaban
> > $S/N = 10^{10/10} = 10$.
> > $C = 10^6 \times \log_2(1 + 10) = 10^6 \times \log_2(11) \approx 10^6 \times 3.459 = \mathbf{3.459\text{ Mbps}}$.

Detail lengkap: [[KDJK#5.6 Studi Kasus Numerik dan Tabel Sistem Transmisi Digital Riil|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 3

> [!question]- Soal 1 (Pilihan Ganda - Derau Kuantisasi)
> Berdasarkan aturan praktis SQNR kuantisasi PCM, berapakah perkiraan nilai SQNR untuk sinyal yang dikuantisasi menggunakan 10 bit?
> A. 40 dB
> B. 62 dB
> C. 80 dB
> D. 98 dB
> > [!success]- Jawaban
> > **B. 62 dB**. $\text{SQNR} \approx 6.02(10) + 1.76 \approx 61.96\text{ dB} \approx \mathbf{62\text{ dB}}$.

> [!question]- Soal 2 (Hitungan - Waktu Transmisi Total)
> Sebuah frame 1500 byte dikirim melalui link tembaga sepanjang 500 km ($v = 2 \times 10^8\text{ m/s}$) dengan bandwidth link 10 Mbps. Berapakah waktu transmisi totalnya?
> > [!success]- Jawaban
> > $L = 1500 \times 8 = 12.000\text{ bit}$. $R = 10^7\text{ bps}$. $d = 500.000\text{ m}$.
> > $t_{\text{prop}} = \frac{500.000}{2 \times 10^8} = 0.0025\text{ s} = 2.5\text{ ms}$.
> > $t_{\text{trans}} = \frac{12.000}{10^7} = 0.0012\text{ s} = 1.2\text{ ms}$.
> > $t_{\text{total}} = 2.5\text{ ms} + 1.2\text{ ms} = \mathbf{3.7\text{ ms}}$.

> [!question]- Soal 3 (Hitungan - Kapasitas Shannon)
> Saluran transmisi memiliki lebar pita 20 kHz dan rasio daya sinyal terhadap derau sebesar 15 (skala linier). Berapakah kapasitas kanal maksimum Shannon?
> > [!success]- Jawaban
> > $C = W_c \log_2(1 + S/N) = 20.000 \times \log_2(1 + 15) = 20.000 \times \log_2(16) = 20.000 \times 4 = \mathbf{80.000\text{ bps}} = \mathbf{80\text{ kbps}}$.

> [!question]- Soal 4 (Konsep - ISI dan Kriteria Nyquist)
> Apa bentuk pulsa ideal yang memenuhi kriteria Nyquist untuk menghasilkan transmisi bebas ISI, dan apa sifat matematis istimewanya?
> > [!success]- Jawaban
> > Pulsa berbentuk **fungsi $\text{sinc}(2 W_c t)$**. Sifat istimewanya: bernilai 1 di puncak (saat dicuplik), dan bernilai tepat **0** pada seluruh instan waktu pencuplikan pulsa-pulsa lainnya ($t = \pm k / 2W_c$).

> [!question]- Soal 5 (Isian Singkat - PCM Nyquist)
> Mengapa laju sampling audio CD dipilih sebesar 44.1 kHz, bukan 40 kHz?
> > [!success]- Jawaban
> > Batas pendengaran manusia adalah 20 kHz ($f_s \ge 40\text{ kHz}$). Tambahan margin 4.1 kHz (menjadi 44.1 kHz) diperlukan untuk menyediakan ruang pita transisi yang realistis bagi filter anti-aliasing fisik agar tidak terlalu curam.

---

## ✅ Checklist Penguasaan Pertemuan 3
- [ ] 🟡 1.1 Domain Waktu vs Frekuensi
- [ ] 🔴 1.2 Deret Fourier Pulsa Persegi (Harmonik ganjil, $81\%$ energi di $f_0$)
- [ ] 🔴 1.4 ADC / PCM: Sampling Nyquist ($f_s \ge 2 f_{\max}$) & SQNR ($6.02 b + 1.76$ dB)
- [ ] 🔴 2.2 Taksonomi Gangguan: Atenuasi, Distorsi Dispersi, Derau AWGN
- [ ] 🟡 2.4 Keunggulan Regenerator Digital atas Amplifier Analog
- [ ] 🟡 3.2 Karakteristik Data Blok vs Aliran Kontinu
- [ ] 🔴 3.3 Formula Waktu Transmisi Total ($t_{\text{prop}} + t_{\text{trans}} = d/v + L/R$)
- [ ] 🟡 3.4 Kompresi Lossless (Entropi) vs Lossy (Persepsi Psikoakustik/Visual)
- [ ] 🔴 3.6 Digitalisasi Suara Telepon (64 kbps) vs Audio CD (1.411 Mbps)
- [ ] 🔴 4.4 Interferensi Antar-Simbol (ISI)
- [ ] 🔴 5.1 Kriteria Laju Nyquist Bebas ISI ($r_{\max} = 2 W_c$ baud)
- [ ] 🔴 5.2 Kapasitas Nyquist Kanal Bebas Derau ($C = 2 W_c \log_2(M)$ bps)
- [ ] 🔴 5.4 Konversi SNR Desibel ke Linier ($S/N = 10^{\text{SNR}_{\text{dB}}/10}$)
- [ ] 🔴 5.5 Teorema Kapasitas Kanal Shannon ($C = W_c \log_2(1 + S/N)$ bps)
- [ ] 🔴 5.6 Prosedur Gabungan Nyquist & Shannon untuk Mencari Level Sinyal $M$
