---
title: "Virtualisasi dan Mesin Virtual (Virtualization)"
course: "Sistem Operasi"
meeting: "K14"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K14: Virtualisasi dan Mesin Virtual (Virtualization)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K13_Keamanan_dan_Proteksi|K13: Keamanan dan Proteksi]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Status:** Akhir Materi UAS (K8–K14)

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 14: Virtualization** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada kompetensi yang diuji: (1) peran *hypervisor* (VMM) sebagai perantara perangkat keras, perbandingan **Tipe 1 (*bare metal*) vs Tipe 2 (*hosted*)**, isolasi, *decoupling*, *live state*, dan berkas penyusun VM; (2) pengelolaan ***four food groups***: CPU (vCPU, *rightsizing*), memori (*oversubscription*, *thin provisioning*, reklamasi memori, *memory reservation*), serta **penelusuran jalur I/O jaringan** (`vNIC` $\to$ `vSwitch`/`VLAN` $\to$ `uplink`) dan **storage** (`vSCSI` $\to$ `virtual disk` $\to$ `shared storage`); serta (3) konsolidasi, **konversi P2V dan *rightsizing***, **DRS & rencana *maintenance***, dan **langkah terurut serta prasyarat *live migration* (vMotion)** beserta analisis kegagalannya.

**Sumber materi:** [[K14 - Virtual Machine.pdf|Slide K14 - Virtual Machine]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 18) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Hypervisor, Tipe 1 vs Tipe 2, Isolasi, dan Anatomi Berkas VM|1. Hypervisor, Tipe 1 vs Tipe 2, Isolasi, dan Anatomi Berkas VM]]
>   - [[#1.1 Peran Hypervisor (VMM) dan Isolasi Mesin Virtual|1.1 Peran Hypervisor (VMM) dan Isolasi Mesin Virtual]]
>   - [[#1.2 Hypervisor Tipe 1 (Bare Metal) vs Tipe 2 (Hosted)|1.2 Hypervisor Tipe 1 (Bare Metal) vs Tipe 2 (Hosted)]]
>   - [[#1.3 Decoupling, Live State, dan Berkas Penyusun VM|1.3 Decoupling, Live State, dan Berkas Penyusun VM]]
> - [[#2. Four Food Groups: Pengelolaan CPU, Memori, Jaringan, dan Storage|2. Four Food Groups: Pengelolaan CPU, Memori, Jaringan, dan Storage]]
>   - [[#2.1 CPU Virtual (vCPU) dan Rightsizing|2.1 CPU Virtual (vCPU) dan Rightsizing]]
>   - [[#2.2 Memori Virtualisasi: Oversubscription, Thin Provisioning, Reklamasi & Reservation|2.2 Memori Virtualisasi: Oversubscription, Thin Provisioning, Reklamasi & Reservation]]
>   - [[#2.3 Jalur I/O Jaringan dan Jalur I/O Storage VM|2.3 Jalur I/O Jaringan dan Jalur I/O Storage VM]]
> - [[#3. Konsolidasi, P2V, DRS, Maintenance, dan Live Migration (vMotion)|3. Konsolidasi, P2V, DRS, Maintenance, dan Live Migration (vMotion)]]
>   - [[#3.1 Konsolidasi Server, Efisiensi, dan Konversi P2V|3.1 Konsolidasi Server, Efisiensi, dan Konversi P2V]]
>   - [[#3.2 Urutan Langkah Live Migration (vMotion) — Lintas Pertemuan|3.2 Urutan Langkah Live Migration (vMotion) — Lintas Pertemuan]]
>   - [[#3.3 Prasyarat Live Migration, Analisis Kegagalan, DRS, dan Maintenance|3.3 Prasyarat Live Migration, Analisis Kegagalan, DRS, dan Maintenance]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Hypervisor, Tipe 1 vs Tipe 2, Isolasi, dan Anatomi Berkas VM

> [!note] 🎯 Fokus Kisi-Kisi
> Menjelaskan peran *hypervisor* sebagai perantara, membedakan **Tipe 1 (*bare metal*) vs Tipe 2 (*hosted*)**, menjelaskan **isolasi**, **decoupling**, serta **menjodohkan berkas/komponen VM dan *live state* dengan fungsinya**.

### 1.1 Peran Hypervisor (VMM) dan Isolasi Mesin Virtual

Ide dasar virtualisasi adalah mengabstraksikan satu perangkat keras fisik (**host**) menjadi beberapa lingkungan eksekusi terpisah (**virtual machine / VM**), di mana tiap **guest OS** merasa memiliki CPU, memori, disk, dan antarmuka jaringan sendiri. **Hypervisor / Virtual Machine Manager (VMM)** bertindak sebagai **perantara** pengatur alokasi dan proteksi antar-VM.

![[so-k14-system-models-01.png]]

- **Tiga pilar peran *hypervisor*:**
  1. **Abstraksi & Arbitrase Sumber Daya:** Memetakan permintaan perangkat keras virtual (*vCPU, vRAM, vNIC, vSCSI*) ke perangkat keras fisik milik *host*.
  2. **Mediasi Instruksi Istimewa (*Trap-and-Emulate*):** Karena *guest kernel* tidak boleh memegang kendali penuh perangkat keras asli (*kernel mode* asli hanya milik hypervisor), eksekusi instruksi istimewa oleh guest akan memicu **trap** ke VMM, lalu VMM **mengemulasikan aksinya** dan memperbarui state `vCPU` guest sebelum mengembalikan kendali. *(Untuk arsitektur x86 lama yang memiliki instruksi sensitif non-trap, digunakan **binary translation** atau bantuan perangkat keras VT-x/AMD-V).*

![[so-k14-trap-and-emulate-02.png]]

  3. **Isolasi VM (*Containment*):**
     - **Host terlindung dari VM** dan **antar-VM terisolasi satu sama lain**: *crash* sistem operasi atau infeksi *malware*/virus di dalam VM1 tidak merembet langsung ke *host* maupun ke VM2 (komunikasi tetap terkontrol lewat jaringan virtual atau volume berbagi eksplisit).

### 1.2 Hypervisor Tipe 1 (Bare Metal) vs Tipe 2 (Hosted)

![[so-k14-vmware-architecture-04.png]]

| Aspek | Hypervisor Tipe 1 (*Bare Metal*) | Hypervisor Tipe 2 (*Hosted*) |
| :--- | :--- | :--- |
| **Posisi Arsitektur** | Berjalan **langsung di atas perangkat keras fisik** tanpa perantara OS tujuan umum (berperan layaknya OS *datacenter*). | Berjalan **sebagai aplikasi** di atas **Host OS** yang sudah terpasang (diagram VMware Workstation di atas). |
| **Contoh Nyata** | VMware ESXi, Citrix XenServer, Joyent SmartOS, KVM/Linux & Hyper-V (*OS dengan kapabilitas VMM terintegrasi*). | VMware Workstation/Fusion, Oracle VirtualBox, Parallels Desktop. |
| **Kinerja & Overhead** | **Sangat tinggi / overhead minimal** (akses perangkat keras langsung). | **Overhead lebih tinggi** karena I/O dan penjadwalan harus melewati lapisan Host OS terlebih dahulu. |
| **Kesesuaian Kasus** | **Lingkungan produksi & *datacenter*** (*server consolidation*, *live migration*, DRS). | **Pengembangan, pengujian, lab desktop** di laptop/workstation pribadi. |

*(Catatan ringkas: Terdapat pula **Type 0 Hypervisor** berbasis firmware hardware seperti IBM LPAR/Oracle LDOM untuk partisi fisik, serta **paravirtualization** yang memodifikasi guest OS agar bekerja sama lewat hypercall demi performa).*

### 1.3 Decoupling, Live State, dan Berkas Penyusun VM

- **Decoupling (Pemisahan Perangkat Lunak dari Perangkat Keras):** Pada komputer tradisional, OS terikat erat dengan *driver* motherboard, pengontrol disk, dan kartu jaringan fisik mesin tempatnya dipasang. Dengan virtualisasi, perangkat keras VM seluruhnya berupa abstraksi standar, sehingga seluruh mesin (OS + aplikasi + konfigurasinya) terwujud sebagai **kumpulan berkas mandiri** yang portabel dan bebas dipindahkan antarmesin fisik berbeda (*hardware independence*).

| Komponen Berkas / *State* VM | Fungsi Spesifik | Analogi Fisik |
| :--- | :--- | :--- |
| **File Konfigurasi** (mis. `.vmx`) | Menyimpan definisi perangkat keras virtual VM: jumlah `vCPU`, ukuran RAM, daftar `vNIC`, pemetaan VLAN, dan alamat `virtual disk`. | Casing, motherboard, dan daftar spesifikasi rakitan PC. |
| **Virtual Disk** (mis. `.vmdk`) | Berkas citra disk (*disk image*) di *datastore* yang menyimpan sistem berkas, OS tamu, dan data aplikasi VM. | Hard disk / SSD fisik. |
| **Virtual BIOS / NVRAM** (`.nvram`) | Menyimpan pengaturan firmware virtual (urutan *booting*, parameter BIOS/UEFI, jam perangkat keras). | Chip CMOS/UEFI BIOS pada motherboard. |
| **Live State / Suspended Memory** (`.vmem`/`.vmss`) | Menyimpan isi RAM aktif VM dan isi register `vCPU`/perangkat saat sedang berjalan atau di-*suspend* agar bisa di-*resume* tepat di titik terakhir. | Isi RAM + register CPU aktif. |
| **Snapshot** (`.vmsn` + *delta disk*) | Membekukan status disk (dan opsional *live state* memori) pada suatu titik waktu untuk titik kembali (*rollback*) sebelum uji coba/*patching*; **bukan pengganti backup penuh**. | Foto kondisi sistem pada satu detik tertentu untuk *undo*. |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#2. Four Food Groups: Pengelolaan CPU, Memori, Jaringan, dan Storage|➡️ Lanjut ke Subbab 2: Four Food Groups]]

---

## 2. Four Food Groups: Pengelolaan CPU, Memori, Jaringan, dan Storage

> [!note] 🎯 Fokus Kisi-Kisi
> Menilai pernyataan mengenai pengelolaan **CPU (`vCPU, rightsizing`)** dan **memori (`oversubscription, thin provisioning, reklamasi memori, memory reservation`)**, serta **menelusuri jalur I/O jaringan dan storage VM**.

Empat komponen utama sumber daya yang dipasok hypervisor ke setiap VM dikenal sebagai ***four food groups***: **CPU, Memori, Jaringan, dan Storage**.

### 2.1 CPU Virtual (vCPU) dan Rightsizing

- **Mekanisme vCPU:** Setiap VM dapat dikonfigurasi dengan satu atau lebih **vCPU**. Hypervisor menjadwalkan *thread* `vCPU` dari seluruh VM ke inti prosesor fisik (**pCPU**) secara bergantian (*time-sharing*).
- **Dampak *CPU Oversubscription* (*Cycle Stealing*):** Jika total `vCPU` aktif jauh melampaui jumlah `pCPU` fisik yang tersedia, VM tidak mendapat jatah siklus CPU penuh tepat waktu $\implies$ **CPU ready time** naik, latensi respon memburuk, dan jam internal (*time-of-day clock*) guest bisa melambat.
- **Prinsip *Rightsizing* CPU:** Mengalokasikan jumlah `vCPU` **sesuai beban nyata VM**, bukan sekadar memaksimalkan angka.
  - Memberi `vCPU` **terlalu banyak (*over-allocated*) justru menurunkan kinerja**, karena penjadwal hypervisor sering perlu mengoordinasikan ketersediaan banyak `pCPU` kosong sekaligus (*co-scheduling* / menghindari antrean *ready time*) serta menambah *overhead* *context switch*—padahal beban aplikasinya hanya memakai sebagian kecil core!

### 2.2 Memori Virtualisasi: Oversubscription, Thin Provisioning, Reklamasi & Reservation

Hypervisor mengelola dua tingkat pemetaan alamat (*guest virtual $\to$ guest physical $\to$ host machine memory*) dan mendukung pemanfaatan RAM fisik jauh lebih padat melalui mekanisme berikut:

- **Memory Oversubscription:** Mengalokasikan total memori virtual semua VM **melebihi kapasitas RAM fisik host** (mis. total alokasi 80 GB pada host berkapasitas tersedia 56 GB). Berhasil selama total *working set* aktif seluruh VM tidak melebihi RAM fisik.
- **Thin Provisioning (pada Memori & Disk):** Ruang RAM/disk tidak langsung dikunci penuh di awal, melainkan hanya dialokasikan secara fisik seiring data benar-benar dipakai oleh guest.
- **Memory Reservation:** Menentukan **jaminan minimum RAM fisik** untuk satu VM agar **pasti tersedia eksklusif** dan **tidak akan direklamasi** (kebal dari *ballooning* maupun *hypervisor swapping*) saat host mengalami tekanan memori.
  - *Contoh Terverifikasi (Cek Kisi-Kisi):* Host punya $64\text{ GB}$ RAM fisik (dikurangi $8\text{ GB}$ overhead hypervisor $\implies 56\text{ GB}$ tersedia bagi VM). Tiga VM memiliki total alokasi virtual $24+24+32 = 80\text{ GB}$ (rasio *oversubscription* $1{,}43\times$), pemakaian aktif $52\text{ GB} \le 56\text{ GB}$, dan total *reservation* $16+12+8 = 36\text{ GB}$. Host masih sehat; namun jika ingin menyalakan/memigrasikan VM-D yang punya **`reservation = 24 GB`**, total reservasi menjadi $36+24 = 60\text{ GB} > 56\text{ GB}$, sehingga **operasi VM-D ditolak** meskipun RAM aktif fisik kelihatannya masih tersisa!
- **Teknik Reklamasi Memori (*Memory Reclamation* — berurutan dari dampak teringan ke terberat):**
  1. **De-duplication (*Transparent Page Sharing*):** Hypervisor mendeteksi halaman memori identik yang dimuat di beberapa VM (mis. kernel OS sama) lalu memetakannya ke **satu *frame* fisik bersama** (*copy-on-write*).
  2. **Ballooning (*Balloon Driver*):** Hypervisor memasang *pseudo-device driver* di dalam *guest kernel*. Saat host butuh RAM, hypervisor "mengembungkan" balon—meminta driver memesan halaman RAM di dalam guest agar *guest OS* sendiri yang membebaskan halaman tak terpakai/kurang penting untuk diserahkan kembali ke hypervisor.
  3. **Memory Compression & Hypervisor Swapping (*Double-Paging*):** Pilihan darurat terakhir ketika guest OS menganggap halaman ada di RAM, tetapi VMM diam-diam memampatkan atau memindahkan halaman tersebut ke *swap/backing store* disk milik hypervisor—menyebabkan penurunan kinerja paling parah.

### 2.3 Jalur I/O Jaringan dan Jalur I/O Storage VM

Kemampuan kisi-kisi menuntut ketepatan menelusuri urutan komponen dari dalam VM keluar ke perangkat fisik:

| Jalur I/O VM | Urutan Lengkap Komponen (Dari Guest ke Perangkat Fisik) | Fungsi Tiap Lapisan |
| :--- | :--- | :--- |
| **Jalur Jaringan** | **Aplikasi / Guest OS** $\to$ **vNIC** $\to$ **Port Group / VLAN** pada **vSwitch** $\to$ **Uplink (`pNIC` fisik)** $\to$ **Physical Switch** | **vNIC:** kartu jaringan virtual milik VM; **vSwitch:** *switch* perangkat lunak di hypervisor yang menghubungkan antar-VM di host sama serta memisahkan lalu lintas antar-**VLAN**; **Uplink (`pNIC`):** kartu jaringan fisik pembawa paket keluar host. *(Mode di Tipe 2: **Bridged** agar VM langsung di jaringan eksternal, atau **NAT** untuk menyembunyikan IP privat VM di balik host).* |
| **Jalur Storage** | **Aplikasi / Guest OS** $\to$ **vSCSI Controller** $\to$ **Virtual Disk (`.vmdk`)** $\to$ **Datastore / Cluster FS (VMFS/NFS)** $\to$ **Storage Adapter (HBA/NIC) & Jaringan SAN/NAS** $\to$ **Shared Storage / Disk Fisik** | **vSCSI:** pengontrol disk virtual yang dilihat guest OS; **Virtual Disk:** berkas citra disk VM di atas *datastore*; **Shared Storage (`SAN`/`NAS`):** penyimpanan eksternal bersama yang diakses banyak host sekaligus agar migrasi VM dapat berlangsung cepat. |

> [!warning] Jebakan Ujian
> - Jangan tertukar komponen jalur I/O: **`vNIC -> vSwitch (VLAN) -> Uplink (pNIC)`** adalah jalur **Jaringan**, sedangkan **`vSCSI -> Virtual Disk -> Datastore / Shared Storage`** adalah jalur **Storage**!
> - **Thin provisioning** membuat alokasi virtual tampak besar tanpa langsung mengonsumsi ruang fisik; sedangkan **memory reservation** justru **mengunci** kapasitas RAM fisik minimum sehingga mengurangi jatah *oversubscription* bagi VM lain.
> - **Double-paging / hypervisor swapping** lebih lambat daripada *ballooning* karena guest OS bisa terjebak memilih halaman penting untuk di-*page-out*, sementara *ballooning* memanfaatkan keputusan internal guest OS sendiri sebelum reklamasi.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#3. Konsolidasi, P2V, DRS, Maintenance, dan Live Migration (vMotion)|➡️ Lanjut ke Subbab 3: Konsolidasi, P2V, DRS & Live Migration]]

---

## 3. Konsolidasi, P2V, DRS, Maintenance, dan Live Migration (vMotion)

> [!note] 🎯 Fokus Kisi-Kisi
> Mengurutkan **langkah *live migration* (lintas pertemuan)**, **menganalisis kegagalan *live migration*** berdasarkan prasyaratnya, menyusun **rencana *maintenance* cluster & DRS**, serta mengevaluasi **konsolidasi dan *rightsizing* VM hasil konversi P2V**.

### 3.1 Konsolidasi Server, Efisiensi, dan Konversi P2V

- **Konsolidasi Server & Efisiensi:** Banyak server fisik tradisional hanya terpakai 5–15% kapasitas CPU/RAM-nya (*underutilized*), tetapi tetap menyedot listrik, pendinginan, dan ruang rak penuh. Dengan memadatkan puluhan beban kerja ke atas beberapa server Hypervisor Tipe 1 (*server consolidation*), utilisasi fisik naik tajam, biaya perangkat keras/energi turun, dan penyediaan server baru via *templating/cloning* berlangsung hitungan menit.
- **Konversi P2V (*Physical-to-Virtual*) & Kewajiban *Rightsizing*:**
  - **P2V** menyalin blok disk dan konfigurasi sistem operasi dari server fisik lama menjadi berkas **virtual disk** + konfigurasi VM di lingkungan hypervisor. *(Sebaliknya: V2P)*.
  - **Mengapa VM hasil P2V wajib di-*rightsize*?** Server fisik lama lazimnya dibeli dengan spesifikasi berlebih (*over-provisioned*, mis. 16 core CPU dan 64 GB RAM) walau beban puncaknya hanya 25%. Jika langsung dikonversi menjadi VM `16 vCPU, 64 GB RAM` tanpa penyesuaian:
    1. Kapasitas *cluster* cepat habis dan rasio konsolidasi anjlok.
    2. VM ber-`vCPU` kegemukan mengalami antrean *co-scheduling* (kinerja malah melambat).
  - **Contoh Terverifikasi (P2V + Redundansi $N+1$):** 6 server fisik lama masing-masing 16 core & 64 GB RAM memiliki beban puncak nyata hanya $25\%$ ($\le 4\text{ core}$ dan $\le 16\text{ GB RAM}$). Tanpa *rightsizing*, 6 VM butuh `96 vCPU` dan `384 GB RAM`. Setelah di-*rightsize* menjadi masing-masing **`4 vCPU, 16 GB RAM`**, total kebutuhan seluruh 6 VM turun menjadi **`24 vCPU` dan `96 GB RAM`**—sehingga cukup ditampung pada **cluster 2 host (`24 pCPU, 128 GB RAM` per host)** dengan tetap menyisakan kapasitas penuh **1 host selamat ($N+1$)** bila satu host harus dikosongkan untuk *maintenance*!

### 3.2 Urutan Langkah Live Migration (vMotion) — Lintas Pertemuan

**Live migration** (*vMotion* pada ekosistem VMware) memindahkan VM yang **sedang aktif berjalan** dari satu host fisik ke host fisik lain **tanpa memutus akses pengguna maupun aplikasi**.

![[so-k14-live-migration-03.png]]

- **Urutan 6 Langkah Baku *Live Migration* (Slide 43–44):**
  1. **VMM sumber (*source*) membangun koneksi** komunikasi migrasi dengan **VMM target**.
  2. **VMM target menyiapkan rangka VM baru** (mengalokasikan struktur `vCPU`, slot memori, dsb. sesuai spesifikasi VM).
  3. **VMM sumber mengirim seluruh halaman memori *read-only*** milik guest ke target.
  4. **VMM sumber mengirim seluruh halaman memori *read-write*** milik guest ke target sambil menandai halaman tersebut sebagai *clean*.
  5. **VMM sumber mengulangi pengiriman halaman yang dimodifikasi (*dirty pages*)** oleh guest selama proses penyalinan langkah 4 berlangsung (iterasi *pre-copy*).
  6. **Saat siklus *dirty pages* sudah sangat singkat/kecil**, VMM sumber **membekukan (*freeze*) guest sesaat**, mengirim **state akhir `vCPU`**, detail state perangkat, dan **final *dirty pages***, lalu memerintahkan VMM target menjalankan VM. Begitu VMM target mengonfirmasi guest telah berjalan, VMM sumber **menghentikan (*terminate*) VM lama**.

### 3.3 Prasyarat Live Migration, Analisis Kegagalan, DRS, dan Maintenance

Agar *live migration* (vMotion) dan penjadwalan otomatis **DRS (*Distributed Resource Scheduler*)** berhasil, seluruh prasyarat berikut wajib terpenuhi—dan ketiadaan salah satunya menjadi **penyebab kegagalan migrasi** dalam soal kasus:

| Prasyarat *Live Migration* (vMotion) | Dampak / Penyebab Kegagalan Jika Dilanggar |
| :--- | :--- |
| **1. Shared Storage** (`SAN`/`NAS` bersama) | Jika berkas `.vmdk` tersimpan di **disk lokal host sumber** (bukan *shared storage*), host target tidak dapat mengakses isi disk VM sehingga *live migration* hanya-memori akan **gagal** (atau butuh *storage vMotion* terpisah yang jauh lebih lama). |
| **2. Konektivitas Jaringan Migrasi & Kompatibilitas vSwitch/VLAN** | Jaringan vMotion antarkedua host putus/berbeda subnet, atau *port group* / **VLAN** yang dipakai `vNIC` VM tidak ada di *vSwitch* host target $\implies$ migrasi gagal atau VM kehilangan koneksi jaringan setelah pindah. |
| **3. Kompatibilitas Instruksi CPU** | Vendor/keluarga instruksi CPU kedua host berbeda (mis. generasi fitur instruksi tak cocok) tanpa fitur penyamaran *baseline* CPU (seperti *EVC*) $\implies$ vMotion ditolak karena instruksi yang sedang dipakai guest tidak dijamin ada di CPU target. |
| **4. Kapasitas Memadai & Bebas Ketergantungan Lokal** | Host target tidak memiliki cukup RAM bebas untuk memenuhi **memory reservation** VM, atau VM masih terikat perangkat fisik lokal host sumber (mis. *CD/DVD ISO lokal* yang di-*mount* atau perangkat *PCI/USB passthrough* langsung). |

- **DRS (*Distributed Resource Scheduler*) & Rencana *Maintenance* Host:**
  - **DRS** memantau beban CPU dan memori seluruh host di dalam *cluster* secara berkelanjutan dan **otomatis memicu *live migration* (vMotion)** untuk menyeimbangkan beban (menghindari satu host kelebihan beban sementara host lain menganggur).
  - **Rencana *Maintenance* Tanpa *Downtime*:**
    1. Verifikasi kapasitas *cluster* memenuhi toleransi $N+1$ (host tersisa sanggup menampung beban & seluruh *memory reservation* dari VM yang akan dievakuasi).
    2. Pastikan seluruh VM memakai *shared storage*, punya VLAN cocok di host lain, dan lepaskan media ISO/perangkat lokal yang menempel.
    3. Masuk ke **Maintenance Mode**: DRS/administrator menjalankan *live migration* untuk memindahkan seluruh VM aktif ke host lain secara mulus, barulah *host* tersebut diperbarui/*reboot* tanpa mengganggu layanan pengguna.

> [!warning] Jebakan Ujian
> - Di langkah ke-6 *live migration*, *freeze* singkat dilakukan **setelah** sebagian besar halaman memori (read-only + iterasi dirty pages) disalin berulang kali sehingga *downtime* nyaris tak terasa. Jika *dirty page rate* aplikasi sangat tinggi melebihi *bandwidth* jaringan migrasi, iterasi langkah 5 sulit mengecil.
> - **Snapshot** menyimpan perubahan blok terhadap *base disk*; membiarkan terlalu banyak *snapshot* aktif akan memboroskan ruang *datastore* dan menurunkan kinerja I/O storage.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|➡️ Lanjut ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

Latihan terarah Kisi-Kisi UAS KOM1313 tersedia pada halaman HTML interaktif di bawah ini lengkap dengan verifikasi otomatis, aturan penalti multi-jawaban, pengurutan langkah, dan pembahasan tersembunyi:

- **Buka Halaman Latihan Interaktif:** [[K14_Virtual_Machine_Soal.html|K14: Virtualization — Latihan Kisi-Kisi UAS (8 Soal)]]
- **Cakupan Kompetensi yang Diuji:**
  1. Menjodohkan berkas/komponen VM (`.vmx`, `.vmdk`, `.nvram`, *live state*, *snapshot*) dan menelusuri **jalur I/O jaringan & storage VM**.
  2. Menilai dan menghitung skenario pengelolaan **CPU (`vCPU, rightsizing`)**, **memori (`oversubscription, thin provisioning, reklamasi, reservation`)**, serta **konsolidasi & *rightsizing* VM hasil P2V**.
  3. **Mengurutkan langkah *live migration*** (*lintas pertemuan*) serta menganalisis **kegagalan *live migration*** dan perencanaan **DRS / *maintenance* tanpa *downtime***.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|➡️ Lanjut ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    K14["K14: Virtualisasi & Mesin Virtual"]

    K14 --> V1["Hypervisor, Isolasi & Berkas VM"]
    K14 --> V2["Four Food Groups & Jalur I/O"]
    K14 --> V3["Konsolidasi, P2V, DRS & Live Migration"]

    V1 --> V1A["Tipe 1 (Bare Metal: ESXi/KVM) vs Tipe 2 (Hosted: VirtualBox/Workstation)"]
    V1 --> V1B["Trap-and-Emulate & Isolasi: proteksi Host <-> VM dan antar-VM"]
    V1 --> V1C["Decoupling: VM = file (.vmx, .vmdk, .nvram, live state, snapshot)"]

    V2 --> V2A["CPU (vCPU & Rightsizing) vs Memori (Oversubscription, Thin, Reklamasi, Reservation)"]
    V2 --> V2B["Jalur Jaringan: Guest OS -> vNIC -> vSwitch (VLAN) -> Uplink (pNIC)"]
    V2 --> V2C["Jalur Storage: Guest OS -> vSCSI -> Virtual Disk -> Datastore -> Shared Storage"]

    V3 --> V3A["P2V & Rightsizing: cegah VM kegemukan; Konsolidasi & toleransi N+1"]
    V3 --> V3B["Live Migration (vMotion): 6 langkah pre-copy R/O, R/W, dirty -> freeze -> switch"]
    V3 --> V3C["Prasyarat & DRS: Shared storage, jaringan/VLAN, CPU kompatibel, RAM cukup"]
```

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K13_Keamanan_dan_Proteksi|K13: Keamanan dan Proteksi]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Status:** Akhir Materi UAS (K8–K14)
