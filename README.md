<p align="center">
  <img src="./.github/assets/readme-banner.svg" alt="Academic Notes — Obsidian Vault Lintas Semester" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Obsidian-Vault-7C3AED?style=for-the-badge&logo=obsidian&logoColor=white&labelColor=20242b" alt="Obsidian Vault" />
  <img src="https://img.shields.io/badge/Markdown-Notes-0859ac?style=for-the-badge&logo=markdown&logoColor=white&labelColor=20242b" alt="Markdown Notes" />
  <img src="https://img.shields.io/badge/LaTeX-KaTeX%20%2F%20MathML-006694?style=for-the-badge&logo=latex&logoColor=white&labelColor=20242b" alt="LaTeX KaTeX MathML" />
  <img src="https://img.shields.io/badge/Mermaid-Diagrams-891e87?style=for-the-badge&logo=mermaid&logoColor=white&labelColor=20242b" alt="Mermaid Diagrams" />
  <img src="https://img.shields.io/badge/HTML5-Bank%20Soal-236927?style=for-the-badge&logo=html5&logoColor=white&labelColor=20242b" alt="HTML5 Bank Soal Interaktif" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Semester-4%20%26%205-006694?style=flat-square&labelColor=20242b" alt="Semester 4 dan 5" />
  <img src="https://img.shields.io/badge/Mata%20Kuliah-9-236927?style=flat-square&labelColor=20242b" alt="9 Mata Kuliah" />
  <img src="https://img.shields.io/badge/Catatan-62%20Markdown-0859ac?style=flat-square&labelColor=20242b" alt="62 Catatan Markdown" />
  <img src="https://img.shields.io/badge/Bank%20Soal-24%20HTML%20Interaktif-9a6700?style=flat-square&labelColor=20242b" alt="24 Bank Soal HTML Interaktif" />
  <a href="https://github.com/aptaanf/academic-note/commits">
    <img src="https://img.shields.io/github/last-commit/aptaanf/academic-note?style=flat-square&label=Last%20Commit&color=891e87&labelColor=20242b" alt="Last Commit" />
  </a>
  <img src="https://img.shields.io/github/repo-size/aptaanf/academic-note?style=flat-square&label=Repo%20Size&color=0859ac&labelColor=20242b" alt="Repository Size" />
</p>

<p align="center">
  Kumpulan catatan perkuliahan lintas semester berbasis <strong>Obsidian (Markdown)</strong> lengkap dengan rumus LaTeX, diagram Mermaid, aset visual, <em>cheatsheet</em>, serta <strong>bank soal evaluasi interaktif HTML</strong> (<em>offline-first</em> dengan tema <strong>Obsidian Atom</strong> dan <strong>KaTeX lokal</strong>).
</p>

---

## Arsitektur & Alur Kerja

<p align="center">
  <img src="./.github/assets/vault-architecture.svg" alt="Arsitektur dan Alur Kerja Repositori Academic Notes" width="100%" />
</p>

---

## Struktur Repositori

Setiap folder mata kuliah dipisahkan rapi menjadi:
- **`Obsidian Notes/`** — catatan Markdown Obsidian (`.md`)
- **`Materi/`** — slide & modul sumber kuliah (PDF/PPTX)
- **`Soal/`** — bank soal interaktif HTML (`*_Soal.html`) & arsip UAS

```text
academic-note/
├── Semester 4/          # Catatan persiapan UAS Semester 4 (masing-masing di Obsidian Notes/)
├── Semester 5/          # Catatan inti (Obsidian Notes/), cheatsheet, protokol, & 24 bank soal HTML
├── .gitignore           # Mengecualikan .obsidian/, cache lokal, & folder non-akademik
└── README.md
```

---

## Ringkasan Isi per Semester

### `Semester 4/`
Catatan ringkas dan *cheatsheet* persiapan UAS:
- **`MetKuan_UAS/`** — Metode Kuantitatif (`Catatan.md`)
- **`OAK_UAS/`** — Organisasi dan Arsitektur Komputer (`OAK_UAS.md.md`)
- **`Pemrog_UAS/`** — Pemrograman (`Pemrog.md`, `Cheatsheet.md`)
- **`StrukDat_UAS/`** — Struktur Data (`Catetan.md`)

### `Semester 5/`
Catatan terstruktur per pertemuan, materi rujukan, *cheatsheet*, dan **24 berkas bank soal interaktif (`*_Soal.html`)**:

| Mata Kuliah | Direktori | Cakupan Utama | Bank Soal HTML |
|---|---|---|---|
| **Kecerdasan Buatan (AI)** | `Semester 5/AI/` & `Sesi UTS AI/` | `K8`–`K13` (*Inference*, *Naive Bayes*, *Bayesian Network*, *Learning from Observation*, *Neural Network*, *Deep Learning*) + `Cheatsheet_UAS_AI.md` | 6 berkas (`AI/Soal/`) |
| **Analisis Algoritme** | `Semester 5/Analgor/` | `Sesi UTS_Analgor.md` & `K8`–`K13` (*Divide & Conquer*, *Dynamic Programming*, *Greedy*, *Backtracking*, *Algoritme Graf*, *P/NP & Reduksi Polinomial*) | 6 berkas (`Analgor/Soal/`) |
| **Komunikasi Data & Jaringan Komputer** | `Semester 5/KDJK/` | `SKS/` (`P1`–`P7`, rumus, cheatsheet) & `Materi/` (`K9`–`K14`, `Cheatsheet-UAS-KDJK.pdf`) | — |
| **Sistem Informasi** | `Semester 5/Sistem Informasi/` | `K1–K7` dan `K8`–`K12`, `K14` | 5 berkas (`Sistem Informasi/Soal/`) |
| **Sistem Operasi** | `Semester 5/Sistem Operasi/` | `SKS/` (`Bab 1`–`Bab 7`), `K8`–`K14` (*Memori Utama*, *Memori Virtual*, *Mass Storage*, *File System*, *Keamanan*, *Virtual Machine*), & `Cheatsheet_Sistem_Operasi_K8-K14` | 7 berkas (`Sistem Operasi/Soal/`) |

Direktori pendukung di dalam `Semester 5/`:
- **`assets/` & `attachments/`** — Bundel KaTeX lokal (`assets/katex/`), stylesheet, dan aset gambar/diagram catatan.
- **`cheatsheet/`**, **`lessons/`**, **`reference/`**, **`learning-records/`** — Lembar ringkasan, modul belajar HTML, dan referensi tambahan.

---

## Protokol Standar Vault

Standar penulisan catatan dan bank soal tersimpan di `Semester 5/`:
1. [`00_index_alur_kerja.md`](./Semester%205/00_index_alur_kerja.md) — Indeks alur kerja modular.
2. [`01_protokol_catatan_inti.md`](./Semester%205/01_protokol_catatan_inti.md) — Standar struktur Markdown, frontmatter YAML, navigasi/TOC, LaTeX, dan analisis visual.
3. [`02_protokol_bank_soal.md`](./Semester%205/02_protokol_bank_soal.md) — Standar bank soal HTML interaktif (tema **Obsidian Atom** gelap/terang + **KaTeX lokal** `\(...\)` & `\[...\]`).
4. [`03_protokol_peta_konsep.md`](./Semester%205/03_protokol_peta_konsep.md) — Standar peta konsep Mermaid.
5. [`04_protokol_sistem_operasi.md`](./Semester%205/04_protokol_sistem_operasi.md) — Pemadatan materi berbasis kisi-kisi Sistem Operasi.

---

## Cara Menggunakan

1. **Buka di Obsidian:** Clone repositori ini lalu buka direktori root sebagai vault di [Obsidian](https://obsidian.md/) agar wikilink (`[[...]]`), callout, diagram Mermaid, dan transklusi gambar berjalan penuh.
2. **Latihan Soal Interaktif (Offline):** Buka berkas `*_Soal.html` langsung di Obsidian (dengan plugin `html-docs`) atau di browser web. Seluruh rumus LaTeX dirender secara lokal melalui `Semester 5/assets/katex/`.
3. **Menambah Semester Baru:** Cukup buat folder baru di root (mis. `Semester 6/`) — seluruh catatan di dalamnya akan otomatis ikut terlacak oleh Git / *Obsidian Git*.
