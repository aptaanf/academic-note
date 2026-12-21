---
title: "Struktur Penyimpanan Massal (Mass Storage Structure)"
course: "Sistem Operasi"
meeting: "K10"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K10: Struktur Penyimpanan Massal (Mass Storage Structure)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K9_Memori_Virtual|K9: Memori Virtual]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K11_File_System_Interface|K11: File System Interface]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 10: Mass Storage Structure** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada kompetensi yang diuji: (1) struktur fisik **HDD** (*seek time*, *rotational latency*) dan **NVM/NAND flash** (baca/tulis per *page*, hapus per *block*, FTL, *garbage collection*, *wear leveling*); (2) perhitungan total pergerakan *head* dan perbandingan **FCFS, SSTF, SCAN, C-SCAN, LOOK**, serta penjadwalan **NVM**; (3) *logical formatting*, *swap space*, dan perbedaan **NAS** vs **SAN**; serta (4) pemilihan level **RAID** (**0, 1, 4, 5, 6, 0+1, 1+0**) sesuai kebutuhan keandalan, kapasitas, dan performa.

**Sumber materi:** [[K10 - Mass Storage Structure.pdf|Slide K10 - Mass Storage Structure]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 11) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Struktur Fisik HDD dan NVM (NAND Flash)|1. Struktur Fisik HDD dan NVM (NAND Flash)]]
>   - [[#1.1 Struktur HDD, Seek Time, dan Rotational Latency|1.1 Struktur HDD, Seek Time, dan Rotational Latency]]
>   - [[#1.2 Struktur NVM (NAND Flash), FTL, dan Wear Leveling|1.2 Struktur NVM (NAND Flash), FTL, dan Wear Leveling]]
> - [[#2. Penjadwalan Disk HDD dan NVM|2. Penjadwalan Disk HDD dan NVM]]
>   - [[#2.1 Algoritme Penjadwalan HDD (FCFS, SSTF, SCAN, C-SCAN, LOOK)|2.1 Algoritme Penjadwalan HDD (FCFS, SSTF, SCAN, C-SCAN, LOOK)]]
>   - [[#2.2 Penjadwalan NVM dan Perbandingan dengan HDD|2.2 Penjadwalan NVM dan Perbandingan dengan HDD]]
> - [[#3. Logical Formatting, Swap Space, dan Storage Attachment|3. Logical Formatting, Swap Space, dan Storage Attachment]]
>   - [[#3.1 Physical vs Logical Formatting dan Swap Space|3.1 Physical vs Logical Formatting dan Swap Space]]
>   - [[#3.2 Storage Attachment: Host-Attached, NAS, dan SAN|3.2 Storage Attachment: Host-Attached, NAS, dan SAN]]
> - [[#4. Struktur RAID dan Pemilihan Level RAID|4. Struktur RAID dan Pemilihan Level RAID]]
>   - [[#4.1 Konsep Striping, Mirroring, Paritas, dan RAID 0+1 vs 1+0|4.1 Konsep Striping, Mirroring, Paritas, dan RAID 0+1 vs 1+0]]
>   - [[#4.2 Matriks Pemilihan Level RAID|4.2 Matriks Pemilihan Level RAID]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Struktur Fisik HDD dan NVM (NAND Flash)

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Struktur HDD dan NVM (*NAND flash*), *seek time*.  
> **Kemampuan yang diuji:** Membedakan komponen & metrik kinerja HDD vs karakteristik operasi NVM (*page* vs *block*, FTL, *wear leveling*).

### 1.1 Struktur HDD, Seek Time, dan Rotational Latency

![[so-k10-struktur-hdd-01.png]]

- **Geometri Fisik:** Piringan (*platter*) berputar pada *spindle*; permukaan terbagi atas lintasan konsentris (**track**) dan potongan kecil (**sector**); seluruh *track* pada posisi radial sama di semua *platter* membentuk **cylinder**.
- **Metrik Kinerja HDD:**
  - **Seek Time:** Waktu menggerakkan lengan disk (*disk arm*) menuju *cylinder* tujuan (sebanding dengan jarak pergerakan *head*).
  - **Rotational Latency:** Waktu menunggu *sector* berputar tepat di bawah *read-write head* ($\text{rata-rata} = \frac{1}{2} \times \frac{60}{\text{RPM}}$ detik).
  - **Transfer Rate:** Kecepatan aliran data antara *drive* dan komputer.
  - **Positioning / Access Time:** $\text{Seek Time} + \text{Rotational Latency}$.

$$\text{Average I/O Time} = \text{Average Access Time} + \frac{\text{Amount to Transfer}}{\text{Transfer Rate}} + \text{Controller Overhead}$$

- **Address Mapping:** Disk dialamatkan secara logis sebagai larik 1D blok logis (*Logical Block Address / LBA*) mulai dari sektor `0` pada *track* pertama silinder terluar menuju silinder terdalam.

---

### 1.2 Struktur NVM (NAND Flash), FTL, dan Wear Leveling

**Nonvolatile Memory (NVM)** seperti SSD terhubung lewat *interface* cepat seperti **NVMe** langsung ke bus PCIe (menghilangkan *seek time* dan *rotational latency* karena tanpa komponen bergerak).

![[so-k10-nand-flash-pages-02.png]]

- **Asimetri Baca/Tulis vs Hapus:**
  - Data dibaca dan ditulis dalam satuan ***page***, tetapi **tidak dapat ditimpa langsung (*no overwrite in-place*)**.
  - Untuk menulis ulang, data lama ditandai ***invalid*** dan halaman harus **dihapus terlebih dahulu dalam satuan *block*** yang jauh lebih besar (memiliki batas siklus hapus terbatas $\approx 100.000$ kali).
- **Algoritme Pengendali NAND Flash:**
  - **Flash Translation Layer (FTL):** Memetakan LBA logis ke *page* fisik yang berstatus *valid*.
  - **Garbage Collection (GC) & Overprovisioning:** Menyalin *page* valid dari sebuah *block* ke ruang kerja cadangan (*overprovisioning*) lalu menghapus seluruh *block* agar *invalid page* kembali bebas.
  - **Wear Leveling:** Meratakan penulisan ke seluruh sel fisik agar tidak ada blok yang aus lebih cepat.

---

## 2. Penjadwalan Disk HDD dan NVM

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** Penjadwalan disk (FCFS, SSTF, SCAN, C-SCAN, LOOK), penjadwalan NVM.  
> **Kemampuan yang diuji:** Menghitung total pergerakan *head*; membandingkan algoritme penjadwalan.  
> **Konvensi Kisi-Kisi UAS:** **SCAN bergerak sampai silinder ujung sebelum berbalik; LOOK berbalik pada permintaan terjauh.**

### 2.1 Algoritme Penjadwalan HDD (FCFS, SSTF, SCAN, C-SCAN, LOOK)

Untuk antrean permintaan silinder $q_1, q_2, \dots, q_k$ dan posisi awal *head* $h_0$ pada rentang silinder $[0, C_{\max}]$, total pergerakan *head* adalah jumlah jarak absolut antar-posisi yang dikunjungi berurutan:

$$\text{Total Pergerakan Head} = \sum_{i=1}^{m} |h_i - h_{i-1}|$$

| Algoritme | Aturan Gerak *Head* | Kelebihan | Kelemahan |
| :--- | :--- | :--- | :--- |
| **FCFS** | Melayani permintaan **persis sesuai urutan kedatangan** di antrean. | Adil mutlak, bebas *starvation*. | Pergerakan *head* bolak-balik sangat boros (*seek time* besar). |
| **SSTF** (*Shortest Seek Time First*) | Selalu memilih permintaan dengan **jarak silinder terdekat** dari posisi *head* saat ini. | Total pergerakan *head* kecil. | **Berpotensi *starvation*** bagi permintaan di silinder ujung yang jauh. |
| **SCAN** (*Elevator*) | Bergerak satu arah sambil melayani permintaan **hingga menyentuh silinder ujung ($0$ atau $C_{\max}$)**, lalu berbalik arah. | Bebas *starvation*, bagus pada beban disk tinggi. | Permintaan yang baru lewat di belakang *head* harus menunggu dua arah penuh. |
| **LOOK** | Seperti SCAN, tetapi **langsung berbalik pada permintaan terjauh** (tidak pergi ke silinder ujung kosong). | Lebih hemat langkah daripada SCAN karena tidak menyentuh ujung tanpa permintaan. | Masih memiliki ketimpangan waktu tunggu antara tepi dan tengah disk. |
| **C-SCAN** (*Circular SCAN*) | Bergerak satu arah hingga ujung ($C_{\max}$), **langsung kembali ke ujung awal ($0$) tanpa melayani permintaan saat balik**, lalu menyapu searah lagi. *(C-LOOK: berbalik di permintaan terjauh menuju permintaan terujung lainnya).* | **Waktu tunggu jauh lebih seragam** dibanding SCAN. | Total pergerakan *head* membesar karena lompatan balik penuh ($C_{\max} \to 0$). |

![[so-k10-disk-fcfs-03.png]]
![[so-k10-disk-scan-04.png]]
![[so-k10-disk-cscan-05.png]]

- **Pembacaan diagram lintasan slide (`queue = 98, 183, 37, 122, 14, 124, 65, 67`, `head = 53`, silinder `0..199`):**
  - **FCFS:** `53 -> 98 -> 183 -> 37 -> 122 -> 14 -> 124 -> 65 -> 67` $= 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = \mathbf{640}$.
  - **SCAN (bergerak ke arah `0`):** `53 -> 37 -> 14 -> 0 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183` $= (53 - 0) + (183 - 0) = \mathbf{236}$.
  - **C-SCAN (bergerak ke arah `199`):** `53 -> 65 -> 67 -> 98 -> 122 -> 124 -> 183 -> 199 -> 0 -> 14 -> 37` $= (199 - 53) + (199 - 0) + (37 - 0) = 146 + 199 + 37 = \mathbf{382}$.

> [!warning] Jebakan Ujian: SCAN vs LOOK & Catatan Angka Slide
> - **Jangan tertukar:** Pada **SCAN**, *head* **wajib menyentuh silinder ujung** (`0` atau `199`) sebelum berbalik arah. Pada **LOOK**, *head* langsung berbalik di permintaan terjauh.
> - *Catatan slide:* Teks slide 11.21 menyebut `208` untuk SCAN, padahal lintasan di gambar slide 11.22 menyentuh `0` yang totalnya **`236`** (`208` adalah hasil **LOOK**: $(53-14)+(183-14)=39+169=208$). Selalu hitung mengikuti definisi resmi kisi-kisi!

> [!example] Contoh Hitung Lengkap 5 Algoritme (Antrean Baru)
> Silinder `0..199`, posisi awal *head* $= 50$, arah awal gerak **naik (menuju `199`)**, antrean: `82, 170, 43, 140, 24, 16, 190`.
> - **FCFS:** `50 -> 82 -> 170 -> 43 -> 140 -> 24 -> 16 -> 190` $= 32 + 88 + 127 + 97 + 116 + 8 + 174 = \mathbf{642}$.
> - **SSTF:** `50 -> 43 -> 24 -> 16 -> 82 -> 140 -> 170 -> 190` $= (50 - 16) + (190 - 16) = 34 + 174 = \mathbf{208}$.
> - **SCAN (naik ke `199`):** `50 -> 82 -> 140 -> 170 -> 190 -> 199 -> 43 -> 24 -> 16` $= (199 - 50) + (199 - 16) = 149 + 183 = \mathbf{332}$.
> - **LOOK (naik ke `190`):** `50 -> 82 -> 140 -> 170 -> 190 -> 43 -> 24 -> 16` $= (190 - 50) + (190 - 16) = 140 + 174 = \mathbf{314}$.
> - **C-SCAN (naik ke `199` $\to$ `0`):** `50 -> 82 -> 140 -> 170 -> 190 -> 199 -> 0 -> 16 -> 24 -> 43` $= (199 - 50) + 199 + 43 = \mathbf{391}$.

---

### 2.2 Penjadwalan NVM dan Perbandingan dengan HDD

- **Mengapa tidak memakai SCAN/SSTF?** NVM tidak memiliki *disk head* maupun *rotational latency*, sehingga jarak fisik LBA tidak memengaruhi waktu akses.
- **Penjadwalan NVM (mis. NOOP):** Tidak mengurutkan LBA untuk meminimalkan *seek*, melainkan memakai antrean sederhana (FIFO) sambil **menggabungkan (*merge*) permintaan LBA yang berdekatan**.
- **Karakteristik Kinerja:** NVM jauh unggul pada **random I/O** dan **IOPS** (ratusan ribu IOPS vs ratusan pada HDD), sedangkan HDD relatif kompetitif hanya pada *sequential I/O* besar. Namun kinerja tulis NVM dapat menurun akibat ***write amplification*** (satu penulisan logis memicu *garbage collection* dan banyak baca/tulis fisik).

> [!navigasi] Navigasi Subbab
> [[#1. Struktur Fisik HDD dan NVM (NAND Flash)|Sebelumnya ke Struktur Fisik HDD dan NVM (NAND Flash)]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#3. Logical Formatting, Swap Space, dan Storage Attachment|Selanjutnya ke Logical Formatting, Swap Space, dan Storage Attachment]]

---

## 3. Logical Formatting, Swap Space, dan Storage Attachment

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** *Logical formatting*, *swap space*, *storage attachment* (SAN, NAS).  
> **Kemampuan yang diuji:** Membedakan *low-level* vs *logical formatting*, fungsi *swap space*, serta arsitektur **NAS** vs **SAN**.

### 3.1 Physical vs Logical Formatting dan Swap Space

| Tahap Persiapan Disk | Tujuan & Hasil |
| :--- | :--- |
| **1. *Low-Level (Physical) Formatting*** | Membagi piringan menjadi *sector* (header + data, umumnya $512\text{ B}$ + *Error-Correction Code / ECC*) agar pengontrol disk dapat membaca/menulis fisik. |
| **2. *Partitioning*** | Membagi disk menjadi satu atau lebih kelompok silinder yang diperlakukan sebagai disk logis terpisah (*root partition*, *boot block*). |
| **3. *Logical Formatting*** | **"Membuat *file system*"** — menulis struktur data awal *file system* (direktori kosong, *free-space map*, metadata) ke dalam partisi dan mengelompokkan blok menjadi *cluster*. |

- ***Swap Space*:** Ruang penyimpanan sekunder yang dipakai untuk memindahkan proses utuh (*swapping*) atau halaman memori (*paging*) saat RAM tidak mencukupi.
  - Dapat berupa **partisi mentah (*raw partition*)** khusus (lebih cepat karena bebas overhead *file system*) atau **berkas di dalam *file system*** (lebih fleksibel diubah ukurannya).
  - Sebaiknya ditempatkan pada perangkat terdedikasi (*dedicated*) dan dapat disebar di beberapa perangkat untuk membagi beban I/O.

---

### 3.2 Storage Attachment: Host-Attached, NAS, dan SAN

1. **Host-Attached Storage:** Terhubung langsung lewat port I/O lokal (SATA, SAS, USB, Fibre Channel, NVMe/PCIe) melalui *host-bus adapter (HBA)* dengan transfer DMA.
2. **Network-Attached Storage (NAS)** vs **Storage Area Network (SAN):**

![[so-k10-arsitektur-nas-06.png]]
![[so-k10-arsitektur-san-07.png]]

| Dimensi | **NAS (*Network-Attached Storage*)** | **SAN (*Storage Area Network*)** |
| :--- | :--- | :--- |
| **Unit Akses** | **File-level** (menempelkan *file system* jarak jauh). | **Block-level** (menyediakan blok mentah / LUN yang tampak sebagai disk lokal bagi server). |
| **Jaringan & Protokol** | Berbagi jaringan **LAN/WAN** bersama trafik klien via **NFS**, **CIFS/SMB** (berbasis RPC/TCP-IP). *(Catatan: iSCSI mengirim blok SCSI lewat IP).* | **Jaringan *storage* terpisah** berkecepatan tinggi (*Fibre Channel switches* atau *InfiniBand*) menghubungkan banyak *server* ke banyak *storage array* via **LUN Masking**. |
| **Dampak Trafik** | Mengonsumsi *bandwidth* jaringan LAN utama klien. | **Memisahkan trafik storage dari LAN/WAN**, latensi rendah, sangat fleksibel menambah *host/storage* skala pusat data. |

> [!navigasi] Navigasi Subbab
> [[#2. Penjadwalan Disk HDD dan NVM|Sebelumnya ke Penjadwalan Disk HDD dan NVM]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#4. Struktur RAID dan Pemilihan Level RAID|Selanjutnya ke Struktur RAID dan Pemilihan Level RAID]]

---

## 4. Struktur RAID dan Pemilihan Level RAID

> [!note] 🎯 Fokus Kisi-Kisi
> **Cakupan:** RAID.  
> **Kemampuan yang diuji:** Memilih level RAID yang tepat untuk suatu kebutuhan (kapasitas, performa, toleransi kerusakan).

### 4.1 Konsep Striping, Mirroring, Paritas, dan RAID 0+1 vs 1+0

**RAID (*Redundant Array of Inexpensive Disks*)** menggabungkan beberapa disk fisik menjadi satu unit penyimpanan untuk meningkatkan performa (*disk striping*) dan/atau keandalan (*redundancy*). Keandalan tambahan juga didukung oleh ***hot spare*** (disk cadangan menganggur untuk *rebuild* otomatis) serta ***NVRAM*** (mempercepat *write*).

![[so-k10-raid-levels-08.png]]
![[so-k10-raid-01-vs-10-09.png]]

- **Mengapa RAID 1+0 (*Striped Mirrors*) lebih unggul daripada RAID 0+1 (*Mirrored Stripes*)?**
  - Pada **RAID 0+1**, kegagalan **1 disk** (`x`) melumpuhkan seluruh *stripe set* sisi atas; jika **1 disk lagi di sisi bawah** rusak, seluruh array langsung **kehilangan data**.
  - Pada **RAID 1+0**, setiap disk memiliki pasangan *mirror* tersendiri; kegagalan 1 disk hanya mengganggu satu pasang *mirror* sehingga array tetap tahan meski beberapa disk rusak selama tidak mengenai dua disk dari pasangan *mirror* yang sama.

---

### 4.2 Matriks Pemilihan Level RAID

Dengan $N$ buah disk identik berkapasitas masing-masing $C$:

| Level RAID | Mekanisme Utama | Min. Disk | Kapasitas Efektif | Toleransi Kegagalan | Kebutuhan Paling Tepat |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **RAID 0** | *Striping* murni tanpa redundansi | $2$ | $N \times C$ ($100\%$) | **$0$ disk** (1 rusak = data hilang) | Data sementara/*scratch*, *rendering*, I/O cepat **tanpa butuh keandalan**. |
| **RAID 1** | *Mirroring / shadowing* penuh | $2$ | $\frac{N}{2} \times C$ ($50\%$) | $1$ disk per pasangan *mirror* | OS/sistem kritis skala kecil dengan **keandalan tinggi & baca cepat** (boros kapasitas). |
| **RAID 4** | *Block-interleaved parity* pada **1 disk paritas khusus** | $3$ | $(N - 1) \times C$ | **$1$ disk** | Jarang dipakai; **disk paritas tunggal menjadi *bottleneck* tulis**. |
| **RAID 5** | *Block-interleaved **distributed parity*** (paritas disebar ke semua disk) | $3$ | $(N - 1) \times C$ | **$1$ disk** | Keseimbangan **efisiensi kapasitas & keandalan** untuk server berkas umum (hindari tulis acak sangat berat). |
| **RAID 6** | Redundansi ganda **$P + Q$** terdistribusi | $4$ | $(N - 2) \times C$ | **$2$ disk sekaligus** | Penyimpanan kapasitas besar kritis yang **harus tahan 2 disk mati bersamaan** saat *rebuild* lama. |
| **RAID 1+0 (10)** | *Mirror* terlebih dahulu, lalu di-*stripe* | $4$ | $\frac{N}{2} \times C$ ($50\%$) | Min. $1$ disk (hingga $N/2$ asal beda pasangan) | Basis data transaksional / beban **tulis acak tinggi + keandalan tertinggi**. |

> [!warning] Jebakan Ujian: RAID Bukan Pengganti Backup
> RAID hanya melindungi terhadap **kegagalan fisik disk** (*disk failure*), bukan terhadap kesalahan penghapusan oleh pengguna, korupsi data aplikasi, maupun bencana lokasi fisik (yang butuh *snapshot* dan *replication* lintas situs).

> [!navigasi] Navigasi Subbab
> [[#3. Logical Formatting, Swap Space, dan Storage Attachment|Sebelumnya ke Logical Formatting, Swap Space, dan Storage Attachment]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Latihan Soal Evaluasi Bab|Selanjutnya ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> Belum tersedia berkas arsip soal UAS Sistem Operasi pada vault. Sesuai Protokol 04, berkas soal memuat **8 soal latihan terarah berbasis Kisi-Kisi UAS KOM1313** yang mencakup **3 isian angka** tanpa satuan (FCFS/SSTF/SCAN/LOOK/C-SCAN), **2 pilihan ganda tunggal** (pemilihan level RAID & karakteristik NVM), **2 pilihan ganda multi-jawaban** berpenalti (perbandingan algoritme disk & RAID 0+1/1+0), serta **1 menjodohkan** (komponen HDD, *logical formatting*, NAS vs SAN, dan *swap space*), terverifikasi skrip Python.

![[K10_Mass_Storage_Structure_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal evaluasi bab](../Soal/K10_Mass_Storage_Structure_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Struktur RAID dan Pemilihan Level RAID|Sebelumnya ke Struktur RAID dan Pemilihan Level RAID]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K10: Mass Storage Structure (Kisi-Kisi UAS)</b>"]

    Root --> B1["<b>1. Struktur HDD & NVM</b>"]
    Root --> B2["<b>2. Penjadwalan Disk & NVM</b>"]
    Root --> B3["<b>3. Format, Swap & Attachment</b>"]
    Root --> B4["<b>4. Struktur & Pemilihan RAID</b>"]

    B1 --> B1_1["<b>HDD Mekanis</b><br/>- Access = seek time + rotational latency<br/>- Platter, track, sector, cylinder"]
    B1 --> B1_2["<b>NVM (NAND Flash)</b><br/>- Baca/tulis per page; hapus per block<br/>- FTL, GC, overprovisioning, wear leveling"]

    B2 --> B2_1["<b>Konvensi SCAN vs LOOK</b><br/>- SCAN sentuh ujung (0 / C_max)<br/>- LOOK balik di request terjauh"]
    B2 --> B2_2["<b>FCFS, SSTF, C-SCAN & NVM</b><br/>- SSTF rawan starvation; C-SCAN seragam<br/>- NVM: NOOP + merge LBA, write amplification"]

    B3 --> B3_1["<b>Format & Swap Space</b><br/>- Low-level (sektor) vs Logical (file system)<br/>- Swap: raw partition lebih cepat dari file"]
    B3 --> B3_2["<b>NAS vs SAN</b><br/>- NAS: file-level lewat LAN/WAN (NFS/CIFS)<br/>- SAN: block-level jaringan khusus (LUN)"]

    B4 --> B4_1["<b>Level RAID Kritis</b><br/>- RAID 0 cepat, 0 toleransi; RAID 1 mirror<br/>- RAID 5 (N-1, 1 disk), RAID 6 (N-2, 2 disk)"]
    B4 --> B4_2["<b>RAID 1+0 vs 0+1</b><br/>- 1+0 (striped mirrors) lebih tahan gagal<br/>- RAID 10 optimal untuk write acak + andal"]
```

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[Sistem Operasi|Halaman Utama Sistem Operasi]]
