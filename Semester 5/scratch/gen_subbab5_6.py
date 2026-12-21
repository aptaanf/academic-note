# -*- coding: utf-8 -*-
import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

content = r"""
## 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem

### 5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak
Studi kasus klasik yang diperkenalkan oleh Eugene Charniak (1991) dalam artikel seminalnya *"Bayesian Networks without Tears"* memodelkan dinamika keputusan keluarga dan perilaku anjing peliharaan mereka. 

![[ai-p11-charniak-dog-network-cpt-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Charniak Dog Problem
> 1. **Definisi Variabel Peubah Acak Biner:**
>    - $V_1$ (`family-out` / $fo$): Keluarga sedang bepergian meninggalkan rumah. Nilai: $\{fo, \neg fo\}$.
>    - $V_2$ (`bowel-problem` / $bp$): Anjing peliharaan sedang menderita gangguan pencernaan. Nilai: $\{bp, \neg bp\}$.
>    - $V_3$ (`light-on` / $lo$): Lampu teras rumah dalam keadaan menyala. Nilai: $\{lo, \neg lo\}$.
>    - $V_4$ (`dog-out` / $do$): Anjing peliharaan berada di halaman luar rumah. Nilai: $\{do, \neg do\}$.
>    - $V_5$ (`hear-bark` / $hb$): Terdengar suara anjing menggonggong dari luar rumah. Nilai: $\{hb, \neg hb\}$.
> 2. **Analisis Relasi Topologi Antarsimpul:**
>    - Simpul Akar: $V_1$ dan $V_2$ independen secara marjinal ($V_1 \perp V_2$).
>    - Koneksi Divergen pada $V_1$: $V_3 \leftarrow V_1 \to V_4$ (jika keluarga keluar, mereka menyalakan lampu teras dan mengeluarkan anjing).
>    - Koneksi Konvergen pada $V_4$: $V_1 \to V_4 \leftarrow V_2$ (anjing berada di luar bisa karena dikeluarkan keluarga atau karena sakit perut).
>    - Koneksi Linier pada $V_4$: $V_4 \to V_5$ (anjing di luar menyebabkan terdengarnya gonggongan).

---

### 5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap & Notasi V_1 hingga V_5
Berdasarkan spesifikasi masalah, himpunan parameter kuantitatif $\Theta$ didefinisikan sebagai berikut:

1. **Prior Simpul Akar:**
   - $P(V_1 = fo) = 0.15 \implies P(V_1 = \neg fo) = 0.85$
   - $P(V_2 = bp) = 0.01 \implies P(V_2 = \neg bp) = 0.99$

2. **CPT Simpul Lampu Teras ($V_3$):**
   - $P(V_3 = lo \mid V_1 = fo) = 0.60 \implies P(V_3 = \neg lo \mid V_1 = fo) = 0.40$
   - $P(V_3 = lo \mid V_1 = \neg fo) = 0.05 \implies P(V_3 = \neg lo \mid V_1 = \neg fo) = 0.95$

3. **CPT Simpul Anjing di Luar ($V_4$):**
   | $V_1$ (`family-out`) | $V_2$ (`bowel-problem`) | $P(V_4 = do \mid V_1, V_2)$ | $P(V_4 = \neg do \mid V_1, V_2)$ |
   | :---: | :---: | :---: | :---: |
   | $fo$ | $bp$ | $0.99$ | $0.01$ |
   | $fo$ | $\neg bp$ | $0.90$ | $0.10$ |
   | $\neg fo$ | $bp$ | $0.97$ | $0.03$ |
   | $\neg fo$ | $\neg bp$ | $0.30$ | $0.70$ |

4. **CPT Simpul Gonggongan Anjing ($V_5$):**
   - $P(V_5 = hb \mid V_4 = do) = 0.70 \implies P(V_5 = \neg hb \mid V_4 = do) = 0.30$
   - $P(V_5 = hb \mid V_4 = \neg do) = 0.01 \implies P(V_5 = \neg hb \mid V_4 = \neg do) = 0.99$

---

### 5.3 Perhitungan Probabilitas Marjinal: P(lo), P(do), dan P(hb)
Untuk melakukan inferensi umum, probabilitas tanpa syarat (marjinal) untuk simpul-simpul turunan harus dihitung secara rekursif menggunakan Aturan Probabilitas Total.

![[ai-p11-evidential-probability-charniak-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Kalkulasi Probabilitas Bukti pada Jaringan Charniak
> 1. **Alur Perhitungan Rekursif:**
>    - Perhitungan dimulai dari simpul hulu $V_3$ yang hanya bergantung pada $V_1$.
>    - Dilanjutkan ke simpul $V_4$ yang memerlukan dekomposisi terhadap dua simpul induk independen $V_1$ dan $V_2$.
>    - Diakhiri pada simpul daun $V_5$ yang hanya bergantung langsung pada status $V_4$.
> 2. **Signifikansi Asumsi Markov:**
>    - Asumsi independensi kondisional lokal memastikan bahwa variabel perantara merangkum seluruh pengaruh masa lalu, sehingga kalkulasi marjinal dapat dilakukan secara modular lapis demi lapis tanpa mengintegrasikan seluruh variabel jaringan sekaligus.

**Langkah 1: Menghitung Probabilitas Marjinal Lampu Menyala $P(V_3 = lo)$**
Karena $V_3$ hanya memiliki satu induk ($V_1$):
$$P(V_3) = P(V_3 \mid V_1) \cdot P(V_1) + P(V_3 \mid \neg V_1) \cdot P(\neg V_1)$$
$$P(V_3) = (0.60 \times 0.15) + (0.05 \times 0.85) = 0.0900 + 0.0425 = 0.1325$$

**Langkah 2: Menghitung Probabilitas Marjinal Anjing Berada di Luar $P(V_4 = do)$**
Simpul $V_4$ memiliki dua orang tua ($V_1$ dan $V_2$). Kita ekspansikan terhadap $V_1$ terlebih dahulu:
$$P(V_4) = P(V_4 \mid V_1) \cdot P(V_1) + P(V_4 \mid \neg V_1) \cdot P(\neg V_1)$$

Kita hitung suku bersyarat $P(V_4 \mid V_1)$ melalui marginalisasi terhadap $V_2$:
$$P(V_4 \mid V_1) = P(V_4 \mid V_1, V_2) \cdot P(V_2 \mid V_1) + P(V_4 \mid V_1, \neg V_2) \cdot P(\neg V_2 \mid V_1)$$
Karena $V_1 \perp V_2$, maka $P(V_2 \mid V_1) = P(V_2) = 0.01$ dan $P(\neg V_2 \mid V_1) = P(\neg V_2) = 0.99$:
$$P(V_4 \mid V_1) = (0.99 \times 0.01) + (0.90 \times 0.99) = 0.0099 + 0.8910 = 0.9009$$

Dengan cara yang sama, untuk suku $P(V_4 \mid \neg V_1)$:
$$P(V_4 \mid \neg V_1) = P(V_4 \mid \neg V_1, V_2) \cdot P(V_2) + P(V_4 \mid \neg V_1, \neg V_2) \cdot P(\neg V_2)$$
$$P(V_4 \mid \neg V_1) = (0.97 \times 0.01) + (0.30 \times 0.99) = 0.0097 + 0.2970 = 0.3067$$

Substitusikan kedua nilai bersyarat ke persamaan $P(V_4)$:
$$P(V_4) = (0.9009 \times 0.15) + (0.3067 \times 0.85) = 0.135135 + 0.260695 = 0.39583$$

**Langkah 3: Menghitung Probabilitas Marjinal Mendengar Gonggongan $P(V_5 = hb)$**
Simpul $V_5$ hanya dipengaruhi oleh $V_4$:
$$P(V_5) = P(V_5 \mid V_4) \cdot P(V_4) + P(V_5 \mid \neg V_4) \cdot P(\neg V_4)$$
Di mana $P(\neg V_4) = 1 - 0.39583 = 0.60417$:
$$P(V_5) = (0.70 \times 0.39583) + (0.01 \times 0.60417) = 0.277081 + 0.0060417 = 0.283123$$

---

### 5.4 Evaluasi Inferensi Diagnostik: Membedah Pertanyaan "Apakah Benar Jawabannya 0.34?"
Dalam slide perkuliahan Dr. Yeni Herdiyeni (Slide 19), diajukan pertanyaan diagnostik:
> *"Diketahui anjing berada di luar ($do = 1$), berapakah peluang bahwa keluarga sedang keluar rumah ($fo = 1$)? Apakah benar jawabannya $0.34$?"*

Slide 19 menyajikan perhitungan aproksimasi intuitif:
$$P(fo \mid do) \stackrel{?}{=} \frac{P(do \mid fo) \cdot P(fo)}{P(do)} \approx \frac{0.90 \times 0.15}{0.40} = \frac{0.135}{0.40} = 0.3375 \approx 0.34$$

**Dekonstruksi Kritis & Derivasi Eksak:**
Apakah jawaban $0.34$ tersebut benar secara presisi analitis? Mari kita telaah:
1. Nilai $P(do \mid fo)$ yang digunakan pada aproksimasi di atas ($0.90$) sebenarnya mengabaikan keberadaan gangguan pencernaan ($bp$). Nilai eksak dari $P(do \mid fo)$ setelah memperhitungkan $P(bp) = 0.01$ adalah **$0.9009$** (sebagaimana diturunkan pada Subbab 5.3).
2. Nilai $P(do) = 0.40$ pada aproksimasi hanyalah pembulatan kasar dari nilai marjinal eksak **$0.39583$**.

Mari kita hitung menggunakan nilai analitis eksak:
$$P(fo \mid do) = \frac{P(do \mid fo) \cdot P(fo)}{P(do)} = \frac{0.9009 \times 0.15}{0.39583} = \frac{0.135135}{0.39583} \approx 0.341396$$

**Kesimpulan Evaluasi:**
- Nilai eksak dari probabilitas diagnostik tersebut adalah **$0.3414$** ($34.14\%$).
- Angka $0.34$ adalah aproksimasi yang sangat baik, namun dosen pengampu menyisipkan pertanyaan tersebut untuk menguji apakah mahasiswa mampu membedakan estimasi heuristik kasar dengan kalkulasi rantai probabilitas formal!

**Verifikasi Menggunakan Simulasi Rejection Sampling (Slide 20):**
Slide 20 memperlihatkan bagaimana estimasi diagnostik dilakukan melalui pendekatan simulasi (*empirical sampling*):
- Dari 10 kasus acak yang dihasilkan generator simulasi, sistem memeriksa status bukti $V_4$ (`dog-out`).
- Kasus dengan `dog-out = 0` ditolak (*rejected*), yaitu kasus 1, 2, 5, 6, 8.
- Kasus dengan `dog-out = 1` diterima (*accepted*), yaitu kasus 3, 4, 7, 9, 10 (total 5 kasus).
- Di antara 5 kasus yang diterima, dihitung frekuensi kemunculan target `family-out`:
  - `family-out = 0` : 3 kasus (frekuensi $3/5 = 0.60$)
  - `family-out = 1` : 2 kasus (frekuensi $2/5 = 0.40$)
- Pada sampel kecil ($N = 10$), estimasi menghasilkan $0.40$. Berdasarkan Hukum Bilangan Besar (*Law of Large Numbers*), jika jumlah sampel $N \to \infty$, frekuensi sampel yang diterima akan berkonvergensi tepat ke nilai analitis eksak $0.3414$.

---

### 5.5 Evaluasi Inferensi Kausal: P(do | fo) dan P(do | bp)
Inferensi kausal menghitung probabilitas akibat jika penyebabnya diketahui secara langsung (Slide 24).

**Kasus A: Probabilitas anjing di luar jika keluarga diketahui bepergian ($P(do \mid fo)$)**
$$P(do \mid fo) = P(do \mid fo, bp) \cdot P(bp) + P(do \mid fo, \neg bp) \cdot P(\neg bp)$$
$$P(do \mid fo) = (0.99 \times 0.01) + (0.90 \times 0.99) = 0.0099 + 0.8910 = 0.9009 \approx 0.90$$

**Kasus B: Probabilitas anjing di luar jika anjing diketahui mengalami gangguan usus ($P(do \mid bp)$)**
$$P(do \mid bp) = P(do \mid bp, fo) \cdot P(fo) + P(do \mid bp, \neg fo) \cdot P(\neg fo)$$
$$P(do \mid bp) = (0.99 \times 0.15) + (0.97 \times 0.85) = 0.1485 + 0.8245 = 0.9730$$

*Interpretasi Fisis:* Adanya masalah pencernaan pada anjing ($bp$) memberikan dorongan kausal yang lebih kuat bagi anjing untuk berada di luar ($97.3\%$) dibandingkan sekadar faktor kepergian keluarga ($90.09\%$).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|Sebelumnya: 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|Selanjutnya: 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]]

---

## 6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker

### 6.1 Topologi Jaringan Medis 7 Variabel
Studi kasus kedua mengkaji representasi pengetahuan klinis untuk mendiagnosis kanker ganas (*malignant cancer*) berdasarkan faktor demografi, perilaku, paparan lingkungan, dan tanda klinis (Slide 10, 15, 27–29).

![[ai-p11-cancer-causal-dag-05.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jaringan Bayesian Diagnostik Onkologi
> 1. **Dekomposisi Simpul 7 Variabel:**
>    - Simpul Demografis Hulu: `Age` ($A$) dan `Gender` ($G$). Keduanya tidak memiliki orang tua.
>    - Simpul Faktor Risiko / Etiologi: `Exposure to Toxics` ($E$) dipengaruhi oleh `Age`; `Smoking` ($S$) dipengaruhi bersama oleh `Age` dan `Gender`.
>    - Simpul Patologi Utama (Hub Kanker): `Cancer` ($C$) memiliki dua orang tua langsung: `Exposure to Toxics` dan `Smoking`.
>    - Simpul Manifestasi Klinis / Gejala Hilir: `Serum Calcium` ($SC$) dan `Lung Tumor` ($L$) merupakan anak langsung dari `Cancer`.
> 2. **Karakteristik Jalur Komunikasi:**
>    - Simpul `Cancer` bertindak sebagai *collider* bagi faktor risiko ($E \to C \leftarrow S$), sekaligus bertindak sebagai *common cause* bagi manifestasi klinis ($SC \leftarrow C \to L$).
> 3. **Implikasi Teknis:**
>    - Topologi ini secara elegan memadukan struktur divergen (mirip Naïve Bayes di hilir) dan konvergen (memicu fenomena *explaining away* di hulu) dalam satu kerangka kerja terpadu.

---

### 6.2 Analisis Independensi Marjinal vs Kondisional (Age ⊥ Gender, SC ⊥ L | Cancer)
Melalui inspeksi graf DAG, kita dapat mendeduksi pernyataan independensi fundamental:

1. **Independensi Marjinal Demografi ($Age \perp Gender$):**
   - Tidak ada busur yang menghubungkan simpul `Age` dan `Gender`, dan keduanya tidak memiliki orang tua bersama.
   - Oleh karena itu, $Age$ dan $Gender$ saling independen secara marjinal (Slide 11):
     $$P(A, G) = P(A) \cdot P(G)$$
     $$P(A \mid G) = P(A) \quad \text{dan} \quad P(G \mid A) = P(G)$$

2. **Independensi Kondisional Patologi ($Cancer \perp \{Age, Gender\} \mid \{Smoking, Exposure\}$):**
   - Jalur dari simpul demografi ($A, G$) menuju $Cancer$ seluruhnya melewati $Smoking$ dan $Exposure to Toxics$ (Slide 12).
   - Jika status merokok dan paparan toksin pasien telah diobservasi, simpul-simpul perantara ini memblokir pengaruh langsung usia dan jenis kelamin terhadap kanker:
     $$P(C \mid A, G, S, E) = P(C \mid S, E)$$

3. **Independensi Kondisional Manifestasi Klinis ($SC \perp L \mid Cancer$):**
   - Simpul $Cancer$ bertindak sebagai simpul divergen (*common cause*) bagi `Serum Calcium` dan `Lung Tumor` (Slide 13).
   - Diberikan diagnosis status kanker pasien ($C$), informasi mengenai tingginya kalsium serum tidak memberikan informasi tambahan mengenai keberadaan tumor paru-paru:
     $$P(L \mid SC, C) = P(L \mid C)$$
   - Ini membuktikan secara langsung bahwa sub-graf hilir beroperasi persis mengikuti prinsip Naïve Bayes jika simpul penyakit diketahui!

---

### 6.3 Eksplanasi Fenomena Explaining Away pada Kanker: Riwayat Merokok Mereduksi Hipotesis Toksin
Salah satu daya tarik terbesar dari Jaringan Bayesian adalah kemampuannya meniru intuisi dokter ahli melalui fenomena **Explaining Away** (Slide 14 & 29).

1. **Kondisi Awal (Tanpa Informasi):**
   - Paparan bahan kimia beracun ($E$) dan perilaku merokok ($S$) saling independen ($E \perp S$). Mengetahui seseorang merokok tidak memberi informasi apakah pabrik tempat kerjanya tercemar zat toksik.
2. **Kondisi Observasi Gejala ($Tumor = \text{true}$):**
   - Jika dokter menemukan adanya tumor paru-paru pada hasil rontgen, inferensi diagnostik menjalar ke atas: keyakinan bahwa pasien mengidap kanker ($C$) meningkat tajam.
   - Karena kanker terkonfirmasi, peluang bahwa pasien merupakan perokok berat ($P(S = \text{heavy} \mid C)$) dan peluang pasien terpapar racun ($P(E = \text{heavy} \mid C)$) **sama-sama melonjak naik**.
3. **Kondisi Intervensi Bukti Tambahan ($Smoking = \text{heavy}$):**
   - Dokter kemudian mewawancarai pasien dan menemukan fakta bahwa pasien merokok 3 bungkus per hari selama 30 tahun.
   - Fakta merokok berat ini sudah "cukup kuat untuk menjelaskan (*explains away*)" mengapa pasien menderita kanker paru-paru.
   - Konsekuensinya, kebutuhan logis untuk mencurigai bahwa pasien terpapar zat kimia industri berbahaya langsung **merosot turun kembali**:
     $$P(E = \text{heavy} \mid C = \text{malignant}) > P(E = \text{heavy} \mid C = \text{malignant}, S = \text{heavy})$$
   - Model logika linier atau korelasi statistik sederhana tidak mampu memodelkan dinamika penalaran dinamis seperti ini!

---

### 6.4 Penurunan Rumus Faktorisasi Probabilitas Gabungan Penuh 7 Variabel
Berdasarkan Teorema Faktorisasi Jaringan Bayesian, distribusi probabilitas gabungan dari seluruh 7 variabel pada jaringan medis diturunkan secara kanonikal sebagai perkalian probabilitas lokal bersyarat pada orang tuanya (Slide 15):

$$P(A, G, E, S, C, L, SC) = P(A) \cdot P(G) \cdot P(E \mid A) \cdot P(S \mid A, G) \cdot P(C \mid E, S) \cdot P(SC \mid C) \cdot P(L \mid C)$$

*Keterangan Suku Faktorisasi:*
- $P(A)$ : Probabilitas prior distribusi usia pasien.
- $P(G)$ : Probabilitas prior distribusi jenis kelamin.
- $P(E \mid A)$ : Peluang paparan toksin bersyarat pada usia.
- $P(S \mid A, G)$ : Peluang merokok bersyarat pada kelompok usia dan jenis kelamin.
- $P(C \mid E, S)$ : Peluang timbulnya kanker bersyarat pada interaksi paparan toksin dan riwayat merokok.
- $P(SC \mid C)$ : Peluang peningkatan kalsium serum bersyarat pada kondisi kanker.
- $P(L \mid C)$ : Peluang terbentuknya nodul tumor paru-paru bersyarat pada kondisi kanker.

---

### 6.5 Simulasi Inferensi Prediktif dan Inferensi Gabungan
Jaringan medis ini mendukung dua skenario penalaran klinis yang berbobot:

1. **Inferensi Prediktif (Slide 27):**
   > *"Seberapa besar kemungkinan seorang pria lanjut usia mengidap kanker ganas?"*
   > $$P(C = \text{malignant} \mid Age > 60, Gender = \text{male})$$
   Inferensi ini mengalirkan bukti secara *top-down*: bukti demografi mengestimasi peluang merokok dan paparan toksin, yang selanjutnya mengakumulasikan risiko terbentuknya kanker.

2. **Inferensi Gabungan / Campuran (Slide 28):**
   > *"Seberapa besar kemungkinan seorang pria lanjut usia yang terbukti memiliki kadar kalsium serum tinggi menderita kanker ganas?"*
   > $$P(C = \text{malignant} \mid Age > 60, Gender = \text{male}, Serum Calcium = \text{high})$$
   Inferensi ini memadukan bukti kausal hulu ($Age, Gender$) dengan bukti diagnostik hilir ($Serum Calcium$). Pengamatan kalsium tinggi secara masif mempersempit distribusi posterior menuju kelas ganas, memperlihatkan integrasi multi-bukti yang optimal.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|Sebelumnya: 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|Selanjutnya: 7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]]

---
"""

with open(target_path, "a", encoding="utf-8") as f:
    f.write(content)

print("Subbab 5 and 6 appended successfully.")
