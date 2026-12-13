---
title: "Inference: Propositional Logic dan First-Order Logic"
course: "Kecerdasan Buatan"
meeting: "P8"
tags:
  - course/kecerdasan-buatan
  - type/lecture-notes
  - semester-5
date_created: 2026-10-22
---

# P8: Inference: Propositional Logic dan First-Order Logic (Penalaran Deduktif, Resolusi, Forward Chaining, dan Backward Chaining)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[AI|Halaman Utama Kecerdasan Buatan]] | 🏠 **Index Matkul:** [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ **Selanjutnya:** [[P9_Pengklasifikasi_Naive_Bayes|P9: Naïve Bayes Classifier]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 8 (P8) ini membedah mekanisme formal **Mesin Inferensi (*Inference Engine*)** dalam kecerdasan buatan berbasis logika deklaratif, merujuk pada materi *Kuliah 8: Inference oleh Dr. Karlisa Priandana (Departemen Ilmu Komputer IPB University)* serta literatur standar *Russell & Norvig (AIMA 4th Edition)*. Pembahasan diawali dengan penegasan kembali fondasi sintaksis dan semantik **Logika Proposisi (*Propositional Logic*)** dan **Logika Predikat Orde Pertama (*First-Order Logic* / FOL)**, kriteria formal kebenaran penalaran (**Soundness**) dan kelengkapan penemuan bukti (**Completeness**), 7 aturan inferensi klasik (termasuk *Modus Ponens* dan *Unit Resolution*), hukum ekivalensi logis, hingga keterkaitan antara validitas, keterpenuhan (*satisfiability*), dan **Teorema Refutasi Kontradiksi (*Proof by Contradiction*)**.
> 
> Bagian inti modul mengkaji tiga algoritma inferensi utama: (1) **Algoritma Resolusi (*Resolution Algorithm*)**, mencakup 4 langkah dekomposisi kalimat ke **Bentuk Normal Konjungtif (*Conjunctive Normal Form* / CNF)** dan pohon pembuktian refutasi pada lingkungan *Dunia Wumpus*; (2) **Forward Chaining (FC)** berbasis **Klausa Horn (*Horn Clauses*)** yang beroperasi secara *data-driven* dalam kompleksitas waktu linier $O(\text{ukuran } KB)$ menggunakan struktur data pelacak *count*, tabel status *inferred*, dan antrean *agenda*; serta (3) **Backward Chaining (BC)** yang beroperasi secara *goal-driven* dengan mekanisme penghindaran siklus (*loop avoidance*) dan pengingatan hasil sub-goal (*memoization*). Modul ditutup dengan teknik reduksi FOL ke logika proposisi melalui **Instansiasi Universal (UI)** dan **Instansiasi Eksistensial (EI)**, serta penyelesaian formal kasus deduksi hukum klasik **Kolonel West (*Colonel West Problem*)** menggunakan pendekatan penalaran maju dan penalaran mundur.

---

## 📑 Daftar Isi

- [[#1. Fondasi Teoretis Inferensi Logika & Tinjauan Sintaksis]]
  - [[#1.1 Tinjauan Sintaksis dan Semantik Logika Proposisi]]
  - [[#1.2 Tinjauan Sintaksis Logika Orde Pertama (First-Order Logic / FOL)]]
  - [[#1.3 Definisi Formal Inferensi, Soundness, dan Completeness]]
- [[#2. Aturan Inferensi Deduktif & Ekivalensi Logis]]
  - [[#2.1 Tujuh Aturan Inferensi Deduktif Logika Proposisi]]
  - [[#2.2 Hukum-Hukum Ekivalensi Logis (Tautologi)]]
  - [[#2.3 Validitas, Keterpenuhan (Satisfiability), dan Teorema Deduksi]]
  - [[#2.4 Teorema Refutasi Kontradiksi (Proof by Contradiction)]]
- [[#3. Algoritma Inferensi Resolusi (Resolution Algorithm)]]
  - [[#3.1 Prosedur Standar Konversi ke Bentuk Normal Konjungtif (CNF)]]
  - [[#3.2 Kaidah Resolusi dan Penyatuan Literal Komplemen]]
  - [[#3.3 Struktur Pseudocode Algoritma PL-Resolution]]
  - [[#3.4 Studi Kasus Lengkap: Pembuktian Refutasi pada Dunia Wumpus]]
- [[#4. Penalaran Berbasis Klausa Horn: Forward Chaining & Backward Chaining]]
  - [[#4.1 Definisi dan Anatomi Klausa Horn]]
  - [[#4.2 Algoritma Forward Chaining (Data-Driven Inference)]]
  - [[#4.3 Algoritma Backward Chaining (Goal-Driven Problem Solving)]]
  - [[#4.4 Perbandingan Komparatif: Forward Chaining vs Backward Chaining]]
- [[#5. Inferensi pada Logika Orde Pertama (First-Order Logic / FOL)]]
  - [[#5.1 Reduksi FOL ke Logika Proposisi via Instansiasi (UI dan EI)]]
  - [[#5.2 Studi Kasus Formal: Masalah Kejahatan Kolonel West]]
  - [[#5.3 Pembuktian Masalah Kolonel West via Forward Chaining FOL]]
  - [[#5.4 Pembuktian Masalah Kolonel West via Backward Chaining FOL]]

---

## 1. Fondasi Teoretis Inferensi Logika & Tinjauan Sintaksis

### 1.1 Tinjauan Sintaksis dan Semantik Logika Proposisi
Logika Proposisi (*Propositional Logic* / Kalkulus Proposisi) adalah bahasa representasi pengetahuan formal paling mendasar. Elemen-elemen pembangun sintaksisnya meliputi:
- **Konstanta Logika (*Logical Constants*):** Nilai kebenaran fundamental $\text{True}$ dan $\text{False}$.
- **Simbol Proposisi (*Propositional Symbols*):** Karakter alfabet kapital seperti $P, Q, R, S, B_{1,1}, P_{1,2}$ yang merepresentasikan pernyataan deklaratif primitif (**Kalimat Atomik / *Atomic Sentences***).
- **Tanda Kurung Pengelompokan (*Wrapping Parentheses*):** $( \dots )$ untuk menegaskan presedensi evaluasi operator logika.
- **Konektif Logika (*Logical Connectives*):**
  1. $\wedge$ : Konjungsi (*Conjunction / AND*), bernilai True jika kedua operan bernilai True.
  2. $\vee$ : Disjungsi (*Disjunction / OR*), bernilai True jika minimal satu operan bernilai True.
  3. $\Rightarrow$ : Implikasi (*Implication / Conditional*), $\alpha \Rightarrow \beta$ bernilai False hanya jika premis $\alpha = \text{True}$ dan konklusi $\beta = \text{False}$.
  4. $\Leftrightarrow$ : Bikondisional (*Biconditional / Equivalence*), bernilai True jika kedua operan memiliki nilai kebenaran yang identik.
  5. $\neg$ : Negasi (*Negation / NOT*), membalik nilai kebenaran.
- **Literal:** Simbol proposisi atomik positif (misal $A$) atau simbol proposisi yang dinegasikan (misal $\neg A$).

### 1.2 Tinjauan Sintaksis Logika Orde Pertama (First-Order Logic / FOL)
Logika proposisi memiliki keterbatasan ekspresivitas: ia tidak dapat menggeneralisasi sifat objek tanpa menduplikasi proposisi secara masif. **First-Order Logic (FOL)** mengatasi batasan ini dengan memodelkan dunia ke dalam **Objek (*Objects*)**, **Relasi/Predikat (*Relations/Predicates*)**, dan **Fungsi (*Functions*)**.

Sintaksis pembangun FOL terbagi menjadi dua kategori utama:
1. **Term (Ekspresi Logika yang Merujuk pada Objek):**
   - **Konstanta (*Constants*):** Nama spesifik objek di dunia nyata, contoh: $\text{Fred}, \text{Japan}, \text{Bacterium39}, \text{West}, \text{Nono}$.
   - **Variabel (*Variables*):** Simbol huruf kecil yang merepresentasikan objek generik sembarang, contoh: $x, y, z, a$.
   - **Fungsi (*Functions*):** Pemetaan dari satu atau lebih objek ke objek lain, contoh: $\text{Father-of}(x), \text{Mother-of}(\text{John})$.
2. **Kalimat (*Sentences* / Pernyataan Bernilai Kebenaran):**
   - **Simbol Predikat (*Predicate Symbols*):** Relasi yang menghubungkan nol atau lebih term dan menghasilkan nilai True/False, contoh: $\text{on}(a, b)$, $\text{sister}(\text{Jane}, \text{Joan})$, $\text{sister}(\text{Mother-of}(\text{John}), \text{Jane})$, $\text{its-raining}()$.
   - **Persamaan Identitas (*Equality*):** $t_1 = t_2$, bernilai True jika term $t_1$ dan $t_2$ merujuk pada objek fisik yang sama persis.
   - **Kuantor (*Quantifiers*):**
     - Kuantor Universal: $\forall v. \Phi$ (*"Untuk setiap objek $v$, berlaku kalimat $\Phi$"*).
     - Kuantor Eksistensial: $\exists v. \Phi$ (*"Terdapat setidaknya satu objek $v$ sedemikian sehingga berlaku kalimat $\Phi$"*).
   - **Konektif Gabungan:** Seluruh konektif logika proposisi ($\vee, \wedge, \Rightarrow, \Leftrightarrow, \neg$) dapat digunakan untuk membentuk kalimat kompleks di FOL.

### 1.3 Definisi Formal Inferensi, Soundness, dan Completeness
Dalam sistem berbasis pengetahuan (*Knowledge-Based Systems*), **Basis Pengetahuan (*Knowledge Base* / $KB$)** adalah sekumpulan kalimat formal yang merepresentasikan fakta dan aturan yang dipercayai oleh agen.

- **Notasi Penurunan Inferensi:**
  $$KB \vdash_i \alpha$$
  *Keterangan:* Kalimat $\alpha$ dapat diturunkan (*derived*) dari basis pengetahuan $KB$ melalui prosedur komputasi inferensi algoritma $i$.
- **Notasi Konsekuensi Logis (Entailment):**
  $$KB \models \alpha$$
  *Keterangan:* Kalimat $\alpha$ secara semantik merupakan konsekuensi logis mutlak dari $KB$ (artinya pada setiap model dunia di mana $KB$ bernilai True, kalimat $\alpha$ juga dipastikan bernilai True).

Dua tolok ukur matematis yang menentukan kualitas suatu mesin inferensi $i$:

```mermaid
flowchart LR
    subgraph Soundness_Criterion["Kriteria Soundness (Kebenaran Penurunan)"]
        direction TB
        S1["KB ⊢_i α<br/>(Algoritma menyatakan α terbukti)"] -->|Wajib Menjamin| S2["KB ⊨ α<br/>(Secara realitas semantik memang benar)"]
    end

    subgraph Completeness_Criterion["Kriteria Completeness (Kelengkapan Penemuan)"]
        direction TB
        C1["KB ⊨ α<br/>(Fakta α adalah konsekuensi logis nyata)"] -->|Wajib Ditemukan| C2["KB ⊢_i α<br/>(Algoritma mampu menurunkan α)"]
    end
```

1. **Soundness (Kebenaran Formal / Kebenaran Prosedural):**
   Prosedur $i$ dinyatakan *sound* jika ia **hanya menurunkan kalimat yang memang merupakan konsekuensi logis sejati**:
   $$\text{Soundness: Jika } KB \vdash_i \alpha \implies KB \models \alpha$$
   *Implikasi:* Prosedur yang sound tidak akan pernah menghasilkan kebohongan atau kesimpulan keliru dari premis yang benar (*no false positives*).
2. **Completeness (Kelengkapan):**
   Prosedur $i$ dinyatakan *complete* jika ia **mampu menemukan dan membuktikan setiap kalimat yang secara semantik benar merupakan konsekuensi logis**:
   $$\text{Completeness: Jika } KB \models \alpha \implies KB \vdash_i \alpha$$
   *Implikasi:* Prosedur yang complete tidak akan melewatkan fakta yang secara deduktif dapat diturunkan (*no false negatives*).

---

## 2. Aturan Inferensi Deduktif & Ekivalensi Logis

### 2.1 Tujuh Aturan Inferensi Deduktif Logika Proposisi
Mesin inferensi deduktif menerapkan aturan-aturan inferensi baku perangkat lunak untuk menghasilkan kalimat baru dari kalimat yang sudah ada:

![[ai-p8-7-inference-rules-propositional-logic-01.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.1 Tujuh Aturan Inferensi Deduktif Standar
> Gambar di atas merangkum 7 aturan inferensi deduktif formal yang terbukti *sound* secara semantik:
> 1. **Modus Ponens:** Jika implikasi $\alpha \Rightarrow \beta$ benar dan anteseden $\alpha$ benar, maka konsekuen $\beta$ dapat ditarik sebagai kesimpulan:
>    $$\frac{\alpha \Rightarrow \beta, \quad \alpha}{\beta}$$
> 2. **And-Elimination (Penyederhanaan Konjungsi):** Dari konjungsi sekumpulan kalimat, sembarang konjung $\alpha_i$ dapat disimpulkan secara independen:
>    $$\frac{\alpha_1 \wedge \alpha_2 \wedge \dots \wedge \alpha_n}{\alpha_i}$$
> 3. **And-Introduction (Penggabungan Konjungsi):** Jika masing-masing kalimat $\alpha_1, \dots, \alpha_n$ bernilai True, maka konjungsi gabungannya bernilai True:
>    $$\frac{\alpha_1, \quad \alpha_2, \quad \dots, \quad \alpha_n}{\alpha_1 \wedge \alpha_2 \wedge \dots \wedge \alpha_n}$$
> 4. **Or-Introduction (Pelebaran Disjungsi):** Dari kalimat benar $\alpha_i$, disjungsi dengan kalimat sembarang lainnya pasti bernilai True:
>    $$\frac{\alpha_i}{\alpha_1 \vee \dots \vee \alpha_i \vee \dots \vee \alpha_n}$$
> 5. **Double-Negation Elimination (Peniadaan Negasi Ganda):** Negasi dari negasi suatu kalimat ekuivalen dengan kalimat itu sendiri:
>    $$\frac{\neg(\neg \alpha)}{\alpha}$$
> 6. **Unit Resolution (Resolusi Tunggal):** Jika salah satu dari $\alpha$ atau $\beta$ bernilai True, dan diketahui $\beta$ bernilai False ($\neg \beta$), maka $\alpha$ dipastikan bernilai True:
>    $$\frac{\alpha \vee \beta, \quad \neg \beta}{\alpha}$$
> 7. **Full Resolution (Resolusi Penuh):** Inti dari pembuktian otomatis; mengeliminasi pasangan literal komplementer $\beta$ dan $\neg \beta$:
>    $$\frac{\alpha \vee \beta, \quad \neg \beta \vee \gamma}{\alpha \vee \gamma} \quad \text{atau} \quad \frac{\neg \alpha \Rightarrow \beta, \quad \beta \Rightarrow \gamma}{\neg \alpha \Rightarrow \gamma}$$

### 2.2 Hukum-Hukum Ekivalensi Logis (Tautologi)
Dua kalimat $\alpha$ dan $\beta$ dinyatakan ekuivalen secara logis ($\alpha \equiv \beta$) jika keduanya memiliki nilai kebenaran yang sama pada seluruh model penugasan (*truth tables*).

![[ai-p8-logical-equivalence-laws-propositional-logic-02.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.2 Hukum Ekivalensi Logis untuk Manipulasi Simbolik
> Tabel ekivalensi pada Gambar 8.2 adalah alat utama dalam aljabar proposisi untuk mentransformasikan sembarang formula logika kompleks menjadi bentuk standar (khususnya CNF):
> - **Komutatif (*Commutativity*):** $(\alpha \wedge \beta) \equiv (\beta \wedge \alpha)$ dan $(\alpha \vee \beta) \equiv (\beta \vee \alpha)$.
> - **Asosiatif (*Associativity*):** $((\alpha \wedge \beta) \wedge \gamma) \equiv (\alpha \wedge (\beta \wedge \gamma))$ dan $((\alpha \vee \beta) \vee \gamma) \equiv (\alpha \vee (\beta \vee \gamma))$.
> - **Hukum De Morgan:** Sangat krusial saat mendorong negasi masuk ke dalam kurung:
>   $$\neg(\alpha \wedge \beta) \equiv (\neg \alpha \vee \neg \beta)$$
>   $$\neg(\alpha \vee \beta) \equiv (\neg \alpha \wedge \neg \beta)$$
> - **Eliminasi Implikasi (*Implication Elimination*):** Mengubah implikasi menjadi disjungsi:
>   $$(\alpha \Rightarrow \beta) \equiv (\neg \alpha \vee \beta)$$
> - **Eliminasi Bikondisional (*Biconditional Elimination*):** Memecah ekuivalensi dua arah menjadi konjungsi dua implikasi:
>   $$(\alpha \Leftrightarrow \beta) \equiv ((\alpha \Rightarrow \beta) \wedge (\beta \Rightarrow \alpha))$$
> - **Kontraposisi (*Contraposition*):** $(\alpha \Rightarrow \beta) \equiv (\neg \beta \Rightarrow \neg \alpha)$.
> - **Distributif (*Distributivity*):**
>   $$(\alpha \wedge (\beta \vee \gamma)) \equiv ((\alpha \wedge \beta) \vee (\alpha \wedge \gamma))$$
>   $$(\alpha \vee (\beta \wedge \gamma)) \equiv ((\alpha \vee \beta) \wedge (\alpha \vee \gamma))$$

### 2.3 Validitas, Keterpenuhan (Satisfiability), dan Teorema Deduksi
- **Kalimat Valid (Tautologi):** Kalimat yang bernilai **True pada seluruh model penugasan yang mungkin** ($M(\alpha) = \text{All Models}$). Contoh: $\text{True}, A \vee \neg A, A \Rightarrow A, (A \wedge (A \Rightarrow B)) \Rightarrow B$.
- **Teorema Deduksi (*Deduction Theorem*):** Menghubungkan relasi konsekuensi semantik dengan validitas formal:
  $$KB \models \alpha \iff (KB \Rightarrow \alpha) \text{ adalah Valid}$$
- **Kalimat Terpenuhi (*Satisfiable*):** Kalimat yang bernilai **True pada setidaknya satu model penugasan** ($\exists m \in M \text{ s.t. } m \models \alpha$). Contoh: $A \vee B, C$.
- **Kalimat Tak Terpenuhi (*Unsatisfiable* / Kontradiksi):** Kalimat yang bernilai **False pada seluruh model penugasan** ($M(\alpha) = \emptyset$). Contoh klasik: $A \wedge \neg A$.

### 2.4 Teorema Refutasi Kontradiksi (Proof by Contradiction)
Prinsip paling fundamental yang menjadi landasan kerja mesin inferensi berbasis resolusi (*Resolution Refutation*) adalah hubungan antara *entailment* dan *unsatisfiability*:
$$KB \models \alpha \iff (KB \wedge \neg \alpha) \text{ adalah Tak Terpenuhi (Unsatisfiable)}$$
*Keterangan:*
- $KB$ : Konjungsi seluruh premis dan fakta yang ada pada Basis Pengetahuan.
- $\alpha$ : Kalimat hipotesis atau pertanyaan (*query*) yang ingin dibuktikan kebenarannya.
- $\neg \alpha$ : Negasi dari query yang diasumsikan bernilai benar sementara.
- *Interpretasi:* Untuk membuktikan bahwa $KB$ mengakibatkan $\alpha$, kita masukkan pengingkaran $\neg \alpha$ ke dalam $KB$. Jika penambahan ini menimbulkan kontradiksi mutlak ($A \wedge \neg A \equiv \text{False}$), maka asumsi $\neg \alpha$ salah, yang membuktikan bahwa $\alpha$ pasti bernilai True.

---

## 3. Algoritma Inferensi Resolusi (Resolution Algorithm)

### 3.1 Prosedur Standar Konversi ke Bentuk Normal Konjungtif (CNF)
Algoritma resolusi bekerja secara eksklusif pada kalimat yang dinyatakan dalam **Bentuk Normal Konjungtif (*Conjunctive Normal Form* / CNF)**. CNF adalah konjungsi ($\wedge$) dari klausa-klausa disjungsi ($\vee$) literal (secara analogi identik dengan konsep *Product of Sums* / POS pada mata kuliah Rangkaian Digital).

Contoh kalimat CNF:
$$(A \vee \neg B) \wedge (B \vee \neg C \vee \neg D) \wedge E$$

Setiap kalimat logika proposisi sembarang dapat dikonversikan ke dalam CNF melalui **4 langkah algoritmik berurutan**:

```mermaid
flowchart TD
    Step1["<b>1. Eliminasi Bikondisional (⇔)</b><br/>Ganti α ⇔ β menjadi (α ⇒ β) ∧ (β ⇒ α)"]
    Step2["<b>2. Eliminasi Implikasi (⇒)</b><br/>Ganti α ⇒ β menjadi ¬α ∨ β"]
    Step3["<b>3. Dorong Negasi ke Dalam</b><br/><i>(Hukum De Morgan)</i><br/>¬(α ∧ β) ≡ ¬α ∨ ¬β<br/>¬(α ∨ β) ≡ ¬α ∧ ¬β<br/>¬(¬α) ≡ α"]
    Step4["<b>4. Distribusikan OR terhadap AND</b><br/>Gunakan hukum distributif:<br/>α ∨ (β ∧ γ) ≡ (α ∨ β) ∧ (α ∨ γ)"]

    Step1 --> Step2 --> Step3 --> Step4

    classDef stepBox text-align:center,min-width:320px;
    class Step1,Step2,Step3,Step4 stepBox;
```

> [!abstract] Rincian Kaidah Matematis 4 Langkah Konversi CNF
> 1. **Eliminasi Bikondisional ($\Leftrightarrow$):**  
>    Ganti $\alpha \Leftrightarrow \beta$ menjadi $(\alpha \Rightarrow \beta) \wedge (\beta \Rightarrow \alpha)$
> 2. **Eliminasi Implikasi ($\Rightarrow$):**  
>    Ganti $\alpha \Rightarrow \beta$ menjadi $\neg \alpha \vee \beta$
> 3. **Dorong Negasi ke Dalam (Hukum De Morgan & Eliminasi Negasi Ganda):**  
>    $$\neg (\alpha \wedge \beta) \equiv \neg \alpha \vee \neg \beta$$
>    $$\neg (\alpha \vee \beta) \equiv \neg \alpha \wedge \neg \beta$$
>    $$\neg (\neg \alpha) \equiv \alpha$$
> 4. **Distribusikan $\vee$ terhadap $\wedge$ (*Product of Sums*):**  
>    $$\alpha \vee (\beta \wedge \gamma) \equiv (\alpha \vee \beta) \wedge (\alpha \vee \gamma)$$

### 3.2 Kaidah Resolusi dan Penyatuan Literal Komplemen
Diberikan dua klausa yang memuat sepasang **literal komplementer** ($l_i$ dan $m_j$ di mana $l_i = \neg m_j$):
$$C_1 = l_1 \vee \dots \vee l_{i-1} \vee l_i \vee l_{i+1} \vee \dots \vee l_k$$
$$C_2 = m_1 \vee \dots \vee m_{j-1} \vee m_j \vee m_{j+1} \vee \dots \vee m_n$$

Kaidah resolusi mengeliminasi $l_i$ dan $m_j$ serta menggabungkan seluruh sisa literal menjadi satu klausa baru yang disebut **Resolvent**:
$$\text{Resolvent}(C_1, C_2) = l_1 \vee \dots \vee l_{i-1} \vee l_{i+1} \vee \dots \vee l_k \vee m_1 \vee \dots \vee m_{j-1} \vee m_{j+1} \vee \dots \vee m_n$$

- **Klausa Kosong (*Empty Clause* / $\square$):** Jika dua klausa unit komplementer saling diresolusikan, misalnya klausa $P$ dan klausa $\neg P$, seluruh literal tereliminasi dan menghasilkan **Klausa Kosong ($\square \equiv \text{False}$)**. Kemunculan klausa kosong adalah bukti tercapainya kontradiksi matematis.

### 3.3 Struktur Pseudocode Algoritma PL-Resolution

![[ai-p8-algorithm-pl-resolution-pseudocode-03.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.3 Algoritma PL-Resolution
> Algoritma `PL-RESOLUTION(KB, alpha)` di atas beroperasi secara sistematis:
> 1. Mengubah kalimat $(KB \wedge \neg \alpha)$ ke dalam himpunan klausa-klausa CNF (`clauses`).
> 2. Melakukan perulangan tak berhingga (*loop*):
>    - Untuk setiap pasangan klausa $C_i, C_j$ di dalam `clauses`, hitung himpunan resolvent-nya: `resolvents = PL-RESOLVE(Ci, Cj)`.
>    - **Kondisi Berhenti 1 (Sukses / True):** Jika `resolvents` memuat **klausa kosong** (*empty clause* $\square$), algoritma mengembalikan nilai `true` (artinya $KB \wedge \neg \alpha$ terbukti kontradiktif, sehingga $KB \models \alpha$).
>    - **Kondisi Berhenti 2 (Gagal / False):** Jika himpunan klausa baru yang dihasilkan merupakan subset dari klausa lama (`new ⊆ clauses`), artinya tidak ada lagi klausa baru yang dapat diturunkan. Algoritma mengembalikan nilai `false` (artinya $KB \wedge \neg \alpha$ konsisten/terpenuhi, sehingga $KB \not\models \alpha$).

### 3.4 Studi Kasus Lengkap: Pembuktian Refutasi pada Dunia Wumpus
Mari telusuri contoh klasik dari slide perkuliahan pada lingkungan *Wumpus World*:
- **Fakta Lingkungan:** Agen berada di petak $[1,1]$. Sensor mencatat **tidak ada hembusan angin (*no breeze*)**: $\neg B_{1,1}$.
- **Fisika Dunia Wumpus:** Ada hembusan angin di $[1,1]$ jika dan hanya jika terdapat lubang (*pit*) di tetangga $[1,2]$ atau $[2,1]$:
  $$B_{1,1} \Leftrightarrow (P_{1,2} \vee P_{2,1})$$
- **Query Pembuktian:** Apakah dapat dipastikan bahwa petak $[1,2]$ aman dari lubang?
  $$\text{Query: } \alpha = \neg P_{1,2}$$

#### Langkah 1: Konstruksi Kalimat Refutasi $(KB \wedge \neg \alpha)$
$$KB = (B_{1,1} \Leftrightarrow (P_{1,2} \vee P_{2,1})) \wedge \neg B_{1,1}$$
Negasikan query: $\neg \alpha = \neg(\neg P_{1,2}) = P_{1,2}$.
$$KB \wedge \neg \alpha = (B_{1,1} \Leftrightarrow (P_{1,2} \vee P_{2,1})) \wedge \neg B_{1,1} \wedge P_{1,2}$$

#### Langkah 2: Konversi Formula Ekuivalensi ke Bentuk CNF
1. **Eliminasi $\Leftrightarrow$:**
   $$(B_{1,1} \Rightarrow (P_{1,2} \vee P_{2,1})) \wedge ((P_{1,2} \vee P_{2,1}) \Rightarrow B_{1,1})$$
2. **Eliminasi $\Rightarrow$:**
   $$(\neg B_{1,1} \vee P_{1,2} \vee P_{2,1}) \wedge (\neg(P_{1,2} \vee P_{2,1}) \vee B_{1,1})$$
3. **Dorong negasi ke dalam (De Morgan):**
   $$(\neg B_{1,1} \vee P_{1,2} \vee P_{2,1}) \wedge ((\neg P_{1,2} \wedge \neg P_{2,1}) \vee B_{1,1})$$
4. **Terapkan hukum distributif ($\wedge$ terhadap $\vee$):**
   $$(\neg B_{1,1} \vee P_{1,2} \vee P_{2,1}) \wedge (\neg P_{1,2} \vee B_{1,1}) \wedge (\neg P_{2,1} \vee B_{1,1})$$

Gabungkan 3 klausa hasil konversi di atas dengan fakta sensor dan negasi query, menghasilkan **5 klausa CNF awal** yang siap diresolusikan:
- **Klausa 1 ($C_1$):** $\neg B_{1,1} \vee P_{1,2} \vee P_{2,1}$ *(Dari konversi aturan fisika wumpus)*
- **Klausa 2 ($C_2$):** $\neg P_{1,2} \vee B_{1,1}$ *(Dari konversi aturan fisika wumpus)*
- **Klausa 3 ($C_3$):** $\neg P_{2,1} \vee B_{1,1}$ *(Dari konversi aturan fisika wumpus)*
- **Klausa 4 ($C_4$):** $\neg B_{1,1}$ *(Dari **Fakta Sensor Lingkungan**: sensor mencatat tidak ada hembusan angin di [1,1])*
- **Klausa 5 ($C_5$):** $P_{1,2}$ *(Dari **Negasi Query / Hipotesis Kontradiksi**: $\neg \alpha = \neg(\neg P_{1,2}) \equiv P_{1,2}$, mengasumsikan ada lubang di [1,2])*

#### Langkah 3: Eksekusi Pohon Resolusi Pasangan Klausa

![[ai-p8-resolution-refutation-tree-wumpus-04.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.4 Pohon Resolusi Refutasi Dunia Wumpus
> - Gambar di atas memperlihatkan langkah penurunan resolvent hingga tercapai klausa kosong:
>   1. Resolusikan **Klausa 2** $(\neg P_{1,2} \vee B_{1,1})$ dengan **Klausa 5** $(P_{1,2})$ pada pasangan komplemen $P_{1,2}$ dan $\neg P_{1,2}$ $\implies$ menghasilkan resolvent baru: **$B_{1,1}$**.
>   2. Resolusikan klausa turunan **$B_{1,1}$** dengan **Klausa 4** $(\neg B_{1,1})$ pada pasangan komplemen $B_{1,1}$ dan $\neg B_{1,1}$.
>   3. Kedua literal saling meniadakan tanpa menyisakan literal lain, menghasilkan **Klausa Kosong ($\square$ / *Empty Clause*)**.
> - **Kesimpulan:** Ditemukannya klausa kosong membuktikan bahwa $(KB \wedge \neg \alpha)$ adalah *unsatisfiable* (kontradiktif). Dengan demikian, query $\alpha = \neg P_{1,2}$ terbukti **TRUE**. Petak $[1,2]$ dijamin 100% bebas dari lubang bahaya!

---

## 4. Penalaran Berbasis Klausa Horn: Forward Chaining & Backward Chaining

### 4.1 Definisi dan Anatomi Klausa Horn
Algoritma resolusi umum memiliki kompleksitas waktu eksponensial dalam kasus terburuk (*worst-case NP-complete*). Namun, dalam aplikasi sistem pakar nyata (*expert systems*), basis pengetahuan umumnya dapat dibatasi ke dalam format subset yang jauh lebih efisien: **Klausa Horn (*Horn Clauses*)**.

- **Definisi Formal:** Klausa Horn adalah klausa disjungsi literal yang memiliki **paling banyak satu (*at most one*) literal positif**.
- **Taksonomi Tiga Kategori Klausa Horn:**
  1. **Fakta (*Definite Fact*):** Literal positif tunggal tanpa anteseden. Contoh: $A$, $B$, $C$.
  2. **Aturan Implikasi (*Definite Rule*):** Konjungsi beberapa simbol anteseden (*body / premise*) menghasilkan satu simbol konsekuen (*head*):
     $$(\alpha_1 \wedge \alpha_2 \wedge \dots \wedge \alpha_n) \Rightarrow \beta$$
     Secara aljabar ekuivalen dengan disjungsi yang memuat tepat 1 literal positif:
     $$\neg \alpha_1 \vee \neg \alpha_2 \vee \dots \vee \neg \alpha_n \vee \beta$$
  3. **Integritas Integritas / Sasaran (*Goal Clause*):** Klausa tanpa literal positif sama sekali (0 literal positif), merepresentasikan kontradiksi atau sasaran query yang dinegasikan:
     $$\neg \alpha_1 \vee \neg \alpha_2 \vee \dots \vee \neg \alpha_n \equiv (\alpha_1 \wedge \dots \wedge \alpha_n \Rightarrow \text{False})$$

Kaidah inferensi utama pada basis pengetahuan Horn adalah **Modus Ponens Tergeneralisasi**:
$$\frac{\alpha_1, \quad \dots, \quad \alpha_n, \quad (\alpha_1 \wedge \dots \wedge \alpha_n \Rightarrow \beta)}{\beta}$$

### 4.2 Algoritma Forward Chaining (Data-Driven Inference)

![[ai-p8-algorithm-pl-fc-entails-pseudocode-06.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.5 Pseudocode Algoritma PL-FC-Entails
> Algoritma `PL-FC-ENTAILS?(KB, q)` beroperasi dengan struktur data efisien:
> - `count[c]`: Tabel yang mencatat jumlah premis pada klausa $c$ yang belum terbukti.
> - `inferred[p]`: Tabel boolean untuk menandai apakah simbol proposisi $p$ sudah pernah diproses (mencegah komputasi berulang).
> - `agenda`: Antrean (*queue/stack*) yang menyimpan simbol-simbol fakta yang sudah terbukti True namun implikasinya belum disebarkan ke aturan lain.
> - **Sifat Matematis:** Forward chaining bersifat **Sound and Complete** untuk sembarang basis pengetahuan Horn. Karena setiap aturan hanya dievaluasi sejumlah premisnya dan setiap simbol hanya masuk ke agenda satu kali, algoritma ini berjalan dalam **waktu linier $O(\text{ukuran } KB)$**!

#### Mekanisme Alur Forward Chaining (Graf AND-OR)
Diberikan basis pengetahuan Horn:
- Aturan 1: $P \Rightarrow Q$
- Aturan 2: $L \wedge M \Rightarrow P$
- Aturan 3: $B \wedge L \Rightarrow M$
- Aturan 4: $A \wedge P \Rightarrow L$
- Aturan 5: $A \wedge B \Rightarrow L$
- Fakta: $A$, $B$
- Query: $Q$

![[ai-p8-forward-chaining-and-or-graph-structure-05.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.6 Struktur Graf AND-OR
> - Simpul lingkaran merepresentasikan simbol proposisi.
> - Garis busur melengkung (*arc*) yang menghubungkan dua cabang masukan merepresentasikan operasi **AND** (seluruh premis wajib bernilai True agar aturan dapat dipicu/*fire*).

#### Penelusuran Langkah demi Langkah Forward Chaining:

```mermaid
sequenceDiagram
    autonumber
    participant AG as Agenda Antrean Fakta
    participant CT as Array Count Aturan
    participant KB as Knowledge Base Horn
    participant Q as Query Evaluator

    Note over AG: Inisialisasi: Agenda = [A, B]
    AG->>KB: Pop A -> Tandai inferred[A] = True
    KB->>CT: Kurangi count aturan berpremis A (Aturan 4: 2->1, Aturan 5: 2->1)
    AG->>KB: Pop B -> Tandai inferred[B] = True
    KB->>CT: Kurangi count aturan berpremis B (Aturan 3: 2->1, Aturan 5: 1->0)
    Note over CT,KB: Aturan 5 (A ∧ B => L) count = 0 -> FIRE!
    KB->>AG: Push L ke Agenda -> Agenda = [L]
    AG->>KB: Pop L -> Tandai inferred[L] = True
    KB->>CT: Kurangi count aturan berpremis L (Aturan 2: 2->1, Aturan 3: 1->0)
    Note over CT,KB: Aturan 3 (B ∧ L => M) count = 0 -> FIRE!
    KB->>AG: Push M ke Agenda -> Agenda = [M]
    AG->>KB: Pop M -> Tandai inferred[M] = True
    KB->>CT: Kurangi count aturan berpremis M (Aturan 2: 1->0)
    Note over CT,KB: Aturan 2 (L ∧ M => P) count = 0 -> FIRE!
    KB->>AG: Push P ke Agenda -> Agenda = [P]
    AG->>KB: Pop P -> Tandai inferred[P] = True
    KB->>CT: Kurangi count aturan berpremis P (Aturan 1: 1->0)
    Note over CT,KB: Aturan 1 (P => Q) count = 0 -> FIRE!
    KB->>Q: Head aturan adalah Q (Target Query Tercapai!)
    Q-->>KB: RETURN TRUE
```

### 4.3 Algoritma Backward Chaining (Goal-Driven Problem Solving)
Backward Chaining bekerja dari arah yang berlawanan:
- **Filosofi Kerja:** Dimulai dari target query $Q$, lalu bergerak mundur (*work backwards*) menelusuri rantai implikasi untuk menemukan fakta awal yang mendukungnya.
- **Logika Rekursif:**
  1. Untuk membuktikan $Q$: periksa apakah $Q$ sudah tercatat sebagai fakta di KB.
  2. Jika belum, cari seluruh aturan di KB yang memiliki $Q$ pada bagian kesimpulan (*head*).
  3. Pilih salah satu aturan tersebut, lalu jadikan seluruh premis pada *body*-nya sebagai **sub-goal baru** yang harus dibuktikan secara rekursif melalui backward chaining.
- **Dua Teknik Mitigasi Kegagalan:**
  1. **Penghindaran Siklus (*Avoid Loops*):** Sistem memeriksa tumpukan sasaran (*goal stack*). Jika sub-goal yang sedang diperiksa sudah berada di dalam call stack aktif, hentikan cabang tersebut untuk mencegah rekursi tak hingga (*infinite loop*).
  2. **Penghindaran Kerja Berulang (*Avoid Repeated Work / Memoization*):** Menyimpan status sub-goal yang sudah pernah dievaluasi ke dalam cache tabel hash (apakah sub-goal tersebut sudah pernah terbukti True atau sudah pasti gagal).

### 4.4 Perbandingan Komparatif: Forward Chaining vs Backward Chaining

| Parameter Pembeda | Forward Chaining (FC) | Backward Chaining (BC) |
| :--- | :--- | :--- |
| **Arah Penalaran** | *Data-driven* (Maju: dari fakta dasar $\to$ konklusi baru). | *Goal-driven* (Mundur: dari hipotesis/query $\to$ fakta pendukung). |
| **Model Kognitif Manusia** | Proses tidak sadar, otomatis, perseptual (misal pengenalan pola visual, reaksi sensorik). | Penalaran sadar pemecahan masalah (*problem-solving* mendalam, investigasi diagnostik). |
| **Aplikasi Tipikal** | Pemantauan sistem (*monitoring*), kontrol reaktif, validasi berkala. | Sistem diagnosis medis, perencanaan rute, *query answering*, audit forensik. |
| **Efisiensi Kerja** | Rentan melakukan komputasi sia-sia (*lots of irrelevant work*) yang tidak terkait dengan query sasaran. | Sangat terarah (*goal-directed*); hanya mengevaluasi aturan yang relevan dengan sasaran. |
| **Kompleksitas Komputasi** | Linier terhadap total ukuran seluruh basis pengetahuan: $O(\text{size}(KB))$. | Jauh lebih kecil dari linier ukuran KB: $O(\text{relevant rules}) \ll O(\text{size}(KB))$. |

---

## 5. Inferensi pada Logika Orde Pertama (First-Order Logic / FOL)

### 5.1 Reduksi FOL ke Logika Proposisi via Instansiasi (UI dan EI)
Untuk memanfaatkan mesin inferensi proposisi yang efisien pada basis pengetahuan FOL, kalimat berkuantor dapat diubah menjadi kalimat bebas kuantor (*ground sentences*) menggunakan dua kaidah instansiasi:

#### 1. Universal Instantiation (UI / Instansiasi Universal)
Jika sebuah kalimat berlaku untuk semua objek ($\forall v. \Phi$), maka kalimat tersebut pasti berlaku untuk sembarang objek konstanta spesifik $g$ di semesta wacana:
$$\frac{\forall v. \Phi}{\text{Subst}(\{v/g\}, \Phi)}$$
*Contoh:*
Diberikan aturan umum: $\forall x. \text{King}(x) \wedge \text{Greedy}(x) \Rightarrow \text{Evil}(x)$.
Dengan menerapkan substitusi $\{x/\text{John}\}$ dan $\{x/\text{Richard}\}$, kita dapat menurunkan kalimat proposisional:
- $\text{King}(\text{John}) \wedge \text{Greedy}(\text{John}) \Rightarrow \text{Evil}(\text{John})$
- $\text{King}(\text{Richard}) \wedge \text{Greedy}(\text{Richard}) \Rightarrow \text{Evil}(\text{Richard})$

#### 2. Existential Instantiation (EI / Instansiasi Eksistensial - Skolemisasi Sederhana)
Jika sebuah kalimat menyatakan keberadaan setidaknya satu objek ($\exists v. \Phi$), kita dapat mengganti variabel $v$ dengan sebuah **simbol konstanta baru yang belum pernah digunakan di mana pun di dalam basis pengetahuan** (disebut **Konstanta Skolem / *Skolem Constant***):
$$\frac{\exists v. \Phi}{\text{Subst}(\{v/k\}, \Phi)} \quad \text{di mana } k \text{ adalah konstanta baru}$$
*Aturan Operasional:* Aturan kuantor eksistensial digunakan satu kali untuk memunculkan konstanta Skolem, setelah itu kalimat asli berkuantor $\exists$ dibuang (*discarded*).

### 5.2 Studi Kasus Formal: Masalah Kejahatan Kolonel West
Masalah deduksi hukum Kolonel West adalah uji kasus klasik representasi dan penalaran FOL dari buku teks Russell & Norvig:

> *"Hukum menyatakan bahwa merupakan tindak pidana kejahatan bagi seorang warga Amerika untuk menjual senjata kepada negara yang memusuhi Amerika. Negara Nono, yang merupakan musuh Amerika, memiliki sejumlah misil, dan seluruh misil yang dimiliki Nono dijual kepadanya oleh Kolonel West, yang berkewarganegaraan Amerika."*  
> **Query:** Buktikan secara formal bahwa Kolonel West adalah seorang kriminal (`Criminal(West)`)!

![[ai-p8-fol-knowledge-base-colonel-west-formulation-07.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.7 Formalisasi Kasus Kolonel West ke dalam Aksioma FOL
> Setiap premis tekstual diterjemahkan menjadi formula predikat FOL:
> 1. **Aturan Kejahatan Penjualan Senjata:**  
>    $$\forall x, y, z. \text{American}(x) \wedge \text{Weapon}(y) \wedge \text{Sells}(x, y, z) \wedge \text{Hostile}(z) \Rightarrow \text{Criminal}(x)$$
> 2. **Kepemilikan Misil Nono:** $\exists x. \text{Owns}(\text{Nono}, x) \wedge \text{Missile}(x)$.  
>    Terapkan Existential Instantiation (EI) dengan konstanta Skolem $M_1$:  
>    $$\text{Owns}(\text{Nono}, M_1)$$
>    $$\text{Missile}(M_1)$$
> 3. **Asal-Usul Seluruh Misil Nono Dijual oleh West:**  
>    $$\forall x. \text{Missile}(x) \wedge \text{Owns}(\text{Nono}, x) \Rightarrow \text{Sells}(\text{West}, x, \text{Nono})$$
> 4. **Klasifikasi Misil sebagai Senjata:**  
>    $$\forall x. \text{Missile}(x) \Rightarrow \text{Weapon}(x)$$
> 5. **Definisi Negara Musuh sebagai Hostile:**  
>    $$\forall x. \text{Enemy}(x, \text{America}) \Rightarrow \text{Hostile}(x)$$
> 6. **Kewarganegaraan Kolonel West (Fakta):**  
>    $$\text{American}(\text{West})$$
> 7. **Hubungan Permusuhan Nono terhadap Amerika (Fakta):**  
>    $$\text{Enemy}(\text{Nono}, \text{America})$$

### 5.3 Pembuktian Masalah Kolonel West via Forward Chaining FOL
Inferensi maju bekerja dari himpunan fakta dasar menuju kesimpulan akhir:

![[ai-p8-first-order-logic-forward-chaining-tree-09.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.8 Pohon Inferensi Forward Chaining FOL Kolonel West
> - **Lapisan Fakta Dasar (Daun Paling Bawah):** Memuat 4 fakta awal yang diketahui: `American(West)`, `Missile(M1)`, `Owns(Nono, M1)`, dan `Enemy(Nono, America)`.
> - **Iterasi 1 (Penurunan Fakta Tingkat Menengah):**
>   1. Dari `Missile(M1)` dipicu Aturan (4) $\implies$ menghasilkan **`Weapon(M1)`**.
>   2. Dari `Missile(M1)` dan `Owns(Nono, M1)` dipicu Aturan (3) $\implies$ menghasilkan **`Sells(West, M1, Nono)`**.
>   3. Dari `Enemy(Nono, America)` dipicu Aturan (5) $\implies$ menghasilkan **`Hostile(Nono)`**.
> - **Iterasi 2 (Penurunan Konklusi Utama):**
>   Keempat fakta yang dibutuhkan oleh Aturan (1) kini telah terpenuhi secara serempak di memori kerja:
>   $$\text{American}(\text{West}) \wedge \text{Weapon}(M_1) \wedge \text{Sells}(\text{West}, M_1, \text{Nono}) \wedge \text{Hostile}(\text{Nono})$$
>   Aturan (1) dipicu (*fires*), menghasilkan fakta baru:
>   $$\mathbf{\text{Criminal}(\text{West}) \quad \text{[PROVEN!]}}$$

### 5.4 Pembuktian Masalah Kolonel West via Backward Chaining FOL
Inferensi mundur membuktikan query puncak dengan memecahnya menjadi pohon sub-goal:

![[ai-p8-first-order-logic-backward-chaining-proof-tree-10.png]]

> [!info] Analisis Teknis Mendalam: Gambar 8.9 Pohon Pembuktian Backward Chaining FOL Kolonel West
> - **Akar Sasaran (Root Goal):** `Criminal(West)`.
> - **Pencocokan Unifikasi:** Sistem mencocokkan query dengan konsekuen Aturan (1), menghasilkan himpunan unifier awal $\{x/\text{West}\}$.
> - **Pembentukan 4 Cabang Sub-goal:**
>   1. `American(West)`: Langsung terbukti karena cocok dengan **Fakta 6** (substitusi kosong $\{\}$).
>   2. `Hostile(z)`: Dicocokkan dengan Aturan (5) menghasilkan unifikasi $\{z/\text{Nono}\}$, menurunkan sub-subgoal `Enemy(Nono, America)` yang langsung terbukti oleh **Fakta 7**!
>   3. `Weapon(y)`: Dicocokkan dengan Aturan (4) menurunkan sub-subgoal `Missile(y)`. Dari **Fakta 2**, ditemukan unifikasi $\{y/M_1\}$ yang membuktikan sub-goal ini!
>   4. `Sells(West, M1, Nono)`: Dicocokkan dengan Aturan (3) menurunkan konjungsi sub-subgoal `Missile(M1)` dan `Owns(Nono, M1)`. Keduanya langsung terbukti benar oleh **Fakta 2**!
> - **Hasil Akhir:** Seluruh cabang daun pohon sub-goal berhasil ditautkan ke fakta basis pengetahuan tanpa kontradiksi, membuktikan bahwa `Criminal(West)` bernilai **True**.

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/kecerdasan-buatan/p8

Apa definisi formal dari kriteria Soundness pada prosedur inferensi $i$?::Prosedur $i$ dinyatakan sound jika ia hanya menurunkan kalimat $\alpha$ yang memang merupakan konsekuensi logis nyata dari basis pengetahuan ($KB \vdash_i \alpha \implies KB \models \alpha$), sehingga bebas dari kesimpulan keliru.
<!--SR:!2026-11-01,4,270-->

Sebutkan perbedaan konseptual antara kriteria Soundness dan Completeness dalam mesin inferensi logika!
?
1. Soundness: Menjamin kebenaran mutlak dari kalimat yang diturunkan (tidak menurunkan kalimat yang salah, tidak ada false positive).
2. Completeness: Menjamin kelengkapan kemampuan algoritma untuk membuktikan setiap kalimat yang secara semantik benar (mampu menemukan seluruh konsekuensi logis, tidak ada false negative).

Bagaimana bunyi formulasi matematis dari Teorema Refutasi Kontradiksi (Proof by Contradiction) pada logika proposisi?
?
$$KB \models \alpha \iff (KB \wedge \neg \alpha) \text{ adalah Tak Terpenuhi (Unsatisfiable)}$$
Artinya, untuk membuktikan kebenaran query $\alpha$, kita gabungkan negasi query $\neg \alpha$ ke dalam basis pengetahuan $KB$. Jika gabungan tersebut memicu kontradiksi mutlak (menghasilkan klausa kosong $\square$), maka $\alpha$ terbukti benar.

Apa yang dimaksud dengan Bentuk Normal Konjungtif (Conjunctive Normal Form / CNF)?::Bentuk representasi kalimat logika berupa konjungsi ($\wedge$) dari satu atau lebih klausa, di mana setiap klausa merupakan disjungsi ($\vee$) dari literal-literal (analog dengan Product of Sums / POS).

Sebutkan 4 langkah berurutan untuk mengonversikan sembarang kalimat logika proposisi ke dalam format CNF!
?
1. Eliminasi bikondisional ($\Leftrightarrow$): ubah $\alpha \Leftrightarrow \beta$ menjadi $(\alpha \Rightarrow \beta) \wedge (\beta \Rightarrow \alpha)$.
2. Eliminasi implikasi ($\Rightarrow$): ubah $\alpha \Rightarrow \beta$ menjadi $\neg \alpha \vee \beta$.
3. Dorong negasi ke dalam menggunakan hukum De Morgan ($\neg(\alpha \wedge \beta) \equiv \neg \alpha \vee \neg \beta$) dan eliminasi negasi ganda ($\neg(\neg \alpha) \equiv \alpha$).
4. Distribusikan disjungsi ($\vee$) terhadap konjungsi ($\wedge$): $(\alpha \vee (\beta \wedge \gamma)) \equiv (\alpha \vee \beta) \wedge (\alpha \vee \gamma)$.

Apa yang dimaksud dengan Klausa Kosong (Empty Clause / $\square$) pada algoritma resolusi dan apa makna logisnya?::Klausa yang tidak memuat literal apa pun, dihasilkan dari resolusi dua klausa unit komplementer (seperti $P$ dan $\neg P$). Keberadaan klausa kosong menandakan terjadinya kontradiksi mutlak ($\text{False}$), yang membuktikan kebenaran query dalam proof by contradiction.
<!--SR:!2026-10-29,1,230-->

Jelaskan definisi formal dari Klausa Horn (Horn Clause) dan sebutkan dua contoh bentuknya!
?
Definisi: Klausa disjungsi literal yang memiliki paling banyak satu (at most one) literal positif.
Bentuk 1 (Fakta Definit): Literal positif tunggal, contoh: $A$.
Bentuk 2 (Aturan Implikasi): $(\alpha_1 \wedge \dots \wedge \alpha_n) \Rightarrow \beta$, yang ekuivalen dengan $(\neg \alpha_1 \vee \dots \vee \neg \alpha_n \vee \beta)$ di mana $\beta$ adalah satu-satunya literal positif.

Mengapa algoritma Forward Chaining pada basis pengetahuan Horn memiliki kompleksitas waktu linier $O(\text{ukuran } KB)$?
?
1. Setiap aturan implikasi hanya diuji sejumlah premisnya melalui array `count[c]`.
2. Setiap simbol proposisi hanya dimasukkan ke dalam antrean `agenda` dan ditandai `inferred` tepat satu kali, sehingga tidak ada evaluasi berulang.

Jelaskan perbedaan mendasar antara pendekatan penalaran Forward Chaining dan Backward Chaining!
?
1. Forward Chaining: Bersifat data-driven (dari fakta dasar maju ke konklusi baru), beroperasi secara otomatis/tidak sadar, cocok untuk pemantauan reaktif namun rentan mengerjakan pekerjaan yang tidak relevan dengan query.
2. Backward Chaining: Bersifat goal-driven (dari query mundur mencari fakta pendukung), memecah masalah menjadi sub-goal rekursif, sangat hemat komputasi untuk basis data besar karena hanya memeriksa aturan yang relevan.
<!--SR:!2026-11-01,4,270-->

Bagaimana cara kerja aturan Universal Instantiation (UI) pada First-Order Logic?::Mengganti variabel terkuantisasi universal ($v$ pada $\forall v. \Phi$) dengan sembarang ground term $g$ (term bebas variabel seperti konstanta objek riil) untuk menghasilkan instans proposisi spesifik.

Kaidah Existential Instantiation (EI) pada First-Order Logic menggantikan variabel terkuantisasi eksistensial dengan sebuah simbol konstanta baru yang belum pernah muncul di basis pengetahuan, yang secara teknis dinamakan ==Konstanta Skolem (Skolem Constant)==.

Teorema Deduksi menyatakan bahwa kalimat basis pengetahuan $KB$ mengakibatkan $\alpha$ ($KB \models \alpha$) jika dan hanya jika kalimat implikasi ==$(KB \Rightarrow \alpha)$ bernilai Valid (Tautologi)==.
<!--SR:!2026-10-31,3,250-->

Dalam penelusuran graf AND-OR pada basis pengetahuan Horn, sebuah busur melengkung (*arc*) yang menyatukan beberapa cabang masukan mengindikasikan operasi logika ==AND (Konjungsi)==, di mana seluruh premis wajib bernilai True agar aturan dapat dipicu.
<!--SR:!2026-10-31,3,250-->

Dua teknik krusial yang wajib diterapkan pada algoritma Backward Chaining untuk mencegah degradasi performa komputasi adalah ==penghindaran siklus (loop avoidance via goal stack)== dan ==penghindaran kerja berulang (memoization cache)==.

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konsep & Terminologi: Karakteristik Inferensi & Semantik)
Diberikan sebuah sistem penalaran berbasis pengetahuan dengan basis pengetahuan $KB$ dan sebuah kalimat logika $\alpha$. Manakah dari pernyataan berikut yang **paling tepat** mendeskripsikan hubungan formal antara validitas, keterpenuhan (*satisfiability*), dan inferensi deduktif?
A. Jika sebuah kalimat $\alpha$ bersifat *satisfiable*, maka kalimat tersebut dipastikan merupakan kalimat yang *valid*.  
B. Kalimat $(KB \Rightarrow \alpha)$ adalah valid jika dan hanya jika kalimat $(KB \wedge \neg \alpha)$ bersifat *satisfiable*.  
C. Pembuktian refutasi kontradiksi (*proof by contradiction*) menyimpulkan bahwa $KB \models \alpha$ jika dan hanya jika penambahan pengingkaran query ke dalam basis pengetahuan menghasilkan kalimat yang tidak terpenuhi (*unsatisfiable*).  
D. Prosedur inferensi $i$ yang bersifat *complete* menjamin bahwa setiap kesimpulan yang diturunkan oleh algoritma dipastikan bernilai benar di dunia nyata.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci:** C. Pembuktian refutasi kontradiksi (*proof by contradiction*) menyimpulkan bahwa $KB \models \alpha$ jika dan hanya jika penambahan pengingkaran query ke dalam basis pengetahuan menghasilkan kalimat yang tidak terpenuhi (*unsatisfiable*).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Landasan matematis metode refutasi resolusi adalah:
> $$KB \models \alpha \iff (KB \wedge \neg \alpha) \text{ is unsatisfiable}$$
> Jika pengandaian bahwa $\alpha$ salah ($\neg \alpha$) digabungkan dengan fakta $KB$ menghasilkan ketidakterpenuhan (*unsatisfiability* / tidak ada model penugasan yang dapat membuat kalimat bernilai True), maka secara deduktif $\neg \alpha$ mustahil terjadi. Oleh karena itu, $\alpha$ wajib bernilai True pada seluruh model $KB$.
> 
> **Analisis Jebakan & Opsi Lain:**
> - **Opsi A salah:** *Satisfiable* hanya berarti ada *setidaknya satu* model yang bernilai True, sedangkan *valid* mensyaratkan *seluruh* model bernilai True.
> - **Opsi B salah:** Berdasarkan Teorema Deduksi dan Refutasi, $(KB \Rightarrow \alpha)$ valid jika dan hanya jika $(KB \wedge \neg \alpha)$ bersifat **unsatisfiable** (bukan satisfiable).
> - **Opsi D salah:** Kriteria yang menjamin bahwa kesimpulan yang diturunkan selalu benar adalah **Soundness**, bukan *Completeness* (Completeness hanya menjamin bahwa fakta yang benar akan berhasil ditemukan).

---

### Soal 2 (Konsep & Terminologi: Karakteristik Klausa Horn)
Dalam rekayasa sistem berbasis aturan (*rule-based systems*), penggunaan **Klausa Horn (*Horn Clauses*)** sangat diutamakan dibandingkan klausa logika proposisi umum. Manakah dari pernyataan berikut yang **salah** mengenai sifat komputasional dan struktural dari Klausa Horn?
A. Setiap klausa Horn dibatasi hanya boleh memiliki paling banyak satu (*at most one*) literal positif.  
B. Aturan implikasi definit $(\alpha_1 \wedge \alpha_2 \wedge \dots \wedge \alpha_n) \Rightarrow \beta$ dapat diubah menjadi klausa disjungsi yang memuat tepat satu literal positif.  
C. Algoritma Forward Chaining dan Backward Chaining pada basis pengetahuan Horn memiliki jaminan *sound* dan *complete*.  
D. Waktu eksekusi inferensi resolusi pada basis pengetahuan sembarang klausa logika proposisi memiliki kompleksitas linier yang sama persis dengan basis pengetahuan Horn.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci:** D. Waktu eksekusi inferensi resolusi pada basis pengetahuan sembarang klausa logika proposisi memiliki kompleksitas linier yang sama persis dengan basis pengetahuan Horn.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Kompleksitas inferensi pada proposisi umum bersifat **NP-complete** dalam kasus terburuk (dapat membutuhkan waktu eksponensial $O(2^n)$ karena ukuran klausa baru pada resolusi umum dapat meledak). Sebaliknya, pada basis pengetahuan yang dibatasi hanya memuat Klausa Horn, algoritma Forward Chaining dapat diselesaikan dalam **waktu linier $O(\text{ukuran } KB)$** menggunakan pelacakan array `count`.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A benar: Definisi baku klausa Horn adalah disjungsi literal dengan $\le 1$ literal positif.
> - Opsi B benar: Bentuk implikasi ekuivalen dengan $\neg \alpha_1 \vee \neg \alpha_2 \vee \dots \vee \neg \alpha_n \vee \beta$, di mana $\beta$ adalah satu-satunya literal positif (*head*).
> - Opsi C benar: Modus Ponens tergeneralisasi terbukti sound dan complete untuk klausa Horn.

---

### Soal 3 (Konsep & Terminologi: Paradigma Forward vs Backward Chaining)
Sebuah sistem kecerdasan buatan dirancang untuk mengoperasikan fungsi pemantauan reaktif sensorik (*reactive sensory monitoring*) pada wahana penjelajah otonom. Di sisi lain, sebuah sistem kecerdasan buatan medis dirancang untuk mendiagnosis penyakit langka pasien dari ribuan kemungkinan rekam medis. Pendekatan inferensi yang paling optimal untuk kedua sistem tersebut berturut-turut adalah:
A. Backward Chaining untuk wahana otonom, dan Forward Chaining untuk diagnosis medis.  
B. Forward Chaining untuk wahana otonom, dan Backward Chaining untuk diagnosis medis.  
C. Resolusi Refutasi untuk wahana otonom, dan Forward Chaining untuk diagnosis medis.  
D. Model Checking Truth Tables untuk kedua sistem tersebut.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci:** B. Forward Chaining untuk wahana otonom, dan Backward Chaining untuk diagnosis medis.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **Wahana Otonom (Pemantauan Reaktif):** Digerakkan oleh aliran data sensor baru yang masuk secara kontinu (*data-driven*). Forward Chaining bekerja secara otomatis memperbarui kesimpulan keadaan lingkungan saat fakta baru terdeteksi.
> - **Diagnosis Medis (Pemecahan Masalah / Hipotesis):** Digerakkan oleh tujuan atau hipotesis query tertentu (*goal-driven* / *"Apakah pasien menderita penyakit X?"*). Backward Chaining bekerja mundur hanya menanyakan gejala atau uji klinis yang relevan dengan hipotesis penyakit tersebut, tanpa membuang waktu memproses ribuan data penyakit lain yang tidak relevan.
> 
> **Analisis Jebakan & Opsi Lain:**
> Opsi A terbalik. Opsi C tidak efisien untuk wahana otonom berlatensi rendah. Opsi D memiliki kompleksitas eksponensial $O(2^n)$ yang tidak realistis untuk basis pengetahuan besar.

---

### Soal 4 (Konsep & Terminologi: Instansiasi Logika Orde Pertama)
Dalam proses propositionalization untuk mereduksi kalimat First-Order Logic menjadi Logika Proposisi, teknik **Existential Instantiation (EI)** diterapkan pada kalimat $\exists x. \text{Crown}(x) \wedge \text{OnHead}(x, \text{John})$. Manakah langkah transformasi yang **benar secara semantik**?
A. Mengganti variabel $x$ dengan seluruh konstanta yang ada di dalam basis pengetahuan satu per satu, lalu menyatukannya dengan operator konjungsi $\wedge$.  
B. Mengganti variabel $x$ dengan sebuah konstanta baru $C_1$ (Skolem constant) yang belum pernah digunakan di basis pengetahuan, menghasilkan $\text{Crown}(C_1) \wedge \text{OnHead}(C_1, \text{John})$, lalu membuang kalimat eksistensial aslinya.  
C. Mengganti variabel $x$ dengan konstanta $\text{John}$ karena $\text{John}$ sudah ada di dalam argumen fungsi.  
D. Menghapus kuantor $\exists x$ secara langsung tanpa mengganti variabel $x$.  

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci:** B. Mengganti variabel $x$ dengan sebuah konstanta baru $C_1$ (Skolem constant) yang belum pernah digunakan di basis pengetahuan, menghasilkan $\text{Crown}(C_1) \wedge \text{OnHead}(C_1, \text{John})$, lalu membuang kalimat eksistensial aslinya.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> Aturan formal Existential Instantiation (EI):
> $$\frac{\exists v. \Phi}{\text{Subst}(\{v/k\}, \Phi)}$$
> Syarat mutlak: $k$ harus merupakan simbol konstanta baru (**Konstanta Skolem**) yang belum pernah merepresentasikan objek lain di basis pengetahuan. Kalimat berkuantor asli kemudian dibuang dari KB karena representasi keberadaan objek tersebut telah didelegasikan secara sah kepada konstanta unik $k$.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A adalah prosedur substitusi untuk **Universal Instantiation (UI)** pada semesta terbatas, bukan EI.
> - Opsi C salah fatal karena jika kita menggunakan konstanta lama seperti `John`, kita menarik kesimpulan keliru bahwa John memakai mahkota di atas kepalanya sendiri.
> - Opsi D salah karena variabel bebas tanpa kuantor tidak valid dalam evaluasi logika orde pertama.

---

### Soal 5 (Hitungan & Prosedural: Konversi Kalimat Logika ke CNF)
Diberikan sebuah kalimat logika proposisi pada basis pengetahuan:
$$\phi = (A \vee B) \Rightarrow (C \wedge D)$$

Lakukan transformasi simbolik langkah demi langkah untuk mengonversikan kalimat $\phi$ tersebut ke dalam **Bentuk Normal Konjungtif (*Conjunctive Normal Form* / CNF)**!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:** Bentuk CNF akhir adalah:
> $$(\neg A \vee C) \wedge (\neg A \vee D) \wedge (\neg B \vee C) \wedge (\neg B \vee D)$$
> 
> **Langkah Pengerjaan Bertahap:**
> 
> **Langkah 1: Eliminasi Implikasi ($\Rightarrow$):**
> Gunakan hukum ekuivalensi $(\alpha \Rightarrow \beta) \equiv (\neg \alpha \vee \beta)$:
> $$\phi_1 = \neg(A \vee B) \vee (C \wedge D)$$
> 
> **Langkah 2: Pindahkan Negasi ke Dalam (Hukum De Morgan):**
> Gunakan hukum De Morgan pada suku $\neg(A \vee B) \equiv (\neg A \wedge \neg B)$:
> $$\phi_2 = (\neg A \wedge \neg B) \vee (C \wedge D)$$
> 
> **Langkah 3: Terapkan Hukum Distributif ($\vee$ terhadap $\wedge$):**
> Misalkan suku $X = (\neg A \wedge \neg B)$, maka ekspresi menjadi $X \vee (C \wedge D)$.
> Distribusikan $X$:
> $$\phi_3 = (X \vee C) \wedge (X \vee D)$$
> Substitusikan kembali $X = (\neg A \wedge \neg B)$:
> $$\phi_3 = ((\neg A \wedge \neg B) \vee C) \wedge ((\neg A \wedge \neg B) \vee D)$$
> 
> Distribusikan kembali disjungsi terhadap masing-masing konjungsi:
> Untuk suku pertama: $((\neg A \wedge \neg B) \vee C) \equiv (\neg A \vee C) \wedge (\neg B \vee C)$
> Untuk suku kedua: $((\neg A \wedge \neg B) \vee D) \equiv (\neg A \vee D) \wedge (\neg B \vee D)$
> 
> **Bentuk CNF Final (Konjungsi dari 4 Klausa Disjungsi):**
> $$\phi_{\text{CNF}} = (\neg A \vee C) \wedge (\neg B \vee C) \wedge (\neg A \vee D) \wedge (\neg B \vee D)$$
> Seluruh klausa kini berupa disjungsi literal murni yang disatukan oleh operator $\wedge$.

---

### Soal 6 (Hitungan & Prosedural: Tracing Algoritma Resolusi Refutasi)
Sebuah basis pengetahuan $KB$ memiliki 3 klausa awal:
1. $C_1: \neg P \vee Q$
2. $C_2: \neg Q \vee R$
3. $C_3: P$

Tujuan sistem adalah membuktikan query $\alpha = R$ menggunakan **Algoritma Resolusi Refutasi**.
Tuliskan urutan penambahan klausa negasi query, pembentukan pasangan klausa yang diresolusikan, klausa resolvent yang dihasilkan pada setiap langkah, hingga tercapai klausa kosong ($\square$)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> Terbukti bahwa $KB \models R$ bernilai **True** melalui 3 langkah resolusi yang menghasilkan klausa kosong $\square$.
> 
> **Langkah Pengerjaan & Tracing Pembuktian:**
> 
> **Langkah 1: Menambahkan Negasi Query ke Himpunan Klausa:**
> Query yang ingin dibuktikan: $\alpha = R$.
> Negasi query: $\neg \alpha = \neg R$.
> Tambahkan sebagai klausa ke-4:
> - $C_4: \neg R$
> 
> **Langkah 2: Eksekusi Iterasi Resolusi:**
> - **Langkah 2.1 (Resolusi $C_1$ dan $C_3$):**
>   - Klausa $C_1$: $\neg P \vee Q$
>   - Klausa $C_3$: $P$
>   - Pasangan literal komplemen: $\neg P$ dan $P$.
>   - Dihasilkan resolvent baru:
>     $$C_5 = Q$$
> 
> - **Langkah 2.2 (Resolusi $C_2$ dan $C_5$):**
>   - Klausa $C_2$: $\neg Q \vee R$
>   - Klausa $C_5$: $Q$
>   - Pasangan literal komplemen: $\neg Q$ dan $Q$.
>   - Dihasilkan resolvent baru:
>     $$C_6 = R$$
> 
> - **Langkah 2.3 (Resolusi $C_6$ dan $C_4$):**
>   - Klausa $C_6$: $R$
>   - Klausa $C_4$: $\neg R$
>   - Pasangan literal komplemen: $R$ dan $\neg R$.
>   - Dihasilkan resolvent kosong:
>     $$C_7 = \square \quad (\text{Empty Clause / Contradiction})$$
> 
> **Kesimpulan:** Ditemukannya klausa kosong membuktikan bahwa asumsi $\neg R$ berkontradiksi mutlak dengan $KB$. Dengan demikian, $KB \models R$ terbukti valid.

---

### Soal 7 (Hitungan & Prosedural: Tracing Array Count pada Forward Chaining)
Diberikan basis pengetahuan Horn yang terdiri dari 4 aturan implikasi dan 2 fakta dasar:
- Aturan 1 ($R_1$): $A \wedge B \Rightarrow C$
- Aturan 2 ($R_2$): $C \wedge D \Rightarrow E$
- Aturan 3 ($R_3$): $B \wedge E \Rightarrow F$
- Aturan 4 ($R_4$): $A \Rightarrow D$
- Fakta Awal: $A, B$
- Query Sasaran: $F$

Lakukan penelusuran (*tracing*) algoritma `PL-FC-Entails?` dengan membuat tabel yang melacak:
1. Nilai awal `count[R_i]` untuk setiap aturan.
2. Perubahan isi antrean `agenda` pada setiap iterasi.
3. Nilai `count[R_i]` saat masing-masing simbol diproses.
4. Urutan simbol yang berhasil di-inferred hingga $F$ tercapai.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:** Query $F$ terbukti **True**. Urutan simbol yang di-inferred adalah: $A \to B \to D \to C \to E \to F$.
> 
> **Tabel Tracing Komputasi Langkah demi Langkah:**
> 
> **Inisialisasi Status Awal:**
> - `count[R1]` = 2 (premis: $A, B$)
> - `count[R2]` = 2 (premis: $C, D$)
> - `count[R3]` = 2 (premis: $B, E$)
> - `count[R4]` = 1 (premis: $A$)
> - `agenda` = $[A, B]$
> - `inferred` = seluruh simbol bernilai `False`
> 
> | Iterasi | Simbol Di-pop ($p$) | Update Status Inferred | Pengurangan `count` Aturan Terkait | Aturan yang Dipicu (`count == 0`) | Status Agenda Baru |
> | :---: | :---: | :---: | :--- | :--- | :--- |
> | **0** | - | Inisialisasi | - | - | $[A, B]$ |
> | **1** | $A$ | `inferred[A]=True` | $R_1: 2 \to 1$<br/>$R_4: 1 \to 0$ | $R_4$ dipicu $\implies \text{Head } D$ | $[B, D]$ |
> | **2** | $B$ | `inferred[B]=True` | $R_1: 1 \to 0$<br/>$R_3: 2 \to 1$ | $R_1$ dipicu $\implies \text{Head } C$ | $[D, C]$ |
> | **3** | $D$ | `inferred[D]=True` | $R_2: 2 \to 1$ | Tidak ada (`count[R2]` masih 1) | $[C]$ |
> | **4** | $C$ | `inferred[C]=True` | $R_2: 1 \to 0$ | $R_2$ dipicu $\implies \text{Head } E$ | $[E]$ |
> | **5** | $E$ | `inferred[E]=True` | $R_3: 1 \to 0$ | $R_3$ dipicu $\implies \text{Head } F$ | $[F]$ |
> | **6** | $F$ | `inferred[F]=True` | - | **Head adalah $F$ (Target Goal!)** | **STOP: RETURN TRUE** |
> 
> Seluruh premis aturan berhasil diturunkan secara deterministik dalam 6 iterasi linier.

---

### Soal 8 (Hitungan & Prosedural: Instansiasi dan Unifikasi FOL)
Diberikan basis pengetahuan First-Order Logic sebagai berikut:
1. $\forall x. \text{Student}(x) \wedge \text{HardWorking}(x) \Rightarrow \text{PassExam}(x)$
2. $\text{Student}(\text{Budi})$
3. $\text{HardWorking}(\text{Budi})$
4. $\forall y. \text{PassExam}(y) \Rightarrow \text{Graduate}(y)$

Tunjukkan langkah-langkah formal inferensi untuk membuktikan query $\alpha = \text{Graduate}(\text{Budi})$:
1. Tuliskan bentuk kalimat setelah diterapkan **Universal Instantiation (UI)**!
2. Turunkan kesimpulan menggunakan aturan inferensi **Modus Ponens** bertahap hingga konklusi akhir tercapai!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:** Konklusi $\text{Graduate}(\text{Budi})$ berhasil diturunkan secara formal melalui 2 kali instansiasi dan 2 kali aplikasi Modus Ponens.
> 
> **Langkah Pengerjaan Formal:**
> 
> **Langkah 1: Terapkan Universal Instantiation pada Kalimat (1):**
> Substitusikan variabel $x$ dengan ground term $\text{Budi}$ ($\{x/\text{Budi}\}$):
> $$\text{Student}(\text{Budi}) \wedge \text{HardWorking}(\text{Budi}) \Rightarrow \text{PassExam}(\text{Budi}) \quad \text{--- (Kalimat 5)}$$
> 
> **Langkah 2: Gabungkan Fakta (2) dan (3) via And-Introduction:**
> Dari $\text{Student}(\text{Budi})$ dan $\text{HardWorking}(\text{Budi})$:
> $$\text{Student}(\text{Budi}) \wedge \text{HardWorking}(\text{Budi}) \quad \text{--- (Kalimat 6)}$$
> 
> **Langkah 3: Terapkan Modus Ponens pada Kalimat (5) dan (6):**
> Premis anteseden terpenuhi $\implies$ simpulkan konsekuen:
> $$\text{PassExam}(\text{Budi}) \quad \text{--- (Kalimat 7)}$$
> 
> **Langkah 4: Terapkan Universal Instantiation pada Kalimat (4):**
> Substitusikan variabel $y$ dengan ground term $\text{Budi}$ ($\{y/\text{Budi}\}$):
> $$\text{PassExam}(\text{Budi}) \Rightarrow \text{Graduate}(\text{Budi}) \quad \text{--- (Kalimat 8)}$$
> 
> **Langkah 5: Terapkan Modus Ponens pada Kalimat (8) dan (7):**
> Dari $\text{PassExam}(\text{Budi}) \Rightarrow \text{Graduate}(\text{Budi})$ dan $\text{PassExam}(\text{Budi})$:
> $$\mathbf{\text{Graduate}(\text{Budi}) \quad \text{[TERBUKTI / Q.E.D.]}}$$

---

### Soal 9 (Studi Kasus Desain: Perancangan Arsitektur Mesin Inferensi Sistem Pakar)
**Skenario Kasus:**
Sebuah rumah sakit rujukan provinsi ingin mengembangkan modul kecerdasan buatan untuk sistem pendukung keputusan klinis (*Clinical Decision Support System* / CDSS). Sistem ini memiliki basis pengetahuan berisi lebih dari $50.000$ aturan relasi gejala-penyakit yang disusun dalam format Klausa Horn. Terdapat dua skenario kebutuhan klinis:
1. **Skenario Triase IGD:** Sistem harus secara otomatis dan terus-menerus memindai data tanda vital pasien yang masuk secara *real-time* dari monitor ICU dan segera membunyikan alarm peringatan jika terdeteksi kondisi komplikasi kritis (*sepsis risk*).
2. **Skenario Konsultasi Rawat Jalan:** Seorang dokter spesialis ingin memastikan diagnosis banding untuk membuktikan apakah seorang pasien mengalami penyakit autoimun langka tertentu (*Lupus Eritematosus Sistemik*) berdasarkan keluhan awal nyeri sendi.

**Tugas Rekayasa & Desain:**
1. Tentukan pilihan algoritma inferensi yang paling tepat (**Forward Chaining** atau **Backward Chaining**) untuk masing-masing skenario di atas!
2. Berikan analisis justifikasi teknis berdasarkan karakteristik *data-driven* vs *goal-driven*, kompleksitas komputasi, dan interaksi terhadap pengguna (*user experience*)!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci & Rekomendasi Solusi Desain:**
> 
> **1. Pemilihan Algoritma:**
> - **Skenario 1 (Triase IGD & Monitoring ICU):** Wajib menggunakan **Forward Chaining (FC)**.
> - **Skenario 2 (Konsultasi Diagnosis Rawat Jalan):** Wajib menggunakan **Backward Chaining (BC)**.
> 
> **2. Analisis Justifikasi Teknis:**
> - **Justifikasi Skenario 1 (Forward Chaining - Data-Driven):**
>   - **Karakter Alur Informasi:** Pada ICU, inisiator alur adalah *data mentah baru* dari sensor fisiologis (detak jantung, saturasi oksigen, tekanan darah). Sistem tidak memiliki query sasaran tunggal di awal karena dokter tidak tahu komplikasi apa yang akan terjadi.
>   - **Efisiensi:** Forward chaining secara reaktif mendorong fakta baru menelusuri graf implikasi ($O(\text{ukuran } KB)$). Begitu aturan sepsis terpicu, alarm seketika dibunyikan tanpa memerlukan intervensi dokter untuk mengajukan pertanyaan.
> - **Justifikasi Skenario 2 (Backward Chaining - Goal-Driven):**
>   - **Karakter Alur Informasi:** Dokter memulai dengan sebuah *hipotesis spesifik* (Query: `Diagnosis(Lupus)`).
>   - **Efisiensi & UX:** Jika menggunakan Forward Chaining pada $50.000$ aturan, sistem akan menanyakan seluruh tes laboratorium yang tidak ada hubungannya (misal tes malaria, rontgen fraktur tulang). Sebaliknya, Backward Chaining bekerja mundur hanya menelusuri rantai aturan yang berujung pada Lupus ($O(\text{aturan relevan}) \ll 50.000$). Sistem hanya meminta input hasil uji antibodi ANA/anti-dsDNA yang secara spesifik dibutuhkan untuk membuktikan sub-goal Lupus. Hal ini menciptakan pengalaman konsultasi yang terarah dan manusiawi.

---

### Soal 10 (Studi Kasus Desain: Penanganan Loop dan Redundansi pada Mesin Inferensi)
**Skenario Kasus:**
Sebuah purwarupa mesin inferensi Backward Chaining yang dikembangkan oleh mahasiswa mengalami kondisi *hang* (pembekuan program) dan *stack overflow* ketika menguji basis pengetahuan hukum perdagangan internasional berikut:
- Aturan 1: $P(x) \Rightarrow Q(x)$
- Aturan 2: $Q(x) \Rightarrow R(x)$
- Aturan 3: $R(x) \Rightarrow P(x)$
- Aturan 4: $P(x) \wedge S(x) \Rightarrow T(x)$
- Fakta: $S(\text{ItemA})$
- Query Uji: $T(\text{ItemA})$

**Tugas Evaluasi & Desain Perbaikan:**
1. Identifikasi penyebab utama mengapa algoritma Backward Chaining naif mengalami kegagalan *infinite recursion* pada basis pengetahuan tersebut!
2. Rancang struktur data dan mekanisme algoritma perbaikan (*loop checking* dan *memoization*) untuk menjamin algoritma dapat berhenti secara deterministik (*terminating*) dan membuktikan status query dengan benar!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci & Rekomendasi Solusi Desain:**
> 
> **1. Identifikasi Penyebab Kerusakan (*Root Cause*):**
> Terjadi siklus dependensi aturan melingkar (**Circular Dependency Loop**) antara Aturan 1, 2, dan 3:
> $$T \to \text{Sub-goal: } P \to \text{Sub-goal: } R \to \text{Sub-goal: } Q \to \text{Sub-goal: } P \to \dots$$
> Ketika algoritma naif mencoba membuktikan $P(x)$ untuk memenuhi premis Aturan 4, ia mencari aturan yang menghasilkan $P$, yaitu Aturan 3 (membutuhkan $R$). Untuk membuktikan $R$, ia memeriksa Aturan 2 (membutuhkan $Q$). Untuk membuktikan $Q$, ia memeriksa Aturan 1 (membutuhkan $P$). Pada tahap ini, algoritma memanggil kembali fungsi pembuktian untuk $P$, menciptakan rekursi tanpa ujung (*infinite loop*) yang menghabiskan memori tumpukan (*call stack overflow*).
> 
> **2. Desain Solusi Perbaikan Algoritma:**
> - **Komponen 1: Pelacakan Tumpukan Sasaran (*Goal Stack Loop Checking*):**
>   - Tambahkan struktur data `current_goals` berupa himpunan (*set*) yang mencatat rantai sub-goal yang sedang aktif diperiksa pada cabang rekursi saat ini.
>   - Sebelum memproses sub-goal baru $g$: periksa apakah $g \in \text{current\_goals}$.
>   - Jika ya: **seketika hentikan cabang tersebut dan kembalikan nilai `False`** (karena memutar kembali ke diri sendiri tidak akan menghasilkan bukti fakta baru).
> - **Komponen 2: Tabel Memoisasi Sub-goal (*Memoization Table / Cache*):**
>   - Buat tabel hash global `proved_cache` dan `failed_cache`.
>   - Jika sub-goal $g$ berhasil dibuktikan, simpan ke `proved_cache`. Jika seluruh cabang aturan untuk $g$ gagal, simpan ke `failed_cache`.
>   - Saat $g$ dipanggil di cabang lain, cukup periksa cache tanpa mengevaluasi ulang pohon deduksinya.
> - **Hasil Eksekusi:** Siklus $P \to R \to Q \to P$ diputus saat $P$ kedua dideteksi di `current_goals`. Cabang $P$ gagal karena tidak ada fakta pendukung lain $\implies T(\text{ItemA})$ secara deterministik mengembalikan nilai **False** tanpa mengalami crash.

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P8: Inference dalam Kecerdasan Buatan (PL dan FOL)</b>"]

    Root --> B1["<b>1. Fondasi Teori & Tinjauan Logika</b>"]
    Root --> B2["<b>2. Aturan Inferensi & Tautologi</b>"]
    Root --> B3["<b>3. Algoritma Resolusi (Resolution)</b>"]
    Root --> B4["<b>4. Penalaran Klausa Horn (FC & BC)</b>"]
    Root --> B5["<b>5. Inferensi First-Order Logic (FOL)</b>"]

    %% Cabang Subbab 1: Fondasi Teori & Tinjauan
    B1 --> B1_1["<b>Sintaksis PL vs FOL</b><br/>- PL: Simbol proposisi atomik dan 5 konektif logika<br/>- FOL: Objek, Predikat, Fungsi, dan Kuantor (∀, ∃)<br/>- Mengatasi batasan ekspresivitas kalkulus proposisi"]
    B1 --> B1_2["<b>Soundness vs Completeness</b><br/>- Sound: KB ⊢ α ⇒ KB ⊨ α (Hanya turunkan fakta benar)<br/>- Complete: KB ⊨ α ⇒ KB ⊢ α (Mampu temukan semua bukti)<br/>- FOL memiliki prosedur inferensi sound & complete"]
    B1 --> B1_3["<b>Validitas & Keterpenuhan</b><br/>- Valid: True di semua model (Tautologi, KB ⇒ α)<br/>- Satisfiable: True di beberapa model (konsisten)<br/>- Unsatisfiable: False di semua model (kontradiksi)"]

    %% Cabang Subbab 2: Aturan Inferensi & Tautologi
    B2 --> B2_1["<b>Tujuh Aturan Inferensi Deduktif</b><br/>- Modus Ponens: α ⇒ β, α ⊢ β<br/>- Unit Resolution & Full Resolution antar klausa<br/>- Eliminasi negasi ganda, And-Elim, Or-Intro"]
    B2 --> B2_2["<b>Hukum-Hukum Ekivalensi Logis</b><br/>- Komutatif, Asosiatif, Distributif ∧ terhadap ∨<br/>- Hukum De Morgan untuk mendorong negasi ke dalam<br/>- Eliminasi implikasi: α ⇒ β ≡ ¬α ∨ β"]
    B2 --> B2_3["<b>Teorema Refutasi Kontradiksi</b><br/>- KB ⊨ α ⇔ (KB ∧ ¬α) bernilai Unsatisfiable<br/>- Landasan dasar Proof by Contradiction<br/>- Menemukan klausa kosong □ membuktikan query True"]

    %% Cabang Subbab 3: Algoritma Resolusi
    B3 --> B3_1["<b>Konversi 4 Tahap ke CNF</b><br/>- 1. Eliminasi bikondisional ⇔<br/>- 2. Eliminasi implikasi ⇒<br/>- 3. Dorong negasi ¬ via De Morgan<br/>- 4. Distribusikan ∨ terhadap ∧ (Product of Sums)"]
    B3 --> B3_2["<b>Kaidah Resolusi Resolvent</b><br/>- Eliminasi pasangan literal komplementer li dan ¬li<br/>- Gabungkan sisa literal menjadi resolvent baru<br/>- Pengulangan loop hingga □ tercapai atau klausa jenuh"]
    B3 --> B3_3["<b>Studi Kasus Dunia Wumpus</b><br/>- Premis B1,1 ⇔ (P1,2 ∨ P2,1) dan ¬B1,1<br/>- Query α = ¬P1,2 diuji via negasi P1,2<br/>- Resolusi klausa menghasilkan □ terbukti petak aman"]

    %% Cabang Subbab 4: Penalaran Klausa Horn
    B4 --> B4_1["<b>Anatomi Klausa Horn</b><br/>- Maksimal memiliki 1 literal positif<br/>- Fakta (1 positif), Aturan (Body ⇒ Head), Goal (0 positif)<br/>- Mendukung penalaran linier waktu O(size(KB))"]
    B4 --> B4_2["<b>Forward Chaining (Data-Driven)</b><br/>- Bergerak maju dari fakta awal ke konklusi<br/>- Struktur data: tabel count, inferred, antrean agenda<br/>- Otomatis, cocok untuk pemantauan reaktif ICU"]
    B4 --> B4_3["<b>Backward Chaining (Goal-Driven)</b><br/>- Bergerak mundur dari query sasaran ke sub-goal<br/>- Loop avoidance via goal stack & memoization cache<br/>- Terarah, efisien untuk diagnosis medis terarah"]

    %% Cabang Subbab 5: Inferensi FOL
    B5 --> B5_1["<b>Instansiasi Universal & Eksistensial</b><br/>- Universal Instantiation (UI): Substitusi variabel ∀x ke konstanta riil<br/>- Existential Instantiation (EI): Substitusi ∃x ke Skolem Constant unik<br/>- Reduksi kalimat FOL ke bentuk proposisi bebas kuantor"]
    B5 --> B5_2["<b>Masalah Hukum Kolonel West</b><br/>- Aksioma kejahatan penjualan senjata ke negara hostile<br/>- Fakta Nono, kepemilikan misil M1, dan kebangsaan West<br/>- Query pembuktian formal: Criminal(West)"]
    B5 --> B5_3["<b>Pembuktian FC dan BC pada FOL</b><br/>- FC: Pemicuan bertingkat Weapon(M1) → Sells → Hostile → Criminal<br/>- BC: Unifikasi rekursif dari target Criminal(West) ke fakta dasar<br/>- Kedua pendekatan sukses membuktikan status Criminal(West)"]
```

> [!navigasi] Navigasi Dokumen
> ⬆️ [[#📑 Daftar Isi|Kembali ke Daftar Isi]] | 🏠 [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ [[P9_Pengklasifikasi_Naive_Bayes|Pertemuan Selanjutnya: P9 Naïve Bayes Classifier]]

