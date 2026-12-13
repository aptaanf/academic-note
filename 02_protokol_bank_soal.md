# Protokol 02: Bank Latihan Soal & Evaluasi Ujian (1 Bab = 1 Soal Esai Interaktif)

Modul protokol ini mengatur penyajian latihan evaluasi ujian dalam bentuk **berkas HTML interaktif terpisah untuk setiap bab** (`[Kode_Pertemuan]_[Nama_Bab]_Soal.html`) dengan ketentuan **1 bab hanya berisi tepat 1 (satu) soal esai saja**, yang disalin langsung (**copy-paste persis**) dari **arsip soal UAS** milik mata kuliah bersangkutan apabila tersedia.

---

## 1. Lokasi Output, Penamaan File, & Integrasi ke Catatan

1. **Direktori Output File HTML Soal:**  
   `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\[Nama Mata Kuliah]\Soal\`  
   *(Jika folder `Soal\` pada mata kuliah tersebut belum ada, buat folder `Soal\` secara otomatis agar struktur antar-mata kuliah seragam.)*
2. **Konvensi Penamaan File HTML:**  
   `[Kode_Pertemuan]_[Nama_Bab]_Soal.html`  
   *(Harus selaras dengan nama berkas catatan Markdown `[Kode_Pertemuan]_[Nama_Bab].md`.)*  
   *Contoh:*  
   - Catatan: `AI\Materi\K10_Bayesian_Network.md`  
   - HTML Soal: `AI\Soal\K10_Bayesian_Network_Soal.html`
3. **Penempatan di Dalam Catatan Markdown (`.md`):**  
   Di dalam berkas catatan `.md`, bagian evaluasi diletakkan setelah seluruh subbab pembahasan materi dan tepat sebelum *Peta Konsep Holistik*, di bawah heading tingkat 2:  
   `## Latihan Soal Evaluasi Bab`

   Isi bagian ini di berkas `.md` tidak menuliskan soal panjang secara inline, melainkan memuat ringkasan sumber soal serta transklusi dan tautan menuju berkas HTML terpisah bab tersebut:
   ```markdown
   ## Latihan Soal Evaluasi Bab

   > [!info] Bank Soal Esai Interaktif (1 Bab = 1 Soal Esai)
   > Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi 1 soal esai (salinan langsung dari arsip soal UAS apabila tersedia untuk bab terkait).

   ![[Kode_Pertemuan_Nama_Bab_Soal.html]]

   > [!tip] Buka di Browser
   > Untuk tampilan layar penuh, buka berkas [`Kode_Pertemuan_Nama_Bab_Soal.html`](../Soal/Kode_Pertemuan_Nama_Bab_Soal.html).

   > [!navigasi] Navigasi Subbab
   > [[#Nama Subbab Terakhir|Sebelumnya: Nama Subbab Terakhir]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

   ---
   ```

---

## 2. Prinsip Salin-Tempel dari Arsip Soal UAS (1 Bab = 1 Soal Esai)

1. **Rujukan Folder Soal & Arsip UAS Lokal Mata Kuliah:**  
   Sebelum menyusun HTML soal, agen **wajib** memeriksa dan membaca seluruh arsip soal UAS/ujian yang tersedia pada lokasi berikut:  
   - `C:\Users\adiap\Documents\Obsidian Vault\Semester 5\[Nama Mata Kuliah]\Soal\` *(atau folder `Latsol\` jika ada)*  
   - `C:\Users\adiap\Documents\Semester 5\UAS\[Nama Mata Kuliah atau Singkatan]\Soal\` *(misalnya `UAS\AI\Soal\UAS AI 2021.pdf`)*  
   *(Ekstrak teks/baca langsung apabila berkas rujukan berformat `.pdf` atau `.docx`, termasuk gambar/diagram/tabel di dalamnya.)*
2. **Aturan Ketat 1 Bab = 1 Soal Esai Saja:**
   - Setiap berkas `[Kode_Pertemuan]_[Nama_Bab]_Soal.html` **wajib hanya berisi tepat 1 (satu) soal esai** untuk bab/pertemuan tersebut.
   - **Dilarang** memasukkan lebih dari 1 nomor soal, dan **dilarang** menggunakan format Pilihan Ganda (A–E), Benar/Salah, atau Isian Singkat terpisah.
   - Apabila di dalam berkas arsip UAS terdapat lebih dari satu nomor soal pada topik/bab yang sama (misalnya pada bagian topik tersebut terdapat Soal 1 konseptual dan Soal 2 kasus/hitungan), **pilih tepat 1 (satu) soal esai yang paling utuh dan representatif** (prioritaskan soal analisis/hitungan/pembuktian beranak a, b, c, d yang masih merupakan satu kesatuan nomor soal).
3. **Salin-Tempel Persis (*Exact Copy-Paste*, Tanpa Variasi):**  
   - Jika soal UAS untuk bab tersebut tersedia di arsip, agen **wajib menyalin langsung (*copy-paste* persis)** redaksi pertanyaan, sub-pertanyaan (a, b, c, dst. bila bagian dari satu nomor soal yang dipilih), data angka/tabel, gambar/diagram (disematkan atau direkonstruksi persis), potongan kode, dan bahasa asli soalnya.
   - **Dilarang membuat variasi soal, mengubah angka, memparafrasekan ulang pertanyaan, atau mengarang soal baru** selama soal UAS untuk bab tersebut tersedia di arsip.
4. **Penyusunan Kunci Jawaban & Pembahasan:**  
   Meskipun teks soal disalin persis tanpa variasi, agen tetap **wajib melengkapi soal esai tersebut dengan kunci jawaban yang terverifikasi, langkah pengerjaan bertahap, serta rubrik/pembahasan ringkas** di kotak umpan balik HTML.
5. **Penandaan Sumber & Fallback Jika Arsip Soal UAS Kosong:**  
   - Soal pada HTML wajib mencantumkan label sumber asli berkas, bagian topik, dan nomor soalnya (contoh: `Sumber: UAS AI 2021.pdf • Bagian BAYESIAN NETWORK • Soal No. 4`).
   - **Hanya apabila** arsip soal UAS tidak memiliki soal sama sekali untuk bab terkait (atau soal UAS untuk bab tersebut belum tersedia), agen menyusun **1 (satu) soal esai** evaluasi kasus/hitungan/desain setara UAS dan mencantumkan label `Sumber: Standar Evaluasi Bab — 1 Soal Esai (Arsip Soal UAS Belum Tersedia)`.

---

## 3. Struktur Soal pada HTML

1. **Jika Arsip Soal UAS Tersedia (Mode Salin-Tempel):**
   - Jumlah dan format soal tetap **1 Soal Esai** (satu nomor soal utuh beserta sub-poin a, b, c, dst. jika memang satu kesatuan nomor di naskah UAS).
   - Bahasa teks soal dipertahankan persis seperti pada arsip UAS asli, sementara label antarmuka dan pembahasan menggunakan bahasa Indonesia yang jelas.
2. **Jika Arsip Soal UAS Belum Tersedia (Mode Fallback):**
   - Buat tepat **1 Soal Esai** komprehensif yang menguji pemahaman konsep inti sekaligus analisis kasus atau perhitungan/tracing dari bab terkait (dilengkapi kunci jawaban dan rubrik pembahasan).

---

## 4. Standar Teknis & UI File HTML Interaktif

Setiap berkas `[Kode_Pertemuan]_[Nama_Bab]_Soal.html` wajib memenuhi spesifikasi berikut:

1. **Mandiri (*Self-Contained*):**  
   Seluruh `<style>` CSS dan `<script>` JavaScript harus tertanam langsung di dalam satu berkas `.html` (tanpa bergantung pada internet/CDN) agar dapat dirender langsung di dalam Obsidian (`html-docs`) maupun dibuka di peramban web.
2. **Dukungan Tema Visual:**  
   Menyediakan palet tema gelap/terang yang kompatibel dengan Obsidian (`--obsidian-bg`, `--obsidian-text`, `--obsidian-border` dengan nilai fallback rapi) beserta tombol alih tema (*theme toggle*) jika dibuka di browser.
3. **Header & Status Pengerjaan:**  
   - Header memuat identitas mata kuliah, kode pertemuan, judul bab, label sumber arsip UAS (atau label fallback), dan penanda **1 Soal Esai**.
   - Menyediakan indikator status pengerjaan sederhana (*Belum Dijawab* / *Draf Tersimpan* / *Kunci Dibuka*) serta tombol **Reset Jawaban** (tidak memerlukan bilah skor pilihan ganda `X / N` maupun tab filter banyak soal).
4. **Mekanisme Pengerjaan & Kunci Pembahasan Esai:**  
   - Menyediakan area `<textarea>` yang memadai untuk menulis draf jawaban esai mandiri pengguna.
   - Menyediakan tombol **"Tampilkan Kunci & Rubrik Pembahasan"** (tersembunyi secara *default*, dapat dibuka/tutup untuk menguji diri sendiri terlebih dahulu).
   - Kotak pembahasan menampilkan jawaban terverifikasi, langkah penyelesaian matematis/logis bertahap, serta poin rubrik penilaian.
5. **Keterbacaan Tabel, Diagram, Rumus, & Kode:**  
   - Gunakan elemen `<table>` HTML yang bersih apabila soal UAS memuat tabel data, `<pre><code>` untuk potongan kode/pseudocode, serta salinan gambar/diagram/SVG apabila soal UAS merujuk pada gambar (misalnya graf Bayesian Network).
   - Tulis rumus matematis secara bersih menggunakan pemformatan HTML (`<sup>`, `<sub>`, simbol Unicode matematika) atau muat skrip KaTeX lokal (`../../assets/katex/`) dengan fallback teks yang tetap terbaca apabila dirender dalam kontainer terisolasi.
