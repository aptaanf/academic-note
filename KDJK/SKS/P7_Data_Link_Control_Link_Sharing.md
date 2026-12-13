---
title: "Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Link Sharing)"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5]
---

# 📚 Pertemuan 7: Pengontrolan Data Link dan Pembagian Link (Link Sharing)

> [!info] Peta Kilat Pertemuan 7 · ⏱ Estimasi Baca: ±25 menit
> Pertemuan ini membedah dua pilar mendasar lapisan tautan dan transmisi:
> 1. **Pengontrolan Data Link (Subbab 1):** Mekanisme pembingkaian frame (*Character-Oriented DLE stuffing*, *HDLC bit stuffing 5 bit 1*, *PPP byte stuffing via XOR escape 0x20*, dan *GFP ITU-T G.7041* bebas stuffing), protokol PPP (arsitektur LCP/NCP, 6 fase hidup, otentikasi PAP vs CHAP MD5), serta protokol HDLC (mode NRM/ABM dan anatomi frame I, S: RR/REJ/RNR/SREJ, U: SABM/UA/DISC).
> 2. **Pembagian Link / Multiplexing Statistik (Subbab 2):** Trade-off fundamental penundaan antrean (*delay*) demi efisiensi, profil bimodal paket Internet CAIDA ($40\text{ B}$ vs $1500\text{ B}$), teori antrean matematika ($M/M/1/K$, $M/M/1$, teorema pemotongan delay $50\%$ pada $M/D/1$), efek keunggulan skala agregasi bandwidth, batas teoritis *goodput*, dan Digital Speech Interpolation (DSI) memanfaatkan $60\%$ keheningan suara manusia.

> [!important] 10 Hal Wajib Hafal Pertemuan 7
> 1. **Aturan Bit Stuffing HDLC:** Flag $= \mathbf{01111110}$ (`0x7E`). Pemancar menyisipkan tepat **1 bit 0** setelah setiap **lima bit 1 berturut-turut (`11111`)**. Penerima membuang bit 0 tersebut jika mendeteksi lima bit 1 diikuti bit 0.
> 2. **Byte Stuffing PPP Berbasis XOR:** Karakter escape $= \mathbf{0x7D}$. Jika bita `0x7E` atau `0x7D` muncul pada data, gantikan dengan `0x7D` diikuti $(\text{Bita Asli} \oplus \mathbf{0x20})$. Jadi `0x7E` $\to$ `0x7D 0x5E`, dan `0x7D` $\to$ `0x7D 0x5D`.
> 3. **GFP (Generic Framing Procedure):** Bebas variasi ukuran (*no stuffing*). Menggunakan medan penunjuk panjang PLI (2 bita) yang diproteksi CRC cHEC (koreksi 1-bit galat). Stabil via mesin 3 status: *Hunt $\to$ Pre-sync $\to$ Sync*.
> 4. **PPP: PAP vs CHAP:** PAP mengirimkan username/password dalam teks polos (*plaintext*, rawan sadap). CHAP menggunakan jabat tangan tantangan 3-arah kriptografis dengan fungsi hash satu arah $\text{MD5}(\text{ID} + \text{Secret} + \text{Nonce})$, tanpa pernah mengirimkan kata sandi di jaringan.
> 5. **Tiga Kategori Frame HDLC:**
>    - **I-Frame (Information, diawali `0`):** Membawa data pengguna dan *piggybacked* ACK $N(R)$.
>    - **S-Frame (Supervisory, diawali `10`):** Kendali aliran dan ARQ tanpa data: RR ($SS=00$, siap), REJ ($SS=01$, NAK Go-Back-N), RNR ($SS=10$, buffer penuh), SREJ ($SS=11$, NAK Selective Repeat).
>    - **U-Frame (Unnumbered, diawali `11`):** Manajemen sesi: SABM (minta koneksi ABM), UA (konfirmasi terima), DISC (putus koneksi).
> 6. **HDLC: NRM vs ABM:** NRM (*Normal Response Mode*) untuk saluran multi-titik primer-sekunder (sekunder hanya bicara jika di-poll). ABM (*Asynchronous Balanced Mode*) untuk saluran titik-ke-titik dupleks penuh setara tanpa polling.
> 7. **Dekomposisi Penundaan Multiplexer:** Waktu tunda total $T = W + X$, di mana $W$ adalah waktu tunggu antrean (*waiting time*) dan $X = L/R$ adalah waktu transmisi layanan (*service time*).
> 8. **Rumus Dasar Antrean $M/M/1$:** Beban saluran $\rho = \lambda/\mu < 1$. Rata-rata penundaan total $E[T] = \frac{1}{\mu(1 - \rho)}$. Waktu tunggu antrean $E[W] = \frac{\rho}{\mu(1 - \rho)}$.
> 9. **Teorema Pemotongan Delay $50\%$ ($M/D/1$):** Menggunakan paket berukuran konstan deterministik ($M/D/1$) **memotong waktu tunggu antrean tepat $50\%$ ($\frac{1}{2} E[W_M]$)** dibandingkan paket acak berdistribusi eksponensial ($M/M/1$).
> 10. **DSI (Digital Speech Interpolation):** Pembicara manusia aktif berbicara kurang dari $40\%$ waktu ($p < 0.40$). DSI melipatgandakan kapasitas trunk hingga $\approx 2\times$ lipat tanpa buffer, menjaga rasio kehilangan suara $\le 1\%$.

---

## 🟡 1.1 Karakteristik dan Taksonomi Layanan Data Link  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Lapisan Data Link beroperasi di atas media titik-ke-titik langsung (*directly connected*): frame bisa rusak atau hilang, tapi **selalu tiba berurutan (*in-sequence*)**. Menyediakan 6 fungsi: *Framing*, *Error Control*, *Flow Control*, *Multiplexing*, *Link Maintenance*, dan *Security*.

- Standar industri: PPP (dial-up, modem, DSL), HDLC (leased-line WAN), Ethernet 802.3, Wi-Fi 802.11.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa paket data yang melintasi lapisan data link point-to-point dijamin tidak akan pernah tiba di luar urutan aslinya (out-of-order)?
> > [!success]- Jawaban
> > Karena lapisan data link beroperasi di atas media transmisi fisik langsung yang menghubungkan dua simpul secara berhadapan tanpa ada cabang rute alternatif; seluruh frame merambat pada satu lintasan pipa fisik yang sama.

Detail lengkap: [[KDJK#1.1 Karakteristik dan Taksonomi Layanan Protokol Data Link|baca versi asli]]

---

## 🔴 1.2 Metodologi Pembingkaian Data (Framing Mechanisms)  ·  ⏱ ±6 menit
> [!abstract] Inti (TL;DR)
> Mengubah aliran bit fisik mentah menjadi frame diskret. Empat metode: (1) *Character Count* (rawan desinkronisasi permanen saat hitungan korup), (2) *Character/Byte Stuffing* via `DLE` ganda (`DLE DLE`), (3) *Bit Stuffing HDLC* (sisip `0` pasca lima bit `1`), (4) *PPP XOR Escape* (`0x7D` + XOR `0x20`), dan (5) *GFP ITU-T G.7041* (indikator panjang PLI + cHEC CRC, bebas variasi ukuran).

- **1.2.1 DLE Byte Stuffing (ASCII):**
  - Batas frame: `DLE STX` (awal) dan `DLE ETX` (akhir).
  - Jika pola `DLE` (`0x10`) muncul di data: sisipkan `DLE` ekstra $\implies$ `DLE DLE`. Di penerima, buang satu `DLE`.
- **1.2.2 HDLC Bit Stuffing:**
  - Pola flag: **`01111110` (`0x7E`)**.
  - Pemancar: Setiap melihat lima bit 1 berturut-turut (`11111`), **wajib menyisipkan bit 0**.
  - Penerima: Setelah lima bit 1: jika bit ke-6 adalah `0` $\to$ buang (*destuff*); jika bit ke-6 adalah `1` dan ke-7 adalah `0` $\to$ Flag penutup/pembuka resmi; jika bit ke-6 dan ke-7 bernilai `1` $\to$ Sinyal pembatalan (*abort* / 7 bit '1').
- **1.2.3 PPP Byte Stuffing (XOR Escape):**
  - Pola escape: **`0x7D`**.
  - Jika muncul `0x7E` atau `0x7D` pada data pengguna:
    $$\text{Ganti dengan } 0\text{x}7\text{D} \quad \text{diikuti oleh } (\text{Bita Asli} \oplus 0\text{x}20)$$
    - `0x7E` $\to$ `0x7D 0x5E` (karena $0\text{x}7\text{E} \oplus 0\text{x}20 = 0\text{x}5\text{E}$).
    - `0x7D` $\to$ `0x7D 0x5D` (karena $0\text{x}7\text{D} \oplus 0\text{x}20 = 0\text{x}5\text{D}$).
- **1.2.4 Generic Framing Procedure (GFP / ITU-T G.7041):**
  - Standar transmisi optik SONET/SDH berkecepatan tinggi. Meniadakan inflasi ukuran frame (*no stuffing*).
  - **Core Header (4 B):** PLI (2 B, panjang payload bita) + cHEC (CRC-16 yang memproteksi PLI, sanggup koreksi 1 bit galat).
  - **Mesin 3 Status Sinkronisasi:** *Hunt State* (geser bit cari kecocokan CRC) $\to$ *Pre-sync State* (verifikasi $N$ frame konsisten) $\to$ *Sync State* (status normal ekstraksi payload). Muatan diacak via polinomial $1 + x^{43}$.

> [!important] Aturan Bit Stuffing vs Byte Stuffing
> - HDLC: Deteksi **`11111`** $\implies$ sisipkan **`0`**.
> - PPP: Deteksi **`0x7E` / `0x7D`** $\implies$ ganti **`0x7D`** lalu bita di-XOR **`0x20`**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Aliran bit data berikut akan ditransmisikan menggunakan pembingkaian HDLC: `0111111001111101`. Tunjukkan aliran bit yang sebenarnya meluncur ke saluran fisik setelah proses bit stuffing!
> > [!success]- Jawaban
> > 1. Blok pertama: `011111` (lima bit 1) $\implies$ sisipkan bit 0 $\to$ `011111`**`0`**`10...`  
> > 2. Blok kedua: `...011111` (lima bit 1) $\implies$ sisipkan bit 0 $\to$ `...011111`**`0`**`01`.  
> > Aliran bit hasil stuffing: `011111`**`0`**`10011111`**`0`**`01`.
> 2. Pada transmisi PPP asinkron, sebuah paket IP memuat deretan bita heksadesimal `0x05 0x7E 0x20 0x7D 0x08`. Tunjukkan deretan bita yang dikirimkan setelah proses byte stuffing!
> > [!success]- Jawaban
> > - `0x05` $\to$ `0x05`  
> > - `0x7E` $\to$ `0x7D 0x5E` ($0\text{x}7\text{E} \oplus 0\text{x}20 = 0\text{x}5\text{E}$)  
> > - `0x20` $\to$ `0x20`  
> > - `0x7D` $\to$ `0x7D 0x5D` ($0\text{x}7\text{D} \oplus 0\text{x}20 = 0\text{x}5\text{D}$)  
> > - `0x08` $\to$ `0x08`  
> > Hasil akhir: `0x05 0x7D 0x5E 0x20 0x7D 0x5D 0x08`.

Detail lengkap: [[KDJK#1.2 Metodologi Pembingkaian Data (Framing Mechanisms)|baca versi asli]]

---

## 🔴 1.3 Protokol Point-to-Point (Point-to-Point Protocol / PPP)  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Protokol data link WAN/dial-up/DSL (PPPoE). Tiga komponen: Pembingkaian frame HDLC (`Flag 0x7E, Addr 0xFF, Ctrl 0x03`), LCP (*Link Control Protocol* untuk negosiasi jalur/MTU/otentikasi), dan NCP (*Network Control Protocol*, mis. IPCP untuk alokasi IP dinamis). Otentikasi: PAP (teks polos berbahaya) vs CHAP (tantangan kriptografis hash MD5). Melewati mesin transisi 6 fase.

- **Medan Frame PPP:**
  - `Flag` (`0x7E`): 1 B.
  - `Address` (`0xFF`): 1 B (semua stasiun / broadcast).
  - `Control` (`0x03`): 1 B (*Unnumbered Information* / tanpa nomor urut data link).
  - `Protocol` (1-2 B): `0x0021` (IPv4), `0x8021` (IPCP), `0xC021` (LCP), `0xC023` (PAP), `0xC223` (CHAP).
  - `Payload` (MTU 1500 B) + `FCS` (CRC-16 / CRC-32).
- **Mesin 6 Fase Siklus Hidup PPP:**
  `Dead` (kabel mati) $\to$ `Establish` (LCP negosiasi) $\to$ `Authenticate` (PAP/CHAP) $\to$ `Network` (IPCP konfigurasi IP) $\to$ `Open` (transfer data IP aktif) $\to$ `Terminate` (LCP/modem putus) $\to$ `Dead`.
- **PAP vs CHAP:**
  - **PAP:** Klien kirim username & password teks polos $\to$ server balas ACK/NAK. Rawan sadap (*eavesdropping*).
  - **CHAP:** Server kirim *Challenge (random nonce)* $\to$ Klien hitung hash $\text{MD5}(\text{ID} + \text{Secret} + \text{Nonce})$ $\to$ Klien kirim hasil hash $\to$ Server cocokkan hash mandiri. Kata sandi rahasia tidak pernah meluncur ke jaringan! Tahan serangan *replay*.

> [!important] Otentikasi Kriptografis CHAP
> $$\text{Respons} = \text{MD5}(\text{ID} + \text{Shared Secret} + \text{Random Nonce})$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa protokol otentikasi CHAP jauh lebih aman dibandingkan PAP pada sambungan dial-up atau DSL publik?
> > [!success]- Jawaban
> > Karena CHAP tidak pernah mengirimkan kata sandi melintasi jaringan. Server hanya mengirim angka acak (*nonce*) dan klien membalas dengan tanda tangan hash MD5 satu arah. Penyadap yang merekam lalu lintas tidak dapat merekonstruksi kata sandi asli maupun menggunakan rekaman tersebut untuk login ulang (*replay attacks*).
> 2. Sebutkan protokol PPP yang bertugas menegosiasikan parameter lapisan tautan fisik (seperti MTU) dan protokol yang bertugas menetapkan alamat IP dinamis ke komputer pengguna!
> > [!success]- Jawaban
> > Parameter lapisan tautan fisik dinegosiasikan oleh **LCP (*Link Control Protocol*)**, sedangkan penetapan alamat IP dinamis dikonfigurasi oleh **IPCP (*Internet Protocol Control Protocol*)** yang merupakan bagian dari keluarga NCP.

Detail lengkap: [[KDJK#1.3 Protokol Point-to-Point (Point-to-Point Protocol / PPP)|baca versi asli]]

---

## 🔴 1.4 Protokol High-Level Data Link Control (HDLC)  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Standar ISO data link berorientasi bit. Dua mode transfer: NRM (primer-sekunder terpusat via polling) dan ABM (titik-ke-titik seimbang dupleks penuh mandiri). Memiliki 3 kategori frame berbasis **Medan Kontrol**: I-Frame (data + ACK), S-Frame (supervisi: RR, REJ, RNR, SREJ), dan U-Frame (manajemen: SABM, UA, DISC).

- **Mode Transfer:**
  - **NRM (*Normal Response Mode*):** Primer pegang kendali penuh, stasiun sekunder hanya boleh kirim data jika di-poll ($P=1$).
  - **ABM (*Asynchronous Balanced Mode*):** Kedua simpul setara (*combined station*), transmisi dupleks penuh tanpa polling. Mode standar router.
- **Anatomi Medan Kontrol (Control Field):**
  - **I-Frame (Bit 1 = `0`):** Format `0 | N(S) | P/F | N(R)`. Membawa paket pengguna dan pigybacked ACK $N(R)$ (mengonfirmasi frame hingga $N(R)-1$).
  - **S-Frame (Bit 1–2 = `10`):** Format `10 | SS | P/F | N(R)`. Tanpa data muatan.
    - $SS = 00$ $\implies$ **RR (*Receive Ready*)**: ACK positif saat tidak ada data balik.
    - $SS = 01$ $\implies$ **REJ (*Reject*)**: NAK Go-Back-N (minta ulang mulai frame $N(R)$).
    - $SS = 10$ $\implies$ **RNR (*Receive Not Ready*)**: ACK positif sekaligus setop transmisi pengirim (buffer penuh / kendali aliran).
    - $SS = 11$ $\implies$ **SREJ (*Selective Reject*)**: NAK Selective Repeat (minta ulang hanya frame $N(R)$).
  - **U-Frame (Bit 1–2 = `11`):** Format `11 | M | P/F | M`. Tanpa nomor urut.
    - `SABM` (*Set Asynchronous Balanced Mode*): Perintah inisiasi koneksi ABM.
    - `UA` (*Unnumbered Acknowledgment*): Konfirmasi penerimaan perintah U-frame.
    - `DISC` (*Disconnect*): Permintaan pemutusan koneksi.

> [!important] Ringkasan Kode S-Frame HDLC
> - **RR** ($SS=00$): Lanjut kirim.
> - **REJ** ($SS=01$): Galat! Mundur ke $N(R)$ (Go-Back-N).
> - **RNR** ($SS=10$): Henti! Buffer penuh (Flow Control).
> - **SREJ** ($SS=11$): Kirim ulang hanya frame $N(R)$ (Selective Repeat).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika stasiun penerima HDLC mengirimkan frame supervisi dengan kode `RNR, N(R) = 4`, apa artinya bagi stasiun pengirim?
> > [!success]- Jawaban
> > Artinya frame nomor urut 0, 1, 2, dan 3 telah diterima dengan sukses (konfirmasi hingga $N(R)-1$), namun buffer penerima saat ini penuh (*Receive Not Ready*), sehingga pemancar wajib menghentikan pengiriman frame informasi baru hingga menerima sinyal `RR`.
> 2. Apa perbedaan respons pemancar ketika menerima sinyal supervisi `REJ 3` dibandingkan `SREJ 3`?
> > [!success]- Jawaban
> > Pada `REJ 3` (Go-Back-N), pemancar dipaksa memancarkan ulang frame 3 dan seluruh frame setelahnya yang telah dikirim. Pada `SREJ 3` (Selective Repeat), pemancar hanya memancarkan ulang frame 3 saja.

Detail lengkap: [[KDJK#1.4 Protokol Kendali Tautan Data Tingkat Tinggi (High-Level Data Link Control / HDLC)|baca versi asli]]

---

## 🟡 2.1 Hakikat Multiplexing Statistik (Link Sharing)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Trafik data komputer bersifat sangat meletup-letup (*bursty*). Saluran khusus (*dedicated lines*) boros biaya dan utilisasi sangat rendah. Saluran bersama (*shared lines*) mengonsolidasikan trafik via multiplexing statistik: efisiensi melonjak mendekati $100\%$, namun dibayar dengan penundaan antrean (*delay for efficiency tradeoff*).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa konsekuensi teknis tak terhindarkan yang harus dibayar ketika sebuah jaringan beralih dari saluran sewaan khusus (dedicated lines) ke saluran multiplexing statistik bersama?
> > [!success]- Jawaban
> > Paket-paket data harus mengalami penundaan antrean (*queuing delay*) di penyangga saat beberapa pengguna mengirimkan data secara simultan ke saluran keluaran yang sama.

Detail lengkap: [[KDJK#2.1 Hakikat Multiplexing Statistik dan Komparasi Saluran Khusus vs Saluran Bersama|baca versi asli]]

---

## 🟢 2.2 Penyanggaan Inheren pada Sakelar Paket  ·  ⏱ ±1 menit
> [!abstract] Inti (TL;DR)
> Setiap router/switch paket adalah konsentrator statistik. Jika dua paket dari input berbeda menuju port output yang sama secara bersamaan (*output port contention*), sakelar menyelesaikan konflik dengan menampung paket di *output buffer* (antrean).

Detail lengkap: [[KDJK#2.2 Penyanggaan Inheren pada Arsitektur Sakelar Paket|baca versi asli]]

---

## 🔴 2.3 Pemodelan Sistem Antrean dan Dekomposisi Penundaan  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Total waktu tunda paket ($T$) dipecah menjadi dua komponen: Waktu Tunggu Antrean ($W$) dan Waktu Layanan Transmisi ($X = L/R$).

> [!important] Rumus Dekomposisi Penundaan
> $$T = W + X = W + \frac{L}{R}$$
> - $W$: Waktu tunggu di buffer hingga bit pertama mulai dipancarkan.
> - $X$: Waktu transmisi bit-bit paket melintasi kabel keluaran ($X = L/R$).
> - Jumlah paket di sistem $N(t)$ berfluktuasi secara dinamis.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah router mentransmisikan paket berukuran $L = 1500\text{ bita}$ ke saluran keluaran $R = 10\text{ Mbps}$. Jika paket tersebut mengantre di buffer selama $1.2\text{ ms}$, berapakah total waktu tunda paket tersebut di dalam router?
> > [!success]- Jawaban
> > 1. Waktu layanan: $X = \frac{L}{R} = \frac{1500 \times 8\text{ bit}}{10 \times 10^6\text{ bps}} = \frac{12{,}000}{10^7} = 1.2\text{ ms}$.  
> > 2. Total tunda: $T = W + X = 1.2\text{ ms} + 1.2\text{ ms} = 2.4\text{ ms}$.
> 2. Dari kedua komponen $W$ dan $X$, manakah yang nilainya tetap deterministik untuk panjang paket tertentu dan manakah yang berfluktuasi stokastik?
> > [!success]- Jawaban
> > Waktu layanan $X$ bernilai deterministik ($L/R$), sedangkan waktu tunggu $W$ berfluktuasi secara stokastik bergantung pada kepadatan antrean paket lain di penyangga.

Detail lengkap: [[KDJK#2.3 Pemodelan Sistem Antrean Multiplexer dan Dekomposisi Komponen Penundaan|baca versi asli]]

---

## 🟡 2.4 Karakteristik Statistik Paket Internet Nyata (CAIDA)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Pengukuran empiris CAIDA membuktikan profil ukuran paket Internet bersifat **Bimodal**: $\approx 40\%$ paket berukuran minimal **$40\text{ bita}$** (TCP ACK/SYN/FIN murni) dan $\approx 15\%$ berukuran maksimal **$1500\text{ bita}$** (MTU Ethernet). Rata-rata ukuran paket $\approx 413\text{ bita}$ dengan standar deviasi besar $509\text{ bita}$. Lebih dari $85\%$ lalu lintas didominasi protokol TCP.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa pengukuran empiris paket Internet menunjukkan lonjakan tajam sebesar 40% pada paket berukuran tepat 40 bita?
> > [!success]- Jawaban
> > Karena 40 bita adalah ukuran segmen kendali TCP murni tanpa muatan data (terdiri dari 20 bita header IP ditambah 20 bita header TCP), seperti paket TCP ACK, TCP SYN, dan TCP FIN yang membanjiri komunikasi dua arah Internet.

Detail lengkap: [[KDJK#2.4 Karakteristik Statistik Paket Internet Nyata (Pengukuran Empiris CAIDA)|baca versi asli]]

---

## 🔴 2.5 Teori Antrean Matematika untuk Jaringan Komunikasi Data  ·  ⏱ ±6 menit
> [!abstract] Inti (TL;DR)
> Kedatangan paket Poisson ($\lambda$), layanan eksponensial ($\mu = R/E[L]$), intensitas beban $\rho = \lambda/\mu$. Antrean terbatas $M/M/1/K$ memiliki titik tekuk kritis (*knee*) pada $\rho \ge 0.70$ (delay dan paket drop melonjak). Antrean tak terbatas $M/M/1$ stabil jika $\rho < 1$, dengan delay total $E[T] = \frac{1}{\mu(1-\rho)}$. Antrean paket deterministik $M/D/1$ memotong waktu tunggu antrean tepat $50\%$ dibanding $M/M/1$.

- **Parameter Beban / Utilisasi Saluran ($\rho$):**
  $$\rho = \frac{\lambda}{\mu} = \lambda \cdot E[X] \quad (\text{Syarat stabil: } \rho < 1)$$
- **Antrean Kapasitas Terbatas $M/M/1/K$:**
  $$P_{\text{loss}} = P_K = \frac{(1 - \rho)\rho^K}{1 - \rho^{K+1}}$$
  - **Aturan Praktisi Jaringan:** Beban operasi router wajib dijaga di bawah ambang batas **$\rho \le 0.70$ ($70\%$)** untuk mencegah lonjakan latensi eksponensial dan pembuangan paket (*buffer overflow*).
- **Antrean Buffer Tak Terbatas $M/M/1$:**
  $$E[T_M] = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu} \left[ \frac{\rho}{1 - \rho} + 1 \right]$$
  - Rata-rata waktu tunggu antrean: $E[W_M] = \frac{\rho}{\mu(1 - \rho)}$.
  - Rata-rata jumlah paket di sistem (Hukum Little $E[N] = \lambda E[T]$): $E[N] = \frac{\rho}{1 - \rho}$.
- **Komparasi $M/M/1$ vs $M/D/1$ (Teorema Pemotongan Delay $50\%$):**
  $$E[W_D] = \frac{1}{2} E[W_M] = \frac{\rho}{2\mu(1 - \rho)}$$
  $$E[T_D] = \frac{1}{\mu} \left[ \frac{\rho}{2(1 - \rho)} + 1 \right]$$
  - Panjang paket deterministik/konstan mengeliminasi separuh variabilitas antrean, memotong waktu tunggu antrean tepat $50\%$!

> [!important] Rumus Kunci Antrean
> - $M/M/1$: $E[T] = \frac{1}{\mu(1 - \rho)}$
> - $M/D/1$: $E[W_D] = \frac{1}{2} E[W_M]$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah router melayani kedatangan paket Poisson dengan laju rata-rata $\lambda = 800\text{ paket/detik}$. Laju pelayanan rata-rata saluran transmisi adalah $\mu = 1000\text{ paket/detik}$ (berdistribusi eksponensial). Hitunglah nilai beban saluran ($\rho$) dan rata-rata penundaan total sebuah paket di router ($E[T_M]$)!
> > [!success]- Jawaban
> > 1. Beban saluran: $\rho = \frac{\lambda}{\mu} = \frac{800}{1000} = \mathbf{0.8\ (80\%)}$.  
> > 2. Rata-rata penundaan total:  
> >    $$E[T_M] = \frac{1}{\mu(1 - \rho)} = \frac{1}{1000(1 - 0.8)} = \frac{1}{1000 \times 0.2} = \frac{1}{200} = 0.005\text{ detik} = \mathbf{5\text{ ms}}.$$
> 2. Jika paket pada router soal nomor 1 di atas diubah menjadi ukuran konstan deterministik ($M/D/1$) dengan $\lambda$ dan $\mu$ yang sama, hitunglah waktu tunggu antrean ($E[W_D]$) dan waktu tunda totalnya ($E[T_D]$)!
> > [!success]- Jawaban
> > 1. Waktu layanan: $E[X] = \frac{1}{\mu} = \frac{1}{1000} = 1\text{ ms}$.  
> > 2. Waktu tunggu pada $M/M/1$: $E[W_M] = E[T_M] - E[X] = 5\text{ ms} - 1\text{ ms} = 4\text{ ms}$.  
> > 3. Waktu tunggu pada $M/D/1$: $E[W_D] = \frac{1}{2} E[W_M] = \frac{1}{2}(4\text{ ms}) = \mathbf{2\text{ ms}}$.  
> > 4. Waktu tunda total $M/D/1$: $E[T_D] = E[W_D] + E[X] = 2\text{ ms} + 1\text{ ms} = \mathbf{3\text{ ms}}$ (turun dari 5 ms menjadi 3 ms!).

Detail lengkap: [[KDJK#2.5 Teori Antrean Matematika untuk Jaringan Komunikasi Data|baca versi asli]]

---

## 🟡 2.6 Efek Keunggulan Skala dalam Agregasi Lebar Pita  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Menggabungkan banyak aliran trafik ke dalam satu pipa saluran yang $N$ kali lebih lebar memangkas rata-rata penundaan paket tepat sebesar **faktor $N$ kali lipat** pada beban utilisasi saluran yang sama ($\rho$ sama), sekaligus membuat sistem jauh lebih tahan terhadap lonjakan semburan trafik sesaat.

- Saluran $100\text{ kbps}$ ($\rho=0.75$) menghasilkan delay $E[T] = 0.4\text{ detik}$.
- Saluran agregasi $10\text{ Mbps}$ ($100\times$ lebih cepat, $\rho=0.75$) menghasilkan delay $E[T] = 0.004\text{ detik}$ ($100\times$ lebih singkat!).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa operator telekomunikasi lebih memilih menggelar satu link transmisi berkapasitas 10 Gbps daripada sepuluh link terpisah berkapasitas 1 Gbps untuk melayani pelanggan yang sama?
> > [!success]- Jawaban
> > Berdasarkan prinsip *economy of scale*, satu pipa 10 Gbps memangkas waktu tunda paket hingga sepersepuluh kali lipat pada utilisasi yang sama, serta mampu menyerap lonjakan semburan trafik secara jauh lebih fleksibel tanpa risiko antrean lokal macet.

Detail lengkap: [[KDJK#2.6 Efek Keunggulan Skala dalam Agregasi Lebar Pita (Economy of Scale)|baca versi asli]]

---

## 🔴 2.7 Dampak Beban Overhead Tajuk terhadap Goodput Maksimum  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Laju data payload murni di luar beban header disebut **Goodput**. Pada header TCP/IP (40 bita), paket kecil ($L=200\text{ B}$) membuang $20\%$ kapasitas saluran ($\text{Goodput} \le 51.2\text{ kbps}$ pada link $64\text{ kbps}$), sedangkan paket besar ($L=1200\text{ B}$) mencapai goodput $61.8\text{ kbps}$ ($96.7\%$).

> [!important] Rumus Batas Goodput Maksimum
> $$\text{Goodput Maksimum} = \left(1 - \frac{\text{Panjang Header}}{\text{Panjang Total Paket}}\right) \times R = \left(1 - \frac{40}{L}\right) \times R$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah saluran berkecepatan $R = 100\text{ Mbps}$ mentransmisikan paket-paket dengan panjang total $L = 200\text{ bita}$ yang memuat overhead header protokol sebesar $40\text{ bita}$. Berapakah goodput maksimum teoretis yang dapat dinikmati oleh aplikasi?
> > [!success]- Jawaban
> > $\text{Goodput Maksimum} = \left(1 - \frac{40}{200}\right) \times 100\text{ Mbps} = (1 - 0.20) \times 100\text{ Mbps} = \mathbf{80\text{ Mbps}}$. (Sebesar 20 Mbps terbuang murni untuk overhead header!).
> 2. Jika paket diperbesar menjadi $L = 1000\text{ bita}$, berapakah persentase peningkatan goodput yang didapatkan?
> > [!success]- Jawaban
> > Pada $L = 1000\text{ bita}$, Goodput $= (1 - 40/1000) \times 100 = 96\text{ Mbps}$. Goodput meningkat dari 80 Mbps menjadi 96 Mbps (peningkatan efisiensi sebesar $16\text{ Mbps}$ atau $+20\%$).

Detail lengkap: [[KDJK#2.7 Dampak Beban Overhead Tajuk terhadap Goodput Maksimum Efektif|baca versi asli]]

---

## 🔴 2.8 Burst Multiplexing dan Interpolasi Suara Digital (DSI)  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Percakapan manusia hening $60\%$ dari waktu ($p < 0.40$). DSI memanfaatkan keheningan ini untuk melayani $n$ panggilan di atas $m$ saluran trunk ($m < n$) tanpa buffer antrean. Kelebihan pembicara aktif ($k > m$) memicu pemotongan suara (*speech loss*). Standar telco menetapkan batas toleransi $\text{Speech Loss} \le 1\%$, menghasilkan pelipatgandaan kapasitas trunk (*Gain* $\approx 2\times$).

- **Formula Binomial Kehilangan Suara (*Fractional Speech Loss*):**
  $$\text{Fractional Speech Loss} = \frac{\sum_{k=m+1}^n (k - m) \binom{n}{k} p^k (1 - p)^{n-k}}{n \cdot p} \le 0.01$$
- **Hasil Operasional DSI ($p = 0.4$, Speech Loss $\le 1\%$):**
  - $n = 24$ panggilan hanya butuh $m = 13$ trunk $\implies \text{Gain} = 1.85$, Utilisasi $= 74\%$.
  - $n = 48$ panggilan hanya butuh $m = 23$ trunk $\implies \text{Gain} = 2.09$, Utilisasi $= 83\%$.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa sistem Digital Speech Interpolation (DSI) dioperasikan tanpa penyangga antrean (no buffering)?
> > [!success]- Jawaban
> > Karena percakapan suara interaktif real-time tidak dapat mentolerir penundaan buffer. Jika semburan suara aktif ditahan di antrean, waktu tunda interaktif akan terlampaui. Oleh karena itu, semburan suara yang tidak kebagian trunk fisik terpaksa dipotong (*speech clipping*) dengan batas aman $\le 1\%$.
> 2. Apa yang dimaksud dengan parameter Multiplexing Gain ($n/m$) pada sistem DSI?
> > [!success]- Jawaban
> > Rasio antara jumlah sambungan panggilan suara yang sanggup dilayani ($n$) terhadap jumlah saluran trunk fisik transmisi yang disediakan ($m$). Nilai Gain $\approx 2$ berarti sistem mampu melayani dua kali lipat jumlah panggilan pada infrastruktur kabel yang sama.

Detail lengkap: [[KDJK#2.8 Burst Multiplexing dan Interpolasi Percakapan Suara Digital (DSI)|baca versi asli]]

---

## 🟡 2.9 Pensaklaran Paket Suara (VoIP)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> VoIP menerapkan *Silence Suppression* (hanya kirim paket saat bicara). Penundaan terdiri dari *Packetization Delay* (mis. $20\text{ ms}$ untuk 160 sampel PCM $8\text{ kHz}$) dan *Jitter Delay* antrean jaringan. Playout buffer adaptif di penerima merekonstruksi aliran suara seragam.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Berapakah packetization delay yang dihasilkan jika sebuah codec suara VoIP mengumpulkan 160 sampel suara PCM 8 kHz ke dalam satu paket suara?
> > [!success]- Jawaban
> > Frekuensi cuplik $8\text{ kHz} \implies$ interval per sampel $= \frac{1}{8000\text{ Hz}} = 0.125\text{ ms} = 125\ \mu\text{s}$.  
> > Latensi pembentukan paket $= 160 \times 0.125\text{ ms} = \mathbf{20\text{ ms}}$.

Detail lengkap: [[KDJK#2.9 Pensaklaran Paket Suara (Voice over Packet Networks / VoIP)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 7

> [!question]- 1. Pada pembingkaian HDLC, jika pemancar mendeteksi aliran data `111111`, tindakan apakah yang wajib dilakukan oleh rangkaian keras pemancar?
> A. Mengirimkan pola flag penutup `01111110`  
> B. Menyisipkan bit 0 tepat setelah bit 1 kelima  
> C. Membuang bit 1 keenam  
> D. Membatalkan frame seketika  
> > [!success]- Jawaban: B
> > Aturan bit stuffing HDLC menyatakan bahwa setiap kali pemancar mendeteksi lima bit 1 berturut-turut (`11111`), pemancar secara otomatis wajib menyisipkan satu bit 0 ekstra tepat setelah bit 1 kelima.

> [!question]- 2. Jika muatan data paket PPP asinkron memuat bita heksadesimal `0x7E`, bita apakah yang akan dikirimkan pada saluran transmisi setelah proses byte stuffing?
> A. `0x7E 0x7E`  
> B. `0x7D 0x20`  
> C. `0x7D 0x5E`  
> D. `0x7E 0x5E`  
> > [!success]- Jawaban: C
> > Bita `0x7E` digantikan oleh karakter pelolosan `0x7D` diikuti oleh hasil XOR $0\text{x}7\text{E} \oplus 0\text{x}20 = \mathbf{0\text{x}5\text{E}}$, menghasilkan pasangan `0x7D 0x5E`.

> [!question]- 3. Frame supervisi (S-frame) HDLC dengan kode fungsi SS = 10 merepresentasikan perintah:
> A. Receive Ready (RR)  
> B. REJECT (REJ)  
> C. Receive Not Ready (RNR)  
> D. Selective REJECT (SREJ)  
> > [!success]- Jawaban: C
> > $SS = 10$ adalah frame RNR (*Receive Not Ready*), yang mengonfirmasi penerimaan frame hingga $N(R)-1$ sekaligus meminta penghentian sementara transmisi I-frame baru akibat luapan buffer penerima.

> [!question]- 4. Pada model antrean multiplexer buffer tak terbatas M/M/1, berapakah rata-rata waktu tunda total paket di sistem ($E[T]$) jika laju kedatangan $\lambda = 700\text{ pkt/s}$ dan laju layanan $\mu = 1000\text{ pkt/s}$?
> > [!success]- Jawaban
> > Beban saluran $\rho = \frac{700}{1000} = 0.7$.  
> > $E[T] = \frac{1}{\mu(1 - \rho)} = \frac{1}{1000(1 - 0.7)} = \frac{1}{300}\text{ detik} \approx \mathbf{3.33\text{ ms}}$.

> [!question]- 5. Berdasarkan teorema variabilitas antrean, berapa persen penurunan waktu tunggu antrean yang dicapai jika ukuran paket jaringan diubah dari distribusi eksponensial (M/M/1) menjadi ukuran deterministik konstan (M/D/1)?
> > [!success]- Jawaban
> > Waktu tunggu antrean terpotong tepat sebesar **$50\%$ ($\frac{1}{2}$)**, karena $E[W_D] = \frac{1}{2} E[W_M]$.

---

## ✅ Checklist Pemahaman Pertemuan 7
- [ ] Menguasai algoritma bit stuffing HDLC (sisip `0` setelah lima `1`) dan destuffing penerima.
- [ ] Menguasai byte stuffing PPP berbasis XOR escape (`0x7D` + XOR `0x20`).
- [ ] Memahami Generic Framing Procedure (GFP ITU-T G.7041): PLI, cHEC, dan mesin 3 status (*Hunt, Pre-sync, Sync*).
- [ ] Memahami arsitektur PPP (LCP, NCP/IPCP, 6 fase siklus hidup) dan otentikasi PAP vs CHAP MD5.
- [ ] Menguasai struktur frame HDLC dan ketiga kategorinya: I-Frame, S-Frame (RR, REJ, RNR, SREJ), dan U-Frame (SABM, UA, DISC).
- [ ] Memahami perbedaan mode operasi HDLC NRM (polling) dan ABM (full-duplex).
- [ ] Menguasai dekomposisi penundaan multiplexer: $T = W + X$.
- [ ] Mengenal profil bimodal ukuran paket Internet hasil pengukuran empiris CAIDA ($40\text{ B}$ vs $1500\text{ B}$).
- [ ] Menguasai rumus antrean $M/M/1$ ($E[T] = \frac{1}{\mu(1-\rho)}$) dan $M/D/1$ (teorema pemotongan delay $50\%$).
- [ ] Memahami efek *economy of scale* pada agregasi bandwidth dan batasan *Goodput* akibat overhead header.
- [ ] Menguasai konsep Digital Speech Interpolation (DSI): keheningan percakapan manusia, formula binomial kehilangan suara, dan keuntungan multiplexing gain.
