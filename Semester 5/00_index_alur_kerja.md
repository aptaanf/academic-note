# Panduan Alur Kerja Modular (Master Workflow Index)

Dokumen ini adalah indeks panduan bagi Local Workspace Agent dalam memproses materi perkuliahan menjadi catatan Markdown komprehensif di Obsidian Vault.

---

##  Daftar Modul Protokol

Alur kerja ini terdiri dari 3 protokol utama serta 1 protokol spesialisasi khusus untuk mata kuliah **Sistem Operasi**:

1. **[`01_protokol_catatan_inti.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/01_protokol_catatan_inti.md)**  
   *Fondasi Catatan:* Konfigurasi direktori, YAML frontmatter, Daftar Isi (TOC) interaktif berbasis internal heading link, standardisasi rumus matematis dalam LaTeX, ekstraksi dan analisis teknis aset gambar/grafik, serta diagram Mermaid alur logika.
2. **[`02_protokol_bank_soal.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/02_protokol_bank_soal.md)**  
   *Evaluasi Ujian:* Satu berkas HTML interaktif per bab di folder `[Nama Mata Kuliah]/Soal/`. Salin persis soal pilihan ganda, isian singkat, dan esai yang relevan sesuai jenis yang tersedia di arsip UAS. Jika belum ada soal arsip untuk bab tersebut, gunakan satu soal esai buatan (kecuali Sistem Operasi yang memakai ragam tipe soal sesuai kisi-kisi pada Protokol 04). Sematkan dan tautkan berkas HTML di catatan Markdown.
3. **[`03_protokol_peta_konsep.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/03_protokol_peta_konsep.md)**  
   *Sintesis Visual:* Standar diagram alur konseptual menyeluruh menggunakan `mermaid flowchart TD` dengan kartu konsep berpenjelas di bagian akhir catatan.
4. **[`04_protokol_sistem_operasi.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/04_protokol_sistem_operasi.md)**  
   *Spesialisasi Sistem Operasi (Pemadatan Berbasis Kisi-Kisi):* Berlaku otomatis untuk mata kuliah **Sistem Operasi (`KOM1313` / `KOM204`)**. Memadatkan materi secara ketat ke butir **Cakupan materi** & **Kemampuan yang diuji** pada kisi-kisi resmi, menegakkan konvensi resmi soal hitungan (terverifikasi skrip Python), menyaring gambar secara selektif, serta menyesuaikan bank soal HTML dengan tipe soal UAS kisi-kisi.

---

##  Struktur Standar Dokumen Catatan yang Dihasilkan

Jika pengguna menginstruksikan pembuatan catatan lengkap, dokumen Markdown dan berkas pendampingnya wajib mengikuti struktur berikut:

```text
[Nama Mata Kuliah]/
├── Obsidian Notes/
│   └── [Kode_Pertemuan]_[Nama_Bab].md
│       ├── YAML Frontmatter Metadata               (Mengacu pada Protokol 01)
│       ├── # [Judul Bab / Modul Kuliah]
│       ├── Ringkasan Eksekutif (Callout abstract)
│       ├── ##  Daftar Isi                         (Mengacu pada Protokol 01 - Navigasi Hierarkis [[#Heading]])
│       ├── Uraian Materi Mendalam per Subbab       (Mengacu pada Protokol 01)
│       │   ├── Rumus LaTeX inline & display
│       │   ├── Embed gambar dari attachments/ beserta analisis mendalam
│       │   └── Diagram Mermaid terstruktur
│       ├── ##  Latihan Soal Evaluasi Bab         (Mengacu pada Protokol 02 - Embed & Tautan ke HTML Soal)
│       └── ##  Peta Konsep Holistik              (Mengacu pada Protokol 03)
├── Materi/
│   └── [Slide / PDF / PPTX sumber kuliah]
└── Soal/
    └── [Kode_Pertemuan]_[Nama_Bab]_Soal.html       (Bank soal HTML interaktif tema Obsidian Atom + KaTeX lokal)
```

---

##  Contoh Perintah Cepat untuk Pengguna

Pengguna cukup memberikan instruksi singkat di ruang obrolan:

- **Mode Lengkap (Default):**  
  > *"Tolong buatkan catatan P3 Analisis Algoritme dari berkas/slide terlampir, ikuti seluruh protokol alur kerja."*
- **Mode Ringkas / Teori Saja:**  
  > *"Tolong buatkan catatan P2 Jaringan Komputer hanya menggunakan protokol 01 dan 03."*
- **Mode Tambahan Bank Soal HTML Saja:**  
  > *"Buatkan file HTML soal evaluasi untuk catatan P1 Sistem Informasi ini sesuai protokol 02."*
- **Mode Khusus Sistem Operasi (Pemadatan Kisi-Kisi):**  
  > *"Buatkan catatan K8 Memori Utama Sistem Operasi sesuai protokol kerja (otomatis mengaktifkan Protokol 04)."*
