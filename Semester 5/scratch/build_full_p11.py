# -*- coding: utf-8 -*-
"""
Builder for P11_Jaringan_Bayesian.md
Ensures:
- Raw strings for all LaTeX formulas
- Full frontmatter with aliases
- Complete 3-layer navigation
- 10 images with technical analysis blocks
- 12 clean flashcards (Protokol 02)
- 10 exam-level questions with hidden keys (Protokol 03)
- 3-tier Mermaid flowchart TD concept map (Protokol 04)
"""

import os

target_path = r"C:\Users\adiap\Documents\Obsidian Vault\Semester 5\AI\Materi\P11_Jaringan_Bayesian.md"

def get_part_1():
    return r"""---
title: "Jaringan Bayesian (Bayesian Network): Representasi Pengetahuan Probabilistik, Asumsi Independensi Kondisional, d-Separation, dan Inferensi Causal-Diagnostic"
course: "Kecerdasan Buatan"
meeting: "P11"
aliases:
  - "P10_Jaringan_Bayesian"
  - "P11_Bayesian_Network"
  - "Bayesian Network"
  - "Jaringan Bayesian"
tags:
  - course/kecerdasan-buatan
  - type/lecture-notes
  - semester-5
date_created: 2026-11-11
---

# P11: Jaringan Bayesian (Bayesian Network): Representasi Pengetahuan Probabilistik, Asumsi Independensi Kondisional, d-Separation, dan Algoritma Inferensi

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P9_Pengklasifikasi_Naive_Bayes|P9: Pengklasifikasi Naïve Bayes]] | 🏠 **Index Matkul:** [[AI|Halaman Utama Kecerdasan Buatan]] | ➡️ **Selanjutnya:** [[P12_Kecerdasan_Buatan|P12: Pertemuan Selanjutnya]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 11 (P11) ini menyajikan eksplorasi teoritis dan praktis yang mendalam mengenai **Jaringan Bayesian (*Bayesian Networks*)**, sebuah pilar fundamental dalam rumpun **Model Grafis Probabilistik (*Probabilistic Graphical Models - PGM*)** untuk merepresentasikan pengetahuan dan melakukan penalaran di bawah kondisi ketidakpastian (*reasoning under uncertainty*). Materi ini merujuk secara komprehensif pada silabus perkuliahan *Bayesian Network* oleh Dr. Yeni Herdiyeni (Departemen Ilmu Komputer FMIPA IPB University), teks kanonikal *Stuart Russell & Peter Norvig (Artificial Intelligence: A Modern Approach, 4th Edition, Chapter 14)*, serta literatur rujukan klasik *Eugene Charniak (Bayesian Networks without Tears, 1991)* dan *Judea Pearl (Probabilistic Reasoning in Intelligent Systems, 1988)*.
>
> Pembahasan dibuka dengan meninjau kembali keterbatasan inheren algoritma **Pengklasifikasi Naïve Bayes** yang mengasumsikan seluruh atribut prediktor saling bebas secara bersyarat jika label kelas diberikan. Dalam realitas empiris, asumsi kemandirian naif tersebut hampir selalu dilanggar akibat adanya interaksi kompleks, relasi sebab-akibat bertingkat, dan korelasi laten antarvariabel. Jaringan Bayesian hadir sebagai generalisasi elegan yang mengatasi kelemahan ini dengan memanfaatkan struktur graf berarah tanpa siklus (**Directed Acyclic Graph - DAG**). Simpul (*nodes*) merepresentasikan peubah acak (*random variables*), sedangkan busur berarah (*directed edges*) merepresentasikan ketergantungan kondisional langsung atau pengaruh kausal. Bersama dengan himpunan **Tabel Probabilitas Bersyarat (*Conditional Probability Tables - CPT*)** pada setiap simpul, Jaringan Bayesian memfaktorisasi distribusi probabilitas gabungan penuh (*full joint probability distribution*) menjadi perkalian probabilitas lokal yang kompak:
> $$P(X_1, X_2, \dots, X_n) = \prod_{i=1}^n P(X_i \mid \text{Parents}(X_i))$$
> Formulasi ini mereduksi kebutuhan ruang parameter secara dramatis dari kompleksitas eksponensial $O(2^n)$ menjadi $O(n \cdot 2^k)$, di mana $k$ adalah derajat masuk maksimum simpul orang tua.
>
> Modul ini membedah secara matematis **Tiga Tipologi Dasar Sambungan Graf Tiga Simpul** (*Linear/Cascade*, *Diverging/Common Cause*, dan *Converging/Collider*), mengelusidasi kriteria kemandirian terarah (**d-Separation**) serta struktur proteksi lokal **Markov Blanket**. Sorotan analitis khusus diberikan pada fenomena kontraintuitif **Explaining Away** pada struktur *V-structure / Collider*, di mana dua penyebab independen menjadi saling bergantung secara kondisional ketika efek bersamanya diobservasi. Selanjutnya, dikaji **Empat Kuadran Inferensi Probabilistik**: *Diagnostic* (penalaran induktif *bottom-up*), *Causal/Predictive* (penalaran deduktif *top-down*), *Intercausal* (penalaran horizontal antarpengaruh), dan *Mixed/Combined*. 
>
> Teori-teori ini diuji melalui tiga studi kasus representatif yang dihitung secara analitis langkah demi langkah: (1) **Model Anjing Charniak (*Charniak Dog Problem*)**, menuntaskan teka-teki inferensi diagnostik $P(fo \mid do)$ secara eksak ($0.3414$) serta membandingkannya dengan simulasi penolakan (*rejection sampling*); (2) **Jaringan Diagnosa Medis Kanker** (7 variabel, menelaah eliminasi hipotesis toksin oleh bukti merokok); dan (3) **Model Cuaca Sprinkler, Rain, Wet Grass, & Cloudy** (membuktikan lonjakan dan kejatuhan keyakinan sprinkler akibat hujan hingga kalkulasi ekspansi marginal $P(W \mid C) = 0.760$). Modul ditutup dengan telaah komparasi algoritma inferensi eksak (*Variable Elimination*) versus pendekatan (*Likelihood Weighting, MCMC/Gibbs Sampling*), bank 12 kartu flashcard *Spaced Repetition*, 10 latihan soal evaluasi ujian berbobot tinggi beserta kunci tersembunyi, dan sintesis peta konsep holistik berbasis Mermaid.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes|1. Fondasi Paradigma Probabilistik & Keterbatasan Naïve Bayes]]
>   - [[#1.1 Transisi dari Logika Simbolik ke Penalaran di Bawah Ketidakpastian (Reasoning under Uncertainty)|1.1 Transisi dari Logika Simbolik ke Penalaran di Bawah Ketidakpastian]]
>   - [[#1.2 Tinjauan Ulang Teorema Bayes & Pengklasifikasi Naïve Bayes|1.2 Tinjauan Ulang Teorema Bayes & Pengklasifikasi Naïve Bayes]]
>   - [[#1.3 Asumsi Naïf dan Keterbatasan Korelasi Antar-Fitur di Dunia Nyata|1.3 Asumsi Naïf dan Keterbatasan Korelasi Antar-Fitur di Dunia Nyata]]
>   - [[#1.4 Komparasi Arsitektural: Naïve Bayes vs Bayesian Network|1.4 Komparasi Arsitektural: Naïve Bayes vs Bayesian Network]]
>   - [[#1.5 Taksonomi Domain Aplikasi Bayesian Network dalam Rekayasa AI Modern|1.5 Taksonomi Domain Aplikasi Bayesian Network]]
> - [[#2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian|2. Definisi Formal, Semantik, & Representasi Pengetahuan Jaringan Bayesian]]
>   - [[#2.1 Definisi Matematis Bayesian Network sebagai Probabilistic Graphical Model (PGM)|2.1 Definisi Matematis Bayesian Network sebagai PGM]]
>   - [[#2.2 Struktur Kualitatif (DAG) dan Kuantitatif (Tabel Probabilitas Bersyarat / CPT)|2.2 Struktur Kualitatif (DAG) dan Kuantitatif (CPT)]]
>   - [[#2.3 Dua Sudut Pandang Semantik: Interpretasi Kausal vs Interpretasi Probabilistik|2.3 Dua Sudut Pandang Semantik: Interpretasi Kausal vs Probabilistik]]
>   - [[#2.4 Teorema Faktorisasi Distribusi Gabungan Penuh (Chain Rule of Bayesian Network)|2.4 Teorema Faktorisasi Distribusi Gabungan Penuh]]
>   - [[#2.5 Efisiensi Reduksi Parameter: Dari Kompleksitas Eksponensial O(2^n) Menjadi Linier O(n · 2^k)|2.5 Efisiensi Reduksi Parameter]]
> - [[#3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation|3. Asumsi Independensi Kondisional, Topologi Koneksi, & d-Separation]]
>   - [[#3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul (Linear, Converging, Diverging)|3.1 Tiga Tipe Dasar Koneksi Graf 3 Simpul]]
>   - [[#3.2 Koneksi Linier (Serial / Causal Chain) & Kondisi Independensi|3.2 Koneksi Linier (Serial / Causal Chain)]]
>   - [[#3.3 Koneksi Divergen (Common Cause / Fork) & Hubungan dengan Naïve Bayes|3.3 Koneksi Divergen (Common Cause / Fork)]]
>   - [[#3.4 Koneksi Konvergen (V-Structure / Collider) & Fenomena Kritis Explaining Away|3.4 Koneksi Konvergen (V-Structure / Collider) & Explaining Away]]
>   - [[#3.5 Prinsip Formal d-Separation (Directed Separation) & Teorema Markov Blanket|3.5 Prinsip Formal d-Separation & Markov Blanket]]
> - [[#4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network|4. Empat Tipologi Inferensi Probabilistik dalam Bayesian Network]]
>   - [[#4.1 Taksonomi Kuadran Inferensi: Arah Aliran Bukti (Evidence) vs Kueri (Query)|4.1 Taksonomi Kuadran Inferensi]]
>   - [[#4.2 Inferensi Diagnostik (Diagnostic / Bottom-Up Reasoning)|4.2 Inferensi Diagnostik (Bottom-Up)]]
>   - [[#4.3 Inferensi Kausal / Prediktif (Causal / Top-Down Reasoning)|4.3 Inferensi Kausal / Prediktif (Top-Down)]]
>   - [[#4.4 Inferensi Antarkausal (Intercausal Inference / Explaining Away)|4.4 Inferensi Antarkausal (Explaining Away)]]
>   - [[#4.5 Inferensi Campuran (Mixed / Combined Reasoning)|4.5 Inferensi Campuran (Combined)]]
> - [[#5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem|5. Studi Kasus Komprehensif 1: Model Charniak Dog Problem]]
>   - [[#5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak|5.1 Spesifikasi Variabel dan Topologi Jaringan Charniak]]
>   - [[#5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap & Notasi V_1 hingga V_5|5.2 Tabel Probabilitas Bersyarat (CPT) Lengkap]]
>   - [[#5.3 Perhitungan Probabilitas Marjinal: P(lo), P(do), dan P(hb)|5.3 Perhitungan Probabilitas Marjinal]]
>   - [[#5.4 Evaluasi Inferensi Diagnostik: Membedah Pertanyaan "Apakah Benar Jawabannya 0.34?"|5.4 Evaluasi Inferensi Diagnostik P(fo | do)]]
>   - [[#5.5 Evaluasi Inferensi Kausal: P(do | fo) dan P(do | bp)|5.5 Evaluasi Inferensi Kausal]]
> - [[#6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker|6. Studi Kasus Komprehensif 2: Sistem Diagnosa Medis Kanker]]
>   - [[#6.1 Topologi Jaringan Medis 7 Variabel|6.1 Topologi Jaringan Medis 7 Variabel]]
>   - [[#6.2 Analisis Independensi Marjinal vs Kondisional (Age ⊥ Gender, SC ⊥ L | Cancer)|6.2 Analisis Independensi Marjinal vs Kondisional]]
>   - [[#6.3 Eksplanasi Fenomena Explaining Away pada Kanker: Riwayat Merokok Mereduksi Hipotesis Toksin|6.3 Eksplanasi Fenomena Explaining Away pada Kanker]]
>   - [[#6.4 Penurunan Rumus Faktorisasi Probabilitas Gabungan Penuh 7 Variabel|6.4 Penurunan Rumus Faktorisasi 7 Variabel]]
>   - [[#6.5 Simulasi Inferensi Prediktif dan Inferensi Gabungan|6.5 Simulasi Inferensi Prediktif & Gabungan]]
> - [[#7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy|7. Studi Kasus Praktikum & Latihan: Model Sprinkler, Rain, Wet Grass, & Cloudy]]
>   - [[#7.1 Model Dua Simpul: Rain -> Wet grass dan Inferensi Diagnostik|7.1 Model Dua Simpul: Rain -> Wet grass]]
>   - [[#7.2 Model Tiga Simpul (V-Structure): Sprinkler -> Wet grass <- Rain|7.2 Model Tiga Simpul: Sprinkler & Rain]]
>   - [[#7.3 Perhitungan Kuantitatif P(W | S), P(S | W), dan Pembuktian Explaining Away P(S | R, W)|7.3 Perhitungan P(W | S), P(S | W), & Explaining Away]]
>   - [[#7.4 Model Empat Simpul Diperluas: Integrasi Simpul Cloudy|7.4 Model Empat Simpul Diperluas (Cloudy)]]
>   - [[#7.5 Penurunan Matematis Eksak Peluang Rumput Basah Diberikan Kondisi Berawan P(W | C)|7.5 Penurunan Matematis Eksak P(W | C)]]
> - [[#8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)|8. Algoritma Inferensi Komputasional: Eksak vs Pendekatan (Sampling)]]
>   - [[#8.1 Kompleksitas Inferensi Eksak: Enumerasi dan Kelemahan Skalabilitas NP-Hard|8.1 Kompleksitas Inferensi Eksak: Enumerasi]]
>   - [[#8.2 Algoritma Eliminasi Variabel (Variable Elimination)|8.2 Algoritma Eliminasi Variabel]]
>   - [[#8.3 Inferensi Pendekatan Berbasis Simulasi Stokastik: Prior Sampling & Rejection Sampling|8.3 Simulasi Stokastik: Prior & Rejection Sampling]]
>   - [[#8.4 Likelihood Weighting & Markov Chain Monte Carlo (MCMC / Gibbs Sampling)|8.4 Likelihood Weighting & MCMC]]
>   - [[#8.5 Panduan Praktis Pemilihan Algoritma Inferensi untuk Sistem Cerdas|8.5 Panduan Praktis Pemilihan Algoritma Inferensi]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---
"""

print("Part 1 defined.")
