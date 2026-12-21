# Academic Notes — Semester 5

Kumpulan catatan perkuliahan **Semester 5** berbasis **Obsidian (Markdown)** lengkap dengan rumus LaTeX, diagram Mermaid, aset visual, materi PDF, lembar ringkasan (*cheatsheet*), serta bank soal evaluasi interaktif berbasis HTML.

---

## Struktur Direktori

### Mata Kuliah

- **`AI/`** — Kecerdasan Buatan (Artificial Intelligence)
  - Catatan Markdown: `K8_Inference.md`, `K9_Naive_Bayes.md`, `K10_Bayesian_Network.md`, `K11_Learning_from_Observation.md`, `K12_Neural_Network.md`, `K13_Deep_Learning.md`
  - `AI/Materi/`: Slide kuliah PDF (`Kuliah 01` serta `K8`–`K13`)
  - `AI/Soal/`: Soal latihan interaktif HTML per bab dan arsip `UAS AI 2021.pdf`
- **`Sesi UTS AI/`** — Persiapan UTS Kecerdasan Buatan
  - Catatan materi (`AI.md`, `Kuliah6AI.md`, `P8`, `P9`, `P11`, `P12`), latihan soal (`Latsol/latsolutsai.md`), dan `Tugas_Naive_Bayes_Soal2.ipynb`
- **`Analgor/`** — Analisis Algoritme
  - `Analgor/Materi/`: `Analgor.md`, `Analgor_dengan_kuis.md`, `P8_Divide_and_Conquer.md`, `P9_Dynamic_Programming.md`, `P10_Greedy_Algorithm.md`, dan `rangkumananalgor.md`
- **`KDJK/`** — Komunikasi Data & Jaringan Komputer
  - `KDJK/SKS/`: Rangkuman terstruktur `P1`–`P7`, indeks (`00_Index_SKS_KDJK.md`), rumus lintas bab, dan `cheatsheetkdjk.md`
  - `KDJK/Materi/`: Catatan `P8`–`P11` (Packet Switching, TCP/IP & Classful IPv4, Subnetting CIDR & IPv6, Aplikasi Internet) serta bahan presentasi
- **`Sistem Informasi/`** — Sistem Informasi
  - Catatan Markdown: `K1-K7.md` dan `K8`–`K12`, `K14`
  - `Sistem Informasi/Materi/`: Slide kuliah PDF (`K8`–`K12`, `K14`)
  - `Sistem Informasi/Soal/`: Kuis PDF dan latihan soal interaktif HTML
- **`Sistem Operasi/`** — Sistem Operasi
  - `Sistem Operasi/SKS/`: Rangkuman `Bab 1`–`Bab 7`, latihan hitungan (`98_Latihan_Hitungan.md`), prosedur & rumus (`99_Prosedur_dan_Rumus.md`), dan `Cheatsheet_Sistem_Operasi.md`
  - `Sistem Operasi/Materi/`: `P8_Manajemen_Memori_Utama.md`, `P9_Memori_Virtual.md`, `P11_Antarmuka_Sistem_Berkas.md`, `Sistem Operasi.md`, dan kisi-kisi UTS PDF

### Sumber Pendukung & Modul Lainnya

- **`cheatsheet/`** — Cheatsheet Sistem Operasi dalam format Markdown, HTML, PDF, beserta pratinjau PNG dan skrip verifikasi di `cheatsheet/Sistem Operasi/verify/`
- **`lessons/`**, **`learning-records/`**, **`reference/`** — Modul pembelajaran dan referensi HTML/Markdown (mis. *Learning Agents*, *Entropy & Information Gain*, *ID3 Decision Tree*)
- **`attachments/`** & **`assets/`** — Gambar ilustrasi, diagram, CSS, JavaScript, dan font KaTeX
- **`extracted_lkp/`**, **`output/`**, **`scratch/`** — Berkas PDF LKP, keluaran HTML kuis/verifikasi, dan skrip pembantu pembuatan catatan

---

## Protokol Penyusunan Catatan

Dokumen protokol di direktori root digunakan sebagai standar penulisan catatan di vault ini:

1. [`00_index_alur_kerja.md`](./00_index_alur_kerja.md) — Indeks alur kerja modular
2. [`01_protokol_catatan_inti.md`](./01_protokol_catatan_inti.md) — Standar struktur Markdown, frontmatter YAML, TOC, LaTeX, dan analisis aset gambar
3. [`02_protokol_bank_soal.md`](./02_protokol_bank_soal.md) — Standar pembuatan soal evaluasi HTML interaktif per bab
4. [`03_protokol_peta_konsep.md`](./03_protokol_peta_konsep.md) — Standar sintesis visual dengan diagram `mermaid flowchart TD`
5. [`04_protokol_sistem_operasi.md`](./04_protokol_sistem_operasi.md) — Spesialisasi pemadatan materi berbasis kisi-kisi khusus Sistem Operasi (`KOM1313` / `KOM204`)

---

## Cara Menggunakan

1. **Buka di Obsidian:** Clone repository ini lalu buka folder root sebagai vault di [Obsidian](https://obsidian.md/) agar tautan internal (`[[#Heading]]`), gambar di `attachments/`, callout, dan diagram Mermaid tampil optimal.
2. **Latihan Soal Interaktif:** Buka file `*_Soal.html` pada folder `Soal/` atau file di `lessons/` langsung melalui browser web.
