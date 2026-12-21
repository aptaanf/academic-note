---
title: "Cheatsheet UAS Sistem Operasi (KOM1313)"
course: "Sistem Operasi (KOM1313)"
source: "Operating System Concepts 10th Ed. (Silberschatz dkk., Ch. 9–18) & Kisi-Kisi UAS KOM1313"
tags:
  - semester-5
  - sistem-operasi
  - cheatsheet
  - rangkuman
  - uas
---

# ⚡ CHEATSHEET MASTER UAS: SISTEM OPERASI (KOM1313)
**Bahan Master Salin Tangan (1 Lembar Kertas A4 Bolak-Balik: Sisi A & Sisi B)**  
*Rujukan Utama: Kisi-Kisi UAS KOM1313 (Pertemuan 8–14) & Silberschatz Operating System Concepts 10th Ed.*

> [!important] ⚠️ ATURAN MUTLAK UJIAN (SANKSI NILAI E)
> 1. **Wajib Ditulis Tangan**: Ujian bersifat *open cheatsheet* **1 lembar kertas fisik** (Letter, A4, atau F4) yang **WAJIB DITULIS TANGAN dengan tinta basah** (pulpen/pena).
> 2. **Dilarang Dicetak/Fotokopi**: Hasil cetak komputer, fotokopi, tempelan stiker, atau penggunaan smartphone/gawai saat ujian **dilarang keras** (Sanksi: Nilai Akhir Mata Kuliah = **E**).
> 3. **Format Ujian**: 35 soal dalam 100 menit (PG tunggal, PG multi-jawaban [opsi salah mengurangi nilai], menjodohkan, *ordering* [nilai parsial tiap pasangan berdampingan], dan isian angka bulat tanpa satuan). Kalkulator konvensional diperbolehkan.

---

## 📌 Peta Berkas Terkait
- **Master PDF Cetak (Tepat 2 Halaman A4):** [[cheatsheet_UAS_SO.pdf|cheatsheet_UAS_SO.pdf]]
- **Sumber Master HTML A4:** [[cheatsheet_UAS_SO.html|cheatsheet_UAS_SO.html]]

---

## 📏 KONVENSI HITUNG KISI-KISI UAS (WAJIB DISALIN DI ATAS SISI A)
1. **EAT dengan TLB:** Waktu pencarian TLB diabaikan ($\varepsilon = 0$), dan *TLB miss* memerlukan **1 akses memori tambahan** (total $2 \times T_{\text{mem}}$).
2. **Page Replacement:** *Frame* awalnya **kosong**, dan *page fault* saat *frame* masih kosong **ikut dihitung**.
3. **Penjadwalan Disk:** **SCAN** bergerak sampai silinder ujung (`0` / `C_max`) sebelum berbalik; **LOOK** berbalik pada permintaan terjauh.
4. **FAT & Bit Vector:** Entri `FAT[i]` berisi **nomor blok berikutnya** (`EOF` / `-1` = akhir file); pada *bit vector*, **bit `1` = blok kosong**, bit `0` = blok terisi.
5. **Proportional Allocation:** Hasil pembagian selalu dibulatkan **ke bawah** ($\lfloor \cdot \rfloor$).

---

# 📄 SISI A (HALAMAN 1): MEMORI UTAMA (K8), MEMORI VIRTUAL (K9) & STORAGE (K10)

## 1. Memori Utama / Main Memory (K8)
- **Proteksi Base & Limit:** `base` = alamat fisik awal, `limit` = rentang panjang.
  - Alamat fisik sah $\iff \text{base} \le \text{addr} < \text{base} + \text{limit}$; alamat logis sah $\iff 0 \le \text{logis} < \text{limit}$.
  - Tepat di `limit` / `base + limit` = **ilegal (*trap*)**. Memuat register *base/limit* = *privileged instruction*.
- **Address Binding & MMU:**
  - *Compile time*: *absolute code* ($\text{logis} = \text{fisik}$), pindah lokasi $\implies$ **recompile**.
  - *Load time*: *relocatable code* ($\text{logis} = \text{fisik}$ setelah dimuat), pindah $\implies$ **reload**.
  - *Execution time*: $\text{logis} \neq \text{fisik}$, bisa pindah saat berjalan; wajib **MMU** (*runtime relocation*).
- **Dynamic Loading vs Dynamic Linking:**
  - *Dynamic Loading*: rutin dimuat saat dipanggil (hemat RAM); **tanpa dukungan khusus OS**.
  - *Dynamic Linking*: *shared library* via `stub` saat runtime; **butuh dukungan OS**.
- **Swapping:** Pindah proses ke *backing store* (*swap out/in*); OS modern pakai *swapping with paging*.
- **Alokasi Contiguous & Hole:**
  - **First-Fit:** ambil *hole* pertama $\ge n$ (cepat). **Best-Fit:** *hole* terkecil $\ge n$ (banyak sisa mikro). **Worst-Fit:** *hole* terbesar $\ge n$ (paling boros). *50-percent rule*: ~1/3 memori hilang.
  - **External Fragmentation:** ruang kosong cukup tapi terpecah $\implies$ **Compaction** (butuh *execution-time binding*) atau **Paging**.
  - **Internal Fragmentation:** sisa terbuang dalam blok tetap (pada *paging*, hanya di *page* terakhir; rata-rata $= P/2$, maks $= P - 1$).
- **Paging, Translasi & Valid–Invalid Bit:**
  - $p = \lfloor \text{Logis} / P \rfloor$, $d = \text{Logis} \bmod P$, $\text{Fisik} = (f \times P) + d$.
  - Bit **`v`** = sah di RAM; bit **`i`** = di luar ruang proses / belum di RAM $\implies$ **trap**.
  - **Shared Pages:** 1 salinan kode *reentrant* (*read-only*) dipetakan oleh banyak proses ke *frame* yang sama.
- **TLB & EAT (Ordering 5 Langkah Translasi):**
  1. CPU pecah alamat logis $\to (p, d)$.
  2. Cari $p$ secara paralel di **TLB** (*ASID* mencegah *flush* TLB tiap *context switch*).
  3. **Jika Hit:** ambil $f$ langsung dari TLB.
  4. **Jika Miss:** akses *Page Table* (`PTBR + p`), cek bit `v/i`, muat $(p, f)$ ke TLB.
  5. Gabung $(f, d)$ menjadi alamat fisik dan akses RAM.
  - **EAT TLB:** $\text{EAT} = \alpha \cdot T_{\text{mem}} + (1 - \alpha)(2 \cdot T_{\text{mem}})$. *(Contoh: $T_{\text{mem}}=10\text{ ns}, \alpha=0.8 \implies 0.8(10)+0.2(20)=12\text{ ns}$).*
- **Ukuran Page & Struktur Page Table:**
  - Ruang $2^m$, page $2^n$, PTE $e$ byte $\implies$ Jumlah Entri $= 2^{m-n}$, Ukuran PT $= 2^{m-n} \times e$.
  - Memperbesar *page* (mis. $4\text{ KB} \to 8\text{ KB}$ pada 32-bit): jumlah entri & ukuran *flat PT* turun setengah ($2^{20} \to 2^{19}$, $4\text{ MB} \to 2\text{ MB}$), **TLB reach** ($\text{entri TLB} \times P$) naik $2\times$, **fragmentasi internal membesar**.
  - **Hierarchical:** pecah $p$ ($p_1, p_2, \dots$), tidak alokasi bagian kosong, menambah akses RAM saat TLB miss (2-level = 3 akses; 64-bit butuh $\ge 3$–$4$ level).
  - **Hashed / Clustered:** hash $p$ ke *linked list* berantai; cocok ruang alamat $>32$-bit & *sparse*.
  - **Inverted PT:** **1 tabel global** untuk seluruh sistem (1 entri per *frame* fisik berisi `(pid, p)`); RAM paling hemat tapi pencarian lambat & **sulit *shared memory***.

## 2. Memori Virtual / Virtual Memory (K9)
- **Demand Paging:** Muat *page* hanya saat dibutuhkan. Bit `i` berarti ilegal **atau** sah tetapi belum di RAM.
- **Ordering Penanganan Page Fault (6 Langkah):**
  1. Akses *page* ber-bit `i` $\implies$ **trap (*page fault*)** ke OS.
  2. Cek tabel internal (PCB): ilegal (*abort*) vs sah tetapi belum di RAM.
  3. Cari *free frame* (bila penuh, pilih *victim*; tulis balik ke disk hanya jika **dirty/modify bit = 1**).
  4. Jadwalkan pembacaan disk dari *backing store* ke *frame*.
  5. Perbarui tabel internal dan *page table* (set bit = `v`).
  6. **Restart instruksi** penyebab *page fault*.
- **EAT Demand Paging:** $\text{EAT} = (1 - p)\cdot T_{\text{mem}} + p \cdot T_{\text{pf}}$ (**samakan satuan!** $1\text{ ms} = 10^6\text{ ns}$).
  - Batas degradasi $< k\%$: $\text{EAT} < (1 + k/100)\cdot T_{\text{mem}}$.
  - *Contoh:* $T_{\text{mem}}=200\text{ ns}, T_{\text{pf}}=8\text{ ms}=8\times 10^6\text{ ns}$, degradasi $<10\%$ ($\text{EAT}<220$): $200 + 7.999.800p < 220 \implies p < 20/7.999.800 \approx 0.0000025$.
- **Page Replacement & Belady's Anomaly:**
  - **FIFO:** ganti paling lama masuk; **kena *Belady's anomaly*** (`1,2,3,4,1,2,5,1,2,3,4,5`: 3 frame = 9 fault $\to$ 4 frame = 10 fault).
  - **OPT:** ganti yang terjauh dipakai di masa depan (minimum teoretis, bebas Belady).
  - **LRU:** ganti yang paling lama tak dipakai di masa lalu (*stack algorithm*, bebas Belady).
  - *Trace Kilat* (`2,3,2,1,5,2,4,5,3,2,5,2`, 3 frame kosong): **FIFO = 9, LRU = 7, OPT = 6**.
  - **Aproksimasi LRU:** *Second-Chance (Clock)*: bit `0` ganti, bit `1` reset ke `0` & geser; *Enhanced* `(ref, mod)` urutan korban: `(0,0) → (0,1) → (1,0) → (1,1)`.
- **Alokasi Frame, Thrashing & Working Set:**
  - **Equal:** $\lfloor m/n \rfloor$. **Proportional:** $\lfloor (s_i/S)\times m \rfloor$ ($m=50, s=(15,40,65), S=120 \implies 6, 16, 27$).
  - **Global** (ambil frame proses lain, *throughput* tinggi, *thrashing* menular) vs **Local** (ambil frame sendiri, terisolasi).
  - **Thrashing:** sibuk *paging* $>$ eksekusi; CPU util anjlok saat *degree of multiprogramming* naik & disk sibuk. **WSS$_i$** = jumlah *page* unik di window $\Delta$. **Thrashing jika $D = \sum \text{WSS}_i > m$**. Solusi: *swap out/suspend* proses, *local replacement*, kendali **PFF** (*upper/lower bound*).
- **Memori Kernel:**
  - **Buddy System:** Blok $= 2^{\lceil \log_2 r \rceil}$ (minta 21 KB $\implies$ 32 KB, frag internal 11 KB); *coalescing* cepat.
  - **Slab Allocator:** *Cache* per tipe objek + *slabs* (*partial $\to$ empty $\to$ baru*); **0 fragmentasi** & instan.

## 3. Struktur Penyimpanan Massal / Mass Storage (K10)
- **HDD vs NVM (NAND Flash):**
  - **HDD:** *Platter, track, sector, cylinder*. $\text{Access Time} = \text{Seek Time} + \text{Rotational Latency}$ ($\frac{1}{2}\times\frac{60}{\text{RPM}}$ s).
  - **NVM:** Tanpa gerak mekanis; baca/tulis per **page**, hapus per **block** (*no overwrite in-place*, siklus terbatas). Kunci: **FTL** (peta LBA$\to$page valid), **GC + Overprovisioning**, **Wear Leveling**, **Write Amplification**.
- **Penjadwalan Disk:** Total gerak $= \sum |h_i - h_{i-1}|$.
  - **FCFS** (urut antrean), **SSTF** (jarak terdekat, rawan *starvation*), **SCAN** (sentuh ujung `0`/`C_max` lalu balik), **LOOK** (balik di *request* terjauh), **C-SCAN** (satu arah s.d. ujung lalu lompat balik tanpa layani; waktu tunggu seragam), **NVM** = **NOOP** (FIFO + *merge* LBA).
  - *Contoh (`0..199`, head `50` naik, q: `82,170,43,140,24,16,190`):* SSTF = **208**, SCAN = **332**, LOOK = **314**, C-SCAN = **391**.
- **Formatting, Swap & Attachment:** *Low-level* (sektor+ECC) $\to$ *Partitioning* $\to$ *Logical Formatting* (**buat file system**). *Swap*: *raw partition* (cepat) vs *file* (fleksibel). **NAS** (*file-level*, NFS/CIFS di LAN/WAN) vs **SAN** (*block-level*/LUN, jaringan khusus Fibre Channel/InfiniBand).
- **RAID ($N$ disk @ $C$):**
  - **0:** striping, min 2, $NC$, toleransi **0**. **1:** mirror, min 2, $\frac{N}{2}C$, 1/pasang. **4:** paritas terdedikasi (*bottleneck* tulis). **5:** distributed parity, min 3, $(N-1)C$, tahan **1 disk**. **6:** dual parity $P+Q$, min 4, $(N-2)C$, tahan **2 disk**. **1+0 (10):** mirror dulu lalu stripe, min 4, $\frac{N}{2}C$, DB tulis acak & **lebih tahan dari 0+1**. *RAID $\neq$ Backup.*

---

# 📄 SISI B (HALAMAN 2): FILE SYSTEM (K11–K12), KEAMANAN (K13) & VIRTUALISASI (K14)

## 4. File System Interface (K11)
- **Open-File Table (4 Elemen):** *File pointer* (per-proses), *File-open count* (global), *Disk location*, *Access rights*.
- **Metode Akses:** **Sequential** (`read/write next, rewind`; log/streaming), **Direct/Relative** (`read/write n`; database), **Indexed** (cari kunci non-numerik di *index* $\to$ lompat *relative block*).
- **Struktur Direktori, Hard Link & Mounting:** *Single-level* (konflik nama), *Two-level* (MFD/UFD, tak bisa grouping), *Tree* (grouping, tak bisa share), *Acyclic-Graph* (share via *link*, pakai **link count** cegah *dangling pointer*), *General Graph* (siklus, butuh GC/deteksi siklus). Hard link menunjuk *inode* langsung (dilarang ke direktori; data dihapus saat `link count = 0`). *Mounting* menempel FS ke *mount point*.
- **Locking & Consistency:** *Shared* (read) vs *Exclusive* (write); **Mandatory** (OS blokir) vs **Advisory** (cek sukarela, UNIX). **UFS:** perubahan langsung terlihat; **AFS:** *session semantics* (terlihat setelah `close()`).
- **Mode Akses Oktal UNIX:** Abaikan huruf ke-1 (`-`/`d`). **`r`=4, `w`=2, `x`=1** (`u, g, o`). Pada direktori: `r`=`ls`, `w`=buat/hapus/rename, **`x`=wajib untuk masuk (`cd`)**. Contoh: `-rw-rw-r--` = **664**, `drwx--x--x` = **711**, `rwxr-x---` = **750**.

## 5. File System Implementation (K12)
- **6 Lapisan FS:** Application $\to$ **Logical FS** (metadata, dir, proteksi, FCB) $\to$ **File-Organization Module** (logis$\to$fisik, *free-space*) $\to$ **Basic FS** (blok umum, buffer/cache) $\to$ **I/O Control** (driver) $\to$ Devices.
- **Ordering `open()` & `read()`:** `open(nama)` cari direktori $\to$ salin FCB ke *system-wide open-file table* $\to$ buat entri di *per-process open-file table* & kembalikan **FD/index**. `read(FD)` baca *current pointer* dari *per-process* $\to$ baca lokasi blok di *system-wide* (**tanpa cari direktori lagi**) $\to$ baca disk.
- **Direktori:** *Linear list* $O(n)$ vs *Hash table* $O(1)$ (kolisi).
- **Metode Alokasi & Dampak Kerusakan Pointer:**
  - **Contiguous:** $\text{Fisik} = \text{Start} + \lfloor LA/B \rfloor$, $O(1)$ acak, **external frag** berat (*Extent* = banyak potongan).
  - **Linked:** $O(n)$ acak, **1 pointer rusak = seluruh ekor file putus**.
  - **FAT:** `FAT[i]` = blok lanjut (`EOF`/`-1`), `start` = blok ke-1; rusak putus dari titik itu.
  - **Indexed:** *Index block* (bukan blok data!) simpan daftar pointer; $O(1)$ acak; rusak 1 entri = 1 blok, rusak *index block* = hilang total. **UFS Inode:** 12 *direct* + *single/double/triple indirect*.
- **Ruang Kosong & FS Modern:** **Bit Vector** (`1=kosong`, `0=isi`; ukuran $= \lceil \text{Blok}/8 \rceil$; First Free $= (\text{bit/word} \times \text{word}_0) + \text{offset bit } 1$; contoh 16-bit MSB `0x0000, 0x0000, 0x0500` $\implies 16\times 2 + 5 = 37$), *Linked List*, *Grouping*, *Counting* (`(awal, count)`). **TRIM** (info blok invalid ke SSD), **Unified Buffer Cache** (cegah *double caching*), **Journaling** (*replay* transaksi metadata lebih cepat dari `fsck`), **Pooled Storage / ZFS** (1 *storage pool* dinamis).

## 6. Keamanan & Proteksi (K13)
- **5 Pelanggaran:** *Confidentiality, Integrity, Availability, Theft of Service, DoS*. **5 Metode:** *Masquerading, Replay, MITM, Session Hijacking, Privilege Escalation*.
- **Model 4 Lapis (*Weakest Link*):** *Application* (validasi, sandbox) $\to$ *OS* (patch, *least privilege*) $\to$ *Network* (enkripsi, firewall) $\to$ *Physical* (kunci ruang, FDE).
- **Ancaman Program & Net:** *Social Eng./Phishing*, *Trojan Horse* (langgar *least privilege*, RAT), *Ransomware* (*availability*, lawan *backup offline/immutable*), **Buffer Overflow / Code Injection** (`strcpy`/`gets` tanpa batas $\to$ timpa *return address* stack $\to$ `strncpy`, bounds check, **DEP/NX**, **ASLR**), **DoS/DDoS** (*SYN flood*, *botnet*), **Port Scanning** (`nmap`, pengintaian).
- **Aturan Kunci Asimetris (A $\to$ B):**
  - **Enkripsi (Kerahasiaan):** Enkripsi pakai **PUBLIK Penerima (B)** $\to$ Dekripsi pakai **PRIVAT B**.
  - **Tanda Tangan Digital (Autentikasi/Integritas):** Sign $H(m)$ pakai **PRIVAT Pengirim (A)** $\to$ Verifikasi pakai **PUBLIK A**. *(Keduanya: Sign Privat A, lalu Enkripsi Publik B).*
- **Simetris vs Asimetris, Hash, Salt & Pertahanan:** Simetris (**AES**, cepat/*bulk*, kendala *key distribution*) vs Asimetris (**RSA**, lambat). **Salt** (`/etc/shadow`) gagalkan *rainbow table*; **Sertifikat Digital (CA)** gagalkan **MITM**. **2FA/MFA** ($\ge 2$ faktor beda: *Know, Have, Are*; *password+PIN = 1 faktor!*). **IDS:** *Signature* (pola dikenal) vs *Anomaly* (deteksi *zero-day*). **Firewall + DMZ** pisahkan Internet $\leftrightarrow$ DMZ $\leftrightarrow$ LAN.

## 7. Virtualisasi & Mesin Virtual (K14)
- **Hypervisor (VMM):** *Trap-and-emulate* (+ VT-x/AMD-V), isolasi Host $\leftrightarrow$ VM & antar-VM. **Tipe 1 (Bare Metal):** ESXi/Xen/KVM/Hyper-V (produksi). **Tipe 2 (Hosted):** VirtualBox/Workstation (lab/overhead).
- **Decoupling & File VM:** `.vmx` (konfig), `.vmdk` (virtual disk), `.nvram` (BIOS), **Live State** `.vmem/.vmss` (RAM+register aktif), **Snapshot** (delta rollback; **bukan backup**).
- **Four Food Groups:**
  - **CPU:** `vCPU` $\to$ `pCPU`; *over-allocation* menaikkan *CPU ready time* (*co-scheduling*) $\implies$ wajib **rightsizing** (termasuk pasca-**P2V**, sisakan **$N+1$** host).
  - **Memori:** *Oversubscription*, *Thin Provisioning*, **Memory Reservation** (jaminan RAM fisik minimum **kebal reklamasi**). Reklamasi (ringan$\to$berat): *Transparent Page Sharing* $\to$ *Ballooning* $\to$ *Compression / Hypervisor Swap (double-paging)*.
  - **Jalur Jaringan:** `Guest → vNIC → Port Group/VLAN (vSwitch) → Uplink (pNIC) → Switch Fisik`.
  - **Jalur Storage:** `Guest → vSCSI → Virtual Disk → Datastore (VMFS/NFS) → SAN/NAS → Shared Storage`.
- **Ordering Live Migration (vMotion — 6 Langkah):** (1) VMM sumber konek target $\to$ (2) Target buat rangka VM $\to$ (3) Kirim page *read-only* $\to$ (4) Kirim page *read-write* (tandai clean) $\to$ (5) Iterasi kirim *dirty pages* $\to$ (6) **Freeze** sesaat, kirim state `vCPU` + final *dirty pages*, nyalakan target, *terminate* VM sumber.
- **4 Prasyarat vMotion:** (1) *Shared storage*, (2) Jaringan vMotion & *vSwitch/VLAN* cocok, (3) Kompatibilitas CPU, (4) RAM bebas cukup untuk *reservation* & bebas perangkat lokal (ISO/USB). **DRS** = *auto-balance cluster* via vMotion.
