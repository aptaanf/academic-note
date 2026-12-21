---
title: "Bayesian Network (Probabilistic Graphical Models & Inferensi)"
course: "AI"
meeting: "K10"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-12
---

# K10: Bayesian Network (Graf Peluang & Inferensi Kausal)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K9_Naive_Bayes|K9: Naïve Bayes (Klasifikasi Probabilistik & Laplace Smoothing)]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[K11_Learning_from_Observation|K11: Learning from Observation]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-10 membahas **Bayesian Network (BN)** sebagai model graf probabilistik (**Probabilistic Graphical Model** / PGM) berbentuk **Directed Acyclic Graph (DAG)** yang memodelkan ketergantungan kausal dan *conditional independence* antar-peubah acak tanpa batasan asumsi saling bebas penuh seperti pada *Naïve Bayes*. Materi mencakup anatomi graf DAG dan **Conditional Probability Table (CPT)**, analisis tiga pola koneksi dasar (**Linear**, **Converging**, dan **Diverging**), faktorisasi distribusi peluang gabungan (*Chain Rule* BN), serta empat jenis penalaran inferensi (**Diagnostic**, **Causal/Predictive**, **Intercausal / *Explaining Away***, dan **Mixed/Combined**). Konsep perhitungan eksak didemonstrasikan melalui jaringan *Charniak* (`family-out`–`hear-bark`), jaringan medis *Cancer*, dan studi kasus bertingkat *Rain–Sprinkler–Wet Grass–Cloudy*.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Definisi, Struktur DAG, & Perbandingan dengan Naïve Bayes|1. Definisi, Struktur DAG, & Perbandingan dengan Naïve Bayes]]
>   - [[#1.1 Definisi, Interpretasi, & Domain Aplikasi Bayesian Network|1.1 Definisi, Interpretasi, & Domain Aplikasi Bayesian Network]]
>   - [[#1.2 Naïve Bayes vs Bayesian Network & Struktur CPT (Contoh Charniak)|1.2 Naïve Bayes vs Bayesian Network & Struktur CPT (Contoh Charniak)]]
> - [[#2. Asumsi Independensi, Tiga Tipe Koneksi, & Faktorisasi Peluang Gabungan|2. Asumsi Independensi, Tiga Tipe Koneksi, & Faktorisasi Peluang Gabungan]]
>   - [[#2.1 Tiga Tipe Koneksi Dasar (Linear, Converging, & Diverging)|2.1 Tiga Tipe Koneksi Dasar (Linear, Converging, & Diverging)]]
>   - [[#2.2 Jaringan Medis Kanker & Fenomena Explaining Away|2.2 Jaringan Medis Kanker & Fenomena Explaining Away]]
>   - [[#2.3 Chain Rule Bayesian Network (Joint Probability Distribution)|2.3 Chain Rule Bayesian Network (Joint Probability Distribution)]]
> - [[#3. Empat Jenis Inferensi pada Bayesian Network|3. Empat Jenis Inferensi pada Bayesian Network]]
>   - [[#3.1 Taksonomi Empat Tipe Penalaran (Diagnostic, Causal, Intercausal, Mixed)|3.1 Taksonomi Empat Tipe Penalaran (Diagnostic, Causal, Intercausal, Mixed)]]
>   - [[#3.2 Perhitungan Probabilitas Marjinal & Inferensi Diagnostik (Jaringan Charniak)|3.2 Perhitungan Probabilitas Marjinal & Inferensi Diagnostik (Jaringan Charniak)]]
>   - [[#3.3 Inferensi Kausal (Top-Down) pada Jaringan Charniak|3.3 Inferensi Kausal (Top-Down) pada Jaringan Charniak]]
> - [[#4. Studi Kasus Latihan: Rain, Sprinkler, Wet Grass, & Cloudy|4. Studi Kasus Latihan: Rain, Sprinkler, Wet Grass, & Cloudy]]
>   - [[#4.1 Model 2-Node (Rain -> Wet Grass) & Diagnosis Dasar|4.1 Model 2-Node (Rain -> Wet Grass) & Diagnosis Dasar]]
>   - [[#4.2 Model 3-Node (Sprinkler -> Wet Grass <- Rain) & Explaining Away|4.2 Model 3-Node (Sprinkler -> Wet Grass <- Rain) & Explaining Away]]
>   - [[#4.3 Model 4-Node (Cloudy -> Sprinkler & Rain -> Wet Grass)|4.3 Model 4-Node (Cloudy -> Sprinkler & Rain -> Wet Grass)]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Definisi, Struktur DAG, & Perbandingan dengan Naïve Bayes

### 1.1 Definisi, Interpretasi, & Domain Aplikasi Bayesian Network

**Bayesian Network (BN)**—yang juga dikenal dengan istilah *belief networks*, *knowledge maps*, atau *probabilistic causal networks*—merupakan salah satu teknik inferensi utama dalam kecerdasan buatan yang memakai **graf peluang (*Probabilistic Graphical Model*)** untuk merepresentasikan sekumpulan peubah acak beserta ketergantungan bersyarat di antara mereka.

Secara struktural, sebuah Bayesian Network terdiri atas dua komponen utama:
1. **Komponen Kualitatif (Graf Berarah Asiklik / *Directed Acyclic Graph* — DAG):**
   - **Simpul (*Node*):** Merepresentasikan peubah acak (*random variables*).
   - **Sisi Berarah (*Directed Edge*):** Merepresentasikan hubungan relasi sebab-akibat atau ketergantungan probabilistik langsung dari simpul induk (*parent*) menuju simpul anak (*child*), tanpa membentuk siklus tertutup (*acyclic*).
2. **Komponen Kuantitatif (*Conditional Probability Table* — CPT):**
   - Setiap simpul $X_i$ dilengkapi tabel distribusi peluang bersyarat $P(X_i \mid \text{Parents}(X_i))$ yang mengkuantifikasi seberapa kuat pengaruh induk terhadap simpul tersebut.

![[ai-k10-traffic-causal-dag-01.png]]

**Analisis Teknis Diagram (DAG Lalu Lintas Jalan Raya):**
- **Simpul Akar (*Root Nodes*):** `rush hour` dan `bad weather` merupakan variabel penyebab independen tanpa panah masuk.
- **Relasi Kausal Berantai & Konvergen:** `bad weather` memicu peningkatan peluang `accident` (*linear/causal chain* menuju `sirens`), sementara `rush hour`, `bad weather`, dan `accident` secara bersama-sama memengaruhi peluang terjadinya `traffic jam`.
- **Implikasi:** Keberadaan `sirens` bergantung langsung pada `accident`, bukan secara langsung pada `rush hour`.

Bayesian Network memiliki **dua cara interpretasi utama** sekaligus:
- **Interpretasi Kausal (*Causal*):** Digunakan untuk memodelkan situasi nyata di mana hubungan sebab-akibat berperan penting, tetapi pemahaman kita tentang mekanisme fisiknya belum lengkap (bersifat *uncertain*), sehingga harus dideskripsikan secara probabilistik.
- **Interpretasi Probabilistik (*Probabilistic*):** Memungkinkan agen menghitung probabilitas bersyarat (*posterior*) dari simpul-simpul tak teramati di dalam jaringan apabila sebagian nilai simpul lain (*evidence*) telah diketahui.

Dalam praktiknya, Bayesian Network diterapkan luas pada sepuluh domain strategis: *Gene Regulatory Networks*, *Document Classification*, *Medicine* (diagnosis klinis), *Biomonitoring*, *Information Retrieval*, *Semantic Search*, *Image Processing*, *Spam Filter*, *Turbo Code* (dekoding sinyal), dan *System Biology*.

### 1.2 Naïve Bayes vs Bayesian Network & Struktur CPT (Contoh Charniak)

Perbedaan mendasar antara model **Naïve Bayes** dan **Bayesian Network** terletak pada bagaimana keduanya memodelkan korelasi antar-variabel fitur:

![[ai-k10-nb-vs-bn-structure-02.png]]

| Aspek Perbandingan | Naïve Bayes | Bayesian Network |
| :--- | :--- | :--- |
| **Topologi Graf** | Struktur bintang dangkal: satu kelas akar $C$ menunjuk langsung ke semua fitur $x_1, \dots, x_d$. | **Directed Acyclic Graph (DAG)** bebas-siklus dengan kedalaman dan relasi multi-lapis yang fleksibel. |
| **Asumsi Antar-Variabel** | Seluruh fitur $x_1, \dots, x_d$ diasumsikan **saling bebas (*independent*)** bersyarat kelas $C$; tidak ada korelasi langsung antar-fitur. | Variabel masukan maupun perantara **bisa saling bergantung (*dependent*)**; ketiadaan sisi menyandikan *conditional independence*. |
| **Makna Sisi (*Edge*)** | Hanya memodelkan $p(x_i \mid C)$ dari kelas ke fitur. | Merepresentasikan relasi kausal dan pola *conditional independence* antar-variabel di seluruh graf. |

Sebagai model referensi standar dari **Eugene Charniak**, perhatikan jaringan **5 peubah acak biner** berikut beserta parameter CPT lengkapnya:

![[ai-k10-charniak-bn-cpt-03.png]]

**Analisis Teknis Diagram (Bayesian Network Charniak & CPT Lengkap):**
- **Variabel Akar (*Prior Probabilities*):**
  - $P(\text{fo}) = 0{,}15$ (*family-out*), sehingga $P(\neg\text{fo}) = 0{,}85$.
  - $P(\text{bp}) = 0{,}01$ (*bowel-problem*), sehingga $P(\neg\text{bp}) = 0{,}99$.
- **Simpul Anak Berinduk Tunggal:**
  - `light-on` ($\text{lo}$) hanya bergantung pada `fo`: $P(\text{lo} \mid \text{fo}) = 0{,}6$, $P(\text{lo} \mid \neg\text{fo}) = 0{,}05$.
  - `hear-bark` ($\text{hb}$) hanya bergantung pada `do`: $P(\text{hb} \mid \text{do}) = 0{,}7$, $P(\text{hb} \mid \neg\text{do}) = 0{,}01$.
- **Simpul Anak Berinduk Ganda (`dog-out` / `do`):**
  - Dipengaruhi oleh `fo` dan `bp`, sehingga CPT-nya memiliki $2^2 = 4$ kombinasi kondisi induk:
    - $P(\text{do} \mid \text{fo}, \text{bp}) = 0{,}99$
    - $P(\text{do} \mid \text{fo}, \neg\text{bp}) = 0{,}90$
    - $P(\text{do} \mid \neg\text{fo}, \text{bp}) = 0{,}97$
    - $P(\text{do} \mid \neg\text{fo}, \neg\text{bp}) = 0{,}30$
- **Efisiensi Parameter:** Tanpa struktur graf, distribusi gabungan 5 variabel biner memerlukan $2^5 - 1 = 31$ parameter bebas; dengan Bayesian Network, total entri probabilitas bebas yang dibutuhkan cukup $1 + 1 + 2 + 4 + 2 = 10$ parameter.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Asumsi Independensi, Tiga Tipe Koneksi, & Faktorisasi Peluang Gabungan|Selanjutnya: 2. Asumsi Independensi & Faktorisasi]]

---

## 2. Asumsi Independensi, Tiga Tipe Koneksi, & Faktorisasi Peluang Gabungan

### 2.1 Tiga Tipe Koneksi Dasar (Linear, Converging, & Diverging)

Aliran informasi probabilistik (ketergantungan vs independensi) antar-simpul dalam sebuah DAG ditentukan oleh **tiga pola koneksi dasar (*triples*)** yang menjadi pondasi aturan *d-separation*:

![[ai-k10-bn-connection-types-04.png]]

**Analisis Teknis Diagram (Tiga Tipe Koneksi dalam Bayesian Network):**

| Tipe Koneksi | Struktur Graf | Kondisi Awal (Variabel Tengah $b$ Tak Diamati) | Saat Variabel Tengah $b$ Diamati (Diketahui) | Contoh pada Jaringan Charniak |
| :--- | :---: | :--- | :--- | :--- |
| **Linear Connection** (*Causal Chain*) | $a \to b \to c$ | Kedua ujung ($a$ dan $c$) **saling bergantung (*dependent*)** karena pengaruh $a$ mengalir melewati $b$ ke $c$. | Pengamatan $b$ **memblokir** jalur sehingga $a$ dan $c$ menjadi **independen bersyarat** ($a \perp c \mid b$). | $\text{family-out} \to \text{dog-out} \to \text{hear-bark}$ |
| **Converging Connection** (*V-Structure / Collider*) | $a \to b \leftarrow c$ | Kedua ujung ($a$ dan $c$) **saling bebas (*independent*)** ($a \perp c$) karena panah bertabrakan di $b$. | Pengamatan $b$ (atau turunannya) **membuka** jalur sehingga $a$ dan $c$ menjadi **bergantung (*dependent*)** (*explaining away*). | $\text{family-out} \to \text{dog-out} \leftarrow \text{bowel-problem}$ |
| **Diverging Connection** (*Common Cause*) | $a \leftarrow b \to c$ | Kedua anak ($a$ dan $c$) **saling bergantung (*dependent*)** karena berbagi penyebab yang sama ($b$). | Pengamatan $b$ **memisahkan** kedua cabang sehingga $a$ dan $c$ menjadi **independen bersyarat** ($a \perp c \mid b$). | $\text{light-on} \leftarrow \text{family-out} \to \text{dog-out}$ |

### 2.2 Jaringan Medis Kanker & Fenomena Explaining Away

Pertimbangkan graf representasi pengetahuan medis dengan 7 peubah acak berikut: **Age ($A$)**, **Gender ($G$)**, **Exposure to Toxics ($E$)**, **Smoking ($S$)**, **Cancer ($C$)**, **Serum Calcium ($SC$)**, dan **Lung Tumor ($L$)**.

![[ai-k10-cancer-bn-topology-05.png]]

Melalui topologi graf di atas, kita dapat membaca empat properti independensi secara langsung:

1. **Marginal Independence (*Independensi Mutlak*):**
   Simpul akar `Age` ($A$) dan `Gender` ($G$) tidak memiliki induk bersama maupun sisi penghubung:
   $$A \perp G \iff P(A \mid G) = P(A), \quad P(G \mid A) = P(G), \quad P(A, G) = P(A)P(G)$$
2. **Conditional Independence melalui Induk Perantara (*Markov Condition*):**
   Pada subgraf tanpa jalur eksternal selain perantara `Smoking` ($S$) (yaitu rantai $A, G \to S \to C$), mengetahui status `Smoking` membuat `Cancer` independen terhadap `Age` dan `Gender`:
   $$P(C \mid A, G, S) = P(C \mid S) \iff C \perp A, G \mid S$$
   *(Catatan: Pada graf lengkap 7 node, $A$ juga terhubung ke $C$ melalui $E$, sehingga pemblokiran penuh jalur antara $A$ dan $C$ mensyaratkan kondisi $S$ dan $E$ secara bersamaan).*
3. **Pola Naïve Bayes (*Diverging Connection*):**
   Pada subgraf $SC \leftarrow C \to L$, `Serum Calcium` dan `Lung Tumor` sama-sama merupakan akibat dari `Cancer`. Jika `Cancer` ($C$) diketahui, kedua gejala menjadi independen bersyarat:
   $$P(L \mid SC, C) = P(L \mid C) \iff L \perp SC \mid C$$
4. **Fenomena *Explaining Away* (*Converging Connection*):**
   Pada struktur $E \to C \leftarrow S$, sebelum status kanker diketahui, paparan racun ($E$) dan kebiasaan merokok ($S$) saling bebas ($E \perp S$). Namun, begitu diketahui pasien menderita kanker ganas ($C = \text{malignant}$), kedua penyebab ini bersaing menjelaskan akibat yang sama sehingga menjadi **dependen**:
   $$P(E = \text{heavy} \mid C = \text{malignant}) > P(E = \text{heavy} \mid C = \text{malignant}, S = \text{heavy})$$
   *Interpretasi:* Jika kanker telah diamati dan kemudian kita mengetahui pasien adalah perokok berat ($S = \text{heavy}$), maka merokok sudah "menjelaskan" kemunculan kanker tersebut—sehingga peluang bahwa pasien juga terpapar racun berat ($E = \text{heavy}$) menurun kembali.

### 2.3 Chain Rule Bayesian Network (Joint Probability Distribution)

Berkat asumsi Markov lokal (setiap simpul hanya bergantung secara bersyarat pada himpunan induk langsungnya given non-keturunannya), **Distribusi Peluang Gabungan Penuh (*Full Joint Probability Distribution*)** dari sebuah Bayesian Network selalu dapat difaktorkan menjadi hasil kali peluang bersyarat lokal tiap simpul:

$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^{n} P\bigl(X_i \mid \text{Parents}(X_i)\bigr)$$

Untuk jaringan kanker 7 node di atas, faktorisasi *Chain Rule*-nya adalah:

$$P(A, G, E, S, C, L, SC) = P(A) \cdot P(G) \cdot P(E \mid A) \cdot P(S \mid A, G) \cdot P(C \mid E, S) \cdot P(SC \mid C) \cdot P(L \mid C)$$

*Keterangan:*
- $X_i$ : Peubah acak ke-$i$ dalam graf DAG ($i \in \{1, \dots, n\}$).
- $\text{Parents}(X_i)$ : Himpunan simpul induk yang memiliki panah langsung menuju $X_i$ (bernilai himpunan kosong $\emptyset$ untuk simpul akar seperti $A$ dan $G$).
- $A, G, E, S, C, SC, L$ : Berturut-turut menyatakan *Age*, *Gender*, *Exposure to Toxics*, *Smoking*, *Cancer*, *Serum Calcium*, dan *Lung Tumor*.

> [!navigasi] Navigasi Subbab
> [[#1. Definisi, Struktur DAG, & Perbandingan dengan Naïve Bayes|Sebelumnya: 1. Definisi & Struktur DAG]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Empat Jenis Inferensi pada Bayesian Network|Selanjutnya: 3. Empat Jenis Inferensi BN]]

---

## 3. Empat Jenis Inferensi pada Bayesian Network

### 3.1 Taksonomi Empat Tipe Penalaran (Diagnostic, Causal, Intercausal, Mixed)

Berdasarkan posisi simpul bukti (*evidence* $E$) dan simpul target (*query* $Q$) terhadap arah panah kausal, terdapat **empat jenis inferensi** pada Bayesian Network:

![[ai-k10-four-reasoning-types-06.png]]

```mermaid
flowchart LR
    BN["Jenis Inferensi BN"] --> D["1. Diagnostic (Bottom-Up)<br/>Akibat (E) → Penyebab (Q)"]
    BN --> C["2. Causal / Predictive (Top-Down)<br/>Penyebab (E) → Akibat (Q)"]
    BN --> I["3. Intercausal (Explaining Away)<br/>Akibat (E1) + Penyebab Lain (E2) → Penyebab (Q)"]
    BN --> M["4. Mixed / Combined<br/>Gabungan Bukti Penyebab & Akibat → Target (Q)"]
```

**Analisis Teknis Empat Tipe Penalaran:**
1. **Diagnostic Inference (*Bottom-Up Reasoning*):** Menalar **berlawanan arah panah** untuk mengestimasi peluang penyebab ($Q$) berdasarkan bukti akibat ($E$), misalnya $P(\text{family-out} \mid \text{dog-out})$ atau mendiagnosis penyakit dari gejala klinis.
2. **Causal / Predictive Inference (*Top-Down Reasoning*):** Menalar **searah panah kausal** untuk memprediksi peluang akibat ($Q$) berdasarkan bukti penyebab ($E$). Contoh jaringan medis: *"Seberapa besar peluang pria lanjut usia terkena kanker ganas?"* $\to P(C = \text{malignant} \mid \text{Age} > 60, \text{Gender} = \text{male})$.
3. **Intercausal Inference (*Explaining Away*):** Melibatkan dua atau lebih penyebab ($P, S$) yang bersaing menjelaskan satu akibat bersama ($C$). Saat akibat $C$ diamati, informasi tentang penyebab satu ($S$) memengaruhi peluang penyebab lainnya ($P$). Contoh medis: melihat `Lung Tumor` menaikkan peluang `Smoking` maupun `Exposure to Toxics`; ketika dikonfirmasi pasien `Heavy Smoking`, peluang `Exposure to Toxics` kembali turun.
4. **Mixed / Combined Inference:** Menggabungkan penalaran *top-down* dan *bottom-up* secara serentak menggunakan bukti dari simpul induk maupun simpul anak. Contoh medis: *"Seberapa besar peluang pasien pria lanjut usia (penyebab) dengan kadar Serum Calcium tinggi (akibat) menderita kanker ganas?"* $\to P(C = \text{malignant} \mid \text{Age} > 60, \text{Gender} = \text{male}, \text{Serum Calcium} = \text{high})$.

### 3.2 Perhitungan Probabilitas Marjinal & Inferensi Diagnostik (Jaringan Charniak)

Misalkan pada jaringan Charniak kita memberi notasi indeks: $V_1 = \text{family-out (fo)}$, $V_2 = \text{bowel-problem (bp)}$, $V_3 = \text{light-on (lo)}$, $V_4 = \text{dog-out (do)}$, dan $V_5 = \text{hear-bark (hb)}$.

#### A. Perhitungan Probabilitas Marjinal secara Rekursif (Hukum Probabilitas Total)

Dimulai dari simpul teratas menggunakan asumsi Markov lokal ($V_1 \perp V_2 \implies P(V_2 \mid V_1) = P(V_2) = 0{,}01$):

1. **Peluang $P(V_3) = P(\text{lo})$:**
   $$P(V_3) = P(V_3 \mid V_1) P(V_1) + P(V_3 \mid \neg V_1) P(\neg V_1) = 0{,}6(0{,}15) + 0{,}05(0{,}85) = 0{,}1325$$
2. **Peluang Bersyarat Antara $P(V_4 \mid V_1)$ dan $P(V_4 \mid \neg V_1)$:**
   $$P(V_4 \mid V_1) = P(V_4 \mid V_1, V_2) P(V_2) + P(V_4 \mid V_1, \neg V_2) P(\neg V_2) = 0{,}99(0{,}01) + 0{,}90(0{,}99) = 0{,}9009$$
   $$P(V_4 \mid \neg V_1) = P(V_4 \mid \neg V_1, V_2) P(V_2) + P(V_4 \mid \neg V_1, \neg V_2) P(\neg V_2) = 0{,}97(0{,}01) + 0{,}30(0{,}99) = 0{,}3067$$
3. **Peluang Marjinal $P(V_4) = P(\text{do})$:**
   $$P(V_4) = P(V_4 \mid V_1) P(V_1) + P(V_4 \mid \neg V_1) P(\neg V_1) = 0{,}9009(0{,}15) + 0{,}3067(0{,}85) = 0{,}39583$$
4. **Peluang Marjinal $P(V_5) = P(\text{hb})$:**
   $$P(V_5) = P(V_5 \mid V_4) P(V_4) + P(V_5 \mid \neg V_4) P(\neg V_4) = 0{,}7(0{,}39583) + 0{,}01(0{,}60417) = 0{,}283123$$

#### B. Evaluasi Jawaban Diagnostik $P(\text{fo} \mid \text{do})$

Pada slide contoh diagnostik ditanyakan: *"Given that the dog is out, what's the probability that the family is out?"*, dengan hitungan ringkas di slide:

$$P(\text{fo} \mid \text{do}) = \frac{P(\text{do} \mid \text{fo}) P(\text{fo})}{P(\text{do})} = \frac{0{,}90(0{,}15)}{0{,}4} = 0{,}34 \quad \text{(Apakah benar jawabannya?)}$$

> [!warning] Jawaban Kritis atas Pertanyaan Slide ("Apakah benar jawabannya?")
> Nilai $0{,}34$ di atas merupakan **hasil pendekatan pembulatan**. Mengacu pada perhitungan eksak hukum probabilitas total di bagian A:
> - $P(\text{do} \mid \text{fo}) = 0{,}9009$ (bukan sekadar mengambil entri $0{,}90$ untuk $\neg\text{bp}$),
> - $P(\text{do}) = 0{,}39583$ (dibulatkan pada slide menjadi $0{,}4$).
> 
> Sehingga nilai eksaknya adalah:
> $$P(\text{fo} \mid \text{do}) = \frac{0{,}9009 \times 0{,}15}{0{,}39583} = \frac{0{,}135135}{0{,}39583} \approx \mathbf{0{,}3414}$$
> Selain metode analitik eksak, inferensi diagnostik juga dapat didekati secara empiris melalui **simulasi pencuplikan (*Rejection Sampling*)**: membangkitkan $N$ sampel kasus dari distribusi prior-CPT jaringan, menolak semua kasus yang tidak konsisten dengan bukti (`dog-out = 0`), lalu menghitung frekuensi target pada kasus yang diterima (`dog-out = 1`). Dari 10 sampel pada slide (5 diterima: kasus 3, 4, 7, 9, 10; di mana `family-out = 1` muncul 2 kali pada kasus 3 dan 10), diperoleh estimasi sampel $\hat{P}(\text{fo} \mid \text{do}) = \frac{2}{5} = 0{,}4$.

### 3.3 Inferensi Kausal (Top-Down) pada Jaringan Charniak

Untuk menghitung peluang akibat `dog-out` jika diketahui penyebabnya (*causal inference*), seluruh kemungkinan keadaan induk lainnya dimarginalisasikan:

1. **Peluang anjing berada di luar jika keluarga pergi (*family-out*):**
   $$
   \begin{aligned}
   P(\text{do} \mid \text{fo}) &= P(\text{do} \mid \text{fo}, \text{bp}) P(\text{bp}) + P(\text{do} \mid \text{fo}, \neg\text{bp}) P(\neg\text{bp}) \\
   &= 0{,}99(0{,}01) + 0{,}90(0{,}99) = 0{,}9009 \approx \mathbf{0{,}90}
   \end{aligned}
   $$
2. **Peluang anjing berada di luar jika sakit perut (*bowel-problem*):**
   $$
   \begin{aligned}
   P(\text{do} \mid \text{bp}) &= P(\text{do} \mid \text{bp}, \text{fo}) P(\text{fo}) + P(\text{do} \mid \text{bp}, \neg\text{fo}) P(\neg\text{fo}) \\
   &= 0{,}99(0{,}15) + 0{,}97(0{,}85) = 0{,}1485 + 0{,}8245 = \mathbf{0{,}973}
   \end{aligned}
   $$

> [!navigasi] Navigasi Subbab
> [[#2. Asumsi Independensi, Tiga Tipe Koneksi, & Faktorisasi Peluang Gabungan|Sebelumnya: 2. Asumsi Independensi & Faktorisasi]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Studi Kasus Latihan: Rain, Sprinkler, Wet Grass, & Cloudy|Selanjutnya: 4. Studi Kasus Rain–Sprinkler–Wet Grass]]

---

## 4. Studi Kasus Latihan: Rain, Sprinkler, Wet Grass, & Cloudy

### 4.1 Model 2-Node (Rain -> Wet Grass) & Diagnosis Dasar

Diketahui jaringan kausal sederhana $\text{Rain } (R) \to \text{Wet Grass } (W)$ dengan parameter:
- $P(R) = 0{,}4 \implies P(\neg R) = 0{,}6$
- $P(W \mid R) = 0{,}9$, dan $P(W \mid \neg R) = 0{,}2$ (sehingga $P(\neg W \mid \neg R) = 0{,}8$).

Jika diketahui rumput basah ($W$), peluang sedang terjadi hujan ($P(R \mid W)$) dihitung menggunakan Teorema Bayes dan perluasan penyebut $P(W)$:

$$P(R \mid W) = \frac{P(W \mid R) P(R)}{P(W)} = \frac{P(W \mid R) P(R)}{P(W \mid R) P(R) + P(W \mid \neg R) P(\neg R)} = \frac{0{,}9 \times 0{,}4}{0{,}9 \times 0{,}4 + 0{,}2 \times 0{,}6} = \frac{0{,}36}{0{,}48} = \mathbf{0{,}75}$$

### 4.2 Model 3-Node (Sprinkler -> Wet Grass <- Rain) & Explaining Away

Model diperluas dengan menambahkan simpul akar kedua **Sprinkler ($S$)** yang membentuk struktur *converging* $\text{Sprinkler } (S) \to \text{Wet Grass } (W) \leftarrow \text{Rain } (R)$:
- Prior: $P(S) = 0{,}2$ ($P(\neg S) = 0{,}8$) dan $P(R) = 0{,}4$ ($P(\neg R) = 0{,}6$).
- CPT $W$: $P(W \mid R, S) = 0{,}95$, $P(W \mid R, \neg S) = 0{,}90$, $P(W \mid \neg R, S) = 0{,}90$, $P(W \mid \neg R, \neg S) = 0{,}10$.

Tiga skenario inferensi pada jaringan 3-node ini adalah:

1. **Peluang rumput basah jika *Sprinkler* menyala (hujan tidak diketahui), $P(W \mid S)$:**
   Karena $R$ dan $S$ independen secara marjinal ($P(R \mid S) = P(R)$):
   $$P(W \mid S) = P(W \mid R, S) P(R) + P(W \mid \neg R, S) P(\neg R) = 0{,}95(0{,}4) + 0{,}90(0{,}6) = \mathbf{0{,}92}$$

2. **Peluang *Sprinkler* menyala setelah diketahui rumput basah, $P(S \mid W)$:**
   Terlebih dahulu hitung peluang marjinal total rumput basah $P(W)$ atas keempat kombinasi $(R, S)$:
   $$
   \begin{aligned}
   P(W) &= P(W \mid R, S) P(R) P(S) + P(W \mid \neg R, S) P(\neg R) P(S) \\
        &\quad + P(W \mid R, \neg S) P(R) P(\neg S) + P(W \mid \neg R, \neg S) P(\neg R) P(\neg S) \\
        &= (0{,}95 \times 0{,}4 \times 0{,}2) + (0{,}90 \times 0{,}6 \times 0{,}2) + (0{,}90 \times 0{,}4 \times 0{,}8) + (0{,}10 \times 0{,}6 \times 0{,}8) \\
        &= 0{,}076 + 0{,}108 + 0{,}288 + 0{,}048 = \mathbf{0{,}52}
   \end{aligned}
   $$
   Maka diperoleh probabilitas posterior diagnostik:
   $$P(S \mid W) = \frac{P(W \mid S) P(S)}{P(W)} = \frac{0{,}92 \times 0{,}2}{0{,}52} = \frac{0{,}184}{0{,}52} \approx \mathbf{0{,}3538 \approx 0{,}35}$$

3. **Peluang *Sprinkler* menyala jika diketahui rumput basah DAN hujan terjadi, $P(S \mid R, W)$:**
   Dengan $P(S \mid R) = P(S) = 0{,}2$ dan $P(W \mid R) = P(W \mid R, S) P(S) + P(W \mid R, \neg S) P(\neg S) = 0{,}95(0{,}2) + 0{,}90(0{,}8) = 0{,}91$:
   $$P(S \mid R, W) = \frac{P(W \mid R, S) P(S \mid R)}{P(W \mid R)} = \frac{P(W \mid R, S) P(S)}{P(W \mid R)} = \frac{0{,}95 \times 0{,}2}{0{,}91} = \frac{0{,}19}{0{,}91} \approx \mathbf{0{,}2088 \approx 0{,}21}$$

> [!tip] Demonstrasi Numerik *Explaining Away*
> Sebelum hujan diketahui, peluang *sprinkler* menyala saat melihat rumput basah naik dari prior $0{,}20$ menjadi $0{,}35$. Namun ketika hujan ($R$) terkonfirmasi terjadi, hujan telah menjelaskan mengapa rumput basah, sehingga peluang *sprinkler* menyala turun kembali dari **$0{,}35$ menjadi $0{,}21$**.

### 4.3 Model 4-Node (Cloudy -> Sprinkler & Rain -> Wet Grass)

Sekarang ditambahkan variabel induk bersama **Cloudy ($C$)** dengan asumsi bahwa cuaca mendung memperbesar peluang hujan dan menurunkan peluang penyiraman *sprinkler*:

![[ai-k10-cloudy-sprinkler-rain-bn-07.png]]

**Analisis Teknis Diagram (Jaringan 4-Node *Cloudy–Sprinkler–Rain–Wet Grass*):**
- **Struktur *Diamond* (Diverging + Converging):** Simpul akar `Cloudy` ($P(C)=0{,}5$) bercabang secara *diverging* menuju `Sprinkler` ($P(S\mid C)=0{,}1$, $P(S\mid \neg C)=0{,}5$) dan `Rain` ($P(R\mid C)=0{,}8$, $P(R\mid \neg C)=0{,}1$), lalu keduanya bergabung secara *converging* menuju `Wet grass`.
- **Pertanyaan:** *Berapa peluang rumput basah jika diketahui cuaca mendung, $P(W \mid C)$?*
- **Ekspansi Bersyarat & Penyelesaian Numerik:**
  Karena `Sprinkler` dan `Rain` menjadi **independen bersyarat jika `Cloudy` diketahui** ($R \perp S \mid C$, koneksi *diverging*), maka $P(R, S \mid C) = P(R \mid C) P(S \mid C)$ dan $W$ hanya bergantung pada $(R, S)$:
  $$
  \begin{aligned}
  P(W \mid C) &= P(W \mid R, S, C) P(R, S \mid C) + P(W \mid \neg R, S, C) P(\neg R, S \mid C) \\
              &\quad + P(W \mid R, \neg S, C) P(R, \neg S \mid C) + P(W \mid \neg R, \neg S, C) P(\neg R, \neg S \mid C) \\
              &= P(W \mid R, S) P(R \mid C) P(S \mid C) + P(W \mid \neg R, S) P(\neg R \mid C) P(S \mid C) \\
              &\quad + P(W \mid R, \neg S) P(R \mid C) P(\neg S \mid C) + P(W \mid \neg R, \neg S) P(\neg R \mid C) P(\neg S \mid C) \\
              &= (0{,}95)(0{,}8)(0{,}1) + (0{,}90)(0{,}2)(0{,}1) + (0{,}90)(0{,}8)(0{,}9) + (0{,}10)(0{,}2)(0{,}9) \\
              &= 0{,}076 + 0{,}018 + 0{,}648 + 0{,}018 = \mathbf{0{,}76}
  \end{aligned}
  $$

*Keterangan:*
- $C, S, R, W$ : Variabel biner berturut-turut untuk *Cloudy*, *Sprinkler*, *Rain*, dan *Wet grass*.
- $P(\neg R \mid C) = 1 - P(R \mid C) = 0{,}2$ dan $P(\neg S \mid C) = 1 - P(S \mid C) = 0{,}9$.

> [!navigasi] Navigasi Subbab
> [[#3. Empat Jenis Inferensi pada Bayesian Network|Sebelumnya: 3. Empat Jenis Inferensi BN]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021 &amp; UAS AI 2023)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **3 soal esai** salinan langsung (*copy-paste* persis) dari arsip soal UAS:
> 1. **Soal 1 (UAS 2021):** Inferensi probabilistik pada jaringan *Exercise–Diet–Heart Disease–Chest Pain* ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **BAYESIAN NETWORK** Soal No. 4).
> 2. **Soal 2 (UAS 2023 KPR):** Perhitungan $P(A \mid B)$ dan $P(B \mid D)$ pada graf 4 simpul $A \to B, A \to C \to D$ ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal KPR**).
> 3. **Soal 3 (UAS 2023 YHY):** Analisis *conditional independence* (*d-separation*) pada graf 7 simpul $A\text{–}G$ ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal YHY** Soal No. 3).

![[K10_Bayesian_Network_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K10_Bayesian_Network_Soal.html`](../Soal/K10_Bayesian_Network_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Studi Kasus Latihan: Rain, Sprinkler, Wet Grass, & Cloudy|Sebelumnya: 4. Studi Kasus Rain–Sprinkler–Wet Grass]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K10: Bayesian Network (Graf Peluang & Inferensi)</b>"]

    Root --> B1["<b>1. Struktur DAG & CPT</b>"]
    Root --> B2["<b>2. Koneksi & Faktorisasi Peluang</b>"]
    Root --> B3["<b>3. Empat Jenis Inferensi BN</b>"]
    Root --> B4["<b>4. Studi Kasus & Marginalisasi</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Probabilistic Graphical Model</b><br/>- DAG: node = peubah acak, edge = relasi kausal<br/>- Bebas dari asumsi independensi penuh Naïve Bayes<br/>- Memiliki interpretasi Kausal & Probabilistik"]
    B1 --> B1_2["<b>Conditional Probability Table (CPT)</b><br/>- Tiap simpul simpan P(Xi | Parents(Xi))<br/>- Simpul akar simpan peluang prior marjinal<br/>- Menghemat jumlah parameter secara signifikan"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Tiga Pola Koneksi Dasar</b><br/>- Linear (a→b→c) & Diverging (a←b→c): diblokir oleh b<br/>- Converging (a→b←c): terbuka saat b teramati<br/>- Dasar aturan d-separation dan Explaining Away"]
    B2 --> B2_2["<b>Chain Rule Bayesian Network</b><br/>- P(X1..Xn) = ∏ P(Xi | Parents(Xi))<br/>- Memfaktorkan distribusi gabungan penuh<br/>- Terapkan asumsi Markov lokal tiap simpul"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Diagnostic vs Causal</b><br/>- Diagnostic (bottom-up): akibat → penyebab via Bayes<br/>- Causal (top-down): penyebab → akibat via total prob.<br/>- Dapat didekati via Rejection Sampling"]
    B3 --> B3_2["<b>Intercausal vs Mixed</b><br/>- Intercausal: dua penyebab bersaing (Explaining Away)<br/>- Mixed: gabung bukti induk & anak sekaligus<br/>- Contoh medis: Cancer, Smoking, Serum Calcium"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Jaringan Charniak & Wet Grass</b><br/>- Ekspansi probabilitas total bertahap dari akar<br/>- P(S|W)=0.35 turun ke P(S|R,W)=0.21 saat R diketahui<br/>- Bukti numerik fenomena Explaining Away"]
    B4 --> B4_2["<b>Model 4-Node Cloudy</b><br/>- Kondisi C memisahkan Sprinkler & Rain (R⊥S | C)<br/>- Permudah dekomposisi P(W|C) = 0.76<br/>- Gabung pola Diverging di atas & Converging di bawah"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
