---
title: "Bab 6: Penjadwalan Sistem Real-Time (SKS)"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

> [!info] Peta Kilat
> Bab 6 membedah algoritma penjadwalan khusus untuk **Sistem Waktu Nyata (*Real-Time Systems*)**. Perhatian utama berpusat pada pemenuhan tenggat waktu (*deadline*) dari tugas-tugas periodik $(p, t)$. Dua algoritma kanonikal yang diuji adalah **Rate-Monotonic Scheduling (RMS)** dengan prioritas statis dan batas utilisasi $U \le n(2^{1/n}-1)$, serta **Earliest-Deadline-First (EDF)** dengan prioritas dinamis hingga $100\%$ utilisasi. Kisi-kisi UTS menuntut penguasaan penyusunan timeline eksekusi, identifikasi *deadline miss*, dan pemodelan segmen waktu hingga KPK periode.

---

## 🟢 1 & 2. Penjadwalan Multi-Processor dan Thread (PCS vs SCS)

> [!abstract] Inti (TL;DR)
> Penjadwalan prosesor jamak (*multi-processor*) menyeimbangkan antrean per-core vs antrean bersama, afinitas prosesor (*Processor Affinity*: Soft vs Hard agar cache tetap hangat), migrasi beban (*Load Balancing*: Push vs Pull), serta NUMA (*Non-Uniform Memory Access*). Pada level thread, Pthreads membedakan Process-Contention Scope (PCS: kompetisi antar-thread dalam satu proses) dan System-Contention Scope (SCS: kompetisi langsung dengan seluruh thread di sistem).

Detail lengkap: [[Sistem Operasi#1. Penjadwalan Proses pada Multiple-Processor (Multi-Processor Scheduling)|baca versi asli]]

---

## 🔴 3. Penjadwalan Proses pada Sistem Real-Time (Real-Time Scheduling)

> [!abstract] Inti (TL;DR)
> Sistem waktu nyata keras (*Hard Real-Time*) mewajibkan tugas selesai sebelum tenggat waktu (*deadline*). Pada tugas periodik dengan periode $p$ dan waktu eksekusi $t$, **Rate-Monotonic (RM)** menetapkan prioritas statis (periode lebih pendek = prioritas lebih tinggi), sedangkan **Earliest-Deadline-First (EDF)** menetapkan prioritas dinamis (deadline terdekat dieksekusi lebih dulu).

> [!note] 🎯 Yang Diuji
> Menghitung utilisasi CPU real-time, menguji batas utilisasi (*utilization bound*), menyusun timeline dua proses periodik untuk RM dan EDF, serta mencatat waktu *deadline miss*.

### Karakteristik Sistem Real-Time
- **Soft Real-Time:** Memberikan prioritas tertinggi bagi proses kritis, tetapi tidak memberikan jaminan mutlak kapan proses akan selesai dieksekusi.
- **Hard Real-Time:** Tugas mutlak wajib diselesaikan sebelum batas tenggat waktunya (*deadline*). Keterlambatan sekecil apa pun dianggap sebagai **kegagalan sistem total (*total system failure*)**.
- **Model Tugas Periodik:**
  - Tiap proses periodik memiliki:
    - Periode pengulangan: $p$
    - Waktu komputasi / eksekusi CPU: $t$ ($t \le p$)
    - Batas waktu / tenggat: $d$ (pada silabus ini, $d = p$, yaitu akhir periodenya).
  - Laju kedatangan proses: $\frac{1}{p}$.
  - Utilisasi CPU oleh satu proses: $U_i = \frac{t_i}{p_i}$.
  - Total Utilisasi CPU: $U = \sum_{i=1}^{n} \frac{t_i}{p_i}$.
  - **Syarat Mutlak Kelayakan:** $U \le 1.0$ ($100\%$). Jika $U > 1.0$, sistem pasti tidak mungkin dijadwalkan oleh algoritma apa pun (*infeasible*)!

---

### 1. Rate-Monotonic Scheduling (RMS)
- **Prinsip Dasar:**
  - **Prioritas Statis**: Prioritas ditentukan berdasarkan laju periode. **Periode lebih pendek ($p$ kecil) = Prioritas Lebih Tinggi**!
  - Bersifat **Preemptive**: Jika proses berperiode pendek tiba saat proses berperiode panjang sedang berjalan, proses yang sedang berjalan langsung dipotong (*preempted*).
  - Jika sebuah proses melewati tenggat waktunya (*deadline miss*), konvensi ujian menetapkan proses tersebut **tetap dilanjutkan dieksekusi sampai tuntas**.

> [!important] Rumus Batas Utilisasi Liu & Layland (*Utilization Bound*)
> Sekumpulan $n$ proses periodik dijamin pasti dapat dijadwalkan (*guaranteed schedulable*) menggunakan Rate-Monotonic jika memenuhi:
> $$U = \sum_{i=1}^{n} \frac{t_i}{p_i} \le n \left(2^{1/n} - 1\right)$$
> 
> Nilai batas untuk berbagai jumlah proses:
> - Untuk $n = 1$: $U \le 1.0 = \mathbf{100\%}$
> - Untuk $n = 2$: $U \le 2(\sqrt{2} - 1) = 2(0.4142) \approx \mathbf{82.84\%}$ ($0.828$)
> - Untuk $n = 3$: $U \le 3(2^{1/3} - 1) \approx \mathbf{77.98\%}$ ($0.780$)
> - Untuk $n \to \infty$: $U \to \ln(2) \approx \mathbf{69.3\%}$ ($0.693$)
> 
> **Kaidah Pengambilan Keputusan Evaluasi RMS:**
> 1. Jika $U \le n(2^{1/n} - 1) \implies$ **Pasti Layak / Sukses 100% (*Guaranteed Schedulable*)**.
> 2. Jika $n(2^{1/n} - 1) < U \le 1.0 \implies$ **Mungkin Layak, Mungkin Tidak** (harus digambar timeline-nya!).
> 3. Jika $U > 1.0 \implies$ **Pasti Gagal / Tidak Layak (*Infeasible*)**.

---

### Konvensi Soal Hitungan Real-Time (Wajib Diikuti)
1. Setiap proses periodik memiliki periode $p$ dan waktu eksekusi $t$.
2. **Deadline setiap instance adalah akhir periodenya**.
3. **Instance pertama semua proses tiba pada waktu $t = 0$**.
4. **RM:** Prioritas statis (periode lebih pendek = prioritas lebih tinggi), preemptive. Proses yang melewati deadline tetap dijalankan sampai selesai.
   - **Tabel RM:** Diisi sampai **instance pertama $P_2$ selesai**, lalu catat **waktu saat $P_2$ melewati deadline** dan **waktu saat $P_2$ selesai**.
5. **EDF:** Deadline terdekat dijalankan lebih dulu. **Bila deadline sama, proses yang sedang berjalan dilanjutkan**.
   - **Tabel EDF:** Diisi sampai pola berulang, yaitu pada **Kelipatan Persekutuan Terkecil (KPK / LCM) kedua periode**.
   - Format tabel: tiap baris berisi waktu awal segmen (`tawal`) dan proses yang berjalan (`P1`, `P2`, atau `"___"` jika CPU idle).

---

> [!example] Prosedur Trace Timeline: Kasus Kegagalan Tenggat Waktu pada RM
> Diketahui dua proses:
> - $P_1$: $p_1 = 50$, $t_1 = 25$ (Periode pendek $\implies$ Prioritas Tinggi)
> - $P_2$: $p_2 = 80$, $t_2 = 35$ (Periode panjang $\implies$ Prioritas Rendah)
> 
> **Uji Utilisasi:**
> $$U = \frac{25}{50} + \frac{35}{80} = 0.50 + 0.4375 = \mathbf{0.9375}\quad (93.75\%)$$
> Batas atas untuk $n = 2$ adalah $82.84\%$. Karena $0.9375 > 0.8284$, RM tidak menjamin keberhasilan. Mari trace!
> 
> **Langkah Penelusuran RM:**
> 1. Pada $t = 0$: $P_1$ (instans 1) dan $P_2$ (instans 1) tiba. Karena $p_1 < p_2$, $P_1$ berprioritas lebih tinggi.
>    - $t = 0$ s.d. $25$: $P_1$ berjalan dan selesai tuntas pada $t = 25$.
> 2. Pada $t = 25$: $P_2$ mulai berjalan. $P_2$ membutuhkan 35 unit waktu.
>    - $t = 25$ s.d. $50$: $P_2$ berhasil mengeksekusi 25 unit waktu (sisa kebutuhan $P_2 = 10$).
> 3. Pada $t = 50$: $P_1$ instans 2 tiba (deadline 100)! Karena $P_1$ berprioritas lebih tinggi, $P_1$ **merebut CPU (*preempt*) dari $P_2$**.
>    - $t = 50$ s.d. $75$: $P_1$ berjalan dan selesai pada $t = 75$.
> 4. Pada $t = 75$: $P_2$ melanjutkan eksekusi sisa 10 unitnya.
>    - **Pada $t = 80$**: Tenggat waktu instans 1 $P_2$ habis ($d_2 = 80$), padahal $P_2$ baru menyelesaikan 30 unit! Terjadi **Deadline Miss pada $t = 80$**!
>    - Sesuai aturan, $P_2$ tetap berjalan hingga sisa 5 unitnya tuntas pada **$t = 85$**.
> 
> **Tabel Jawaban RM:**
> 
> | tawal | Proses | Catatan |
> | :---: | :---: | :--- |
> | 0 | P1 | $P_1$ instans 1 dieksekusi |
> | 25 | P2 | $P_2$ instans 1 dieksekusi |
> | 50 | P1 | $P_1$ instans 2 merebut CPU |
> | 75 | P2 | $P_2$ instans 1 melanjutkan eksekusi |
> 
> - **Waktu saat $P_2$ melewati deadline (*deadline miss*):** `80`
> - **Waktu saat instance pertama $P_2$ selesai:** `85`

---

### 2. Earliest-Deadline-First Scheduling (EDF)
- **Prinsip Dasar:**
  - **Prioritas Dinamis**: Prioritas dihitung ulang setiap saat berdasarkan kedekatan tenggat waktu. **Proses dengan deadline terdekat mendapat prioritas tertinggi**.
  - Mampu memanfaatkan utilisasi CPU secara teoretis hingga **$100\%$ ($U \le 1.0$)**. Selama total utilisasi $U \le 1.0$, EDF dijamin sukses menjadwalkan seluruh proses tanpa pernah mengalami deadline miss!

> [!example] Prosedur Trace Timeline: Keberhasilan EDF pada Kasus yang Sama
> Kasus: $P_1(p=50, t=25)$ dan $P_2(p=80, t=35)$. Utilisasi $U = 0.9375 \le 1.0 \implies$ **Dijamin Berhasil pada EDF**!
> Pola berulang pada KPK periode: $\text{KPK}(50, 80) = \mathbf{400}$.
> 
> **Langkah Penelusuran Awal EDF:**
> 1. Pada $t = 0$: $P_1$ deadline 50; $P_2$ deadline 80 $\implies P_1$ berjalan ($t = 0$ s.d. $25$).
> 2. Pada $t = 25$: $P_2$ berjalan ($t = 25$ s.d. $50$).
> 3. Pada $t = 50$: $P_1$ instans 2 tiba dengan deadline $50 + 50 = \mathbf{100}$. Sedangkan $P_2$ yang sedang berjalan memiliki deadline $\mathbf{80}$! Karena $80 < 100$, **deadline $P_2$ lebih dekat daripada $P_1$!** $P_2$ **TIDAK DI-PREEMPT**, melainkan melanjutkan eksekusinya sampai tuntas pada $t = 60$!
> 4. Pada $t = 60$: $P_1$ berjalan hingga $t = 85$.
> 5. Hasil: Seluruh proses memenuhi tenggat waktu tanpa ada satupun *deadline miss*!
> 
> **Tabel Segmen Eksekusi EDF (Hingga KPK 400):**
> 
> | tawal | Proses | tawal | Proses | tawal | Proses |
> | :---: | :---: | :---: | :---: | :---: | :---: |
> | 0 | P1 | 125 | P2 | 250 | P1 |
> | 25 | P2 | 145 | ___ | 275 | P2 |
> | 60 | P1 | 150 | P1 | 300 | P1 |
> | 85 | P2 | 175 | P2 | 325 | P2 |
> | 100 | P1 | 210 | P1 | 360 | P1 |
> | | | 235 | ___ | 385 | ___ |
> | | | 240 | P2 | | |

---

### Tabel Komparasi Puncak: RM vs EDF

| Kriteria Komparasi | Rate-Monotonic Scheduling (RMS) | Earliest-Deadline-First (EDF) |
| :--- | :--- | :--- |
| **Penetapan Prioritas** | **Statis** (dihitung sekali berdasarkan panjang periode $p$) | **Dinamis** (berubah setiap saat mengikuti sisa waktu menuju deadline) |
| **Aturan Penentuan** | Periode lebih pendek = prioritas lebih tinggi | Deadline terdekat = prioritas tertinggi |
| **Batas Utilisasi Maksimum** | Terbatas oleh formula $n(2^{1/n}-1)$ ($\approx 82.8\%$ untuk 2 proses, $\approx 69.3\%$ untuk banyak proses) | **Maksimum teoritis $100\%$ ($U \le 1.0$)** |
| **Kompleksitas & Overhead** | **Sangat rendah**, sederhana, mudah diimplementasikan pada perangkat keras RTOS murah | Lebih tinggi, membutuhkan pelacakan deadline dinamis di setiap event |

> [!question]- Cek Pemahaman (tutup catatan dulu!)
> 1. Dua buah proses periodik memiliki data: $P_1 (p_1 = 20, t_1 = 5)$ dan $P_2 (p_2 = 50, t_2 = 20)$. Berapakah total utilisasi CPU sistem tersebut, dan apakah dijamin dapat dijadwalkan dengan Rate-Monotonic?
>    A. $U = 0.65$; dijamin dapat dijadwalkan karena $\le 0.828$  
>    B. $U = 0.90$; tidak dapat dijadwalkan karena $> 0.828$  
>    C. $U = 0.45$; dijamin dapat dijadwalkan  
>    D. $U = 1.25$; sistem pasti overload  
> 2. Isian (format desimal dengan titik): Batas utilisasi teoretis maksimum Liu & Layland untuk algoritma Rate-Monotonic dengan 2 proses adalah `__________`.
> 3. Tentukan algoritma yang paling tepat:
>    - Suatu sistem real-time memiliki total utilisasi CPU sebesar $95\%$ ($U = 0.95$). Algoritma yang dijamin mampu menjadwalkan sistem tersebut tanpa deadline miss adalah `__________`.
> > [!success]- Jawaban
> > 1. **A** ($U = 5/20 + 20/50 = 0.25 + 0.40 = 0.65$. Nilai $0.65 \le 0.828$, sehingga dijamin sukses pada RM).
> > 2. **0.828** (atau **0.83**)
> > 3. **EDF** (atau **Earliest-Deadline-First**, karena batas utilisasi EDF mencapai 1.0 atau 100%).

Detail lengkap: [[Sistem Operasi#3. Penjadwalan Proses pada Sistem Real-Time (Real-Time CPU Scheduling)|baca versi asli]]

---

## ⚪ 4. Konteks Implementasi Kernel Nyata

> [!abstract] Inti (TL;DR)
> Linux menggunakan CFS (*Completely Fair Scheduler*) berbasis pohon Red-Black Tree dengan metrik waktu eksekusi virtual (*vruntime*). Windows menggunakan 32 tingkat prioritas interaktif. Teori Antrean dirumuskan melalui Hukum Little: $L = \lambda \times W$ (jumlah proses di antrean sebanding laju kedatangan dikali waktu tunggu).

Detail lengkap: [[Sistem Operasi#4. Contoh Penerapan pada Beberapa Sistem Operasi & Evaluasi Lanjutan|baca versi asli]]

---

## ⚡ Kuis Kilat Akhir Bab

> [!question]- Soal 1 (Pilihan Ganda - Prioritas Rate-Monotonic)
> Pada algoritma penjadwalan Rate-Monotonic, jika proses $A$ memiliki periode 40 ms dan proses $B$ memiliki periode 100 ms, maka:
> A. Proses B memiliki prioritas lebih tinggi karena periodenya lebih panjang  
> B. Proses A memiliki prioritas lebih tinggi karena periodenya lebih pendek  
> C. Kedua proses memiliki prioritas dinamis yang sama  
> D. Prioritas ditentukan oleh waktu eksekusi CPU $t$  
> > [!success]- Jawaban
> > **B**. Rate-Monotonic menetapkan prioritas statis berbanding terbalik dengan periode: periode lebih pendek = prioritas lebih tinggi.

> [!question]- Soal 2 (Hitungan - Batas Utilisasi Liu & Layland)
> Berapakah batas utilisasi maksimum teoretis untuk $n$ proses pada algoritma Rate-Monotonic saat $n$ mendekati tak terhingga ($n \to \infty$)?
> A. $1.000$  
> B. $0.828$  
> C. $0.693$  
> D. $0.500$  
> > [!success]- Jawaban
> > **C**. $\lim_{n \to \infty} n(2^{1/n} - 1) = \ln(2) \approx \mathbf{0.693}$ ($69.3\%$).

> [!question]- Soal 3 (Isian Singkat - Pola Pengulangan EDF)
> Pada simulasi penjadwalan Earliest-Deadline-First (EDF) untuk dua proses berperiode $p_1 = 4$ dan $p_2 = 6$, pola eksekusi timeline akan berulang secara periodik pada KPK periode yaitu waktu $t = $ `__________`.
> > [!success]- Jawaban
> > **12** ($\text{KPK}(4, 6) = 12$).

> [!question]- Soal 4 (Pilihan Ganda - Penanganan Deadline Miss)
> Berdasarkan konvensi ujian, apa yang dilakukan sistem operasi terhadap proses real-time pada Rate-Monotonic jika proses tersebut melewati tenggat waktunya (*deadline miss*)?
> A. Proses langsung dimatikan paksa (*aborted*)  
> B. Sistem operasi melakukan restart otomatis  
> C. Proses tetap dilanjutkan eksekusinya sampai selesai tuntas  
> D. Prioritas proses langsung diturunkan ke level terendah  
> > [!success]- Jawaban
> > **C**. Konvensi ujian menegaskan: proses yang melewati deadline tetap dijalankan sampai selesai.

> [!question]- Soal 5 (Pasangkan - Karakteristik RM vs EDF)
> Pasangkan algoritma penjadwalan real-time berikut dengan sifat prioritasnya:
> - (a) Rate-Monotonic Scheduling (RMS)  
> - (b) Earliest-Deadline-First (EDF)  
> - Pilihan: (1) Prioritas Dinamis (berubah tiap waktu); (2) Prioritas Statis (tetap sepanjang waktu).
> > [!success]- Jawaban
> > (a) $\to$ **(2) Prioritas Statis**; (b) $\to$ **(1) Prioritas Dinamis**.

---

## 🧠 10 Hal Wajib Hafal

1. Hard Real-Time mewajibkan seluruh tugas selesai sebelum batas tenggat waktu (*deadline*); kegagalan berarti bencana total sistem.
2. Tugas periodik memiliki periode $p$, durasi eksekusi $t$, batas tenggat $d = p$, dan utilisasi CPU sebesar $U = t / p$.
3. Total utilisasi CPU $U = \sum (t_i / p_i)$ mutlak tidak boleh melebihi $1.0$ ($100\%$) agar sistem layak dijadwalkan.
4. Rate-Monotonic (RM) menggunakan prioritas statis: periode lebih pendek ($p$ kecil) = prioritas lebih tinggi.
5. Batas utilisasi Liu & Layland untuk RM adalah $U \le n(2^{1/n}-1)$; untuk 2 proses batasnya adalah $\approx 82.8\%$.
6. Jika utilisasi $U \le n(2^{1/n}-1)$, sistem dengan RM dijamin 100% sukses tanpa *deadline miss*.
7. Earliest-Deadline-First (EDF) menggunakan prioritas dinamis: deadline terdekat pada saat itu mendapat prioritas tertinggi.
8. Batas utilisasi teoritis EDF mencapai $100\%$ ($U \le 1.0$), jauh lebih superior daripada batas utilisasi statis RM.
9. Pada simulasi EDF, jika dua proses memiliki tenggat waktu yang sama, proses yang sedang berjalan dilanjutkan.
10. Pola eksekusi penjadwalan EDF berulang secara periodik pada Kelipatan Persekutuan Terkecil (KPK) dari seluruh periode proses.
