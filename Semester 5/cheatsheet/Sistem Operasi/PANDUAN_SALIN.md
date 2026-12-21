# ✍️ PANDUAN MENYALIN CHEATSHEET TULIS TANGAN UTS SISTEM OPERASI (KOM1313)

Dokumen ini adalah panduan praktis untuk menyalin master cheatsheet ([cheatsheet_SO.pdf](file:///c:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/cheatsheet/Sistem%20Operasi/cheatsheet_SO.pdf) / [cheatsheet_SO.html](file:///c:/Users/adiap/Documents/Obsidian%20Vault/Semester%205/cheatsheet/Sistem%20Operasi/cheatsheet_SO.html)) ke **1 lembar kertas fisik** menggunakan tulisan tangan bertinta basah.

---

## ⚠️ Peringatan Kritis Aturan Ujian (Sanksi Nilai E)
Berdasarkan dokumen resmi **Kisi-kisi UTS KOM1313 Sistem Operasi**:
1. Ujian bersifat *open cheatsheet* **1 lembar kertas** berukuran Letter, A4, atau F4 yang **WAJIB DITULIS TANGAN dengan tinta basah** (pulpen/pena).
2. Hasil cetakan (*print-out*), fotokopi, tempelan stiker/kertas, atau cheatsheet digital pada gawai/smartphone **DILARANG KERAS**. Pelanggaran berakibat sanksi pembatalan nilai ujian (Nilai Akhir = **E**).
3. Master cheatsheet digital yang dihasilkan di repositori ini adalah **bahan rujukan/master salin**, bukan untuk dibawa langsung ke ruang ujian. Luangkan waktu sebelum ujian untuk menyalinnya ke kertas fisik A4 bolak-balik (Sisi A dan Sisi B).

---

## 📐 Peta Tata Letak Fisik Kertas (1 Lembar A4 Portrait Bolak-Balik)

Bagi lembar kertas Anda menjadi **2 kolom** pada masing-masing sisi (lebar kolom sekitar 90–93 mm, margin tepi 8–10 mm, celah tengah 4–5 mm).

### Sisi A (Halaman Depan: Konsep Arsitektur, Proses & Thread)
```text
┌────────────────────────────────────────────────────────────────────────┐
│ [HEADER UTAMA] CHEATSHEET UTS: SISTEM OPERASI (KOM1313)                │
│ [PETA MATERI] P1 s.d. P7 (1 baris ringkas)                             │
├───────────────────────────────────┬────────────────────────────────────┤
│ KOLOM KIRI (Sisi A)               │ KOLOM KANAN (Sisi A)               │
│                                   │                                    │
│ 1. Pengantar Sistem Operasi (P1)  │ 3. Manajemen Proses (P3)           │
│    • Peran SO & Dual-Mode         │    • Proses vs Program & Memori    │
│    • Privileged Instructions      │    • PCB & Context Switch          │
│    • Hardware Timer & Clock       │    • [DIAGRAM] 5 State Proses      │
│    • Multiprogramming vs Multi-   │    • Operasi fork(), exec(), wait()│
│      tasking                      │    • Pohon Proses 2ⁿ               │
│    • Boot Loader & Hypervisor     │    • Zombie vs Orphan              │
│                                   │    • IPC: Shared Memory vs Pipe    │
│ 2. Layanan & Struktur SO (P2)     │                                    │
│    • Layanan SO & System Call     │ 4. Thread & Konkurensi (P4)        │
│    • Alih Mode & Passing Param    │    • Definisi & Manfaat Thread     │
│    • Loader & DLL                 │    • Model Many-to-One / 1-to-1    │
│    • [TABEL] 4 Arsitektur Kernel  │    • Data vs Task Parallelism      │
│      (Monolitik, Layer, Micro,    │    • Konkurensi vs Paralelisme     │
│       LKM)                        │    • API Pthreads (create/join)    │
│    • Policy vs Mechanism          │    • Hukum Amdahl & Batas Asimtot  │
│                                   │    • Rumus Overhead Paralel/Serial │
└───────────────────────────────────┴────────────────────────────────────┘
```

### Sisi B (Halaman Belakang: Penjadwalan, Deadlock & Bank Hitungan)
```text
┌────────────────────────────────────────────────────────────────────────┐
│ [HEADER KECIL] SISI B: PENJADWALAN CPU, REAL-TIME, DEADLOCK & RUMUS    │
├───────────────────────────────────┬────────────────────────────────────┤
│ KOLOM KIRI (Sisi B)               │ KOLOM KANAN (Sisi B)               │
│                                   │                                    │
│ 5. Penjadwalan CPU (P5)           │ 7. Sinkronisasi & Deadlock (P7)    │
│    • [KOTAK] Konvensi Ujian CPU   │    • Race Condition & 3 Syarat CS  │
│    • Metrik Turnaround & Tunggu   │    • Mutex, Spinlock & Semaphore   │
│    • Prosedur FCFS (Convoy Effect)│    • Bounded Buffer & Philosophers │
│    • Prosedur SJF Non-Preemptive  │    • 4 Syarat Coffman & Prevention │
│    • Prosedur Round Robin (RR)    │    • Prevention vs Avoidance       │
│    • Evaluasi Kuantum q           │    • Aturan Graf RAG & Siklus      │
│    • Priority Inversion/Inherit.  │    • Algoritma Banker (Safety & Req│
│                                   │                                    │
│ 6. Penjadwalan Real-Time (P6)     │ 8. Rumus Cepat Ujian               │
│    • [KOTAK] Konvensi Real-Time   │    • [TABEL] 8 Baris Rumus Kunci   │
│    • Rate-Monotonic (RM Bound,    │                                    │
│      Prioritas Statis, Miss Rule) │ 9. Konsep Sering Tertukar (≠)      │
│    • Earliest-Deadline-First (EDF │    • 5 Pembeda Konsep Krusial      │
│      100% Bound, KPK Hyperperiod, │                                    │
│      Tie-Breaker, Idle "___")     │ 11. Ketelitian Format Jawaban UTS  │
│                                   │    • Aturan Titik Desimal (.)      │
│ 10. Contoh Kilat Hitungan         │    • Nama Fungsi Persis            │
│    • Amdahl, Overhead, RM, Fork   │    • Penanda Idle "___"            │
└───────────────────────────────────┴────────────────────────────────────┘
```

---

## 📊 Rincian Anggaran Karakter per Blok

| Sisi | Bagian / Blok Materi | Karakter (Teks) | Bobot Perkiraan |
| :---: | :--- | :---: | :---: |
| **A** | Header Utama & Peta Materi | ~250 | ~5% |
| **A** | 1. Pengantar Sistem Operasi (P1) | 867 | ~16% |
| **A** | 2. Layanan & Struktur Sistem Operasi (P2) | 1.219 | ~23% |
| **A** | 3. Manajemen Proses (P3) + Diagram State (300) | 1.678 | ~31% |
| **A** | 4. Thread, Konkurensi & Hukum Amdahl (P4) | 1.203 | ~23% |
| **A** | **Subtotal Sisi A** | **~5.217** | **100%** |
| **B** | Header Sisi B | ~80 | ~1,5% |
| **B** | 5. Penjadwalan CPU (P5) | 1.085 | ~20% |
| **B** | 6. Penjadwalan Real-Time: RM & EDF (P6) | 923 | ~17% |
| **B** | 10. Contoh Kilat Hitungan Terverifikasi | 433 | ~8% |
| **B** | 7. Sinkronisasi & Deadlock (P7) | 1.806 | ~33% |
| **B** | 8. Rumus Cepat Ujian (Tabel) | 548 | ~10% |
| **B** | 9. Konsep Sering Tertukar (≠) & 11. Format Jawaban | 981 | ~18% |
| **B** | **Subtotal Sisi B** | **~5.856** | **100%** |

*Catatan Keseimbangan*: Selisih kepadatan antar-sisi hanya **7,50%** (memenuhi batas toleransi $\le 15\%$).

---

## ✂️ Panduan Pemangkasan (*Pruning Strategy*) Jika Tulisan Tangan Anda Lebih Besar

Jika ukuran tulisan tangan Anda berkisar antara 2,5 mm hingga 3,5 mm sehingga ruang kertas fisik mulai menyempit, terapkan aturan prioritas pemangkasan berikut:

### 🔴 TIER 1: WAJIB SELAMAT (JANGAN DIPANGKAS APAPUN YANG TERJADI)
Bagian ini menyumbang **> 60% poin ujian** dan tidak boleh dihafal di luar kepala karena rawan selip rumus:
1. **Seluruh Kotak Konvensi Ujian**:
   - Kedatangan $t=0$, antrean awal $P_1, P_2, \dots$
   - SJF non-preemptive (burst terkecil duluan).
   - Round Robin (kuantum habis $\to$ belakang antrean).
   - RM: Periode pendek = prioritas tinggi; melewati deadline **tetap dijalankan sampai selesai**; isi tabel sampai instance 1 $P_2$ selesai.
   - EDF: Deadline terdekat duluan; jika deadline sama $\to$ **proses aktif dilanjutkan**; isi tabel sampai $\text{KPK}(p_1, p_2)$; CPU idle ditulis `"___"`.
2. **Rumus-Rumus Matematis**:
   - Amdahl: $\text{Speedup} \le 1 / (S + (1-S)/N)$ dan batas asimtot $1/S$.
   - Overhead Thread: Paralel $(T/n)+o$ vs Serial $(T/n)+(n \times o)$.
   - Batas Utilisasi RM: $U \le n(2^{1/n}-1)$ dan EDF: $U \le 1,0$.
   - Pohon Fork: $2^n$ proses total, $2^n - 1$ anak.
   - Banker: $\text{Need} = \text{Max} - \text{Allocation}$, urutan Safety check.
3. **Ketelitian Format**: Titik desimal (`.`), nama fungsi persis huruf kecil, tanda `"___"`.

### 🟡 TIER 2: BOLEH DIPADATKAN / DISINGKAT
Jika ruang kolom mulai mepet, ganti kalimat menjadi simbol:
- Gantilah kalimat *"menyebabkan peralihan mode bit dari satu ke nol"* menjadi simbol `mode bit 1 → 0`.
- Gantilah kalimat *"jika hasil bagi adalah lebih kecil atau sama dengan"* menjadi `≤`.
- Peringkas 4 pencegahan Coffman menjadi 4 kata kunci: *(1) shareable; (2) alokasi di awal; (3) paksa lepas; (4) nomor global naik.*

### 🟢 TIER 3: BOLEH DIBUANG PERTAMA KALI (JIKA TIDAK MUAT)
Jika kertas benar-benar penuh, buang bagian berikut tanpa merusak kemampuan menjawab soal hitungan/analisis:
1. Narasi panjang peran sistem operasi (*Resource Allocator* & *Control Program*) — cukup ingat fungsinya secara logika.
2. Contoh nama-nama system call per kategori (cukup ingat `fork`, `exec`, `wait`, `open`, `read`, `write`).
3. Blok **10. Contoh Kilat Hitungan** — jika Anda sudah menguasai langkah di lembar rumus utama, contoh angka dapat dihilangkan untuk menghemat ±430 karakter.
4. Pembeda arsitektur *Layered* pada tabel kernel SO (fokuskan hafalan pada *Monolitik*, *Microkernel*, dan *LKM*).

---

## 🎯 Tip Praktis Saat Menulis Cheatsheet di Kertas
1. **Gunakan Pulpen Ujung Jarum (0,28 mm atau 0,38 mm)**: Memungkinkan tulisan rapat, tajam, dan tidak meluber ke balik kertas.
2. **Gunakan Penggaris**: Buat garis pembatas kolom dan kotak judul dengan garis tegas (atau beri arsiran gelap tipis) agar mata Anda mudah melompat ke blok yang dicari saat ujian berlangsung cepat.
3. **Beri Penekanan Visual**: Gunakan huruf kapital atau garis bawah untuk kata kunci kritis (`NON-PREEMPTIVE`, `DEADLINE MISS TETAP JALAN`, `KPK`, `TITIK DESIMAL`).
