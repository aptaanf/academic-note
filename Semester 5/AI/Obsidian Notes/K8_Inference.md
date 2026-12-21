---
title: "Inference (Logika Proposisi & First-Order Logic)"
course: "AI"
meeting: "K8"
tags:
  - course/ai
  - type/lecture-notes
  - semester-5
date_created: 2026-12-12
---

# K8: Inference (Logika Proposisi & First-Order Logic)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K7|K7: Knowledge Representation & First-Order Logic]] | **Index Matkul:** [[AI|Halaman Utama AI]] | **Selanjutnya:** [[K9_Naive_Bayes|K9: Statistical Learning — Naïve Bayes]]

> [!abstract] Ringkasan Eksekutif
> Pertemuan ke-8 membahas **teknik inferensi (*inference techniques*)** sebagai mekanisme untuk menurunkan fakta baru ($\alpha$) secara logis dari basis pengetahuan (*Knowledge Base* / $KB$). Pembahasan diawali dengan penyegaran sintaks **Logika Proposisi (*Propositional Logic* / PL)** dan **Logika Orde Pertama (*First-Order Logic* / FOL)** beserta konsep *soundness*, *completeness*, *validity*, dan *satisfiability*. Selanjutnya dibedah tiga algoritma inferensi utama: **(1) Resolusi (*Resolution*)** berbasis pembuktian kontradiksi ($KB \land \neg \alpha$) dalam bentuk *Conjunctive Normal Form* (CNF); **(2) *Forward Chaining*** yang bersifat *data-driven* pada *Horn clauses*; serta **(3) *Backward Chaining*** yang bersifat *goal-driven*. Pada bagian akhir, konsep inferensi diperluas ke **First-Order Logic** melalui aturan instansiasi (*Universal Instantiation* dan *Existential Instantiation*) serta unifikasi variabel yang didemonstrasikan pada studi kasus klasik *Colonel West*.

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Logika & Konsep Dasar Inferensi|1. Fondasi Logika & Konsep Dasar Inferensi]]
>   - [[#1.1 Review Logika Proposisi (Propositional Logic)|1.1 Review Logika Proposisi (Propositional Logic)]]
>   - [[#1.2 Review Sintaks First-Order Logic (FOL)|1.2 Review Sintaks First-Order Logic (FOL)]]
>   - [[#1.3 Entailment, Prosedur Inferensi, Soundness, & Completeness|1.3 Entailment, Prosedur Inferensi, Soundness, & Completeness]]
> - [[#2. Teknik Inferensi Resolusi (Resolution Algorithm)|2. Teknik Inferensi Resolusi (Resolution Algorithm)]]
>   - [[#2.1 Prinsip Proof by Contradiction & Conjunctive Normal Form (CNF)|2.1 Prinsip Proof by Contradiction & Conjunctive Normal Form (CNF)]]
>   - [[#2.2 Empat Langkah Konversi ke CNF|2.2 Empat Langkah Konversi ke CNF]]
>   - [[#2.3 Studi Kasus Wumpus World (Terbukti vs Tidak Terbukti)|2.3 Studi Kasus Wumpus World (Terbukti vs Tidak Terbukti)]]
> - [[#3. Forward Chaining & Backward Chaining pada Horn Clauses|3. Forward Chaining & Backward Chaining pada Horn Clauses]]
>   - [[#3.1 Horn Form & Modus Ponens untuk Horn KBs|3.1 Horn Form & Modus Ponens untuk Horn KBs]]
>   - [[#3.2 Forward Chaining (Data-Driven Inference)|3.2 Forward Chaining (Data-Driven Inference)]]
>   - [[#3.3 Backward Chaining (Goal-Driven Inference)|3.3 Backward Chaining (Goal-Driven Inference)]]
>   - [[#3.4 Perbandingan Kritis: Forward Chaining vs Backward Chaining|3.4 Perbandingan Kritis: Forward Chaining vs Backward Chaining]]
> - [[#4. Inferensi pada First-Order Logic (FOL)|4. Inferensi pada First-Order Logic (FOL)]]
>   - [[#4.1 Instansiasi Kuantor (UI & EI) dan Reduksi ke Propositional Logic|4.1 Instansiasi Kuantor (UI & EI) dan Reduksi ke Propositional Logic]]
>   - [[#4.2 Studi Kasus Lengkap: Masalah Colonel West (Transkripsi ke FOL)|4.2 Studi Kasus Lengkap: Masalah Colonel West (Transkripsi ke FOL)]]
>   - [[#4.3 Forward Chaining vs Backward Chaining pada FOL|4.3 Forward Chaining vs Backward Chaining pada FOL]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Fondasi Logika & Konsep Dasar Inferensi

### 1.1 Review Logika Proposisi (Propositional Logic)

**Logika proposisi (*Propositional Logic* / PL)** merepresentasikan fakta dunia nyata sebagai proposisi atomik yang hanya memiliki dua kemungkinan nilai kebenaran (*logical constants*): $\text{true}$ atau $\text{false}$. Komponen penyusunnya meliputi:

- **Simbol Proposisional (*Atomic Sentences*):** Simbol tunggal seperti $P, Q, S, B_{1,1}, P_{1,2}$ yang masing-masing mewakili satu pernyataan bernilai benar atau salah.
- **Literal:** Berupa kalimat atomik positif ($P$) atau negasinya ($\neg P$).
- **Perangkai Logika (*Logical Connectives*):** Kalimat majemuk dibentuk dengan menggabungkan kalimat atomik menggunakan tanda kurung `(...)` dan lima perangkai baku:

| Simbol | Nama Formal | Pembacaan & Makna Logis |
| :---: | :--- | :--- |
| $\land$ | *Conjunction* (*and*) | Bernilai benar hanya jika kedua operan bernilai benar. |
| $\lor$ | *Disjunction* (*or*) | Bernilai benar jika minimal satu operan bernilai benar. |
| $\Rightarrow$ | *Implication / Conditional* (*implies*) | Jika premis benar, maka konsekuen wajib benar ($\neg \alpha \lor \beta$). |
| $\Leftrightarrow$ | *Biconditional* (*is equivalent*) | Bernilai benar jika kedua sisi memiliki nilai kebenaran yang sama. |
| $\neg$ | *Negation* (*not*) | Membalik nilai kebenaran kalimat. |

Untuk memanipulasi ekspresi logika secara sintaktis tanpa mengubah nilai kebenarannya, digunakan **hukum ekuivalensi logis (*logical equivalence*)**:

$$
\begin{aligned}
(\alpha \land \beta) &\equiv (\beta \land \alpha) && \text{(commutativity of } \land\text{)} \\
(\alpha \lor \beta) &\equiv (\beta \lor \alpha) && \text{(commutativity of } \lor\text{)} \\
((\alpha \land \beta) \land \gamma) &\equiv (\alpha \land (\beta \land \gamma)) && \text{(associativity of } \land\text{)} \\
((\alpha \lor \beta) \lor \gamma) &\equiv (\alpha \lor (\beta \lor \gamma)) && \text{(associativity of } \lor\text{)} \\
\neg(\neg \alpha) &\equiv \alpha && \text{(double-negation elimination)} \\
(\alpha \Rightarrow \beta) &\equiv (\neg \beta \Rightarrow \neg \alpha) && \text{(contraposition)} \\
(\alpha \Rightarrow \beta) &\equiv (\neg \alpha \lor \beta) && \text{(implication elimination)} \\
(\alpha \Leftrightarrow \beta) &\equiv ((\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)) && \text{(biconditional elimination)} \\
\neg(\alpha \land \beta) &\equiv (\neg \alpha \lor \neg \beta) && \text{(De Morgan's law)} \\
\neg(\alpha \lor \beta) &\equiv (\neg \alpha \land \neg \beta) && \text{(De Morgan's law)} \\
(\alpha \land (\beta \lor \gamma)) &\equiv ((\alpha \land \beta) \lor (\alpha \land \gamma)) && \text{(distributivity of } \land \text{ over } \lor\text{)} \\
(\alpha \lor (\beta \land \gamma)) &\equiv ((\alpha \lor \beta) \land (\alpha \lor \gamma)) && \text{(distributivity of } \lor \text{ over } \land\text{)}
\end{aligned}
$$

*Keterangan:*
- $\alpha, \beta, \gamma$ : Sembarang kalimat (*sentences*) dalam logika proposisi.
- $\equiv$ : Relasi ekuivalensi logis yang menyatakan kedua sisi bernilai sama pada seluruh model/interpretasi.

Selain hukum ekuivalensi, terdapat **7 aturan inferensi dasar (*inference rules*)** untuk menurunkan kesimpulan dari premis di dalam *Knowledge Base*:

1. **Modus Ponens:**
   $$\frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta}$$
2. **And-Elimination:**
   $$\frac{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}{\alpha_i}$$
3. **And-Introduction:**
   $$\frac{\alpha_1, \alpha_2, \dots, \alpha_n}{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}$$
4. **Or-Introduction:**
   $$\frac{\alpha_i}{\alpha_1 \lor \alpha_2 \lor \dots \lor \alpha_n}$$
5. **Double-Negation Elimination:**
   $$\frac{\neg(\neg \alpha)}{\alpha}$$
6. **Unit Resolution:**
   $$\frac{\alpha \lor \beta, \quad \neg \beta}{\alpha}$$
7. **Resolution:**
   $$\frac{\alpha \lor \beta, \quad \neg \beta \lor \gamma}{\alpha \lor \gamma} \quad \text{atau ekuivalen dengan} \quad \frac{\neg \alpha \Rightarrow \beta, \quad \beta \Rightarrow \gamma}{\neg \alpha \Rightarrow \gamma}$$

*Keterangan:*
- Garis horizontal memisahkan **premis** (di atas garis) dan **konklusi** yang sah diturunkan (di bawah garis).
- $\alpha_i$ : Elemen ke-$i$ dari suatu konjungsi atau sumber pembentukan disjungsi.

### 1.2 Review Sintaks First-Order Logic (FOL)

Berbeda dengan logika proposisi yang menganggap dunia sebagai sekumpulan fakta terpisah, **First-Order Logic (FOL)** memiliki daya ekspresi yang jauh lebih kaya karena memodelkan **objek**, **properti**, dan **relasi** antar-objek:

- **Term** (ekspresi yang merujuk pada suatu objek):
  - *Constant symbols*: Objek spesifik yang tetap, misal $\text{Fred}, \text{Japan}, \text{Bacterium39}$.
  - *Variables*: Peubah objek generik, misal $x, y, a$.
  - *Function symbols*: Pemetaan dari objek ke objek lain, misal $F(x), \text{Mother-of}(\text{John})$.
- **Sentence** (pernyataan yang bernilai benar atau salah):
  - *Atomic sentence*: Simbol predikat (*predicate symbol*) yang diterapkan pada nol atau lebih *term*, misal $\text{on}(a, b)$, $\text{sister}(\text{Jane}, \text{Joan})$, $\text{sister}(\text{Mother-of}(\text{John}), \text{Jane})$, $\text{its-raining}()$; atau relasi kesamaan antar-term $t_1 = t_2$.
  - *Quantified sentence*: Jika $v$ adalah variabel dan $\Phi$ adalah kalimat, maka $\forall v.\Phi$ (*"for all"* / kuantor universal) dan $\exists v.\Phi$ (*"there exists"* / kuantor eksistensial) merupakan kalimat yang sah.
  - *Complex sentence*: Dibangun menggunakan perangkai logika proposisi $\lor, \land, \Rightarrow, \Leftrightarrow, \neg$.

### 1.3 Entailment, Prosedur Inferensi, Soundness, & Completeness

Tujuan utama inferensi adalah menjawab pertanyaan (*query*) $\alpha$ berdasarkan apa yang diketahui di dalam basis pengetahuan ($KB$): **apakah fakta baru $\alpha$ dapat diturunkan dari $KB$?**

Notasi dasar yang membedakan aspek semantik dan algoritmik adalah:

$$KB \vdash_i \alpha$$

*Keterangan:*
- $KB$ : *Knowledge Base* (himpunan kalimat aksioma dan fakta yang diketahui benar).
- $\vdash_i$ : Kalimat $\alpha$ dapat diturunkan secara sintaktis dari $KB$ menggunakan prosedur inferensi $i$.
- $\models$ : *Logical entailment* (hubungan semantik: pada setiap model di mana $KB$ benar, $\alpha$ juga pasti benar).

Suatu prosedur inferensi $i$ dievaluasi berdasarkan dua properti fundamental:

1. **Soundness (Kebenaran / Sahih):** Prosedur $i$ bersifat *sound* jika dan hanya jika setiap kalimat yang diturunkannya memang benar secara semantik (tidak pernah menghasilkan kesimpulan palsu).
   $$\text{Jika } KB \vdash_i \alpha, \text{ maka } KB \models \alpha$$
2. **Completeness (Kelengkapan):** Prosedur $i$ bersifat *complete* jika dan hanya jika ia mampu menurunkan seluruh kalimat yang secara semantik terkandung dalam $KB$.
   $$\text{Jika } KB \models \alpha, \text{ maka } KB \vdash_i \alpha$$

Hubungan antara *entailment* dengan **validitas** dan **satisfiabilitas** menjadi jembatan algoritmik menuju pembuktian otomatis:

- **Valid (*Valid Sentence*):** Kalimat bernilai benar pada **semua** model, contoh: $\text{True}$, $A \lor \neg A$, $A \Rightarrow A$, $(A \land (A \Rightarrow B)) \Rightarrow B$. Validitas terhubung ke inferensi melalui **Teorema Deduksi (*Deduction Theorem*)**:
  $$KB \models \alpha \iff (KB \Rightarrow \alpha) \text{ bersifat valid}$$
- **Satisfiable (*Satisfiable Sentence*):** Kalimat bernilai benar pada **setidaknya satu** (*some*) model, contoh: $A \lor B$, $C$.
- **Unsatisfiable (*Unsatisfiable Sentence*):** Kalimat bernilai benar pada **tidak ada satu pun** (*no*) model (selalu kontradiksi), contoh: $A \land \neg A$. Sifat ini mendasari metode **Pembuktian dengan Kontradiksi (*Proof by Contradiction* / Refutation)**:
  $$KB \models \alpha \iff (KB \land \neg \alpha) \text{ bersifat unsatisfiable}$$

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#2. Teknik Inferensi Resolusi (Resolution Algorithm)|Selanjutnya: 2. Teknik Inferensi Resolusi]]

---

## 2. Teknik Inferensi Resolusi (Resolution Algorithm)

### 2.1 Prinsip Proof by Contradiction & Conjunctive Normal Form (CNF)

Algoritma **Resolusi** membuktikan $KB \models \alpha$ secara tidak langsung melalui kontradiksi: kita mengasumsikan negasi dari target ($\neg \alpha$) benar bersama $KB$, lalu menunjukkan bahwa gabungan $KB \land \neg \alpha$ menghasilkan **kontradiksi** (*unsatisfiable*).

Agar aturan resolusi dapat diterapkan secara seragam, seluruh ekspresi $KB \land \neg \alpha$ harus diubah terlebih dahulu ke bentuk **Conjunctive Normal Form (CNF)**:

- **Definisi CNF:** Konjungsi ($\land$) dari disjungsi ($\lor$) literal-literal (*clause*). Dalam desain rangkaian digital, bentuk ini analog dengan **POS (*Product of Sums*)**.
- Contoh bentuk CNF: $(A \lor \neg B) \land (B \lor \neg C \lor \neg D)$.

Aturan **Resolusi Umum** mengambil dua klausa yang masing-masing mengandung sepasang **literal komplementer** ($l_i$ dan $m_j$, yakni $l_i = \neg m_j$), lalu menggabungkan seluruh literal sisanya sambil membuang pasangan komplementer tersebut:

$$\frac{l_1 \lor \dots \lor l_k, \qquad m_1 \lor \dots \lor m_n}{l_1 \lor \dots \lor l_{i-1} \lor l_{i+1} \lor \dots \lor l_k \lor m_1 \lor \dots \lor m_{j-1} \lor m_{j+1} \lor \dots \lor m_n}$$

*Keterangan:*
- $l_1, \dots, l_k$ dan $m_1, \dots, m_n$ : Literal-literal penyusun dua klausa yang diresolusi.
- $l_i$ dan $m_j$ : Sepasang literal komplementer (misalnya $P_{1,2}$ dan $\neg P_{1,2}$).
- Jika dua klausa unit yang saling berlawanan ($P$ dan $\neg P$) diresolusi, hasilnya adalah **klausa kosong (*empty clause* $\square$)** yang merepresentasikan nilai $\text{False}$ (kontradiksi mutlak).

Pseudocode algoritma **PL-Resolution** bekerja secara iteratif:

```text
function PL-RESOLUTION(KB, α) returns true or false
    clauses ← the set of clauses in the CNF representation of KB ∧ ¬α
    new ← { }
    loop do
        for each C_i, C_j in clauses do
            resolvents ← PL-RESOLVE(C_i, C_j)
            if resolvents contains the empty clause then return true
            new ← new ∪ resolvents
        if new ⊆ clauses then return false
        clauses ← clauses ∪ new
```

Terdapat tepat **dua kondisi berhenti (*stop condition*)**:
1. **Ditemukan klausa kosong ($\square$):** Artinya $KB \land \neg \alpha$ bersifat *unsatisfiable* (kontradiktif). Maka **$KB \models \alpha$** terbukti bernilai **true**.
2. **Tidak ada klausa baru yang dapat dibentuk ($\text{new} \subseteq \text{clauses}$):** Artinya $KB \land \neg \alpha$ tetap *satisfiable*. Maka **$KB \not\models \alpha$** ($\alpha$ tidak dapat dibuktikan dari $KB$).

### 2.2 Empat Langkah Konversi ke CNF

Setiap kalimat logika proposisi dapat dikonversi menjadi bentuk CNF secara sistematis dalam empat tahapan:

1. **Eliminasi bikondisional ($\Leftrightarrow$):** Ganti $\alpha \Leftrightarrow \beta$ dengan $(\alpha \Rightarrow \beta) \land (\beta \Rightarrow \alpha)$.
2. **Eliminasi implikasi ($\Rightarrow$):** Ganti $\alpha \Rightarrow \beta$ dengan $\neg \alpha \lor \beta$.
3. **Dorong negasi ($\neg$) ke dalam:** Gunakan hukum **De Morgan** ($\neg(\alpha \land \beta) \equiv \neg\alpha \lor \neg\beta$, $\neg(\alpha \lor \beta) \equiv \neg\alpha \land \neg\beta$) dan eliminasi negasi ganda ($\neg(\neg\alpha) \equiv \alpha$) sehingga $\neg$ hanya menempel pada simbol atomik (menjadi literal).
4. **Terapkan hukum distributivitas ($\lor$ atas $\land$):** Ubah pola $\alpha \lor (\beta \land \gamma)$ menjadi $(\alpha \lor \beta) \land (\alpha \lor \gamma)$ hingga seluruh kalimat menjadi konjungsi dari klausa-klausa disjungsi.

### 2.3 Studi Kasus Wumpus World (Terbukti vs Tidak Terbukti)

Misalkan agen berada di petak $[1,1]$ pada lingkungan *Wumpus World* dan tidak merasakan embusan angin (*no breeze*), sehingga basis pengetahuan menyatakan:

$$KB = \left(B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})\right) \land \neg B_{1,1}$$

*Keterangan:*
- $B_{1,1}$ : Terdapat *breeze* (angin) di petak $[1,1]$.
- $P_{1,2}, P_{2,1}$ : Terdapat *pit* (lubang) di petak $[1,2]$ atau $[2,1]$.

#### Kasus 1: Query $\alpha = \neg P_{1,2}$ (Apakah petak $[1,2]$ aman dari lubang?)

Bentuk kontradiksi yang harus diuji ketakmemuaskannya adalah:

$$KB \land \neg \alpha = \left(B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})\right) \land \neg B_{1,1} \land P_{1,2}$$

**Konversi ke CNF:**
1. **Eliminasi $\Leftrightarrow$:**
   $$(B_{1,1} \Rightarrow (P_{1,2} \lor P_{2,1})) \land ((P_{1,2} \lor P_{2,1}) \Rightarrow B_{1,1}) \land \neg B_{1,1} \land P_{1,2}$$
2. **Eliminasi $\Rightarrow$:**
   $$(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg(P_{1,2} \lor P_{2,1}) \lor B_{1,1}) \land \neg B_{1,1} \land P_{1,2}$$
3. **Dorong $\neg$ ke dalam (De Morgan):**
   $$(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land ((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1}) \land \neg B_{1,1} \land P_{1,2}$$
4. **Distributivitas ($\lor$ atas $\land$):**
   $$(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1}) \land \neg B_{1,1} \land P_{1,2}$$

> [!tip] Bedah Langkah 4: Mengapa Muncul 5 Klausa CNF & Bagaimana Graf Resolusi Bekerja?
> 1. **Mengapa Langkah 3 belum berbentuk CNF?**
>    Syarat CNF adalah **$\land$ (AND) di luar, $\lor$ (OR) di dalam**. Pada Langkah 3, potongan kedua berbentuk $((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1})$ — operator $\land$ masih terjebak di dalam kurung dan $\lor$ ada di luar.
> 2. **Cara kerja distributivitas ($\lor$ atas $\land$):**
>    Anggap $X = \neg P_{1,2}$, $Y = \neg P_{2,1}$, dan $Z = B_{1,1}$, lalu terapkan identitas $(X \land Y) \lor Z \equiv (X \lor Z) \land (Y \lor Z)$ (analoginya seperti mendistribusikan $Z$ ke masing-masing suku di dalam kurung):
>    $$((\neg P_{1,2} \land \neg P_{2,1}) \lor B_{1,1}) \equiv (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1})$$
>    Secara intuitif, aturan *"jika tidak ada lubang di $[1,2]$ maupun $[2,1]$, atau ada angin di $[1,1]$"* dipecah menjadi dua aturan implikasi yang setara: *"jika ada lubang di $[1,2]$, maka pasti berangin di $[1,1]$"* ($P_{1,2} \Rightarrow B_{1,1}$) **DAN** *"jika ada lubang di $[2,1]$, maka pasti berangin di $[1,1]$"* ($P_{2,1} \Rightarrow B_{1,1}$).
> 3. **Hasil akhir: 5 klausa CNF siap resolusi:**
>    Setiap kurung yang dihubungkan oleh $\land$ adalah **1 klausa terpisah** (total 5 kotak pada baris paling atas graf):
>    - **Klausa 1:** $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$ (asal: $B_{1,1} \Rightarrow P_{1,2} \lor P_{2,1}$)
>    - **Klausa 2:** $\neg P_{1,2} \lor B_{1,1}$ (hasil pecahan distributivitas pertama)
>    - **Klausa 3:** $\neg P_{2,1} \lor B_{1,1}$ (hasil pecahan distributivitas kedua)
>    - **Klausa 4:** $\neg B_{1,1}$ (fakta persepsi: tidak ada angin di $[1,1]$)
>    - **Klausa 5:** $P_{1,2}$ (negasi kueri $\neg \alpha$ untuk pembuktian kontradiksi)
> 4. **Jejak menuju $\square$ pada graf:**
>    Algoritma `PL-RESOLUTION` mencoba meresolusi pasangan klausa yang memiliki literal berlawanan, sehingga baris tengah memunculkan 6 kotak resolven sekaligus (empat kotak kiri adalah tautologi seperti $P_{1,2} \lor P_{2,1} \lor \neg P_{1,2}$ yang sebenarnya tidak berguna untuk pembuktian). Namun, jalur terpendek menuju kontradiksi hanya membutuhkan dua langkah inti:
>    - **Langkah A:** Resolusi **Klausa 2** ($\neg P_{1,2} \lor B_{1,1}$) dengan **Klausa 4** ($\neg B_{1,1}$) $\longrightarrow$ literal komplementer $B_{1,1}$ dan $\neg B_{1,1}$ saling meniadakan, menghasilkan klausa unit **$\neg P_{1,2}$** (kotak paling kanan di baris tengah).
>    - **Langkah B:** Resolusi hasil **$\neg P_{1,2}$** dengan **Klausa 5** ($P_{1,2}$) $\longrightarrow$ seluruh literal habis saling meniadakan dan menghasilkan **klausa kosong ($\square$)**.

Kelima klausa CNF tersebut kemudian diresolusi secara berpasangan hingga menghasilkan klausa kosong:

![[ai-k8-resolution-wumpus-graph-01.png]]

**Analisis Teknis Diagram (Graf Resolusi Wumpus World):**
- **Baris Atas (5 Klausa Awal CNF):** Terdiri atas $\neg P_{2,1} \lor B_{1,1}$, $\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}$, $\neg P_{1,2} \lor B_{1,1}$, $\neg B_{1,1}$, dan $P_{1,2}$.
- **Alur Resolusi Antar-Pasangan:** Pasangan $\neg P_{1,2} \lor B_{1,1}$ dan $\neg B_{1,1}$ memiliki literal komplementer $B_{1,1}$ dan $\neg B_{1,1}$, sehingga menghasilkan klausa unit baru $\neg P_{1,2}$. Demikian pula resolusi lainnya menurunkannya secara paralel (termasuk $\neg P_{2,1}$ dari $\neg P_{2,1} \lor B_{1,1}$ dengan $\neg B_{1,1}$).
- **Kondisi Berhenti (*Empty Clause*):** Klausa unit hasil penurunan $\neg P_{1,2}$ diresolusi dengan klausa negasi kueri $P_{1,2}$, melenyapkan seluruh literal dan menghasilkan **klausa kosong ($\square$)**. Ini membuktikan $KB \land \neg \alpha$ kontradiktif, sehingga $KB \models \neg P_{1,2}$ (**terbukti $\alpha = \neg P_{1,2}$ bernilai True**).

#### Kasus 2: Query $\alpha = P_{2,1}$ (Apakah pasti ada lubang di petak $[2,1]$?)

Bentuk kontradiksi yang diuji:

$$KB \land \neg \alpha = \left(B_{1,1} \Leftrightarrow (P_{1,2} \lor P_{2,1})\right) \land \neg B_{1,1} \land \neg P_{2,1}$$

Setelah melewati 4 langkah konversi CNF yang identik, diperoleh himpunan klausa:

$$(\neg B_{1,1} \lor P_{1,2} \lor P_{2,1}) \land (\neg P_{1,2} \lor B_{1,1}) \land (\neg P_{2,1} \lor B_{1,1}) \land \neg B_{1,1} \land \neg P_{2,1}$$

Karena semua klausa unit yang dapat diturunkan hanya mencakup $\neg B_{1,1}$, $\neg P_{1,2}$, dan $\neg P_{2,1}$ (tidak ada literal positif $P_{2,1}$ untuk mengkontradiksikan $\neg P_{2,1}$), algoritma akan mencapai kondisi $\text{new} \subseteq \text{clauses}$ tanpa pernah menemukan klausa kosong $\square$. Dengan demikian, **$KB \not\models P_{2,1}$** ($\alpha = P_{2,1}$ tidak terbukti; bahkan petak $[2,1]$ dipastikan tidak berlubang).

> [!navigasi] Navigasi Subbab
> [[#1. Fondasi Logika & Konsep Dasar Inferensi|Sebelumnya: 1. Fondasi Logika & Konsep Dasar Inferensi]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#3. Forward Chaining & Backward Chaining pada Horn Clauses|Selanjutnya: 3. Forward & Backward Chaining]]

---

## 3. Forward Chaining & Backward Chaining pada Horn Clauses

### 3.1 Horn Form & Modus Ponens untuk Horn KBs

Resolusi umum pada CNF bisa bersifat eksponensial pada kasus terburuk. Namun, jika basis pengetahuan dapat ditulis dalam bentuk **Horn Form**, inferensi menjadi jauh lebih efisien (linier terhadap ukuran $KB$):

- **Definisi Horn Clause:** Disjungsi literal yang memiliki **paling banyak 1 literal positif**. Secara operasional, *Horn clause* berbentuk salah satu dari dua pola:
  1. **Simbol proposisi tunggal (fakta):** Misal $C$, $A$, $B$.
  2. **Implikasi (*definite clause*):** Konjungsi simbol premis (*body/premise*) yang berimplikasi pada satu simbol kesimpulan (*head*):
     $$\alpha_1 \land \alpha_2 \land \dots \land \alpha_n \Rightarrow \beta$$
     Contoh $KB$ dalam *Horn Form*: $C \land (B \Rightarrow A) \land (C \land D \Rightarrow B)$.
- **Modus Ponens untuk Horn KBs:** Aturan inferensi tunggal yang digunakan berulang kali oleh *Forward* dan *Backward Chaining* adalah:
  $$\frac{\alpha_1, \dots, \alpha_n, \qquad \alpha_1 \land \dots \land \alpha_n \Rightarrow \beta}{\beta}$$

### 3.2 Forward Chaining (Data-Driven Inference)

**Forward Chaining (FC)** bekerja dari fakta menuju kesimpulan (**maju / *data-driven***): setiap kali seluruh premis suatu aturan implikasi sudah terpenuhi di dalam $KB$, aturan tersebut ditembak (*fire*) untuk menambahkan kepala (*head*) aturan ke dalam $KB$ hingga kueri $q$ ditemukan.

Algoritma **PL-FC-ENTAILS?** (*sound* dan *complete* untuk *Horn KB*) melacak kesiapan setiap aturan menggunakan tabel penghitung `count[c]`:

```text
function PL-FC-ENTAILS?(KB, q) returns true or false
    local variables: count, a table, indexed by clause, initially the number of premises
                     inferred, a table, indexed by symbol, each entry initially false
                     agenda, a list of symbols, initially the symbols known to be true

    while agenda is not empty do
        p ← POP(agenda)
        unless inferred[p] do
            inferred[p] ← true
            for each Horn clause c in whose premise p appears do
                decrement count[c]
                if count[c] = 0 then do
                    if HEAD[c] = q then return true
                    PUSH(HEAD[c], agenda)
    return false
```

```mermaid
flowchart LR
    A["Inisialisasi agenda = fakta awal<br/>count[c] = jumlah premis aturan c"] --> B{"agenda kosong?"}
    B -- "Ya" --> C["Return false (q tidak terbukti)"]
    B -- "Tidak" --> D["Pop simbol p dari agenda"]
    D --> E{"inferred[p] == false?"}
    E -- "Sudah true" --> B
    E -- "Belum" --> F["Set inferred[p] = true<br/>Kurangi count[c] tiap aturan yg memuat p"]
    F --> G{"Ada count[c] == 0?"}
    G -- "Tidak" --> B
    G -- "Ya" --> H{"HEAD[c] == q?"}
    H -- "Ya" --> I["Return true (q terbukti)"]
    H -- "Tidak" --> J["Push HEAD[c] ke agenda"] --> B
```

Perhatikan penelusuran contoh pada graf AND-OR berikut untuk membuktikan kueri $Q$ dari tujuh kalimat Horn di sebelah kiri:

![[ai-k8-forward-chaining-andor-02.png]]

**Analisis Teknis Diagram (Graf AND-OR Forward Chaining):**
- **Struktur Basis Pengetahuan & Inisialisasi:** Fakta awal $A$ dan $B$ masuk ke `agenda`. Nilai awal `count` masing-masing aturan adalah jumlah premisnya: aturan $P \Rightarrow Q$ bernilai `1`, sedangkan empat aturan lainnya ($L \land M \Rightarrow P$, $B \land L \Rightarrow M$, $A \land P \Rightarrow L$, $A \land B \Rightarrow L$) bernilai `2` (ditandai busur melengkung di bawah titik cabang sebagai gerbang logika **AND**).
- **Urutan Penembakan Aturan (*Firing*):**
  1. Memproses $A$ menurunkan `count` aturan $A \land P \Rightarrow L$ dan $A \land B \Rightarrow L$ dari `2` menjadi `1`.
  2. Memproses $B$ menurunkan `count` aturan $A \land B \Rightarrow L$ menjadi `0` (dan $B \land L \Rightarrow M$ menjadi `1`). Karena `count = 0`, $L$ dipicu dan masuk ke `agenda` (lingkaran merah).
  3. Memproses $L$ menurunkan `count` aturan $B \land L \Rightarrow M$ menjadi `0` dan $L \land M \Rightarrow P$ menjadi `1`, sehingga $M$ terpicu masuk ke `agenda`.
  4. Memproses $M$ menurunkan `count` aturan $L \land M \Rightarrow P$ menjadi `0`, sehingga $P$ terbukti.
  5. Memproses $P$ menurunkan `count` aturan $P \Rightarrow Q$ menjadi `0` (sekaligus mengurangi aturan $A \land P \Rightarrow L$ menjadi `0`), yang langsung membuktikan kepala $Q$ (**return true**).
- **Implikasi:** Seluruh angka `0` berwarna merah di tiap simpul aturan menandakan semua premis aturan telah terpenuhi dan jalur pembuktian dari bawah ($A, B$) ke atas ($Q$) tuntas.

### 3.3 Backward Chaining (Goal-Driven Inference)

**Backward Chaining (BC)** bekerja secara terbalik (**mundur / *goal-driven***): dimulai dari kueri target $Q$ lalu menelusuri aturan-aturan yang kesimpulannya menghasilkan $Q$. Untuk membuktikan $Q$ dengan BC:
1. Periksa apakah $Q$ sudah diketahui sebagai fakta di $KB$, **atau**
2. Buktikan secara rekursif seluruh premis dari salah satu aturan yang kepalanya adalah $Q$.

Agar tidak terjebak perulangan tak berujung atau kerja ganda, implementasi BC wajib menerapkan dua mekanisme pengaman:
- **Menghindari *Loop* (*Avoid loops*):** Periksa apakah *subgoal* baru sudah berada di dalam tumpukan tujuan (*goal stack*) yang sedang aktif.
- **Menghindari Kerja Berulang (*Avoid repeated work*):** Catat (*memoize*) apakah suatu *subgoal* sudah pernah terbukti benar atau sudah dipastikan gagal sebelumnya.

![[ai-k8-backward-chaining-andor-03.png]]

**Analisis Teknis Diagram (Graf AND-OR Backward Chaining):**
- **Kode Warna Status Graf:** Lingkaran **merah penuh** menyatakan fakta yang sudah diketahui/terbukti ($A, B$), sedangkan lingkaran **hijau** menyatakan *subgoal* yang sedang aktif berada di *goal stack* ($Q \rightarrow P \rightarrow L \rightarrow M$).
- **Mekanisme Pembuktian Mundur & Penanganan Siklus:**
  1. Target awal $Q$ diletakkan di *goal stack* melalui aturan $P \Rightarrow Q$, memunculkan *subgoal* $P$.
  2. Aturan $L \land M \Rightarrow P$ menuntut pembuktian $L$ dan $M$. Saat membuktikan $L$, terdapat dua pilihan aturan: $A \land P \Rightarrow L$ dan $A \land B \Rightarrow L$.
  3. Pada cabang kiri $A \land P \Rightarrow L$, fakta $A$ langsung cocok (*satisfied*), namun saat mencoba membuktikan $P$, algoritma mendeteksi bahwa $P$ **sudah ada di *goal stack*** (ditunjukkan busur melingkar dari $P$ ke bawah). Cabang ini dihentikan untuk mencegah *infinite loop*.
  4. Algoritma beralih ke cabang kanan $A \land B \Rightarrow L$; karena $A$ dan $B$ sama-sama fakta yang diketahui (lingkaran merah berlapis cincin hijau), $L$ langsung terbukti.
  5. Selanjutnya $M$ dibuktikan melalui $B \land L \Rightarrow M$ (keduanya sudah diketahui/terbukti), yang akhirnya melengkapi pembuktian $P$ dan menutup target utama $Q$.

### 3.4 Perbandingan Kritis: Forward Chaining vs Backward Chaining

| Aspek Perbandingan | Forward Chaining (FC) | Backward Chaining (BC) |
| :--- | :--- | :--- |
| **Arah & Paradigma** | **Data-driven** (maju: fakta $\rightarrow$ konklusi). Pemrosesan otomatis/tak sadar. | **Goal-driven** (mundur: kueri/tujuan $\rightarrow$ premis pendukung). |
| **Efisiensi Pekerjaan** | Berisiko melakukan banyak inferensi yang **tidak relevan** terhadap target $q$ karena semua aturan yang premisnya terpenuhi ikut ditembak. | Hanya menelusuri aturan yang relevan dengan target $q$. |
| **Kompleksitas Waktu** | Linier terhadap ukuran $KB$ dalam skenario terburuk: $O(\lvert KB \rvert)$. | Bisa **jauh lebih kecil daripada linier** terhadap ukuran $KB$ ($\ll O(\lvert KB \rvert)$) karena cabang tak relevan diabaikan. |
| **Cocok Untuk Kasus** | Pengenalan objek (*object recognition*), pemantauan sensor kontinu, pengambilan keputusan rutin berbasis aliran data baru. | Pemecahan masalah (*problem-solving*) dan diagnostik spesifik, misal: *"Di mana kunci saya?"* atau *"Bagaimana syarat masuk program PhD?"*. |

> [!navigasi] Navigasi Subbab
> [[#2. Teknik Inferensi Resolusi (Resolution Algorithm)|Sebelumnya: 2. Teknik Inferensi Resolusi]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#4. Inferensi pada First-Order Logic (FOL)|Selanjutnya: 4. Inferensi pada First-Order Logic]]

---

## 4. Inferensi pada First-Order Logic (FOL)

### 4.1 Instansiasi Kuantor (UI & EI) dan Reduksi ke Propositional Logic

Pendekatan paling mendasar untuk melakukan inferensi pada **First-Order Logic (FOL)** adalah mengidentifikasi basis pengetahuan FOL lalu **mereduksinya menjadi Logika Proposisi (PL)** melalui proses **instansiasi** (*instantiation*) sebelum menerapkan aturan inferensi seperti *Modus Ponens* atau *Resolusi*.

Terdapat dua aturan instansiasi utama:

1. **Universal Instantiation (UI):** Pada aturan berkuantor universal ($\forall$), ganti variabel dengan **semua** atau sembarang simbol objek (*ground term*) yang relevan di dalam domain.
   - *Contoh:* Dari $\forall x \; \text{King}(x) \land \text{Greedy}(x) \Rightarrow \text{Evil}(x)$, dapat diturunkan:
     - $\text{King}(\text{John}) \land \text{Greedy}(\text{John}) \Rightarrow \text{Evil}(\text{John})$
     - $\text{King}(\text{Richard}) \land \text{Greedy}(\text{Richard}) \Rightarrow \text{Evil}(\text{Richard})$
     - $\text{King}(\text{Father}(\text{John})) \land \text{Greedy}(\text{Father}(\text{John})) \Rightarrow \text{Evil}(\text{Father}(\text{John}))$
2. **Existential Instantiation (EI):** Pada aturan berkuantor eksistensial ($\exists$), substitusikan variabel dengan **satu simbol konstanta baru** (konstanta Skolem yang belum pernah dipakai sebelumnya) untuk merepresentasikan objek yang eksistensinya dijamin, gunakan aturan hasil substitusi tersebut, lalu buang aturan berkuantor $\exists$ aslinya.

**Contoh Ringkas Inferensi FOL:**
Misalkan $KB$ memuat:
- $\forall x \; \text{King}(x) \land \text{Greedy}(x) \Rightarrow \text{Evil}(x)$
- $\text{King}(\text{John})$
- $\forall y \; \text{Greedy}(y)$

Untuk menjawab kueri *"Apakah John jahat ($\text{Evil}(\text{John})$)?"*:
1. Terapkan **UI** dengan substitusi $\{x/\text{John}\}$ pada kalimat pertama dan $\{y/\text{John}\}$ pada kalimat ketiga $\rightarrow$ diperoleh $\text{King}(\text{John}) \land \text{Greedy}(\text{John}) \Rightarrow \text{Evil}(\text{John})$ dan $\text{Greedy}(\text{John})$.
2. Terapkan **Modus Ponens** bersama fakta $\text{King}(\text{John})$ $\rightarrow$ langsung disimpulkan **$\text{Evil}(\text{John})$**.

### 4.2 Studi Kasus Lengkap: Masalah Colonel West (Transkripsi ke FOL)

Pertimbangkan narasi hukum klasik berikut:
> *"The law says that it is a crime for an American to sell weapons to hostile nations. The country Nono, an enemy of America, has some missiles, and all of its missiles were sold to it by Colonel West, who is American."*
> **Query:** Buktikan bahwa **Colonel West adalah seorang kriminal** ($\text{Criminal}(\text{West})$).

Seluruh pernyataan dipecah menjadi 7 kalimat FOL (menggunakan EI untuk misil milik Nono dengan konstanta Skolem $M_1$):

1. *"It is a crime for an American to sell weapons to hostile nations"*:
   $$\text{American}(x) \land \text{Weapon}(y) \land \text{Sells}(x, y, z) \land \text{Hostile}(z) \Rightarrow \text{Criminal}(x)$$
2. *"Nono ... has some missiles"* ($\exists x \; \text{Owns}(\text{Nono}, x) \land \text{Missile}(x)$) $\xrightarrow{\text{EI } \{x/M_1\}}$:
   $$\text{Owns}(\text{Nono}, M_1) \quad \text{dan} \quad \text{Missile}(M_1)$$
3. *"All of its missiles were sold to it by Colonel West"*:
   $$\text{Missile}(x) \land \text{Owns}(\text{Nono}, x) \Rightarrow \text{Sells}(\text{West}, x, \text{Nono})$$
4. *"Missiles are weapons"*:
   $$\text{Missile}(x) \Rightarrow \text{Weapon}(x)$$
5. *"An enemy of America counts as 'hostile'"*:
   $$\text{Enemy}(x, \text{America}) \Rightarrow \text{Hostile}(x)$$
6. *"West, who is American ..."*:
   $$\text{American}(\text{West})$$
7. *"The country Nono, an enemy of America ..."*:
   $$\text{Enemy}(\text{Nono}, \text{America})$$

*Keterangan:*
- Predikat: $\text{American}(x)$, $\text{Weapon}(y)$, $\text{Sells}(x, y, z)$ ($x$ menjual $y$ ke $z$), $\text{Hostile}(z)$, $\text{Criminal}(x)$, $\text{Owns}(x, y)$, $\text{Missile}(x)$, dan $\text{Enemy}(x, y)$.
- Konstanta: $\text{West}, \text{Nono}, \text{America}, M_1$ (konstanta Skolem hasil *Existential Instantiation*).

### 4.3 Forward Chaining vs Backward Chaining pada FOL

#### A. Forward Chaining FOL (Bottom-Up Proof)

![[ai-k8-fol-fc-colonel-west-04.png]]

**Analisis Teknis Diagram (Forward Chaining FOL — Colonel West):**
- **Lapisan Dasar (Fakta Awal):** Dimulai dari empat fakta atomik yang tersedia di $KB$: $\text{American}(\text{West})$, $\text{Missile}(M_1)$, $\text{Owns}(\text{Nono}, M_1)$, dan $\text{Enemy}(\text{Nono}, \text{America})$.
- **Iterasi Inferensi Lapis Tengah:**
  - Dari $\text{Missile}(M_1)$ dan aturan (4) diturunkan $\text{Weapon}(M_1)$.
  - Dari konjungsi (busur AND) $\text{Missile}(M_1) \land \text{Owns}(\text{Nono}, M_1)$ melalui aturan (3) diturunkan $\text{Sells}(\text{West}, M_1, \text{Nono})$.
  - Dari $\text{Enemy}(\text{Nono}, \text{America})$ dan aturan (5) diturunkan $\text{Hostile}(\text{Nono})$.
- **Puncak Pohon (Kesimpulan Terbukti):** Keempat komponen di lapisan tengah—$\text{American}(\text{West})$, $\text{Weapon}(M_1)$, $\text{Sells}(\text{West}, M_1, \text{Nono})$, dan $\text{Hostile}(\text{Nono})$—memenuhi seluruh premis aturan (1) dengan substitusi $\{x/\text{West}, y/M_1, z/\text{Nono}\}$, sehingga menurunkan **$\text{Criminal}(\text{West})$** (*Proven!*).

#### B. Backward Chaining FOL (Top-Down Proof dengan Unifikasi)

![[ai-k8-fol-bc-colonel-west-05.png]]

**Analisis Teknis Diagram (Backward Chaining FOL — Colonel West):**
- **Akar Kueri & Pengikatan Variabel (*Variable Binding*):** Pencarian dimulai dari tujuan $\text{Criminal}(\text{West})$. Kueri ini diunifikasi dengan kepala aturan (1) menghasilkan substitusi $\{x/\text{West}\}$ dan memecah tujuan menjadi 4 subgoal: $\text{American}(\text{West})$, $\text{Weapon}(y)$, $\text{Sells}(\text{West}, y, z)$, dan $\text{Hostile}(z)$.
- **Penelusuran Subgoal Kiri ke Kanan:**
  1. $\text{American}(\text{West})$ langsung cocok dengan fakta (6) tanpa substitusi tambahan (`{ }`).
  2. $\text{Weapon}(y)$ diturunkan mundur via aturan (4) menjadi $\text{Missile}(y)$, yang cocok dengan fakta $\text{Missile}(M_1)$ dan mengikat variabel **$\{y/M_1\}$**.
  3. Nilai ikatan $y = M_1$ diteruskan ke subgoal berikutnya menjadi $\text{Sells}(\text{West}, M_1, z)$. Via aturan (3), hal ini diunifikasi dengan mengikat **$\{z/\text{Nono}\}$** dan menuntut pembuktian $\text{Missile}(M_1)$ serta $\text{Owns}(\text{Nono}, M_1)$—keduanya langsung cocok dengan fakta (`{ }`).
  4. Nilai ikatan $z = \text{Nono}$ diteruskan ke subgoal terakhir menjadi $\text{Hostile}(\text{Nono})$. Via aturan (5), subgoal turun menjadi $\text{Enemy}(\text{Nono}, \text{America})$ yang cocok dengan fakta (7) (`{ }`).
- **Hasil Akhir:** Seluruh himpunan substitusi $\{x/\text{West}, y/M_1, z/\text{Nono}\}$ konsisten dan seluruh daun pohon cocok dengan fakta di $KB$, sehingga **$\text{Criminal}(\text{West})$ terbukti (*Proven!*)**.

```mermaid
flowchart TD
    Q["Query: Criminal(West)"] -->|"Aturan 1: {x/West}"| S1["American(West)<br/>Cocok Fakta {}"]
    Q --> S2["Weapon(y)"]
    Q --> S3["Sells(West, M1, z)<br/>{z/Nono}"]
    Q --> S4["Hostile(Nono)"]
    S2 -->|"Aturan 4"| S2a["Missile(y)<br/>Cocok Fakta {y/M1}"]
    S3 -->|"Aturan 3"| S3a["Missile(M1) {} & Owns(Nono, M1) {}"]
    S4 -->|"Aturan 5"| S4a["Enemy(Nono, America) {}"]
```

> [!navigasi] Navigasi Subbab
> [[#3. Forward Chaining & Backward Chaining pada Horn Clauses|Sebelumnya: 3. Forward & Backward Chaining]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|Selanjutnya: Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

> [!info] Bank Soal Esai Interaktif (Arsip UAS AI 2021, UAS AI 2023, &amp; Latihan FC/BC)
> Latihan evaluasi bab ini tersedia dalam berkas HTML interaktif mandiri berisi **3 soal esai**:
> 1. **Soal 1 (UAS 2021):** Translasi FOPL &amp; pembuktian resolusi pada basis pengetahuan *Ani &amp; Coklat* ([`UAS AI 2021.pdf`](../Soal/UAS%20AI%202021.pdf), bagian **Inference FOL**).
> 2. **Soal 2 (UAS 2023):** Pembuktian resolusi *Proof by Contradiction* pada **Wumpus World** untuk $\alpha = \neg P_{1,2}$ ([`UAS AI 2023.pdf`](../Soal/UAS%20AI%202023.pdf), **Kode soal KPR** Soal No. 1).
> 3. **Soal 3 (Latihan FC &amp; BC):** Penulisan *definite clause*, pembuktian *Forward Chaining* &amp; *Backward Chaining* pada kaidah *Ani &amp; Coklat*, serta perbedaan cara kerja keduanya.

![[K8_Inference_Soal.html]]

> [!tip] Buka di Browser
> Untuk tampilan layar penuh, buka berkas [`K8_Inference_Soal.html`](../Soal/K8_Inference_Soal.html).

> [!navigasi] Navigasi Subbab
> [[#4. Inferensi pada First-Order Logic (FOL)|Sebelumnya: 4. Inferensi pada FOL]] | [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|Selanjutnya: Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>K8: Inference (Propositional Logic & FOL)</b>"]

    Root --> B1["<b>1. Fondasi Logika & Evaluasi Inferensi</b>"]
    Root --> B2["<b>2. Algoritma Resolusi (CNF)</b>"]
    Root --> B3["<b>3. Forward & Backward Chaining</b>"]
    Root --> B4["<b>4. Inferensi First-Order Logic (FOL)</b>"]

    %% Kartu Penjelas Subbab 1
    B1 --> B1_1["<b>Propositional Logic & FOL</b><br/>- PL: simbol atomik, 5 perangkai, 7 aturan inferensi<br/>- FOL: term, predikat, fungsi, kuantor ∀ dan ∃<br/>- Ekuivalensi logis menjaga nilai kebenaran"]
    B1 --> B1_2["<b>Kualitas Prosedur Inferensi</b><br/>- Soundness: derivasi ⊢ menjamin entailment ⊨<br/>- Completeness: semua ⊨ mampu diturunkan via ⊢<br/>- Teorema Deduksi vs Proof by Contradiction"]

    %% Kartu Penjelas Subbab 2
    B2 --> B2_1["<b>Konversi ke Bentuk CNF</b><br/>- Eliminasi ↔ dan → menjadi disjungsi literal<br/>- Dorong ¬ ke dalam via hukum De Morgan<br/>- Terapkan distributivitas ∧ atas ∨ (POS)"]
    B2 --> B2_2["<b>Mekanisme & Stop Condition</b><br/>- Uji ketakmemuaskan KB ∧ ¬α via resolusi<br/>- Pasangan literal komplementer saling melenyapkan<br/>- Klausa kosong □ = terbukti; jenuh = gagal"]

    %% Kartu Penjelas Subbab 3
    B3 --> B3_1["<b>Forward Chaining (Data-Driven)</b><br/>- Berbasis Horn clause (≤ 1 literal positif)<br/>- Tembak aturan saat count[c] premis = 0<br/>- Sound & complete, namun bisa kerja tak relevan"]
    B3 --> B3_2["<b>Backward Chaining (Goal-Driven)</b><br/>- Mundur dari kueri ke premis pendukung<br/>- Cek goal stack & memoization hindari loop<br/>- Kompleksitas sering jauh di bawah O(|KB|)"]

    %% Kartu Penjelas Subbab 4
    B4 --> B4_1["<b>Instansiasi Kuantor (UI & EI)</b><br/>- UI: substitusikan objek ke aturan ∀<br/>- EI: ganti variabel ∃ dengan konstanta Skolem<br/>- Mereduksi kalimat FOL menjadi bentuk PL"]
    B4 --> B4_2["<b>Studi Kasus Colonel West</b><br/>- FC FOL: turunkan fakta bottom-up hingga target<br/>- BC FOL: unifikasi & rambatkan binding {x,y,z}<br/>- Keduanya membuktikan Criminal(West)"]
```

> [!navigasi] Navigasi Materi
> [[#Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | [[AI|Halaman Utama AI]]
