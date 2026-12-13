---
title: "Pertemuan 5: Sistem Transmisi, Multiplexing, Jaringan Telepon, dan Seluler"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5]
---

# 📚 Pertemuan 5: Sistem Transmisi, Multiplexing, Jaringan Telepon, dan Seluler

> [!info] Peta Kilat Pertemuan 5 · ⏱ Estimasi Baca: ±24 menit
> Pertemuan ini membahas konsolidasi saluran dan evolusi infrastruktur telekomunikasi global:
> 1. **Multiplexing (Subbab 1–4):** Menggabungkan banyak sinyal ke satu link fisik: FDM (pembagian frekuensi + *guard bands*), WDM/DWDM (panjang gelombang optik), dan TDM (pembagian waktu). Pahami struktur frame T-1 ($193\text{ bit}, 1.544\text{ Mbps}$) dan komparasi TDM Sinkron vs Statistik.
> 2. **Pensaklaran Jaringan (Subbab 5):** Perbedaan hakiki *Circuit Switching* (sirkuit terdedikasi, garansi QoS) vs *Packet Switching* (efisiensi berbagi, *Datagram* vs *Virtual Circuit*). Sakelar *Space-Division* (Crossbar $N^2$) vs *Time-Division* (TSI penukar RAM).
> 3. **Jaringan Telepon & Pensinyalan (Subbab 6):** Siklus 3-fase panggilan (*setup, transfer, teardown*) dan pemisahan jaringan transpor dari jaringan pensinyalan Common Channel Signaling SS7 (MTP 1–3, ISUP, SCCP, TCAP).
> 4. **Evolusi Seluler (Subbab 7):** Arsitektur BS/BSS/MSC, 3G (domain CS vs PS), 4G LTE All-IP (EPC: eNodeB, MME, SGW, PGW, HSS), hingga pilar 5G (mmWave, Massive MIMO, Network Slicing, Grant-Free Access, LDPC/Polar Codes) serta identifikasi seluler (MCC, MNC, LAC, CID).

> [!important] 10 Hal Wajib Hafal Pertemuan 5
> 1. **Rumus Guard Band FDM:** Untuk $N$ kanal berlebar pita $B_{\text{ch}}$, dibutuhkan $N-1$ pita pengaman:
>    $$B_{\text{link}} = N \cdot B_{\text{ch}} + (N - 1) \cdot B_{\text{guard}}$$
> 2. **Hierarki FDM Telco:** Voice Channel ($4\text{ kHz}$), Group ($12\text{ kanal} = 48\text{ kHz}, 60\text{--}108\text{ kHz}$), Supergroup ($5\text{ grup} = 60\text{ kanal} = 240\text{ kHz}, 312\text{--}552\text{ kHz}$), Mastergroup ($10\text{ supergrup} = 600\text{ kanal} \approx 2.52\text{ MHz}$).
> 3. **Standar T-1 / DS-1:** Membawa **24 kanal suara PCM 64 kbps**. Setiap frame memuat $1\text{ framing bit} + (24 \times 8\text{ bit}) = \mathbf{193\text{ bit/frame}}$. Laju DS-1 $= 193 \times 8000\text{ frame/s} = \mathbf{1.544\text{ Mbps}}$. Durasi frame $= 125\ \mu\text{s}$. (Bandingkan dengan E-1 Eropa: $32\text{ slot} \times 64\text{ kbps} = \mathbf{2.048\text{ Mbps}}$).
> 4. **Synchronous TDM vs Statistical TDM:** Synchronous TDM mengalokasikan slot waktu kaku (slot kosong tetap dikirimkan jika idle $\implies$ boros bandwidth). Statistical TDM hanya mengirimkan data terminal aktif secara dinamis, tapi wajib menyertakan header alamat pengirim (*address overhead*).
> 5. **Circuit Switching vs Packet Switching:** Circuit switching membentuk sirkuit fisik terdedikasi di awal (*call setup*), menjamin bandwidth konstan, nol *queuing delay*, namun boros jika saluran hening. Packet switching memecah data menjadi paket independen, sumber daya dibagi bersama secara statistik, rentan *queuing delay* dan kongesti.
> 6. **Datagram vs Virtual Circuit (VC):** Datagram merutekan setiap paket secara independen (bisa beda rute dan *out-of-order*). Virtual Circuit membangun rute logis sebelum transfer data; seluruh paket menyusuri rute yang sama berurutan dengan label VCI lokal, tetapi sumber daya fisik tetap dibagi bersama!
> 7. **Crossbar vs TSI:** Sakelar *Space-Division* Crossbar membutuhkan matriks $N^2$ titik persilangan fisik (*crosspoints*). Sakelar *Time-Division* (TSI) menukar urutan slot waktu digital menggunakan memori penyangga RAM dan tabel memori kontrol.
> 8. **Protokol SS7 (Out-of-Band):** Pensinyalan kontrol dipisahkan total dari sirkuit suara. MTP 1–3 mengatur transportasi paket sinyal, ISUP mengontrol pembangunan panggilan, SCCP menerjemahkan alamat global (*Global Title Translation*, mirip DNS), dan TCAP melayani transaksi basis data cerdas (roaming/SMS/HLR).
> 9. **4G LTE All-IP (EPC):** Meniadakan domain *circuit-switched*. Komponen inti: eNodeB (stasiun pangkalan cerdas), MME (*control plane* mobilitas & otentikasi), SGW (*user plane* jangkar mobilitas), PGW (gerbang ke internet IP publik), dan HSS (database pelanggan pusat). Suara dialirkan via VoLTE/IMS.
> 10. **Inovasi Inti 5G:** mmWave ($24\text{--}30+\text{ GHz}$), Massive MIMO, *Network Slicing*, *Grant-Free Access* (transmisi langsung 1 langkah tanpa jabat tangan untuk IoT berlatensi ultra-rendah), serta pengkodean kanal kapasitas batas Shannon: LDPC (kanal data eMBB) dan Polar Codes (kanal kontrol pensinyalan).

---

## 🟢 1.1 Urgensi dan Pendorong Ekonomi Multiplexing  ·  ⏱ ±1 menit
> [!abstract] Inti (TL;DR)
> Biaya penggelaran kabel fisik sangat mahal, sedangkan kapasitas lebar pita (*bandwidth*) media modern jauh melampaui kebutuhan satu pengguna tunggal. Multiplexing mengonsolidasikan banyak aliran sinyal independen melintasi satu tautan fisik bersama (*shared link*) untuk memaksimalkan efisiensi dan menekan CapEx/OpEx operator telekomunikasi.

Detail lengkap: [[KDJK#1.1 Urgensi dan Pendorong Ekonomi Multiplexing|baca versi asli]]

---

## 🟡 1.2 Model Blok Sistem Komunikasi Digital Terpadu  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Rantai transmisi mengintegrasikan pemformatan, pengkodean, modulasi, dan multiplexing: Data teks diformat jadi bit; Sinyal suara/analog dicuplik (Nyquist), dikuantisasi, dan dikodekan (PCM 64 kbps). Aliran bit diproteksi *Channel Encoder*, lalu ditumpangkan ke gelombang pembawa menuju saluran fisik.

- Sisi pengirim: Sumber $\to$ Format / PCM $\to$ Channel Encoder $\to$ Modulasi & MUX $\to$ Saluran Fisik.
- Sisi penerima: Saluran $\to$ DEMUX & Demodulator $\to$ Channel Decoder $\to$ DAC / Filter LPF $\to$ Penerima.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa sinyal percakapan suara telepon analog harus melewati blok pencuplikan Nyquist dan kuantisasi sebelum dapat dimultiplex menggunakan TDM?
> > [!success]- Jawaban
> > Karena TDM adalah teknik multiplexing digital baseband yang beroperasi pada aliran bit biner. Sinyal suara analog harus dikonversi menjadi aliran bit digital melalui proses PCM (pencuplikan 8000 sample/s dan kuantisasi 8-bit menghasilkan 64 kbps).

Detail lengkap: [[KDJK#1.2 Model Blok Sistem Komunikasi Digital Terpadu|baca versi asli]]

---

## 🟡 1.3 Tiga Kategori Utama Multiplexing: FDM, WDM, dan TDM  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Klasifikasi berdasarkan domain fisik yang dibagi: FDM membagi domain frekuensi elektromagnetik (sinyal analog/passband); WDM membagi panjang gelombang cahaya inframerah dalam serat optik; TDM membagi domain slot waktu (sinyal digital/baseband).

- **FDM (*Frequency-Division*):** Spektrum frekuensi dibagi menjadi kanal pita sempit.
- **WDM (*Wavelength-Division*):** FDM versi optik di dalam serat kaca.
- **TDM (*Time-Division*):** Saluran berkecepatan tinggi dibagi menjadi slot waktu berulang.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa perbedaan mendasar antara FDM dan TDM dari segi domain fisik dan tipe sinyal alaminya?
> > [!success]- Jawaban
> > FDM membagi domain frekuensi gelombang secara simultan dan beroperasi pada sinyal analog/passband; sedangkan TDM membagi domain waktu transmisi secara bergiliran dan beroperasi pada sinyal digital/baseband.

Detail lengkap: [[KDJK#1.3 Tiga Kategori Utama Multiplexing: FDM, WDM, dan TDM|baca versi asli]]

---

## 🟡 2.1 Prinsip Kerja dan Arsitektur Sistem FDM  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> FDM menggabungkan banyak sinyal analog dengan memodulasi tiap sinyal masukan ke frekuensi gelombang pembawa berbeda ($f_{c1}, f_{c2}, \dots, f_{cN}$). Di penerima, bank Filter Pita-Lewat (*Bandpass Filter* - BPF) memisahkan masing-masing kanal sebelum didemodulasi.

- Syarat fisik: Lebar pita link harus lebih besar dari jumlah lebar pita seluruh saluran:
  $$B_{\text{link}} > \sum_{i=1}^N B_i$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Perangkat keras apa di sisi demultiplexer penerima FDM yang bertugas memisahkan masing-masing kanal sinyal komposit?
> > [!success]- Jawaban
> > Bank Filter Pita-Lewat (*Bandpass Filters* - BPF), di mana setiap filter hanya meloloskan pita frekuensi di sekitar frekuensi pembawa kanal tertentu ($f_{ci}$).

Detail lengkap: [[KDJK#2.1 Prinsip Kerja dan Arsitektur Sistem FDM|baca versi asli]]

---

## 🔴 2.2 Hierarki Blok Pembangun Telekomunikasi FDM  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Standarisasi hierarki telekomunikasi FDM untuk menggabungkan ribuan kanal suara telepon ($4\text{ kHz}$): Group ($12\text{ kanal} = 48\text{ kHz}$), Supergroup ($5\text{ grup} = 60\text{ kanal} = 240\text{ kHz}$), Mastergroup ($10\text{ supergrup} = 600\text{ kanal} \approx 2.52\text{ MHz}$), dan Jumbo Group ($6\text{ mastergrup} = 3600\text{ kanal}$).

| Tingkatan Hierarki | Komposisi Pembangun | Total Kanal Suara | Lebar Pita Standar | Rentang Frekuensi Alokasi |
| :--- | :--- | :--- | :--- | :--- |
| **Voice Channel** | Percakapan dasar | $1$ kanal | $4\text{ kHz}$ | $0 - 4\text{ kHz}$ (efektif $300 - 3400\text{ Hz}$) |
| **Group** | $12$ Voice Channels | $12$ kanal | $48\text{ kHz}$ | **$60 - 108\text{ kHz}$** |
| **Supergroup** | $5$ Groups | $60$ kanal | $240\text{ kHz}$ | **$312 - 552\text{ kHz}$** |
| **Mastergroup** | $10$ Supergroups | $600$ kanal | $\approx 2.52\text{ MHz}$ | **$564 - 3084\text{ kHz}$** ($0.564 - 3.084\text{ MHz}$) |
| **Jumbo Group** | $6$ Mastergroups | $3600$ kanal | $\approx 16.98\text{ MHz}$ | Kabel koaksial & link gelombang mikro |

> [!tip] Jembatan Keledai (Bantuan Mengingat)
> **12 $\xrightarrow{\times 5}$ 60 $\xrightarrow{\times 10}$ 600 $\xrightarrow{\times 6}$ 3600**  
> *"Grup Lusin (12), Super Panca-Grup (60), Master Dasa-Super (600), Jumbo Enam-Master (3600)"*.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah Supergroup FDM menggabungkan berapa kanal suara dasar dan menempati rentang frekuensi standar berapa?
> > [!success]- Jawaban
> > Menggabungkan 5 Groups = **60 kanal suara dasar**, menempati rentang frekuensi standar **$312\text{ kHz}$ hingga $552\text{ kHz}$** (lebar pita $240\text{ kHz}$).
> 2. Berapakah lebar pita nominal yang dialokasikan operator telekomunikasi untuk satu kanal percakapan suara telepon analog dasar?
> > [!success]- Jawaban
> > **$4\text{ kHz}$** (mencakup pita suara manusia $300\text{--}3400\text{ Hz}$ ditambah margin pengaman).

Detail lengkap: [[KDJK#2.2 Hierarki Blok Pembangun Telekomunikasi FDM (Telco Building Blocks)|baca versi asli]]

---

## 🔴 2.3 Fungsi dan Perhitungan Guard Bands (Pita Pengaman)  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Filter analog nyata memiliki lereng *roll-off* (tidak tegak lurus sempurna). *Guard band* adalah pita frekuensi kosong pemisah antar-kanal untuk mencegah tumpang tindih spektral dan bicara silang (*crosstalk*). Sebanyak $N$ kanal membutuhkan tepat $N-1$ buah *guard band*.

> [!important] Rumus Lebar Pita FDM dengan Guard Bands
> $$B_{\text{link}} = N \times B_{\text{channel}} + (N - 1) \times B_{\text{guard}}$$
> - $N$: Jumlah saluran kanal informasi.
> - $B_{\text{channel}}$: Lebar pita masing-masing kanal ($\text{Hz}$).
> - $B_{\text{guard}}$: Lebar pita masing-masing pita pengaman ($\text{Hz}$).
> - $N - 1$: Jumlah pita pengaman yang disisipkan.

> [!warning] Jebakan & Sering Tertukar
> - Jumlah *guard band* adalah $N - 1$, **BUKAN $N$**! (Kecuali jika soal secara eksplisit menyatakan ada guard band di kedua ujung terluar link).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa sistem FDM di dunia nyata wajib menyisipkan guard band di antara kanal-kanal frekuensi yang berdampingan?
> > [!success]- Jawaban
> > Karena filter analog riil tidak memiliki karakteristik pemotongan ideal (*brick-wall filter*) melainkan memiliki lereng transisi roll-off. Tanpa guard band, energi sinyal kanal yang berdampingan akan saling tumpah tindih dan menimbulkan interferensi bicara silang (*crosstalk*).
> 2. Enam buah saluran komunikasi masing-masing membutuhkan lebar pita 50 kHz. Berapakah lebar pita link transmisi total jika di antara saluran disisipkan guard band sebesar 5 kHz?
> > [!success]- Jawaban
> > $N = 6 \implies$ jumlah guard band $= 6 - 1 = 5$ buah.  
> > $B_{\text{link}} = (6 \times 50\text{ kHz}) + (5 \times 5\text{ kHz}) = 300\text{ kHz} + 25\text{ kHz} = 325\text{ kHz}$.

Detail lengkap: [[KDJK#2.3 Fungsi dan Perhitungan Guard Bands (Pita Pengaman)|baca versi asli]]

---

## 🔴 2.4 Contoh Soal dan Kalkulasi Numerik Spektrum FDM  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Melatih perhitungan penempatan frekuensi pembawa dan alokasi spektrum riil: 3 kanal suara $4\text{ kHz}$ pada rentang $20\text{--}32\text{ kHz}$ tanpa guard band, dan 5 kanal $100\text{ kHz}$ dengan guard band $10\text{ kHz}$ ($B_{\text{link}} = 540\text{ kHz}$).

- **Kasus 1 (Tanpa Guard Band):** 3 kanal suara $4\text{ kHz}$ pada pita $20 - 32\text{ kHz}$:
  - Kanal 1: $20 - 24\text{ kHz}$ ($f_{c1} = 22\text{ kHz}$).
  - Kanal 2: $24 - 28\text{ kHz}$ ($f_{c2} = 26\text{ kHz}$).
  - Kanal 3: $28 - 32\text{ kHz}$ ($f_{c3} = 30\text{ kHz}$).
- **Kasus 2 (Dengan Guard Band):** 5 saluran $100\text{ kHz}$ + guard band $10\text{ kHz}$:
  $$B_{\text{link}} = (5 \times 100) + (4 \times 10) = 500 + 40 = 540\text{ kHz}$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Diberikan link transmisi dengan rentang frekuensi 100 kHz hingga 220 kHz (lebar pita 120 kHz). Berapa banyak kanal berlebar pita 20 kHz yang dapat ditransmisikan jika disyaratkan guard band sebesar 5 kHz antar-kanal?
> > [!success]- Jawaban
> > Gunakan rumus: $B_{\text{link}} = N \cdot B_{\text{ch}} + (N - 1) \cdot B_g \implies 120 = 20N + 5(N - 1) = 25N - 5$.  
> > $25N = 125 \implies N = 5\text{ kanal}$.
> 2. Pada kasus 5 kanal di atas, sebutkan alokasi rentang frekuensi untuk kanal ke-1 dan kanal ke-2 jika transmisi dimulai dari 100 kHz!
> > [!success]- Jawaban
> > - Kanal 1: $100 - 120\text{ kHz}$.  
> > - Guard band 1: $120 - 125\text{ kHz}$.  
> > - Kanal 2: $125 - 145\text{ kHz}$.

Detail lengkap: [[KDJK#2.4 Contoh Soal dan Kalkulasi Numerik Spektrum FDM|baca versi asli]]

---

## 🟡 3.1 Prinsip WDM: FDM Versi Optik dalam Serat Kaca  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> WDM adalah FDM pada spektrum optik inframerah di dalam serat optik kaca silika. Berbagai sumber laser memancarkan panjang gelombang berbeda ($\lambda_1, \dots, \lambda_N$). Prisma/kisi difraksi pasif menggabungkan dan membiaskan kembali berkas cahaya berdasarkan hukum dispersi optik.

- Relasi fisik gelombang optik:
  $$\lambda = \frac{c}{n \cdot f}$$
  Di mana $c \approx 3 \times 10^8\text{ m/s}$, $n \approx 1.45 - 1.5$ (indeks bias inti kaca silika).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa beberapa berkas laser dengan panjang gelombang berbeda dapat merambat bersamaan di dalam satu inti serat optik tanpa saling mengganggu?
> > [!success]- Jawaban
> > Karena prinsip ortogonalitas gelombang elektromagnetik optik; di media linier seperti silika serat optik, foton-foton dari panjang gelombang yang berbeda tidak berinteraksi langsung satu sama lain, sehingga masing-masing berlaku independen seperti kanal sirkuit fisik terpisah.

Detail lengkap: [[KDJK#3.1 Prinsip WDM: FDM Versi Optik dalam Serat Kaca|baca versi asli]]

---

## 🟡 3.2 Konsentrasi Kapasitas Ekstrem dan DWDM  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Dense WDM (DWDM) mempersempit spasi kanal optik hingga $0.8\text{ nm}$ ($100\text{ GHz}$) atau $0.4\text{ nm}$ ($50\text{ GHz}$) standar ITU-T. Satu helai serat optik mampu membawa 80–160 panjang gelombang berkecepatan $\ge 100\text{ Gbps}$ per kanal, melipatgandakan throughput total hingga puluhan Terabit/detik ($\ge 16\text{ Tbps}$).

- **Contoh Konsolidasi SONET OC-48:**
  $$16\text{ kanal} \times 2.5\text{ Gbps} = 40\text{ Gbps}$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika sistem DWDM mentransmisikan 80 kanal panjang gelombang pada satu serat optik di mana masing-masing kanal membawa laju data 100 Gbps, berapakah kapasitas transmisi total agregat serat optik tersebut?
> > [!success]- Jawaban
> > $\text{Kapasitas Agregat} = 80 \times 100\text{ Gbps} = 8000\text{ Gbps} = 8\text{ Tbps}$ (Terabit per detik).

Detail lengkap: [[KDJK#3.2 Konsentrasi Kapasitas Ekstrem dan Dense WDM (DWDM)|baca versi asli]]

---

## 🟡 4.1 Prinsip TDM dan Konsep Slot Waktu  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> TDM membagi waktu saluran ke dalam *time slots* berdurasi sangat singkat secara periodik. Diilustrasikan oleh sakelar komutator putar (*rotary commutator*). Syarat: Laju data link harus melebihi jumlah laju data seluruh sumber ($R_{\text{link}} \ge \sum R_i$).

- Siklus lengkap slot waktu dari seluruh pengguna membentuk satu kesatuan unit **Frame TDM**.
- Pada Synchronous TDM, alokasi slot bersifat statis (tetap dialokasikan walau pengguna diam/idle).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa syarat laju data fisik link transmisi ($R_{\text{link}}$) pada sistem TDM agar tidak terjadi penumpukan data di sisi multiplexer?
> > [!success]- Jawaban
> > Laju data link harus lebih besar atau sama dengan jumlah laju data seluruh stasiun masukan ($R_{\text{link}} \ge \sum_{i=1}^N R_i$).

Detail lengkap: [[KDJK#4.1 Prinsip Time-Division Multiplexing dan Konsep Slot Waktu|baca versi asli]]

---

## 🟡 4.2 Struktur Pembingkaian dan Mekanisme Sinkronisasi TDM  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Aliran bit TDM tidak memiliki karakter pemisah antar-slot. Meleset 1 bit saja membuat penerima salah memetakan seluruh pengguna. Ditambahkan **Framing Bit** di awal frame dengan pola terdefinisi (mis. `1 0 1 0...`) agar penerima mengunci batas frame (*synchronization lock*).

- Pemancar menyisipkan 1 bit framing per frame.
- Penerima memantau bit pertama frame berurutan; jika cocok dengan pola bolak-balik `1, 0, 1, 0`, batas frame terkunci sempurna.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa bahaya fatal jika penerima TDM kehilangan sinkronisasi batas frame (*frame synchronization loss*)?
> > [!success]- Jawaban
> > Penerima akan mengalami pergeseran slot (*slot misdirection*), di mana data milik pengguna A diserahkan ke pengguna B, data B ke C, dan seterusnya, merusak seluruh komunikasi.

Detail lengkap: [[KDJK#4.2 Struktur Pembingkaian (Framing) dan Mekanisme Sinkronisasi|baca versi asli]]

---

## 🔴 4.3 Contoh Soal Numerik TDM: Byte-Interleaving vs Bit-Interleaving  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Menghitung parameter kuantitatif frame TDM: *Frame Size*, *Frame Rate*, *Frame Duration*, *Link Bit Rate*, dan *Bit Duration* untuk variasi *byte-interleaving* dan *bit-interleaving*.

- **Kasus 1: 4 Kanal @ 100 byte/s (Byte-Interleaving 1 byte/slot):**
  - Ukuran Frame: $4\text{ kanal} \times 1\text{ byte} = 4\text{ byte} = 32\text{ bit}$.
  - Laju Frame (*Frame Rate*): $100\text{ frame/detik}$ (karena tiap frame mengambil 1 byte/s).
  - Durasi Frame ($T_f$): $\frac{1}{100} = 0.01\text{ detik} = 10\text{ ms}$.
  - Laju Bit Link ($R_{\text{link}}$): $100\text{ frame/s} \times 32\text{ bit/frame} = 3200\text{ bps} = 3.2\text{ kbps}$.
- **Kasus 2: 4 Kanal @ 100 kbps (Slot 2-bit):**
  - Ukuran Frame: $4 \times 2\text{ bit} = 8\text{ bit} = 1\text{ byte}$.
  - Laju Frame: $\frac{100{,}000\text{ bit/s}}{2\text{ bit/frame}} = 50{,}000\text{ frame/detik}$.
  - Durasi Frame ($T_f$): $\frac{1}{50{,}000} = 20\ \mu\text{s}$.
  - Laju Bit Link ($R_{\text{link}}$): $50{,}000 \times 8\text{ bit} = 400\text{ kbps}$.
  - Durasi Bit ($T_b$): $\frac{20\ \mu\text{s}}{8\text{ bit}} = 2.5\ \mu\text{s}$.

> [!important] Rumus Kunci Parameter TDM
> $$\text{Frame Rate} = \frac{\text{Data Rate per Channel}}{\text{Bits per Slot}}, \quad T_f = \frac{1}{\text{Frame Rate}}, \quad R_{\text{link}} = \text{Frame Rate} \times \text{Frame Size}$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Tiga saluran masukan masing-masing berkecepatan 2 Mbps dimultiplex menggunakan TDM dengan slot 1 bit per saluran. Ditambahkan 1 bit framing per frame. Berapakah laju bit link transmisi total?
> > [!success]- Jawaban
> > 1. Laju frame $= \frac{2\text{ Mbps}}{1\text{ bit/frame}} = 2{,}000{,}000\text{ frame/detik}$.  
> > 2. Ukuran frame $= (3 \times 1\text{ bit}) + 1\text{ bit framing} = 4\text{ bit/frame}$.  
> > 3. Laju bit link $= 2{,}000{,}000\text{ frame/s} \times 4\text{ bit/frame} = 8\text{ Mbps}$.
> 2. Pada kasus di atas, berapakah durasi satu buah frame TDM?
> > [!success]- Jawaban
> > $T_f = \frac{1}{2{,}000{,}000\text{ frame/s}} = 0.5\ \mu\text{s} = 500\text{ ns}$.

Detail lengkap: [[KDJK#4.3 Contoh Soal Numerik TDM: Byte-Interleaving vs Bit-Interleaving|baca versi asli]]

---

## 🔴 4.4 Sistem Transmisi Digital T-1 Carrier dan Hierarki DS-1  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Fondasi transmisi digital telekomunikasi (AT&T/Amerika Utara): mengonsolidasikan **24 kanal suara PCM 64 kbps**. Satu frame memuat **193 bit** ($1\text{ framing bit} + 24 \times 8\text{ bit}$). Dipancarkan pada $8000\text{ frame/s}$ menghasilkan laju standar **DS-1: $1.544\text{ Mbps}$**. Standar Eropa/Indonesia adalah **E-1: $2.048\text{ Mbps}$** (32 time slots).

- **Struktur Frame T-1:**
  $$\text{Ukuran Frame} = 1\text{ framing bit} + (24\text{ kanal} \times 8\text{ bit/kanal}) = 193\text{ bit/frame}$$
- **Kalkulasi Laju Bit DS-1:**
  $$R_{\text{T-1}} = 193\text{ bit/frame} \times 8000\text{ frame/detik} = 1{,}544{,}000\text{ bps} = 1.544\text{ Mbps}$$
  - Durasi Frame: $T_{\text{frame}} = \frac{1}{8000} = 125\ \mu\text{s}$.
  - Durasi Bit: $T_{\text{bit}} = \frac{125\ \mu\text{s}}{193\text{ bit}} \approx 0.647\ \mu\text{s}$.
- **Hierarki Sinyal Digital DS:**
  - **DS-0:** $1$ kanal suara $= 64\text{ kbps}$.
  - **DS-1 (T-1):** $24$ kanal DS-0 $= \mathbf{1.544\text{ Mbps}}$.
  - **DS-2 (T-2):** $4$ kanal DS-1 ($96$ kanal DS-0) $= \mathbf{6.312\text{ Mbps}}$.
  - **DS-3 (T-3):** $28$ kanal DS-1 ($672$ kanal DS-0) $= \mathbf{44.736\text{ Mbps}}$.
  - **DS-4 (T-4):** $168$ kanal DS-1 ($4032$ kanal DS-0) $= \mathbf{274.176\text{ Mbps}}$.
- **Komparasi E-1 (Eropa / Indonesia):**
  $$32\text{ time slots} \times 8\text{ bit} \times 8000\text{ frame/s} = 256\text{ bit} \times 8000 = \mathbf{2.048\text{ Mbps}}$$
  *(Terdiri dari 30 kanal suara pengguna + 1 slot sinkronisasi slot 0 + 1 slot pensinyalan slot 16)*.

> [!warning] Jebakan & Sering Tertukar
> - Jangan sampai lupa menjumlahkan **1 bit framing** pada frame T-1 ($24 \times 8 = 192$, ditambah 1 menjadi **193 bit**). Jika lupa, hasil perkaliannya menjadi $1.536\text{ Mbps}$ (salah!).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa sistem transmisi digital T-1 harus memancarkan tepat 8000 frame setiap detiknya?
> > [!success]- Jawaban
> > Karena sinyal suara analog dasar disampel pada laju Nyquist $8000\text{ cuplikan/detik}$ ($2 \times 4\text{ kHz}$). Agar suara mengalir kontinu secara real-time tanpa delay buffering, setiap sampel baru dari 24 pengguna harus langsung dimuat ke dalam frame yang dikirim 8000 kali per detik.
> 2. Berapakah jumlah kanal percakapan suara pengguna aktual yang dibawa oleh sistem carrier E-1 dibandingkan T-1?
> > [!success]- Jawaban
> > T-1 membawa **24 kanal suara pengguna**, sedangkan E-1 membawa **30 kanal suara pengguna** (dari total 32 slot waktu, 2 slot dialokasikan khusus untuk sinkronisasi dan pensinyalan kontrol).

Detail lengkap: [[KDJK#4.4 Sistem Transmisi Digital T-1 Carrier dan Hierarki DS-1|baca versi asli]]

---

## 🔴 4.5 Synchronous TDM vs Statistical TDM  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Synchronous TDM mengalokasikan slot waktu kaku: jika pengguna tidak mengetik, slot dikirim kosong (*wasted bandwidth*). Statistical TDM (Asynchronous TDM) mengalokasikan slot secara dinamis hanya untuk pengguna aktif; mengeliminasi slot kosong tapi wajib menambahkan header alamat pengirim (*address overhead*).

- **Synchronous TDM:**
  - Pemetaan posisi slot ke nomor terminal bersifat deterministik (tanpa header alamat).
  - Sangat buruk untuk lalu lintas komputer yang bersifat *bursty* (tersendat-sendat).
- **Statistical TDM (Multiplexing Statistik):**
  - Multiplexer hanya mengumpulkan data dari terminal yang memiliki antrean data.
  - Setiap potongan data ditempeli label identitas terminal (misal `A1`, `B2`).
  - Laju bit link dapat dirancang jauh lebih rendah dari $\sum R_{\text{peak}}$, menghemat biaya sewa link operator secara dramatis.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa Statistical TDM wajib menyematkan header alamat terminal pada setiap slot data sedangkan Synchronous TDM tidak memerlukannya?
> > [!success]- Jawaban
> > Pada Synchronous TDM, identitas terminal diketahui secara implisit berdasarkan urutan posisi slot waktu di dalam frame. Pada Statistical TDM, slot dialokasikan secara dinamis hanya untuk yang aktif, sehingga demultiplexer di penerima membutuhkan header alamat eksplisit untuk mengetahui ke terminal mana data harus diarahkan.
> 2. Pada jenis lalu lintas transmisi seperti apa Statistical TDM memberikan penghematan lebar pita paling signifikan dibandingkan Synchronous TDM?
> > [!success]- Jawaban
> > Pada lalu lintas data komputer yang bersifat *bursty* (transmisi melonjak sesekali diselingi periode hening yang lama, seperti web browsing dan sesi terminal interaktif).

Detail lengkap: [[KDJK#4.5 Synchronous TDM vs Statistical TDM (Multiplexing Statistik)|baca versi asli]]

---

## 🟢 5.1 Taksonomi Jaringan: Broadcast vs Switched Networks  ·  ⏱ ±1 menit
> [!abstract] Inti (TL;DR)
> *Broadcast Networks*: seluruh stasiun berbagi satu media fisik bersama (radio TV/FM, bus Ethernet lama). *Switched Networks*: stasiun ujung terhubung melalui simpul sakelar perantara (*switches*) yang merutekan data secara terarah ke stasiun tujuan spesifik.

Detail lengkap: [[KDJK#5.1 Taksonomi Jaringan Komunikasi: Broadcast vs Switched Networks|baca versi asli]]

---

## 🔴 5.2 Komparasi Paradigma: Circuit Switching vs Packet Switching  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Dua filosofi bertolak belakang: *Circuit Switching* membentuk saluran fisik terdedikasi end-to-end sebelum bicara (*call setup*), menjamin kapasitas konstan dan nol antrean (cocok untuk suara telepon). *Packet Switching* memecah pesan menjadi paket-paket diskret yang bersaing memperebutkan buffer router (*store-and-forward*), efisiensi saluran maksimal tapi rentan delay antrean.

| Dimensi Rekayasa | Pensaklaran Sirkuit (*Circuit Switching*) | Pensaklaran Paket (*Packet Switching*) |
| :--- | :--- | :--- |
| **Pemesanan Jalur** | Wajib reservasi sirkuit fisik terdedikasi di awal | Tanpa pemesanan sirkuit fisik (paket dikirim mandiri) |
| **Pemanfaatan Saluran** | Sumber daya dicadangkan eksklusif (boros jika hening) | Sumber daya dibagi bersama dinamis (*statistical multiplexing*) |
| **Karakteristik Tunda** | Ada delay setup di awal, **nol queuing delay saat transfer** | Tidak ada delay setup sirkuit fisik, **ada queuing delay & jitter** |
| **Kapasitas Transmisi** | Bandwidth terjamin konstan (*guaranteed QoS*) | Bandwidth dinamis (*best-effort* / elastis) |
| **Perilaku Kelebihan Beban**| Menolak panggilan baru (*call blocking* / nada sibuk) | Paket tertunda di antrean buffer; dibuang jika buffer penuh |
| **Aplikasi Tipikal** | Jaringan Telepon PSTN, ISDN | Jaringan Internet (IP), LAN Ethernet |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa yang terjadi pada jaringan Circuit Switching ketika seluruh crosspoint atau sirkuit trunk terisi penuh dan ada panggilan baru masuk? Bandingkan dengan Packet Switching!
> > [!success]- Jawaban
> > Pada Circuit Switching, panggilan baru akan langsung ditolak/diblokir (*call blocked*, terdengar nada sibuk). Pada Packet Switching, paket baru tidak langsung ditolak melainkan ditampung di antrean buffer router (mengakibatkan lonjakan delay antrean) dan hanya akan dibuang jika buffer telah penuh (*buffer overflow*).
> 2. Mengapa komunikasi suara real-time secara historis dirancang di atas jaringan Circuit Switching dan bukan Packet Switching murni?
> > [!success]- Jawaban
> > Karena percakapan suara sangat sensitif terhadap variasi keterlambatan waktu (*jitter*) dan paket hilang (*packet loss*). Circuit switching menjamin saluran terdedikasi bebas antrean dengan throughput dan penundaan yang konstan.

Detail lengkap: [[KDJK#5.2 Komparasi Paradigma: Circuit Switching vs Packet Switching|baca versi asli]]

---

## 🔴 5.3 Ragam Pensaklaran Paket: Datagram vs Virtual Circuit  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> *Datagram*: Tiap paket mandiri membawa alamat tujuan lengkap, dirutekan independen (bisa beda rute, bisa *out-of-order*, fondasi IP). *Virtual Circuit (VC)*: Membangun rute logis sebelum transfer, semua paket menyusuri rute yang sama berurutan menggunakan VCI pendek, tapi sumber daya fisik (buffer & kabel) **tetap dibagi pakai (*shared*) secara dinamis**!

- **Jaringan Datagram (Connectionless - IP):**
  - Tanpa fase *call setup*. Router mengevaluasi alamat IP tujuan pada setiap hop.
  - Sangat tahan banting: Jika ada router yang mati di tengah jalan, paket berikutnya otomatis mencari rute alternatif.
- **Jaringan Sirkuit Virtual (Connection-Oriented - X.25, Frame Relay, ATM, MPLS):**
  - Melewati 3 fase: Pembentukan VC, transfer data berlabel VCI, pembubaran VC.
  - Paket tiba teratur (*in-order*), header paket sangat pendek.
  - **Mengapa Disebut "Virtual"?** Karena bagi pengguna tampak seperti sirkuit pribadi, padahal secara fisik sakelar dan kabel tetap dibagi pakai bersama lalu lintas paket pengguna lain secara statistik!

> [!warning] Jebakan & Sering Tertukar
> - Sirkuit Virtual (VC) **BUKAN** sirkuit fisik! VC tidak mencadangkan frekuensi atau kabel secara eksklusif seperti circuit switching; jika lalu lintas jaringan padat, paket VC tetap bisa mengalami delay antrean di router.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa jaringan paket Datagram mampu bertahan hidup (*survive*) lebih baik dibanding Virtual Circuit saat terjadi kerusakan mendadak pada simpul router perantara?
> > [!success]- Jawaban
> > Karena pada Datagram setiap paket membawa alamat tujuan lengkap dan dievaluasi secara independen oleh router. Ketika suatu link mati, protokol perutean dinamis langsung mengalihkan paket-paket berikutnya ke rute alternatif. Pada Virtual Circuit, rusaknya simpul di sepanjang jalur VC akan memutuskan seluruh sirkuit virtual dan menuntut pembentukan koneksi ulang dari awal.
> 2. Apa keuntungan utama dari pemakaian Virtual Circuit Identifier (VCI) pendek pada header paket sirkuit virtual dibanding header IP datagram?
> > [!success]- Jawaban
> > Mengurangi overhead ukuran header paket dan mempercepat pemrosesan switching di hardware (router hanya perlu mencocokkan indeks VCI pada tabel switching lokal tanpa perlu pencarian rute *longest prefix match* yang rumit).

Detail lengkap: [[KDJK#5.3 Ragam Pensaklaran Paket: Datagram vs Virtual Circuit|baca versi asli]]

---

## 🔴 5.4 Arsitektur Sakelar Sirkuit: Space-Division vs Time-Division (TSI)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Sakelar *Space-Division* memisahkan jalur di ruang fisik: Crossbar butuh $N^2$ titik persilangan (*crosspoint*); Multistage Clos mereduksi crosspoint menjadi struktur non-blocking jika $k \ge 2n - 1$. Sakelar *Time-Division* (TSI - Time Slot Interchange) menukar posisi slot waktu digital di memori RAM penyangga menggunakan tabel memori kontrol.

- **Crossbar Switch:** Matriks $N$ input $\times N$ output membutuhkan:
  $$\text{Total Crosspoints} = N^2$$
  - Jika $N = 10{,}000$, dibutuhkan $10^8 = 100\text{ juta crosspoints}$ (sangat boros dan mahal!).
- **Multistage Switches (Clos Network):**
  - Membagi matriks menjadi 3 tahap: Input ($N/n$ sakelar ukuran $n \times k$), Tahap Tengah ($k$ sakelar ukuran $\frac{N}{n} \times \frac{N}{n}$), Output ($N/n$ sakelar ukuran $k \times n$).
  - **Teorema Clos Non-Blocking Sempurna:** Agar tidak pernah terjadi pemblokiran panggilan (*strictly non-blocking*):
    $$k \ge 2n - 1$$
- **Time Slot Interchange (TSI):**
  - Mengalirkan aliran frame TDM ke memori RAM:
    1. Slot data ditulis berurutan ke memori data: alamat $1 \to \text{Slot } 1$, alamat $2 \to \text{Slot } 2$, dst.
    2. Slot data dibaca keluar dalam urutan acak berdasarkan instruksi tabel *Control Memory* (misal baca alamat 3, lalu 1, lalu 4, lalu 2).
  - Berhasil menukar pengguna antar-slot waktu tanpa kabel silang fisik!

> [!important] Rumus Kunci Sakelar
> - Crossbar: $N^2$ crosspoints.
> - Clos strictly non-blocking: $k \ge 2n - 1$ (di mana $n$ adalah input per modul, $k$ adalah modul tengah).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah sentral telepon ingin menghubungkan 1000 saluran masukan ke 1000 saluran keluaran menggunakan sakelar Space-Division Crossbar matriks tunggal. Berapa banyak titik persilangan (crosspoint) yang wajib disediakan?
> > [!success]- Jawaban
> > $\text{Total Crosspoint} = N^2 = 1000^2 = 1{,}000{,}000\text{ crosspoints}$ (1 juta titik persilangan).
> 2. Bagaimana mekanisme Time Slot Interchange (TSI) memindahkan data dari Slot Waktu 1 ke Slot Waktu 3 pada saluran TDM keluaran?
> > [!success]- Jawaban
> > Data dari Slot Waktu 1 dituliskan ke alamat RAM 1 pada siklus tulis. Pada siklus baca untuk slot waktu keluaran ke-3, tabel *Control Memory* menginstruksikan pembacaan data langsung dari alamat RAM 1, sehingga data tersebut terpancar keluar tepat pada slot waktu ke-3.

Detail lengkap: [[KDJK#5.4 Arsitektur Sakelar Sirkuit: Space-Division vs Time-Division (TSI)|baca versi asli]]

---

## 🟡 6.1 Tiga Fase Komunikasi Telepon: Setup, Transfer, Teardown  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Panggilan telepon sirkuit wajib melewati 3 fase berurutan: (1) *Call Setup* (angkat gagang, pencarian rute, reservasi crosspoint sakelar, dering), (2) *Data/Voice Transfer* (bicara kontinu, penundaan murni propagasi), dan (3) *Call Teardown* (tutup gagang, pelepasan sumber daya sakelar).

```mermaid
sequenceDiagram
    autonumber
    actor A as Penelepon
    participant S as Sentral Telepon
    actor B as Penerima
    A->>S: Setup (Off-hook + Dialing)
    S->>B: Alokasi Sirkuit + Dering
    B->>S: Angkat Gagang (Answer)
    S-->>A: Sirkuit Tersambung
    Note over A,B: Fase Transfer Percakapan Kontinu
    A->>S: Teardown (On-hook)
    S->>B: Lepas Sirkuit
```

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa pada percakapan telepon berjarak dekat penundaan terasa pada saat memencet nomor (*dialing*) tetapi percakapan berlangsung tanpa jeda setelah diangkat?
> > [!success]- Jawaban
> > Karena fase *Call Setup* membutuhkan waktu untuk merambatkan sinyal kontrol dan mengalokasikan sakelar (*setup delay*). Begitu sirkuit terdedikasi terbentuk, fase transfer data berlangsung dengan penundaan rambat fisik murni tanpa ada waktu tunggu antrean.

Detail lengkap: [[KDJK#6.1 Tiga Fase Komunikasi Telepon: Setup, Transfer, dan Teardown|baca versi asli]]

---

## 🟡 6.2 Dikotomi Jaringan Pensinyalan vs Jaringan Transpor  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Jaringan telekomunikasi modern memisahkan dua fungsi: *Transport/Bearer Network* (pipa fisik transmisi serat optik/kabel yang murni membawa suara percakapan pelanggan) dan *Signaling Network* (jaringan paket data komputer berkecepatan tinggi yang membawa pesan kontrol setup/teardown secara out-of-band / CCS).

- *Common Channel Signaling* (CCS): Satu kanal paket data independen mengendalikan ribuan sirkuit percakapan suara.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa keuntungan pemisahan jaringan pensinyalan Common Channel Signaling (CCS) dari jaringan transmisi suara pengguna?
> > [!success]- Jawaban
> > Mencegah pembajakan nada frekuensi suara di jalur pengguna (*in-band phreaking*), mempercepat waktu pembangunan panggilan (*call setup time*), dan memungkinkan pertukaran pesan kendali cerdas tanpa mengganggu saluran suara pelanggan.

Detail lengkap: [[KDJK#6.2 Dikotomi Jaringan Pensinyalan (Signaling) vs Jaringan Transpor|baca versi asli]]

---

## 🔴 6.3 Arsitektur dan Tumpukan Protokol Signaling System 7 (SS7)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Standar internasional jaringan pensinyalan cerdas PSTN, GSM, dan ISDN. Terdiri dari tumpukan: **MTP Level 1–3** (transport pesan paket via STP), **ISUP** (kontrol dasar pembangunan/pelepasan panggilan), **SCCP** (penerjemahan alamat global / *Global Title Translation* layaknya DNS), dan **TCAP** (transaksi basis data: SMS, roaming, validasi HLR/VLR).

- **Tumpukan Protokol SS7:**
  - **MTP Level 1 (*Physical*):** Antarmuka fisik E-1 ($2.048\text{ Mbps}$), T-1 ($1.544\text{ Mbps}$), atau DS-0 ($64\text{ kbps}$).
  - **MTP Level 2 (*Data Link*):** Pengiriman pesan bebas galat antar-node bertetangga (CRC dan retransmisi).
  - **MTP Level 3 (*Network*):** Perutean pesan pensinyalan paket dan penanganan kongesti via node **Signaling Transfer Point (STP)**.
  - **ISUP (*ISDN User Part*):** Membangun, mengelola status dering, dan membubarkan sirkuit panggilan telepon.
  - **SCCP (*Signaling Connection Control Part*):** Menyediakan layanan pengalamatan tingkat lanjut. Menerjemahkan nomor telepon/digit menjadi Point Code (*Global Title Translation* - GTT) $\implies$ **analogi sistem DNS di Internet**.
  - **TCAP (*Transaction Capabilities Application Part*):** Layanan transaksi non-panggilan antar-basis data: autentikasi kartu SIM, pelacakan roaming (HLR/VLR), layanan SMS, dan nomor bebas pulsa (0800).

> [!important] Analogi Penting Protokol SS7
> - **ISUP** $\approx$ Mandor yang menyambung dan memutus kabel suara telepon.
> - **SCCP** $\approx$ Buku telepon pintar / DNS penerjemah alamat.
> - **TCAP** $\approx$ Kurir transaksi data basis data cerdas (SMS dan roaming).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Protokol pada lapisan SS7 manakah yang bertugas mengeksekusi pembangunan panggilan (call setup), sinyal dering, dan pemutusan sirkuit telepon?
> > [!success]- Jawaban
> > **ISUP (*ISDN User Part*)**.
> 2. Apa fungsi protokol SCCP pada SS7 dan mengapa ia dianalogikan menyerupai sistem DNS pada jaringan Internet?
> > [!success]- Jawaban
> > SCCP menyediakan fungsi *Global Title Translation* (GTT), yaitu menerjemahkan string nomor telepon dial global menjadi kode pengenal titik tujuan spesifik (*Point Code*) dari sentral sakelar SS7, persis seperti DNS menerjemahkan nama domain URL menjadi alamat IP numerik.

Detail lengkap: [[KDJK#6.3 Arsitektur dan Tumpukan Protokol Signaling System 7 (SS7)|baca versi asli]]

---

## 🟡 7.1 Arsitektur Jaringan Seluler Konvensional: BS, BSS, MSC, PSTN  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Membagi wilayah geografis menjadi sel-sel heksagonal untuk *frequency reuse*. Komponen: Base Station (BS/BTS - pemancar radio ke ponsel), Base Station Subsystem (BSS & BSC - pengendali frekuensi & handover lokal), Mobile Switching Center (MSC - sentral cerdas pengatur mobilitas, billing, dan koneksi ke PSTN).

- Ponsel (MS) $\xrightarrow{\text{radio}}$ BTS $\to$ BSC (BSS) $\xrightarrow{\text{kabel}}$ MSC $\to$ PSTN.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa peran utama Mobile Switching Center (MSC) pada arsitektur jaringan telepon seluler konvensional?
> > [!success]- Jawaban
> > MSC bertindak sebagai otak pensaklaran: mengatur autentikasi pelanggan, pencatatan tagihan (*billing*), koordinasi perpindahan menara antar-sel (*handover/handoff*), dan menjadi jembatan penghubung panggilan ke jaringan telepon kabel publik (PSTN).

Detail lengkap: [[KDJK#7.1 Arsitektur Jaringan Seluler Konvensional: BS, BSS, MSC, dan PSTN|baca versi asli]]

---

## 🟡 7.2 Evolusi Seluler: 1G, 2G, hingga 3G Core Network  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> 1G: Suara analog FM (FDMA murni). 2G: Suara digital & SMS (GSM TDMA/CDMA, GPRS paket data dasar). 3G: Multimedia pita-lebar (UMTS/WCDMA). Jaringan inti 3G terbelah dua domain: Domain CS (MSC/GMSC untuk suara sirkuit) dan Domain PS (SGSN/GGSN untuk paket data internet IP).

- Domain CS: MSC (pensaklaran seluler) & GMSC (gerbang ke PSTN).
- Domain PS: SGSN (pelacak mobilitas sesi data) & GGSN (gerbang router ke Internet publik).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Komponen apa pada jaringan inti 3G (domain PS) yang bertindak sebagai gerbang router penghubung ke jaringan Internet publik?
> > [!success]- Jawaban
> > **GGSN (*Gateway GPRS Support Node*)**.

Detail lengkap: [[KDJK#7.2 Evolusi Seluler: 1G Analog, 2G Digital, hingga 3G Core Network|baca versi asli]]

---

## 🔴 7.3 Arsitektur Jaringan 4G LTE All-IP (Evolved Packet Core)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Merombak total telekomunikasi dengan menghapus domain *circuit-switched*. Menjadi **All-IP Network** berbasis **EPC (*Evolved Packet Core*)**. Suara dialirkan sebagai paket IP via VoLTE/IMS.

- **Komponen Inti 4G LTE (EPC):**
  - **eNodeB (*Evolved Node B*):** Menara pangkalan cerdas, menggabungkan BTS + BSC langsung di menara, memangkas latensi radio $< 10\text{ ms}$.
  - **MME (*Mobility Management Entity*):** Node pengendali utama pada **Control Plane**: autentikasi keamanan pengguna, pelacakan perangkat saat *idle*, manajemen *handover*.
  - **SGW (*Serving Gateway*):** Pintu gerbang pada **User Plane**: merutekan paket data IP antara eNodeB dan jaringan inti, bertindak sebagai jangkar mobilitas lokal.
  - **PGW (*Packet Data Network Gateway* - PDN GW):** Pintu gerbang utama ke Internet publik, melakukan alokasi alamat IP pengguna dan penegakan batas kecepatan (QoS).
  - **HSS (*Home Subscriber Server*):** Basis data pusat profil langganan dan kunci otentikasi SIM.

> [!important] Pembagian Tegas Control Plane vs User Plane pada 4G
> - **Control Plane (Pensinyalan):** Dikelola oleh **MME**.
> - **User Plane (Data Aktual):** Dialirkan melalui **SGW dan PGW**.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa arsitektur 4G LTE disebut sebagai arsitektur All-IP, dan bagaimana panggilan suara dilayani di jaringan 4G LTE?
> > [!success]- Jawaban
> > Disebut All-IP karena seluruh infrastruktur transmisi dan switching hanya membawa paket data berbasis protokol IP (domain sirkuit dihapus total). Panggilan suara dilayani sebagai paket data IP streaming berprioritas tinggi melalui teknologi VoLTE (*Voice over LTE*) yang dikendalikan oleh subsistem IMS (*IP Multimedia Subsystem*).
> 2. Manakah entitas pada Evolved Packet Core (EPC) 4G yang bertugas mengelola pensinyalan Control Plane dan melacak lokasi perangkat saat idle?
> > [!success]- Jawaban
> > **MME (*Mobility Management Entity*)**.

Detail lengkap: [[KDJK#7.3 Arsitektur Jaringan 4G LTE All-IP (Evolved Packet Core)|baca versi asli]]

---

## 🔴 7.4 Inovasi Fundamental Jaringan 5G (5G Service Enablers)  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> 5G melayani 3 pilar: eMBB (kecepatan multi-Gbps), URLLC (latensi $< 1\text{ ms}$ untuk otomotif/bedah), dan mMTC (1 juta perangkat IoT/$\text{km}^2$). Didukung mmWave ($24\text{--}30+\text{ GHz}$), Massive MIMO, Network Slicing, Grant-Free Access (1 langkah), serta pengkodean mutakhir LDPC dan Polar Codes.

- **Pita Frekuensi & mmWave:** Membuka frekuensi gelombang milimeter ($24 - 30+\text{ GHz}$). Karena $\lambda$ milimeter sangat kecil, ratusan elemen antena mini disusun dalam modul RFIC dengan spasi $d = \lambda/2 \approx 5\text{ mm}$ untuk teknologi transmisi berkas terarah (**Beamforming**).
- **Massive MIMO:** Menara memakai matriks antena skala besar ($64\text{T}64\text{R}$ s.d. $128\text{T}128\text{R}$) untuk *Spatial Multiplexing*.
- **Network Slicing:** Membagi infrastruktur fisik 5G menjadi potongan-potongan jaringan virtual logis independen dengan karakteristik QoS berbeda.
- **Grant-Free Access (1-Step Access):** Menggantikan prosedur jabat tangan 4G (*Grant-Based*, 3–4 langkah). Sensor IoT diizinkan langsung memancarkan data pada langkah pertama tanpa menunggu izin pemancar, memangkas latensi dan menghemat daya baterai.
- **Pengkodean Kanal Mutakhir 5G:**
  - **LDPC (*Low-Density Parity-Check*):** Standar untuk **Kanal Data Pengguna** 5G eMBB (dekode iteratif gigabit mendekati batas Shannon).
  - **Polar Codes (Kode Polar):** Standar untuk **Kanal Kontrol Pensinyalan** 5G (kode pertama yang secara matematis terbukti mencapai batas kapasitas Shannon).

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa perbedaan mendasar prosedur transmisi Grant-Based (4G) dan Grant-Free (5G) pada komunikasi perangkat sensor IoT?
> > [!success]- Jawaban
> > Grant-Based (4G) mewajibkan jabat tangan 3–4 langkah (kirim Scheduling Request $\to$ tunggu Uplink Grant $\to$ baru kirim data). Grant-Free (5G) mengizinkan perangkat memancarkan data langsung pada langkah pertama (1-step) tanpa izin awal, memangkas latensi sinyal dan menghemat konsumsi baterai IoT.
> 2. Sebutkan dua skema pengkodean kanal yang digunakan pada standar 5G New Radio (NR) beserta fungsi peruntukannya masing-masing!
> > [!success]- Jawaban
> > - **LDPC:** Digunakan untuk kanal data pengguna (*User Data Channel*).  
> > - **Polar Codes:** Digunakan untuk kanal kendali pensinyalan (*Control Signaling Channel*).

Detail lengkap: [[KDJK#7.4 Inovasi Fundamental Jaringan 5G (5G Service Enablers)|baca versi asli]]

---

## 🟡 7.5 Studi Kasus Terapan: Identifikasi Lokasi Seluler  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Ponsel dapat dilokalisasi tanpa GPS via parameter menara seluler: **MCC** (Kode Negara, misal 510 Indonesia), **MNC** (Kode Operator, misal 10 Telkomsel, 01 Indosat), **LAC** (Wilayah Lokal BSC/MSC), dan **CID** (Pengenal Unik Sektor Antena Menara BTS).

- Kombinasi `(MCC, MNC, LAC, CID)` dicocokkan ke basis data koordinat geografis (*Cell Locator Database*) untuk triangulasi posisi instan di area perkotaan/dalam ruangan.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Jika sebuah perangkat telemetri membaca parameter jaringan seluler: `MCC=510, MNC=10`, di negara manakah dan di jaringan operator apakah perangkat tersebut sedang beroperasi?
> > [!success]- Jawaban
> > Beroperasi di **Indonesia** ($\text{MCC}=510$) pada jaringan operator **Telkomsel** ($\text{MNC}=10$).

Detail lengkap: [[KDJK#7.5 Studi Kasus Terapan: Identifikasi Lokasi Seluler (MCC, MNC, LAC, CID)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 5

> [!question]- 1. Sebuah sistem transmisi FDM menggabungkan 4 saluran informasi masing-masing berlebar pita 25 kHz. Jika di antara saluran disisipkan guard band sebesar 4 kHz, berapakah lebar pita total link minimum yang dibutuhkan?
> A. 100 kHz  
> B. 112 kHz  
> C. 116 kHz  
> D. 124 kHz  
> > [!success]- Jawaban: B
> > Jumlah saluran $N = 4 \implies$ jumlah guard band $= 4 - 1 = 3$ buah.  
> > $B_{\text{link}} = (4 \times 25\text{ kHz}) + (3 \times 4\text{ kHz}) = 100\text{ kHz} + 12\text{ kHz} = 112\text{ kHz}$.

> [!question]- 2. Berapakah jumlah bit total dalam satu frame transmisi digital T-1 Carrier standar (DS-1)?
> A. 192 bit  
> B. 193 bit  
> C. 256 bit  
> D. 24 bit  
> > [!success]- Jawaban: B
> > Terdiri dari 24 slot kanal suara $\times$ 8 bit ($= 192\text{ bit}$) ditambah tepat 1 bit framing di permulaan frame, menghasilkan total **193 bit/frame**.

> [!question]- 3. Pernyataan manakah yang PALING TEPAT mengenai pensaklaran paket Sirkuit Virtual (Virtual Circuit)?
> A. Seluruh paket membawa alamat global lengkap dan dirutekan secara independen  
> B. Sumber daya fisik kabel dan penyangga sakelar dicadangkan eksklusif untuk satu panggilan  
> C. Seluruh paket menyusuri rute logis yang sama berurutan, namun sumber daya fisik tetap dibagi pakai bersama  
> D. Tidak memerlukan fase pembentukan koneksi awal (call setup)  
> > [!success]- Jawaban: C
> > Virtual Circuit membangun jalur logis di awal sehingga paket tiba berurutan dengan label VCI lokal, tetapi secara fisik sumber daya jaringan tetap dibagi pakai dinamis (*statistical sharing*), bukan sirkuit terdedikasi eksklusif.

> [!question]- 4. Pada tumpukan protokol SS7, komponen manakah yang bertugas melakukan penerjemahan nomor telepon global menjadi Point Code sentral sakelar (analog dengan sistem DNS di Internet)?
> > [!success]- Jawaban
> > **SCCP (*Signaling Connection Control Part*)** melalui fungsi *Global Title Translation* (GTT).

> [!question]- 5. Sebutkan dua entitas jaringan 4G LTE EPC yang memisahkan arsitektur Control Plane dan User Plane!
> > [!success]- Jawaban
> > - **Control Plane:** Dikelola oleh **MME (*Mobility Management Entity*)**.  
> > - **User Plane:** Dikelola oleh **SGW (*Serving Gateway*)** (dan PGW).

---

## ✅ Checklist Pemahaman Pertemuan 5
- [ ] Menguasai rumus perhitungan bandwidth FDM dengan *guard bands* ($N-1$).
- [ ] Menghafal hierarki FDM Telco: Voice ($4\text{ kHz}$), Group ($48\text{ kHz}$), Supergroup ($240\text{ kHz}$), Mastergroup ($2.52\text{ MHz}$).
- [ ] Menguasai struktur dan kalkulasi frame T-1: $193\text{ bit}$, $8000\text{ frame/s}$, $1.544\text{ Mbps}$, serta perbedaannya dengan E-1 ($2.048\text{ Mbps}$).
- [ ] Memahami perbedaan operasional dan trade-off antara Synchronous TDM dan Statistical TDM.
- [ ] Menguasai perbandingan komprehensif *Circuit Switching* vs *Packet Switching* (Datagram vs Virtual Circuit).
- [ ] Memahami prinsip kerja sakelar *Space-Division* (Crossbar $N^2$, Clos $k \ge 2n-1$) dan *Time-Division* (TSI RAM).
- [ ] Memahami pemisahan jaringan pensinyalan dan tumpukan SS7: MTP, ISUP, SCCP (GTT / DNS), TCAP.
- [ ] Menguasai arsitektur 4G LTE EPC (eNodeB, MME, SGW, PGW, HSS) dan VoLTE.
- [ ] Memahami inovasi 5G: mmWave, Massive MIMO, *Network Slicing*, *Grant-Free Access*, serta pengkodean LDPC dan Polar Codes.
- [ ] Mengenal parameter identifikasi seluler: MCC, MNC, LAC, CID.
