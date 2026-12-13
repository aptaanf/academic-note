---
title: "Kumpulan Latihan Soal Hitungan dan Tracing Terverifikasi"
course: Sistem Operasi
tags: [course/sistem-operasi, type/sks, semester-5]
---

# 📝 Kumpulan Latihan Soal Hitungan dan Tracing Terverifikasi

Seluruh soal dalam modul latihan ini dirancang mengikuti **konvensi resmi kisi-kisi UTS Sistem Operasi IPB University** dan telah diverifikasi secara matematis menggunakan skrip simulator komputer di folder `sks/Sistem Operasi/verify/`.

---

## 📊 Kategori 1: Penjadwalan CPU Klasik (FCFS, SJF, Round Robin)

### Soal 1.1 (Tingkat Mudah - FCFS)
Tiga proses tiba serentak pada waktu $t = 0$ dengan durasi semburan CPU (*Burst Time*):
- $P_1 = 8$
- $P_2 = 4$
- $P_3 = 2$

Mengikuti urutan nomor proses, hitunglah:
1. Waktu tunggu masing-masing proses ($P_1, P_2, P_3$).
2. Waktu tunggu rata-rata (*Average Waiting Time - AWT*).

> [!success]- Solusi & Jawaban Soal 1.1
> **Gantt Chart:**
> ```
> |     P1 (8)     |   P2 (4)   | P3 (2) |
> 0                8           12       14
> ```
> - **Waktu Tunggu Masing-masing:**
>   - $\text{WT}(P_1) = 0$
>   - $\text{WT}(P_2) = 8$
>   - $\text{WT}(P_3) = 12$
> - **Waktu Tunggu Rata-rata:**
>   $$\text{AWT} = \frac{0 + 8 + 12}{3} = \frac{20}{3} \approx \mathbf{6.67}$$

---

### Soal 1.2 (Tingkat Sedang - SJF Non-Preemptive)
Menggunakan data proses yang sama dari Soal 1.1 ($P_1 = 8, P_2 = 4, P_3 = 2$, tiba pada $t=0$), jadwalkan menggunakan **SJF Non-Preemptive**. Hitunglah:
1. Urutan eksekusi proses.
2. Waktu tunggu masing-masing proses.
3. Waktu tunggu rata-rata (AWT).

> [!success]- Solusi & Jawaban Soal 1.2
> **1. Urutan Eksekusi (Burst Terkecil ke Terbesar):**
> $$P_3\ (2) \longrightarrow P_2\ (4) \longrightarrow P_1\ (8)$$
> 
> **Gantt Chart:**
> ```
> | P3 (2) |   P2 (4)   |     P1 (8)     |
> 0        2            6                14
> ```
> - **Waktu Tunggu Masing-masing:**
>   - $\text{WT}(P_3) = 0$
>   - $\text{WT}(P_2) = 2$
>   - $\text{WT}(P_1) = 6$
> - **Waktu Tunggu Rata-rata:**
>   $$\text{AWT} = \frac{0 + 2 + 6}{3} = \frac{8}{3} \approx \mathbf{2.67}$$
> *(Terbukti SJF menurunkan waktu tunggu dari 6.67 pada FCFS menjadi 2.67!)*

---

### Soal 1.3 (Tingkat Jebakan - Round Robin dengan Variasi Kuantum)
Empat proses tiba serentak pada $t = 0$ dengan durasi burst:
- $P_1 = 5$
- $P_2 = 3$
- $P_3 = 8$
- $P_4 = 6$

Algoritma yang digunakan adalah **Round Robin dengan kuantum waktu $q = 3$**. Sesuai konvensi ujian, proses yang kuantumnya habis masuk ke belakang antrean. Hitunglah:
1. Gantt chart lengkap segmen eksekusi.
2. Waktu selesai masing-masing proses.
3. Waktu tunggu masing-masing proses dan nilai waktu tunggu rata-ratanya (AWT).

> [!success]- Solusi & Jawaban Soal 1.3
> **Penelusuran Antrean Ready:**
> - $t=0$: Antrean $[P_1, P_2, P_3, P_4]$.
> - $0 - 3$: $P_1$ jalan 3 (sisa 2). Antrean: $[P_2, P_3, P_4, P_1]$.
> - $3 - 6$: $P_2$ jalan 3 (sisa 0 $\implies$ **$P_2$ selesai pada $t = 6$**). Antrean: $[P_3, P_4, P_1]$.
> - $6 - 9$: $P_3$ jalan 3 (sisa 5). Antrean: $[P_4, P_1, P_3]$.
> - $9 - 12$: $P_4$ jalan 3 (sisa 3). Antrean: $[P_1, P_3, P_4]$.
> - $12 - 14$: $P_1$ jalan 2 (sisa 0 $\implies$ **$P_1$ selesai pada $t = 14$**). Antrean: $[P_3, P_4]$.
> - $14 - 17$: $P_3$ jalan 3 (sisa 2). Antrean: $[P_4, P_3]$.
> - $17 - 20$: $P_4$ jalan 3 (sisa 0 $\implies$ **$P_4$ selesai pada $t = 20$**). Antrean: $[P_3]$.
> - $20 - 22$: $P_3$ jalan 2 (sisa 0 $\implies$ **$P_3$ selesai pada $t = 22$**).
> 
> **Waktu Tunggu ($\text{WT} = t_{\text{selesai}} - \text{Burst}$):**
> - $\text{WT}(P_1) = 14 - 5 = \mathbf{9}$
> - $\text{WT}(P_2) = 6 - 3 = \mathbf{3}$
> - $\text{WT}(P_3) = 22 - 8 = \mathbf{14}$
> - $\text{WT}(P_4) = 20 - 6 = \mathbf{14}$
> 
> **Waktu Tunggu Rata-rata:**
> $$\text{AWT} = \frac{9 + 3 + 14 + 14}{4} = \frac{40}{4} = \mathbf{10.0}$$

---

## ⏱️ Kategori 2: Penjadwalan Real-Time (Rate-Monotonic & EDF)

### Soal 2.1 (Tingkat Mudah - Uji Batas Utilisasi Liu & Layland)
Dua proses periodik memiliki parameter:
- $P_1$: $p_1 = 20$, $t_1 = 5$
- $P_2$: $p_2 = 50$, $t_2 = 20$

1. Hitung total utilisasi CPU ($U$).
2. Tentukan apakah sistem dijamin dapat dijadwalkan (*guaranteed schedulable*) menggunakan Rate-Monotonic!

> [!success]- Solusi & Jawaban Soal 2.1
> 1. **Hitung Utilisasi Total:**
>    $$U = \frac{t_1}{p_1} + \frac{t_2}{p_2} = \frac{5}{20} + \frac{20}{50} = 0.25 + 0.40 = \mathbf{0.65}\quad (65\%)$$
> 2. **Uji Batas Liu & Layland ($n = 2$):**
>    $$U_{\text{bound}} = 2\left(2^{1/2} - 1\right) \approx \mathbf{0.8284}\quad (82.84\%)$$
>    Karena $U = 0.65 \le 0.8284$, maka sistem **pasti dijamin sukses dijadwalkan tanpa ada deadline miss** oleh algoritma Rate-Monotonic.

---

### Soal 2.2 (Tingkat Sedang - Timeline Rate-Monotonic & Deadline Miss)
Dua proses periodik memiliki parameter:
- $P_1$: $p_1 = 20$, $t_1 = 10$
- $P_2$: $p_2 = 50$, $t_2 = 25$

Sesuai konvensi ujian:
1. Isi tabel segmen waktu eksekusi RM hingga instance pertama $P_2$ selesai!
2. Catat waktu saat $P_2$ mengalami *deadline miss*.
3. Catat waktu saat instance pertama $P_2$ selesai dieksekusi tuntas.

> [!success]- Solusi & Jawaban Soal 2.2
> **Analisis Awal:**
> - $U = 10/20 + 25/50 = 0.50 + 0.50 = 1.0 > 0.8284$. RM berpotensi gagal.
> - Prioritas: $P_1$ memiliki periode lebih pendek ($20 < 50$), sehingga $P_1$ berprioritas tinggi dan dapat merebut CPU dari $P_2$.
> 
> **Penelusuran Timeline:**
> - $t = 0 - 10$: $P_1$ instans 1 berjalan dan selesai pada $t = 10$.
> - $t = 10 - 20$: $P_2$ berjalan (menyelesaikan 10 dari 25 unit).
> - $t = 20 - 30$: $P_1$ instans 2 tiba, merebut CPU, selesai pada $t = 30$.
> - $t = 30 - 40$: $P_2$ melanjutkan eksekusi (menyelesaikan 10 unit lagi, total 20 dari 25).
> - $t = 40 - 50$: $P_1$ instans 3 tiba, merebut CPU, selesai pada $t = 50$.
> - $t = 50$: Tenggat waktu $P_2$ instans 1 adalah $d = 50$. Karena pada $t = 50$ proses $P_2$ baru menyelesaikan 20 unit, terjadi **Deadline Miss pada $t = 50$**!
> - $t = 50 - 55$: Sesuai konvensi, $P_2$ tetap dilanjutkan untuk menyelesaikan sisa 5 unitnya, dan tuntas pada **$t = 55$**.
> 
> **Tabel Jawaban RM:**
> 
> | tawal | Proses |
> | :---: | :---: |
> | 0 | P1 |
> | 10 | P2 |
> | 20 | P1 |
> | 30 | P2 |
> | 40 | P1 |
> | 50 | P2 |
> 
> - **Waktu $P_2$ melewati deadline (*deadline miss*):** `50`
> - **Waktu instance pertama $P_2$ selesai:** `55`

---

### Soal 2.3 (Tingkat Jebakan - Timeline EDF hingga KPK Periode)
Dua proses periodik memiliki parameter:
- $P_1$: $p_1 = 4$, $t_1 = 2$
- $P_2$: $p_2 = 6$, $t_2 = 2$

Sesuai konvensi ujian:
1. Hitung titik akhir pengulangan pola (KPK kedua periode).
2. Susun tabel segmen eksekusi EDF hingga KPK tersebut! Tulis `"___"` jika CPU dalam keadaan idle.

> [!success]- Solusi & Jawaban Soal 2.3
> 1. **Titik Akhir KPK Periode:**
>    $$\text{KPK}(4, 6) = \mathbf{12}$$
> 
> 2. **Penelusuran Langkah demi Langkah:**
>    - $t = 0$: $P_1$ deadline 4; $P_2$ deadline 6. $P_1$ jalan ($t=0 - 2$).
>    - $t = 2$: $P_2$ jalan ($t=2 - 4$).
>    - $t = 4$: $P_1$ instans 2 tiba (deadline 8); $P_2$ instans 1 sudah selesai. $P_1$ jalan ($t=4 - 6$).
>    - $t = 6$: $P_2$ instans 2 tiba (deadline 12); $P_1$ instans 2 sudah selesai. $P_2$ jalan ($t=6 - 8$).
>    - $t = 8$: $P_1$ instans 3 tiba (deadline 12). $P_1$ jalan ($t=8 - 10$).
>    - $t = 10$: Seluruh tugas selesai! Tidak ada proses aktif hingga $t = 12$. CPU **Idle** ($t=10 - 12$).
> 
> **Tabel Segmen Eksekusi EDF (Hingga $t = 12$):**
> 
> | tawal | Proses |
> | :---: | :---: |
> | 0 | P1 |
> | 2 | P2 |
> | 4 | P1 |
> | 6 | P2 |
> | 8 | P1 |
> | 10 | ___ |

---

## 🏦 Kategori 3: Algoritma Bankir (*Banker's Algorithm*)

### Soal 3.1 (Tingkat Mudah - Perhitungan Matriks Need)
Sebuah sistem memiliki 3 proses ($P_0, P_1, P_2$) dan 2 tipe sumber daya ($A, B$).
Diketahui matriks Alokasi dan Maksimum:
- $\text{Allocation}[P_0] = [1, 2]$, $\text{Max}[P_0] = [3, 2]$
- $\text{Allocation}[P_1] = [2, 0]$, $\text{Max}[P_1] = [4, 1]$
- $\text{Allocation}[P_2] = [3, 1]$, $\text{Max}[P_2] = [4, 3]$

Hitunglah isi matriks Kebutuhan Sisa (*Need Matrix*) untuk ketiga proses tersebut!

> [!success]- Solusi & Jawaban Soal 3.1
> Rumus: $\text{Need} = \text{Max} - \text{Allocation}$
> - $\text{Need}[P_0] = [3 - 1, 2 - 2] = \mathbf{[2, 0]}$
> - $\text{Need}[P_1] = [4 - 2, 1 - 0] = \mathbf{[2, 1]}$
> - $\text{Need}[P_2] = [4 - 3, 3 - 1] = \mathbf{[1, 2]}$

---

### Soal 3.2 (Tingkat Sedang - Pengujian Status Aman / Safety Algorithm)
Melanjutkan data Soal 3.1, diketahui sumber daya yang tersedia saat ini adalah $\text{Available} = [2, 1]$.
Tentukan apakah sistem berada dalam Status Aman (*Safe State*), dan tuliskan urutan proses yang aman (*Safe Sequence*)!

> [!success]- Solusi & Jawaban Soal 3.2
> **Langkah Uji Keselamatan:**
> - Inisialisasi: $\text{Work} = [2, 1]$, $\text{Finish} = [\text{False, False, False}]$.
> 1. Cek $P_0$: $\text{Need}[P_0] = [2, 0] \le \text{Work}[2, 1]$? **YA!**  
>    $\implies \text{Work} = [2, 1] + [1, 2] = \mathbf{[3, 3]}$. $\text{Finish}[P_0] = \text{True}$.
> 2. Cek $P_1$: $\text{Need}[P_1] = [2, 1] \le \text{Work}[3, 3]$? **YA!**  
>    $\implies \text{Work} = [3, 3] + [2, 0] = \mathbf{[5, 3]}$. $\text{Finish}[P_1] = \text{True}$.
> 3. Cek $P_2$: $\text{Need}[P_2] = [1, 2] \le \text{Work}[5, 3]$? **YA!**  
>    $\implies \text{Work} = [5, 3] + [3, 1] = \mathbf{[8, 4]}$. $\text{Finish}[P_2] = \text{True}$.
> 
> **Kesimpulan:** Seluruh proses berhasil diselesaikan ($\text{Finish} = \text{True}$). Sistem berada dalam **Status Aman (*Safe State*)** dengan urutan aman:
> $$\mathbf{\langle P_0, P_1, P_2 \rangle}$$

---

### Soal 3.3 (Tingkat Jebakan - Permohonan Sumber Daya / Resource-Request)
Melanjutkan Soal 3.2 dengan kondisi awal $\text{Available} = [2, 1]$. Tiba-tiba proses $P_0$ mengajukan permohonan sumber daya tambahan: $\text{Request}_{P0} = [2, 0]$.
Apakah sistem operasi dapat langsung mengabulkan permohonan tersebut? Jelaskan dengan simulasi alokasi sementara!

> [!success]- Solusi & Jawaban Soal 3.3
> 1. **Uji Validitas Permohonan:**
>    - $\text{Request}_{P0} [2, 0] \le \text{Need}[P_0] [2, 0]$? **YA** (tidak melebihi batas klaim).
>    - $\text{Request}_{P0} [2, 0] \le \text{Available} [2, 1]$? **YA** (sumber daya mencukupi).
> 
> 2. **Simulasi Alokasi Sementara:**
>    - $\text{Available}_{\text{baru}} = [2, 1] - [2, 0] = \mathbf{[0, 1]}$
>    - $\text{Allocation}[P_0]_{\text{baru}} = [1, 2] + [2, 0] = \mathbf{[3, 2]}$
>    - $\text{Need}[P_0]_{\text{baru}} = [2, 0] - [2, 0] = \mathbf{[0, 0]}$
> 
> 3. **Uji Keselamatan pada Status Baru ($\text{Work} = [0, 1]$):**
>    - Cek $P_0$: $\text{Need}[P_0] = [0, 0] \le [0, 1]$? **YA!**  
>      $\implies \text{Work} = [0, 1] + [3, 2] = [3, 3]$. $\text{Finish}[P_0] = \text{True}$.
>    - Cek $P_1$: $\text{Need}[P_1] = [2, 1] \le [3, 3]$? **YA!**  
>      $\implies \text{Work} = [3, 3] + [2, 0] = [5, 3]$. $\text{Finish}[P_1] = \text{True}$.
>    - Cek $P_2$: $\text{Need}[P_2] = [1, 2] \le [5, 3]$? **YA!**  
>      $\implies \text{Work} = [5, 3] + [3, 1] = [8, 4]$. $\text{Finish}[P_2] = \text{True}$.
> 
> **Keputusan:** Karena status sementara tetap aman dengan urutan $\langle P_0, P_1, P_2 \rangle$, maka permohonan $P_0$ **LANGSUNG DIKABULKAN (*GRANTED*)**.

---

## ⚡ Kategori 4: Hukum Amdahl & Overhead Thread

### Soal 4.1 (Tingkat Mudah - Perhitungan Speedup Amdahl)
Sebuah aplikasi kecerdasan buatan memiliki porsi komputasi serial sebesar $10\%$ ($S = 0.10$). Jika aplikasi ini dipindahkan dari komputer 1 core ke komputer dengan $5\text{ inti prosesor}$ ($N = 5$), berapakah peningkatan kecepatan (*Speedup*) yang diraih? (Tulis format desimal dengan titik).

> [!success]- Solusi & Jawaban Soal 4.1
> Gunakan rumus Amdahl:
> $$\text{Speedup} \le \frac{1}{S + \frac{1 - S}{N}} = \frac{1}{0.10 + \frac{0.90}{5}} = \frac{1}{0.10 + 0.18} = \frac{1}{0.28} \approx \mathbf{3.57}$$

---

### Soal 4.2 (Tingkat Sedang - Batas Asimtotik Amdahl)
Sebuah program memiliki porsi kode yang wajib berjalan secara serial sebesar $20\%$ ($S = 0.20$). Berapakah batas percepatan maksimum mutlak yang dapat dicapai program tersebut meskipun jumlah core prosesor ditambah hingga tak terhingga ($N \to \infty$)?

> [!success]- Solusi & Jawaban Soal 4.2
> Batas asimtotik:
> $$\text{Speedup}_{\max} = \frac{1}{S} = \frac{1}{0.20} = \mathbf{5.0}$$
> *(Bahkan dengan 100.000 core, percepatan tidak akan pernah melebihi 5.0 kali)*.

---

### Soal 4.3 (Tingkat Jebakan - Overhead Thread Paralel vs Serial)
Sebuah pekerjaan analitika data membutuhkan waktu komputasi total $200\text{ ms}$ pada 1 CPU. Pekerjaan tersebut dibagi rata ke dalam $n = 5\text{ thread}$. Setiap thread memiliki biaya overhead pembuatan sebesar $o = 10\text{ ms}$.
Hitunglah:
1. Total waktu eksekusi jika thread dibuat secara paralel bersamaan!
2. Total waktu eksekusi jika thread dibuat secara serial bergantian satu per satu!

> [!success]- Solusi & Jawaban Soal 4.3
> Waktu komputasi bersih per thread:
> $$T_{\text{thread}} = \frac{T}{n} = \frac{200}{5} = 40\text{ ms}$$
> 
> 1. **Dibuat Paralel (Simultan):**
>    $$T_{\text{total}} = T_{\text{thread}} + o = 40 + 10 = \mathbf{50\text{ ms}}$$
> 
> 2. **Dibuat Serial (Satu per Satu):**
>    $$T_{\text{total}} = T_{\text{thread}} + (n \times o) = 40 + (5 \times 10) = 40 + 50 = \mathbf{90\text{ ms}}$$

---

## 🌿 Kategori 5: Penelusuran Tracing `fork()`

### Soal 5.1 (Tingkat Mudah - Menghitung Jumlah Proses)
Sebuah program mengeksekusi 4 kali pemanggilan `fork()` secara berurutan:
```c
fork();
fork();
fork();
fork();
```
Berapakah total proses yang tercipta (termasuk induk awal), dan berapa banyak proses anak baru yang lahir?

> [!success]- Solusi & Jawaban Soal 5.1
> Rumus:
> - $\text{Total Proses} = 2^n = 2^4 = \mathbf{16\text{ proses}}$.
> - $\text{Proses Anak Baru} = 2^n - 1 = 16 - 1 = \mathbf{15\text{ proses anak}}$.

---

### Soal 5.2 (Tingkat Sedang - Tracing Variabel Privat)
Analisis potongan kode program C berikut:
```c
#include <stdio.h>
#include <unistd.h>
#include <sys/wait.h>

int num = 10;
int main() {
    pid_t pid = fork();
    if (pid == 0) {
        num += 10;
        return 0;
    } else {
        wait(NULL);
        printf("%d\n", num);
    }
    return 0;
}
```
Berapakah angka yang dicetak pada layar terminal saat program di atas selesai dijalankan?

> [!success]- Solusi & Jawaban Soal 5.2
> **Jawaban:** **`10`**
> **Alasan Teknis:** Panggilan `fork()` menduplikasi ruang alamat memori proses. Proses anak memiliki salinan variabel `num` miliknya sendiri di RAM. Ketika anak mengubah `num += 10` menjadi 20, perubahan tersebut hanya terjadi pada memori lokal anak. Ruang memori proses induk tidak terpengaruh, sehingga saat induk memanggil `printf`, nilai `num` miliknya tetap bernilai **10**.

---

### Soal 5.3 (Tingkat Jebakan - Loop Pemanggilan fork)
Perhatikan kode berikut:
```c
for (int i = 0; i < 2; i++) {
    fork();
    printf("X\n");
}
```
Berapa kali karakter `"X"` akan tercetak di layar terminal?

> [!success]- Solusi & Jawaban Soal 5.3
> **Penelusuran Iterasi:**
> - **Saat $i = 0$:**
>   Awalnya ada 1 proses. Terjadi 1 kali `fork()` $\implies$ kini ada **2 proses**. Kedua proses tersebut mengeksekusi `printf("X")` $\implies$ **2 huruf X tercetak**.
> - **Saat $i = 1$:**
>   Kedua proses yang hidup masing-masing mengeksekusi `fork()` $\implies$ terbentuk $2 \times 2 = \mathbf{4\text{ proses}}$. Keempat proses tersebut mengeksekusi `printf("X")` $\implies$ **4 huruf X tercetak**.
> - **Total Huruf X Tercetak:** $2 + 4 = \mathbf{6\text{ kali}}$!

---

## 🚦 Kategori 6: Penelusuran Tracing Nilai Semaphore

### Soal 6.1 (Tingkat Mudah - Operasi Dasar Semaphore)
Sebuah variabel semaphore diinisialisasi dengan nilai $S = 3$. Berturut-turut dieksekusi urutan operasi berikut:
1. `wait(S)`
2. `wait(S)`
3. `signal(S)`
4. `wait(S)`
5. `wait(S)`

Berapakah nilai akhir dari semaphore $S$?

> [!success]- Solusi & Jawaban Soal 6.1
> Pelacakan nilai:
> - Awal: $S = 3$
> - 1. `wait(S)` $\implies S = 3 - 1 = 2$
> - 2. `wait(S)` $\implies S = 2 - 1 = 1$
> - 3. `signal(S)` $\implies S = 1 + 1 = 2$
> - 4. `wait(S)` $\implies S = 2 - 1 = 1$
> - 5. `wait(S)` $\implies S = 1 - 1 = \mathbf{0}$
> 
> Nilai akhir semaphore adalah **`0`**.

---

### Soal 6.2 (Tingkat Sedang - Status Bounded-Buffer)
Sebuah sistem penyangga terbatas (*Bounded-Buffer*) memiliki kapasitas maksimum $N = 6$ slot. Awalnya buffer kosong.
Jika proses produsen telah berhasil memasukkan 4 buah item ke dalam buffer tanpa ada konsumen yang mengambilnya, berapakah nilai dari masing-masing semaphore:
1. `mutex`
2. `empty`
3. `full`

> [!success]- Solusi & Jawaban Soal 6.2
> - Nilai awal: `mutex = 1`, `empty = 6`, `full = 0`.
> - Setiap 1 item yang dimasukkan oleh produsen mengeksekusi: `wait(empty)`, `wait(mutex)`, masukkan data, `signal(mutex)`, `signal(full)`.
> - Setelah 4 kali operasi:
>   - `mutex` = kembali ke **`1`** (kunci dilepas kembali).
>   - `empty` = $6 - 4 = \mathbf{2}$ (tersisa 2 slot kosong).
>   - `full` = $0 + 4 = \mathbf{4}$ (terisi 4 item data).

---

### Soal 6.3 (Tingkat Jebakan - Antrean Blokir Semaphore)
Sebuah semaphore diinisialisasi dengan nilai $S = 2$. Menggunakan implementasi kernel tanpa *busy waiting* (menggunakan antrean tidur/blokir), sebanyak 5 proses mengeksekusi operasi `wait(S)` secara berturut-turut tanpa ada pemanggilan `signal(S)`.
1. Berapakah nilai integer akhir dari $S$?
2. Berapa banyak proses yang saat ini tertahan tidur di antrean semaphore?

> [!success]- Solusi & Jawaban Soal 6.3
> 1. **Nilai Akhir $S$:**
>    $$S = 2 - 5 = \mathbf{-3}$$
> 2. **Jumlah Proses Tertidur:**
>    Pada implementasi antrean blokir kernel, nilai negatif merepresentasikan jumlah proses yang diblokir di antrean:
>    $$\text{Jumlah Proses} = |-3| = \mathbf{3\text{ proses}}$$

---

## 🕸️ Kategori 7: Membaca Graf Alokasi Sumber Daya (RAG) & Identifikasi Deadlock

### Soal 7.1 (Tingkat Mudah - Graf RAG Tanpa Siklus)
Perhatikan deskripsi graf RAG berikut:
- Proses: $P_1, P_2$
- Sumber Daya: $R_1$ (1 instans), $R_2$ (1 instans)
- Sisi Graf:
  - $P_1 \to R_1$ (permintaan)
  - $R_1 \to P_2$ (alokasi)
  - $P_2 \to R_2$ (permintaan)

Apakah terjadi kondisi deadlock pada sistem di atas? Jelaskan dasar teoremanya!

> [!success]- Solusi & Jawaban Soal 7.1
> **Jawaban:** **TIDAK TERJADI DEADLOCK.**  
> **Penjelasan:** Telusuri lintasan graf: $P_1 \to R_1 \to P_2 \to R_2$. Lintasan ini bersifat terbuka dan **tidak membentuk siklus tertutup (*no cycle*)**. Berdasarkan teorema dasar RAG, jika graf tidak memiliki siklus, maka sistem **dijamin 100% bebas dari kondisi deadlock**. Begitu sumber daya $R_2$ dialokasikan ke $P_2$, $P_2$ akan selesai dan melepaskan $R_1$ untuk $P_1$.

---

### Soal 7.2 (Tingkat Sedang - Siklus pada Sumber Daya Instans Tunggal)
Perhatikan deskripsi graf RAG berikut:
- Proses: $P_1, P_2$
- Sumber Daya: $R_1$ (1 instans), $R_2$ (1 instans)
- Sisi Graf:
  - $P_1 \to R_1$ (permintaan)
  - $R_1 \to P_2$ (alokasi)
  - $P_2 \to R_2$ (permintaan)
  - $R_2 \to P_1$ (alokasi)

Apakah terjadi kondisi deadlock pada sistem di atas? Jelaskan alasannya!

> [!success]- Solusi & Jawaban Soal 7.2
> **Jawaban:** **PASTI TERJADI DEADLOCK.**  
> **Penjelasan:** Graf memiliki siklus tertutup:
> $$P_1 \longrightarrow R_1 \longrightarrow P_2 \longrightarrow R_2 \longrightarrow P_1$$
> Karena seluruh sumber daya yang terlibat dalam siklus ($R_1$ dan $R_2$) bertipe **Instans Tunggal (*Single-Instance Resource*)**, maka keberadaan siklus merupakan syarat perlu sekaligus **syarat cukup (*necessary and sufficient condition*)** bagi terjadinya deadlock. Kedua proses saling menunggu permanen.

---

### Soal 7.3 (Tingkat Jebakan - Siklus pada Sumber Daya Multi-Instans)
Perhatikan deskripsi graf RAG berikut:
- Proses: $P_1, P_2, P_3$
- Sumber Daya: $R_1$ (2 instans), $R_2$ (1 instans)
- Alokasi & Permintaan:
  - $R_1$ instans 1 dialokasikan ke $P_1$, instans 2 dialokasikan ke $P_2$
  - $R_2$ instans 1 dialokasikan ke $P_3$
  - $P_1$ meminta $R_2$ ($P_1 \to R_2$)
  - $P_2$ meminta $R_2$ ($P_2 \to R_2$)
  - $P_3$ tidak meminta sumber daya apa pun.

Apakah sistem di atas berada dalam kondisi deadlock? Jelaskan langkah analisisnya!

> [!success]- Solusi & Jawaban Soal 7.3
> **Jawaban:** **TIDAK TERJADI DEADLOCK.**  
> **Langkah Analisis:**
> 1. Perhatikan bahwa $P_3$ sedang memegang $R_2$ dan **tidak sedang menunggu sumber daya apa pun**.
> 2. Oleh karena itu, $P_3$ dapat menyelesaikan komputasinya secara normal hingga tuntas.
> 3. Setelah $P_3$ selesai, $P_3$ akan melepaskan instans $R_2$.
> 4. Instans $R_2$ yang bebas tersebut kemudian dapat dialokasikan ke salah satu proses yang menunggu ($P_1$ atau $P_2$).
> 5. Proses tersebut akan selesai dan melepaskan $R_1$, memungkinkan proses sisanya ikut tuntas.
> 
> **Pelajaran Ujian:** Keberadaan rantai penungguan pada sumber daya multi-instans **tidak otomatis berarti deadlock** jika ada proses pemegang di luar rantai yang dapat menyelesaikan tugasnya!

---

### Soal 7.4 (Tingkat Evaluasi - Identifikasi 4 Kondisi Coffman pada Kode)
Diberikan potongan kode sinkronisasi dua thread:
```c
// Thread 1
pthread_mutex_lock(&lock_A);
pthread_mutex_lock(&lock_B);
// critical section
pthread_mutex_unlock(&lock_B);
pthread_mutex_unlock(&lock_A);

// Thread 2
pthread_mutex_lock(&lock_B);
pthread_mutex_lock(&lock_A);
// critical section
pthread_mutex_unlock(&lock_A);
pthread_mutex_unlock(&lock_B);
```
1. Jelaskan bagaimana deadlock dapat terjadi pada kode di atas!
2. Bagaimana cara merekayasa ulang kode di atas agar memenuhi strategi **Deadlock Prevention (mencegah Circular Wait)**?

> [!success]- Solusi & Jawaban Soal 7.4
> 1. **Pemicu Deadlock:**
>    Jika terjadi interleaving di mana Thread 1 mengeksekusi `lock_A` dan Thread 2 mengeksekusi `lock_B` secara bersamaan:
>    - Thread 1 memegang `lock_A` sambil menunggu `lock_B` (*Hold and Wait*).
>    - Thread 2 memegang `lock_B` sambil menunggu `lock_A` (*Hold and Wait*).
>    - Terbentuk rantai saling tunggu melingkar $\implies$ **Deadlock!**
> 
> 2. **Solusi Deadlock Prevention (Mencegah Circular Wait):**
>    Terapkan **protokol penomoran urutan linier global**: tetapkan aturan bahwa kunci `lock_A` (urutan 1) **wajib selalu diambil sebelum** kunci `lock_B` (urutan 2) oleh seluruh thread!
>    Ubah urutan penguncian pada Thread 2 menjadi:
>    ```c
>    // Thread 2 (Diperbaiki)
>    pthread_mutex_lock(&lock_A); // Urutan sama persis dengan Thread 1
>    pthread_mutex_lock(&lock_B);
>    ```
>    Dengan urutan penguncian yang konsisten, kondisi *Circular Wait* mustahil terjadi.
