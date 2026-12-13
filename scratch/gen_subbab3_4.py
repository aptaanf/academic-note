# -*- coding: utf-8 -*-
import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

content = r"""
## 3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation

### 3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Converging, Diverging)
Kekuatan representasional Jaringan Bayesian berakar pada kemampuannya menyandi pola-pola independensi kondisional (*conditional independence*) secara topologis. Pada sembarang graf yang memuat tiga simpul terhubung, terdapat **Tiga Tipe Dasar Koneksi Topologi**:

![[ai-p11-connection-types-d-separation-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Tiga Tipe Sambungan Topologis Jaringan Bayesian
> 1. **Struktur Topologi Masing-Masing Sambungan:**
>    - **Sambungan Linier (*Linear Connection / Serial / Causal Chain*):** $a \to b \to c$. Busur mengalir searah dari simpul hulu $a$ melalui simpul perantara $b$ menuju simpul hilir $c$. Contoh fisis: `family-out` $\to$ `dog-out` $\to$ `hear-bark`.
>    - **Sambungan Konvergen (*Converging Connection / Collider / V-Structure*):** $a \to b \leftarrow c$. Dua busur dari simpul independen $a$ dan $c$ bertemu menuju satu simpul anak bersama $b$. Contoh fisis: `family-out` $\to$ `dog-out` $\leftarrow$ `bowel-problem`.
>    - **Sambungan Divergen (*Diverging Connection / Common Cause / Fork*):** $a \leftarrow b \to c$. Satu simpul induk bersama $b$ mencabangkan dua busur keluar menuju dua simpul anak $a$ dan $c$. Contoh fisis: `light-on` $\leftarrow$ `family-out` $\to$ `dog-out`.
> 2. **Perilaku Transmisi Informasi Saat Simpul Tengah $b$ Diobservasi:**
>    - Pada koneksi **Linier** dan **Divergen**, observasi terhadap simpul tengah $b$ **memblokir** aliran informasi antara $a$ dan $c$ (menjadikan keduanya independen kondisional).
>    - Sebaliknya, pada koneksi **Konvergen**, simpul tengah $b$ secara alamiah telah terblokir. Namun, ketika simpul $b$ diobservasi, lintasan justru **terbuka**, menyebabkan $a$ dan $c$ menjadi saling bergantung (*dependent*).
> 3. **Kesimpulan Teknis:**
>    - Aturan perilaku ketiga sambungan ini membentuk fondasi dari algoritma penentuan kemandirian global yang disebut **d-Separation**.

---

### 3.2 Koneksi Linier (Serial / Causal Chain) & Kondisi Independensi
Pada konfigurasi linier $A \to B \to C$:
- **Tanpa Observasi $B$ ($B$ belum diketahui):** Bukti mengenai $A$ akan mempengaruhi keyakinan terhadap $B$, yang selanjutnya menjalar mempengaruhi keyakinan terhadap $C$. Oleh karena itu, secara marjinal, variabel $A$ dan $C$ bersifat dependen ($A \not\perp C$).
- **Dengan Observasi $B$ ($B$ diketahui):** Jika status simpul perantara $B$ telah diobservasi secara pasti, simpul $B$ memblokir transmisi informasi antara $A$ dan $C$. Variabel $A$ dan $C$ menjadi saling bebas bersyarat diberikan $B$ ($A \perp C \mid B$).

**Pembuktian Matematis:**
Faktorisasi probabilitas gabungan dari rantai linier adalah:
$$P(A, B, C) = P(A) \cdot P(B \mid A) \cdot P(C \mid B)$$

Probabilitas bersyarat $P(C \mid A, B)$ diturunkan sebagai berikut:
$$P(C \mid A, B) = \frac{P(A, B, C)}{P(A, B)} = \frac{P(A) \cdot P(B \mid A) \cdot P(C \mid B)}{P(A) \cdot P(B \mid A)} = P(C \mid B)$$

*Keterangan Variabel:*
- $P(C \mid A, B)$ : Peluang kejadian $C$ jika kedua kejadian $A$ dan $B$ diketahui.
- $P(C \mid B)$ : Peluang kejadian $C$ yang hanya bergantung pada kondisi simpul induk langsungnya $B$.

Hasil ini membuktikan bahwa jika $B$ telah diketahui, informasi tambahan mengenai $A$ sama sekali tidak mengubah distribusi probabilitas dari $C$ ($P(C \mid A, B) = P(C \mid B)$).

---

### 3.3 Koneksi Divergen (Common Cause / Fork) & Hubungan dengan Naïve Bayes
Pada konfigurasi divergen $A \leftarrow B \to C$, simpul $B$ bertindak sebagai penyebab bersama (*common cause*):
- **Tanpa Observasi $B$ ($B$ belum diketahui):** Muncul korelasi semu (*spurious correlation*) antara $A$ dan $C$. Observasi terhadap $A$ meningkatkan keyakinan terjadinya $B$, yang pada gilirannya meningkatkan kemungkinan terjadinya $C$. Maka $A$ dan $C$ saling dependen secara marjinal ($A \not\perp C$).
- **Dengan Observasi $B$ ($B$ diketahui):** Begitu status penyebab bersama $B$ terkonfirmasi, korelasi semu tersebut runtuh. Mengetahui status $A$ tidak lagi memberikan informasi baru mengenai status $C$. Maka $A$ dan $C$ saling bebas bersyarat diberikan $B$ ($A \perp C \mid B$).

**Pembuktian Matematis:**
Faktorisasi gabungan:
$$P(A, B, C) = P(B) \cdot P(A \mid B) \cdot P(C \mid B)$$

Probabilitas gabungan bersyarat $P(A, C \mid B)$:
$$P(A, C \mid B) = \frac{P(A, B, C)}{P(B)} = \frac{P(B) \cdot P(A \mid B) \cdot P(C \mid B)}{P(B)} = P(A \mid B) \cdot P(C \mid B)$$

*Keterangan Variabel:*
- $P(A, C \mid B)$ : Peluang bersama kemunculan efek $A$ dan $C$ jika penyebab $B$ diketahui.
- $P(A \mid B), P(C \mid B)$ : Probabilitas lokal masing-masing efek bersyarat pada penyebab bersama $B$.

**Korelasi Konseptual dengan Naïve Bayes:**
Model Naïve Bayes sesungguhnya merupakan bentuk khusus dari koneksi divergen, di mana simpul kelas $Y$ berperan sebagai simpul induk bersama $B$, yang mencabangkan busur keluar menuju seluruh variabel atribut masukan $X_1, X_2, \dots, X_n$. Asumsi kemandirian Naïve Bayes secara esensial adalah asumsi bahwa atribut-atribut tersebut terhubung dalam relasi divergen sempurna dari simpul kelas.

---

### 3.4 Koneksi Konvergen (V-Structure / Collider) & Fenomena Kritis Explaining Away
Konfigurasi konvergen $A \to B \leftarrow C$ menghadirkan dinamika penalaran yang paling unik dan kontraintuitif dalam teori probabilitas:
- **Tanpa Observasi $B$ ($B$ dan seluruh keturunannya belum diketahui):** Dua penyebab $A$ dan $C$ beroperasi secara terpisah tanpa saling mempengaruhi. Oleh karena itu, secara marjinal, $A$ dan $C$ bersifat saling bebas (*marginally independent*):
  $$P(A, C) = P(A) \cdot P(C) \iff A \perp C$$
- **Dengan Observasi $B$ ($B$ atau salah satu keturunannya diobservasi):** Observasi terhadap akibat bersama $B$ **membuka jalur komunikasi** (*unblocks the path*). Akibatnya, $A$ dan $C$ menjadi saling bergantung secara bersyarat (*conditionally dependent*):
  $$P(A, C \mid B) \ne P(A \mid B) \cdot P(C \mid B) \iff A \not\perp C \mid B$$

**Dinamika Fenomena "Explaining Away" (Menjelaskan dan Meniadakan):**
Ketika sebuah kejadian $B$ (akibat) telah diobservasi, kedua penyebab alternatifnya ($A$ dan $C$) bersaing untuk menjelaskan terjadinya $B$. Jika kita kemudian memperoleh bukti empiris bahwa salah satu penyebab, misalnya $A$, benar-benar terjadi, maka kebutuhan logis untuk mendalilkan keberadaan penyebab alternatif $C$ menjadi berkurang secara signifikan. Secara matematis:

$$P(C = \text{true} \mid B = \text{true}, A = \text{true}) < P(C = \text{true} \mid B = \text{true})$$

*Keterangan Variabel:*
- $P(C = \text{true} \mid B = \text{true})$ : Keyakinan terhadap penyebab $C$ setelah akibat $B$ teramati.
- $P(C = \text{true} \mid B = \text{true}, A = \text{true})$ : Penurunan keyakinan terhadap penyebab $C$ setelah penyebab alternatif $A$ terkonfirmasi terjadi ("terjelaskan").

---

### 3.5 Prinsip Formal d-Separation (Directed Separation) & Teorema Markov Blanket
Untuk menentukan apakah sembarang subset simpul $\mathbf{X}$ independen dari subset simpul $\mathbf{Y}$ jika diberikan bukti pada subset simpul $\mathbf{Z}$ ($\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$), Judea Pearl (1988) merumuskan kriteria formal **d-Separation (*Directed Separation*)**:

**Definisi Lintasan Terblokir (*Blocked Path*):**
Sebuah lintasan tak berarah $p$ antara simpul $X \in \mathbf{X}$ dan simpul $Y \in \mathbf{Y}$ dikatakan **terblokir (*blocked*)** oleh himpunan bukti $\mathbf{Z}$ jika dan hanya jika terdapat setidaknya satu simpul $V$ pada lintasan $p$ yang memenuhi salah satu dari dua kondisi:
1. Simpul $V$ berada pada konfigurasi **Linier** ($A \to V \to B$) atau **Divergen** ($A \leftarrow V \to B$), dan $V \in \mathbf{Z}$ ($V$ diobservasi).
2. Simpul $V$ berada pada konfigurasi **Konvergen / Collider** ($A \to V \leftarrow B$), dan **baik $V$ maupun seluruh keturunan (*descendants*) dari $V$ TIDAK berada dalam $\mathbf{Z}$** ($V \notin \mathbf{Z} \land \text{Descendants}(V) \cap \mathbf{Z} = \emptyset$).

**Kriteria d-Separation:**
Subset simpul $\mathbf{X}$ dan $\mathbf{Y}$ dikatakan **d-separated** oleh $\mathbf{Z}$ jika **seluruh lintasan** yang menghubungkan sembarang simpul di $\mathbf{X}$ dengan sembarang simpul di $\mathbf{Y}$ terblokir oleh $\mathbf{Z}$. Jika kondisi ini terpenuhi, maka dijamin secara matematis:
$$\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$$

**Teorema Markov Blanket:**
Dalam sistem terdistribusi berskala besar, mengevaluasi seluruh graf secara global sangat tidak efisien. Konsep **Markov Blanket** menyediakan batas isolasi lokal (*local shielding*).

Untuk sembarang simpul target $X_i$, **Markov Blanket** dari $X_i$, dinotasikan sebagai $\text{MB}(X_i)$, didefinisikan sebagai himpunan simpul yang terdiri atas:
1. Himpunan simpul induk dari $X_i$ ($\text{Parents}(X_i)$).
2. Himpunan simpul anak dari $X_i$ ($\text{Children}(X_i)$).
3. Himpunan simpul induk lain dari anak-anak $X_i$ (*Coparents* / *Other parents of children of $X_i$*).

```mermaid
flowchart TD
    subgraph MB["<b>Markov Blanket dari Simpul Target X</b>"]
        P1["<b>Orang Tua 1 (Parent)</b>"] --> X["<b>Simpul Target X</b>"]
        P2["<b>Orang Tua 2 (Parent)</b>"] --> X
        
        X --> C1["<b>Anak 1 (Child)</b>"]
        X --> C2["<b>Anak 2 (Child)</b>"]
        
        CP1["<b>Pasangan Induk (Coparent)</b>"] --> C1
        CP2["<b>Pasangan Induk (Coparent)</b>"] --> C2
    end
    
    Rest["<b>Sisa Seluruh Graf Jaringan</b>"] -. Terisolasi secara Kondisional .- MB
```

**Teorema Kemandirian Markov Blanket:**
Diberikan seluruh nilai dari simpul-simpul di dalam $\text{MB}(X_i)$, simpul target $X_i$ saling bebas secara bersyarat dari seluruh simpul lain di seluruh jaringan ($\mathcal{V} \setminus (\text{MB}(X_i) \cup \{X_i\})$):

$$P(X_i \mid \mathcal{V} \setminus \{X_i\}) = P(X_i \mid \text{MB}(X_i))$$

Sifat ini menjadi pilar utama algoritma sampling stokastik seperti **Gibbs Sampling**.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian|Sebelumnya: 2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|Selanjutnya: 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]]

---

## 4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network

### 4.1 Taksonomi Kuadran Inferensi: Arah Aliran Bukti (Evidence) vs Kueri (Query)
Inferensi dalam Jaringan Bayesian adalah proses komputasi distribusi probabilitas dari himpunan peubah kueri $\mathbf{Q}$, jika diberikan himpunan peubah bukti empiris $\mathbf{E} = \mathbf{e}$ ($P(\mathbf{Q} \mid \mathbf{E} = \mathbf{e})$). Berdasarkan relasi struktural antara simpul kueri dan simpul bukti, terdapat **Empat Tipologi Inferensi Utama**:

![[ai-p11-types-of-reasoning-quadrants-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Empat Kuadran Tipologi Penalaran Probabilistik
> 1. **Dekomposisi Kuadran Penalaran:**
>    - **Kuadran Kiri-Atas (Inferensi Diagnostik):** Bukti $\mathbf{E}$ berada di simpul hilir (anak/gejala), sedangkan kueri $\mathbf{Q}$ berada di simpul hulu (induk/penyebab). Arah penalaran mengalir dari bawah ke atas (*bottom-up*).
>    - **Kuadran Kanan-Atas (Inferensi Prediktif / Kausal):** Bukti $\mathbf{E}$ berada di simpul hulu (induk/faktor penyebab), sedangkan kueri $\mathbf{Q}$ berada di simpul hilir (anak/efek). Arah penalaran mengalir dari atas ke bawah (*top-down*).
>    - **Kuadran Kiri-Bawah (Inferensi Antarkausal / Explaining Away):** Dua simpul penyebab bersaing menuju satu simpul akibat bersama. Satu penyebab dan satu akibat bertindak sebagai bukti $\mathbf{E}$, sedangkan penyebab tandingannya bertindak sebagai kueri $\mathbf{Q}$. Arah penalaran mengalir secara horizontal antarsesama simpul orang tua.
>    - **Kuadran Kanan-Bawah (Inferensi Campuran / Kombinasi):** Bukti tersebar di simpul atas dan simpul bawah sekaligus, sementara simpul kueri berada di posisi tengah jaringan.
> 2. **Karakteristik Aliran Informasi:**
>    - Graf DAG tidak memiliki batasan satu arah dalam penalaran; informasi probabilistik merambat melintasi busur secara dua arah (maju dan mundur) sesuai dengan hukum kalkulus probabilitas.

---

### 4.2 Inferensi Diagnostik (Diagnostic / Bottom-Up Reasoning)
Inferensi Diagnostik merepresentasikan proses penalaran induktif dari pengamatan gejala/akibat menuju diagnosis penyebab laten (*reasoning from effects to causes*).

- **Karakteristik Arah:** Melawan orientasi busur kausal graf ($E \to Q$).
- **Contoh Klinis:** Diketahui hasil tes laboratorium menunjukkan kalsium serum tinggi (`Serum Calcium = high`), berapakah probabilitas pasien mengidap penyakit kanker ganas ($P(\text{Cancer} \mid \text{Serum Calcium} = \text{high})$)?
- **Mekanisme Matematis:** Memanfaatkan Teorema Bayes untuk membalik pengkondisian probabilitas menggunakan tabel likelihood yang tersedia pada simpul gejala.

---

### 4.3 Inferensi Kausal / Prediktif (Causal / Top-Down Reasoning)
Inferensi Kausal (sering disebut inferensi prediktif) merepresentasikan penalaran deduktif dari kondisi awal atau faktor penyebab menuju prediksi konsekuensi masa depan (*reasoning from causes to effects*).

- **Karakteristik Arah:** Searah dengan orientasi busur kausal graf ($E \to Q$).
- **Contoh Klinis:** Diketahui seorang pasien memiliki riwayat merokok berat selama 20 tahun (`Smoking = heavy`), berapakah probabilitas pasien tersebut akan mengalami tumor paru-paru di masa mendatang ($P(\text{Lung Tumor} \mid \text{Smoking} = \text{heavy})$)?
- **Mekanisme Matematis:** Menjumlahkan seluruh skenario perantara yang mungkin melalui Teorema Probabilitas Total (*marginalization*).

---

### 4.4 Inferensi Antarkausal (Intercausal Inference / Explaining Away)
Inferensi Antarkausal terjadi secara eksklusif pada konfigurasi konvergen (*V-structure*), di mana dua atau lebih simpul penyebab berkonvergensi ke simpul akibat yang sama.

- **Karakteristik Arah:** Melintang secara horizontal antarsimpul penyebab yang saling bersaing.
- **Pola Perilaku:** Pengamatan terhadap keberadaan efek bersama mengaktifkan dependensi antarsumber penyebab. Ketika salah satu penyebab terkonfirmasi, keyakinan terhadap penyebab lainnya berkurang drastis (*explaining away*).
- **Contoh Nyata:** Mobil tidak dapat distarter (`Car Won't Start`). Dua kemungkinan penyebabnya adalah aki soak (`Battery Dead`) atau tangki bensin kosong (`Out of Gas`). Jika mekanik menemukan tangki bensin benar-benar kosong, keyakinan bahwa aki juga soak langsung menurun, karena masalah mobil sudah terjelaskan oleh ketiadaan bensin.

---

### 4.5 Inferensi Campuran (Mixed / Combined Reasoning)
Pada jaringan berskala riil, bukti empiris seringkali datang secara sporadis dari berbagai tingkatan hierarki graf.

- **Karakteristik Arah:** Kombinasi simultan dari penalaran diagnostik, kausal, dan antarkausal.
- **Contoh Nyata:** Menghitung probabilitas pasien menderita kanker ganas jika diketahui pasien berusia lanjut (`Age > 60`, bukti kausal hulu) dan sekaligus ditemukan nodul pada citra rontgen dada (`Chest X-Ray = abnormal`, bukti diagnostik hilir).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation|Sebelumnya: 3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|Selanjutnya: 5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]]

---
"""

with open(target_path, "a", encoding="utf-8") as f:
    f.write(content)

print("Subbab 3 and 4 appended successfully.")
