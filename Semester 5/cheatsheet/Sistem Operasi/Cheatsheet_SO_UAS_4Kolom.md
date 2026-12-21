---
title: "Cheatsheet Sistem Operasi (Pertemuan 8–14)"
author: "Catatan Kuliah Sistem Operasi"
year: "2026"
lang: "id"
template: "cheatsheet"
columns: 4
landscape: true
theme: "monochrome"
---

# 1. Memori Utama (Main Memory)

## Proteksi, Binding & Pemetaan
- **Register Base & Limit:** alamat fisik sah bila $\text{base} \le \text{addr} < \text{base} + \text{limit}$; alamat logis sah bila $0 \le \text{logis} < \text{limit}$.
- **Address Binding:** *compile time* (kode absolut, pindah $\to$ kompilasi ulang); *load time* (relocatable, pindah $\to$ muat ulang); *execution time* (alamat logis $\neq$ fisik, butuh **MMU (*Memory-Management Unit*)**).
- **Dynamic Loading:** rutin dimuat saat dipanggil; tidak perlu dukungan khusus sistem operasi.
- **Dynamic Linking:** tautan pustaka bersama via *stub* saat eksekusi; perlu dukungan sistem operasi.
- **Swapping:** memindahkan proses sementara ke *backing store* (*swap out/in*); sistem modern memakai *swapping with paging*.

## Alokasi Contiguous & Hole
- **First-Fit:** pilih *hole* pertama yang $\ge n$.
- **Best-Fit:** pilih *hole* terkecil yang $\ge n$ (rawan sisa mikro).
- **Worst-Fit:** pilih *hole* terbesar (utilisasi terburuk).
- **Fragmentasi Eksternal:** memori bebas cukup tetapi terpecah; solusi berupa *compaction* (butuh *execution-time binding*) atau *paging*.
- **Fragmentasi Internal:** sisa ruang terbuang di dalam blok tetap (pada *paging*, hanya di *page* terakhir, rata-rata $P/2$).

## Paging, TLB & Effective Access Time
- **Translasi Alamat (*Page* ukuran $P$):**
$$
\begin{aligned}
p &= \lfloor \text{Logis} / P \rfloor, \quad d = \text{Logis} \bmod P \\
\text{Alamat Fisik} &= (f \times P) + d
\end{aligned}
$$
- **Valid–Invalid Bit:** `v` berarti sah di RAM; `i` berarti ilegal atau belum di RAM (*trap*).
- **Shared Pages:** satu salinan kode *reentrant* (*read-only*) dipetakan oleh banyak proses ke *frame* sama.
- **TLB (*Translation Look-Aside Buffer*) & ASID (*Address-Space Identifier*):** mencari $(p, f)$ secara paralel; ASID mencegah pengosongan TLB saat *context switch*.
- **Urutan Translasi:** (1) pecah $(p,d)$ $\to$ (2) cek TLB $\to$ (3a) *Hit*: ambil $f$ $\to$ (3b) *Miss*: baca *page table* (`PTBR + p`, *Page-Table Base Register*), cek bit `v/i`, isi TLB $\to$ (4) gabung $(f,d)$ akses RAM.
- **EAT (*Effective Access Time*) dengan TLB:** pencarian TLB diabaikan ($0$), *miss* menambah 1 akses memori:
$$
\text{EAT} = \alpha \cdot T_{\text{mem}} + (1 - \alpha)(2 \cdot T_{\text{mem}})
$$

> **Contoh:** $T_{\text{mem}} = 10\text{ ns}$, $\alpha = 0{,}80$ $\implies$ $\text{EAT} = 0{,}80(10) + 0{,}20(20) = 12\text{ ns}$.

## Ukuran Page & Struktur Page Table
- Ruang alamat $2^m$, *page* $2^n$, ukuran **PTE (*Page Table Entry*)** $e$ byte $\implies$ jumlah entri $2^{m-n}$, ukuran tabel $2^{m-n} \times e$.
- Memperbesar *page* memperkecil *page table* dan menggandakan *TLB reach* ($\text{entri TLB} \times P$), namun memperbesar fragmentasi internal.

| Struktur | Mekanisme & Sifat Utama |
| :--- | :--- |
| **Hierarchical** | *Page* tabel bertingkat ($p_1, p_2$); hemat bagian kosong, tambah akses saat *TLB miss*. |
| **Hashed** | Hash $p$ ke *linked list* (*chaining*); cocok ruang alamat $>32$-bit yang jarang (*sparse*). |
| **Inverted** | Satu tabel global berisi 1 entri per *frame* fisik `(pid, p)`; hemat RAM, sulit *shared memory*. |

# 2. Memori Virtual (Virtual Memory)

## Demand Paging & Penanganan Page Fault
- **Demand Paging:** memuat *page* ke RAM hanya ketika diakses; bit `i` menandai *page* ilegal atau sah namun belum berada di RAM.
- **Urutan Penanganan *Page Fault*:** (1) akses bit `i` picu *trap* $\to$ (2) cek tabel **PCB (*Process Control Block*)**: ilegal (*abort*) vs sah $\to$ (3) cari *free frame* (atau pilih *victim*, tulis ke disk bila *dirty bit* $= 1$) $\to$ (4) baca dari disk ke *frame* $\to$ (5) set bit $= \text{v}$ $\to$ (6) *restart* instruksi.
- **EAT *Demand Paging*** (samakan satuan, $1\text{ ms} = 10^6\text{ ns}$):
$$
\text{EAT} = (1 - p)\,T_{\text{mem}} + p\,T_{\text{pf}}
$$

> **Contoh:** $T_{\text{mem}} = 200\text{ ns}$, $T_{\text{pf}} = 8\text{ ms} = 8\times 10^6\text{ ns}$, degradasi $<10\%$ ($\text{EAT} < 220$): $200 + 7.999.800\,p < 220 \implies p < 2{,}5 \times 10^{-6}$.

## Algoritme Page Replacement
*Frame* awalnya kosong dan *page fault* pengisian awal ikut dihitung.

| Algoritme | Aturan Korban (*Victim*) | Anomali Belady |
| :--- | :--- | :--- |
| **FIFO** (*First-In, First-Out*) | *Page* paling lama masuk RAM | **Ya** (naik *frame* bisa tambah *fault*) |
| **OPT** (*Optimal*) | Terjauh tak dipakai di masa depan | Tidak (*stack algorithm*) |
| **LRU** (*Least Recently Used*) | Paling lama tak dipakai di masa lalu | Tidak (*stack algorithm*) |

- **Aproksimasi LRU:** *Second-Chance (Clock)* mereset *reference bit* `1` $\to$ `0` dan menggeser jarum; *Enhanced* `(ref, mod)` memprioritaskan `(0,0) -> (0,1) -> (1,0) -> (1,1)`.

> **Contoh (*3 frame*):** Rujukan `2,3,2,1,5,2,4,5,3,2,5,2` menghasilkan **FIFO = 9**, **LRU = 7**, **OPT = 6** *page fault*.

## Alokasi Frame, Thrashing & Kernel
- **Alokasi *Frame*:** *Equal* $= \lfloor m/n \rfloor$; *Proportional* $= \lfloor (s_i / \sum s_k) \times m \rfloor$.
- **Global vs Local:** *Global* mengambil *frame* proses lain (*throughput* tinggi); *Local* terbatas pada *frame* sendiri (mencegah penularan *thrashing*).
- **Thrashing & Working Set:** proses lebih sibuk *paging* daripada eksekusi saat utilisasi CPU anjlok. **WSS (*Working-Set Size*)** menghitung *page* unik dalam jendela $\Delta$; *thrashing* terjadi bila $D = \sum \text{WSS}_i > m$. Mitigasi: *swap out* proses dan atur **PFF (*Page-Fault Frequency*)**.
- **Buddy System:** alokasi blok pangkat dua $2^{\lceil \log_2 r \rceil}$ (*coalescing* cepat, ada fragmentasi internal).
- **Slab Allocator:** *cache* per tipe objek kernel di atas *slab* (*partial $\to$ empty*); nol fragmentasi dan instan.

# 3. Penyimpanan Massal (Mass Storage)

## Struktur HDD & NVM
- **HDD (*Hard Disk Drive*):** tersusun atas *platter, track, sector, cylinder*. *Access time* $= \text{seek time} + \text{rotational latency}$ ($\frac{1}{2} \times \frac{60}{\text{RPM}}$, *Revolutions Per Minute*).
- **NVM (*Nonvolatile Memory* / NAND Flash):** tanpa gerak mekanis; baca/tulis per *page*, hapus per *block* (tidak dapat ditimpa langsung).
- **Pengendali Flash:** **FTL (*Flash Translation Layer*)** memetakan **LBA (*Logical Block Address*)** ke *page* valid; **GC (*Garbage Collection*)** membebaskan *block* usang; *wear leveling* meratakan aus; *write amplification* memperbanyak tulis fisik.

## Penjadwalan Disk & NVM
Total gerak *head* $= \sum |h_i - h_{i-1}|$.
- **FCFS (*First-Come, First-Served*):** sesuai urutan antrean.
- **SSTF (*Shortest Seek Time First*):** pilih silinder terdekat (rawan *starvation*).
- **SCAN:** bergerak satu arah hingga menyentuh silinder ujung (`0` atau $C_{\max}$) sebelum berbalik.
- **LOOK:** berbalik langsung pada permintaan terjauh.
- **C-SCAN (*Circular SCAN*):** menyapu satu arah ke ujung lalu melompat ke ujung awal tanpa melayani saat balik (waktu tunggu seragam).
- **Penjadwalan NVM:** **NOOP (*No Operation*)** memakai antrean FIFO dan menggabungkan LBA berdekatan.

> **Contoh:** Silinder `0..199`, *head* di `50` bergerak naik, antrean `82,170,43,140,24,16,190`:
> - **SSTF:** $(50-16) + (190-16) = 208$
> - **SCAN:** $(199-50) + (199-16) = 332$
> - **LOOK:** $(190-50) + (190-16) = 314$
> - **C-SCAN:** $(199-50) + 199 + 43 = 391$

## Format, Attachment & RAID
- **Formatting:** *low-level* (sektor + **ECC**, *Error-Correction Code*) $\to$ partisi $\to$ *logical formatting* (membuat sistem berkas).
- **Swap Space:** *raw partition* (lebih cepat) vs berkas sistem (fleksibel).
- **NAS (*Network-Attached Storage*):** akses *file-level* (**NFS**/*Network File System*, **CIFS**/*Common Internet File System*) lewat jaringan LAN.
- **SAN (*Storage Area Network*):** akses *block-level* (**LUN**, *Logical Unit Number*) lewat jaringan khusus berlatensi rendah.

| RAID | Mekanisme & Min Disk | Kapasitas & Toleransi |
| :--- | :--- | :--- |
| **RAID 0** | *Striping* murni (2) | $NC$, tahan **0** disk (data sementara cepat) |
| **RAID 1** | *Mirroring* (2) | $\frac{1}{2}NC$, tahan 1/pasang (OS kritis kecil) |
| **RAID 5** | Paritas terdistribusi (3) | $(N-1)C$, tahan **1** disk (server berkas) |
| **RAID 6** | Paritas ganda $P+Q$ (4) | $(N-2)C$, tahan **2** disk (array besar) |
| **RAID 1+0** | *Mirror* lalu *stripe* (4) | $\frac{1}{2}NC$, tahan $\ge 1$/pasang (DB tulis acak) |

*(RAID 4 memakai 1 disk paritas khusus yang menjadi bottleneck tulis; RAID 1+0 lebih tahan gagal dibanding RAID 0+1; RAID bukan pengganti backup).*

# 4. Antarmuka Sistem Berkas (K11)

## Operasi, Akses & Direktori
- **Open-File Table:** menyimpan *file pointer* (per proses), *file-open count* (global), *disk location*, dan *access rights*.
- **Metode Akses:** *Sequential* (`read/write next`, log); *Direct/Relative* (`read/write n`, basis data); *Indexed* (cari kunci non-numerik di berkas indeks lalu lompat ke blok relatif).
- **Struktur Direktori:** *Single-level* (konflik nama); *Two-level* (**MFD/UFD**, *Master/User File Directory*, tanpa *grouping*); *Tree* (*grouping* penuh tanpa berbagi); *Acyclic-Graph* (berbagi via *link* dengan *link count*); *General Graph* (mengizinkan siklus, butuh deteksi siklus).
- **Hard Link & Mounting:** *hard link* menunjuk langsung ke *inode* (dilarang untuk direktori; blok fisik dihapus saat `link count = 0`); *mounting* menempelkan sistem berkas ke *mount point*.
- **Locking & Consistency:** *Shared* (baca) vs *Exclusive* (tulis); *Mandatory* (dipaksa OS) vs *Advisory* (sukarela). Pada **UFS (*UNIX File System*)**, perubahan langsung terlihat; pada **AFS (*Andrew File System*)**, baru terlihat setelah `close()`.

## Mode Akses Oktal UNIX
Abaikan karakter tipe pertama (`-` atau `d`); hitung 3 digit oktal untuk pemilik (`u`), grup (`g`), dan lainnya (`o`) dengan $r=4, w=2, x=1$.

| Bit | Nilai | Berkas (`-`) | Direktori (`d`) |
| :--- | :---: | :--- | :--- |
| `r` | 4 | Baca isi | Lihat daftar (`ls`) |
| `w` | 2 | Ubah/tulis isi | Buat, hapus, ubah nama |
| `x` | 1 | Jalankan program | Melintas/masuk (`cd`) |

> **Contoh:** `-rw-rw-r--` $\to$ `664`; `drwx--x--x` $\to$ `711`; `rwxr-x---` $\to$ `750`.

# 5. Implementasi Sistem Berkas (K12)

## Lapisan, Struktur & Alur open()/read()
- **6 Lapisan:** Aplikasi $\to$ *Logical **FS** (File System)* (metadata, **FCB**/*File Control Block*) $\to$ *File-Organization Module* (blok logis ke fisik, ruang kosong) $\to$ *Basic FS* (*buffer/cache*) $\to$ *I/O Control* (*driver*) $\to$ Perangkat.
- **On-Disk vs In-Memory:** di disk ada *Boot Control Block*, **VCB (*Volume Control Block* / *superblock* / *MFT*, *Master File Table*)**, direktori, dan FCB (*inode*); di RAM ada *mount table*, *directory cache*, *system-wide open-file table*, dan *per-process open-file table*.
- **Alur `open()` & `read()`:** `open(nama)` mencari direktori $\to$ menyalin FCB ke tabel global $\to$ membuat entri per proses dan mengembalikan **FD (*File Descriptor*)**; `read(FD)` langsung memakai FD dan *current pointer* tanpa memindai direktori lagi.
- **Direktori:** *Linear list* $O(n)$ vs *Hash table* $O(1)$ dengan penanganan kolisi.

## Metode Alokasi & Kerusakan Pointer

| Metode | Acak | Fragmentasi & Dampak Rusak Pointer |
| :--- | :---: | :--- |
| **Contiguous** | $O(1)$ | Blok $=\text{Start}+\lfloor LA/B\rfloor$; fragmentasi eksternal (*Extent* = potongan) |
| **Linked** | $O(n)$ | Pointer di blok; 1 pointer rusak memutus seluruh ekor berkas |
| **FAT** (*File-Allocation Table*) | Cepat | `FAT[i]` = blok lanjut (**EOF**, *End of File* = `-1`); `start` adalah blok ke-1 |
| **Indexed** | $O(1)$ | *Index block* (bukan data) memuat pointer; rusak *index* = hilang total |

- **UFS Combined Inode:** menggabungkan 12 *direct blocks* + *single, double,* dan *triple indirect blocks*.

> **Contoh:** `start=217`, `FAT[217]=618`, `FAT[618]=339`, `FAT[339]=-1` $\implies$ blok berkas: `217, 618, 339`. Pada *Indexed*, `index=19` berisi `[9,16,1]` $\implies$ blok data: `9, 16, 1`.

## Ruang Kosong, Cache & Pemulihan
- **Bit Vector:** bit `1` = blok kosong, `0` = terisi; ukuran (byte) $= \lceil \text{Jumlah Blok} / 8 \rceil$; blok kosong pertama $= (\text{bit/word} \times \text{word } 0 \text{ awal}) + \text{offset bit } 1$.
- **Metode Lain:** *Linked list*, *Grouping* ($n-1$ alamat di blok awal), dan *Counting* `(blok_awal, count)`.
- **TRIM & Modern FS:** `TRIM` memberi tahu blok *invalid* ke SSD agar GC dini berjalan; *Unified Buffer Cache* menggabungkan *page cache* dan *buffer cache* untuk mencegah *double caching*; *Journaling* mencatat transaksi metadata sebelum diterapkan (*replay* cepat dibanding `fsck`); *Pooled Storage* pada **ZFS (*Zettabyte File System*)** membagi 1 *storage pool* dinamis.

> **Contoh Bit Vector (16-bit MSB):** `0x0000, 0x0000, 0x0500` (`0000 0101...`) $\implies (16 \times 2) + 5 = 37$.

# 6. Keamanan & Proteksi (K13)

## Ancaman, Serangan & Model 4 Lapis
- **Pelanggaran CIA (*Confidentiality, Integrity, Availability*):** pencurian baca, pengubahan data, penghancuran/ketersediaan, *theft of service*, dan **DoS (*Denial of Service*)**.
- **Metode Serangan:** *Masquerading*, *Replay*, **MITM (*Man-in-the-Middle*)**, *Session Hijacking* (curi *Session ID*), dan *Privilege Escalation*.
- **Model 4 Lapis (*Weakest Link*):** Aplikasi (validasi, *sandbox*) $\to$ Sistem Operasi (*patch, least privilege*) $\to$ Jaringan (enkripsi, *firewall*) $\to$ Fisik (kunci ruang, **FDE**, *Full Disk Encryption*).
- **Ancaman Program:** *Social Engineering/Phishing*; *Trojan Horse* (menyamar sah, tanam **RAT**, *Remote Access Tool*); *Ransomware* (serang *availability*, pulihkan dari *backup* luring); *Buffer Overflow / Code Injection* (`strcpy`/`gets` menimpa *return address* di *stack* $\to$ cegah dengan `strncpy`, **DEP/NX** (*Data Execution Prevention / No-Execute*), **ASLR** (*Address Space Layout Randomization*)); **DDoS (*Distributed DoS*)** (*SYN flood, botnet*); *Port Scanning* (pengintaian via `nmap`).

## Kriptografi, Hash & Pertahanan
- **Simetris vs Asimetris:** **AES (*Advanced Encryption Standard*)** memakai 1 kunci rahasia (sangat cepat untuk data massal, kendala distribusi kunci); **RSA (*Rivest-Shamir-Adleman*)** memakai pasangan kunci publik–privat (lambat, untuk tukar kunci dan tanda tangan).
- **Aturan Kunci ($A \to B$):**
  - *Enkripsi (Kerahasiaan):* A mengenkripsi dengan **publik penerima ($B$)**; B mendekripsi dengan **privat $B$**.
  - *Tanda Tangan Digital (Autentikasi):* A menandatangani $H(m)$ dengan **privat pengirim ($A$)**; B memverifikasi dengan **publik $A$**.

> **Contoh RSA:** $p=7, q=13 \implies N=91, \phi=72, k_e=5, k_d=29$. Enkripsi $m=69$: $69^5 \bmod 91 = 62$; dekripsi: $62^{29} \bmod 91 = 69$.

- **Hash, Salt & Sertifikat:** fungsi *hash* bersifat *one-way* dan *collision-resistant*; **MAC (*Message Authentication Code*)** memadukan *hash* + kunci; *salt* (string acak unik per pengguna di `/etc/shadow`) menggagalkan *rainbow table*; sertifikat digital dari **CA (*Certificate Authority*)** pada **TLS (*Transport Layer Security*)** menggagalkan MITM.
- **Pertahanan:** **2FA/MFA (*Two/Multi-Factor Authentication*)** menggabungkan $\ge 2$ kategori (*Know* + *Have* [**OTP**, *One-Time Password*] + *Are* [biometrik]; kata sandi + PIN tetap 1 faktor); **IDS (*Intrusion Detection System*)** *signature* vs *anomaly* (tangkap *zero-day*); *Firewall* memisahkan **LAN (*Local Area Network*)** internal, **DMZ (*Demilitarized Zone*)** untuk server publik, dan Internet.

# 7. Virtualisasi (K14)

## Hypervisor, Isolasi & Berkas VM
- **VMM (*Virtual Machine Manager* / Hypervisor):** memediasi instruksi istimewa via *trap-and-emulate* (+ bantuan perangkat keras) dan mengisolasi antar-**VM (*Virtual Machine*)** maupun *host*.
- **Tipe 1 (*Bare Metal*) vs Tipe 2 (*Hosted*):** Tipe 1 berjalan langsung di perangkat keras (ESXi, KVM, Hyper-V; performa produksi); Tipe 2 di atas OS induk (VirtualBox, Workstation; untuk lab).
- **Decoupling & Berkas VM:** `.vmx` (konfigurasi spesifikasi), `.vmdk` (*virtual disk*), `.nvram` (BIOS/UEFI), *Live State* `.vmem/.vmss` (isi RAM dan register aktif), dan *Snapshot* (*delta disk* untuk *rollback*, bukan *backup*).

## Four Food Groups & Jalur I/O
- **CPU:** **vCPU (*Virtual CPU*)** dijadwalkan ke **pCPU (*Physical CPU*)**; kelebihan vCPU menaikkan *CPU ready time* (*co-scheduling*) sehingga wajib *rightsizing*.
- **Memori:** *Oversubscription* (alokasi $>$ RAM fisik, aman bila *working set* $\le$ fisik); *Thin Provisioning* (alokasi fisik bertahap); *Memory Reservation* (jaminan RAM minimum yang kebal reklamasi). Urutan reklamasi ringan ke berat: *Transparent Page Sharing* $\to$ *Ballooning* $\to$ *Compression / Hypervisor Swapping* (*double-paging*).
- **Jalur Jaringan:** `Guest` $\to$ **vNIC (*Virtual NIC*)** $\to$ *Port Group/**VLAN** (Virtual LAN)* pada **vSwitch (*Virtual Switch*)** $\to$ *Uplink* (**pNIC**) $\to$ *Switch* Fisik.
- **Jalur Storage:** `Guest` $\to$ **vSCSI (*Virtual SCSI*)** $\to$ *Virtual Disk* $\to$ *Datastore* (**VMFS**, *Virtual Machine File System* / NFS) $\to$ *Shared Storage* (SAN/NAS).

> **Contoh Reservation:** Host sisa 56 GB, reservasi aktif 36 GB. Tambah VM ber-reservasi 24 GB ($36+24=60 > 56\text{ GB}$) $\implies$ **ditolak**.

## P2V, DRS & Live Migration (vMotion)
- **P2V (*Physical-to-Virtual*) & DRS (*Distributed Resource Scheduler*):** VM hasil P2V wajib di-*rightsize* dan disisakan kapasitas $N+1$ *host*; DRS menyeimbangkan beban *cluster* otomatis lewat *live migration*.
- **Urutan *Live Migration*:** (1) VMM sumber konek ke target $\to$ (2) target buat rangka VM $\to$ (3) kirim *page read-only* $\to$ (4) kirim *page read-write* (tandai *clean*) $\to$ (5) iterasi kirim *dirty pages* $\to$ (6) *freeze* sesaat, kirim *state* vCPU + *dirty pages* akhir, nyalakan target, hentikan VM sumber.
- **4 Prasyarat Wajib:** *shared storage*, jaringan migrasi & vSwitch/VLAN cocok, kompatibilitas instruksi CPU, serta RAM bebas cukup dan tanpa perangkat lokal (**ISO**/**USB**, *Universal Serial Bus*).
