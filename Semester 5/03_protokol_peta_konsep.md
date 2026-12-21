# Protokol 03: Peta Konsep Holistik (Mermaid Flowchart TD)

Modul protokol ini mengatur perancangan peta konsep visual terpadu pada akhir setiap dokumen catatan Markdown. Peta konsep ini berfungsi sebagai sintesis kognitif tingkat tinggi untuk memudahkan pemahaman struktur materi secara menyeluruh sebelum ujian.

---

## 1. Lokasi & Penempatan
Bagian ini diletakkan di **bagian paling akhir dari seluruh dokumen catatan**, di bawah heading tingkat 2:  
`##  Peta Konsep Holistik`

---

## 2. Batasan & Larangan Format (Strict Rules)
1. **Dilarang Format Mindmap Kata Tunggal:**  
   Dilarang keras menggunakan sintaks `mindmap` bawaan Mermaid yang hanya berisi kata tunggal tanpa penjelasan substansial (misalnya: hanya menuliskan cabang "Proses" $\rightarrow$ "PCB"). Format kata tunggal tidak memberikan nilai edukatif yang memadai untuk persiapan ujian.
2. **Dilarang Callout "Cara Membaca":**  
   Dilarang menambahkan callout atau teks naratif "Cara Membaca Peta Konsep". Diagram harus dirancang dengan alur yang cukup intuitif dan mandiri (*self-explanatory*) sehingga dapat dipahami langsung tanpa instruksi membaca terpisah.
3. **Wajib Menggunakan Format `flowchart TD` (Top-Down):**  
   Seluruh diagram wajib dideklarasikan dengan sintaks:
   ```mermaid
   flowchart TD
   ```

---

## 3. Arsitektur Struktur Node (Hierarki 3 Tingkat)

Diagram peta konsep wajib tersusun atas tiga tingkatan hierarki:

```text
Tingkat 1: Simpul Utama / Root (Judul Bab)
   └── Tingkat 2: Cabang Subbab Materi (B1, B2, B3, dst.)
          └── Tingkat 3: Kartu Konsep Berpenjelas / Leaf Nodes (2–3 kartu per subbab)
```

### Rincian Tiap Tingkatan:

1. **Simpul Utama (Root Node):**
   Mewakili topik sentral dari catatan pertemuan tersebut.
   ```mermaid
   Root["<b>Judul Bab / Modul Perkuliahan</b>"]
   ```

2. **Cabang Subbab (Subtopic Nodes):**
   Mewakili subbab-subbab pembahasan utama pada materi tersebut.
   ```mermaid
   B1["<b>1. Nama Subbab Pertama</b>"]
   B2["<b>2. Nama Subbab Kedua</b>"]
   ```

3. **Kartu Konsep Berpenjelas (Leaf Concept Cards):**
   Setiap cabang subbab **wajib memiliki 2–3 kotak konsep berpenjelas** yang memuat:
   - Judul konsep ditulis tebal (`<b>...</b>`).
   - Baris baru (`<br/>`) diikuti poin-poin ringkasan mekanisme teknis, definisi substantif, formula/parameter kunci, atau studi kasus representatif.

---

## 4. Contoh Sintaks Baku Mermaid

```mermaid
flowchart TD
    Root["<b>P1: Pengantar Sistem Operasi & Arsitektur Mesin</b>"]

    Root --> B1["<b>1. Peran & Definisi SO</b>"]
    Root --> B2["<b>2. Operasi Dual-Mode & Proteksi</b>"]
    Root --> B3["<b>3. Struktur & Manajemen Memori</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Resource Allocator</b><br/>- Mengelola alokasi CPU, memori, I/O<br/>- Menengahi konflik permintaan sumber daya secara adil"]
    B1 --> B1_2["<b>Control Program</b><br/>- Mengawasi eksekusi program pengguna<br/>- Mencegah error dan penggunaan sistem yang tidak sah"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Mekanisme Dual-Mode</b><br/>- User Mode: bit mode = 1, akses terbatas<br/>- Kernel Mode: bit mode = 0, akses hardware penuh<br/>- Berpindah via System Call atau Interrupt"]
    B2 --> B2_2["<b>Timer & Privileged Instructions</b><br/>- Instruksi kritis hanya boleh jalan di mode kernel<br/>- Timer interrupt hardware mencegah CPU terinfeksi infinite loop"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Multiprogramming vs Multitasking</b><br/>- Multiprogramming: Menjaga CPU tetap sibuk saat I/O wait<br/>- Multitasking (Time-Sharing): CPU beralih cepat antar tugas"]
```

---

## 5. Pedoman Tipografi & Keamanan Sintaks Mermaid
- **Hindari Karakter Khusus yang Merusak Parsing:** Jangan menggunakan tanda kutip ganda mentah (`"`) di dalam teks label node. Gunakan tag HTML `<b>...</b>` untuk cetak tebal dan `<br/>` untuk ganti baris.
- **Kepadatan Informasi yang Proporsional:** Pastikan setiap kartu konsep memuat 2–3 poin kunci yang padat makna, tidak terlalu pendek (jangan cuma 1 kata) dan tidak terlalu panjang (maksimal 3 baris per kartu agar visual diagram tetap rapi dan mudah dibaca di layar Obsidian).
- **Penyesuaian Sistem Operasi:** Untuk catatan Sistem Operasi, cabang subbab (`B1..Bn`) dan kartu konsep wajib dipetakan langsung ke butir *Cakupan materi* dan *Kemampuan yang diuji* pada kisi-kisi (lihat [`04_protokol_sistem_operasi.md`](file:///C:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/04_protokol_sistem_operasi.md)).
