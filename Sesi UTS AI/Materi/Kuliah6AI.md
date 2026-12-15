---
title: "Logical Agents dan Propositional Logic"
course: "Kecerdasan Buatan (KOM321)"
date: 2026-10-07
tags:
  - course/kecerdasan-buatan
  - type/academic-note
  - semester-5
aliases:
  - "Kuliah 6 AI"
  - "Logical Agents"
  - "Propositional Logic"
  - "Agen Logika"
source: "Kuliah 6 Kecerdasan Buatan - Dr. Karlisa Priandana (Departemen Ilmu Komputer IPB University / CS188 UC Berkeley)"
---

# **📚 Kuliah 6: Logical Agents dan Propositional Logic**

> [!abstract] Ringkasan Eksekutif
> Catatan akademis ini menguraikan arsitektur dan fondasi penalaran deduktif **Agen Berbasis Pengetahuan (*Knowledge-Based Agents*)** yang memisahkan secara tegas antara representasi deklaratif (*Knowledge Base*) dan algoritma inferensi independen-domain (*Inference Engine*). Menggunakan lingkungan benchmark klasik **Dunia Wumpus (*Wumpus World*)**, materi ini membedah bagaimana agen mengekstrak informasi dan menalar kondisi lingkungan tersembunyi (*partially observable*) secara formal melalui **Teori Model** dan relasi konsekuensi logis (**Entailment: $KB \models \alpha \iff M(KB) \subseteq M(\alpha)$**). Pembahasan mencakup sintaksis dan semantik formal **Logika Proposisi**, 7 aturan inferensi deduktif standar (termasuk *Modus Ponens* dan *Resolution Rule*), validitas, keterpenuhan (*satisfiability*), teorema deduksi, teorema refutasi kontradiksi, hingga analisis batasan ekspresivitas kalkulus proposisi yang mendorong transisi ke Logika Predikat Orde Pertama (*First-Order Logic*).

---

## **📑 Daftar Isi**

- [[#1. Arsitektur Agen Berbasis Pengetahuan (Knowledge-Based Agents)]]
  - [[#1.1 Pendekatan Deklaratif: TELL dan ASK]]
  - [[#1.2 Tingkat Pengetahuan (Knowledge Level) vs Tingkat Implementasi]]
  - [[#1.3 Pemisahan Basis Pengetahuan dan Mesin Inferensi]]
  - [[#1.4 Struktur Algoritma KB-AGENT]]
- [[#2. Lingkungan Benchmark Dunia Wumpus (Wumpus World)]]
  - [[#2.1 Formulasi PEAS Dunia Wumpus]]
  - [[#2.2 Karakterisasi dan Taksonomi Lingkungan Tugas]]
  - [[#2.3 Dinamika Fisika dan Sensor-Aktuator]]
- [[#3. Eksplorasi Terpadu & Deduksi Logis di Dunia Wumpus]]
  - [[#3.1 Pelacakan Penjelajahan Langkah demi Langkah]]
  - [[#3.2 Penalaran Eliminasi Bahaya: Wumpus vs Lubang (Pits)]]
  - [[#3.3 Strategi Menemukan Emas dan Menuju Pintu Keluar]]
- [[#4. Fondasi Formal Logika: Sintaksis, Semantik, dan Model]]
  - [[#4.1 Definisi Bahasa Formal Logika]]
  - [[#4.2 Sintaksis: Pembentukan Kalimat Valid]]
  - [[#4.3 Semantik: Pemetaan Nilai Kebenaran]]
  - [[#4.4 Konsep Model dan Ruang Model M(alpha)]]
- [[#5. Teori Model Konsekuensi Logis (Entailment) & Model Checking]]
  - [[#5.1 Definisi Formal Relasi Entailment (KB |= alpha)]]
  - [[#5.2 Representasi Diagram Venn Konsekuensi Logis]]
  - [[#5.3 Pembuktian Model Checking pada Kasus Dunia Wumpus]]
  - [[#5.4 Analisis Kueri Keamanan alpha_1 vs alpha_2]]
- [[#6. Properti Fundamental Inferensi: Soundness dan Completeness]]
  - [[#6.1 Prosedur Inferensi (KB |- alpha)]]
  - [[#6.2 Konsep Soundness (Kebenaran Penurunan)]]
  - [[#6.3 Konsep Completeness (Kelengkapan Penurunan)]]
- [[#7. Kalkulus Logika Proposisi: Sintaksis, Semantik, dan Tabel Kebenaran]]
  - [[#7.1 Simbol Proposisi Atomik dan Kalimat Majemuk]]
  - [[#7.2 Lima Perangkai Logika Standar]]
  - [[#7.3 Tabel Kebenaran Lengkap Perangkai Logika]]
  - [[#7.4 Formalisasi Aturan Fisika Wumpus ke dalam Proposisi]]
- [[#8. Hukum Ekuivalensi Logika (Logical Equivalence)]]
  - [[#8.1 Definisi Ekuivalensi Semantik]]
  - [[#8.2 Tabel Hukum Ekuivalensi Baku]]
  - [[#8.3 Hukum De Morgan, Eliminasi Implikasi, dan Kontraposisi]]
- [[#9. Tujuh Aturan Inferensi Deduktif (Inference Rules)]]
  - [[#9.1 Modus Ponens dan Aturan Eliminasi/Introduksi]]
  - [[#9.2 Unit Resolution dan Aturan Resolusi Umum (Resolution Rule)]]
  - [[#9.3 Penerapan Inferensi pada Penurunan Bukti Deduktif]]
- [[#10. Validitas, Keterpenuhan (Satisfiability), dan Metode Pembuktian]]
  - [[#10.1 Konsep Validitas dan Teorema Deduksi]]
  - [[#10.2 Keterpenuhan (Satisfiable) vs Kontradiksi (Unsatisfiable)]]
  - [[#10.3 Teorema Pembuktian Kontradiksi (Refutation / Reductio ad Absurdum)]]
  - [[#10.4 Taksonomi Metode Pembuktian: Inferensi Sintaksis vs Model Checking]]
- [[#11. Batasan Ekspresivitas Logika Proposisi & Motivasi Logika Orde Pertama]]
  - [[#11.1 Masalah Representasi Aksi, Objek, dan Waktu]]
  - [[#11.2 Ledakan Kombinatorial Klausa Proposisi]]
  - [[#11.3 Urgensi Transisi ke First-Order Logic (FOL)]]
- [[#Rangkuman Bab]]
- [[#Peta Konsep]]
- [[#Tag & Link Terkait]]

---

## **1. Arsitektur Agen Berbasis Pengetahuan (Knowledge-Based Agents)**

### **1.1 Pendekatan Deklaratif: TELL dan ASK**

Dalam paradigma perancangan agen kecerdasan buatan, terdapat dikotomi mendasar antara agen prosedural (yang perilakunya diprogram secara kaku menggunakan aturan if-else eksplisit) dengan **Agen Berbasis Pengetahuan (*Knowledge-Based Agents*)**.

Agen berbasis pengetahuan mengadopsi **pendekatan deklaratif (*declarative approach*)**:
- Pengembang tidak mendikte instruksi tindakan langkah-demi-langkah, melainkan **memberitahukan (*TELL*)** agen fakta-fakta formal mengenai hukum fisika lingkungan dan persepsi sensor saat ini.
- Ketika agen harus bertindak, agen akan **bertanya (*ASK*)** kepada dirinya sendiri (melalui mesin penalar) tindakan apa yang paling rasional untuk dieksekusi.
- Jawaban atas pertanyaan tersebut diturunkan secara logis (*deduced*) dari akumulasi pengetahuan yang tersimpan di dalam **Basis Pengetahuan (*Knowledge Base / KB*)**.

```mermaid
flowchart LR
    classDef default fill:#1e1e2e,stroke:#cdd6f4,stroke-width:1px,color:#cdd6f4;
    classDef kbNode fill:#313244,stroke:#f9e2af,stroke-width:2px,color:#f9e2af;
    classDef ieNode fill:#313244,stroke:#89b4fa,stroke-width:2px,color:#89b4fa;

    Env[("Lingkungan Luar")] -->|"Persepsi (Percept)"| Sensor["Sensor Agen"]
    Sensor -->|"TELL(KB, persepsi)"| KB["Basis Pengetahuan (Knowledge Base)<br>Fakta Domain & Aturan Lingkungan"]:::kbNode
    IE["Mesin Inferensi (Inference Engine)<br>Algoritma Deduksi Independen-Domain"]:::ieNode <-->|"Penalaran Formal"| KB
    IE -->|"ASK(KB, query aksi)"| Actuator["Aktuator Agen"]
    Actuator -->|"Tindakan (Action)"| Env
```

### **1.2 Tingkat Pengetahuan (Knowledge Level) vs Tingkat Implementasi**

Berdasarkan analisis Allen Newell (1982), sistem berbasis pengetahuan dapat dipahami melalui dua tingkatan abstraksi:
1. **Tingkat Pengetahuan (*Knowledge Level*):**
   Menganalisis agen semata-mata berdasarkan **apa yang diketahuinya (*what it knows*)** dan tujuan yang ingin dicapainya, terlepas dari bagaimana informasi tersebut direpresentasikan secara fisik dalam memori komputer.
2. **Tingkat Implementasi (*Implementation Level*):**
   Menganalisis agen dari sudut pandang struktur data konkret (seperti untai string, struktur pohon kalimat, tabel hash) dan algoritma komputasional yang memanipulasi struktur data tersebut di dalam memori.

### **1.3 Pemisahan Basis Pengetahuan dan Mesin Inferensi**

Arsitektur sistem berbasis logika memisahkan modul agen ke dalam dua komponen utama yang modular:

![[logical-agents-kb-architecture-08.png]]
> **Gambar 6.1:** Pemisahan modular arsitektur sistem berbasis pengetahuan (Russell & Norvig, 2010). *Inference engine* memuat algoritma inferensi yang berlaku universal (*domain-independent*), sedangkan *Knowledge base* memuat fakta dan aturan spesifik terhadap domain permasalahan tertentu (*domain-specific content*).

1. **Mesin Inferensi (*Inference Engine*):**
   Memuat algoritma penarikan kesimpulan logis yang **independen terhadap domain (*domain-independent algorithms*)**. Prosedur inferensi seperti *Modus Ponens*, *Resolution*, atau algoritma penelusuran model *DPLL* dapat diterapkan pada masalah medis, catur, maupun navigasi tanpa mengubah baris kode algoritma.
2. **Basis Pengetahuan (*Knowledge Base / KB*):**
   Memuat kumpulan kalimat (*sentences*) dalam bahasa formal yang merepresentasikan **konten spesifik domain (*domain-specific content*)**.

### **1.4 Struktur Algoritma KB-AGENT**

Secara formal, perilaku operasional agen berbasis pengetahuan dieksekusi melalui algoritma `KB-AGENT` berikut:

$$\begin{aligned}
&\textbf{function } \text{KB-AGENT}(\textit{percept}) \textbf{ returns } \text{an action} \\
&\quad \textbf{static: } KB, \text{ a knowledge base} \\
&\quad \phantom{\textbf{static: }} t, \text{ an integer counter, initially 0, indicating time} \\
&\quad \text{TELL}(KB, \text{MAKE-PERCEPT-SENTENCE}(\textit{percept}, t)) \\
&\quad \textit{action} \leftarrow \text{ASK}(KB, \text{MAKE-ACTION-QUERY}(t)) \\
&\quad \text{TELL}(KB, \text{MAKE-ACTION-SENTENCE}(\textit{action}, t)) \\
&\quad t \leftarrow t + 1 \\
&\quad \textbf{return } \textit{action}
\end{aligned}$$

Di mana:
- $\text{MAKE-PERCEPT-SENTENCE}(\textit{percept}, t)$: Mengonversikan sinyal persepsi mentah pada waktu $t$ menjadi kalimat formal logika proposisi.
- $\text{TELL}(KB, \dots)$: Menambahkan kalimat pengetahuan baru ke dalam basis pengetahuan.
- $\text{MAKE-ACTION-QUERY}(t)$: Membangun kueri logika untuk menanyakan aksi mana yang sah dan optimal pada waktu $t$.
- $\text{ASK}(KB, \dots)$: Menjalankan mesin inferensi untuk membuktikan aksi mana yang terimplikasi oleh $KB$.

Agar dapat beroperasi secara mandiri, agen wajib memiliki kapabilitas untuk:
- Merepresentasikan status dunia dan konsekuensi aksi secara deklaratif.
- Menginkorporasikan persepsi baru ke dalam model dunianya.
- Memperbarui representasi internal seiring berjalannya waktu.
- Mendeduksi sifat-sifat tersembunyi dari lingkungan (*deduce hidden properties*).
- Menentukan pilihan tindakan yang rasional.

---

## **2. Lingkungan Benchmark Dunia Wumpus (Wumpus World)**

### **2.1 Formulasi PEAS Dunia Wumpus**

Untuk menguji dan mendemonstrasikan keunggulan agen berbasis logika, literatur AI (Russell & Norvig, 2010; Michael Genesereth) menggunakan lingkungan uji klasik **Dunia Wumpus (*Wumpus World*)**—sebuah gua labirin kisi $4 \times 4$ yang dihuni oleh monster buas pemakan manusia (*Wumpus*), lubang-lubang jurang mematikan (*Pits*), dan tumpukan emas berkilau (*Gold*).

![[logical-agents-wumpus-world-environment-01.png]]
> **Gambar 6.2:** Tata letak topologi klasik lingkungan Dunia Wumpus kisi $4 \times 4$ (Russell & Norvig, 2010). Menunjukkan posisi awal agen penjelajah di petak $[1,1]$, lokasi monster Wumpus di $[1,3]$, tumpukan emas di $[2,3]$, serta sebaran jurang di $[3,1]$, $[3,3]$, dan $[4,4]$ beserta indikator persepsi lokalnya.

Formulasi formal PEAS (*Performance measure, Environment, Actuators, Sensors*):

| Komponen PEAS | Deskripsi Spesifikasi Komputasional |
| :--- | :--- |
| **Performance Measure** | * Keberhasilan mengambil emas dan keluar gua: $+1000$ poin.<br>* Kematian akibat terjatuh ke jurang atau dimakan Wumpus: $-1000$ poin.<br>* Biaya setiap langkah aksi yang diambil: $-1$ poin (mendorong efisiensi jalur).<br>* Biaya melepaskan panah tunggal: $-10$ poin. |
| **Environment** | * Kisi $4 \times 4$ yang dibatasi oleh dinding gua padat.<br>* Agen selalu memulai penjelajahan di petak $[1,1]$ menghadap ke arah kanan (Timur).<br>* Lokasi emas dan Wumpus dipilih secara acak (bukan di $[1,1]$).<br>* Setiap petak selain $[1,1]$ memiliki probabilitas $0.2$ memuat lubang (*Pit*). |
| **Actuators** | Enam tindakan diskret: *Forward* (maju satu langkah), *TurnLeft* (putar kiri $90^\circ$), *TurnRight* (putar kanan $90^\circ$), *Grab* (mengambil emas di petak yang sama), *Release* (menjatuhkan emas), dan *Shoot* (menembakkan panah lurus ke arah hadap agen). |
| **Sensors** | Vektor persepsi 5 elemen: $\langle \text{Stench}, \text{Breeze}, \text{Glitter}, \text{Bump}, \text{Scream} \rangle$. |

### **2.2 Karakterisasi dan Taksonomi Lingkungan Tugas**

Analisis taksonomi lingkungan tugas Dunia Wumpus:
- **Partially Observable (TIDAK teramati penuh):** Agen hanya menerima persepsi lokal pada petak yang sedang ditempatinya. Agen tidak dapat melihat petak lain secara langsung.
- **Deterministic (Ya):** Hasil dari setiap aksi agen dapat diprediksi secara pasti (tidak ada ketidakpastian stokastik).
- **Sequential (Bukan Episodik):** Rangkaian keputusan agen saat ini mempengaruhi keselamatan dan pilihan tindakan di langkah-langkah berikutnya.
- **Static (Ya):** Posisi Wumpus dan lubang tidak pernah berpindah tempat selama agen berpikir.
- **Discrete (Ya):** Ruang kisi, orientasi arah, dan langkah waktu bersifat diskret.
- **Single-Agent (Ya):** Wumpus dipandang sebagai bagian statis dari fitur lingkungan (bahaya alamiah), bukan agen kompetitif yang aktif mengejar.

### **2.3 Dinamika Fisika dan Sensor-Aktuator**

Aturan fisika kausalitas lingkungan Dunia Wumpus:
1. **Bau Busuk (*Stench*):** Petak-petak yang bersebelahan secara ortogonal langsung dengan petak Wumpus berbau busuk.
2. **Semilir Angin (*Breeze*):** Petak-petak yang bersebelahan secara ortogonal langsung dengan lubang (*Pit*) berangin sejuk.
3. **Kilauan (*Glitter*):** Sensor mendeteksi kilauan jika dan hanya jika petak yang sedang ditempati memuat tumpukan emas (*Gold*).
4. **Benturan (*Bump*):** Terdeteksi jika agen mencoba melangkah maju menabrak dinding batas terluar gua.
5. **Jeritan (*Scream*):** Terdengar di seluruh penjuru gua jika Wumpus berhasil dibunuh oleh panah agen. Agen hanya memiliki **satu buah panah**.

---

## **3. Eksplorasi Terpadu & Deduksi Logis di Dunia Wumpus**

### **3.1 Pelacakan Penjelajahan Langkah demi Langkah**

Bagaimana agen bernalar dalam lingkungan yang *partially observable*? Mari kita telusuri kronologi eksplorasi formal agen berbasis pengetahuan (Slide Kuliah 8–15):

```mermaid
sequenceDiagram
    autonumber
    participant A as Agen Penjelajah
    participant E as Lingkungan Gua
    participant KB as Basis Pengetahuan (KB)

    A->>E: Mulai di petak [1,1]
    E-->>A: Percept: [None, None, None, None, None]
    A->>KB: TELL: ~P1,1 & ~W1,1 (Petak [1,1] aman)
    A->>KB: ASK: Tetangga mana yang aman? => [1,2] dan [2,1] aman!
    A->>E: Bergerak Maju ke [2,1]
    E-->>A: Percept: [None, Breeze, None, None, None]
    A->>KB: TELL: B2,1 (Ada angin di [2,1])
    Note over KB: Deduksi: P2,2 v P3,1 bernilai True!
    A->>E: Putar Balik & Bergerak ke [1,2]
    E-->>A: Percept: [Stench, None, None, None, None]
    A->>KB: TELL: S1,2 & ~B1,2 (Ada bau di [1,2], tidak ada angin)
    Note over KB: DEDUKSI KRITIS: Wumpus di [1,3], Pit di [3,1], [2,2] AMAN!
    A->>E: Melangkah ke [2,2] => AMAN!
    A->>E: Melangkah ke [2,3] => Percept: [Stench, Breeze, Glitter] (EMAS DITEMUKAN!)
```

### **3.2 Penalaran Eliminasi Bahaya: Wumpus vs Lubang (Pits)**

Mari kita bedah lompatan logika deduktif (*logical leap*) yang terjadi pada langkah ke-3 dan ke-4:

![[logical-agents-wumpus-exploration-deduction-02.png]]
> **Gambar 6.3:** Status inferensi agen setelah menelusuri $[1,1] \to [2,1]$ lalu berbalik ke $[1,2]$ (Russell & Norvig, 2010). Agen berhasil menyimpulkan lokasi pasti Wumpus di $[1,3]$, lokasi Pit di $[3,1]$, serta mendeklarasikan petak $[2,2]$ sebagai petak yang aman ($\text{OK}$).

Penalaran formal agen:
1. Dari persepsi di petak $[1,2]$, agen mencium bau busuk ($S_{1,2}$).
   Berdasarkan hukum fisika gua, Wumpus pasti berada di salah satu tetangga ortogonal $[1,2]$, yaitu di $[1,3]$ atau $[2,2]$:
   $$W_{1,3} \lor W_{2,2}$$
2. Namun, perhatikan bahwa agen sebelumnya telah mengunjungi petak $[2,1]$ dan **tidak mencium bau busuk sama sekali** ($\neg S_{2,1}$).
   Jika Wumpus berada di $[2,2]$, maka petak $[2,1]$ wajib tercium bau busuk.
   Karena $[2,1]$ tidak bau, maka:
   $$\neg W_{2,2}$$
3. Melalui aturan inferensi silogisme disjungtif (*Unit Resolution*):
   $$(W_{1,3} \lor W_{2,2}) \land \neg W_{2,2} \implies W_{1,3}$$
   **Kesimpulan 1:** Wumpus dipastikan $100\%$ berada di petak $[1,3]$!

4. Sekarang, mari kita deduksi keberadaan lubang (*Pit*):
   Dari persepsi di petak $[2,1]$, agen merasakan semilir angin ($B_{2,1}$). Maka lubang ada di $[2,2]$ atau $[3,1]$:
   $$P_{2,2} \lor P_{3,1}$$
5. Di sisi lain, saat berada di petak $[1,2]$, agen **tidak merasakan semilir angin sama sekali** ($\neg B_{1,2}$).
   Maka tidak mungkin ada lubang di petak tetangga $[1,2]$, yang berarti:
   $$\neg P_{2,2}$$
6. Melalui aturan *Unit Resolution*:
   $$(P_{2,2} \lor P_{3,1}) \land \neg P_{2,2} \implies P_{3,1}$$
   **Kesimpulan 2:** Lubang dipastikan berada di petak $[3,1]$!

7. **Status Petak $[2,2]$:**
   Karena terbukti $\neg W_{2,2}$ dan $\neg P_{2,2}$, maka petak $[2,2]$ **bebas dari seluruh bahaya fatal (diberi tanda $\text{OK}$)**! Agen dapat melangkah ke petak $[2,2]$ dengan jaminan keselamatan mutlak tanpa perlu menebak atau berspekulasi secara acak.

### **3.3 Strategi Menemukan Emas dan Menuju Pintu Keluar**

![[logical-agents-wumpus-exploration-gold-03.png]]
> **Gambar 6.4:** Keberhasilan penjelajahan agen mencapai petak $[2,3]$ di mana sensor mendeteksi persepsi kilauan emas (*Glitter*), semilir angin (*Breeze*), dan bau busuk (*Stench*) secara simultan (Russell & Norvig, 2010).

Setelah memastikan petak $[2,2]$ aman, agen melangkah maju ke $[2,2]$, kemudian berbelok dan melangkah ke $[2,3]$. Di petak $[2,3]$, sensor agen mendeteksi $\text{Glitter} = \text{True}$. Agen mengeksekusi aksi `Grab` untuk mengantongi emas, lalu merencanakan jalur mundur yang telah terbukti aman ($\text{OK}$) kembali menuju petak awal $[1,1]$ untuk memenangkan permainan dengan skor maksimal $+1000$.

---

## **4. Fondasi Formal Logika: Sintaksis, Semantik, dan Model**

### **4.1 Definisi Bahasa Formal Logika**

Secara epistemologis, **Logika** adalah bahasa formal matematis yang dirancang untuk merepresentasikan informasi sedemikian rupa sehingga kesimpulan baru dapat ditarik secara sah dan tak terbantahkan (*truth-preserving*).

Bahasa logika dibangun atas dua pilar utama:
1. **Sintaksis (*Syntax*):** Menentukan bentuk struktural dari kalimat-kalimat yang sah (*well-formed sentences*).
2. **Semantik (*Semantics*):** Menentukan makna (*meaning*) dari kalimat, yaitu mendefinisikan nilai kebenaran (*truth value*) dari suatu kalimat terhadap kondisi dunia tertentu.

Contoh analogi aritmetika:
- Sintaksis: $x + 2 \ge y$ adalah kalimat yang sah secara sintaktis; sedangkan $x 2 + y > \{\}$ adalah kalimat tidak sah (*syntax error*).
- Semantik: $x + 2 \ge y$ bernilai `True` di dunia di mana $x = 7$ dan $y = 1$; namun bernilai `False` di dunia di mana $x = 0$ dan $y = 6$.

### **4.2 Sintaksis: Pembentukan Kalimat Valid**

Dalam Logika Proposisi (*Propositional Logic*):
- Simbol proposisi atomik dinyatakan dengan huruf kapital: $P, Q, R, W_{1,3}, P_{2,1}$.
- Kalimat majemuk dibentuk melalui kombinasi rekursif menggunakan perangkai logika:
  - Jika $S$ adalah kalimat, maka $\neg S$ adalah kalimat (*Negasi*).
  - Jika $S_1$ dan $S_2$ adalah kalimat, maka $(S_1 \land S_2)$ adalah kalimat (*Konjungsi*).
  - Jika $S_1$ dan $S_2$ adalah kalimat, maka $(S_1 \lor S_2)$ adalah kalimat (*Disjungsi*).
  - Jika $S_1$ dan $S_2$ adalah kalimat, maka $(S_1 \implies S_2)$ adalah kalimat (*Implikasi*).
  - Jika $S_1$ dan $S_2$ adalah kalimat, maka $(S_1 \iff S_2)$ adalah kalimat (*Bikondisional*).

### **4.3 Semantik: Pemetaan Nilai Kebenaran**

Semantik menetapkan aturan baku untuk mengevaluasi nilai kebenaran kalimat terhadap model $m$:
- $\neg S$ bernilai `True` jika dan hanya jika $S$ bernilai `False`.
- $S_1 \land S_2$ bernilai `True` jika dan hanya jika $S_1$ bernilai `True` **dan** $S_2$ bernilai `True`.
- $S_1 \lor S_2$ bernilai `True` jika dan hanya jika $S_1$ bernilai `True` **atau** $S_2$ bernilai `True`.
- $S_1 \implies S_2$ bernilai `True` jika dan hanya jika $S_1$ bernilai `False` **atau** $S_2$ bernilai `True` (hanya bernilai `False` jika premis $S_1$ benar tetapi konklusi $S_2$ salah).
- $S_1 \iff S_2$ bernilai `True` jika dan hanya jika $S_1$ dan $S_2$ memiliki nilai kebenaran yang sama.

### **4.4 Konsep Model dan Ruang Model $M(\alpha)$**

> [!info] Definisi Matematis Model
> Para ahli logika mendefinisikan **Model ($m$)** sebagai sebuah dunia terstruktur formal matematis yang menetapkan nilai kebenaran konkrit (`True` atau `False`) untuk setiap simbol proposisi yang ada.
>
> Jika suatu kalimat $\alpha$ bernilai `True` di dalam model $m$, kita katakan bahwa **$m$ memuaskan $\alpha$ (*$m$ satisfies $\alpha$*)** atau **$m$ adalah model dari $\alpha$**.

Notasi:
$$M(\alpha) = \{ m \mid m \models \alpha \}$$
merepresentasikan himpunan seluruh model dunia yang memuaskan kalimat $\alpha$.

---

## **5. Teori Model Konsekuensi Logis (Entailment) & Model Checking**

### **5.1 Definisi Formal Relasi Entailment ($KB \models \alpha$)**

Konsep paling sentral dalam penalaran kecerdasan buatan adalah **Konsekuensi Logis (*Entailment*)**:

> [!important] Definisi Formal Entailment
> Sebuah Basis Pengetahuan $KB$ mengimplikasikan (*entails*) kalimat $\alpha$, dinotasikan sebagai:
> $$KB \models \alpha$$
> jika dan hanya jika kalimat $\alpha$ bernilai `True` di **seluruh dunia (model)** di mana $KB$ bernilai `True`.
>
> Secara teori himpunan, relasi entailment didefinisikan secara tegas sebagai:
> $$KB \models \alpha \iff M(KB) \subseteq M(\alpha)$$

Interpretasi matematis: $KB \models \alpha$ berarti himpunan model yang memuaskan $KB$ merupakan **himpunan bagian (*subset*)** dari himpunan model yang memuaskan $\alpha$. Tidak boleh ada satu pun model di mana $KB$ benar tetapi $\alpha$ salah.

### **5.2 Representasi Diagram Venn Konsekuensi Logis**

Visualisasi teori himpunan model entailment:

![[logical-agents-entailment-models-venn-04.png]]
> **Gambar 6.5:** Diagram Venn hubungan konsekuensi logis (*Entailment*) $KB \models \alpha$ (Russell & Norvig, 2010). Titik-titik merepresentasikan model-model dunia yang mungkin. Karena seluruh area model yang memuaskan basis pengetahuan $M(KB)$ berada sepenuhnya di dalam cakupan model yang memuaskan $\alpha$ ($M(KB) \subseteq M(\alpha)$), maka kebenaran $\alpha$ terjamin secara mutlak setiap kali $KB$ bernilai benar.

### **5.3 Pembuktian Model Checking pada Kasus Dunia Wumpus**

Mari kita lakukan pembuktian formal menggunakan metode **Model Checking** (enumerasi seluruh model yang mungkin) pada skenario Dunia Wumpus (Slide Kuliah 19–24):

Situasi: Agen telah memeriksa $[1,1]$ (bersih), melangkah ke $[2,1]$, dan mendeteksi angin sejuk ($B_{2,1}$).
Pertanyaan: Apakah petak $[1,2]$ aman? Apakah petak $[2,2]$ aman?

1. **Variabel yang Dipertimbangkan:**
   Hanya ada 3 petak tak teramati yang bertetangga dengan petak yang telah dikunjungi: $[1,2], [2,2], [3,1]$.
   Setiap petak memiliki status biner (apakah ada lubang atau tidak): $P_{1,2}, P_{2,2}, P_{3,1}$.
   Total ruang model yang mungkin adalah:
   $$2^3 = 8 \text{ model dunia}$$

![[logical-agents-wumpus-8-models-space-07.png]]
> **Gambar 6.6:** Delapan kemungkinan model kombinasi penempatan lubang (*Pits*) pada tiga petak tak teramati $[1,2]$, $[2,2]$, dan $[3,1]$ (Russell & Norvig, 2010).

2. **Penyaringan oleh Basis Pengetahuan ($KB$):**
   Basis pengetahuan memuat aturan fisika dan fakta observasi:
   - $KB = \text{Aturan Lingkungan} \land \neg P_{1,1} \land \neg B_{1,1} \land B_{2,1}$.
   Dari 8 model yang mungkin, **hanya 3 model** yang konsisten dengan $KB$ (garis kurva merah pada Gambar 6.7 dan 6.8). Pada kelima model lainnya, observasi $\neg B_{1,1}$ atau $B_{2,1}$ terlanggar.

### **5.4 Analisis Kueri Keamanan $\alpha_1$ vs $\alpha_2$**

#### **Kasus 1: Kueri $\alpha_1 = \text{"[1,2] aman"}$ ($\neg P_{1,2}$)**

![[logical-agents-wumpus-model-checking-valid-05.png]]
> **Gambar 6.7:** Pembuktian entailment melalui model checking untuk kalimat $\alpha_1$ (Russell & Norvig, 2010). Garis putus-putus oranye melingkupi seluruh model di mana $\alpha_1$ bernilai benar ($M(\alpha_1)$). Karena kurva merah $M(KB)$ berada sepenuhnya di dalam kurva oranye ($M(KB) \subseteq M(\alpha_1)$), maka terbukti secara formal bahwa $KB \models \alpha_1$. Agen dapat menyimpulkan petak $[1,2]$ pasti aman!

#### **Kasus 2: Kueri $\alpha_2 = \text{"[2,2] aman"}$ ($\neg P_{2,2}$)**

![[logical-agents-wumpus-model-checking-invalid-06.png]]
> **Gambar 6.8:** Pembuktian ketiadaan entailment untuk kalimat $\alpha_2$ (Russell & Norvig, 2010). Terdapat model di dalam kurva merah $M(KB)$ yang berada di luar kurva cokelat $M(\alpha_2)$ (yaitu model di mana lubang berada di $[2,2]$). Karena $M(KB) \not\subseteq M(\alpha_2)$, maka $KB \not\models \alpha_2$. Agen TIDAK DAPAT menyimpulkan bahwa petak $[2,2]$ aman.

Kesimpulan: Agen yang rasional akan memilih melangkah ke petak $[1,2]$ karena keamanannya terbukti secara entailment ($KB \models \alpha_1$), dan menolak melangkah ke $[2,2]$ karena status keselamatannya belum terimplikasi ($KB \not\models \alpha_2$).

---

## **6. Properti Fundamental Inferensi: Soundness dan Completeness**

### **6.1 Prosedur Inferensi ($KB \vdash_i \alpha$)**

Jika relasi entailment ($KB \models \alpha$) adalah hubungan semantik ideal antara kalimat-kalimat, maka **Inferensi** adalah prosedur komputasional konkret untuk menurunkan kesimpulan tersebut:
$$KB \vdash_i \alpha$$
dibaca: *"kalimat $\alpha$ dapat diturunkan dari $KB$ melalui prosedur komputasi $i$"*.

Terdapat dua kriteria matematis mutlak yang menentukan kualitas sebuah algoritma inferensi:

### **6.2 Konsep Soundness (Kebenaran Penurunan)**

> [!important] Definisi Formal Soundness (Truth-Preserving)
> Suatu prosedur inferensi $i$ dikatakan **sound (*sahih / terpercaya*)** jika dan hanya jika prosedur tersebut **hanya menurunkan kalimat yang memang terimplikasi secara semantik oleh $KB$**:
> $$\text{Kapanpun } KB \vdash_i \alpha, \quad \text{maka pasti berlaku } KB \models \alpha$$

Analogi intuitif: Prosedur inferensi yang *sound* tidak pernah menghasilkan kebohongan atau halusinasi (*does not yield untruth*). Jika sebuah algoritma pengurutan data (*sorting*) terkadang mengembalikan daftar yang tidak terurut, maka algoritma tersebut tidak *sound*.

### **6.3 Konsep Completeness (Kelengkapan Penurunan)**

> [!important] Definisi Formal Completeness (Kelengkapan)
> Suatu prosedur inferensi $i$ dikatakan **complete (*lengkap*)** jika dan hanya jika prosedur tersebut **mampu menurunkan setiap kalimat yang terimplikasi secara semantik oleh $KB$**:
> $$\text{Kapanpun } KB \models \alpha, \quad \text{maka pasti berlaku } KB \vdash_i \alpha$$

Analogi intuitif: Prosedur inferensi yang *complete* tidak pernah melewatkan kebenaran apapun (*doesn't miss any truth*). Jika sebuah algoritma pengurutan menolak memproses daftar angka yang memuat angka 7, maka algoritma tersebut tidak *complete*.

Sebuah sistem penalaran AI yang sempurna membutuhkan mesin inferensi yang **sound sekaligus complete**.

---

## **7. Kalkulus Logika Proposisi: Sintaksis, Semantik, dan Tabel Kebenaran**

### **7.1 Simbol Proposisi Atomik dan Kalimat Majemuk**

Logika Proposisi (*Boolean Logic*) adalah kalkulus logika paling mendasar yang beroperasi pada tingkat proposisi deklaratif yang dapat bernilai benar atau salah.
- **Simbol Atomik:** Menyatakan proposisi tunggal, misal $P, Q, R$.
- **Kalimat Majemuk:** Dibangun menggunakan perangkai logika (*connectives*).

### **7.2 Lima Perangkai Logika Standar**

1. **Negasi ($\neg$ / Not):** Membalik nilai kebenaran kalimat. $\neg P$ bernilai benar jika $P$ bernilai salah.
2. **Konjungsi ($\land$ / And):** Konjungsi $P \land Q$ bernilai benar jika dan hanya jika kedua operan $P$ dan $Q$ bernilai benar.
3. **Disjungsi ($\lor$ / Or):** Disjungsi $P \lor Q$ bernilai benar jika setidaknya salah satu dari $P$ atau $Q$ bernilai benar.
4. **Implikasi Kondisional ($\implies$ / Implies):**
   Kalimat $P \implies Q$ menyatakan: *"Jika $P$ maka $Q$"*. $P$ disebut anteseden (*premise*) dan $Q$ disebut konsekuen (*conclusion*).
   Implikasi hanya bernilai **salah jika premis benar tetapi konklusi salah** ($P = \text{True}, Q = \text{False}$). Jika premis salah ($P = \text{False}$), kalimat implikasi selalu bernilai benar secara hampa (*vacuously true*).
5. **Bikondisional ($\iff$ / If and Only If):**
   Kalimat $P \iff Q$ bernilai benar jika dan hanya jika $P$ dan $Q$ memiliki nilai kebenaran yang persis sama.

### **7.3 Tabel Kebenaran Lengkap Perangkai Logika**

Tabel kebenaran formal untuk kelima perangkai logika dasar:

| $P$ | $Q$ | $\neg P$ | $P \land Q$ | $P \lor Q$ | $P \implies Q$ | $P \iff Q$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **False** | **False** | True | False | False | **True** | **True** |
| **False** | **True** | True | False | True | **True** | **False** |
| **True** | **False** | False | False | True | **False** | **False** |
| **True** | **True** | False | True | True | **True** | **True** |

Contoh evaluasi rekursif kalimat majemuk terhadap model $m = \{P_{1,2} = \text{False}, P_{2,2} = \text{True}, P_{3,1} = \text{False}\}$:
$$\begin{aligned}
\neg P_{1,2} \land (P_{2,2} \lor P_{3,1}) &= \neg(\text{False}) \land (\text{True} \lor \text{False}) \\
&= \text{True} \land \text{True} \\
&= \text{True}
\end{aligned}$$

### **7.4 Formalisasi Aturan Fisika Wumpus ke dalam Proposisi**

Mari kita translasikan aturan kausalitas lingkungan Dunia Wumpus ke dalam rumus logika proposisi:
- Definisikan proposisi: $P_{i,j}$ bernilai benar jika ada lubang di petak $[i, j]$; $B_{i,j}$ bernilai benar jika ada semilir angin di petak $[i, j]$.
- Fakta observasi awal:
  $$\neg P_{1,1}, \quad \neg B_{1,1}, \quad B_{2,1}$$
- Aturan umum fisika: *"Suatu petak berangin jika dan hanya jika terdapat lubang di salah satu petak yang bersebelahan dengannya"*:
  $$B_{1,1} \iff (P_{1,2} \lor P_{2,1})$$
  $$B_{2,1} \iff (P_{1,1} \lor P_{2,2} \lor P_{3,1})$$

---

## **8. Hukum Ekuivalensi Logika (Logical Equivalence)**

### **8.1 Definisi Ekuivalensi Semantik**

> [!info] Definisi Formal Ekuivalensi Logika
> Dua kalimat $\alpha$ dan $\beta$ dikatakan **ekuivalen secara logis (*logically equivalent*)**, dinotasikan sebagai:
> $$\alpha \equiv \beta$$
> jika dan hanya jika keduanya bernilai benar di dalam model-model yang sama persis:
> $$\alpha \equiv \beta \iff \alpha \models \beta \text{ dan } \beta \models \alpha$$

### **8.2 Tabel Hukum Ekuivalensi Baku**

Tabel hukum-hukum transformasi standar dalam logika proposisi:

| Nama Hukum Ekuivalensi | Formulasi Matematis Ekuivalensi |
| :--- | :--- |
| **Komutatif (*Commutativity*)** | $(\alpha \land \beta) \equiv (\beta \land \alpha)$<br>$(\alpha \lor \beta) \equiv (\beta \lor \alpha)$ |
| **Asosiatif (*Associativity*)** | $((\alpha \land \beta) \land \gamma) \equiv (\alpha \land (\beta \land \gamma))$<br>$((\alpha \lor \beta) \lor \gamma) \equiv (\alpha \lor (\beta \lor \gamma))$ |
| **Distributif (*Distributivity*)** | $(\alpha \land (\beta \lor \gamma)) \equiv ((\alpha \land \beta) \lor (\alpha \land \gamma))$<br>$(\alpha \lor (\beta \land \gamma)) \equiv ((\alpha \lor \beta) \land (\alpha \lor \gamma))$ |
| **Eliminasi Negasi Ganda** | $\neg(\neg \alpha) \equiv \alpha$ |
| **Kontraposisi (*Contraposition*)** | $(\alpha \implies \beta) \equiv (\neg \beta \implies \neg \alpha)$ |
| **Eliminasi Implikasi** | $(\alpha \implies \beta) \equiv (\neg \alpha \lor \beta)$ |
| **Eliminasi Bikondisional** | $(\alpha \iff \beta) \equiv ((\alpha \implies \beta) \land (\beta \implies \alpha))$ |
| **Hukum De Morgan** | $\neg(\alpha \land \beta) \equiv (\neg \alpha \lor \neg \beta)$<br>$\neg(\alpha \lor \beta) \equiv (\neg \alpha \land \neg \beta)$ |

---

## **9. Tujuh Aturan Inferensi Deduktif (Inference Rules)**

Untuk menurunkan kalimat baru secara deduktif tanpa harus membangun tabel kebenaran berukuran raksasa, kita menggunakan **Aturan Inferensi (*Inference Rules*)**.

![[logical-agents-rules-dont-forget-09.png]]
> **Gambar 6.9:** Tujuh aturan inferensi deduktif fundamental logika proposisi (Russell & Norvig, 2010). Menampilkan bentuk formal *Modus Ponens*, *And-Elimination*, *And-Introduction*, *Or-Introduction*, *Double-Negation Elimination*, *Unit Resolution*, dan *Resolution Rule*.

### **9.1 Modus Ponens dan Aturan Eliminasi/Introduksi**

1. **Modus Ponens:**
   $$\frac{\alpha \implies \beta, \quad \alpha}{\beta}$$
   Jika implikasi $\alpha \implies \beta$ bernilai benar dan premis $\alpha$ bernilai benar, maka konklusi $\beta$ dapat diturunkan secara sah.
2. **And-Elimination:**
   $$\frac{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}{\alpha_i}$$
   Dari konjungsi sekumpulan kalimat, sembarang konjungsi tunggal $\alpha_i$ dapat diturunkan.
3. **And-Introduction:**
   $$\frac{\alpha_1, \alpha_2, \dots, \alpha_n}{\alpha_1 \land \alpha_2 \land \dots \land \alpha_n}$$
   Jika setiap kalimat $\alpha_i$ terbukti benar secara terpisah, maka konjungsi seluruhnya dapat disimpulkan.
4. **Or-Introduction:**
   $$\frac{\alpha_i}{\alpha_1 \lor \alpha_2 \lor \dots \lor \alpha_i \lor \dots \lor \alpha_n}$$
   Jika $\alpha_i$ benar, maka disjungsi $\alpha_i$ dengan sembarang kalimat lain bernilai benar.
5. **Double-Negation Elimination:**
   $$\frac{\neg(\neg \alpha)}{\alpha}$$

### **9.2 Unit Resolution dan Aturan Resolusi Umum (Resolution Rule)**

6. **Unit Resolution:**
   $$\frac{\alpha \lor \beta, \quad \neg \beta}{\alpha}$$
   Jika diketahui bahwa $\alpha$ atau $\beta$ benar, namun terbukti bahwa $\beta$ salah ($\neg \beta$), maka $\alpha$ wajib benar.
7. **Resolution (Aturan Resolusi Umum):**
   Aturan terpenting dalam pembuktian otomatis modern (*automated theorem proving*):
   $$\frac{\alpha \lor \beta, \quad \neg \beta \lor \gamma}{\alpha \lor \gamma}$$
   atau dalam bentuk ekuivalen implikasi:
   $$\frac{\neg \alpha \implies \beta, \quad \beta \implies \gamma}{\neg \alpha \implies \gamma}$$

Literal komplementer $\beta$ dan $\neg \beta$ saling mereduksi (*resolve*), menghasilkan resolvent klausa baru $(\alpha \lor \gamma)$.

---

## **10. Validitas, Keterpenuhan (Satisfiability), dan Metode Pembuktian**

### **10.1 Konsep Validitas dan Teorema Deduksi**

> [!info] Definisi Validitas (Tautologi)
> Sebuah kalimat dikatakan **valid (*tautology*)** jika dan hanya jika kalimat tersebut **bernilai `True` di SELURUH model yang mungkin**.
> Contoh kalimat valid: $\text{True}, \; A \lor \neg A, \; A \implies A, \; (A \land (A \implies B)) \implies B$.

Validitas menghubungkan semantik entailment dengan sintaksis implikasi melalui **Teorema Deduksi (*Deduction Theorem*)**:
$$KB \models \alpha \iff (KB \implies \alpha) \text{ adalah valid}$$

### **10.2 Keterpenuhan (Satisfiable) vs Kontradiksi (Unsatisfiable)**

- **Satisfiable (*Dapat Dipenuhi*):** Sebuah kalimat dikatakan *satisfiable* jika kalimat tersebut bernilai `True` di **setidaknya satu model**. Contoh: $A \lor B$.
- **Unsatisfiable (*Kontradiksi*):** Sebuah kalimat dikatakan *unsatisfiable* jika kalimat tersebut bernilai `False` di **seluruh model** (tidak ada model yang memuaskannya). Contoh: $A \land \neg A$.

### **10.3 Teorema Pembuktian Kontradiksi (Refutation / Reductio ad Absurdum)**

Hubungan fundamental antara keterpenuhan dan entailment diekspresikan oleh **Teorema Refutasi**:

> [!important] Teorema Pembuktian Kontradiksi (Proof by Refutation)
> Sebuah Basis Pengetahuan $KB$ mengimplikasikan kalimat $\alpha$ jika dan hanya jika konjungsi antara $KB$ dengan negasi $\alpha$ bersifat **kontradiksi (*unsatisfiable*)**:
> $$KB \models \alpha \iff (KB \land \neg \alpha) \text{ adalah unsatisfiable}$$

Teorema ini adalah fondasi komputasional dari algoritma **Resolution Refutation**: untuk membuktikan bahwa $KB \models \alpha$, masukkan $\neg \alpha$ ke dalam $KB$, lalu jalankan aturan resolusi hingga menghasilkan klausa kosong ($\emptyset$ / False). Jika klausa kosong tercapai, maka $\alpha$ terbukti benar!

### **10.4 Taksonomi Metode Pembuktian: Inferensi Sintaksis vs Model Checking**

Metode pembuktian otomatis dalam AI terbagi ke dalam dua paradigma besar:

| Dimensi Komparasi | Paradigma Aturan Inferensi (*Inference Rules*) | Paradigma Pemeriksaan Model (*Model Checking*) |
| :--- | :--- | :--- |
| **Prinsip Operasional** | Memanipulasi simbol kalimat secara sintaktis menggunakan aturan deduktif (*Modus Ponens, Resolution*). | Menelusuri ruang penetapan nilai kebenaran variabel (*truth assignment space*). |
| **Bentuk Masukan** | Mentransformasikan kalimat ke bentuk normal konjungtif (**CNF - Conjunctive Normal Form**). | Formula logika proposisi umum atau ekspresi Boolean CNF. |
| **Algoritma Utama** | *Resolution Refutation Algorithm*, *Forward Chaining*, *Backward Chaining*. | *Truth Table Enumeration*, **DPLL (Davis-Putnam-Logemann-Loveland)**, **WalkSAT / Min-Conflicts**. |
| **Kompleksitas Waktu** | Tergantung panjang bukti derivasi (*proof sequence*). | Kasus terburuk eksponensial $O(2^n)$ terhadap jumlah variabel simbol. |
| **Sifat Inferensi** | Bersifat *Sound* dan *Complete*. | DPLL bersifat *Sound* dan *Complete*; WalkSAT bersifat *Sound* namun *Incomplete*. |

---

## **11. Batasan Ekspresivitas Logika Proposisi & Motivasi Logika Orde Pertama**

### **11.1 Masalah Representasi Aksi, Objek, dan Waktu**

Meskipun Logika Proposisi sangat bertenaga, kalkulus ini memiliki kelemahan mendasar dalam merepresentasikan dunia yang dinamis:
- Logika proposisi mengasumsikan dunia hanya terdiri atas **fakta-fakta atomik** yang bernilai benar atau salah.
- Logika proposisi **tidak memiliki konsep objek, relasi antarmuka objek, dan kuantor logika ($\forall, \exists$)**.

### **11.2 Ledakan Kombinatorial Klausa Proposisi**

Perhatikan bagaimana kita harus menuliskan hukum fisika pergerakan agen di Dunia Wumpus:
*"Jika agen berada di kotak $[x, y]$ pada waktu $t$, menghadap ke kanan, dan melangkah maju, maka pada waktu $t+1$ agen berada di kotak $[x+1, y]$"*:
$$L_{x,y}^t \land \text{FacingRight}^t \land \text{Forward}^t \implies L_{x+1, y}^{t+1}$$

Akibat ketiadaan variabel objek umum:
- Kalimat fisika di atas **wajib ditulis ulang secara manual untuk setiap petak $[x, y]$** ($16$ petak).
- Kalimat di atas **wajib ditulis ulang untuk setiap orientasi arah** ($4$ arah).
- Kalimat di atas **wajib ditulis ulang untuk setiap langkah waktu $t$** ($t = 0, 1, 2, \dots$).
$\implies$ Terjadi **ledakan kombinatorial klausa (*rapid proliferation of clauses*)** yang memenuhi memori basis pengetahuan.

### **11.3 Urgensi Transisi ke First-Order Logic (FOL)**

Keterbatasan ekspresivitas ini menjadi motivasi utama evolusi menuju **Logika Predikat Orde Pertama (*First-Order Logic - FOL*)**:
- FOL memperkenalkan konsep **Objek** (agen, petak, panah), **Relasi/Predikat** ($\text{At}(x, y)$, $\text{Breezy}(x)$), dan **Fungsi**.
- FOL menyediakan **Kuantor Universal ($\forall$)** dan **Kuantor Eksistensial ($\exists$)**, memungkinkan penulisan seluruh hukum fisika gua hanya dalam satu baris universal:
  $$\forall x, y, t \quad (\text{At}(\text{Agent}, [x,y], t) \land \text{Facing}(\text{Right}, t) \land \text{Action}(\text{Forward}, t) \implies \text{At}(\text{Agent}, [x+1, y], t+1))$$

---

## **📝 Rangkuman Bab**

### **Tujuan & Ruang Lingkup**
Modul ini mengkaji fondasi formal **Agen Berbasis Pengetahuan (*Knowledge-Based Agents*)** dan kalkulus **Logika Proposisi** sebagai kerangka inferensi deklaratif untuk menarik kesimpulan rasional pada lingkungan yang tidak teramati secara penuh (*partially observable*). Bab ini menjembatani transisi penting dalam kecerdasan buatan dari pencarian status heuristik menuju representasi pengetahuan simbolik terstruktur.

### **Ringkasan per Subbab**
- **1. Arsitektur Agen Berbasis Pengetahuan:** Agen KB memisahkan konten deklaratif spesifik-domain (*Knowledge Base*) dari algoritma penalar independen-domain (*Inference Engine*), beroperasi melalui antarmuka `TELL` dan `ASK` pada tingkat pengetahuan (*knowledge level*).
- **2. Lingkungan Benchmark Dunia Wumpus:** Labirin kisi $4 \times 4$ dengan Wumpus, lubang, dan emas berfungsi sebagai model lingkungan *partially observable*, *deterministic*, *sequential*, dan *static* yang menuntut penalaran formal atas persepsi lokal.
- **3. Eksplorasi Terpadu & Deduksi Logis di Dunia Wumpus:** Melalui eliminasi inkonsistensi observasi breeze dan stench, agen mampu menyimpulkan lokasi bahaya secara pasti dan membuktikan petak aman tanpa risiko kematian.
- **4. Fondasi Formal Logika:** Logika didefinisikan melalui sintaksis formal kalimat dan semantik penentuan kebenaran berbasis model dunia $M(\alpha)$.
- **5. Teori Model Konsekuensi Logis & Model Checking:** Relasi entailment didefinisikan sebagai $KB \models \alpha \iff M(KB) \subseteq M(\alpha)$. Metode model checking membuktikan keabsahan kueri keselamatan $\alpha_1$ dan penolakan kueri tak terimplikasi $\alpha_2$.
- **6. Properti Fundamental Inferensi:** Prosedur inferensi $KB \vdash \alpha$ wajib memenuhi sifat *Soundness* (hanya menurunkan kebenaran sejati) dan *Completeness* (mampu menurunkan seluruh kebenaran yang terimplikasi).
- **7. Kalkulus Logika Proposisi:** Mengoperasikan simbol atomik dan 5 perangkai logika ($\neg, \land, \lor, \implies, \iff$) dengan aturan semantik evaluasi rekursif dan formalisasi hukum fisika kausalitas lingkungan.
- **8. Hukum Ekuivalensi Logika:** Menyediakan aturan substitusi semantik yang mempertahankan kebenaran model, mencakup hukum De Morgan, eliminasi implikasi, dan kontraposisi.
- **9. Tujuh Aturan Inferensi Deduktif:** Menyusun mekanisme penurunan sintaksis melalui Modus Ponens, Unit Resolution, dan General Resolution Rule sebagai fondasi pembuktian otomatis.
- **10. Validitas, Keterpenuhan, dan Metode Pembuktian:** Menghubungkan konsep validitas (Teorema Deduksi) dan unsatisfiability (Teorema Refutasi $KB \models \alpha \iff KB \land \neg \alpha \text{ kontradiksi}$), serta mengklasifikasikan metode inferensi resolusi vs model checking (DPLL).
- **11. Batasan Ekspresivitas Logika Proposisi:** Ketiadaan kuantor dan objek memicu ledakan jumlah klausa proposisi untuk merepresentasikan aksi dan waktu, mendorong urgensi transisi ke First-Order Logic (FOL).

> [!important] Poin Kunci & Teorema Utama
> 1. Definisi Teori Model Entailment:
>    $$KB \models \alpha \iff M(KB) \subseteq M(\alpha)$$
> 2. Kriteria Kualitas Algoritma Inferensi:
>    - **Soundness:** $KB \vdash_i \alpha \implies KB \models \alpha$
>    - **Completeness:** $KB \models \alpha \implies KB \vdash_i \alpha$
> 3. Eliminasi Implikasi dan Kontraposisi:
>    $$(\alpha \implies \beta) \equiv (\neg \alpha \lor \beta) \equiv (\neg \beta \implies \neg \alpha)$$
> 4. Hukum De Morgan:
>    $$\neg(\alpha \land \beta) \equiv (\neg \alpha \lor \neg \beta) \quad \text{dan} \quad \neg(\alpha \lor \beta) \equiv (\neg \alpha \land \neg \beta)$$
> 5. Aturan Resolusi Umum (*Resolution Rule*):
>    $$\frac{\alpha \lor \beta, \quad \neg \beta \lor \gamma}{\alpha \lor \gamma}$$
> 6. Teorema Pembuktian Kontradiksi (*Refutation Theorem*):
>    $$KB \models \alpha \iff (KB \land \neg \alpha) \text{ adalah unsatisfiable}$$

### **Tabel Perbandingan Metode Pembuktian Deduktif Logika**

| Parameter Komparasi | Model Checking Naif (Tabel Kebenaran) | Algoritma DPLL (Backtracking Model) | Resolution Refutation (Aturan Inferensi) |
| :--- | :---: | :---: | :---: |
| **Prinsip Dasar** | Enumerasi eksplisit seluruh $2^n$ model | DFS cerdas dengan unit propagation & pure symbol | Penurunan klausa komplementer hingga klausa kosong $\emptyset$ |
| **Format Kalimat** | Sembarang rumus logika proposisi | Harus dalam bentuk CNF (*Conjunctive Normal Form*) | Harus dalam bentuk CNF (*Conjunctive Normal Form*) |
| **Kompleksitas Waktu** | $O(2^n)$ (selalu eksponensial) | Eksponensial kasus terburuk, namun sangat cepat secara praktis | Tergantung ukuran graf penurunan bukti (*proof DAG*) |
| **Kompleksitas Ruang** | $O(n)$ | $O(n)$ (hanya menyimpan status cabang saat ini) | $O(n^2)$ (penyimpanan klausa-klausa baru yang dihasilkan) |
| **Jaminan Mutlak** | *Sound* dan *Complete* | *Sound* dan *Complete* | *Sound* dan *Complete* |

### **Kesimpulan Bab**
Setelah mempelajari bab ini, pembaca diharapkan menguasai arsitektur modular agen berbasis pengetahuan, mampu memodelkan masalah parsial ke dalam kalkulus proposisi, memverifikasi konsekuensi logis secara semantik melalui teori model ($M(KB) \subseteq M(\alpha)$), mengaplikasikan hukum ekuivalensi dan 7 aturan inferensi deduktif, menjalankan pembuktian refutasi kontradiksi, serta memahami batasan ekspresivitas proposisi yang melandasi perancangan logika predikat orde pertama.

---

## **🧠 Peta Konsep**

```mermaid
mindmap
  root((Logical Agents dan Propositional Logic))
    Arsitektur Agen Pengetahuan
      Pendekatan Deklaratif Tell Ask
      Tingkat Pengetahuan vs Implementasi
      Pemisahan Basis Pengetahuan Mesin Inferensi
      Struktur Algoritma KB Agent
    Lingkungan Dunia Wumpus
      Spesifikasi PEAS Gua Empat Kali Empat
      Karakteristik Partially Observable Deterministik
      Dinamika Bahaya Sensor Aktuator
    Eksplorasi dan Deduksi Logis
      Pelacakan Jalur Penjelajahan
      Inferensi Eliminasi Wumpus Lubang
      Penetapan Status Petak Aman
      Pengambilan Emas Menuju Keluar
    Fondasi Formal Logika
      Bahasa Representasi Penarikan Kesimpulan
      Sintaksis Pembentukan Kalimat Sah
      Semantik Evaluasi Nilai Kebenaran
      Konsep Model Ruang Kebenaran
    Teori Model Entailment
      Definisi Subset Himpunan Model
      Representasi Diagram Venn Entailment
      Model Checking Delapan Ruang Status
      Pembuktian Kueri Keselamatan Petak
    Properti Mutlak Inferensi
      Notasi Penurunan Pembuktian Sintaksis
      Soundness Penurunan Kebenaran Mutlak
      Completeness Cakupan Seluruh Konsekuensi
    Kalkulus Logika Proposisi
      Simbol Atomik Kalimat Majemuk
      Lima Perangkai Logika Baku
      Tabel Kebenaran Operasi Boolean
      Formalisasi Pengetahuan Fisika Wumpus
    Hukum Ekuivalensi dan Inferensi
      Ekuivalensi Semantik Identitas Model
      Hukum De Morgan dan Kontraposisi
      Modus Ponens dan Unit Resolution
      Aturan Resolusi Umum Klausa CNF
    Validitas Keterpenuhan Pembuktian
      Validitas Tautologi Teorema Deduksi
      Keterpenuhan Model Tunggal Memuaskan
      Teorema Pembuktian Kontradiksi Refutasi
      Metode Tabel Kebenaran versus DPLL
    Batasan Menuju Logika Orde Pertama
      Ketiadaan Variabel Objek Kuantor
      Ledakan Kombinatorial Duplikasi Klausa
      Urgensi Transisi First Order Logic
```

> [!tip] Cara Membaca Peta Konsep
> Mulailah penelusuran dari cabang **Arsitektur Agen Pengetahuan** dan **Lingkungan Dunia Wumpus** untuk memahami bagaimana agen berbasis pengetahuan memisahkan basis data fakta deklaratif dari mesin penalar pada lingkungan *partially observable*. Lanjutkan ke simpul **Eksplorasi dan Deduksi Logis**, **Fondasi Formal Logika**, dan **Teori Model Entailment** untuk menguasai konsep matematis relasi konsekuensi logis $M(KB) \subseteq M(\alpha)$ melalui contoh pembuktian model checking. Selanjutnya, pelajari cabang operasional **Properti Mutlak Inferensi**, **Kalkulus Logika Proposisi**, dan **Hukum Ekuivalensi dan Inferensi** guna menguasai manipulasi simbolik aturan resolusi. Akhiri pemahaman dengan menelaah cabang **Validitas Keterpenuhan Pembuktian** dan **Batasan Menuju Logika Orde Pertama** untuk memahami keterbatasan representasi waktu/objek proposisi yang mendorong lahirnya First-Order Logic.

---

## **🏷️ Tag & Link Terkait**

- `#kecerdasan-buatan` `#kuliah-ai` `#kom321` `#logical-agents` `#propositional-logic` `#wumpus-world` `#entailment` `#model-checking` `#soundness` `#completeness` `#inference-rules` `#resolution` `#dpll` `#first-order-logic`
- Catatan terkait di dalam vault: [[Kuliah7AI|Kuliah 7: First-Order Logic (Kuliah7AI.md)]], [[AI|Basis Pengetahuan Utama AI (AI.md)]], [[AI#📚 Kuliah 1: Pengenalan Kecerdasan Buatan (Artificial Intelligence)|Kuliah 1: Pengenalan AI]], [[AI#📚 Kuliah 2: Intelligent Agents dan Task Environments|Kuliah 2: Intelligent Agents]], [[AI#📚 Kuliah 3: Penelusuran Tanpa Informasi (Uninformed Search)|Kuliah 3: Uninformed Search]], [[AI#📚 Kuliah 4: Penelusuran Berinformasi (Informed Search)|Kuliah 4: Informed Search]], [[AI#📚 Kuliah 5: Constraint Satisfaction Problems (CSPs)|Kuliah 5: Constraint Satisfaction Problems]], [[Sesi UTS_Analgor|Analisis Algoritme (MK Analisis Algoritme)]], [[K1-K7|Sistem Informasi Manajemen]]
