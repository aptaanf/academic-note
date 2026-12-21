# Protokol 02 — Bank Latihan Soal dan Evaluasi Ujian

Buat satu berkas HTML interaktif per bab. Salin persis **semua soal yang relevan** dari arsip soal UAS mata kuliah tersebut, mencakup **pilihan ganda, isian singkat, dan esai** sesuai jenis yang tersedia di arsip.

---

## 1. Lokasi, Penamaan, dan Integrasi ke Catatan

- Simpan berkas HTML di folder `[Nama Mata Kuliah]/Soal/` dalam folder semester aktif (mis. `Semester 5`, `Semester 6`, dst.). Buat folder `Soal/` bila belum tersedia.
- Gunakan nama `[Kode_Pertemuan]_[Nama_Bab]_Soal.html` yang selaras dengan nama catatan `[Kode_Pertemuan]_[Nama_Bab].md` di `[Nama Mata Kuliah]/Obsidian Notes/`. Contoh pasangan berkasnya adalah `AI/Obsidian Notes/K10_Bayesian_Network.md` dan `AI/Soal/K10_Bayesian_Network_Soal.html`, sehingga tautan relatif dari catatan ke bank soal selalu `../Soal/[Kode_Pertemuan]_[Nama_Bab]_Soal.html`.
- Tempatkan bagian `Latihan Soal Evaluasi Bab` setelah pembahasan materi dan sebelum `Peta Konsep Holistik`. Ringkas sumber dan jenis soal yang tersedia, lalu sematkan dan tautkan berkas HTML untuk dibuka di browser.

```markdown
## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Interaktif
> [Cantumkan sumber dan jenis soal yang tersedia.]

![[Kode_Pertemuan_Nama_Bab_Soal.html]]

> [!tip] Buka di Browser
> [Buka latihan soal evaluasi bab](../Soal/Kode_Pertemuan_Nama_Bab_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#Nama Subbab Terakhir|Sebelumnya ke Nama Subbab Terakhir]] · [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] · [[#Peta Konsep Holistik|Selanjutnya ke Peta Konsep Holistik]]

---
```

---

## 2. Pemilihan dan Penyalinan Soal dari Arsip

1. **Periksa arsip mata kuliah.** Baca arsip UAS yang tersedia di `[Nama Mata Kuliah]/Soal/` atau `[Nama Mata Kuliah]/Latsol/` dalam vault, serta di `C:\Users\adiap\Documents\Semester 5\UAS\[Nama Mata Kuliah atau Singkatan]\Soal\`. Periksa tabel, gambar, dan kode yang menjadi bagian soal, termasuk pada halaman hasil pindai.
2. **Salin soal yang sesuai dengan bab.** Ambil soal dari setiap jenis yang ditemukan. Jika arsip hanya memuat sebagian jenis, tampilkan jenis yang tersedia. Pertahankan nomor asli dan keutuhan setiap soal, termasuk subsoal a, b, c, dan seterusnya. Daftar soal dari satu arsip mengikuti urutan aslinya.
3. **Pertahankan isi dan format asli.** Salin redaksi, bahasa, instruksi pengerjaan, angka, rumus, tabel, potongan kode, dan gambar atau diagram yang dirujuk. Untuk pilihan ganda, pertahankan seluruh pilihan beserta label dan urutannya. Untuk isian singkat, pertahankan jumlah dan posisi bagian yang harus diisi. Gunakan elemen HTML yang sesuai untuk menyajikan isi tersebut.
4. **Cantumkan sumber per soal.** Tulis nama berkas arsip dan nomor asli. Sertakan nama bagian atau topik jika tercantum. Contohnya `UAS AI 2021.pdf · Bayesian Network · Soal No. 4`.
5. **Gunakan satu soal esai buatan hanya jika arsip belum memuat soal untuk bab tersebut.** Susun soal kasus, hitungan, atau desain setara UAS. Beri label `Soal buatan untuk evaluasi bab · Belum ada soal arsip yang sesuai`. Jika sudah ada soal arsip yang relevan, jenis soal yang tersedia menentukan isi berkas latihan.
   - **Pengecualian Sistem Operasi:** Karena arsip UAS Sistem Operasi belum tersedia, ikuti aturan pada [`04_protokol_sistem_operasi.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/04_protokol_sistem_operasi.md) untuk menyusun paket 6–10 soal latihan terarah berbasis kisi-kisi (mencakup pilihan ganda tunggal, multi-jawaban berpenalti, menjodohkan, *ordering*, dan isian angka tanpa satuan yang terverifikasi skrip Python).

---

## 3. Pengerjaan dan Pembahasan Interaktif

| Jenis soal | Kontrol jawaban | Kunci dan pembahasan |
|---|---|---|
| Pilihan ganda | Gunakan tombol radio untuk satu pilihan, atau kotak centang jika instruksi asli mengizinkan beberapa pilihan. | Tampilkan pilihan yang benar beserta alasan. |
| Isian singkat | Sediakan kolom jawaban pada setiap posisi isian sesuai naskah. | Tampilkan jawaban yang benar, bentuk ekuivalen yang diterima jika ada, dan langkah perhitungan bila relevan. |
| Esai | Gunakan `<textarea>` agar pengguna dapat menulis draf jawaban. | Tampilkan contoh jawaban, langkah penyelesaian, dan rubrik penilaian. |

Verifikasi kunci setiap soal. Sembunyikan kunci dan pembahasan saat halaman dibuka, lalu sediakan tombol untuk menampilkan atau menyembunyikannya. Untuk esai, gunakan label tombol **Tampilkan Kunci & Rubrik Pembahasan**.

---

## 4. Standar Teknis Berkas HTML (Wajib untuk Semua Bank Soal & Seterusnya)

1. **Berkas mandiri (*offline-first*).** Sematkan CSS dan JavaScript dalam HTML. Gunakan aset lokal (termasuk KaTeX di `../../assets/katex/`) atau sematkan SVG/gambar agar soal dapat digunakan tanpa koneksi internet di peramban maupun di Obsidian dengan `html-docs`.
2. **Tema Obsidian `Atom` (Gelap & Terang).** Seluruh berkas `*_Soal.html` **wajib** menyelaraskan tampilannya dengan tema Obsidian pengguna (`.obsidian/themes/Atom/theme.css`) memakai variabel `--obsidian-bg`, `--obsidian-text`, dan `--obsidian-border` beserta tombol alih tema di peramban:
   - **Mode Gelap (Atom One Dark):** latar `#272b34`, permukaan kartu `#20242b`, kotak pembahasan/kode `#1a1e24`, teks `#dcddde`, teks sekunder `#abb2bf`, batas `#424958`, aksen `#61afef` (hover `#70bdfc`), benar `#98c379`, salah `#e06c75`, peringatan/badge `#e5c07b`.
   - **Mode Terang (Atom One Light — WCAG AA):** latar `#fafafa`, permukaan kartu `#ffffff`, kotak pembahasan/kode `#eaeaeb`, teks `#383a42`, teks sekunder `#555864`, batas `#d0d2d6`, aksen `#0859ac` (hover `#074d94`), benar `#236927`, salah `#b52b22`, peringatan `#7a5200`.
   - **Gaya panel pembahasan & rumus:** gunakan *full border* bernuansa aksen (`color-mix`) dan latar berwarna halus pada `.solution` / `.feedback-box` / `.math-block` — **hindari** garis samping *side-tab* (`border-left: 3px/4px` atau `border-left-color` terpisah) pada kotak bersudut membulat. Gunakan `.katex { color: inherit; }` agar rumus mewarisi kontras elemen induknya.
   - **Aksesibilitas & responsivitas minimum:** gunakan `<main>`, `:focus-visible`, `@media (prefers-reduced-motion: reduce)`, target sentuh tombol/opsi ≥ 44px, `max-width: 70ch` pada prosa panjang, serta pastikan `placeholder` tidak membocorkan kunci jawaban.
3. **Identitas dan status pengerjaan.** Cantumkan mata kuliah (badge `.course`), kode pertemuan, judul bab, navigasi cepat berbentuk *pill* (`.quiz-nav a`), dan jumlah soal menurut jenis yang tersedia. Sediakan status *Belum Dijawab*, *Draf Tersimpan*, dan *Kunci Dibuka* per soal, serta tombol **Reset Jawaban**.
4. **Wajib format LaTeX (KaTeX lokal) pada pembahasan & notasi matematika.**
   - Muat aset lokal `../../assets/katex/katex.min.css`, `../../assets/katex/katex.min.js`, dan `../../assets/katex/auto-render.min.js`.
   - Gunakan delimiter `\(...\)` untuk matematika *inline* dan `\[...\]` / `$$...$$` untuk persamaan *display* (di dalam `.math-block`). Di dalam string JavaScript `renderMathInElement`, wajib tulis double-backslash `"\\("`, `"\\)"`, `"\\["`, `"\\]"` (bukan `"\("` yang dievaluasi menjadi kurung biasa). **Jangan** mengaktifkan delimiter `$` tunggal agar tanda mata uang seperti `$5` atau `$7,23` tidak salah terurai sebagai rumus.
   - Pastikan seluruh rumus, kompleksitas asimptotik ($\Theta, O, \Omega$), relasi rekurensi, matriks, himpunan, probabilitas, dan logika di dalam pembahasan (`.solution` / `.feedback-box`) ditulis dalam format **LaTeX** (di luar tag `<code>` dan `<pre>`), sedangkan potongan kode/pseudocode tetap berada di dalam `<pre><code>`.
   - Panggil `renderMath()` saat halaman dimuat dan secara malas (*lazy*) pada elemen pembahasan yang baru dibuka (dengan penanda `dataset.mathRendered`), hindari `MutationObserver` global pada `document.body`, lalu pastikan seluruh ekspresi LaTeX lolos kompilasi KaTeX tanpa galat.
5. **Tabel, kode, dan diagram.** Gunakan `<table>` (dalam `.table-wrap`) untuk data/matriks, `<pre><code>` untuk potongan kode/pseudocode, serta salinan gambar atau rekonstruksi SVG yang memanfaatkan variabel warna tema (`var(--obsidian-text)`, `var(--surface)`, `var(--accent)`).
