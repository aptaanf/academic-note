---
title: "Memori Virtual (Virtual Memory)"
course: "Sistem Operasi"
meeting: "K9"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K9: Memori Virtual (Virtual Memory)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K8_Memori_Utama|K8: Memori Utama]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K10_Mass_Storage_Structure|K10: Mass Storage Structure]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 9: Memori Virtual** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan terpusat pada kompetensi yang diuji: (1) *demand paging*, urutan langkah penanganan *page fault*, serta perhitungan *Effective Access Time* (EAT) dan batas *page-fault rate*; (2) algoritme *page replacement* (**FIFO**, **LRU**, **OPT**, dan aproksimasi LRU) beserta *Belady's anomaly*; (3) alokasi *frame* (*equal* dan *proportional* dibulatkan ke bawah) serta *global* vs *local replacement*; (4) diagnosis *thrashing* melalui kurva utilisasi CPU dan *working-set model*; serta (5) alokasi memori kernel (**Buddy System** dan **Slab Allocator**).

**Sumber materi:** [[K9 - Memori Virtual.pdf|Slide K9 - Memori Virtual]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 10) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Demand Paging, Penanganan Page Fault, dan EAT|1. Demand Paging, Penanganan Page Fault, dan EAT]]
>   - [[#1.1 Konsep Demand Paging dan Valid-Invalid Bit|1.1 Konsep Demand Paging dan Valid-Invalid Bit]]
>   - [[#1.2 Urutan Langkah Penanganan Page Fault|1.2 Urutan Langkah Penanganan Page Fault]]
>   - [[#1.3 Perhitungan EAT dan Batas Page-Fault Rate|1.3 Perhitungan EAT dan Batas Page-Fault Rate]]
> - [[#2. Algoritme Page Replacement dan Belady's Anomaly|2. Algoritme Page Replacement dan Belady's Anomaly]]
>   - [[#2.1 Mekanisme Page Replacement dan Modify (Dirty) Bit|2.1 Mekanisme Page Replacement dan Modify (Dirty) Bit]]
>   - [[#2.2 FIFO, OPT, LRU, dan Belady's Anomaly|2.2 FIFO, OPT, LRU, dan Belady's Anomaly]]
>   - [[#2.3 Aproksimasi LRU (Reference Bit, Second-Chance, Enhanced)|2.3 Aproksimasi LRU (Reference Bit, Second-Chance, Enhanced)]]
> - [[#3. Alokasi Frame dan Global vs Local Replacement|3. Alokasi Frame dan Global vs Local Replacement]]
>   - [[#3.1 Alokasi Minimum, Equal, dan Proportional|3.1 Alokasi Minimum, Equal, dan Proportional]]
>   - [[#3.2 Global Replacement vs Local Replacement|3.2 Global Replacement vs Local Replacement]]
> - [[#4. Thrashing, Working-Set Model, dan Page-Fault Frequency|4. Thrashing, Working-Set Model, dan Page-Fault Frequency]]
>   - [[#4.1 Mekanisme dan Diagnosis Thrashing|4.1 Mekanisme dan Diagnosis Thrashing]]
>   - [[#4.2 Working-Set Model dan Page-Fault Frequency|4.2 Working-Set Model dan Page-Fault Frequency]]
> - [[#5. Alokasi Memori Kernel: Buddy System dan Slab Allocator|5. Alokasi Memori Kernel: Buddy System dan Slab Allocator]]
>   - [[#5.1 Buddy System (Power-of-2 Allocator)|5.1 Buddy System (Power-of-2 Allocator)]]
>   - [[#5.2 Slab Allocator|5.2 Slab Allocator]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Demand Paging, Penanganan Page Fault, dan EAT

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *Demand paging*, *page fault* dan langkah penanganannya, EAT pada *demand paging*, serta **Lintas pertemuan** (*ordering* penanganan *page fault*).  
> **Kemampuan yang diuji:** Mengurutkan langkah penanganan *page fault*; menghitung EAT dan batas *page-fault rate*.

### 1.1 Konsep Demand Paging dan Valid-Invalid Bit

- **Memori Virtual (*Virtual Memory*):** Memisahkan ruang memori logis pengguna dari memori fisik sehingga program tetap bisa berjalan meski hanya sebagian halamannya dimuat di RAM.
- ***Demand Paging*:** Memuat *page* ke RAM **hanya ketika dibutuhkan** saat eksekusi (*lazy swapper / pager*), bukan memuat seluruh proses sejak awal.
  - Manfaat: I/O berkurang, pemakaian RAM lebih hemat, respons awal lebih cepat, dan lebih banyak proses dapat berjalan bersamaan.
- **Peran *Valid–Invalid Bit* pada *Demand Paging*:**
  - Awalnya seluruh entri *page table* diset `i` (*invalid*).
  - **`v` (*valid*):** *Page* legal dan **sedang berada di RAM** (*memory-resident*).
  - **`i` (*invalid*):** *Page* tidak valid (ilegal, di luar ruang proses) **atau** valid tetapi **belum dimuat ke RAM** (masih berada di *backing store* / disk). Akses ke entri bertanda `i` memicu ***page fault trap***.
- ***Pure Demand Paging*:** Memulai proses dengan **nol *page*** di RAM; instruksi pertama langsung memicu *page fault*.

---

### 1.2 Urutan Langkah Penanganan Page Fault

![[so-k9-penanganan-page-fault-01.png]]

- **Titik awal:** Instruksi `load M` merujuk *page* yang entri *page table*-nya bertanda `i`, sehingga MMU membangkitkan *trap* ke sistem operasi.
- **Akhir proses:** Setelah *page* disalin dari *backing store* ke *free frame* dan *page table* diperbarui menjadi `v`, instruksi yang tadi gagal diulang kembali (*restart instruction*).

#### Enam Langkah Baku Penanganan Page Fault (Rujukan Soal *Ordering*)

```mermaid
flowchart LR
    S1["1. Referensi page bertanda i -> Trap ke OS"] --> S2["2. Cek tabel internal: ilegal (abort) vs belum di RAM"]
    S2 --> S3["3. Cari free frame (atau pilih victim frame)"]
    S3 --> S4["4. Jadwalkan pembacaan disk ke frame tujuan"]
    S4 --> S5["5. Perbarui page table (bit = v) & frame table"]
    S5 --> S6["6. Restart instruksi penyebab page fault"]
```

1. Program merujuk suatu *page*; karena bit validitas bernilai `i`, terjadi ***trap* (*page fault*) ke sistem operasi**.
2. Sistem operasi memeriksa tabel internal (PCB) untuk memutuskan apakah referensi tersebut **ilegal (*abort*)** atau **sah tetapi belum berada di memori**.
3. Sistem operasi mencari ***free frame*** dari *free-frame list* (bila penuh, jalankan *page replacement* untuk membebaskan *victim frame*).
4. Sistem operasi menjadwalkan operasi disk untuk **menyalin *page* dari *backing store* ke *frame* tersebut**.
5. Setelah transfer disk selesai, sistem operasi memperbarui tabel internal dan *page table* dengan mengatur **bit validitas $= \text{v}$**.
6. Sistem operasi **mengulang (*restart*) instruksi** yang tadi terhenti akibat *page fault*.

---

### 1.3 Perhitungan EAT dan Batas Page-Fault Rate

Dengan laju *page fault* $p$ ($0 \le p \le 1$, di mana $p = 0$ berarti tidak ada *page fault* dan $p = 1$ berarti setiap akses memicu *page fault*):

$$\text{EAT} = (1 - p) \times T_{\text{mem}} + p \times T_{\text{pf}}$$

$$T_{\text{pf}} = \text{page-fault overhead} + \text{swap page out (bila dirty)} + \text{swap page in}$$

*Keterangan:*
- $p$ : Probabilitas terjadinya *page fault* (*page-fault rate*).
- $T_{\text{mem}}$ : Waktu akses memori utama (misal dalam nanodetik, $\text{ns}$).
- $T_{\text{pf}}$ : Waktu rata-rata layanan *page fault* (*page-fault service time*, umumnya dalam milidetik, $\text{ms}$; ingat $1\text{ ms} = 10^6\text{ ns}$).

> [!warning] Jebakan Ujian: Konversi Satuan & Batas Degradasi
> - Selalu samakan satuan $T_{\text{mem}}$ dan $T_{\text{pf}}$ (biasanya ubah milidetik ke nanodetik: $\times 1.000.000$) sebelum menghitung EAT atau $p$.
> - Jika soal meminta degradasi kinerja $< k\%$ (misal $< 10\%$), artinya $\text{EAT} < (1 + 0{,}10) \times T_{\text{mem}}$.

> [!example] Contoh Hitung EAT & Batas Page-Fault Rate
> **Kasus (Slide):** $T_{\text{mem}} = 200\text{ ns}$, $T_{\text{pf}} = 8\text{ ms} = 8.000.000\text{ ns}$.
> 1. **Persamaan EAT:** $\text{EAT} = (1 - p)(200) + p(8.000.000) = 200 + 7.999.800\,p\text{ ns}$.
> 2. **Jika $p = \frac{1}{1.000} = 0{,}001$:** $\text{EAT} = 200 + 7.999{,}8 = 8.199{,}8\text{ ns} \approx 8{,}2\ \mu\text{s}$ (melambat $41\times$).
> 3. **Batas $p$ agar degradasi $< 10\%$ ($\text{EAT} < 220\text{ ns}$):**
>    $$200 + 7.999.800\,p < 220 \implies 7.999.800\,p < 20 \implies p < \frac{20}{7.999.800} \approx \mathbf{0{,}0000025}$$
>    Artinya maksimal hanya boleh terjadi kurang dari $1$ *page fault* per $400.000$ akses memori.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#2. Algoritme Page Replacement dan Belady's Anomaly|Selanjutnya ke Algoritme Page Replacement dan Belady's Anomaly]]

---

## 2. Algoritme Page Replacement dan Belady's Anomaly

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *Page replacement* (FIFO, LRU, OPT, aproksimasi LRU), *Belady's anomaly*.  
> **Kemampuan yang diuji:** Menghitung jumlah *page fault* FIFO, LRU, dan OPT.  
> **Konvensi Kisi-Kisi UAS:** ***Frame* awalnya kosong, dan *page fault* saat *frame* masih kosong ikut dihitung.**

### 2.1 Mekanisme Page Replacement dan Modify (Dirty) Bit

Jika *page fault* terjadi saat tidak ada *frame* bebas, OS memilih satu ***victim frame*** untuk diganti:

![[so-k9-page-replacement-02.png]]

1. Pilih *victim frame* menggunakan algoritme *page replacement*.
2. **Optimasi *Modify (Dirty) Bit*:** Hanya tulis balik *victim page* ke disk jika bit *dirty* $= 1$ (pernah dimodifikasi sejak dimuat). Jika bersih ($0$), *victim* langsung ditimpa sehingga memangkas $1$ kali transfer I/O disk.
3. Ubah entri *page table* milik *victim* menjadi **`i`** (*invalid*), salin *page* baru ke *frame* $f$, lalu perbarui *page table* *page* baru menjadi **`v`**.

---

### 2.2 FIFO, OPT, LRU, dan Belady's Anomaly

| Algoritme | Aturan Pemilihan *Victim* saat *Frame* Penuh | Kena *Belady's Anomaly*? | Sifat & Catatan Kisi-Kisi |
| :--- | :--- | :---: | :--- |
| **FIFO (*First-In, First-Out*)** | Ganti *page* yang **paling lama masuk** ke memori (paling awal dimuat, meski sering dipakai). | **Ya** | Mudah (antrean FIFO), bukan *stack algorithm*. |
| **OPT (*Optimal*)** | Ganti *page* yang **tidak akan digunakan paling lama di masa depan** (indeks kemunculan berikutnya terjauh, atau tidak muncul lagi). | **Tidak** | Batas bawah teoretis (*page fault* paling minimum); mustahil diimplementasikan nyata karena butuh melihat masa depan. |
| **LRU (*Least Recently Used*)** | Ganti *page* yang **paling lama tidak digunakan di masa lalu** (melihat riwayat akses terakhir ke belakang). | **Tidak** | Termasuk *stack algorithm*; implementasi murni butuh *counter* waktu atau *doubly-linked stack* (mahal di perangkat keras). |

- ***Belady's Anomaly*:** Fenomena anomali pada **FIFO** di mana **menambah jumlah *frame*** justru **meningkatkan jumlah *page fault***.
  - Contoh klasik pada *reference string* `1,2,3,4,1,2,5,1,2,3,4,5`: dengan $3$ *frame* menghasilkan **$9$ *page fault***, sedangkan dengan $4$ *frame* naik menjadi **$10$ *page fault***.
  - **OPT dan LRU bebas dari *Belady's anomaly*** karena keduanya termasuk ***stack algorithms*** (himpunan *page* di memori untuk $n$ *frame* selalu merupakan subhimpunan dari $n+1$ *frame*).

![[so-k9-belady-anomaly-03.png]]

- **Pembacaan grafik:** Sumbu horizontal menunjukkan jumlah *frame* ($1$–$7$) dan sumbu vertikal jumlah *page fault* pada contoh FIFO; kenaikan kurva dari $9$ (pada $3$ *frame*) ke $10$ (pada $4$ *frame*) memperlihatkan *Belady's anomaly*.

> [!example] Prosedur & Contoh Trace FIFO, LRU, dan OPT (Konvensi Kisi-Kisi)
> *Reference string:* `2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2` dengan **$3$ *frame* awalnya kosong** (akses ulang ke *page* yang sudah di *frame* adalah **Hit**, tidak menambah *page fault*).
>
> | Akses | `2` | `3` | `2` | `1` | `5` | `2` | `4` | `5` | `3` | `2` | `5` | `2` | Total *Fault* |
> | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
> | **FIFO** | **F** `[2]` | **F** `[2,3]` | H | **F** `[2,3,1]` | **F** `[5,3,1]` | **F** `[5,2,1]` | **F** `[5,2,4]` | H | **F** `[3,2,4]` | H | **F** `[3,5,4]` | **F** `[3,5,2]` | **9** |
> | **LRU** | **F** `[2]` | **F** `[2,3]` | H | **F** `[2,3,1]` | **F** `[2,5,1]` | H | **F** `[2,5,4]` | H | **F** `[3,5,4]` | **F** `[3,5,2]` | H | H | **7** |
> | **OPT** | **F** `[2]` | **F** `[2,3]` | H | **F** `[2,3,1]` | **F** `[2,3,5]` | H | **F** `[4,3,5]` | H | H | **F** `[2,3,5]` | H | H | **6** |
>
> *Penjelasan kunci pada langkah `5`:* Frame penuh `[2,3,1]`. **FIFO** mengganti `2` (masuk paling awal); **LRU** mengganti `3` (terakhir dipakai di posisi 2, sedangkan `2` baru dipakai di posisi 3 dan `1` di posisi 4); **OPT** mengganti `1` (tidak dipakai lagi di masa depan).

---

### 2.3 Aproksimasi LRU (Reference Bit, Second-Chance, Enhanced)

Karena LRU murni mahal, sistem operasi memakai bit perangkat keras:
1. ***Reference-Bit Algorithm*:** Tiap *page* punya 1 *reference bit* (awal `0`, menjadi `1` saat diakses). Saat mengganti, pilih *page* dengan bit `0` (urutan usia persis tidak diketahui).
2. ***Second-Chance (Clock) Algorithm*:** Antrean melingkar berbasis FIFO + *reference bit*:
   - Jika *page* yang ditunjuk jarum memiliki `reference bit = 0` $\implies$ **ganti**.
   - Jika `reference bit = 1` $\implies$ beri kesempatan kedua (**reset bit menjadi `0`**, biarkan di RAM, geser jarum ke *page* berikutnya). Jika semua bit `1`, algoritme merosot menjadi FIFO.
3. ***Enhanced Second-Chance*:** Menggunakan pasangan terurut `(reference bit, modify bit)` dengan urutan prioritas penggantian dari terbaik ke terburuk:
   - **`(0, 0)`** tidak baru dipakai & bersih $\to$ **korban terbaik**.
   - **`(0, 1)`** tidak baru dipakai & kotor $\to$ perlu tulis ke disk sebelum diganti.
   - **`(1, 0)`** baru dipakai & bersih $\to$ kemungkinan segera dipakai lagi.
   - **`(1, 1)`** baru dipakai & kotor $\to$ korban paling dihindari.

![[so-k9-second-chance-clock-04.png]]

- **Mekanisme pada diagram:** Pada kondisi **(a)** jarum `next victim` menunjuk *page* ber-bit `1`; bit tersebut di-reset menjadi `0` beserta *page* berikutnya yang juga `1`, hingga di **(b)** jarum berhenti pada *page* pertama ber-bit `0` untuk diganti.

> [!navigasi] Navigasi Subbab
> [[#1. Demand Paging, Penanganan Page Fault, dan EAT|Sebelumnya ke Demand Paging, Penanganan Page Fault, dan EAT]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Alokasi Frame dan Global vs Local Replacement|Selanjutnya ke Alokasi Frame dan Global vs Local Replacement]]

---

## 3. Alokasi Frame dan Global vs Local Replacement

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Alokasi *frame* (*equal* dan *proportional*), *global* vs *local replacement*.  
> **Kemampuan yang diuji:** Menghitung alokasi *frame* (*equal* dan *proportional*).  
> **Konvensi Kisi-Kisi UAS:** ***Proportional allocation* dibulatkan ke bawah ($\lfloor \cdot \rfloor$).**

### 3.1 Alokasi Minimum, Equal, dan Proportional

- **Batas Minimum *Frame*:** Ditentukan arsitektur CPU (jumlah maksimum *page* yang dapat disentuh satu instruksi agar dapat di-*restart* bila *page fault*, misal $6$ *frame* pada IBM 370).
- ***Equal Allocation*:** Membagi $m$ *frame* bebas secara merata kepada $n$ proses:

$$a_i = \left\lfloor \frac{m}{n} \right\rfloor$$

- ***Proportional Allocation*:** Membagi $m$ *frame* secara proporsional terhadap ukuran masing-masing proses $s_i$ (dengan $S = \sum s_i$), **dibulatkan ke bawah sesuai konvensi kisi-kisi**:

$$a_i = \left\lfloor \frac{s_i}{S} \times m \right\rfloor, \qquad S = \sum_{k=1}^{n} s_k$$

*Keterangan:*
- $m$ : Total *frame* bebas yang tersedia untuk proses pengguna (setelah dikurangi kebutuhan OS).
- $s_i$ : Ukuran ruang memori (atau jumlah *page*) proses $P_i$.
- $a_i$ : Jumlah *frame* yang dialokasikan kepada proses $P_i$ (sisa *frame* akibat pembulatan ke bawah masuk ke *free-frame buffer pool*).

> [!example] Contoh Hitung Proportional Allocation (Pembulatan ke Bawah)
> Tersedia $m = 50$ *frame* untuk tiga proses dengan ukuran $s_1 = 15$, $s_2 = 40$, dan $s_3 = 65$ ($S = 15 + 40 + 65 = 120$):
> - $a_1 = \lfloor \frac{15}{120} \times 50 \rfloor = \lfloor 6{,}25 \rfloor = \mathbf{6}$ *frame*
> - $a_2 = \lfloor \frac{40}{120} \times 50 \rfloor = \lfloor 16{,}67 \rfloor = \mathbf{16}$ *frame*
> - $a_3 = \lfloor \frac{65}{120} \times 50 \rfloor = \lfloor 27{,}08 \rfloor = \mathbf{27}$ *frame*
> *(Total terpakai $49$ *frame*; sisa $1$ *frame* di pool bebas).*

---

### 3.2 Global Replacement vs Local Replacement

| Aspek | *Global Replacement* | *Local Replacement* |
| :--- | :--- | :--- |
| **Sumber *Victim Frame*** | Proses boleh mengambil *frame* pengganti dari **seluruh *frame* sistem** (termasuk milik proses lain). | Proses hanya boleh memilih *victim* dari **kumpulan *frame* miliknya sendiri**. |
| **Kinerja & *Throughput*** | ***Throughput* sistem lebih tinggi** (lebih umum dipakai, misal via *reclaiming pages* berambang minimum/maksimum). | Kinerja tiap proses **lebih konsisten/terisolasi**, namun memori bisa kurang termanfaatkan (*underutilized*). |
| **Risiko *Thrashing*** | Satu proses rakus memori dapat memicu *page fault* berantai pada proses lain (*execution time* bervariasi). | Membatasi efek *thrashing* agar tidak menular ke proses lain. |

> [!navigasi] Navigasi Subbab
> [[#2. Algoritme Page Replacement dan Belady's Anomaly|Sebelumnya ke Algoritme Page Replacement dan Belady's Anomaly]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Thrashing, Working-Set Model, dan Page-Fault Frequency|Selanjutnya ke Thrashing, Working-Set Model, dan Page-Fault Frequency]]

---

## 4. Thrashing, Working-Set Model, dan Page-Fault Frequency

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *Thrashing* dan *working set*.  
> **Kemampuan yang diuji:** Mendiagnosis *thrashing* dan menentukan tindakan mitigasinya.

### 4.1 Mekanisme dan Diagnosis Thrashing

***Thrashing*** adalah kondisi ketika proses menghabiskan **lebih banyak waktu untuk *paging* (*swapping pages in and out*) daripada mengeksekusi instruksi** karena jumlah *frame* yang dimilikinya lebih kecil daripada himpunan *page* aktifnya (*locality*).

![[so-k9-thrashing-kurva-05.png]]

- **Lingkaran setan penyebab *thrashing*:**
  1. Proses kekurangan *frame* $\to$ laju *page fault* melonjak $\to$ proses banyak menunggu disk I/O $\to$ **utilisasi CPU anjlok drastis**.
  2. Jika OS salah mendiagnosis utilisasi CPU rendah sebagai "kurang proses", penjadwal justru **menaikkan *degree of multiprogramming*** (menambah proses baru ke RAM).
  3. Proses baru mencuri *frame* proses lama (*global replacement*), memperparah *page fault* hingga utilisasi CPU jatuh mendekati nol.
- **Tanda diagnosis di soal:** Utilisasi CPU turun tajam padahal aktivitas disk/*swap* sangat tinggi dan *degree of multiprogramming* meningkat melewati titik puncak kurva.
- **Solusi utama:** **Kurangi *degree of multiprogramming*** (*suspend* atau *swap out* sebagian proses) serta gunakan ***local* atau *priority page replacement***.

---

### 4.2 Working-Set Model dan Page-Fault Frequency

Berdasarkan **prinsip lokalitas (*locality model*)**, proses bergerak dari satu gugus *page* aktif (*locality*) ke gugus lainnya.

![[so-k9-working-set-window-06.png]]

- **Working-Set Window ($\Delta$):** Jendela tetap berisi $\Delta$ referensi *page* terakhir.
- **Working-Set Size ($\text{WSS}_i$):** Banyaknya **nomor *page* unik** yang direferensikan proses $P_i$ dalam jendela $\Delta$ terakhir (contoh pada diagram: $WS(t_1) = \{1, 2, 5, 6, 7\} \implies \text{WSS} = 5$; $WS(t_2) = \{3, 4\} \implies \text{WSS} = 2$).
- **Kriteria Diagnosis *Thrashing*:**

$$D = \sum_{i} \text{WSS}_i$$

- Jika **$D \le m$** (total *frame* tersedia mencukupi total kebutuhan *working set* seluruh proses): sistem aman.
- Jika **$D > m$**: **terjadi *thrashing*** $\implies$ OS wajib menunda/*swap out* satu atau lebih proses hingga $D \le m$.
- **Page-Fault Frequency (PFF):** Pendekatan langsung berbasis batas atas (*upper bound*) dan batas bawah (*lower bound*) laju *page fault* pada *local replacement*:
  - Laju *page fault* **melampaui *upper bound*** $\to$ **tambah *frame*** ke proses (bila tidak ada *frame* bebas, *swap out* proses).
  - Laju *page fault* **di bawah *lower bound*** $\to$ **kurangi *frame*** dari proses tersebut.

> [!navigasi] Navigasi Subbab
> [[#3. Alokasi Frame dan Global vs Local Replacement|Sebelumnya ke Alokasi Frame dan Global vs Local Replacement]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#5. Alokasi Memori Kernel: Buddy System dan Slab Allocator|Selanjutnya ke Alokasi Memori Kernel: Buddy System dan Slab Allocator]]

---

## 5. Alokasi Memori Kernel: Buddy System dan Slab Allocator

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Alokasi memori kernel (*buddy system* dan *slab allocator*).  
> **Kemampuan yang diuji:** Menghitung ukuran blok *buddy*; membandingkan cara kerja dan keunggulan *buddy system* vs *slab allocator*.

Memori kernel dikelola terpisah dari memori pengguna karena kernel meminta objek berukuran bervariasi (sering kali lebih kecil dari 1 *page*) dan beberapa perangkat I/O mewajibkan halaman memori yang **bersebelahan secara fisik (*physically contiguous*)**.

### 5.1 Buddy System (Power-of-2 Allocator)

- Mengalokasikan memori dari segmen berukuran pangkat dua ($2^k$) yang terdiri atas halaman fisik bersebelahan.
- **Aturan ukuran blok:** Permintaan sebesar $r$ selalu **dibulatkan ke atas ke pangkat dua terdekat**:

$$\text{Ukuran Blok Buddy} = 2^{\lceil \log_2 r \rceil}$$

- Jika belum ada blok ukuran tersebut, blok berukuran lebih besar dibelah menjadi dua ***buddies*** berukuran setengahnya secara berulang hingga ukuran yang tepat tercapai.

![[so-k9-buddy-system-07.png]]

- **Contoh pada diagram:** Tersedia segmen $256\text{ KB}$, kernel meminta $21\text{ KB}$ ($2^4 = 16 < 21 \le 32 = 2^5$). Blok $256\text{ KB}$ dibelah menjadi $128\text{ KB}$ ($A_L, A_R$), $A_L$ dibelah menjadi $64\text{ KB}$ ($B_L, B_R$), dan $B_L$ dibelah menjadi $32\text{ KB}$ ($C_L, C_R$); satu blok $32\text{ KB}$ dipakai untuk memenuhi permintaan $21\text{ KB}$ (fragmentasi internal $= 32 - 21 = 11\text{ KB}$).
- **Kelebihan & Kelemahan:** Penggabungan ulang (*coalescing*) dua *buddy* bebas menjadi blok besar berlangsung **sangat cepat**; kelemahannya adalah **fragmentasi internal** akibat pembulatan pangkat dua.

---

### 5.2 Slab Allocator

![[so-k9-slab-allocator-08.png]]

- **Struktur:**
  - **Slab:** Satu atau lebih halaman memori fisik yang bersebelahan.
  - **Cache:** Kumpulan satu atau lebih *slab*, masing-masing **khusus untuk satu tipe struktur data kernel unik** (misal *cache* khusus *process descriptor*, *file object*, atau *semaphore*), berisi instansiasi objek berukuran tetap yang berstatus `free` atau `used`.
- **Urutan alokasi:** Cari slot `free` pada *slab* berstatus *partial* $\to$ jika habis, ambil dari *slab* *empty* $\to$ jika tidak ada, alokasikan *slab* baru dari *page allocator*.
- **Keunggulan dibanding *Buddy System*:** **Tidak ada fragmentasi** (ukuran slot persis sesuai ukuran objek kernel) dan **alokasi/dealokasi sangat cepat** karena objek sudah terinisialisasi di *cache*.

> [!navigasi] Navigasi Subbab
> [[#4. Thrashing, Working-Set Model, dan Page-Fault Frequency|Sebelumnya ke Thrashing, Working-Set Model, dan Page-Fault Frequency]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> Belum tersedia berkas arsip soal UAS Sistem Operasi pada vault. Sesuai Protokol 04, berkas soal memuat **8 soal latihan terarah berbasis Kisi-Kisi UAS KOM1313** yang mencakup **3 isian angka** tanpa satuan (*page fault* FIFO/LRU/OPT, EAT *demand paging*, dan ukuran blok *buddy* / *proportional allocation*), **2 pilihan ganda tunggal**, **1 pilihan ganda multi-jawaban** (dengan penalti opsi salah), **1 menjodohkan**, dan **1 mengurutkan (*ordering*)** langkah penanganan *page fault* (terverifikasi skrip Python).

![[K9_Memori_Virtual_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal evaluasi bab](../Soal/K9_Memori_Virtual_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#5. Alokasi Memori Kernel: Buddy System dan Slab Allocator|Sebelumnya ke Alokasi Memori Kernel: Buddy System dan Slab Allocator]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K9: Memori Virtual (Kisi-Kisi UAS)</b>"]

    Root --> B1["<b>1. Demand Paging & EAT</b>"]
    Root --> B2["<b>2. Page Replacement</b>"]
    Root --> B3["<b>3. Alokasi Frame</b>"]
    Root --> B4["<b>4. Thrashing & Working Set</b>"]
    Root --> B5["<b>5. Memori Kernel</b>"]

    B1 --> B1_1["<b>Penanganan Page Fault</b><br/>- Bit i -> trap OS -> cek legalitas<br/>- Muat dari disk -> bit v -> restart"]
    B1 --> B1_2["<b>EAT Demand Paging</b><br/>- EAT = (1-p)*T_mem + p*T_pf<br/>- Samakan satuan ns vs ms"]

    B2 --> B2_1["<b>FIFO, LRU, OPT</b><br/>- Frame awal kosong ikut dihitung<br/>- FIFO kena Belady's anomaly"]
    B2 --> B2_2["<b>Aproksimasi LRU</b><br/>- Second-chance: bit 1 -> 0 lalu geser<br/>- Enhanced: (ref, mod) pilih (0,0)"]

    B3 --> B3_1["<b>Equal & Proportional</b><br/>- Equal: floor(m/n)<br/>- Proportional: floor(s_i / S * m)"]
    B3 --> B3_2["<b>Global vs Local</b><br/>- Global: throughput tinggi, bisa menular<br/>- Local: stabil, cegah efek berantai"]

    B4 --> B4_1["<b>Diagnosis Thrashing</b><br/>- CPU util anjlok saat disk sibuk<br/>- Terjadi bila D = sum(WSS_i) > m"]
    B4 --> B4_2["<b>Mitigasi Thrashing</b><br/>- Suspend / swap out proses<br/>- Kendalikan lewat PFF upper/lower"]

    B5 --> B5_1["<b>Buddy System</b><br/>- Ukuran blok = 2^ceil(log2 r)<br/>- Coalesce cepat, ada frag internal"]
    B5 --> B5_2["<b>Slab Allocator</b><br/>- Cache khusus objek + slabs<br/>- Tanpa fragmentasi, alokasi instan"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sistem Operasi|Halaman Utama Sistem Operasi]]
