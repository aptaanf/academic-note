# Protokol 04: Pemadatan Materi Berbasis Kisi-Kisi (Khusus Sistem Operasi)

Modul protokol ini mengatur spesialisasi dan penyesuaian atas Protokol 01–03 khusus untuk pembuatan dan pembaruan catatan mata kuliah **Sistem Operasi (`KOM1313` / `KOM204`)**. Prinsip utamanya adalah **kisi-kisi-first condensation**: memadatkan materi secara ketat agar selaras 100% dengan cakupan materi, kemampuan yang diuji, dan konvensi resmi kisi-kisi ujian.

---

## 1. Ruang Lingkup & Aktivasi Otomatis

- **Berlaku Otomatis:** Setiap kali pengguna meminta pembuatan, ringkasan, atau pembaruan catatan maupun bank soal HTML untuk mata kuliah **Sistem Operasi**, agen **wajib** menerapkan protokol ini di atas Protokol 01, 02, dan 03.
- **Sifat Pengesampingan (*Override*):** Untuk mata kuliah Sistem Operasi, aturan pemadatan dan format ringkas-presisi pada dokumen ini mengesampingkan instruksi uraian panjang pada Protokol 01, aturan soal fallback tunggal pada Protokol 02, serta cakupan cabang bebas pada Protokol 03. Mata kuliah lain tetap mengikuti Protokol 01–03 standar.
- **Konfigurasi Jalur & Penamaan:**
  - **Direktori Catatan:** `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\Sistem Operasi\Obsidian Notes\`
  - **Direktori HTML Soal:** `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\Sistem Operasi\Soal\`
  - **Direktori Attachment:** `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\attachments\`
  - **Konvensi Nama Berkas (UAS K8–K14):**
    - `K8_Memori_Utama.md` & `K8_Memori_Utama_Soal.html`
    - `K9_Memori_Virtual.md` & `K9_Memori_Virtual_Soal.html`
    - `K10_Mass_Storage_Structure.md` & `K10_Mass_Storage_Structure_Soal.html`
    - `K11_File_System_Interface.md` & `K11_File_System_Interface_Soal.html`
    - `K12_File_System_Implementation.md` & `K12_File_System_Implementation_Soal.html`
    - `K13_Keamanan_dan_Proteksi.md` & `K13_Keamanan_dan_Proteksi_Soal.html`
    - `K14_Virtual_Machine.md` & `K14_Virtual_Machine_Soal.html`

---

## 2. Sumber Kebenaran Kisi-Kisi & Aturan Pemadatan

Sebelum mengekstrak slide atau PDF materi, agen **wajib** membaca berkas kisi-kisi resmi yang relevan di `Sistem Operasi/Materi/`:
- **UAS (K8–K14):** `staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf`
- **UTS (P1–P7):** `staff_69826_Kisi_kisi_UTS_KOM1313_Sistem_Operasi_d7042723-1fdc-4928-813d-11aeb245c452.pdf`

### Kriteria Penyaringan & Pemangkasan Konten
1. **🔴 Inti Kisi-Kisi (Pertahankan & Padatkan Penuh):**
   Semua topik yang disebut eksplisit pada kolom **Cakupan materi**, **Kemampuan yang diuji**, dan **Lintas pertemuan** — mencakup definisi teknis presisi, rumus, prosedur hitungan langkah-demi-langkah, *tracing* algoritme/jalur I/O, urutan langkah mekanisme (*ordering*), serta tabel perbandingan rancangan (*trade-off*).
2. **🟡 Konteks Pendukung Minimum (1–3 Baris):**
   Konsep prasyarat singkat yang diperlukan agar materi inti dapat dipahami tanpa ambiguitas.
3. **⚪ Luar Kisi-Kisi (Pangkas / Lewati):**
   - Narasi sejarah perkembangan teknologi, pengantar umum bertele-tele, dan trivia vendor/OS spesifik yang tidak tercantum di kolom *Cakupan materi*.
   - Contoh pengulangan untuk konsep yang sama; cukup pertahankan **1 contoh representatif yang paling mendekati pola soal ujian**.
   - Subbab pengayaan di slide yang tidak dipetakan ke butir kisi-kisi manapun (jika perlu konteks, cukup 1 kalimat transisi atau lewati).

---

## 3. Struktur Padat Catatan Sistem Operasi (Adaptasi Protokol 01)

Dokumen tetap mempertahankan kerangka navigasi Protokol 01 (YAML frontmatter, `# Judul`, `> [!navigasi] Navigasi Materi`, `> [!abstract] Ringkasan Eksekutif`, `## Daftar Isi & Navigasi Cepat Bab`, subbab `##`, `## Latihan Soal Evaluasi Bab`, dan `## Peta Konsep Holistik`), dengan **pengetatan kepadatan isi** di tiap bagian:

1. **Ringkasan Eksekutif:** Cukup 3–5 kalimat padat yang merangkum peta butir *Cakupan materi* dan *Kemampuan yang diuji* pada bab tersebut.
2. **Templat Baku per Subbab (`## N. Nama Subbab`):**
   - `> [!note] 🎯 Fokus Kisi-Kisi`: Sebutkan secara eksplisit butir *Cakupan materi* dan *Kemampuan yang diuji* yang dijawab oleh subbab ini.
   - **Inti Konsep & Mekanisme:** Tulis dalam poin terstruktur, tabel perbandingan, atau daftar langkah bernomor (wajib bernomor tegas bila merupakan prosedur mekanisme yang berpotensi keluar sebagai soal *ordering*). Hindari paragraf naratif panjang.
   - **Rumus & Prosedur Hitung** *(bila relevan)*: Rumus LaTeX (`$$display$$`), keterangan variabel singkat, konvensi resmi kisi-kisi, dan **1 contoh hitung/*tracing* terverifikasi** langkah-demi-langkah.
   - `> [!warning] Jebakan Ujian` *(bila relevan)*: Sorot poin yang sering tertukar, syarat batas, atau penalti/konvensi khusus.
   - `> [!navigasi] Navigasi Subbab` tepat sebelum `---` di akhir subbab.
3. **Pemrosesan Aset Gambar (Selektif & Ringkas):**
   - Ekstrak **hanya** gambar/diagram slide yang esensial membantu menjawab *Kemampuan yang diuji* (misalnya skema translasi alamat/TLB, contoh tabel FAT/*index block*, jalur I/O jaringan & storage VM). Abaikan gambar dekoratif atau diagram yang lebih efisien disajikan sebagai tabel atau blok `mermaid`.
   - Analisis tepat di bawah gambar dibuat ringkas-padat (**2–4 poin fungsional** alur/komponen/implikasi, bukan esai panjang).
4. **Orientasi Cheatsheet:**
   - Sesuai saran persiapan pada kisi-kisi UAS (aturan *open cheatsheet* tulis tangan Letter/A4/F4), pastikan setiap rumus, tabel aturan (misal FIFO/LRU/OPT, SCAN vs LOOK, mode akses oktal, kunci publik vs privat), dan urutan langkah proses disajikan dalam format siap salin sebagai **prosedur ringkas**, bukan salinan narasi slide.

---

## 4. Matriks Kisi-Kisi UAS (K8–K14) & Konvensi Resmi Soal Hitungan

Untuk pertemuan **K8–K14**, catatan wajib mencakup seluruh butir berikut tanpa ada yang terlewat:

| Pertemuan | Cakupan Materi (Kisi-Kisi UAS) | Kemampuan yang Diuji |
| :--- | :--- | :--- |
| **K8. Main memory** | Register *base* dan *limit*, *address binding* (*compile, load, execution time*), alamat logis vs fisik, MMU, *dynamic loading* dan *dynamic linking*, *swapping*, alokasi *contiguous* dan fragmentasi, *first/best/worst-fit*, *paging*, TLB dan EAT, *valid–invalid bit*, *shared pages*, struktur *page table* (bertingkat, *hashed*, *inverted*). | Menerjemahkan alamat logis menjadi alamat fisik; menentukan alamat yang datanya tidak berada di memori; memilih *hole*; menghitung EAT dengan TLB; menganalisis dampak ukuran *page* dan *page table*. |
| **K9. Virtual memory** | *Demand paging*, *page fault* dan langkah penanganannya, *page replacement* (FIFO, LRU, OPT, aproksimasi LRU), *Belady's anomaly*, alokasi *frame* (*equal* dan *proportional*), *global* vs *local replacement*, *thrashing* dan *working set*, alokasi memori kernel (*buddy system* dan *slab allocator*), EAT pada *demand paging*. | Menghitung jumlah *page fault* FIFO, LRU, dan OPT; menghitung EAT dan batas *page-fault rate*; menghitung alokasi *frame* dan ukuran blok *buddy*; mendiagnosis *thrashing*. |
| **K10. Mass storage** | Struktur HDD dan NVM (NAND flash), *seek time*, penjadwalan disk (FCFS, SSTF, SCAN, C-SCAN, LOOK), penjadwalan NVM, *logical formatting*, *swap space*, *storage attachment* (SAN, NAS), RAID. | Menghitung total pergerakan *head*; membandingkan algoritme penjadwalan; memilih level RAID untuk suatu kebutuhan. |
| **K11. File system interface** | Konsep dan atribut *file*, operasi *file* dan *open-file table*, tipe *file*, metode akses, struktur direktori, *mounting*, *file locking*, *consistency semantics*, *hard link*, proteksi dan mode akses UNIX. | Menentukan mode akses oktal; merancang hak akses; memilih struktur direktori atau metode akses yang tepat. |
| **K12. File system implementation** | Sistem *file* berlapis, FCB dan struktur *in-memory*, alur `open()` dan `read()`, implementasi direktori (*linear list*, *hash table*), metode alokasi (*contiguous*, *extent*, *linked*, FAT, *indexed*), manajemen ruang kosong (*bit vector*, *linked list*, *grouping*, *counting*), TRIM, *unified buffer cache*, *journaling*, *pooled storage*. | Menentukan isi *file* dari tabel FAT atau *index block*; mencari blok kosong pertama dan ukuran *bit vector*; menganalisis dampak kerusakan *pointer*, fragmentasi, dan pemulihan. |
| **K13. Security and protection** | Kategori pelanggaran keamanan dan metode serangan, model keamanan empat lapis, *social engineering* dan *phishing*, ancaman program (*Trojan horse*, *buffer overflow*, *code injection*, *ransomware*), *denial of service*, *port scanning*, kriptografi simetris dan asimetris, fungsi *hash*, *salt*, tanda tangan digital, sertifikat, *man-in-the-middle*, autentikasi dua faktor. | Menentukan kunci yang dipakai pada enkripsi dan tanda tangan digital; menganalisis potongan kode, log, atau skenario serangan; memilih pertahanan yang tepat. |
| **K14. Virtualization** | Peran *hypervisor* sebagai perantara, *hypervisor* tipe 1 (*bare metal*) dan tipe 2, isolasi VM, *live state* dan *file* VM (konfigurasi, *virtual disk*, BIOS, *snapshot*), *four food groups*: CPU (vCPU, *rightsizing*), memori (*oversubscription*, *thin provisioning*, reklamasi memori, *memory reservation*), jaringan (vNIC, vSwitch, VLAN, *uplink*), storage (vSCSI, *virtual disk*, *shared storage*); *decoupling*, konsolidasi dan efisiensi, *live migration* (vMotion) dan prasyaratnya, DRS, konversi P2V. | Menjodohkan komponen VM dengan fungsinya; menelusuri jalur I/O jaringan dan *storage* VM; menilai pernyataan tentang pengelolaan CPU dan memori VM; menganalisis kegagalan *live migration*, rencana *maintenance*, konsolidasi, dan *rightsizing* VM hasil P2V. |
| **Lintas pertemuan** | Urutan langkah proses: penanganan *page fault*, translasi alamat, operasi *file*, dan *live migration*. | Mengurutkan langkah suatu mekanisme sistem operasi (*ordering*). |

### Konvensi Wajib Soal Hitungan & Verifikasi
Seluruh contoh di catatan dan kunci soal di HTML **wajib** mengikuti konvensi resmi kisi-kisi UAS berikut dan **diverifikasi menggunakan skrip Python** sebelum ditulis:
1. **EAT dengan TLB:** Waktu pencarian TLB diabaikan, dan *TLB miss* memerlukan **satu akses memori tambahan**.
2. **Page replacement:** *Frame* awalnya kosong, dan ***page fault* saat *frame* masih kosong ikut dihitung**.
3. **Penjadwalan disk:** **SCAN** bergerak sampai silinder ujung sebelum berbalik; **LOOK** berbalik pada permintaan terjauh.
4. **FAT & Bit vector:** Entri FAT berisi nomor blok berikutnya (`EOF` = akhir file). Pada *bit vector*, **bit `1` berarti blok kosong** (perhatikan urutan bit untuk pencarian blok kosong pertama).
5. **Proportional allocation:** Hasil alokasi *frame* **dibulatkan ke bawah** ($\lfloor \cdot \rfloor$).
6. **Format isian angka:** Diisi **bilangan bulat tanpa satuan** (khusus catatan UTS/SKS yang meminta desimal, gunakan tanda titik `.`).

---

## 5. Penyesuaian Protokol 02 (Bank Soal HTML) & Protokol 03 (Peta Konsep)

### A. Protokol 02 untuk Sistem Operasi (`[Kode]_[Nama_Bab]_Soal.html`)
Karena belum tersedia arsip soal UAS resmi Sistem Operasi di `Sistem Operasi/Soal/` maupun di `C:\Users\adiap\Documents\Semester 5\UAS\`, maka:
1. **Jangan hanya membuat 1 soal esai fallback.** Buat paket latihan terarah berisi **6–10 soal per bab** di `Sistem Operasi/Soal/K[Kode]_[Nama_Bab]_Soal.html` yang mencakup seluruh **Kemampuan yang diuji** pada bab terkait.
2. **Ragam Tipe Soal Mengikuti Format Kisi-Kisi UAS (35 soal / 100 menit):**
   - **Pilihan Ganda Tunggal** (konsep, analisis kasus, pemilihan rancangan).
   - **Pilihan Ganda Multi-Jawaban** (sertakan keterangan eksplisit aturan penalti: opsi salah mengurangi nilai, dan terapkan logika penskoran tersebut pada pratinjau skor interaktif).
   - **Menjodohkan (*Matching*)** (komponen dengan fungsinya, jenis serangan dengan pertahanan, struktur dengan karakteristik).
   - **Mengurutkan (*Ordering*)** (wajib ada pada bab yang memiliki mekanisme berurutan seperti translasi alamat, *page fault*, `open()`/`read()`, dan *live migration*; skor parsial dihitung per pasangan berdampingan yang urutannya benar).
   - **Isian Angka** (wajib mematuhi seluruh konvensi hitung kisi-kisi, menerima bilangan bulat tanpa satuan, serta terverifikasi Python).
3. **Label Sumber per Soal:** Cantumkan `Latihan terarah Kisi-Kisi UAS KOM1313 · [Kode Pertemuan] · [Kemampuan yang diuji]`.
4. Standar teknis HTML mandiri, tema gelap/terang, tombol Reset Jawaban, serta kunci + pembahasan tersembunyi tetap mengacu pada Protokol 02.

### B. Protokol 03 untuk Sistem Operasi (`## Peta Konsep Holistik`)
- Tetap menggunakan `mermaid flowchart TD` 3 tingkat (`Root` $\to$ `B1..Bn` $\to$ `Leaf Cards`) tanpa `mindmap` kata tunggal dan tanpa callout "Cara Membaca".
- **Cabang `B1..Bn` dipetakan langsung ke butir *Cakupan materi* kisi-kisi**, dan setiap *Leaf Card* maksimal berisi **2–3 baris padat** berisi mekanisme inti, rumus/konvensi, atau jebakan ujian.
