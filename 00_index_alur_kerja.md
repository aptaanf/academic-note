# Panduan Alur Kerja Modular (Master Workflow Index)

Dokumen ini adalah indeks panduan bagi Local Workspace Agent dalam memproses materi perkuliahan menjadi catatan Markdown komprehensif di Obsidian Vault.

---

##  Daftar Modul Protokol

Alur kerja ini terdiri dari 3 protokol mandiri yang dapat dijalankan secara terpadu atau modular:

1. **[`01_protokol_catatan_inti.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/01_protokol_catatan_inti.md)**  
   *Fondasi Catatan:* Konfigurasi direktori, YAML frontmatter, Daftar Isi (TOC) interaktif berbasis internal heading link, standardisasi rumus matematis dalam LaTeX, ekstraksi dan analisis teknis aset gambar/grafik, serta diagram Mermaid alur logika.
2. **[`02_protokol_bank_soal.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/02_protokol_bank_soal.md)**  
   *Evaluasi Ujian:* Standar penyajian latihan evaluasi ujian dalam **file HTML interaktif terpisah per bab** di folder `[Nama Mata Kuliah]/Soal/` berisi **tepat 1 soal esai per bab** dengan **menyalin langsung (*copy-paste* persis, tanpa variasi)** soal dari arsip soal UAS mata kuliah bersangkutan jika tersedia (atau 1 soal esai fallback jika belum ada arsip), lalu disematkan/ditautkan ke dalam catatan Markdown.
3. **[`03_protokol_peta_konsep.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/03_protokol_peta_konsep.md)**  
   *Sintesis Visual:* Standar diagram alur konseptual menyeluruh menggunakan `mermaid flowchart TD` dengan kartu konsep berpenjelas di bagian akhir catatan.

---

##  Struktur Standar Dokumen Catatan yang Dihasilkan

Jika pengguna menginstruksikan pembuatan catatan lengkap, dokumen Markdown dan berkas pendampingnya wajib mengikuti struktur berikut:

```text
[Nama Mata Kuliah]/
├── Materi/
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
└── Soal/
    └── [Kode_Pertemuan]_[Nama_Bab]_Soal.html       (File HTML interaktif terpisah berisi tepat 1 soal esai: copy-paste arsip soal UAS jika tersedia)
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
