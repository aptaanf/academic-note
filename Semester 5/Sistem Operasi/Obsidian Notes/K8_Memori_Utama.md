---
title: "Memori Utama (Main Memory)"
course: "Sistem Operasi"
meeting: "K8"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K8: Memori Utama (Main Memory)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[Sistem Operasi|Bab 1–7 (Materi UTS)]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K9_Memori_Virtual|K9: Memori Virtual]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 8: Memori Utama** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada lima kompetensi uji utama: (1) proteksi register *base* dan *limit*, *address binding*, *Memory-Management Unit* (MMU), serta *dynamic loading/linking*; (2) alokasi *contiguous*, strategi pemilihan *hole* (*first/best/worst-fit*), fragmentasi, dan *swapping*; (3) translasi alamat *paging*, deteksi alamat di luar memori (*valid–invalid bit*), dan *shared pages*; (4) mekanisme *Translation Look-Aside Buffer* (TLB) dan perhitungan *Effective Access Time* (EAT) sesuai konvensi kisi-kisi; serta (5) analisis dampak ukuran *page* terhadap struktur *page table* (bertingkat, *hashed*, dan *inverted*).

**Sumber materi:** [[K8 - Memori Utama.pdf|Slide K8 - Memori Utama]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 9) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Proteksi Memori, Address Binding, dan MMU|1. Proteksi Memori, Address Binding, dan MMU]]
>   - [[#1.1 Register Base & Limit dan Deteksi Alamat Ilegal|1.1 Register Base & Limit dan Deteksi Alamat Ilegal]]
>   - [[#1.2 Address Binding dan Alamat Logis vs Fisik|1.2 Address Binding dan Alamat Logis vs Fisik]]
>   - [[#1.3 MMU, Dynamic Loading, dan Dynamic Linking|1.3 MMU, Dynamic Loading, dan Dynamic Linking]]
> - [[#2. Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping|2. Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping]]
>   - [[#2.1 Alokasi Contiguous dan Strategi Pemilihan Hole|2.1 Alokasi Contiguous dan Strategi Pemilihan Hole]]
>   - [[#2.2 Fragmentasi dan Compaction|2.2 Fragmentasi dan Compaction]]
>   - [[#2.3 Swapping|2.3 Swapping]]
> - [[#3. Paging, Translasi Alamat, dan Proteksi Halaman|3. Paging, Translasi Alamat, dan Proteksi Halaman]]
>   - [[#3.1 Konsep Frame, Page, dan Fragmentasi Internal|3.1 Konsep Frame, Page, dan Fragmentasi Internal]]
>   - [[#3.2 Translasi Alamat Paging dan Valid-Invalid Bit|3.2 Translasi Alamat Paging dan Valid-Invalid Bit]]
>   - [[#3.3 Shared Pages|3.3 Shared Pages]]
> - [[#4. Translation Look-Aside Buffer (TLB) dan Effective Access Time (EAT)|4. Translation Look-Aside Buffer (TLB) dan Effective Access Time (EAT)]]
>   - [[#4.1 Mekanisme TLB, ASID, dan Urutan Translasi Alamat|4.1 Mekanisme TLB, ASID, dan Urutan Translasi Alamat]]
>   - [[#4.2 Perhitungan EAT dengan TLB|4.2 Perhitungan EAT dengan TLB]]
> - [[#5. Struktur Page Table dan Analisis Dampak Ukuran Page|5. Struktur Page Table dan Analisis Dampak Ukuran Page]]
>   - [[#5.1 Analisis Dampak Ukuran Page dan Ukuran Page Table|5.1 Analisis Dampak Ukuran Page dan Ukuran Page Table]]
>   - [[#5.2 Page Table Bertingkat, Hashed, dan Inverted|5.2 Page Table Bertingkat, Hashed, dan Inverted]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Proteksi Memori, Address Binding, dan MMU

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Register *base* dan *limit*, *address binding* (*compile, load, execution time*), alamat logis vs fisik, MMU, *dynamic loading* dan *dynamic linking*.  
> **Kemampuan yang diuji:** Menerjemahkan alamat logis menjadi alamat fisik; menentukan alamat yang datanya tidak berada di memori.

### 1.1 Register Base & Limit dan Deteksi Alamat Ilegal

- **Register *Base* (*Relocation Register*):** Menyimpan alamat fisik terkecil yang sah bagi proses.
- **Register *Limit*:** Menyimpan rentang panjang ruang alamat proses (ukuran maksimum alamat logis).
- **Aturan Proteksi Perangkat Keras (dalam *user mode*):**

$$\text{Alamat fisik sah} \iff \text{base} \le \text{alamat} < \text{base} + \text{limit}$$

$$\text{Alamat logis sah} \iff 0 \le \text{alamat logis} < \text{limit}$$

*Keterangan:*
- $\text{base}$ : Alamat fisik awal alokasi proses.
- $\text{limit}$ : Ukuran rentang alamat legal proses (batas atas bersifat eksklusif: tepat di $\text{base} + \text{limit}$ atau $\text{limit}$ dianggap ilegal).
- Instruksi untuk memuat nilai ke register *base* dan *limit* merupakan **instruksi istimewa (*privileged instructions*)** yang hanya boleh dieksekusi pada *kernel mode*.

![[so-k8-proteksi-base-limit-01.png]]

- **Alur perangkat keras:** Setiap alamat dari CPU dibandingkan berturut-turut dengan `base` ($\ge$) dan `base + limit` ($<$).
- **Kondisi ilegal:** Jika salah satu perbandingan gagal (`no`), perangkat keras langsung membangkitkan *trap* ke sistem operasi (*illegal addressing error*).
- **Implikasi ujian:** Alamat tepat pada batas $\text{base} + \text{limit}$ (atau alamat logis $=$ $\text{limit}$) **tidak sah** dan memicu *trap*.

> [!example] Contoh Pemeriksaan Batas & Translasi Sederhana
> Diketahui $\text{base} = 300.040$ dan $\text{limit} = 120.900$ (maka $\text{base} + \text{limit} = 420.940$):
> - Alamat logis $346$: $0 \le 346 < 120.900$ (sah) $\implies$ alamat fisik $= 300.040 + 346 = 300.386$.
> - Alamat logis $120.900$: tidak memenuhi $< 120.900$ $\implies$ **ilegal / *trap*** (di luar ruang memori proses).

---

### 1.2 Address Binding dan Alamat Logis vs Fisik

**Pengikatan alamat (*address binding*)** memetakan alamat simbolik pada kode sumber menjadi alamat relokasi (*relocatable*), lalu menjadi alamat fisik absolut di memori:

| Tahap *Binding* | Kode yang Dihasilkan | Kesamaan Alamat Logis vs Fisik | Konsekuensi jika Lokasi Memori Berubah |
| :--- | :--- | :--- | :--- |
| **Compile Time** | *Absolute code* | Identik ($\text{logis} = \text{fisik}$) | Wajib **kompilasi ulang** (*recompile*) jika alamat awal berubah. |
| **Load Time** | *Relocatable code* | Identik setelah dimuat ke RAM | Cukup **muat ulang** (*reload*), tidak perlu kompilasi ulang. |
| **Execution Time** | Relokasi dinamis via perangkat keras | **Berbeda** ($\text{logis} \ne \text{fisik}$) | Proses bebas dipindah antar-segmen saat berjalan; wajib dukungan perangkat keras (MMU). |

- **Alamat Logis (*Logical / Virtual Address*):** Alamat yang dihasilkan oleh CPU; ruang alamat logis adalah himpunan seluruh alamat logis milik program.
- **Alamat Fisik (*Physical Address*):** Alamat aktual yang dilihat oleh unit memori (RAM).

---

### 1.3 MMU, Dynamic Loading, dan Dynamic Linking

- **Memory-Management Unit (MMU):** Perangkat keras yang menerjemahkan alamat logis menjadi alamat fisik saat *runtime* (*execution-time binding*). Pada skema dasar register relokasi, MMU menjumlahkan isi *relocation register* ($\text{base}$) ke setiap alamat logis yang keluar dari CPU.
- **Dynamic Loading:** Rutin program tidak dimuat ke RAM sampai rutin tersebut benar-benar dipanggil.
  - Rutin disimpan di disk dalam format *relocatable load*.
  - Meningkatkan utilisasi memori (kode penanganan galat yang jarang dipakai tidak pernah dimuat).
  - **Tidak memerlukan dukungan khusus OS** (diimplementasikan di level rancangan program/pustaka).
- **Dynamic Linking (*Shared Libraries*):** Penautan (*linking*) pustaka sistem ditunda hingga waktu eksekusi, berbeda dengan *static linking* yang menggabungkan seluruh pustaka ke citra biner program.
  - Menggunakan kode kecil bernama ***stub*** untuk melokasi rutin pustaka di memori atau memuatnya bila belum ada, lalu mengganti dirinya dengan alamat rutin tersebut.
  - Menghemat ruang memori/disk karena satu salinan pustaka dipakai bersama oleh banyak proses dan mempermudah *patching* (perlu manajemen *versioning*).

> [!warning] Jebakan Ujian: Dynamic Loading vs Dynamic Linking
> - *Dynamic loading* tidak butuh dukungan khusus OS (fokus: hemat RAM untuk fungsi yang jarang dipanggil).
> - *Dynamic linking* butuh dukungan OS untuk mengecek apakah rutin pustaka sudah ada di ruang alamat proses atau bisa dibagikan antar-proses (*shared libraries*).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping|Selanjutnya ke Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping]]

---

## 2. Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Alokasi *contiguous* dan fragmentasi, *first/best/worst-fit*, *swapping*.  
> **Kemampuan yang diuji:** Memilih *hole* yang tepat (*first/best/worst-fit*); memahami jenis fragmentasi serta syarat/dampak *compaction* dan *swapping*.

### 2.1 Alokasi Contiguous dan Strategi Pemilihan Hole

Pada **alokasi bersebelahan (*contiguous allocation*)**, setiap proses ditempatkan pada satu blok memori fisik yang utuh dan berurutan. Ruang memori bebas yang tersebar disebut ***hole*** (lubang memori). Ketika proses meminta ruang sebesar $n$, tiga strategi pemilihan *hole* bekerja sebagai berikut:

| Strategi | Aturan Pemilihan *Hole* ($\text{ukuran hole} \ge n$) | Sisa *Hole* | Kelebihan & Kekurangan |
| :--- | :--- | :--- | :--- |
| **First-Fit** | Pilih *hole* **pertama** yang cukup besar (pencarian berhenti seketika). | Sedang | Paling cepat; umumnya efisien bersama *best-fit*. |
| **Best-Fit** | Pilih *hole* **terkecil** yang masih cukup besar (harus memeriksa seluruh daftar kecuali terurut). | **Terkecil** (berisiko menyisakan fragmen kecil tak terpakai) | Meminimalkan sisa blok sesaat, tetapi lebih lambat dan memicu banyak *hole* mikro. |
| **Worst-Fit** | Pilih *hole* **terbesar** (harus memeriksa seluruh daftar kecuali terurut). | **Terbesar** (sisa masih berpeluang dipakai proses lain) | Utilisasi penyimpanan dan kecepatan paling buruk dibanding *first-fit* dan *best-fit*. |

> [!example] Contoh Prosedur Pemilihan Hole (Berurutan)
> Tersedia *hole* berurutan: $[100, 500, 200, 300, 600]\text{ KB}$. Permintaan proses datang berurutan: $P_1 = 212$, $P_2 = 417$, $P_3 = 112$, $P_4 = 426\text{ KB}$:
> - **First-Fit:** $212 \to 500$ (sisa $288$); $417 \to 600$ (sisa $183$); $112 \to 288$ (sisa $176$); $426 \to$ **gagal** (sisa terbesar hanya $300$).
> - **Best-Fit:** $212 \to 300$ (sisa $88$); $417 \to 500$ (sisa $83$); $112 \to 200$ (sisa $88$); $426 \to 600$ (sisa $174$). **Semua teralokasi.**
> - **Worst-Fit:** $212 \to 600$ (sisa $388$); $417 \to 500$ (sisa $83$); $112 \to 388$ (sisa $276$); $426 \to$ **gagal**.

---

### 2.2 Fragmentasi dan Compaction

| Jenis Fragmentasi | Penyebab | Terjadi Pada | Solusi Utama |
| :--- | :--- | :--- | :--- |
| **External Fragmentation** | Total memori bebas mencukupi permintaan, tetapi **terpecah tidak bersebelahan** (*non-contiguous*). | Alokasi *contiguous* partisi variabel | ***Compaction*** (menggeser isi memori agar seluruh ruang kosong menyatu) atau beralih ke ***Paging***. |
| **Internal Fragmentation** | Blok alokasi yang diberikan sedikit **lebih besar** dari yang diminta; selisih di dalam blok terbuang sia-sia. | Alokasi berblok tetap (*paging*, partisi tetap) | Perkecil ukuran blok/*page* (dengan *trade-off* ukuran *page table* membesar). |

- **Aturan 50-Persen (*50-Percent Rule*):** Dari analisis *first-fit*, untuk $N$ blok yang dialokasikan, sekitar $0{,}5 N$ blok hilang akibat fragmentasi ($\frac{1}{3}$ total memori tidak dapat digunakan).
- **Syarat *Compaction*:** Hanya mungkin dilakukan bila relokasi bersifat **dinamis (*execution-time binding*)**. Jika ada operasi I/O berlangsung saat *compaction*, proses harus di-*latch* (dikunci) atau I/O diarahkan ke *buffer* OS.

---

### 2.3 Swapping

- **Definisi:** Memindahkan sementara citra proses dari memori utama ke *backing store* (disk cepat berakses langsung) (*swap out*) lalu memuatnya kembali (*swap in*) agar total ruang memori proses dapat melebihi kapasitas RAM fisik.
- **Varian *Roll Out, Roll In*:** Pada penjadwalan berbasis prioritas, proses berprioritas rendah di-*swap out* agar proses berprioritas tinggi dapat dimuat dan dijalankan.
- **Ketergantungan *Address Binding*:** Jika *binding* terjadi pada *compile/load time*, proses wajib dikembalikan ke alamat fisik semula; jika *execution-time binding*, proses boleh masuk ke lokasi fisik baru.
- **Biaya *Context Switch*:** Mayoritas waktu *swap* adalah waktu transfer yang berbanding lurus dengan ukuran memori yang dipindahkan (contoh: memindahkan $100\text{ MB}$ ke disk $50\text{ MB/s}$ butuh $2.000\text{ ms}$ *swap out* $+$ $2.000\text{ ms}$ *swap in* $= 4.000\text{ ms}$).
- **Kendala I/O & Sistem Modern:** Proses dengan I/O tertunda tidak boleh di-*swap out* langsung (solusi: *double buffering* lewat ruang kernel, meski menambah *overhead*). OS modern (*Linux/Windows*) dan *mobile* (iOS/Android) tidak memakai *standard swapping*, melainkan ***swapping with paging*** (*page out* / *page in* per halaman saat memori bebas menipis).

> [!navigasi] Navigasi Subbab
> [[#1. Proteksi Memori, Address Binding, dan MMU|Sebelumnya ke Proteksi Memori, Address Binding, dan MMU]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Paging, Translasi Alamat, dan Proteksi Halaman|Selanjutnya ke Paging, Translasi Alamat, dan Proteksi Halaman]]

---

## 3. Paging, Translasi Alamat, dan Proteksi Halaman

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *Paging*, *valid–invalid bit*, *shared pages*.  
> **Kemampuan yang diuji:** Menerjemahkan alamat logis menjadi alamat fisik; menentukan alamat yang datanya tidak berada di memori.

### 3.1 Konsep Frame, Page, dan Fragmentasi Internal

- **Paging** memungkinkan ruang alamat fisik proses tersebar **tidak bersebelahan (*non-contiguous*)**, sehingga **mengeliminasi fragmentasi eksternal**.
- Memori fisik dibagi menjadi blok berukuran tetap bernama ***frame***; memori logis dibagi menjadi blok berukuran sama persis bernama ***page*** (ukuran pangkat dua, umumnya $512\text{ B}$–$16\text{ MB}$).
- Proses berukuran $N$ *page* membutuhkan $N$ *frame* kosong yang dicatat pada **Page Table** (tabel halaman).
- **Fragmentasi Internal pada *Paging*:** Hanya terjadi pada *page* terakhir proses.
  - Kasus terburuk (*worst-case*) $= 1\text{ frame} - 1\text{ byte}$.
  - Rata-rata (*average*) $= \frac{1}{2}\text{ ukuran frame}$.

$$\text{Fragmentasi Internal} = (\text{Ukuran Page} - \text{Sisa Byte}) \bmod \text{Ukuran Page}$$

> [!example] Contoh Hitung Fragmentasi Internal
> Ukuran *page* $= 2.048\text{ byte}$, ukuran proses $= 72.766\text{ byte}$:
> $72.766 \div 2.048 = 35\text{ page penuh}$ dengan sisa $1.086\text{ byte}$ pada *page* ke-36.  
> Fragmentasi internal $= 2.048 - 1.086 = \mathbf{962\text{ byte}}$.

---

### 3.2 Translasi Alamat Paging dan Valid-Invalid Bit

Untuk ruang alamat logis sebesar $2^m$ byte dan ukuran *page* sebesar $2^n$ byte, setiap alamat logis dibagi menjadi:

$$p = \left\lfloor \frac{\text{Alamat Logis}}{\text{Ukuran Page}} \right\rfloor \quad (m - n \text{ bit atas}), \qquad d = \text{Alamat Logis} \bmod \text{Ukuran Page} \quad (n \text{ bit bawah})$$

$$\text{Alamat Fisik} = (f \times \text{Ukuran Page}) + d$$

*Keterangan:*
- $p$ (*page number*): Indeks baris pada *page table* untuk mengambil nomor *frame* $f$.
- $d$ (*page offset*): Pergeseran byte di dalam *page*/*frame* (nilainya **tidak berubah** saat translasi).
- $f$ (*frame number*): Nomor *frame* fisik hasil pembacaan entri ke-$p$ pada *page table*.

![[so-k8-paging-hardware-02.png]]

- **Alur perangkat keras *paging*:** CPU memecah alamat logis menjadi $(p, d)$; indeks $p$ membaca nomor *frame* $f$ di *page table*, lalu digabung dengan *offset* $d$ untuk mengakses RAM.
- **Proteksi & Deteksi Alamat di Luar Memori:** Setiap entri *page table* dilengkapi bit proteksi (*read-only / read-write / execute-only*) dan **valid–invalid bit** (atau pembatasan lewat *Page-Table Length Register / PTLR*):
  - **`v` (*valid*):** *Page* berada di dalam ruang alamat logis proses dan sah diakses.
  - **`i` (*invalid*):** *Page* tidak berada dalam ruang alamat logis proses (atau pada *virtual memory* belum dimuat ke RAM). Akses ke entri bertanda `i` langsung memicu ***trap* ke kernel**.

![[so-k8-valid-invalid-bit-04.png]]

- **Pembacaan diagram:** Proses memiliki $6$ *page* (indeks $0$–$5$, alamat $00000$–$12287$ dengan ukuran *page* $2.048\text{ byte}$). Entri *page* $6$ dan $7$ pada *page table* bertanda **`i`** (*invalid*), sehingga akses ke rentang *page* $6$–$7$ ditolak meski nomor *frame* bernilai $0$.

> [!example] Prosedur Translasi Alamat & Cek Validitas
> Diketahui ukuran *page* $= 4.096\text{ byte}$ ($4\text{ KB}$) dan *page table*: `0 -> 5 (v)`, `1 -> 2 (v)`, `2 -> 9 (v)`, `3 -> 0 (i)`, `4 -> 7 (v)`.
> 1. **Alamat logis $8.500$:** $p = \lfloor 8.500 / 4.096 \rfloor = 2$, $d = 8.500 \bmod 4.096 = 308$. Entri $2$ bertanda `v` dengan $f = 9 \implies$ Alamat fisik $= 9 \times 4.096 + 308 = \mathbf{37.172}$.
> 2. **Alamat logis $12.500$:** $p = \lfloor 12.500 / 4.096 \rfloor = 3$, $d = 212$. Entri $3$ bertanda **`i`** $\implies$ **Akses ilegal / data tidak berada di memori (*trap*)**.

---

### 3.3 Shared Pages

- **Shared Code:** Satu salinan kode ***reentrant*** (*read-only*, tidak memodifikasi dirinya saat berjalan, misal *editor* atau pustaka `libc`) di memori fisik dapat dipetakan oleh *page table* banyak proses berbeda ke nomor *frame* yang sama.
- **Private Code & Data:** Setiap proses tetap memiliki *frame* terpisah untuk data privat dan kode yang tidak *reentrant*, dengan posisi *page* bebas di ruang logis masing-masing.

> [!navigasi] Navigasi Subbab
> [[#2. Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping|Sebelumnya ke Alokasi Contiguous, Pemilihan Hole, Fragmentasi, dan Swapping]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Translation Look-Aside Buffer (TLB) dan Effective Access Time (EAT)|Selanjutnya ke TLB dan Effective Access Time (EAT)]]

---

## 4. Translation Look-Aside Buffer (TLB) dan Effective Access Time (EAT)

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** TLB dan EAT, serta **Lintas pertemuan** (*ordering* langkah translasi alamat).  
> **Kemampuan yang diuji:** Menghitung EAT dengan TLB; mengurutkan langkah mekanisme translasi alamat.  
> **Konvensi Kisi-Kisi UAS:** Waktu pencarian TLB diabaikan ($t_{\text{TLB}} = 0$), dan *TLB miss* memerlukan **satu akses memori tambahan** (total $2$ akses memori).

### 4.1 Mekanisme TLB, ASID, dan Urutan Translasi Alamat

Karena *page table* disimpan di RAM (ditunjuk oleh **PTBR / *Page-Table Base Register*** dan dibatasi ukurannya oleh **PTLR**), tanpa *cache* setiap akses data membutuhkan **2 akses memori** (1 baca *page table* + 1 baca data). Solusinya adalah **TLB (*Translation Look-Aside Buffer*)**, memori asosiatif berkecepatan tinggi yang mencari pasangan `(page #, frame #)` secara paralel.

![[so-k8-paging-tlb-03.png]]

- **ASID (*Address-Space Identifier*):** Pengenal proses di tiap entri TLB agar proteksi antar-proses terjaga tanpa perlu mengosongkan (*flush*) seluruh TLB setiap terjadi *context switch*.
- **Wired Down:** Sebagian entri TLB (misal kode kernel kritis) dapat dikunci permanen agar tidak tergusur.

#### Urutan Langkah Translasi Alamat (Rujukan Soal *Ordering*)

```mermaid
flowchart LR
    A["1. CPU hasilkan alamat logis (p, d)"] --> B["2. Cari p paralel di TLB"]
    B -- "TLB Hit" --> C["3a. Ambil frame f langsung dari TLB"]
    B -- "TLB Miss" --> D["3b. Akses Page Table di RAM via PTBR + p"]
    D --> E["4. Periksa valid-invalid bit & muat (p, f) ke TLB"]
    C --> F["5. Bentuk alamat fisik (f, d) & akses memori fisik"]
    E --> F
```

1. CPU membangkitkan alamat logis dan memecahnya menjadi nomor *page* $p$ dan *offset* $d$.
2. Perangkat keras memeriksa $p$ secara paralel di **TLB**.
3. **Jika *TLB Hit*:** Nomor *frame* $f$ langsung diperoleh dari TLB (tanpa mengakses *page table* di RAM).
4. **Jika *TLB Miss*:** Perangkat keras mengakses *page table* di memori utama (berbantuan PTBR + indeks $p$), memeriksa bit validitas (*valid–invalid bit*), lalu memuat entri $(p, f)$ ke TLB (menggantikan entri lama jika penuh).
5. Nomor *frame* $f$ digabung dengan *offset* $d$ menjadi alamat fisik, lalu CPU mengakses data/instruksi pada alamat tersebut di memori fisik.

---

### 4.2 Perhitungan EAT dengan TLB

Mengikuti **konvensi resmi kisi-kisi UAS** (pencarian TLB diabaikan, *TLB miss* memerlukan 1 akses memori tambahan sehingga total $2$ akses memori):

$$\text{EAT} = \alpha \cdot T_{\text{mem}} + (1 - \alpha) \cdot (2 \cdot T_{\text{mem}})$$

*Keterangan:*
- $\alpha$ (*hit ratio*): Proporsi akses yang ditemukan di TLB ($0 \le \alpha \le 1$).
- $1 - \alpha$ (*miss ratio*): Proporsi kejadian *TLB miss*.
- $T_{\text{mem}}$: Waktu satu kali akses memori utama (misal dalam nanodetik).

> [!warning] Jebakan Ujian: Konvensi EAT Kisi-Kisi vs Buku Teks
> Jika soal tidak menyebutkan waktu pencarian TLB ($\varepsilon$), **jangan menambahkan $\varepsilon$**. Gunakan rumus konvensi kisi-kisi: $\text{hit} = 1 \times T_{\text{mem}}$ dan $\text{miss} = 2 \times T_{\text{mem}}$.

> [!example] Contoh Perhitungan EAT Sesuai Konvensi Kisi-Kisi
> - **Kasus 1 (Slide):** $T_{\text{mem}} = 10\text{ ns}$, $\alpha = 80\% = 0{,}80 \implies \text{EAT} = 0{,}80(10) + 0{,}20(20) = 8 + 4 = \mathbf{12\text{ ns}}$.
> - **Kasus 2:** $T_{\text{mem}} = 100\text{ ns}$, $\alpha = 90\% = 0{,}90 \implies \text{EAT} = 0{,}90(100) + 0{,}10(200) = 90 + 20 = \mathbf{110\text{ ns}}$.

> [!navigasi] Navigasi Subbab
> [[#3. Paging, Translasi Alamat, dan Proteksi Halaman|Sebelumnya ke Paging, Translasi Alamat, dan Proteksi Halaman]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Struktur Page Table dan Analisis Dampak Ukuran Page|Selanjutnya ke Struktur Page Table dan Analisis Dampak Ukuran Page]]

---

## 5. Struktur Page Table dan Analisis Dampak Ukuran Page

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Struktur *page table* (bertingkat, *hashed*, *inverted*).  
> **Kemampuan yang diuji:** Menganalisis dampak ukuran *page* dan *page table*; memilih/membandingkan struktur *page table*.

### 5.1 Analisis Dampak Ukuran Page dan Ukuran Page Table

Untuk ruang alamat logis $2^m$ byte, ukuran *page* $2^n$ byte, dan ukuran satu entri *page table* (*PTE*) sebesar $e$ byte:

$$\text{Jumlah Entri Page Table} = \frac{2^m}{2^n} = 2^{m - n}, \qquad \text{Ukuran Page Table per Proses} = 2^{m - n} \times e$$

*Contoh:* Ruang alamat $32\text{-bit}$ ($m = 32$), *page* $4\text{ KB}$ ($n = 12$), dan $\text{PTE} = 4\text{ byte} \implies 2^{20} \approx 1\text{ juta entri} \implies \mathbf{4\text{ MB}}$ per proses. Jika ukuran *page* digandakan menjadi $8\text{ KB}$ ($n = 13$), jumlah entri dan ukuran *page table* turun setengahnya menjadi **$2\text{ MB}$**.

| Ukuran *Page* | Jumlah Entri & Ukuran *Page Table* | Fragmentasi Internal | Cakupan TLB (*TLB Reach*) |
| :--- | :--- | :--- | :--- |
| **Lebih Kecil** | **Membesar** (lebih banyak entri & lebih banyak overhead RAM) | **Mengecil** (sisa di *page* akhir lebih sedikit) | **Menyempit** (lebih sering *TLB miss* untuk dataset sama) |
| **Lebih Besar** | **Mengecil** (lebih hemat ruang *page table*) | **Membesar** (lebih banyak memori terbuang di *page* akhir) | **Meluas** (satu entri TLB mencakup area memori lebih luas) |

---

### 5.2 Page Table Bertingkat, Hashed, dan Inverted

Karena *page table* flat pada ruang alamat besar ($32\text{-bit}$ / $64\text{-bit}$) terlalu besar untuk dialokasikan secara *contiguous* di RAM, digunakan tiga struktur utama:

| Struktur *Page Table* | Mekanisme Kerja | Kompleksitas Ruang | Kelebihan & Kelemahan Utama |
| :--- | :--- | :--- | :--- |
| **1. Bertingkat (*Hierarchical / Forward-Mapped*)** | *Page table* ikut di-*page*. Nomor *page* dipecah menjadi beberapa indeks ($p_1, p_2, \dots$) dari *outer* ke *inner page table*. | Proporsional terhadap ruang alamat logis yang aktif dipakai proses. | Tidak perlu alokasi *contiguous* dan tidak mengalokasikan tabel bagian tak terpakai; tetapi **menambah akses memori** pada *TLB miss* (2-level = 3 akses total, 64-bit bisa $\ge 4$ akses). |
| **2. Hashed Page Table** | Nomor *page* virtual $p$ di-*hash* ke tabel berisi *linked list* berantai (*chaining*) elemen `(virtual page #, frame #, next pointer)`. | Proporsional terhadap halaman yang dipetakan (*sparse friendly*). | Cocok untuk ruang alamat $> 32\text{-bit}$ dan *sparse*; varian ***clustered page table*** memetakan beberapa *page* (misal 16) per entri. |
| **3. Inverted Page Table** | **Hanya ada 1 tabel global** untuk seluruh sistem; berisi **1 entri per *frame* fisik** yang menyimpan `(pid, page #)`. | **Konstan / Terkecil** (sebanding dengan jumlah *frame* RAM fisik, bukan jumlah proses). | Hemat RAM drastis pada sistem dengan banyak proses; tetapi pencarian lambat (perlu *hashing* + TLB) dan **sulit mengimplementasikan *shared memory*** karena tiap *frame* hanya memetakan satu pasangan `(pid, p)`. |

![[so-k8-two-level-paging-05.png]]

- **Alur *Two-Level Paging*:** Indeks $p_1$ memilih entri pada *outer page table* untuk mendapatkan alamat *inner page table*; indeks $p_2$ memilih entri *frame*; lalu *offset* $d$ menunjuk byte akhir di RAM. (Catatan: untuk 64-bit, dua tingkat masih terlalu besar sehingga perlu $\ge 3$–$4$ tingkat atau beralih ke *hashed/inverted*).

![[so-k8-inverted-page-table-06.png]]

- **Alur *Inverted Page Table*:** CPU menghasilkan `(pid, p, d)`. Tabel global dicari untuk menemukan entri yang cocok dengan `(pid, p)`; indeks posisi entri tersebut ($i$) langsung menjadi nomor *frame* fisik sehingga alamat fisik menjadi `(i, d)`.

> [!navigasi] Navigasi Subbab
> [[#4. Translation Look-Aside Buffer (TLB) dan Effective Access Time (EAT)|Sebelumnya ke TLB dan Effective Access Time (EAT)]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> Belum tersedia berkas arsip soal UAS Sistem Operasi pada vault. Sesuai Protokol 04, berkas soal memuat **8 soal latihan terarah berbasis Kisi-Kisi UAS KOM1313** yang mencakup seluruh tipe soal ujian: **pilihan ganda tunggal**, **pilihan ganda multi-jawaban** (dengan aturan penalti opsi salah), **menjodohkan**, **mengurutkan (*ordering*)**, dan **isian angka** tanpa satuan (terverifikasi skrip Python).

![[K8_Memori_Utama_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal evaluasi bab](../Soal/K8_Memori_Utama_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Struktur Page Table dan Analisis Dampak Ukuran Page|Sebelumnya ke Struktur Page Table dan Analisis Dampak Ukuran Page]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K8: Memori Utama (Kisi-Kisi UAS)</b>"]

    Root --> B1["<b>1. Proteksi & Binding</b>"]
    Root --> B2["<b>2. Contiguous & Swapping</b>"]
    Root --> B3["<b>3. Paging & Validitas</b>"]
    Root --> B4["<b>4. TLB & EAT</b>"]
    Root --> B5["<b>5. Struktur Page Table</b>"]

    B1 --> B1_1["<b>Base & Limit Registers</b><br/>- Sah jika base <= addr < base + limit<br/>- Gagal -> trap illegal addressing"]
    B1 --> B1_2["<b>Binding & MMU</b><br/>- Compile/Load: logis == fisik<br/>- Execution time: MMU petakan saat runtime"]
    B1 --> B1_3["<b>Dynamic Load & Link</b><br/>- Load: muat rutin saat dipanggil<br/>- Link: stub + shared library saat runtime"]

    B2 --> B2_1["<b>Pemilihan Hole</b><br/>- First-fit: pertama cukup<br/>- Best-fit: sisa terkecil; Worst-fit: terbesar"]
    B2 --> B2_2["<b>Fragmentasi & Swapping</b><br/>- External: compaction / paging<br/>- Internal: sisa dalam blok tetap"]

    B3 --> B3_1["<b>Translasi (p, d) -> (f, d)</b><br/>- p = floor(addr / page_size)<br/>- Alamat fisik = f * page_size + d"]
    B3 --> B3_2["<b>Valid-Invalid & Shared</b><br/>- Bit i: tidak di ruang proses -> trap<br/>- Shared pages: kode reentrant read-only"]

    B4 --> B4_1["<b>Mekanisme TLB & ASID</b><br/>- Cari p paralel di TLB sebelum RAM<br/>- ASID hindari flush tiap context switch"]
    B4 --> B4_2["<b>Rumus EAT Kisi-Kisi</b><br/>- TLB lookup diabaikan; miss = 2x T_mem<br/>- EAT = a*T_mem + (1-a)*(2*T_mem)"]

    B5 --> B5_1["<b>Dampak Ukuran Page</b><br/>- Page besar -> tabel kecil, frag internal naik<br/>- Jumlah entri = 2^(m-n)"]
    B5 --> B5_2["<b>Struktur Tabel</b><br/>- Bertingkat: hemat ruang, akses bertahap<br/>- Hashed & Inverted: cocok >32-bit, 1 tabel/sistem"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sistem Operasi|Halaman Utama Sistem Operasi]]
