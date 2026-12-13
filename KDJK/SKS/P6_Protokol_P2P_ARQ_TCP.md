---
title: "Pertemuan 6: Protokol Peer-to-Peer, ARQ, dan Layanan TCP"
course: "KDJK"
tags: [course/kdjk, type/sks, semester-5]
---

# 📚 Pertemuan 6: Protokol Peer-to-Peer, ARQ, dan Layanan TCP

> [!info] Peta Kilat Pertemuan 6 · ⏱ Estimasi Baca: ±25 menit
> Modul ini membahas mekanisme keandalan komunikasi antar-entitas sejajar (*Peer-to-Peer*):
> 1. **Model Layanan & Prinsip End-to-End (Subbab 1):** Hubungan SDU-PDU, *Connection-Oriented* vs *Connectionless*, adaptasi ukuran (Segmentasi/Pemblokiran), dan argumen Saltzer mengapa kendali kesalahan utama harus berada di *End-to-End*.
> 2. **Keluarga Protokol ARQ (Subbab 2):** Mekanisme deteksi galat dan retransmisi otomatis:
>    - **Stop-and-Wait (SW):** 1-bit nomor urut modulo-2, efisiensi hancur pada *Delay-Bandwidth Product* tinggi ($\eta \approx \frac{1-P_f}{1+L}$).
>    - **Go-Back-N (GBN):** Pipelining jendela pengirim $W_s \le 2^m - 1$, penerima tanpa buffer ($W_r = 1$), penalti retransmisi mundur $\eta \approx \frac{1-P_f}{1+L \cdot P_f}$.
>    - **Selective Repeat (SR):** Retransmisi tunggal via NAK, buffer penerima $W_r = W_s \le 2^{m-1}$, efisiensi independen dari delay ($\eta \approx 1 - P_f$).
> 3. **Fungsi Adaptasi Jaringan (Subbab 3):**
>    - *Flow Control:* Ambang batas X-OFF $\ge 2 \cdot T_{\text{prop}} \cdot R\text{ bit}$ dan kontrol jendela kredit izin.
>    - *Timing Recovery:* Playout buffer ($T_{\text{max}}$), masalah *starvation* vs *overflow*, serta protokol RTP.
>    - *TCP Reliable Stream:* Paradigma *byte stream*, jabat tangan 3-arah (`SYN` / `SYN-ACK` / `ACK`), pemutusan teratur `FIN`, jendela teriklankan $W_A = W_R - (R_{\text{new}} - R_{\text{last}})$, dan RTO adaptif Jacobson ($t_{\text{out}} = t_{\text{RTT}} + 4 d_{\text{RTT}}$).

> [!important] 10 Hal Wajib Hafal Pertemuan 6
> 1. **Batas Jendela Go-Back-N:** Untuk nomor urut $m$ bit (modulo $2^m$), batas jendela pengirim adalah $W_s \le \mathbf{2^m - 1}$. Jika $W_s = 2^m$, penerima tidak dapat membedakan frame baru dari retransmisi frame lama saat seluruh ACK musnah!
> 2. **Batas Jendela Selective Repeat:** Batas total jendela adalah $W_s + W_r \le \mathbf{2^m}$. Untuk implementasi simetris ($W_s = W_r$), batas masing-masing jendela adalah $W_s = W_r \le \mathbf{2^{m-1}} = \frac{2^m}{2}$.
> 3. **Efisiensi Asimtotik ARQ:**
>    - Stop-and-Wait: $\eta_{SW} \approx \frac{1 - P_f}{1 + L}$ di mana $L = \frac{2 t_{\text{prop}} R}{n_f}$.
>    - Go-Back-N: $\eta_{GBN} \approx \frac{1 - P_f}{1 + L \cdot P_f}$.
>    - Selective Repeat: $\eta_{SR} \approx \mathbf{1 - P_f}$ (bebas dari penalti delay $L$!).
> 4. **Prinsip End-to-End (Saltzer et al.):** Keandalan tidak dapat dijamin hanya oleh hop-by-hop (karena paket bisa korup di memori router perantara atau dibuang saat antrean penuh). Mendorong keandalan ke stasiun ujung (*smart edges, dumb fast core*) menjaga skalabilitas Internet.
> 5. **Stop-and-Wait Cukup 1-Bit Modulo 2:** Karena pengirim paling banyak hanya memiliki 1 frame yang belum terkonfirmasi (*at most one outstanding frame*), nomor urut biner 0 dan 1 sudah cukup mencegah duplikasi data dan ACK.
> 6. **Ambang Batas Aliran X-OFF:** Sisa ruang buffer kosong minimal sebelum mengirim sinyal X-OFF wajib $\mathbf{\ge 2 \cdot T_{\text{prop}} \cdot R\text{ bit}}$ untuk menampung bit yang sudah meluncur di pipa bolak-balik sebelum transmisi berhenti.
> 7. **Playout Buffer Waktu-Nyata:** Paket pertama sengaja ditahan selama penundaan jaringan maksimum ($T_{\text{max}}$). Hal ini memastikan paket-paket berikutnya tiba sebelum jadwal pemutarannya, mengeliminasi variasi keterlambatan (*jitter*).
> 8. **TCP Jabat Tangan 3-Arah:** (1) Klien kirim `SYN=1, Seq=x` $\to$ (2) Server balas `SYN=1, ACK=1, Seq=y, Ack=x+1` $\to$ (3) Klien balas `ACK=1, Ack=y+1, Seq=x+1`.
> 9. **Jendela Teriklankan TCP ($W_A$):** Dihitung penerima sebagai sisa buffer kosong: $W_A = W_R - (R_{\text{new}} - R_{\text{last}})$. Pengirim wajib membatasi bit yang sedang meluncur: $(S_{\text{recent}} - S_{\text{last}}) \le W_A$.
> 10. **RTO Adaptif Jacobson:** Batas waktu retransmisi dihitung dari rata-rata RTT ditambah 4 kali deviasi absolut: $t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$, dengan pemulusan EWMA $\alpha = 7/8$ dan $\beta = 3/4$.

---

## 🟡 1.1 Konsep Fundamental Entitas Peer-to-Peer dan Hubungan SDU-PDU  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Entitas pada lapisan yang sama (*peer*) berkomunikasi logis secara horizontal. Lapisan-$(n+1)$ menyerahkan Service Data Unit (SDU) ke lapisan-$n$. Lapisan-$n$ membungkusnya dengan header/trailer kendali menjadi Protocol Data Unit (PDU) untuk dikirimkan melalui layanan lapisan di bawahnya.

> [!important] Relasi Ukuran SDU dan PDU
> $$\text{Panjang PDU}_n = \text{Panjang SDU}_{n+1} + \text{Panjang Header}_n + \text{Panjang Trailer}_n$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa perbedaan fungsional antara SDU (Service Data Unit) dan PDU (Protocol Data Unit) pada arsitektur protokol berlapis?
> > [!success]- Jawaban
> > SDU adalah data murni pengguna yang diserahkan oleh lapisan atas ($(n+1)$) tanpa modifikasi. PDU adalah unit data lengkap yang dibentuk oleh lapisan lokal ($n$) setelah menambahkan header kendali dan trailer ke SDU tersebut untuk dipertukarkan antarentitas peer.

Detail lengkap: [[KDJK#1.1 Konsep Fundamental Entitas Peer-to-Peer dan Hubungan SDU-PDU|baca versi asli]]

---

## 🟡 1.2 Taksonomi Model Layanan: Connection-Oriented vs Connectionless  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> *Connection-Oriented* (seperti telepon / TCP): 3 fase (*setup, transfer, release*), alokasi buffer di awal, jaminan urutan (*in-sequence*). *Connectionless* (seperti pos surat / UDP/IP): tanpa inisialisasi, paket membawa alamat global lengkap, otonom, urutan tidak terjamin (*out-of-order*), kebal kegagalan simpul perantara.

| Parameter | Connection-Oriented (TCP) | Connectionless (UDP / IP) |
| :--- | :--- | :--- |
| **Fase Operasi** | 3 Fase (*Setup*, Transfer, *Release*) | Transmisi langsung seketika (1 Fase) |
| **Pemesanan Sumber Daya**| Buffer dan variabel status dialokasikan | Tidak ada reservasi memori |
| **Alamat pada Header** | Singkat (port lokal, nomor urut) | Panjang (alamat global sumber & tujuan penuh) |
| **Keteraturan Urutan** | Terjamin tiba berurutan | Berpotensi tiba teracak (*out-of-order*) |
| **Ketahanan Simpul Mati**| Koneksi putus jika router jalur mati | Tangguh; paket otomatis mencari rute baru |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa layanan tanpa koneksi (connectionless) memiliki latensi pengiriman pesan perdana yang lebih rendah dibanding layanan berorientasi koneksi?
> > [!success]- Jawaban
> > Karena layanan tanpa koneksi tidak memerlukan jabat tangan (*handshake*) pembentukan saluran awal yang memakan waktu satu atau lebih Round-Trip Time (RTT); paket pertama dapat langsung meluncur seketika ke jaringan.

Detail lengkap: [[KDJK#1.2 Taksonomi Model Layanan: Connection-Oriented vs Connectionless|baca versi asli]]

---

## 🟢 1.3 Karakteristik dan Batasan Ukuran serta Struktur Pesan  ·  ⏱ ±1 menit
> [!abstract] Inti (TL;DR)
> Ragam format data: *Single bit* (lapisan fisik), *Block of bytes* (unit pesan berbatas kaku seperti voice mail/file), dan *Byte stream* (aliran kontinu tanpa batas pesan aplikasi seperti voice call 64 kbps).

Detail lengkap: [[KDJK#1.3 Karakteristik dan Batasan Ukuran serta Struktur Pesan|baca versi asli]]

---

## 🟡 1.4 Mekanisme Segmentasi-Reassembly dan Pemblokiran-Unblocking  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> Menyesuaikan ukuran pesan aplikasi dengan batasan MTU saluran: *Segmentasi & Reassembly* memecah SDU raksasa menjadi potongan segmen kecil; *Pemblokiran & Unblocking* menggabungkan banyak pesan mini (misal ketukan 1 bita terminal) ke dalam 1 PDU besar untuk menghemat pemborosan overhead header.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Kapan suatu protokol jaringan memilih menerapkan mekanisme pemblokiran (blocking) alih-alih segmentasi?
> > [!success]- Jawaban
> > Ketika aplikasi menghasilkan pesan-pesan yang berukuran teramat kecil (misalnya 1 bita ketukan keyboard), di mana jika dikirim mandiri, overhead header (misal 40 bita) akan mendominasi dan memboroskan lebar pita jaringan.

Detail lengkap: [[KDJK#1.4 Mekanisme Segmentasi-Reassembly dan Pemblokiran-Unblocking|baca versi asli]]

---

## 🔴 1.5 Pengendalian Kesalahan End-to-End vs Hop-by-Hop  ·  ⏱ ±4 menit
> [!abstract] Inti (TL;DR)
> Debat arsitektur: Data Link Layer beroperasi *Hop-by-Hop* (kabel langsung, frame pasti urut, pemulihan lokal cepat). Transport Layer beroperasi *End-to-End* (jaringan multi-hop heterogen, paket bisa acak/hilang). Berdasarkan **Prinsip Argumen End-to-End Saltzer**, keandalan hakiki mutlak harus diselesaikan di stasiun ujung, menjaga inti router Internet tetap sederhana, cepat, dan skalabel (*smart edges, dumb core*).

- **Kelemahan Hop-by-Hop:** Transmisi bebas galat di kabel tidak menjamin paket aman dari korupsi memori internal router atau pembuangan antrean akibat kongesti sistem operasi.
- **Kelebihan End-to-End:** Mengurangi beban CPU router perantara, memungkinkan Internet berkembang tanpa batas.
- **Pengecualian:** Hop-by-hop tetap penting pada media dengan tingkat galat fisik sangat tinggi (link nirkabel / satelit) untuk pemulihan lokal yang cepat tanpa membebani RTT ujung-ke-ujung.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa keberadaan mekanisme pendeteksian galat yang sempurna di setiap link fisik hop-by-hop belum cukup untuk menjamin keandalan data ujung-ke-ujung (end-to-end)?
> > [!success]- Jawaban
> > Karena paket data masih dapat mengalami kerusakan di memori internal router perantara (*soft memory errors*) atau sengaja dibuang oleh sistem operasi router perantara ketika terjadi kehabisan buffer antrean (*congestion drop*).
> 2. Pada kondisi fisik saluran transmisi seperti apa kendali kesalahan hop-by-hop tetap wajib dipertahankan?
> > [!success]- Jawaban
> > Pada saluran dengan tingkat kesalahan bit inheren yang sangat tinggi atau waktu tunda propagasi ekstrem, seperti link radio nirkabel seluler dan tautan satelit.

Detail lengkap: [[KDJK#1.5 Analisis Komparatif: Pengendalian Kesalahan End-to-End vs Hop-by-Hop|baca versi asli]]

---

## 🟡 2.1 Hakikat dan Elemen Fundamental Sistem ARQ  ·  ⏱ ±2 menit
> [!abstract] Inti (TL;DR)
> ARQ (*Automatic Repeat Request*) menjamin keandalan transfer data melalui 4 pilar: (1) Kode deteksi galat (CRC), (2) Konfirmasi positif (ACK), (3) Konfirmasi negatif (NAK), dan (4) Timer batas waktu (*Timeout*).

- Tiga varian utama: Stop-and-Wait, Go-Back-N, dan Selective Repeat.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa peran vital dari mekanisme pewaktu batas (timeout timer) pada pemancar sistem protokol ARQ?
> > [!success]- Jawaban
> > Berfungsi sebagai pengaman jika frame informasi atau frame konfirmasi ACK musnah total di saluran. Tanpa timer, pemancar akan menunggu selamanya dalam kondisi kebuntuan (*deadlock*).

Detail lengkap: [[KDJK#2.1 Hakikat dan Elemen Fundamental Sistem ARQ|baca versi asli]]

---

## 🔴 2.2 Protokol Stop-and-Wait ARQ  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Pengirim memancarkan 1 frame, lalu berhenti menanti ACK sebelum mengirim frame berikutnya. Nomor urut 1-bit modulo-2 ($0$ dan $1$) terbukti cukup untuk frame dan ACK. Kelemahan fatal: efisiensi hancur pada kanal berkecepatan tinggi atau jarak jauh karena saluran menganggur menanti waktu rambat bolak-balik ($L \gg 1$).

- **Kebutuhan Nomor Urut Frame & ACK:**
  - Nomor urut frame ($S_{\text{last}}$) mencegah penerima menerima data duplikat saat ACK hilang.
  - Nomor urut ACK ($R_{\text{next}}$) mencegah pemancar salah menafsirkan ACK lama akibat *premature timeout*.
- **Waktu Siklus Transmisi ($t_0$):**
  $$t_0 = 2 t_{\text{prop}} + 2 t_{\text{proc}} + t_f + t_{\text{ack}} = 2 t_{\text{prop}} + 2 t_{\text{proc}} + \frac{n_f}{R} + \frac{n_a}{R}$$
- **Efisiensi Kanal Bebas Galat ($\eta_0$):**
  $$\eta_0 = \frac{1 - \frac{n_o}{n_f}}{1 + \frac{n_a}{n_f} + \frac{2(t_{\text{prop}} + t_{\text{proc}})R}{n_f}} \approx \frac{1}{1 + L}$$
  Di mana $L = \frac{2 t_{\text{prop}} R}{n_f}$ adalah faktor *Delay-Bandwidth Product* yang dinormalisasi.
- **Efisiensi pada Kanal Bergalat Frame $P_f$:**
  $$\eta_{SW} = \eta_0 (1 - P_f) \approx \frac{1 - P_f}{1 + L}$$
  Di mana rata-rata jumlah transmisi hingga sukses adalah $E[N] = \frac{1}{1 - P_f}$.

> [!warning] Jebakan & Sering Tertukar
> - Mengapa pada saluran 1 Gbps antar-benua Stop-and-Wait efisiensinya $< 0.01\%$? Karena waktu transmisi frame $t_f$ hanya beberapa mikrodetik, sedangkan waktu tunggu rambat $2 t_{\text{prop}}$ mencapai ratusan milidetik. Pipa dibiarkan menganggur $99.99\%$ waktu!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Sebuah saluran transmisi memiliki laju data $R = 1\text{ Mbps}$, jarak $d = 1000\text{ km}$ ($t_{\text{prop}} = 5\text{ ms}$). Ukuran frame data $n_f = 1000\text{ bit}$. Abaikan pemrosesan dan ukuran ACK. Hitung efisiensi ideal Stop-and-Wait!
> > [!success]- Jawaban
> > 1. $t_f = \frac{n_f}{R} = \frac{1000}{10^6} = 1\text{ ms}$.  
> > 2. $t_0 = 2 t_{\text{prop}} + t_f = 2(5\text{ ms}) + 1\text{ ms} = 11\text{ ms}$.  
> > 3. $\eta_0 = \frac{t_f}{t_0} = \frac{1\text{ ms}}{11\text{ ms}} \approx 9.09\%$.  
> > (Atau $L = \frac{2(5\text{ ms})(10^6)}{1000} = 10 \implies \eta_0 = \frac{1}{1+10} = \frac{1}{11} \approx 9.09\%$).
> 2. Mengapa penomoran urut 1-bit (modulo-2: 0 dan 1) sudah mencukupi untuk mencegah seluruh duplikasi pada Stop-and-Wait ARQ?
> > [!success]- Jawaban
> > Karena pemancar Stop-and-Wait hanya diperbolehkan memiliki paling banyak 1 frame yang belum terkonfirmasi (*at most one outstanding frame*). Status sistem hanya berputar antara frame saat ini dan frame berikutnya.

Detail lengkap: [[KDJK#2.2 Protokol Stop-and-Wait ARQ|baca versi asli]]

---

## 🔴 2.3 Protokol Go-Back-N ARQ  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Menerapkan *pipelining* transmisi berkelanjutan selama jumlah frame belum terkonfirmasi $\le W_s$. Penerima **tidak memiliki buffer** ($W_r = 1$), membuang seluruh paket di luar urutan (*out-of-sequence*). Jika frame rusak, pemancar dipaksa mundur memancarkan ulang seluruh $W_s$ frame. Batas jendela pengirim: $W_s \le 2^m - 1$.

- **Jendela Geser Pengirim ($W_s$):**
  - Rentang pengiriman: $[S_{\text{last}}, S_{\text{last}} + W_s - 1]$.
  - ACK bersifat kumulatif: ACK $k$ mengonfirmasi seluruh frame $< k$.
- **Pembuktian Batas $W_s = 2^m - 1$:**
  - Jika $m = 2 \implies 2^m = 4$ (nomor $\{0, 1, 2, 3\}$).
  - Jika dipaksakan $W_s = 4$: Pemancar kirim frame 0, 1, 2, 3. Penerima menerima semua dan menunggu frame 0 berikutnya ($R_{\text{next}} = 0$).
  - Jika seluruh ACK musnah di saluran, pemancar mengalami timeout lalu mengirim ulang frame 0 lama.
  - Penerima melihat frame 0 dan **tidak bisa membedakan** apakah ini frame 0 baru siklus berikutnya atau frame 0 lama! Integritas data rusak permanen.
  - Solusi: $W_s \le 2^m - 1$ (maksimal 3 frame). Penerima menunggu frame 3; saat frame 0 lama tiba, penerima menolaknya karena $0 \ne 3$.
- **Efisiensi Go-Back-N ($\eta_{GBN}$):**
  $$\eta_{GBN} = \frac{1 - \frac{n_o}{n_f}}{1 + (W_s - 1)P_f} (1 - P_f) \approx \frac{1 - P_f}{1 + L \cdot P_f}$$
  - Syarat transmisi kontinu bebas menganggur: $W_s \ge 1 + L$.

> [!important] Rumus Batas Jendela GBN
> $$W_s \le 2^m - 1, \quad W_r = 1$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Suatu protokol Go-Back-N menggunakan nomor urut 3-bit pada header frame-nya. Berapakah ukuran maksimum jendela pengirim ($W_s$) yang diizinkan?
> > [!success]- Jawaban
> > $m = 3\text{ bit} \implies 2^m = 8$.  
> > Batas maksimum $W_s = 2^m - 1 = 8 - 1 = 7$.
> 2. Mengapa protokol Go-Back-N mengalami penurunan efisiensi yang sangat drastis ketika beroperasi pada kanal dengan laju kesalahan frame ($P_f$) yang tinggi?
> > [!success]- Jawaban
> > Karena penerima GBN membuang seluruh frame yang tiba di luar urutan ($W_r = 1$). Setiap kali ada 1 frame yang rusak, pemancar dipaksa memancarkan ulang seluruh $W_s$ frame di dalam jendela (penalti retransmisi $(W_s - 1)$ frame yang sebenarnya tiba utuh terbuang sia-sia).

Detail lengkap: [[KDJK#2.3 Protokol Go-Back-N ARQ|baca versi asli]]

---

## 🔴 2.4 Protokol Selective Repeat ARQ  ·  ⏱ ±5 menit
> [!abstract] Inti (TL;DR)
> Solusi optimal: Penerima memiliki buffer penerima ($W_r > 1$) untuk menampung frame *out-of-sequence*. Mengirimkan sinyal NAK untuk meminta retransmisi **hanya pada frame yang rusak secara tunggal**. Batas total jendela: $W_s + W_r \le 2^m$, sehingga untuk simetris $W_s = W_r \le 2^{m-1}$. Efisiensi optimal dan bebas penalti delay: $\eta_{SR} \approx 1 - P_f$.

- **Mekanisme Operasi:**
  - Frame 2 hilang, tetapi frame 3, 4, 5 tiba utuh $\implies$ penerima menampung frame 3, 4, 5 di buffer dan mengirim **NAK 2**.
  - Pengirim **hanya mentransmisikan ulang frame 2**. Frame 3, 4, 5 tidak dikirim ulang!
- **Teorema Batas Jendela Selective Repeat:**
  $$W_s + W_r \le 2^m$$
  - Jika jendela dibuat simetris ($W_s = W_r$):
    $$W_s = W_r \le 2^{m-1} = \frac{2^m}{2}$$
  - Bukti: Jika $m = 2 \implies 2^m = 4$. Jika $W_s = 3, W_r = 3$ ($3+3=6 > 4$), jendela penerima meluncur dari $\{0, 1, 2\}$ ke $\{3, 0, 1\}$. Jika seluruh ACK hilang dan pengirim mengirim ulang frame 0 lama, nomor 0 masuk ke jendela penerima $\{3, \mathbf{0}, 1\}$, memicu duplikasi fatal! Dengan $W_s = W_r = 2$ ($2+2=4 \le 4$), jendela penerima meluncur ke $\{2, 3\}$, sehingga frame 0 lama langsung ditolak.
- **Efisiensi Selective Repeat ($\eta_{SR}$):**
  $$\eta_{SR} = \left(1 - \frac{n_o}{n_f}\right) (1 - P_f) \approx 1 - P_f$$
  - Tidak dipengaruhi oleh produk delay-bandwidth $L$, selama $W_s \ge 1 + L$.

> [!important] Rumus Batas Jendela Selective Repeat
> $$W_s + W_r \le 2^m \implies W_s = W_r \le 2^{m-1}$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Pada protokol Selective Repeat dengan nomor urut 4-bit, berapakah batas maksimum ukuran jendela pengirim ($W_s$) dan jendela penerima ($W_r$) untuk konfigurasi simetris?
> > [!success]- Jawaban
> > $m = 4\text{ bit} \implies 2^m = 16$.  
> > Untuk konfigurasi simetris: $W_s = W_r \le 2^{m-1} = 2^{4-1} = 8$.
> 2. Mengapa formula efisiensi throughput Selective Repeat ($\eta_{SR} \approx 1 - P_f$) tidak memuat faktor delay-bandwidth product ($L$), berbeda dari Stop-and-Wait dan Go-Back-N?
> > [!success]- Jawaban
> > Karena Selective Repeat hanya mentransmisikan ulang persis frame yang mengalami kerusakan tanpa mengulang frame-frame lain dan tanpa menghentikan saluran, sehingga rata-rata waktu pengiriman per frame murni ditentukan oleh durasi frame tunggal dibagi probabilitas sukses ($t_f / (1-P_f)$).

Detail lengkap: [[KDJK#2.4 Protokol Selective Repeat ARQ|baca versi asli]]

---

## 🔴 2.5 Sintesis dan Komparasi Asimtotik Efisiensi Ketiga Protokol ARQ  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Perbandingan komparatif ketiga protokol: Stop-and-Wait (selalu lambat jika $L \gg 1$), Go-Back-N (bagus jika kanal bersih $P_f \to 0$, tapi jatuh bebas jika derau naik), dan Selective Repeat (tahan banting di segala kondisi).

| Parameter Evaluasi | Stop-and-Wait (SW) | Go-Back-N (GBN) | Selective Repeat (SR) |
| :--- | :--- | :--- | :--- |
| **Jendela Pengirim ($W_s$)** | $1$ | $\le 2^m - 1$ | $\le 2^{m-1}$ |
| **Jendela Penerima ($W_r$)** | $1$ | $1$ | $\le 2^{m-1}$ |
| **Penyangga Out-of-Order** | Tidak ada | Tidak ada (dibuang) | **Wajib Ada** (disimpan di buffer) |
| **Retransmisi saat Galat**| 1 frame setelah timeout | **Mundur $W_s$ frame** | **Hanya 1 frame yang rusak** |
| **Efisiensi Ideal ($P_f = 0$)**| $\frac{1}{1 + L}$ | $\approx 1$ | $\approx 1$ |
| **Efisiensi Kanal Bergalat** | $\frac{1 - P_f}{1 + L}$ | $\frac{1 - P_f}{1 + L \cdot P_f}$ | $\mathbf{1 - P_f}$ |
| **Kompleksitas Hardware** | Paling rendah | Rendah-Menengah | Tinggi (buffer & multi-timer) |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Diberikan kanal komunikasi dengan $L = 50$ dan probabilitas galat frame $P_f = 0.05$. Hitung dan bandingkan efisiensi Go-Back-N vs Selective Repeat!
> > [!success]- Jawaban
> > - Selective Repeat: $\eta_{SR} \approx 1 - P_f = 1 - 0.05 = \mathbf{0.95\ (95\%)}$.  
> > - Go-Back-N: $\eta_{GBN} \approx \frac{1 - P_f}{1 + L \cdot P_f} = \frac{1 - 0.05}{1 + (50 \times 0.05)} = \frac{0.95}{1 + 2.5} = \frac{0.95}{3.5} \approx \mathbf{0.271\ (27.1\%)}$.  
> > Selective Repeat unggul lebih dari 3.5 kali lipat!
> 2. Apa yang menyebabkan efisiensi Go-Back-N konvergen mendekati efisiensi Stop-and-Wait saat probabilitas kesalahan frame mendekati 1 ($P_f \to 1$)?
> > [!success]- Jawaban
> > Karena hampir setiap frame yang dikirimkan mengalami kerusakan, pemancar terus-menerus mengalami timeout dan mundur, sehingga sistem secara praktis hanya memancarkan satu demi satu frame layaknya Stop-and-Wait.

Detail lengkap: [[KDJK#2.5 Sintesis dan Komparasi Asimtotik Efisiensi Ketiga Protokol ARQ|baca versi asli]]

---

## 🔴 3.1 Pengendalian Aliran (Pacing and Flow Control)  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Mencegah pemancar membanjiri buffer penerima (*buffer overflow*). Skema Stop-and-Go menggunakan sinyal X-OFF/X-ON: ambang batas X-OFF wajib dikirim saat sisa buffer minimal $\ge 2 \cdot T_{\text{prop}} \cdot R\text{ bit}$. Skema berbasis jendela (*Window Flow Control*) mengatur laju transfer melalui pengembalian izin (*permits*).

- **Kalkulasi Ambang Batas Sinyal X-OFF:**
  - Sinyal X-OFF membutuhkan waktu $T_{\text{prop}}$ untuk merambat ke pemancar.
  - Bit data yang sudah meluncur sebelum pemancar menerima X-OFF membutuhkan $T_{\text{prop}}$ untuk tiba di penerima.
  - Total bit yang masih akan tiba di penerima setelah X-OFF dipicu:
    $$\text{Sisa Ruang Buffer Minimal} \ge 2 \cdot T_{\text{prop}} \cdot R \quad [\text{bit}]$$
  - Jika sisa buffer kurang dari nilai ini, penyangga dipastikan meluap (*overflow*) sebelum transmisi sempat berhenti!

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Suatu tautan komunikasi memiliki waktu propagasi satu arah $T_{\text{prop}} = 10\text{ ms}$ dan laju data $R = 10\text{ Mbps}$. Berapakah kapasitas sisa ruang buffer penerima minimum yang wajib tersisa saat sinyal X-OFF dipancarkan agar tidak terjadi buffer overflow?
> > [!success]- Jawaban
> > Sisa buffer minimum $= 2 \cdot T_{\text{prop}} \cdot R = 2 \times (10 \times 10^{-3}\text{ s}) \times (10 \times 10^6\text{ bps}) = 200{,}000\text{ bit} = 25\text{ KB}$.
> 2. Bagaimana mekanisme kendali aliran berbasis jendela (Window Flow Control) memperlambat laju transmisi pengirim tanpa harus memutuskan koneksi?
> > [!success]- Jawaban
> > Penerima menahan (*delay*) pengiriman frame ACK yang berfungsi sebagai izin transmisi (*permits*), sehingga pemancar terhenti sementara menunggu jendela geser meluncur maju.

Detail lengkap: [[KDJK#3.1 Pengendalian Aliran (Pacing and Flow Control)|baca versi asli]]

---

## 🟡 3.2 Pemulihan Pewaktuan Sinyal Isokron (Timing Recovery)  ·  ⏱ ±3 menit
> [!abstract] Inti (TL;DR)
> Layanan multimedia waktu-nyata (VoIP, video streaming) sensitif terhadap variasi waktu tunda antrean paket (*jitter*). Penerima menggunakan **Playout Buffer** dengan menunda pemutaran paket pertama sebesar $T_{\text{max}}$. Sinkronisasi jam mencegah *starvation* (penerima terlalu cepat) atau *overflow* (penerima terlalu lambat). RTP (RFC 3550) membawa timestamp dan sequence number di atas UDP.

- **Playout Buffer:** Paket 1 ditunda selama $T_{\text{max}} \implies$ paket-paket berikutnya tiba sebelum jadwalnya dan diputar seragam (*uniform playout*).
- **Desinkronisasi Jam:**
  - Detak penerima terlalu cepat $\implies$ buffer terkuras habis (**Buffer Starvation** / suara putus-putus).
  - Detak penerima terlalu lambat $\implies$ buffer meluap (**Buffer Overflow** / paket dibuang).
- **Metode Sinkronisasi:** Timestamp-based recovery (komparator + filter + VCO) atau Jam Jaringan Bersama (SONET / GPS).
- **RTP (*Real-Time Protocol*):** Beroperasi di atas UDP, membawa *Payload Type*, *Sequence Number*, dan *Timestamp*.

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Apa fungsi utama dari Playout Buffer pada aplikasi streaming video atau VoIP di penerima?
> > [!success]- Jawaban
> > Menyerap variasi penundaan antrean paket (*jitter*) dengan cara menahan paket pertama selama estimasi waktu tunda maksimum ($T_{\text{max}}$), sehingga seluruh paket berikutnya dapat diputar ulang secara periodik dan seragam.
> 2. Mengapa protokol RTP dirancang berjalan di atas protokol transport UDP dan bukan TCP?
> > [!success]- Jawaban
> > Karena data multimedia interaktif real-time lebih mentoleransi sedikit kehilangan paket daripada lonjakan penundaan waktu akibat retransmisi dan jabat tangan kendali aliran kaku TCP.

Detail lengkap: [[KDJK#3.2 Pemulihan Pewaktuan Sinyal Isokron (Timing Recovery)|baca versi asli]]

---

## 🔴 3.3 Layanan Aliran Andal dan Pengendalian Aliran TCP  ·  ⏱ ±6 menit
> [!abstract] Inti (TL;DR)
> TCP menyediakan layanan aliran bita andal (*Reliable Byte Stream*). Nomor urut berbasis bita ($32\text{ bit}$). Koneksi melewati 3 fase: Jabat Tangan 3-Arah (`SYN` $\to$ `SYN+ACK` $\to$ `ACK`), Transfer Data (bendera `PSH`), dan Pemutusan Teratur `FIN`. Aliran dikendalikan oleh Jendela Teriklankan $W_A = W_R - (R_{\text{new}} - R_{\text{last}})$. Timeout dihitung adaptif via algoritma Jacobson: $t_{\text{out}} = t_{\text{RTT}} + 4 d_{\text{RTT}}$.

- **Paradigma Byte Stream:** Aplikasi menulis aliran bita acak; TCP mengelompokkan ke dalam segmen MSS secara mandiri tanpa peduli batas pesan aplikasi.
- **Jabat Tangan 3-Arah (*Three-Way Handshake*):**
  1. Klien $\to$ Server: `SYN = 1, Seq = x` (mengusulkan ISN klien $x$).
  2. Server $\to$ Klien: `SYN = 1, ACK = 1, Ack = x + 1, Seq = y` (mengonfirmasi $x$ dan mengusulkan ISN server $y$).
  3. Klien $\to$ Server: `ACK = 1, Ack = y + 1, Seq = x + 1` (koneksi ESTABLISHED).
- **Pemutusan Teratur (*Graceful Close*):**
  - Klien kirim `FIN = 1, Seq = w` $\to$ Server balas `ACK = 1, Ack = w + 1`. Saluran klien-ke-server tertutup, arah sebaliknya tetap terbuka hingga server mengirim `FIN`-nya sendiri.
- **Jendela Teriklankan (*Advertised Window* - $W_A$):**
  $$W_A = W_R - (R_{\text{new}} - R_{\text{last}})$$
  - Pengirim membatasi data tak terkonfirmasi: $(S_{\text{recent}} - S_{\text{last}}) \le W_A$.
- **Estimasi Adaptif RTT & Penentuan RTO (Jacobson):**
  $$t_{\text{RTT}}(new) = \alpha \cdot t_{\text{RTT}}(old) + (1 - \alpha) \tau_n \quad (\alpha = 7/8 = 0.875)$$
  $$d_{\text{RTT}}(new) = \beta \cdot d_{\text{RTT}}(old) + (1 - \beta) |\tau_n - t_{\text{RTT}}| \quad (\beta = 3/4 = 0.75)$$
  $$t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$$
  - Faktor $4 d_{\text{RTT}}$ adalah batas toleransi $4\sigma$. Saat jitter tinggi, $d_{\text{RTT}}$ membesar dan otomatis melonggarkan batas timeout agar terhindar dari retransmisi prematur.

> [!important] Rumus RTO Adaptif Jacobson
> $$t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$$

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Mengapa segmen kedua dari proses jabat tangan 3-arah TCP membawa bit bendera SYN dan ACK yang sama-sama aktif bernilai 1?
> > [!success]- Jawaban
> > Bit ACK=1 bertugas mengonfirmasi penerimaan Initial Sequence Number (ISN) dari klien ($Ack = x + 1$), sedangkan bit SYN=1 bertugas menginisiasi permintaan pembentukan koneksi arah sebaliknya dari server ke klien dengan menetapkan ISN server ($Seq = y$).
> 2. Sebuah koneksi TCP memiliki estimasi RTT rata-rata $t_{\text{RTT}} = 80\text{ ms}$ dan estimasi deviasi RTT $d_{\text{RTT}} = 15\text{ ms}$. Berapakah nilai batas waktu retransmisi ($t_{\text{out}}$ / RTO) yang diterapkan untuk segmen berikutnya?
> > [!success]- Jawaban
> > $t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}} = 80\text{ ms} + 4(15\text{ ms}) = 80 + 60 = 140\text{ ms}$.

Detail lengkap: [[KDJK#3.3 Layanan Aliran Andal dan Pengendalian Aliran TCP (TCP Reliable Stream Service)|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Pertemuan 6

> [!question]- 1. Jika sebuah sistem ARQ Go-Back-N menggunakan nomor urut 4-bit pada tajuk frame-nya, berapakah kapasitas maksimum jendela pengirim ($W_s$)?
> A. 7  
> B. 8  
> C. 15  
> D. 16  
> > [!success]- Jawaban: C
> > Untuk GBN, syarat maksimum jendela adalah $W_s \le 2^m - 1$. Dengan $m = 4\text{ bit}$, $W_s \le 2^4 - 1 = 16 - 1 = 15$.

> [!question]- 2. Manakah formula efisiensi throughput yang BENAR untuk protokol Selective Repeat ARQ pada kanal dengan probabilitas kerusakan frame $P_f$?
> A. $\eta = \frac{1 - P_f}{1 + L}$  
> B. $\eta = \frac{1 - P_f}{1 + L \cdot P_f}$  
> C. $\eta \approx 1 - P_f$  
> D. $\eta = \frac{1}{1 - P_f}$  
> > [!success]- Jawaban: C
> > Efisiensi Selective Repeat adalah $\eta_{SR} \approx 1 - P_f$, yang independen dari nilai delay-bandwidth product $L$ karena hanya frame yang rusak yang diretransmisikan.

> [!question]- 3. Mengapa batas ukuran jendela pada protokol Selective Repeat simetris dibatasi sebesar $W_s = W_r \le 2^{m-1}$ dan bukan $2^m - 1$?
> > [!success]- Jawaban
> > Karena jika total ukuran jendela pengirim dan penerima melampaui $2^m$ ($W_s + W_r > 2^m$), ruang nomor urut dari frame lama yang diretransmisi akan tumpang tindih (*overlap*) dengan jendela penerima untuk frame baru pada lingkaran modulo $2^m$, menyebabkan penerima salah menerima data lama sebagai data baru.

> [!question]- 4. Pada tangkapan paket TCP, klien mengirimkan `SYN=1` dengan `Seq = 1000`. Berapakah nilai `Acknowledgment number` yang wajib dicantumkan oleh server pada segmen balasannya?
> > [!success]- Jawaban
> > Nilai `Ack number` adalah $1001$ ($1000 + 1$), karena segmen SYN mengonsumsi satu nomor urut logis.

> [!question]- 5. Apa fungsi dari pengali konstanta 4 pada estimasi deviasi rumus batas waktu retransmisi TCP Jacobson ($t_{\text{out}} = t_{\text{RTT}} + 4 d_{\text{RTT}}$)?
> > [!success]- Jawaban
> > Konstanta 4 memberikan margin keamanan statistik sebesar $4$ kali deviasi standar ($4\sigma$). Ketika variasi keterlambatan jaringan berfluktuasi tajam (*jitter* tinggi), nilai $4 d_{\text{RTT}}$ otomatis memperbesar batas timeout secara agresif untuk mencegah terjadinya retransmisi palsu (*premature timeout*).

---

## ✅ Checklist Pemahaman Pertemuan 6
- [ ] Memahami hubungan SDU dan PDU serta perbedaan *Connection-Oriented* vs *Connectionless*.
- [ ] Menguasai argumen Saltzer mengenai alasan mengapa kendali kesalahan utama harus berada di *End-to-End*.
- [ ] Memahami mengapa Stop-and-Wait cukup menggunakan nomor urut 1-bit modulo-2 dan penurunan rumusnya.
- [ ] Menguasai pembuktian matematis batas jendela Go-Back-N ($W_s \le 2^m - 1$) dan Selective Repeat ($W_s + W_r \le 2^m$).
- [ ] Mampu membandingkan formula efisiensi asimtotik Stop-and-Wait, Go-Back-N, dan Selective Repeat.
- [ ] Memahami perhitungan ambang batas sisa buffer sinyal X-OFF ($\ge 2 \cdot T_{\text{prop}} \cdot R\text{ bit}$).
- [ ] Memahami konsep Playout Buffer ($T_{\text{max}}$) dan fenomena *Buffer Starvation* vs *Overflow* pada data isokron.
- [ ] Menguasai analisis paket Wireshark untuk 3-Way Handshake TCP, bendera PSH, dan pemutusan FIN.
- [ ] Menguasai formula pengendalian aliran jendela teriklankan TCP $W_A = W_R - (R_{\text{new}} - R_{\text{last}})$.
- [ ] Menguasai perhitungan RTO adaptif Jacobson: $t_{\text{out}} = t_{\text{RTT}} + 4 \cdot d_{\text{RTT}}$.
