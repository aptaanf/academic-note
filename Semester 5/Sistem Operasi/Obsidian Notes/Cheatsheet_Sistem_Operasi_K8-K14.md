---
title: "Cheatsheet Sistem Operasi: K8–K14"
author: "Ringkasan Referensi KOM1313"
year: "2026"
lang: "id"
template: "cheatsheet"
columns: 4
landscape: true
theme: "monochrome"
---

# K8: Memori Utama

## 1. Proteksi, Address Binding & MMU

- **Register *Base* & *Limit*:** `base` = alamat fisik awal; `limit` = panjang rentang legal. Memuat keduanya adalah *privileged instruction*.
  - Fisik sah $\iff \text{base} \le \text{alamat} < \text{base} + \text{limit}$
  - Logis sah $\iff 0 \le \text{logis} < \text{limit}$ (tepat di batas atas $\to$ *trap*).

> **Contoh:** $\text{base} = 300.040$, $\text{limit} = 120.900$ ($\text{batas} = 420.940$).  
> **Logis $346$:** $0 \le 346 < 120.900$ (sah) $\implies \text{FA} = 300.040 + 346 = 300.386$.  
> **Logis $120.900$:** $120.900 < 120.900$ salah (tepat di batas) $\implies$ **ilegal / *trap***.

- **Address Binding:**
  - *Compile time*: *absolute code* ($\text{logis} = \text{fisik}$); pindah $\to$ kompilasi ulang.
  - *Load time*: *relocatable* ($\text{logis} = \text{fisik}$); pindah $\to$ muat ulang.
  - *Execution time*: $\text{logis} \ne \text{fisik}$; butuh **MMU (*Memory-Management Unit*)**.
- ***Dynamic Loading* vs *Linking*:**
  - *Loading*: muat rutin saat dipanggil; tanpa dukungan khusus **OS (*Operating System*)**.
  - *Linking*: *shared library* via *stub* saat *runtime*; butuh dukungan OS.

## 2. Alokasi Contiguous & Swapping

| Strategi *Hole* | Aturan ($\ge n$) | Karakteristik |
| :--- | :--- | :--- |
| **First-Fit** | *Hole* pertama cukup | Tercepat; efisien. |
| **Best-Fit** | *Hole* terkecil cukup | Banyak sisa mikro. |
| **Worst-Fit** | *Hole* terbesar | Utilisasi terburuk. |

> **Contoh:** *Hole* `[100, 500, 200, 300, 600]` KB; minta `212, 417, 112, 426`:  
> **First-Fit:** `212->500` (sisa `288`); `417->600` (sisa `183`); `112->288` (sisa `176`); `426->gagal` (sisa terbesar `300`).  
> **Best-Fit:** `212->300` (sisa `88`); `417->500` (sisa `83`); `112->200` (sisa `88`); `426->600` (sisa `174`, semua masuk).

- **Fragmentasi:** *External* (ruang cukup tapi terpecah $\to$ *compaction* [butuh *execution-time binding*] atau *paging*); *Internal* (sisa di blok tetap; *paging* rata-rata $P/2$, maks $P-1$, dengan $P$ = ukuran *page*).
- **Swapping:** Pindah proses ke *backing store* (*swap out/in*); OS modern memakai *swapping with paging*.

## 3. Paging, TLB & EAT

- **Translasi Alamat:**
  $$p = \left\lfloor \frac{LA}{P} \right\rfloor, \quad d = LA \bmod P, \quad FA = (f \times P) + d$$
  Dengan $LA$ = alamat logis, $FA$ = alamat fisik, $P = 2^n$ = ukuran *page*, $p$ = nomor *page*, $d$ = *page offset*, $f$ = nomor *frame*.
- **Valid–Invalid Bit:** `v` = sah di **RAM (*Random-Access Memory*)**; `i` = di luar ruang proses / belum di RAM $\to$ *trap*. **Shared Pages:** 1 salinan kode *reentrant* (*read-only*) dipetakan banyak proses.
- **Alur TLB (*Translation Look-Aside Buffer*):**
  1. **CPU (*Central Processing Unit*)** pecah $(p,d)$, cari $p$ paralel di TLB.
  2. *Hit*: ambil *frame* $f$; *Miss*: baca *page table* via **PTBR (*Page-Table Base Register*)**, cek bit, muat $(p,f)$ ke TLB.
  3. Bentuk alamat fisik $(f,d)$ lalu akses RAM. **ASID (*Address-Space Identifier*)** cegah *flush* tiap *context switch*.
- **EAT (*Effective Access Time*):** Waktu cari TLB diabaikan; *TLB miss* = $2$ akses memori:
  $$\text{EAT} = \alpha \cdot T_{\text{mem}} + (1 - \alpha)(2 \cdot T_{\text{mem}})$$
  Dengan $\alpha$ = *hit ratio* TLB ($0 \le \alpha \le 1$), $T_{\text{mem}}$ = waktu 1 akses RAM.

> **Contoh:** $P = 4.096\text{ B}$, entri $2 \to f=9$ (`v`), entri $3 \to$ (`i`).  
> **Logis $8.500$:** $p = \lfloor 8.500/4.096 \rfloor = 2$, $d = 8.500 \bmod 4.096 = 308 \to$ entri $2$ (`v`, $f=9$) $\implies \text{FA} = 9(4.096)+308 = 37.172$.  
> **Logis $12.500$:** $p = \lfloor 12.500/4.096 \rfloor = 3$, $d = 212 \to$ entri $3$ (`i`) $\implies$ **ilegal / *trap***.  
> **EAT:** $T_{\text{mem}} = 10\text{ ns}, \alpha = 0{,}8 \implies 1-\alpha = 0{,}2 \implies \text{EAT} = 0{,}8(10) + 0{,}2(2 \cdot 10) = 8 + 4 = 12\text{ ns}$.

## 4. Struktur Page Table

- **Ukuran Tabel:** $\text{Entri} = 2^{m-n}$, $\text{Ukuran} = 2^{m-n} \times e$ (dengan $2^m$ = ruang logis, $2^n$ = ukuran *page*, $e$ = byte/entri). *Page* besar $\to$ tabel kecil & jangkauan TLB luas, tapi fragmentasi internal naik.
- **Bertingkat:** Hemat ruang, tambah akses RAM saat *miss*.
- **Hashed:** Cocok ruang alamat $>32\text{-bit}$ & *sparse*.
- **Inverted:** 1 tabel global berisi `(PID, p)` (**PID (*Process ID*)**) per *frame* fisik; hemat RAM, sulit *shared memory*.

# K9: Memori Virtual

## 1. Demand Paging & Page Fault

- **Demand Paging:** Muat *page* hanya saat diakses (`v` = di RAM, `i` = ilegal atau belum di RAM $\to$ *page fault*).
- **Urutan 6 Langkah *Page Fault*:**
  1. Rujuk bit `i` $\to$ *trap* ke OS.
  2. Cek tabel internal (ilegal = *abort*, sah = lanjut).
  3. Cari *free frame* (atau pilih *victim frame*).
  4. Jadwalkan pembacaan *page* dari disk ke *frame*.
  5. Perbarui tabel (`bit = v`).
  6. *Restart* instruksi penyebab *fault*.
- **EAT *Demand Paging*:**
  $$\text{EAT} = (1 - p) \cdot T_{\text{mem}} + p \cdot T_{\text{pf}}$$
  Dengan $p$ = laju *page fault* ($0 \le p \le 1$), $T_{\text{mem}}$ = waktu akses RAM, $T_{\text{pf}}$ = waktu layanan *page fault* ($1\text{ ms} = 10^6\text{ ns}$).

> **Contoh:** $T_{\text{mem}} = 200\text{ ns}$, $T_{\text{pf}} = 8\text{ ms} = 8.000.000\text{ ns}$.  
> **Hitung EAT:** $\text{EAT} = (1-p)(200) + p(8.000.000) = 200 + 7.999.800\,p$.  
> **Degradasi $< 10\%$ ($\text{EAT} < 1{,}10 \cdot 200 = 220\text{ ns}$):** $7.999.800\,p < 20 \implies p < \frac{20}{7.999.800} \approx 2{,}5 \times 10^{-6}$.

## 2. Page Replacement & Belady

- ***Modify (Dirty) Bit*:** Tulis balik *victim* ke disk hanya jika bit $= 1$.

| Algoritme | Aturan *Victim* | *Belady's Anomaly* |
| :--- | :--- | :--- |
| **FIFO** (*First-In, First-Out*) | Paling lama masuk | **Ya** (naik saat +*frame*) |
| **OPT** (*Optimal*) | Terjauh dipakai nanti | **Tidak** |
| **LRU** (*Least Recently Used*) | Terlama tak dipakai | **Tidak** |

- **Aproksimasi LRU:**
  - *Second-Chance (Clock)*: bit `1` $\to$ reset `0` & geser; `0` diganti.
  - *Enhanced* `(ref, dirty)`: prioritas `(0,0) -> (0,1) -> (1,0) -> (1,1)`.

> **Contoh:** *String* `2,3,2,1,5,2,4,5,3,2,5,2` (3 *frame* awal kosong; `F` = *fault*, `H` = *hit*):  
> **FIFO:** `[2]F [2,3]F H [2,3,1]F [5,3,1]F [5,2,1]F [5,2,4]F H [3,2,4]F H [3,5,4]F [3,5,2]F` $\implies \mathbf{9}$ *fault*.  
> **LRU:** `[2]F [2,3]F H [2,3,1]F [2,5,1]F H [2,5,4]F H [3,5,4]F [3,5,2]F H H` $\implies \mathbf{7}$ *fault*.  
> **OPT:** `[2]F [2,3]F H [2,3,1]F [2,3,5]F H [4,3,5]F H H [2,3,5]F H H` $\implies \mathbf{6}$ *fault*.

## 3. Alokasi Frame, Thrashing & Kernel

- **Alokasi *Frame*:**
  - *Equal*: $a_i = \lfloor m / n \rfloor$; *Proportional*: $a_i = \lfloor (s_i / S) \times m \rfloor$. Dengan $a_i$ = jatah *frame* proses $i$, $m$ = total *frame* bebas, $n$ = jumlah proses, $s_i$ = ukuran proses $i$, $S = \sum s_k$ = total ukuran semua proses.
  - *Global* (*throughput* tinggi, *thrashing* menular) vs *Local* (terisolasi).

> **Contoh:** $m = 50$ *frame*, $s = [15, 40, 65]$ $\implies S = 15+40+65 = 120$:  
> $a_1 = \lfloor \frac{15}{120} \cdot 50 \rfloor = \lfloor 6{,}25 \rfloor = 6$; $a_2 = \lfloor \frac{40}{120} \cdot 50 \rfloor = \lfloor 16{,}67 \rfloor = 16$;  
> $a_3 = \lfloor \frac{65}{120} \cdot 50 \rfloor = \lfloor 27{,}08 \rfloor = 27$ (terpakai $49$, sisa $1$ *frame* bebas).

- **Thrashing:** Waktu *paging* $>$ eksekusi; utilisasi CPU anjlok saat *multiprogramming* naik. Terjadi bila $D = \sum \text{WSS}_i > m$ ($D$ = total kebutuhan *frame*, **WSS (*Working-Set Size*)** = jumlah *page* unik di jendela $\Delta$, $m$ = *frame* tersedia). Solusi: *swap out* proses, atur **PFF (*Page-Fault Frequency*)**.
- **Memori Kernel:**
  - **Buddy System:** $\text{Blok} = 2^{\lceil \log_2 r \rceil}$ ($r$ = ukuran diminta; mis. $21\text{ KB} \to 32\text{ KB}$, frag $11\text{ KB}$); *coalescing* cepat.
  - **Slab Allocator:** *Cache* khusus tipe objek + *slab*; bebas fragmentasi.

# K10: Penyimpanan Massal

## 1. HDD vs NVM (NAND Flash)

- **HDD (*Hard Disk Drive*):** *Platter, track, sector, cylinder*. $\text{Access Time} = \text{Seek Time} + \text{Rotational Latency}$ ($\text{rata-rata} = \frac{1}{2} \times \frac{60}{\text{RPM}}\text{ s}$, **RPM (*Revolutions Per Minute*)**).
- **NVM (*Nonvolatile Memory*) / SSD (*Solid-State Drive*):** Baca/tulis per *page*, **tidak bisa *overwrite* langsung**, hapus per *block*. Komponen: **FTL (*Flash Translation Layer*)** (peta **LBA (*Logical Block Address*)** ke *page* valid), *Garbage Collection* + *Overprovisioning*, dan *Wear Leveling*.

## 2. Penjadwalan Disk HDD & NVM

Total gerak *head* $= \sum_{i=1}^{k} |h_i - h_{i-1}|$ ($h_0$ = posisi awal, $h_i$ = silinder ke-$i$, $k$ = jumlah langkah).

| Algoritme | Aturan Gerak *Head* | Catatan |
| :--- | :--- | :--- |
| **FCFS** (*First-Come, First-Served*) | Sesuai urutan tiba | Adil, *seek* besar |
| **SSTF** (*Shortest Seek Time First*) | Jarak silinder terdekat | Rawan *starvation* |
| **SCAN** | Sampai ujung ($0/C_{\max}$), balik | Bebas *starvation* |
| **LOOK** | Balik di permintaan terjauh | Hemat langkah |
| **C-SCAN** (*Circular SCAN*) | Ke ujung, lompat ke awal | Tunggu seragam |

- **NVM:** Antrean sederhana + gabung LBA berdekatan (tanpa optimasi *seek*; waspadai *write amplification*).

> **Contoh:** Silinder `0..199`, *head* $= 50$ naik, antrean `82,170,43,140,24,16,190` (urut: `16,24,43,82,140,170,190`):  
> **FCFS:** `50->82->170->43->140->24->16->190` $= 32+88+127+97+116+8+174 = 642$.  
> **SSTF:** `50->43->24->16->82->140->170->190` $= (50-16)_{\text{kiri}} + (190-16)_{\text{kanan}} = 34 + 174 = 208$.  
> **SCAN:** `50->82->140->170->190->199->43->24->16` $= (199-50)_{\text{ujung}} + (199-16)_{\text{balik}} = 149+183 = 332$.  
> **LOOK:** `50->82->140->170->190->43->24->16` $= (190-50)_{\text{terjauh}} + (190-16)_{\text{balik}} = 140+174 = 314$.  
> **C-SCAN:** `50->82->140->170->190->199->0->16->24->43` $= (199-50)_{\text{ujung}} + (199-0)_{\text{lompat}} + (43-0)_{\text{sisa}} = 149+199+43 = 391$.

## 3. Format, Swap, NAS/SAN & RAID

- **Format & Swap:** *Low-level* (sektor fisik + **ECC (*Error-Correction Code*)**) vs *Logical* (struktur *file system*). *Swap*: *raw partition* (cepat) vs berkas (fleksibel).
- **Storage Network:** **NAS (*Network-Attached Storage*)** akses *file-level* di **LAN/WAN (*Local/Wide Area Network*)** via **NFS (*Network File System*)** / **CIFS/SMB (*Common Internet File System / Server Message Block*)**; **SAN (*Storage Area Network*)** akses *block-level* (**LUN (*Logical Unit Number*)**) di jaringan khusus.
- **RAID (*Redundant Array of Inexpensive Disks*):** Untuk $N$ disk fisik berkapasitas masing-masing $C$:

| Level | Kapasitas ($N$ @ $C$) | Tahan Gagal | Fungsi Utama |
| :--- | :--- | :--- | :--- |
| **0** (*Striping*) | $N \cdot C$ | $0$ disk | Kecepatan murni |
| **1** (*Mirror*) | $(N/2)C$ | $1$/pasang | Baca cepat, kritis |
| **5** (*Parity*) | $(N-1)C$ | $1$ disk | Seimbang (min. 3) |
| **6** ($P+Q$) | $(N-2)C$ | $2$ disk | Kapasitas besar kritis |
| **1+0** | $(N/2)C$ | $\ge 1$/beda pasang | Tulis acak (> 0+1) |

# K11: Antarmuka Sistem Berkas

## 1. Operasi & Open-File Table

- **Operasi:** `Create, Write, Read, Seek, Delete, Truncate, Open, Close`.
- **Open-File Table:** *File Pointer* (posisi per proses), *File-Open Count* (pembuka global), *Disk Location* (*cache* blok), *Access Rights* (izin).

## 2. Metode Akses & Struktur Direktori

- **Akses:** **Sequential** (`read/write next`, log); **Direct/Relative** (lompat ke blok-$n$, basis data); **Indexed** (cari kunci non-numerik di indeks $\to$ *relative record*).

| Direktori | Ciri & Keterbatasan |
| :--- | :--- |
| **Single-Level** | 1 direktori global; bentrok nama antar-user |
| **Two-Level** | **MFD/UFD (*Master/User File Directory*)**; tanpa *grouping* |
| **Tree** | Hierarkis + *grouping*; tidak berbagi file |
| **Acyclic-Graph** | Berbagi via *link* tanpa siklus; pakai *link count* |
| **General Graph** | Boleh siklus; butuh deteksi siklus |

- **Hard Link & Mount:** *Hard link* menunjuk langsung ke *inode*; *link count* cegah *dangling pointer* (hapus fisik saat *count* $= 0$). *Mount* menempelkan *file system* ke *mount point*.

## 3. Locking, Semantik & Mode UNIX

- **Locking & Semantik:** *Shared* (baca paralel) vs *Exclusive* (tulis tunggal); *Advisory* vs *Mandatory*. **UFS (*UNIX File System*)**: langsung terlihat; **AFS (*Andrew File System*)**: terlihat setelah `close()`.
- **Mode Oktal UNIX (`u, g, o`):** `r=4`, `w=2`, `x=1`. Pada direktori: `r` = `ls`, `w` = buat/hapus entri, `x` = masuk/`cd`.

> **Contoh:** `-rw-rw-r--` (abaikan `-`): `rw-`(4+2=6), `rw-`(4+2=6), `r--`(4) $\to$ **`664`**.  
> `drwx--x--x` (abaikan `d`): `rwx`(4+2+1=7), `--x`(1), `--x`(1) $\to$ **`711`**.  
> Pemilik `rwx`(7), grup `r-x`(4+1=5), publik `---`(0) $\to$ **`750`**.

# K12: Implementasi Sistem Berkas

## 1. Lapisan, FCB & Alur open()/read()

- **Lapisan:** *Application* $\to$ *Logical* (metadata, **FCB (*File Control Block*)**) $\to$ *File-Organization* (blok logis $\to$ fisik, *free space*) $\to$ *Basic* (*buffer/cache*) $\to$ *I/O Control* (*driver*) $\to$ *Devices*.
- **Struktur:** *On-disk* (*Boot/Volume Control Block, Directory, FCB*) vs *In-memory* (*Mount Table, Dir Cache, System-Wide Open-File Table* [salinan FCB], *Per-Process Table* [*file pointer* & *file descriptor*]).
- **Alur `open(nama)`:** Cari direktori $\to$ salin FCB ke *system-wide* $\to$ buat entri *per-process* $\to$ kembalikan *index* (*file descriptor*).
- **Alur `read(index)`:** Cek *per-process* $\to$ ikuti ke *system-wide* (tanpa pindai direktori) $\to$ baca blok data.
- **Direktori:** *Linear list* ($O(n)$) vs *Hash table* ($O(1)$ rata-rata, tangani *collision* via *chaining*).

## 2. Metode Alokasi Berkas

| Metode | Akses Acak | Fragmentasi & Risiko *Pointer* |
| :--- | :--- | :--- |
| **Contiguous** | $O(1)$ | *External frag* berat; *extent* atasi ekspansi |
| **Linked** | $O(n)$ | Bebas *ext. frag*; 1 *pointer* rusak putus ekor |
| **FAT** (*File-Allocation Table*) | Cepat (di RAM) | *Pointer* di tabel (`-1` = **EOF (*End of File*)**) |
| **Indexed** | $O(1)$ | *Overhead index block*; *index* rusak = hilang semua |

- **Pemetaan Alamat Logis:** $Q = \lfloor LA/B \rfloor$, $R = LA \bmod B$; *Contiguous*: $\text{Blok} = \text{Start} + Q$; *Linked*: $u = B - p$, posisi $= R + p$ (dengan $LA$ = alamat logis, $B$ = ukuran blok, $Q$ = indeks blok, $R$ = *offset*, $p$ = ukuran *pointer*, $u$ = data efektif/blok).
- **Combined Scheme (UFS):** *Inode* berisi *direct blocks* (mis. 12) + *single/double/triple indirect* (mis. $1024, 1024^2, 1024^3$ pointer).

> **Contoh:**  
> **FAT:** mulai `start=217` $\to$ `FAT[217]=618` $\to$ `FAT[618]=339` $\to$ `FAT[339]=-1` (**EOF**) $\implies$ urutan blok **`217, 618, 339`**.  
> **Indexed:** `index block = 19` (bukan data) berisi `[9, 16, 1, -1]` $\implies$ blok data hanya **`9, 16, 1`**.

## 3. Ruang Kosong, TRIM & Pemulihan

- **Metode:** *Bit Vector* (`1` = kosong, `0` = terisi), *Linked List*, *Grouping*, *Counting* `(blok awal, count)`.
- **Ukuran *Bit Vector*:** $\text{Blok} = K/B$, $\text{Ukuran (B)} = \lceil \text{Blok}/8 \rceil$ ($K$ = kapasitas disk, $B$ = ukuran blok).
- **Blok Kosong Pertama:** $(w \times z) + b$ ($w$ = bit/*word*, $z$ = jumlah *word* `0` di awal, $b$ = *offset* bit `1` pertama mulai `0`).

> **Contoh:** Disk $K = 1\text{ TB} = 2^{40}\text{ B}$, blok $B = 4\text{ KB} = 2^{12}\text{ B}$:  
> **Bit Vector:** $\text{Blok} = 2^{40}/2^{12} = 2^{28} \implies \text{Ukuran} = 2^{28}/8 = 2^{25}\text{ B} = 32\text{ MB}$.  
> **Blok Kosong (*word* $w=16$):** `W0=0x0000`, `W1=0x0000` ($z=2$ *word* `0`); `W2=0x0500` $= \text{0000 0101 0000 0000}_2$ (bit `0..4` nol, bit `1` pertama di $b=5$) $\implies 16(2)+5 = 37$.

- **TRIM:** Tandai halaman sampah agar **GC (*Garbage Collection*)** SSD efisien.
- **Unified Buffer Cache:** Satukan *page cache* & *buffer cache* (cegah *double caching*).
- **Journaling:** Catat transaksi metadata ke log (*replay* cepat pasca-*crash* vs `fsck` lambat).
- **Pooled Storage (ZFS (*Zettabyte File System*)):** Bagi kapasitas dinamis dari 1 *pool*.

# K13: Keamanan dan Proteksi

## 1. Pelanggaran, Serangan & 4 Lapisan

- **Kategori Pelanggaran:** *Confidentiality* (baca), *Integrity* (ubah), *Availability* (hancur), *Theft of Service* (pakai tak sah), **DoS (*Denial of Service*)** (hambat akses sah).
- **Metode Serangan:** *Masquerading* (nyamar), *Replay*, **MITM (*Man-in-the-Middle*)**, *Session Hijacking* (curi *Session ID*), *Privilege Escalation*.

| Lapisan | Ancaman Utama | Kontrol Pertahanan |
| :--- | :--- | :--- |
| **Application** | *Logic bug, code injection* | *Sandbox*, validasi input |
| **OS** | *Insecure default*, celah | *Patch, hardening, least privilege* |
| **Network** | *Sniffing, spoofing*, DoS | Enkripsi, autentikasi, *firewall* |
| **Physical** | Akses fisik, pencurian | Ruang terkunci, enkripsi disk |

- **Faktor Manusia:** *Social engineering* & *Phishing* (manipulasi curi kredensial) $\to$ edukasi & verifikasi jalur terpisah.

## 2. Ancaman Program & Jaringan

- **Trojan Horse:** Kode bersembunyi, langgar *least privilege*, sisipkan **RAT (*Remote Access Tool*)**/*backdoor*.
- **Ransomware:** Enkripsi data $\to$ tebusan (*breach of availability*); mitigasi *backup offline/immutable*.
- **Buffer Overflow / Code Injection:** Fungsi tak berbatas (mis. `strcpy(buf, argv[1])`) meluap menimpa *return address*; cegah via `strncpy()`, **DEP/NX (*Data Execution Prevention / No-Execute*)**, **ASLR (*Address Space Layout Randomization*)**.
- **Jaringan:** **DDoS (*Distributed DoS*)** (banjir trafik dari *botnet/zombie*, mis. banjir *SYN*); *Port Scanning* (pengintaian layanan terbuka).

## 3. Kriptografi, Hash & Pertahanan

- **Simetris vs Asimetris:** **AES (*Advanced Encryption Standard*)** (1 kunci, cepat untuk *bulk data*, isu distribusi kunci) vs **RSA (*Rivest–Shamir–Adleman*)** (pasangan $(k_e, k_d)$, lambat, untuk tukar kunci & tanda tangan).
- **Hash & Salt:** *Hash* ($H$) bersifat *one-way* & *collision resistant*; **salt** acak per akun cegah *rainbow table*; gabung kunci jadi **MAC (*Message Authentication Code*)**.

| Tujuan ($A \to B$) | Kunci Pengirim ($A$) | Kunci Penerima ($B$) |
| :--- | :--- | :--- |
| **Enkripsi** (Rahasia) | **Publik $B$** | **Privat $B$** |
| **Tanda Tangan** (Asli) | **Privat $A$** | **Publik $A$** |

- **RSA Enkripsi & Tanda Tangan:** $c = m^{k_e} \bmod N$, $m = c^{k_d} \bmod N$; tanda tangan $a = H(m)^{k_d} \bmod N$, verifikasi $H(m) = a^{k_e} \bmod N$ (dengan $N = p \cdot q$, $\phi = (p-1)(q-1)$, $(k_e, k_d)$ = kunci publik/privat, $m$ = pesan, $c$ = *ciphertext*).

> **Contoh (RSA):** $p=7, q=13 \implies N = 7\cdot 13 = 91$, $\phi = 6\cdot 12 = 72$; pilih $k_e=5$, cari $k_d=29$ karena $(5\cdot 29)\bmod 72 = 145 \bmod 72 = 1$.  
> **Enkripsi $m=69$ (publik penerima):** $c = 69^5 \bmod 91 = 62 \to$ **Dekripsi (privat):** $m = 62^{29} \bmod 91 = 69$.  
> **Tanda tangan $H(m)=14$ (privat pengirim):** $a = 14^{29} \bmod 91 = 14 \to$ **Cek (publik):** $14^5 \bmod 91 = 14$ (valid).

- **Sertifikat Digital & CA (*Certificate Authority*):** Buktikan kepemilikan kunci publik $\to$ gagalkan MITM.
- **Pertahanan:**
  - **2FA/MFA (*Two/Multi-Factor Authentication*):** Gabung $\ge 2$ kategori (*know, have, are*).
  - **IDS (*Intrusion Detection System*):** *Signature* (pola dikenal) vs *Anomaly* (deteksi *zero-day*).
  - **Firewall:** Pisahkan Internet, **DMZ (*Demilitarized Zone*)** (server publik), dan LAN internal.

# K14: Virtualisasi

## 1. Hypervisor, Isolasi & Berkas VM

- **VMM (*Virtual Machine Manager*):** Abstraksi sumber daya, *trap-and-emulate* instruksi istimewa, isolasi (*host* $\leftrightarrow$ **VM (*Virtual Machine*)** & antar-VM).

| Hypervisor | Posisi & Contoh | Karakteristik & Penggunaan |
| :--- | :--- | :--- |
| **Tipe 1** (*Bare Metal*) | Langsung di hardware (ESXi, KVM, Hyper-V) | *Overhead* minimal; untuk *datacenter* |
| **Tipe 2** (*Hosted*) | Di atas Host OS (VirtualBox, Workstation) | *Overhead* lebih tinggi; untuk lab/desktop |

- **Decoupling & Berkas VM:**
  - `.vmx`: definisi perangkat keras virtual (`vCPU`, RAM, `vNIC`).
  - `.vmdk`: *virtual disk* berisi OS tamu & data.
  - `.nvram`: pengaturan **BIOS/UEFI (*Basic Input/Output System / Unified Extensible Firmware Interface*)**.
  - *Live state* (`.vmem`/`.vmss`): isi RAM & register aktif saat *suspend*.
  - *Snapshot*: titik *rollback* sementara, bukan *backup*.

## 2. Four Food Groups & Jalur I/O

- **vCPU (*Virtual CPU*) & *Rightsizing*:** Dijadwalkan ke **pCPU (*Physical CPU*)**; kelebihan `vCPU` turunkan kinerja (*co-scheduling* & *CPU ready time* naik).
- **Memori:** *Oversubscription* (total virtual $>$ RAM fisik), *Thin provisioning* (alokasi bertahap), *Memory reservation* (jaminan minimum RAM fisik, tak direklamasi).
- **Reklamasi Memori (ringan $\to$ berat):** (1) *Transparent Page Sharing*, (2) *Ballooning* (*guest driver*), (3) *Compression & Hypervisor Swapping* (*double-paging*).

> **Contoh:** Host punya $64\text{ GB}$ RAM fisik (dikurangi *overhead* hypervisor $8\text{ GB} \to$ tersedia $56\text{ GB}$); 3 VM memakai reservasi $16+12+8 = 36\text{ GB}$ (sisa reservasi $= 56-36 = 20\text{ GB}$).  
> Menyalakan VM baru ber-reservasi $24\text{ GB}$ ($36+24 = 60 > 56$) **ditolak**.

- **Jalur Jaringan:** `Guest OS -> vNIC -> vSwitch (VLAN) -> Uplink (pNIC)` (**vNIC/pNIC (*Virtual/Physical Network Interface Card*)**, **VLAN (*Virtual Local Area Network*)**).
- **Jalur Storage:** `Guest OS -> vSCSI -> Virtual Disk -> Datastore -> Shared Storage` (**vSCSI (*Virtual Small Computer System Interface*)**).

## 3. P2V, Live Migration & DRS

- **P2V (*Physical-to-Virtual*):** Wajib *rightsizing* agar kapasitas *cluster* hemat dan memenuhi toleransi **$N+1$** ($N$ host beban aktif + $1$ cadangan) saat *maintenance*.

> **Contoh:** 6 server fisik @ `16 core, 64 GB` (puncak $25\% \to$ pakai $\le 4\text{ core}, \le 16\text{ GB}$).  
> Tanpa *rightsize*: butuh `96 vCPU, 384 GB`. Setelah *rightsize* ke `4 vCPU, 16 GB`: total `24 vCPU, 96 GB` $\implies$ cukup 2 host (`24 pCPU, 128 GB`) karena 1 host mati tetap muat ($N+1$).

- **Urutan 6 Langkah *Live Migration* (*vMotion*):**
  1. VMM sumber hubungkan koneksi ke VMM target.
  2. VMM target siapkan rangka VM baru.
  3. Kirim seluruh *page read-only*.
  4. Kirim seluruh *page read-write* (tandai *clean*).
  5. Ulangi kirim *dirty pages* (iterasi *pre-copy*).
  6. *Freeze* singkat, kirim *state* `vCPU` + *dirty* akhir $\to$ target jalankan, sumber hentikan VM lama.
- **Prasyarat & DRS (*Distributed Resource Scheduler*):** DRS seimbangkan beban otomatis via *live migration*. Prasyarat: *shared storage*, jaringan migrasi & VLAN cocok, CPU kompatibel, RAM cukup, bebas perangkat lokal (**USB (*Universal Serial Bus*)** / media lokal).
