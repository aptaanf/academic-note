---
title: "SKS P1: Pengantar Layanan & Jaringan Komunikasi"
course: "KDJK"
tags:
  - course/kdjk
  - type/sks
  - semester-5
---

# ⚡ SKS P1: Pengantar Layanan & Jaringan Komunikasi

> [!info] Peta Kilat Pertemuan 1
> Modul ini membedah fondasi telekomunikasi: diawali dengan pemisahan **layanan vs aplikasi** serta **peralatan vs fasilitas**, berlanjut ke krisis topologi $N^2$ yang melahirkan **sentral telepon** dan hierarki jaringan. Selanjutnya dipelajari digitalisasi suara melalui **PCM (64 kbps)** dan **TDM T-1 (1.544 Mbps)**, sebelum beralih ke revolusi **Packet Switching ARPANET** yang mengungguli message switching via paralelisasi transmisi (*pipelining*). Modul ditutup dengan LAN **Ethernet CSMA/CD**, tumpukan **TCP/IP vs UDP**, serta hukum ekonomi **Moore** dan **Metcalfe**.
> ⏱ **Estimasi waktu baca total:** ±20 menit.

> [!important] 10 Hal Wajib Hafal Pertemuan 1
> 1. **Taksonomi 4 Kategori Jaringan:** Circuit-switch (PSTN), Virtual-circuit switch (X.25, Frame Relay, ATM), Packet datagram switch (IP), Broadcast (Ethernet, Wi-Fi, Token Ring, FDDI).
> 2. **Krisis Topologi Full-Mesh:** Jumlah link kabel $L = \frac{N(N-1)}{2} = \mathcal{O}(N^2)$. Sentral telepon memangkasnya menjadi $\mathcal{O}(N)$.
> 3. **PCM Suara Standar Telepon (DS0):** $B = 4\text{ kHz} \implies f_s = 2B = 8000\text{ sampel/s}$. Kuantisasi $8\text{ bit} \implies R = 8000 \times 8 = \mathbf{64\text{ kbps}}$.
> 4. **Standar T-1 Carrier (TDM):** 24 kanal suara $\times 8\text{ bit} + 1\text{ bit framing} = 193\text{ bit/frame}$. Laju data $= 193 \times 8000 = \mathbf{1.544\text{ Mbps}}$ (Durasi frame $= 125\ \mu\text{s}$).
> 5. **Reduksi Latensi Packet Switching (*Pipelining*):** $D_{\text{packet}} = (H + P - 1) \frac{M}{P \cdot R} \ll D_{\text{message}} = H \frac{M}{R}$.
> 6. **Tiga Pilar Kontrol ARPANET:** Error Control (*hop-by-hop*), Congestion Control (*switch-to-switch*), Flow Control (*host-to-host end-to-end*).
> 7. **Ethernet CSMA/CD:** *Carrier Sense* (dengar sebelum bicara), *Collision Detection* (dengar selagi bicara), jika tabrakan pancarkan sinyal *jamming* lalu jalankan *Binary Exponential Backoff* $[0, 2^k - 1]$.
> 8. **Karakteristik Protokol IP:** *Connectionless*, *unreliable*, *best-effort* (tidak ada retransmisi di lapis IP).
> 9. **TCP vs UDP:** TCP = *connection-oriented, reliable byte stream, full-duplex, congestion control*. UDP = *connectionless, best-effort datagram, minimal overhead, low latency*.
> 10. **Hukum Metcalfe:** Nilai ekonomi jaringan sebanding kuadrat jumlah penggunanya: $V \propto N^2$ (atau $k \cdot N(N-1)$).

---

## 🟡 1.1 Hakikat Jaringan Komunikasi: Peralatan vs Fasilitas  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Jaringan adalah sistem penyedia **layanan pertukaran informasi** yang diabstraksikan sebagai awan (*cloud*). Komponen fisiknya terbagi kaku menjadi **peralatan** (pemroses aktif) dan **fasilitas** (media pasif).

- **Peralatan Jaringan (*Network Equipment*):** Komponen aktif yang memproses, menyaring, dan mengalihkan data: Router, Switch, Multiplexer, Modem, dan Server.
- **Fasilitas Transmisi (*Transmission Facilities*):** Media fisik perambatan sinyal dan infrastruktur sipil: Kabel tembaga (*twisted pair*), kabel koaksial, serat optik, menara gelombang mikro, tiang kabel, dan selongsong bawah tanah (*ducts*).

> [!question]- Cek Pemahaman
> 1. Mengapa router dikategorikan sebagai *equipment*, sedangkan selongsong kabel bawah tanah (*duct*) adalah *facility*?
> > [!success]- Jawaban
> > Router melakukan pemrosesan data aktif (membaca header, kalkulasi rute), sedangkan *duct* adalah infrastruktur pasif pelindung media rambat fisik.

Detail lengkap: [[KDJK#1.1 Hakikat Jaringan Komunikasi: Definisi Formal, Peralatan, dan Fasilitas|baca versi asli]]

---

## 🟡 1.2 Dikotomi: Layanan (Services) vs Aplikasi (Applications)  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> **Layanan** adalah kapabilitas transfer data tingkat rendah dari infrastruktur bawah; **Aplikasi** adalah perangkat lunak tingkat atas yang berinteraksi dengan pengguna.

- **Layanan (*Services*):** Fungsi transfer data dasar di lapisan bawah (*underlying network*), misal: *reliable byte stream* atau *best-effort datagram*.
- **Aplikasi (*Applications*):** Program tingkat tinggi pengguna yang memanfaatkan layanan tersebut (Web, Email, Video Conference).
- *Modularitas:* Satu aplikasi dapat menggabungkan beberapa layanan (misal: Web memakai DNS via UDP dan transfer HTML via TCP).

> [!question]- Cek Pemahaman
> 1. Sebutkan relasi antara aplikasi Web Browser dan layanan Reliable Byte Stream!
> > [!success]- Jawaban
> > Web Browser adalah aplikasi tingkat atas pengguna; Reliable Byte Stream adalah layanan transfer andal (TCP) di lapisan bawah yang menjamin kode HTML tiba utuh tanpa cacat.

Detail lengkap: [[KDJK#1.2 Dikotomi Fundamental: Layanan Komunikasi (Services) vs Aplikasi Jaringan (Applications)|baca versi asli]]

---

## 🔴 1.3 Taksonomi Layanan Dasar Komunikasi  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Seluruh teknologi komunikasi dibagi menjadi 4 kategori: **Circuit-switch** (sirkuit fisik), **Virtual-circuit switch** (paket berorientasi koneksi), **Packet datagram switch** (paket nirkoneksi), dan **Broadcast** (media bersama).

| Kategori Jaringan | Karakteristik Utama | Contoh Teknologi (Wajib Hafal!) |
| :--- | :--- | :--- |
| **Circuit-Switch** | Sirkuit fisik terdedikasi, ada fase setup, bandwidth terjamin eksklusif | **PSTN** (Jaringan Telepon Konvensional) |
| **Virtual-Circuit Switch** | Berorientasi koneksi, paket mengikuti jalur virtual bernomor/label | **X.25**, **Frame Relay** (DLCI), **ATM** (VPI/VCI) |
| **Packet Datagram Switch** | Nirkoneksi (*connectionless*), paket mandiri, rute independen, *best-effort* | **IP (Internet Protocol)** |
| **Broadcast (Shared Medium)**| Satu media fisik bersama, satu transmisi disiarkan ke semua node | **Ethernet (802.3)**, **Wi-Fi (802.11)**, **Token Ring (802.5)**, **FDDI** |

> [!warning] Jebakan & Sering Tertukar
> - ATM dan Frame Relay adalah *packet switching*, tetapi masuk kategori **Virtual-Circuit**, BUKAN Datagram!
> - Ethernet dan Wi-Fi adalah kategori **Broadcast**, bukan Datagram switch (meski keduanya membawa paket IP).

> [!tip] Jembatan Keledai
> *(Bantuan mengingat, bukan dari catatan)*
> **Ci-Vi-Da-Bro:** **Ci**rcuit (telepon), **Vi**rtual-circuit (X.25/ATM/FR), **Da**tagram (IP), **Bro**adcast (LAN/Wi-Fi).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Masuk ke kategori manakah ATM dan Ethernet? Jelaskan perbedaannya!
> > [!success]- Jawaban
> > ATM adalah **Virtual-circuit switch** (paket berorientasi koneksi dengan label VCI/VPI), sedangkan Ethernet adalah **Broadcast** (node berbagi media transmisi bersama di mana frame disiarkan ke semua host).
> 2. Mengapa protokol IP disebut sebagai paket datagram?
> > [!success]- Jawaban
> > Karena setiap paket IP membawa alamat tujuan lengkap, ditangani secara independen tanpa pembentukan sirkuit virtual sebelumnya (*connectionless*).

Detail lengkap: [[KDJK#1.3 Taksonomi Layanan Dasar Komunikasi|baca versi asli]]

---

## 🟡 1.4 Arsitektur Komputasi: Client-Server vs Peer-to-Peer  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> **Client-Server** memusatkan beban pada server (rentan SPoF/bottleneck); **P2P** membentuk *transient overlay* di mana setiap node menjadi konsumen sekaligus penyedia (*servent*).

- **Client-Server:** Server melayani banyak klien pasif. Kelemahan: *Single Point of Failure* (SPoF) dan membiarkan daya komputasi klien menganggur.
- **P2P (*Peer-to-Peer*):** Memanfaatkan kapasitas *idle* di tepi jaringan. Membentuk **jaringan hamparan (*transient overlay*)** di atas IP. Contoh: BitTorrent, Skype awal, SETI@home.

> [!question]- Cek Pemahaman
> 1. Apa keunggulan utama P2P dibandingkan Client-Server saat mendistribusikan berkas berukuran gigabyte ke jutaan pengguna?
> > [!success]- Jawaban
> > Bandwidth unggah diagregasikan dari jutaan node klien; semakin banyak pengunduh, semakin besar kapasitas total jaringan (skalabilitas tinggi).

Detail lengkap: [[KDJK#1.4 Arsitektur Komputasi: Client-Server vs Peer-to-Peer (P2P) Overlay Networks|baca versi asli]]

---

## 🟡 2.1 Dekonstruksi Komponen Inti: Switch dan Multiplexer  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> **Switch** mengelola titik temu multi-arah via *routing* dan *forwarding*; **Multiplexer** mengonsentrasikan banyak kanal lambat ke satu pipa cepat (*trunk*).

- **Switch:**
  - *Routing:* Kalkulasi algoritmis menentukan port keluar.
  - *Forwarding:* Pemindahan fisik blok data/sinyal dari inlet ke outlet.
- **Multiplexer (Mux):** Menggabungkan banyak sinyal ke saluran batang utama (**Trunk**). Demux memisahkan kembali di sisi penerima.

Detail lengkap: [[KDJK#2.1 Dekonstruksi Komponen Inti: Switch dan Multiplexer|baca versi asli]]

---

## 🟡 2.2 Topologi Jaringan Hierarkis  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Jaringan dibagi menjadi 3 tingkatan: **Access** (kabel lokal pelanggan), **Metropolitan / MAN** (interkoneksi sentral dalam kota via Tandem Switch / Ring), dan **National Backbone / WAN** (serat optik kapasitas raksasa antar-kota via Toll Switch).

Detail lengkap: [[KDJK#2.2 Topologi Jaringan Hierarkis: Jaringan Metropolitan dan Jaringan Nasional|baca versi asli]]

---

## 🔴 2.3 Enam Fungsi Esensial Jaringan Komunikasi  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Enam fungsi mutlak yang wajib ada agar komunikasi jarak jauh berhasil: antarmuka akses, pensinyalan, pensaklaran, penggandaan, transmisi sinyal, dan kendali kesalahan/aliran.

1. **User Access Interface:** Adaptasi sinyal fisik & logis terminal pengguna ke titik *ingress*.
2. **Signaling (Pensinyalan):** Pesan kontrol untuk pembentukan sesi (*call setup, monitoring, teardown*).
3. **Switching (Pensaklaran):** Pengalihan sirkuit atau penerusan paket dari inlet ke outlet.
4. **Multiplexing:** Penggabungan banyak saluran ke satu media transmisi bersama (TDM/FDM/WDM).
5. **Signal Transmission:** Perambatan gelombang fisik melintasi media (amplifikasi & regenerasi).
6. **Error & Flow Control:** Deteksi bit rusak (CRC), retransmisi, dan regulasi laju agar buffer tidak meluap.

> [!question]- Cek Pemahaman
> 1. Apa perbedaan peran antara fungsi *Signaling* dan *Switching*?
> > [!success]- Jawaban
> > *Signaling* adalah pertukaran pesan kontrol untuk merencanakan dan memesan jalur koneksi; *Switching* adalah tindakan eksekusi pemindahan data/koneksi fisik antar-port.
> 2. Mengapa *Flow Control* dibutuhkan meskipun jaringan sudah memiliki *Error Control*?
> > [!success]- Jawaban
> > *Error Control* menangani kerusakan bit akibat derau; *Flow Control* mencegah pengirim cepat menenggelamkan memori penyangga (*buffer*) penerima yang lebih lambat.

Detail lengkap: [[KDJK#2.3 Enam Fungsi Esensial Jaringan Komunikasi (The Essential Network Functions)|baca versi asli]]

---

## ⚪ 3.1 Pilar 1 - Jaringan Telegraf: Pesan & Message Switching
> [!abstract] Inti (1 Baris)
> Telegraf optik/elektrik adalah transmisi digital awal berbasis **Message Switching** (*store-and-forward* pesan utuh per simpul).

---

## 🟢 3.2 Pilar 2 - Jaringan Telepon Analog
> [!abstract] Inti (TL;DR)
> Alexander Graham Bell (1876) menemukan mikrofon (transduser akustik-ke-listrik kontinu) dan receiver. Sistem membutuhkan pemisahan antara saluran **Pensinyalan** (*ringing/off-hook*) dan saluran **Transfer Suara**.

---

## 🔴 3.3 Krisis Topologi: Masalah N-Kuadrat ($N^2$ Problem)  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Menghubungkan $N$ pengguna secara langsung (*full-mesh*) membutuhkan kabel kuadratik $\mathcal{O}(N^2)$, memicu bencana kongesti tiang kabel. Sentral telepon memangkasnya menjadi linier $\mathcal{O}(N)$.

> [!important] Rumus
> $$L = \frac{N(N - 1)}{2} = \mathcal{O}(N^2)$$
> - $N$: Jumlah pelanggan / node
> - $L$: Jumlah kabel link fisik dua arah yang dibutuhkan
> - **Contoh Singkat:** Untuk $N = 1.000$ pelanggan:
>   $$L = \frac{1000 \times 999}{2} = \mathbf{499.500\text{ kabel}}$$
>   Dengan Central Office (bintang bersentral): hanya butuh $N = \mathbf{1.000\text{ saluran lokal}}$ (hemat 99,8%!).

> [!warning] Jebakan & Sering Tertukar
> - "Internet" **BUKAN** contoh topologi jaringan! Topologi dasar adalah Mesh, Star, Ring, Bus, Tree. Internet adalah *network of networks*.

> [!question]- Cek Pemahaman
> 1. Hitung jumlah kabel yang dibutuhkan jika 20 kantor cabang dihubungkan secara *full-mesh* langsung!
> > [!success]- Jawaban
> > $L = \frac{20 \times 19}{2} = 190$ bentangan kabel.
> 2. Peristiwa sejarah apa yang membuktikan bahwa topologi *full-mesh* adalah jalan buntu rekayasa?
> > [!success]- Jawaban
> > Bencana kongesti tiang kabel New York dan Badai Salju 1888 (*The Great Blizzard of 1888*) yang merobohkan ribuan kabel di jalanan.

Detail lengkap: [[KDJK#3.3 Krisis Topologi: Masalah N Kuadrat (The N^2 Problem) dan Kongesti Tiang Fisik|baca versi asli]]

---

## 🟢 3.4 Solusi Circuit Switching: Central Office (CO)
> [!abstract] Inti (TL;DR)
> Papan hubung manual (1877) mengubah topologi menjadi bintang terpusat ($\mathcal{O}(N)$). Pelanggan hanya butuh 1 kabel *local loop* ke Central Office. Kelemahan: butuh banyak operator manusia, tidak ada privasi.

---

## ⚪ 3.5 Otomatisasi Sakelar Elektromekanik Strowger
> [!abstract] Inti (1 Baris)
> Almon Strowger (1888) menciptakan sakelar otomatis pulsa desimal rotary dua-sumbu (vertikal & rotasi) untuk mengeliminasi operator manusia.

---

## 🟡 3.6 Struktur Hierarki Jaringan Telepon  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Hierarki 3 tingkat jaringan telepon: **Central Office** (layanan lokal pelanggan), **Tandem Switch** (perantara antar-CO dalam kota), dan **Toll Switch** (panggilan jarak jauh antar-kota/nasional).

Detail lengkap: [[KDJK#3.6 Struktur Hierarki Jaringan Telepon: Central Office, Tandem, dan Toll Switch|baca versi asli]]

---

## 🔴 4.1 Modulasi Kode Pulsa (PCM) & Teorema Nyquist  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Suara analog diubah ke digital melalui sampling Nyquist $f_s \ge 2B$ dan kuantisasi 8-bit, menghasilkan standar kanal digital telephony dunia: **64 kbps (DS0)**.

> [!important] Rumus
> 1. **Frekuensi Sampling Minimum Nyquist:**
>    $$f_s = 2 B$$
> 2. **Laju Bit PCM Suara (DS0):**
>    $$R = f_s \times n = 2(4000\text{ Hz}) \times 8\text{ bit} = \mathbf{64\text{ kbps}}$$
> 3. **Interval Waktu Pencuplikan:**
>    $$T_s = \frac{1}{f_s} = \frac{1}{8000} = \mathbf{125\ \mu\text{s}}$$
> 4. **Kualitas Kuantisasi:** $\text{SQNR} \approx 6.02 n + 1.76\text{ dB}$ (tambah 1 bit $\approx +6\text{ dB}$).

> [!question]- Cek Pemahaman
> 1. Jika sinyal audio memiliki frekuensi maksimum $15\text{ kHz}$ dan dikuantisasi dengan 12 bit, berapakah laju bit minimumnya?
> > [!success]- Jawaban
> > $f_s = 2 \times 15.000 = 30.000\text{ sampel/s}$. Laju bit $R = 30.000 \times 12 = 360\text{ kbps}$.
> 2. Mengapa suara telepon dibatasi pada bandwidth $4\text{ kHz}$ padahal pendengaran manusia sampai $20\text{ kHz}$?
> > [!success]- Jawaban
> > Rentang $300\text{--}3400\text{ Hz}$ sudah mencakup kejelasan artikulasi wicara manusia (*speech intelligibility*), sehingga membatasi kanal ke 4 kHz menghemat bandwidth transmisi telekomunikasi secara masif.

Detail lengkap: [[KDJK#4.1 Modulasi Kode Pulsa (Pulse Code Modulation / PCM) dan Teorema Nyquist|baca versi asli]]

---

## 🔴 4.2 TDM dan Sistem T-1 Carrier  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> T-1 Carrier menggabungkan **24 kanal suara PCM** plus **1 bit framing** tiap frame $125\ \mu\text{s}$, menghasilkan laju transmisi standar **1.544 Mbps**.

> [!important] Rumus & Angka Baku T-1
> - Jumlah kanal suara: $24\text{ kanal}$ (@ 8 bit)
> - Bit informasi: $24 \times 8 = 192\text{ bit}$
> - Bit pembingkaian (*framing bit*): $1\text{ bit}$
> - Ukuran 1 frame: $192 + 1 = \mathbf{193\text{ bit}}$
> - Durasi frame: $125\ \mu\text{s}$ ($8000\text{ frame/detik}$)
> - Laju transmisi data T-1:
>   $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/s} = \mathbf{1.544\text{ Mbps}}$$

> [!warning] Jebakan & Sering Tertukar
> - Standar Amerika/Jepang = **T-1 (1.544 Mbps, 24 kanal, 193 bit)**.
> - Standar Eropa/Indonesia = **E-1 (2.048 Mbps, 32 kanal, 256 bit)**. Jangan terbalik!

> [!question]- Cek Pemahaman
> 1. Dari manakah angka 193 bit pada frame T-1 diperoleh?
> > [!success]- Jawaban
> > Dari 24 kanal suara $\times$ 8 bit per kanal ($= 192$ bit) ditambah 1 bit sinkronisasi pembingkaian (*framing bit*).
> 2. Berapa total bit per detik yang dialokasikan khusus untuk framing pada sistem T-1?
> > [!success]- Jawaban
> > $1\text{ bit/frame} \times 8000\text{ frame/detik} = 8\text{ kbps}$.

Detail lengkap: [[KDJK#4.2 Time Division Multiplexing (TDM) dan Sistem T-1 Carrier|baca versi asli]]

---

## 🟢 4.3 Sakelar Digital & Seluler Digital
> [!abstract] Inti (TL;DR)
> Sakelar T-S-T (1980-an) menukar slot waktu TDM langsung di memori RAM tanpa konversi analog. Seluler 2G (GSM) mengadopsi modulasi paket radio digital menggantikan 1G analog.

---

## 🟢 4.4 Serat Optik & DWDM Multi-Terabit
> [!abstract] Inti (TL;DR)
> SONET OC-192 mentransmisikan $10\text{ Gbps}$. DWDM memancarkan banyak laser warna berbeda ($\lambda$) ke sehelai serat kaca: 160 panjang gelombang $\times 10\text{ Gbps} = \mathbf{1.6\text{ Tbps}}$ ($> 25\text{ juta}$ percakapan simultan).

---

## ⚪ 5.1 Jaringan Berorientasi Terminal & Modem
> [!abstract] Inti (1 Baris)
> Mainframe *time-sharing* 1960-an melayani terminal bodoh (*dumb terminals*) via modem nada suara PSTN (misal sistem SABRE).

---

## 🟢 5.2 Pengendalian Akses: Saluran Multidrop & Polling
> [!abstract] Inti (TL;DR)
> Untuk menghemat biaya saluran sewa, banyak terminal berbagi satu kabel (*multidrop*). Tabrakan dicegah dengan protokol **Polling Terpusat Master-Slave**: host menanyai terminal secara bergiliran.

---

## 🔴 5.3 Statistical Multiplexing & Store-and-Forward  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> TDM konvensional boros untuk trafik komputer yang *bursty*. **Statistical Multiplexer** mengalokasikan bandwidth hanya untuk terminal yang aktif; frame ditampung di buffer (*store-and-forward*) dan wajib memiliki header alamat.

```
TDM Konvensional (Statis):   [Slot 1][Slot 2][KOSONG][Slot 4]  -> Slot kosong terbuang!
Statistical Multiplexing:    [Hdr|Data 1][Hdr|Data 2][Hdr|Data 4] -> Bandwidth 100% terpakai dinamis
```

- **Prinsip Utama:** Bandwidth dialokasikan *on-demand*. Karena urutan slot waktu tidak tetap, paket **wajib membungkus data dengan Header Alamat** dan FCS/CRC.

> [!question]- Cek Pemahaman
> 1. Mengapa statistical multiplexing membutuhkan header alamat pada tiap frame sedangkan TDM sinkron tidak?
> > [!success]- Jawaban
> > Pada TDM sinkron identitas pengirim dikenali dari slot waktu tetapnya; pada statistical multiplexing slot waktu bersifat dinamis, sehingga penerima butuh alamat di header untuk mengetahui pengirimnya.

Detail lengkap: [[KDJK#5.3 Statistical Multiplexing dan Mekanisme Store-and-Forward Frame|baca versi asli]]

---

## 🟡 5.4 Protokol Kendali Kesalahan: CRC & ACK/NAK  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Pengirim menyematkan CRC di ekor frame. Penerima menghitung ulang: jika cocok kirim **ACK** (konfirmasi positif); jika rusak buang frame dan kirim **NAK** (konfirmasi negatif) untuk memicu **retransmisi**.

Detail lengkap: [[KDJK#5.4 Protokol Pengendalian Kesalahan: CRC dan Pensinyalan ACK/NAK|baca versi asli]]

---

## 🟢 5.5 Keterbatasan Topologi Pohon
> [!abstract] Inti (TL;DR)
> Jaringan terminal pohon memiliki kelemahan fatal: perutean kaku hanya host-terminal, titik kegagalan tunggal (*SPoF*) di root, dan tidak mendukung komunikasi antar-komputer mandiri.

---

## 🔴 6.1 Paradigma Packet Switching: Reduksi Latensi  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Pemecahan pesan besar menjadi paket-paket kecil memungkinkan transmisi serentak antar-hop (**efek konveyor / pipelining**), memangkas latensi total secara drastis dibanding message switching.

> [!important] Rumus Latensi Toko-dan-Teruskan (Store-and-Forward)
> - **Message Switching ($M$ bit, $H$ hop, kapasitas $R$ bps):**
>   $$D_{\text{message}} = H \times \frac{M}{R}$$
> - **Packet Switching ($M$ bit dipecah jadi $P$ paket, ukuran $L = M/P$):**
>   $$D_{\text{packet}} = (H + P - 1) \times \frac{L}{R} = (H + P - 1) \times \frac{M}{P \cdot R}$$
> - **Contoh Singkat:** $M = 10.000\text{ bit}$, $H = 5\text{ hop}$, $R = 10.000\text{ bps}$.
>   - Message: $5 \times 1 = \mathbf{5.0\text{ detik}}$
>   - Packet ($P = 10$ paket @ $1.000$ bit): $(5 + 10 - 1) \times 0.1 = \mathbf{1.4\text{ detik}}$ (Pangkas 72% waktu!).

> [!question]- Cek Pemahaman
> 1. Sebuah pesan 6.000 bit dikirim melintasi 4 hop dengan bandwidth 2.000 bps. Hitung waktu tunda transmisi untuk Message Switching vs Packet Switching (dipecah menjadi 6 paket)!
> > [!success]- Jawaban
> > $D_{\text{msg}} = 4 \times (6000/2000) = 4 \times 3 = 12\text{ detik}$.
> > $L = 6000/6 = 1000\text{ bit}$. Waktu per paket $= 1000/2000 = 0.5\text{ detik}$.
> > $D_{\text{pkt}} = (4 + 6 - 1) \times 0.5 = 9 \times 0.5 = 4.5\text{ detik}$.
> 2. Jelaskan konsep apa yang membuat packet switching lebih cepat!
> > [!success]- Jawaban
> > Efek konveyor (*pipelining*): hop kedua dapat langsung meneruskan paket pertama sementara hop pertama sedang memancarkan paket kedua secara simultan.

Detail lengkap: [[KDJK#6.1 Paradigma Packet Switching: Segmentasi Pesan dan Reduksi Latensi Transmisi|baca versi asli]]

---

## 🟡 6.2 Perutean Terdistribusi ARPANET  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Sakelar IMP ARPANET beroperasi secara *connectionless datagram*. Setiap IMP memelihara **tabel next-hop** yang diperbarui otomatis menggunakan algoritma terdistribusi (Distance Vector/Bellman-Ford).

Detail lengkap: [[KDJK#6.2 Mekanisme Perutean Terdistribusi ARPANET (Next-Hop Routing)|baca versi asli]]

---

## 🔴 6.3 Tiga Pilar Pengendalian Protokol ARPANET  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Tiga kontrol dengan batas domain berbeda: **Error Control** (hop-by-hop), **Congestion Control** (switch-to-switch subnet), dan **Flow Control** (host-to-host end-to-end).

| Pilar Pengendalian | Cakupan Wilayah | Sasaran & Mekanisme Kerja |
| :--- | :--- | :--- |
| **Error Control** | **Lokal (Hop-by-Hop)**<br>Antar-dua sakelar bertetangga | Memeriksa integritas bit kabel via CRC dan retransmisi lokal. |
| **Congestion Control** | **Subnet Internal**<br>Switch sumber ke Switch tujuan | Membatasi jumlah total paket dalam transit agar buffer sakelar inti tidak meluap (*congestion collapse*). |
| **Flow Control** | **Komputer Ujung (Host-to-Host)**<br>End-to-End aplikasi | Menjaga agar pengirim cepat tidak menenggelamkan memori penyangga (*buffer*) komputer penerima yang lambat. |

> [!warning] Jebakan & Sering Tertukar
> - *Congestion Control* urusan jaringan internal/router; *Flow Control* murni urusan dua komputer ujung (*end-hosts*). Jangan tertukar!

> [!question]- Cek Pemahaman
> 1. Di manakah lingkup kerja *Flow Control* dan apa tujuannya?
> > [!success]- Jawaban
> > Lingkupnya adalah *Host-to-Host (End-to-End)* antar dua komputer ujung; tujuannya mengatur laju transmisi agar buffer penerima tidak meluap.

Detail lengkap: [[KDJK#6.3 Tiga Pilar Pengendalian Protokol ARPANET (Error, Congestion, Flow Control)|baca versi asli]]

---

## ⚪ 6.4 Topologi Geografis ARPANET & Aplikasi Awal
> [!abstract] Inti (1 Baris)
> ARPANET (1969: UCLA, SRI, UCSB, Utah) melahirkan aplikasi legendaris: Telnet (remote login), FTP (transfer file), dan E-mail (Ray Tomlinson 1971 dengan simbol `@`).

---

## ⚪ 7.1 Ledakan Workstation Lokal
> [!abstract] Inti (1 Baris)
> Penurunan biaya komputer memicu kebutuhan LAN jarak dekat berkecepatan tinggi (10 Mbps) untuk berbagi printer laser dan server berkas.

---

## 🟢 7.2 Kabel Koaksial dan Kartu Jaringan (NIC)
> [!abstract] Inti (TL;DR)
> Ethernet awal memakai kabel koaksial bus 50-ohm (*Thicknet*). Tiap workstation memiliki kartu jaringan (NIC) dengan **Alamat MAC 48-bit (6 byte)** unik global dari pabrik.

---

## 🔴 7.3 Protokol MAC Ethernet: CSMA/CD  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Algoritma kendali akses bus bersama: Dengar sebelum bicara, dengar selagi bicara. Jika tabrakan terdeteksi, hentikan transmisi, kirim sinyal jamming, dan jalankan *Binary Exponential Backoff*.

```mermaid
flowchart TD
    A[Siap Mengirim] --> B{Saluran Sibuk?<br/>Carrier Sense}
    B -- Ya --> A
    B -- Sunyi --> C[Pancarkan Frame]
    C --> D{Tabrakan?<br/>Collision Detection}
    D -- Tidak --> E([Sukses])
    D -- Ya --> F[Kirim Jamming Signal]
    F --> G[Tunda: Binary Exponential Backoff]
    G --> B
```

- **Empat Langkah Operasi:**
  1. *Carrier Sense:* Dengar saluran. Jika ada sinyal stasiun lain, tunggu hingga sunyi.
  2. *Multiple Access:* Semua stasiun berhak akses tanpa master sentral.
  3. *Collision Detection:* Transceiver memantau tegangan saat memancar. Jika voltase bertumpuk melebihi ambang batas, tabrakan terdeteksi.
  4. *Jamming & Binary Exponential Backoff:* Kirim *jamming signal*, batalkan transmisi, lalu pilih slot waktu tunda acak $r \in [0, 2^k - 1]$ di mana $k$ adalah nomor percobaan tabrakan (maksimal $k=10$).

> [!question]- Cek Pemahaman
> 1. Pada tabrakan ke-3 ($k=3$), berapa rentang slot penundaan acak yang dipilih oleh stasiun Ethernet?
> > [!success]- Jawaban
> > Rentang $[0, 2^3 - 1] = [0, 7]$ slot waktu.
> 2. Mengapa sinyal *jamming* wajib dikirim saat tabrakan terjadi?
> > [!success]- Jawaban
> > Untuk memastikan semua stasiun lain di bus menyadari bahwa telah terjadi tabrakan dan membuang frame rusak yang sedang diterima.

Detail lengkap: [[KDJK#7.3 Protokol MAC Ethernet: CSMA/CD dan Binary Exponential Backoff|baca versi asli]]

---

## 🟡 8.1 Konsep Internetworking: Jaringan Heterogen  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Menghubungkan berbagai jaringan yang tidak kompatibel (Ethernet, Satelit, Paket Radio) tanpa mengubah teknologi lokal, melainkan menambahkan lapisan abstraksi pemersatu via **Router**.

Detail lengkap: [[KDJK#8.1 Konsep Internetworking: Menghubungkan Jaringan Heterogen|baca versi asli]]

---

## 🔴 8.2 Protokol IP: Router, Best-Effort, & Connectionless  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Protokol IP bersifat **Connectionless**, **Unreliable**, dan **Best-Effort**. Router bekerja tanpa status koneksi (*stateless*) dan tidak pernah melakukan retransmisi jika paket terbuang.

- **Filosofi Desain IP:**
  - *Stateless:* Router tidak mengingat alur sesi paket.
  - *Best-Effort:* Jaringan berusaha mengantarkan paket, namun tidak ada jaminan keterurutan, ketepatan waktu, atau pencegahan paket hilang.
  - *No Retransmission at IP Layer:* Tanggung jawab keandalan diserahkan sepenuhnya ke komputer ujung (*end hosts*) melalui protokol TCP.

> [!question]- Cek Pemahaman
> 1. Jika sebuah paket IP rusak di tengah jalan, apa yang dilakukan oleh router penerima?
> > [!success]- Jawaban
> > Router membuang paket tersebut dan TIDAK meminta transmisi ulang. Pemulihan kesalahan didelegasikan ke lapisan transport (TCP) di host tujuan.

Detail lengkap: [[KDJK#8.2 Pengalamatan Hierarkis IP dan Perutean Jaringan Mesh|baca versi asli]]

---

## 🟡 8.3 Pengalamatan Hierarkis IP 32-Bit  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Alamat IPv4 32-bit (4 oktet desimal bertitik) dibagi menjadi:
> $$\text{IP Address} = [\ \text{Net ID (Identitas Jaringan)}\ \vert\ \text{Host ID (Identitas Komputer)}\ ]$$
> Router inti hanya membaca **Net ID**, sehingga ukuran tabel routing tetap ringkas dan skalabel.

Detail lengkap: [[KDJK#8.3 Sistem Penamaan Domain (DNS): Translasi Hierarkis Hostname ke IP|baca versi asli]]

---

## 🟡 8.4 DNS: Translasi Hostname ke IP  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Basis data terdistribusi hierarkis pohon: membaca dari kanan ke kiri (`.` root $\to$ TLD `com`/`edu` $\to$ domain $\to$ hostname). Menerjemahkan nama manusiawi (misal `ipb.ac.id`) ke alamat IP 32-bit.

Detail lengkap: [[KDJK#8.4 Protokol Lapisan Transport: Analisis Komparasi TCP vs UDP|baca versi asli]]

---

## 🔴 8.5 Protokol Lapisan Transport: TCP vs UDP  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> TCP menyediakan transfer aliran byte andal (*connection-oriented, handshake, sliding window, congestion control*); UDP mentransfer datagram ringan tanpa garansi (*connectionless, low overhead*).

| Parameter Evaluasi | Transmission Control Protocol (TCP) | User Datagram Protocol (UDP) |
| :--- | :--- | :--- |
| **Model Layanan** | Aliran Byte Andal (*Reliable Byte Stream*) | Datagram Usaha Terbaik (*Best-Effort*) |
| **Orientasi Koneksi** | Berorientasi koneksi (**Three-Way Handshake**) | Nirkoneksi (*Connectionless*, langsung kirim) |
| **Ukuran Header Minimum** | **20 byte** | **8 byte** |
| **Jaminan Pengiriman** | 100% andal (bebas galat, tanpa hilang) | Tidak ada jaminan (paket bisa hilang) |
| **Keterurutan Paket** | Terjamin urut sempurna (*Sequence Number*) | Tidak terjamin (bisa tiba acak) |
| **Retransmisi & Feedback**| Ada konfirmasi (**ACK kumulatif**) & timer RTO | Tidak ada ACK dan tidak ada retransmisi |
| **Kontrol Aliran & Kongesti**| Ada (*Sliding Window, AIMD, Slow Start*) | Tidak ada |
| **Aplikasi Utama** | Web (HTTP/HTTPS), Email (SMTP), FTP, SSH | DNS, VoIP, Streaming Video, Game Real-Time |

> [!question]- Cek Pemahaman
> 1. Mengapa aplikasi streaming panggilan suara (VoIP) lebih memilih UDP daripada TCP?
> > [!success]- Jawaban
> > Karena suara manusia menuntut latensi rendah secara real-time; keterlambatan paket akibat retransmisi TCP jauh lebih merusak percakapan dibanding kehilangan 1 sampel suara kecil.
> 2. Berapa ukuran header minimum TCP vs UDP?
> > [!success]- Jawaban
> > TCP minimum 20 byte, sedangkan UDP hanya 8 byte.

Detail lengkap: [[KDJK#8.5 Ekosistem Aplikasi Internet Berbasis TCP dan UDP|baca versi asli]]

---

## 🟡 8.6 Ekosistem Aplikasi Internet Berbasis TCP & UDP  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Soket API terintegrasi langsung ke kernel OS. Aplikasi apa pun yang dibangun di atas TCP atau UDP langsung dapat berjalan melintasi seluruh Internet global tanpa mengubah perangkat keras jaringan.

Detail lengkap: [[KDJK#8.6 Sintesis Arsitektur End-to-End Jaringan Komputer Modern|baca versi asli]]

---

## 🟢 8.7 Sintesis Arsitektur End-to-End Jaringan Modern
> [!abstract] Inti (TL;DR)
> Jaringan modern menggabungkan: transmisi digital, pembingkaian frame, CRC, kendali MAC, pengalamatan IP, perutean adaptif, kontrol kongesti, router internetworking, segmentasi/reassembly, dan transport TCP/UDP.

---

## 🟢 9.1 Konvergensi: Packet di Edge vs Optik di Core
> [!abstract] Inti (TL;DR)
> Di tepi (*edge*), packet switching IP mendominasi demi fleksibilitas aplikasi dan seluler All-IP. Di inti (*core*), Optical Circuit Switching (DWDM) dipakai karena pemrosesan logika optik terbatas dan konversi O-E terlalu mahal pada kecepatan terabit.

---

## ⚪ 9.2 Ledakan Aplikasi Multimedia Digital
> [!abstract] Inti (1 Baris)
> Digitalisasi total suara, musik (CD/MP3), foto, dan video (DVD/streaming) menyatukan seluruh telekomunikasi ke dalam infrastruktur IP tunggal.

---

## ⚪ 9.3 Runtuhnya Paradigma Kepercayaan (End of Trust)
> [!abstract] Inti (1 Baris)
> Komersialisasi Internet mengakhiri era kepercayaan mutual akademis, melahirkan ancaman spam/DoS/malware dan mewajibkan firewall serta enkripsi (TLS/IPSec).

---

## 🟢 9.4 Segitiga Emas Keberhasilan Layanan Baru
> [!abstract] Inti (TL;DR)
> Keberhasilan layanan baru ditentukan oleh irisan tiga pilar: **Teknologi** (dapat dibuat hemat biaya?), **Pasar** (ada permintaan & kemauan membayar?), dan **Regulasi** (diizinkan hukum pemerintah?).

---

## 🔴 9.5 Tiga Hukum Pendorong Evolusi: Moore, Metcalfe, S-Curve  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Tiga motor ekonomi jaringan: Hukum Moore menggandakan transistor tiap ~2 tahun, Hukum Metcalfe melipatgandakan nilai jaringan sebanding $N^2$, dan Kurva-S Rogers memodelkan laju penetrasi adopsi masyarakat.

> [!important] Rumus
> 1. **Hukum Metcalfe (Nilai Utilitas Jaringan):**
>    $$V(N) \propto N^2 \quad \text{atau} \quad V(N) = k \cdot N(N - 1) \approx k \cdot N^2$$
>    - $N$: Jumlah pengguna terhubung. Jika pengguna naik dari 10 ke 100 ($10\times$), nilai jaringan melonjak $100\times$!
> 2. **Hukum Moore:** $N_{\text{transistor}}(t) = N_0 \cdot 2^{\frac{t - t_0}{2}}$ (berlipat ganda setiap $\approx 18\text{--}24$ bulan).
> 3. **Kurva-S Difusi:** Fase Inisiasi Lambat $\to$ Lepas Landas Eksponensial (setelah massa kritis tercapai) $\to$ Kejenuhan Pasar (*Plateau*).

> [!question]- Cek Pemahaman
> 1. Berdasarkan Hukum Metcalfe, jika jumlah pengguna sebuah aplikasi bertambah dari 1.000 menjadi 4.000, berapa kali lipat kenaikan nilai utilitas jaringannya?
> > [!success]- Jawaban
> > Rasio pengguna $= 4\times$. Kenaikan nilai utilitas $= (4)^2 = \mathbf{16\text{ kali lipat}}$.

Detail lengkap: [[KDJK#9.8 Pilar Pasar: Efek Jaringan (Hukum Metcalfe), Skala Ekonomi, dan Kurva-S Rogers|baca versi asli]]

---

## 🟢 9.6 Standardisasi Global: IETF, ITU, IEEE 802
> [!abstract] Inti (TL;DR)
> Standar terbuka menjamin interoperabilitas multi-vendor:
> - **IETF:** Protokol Internet (IP, TCP, HTTP) melalui dokumen **RFC**.
> - **ITU:** Regulasi frekuensi global dan standar telekomunikasi PBB (ITU-T).
> - **IEEE 802:** Standar LAN/MAN (802.3 Ethernet, 802.11 Wi-Fi, 802.15 WPAN).

---

## ⚡ Kuis Kilat Akhir Pertemuan 1

> [!question]- Soal 1 (Pilihan Ganda - Taksonomi Jaringan)
> Manakah di antara pasangan teknologi dan kategori jaringan berikut yang BENAR?
> A. IP - Virtual Circuit Switch
> B. X.25 - Packet Datagram Switch
> C. Token Ring - Broadcast
> D. PSTN - Packet Datagram Switch
> > [!success]- Jawaban
> > **C. Token Ring - Broadcast**. Token Ring (IEEE 802.5) menggunakan media transmisi bersama (*broadcast*). IP adalah datagram, X.25 adalah virtual circuit, dan PSTN adalah circuit switch.

> [!question]- Soal 2 (Hitungan - Kapasitas T-1)
> Sebuah sistem transmisi T-1 mentransmisikan data selama 5 detik. Berapakah total bit framing yang ditransmisikan selama periode waktu tersebut?
> > [!success]- Jawaban
> > Sistem T-1 mengirimkan 8000 frame per detik, dan tiap frame membawa 1 bit framing.
> > Maka dalam 5 detik: $8000\text{ frame/s} \times 1\text{ bit} \times 5\text{ s} = \mathbf{40.000\text{ bit framing}}$.

> [!question]- Soal 3 (Hitungan - Latensi Packet Switching)
> Sebuah file 20.000 bit dikirim melalui jalur 4 hop dengan kapasitas 10.000 bps. Bandingkan waktu transmisi Message Switching vs Packet Switching jika file dipecah menjadi 5 paket!
> > [!success]- Jawaban
> > - Message Switching: $H \times (M/R) = 4 \times (20.000 / 10.000) = 4 \times 2 = \mathbf{8\text{ detik}}$.
> > - Packet Switching: $L = 20.000 / 5 = 4.000\text{ bit}$. Waktu per paket $= 4.000 / 10.000 = 0.4\text{ s}$.
> >   $D = (H + P - 1) \times (L/R) = (4 + 5 - 1) \times 0.4 = 8 \times 0.4 = \mathbf{3.2\text{ detik}}$.

> [!question]- Soal 4 (Konsep - Pengendalian Protokol)
> Apa perbedaan mendasar antara *Flow Control* dan *Congestion Control* dalam arsitektur ARPANET?
> > [!success]- Jawaban
> > *Flow Control* beroperasi secara *end-to-end* antar dua host untuk mencegah luapan buffer pada penerima; sedangkan *Congestion Control* beroperasi di dalam subnet internal antar sakelar jaringan untuk mencegah penumpukan paket di seluruh antrean jaringan.

> [!question]- Soal 5 (Isian Singkat - PCM Nyquist)
> Pada digitalisasi suara telepon standar (DS0), berapa frekuensi pencuplikan ($f_s$), jumlah bit kuantisasi per sampel, dan laju bit yang dihasilkan?
> > [!success]- Jawaban
> > $f_s = \mathbf{8000\text{ sampel/detik}}$, kuantisasi $= \mathbf{8\text{ bit/sampel}}$, dan laju bit $= \mathbf{64\text{ kbps}}$.

---

## ✅ Checklist Penguasaan Pertemuan 1
- [ ] 🟡 1.1 Hakikat Jaringan: Peralatan vs Fasilitas
- [ ] 🟡 1.2 Dikotomi: Layanan vs Aplikasi
- [ ] 🔴 1.3 Taksonomi 4 Kategori Jaringan (Circuit, VC, Datagram, Broadcast)
- [ ] 🟡 1.4 Client-Server vs P2P Overlay
- [ ] 🟡 2.1 Komponen Inti: Switch vs Multiplexer
- [ ] 🟡 2.2 Topologi Hierarkis: Access, MAN, National Backbone
- [ ] 🔴 2.3 Enam Fungsi Esensial Jaringan Komunikasi
- [ ] 🔴 3.3 Krisis Topologi: Masalah $N^2$ ($L = N(N-1)/2$)
- [ ] 🟡 3.6 Struktur Hierarki Sentral: CO, Tandem, Toll
- [ ] 🔴 4.1 PCM dan Teorema Nyquist ($f_s \ge 2B$, 64 kbps)
- [ ] 🔴 4.2 TDM dan Sistem T-1 Carrier (193 bit, 1.544 Mbps)
- [ ] 🔴 5.3 Statistical Multiplexing & Store-and-Forward
- [ ] 🟡 5.4 Kontrol Kesalahan: CRC & ACK/NAK
- [ ] 🔴 6.1 Packet Switching: Formula Latensi Konveyor Pipelining
- [ ] 🟡 6.2 Perutean Terdistribusi Next-Hop ARPANET
- [ ] 🔴 6.3 Tiga Pilar Pengendalian (Error, Congestion, Flow)
- [ ] 🔴 7.3 Protokol MAC CSMA/CD & Exponential Backoff
- [ ] 🟡 8.1 Internetworking Jaringan Heterogen via Router
- [ ] 🔴 8.2 Protokol IP (Connectionless, Best-Effort, Stateless)
- [ ] 🟡 8.3 Pengalamatan IPv4 Hierarkis 32-bit (Net ID + Host ID)
- [ ] 🟡 8.4 Sistem Penamaan Domain (DNS)
- [ ] 🔴 8.5 Komparasi Lengkap Protokol Transport TCP vs UDP
- [ ] 🟡 8.6 Ekosistem Aplikasi di Atas TCP/UDP
- [ ] 🔴 9.5 Tiga Hukum: Moore, Metcalfe ($V \propto N^2$), Kurva-S
