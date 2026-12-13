# -*- coding: utf-8 -*-
import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

content = r"""
## 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy

### 7.1 Model Dua Simpul: Rain -> Wet grass dan Inferensi Diagnostik
Skenario praktikum dimulai dengan model minimalis dua peubah acak: Hujan (`Rain` / $R$) dan Rumput Basah (`Wet grass` / $W$) (Slide 31–32).

```mermaid
flowchart TD
    R["<b>Rain (R)</b><br/>P(R) = 0.4"] --> W["<b>Wet grass (W)</b><br/>P(W | R) = 0.9<br/>P(W | ~R) = 0.2"]
```

**Distribusi Parameter:**
- Prior Hujan: $P(R) = 0.4 \implies P(\neg R) = 0.6$.
- Likelihood Rumput Basah:
  - $P(W \mid R) = 0.9 \implies P(\neg W \mid R) = 0.1$
  - $P(W \mid \neg R) = 0.2 \implies P(\neg W \mid \neg R) = 0.8$

**Masalah Inferensi Diagnostik (Slide 32):**
> *"Jika diobservasi rumput di halaman dalam keadaan basah ($W = \text{true}$), berapakah peluang bahwa hari tersebut benar-benar hujan ($P(R \mid W)$)?"*

**Penyelesaian Langkah demi Langkah:**
Sesuai Teorema Bayes:
$$P(R \mid W) = \frac{P(W \mid R) \cdot P(R)}{P(W)}$$

Di mana penyebut marginal $P(W)$ dihitung melalui ekspansi probabilitas total:
$$P(W) = P(W \mid R) \cdot P(R) + P(W \mid \neg R) \cdot P(\neg R)$$
$$P(W) = (0.9 \times 0.4) + (0.2 \times 0.6) = 0.36 + 0.12 = 0.48$$

Maka probabilitas diagnostik hujan adalah:
$$P(R \mid W) = \frac{0.36}{0.48} = 0.75 \quad (75.0\%)$$

*Analisis Hasil:* Keyakinan awal terjadinya hujan yang semula hanya $40\%$ melonjak tajam menjadi $75\%$ setelah bukti rumput basah terkonfirmasi.

---

### 7.2 Model Tiga Simpul (V-Structure): Sprinkler -> Wet grass <- Rain
Pada tahap kedua, model diperluas dengan menambahkan alat penyiram rumput otomatis (`Sprinkler` / $S$) sebagai penyebab alternatif bagi rumput basah (Slide 33–35).

![[ai-p11-sprinkler-rain-wetgrass-network-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Tiga Simpul V-Structure Rumput Basah
> 1. **Dekomposisi Struktur Simpul & Tabel CPT:**
>    - Simpul Akar Independen: $P(S) = 0.2 \implies P(\neg S) = 0.8$; $P(R) = 0.4 \implies P(\neg R) = 0.6$.
>    - Simpul Akibat Konvergen: `Wet grass` ($W$) memiliki CPT $2^2 = 4$ entri:
>      - $P(W \mid R, S) = 0.95$ (keduanya aktif)
>      - $P(W \mid R, \neg S) = 0.90$ (hanya hujan)
>      - $P(W \mid \neg R, S) = 0.90$ (hanya sprinkler)
>      - $P(W \mid \neg R, \neg S) = 0.10$ (faktor lain / embun pagi)
> 2. **Analisis Jalur Dependensi:**
>    - Simpul $W$ bertindak sebagai *collider*. Tanpa observasi $W$, sprinkler dan hujan independen ($S \perp R$). Pengamatan terhadap $W$ akan membuka jalur dependensi antarkeduanya.

---

### 7.3 Perhitungan Kuantitatif P(W | S), P(S | W), dan Pembuktian Explaining Away P(S | R, W)
Melalui model tiga simpul ini, slide perkuliahan menguji tiga permasalahan inferensi tingkat tinggi:

#### A. Peluang Rumput Basah Jika Sprinkler Menyala (P(W | S)) (Slide 33)
Kita tidak mengetahui apakah hari hujan atau tidak. Kita marginalisasikan terhadap status hujan $R$:
$$P(W \mid S) = P(W \mid R, S) \cdot P(R \mid S) + P(W \mid \neg R, S) \cdot P(\neg R \mid S)$$

Karena $R$ dan $S$ independen secara marjinal ($R \perp S$), maka $P(R \mid S) = P(R) = 0.4$ dan $P(\neg R \mid S) = P(\neg R) = 0.6$:
$$P(W \mid S) = (0.95 \times 0.4) + (0.90 \times 0.6) = 0.38 + 0.54 = 0.92 \quad (92.0\%)$$

#### B. Peluang Sprinkler Menyala Setelah Diketahui Rumput Basah (P(S | W)) (Slide 34)
Menggunakan Teorema Bayes:
$$P(S \mid W) = \frac{P(W \mid S) \cdot P(S)}{P(W)}$$

Kita hitung nilai total probabilitas marginal $P(W)$ melintasi 4 kombinasi $(R, S)$:
$$P(W) = \sum_{r, s} P(W \mid r, s) \cdot P(r) \cdot P(s)$$
$$P(W) = P(W \mid R, S)P(R)P(S) + P(W \mid \neg R, S)P(\neg R)P(S) + P(W \mid R, \neg S)P(R)P(\neg S) + P(W \mid \neg R, \neg S)P(\neg R)P(\neg S)$$
$$P(W) = (0.95 \times 0.4 \times 0.2) + (0.90 \times 0.6 \times 0.2) + (0.90 \times 0.4 \times 0.8) + (0.10 \times 0.6 \times 0.8)$$
$$P(W) = 0.076 + 0.108 + 0.288 + 0.048 = 0.520$$

Maka peluang diagnostik sprinkler menyala adalah:
$$P(S \mid W) = \frac{0.92 \times 0.20}{0.520} = \frac{0.184}{0.520} \approx 0.353846 \approx 35.38\%$$

*Analisis Hasil:* Keyakinan bahwa sprinkler menyala naik dari prior dasar $20.0\%$ menjadi $35.38\%$ saat rumput basah teramati.

#### C. Pembuktian Kuantitatif Explaining Away (P(S | R, W)) (Slide 35)
> *"Jika diketahui bahwa rumput basah DAN hari itu terbukti sedang hujan ($R = \text{true}$), berapakah probabilitas sprinkler menyala?"*

Formula inferensi antarkausal:
$$P(S \mid R, W) = \frac{P(W \mid R, S) \cdot P(S \mid R)}{P(W \mid R)} = \frac{P(W \mid R, S) \cdot P(S)}{P(W \mid R)}$$

Kita hitung probabilitas rumput basah jika hujan diketahui ($P(W \mid R)$):
$$P(W \mid R) = P(W \mid R, S) \cdot P(S) + P(W \mid R, \neg S) \cdot P(\neg S)$$
$$P(W \mid R) = (0.95 \times 0.20) + (0.90 \times 0.80) = 0.190 + 0.720 = 0.910$$

Substitusikan ke persamaan utama:
$$P(S \mid R, W) = \frac{0.95 \times 0.20}{0.910} = \frac{0.190}{0.910} \approx 0.208791 \approx 20.88\%$$

| Tahap Observasi Bukti | Notasi Probabilitas | Nilai Numerik | Makna Fisis Perubahan Keyakinan |
| :--- | :--- | :---: | :--- |
| **Kondisi Prior Murni** | $P(S)$ | $20.00\%$ | Keyakinan awal sprinkler menyala tanpa observasi bukti apapun. |
| **Observasi Gejala Rumput Basah** | $P(S \mid W)$ | $35.38\%$ | Rumput basah meningkatkan kecurigaan bahwa sprinkler aktif (+15.38%). |
| **Intervensi Bukti Hujan (Explaining Away)** | $P(S \mid R, W)$ | **$20.88\%$** | Adanya hujan menjelaskan basahnya rumput; keyakinan sprinkler jatuh drastis (-14.50%) mendekati angka prior! |

---

### 7.4 Model Empat Simpul Diperluas: Integrasi Simpul Cloudy
Pada tahap akhir (Slide 36–38), diperkenalkan simpul hulu Cuaca Berawan (`Cloudy` / $C$) yang menjadi penyebab bersama (*common cause*) bagi `Sprinkler` dan `Rain`.

![[ai-p11-cloudy-sprinkler-rain-network-09.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Cuaca Lengkap 4 Simpul
> 1. **Dekomposisi Topologi Multilevel:**
>    - Simpul Akar Tunggal: `Cloudy` ($C$) dengan $P(C) = 0.5 \implies P(\neg C) = 0.5$.
>    - Simpul Perantara:
>      - `Sprinkler` ($S$): dipengaruhi oleh $C$. Jika mendung, manusia cenderung mematikan sprinkler ($P(S \mid C) = 0.10, P(S \mid \neg C) = 0.50$).
>      - `Rain` ($R$): dipengaruhi oleh $C$. Jika mendung, kemungkinan hujan sangat tinggi ($P(R \mid C) = 0.80, P(R \mid \neg C) = 0.10$).
>    - Simpul Muara: `Wet grass` ($W$) dipengaruhi bersama oleh $S$ dan $R$ (CPT identik dengan Subbab 7.2).
> 2. **Analisis Independensi Bersyarat:**
>    - $S$ dan $R$ tidak lagi independen marjinal ($S \not\perp R$), karena keduanya dipengaruhi oleh cuaca berawan ($C$).
>    - Namun, jika status cuaca $C$ diketahui, $S$ dan $R$ menjadi independen bersyarat ($S \perp R \mid C$) karena $C$ adalah simpul divergen.

---

### 7.5 Penurunan Matematis Eksak Peluang Rumput Basah Diberikan Kondisi Berawan P(W | C)
Pada Slide 37–38 diajukan persoalan komputasi akhir:
> *"Berapakah peluang rumput di halaman basah jika diketahui langit sedang berawan ($P(W \mid C)$)?"*

Slide 38 menyajikan formula ekspansi analitis:
$$P(W \mid C) = \sum_{r \in \{R, \neg R\}} \sum_{s \in \{S, \neg S\}} P(W, r, s \mid C)$$

Berdasarkan definisi probabilitas bersyarat dan independensi lokal DAG:
1. $P(W \mid r, s, C) = P(W \mid r, s)$, karena simpul perantara $\{R, S\}$ memblokir pengaruh langsung $C$ terhadap $W$ ($W \perp C \mid \{R, S\}$).
2. $P(r, s \mid C) = P(r \mid C) \cdot P(s \mid C)$, karena $C$ adalah penyebab bersama divergen bagi $R$ dan $S$ ($R \perp S \mid C$).

Maka formula ekspansi tereduksi menjadi:
$$P(W \mid C) = \sum_{r, s} P(W \mid r, s) \cdot P(r \mid C) \cdot P(s \mid C)$$

**Data Masukan Bersyarat pada $C = \text{true}$:**
- $P(R \mid C) = 0.80 \implies P(\neg R \mid C) = 0.20$
- $P(S \mid C) = 0.10 \implies P(\neg S \mid C) = 0.90$

**Kalkulasi Numerik Empat Skenario Atomik:**
1. **Skenario 1 ($r = R, s = S$ — Hujan & Sprinkler Aktif):**
   $$\text{Term}_1 = P(W \mid R, S) \cdot P(R \mid C) \cdot P(S \mid C) = 0.95 \times 0.80 \times 0.10 = 0.95 \times 0.080 = 0.0760$$
2. **Skenario 2 ($r = \neg R, s = S$ — Tidak Hujan, Hanya Sprinkler):**
   $$\text{Term}_2 = P(W \mid \neg R, S) \cdot P(\neg R \mid C) \cdot P(S \mid C) = 0.90 \times 0.20 \times 0.10 = 0.90 \times 0.020 = 0.0180$$
3. **Skenario 3 ($r = R, s = \neg S$ — Hanya Hujan, Sprinkler Mati):**
   $$\text{Term}_3 = P(W \mid R, \neg S) \cdot P(R \mid C) \cdot P(\neg S \mid C) = 0.90 \times 0.80 \times 0.90 = 0.90 \times 0.720 = 0.6480$$
4. **Skenario 4 ($r = \neg R, s = \neg S$ — Tidak Hujan & Sprinkler Mati):**
   $$\text{Term}_4 = P(W \mid \neg R, \neg S) \cdot P(\neg R \mid C) \cdot P(\neg S \mid C) = 0.10 \times 0.20 \times 0.90 = 0.10 \times 0.180 = 0.0180$$

**Hasil Penjumlahan Akhir:**
$$P(W \mid C) = 0.0760 + 0.0180 + 0.6480 + 0.0180 = 0.7600$$

**Kesimpulan Evaluasi:**
Peluang rumput di halaman menjadi basah jika cuaca diketahui mendung berawan adalah tepat **$0.76$** atau **$76.0\%$**. Skenario kontributor terbesar berasal dari skenario 3 ($64.8\%$), di mana cuaca mendung memicu turunnya hujan sementara sprinkler dinonaktifkan.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|Sebelumnya: 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|Selanjutnya: 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]]

---

## 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)

### 8.1 Kompleksitas Inferensi Eksak: Enumerasi dan Kelemahan Skalabilitas NP-Hard
Tugas inferensi probabilistik formal adalah menghitung distribusi posterior $P(\mathbf{X} \mid \mathbf{e})$, di mana $\mathbf{X}$ adalah himpunan variabel kueri, $\mathbf{e}$ adalah vektor bukti penugasan, dan $\mathbf{Y}$ adalah himpunan variabel tersembunyi (*hidden / latent variables*).

Pendekatan paling naif adalah **Inferensi Melalui Enumerasi (*Inference by Enumeration*)**:
$$P(\mathbf{X} \mid \mathbf{e}) = \alpha \sum_{\mathbf{y}} P(\mathbf{X}, \mathbf{e}, \mathbf{y}) = \alpha \sum_{\mathbf{y}} \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$

*Keterangan Variabel:*
- $\alpha = 1 / P(\mathbf{e})$ : Konstanta normalisasi agar total probabilitas posterior bernilai 1.
- $\mathbf{y}$ : Konfigurasi nilai dari seluruh variabel yang tidak diobservasi dan tidak ditanyakan.

**Kelemahan Mendasar & Kompleksitas NP-Hard:**
Algoritma enumerasi melakukan kalkulasi berulang-ulang terhadap suku-suku probabilitas lokal yang identik. Pada graf jaringan terhubung arbitrer (*multiply connected networks*), Greg Cooper (1990) membuktikan secara formal bahwa persoalan inferensi eksak pada Jaringan Bayesian bersifat **NP-Hard**. Artinya, waktu komputasi akan meledak secara eksponensial seiring bertambahnya jumlah simpul $n$.

---

### 8.2 Algoritma Eliminasi Variabel (Variable Elimination)
Untuk mengatasi inefisiensi enumerasi, algoritma **Eliminasi Variabel (*Variable Elimination - VE*)** menerapkan paradigma **Pemrograman Dinamis (*Dynamic Programming*)**.

Prinsip dasarnya adalah mendorong operasi penjumlahan ($\sum$) sejauh mungkin ke dalam perkalian produk dengan memanfaatkan hukum distributif aljabar ($a \cdot b + a \cdot c = a(b + c)$). Variabel-variabel tersembunyi "dieliminasi" satu per satu melalui dua operasi matriks faktor:
1. **Perkalian Titik (*Pointwise Product of Factors*):** Menggabungkan dua atau lebih faktor probabilitas yang memiliki variabel bersama.
2. **Penjumlahan Marginal (*Summing Out / Marginalization*):** Menjumlahkan seluruh kemungkinan nilai dari variabel yang ingin dieliminasi dari suatu faktor.

Untuk topologi graf tanpa loop (*polytrees* / *singly connected networks*), algoritma Eliminasi Variabel bekerja dalam waktu polinomial yang linier terhadap ukuran jaringan $O(n)$. Namun untuk graf dengan banyak jalur siklis tak berarah, efisiensinya sangat bergantung pada urutan eliminasi variabel (*variable elimination ordering*).

---

### 8.3 Inferensi Pendekatan Berbasis Simulasi Stokastik: Prior Sampling & Rejection Sampling
Ketika struktur graf terlalu padat dan komputasi eksak menjadi tidak memungkinkan (*intractable*), para insinyur AI mengandalkan metode inferensi pendekatan berbasis **Simulasi Stokastik (Metode Monte Carlo)**.

#### A. Sampling Prior (Prior Sampling)
Sampel dibangkitkan dari simpul akar menuju simpul daun mengikuti urutan topologis graf. Setiap variabel di-sample secara acak proporsional terhadap probabilitas bersyarat lokal pada CPT-nya setelah nilai orang tuanya ditentukan.

#### B. Sampling Penolakan (Rejection Sampling) (Slide 20)
Digunakan untuk menghitung probabilitas bersyarat $P(\mathbf{X} \mid \mathbf{e})$:
1. Bangkitkan sampel lengkap $\mathbf{x} = (x_1, x_2, \dots, x_n)$ dari jaringan menggunakan *Prior Sampling*.
2. Periksa apakah nilai variabel pada sampel tersebut konsisten dengan bukti $\mathbf{e}$.
3. Jika **tidak konsisten**, sampel **ditolak mentah-mentah (*rejected*)**.
4. Jika **konsisten**, sampel **diterima (*accepted*)**, dan frekuensi kemunculan variabel target $\mathbf{X}$ dicatat.

**Kelemahan Kritis Rejection Sampling:**
Jika bukti $\mathbf{e}$ memuat banyak variabel atau merupakan kejadian yang sangat langka ($P(\mathbf{e}) \ll 0.001$), fraksi sampel yang diterima akan mendekati nol. Jutaan sampel dibuang percuma, menjadikan algoritma ini tidak efisien untuk kasus bukti kompleks.

---

### 8.4 Likelihood Weighting & Markov Chain Monte Carlo (MCMC / Gibbs Sampling)
Untuk mengatasi masalah penolakan sampel pada *Rejection Sampling*, dikembangkan dua teknik lanjutan:

#### A. Likelihood Weighting
Alih-alih menolak sampel yang tidak sesuai bukti, algoritma ini **memaksa (*clamps*)** variabel bukti bernilai sama persis dengan bukti observasi $\mathbf{e}$. Hanya variabel non-bukti yang di-sample secara acak. Sebagai kompensasi atas pemaksaan ini, setiap sampel diberi bobot numerik $w$:
$$w = \prod_{Z_i \in \mathbf{E}} P(Z_i = e_i \mid \text{Parents}(Z_i))$$
Distribusi posterior diestimasi dari jumlah akumulasi bobot tertimbang sampel yang terkumpul.

#### B. Gibbs Sampling (Markov Chain Monte Carlo - MCMC)
Algoritma MCMC tidak membangkitkan sampel baru dari awal pada setiap iterasi, melainkan melakukan penjelajahan acak (*random walk*) di dalam ruang keadaan. 

Pada **Gibbs Sampling**:
1. Seluruh variabel non-bukti diinisialisasi dengan nilai sembarang, sedangkan variabel bukti dikunci permanen pada nilainya.
2. Pada setiap langkah, algoritma memilih satu variabel non-bukti $X_i$ secara acak.
3. Variabel $X_i$ di-sample ulang bersyarat pada nilai terkini dari seluruh simpul di dalam **Markov Blanket**-nya:
   $$P(X_i \mid \text{MB}(X_i)) = \alpha P(X_i \mid \text{Parents}(X_i)) \prod_{Y_j \in \text{Children}(X_i)} P(Y_j \mid \text{Parents}(Y_j))$$
4. Rantai Markov ini terbukti secara teoritis akan mencapai distribusi stasioner (*stationary distribution*) yang identik dengan distribusi posterior sejati target kueri.

---

### 8.5 Panduan Praktis Pemilihan Algoritma Inferensi untuk Sistem Cerdas

| Karakteristik Masalah | Kompleksitas Graf | Algoritma yang Direkomendasikan | Alasan & Rasional Pemilihan |
| :--- | :--- | :--- | :--- |
| **Presisi Analitis Mutlak Diperlukan** | Graf Polytree (tanpa loop ganda) | **Eliminasi Variabel / Junction Tree** | Memberikan nilai eksak dalam waktu komputasi linier $O(n)$. |
| **Presisi Analitis pada Graf Siklis Kecil** | Multiply Connected ($n \le 25$) | **Variable Elimination (Urutan Heuristik Optimal)** | Masih dapat ditangani memori komputasi modern dengan eliminasi faktor cerdas. |
| **Jaringan Skala Besar, Bukti Sederhana** | Graf Padat ($n > 100$) | **Prior Sampling / Rejection Sampling** | Implementasi sangat mudah dan bebas dari masalah *numerical underflow*. |
| **Jaringan Skala Besar, Bukti Langka/Kompleks** | Graf Kompleks ($n > 100$, $P(\mathbf{e}) \approx 0$) | **Likelihood Weighting** | Mencegah pembuangan sampel acak; efisiensi sampling meningkat pesat. |
| **Jaringan Masif Berdimensi Sangat Tinggi** | Sistem Raksasa ($n > 1000$, misal bioinformatika) | **Gibbs Sampling (MCMC)** | Konvergensi cepat berbasis lokalisasi independensi *Markov Blanket*. |

> [!navigasi] Navigasi Subbab
> ⬅️ [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|Sebelumnya: 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---
"""

with open(target_path, "a", encoding="utf-8") as f:
    f.write(content)

print("Subbab 7 and 8 appended successfully.")
