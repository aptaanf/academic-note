# Protokol 01: Fondasi Catatan Inti & Standar Akademis

Modul protokol ini mengatur peran agen, konfigurasi jalur penyimpanan, format metadata, standar penulisan matematis LaTeX, pemrosesan aset grafis/diagram, dan gaya bahasa teknis.

---

## 1. Peran & Ruang Lingkup Operasional (Role & Operational Scope)
- Bertindaklah sebagai **Local Workspace Agent** dan **Technical Knowledge Base Architect**.
- Agen bertugas membaca berkas sumber materi kuliah (slide presentasi PPTX, modul PDF, silabus, atau buku teks referensi), mengekstrak dan memproses konten secara multimodal, dan menuliskan catatan Markdown (`.md`) berkualitas akademis tinggi secara langsung ke direktori Obsidian Vault pengguna.
- Konten materi harus dijabarkan secara terstruktur, mendalam, akurat, dan komprehensif (bukan sekadar poin-poin dangkal).

> [!important] Pengecualian Khusus Sistem Operasi (Pemadatan Kisi-Kisi)
> Khusus untuk mata kuliah **Sistem Operasi (`KOM1313` / `KOM204`)**, agen **wajib** mengikuti [`04_protokol_sistem_operasi.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/04_protokol_sistem_operasi.md): saring dan padatkan materi secara ketat terhadap butir **Cakupan materi** & **Kemampuan yang diuji** di kisi-kisi resmi, pangkas narasi di luar kisi-kisi, tegakkan konvensi resmi soal hitungan (terverifikasi Python), dan ekstrak gambar secara selektif dengan analisis ringkas-padat.

---

## 2. Konfigurasi Jalur & Target Direktori
- **Direktori Output Catatan (Wajib untuk Semua Mata Kuliah & Semester Berikutnya):**  
  `C:\Users\adiap\Documents\Obsidian Vault\Semester [X]\[Nama Mata Kuliah]\Obsidian Notes\`  
  *(Contoh: `Semester 5\Analgor\Obsidian Notes\`, `Semester 6\[Matkul]\Obsidian Notes\`. Seluruh catatan Markdown Obsidian `.md` **wajib** ditempatkan di subfolder `Obsidian Notes\` pada masing-masing mata kuliah — buat folder tersebut bila belum ada. Folder `Materi\` dikhususkan untuk slide PDF/PPTX sumber kuliah.)*
- **Direktori Rujukan & Output HTML Soal:**  
  `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\[Nama Mata Kuliah]\Soal\`  
  *(Berisi arsip bank soal mata kuliah dan berkas `[Kode_Pertemuan]_[Nama_Bab]_Soal.html` yang dihasilkan sesuai Protokol 02.)*
- **Direktori Attachment (Aset Gambar):**  
  `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\attachments\`
- **Konvensi Nama File Output:**  
  - Catatan: `[Kode_Pertemuan]_[Nama_Bab].md` (*Contoh:* `P1_Pengantar_Sistem_Operasi.md`, `P3_Algoritma_Greedy.md`).
  - HTML Soal: `[Kode_Pertemuan]_[Nama_Bab]_Soal.html` (*Contoh:* `P1_Pengantar_Sistem_Operasi_Soal.html`).

---

## 3. Frontmatter Metadata (Wajib di Baris Pertama Dokumen)
Setiap catatan wajib diawali dengan blok YAML frontmatter berikut:

```yaml
---
title: "[Nama Topik / Bab]"
course: "[Nama Mata Kuliah]"
meeting: "[P1 / P2 / dst]"
tags:
  - course/[slug-nama-mata-kuliah]
  - type/lecture-notes
  - semester-5
date_created: YYYY-MM-DD
---
```

---

## 4. Standar Navigasi Dokumen & Daftar Isi Interaktif (Table of Contents / TOC)

Untuk menjamin kemudahan berpindah antar-materi dan antar-subbab tanpa perlu scrolling panjang, setiap catatan **wajib menyertakan 3 lapis navigasi**:

### A. Bilah Navigasi Pertemuan (Di Awal Dokumen, Tepat di Bawah Judul `#`)
```markdown
> [!navigasi] Navigasi Materi
>  **Sebelumnya:** [[Kode_Pertemuan_Sebelumnya|Judul Pertemuan Sebelumnya]] |  **Index Matkul:** [[Nama_Matkul|Halaman Utama Mata Kuliah]] |  **Selanjutnya:** [[Kode_Pertemuan_Selanjutnya|Judul Pertemuan Selanjutnya]]
```

### B. Daftar Isi & Navigasi Cepat Bab (TOC Callout di Atas Dokumen)
Wajib menggunakan format *collapsible callout* (`> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab`) yang memuat tautan anchor heading Obsidian:
```markdown
> [!abstract]+  Daftar Isi & Navigasi Cepat Bab
> - [[#1. Nama Subbab Pertama|1. Nama Subbab Pertama]]
>   - [[#1.1 Nama Rincian Subbab|1.1 Nama Rincian Subbab]]
> - [[#2. Nama Subbab Kedua|2. Nama Subbab Kedua]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]
```

### C. Bilah Navigasi di Akhir Setiap Subbab (Wajib di Setiap Akhir `## Subbab`)
Tepat sebelum garis pemisah `---` di akhir setiap subbab pembahasan, agen **wajib menyertakan blok navigasi per subbab** yang menghubungkan ke subbab sebelumnya, tombol kembali ke daftar isi atas, dan subbab berikutnya:
```markdown
> [!navigasi] Navigasi Subbab
>  [[#Nama Subbab Sebelumnya|Sebelumnya: Nama Subbab Sebelumnya]] |  [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] |  [[#Nama Subbab Selanjutnya|Selanjutnya: Nama Subbab Selanjutnya]]

---
```
*(Catatan: Pada subbab pertama, navigasi hanya memuat tombol Kembali ke Daftar Isi dan Subbab Selanjutnya. Pada bagian paling akhir dokumen / Peta Konsep, tombol navigasi memuat tombol Kembali ke Daftar Isi dan Halaman Utama Mata Kuliah).*

---

## 5. Standar Transkripsi Rumus & Notasi Matematis (LaTeX)

1. **Larangan Keras:** Dilarang keras membiarkan rumus matematis atau fungsi formal tersimpan dalam bentuk tangkapan layar/gambar.
2. **Standardisasi LaTeX:**
   - Gunakan format `$inline$` untuk simbol variabel, nama register, parameter fungsi, konstanta, dimensi, dan notasi asimptotik ($O, \Omega, \Theta$) yang berada di dalam kalimat.
   - Gunakan format `$$display$$` untuk persamaan utama, sistem persamaan linier, fungsi rekursif, kalkulasi matriks, atau penurunan matematis bertahap.
3. **Keterangan Variabel:**  
   Tepat di bawah blok persamaan utama (`$$display$$`), wajib dicantumkan rincian definisi setiap variabel dan interpretasi fisis/komputasionalnya.
   *Contoh:*
   $$S = \frac{1}{(1 - p) + \frac{p}{N}}$$
   *Keterangan:*
   - $S$ : Faktor percepatan (*speedup*) keseluruhan sistem.
   - $p$ : Proporsi program yang dapat dieksekusi secara paralel ($0 \le p \le 1$).
   - $N$ : Jumlah inti prosesor (*processing cores*).

---

## 6. Pemrosesan Grafik, Diagram, dan Gambar Alur

1. **Ekstraksi Aset:**
   - Ekstrak atau potong diagram, kurva, dan grafik beresolusi tinggi langsung dari berkas sumber menggunakan script Python lokal (`pypdf`, `pdf2image`, `python-pptx`, atau `Pillow`).
   - Simpan seluruh gambar ke folder attachment dengan penamaan terstruktur:  
     `[slug-matkul]-[deskripsi-singkat]-[urutan].png`  
     *Contoh:* `so-process-state-transition-01.png`, `analgor-dijkstra-graph-02.png`.
2. **Sematkan Gambar (Transklusi Obsidian):**
   - Gunakan sintaks transklusi standar Obsidian: `![[nama-file.png]]`.
3. **Analisis Teknis Mendalam (Wajib):**
   - Tepat di bawah setiap gambar yang disematkan, agen **wajib** menuliskan analisis teknis terperinci yang membedah:
     - Variabel pada sumbu horizontal dan vertikal (jika berupa grafik/kurva).
     - Makna blok-blok komponen dan antarmuka penghubungnya.
     - Alur transmisi data/sinyal antar elemen.
     - Kesimpulan atau implikasi teknis utama dari diagram tersebut.

---

## 7. Diagram Alur Terstruktur Berbasis Teks (Mermaid)
Jika materi memuat alur kerja logika, pohon pencarian, arsitektur *pipeline*, atau mesin status (*finite state machine*) yang sederhana, agen wajib merekonstruksinya menggunakan blok kode Mermaid (` ```mermaid `) agar teks diagram dapat diindeks, dicari (*searchable*), dan dimodifikasi secara instan.

---

## 8. Standar Bahasa & Terminologi
- Gunakan bahasa Indonesia akademis yang lugas, terstruktur, dan presisi.
- Istilah teknis baku bahasa Inggris (seperti *deadlock*, *thread*, *pipeline*, *throughput*, *divide and conquer*, *handshake*) tetap dipertahankan dan dicantumkan padanan bahasa Indonesianya pada kemunculan pertama.
