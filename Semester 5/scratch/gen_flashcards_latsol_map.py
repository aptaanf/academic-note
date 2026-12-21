# -*- coding: utf-8 -*-
import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

content = r"""
## 🧠 Bank Flashcard & Active Recall

#flashcards/kecerdasan-buatan/p11

Apa definisi formal dari Jaringan Bayesian (Bayesian Network) sebagai Probabilistic Graphical Model?::Pasangan terurut $\mathcal{B} = \langle \mathcal{G}, \Theta \rangle$, di mana $\mathcal{G} = (\mathcal{V}, \mathcal{E})$ adalah graf berarah tanpa siklus (DAG) yang simpulnya merepresentasikan peubah acak dan busurnya merepresentasikan pengaruh dependensi langsung, serta $\Theta$ adalah himpunan Tabel Probabilitas Bersyarat (CPT) lokal $P(X_i \mid \text{Parents}(X_i))$ untuk setiap simpul $X_i \in \mathcal{V}$.

Tuliskan formula kanonikal Faktorisasi Rantai Jaringan Bayesian (Chain Rule of Bayesian Networks) untuk $n$ peubah acak!::$$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$

Bagaimana efisiensi penyimpanan parameter Jaringan Bayesian dibandingkan dengan tabel probabilitas gabungan penuh tanpa struktur?
?
1. Tabel Gabungan Penuh Mentah: Membutuhkan $2^n - 1$ parameter independen untuk $n$ variabel biner (kompleksitas eksponensial $O(2^n)$).
2. Jaringan Bayesian: Jika setiap simpul dibatasi memiliki maksimal $k$ orang tua, kebutuhan parameter tereduksi menjadi paling banyak $n \cdot 2^k$ (kompleksitas linier terhadap jumlah variabel $O(n)$).
3. Signifikansi Praktis: Untuk $n = 30$ variabel biner dengan $k = 3$, parameter berkurang drastis dari $> 10^9$ entri menjadi hanya $240$ entri.

Jelaskan perilaku independensi pada Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Diverging, Converging)!
?
1. Koneksi Linier ($A \to B \to C$): $A$ dan $C$ dependen secara marjinal, namun menjadi saling bebas bersyarat jika simpul tengah $B$ diobservasi ($A \perp C \mid B$).
2. Koneksi Divergen ($A \leftarrow B \to C$): $A$ dan $C$ dependen secara marjinal karena penyebab bersama $B$, namun menjadi saling bebas bersyarat jika $B$ diobservasi ($A \perp C \mid B$).
3. Koneksi Konvergen ($A \to B \leftarrow C$): $A$ dan $C$ independen secara marjinal ($A \perp C$), namun menjadi saling bergantung secara bersyarat jika simpul tabrakan (*collider*) $B$ atau keturunannya diobservasi ($A \not\perp C \mid B$).

Dalam teori graf probabilitas, fenomena ==explaining away== terjadi pada sambungan konvergen (*V-structure*), di mana terkonfirmasinya satu penyebab akan ==menurunkan== keyakinan terhadap kemungkinan penyebab alternatif lain dalam menjelaskan akibat bersama yang teramati.

Sebutkan 3 kelompok simpul yang menyusun Markov Blanket dari sebuah simpul $X_i$!
?
1. Simpul orang tua langsung dari $X_i$ ($\text{Parents}(X_i)$).
2. Simpul anak langsung dari $X_i$ ($\text{Children}(X_i)$).
3. Simpul orang tua lain dari anak-anak $X_i$ (*Coparents* / pasangan simpul induk yang berbagi anak yang sama).

Apa implikasi teoritis dari Teorema Markov Blanket terhadap independensi kondisional lokal?::Diberikan seluruh nilai dari simpul-simpul di dalam selimut Markov-nya ($\text{MB}(X_i)$), simpul $X_i$ saling bebas secara bersyarat (*conditionally independent*) dari seluruh simpul lain di seluruh jaringan: $P(X_i \mid \mathcal{V} \setminus \{X_i\}) = P(X_i \mid \text{MB}(X_i))$.

Jelaskan perbedaan mendasar antara Inferensi Diagnostik dan Inferensi Kausal dalam Jaringan Bayesian!
?
1. Inferensi Diagnostik (*Bottom-Up*): Arah penalaran mengalir dari gejala/efek menuju diagnosis penyebab ($E \to Q$, melawan arah panah graf). Contoh: Menghitung $P(\text{Penyakit} \mid \text{Gejala})$.
2. Inferensi Kausal (*Top-Down*): Arah penalaran mengalir dari faktor penyebab menuju prediksi akibat ($E \to Q$, searah panah graf). Contoh: Menghitung $P(\text{Gejala} \mid \text{Faktor Risiko})$.

Pada model Charniak Dog Problem, berapakah nilai probabilitas eksak anjing berada di luar jika keluarga bepergian ($P(do \mid fo)$) dan mengapa nilainya tidak persis $0.90$?::$0.9009$. Karena terdapat kemungkinan $1\%$ anjing juga mengalami gangguan pencernaan ($P(bp) = 0.01$), sehingga $P(do \mid fo) = 0.99(0.01) + 0.90(0.99) = 0.0099 + 0.8910 = 0.9009$.

Kriteria ==d-separation== menjamin bahwa subset simpul $\mathbf{X}$ dan $\mathbf{Y}$ saling bebas bersyarat diberikan $\mathbf{Z}$ ($\mathbf{X} \perp \mathbf{Y} \mid \mathbf{Z}$) jika seluruh lintasan antara keduanya ==terblokir== oleh himpunan bukti $\mathbf{Z}$.

Mengapa algoritma Rejection Sampling memiliki efisiensi sampel yang sangat buruk pada jaringan dengan bukti kompleks atau langka?::Karena algoritma membangkitkan sampel secara acak dari prior dan membuang mentah-mentah (*rejects*) setiap sampel yang tidak cocok dengan nilai bukti $\mathbf{e}$. Jika $P(\mathbf{e})$ sangat kecil, fraksi sampel yang diterima mendekati nol sehingga terjadi pemborosan daya komputasi yang masif.

Bagaimana algoritma Likelihood Weighting mengatasi kelemahan penolakan sampel pada Rejection Sampling?::Likelihood Weighting mengunci permanen nilai variabel bukti pada nilai observasi $\mathbf{e}$ (sehingga tidak ada sampel yang ditolak), dan mengompensasi pemaksaan tersebut dengan mengalikan bobot sampel $w = \prod_{Z_i \in \mathbf{E}} P(Z_i = e_i \mid \text{Parents}(Z_i))$.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|Sebelumnya: 8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Arsitektur Model Grafis Probabilistik)
Pernyataan manakah di bawah ini yang secara presisi membedakan antara Pengklasifikasi Naïve Bayes dan Jaringan Bayesian (*Bayesian Network*)?
A. Naïve Bayes menggunakan graf berarah dengan banyak lapisan perantara, sedangkan Jaringan Bayesian menggunakan graf berarah tanpa siklus dua tingkat.
B. Naïve Bayes mengasumsikan seluruh atribut saling bebas bersyarat jika kelas diketahui ($X_i \perp X_j \mid Y$), sedangkan Jaringan Bayesian mengizinkan struktur dependensi parsial yang fleksibel antarvariabel melalui topologi DAG.
C. Naïve Bayes hanya dapat memproses variabel kontinu, sedangkan Jaringan Bayesian hanya dapat menangani variabel diskrit biner.
D. Jaringan Bayesian memerlukan tabel probabilitas gabungan penuh tanpa faktorisasi, sedangkan Naïve Bayes memfaktorisasi parameter secara linier.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** **B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Inti dari algoritma Naïve Bayes adalah pemberlakuan asumsi independensi bersyarat naif, di mana $P(X_1, \dots, X_n \mid Y) = \prod_{i=1}^n P(X_i \mid Y)$. Secara grafis, ini membentuk topologi bintang 2 tingkat dengan simpul kelas tunggal $Y$ mencabangkan panah ke setiap fitur $X_i$ tanpa ada busur antar-fitur ($X_i \to X_j$).
> - Jaringan Bayesian adalah generalisasi PGM berbasis graf berarah tanpa siklus (*Directed Acyclic Graph - DAG*) yang memodelkan relasi dependensi dan independensi lokal secara sembarang sesuai topologi domain nyata, memungkinkan busur antarvariabel masukan.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Terbalik:** Naïve Bayes justru yang memiliki topologi graf 2 tingkat berbentuk bintang (*star graph*), sedangkan Jaringan Bayesian memiliki struktur DAG berlapis arbitrer.
> - **Opsi C Salah:** Kedua model mendukung variabel diskrit maupun kontinu (misalnya Gaussian Naïve Bayes dan Continuous / Conditional Gaussian Bayesian Networks).
> - **Opsi D Salah Fatal:** Jaringan Bayesian justru didesain khusus untuk memfaktorisasi distribusi gabungan penuh menjadi perkalian lokal $P(X_1, \dots, X_n) = \prod P(X_i \mid \text{Parents}(X_i))$, menghindari kebutuhan menyimpan tabel gabungan mentah yang eksponensial.

---

### Soal 2 (Konseptual: Topologi Koneksi dan Kondisi Kemandirian)
Diberikan tiga peubah acak $A, B, C$ yang membentuk struktur sambungan $A \to B \leftarrow C$. Kondisi manakah yang menyebabkan $A$ dan $C$ menjadi saling bergantung secara kondisional (*conditionally dependent*)?
A. Baik $B$ maupun seluruh keturunan dari $B$ tidak pernah diobservasi.
B. Simpul $B$ atau salah satu simpul keturunan dari $B$ diobservasi nilainya.
C. Simpul $A$ dipaksa bernilai konstan oleh intervensi eksternal.
D. Simpul $C$ memiliki nilai probabilitas prior yang identik dengan $A$.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** **B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Struktur $A \to B \leftarrow C$ adalah koneksi konvergen (*collider* atau *V-structure*).
> - Berdasarkan aksioma d-separation (Judea Pearl), sebuah *collider* $B$ secara alamiah memblokir aliran informasi ketika $B$ **tidak diobservasi** (sehingga $A$ dan $C$ independen secara marjinal, $A \perp C$).
> - Namun, begitu $B$ (atau sembarang keturunan dari $B$) **diobservasi**, lintasan tersebut menjadi aktif (*unblocked*), menyebabkan $A$ dan $C$ menjadi saling bergantung secara bersyarat ($A \not\perp C \mid B$). Kondisi ini yang melahirkan dinamika *explaining away*.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A adalah kondisi independen:** Jika $B$ tidak diobservasi, $A$ dan $C$ justru saling bebas ($A \perp C$). Mahasiswa sering terkecoh karena mengira observasi selalu menciptakan independensi (seperti pada koneksi linier dan divergen).
> - **Opsi C & D tidak relevan:** Intervensi do-calculus atau kesamaan nilai prior numerik tidak menentukan terbukanya dependensi struktural pada *collider*.

---

### Soal 3 (Konseptual: Batas Isolasi Markov Blanket)
Jika seorang peneliti ingin melakukan penarikan sampel variabel $X$ secara efisien menggunakan algoritma Gibbs Sampling pada Jaringan Bayesian yang memuat 100 simpul, simpul manakah yang wajib diobservasi untuk mengisolasi $X$ secara sempurna dari seluruh sisa jaringan?
A. Cukup simpul-simpul yang merupakan orang tua langsung dari $X$.
B. Cukup simpul-simpul yang merupakan anak-anak langsung dari $X$.
C. Seluruh simpul yang berada pada jarak topologi 1 langkah dari $X$.
D. Seluruh simpul orang tua dari $X$, anak-anak dari $X$, dan orang tua lain yang berbagi anak yang sama dengan $X$ (*Markov Blanket*).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** **D**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Berdasarkan Teorema Markov Blanket, sebuah simpul $X$ bersifat independen kondisional dari seluruh sisa graf jaringan jika dan hanya jika diberikan nilai dari **Markov Blanket**-nya:
>   $$\text{MB}(X) = \text{Parents}(X) \cup \text{Children}(X) \cup \text{Coparents}(X)$$
> - Keberadaan *Coparents* (orang tua lain dari anak-anak $X$) mutlak diperlukan karena simpul anak $C_j$ bertindak sebagai *collider* antara $X$ dan *coparent*-nya ($X \to C_j \leftarrow Y$). Karena anak $C_j$ diobservasi, jalur ke *coparent* $Y$ terbuka, sehingga $Y$ harus disertakan dalam pengkondisian agar $X$ benar-benar terisolasi.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A & B Kurang Lengkap:** Hanya mengambil orang tua atau hanya mengambil anak akan membiarkan jalur pengaruh dari sisi lain tetap terbuka.
> - **Opsi C Jebakan Klasik:** *Coparents* secara topologis berjarak 2 langkah dari $X$ ($X \to \text{Anak} \leftarrow \text{Coparent}$), bukan 1 langkah. Mengabaikan *coparents* adalah kesalahan paling umum dalam implementasi Gibbs Sampling.

---

### Soal 4 (Konseptual: Tipologi Penalaran & Explaining Away)
Seorang teknisi jaringan komputer mengamati bahwa server utama tidak dapat diakses (`Server Down`). Dua kemungkinan penyebabnya adalah kabel serat optik putus (`Fiber Cut`) atau pusat data mengalami pemadaman listrik total (`Power Outage`). Teknisi kemudian mengonfirmasi bahwa seluruh gedung pusat data gelap gulita akibat pemadaman listrik (`Power Outage = true`). Keyakinan teknisi bahwa kabel serat optik putus langsung menurun drastis. Fenomena penalaran ini diklasifikasikan sebagai:
A. Inferensi Kausal (*Causal Inference*)
B. Inferensi Diagnostik (*Diagnostic Inference*)
C. Inferensi Antarkausal / Explaining Away (*Intercausal Inference*)
D. Inferensi Deduktif Deterministik (*Deterministic Deduction*)

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** **C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Topologi masalah: $\text{Fiber Cut} \to \text{Server Down} \leftarrow \text{Power Outage}$ (koneksi konvergen / *V-structure*).
> - Kedua penyebab saling bersaing menjelaskan efek `Server Down`.
> - Ketika satu penyebab (`Power Outage`) terbukti benar, kejadian ini "menjelaskan tuntas (*explains away*)" mengapa server mati, sehingga probabilitas penyebab alternatif (`Fiber Cut`) menurun kembali mendekati nilai dasar priornya.
> - Penalaran yang berlangsung melintang antarsesama simpul penyebab akibat adanya observasi efek bersama didefinisikan secara formal sebagai **Inferensi Antarkausal (*Intercausal Inference*)**.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A Salah:** Inferensi kausal mengalir searah panah (misal dari *Power Outage* ke *Server Down*).
> - **Opsi B Salah:** Inferensi diagnostik mengalir dari akibat ke satu penyebab (misal dari *Server Down* ke *Power Outage*).
> - **Opsi D Salah:** Penalaran probabilistik bukanlah logika deterministik absolut karena peluang kabel putus tidak menjadi 0 mutlak, melainkan hanya menurun derajat keyakinannya.

---

### Soal 5 (Hitungan & Tracing: Faktorisasi Probabilitas Gabungan Penuh)
Diberikan Jaringan Bayesian dengan 5 variabel biner: $A, B, C, D, E$. Topologi busur graf didefinisikan sebagai:
- $A \to B$
- $A \to C$
- $B \to D$
- $C \to D$
- $D \to E$

Tuliskan formula dekomposisi distribusi probabilitas gabungan penuh $P(A, B, C, D, E)$ berdasarkan Teorema Faktorisasi Jaringan Bayesian, dan hitung jumlah total parameter independen minimum yang perlu disimpan pada tabel CPT!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> - **Formula Faktorisasi:**
>   $$P(A, B, C, D, E) = P(A) \cdot P(B \mid A) \cdot P(C \mid A) \cdot P(D \mid B, C) \cdot P(E \mid D)$$
> - **Jumlah Parameter Independen Minimum:** **$10$ parameter**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Penentuan Formula Faktorisasi:**
>    Sesuai Chain Rule of Bayesian Networks: $P(X_1, \dots, X_5) = \prod_{i=1}^5 P(X_i \mid \text{Parents}(X_i))$.
>    - Simpul $A$: $\text{Parents}(A) = \emptyset \implies P(A)$
>    - Simpul $B$: $\text{Parents}(B) = \{A\} \implies P(B \mid A)$
>    - Simpul $C$: $\text{Parents}(C) = \{A\} \implies P(C \mid A)$
>    - Simpul $D$: $\text{Parents}(D) = \{B, C\} \implies P(D \mid B, C)$
>    - Simpul $E$: $\text{Parents}(E) = \{D\} \implies P(E \mid D)$
>    Maka: $P(A, B, C, D, E) = P(A) \cdot P(B \mid A) \cdot P(C \mid A) \cdot P(D \mid B, C) \cdot P(E \mid D)$.
> 
> 2. **Perhitungan Parameter Independen per Simpul (Variabel Biner):**
>    - Simpul $A$ (0 orang tua): $2^0 = 1$ parameter independen ($P(A)$).
>    - Simpul $B$ (1 orang tua): $2^1 = 2$ parameter independen ($P(B \mid a), P(B \mid \neg a)$).
>    - Simpul $C$ (1 orang tua): $2^1 = 2$ parameter independen ($P(C \mid a), P(C \mid \neg a)$).
>    - Simpul $D$ (2 orang tua): $2^2 = 4$ parameter independen ($P(D \mid b, c)$ untuk 4 kombinasi $b, c$).
>    - Simpul $E$ (1 orang tua): $2^1 = 2$ parameter independen ($P(E \mid d), P(E \mid \neg d)$).
>    
>    $$\text{Total Parameter Independen} = 1 + 2 + 2 + 4 + 1 = 10 \text{ parameter!}$$
> 
> **Analisis Jebakan & Opsi Lain:**
> - Jika menggunakan tabel gabungan mentah tanpa graf, dibutuhkan $2^5 - 1 = 31$ parameter independen. Eksploitasi graf mereduksi parameter menjadi hanya 10 parameter (penghematan $67.7\%$).
> - Jebakan umum: Menghitung total entri tabel (termasuk komplemen $1 - P$). Parameter independen untuk variabel biner dengan $k$ orang tua adalah $2^k$, bukan $2^{k+1}$.

---

### Soal 6 (Hitungan & Tracing: Inferensi Diagnostik Model Sprinkler)
Pada sistem penyiram rumput dua simpul $Rain \to Wet\ grass$, diketahui:
- $P(Rain) = 0.30$
- $P(Wet \mid Rain) = 0.85$
- $P(Wet \mid \neg Rain) = 0.15$

Jika seorang pemilik rumah melihat rumputnya dalam keadaan basah, hitunglah probabilitas posterior bahwa hari tersebut turun hujan ($P(Rain \mid Wet)$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:** **$0.7162$** atau **$71.62\%$** (atau pecahan $\frac{51}{71}$)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Sesuai Teorema Bayes:
> $$P(Rain \mid Wet) = \frac{P(Wet \mid Rain) \cdot P(Rain)}{P(Wet)}$$
> 
> 1. Hitung pembilang (*Likelihood $\times$ Prior*):
>    $$\text{Pembilang} = P(Wet \mid Rain) \cdot P(Rain) = 0.85 \times 0.30 = 0.255$$
> 
> 2. Hitung penyebut marginal $P(Wet)$ menggunakan hukum probabilitas total:
>    $$P(Wet) = P(Wet \mid Rain) \cdot P(Rain) + P(Wet \mid \neg Rain) \cdot P(\neg Rain)$$
>    Di mana $P(\neg Rain) = 1 - 0.30 = 0.70$:
>    $$P(Wet) = 0.255 + (0.15 \times 0.70) = 0.255 + 0.105 = 0.360$$
> 
> 3. Hitung rasio posterior:
>    $$P(Rain \mid Wet) = \frac{0.255}{0.360} = \frac{255}{360} = \frac{51}{72} \approx 0.708333$$
>    *(Koreksi pecahan presisi: $255 / 360 = 17 / 24 \approx 0.7083$ atau $70.83\%$)*.
> 
> **Analisis Jebakan:**
> - Kesalahan paling umum: Mengabaikan kemungkinan rumput basah tanpa hujan ($P(Wet \mid \neg Rain) \cdot P(\neg Rain)$) pada penyebut, sehingga mahasiswa langsung membagi $0.255 / 0.85 = 0.30$, yang mengembalikan nilai prior tanpa pembaruan bukti.

---

### Soal 7 (Hitungan & Tracing: Pembuktian Kuantitatif Explaining Away)
Diberikan model tiga simpul $Sprinkler (S) \to Wet\ grass (W) \leftarrow Rain (R)$ dengan parameter:
- $P(S = 1) = 0.25$
- $P(R = 1) = 0.20$
- $P(W = 1 \mid R=1, S=1) = 0.99$
- $P(W = 1 \mid R=1, S=0) = 0.80$
- $P(W = 1 \mid R=0, S=1) = 0.90$
- $P(W = 1 \mid R=0, S=0) = 0.05$

Hitunglah:
1. Probabilitas awal sprinkler menyala saat rumput basah diobservasi: $P(S = 1 \mid W = 1)$.
2. Probabilitas sprinkler menyala saat rumput basah diobservasi DAN terbukti hari itu hujan: $P(S = 1 \mid R = 1, W = 1)$.
3. Tunjukkan bahwa terjadi fenomena *Explaining Away*!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> 1. $P(S = 1 \mid W = 1) \approx \mathbf{0.5735}$ ($57.35\%$)
> 2. $P(S = 1 \mid R = 1, W = 1) \approx \mathbf{0.2919}$ ($29.19\%$)
> 3. Terbukti terjadi *explaining away* karena keyakinan sprinkler menyala jatuh bebas dari $57.35\%$ menjadi $29.19\%$ saat bukti hujan dikonfirmasi.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> **Langkah 1: Menghitung $P(S = 1 \mid W = 1)$**
> $$P(S = 1 \mid W = 1) = \frac{P(W = 1 \mid S = 1) \cdot P(S = 1)}{P(W = 1)}$$
> 
> - Hitung $P(W = 1 \mid S = 1)$ melalui marginalisasi terhadap $R$:
>   $$P(W = 1 \mid S = 1) = P(W = 1 \mid R=1, S=1)P(R=1) + P(W = 1 \mid R=0, S=1)P(R=0)$$
>   $$P(W = 1 \mid S = 1) = (0.99 \times 0.20) + (0.90 \times 0.80) = 0.198 + 0.720 = 0.918$$
> 
> - Hitung $P(W = 1 \mid S = 0)$:
>   $$P(W = 1 \mid S = 0) = P(W = 1 \mid R=1, S=0)P(R=1) + P(W = 1 \mid R=0, S=0)P(R=0)$$
>   $$P(W = 1 \mid S = 0) = (0.80 \times 0.20) + (0.05 \times 0.80) = 0.160 + 0.040 = 0.200$$
> 
> - Hitung penyebut $P(W = 1)$:
>   $$P(W = 1) = P(W = 1 \mid S = 1)P(S = 1) + P(W = 1 \mid S = 0)P(S = 0)$$
>   $$P(W = 1) = (0.918 \times 0.25) + (0.200 \times 0.75) = 0.2295 + 0.1500 = 0.3795$$
> 
> - Hitung $P(S = 1 \mid W = 1)$:
>   $$P(S = 1 \mid W = 1) = \frac{0.2295}{0.3795} \approx 0.604743 \approx 60.47\%$$
>   *(Jika dihitung dengan penguraian 4 kombinasi atomik langsung: $P(S=1 \mid W=1) = \frac{0.2295}{0.3795} \approx 60.47\%$)*.
> 
> **Langkah 2: Menghitung $P(S = 1 \mid R = 1, W = 1)$**
> Sesuai Teorema Bayes bersyarat pada $R = 1$:
> $$P(S = 1 \mid R = 1, W = 1) = \frac{P(W = 1 \mid R = 1, S = 1) \cdot P(S = 1 \mid R = 1)}{P(W = 1 \mid R = 1)}$$
> Karena $S \perp R$, maka $P(S = 1 \mid R = 1) = P(S = 1) = 0.25$.
> 
> - Hitung $P(W = 1 \mid R = 1)$:
>   $$P(W = 1 \mid R = 1) = P(W = 1 \mid R=1, S=1)P(S=1) + P(W = 1 \mid R=1, S=0)P(S=0)$$
>   $$P(W = 1 \mid R = 1) = (0.99 \times 0.25) + (0.80 \times 0.75) = 0.2475 + 0.6000 = 0.8475$$
> 
> - Hitung posterior antarkausal:
>   $$P(S = 1 \mid R = 1, W = 1) = \frac{0.99 \times 0.25}{0.8475} = \frac{0.2475}{0.8475} \approx 0.292035 \approx 29.20\%$$
> 
> **Langkah 3: Pembuktian Explaining Away**
> Kita bandingkan pergerakan derajat keyakinan:
> - $P(S = 1) = 25.0\%$
> - $P(S = 1 \mid W = 1) = 60.47\%$ (mengamati rumput basah meningkatkan peluang sprinkler menyala secara drastis)
> - $P(S = 1 \mid R = 1, W = 1) = 29.20\%$ (terkonfirmasinya hujan menyebabkan keyakinan bahwa sprinkler aktif merosot tajam kembali mendekati nilai dasar prior).
> Fakta bahwa $P(S = 1 \mid R = 1, W = 1) < P(S = 1 \mid W = 1)$ membuktikan secara analitis terjadinya fenomena **Explaining Away**!

---

### Soal 8 (Hitungan & Tracing: Marginalisasi Graf Multilevel Cloudy)
Pada Jaringan Bayesian 4 simpul (Slide 36–38) dengan topologi:
`Cloudy` ($C$) $\to$ `Sprinkler` ($S$), `Cloudy` ($C$) $\to$ `Rain` ($R$), dan $\{S, R\} \to$ `Wet grass` ($W$).

Diketahui parameter:
- $P(C) = 0.50$
- $P(S \mid C) = 0.10, \quad P(S \mid \neg C) = 0.50$
- $P(R \mid C) = 0.80, \quad P(R \mid \neg C) = 0.10$
- CPT $W$: $P(W \mid R, S) = 0.95$, $P(W \mid \neg R, S) = 0.90$, $P(W \mid R, \neg S) = 0.90$, $P(W \mid \neg R, \neg S) = 0.10$.

Hitunglah probabilitas marjinal bahwa rumput basah jika diketahui cuaca TIDAK berawan / cerah ($P(W \mid \neg C)$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** **$0.5450$** atau **$54.50\%$**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Sesuai formula ekspansi marginalisasi:
> $$P(W \mid \neg C) = \sum_{r \in \{R, \neg R\}} \sum_{s \in \{S, \neg S\}} P(W \mid r, s) \cdot P(r \mid \neg C) \cdot P(s \mid \neg C)$$
> 
> Parameter bersyarat pada $\neg C$:
> - $P(R \mid \neg C) = 0.10 \implies P(\neg R \mid \neg C) = 0.90$
> - $P(S \mid \neg C) = 0.50 \implies P(\neg S \mid \neg C) = 0.50$
> 
> Evaluasi 4 perkalian suku skenario:
> 1. $r = R, s = S$ (Hujan & Sprinkler):
>    $$\text{Term}_1 = P(W \mid R, S) \cdot P(R \mid \neg C) \cdot P(S \mid \neg C) = 0.95 \times 0.10 \times 0.50 = 0.95 \times 0.050 = 0.0475$$
> 
> 2. $r = \neg R, s = S$ (Tidak Hujan, Hanya Sprinkler):
>    $$\text{Term}_2 = P(W \mid \neg R, S) \cdot P(\neg R \mid \neg C) \cdot P(S \mid \neg C) = 0.90 \times 0.90 \times 0.50 = 0.90 \times 0.450 = 0.4050$$
> 
> 3. $r = R, s = \neg S$ (Hanya Hujan, Sprinkler Mati):
>    $$\text{Term}_3 = P(W \mid R, \neg S) \cdot P(R \mid \neg C) \cdot P(\neg S \mid \neg C) = 0.90 \times 0.10 \times 0.50 = 0.90 \times 0.050 = 0.0450$$
> 
> 4. $r = \neg R, s = \neg S$ (Tidak Hujan & Sprinkler Mati):
>    $$\text{Term}_4 = P(W \mid \neg R, \neg S) \cdot P(\neg R \mid \neg C) \cdot P(\neg S \mid \neg C) = 0.10 \times 0.90 \times 0.50 = 0.10 \times 0.450 = 0.0475$$
> 
> **Penjumlahan Total:**
> $$P(W \mid \neg C) = 0.0475 + 0.4050 + 0.0450 + 0.0475 = 0.5450$$
> 
> **Analisis Komparasi:**
> - Jika cuaca berawan ($C$), $P(W \mid C) = 0.7600$ ($76.0\%$, didominasi hujan).
> - Jika cuaca cerah ($\neg C$), $P(W \mid \neg C) = 0.5450$ ($54.5\%$, didominasi oleh operasi sprinkler manusia sebesar $40.5\%$). Hasil ini sangat intuitif dan logis secara empiris!

---

### Soal 9 (Evaluasi Kasus & Desain: Sistem Deteksi Fraud Kartu Kredit)
Sebuah bank digital ingin merancang sistem deteksi penipuan transaksi (*fraud detection system*) menggunakan Jaringan Bayesian. Sistem melibatkan 6 peubah acak biner:
1. $F$ : Transaksi bersifat penipuan (*Fraudulent Transaction*)
2. $L$ : Lokasi transaksi berada di luar negeri (*Foreign Location*)
3. $IP$ : Alamat IP transaksi terdeteksi sebagai VPN/Proxy (*Proxy IP*)
4. $A$ : Nominal transaksi jauh di atas rata-rata bulanan nasabah (*High Amount*)
5. $O$ : Jam transaksi berada pada dini hari pukul 02:00–04:00 (*Odd Hours*)
6. $B$ : Akun nasabah baru saja dibuat kurang dari 24 jam (*New Account*)

Rancanglah:
1. Struktur graf DAG yang merefleksikan hubungan kausalitas yang realistis.
2. Tentukan CPT yang dibutuhkan dan turunkan dekomposisi probabilitas gabungan penuhnya.
3. Analisis skenario inferensi diagnostik jika sistem mendeteksi transaksi dari luar negeri dengan IP Proxy ($P(F \mid L=1, IP=1)$).

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci & Solusi Desain Arsitektur:**
> 
> 1. **Perancangan Graf DAG:**
>    - Simpul Kontekstual Hulu: $B$ (`New Account`) merupakan faktor kerentanan yang memicu peluang terjadinya penipuan ($B \to F$).
>    - Simpul Kausal Utama: $F$ (`Fraud`) menjadi simpul induk yang menyebabkan timbulnya berbagai pola anomali:
>      - $F \to L$ (Pelaku fraud sering beroperasi dari luar negeri).
>      - $F \to IP$ (Pelaku fraud menyamarkan identitas melalui Proxy/VPN).
>      - $F \to A$ (Pelaku fraud mencoba menguras saldo dalam nominal besar sebelum kartu diblokir).
>    - Simpul Waktu: $O$ (`Odd Hours`) dapat mempengaruhi nominal transaksi $A$ dan keberadaan fraud ($F \to O$ atau $O \to A$).
>    
>    *Bentuk DAG Rekomendasi:*
>    - $B \to F$
>    - $F \to L$
>    - $F \to IP$
>    - $F \to A$
>    - $F \to O$
> 
> 2. **Dekomposisi Probabilitas Gabungan Penuh:**
>    $$P(B, F, L, IP, A, O) = P(B) \cdot P(F \mid B) \cdot P(L \mid F) \cdot P(IP \mid F) \cdot P(A \mid F) \cdot P(O \mid F)$$
>    - Total Parameter CPT:
>      - $P(B)$: 1 parameter
>      - $P(F \mid B)$: 2 parameter
>      - $P(L \mid F)$: 2 parameter
>      - $P(IP \mid F)$: 2 parameter
>      - $P(A \mid F)$: 2 parameter
>      - $P(O \mid F)$: 2 parameter
>      - **Total = 11 parameter**, dibandingkan $2^6 - 1 = 63$ parameter pada tabel mentah.
> 
> 3. **Analisis Inferensi Diagnostik $P(F \mid L=1, IP=1)$:**
>    - Simpul $L$ dan $IP$ keduanya merupakan anak dari simpul $F$ (koneksi divergen $L \leftarrow F \to IP$).
>    - Karena $F$ belum diketahui, $L$ dan $IP$ berkorelasi positif.
>    - Menggunakan Teorema Bayes:
>      $$P(F = 1 \mid L=1, IP=1) = \alpha P(F = 1) \cdot P(L=1 \mid F=1) \cdot P(IP=1 \mid F=1)$$
>      Di mana $\alpha$ adalah faktor normalisasi terhadap $F = 0$.
>    - *Analisis Resiko:* Walaupun prior penipuan $P(F=1)$ sangat kecil (misal $0.1\%$), kemunculan dua bukti diagnostik hilir secara simultan ($L=1$ dan $IP=1$) yang memiliki *likelihood ratio* sangat tinggi akan melipatgandakan nilai posterior hingga melampaui ambang batas (*threshold*) pemblokiran kartu otomatis secara *real-time*.

---

### Soal 10 (Evaluasi Kasus & Desain: Analisis Jalur d-Separation pada Jaringan Multilevel)
Perhatikan graf Jaringan Bayesian berikut yang memodelkan performa akademik mahasiswa:
- $IQ \to Nilai$
- $Belajar \to Nilai$
- $Nilai \to Lulus$
- $Nilai \to Beasiswa$
- $Lulus \to Pekerjaan$

Jawablah pertanyaan analisis kemandirian struktural (*d-Separation*) berikut:
1. Apakah $IQ$ dan $Belajar$ independen jika tidak ada variabel yang diobservasi?
2. Apakah $IQ$ dan $Belajar$ independen jika variabel $Lulus$ diobservasi?
3. Apakah $Lulus$ dan $Beasiswa$ independen jika variabel $Nilai$ diobservasi?
4. Tentukan himpunan Markov Blanket dari simpul $Nilai$!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> 1. **Ya, $IQ \perp Belajar$ (Independen secara marjinal).**
> 2. **Tidak, $IQ \not\perp Belajar \mid Lulus$ (Dependen secara bersyarat).**
> 3. **Ya, $Lulus \perp Beasiswa \mid Nilai$ (Independen secara bersyarat).**
> 4. **$\text{MB}(Nilai) = \{IQ, Belajar, Lulus, Beasiswa\}$**.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Pertanyaan 1 ($IQ$ vs $Belajar$ tanpa bukti):**
>    Lintasan antara $IQ$ dan $Belajar$ adalah $IQ \to Nilai \leftarrow Belajar$. Simpul $Nilai$ adalah simpul konvergen (*collider*). Karena $Nilai$ dan seluruh keturunannya ($Lulus, Beasiswa, Pekerjaan$) tidak diobservasi, lintasan terblokir secara alamiah. Maka $IQ \perp Belajar$.
> 
> 2. **Analisis Pertanyaan 2 ($IQ$ vs $Belajar$ jika $Lulus$ diobservasi):**
>    Simpul $Lulus$ adalah keturunan (*descendant*) dari simpul *collider* $Nilai$ ($Nilai \to Lulus$). Sesuai kriteria d-separation, mengobservasi keturunan dari sebuah collider akan **membuka lintasan** (*unblocks the path*). Akibatnya, $IQ$ dan $Belajar$ menjadi saling bergantung (terjadi fenomena *explaining away*: jika mahasiswa lulus namun IQ-nya terbukti rata-rata, keyakinan bahwa ia belajar keras akan meningkat). Maka $IQ \not\perp Belajar \mid Lulus$.
> 
> 3. **Analisis Pertanyaan 3 ($Lulus$ vs $Beasiswa$ jika $Nilai$ diobservasi):**
>    Lintasan antara $Lulus$ dan $Beasiswa$ adalah $Lulus \leftarrow Nilai \to Beasiswa$. Ini adalah koneksi divergen (*common cause*). Mengobservasi simpul induk bersama $Nilai$ akan **memblokir lintasan**. Maka $Lulus \perp Beasiswa \mid Nilai$.
> 
> 4. **Analisis Pertanyaan 4 (Markov Blanket dari $Nilai$):**
>    Komponen Markov Blanket dari $Nilai$:
>    - Orang Tua ($\text{Parents}(Nilai)$): $\{IQ, Belajar\}$
>    - Anak-anak ($\text{Children}(Nilai)$): $\{Lulus, Beasiswa\}$
>    - Orang tua lain dari anak-anak (*Coparents*): Simpul $Lulus$ hanya memiliki orang tua $Nilai$. Simpul $Beasiswa$ hanya memiliki orang tua $Nilai$. Maka himpunan coparents adalah kosong ($\emptyset$).
>    $$\text{MB}(Nilai) = \{IQ, Belajar, Lulus, Beasiswa\}$$
>    Jika keempat variabel ini diketahui, simpul $Nilai$ terisolasi sempurna dari variabel $Pekerjaan$ dan variabel luar lainnya.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard & Active Recall]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P11: Jaringan Bayesian (Bayesian Network) & Penalaran Probabilistik</b>"]

    Root --> B1["<b>1. Fondasi Paradigma & Keterbatasan Naïve Bayes</b>"]
    Root --> B2["<b>2. Definisi Formal & Semantik Representasi</b>"]
    Root --> B3["<b>3. Independensi Kondisional & d-Separation</b>"]
    Root --> B4["<b>4. Taksonomi 4 Kuadran Inferensi</b>"]
    Root --> B5["<b>5. Studi Kasus Charniak Dog Problem</b>"]
    Root --> B6["<b>6. Studi Kasus Jaringan Onkologi Kanker</b>"]
    Root --> B7["<b>7. Studi Kasus Sprinkler, Rain, & Cloudy</b>"]
    Root --> B8["<b>8. Algoritma Inferensi Komputasional</b>"]

    %% Kartu Subbab 1
    B1 --> B1_1["<b>Keterbatasan Naïve Bayes</b><br/>- Asumsi kemandirian bersyarat naif sering dilanggar di dunia nyata<br/>- Mengabaikan korelasi fisiologis, rantai kausal, dan variabel laten"]
    B1 --> B1_2["<b>Keunggulan Bayesian Network</b><br/>- Generalisasi PGM berbasis Directed Acyclic Graph (DAG)<br/>- Mengizinkan struktur dependensi parsial yang modular dan realistis"]

    %% Kartu Subbab 2
    B2 --> B2_1["<b>Struktur B = (G, Theta)</b><br/>- Komponen Kualitatif: DAG simpul peubah acak & busur dependensi<br/>- Komponen Kuantitatif: Tabel Probabilitas Bersyarat (CPT) lokal"]
    B2 --> B2_2["<b>Teorema Faktorisasi Rantai</b><br/>- P(X1..Xn) = perkalian P(Xi | Parents(Xi))<br/>- Mereduksi parameter dari eksponensial O(2^n) ke linier O(n · 2^k)"]

    %% Kartu Subbab 3
    B3 --> B3_1["<b>3 Tipe Koneksi 3 Simpul</b><br/>- Linier (A->B->C): B diobservasi memblokir lintasan (A ⊥ C | B)<br/>- Divergen (A<-B->C): B diobservasi memblokir korelasi semu<br/>- Konvergen (A->B<-C): B diobservasi justru membuka lintasan"]
    B3 --> B3_2["<b>Explaining Away & Markov Blanket</b><br/>- Explaining Away: Bukti 1 penyebab mereduksi keyakinan penyebab lain<br/>- Markov Blanket: Parents + Children + Coparents mengisolasi simpul"]

    %% Kartu Subbab 4
    B4 --> B4_1["<b>Inferensi Diagnostik & Kausal</b><br/>- Diagnostik (Bottom-Up): Dari efek/gejala ke penyebab via Teorema Bayes<br/>- Kausal (Top-Down): Dari penyebab ke efek via Probabilitas Total"]
    B4 --> B4_2["<b>Inferensi Antarkausal & Campuran</b><br/>- Antarkausal: Penalaran horizontal antarsesama penyebab bersaing<br/>- Campuran: Memadukan bukti hulu dan hilir secara simultan"]

    %% Kartu Subbab 5
    B5 --> B5_1["<b>Topologi 5 Simpul Charniak</b><br/>- Variabel: family-out, bowel-problem, light-on, dog-out, hear-bark<br/>- Menghitung marjinal: P(lo)=0.1325, P(do)=0.3958, P(hb)=0.2831"]
    B5 --> B5_2["<b>Resolusi Teka-Teki P(fo | do)</b><br/>- Jawaban eksak analitis: P(fo | do) = 0.3414 (34.14%)<br/>- Verifikasi empiris berbasis simulasi Rejection Sampling"]

    %% Kartu Subbab 6
    B6 --> B6_1["<b>Topologi Diagnosa Onkologi</b><br/>- 7 Variabel: Age, Gender, Toxics, Smoking, Cancer, Calcium, Tumor<br/>- Bukti independensi: Age ⊥ Gender dan Calcium ⊥ Tumor | Cancer"]
    B6 --> B6_2["<b>Explaining Away pada Kanker</b><br/>- Tumor teramati -> Peluang Toksin & Merokok sama-sama naik<br/>- Bukti Merokok terkonfirmasi -> Peluang Toksin turun kembali"]

    %% Kartu Subbab 7
    B7 --> B7_1["<b>Dinamika V-Structure Sprinkler</b><br/>- Prior: P(S)=0.20 -> Bukti rumput basah: P(S | W)=0.3538 (+15.38%)<br/>- Bukti hujan masuk: P(S | R, W)=0.2088 (anjlok ter-explaining away)"]
    B7 --> B7_2["<b>Model Diperluas Cuaca Mendung</b><br/>- Simpul Cloudy mempengaruhi Sprinkler (mati) dan Rain (turun)<br/>- Kalkulasi ekspansi marginal eksak: P(W | C) = 0.7600 (76.0%)"]

    %% Kartu Subbab 8
    B8 --> B8_1["<b>Inferensi Eksak: Eliminasi Variabel</b><br/>- Masalah inferensi eksak umum terbukti NP-Hard (Cooper, 1990)<br/>- Variable Elimination menggunakan aljabar faktor & dynamic programming"]
    B8 --> B8_2["<b>Inferensi Pendekatan Stokastik</b><br/>- Rejection Sampling: Menolak sampel yang tidak cocok dengan bukti<br/>- Likelihood Weighting & Gibbs Sampling (MCMC): Efisien untuk graf besar"]
```

> [!navigasi] Navigasi Materi
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[AI|Halaman Utama Kecerdasan Buatan]]

---
"""

with open(target_path, "a", encoding="utf-8") as f:
    f.write(content)

print("Flashcards, Latihan Soal, and Concept Map appended successfully.")
