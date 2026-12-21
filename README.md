# Academic Notes

Kumpulan catatan perkuliahan lintas semester berbasis **Obsidian (Markdown)** lengkap dengan rumus LaTeX, diagram Mermaid, aset visual, *cheatsheet*, serta **bank soal evaluasi interaktif HTML** (*offline-first* dengan tema **Obsidian Atom** dan **KaTeX lokal**).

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
