---
title: "Keamanan dan Proteksi (Security and Protection)"
course: "Sistem Operasi"
meeting: "K13"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-12-16
---

# K13: Keamanan dan Proteksi (Security and Protection)

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_File_System_Implementation|K12: File System Implementation]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K14_Virtual_Machine|K14: Virtualization]]

> [!abstract] Ringkasan Eksekutif
> Catatan ini memadatkan materi **Pertemuan 13: Security and Protection** sesuai **Kisi-Kisi UAS KOM1313**. Pembahasan berfokus pada kompetensi yang diuji: (1) kategori pelanggaran keamanan, metode serangan, *social engineering/phishing*, dan **model keamanan empat lapis**; (2) analisis kode, log, dan skenario **ancaman program dan jaringan** (*Trojan horse, buffer overflow, code injection, ransomware, DoS/DDoS, port scanning*); (3) **kriptografi simetris & asimetris**, fungsi *hash*, *salt*, **penentuan kunci pada enkripsi vs tanda tangan digital**, sertifikat digital, serta serangan *man-in-the-middle*; dan (4) pemilihan **pertahanan yang tepat** termasuk **autentikasi dua/multi-faktor (2FA/MFA)**, IDS, dan *firewall* dengan DMZ.

**Sumber materi:** [[K13 - Keamanan & Proteksi.pdf|Slide K13 - Keamanan & Proteksi]] (Silberschatz *Operating System Concepts* 10th Ed., Ch. 16) & [[staff_69826_Kisi_kisi_UAS_KOM1313_Sistem_Operasi_f30d61a2-1897-42ee-b81c-5d8dcd298acb.pdf|Kisi-kisi UAS KOM1313]].

## Daftar Isi & Navigasi Cepat Bab

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Pelanggaran Keamanan, Model Empat Lapis, dan Rekayasa Sosial|1. Pelanggaran Keamanan, Model Empat Lapis, dan Rekayasa Sosial]]
>   - [[#1.1 Kategori Pelanggaran Keamanan & Metode Serangan|1.1 Kategori Pelanggaran Keamanan & Metode Serangan]]
>   - [[#1.2 Model Keamanan Empat Lapis (Four-Layered Model)|1.2 Model Keamanan Empat Lapis (Four-Layered Model)]]
>   - [[#1.3 Ancaman Faktor Manusia: Social Engineering & Phishing|1.3 Ancaman Faktor Manusia: Social Engineering & Phishing]]
> - [[#2. Ancaman Program dan Ancaman Jaringan (Analisis Kode & Skenario)|2. Ancaman Program dan Ancaman Jaringan (Analisis Kode & Skenario)]]
>   - [[#2.1 Trojan Horse dan Ransomware|2.1 Trojan Horse dan Ransomware]]
>   - [[#2.2 Buffer Overflow dan Code Injection (Analisis Potongan Kode C)|2.2 Buffer Overflow dan Code Injection (Analisis Potongan Kode C)]]
>   - [[#2.3 Denial of Service (DoS/DDoS) dan Port Scanning|2.3 Denial of Service (DoS/DDoS) dan Port Scanning]]
> - [[#3. Kriptografi, Hash, Tanda Tangan Digital, Sertifikat, dan MITM|3. Kriptografi, Hash, Tanda Tangan Digital, Sertifikat, dan MITM]]
>   - [[#3.1 Kriptografi Simetris vs Asimetris (RSA)|3.1 Kriptografi Simetris vs Asimetris (RSA)]]
>   - [[#3.2 Fungsi Hash, MAC, dan Salt pada Kata Sandi|3.2 Fungsi Hash, MAC, dan Salt pada Kata Sandi]]
>   - [[#3.3 Tanda Tangan Digital, Aturan Pemilihan Kunci, Sertifikat, dan MITM|3.3 Tanda Tangan Digital, Aturan Pemilihan Kunci, Sertifikat, dan MITM]]
> - [[#4. Autentikasi Dua Faktor (2FA) dan Pemilihan Pertahanan Berlapis|4. Autentikasi Dua Faktor (2FA) dan Pemilihan Pertahanan Berlapis]]
>   - [[#4.1 Autentikasi Pengguna dan Autentikasi Dua/Multi-Faktor (2FA/MFA)|4.1 Autentikasi Pengguna dan Autentikasi Dua/Multi-Faktor (2FA/MFA)]]
>   - [[#4.2 Defense in Depth, IDS, dan Firewall (Matriks Pemilihan Pertahanan)|4.2 Defense in Depth, IDS, dan Firewall (Matriks Pemilihan Pertahanan)]]
> - [[#Latihan Soal Evaluasi Bab|Latihan Soal Evaluasi Bab]]
> - [[#Peta Konsep Holistik|Peta Konsep Holistik]]

---

## 1. Pelanggaran Keamanan, Model Empat Lapis, dan Rekayasa Sosial

> [!note] 🎯 Fokus Kisi-Kisi
> Mengklasifikasikan **kategori pelanggaran keamanan** dan **metode serangan** pada skenario kasus, memetakan serangan/kontrol pada **model keamanan empat lapis**, serta mengenali serangan **social engineering** dan **phishing**.

### 1.1 Kategori Pelanggaran Keamanan & Metode Serangan

Keamanan sistem tercapai bila sumber daya dipakai sesuai peruntukannya pada seluruh kondisi (secara teoretis mustahil mutlak, sehingga tujuannya menaikkan biaya/usaha penyerang agar tidak sebanding).

| Kategori Pelanggaran | Inti Pelanggaran | Contoh Nyata |
| :--- | :--- | :--- |
| **Breach of Confidentiality** | Pembacaan data secara tidak sah (*unauthorized reading*). | Pencurian basis data gaji atau mengintip berkas rahasia. |
| **Breach of Integrity** | Pengubahan data secara tidak sah (*unauthorized modification*). | Mengubah nilai transaksi transfer atau isi konfigurasi sistem. |
| **Breach of Availability** | Penghancuran data atau sumber daya sehingga tidak bisa diakses (*unauthorized destruction*). | Menghapus partisi disk atau mengunci berkas dengan *ransomware*. |
| **Theft of Service** | Penggunaan sumber daya komputasi oleh pihak tak berwenang (*unauthorized use*). | Menumpang server perusahaan untuk menambang kripto atau mengirim *spam*. |
| **Denial of Service (DoS)** | Pencegahan penggunaan sistem secara sah oleh pengguna sebenarnya (*prevention of legitimate use*). | Membanjiri *web server* dengan ribuan koneksi palsu (*SYN flood*). |

- **Lima Metode Serangan Utama (*Security Violation Methods*):**

![[so-k13-security-attacks-03.png]]

  1. **Masquerading (*Breach Authentication*):** Penyerang menyamar menjadi pengguna sah (memakai akun/identitas palsu) untuk mengakses atau menaikkan hak istimewa.
  2. **Replay Attack:** Menangkap transmisi sah lalu mengirimkannya ulang (apa adanya atau dimodifikasi) untuk mengelabui autentikasi/transaksi.
  3. **Man-in-the-Middle (MITM):** Penyerang menyusup di tengah jalur komunikasi, menyamar sebagai pengirim di mata penerima dan sebagai penerima di mata pengirim.
  4. **Session Hijacking:** Membajak sesi komunikasi yang **sudah terautentikasi** (misalnya mencuri *Session ID* yang valid via *cookies*) untuk melewati proses login ulang tanpa perlu memecahkan kata sandi.
  5. **Privilege Escalation:** Mendapatkan hak akses lebih tinggi daripada hak yang seharusnya diberikan (misal pengguna biasa memperoleh akses `root`/administrator).

### 1.2 Model Keamanan Empat Lapis (Four-Layered Model)

Keamanan sistem harus ditegakkan serentak pada keempat lapisan berikut karena **kekuatan sistem hanya sekuat mata rantai terlemahnya** (*weakest link*):

![[so-k13-four-layer-security-01.png]]

- **Pemetaan Serangan & Pencegahan per Lapisan (dari atas ke bawah):**
  - **Application Layer:** Rentan *logic bugs, design flaws, code injections* $\implies$ dicegah lewat *sandboxing*, validasi input, dan pembatasan perangkat lunak.
  - **Operating System Layer:** Rentan *insecure defaults* dan kerentanan platform $\implies$ dicegah dengan *patching*, konfigurasi ulang aman (*hardening*), serta mekanisme proteksi (*least privilege*).
  - **Network Layer:** Rentan *sniffing, spoofing, masquerading*, DoS $\implies$ dicegah dengan **enkripsi, autentikasi, dan penyaringan lalu lintas (*firewall*)**.
  - **Physical Layer:** Rentan akses konsol fisik langsung atau pencurian perangkat keras $\implies$ dicegah dengan penjagaan fisik, ruang terkunci (*vaults*), dan **enkripsi penuh perangkat penyimpanan**.

### 1.3 Ancaman Faktor Manusia: Social Engineering & Phishing

- **Social Engineering:** Manipulasi psikologis terhadap pengguna agar membocorkan informasi rahasia, menyerahkan kata sandi, atau mengeksekusi tindakan berbahaya tanpa perlu membobol celah teknis sistem.
- **Phishing:** Bentuk *social engineering* yang menyamar sebagai komunikasi resmi tepercaya (surel, pesan, atau situs palsu) lengkap dengan lampiran berbahaya atau tautan login tiruan untuk mencuri kredensial atau menyisipkan *malware*.
- **Mitigasi utama:** Edukasi keamanan (verifikasi keaslian pengirim melalui jalur terpisah seperti telepon resmi sebelum klik tautan/lampiran), **tidak berbagi kata sandi**, serta penerapan **autentikasi dua faktor (2FA)** agar kebocoran kata sandi tidak langsung memberi akses penuh.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#2. Ancaman Program dan Ancaman Jaringan (Analisis Kode & Skenario)|➡️ Lanjut ke Subbab 2: Ancaman Program & Jaringan]]

---

## 2. Ancaman Program dan Ancaman Jaringan (Analisis Kode & Skenario)

> [!note] 🎯 Fokus Kisi-Kisi
> **Menganalisis potongan kode, log, atau skenario serangan** yang melibatkan **Trojan horse, buffer overflow, code injection, ransomware, denial of service (DoS/DDoS), dan port scanning**, serta menentukan mitigasi tepatnya.

### 2.1 Trojan Horse dan Ransomware

- **Trojan Horse:** Segmen kode atau program yang tampak sah dan bermanfaat, namun secara diam-diam (*clandestine*) menyalahgunakan lingkungan eksekusinya dengan hak akses pengguna yang menjalankannya—melanggar **Principle of Least Privilege**. Variannya mencakup *spyware*, *keystroke logger*, serta sering meninggalkan **Remote Access Tool (RAT)** atau **trap door** (*backdoor*) untuk akses berulang. *(Catatan pembeda ringkas: **Virus** menyisipkan diri ke program sah dan butuh inang untuk bereplikasi; **Worm** adalah program mandiri yang menggandakan diri aktif menyebar lewat jaringan).*
- **Ransomware:** *Malware* (sering masuk lewat *Trojan horse* atau lampiran *phishing*) yang **mengenkripsi data penting korban** sehingga sistem tidak bisa menggunakannya (**breach of availability**), lalu menuntut tebusan untuk memberikan kunci dekripsi. Pertahanan kuncinya adalah **pencadangan (*backup*) luring/*immutable*** yang terisolasi dan pembaruan *patch* rutin.

### 2.2 Buffer Overflow dan Code Injection (Analisis Potongan Kode C)

Serangan **code injection** terjadi bukan karena program sistem berniat jahat, melainkan karena memiliki *bug* memori (umum pada bahasa level rendah seperti C/C++ dengan akses *pointer* langsung) yang memungkinkan masukan eksternal meluap (**buffer overflow**) dan dieksekusi sebagai instruksi.

- **Contoh Potongan Kode Rentan (Slide 11):**
  ```c
  #include <stdio.h>
  #define BUFFER_SIZE 256
  int main(int argc, char *argv[]) {
      char buffer[BUFFER_SIZE];
      if (argc < 2)
          return -1;
      else {
          strcpy(buffer, argv[1]); /* RENTAN: menyalin input tanpa batas panjang */
          return 0;
      }
  }
  ```
- **Mengapa kode di atas rentan & bagaimana mekanisme *code injection*-nya:**

![[so-k13-code-injection-02.png]]

  1. Fungsi `strcpy(buffer, argv[1])` tidak memeriksa apakah panjang argumen `argv[1]` melebihi `256` byte.
  2. Kelebihan byte meluber ke bawah (*stack* memori) dan dapat menghasilkan tiga skenario bertingkat: (a) menimpa *padding* (*unnoticed*), (b) menimpa variabel lain (*logic subversion* / *program crash* DoS), atau (c) menyisipkan kode mesin (*shellcode*) dan **menimpa return address** agar fungsi melompat mengeksekusi kode penyerang (*trampoline*) dengan hak akses pemilik proses.
  3. **Pertahanan tepat:** Ganti fungsi tak aman dengan fungsi berbatas panjang (`strncpy`, `snprintf`) + **bounds checking**, *code review*, **non-executable stack (DEP/NX)**, serta **ASLR** (*Address Space Layout Randomization*).

### 2.3 Denial of Service (DoS/DDoS) dan Port Scanning

- **Denial of Service (DoS) & Distributed DoS (DDoS):**
  - Bertujuan **membanjiri atau menguras sumber daya komputer target** (CPU, memori, tabel koneksi setengah terbuka saat **TCP SYN handshake**, atau *bandwidth*) hingga pengguna sah tidak dapat dilayani.
  - **DDoS** melancarkan banjir trafik secara serempak dari ribuan mesin kompromi (**botnet / zombie**) sehingga jauh lebih sulit dibedakan dari lonjakan pengguna sah dan sulit diblokir berdasarkan satu alamat IP. *(DoS juga bisa terjadi tak sengaja, misalnya skrip `fork()` yang salah membuat *fork bomb*).*
- **Port Scanning:**
  - Teknik pemindaian otomatis untuk mencoba terhubung ke rentang nomor **port** pada satu atau banyak alamat IP guna mendeteksi layanan (*service protocol*), sistem operasi, serta versi perangkat lunak yang terbuka (mis. memakai `nmap` atau pemindai kerentanan seperti `nessus`).
  - Sering dijalankan dari sistem *zombie* untuk menyamarkan jejak penyerang; bersifat **dual-use** (dipakai administrator untuk audit celah maupun penyerang sebagai fase pengintaian/*reconnaissance*).
  - **Jejak log khas:** Banyak percobaan koneksi (`SYN` atau gagal autentikasi) dari satu atau beberapa IP eksternal ke puluhan/ratusan *port* berurutan atau port layanan sensitif (`22, 23, 80, 443, 3389`) dalam hitungan detik.

> [!warning] Jebakan Ujian
> - Jika soal menampilkan potongan kode C dengan `strcpy`, `gets`, atau `sprintf` tanpa batas ukuran buffer: jawabannya hampir pasti **buffer overflow / code injection** (kategori *application layer*), bukan *SQL injection* ataupun *Trojan horse*.
> - **Port scanning** bukan serangan pelumpuhan sistem langsung (itu DoS), melainkan **tahap pengintaian** memetakan port & layanan terbuka agar penyerang tahu celah mana yang bisa dieksploitasi.

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#3. Kriptografi, Hash, Tanda Tangan Digital, Sertifikat, dan MITM|➡️ Lanjut ke Subbab 3: Kriptografi, Hash, Digital Signature & MITM]]

---

## 3. Kriptografi, Hash, Tanda Tangan Digital, Sertifikat, dan MITM

> [!note] 🎯 Fokus Kisi-Kisi
> Membedakan **kriptografi simetris vs asimetris**, memahami sifat **fungsi hash** dan tujuan **salt**, **menentukan kunci mana yang dipakai pada enkripsi vs tanda tangan digital**, serta menjelaskan peran **sertifikat digital** dalam menggagalkan serangan **man-in-the-middle (MITM)**.

### 3.1 Kriptografi Simetris vs Asimetris (RSA)

Kriptografi membatasi siapa saja yang dapat membaca pesan (**enkripsi**) atau membuktikan siapa pengirim sah sekaligus menjaga keutuhan pesan (**autentikasi**).

![[so-k13-secure-comm-04.png]]

| Aspek | Kriptografi Simetris | Kriptografi Asimetris (*Public-Key* / RSA) |
| :--- | :--- | :--- |
| **Jumlah & Jenis Kunci** | **1 kunci rahasia bersama ($k$)** untuk enkripsi sekaligus dekripsi ($D_k(E_k(m)) = m$). | **Sepasang kunci ($k_e, k_d$):** **Kunci publik ($k_e$)** disebar terbuka; **kunci privat ($k_d$)** dijaga rahasia pemilik. |
| **Algoritme Khas** | **AES** (128/192/256-bit block, standar aman modern), **Triple-DES** (pengganti DES), **RC4** (*stream cipher*, rentan). | **RSA** (berbasis sulitnya memfaktorkan perkalian dua bilangan prima raksasa $N = p \cdot q$). |
| **Kecepatan & Peran** | **Sangat cepat** (transformasi bit) $\implies$ dipakai untuk **enkripsi data massal (*bulk data*)** dan sesi aktif (mis. sesi TLS setelah pertukaran kunci). | **Jauh lebih lambat** (komputasi eksponensiasi modular) $\implies$ dipakai untuk **pertukaran kunci sesi**, autentikasi awal, dan **tanda tangan digital**. |
| **Tantangan Utama** | **Key distribution:** mengirim kunci rahasia $k$ secara aman (*out-of-band*) ke pihak lain tanpa disadap. | **Verifikasi kepemilikan kunci publik:** tanpa sertifikat/CA, rawan penyisipan kunci palsu oleh **MITM**. |

![[so-k13-rsa-encryption-05.png]]

- **Contoh Terverifikasi Enkripsi RSA (Slide 32):**
  - Pilih dua prima $p = 7, q = 13 \implies N = 7 \times 13 = 91$, $(p-1)(q-1) = 72$.
  - Kunci publik $k_e = 5$ (relatif prima terhadap $72$), kunci privat $k_d = 29$ karena $(5 \times 29) \bmod 72 = 145 \bmod 72 = 1$.
  - **Pengirim** mengenkripsi pesan $m = 69$ memakai **kunci publik penerima $(5, 91)$**: $c = 69^5 \bmod 91 = 62$.
  - **Penerima** mendekripsi *ciphertext* $c = 62$ memakai **kunci privatnya sendiri $(29, 91)$**: $m = 62^{29} \bmod 91 = 69$.

### 3.2 Fungsi Hash, MAC, dan Salt pada Kata Sandi

- **Fungsi *Hash* Kriptografis ($H$):** Menghasilkan *message digest* berukuran tetap dan kecil dari pesan $m$ berpanjang sembarang (contoh: MD5 128-bit, SHA-1 160-bit, keluarga SHA-2/SHA-256).
  - Syarat wajib: **one-way** (sulit dibalik) dan **collision resistant** (secara komputasi mustahil mencari $m' \neq m$ dengan $H(m) = H(m')$). Pemantauan integritas berkas sistem seperti **Tripwire** juga menghitung *hash* berkas penting secara berkala untuk mendeteksi modifikasi tak sah (*breach of integrity*, mis. pemasangan *rootkit* atau *Trojan*).
  - **Kelemahan *hash* polos sebagai autentikator:** Siapa saja tahu fungsi $H$; penyerang bisa mengubah $m \to m'$ lalu menghitung ulang $H(m')$ tanpa ketahuan! Oleh sebab itu, *hash* perlu digabungkan dengan kunci rahasia menjadi **MAC (*Message Authentication Code*)** (simetris) atau ditandatangani secara asimetris (**tanda tangan digital**).
- **Penyimpanan Kata Sandi & Peran *Salt*:**
  - OS modern (mis. UNIX `/etc/shadow` yang hanya dapat dibaca `superuser`) **tidak pernah menyimpan kata sandi mentah** dan **tidak mendekripsi** saat login—OS cukup melakukan *hash* atas input login lalu mencocokkannya dengan *hash* tersimpan.
  - **Mengapa perlu *Salt*?** Jika dua pengguna memakai kata sandi yang sama persis (`"rahasia123"`), *hash* polos keduanya akan identik sehingga rentan terhadap serangan **rainbow table** atau pencocokan kamus massal. Dengan menambahkan string acak unik (**salt**) sebelum di-*hash* (`Hash(password + salt)`), kata sandi identik tetap menghasilkan **nilai *hash* yang berbeda sama sekali**, memaksa penyerang menebak tiap akun satu per satu.

### 3.3 Tanda Tangan Digital, Aturan Pemilihan Kunci, Sertifikat, dan MITM

Aturan paling sering diuji pada UAS adalah **pembalikan peran kunci** antara **enkripsi asimetris** dan **tanda tangan digital (*digital signature*)**:

| Tujuan Komunikasi (A $\to$ B) | Kunci yang Dipakai **Pengirim (A)** | Kunci yang Dipakai **Penerima (B)** | Sifat yang Dijamin |
| :--- | :--- | :--- | :--- |
| **Enkripsi (Kerahasiaan)** | **Kunci PUBLIK milik Penerima (B)** | **Kunci PRIVAT milik Penerima (B)** | Hanya **B** yang bisa membaca pesan. |
| **Tanda Tangan Digital (Autentikasi & Integritas)** | **Kunci PRIVAT milik Pengirim (A)** ($k_s$) | **Kunci PUBLIK milik Pengirim (A)** ($k_v$) | Bukti pesan asli dari **A** (*non-repudiation*) dan **tidak dimodifikasi** ($V_{k_v}(m, a) \implies a^{k_v} \bmod N = H(m)$). |

- **Cara Kerja Tanda Tangan Digital (*Digital Signature*):**
  1. Pengirim A menghitung *hash* pesan $H(m)$, lalu membubuhkan tanda tangan dengan **kunci privat A ($k_s$)**: $a = S_{k_s}(m) = H(m)^{k_s} \bmod N$. *(Contoh RSA dengan $(k_e=5, k_d=29, N=91)$ dan $H(m)=14$: tanda tangan $a = 14^{29} \bmod 91 = 14$, dan penerima memverifikasi $14^{5} \bmod 91 = 14 = H(m)$).*
  2. Siapa pun (termasuk B) dapat memverifikasi keaslian dan integritas $m$ memakai **kunci publik A ($k_v$)**; karena hanya A yang memegang $k_s$, A tidak dapat menyangkal pernah menandatanganinya (**non-repudiation**).

- **Serangan Man-in-the-Middle (MITM) & Peran Sertifikat Digital:**

![[so-k13-mitm-attack-06.png]]

  - **Skenario MITM pada Kriptografi Asimetris:** Saat Penerima menyebarkan kunci publik aslinya ($k_e$) lewat jaringan tak aman, Penyerang mencegatnya dan mengirimkan **kunci publik palsu milik penyerang ($k_{\text{bad}}$)** ke Pengirim. Pengirim mengenkripsi pesan memakai $k_{\text{bad}}$; Penyerang mendekripsinya dengan $k_{\text{bad}}$-privat, membaca/mengubah pesan, lalu mengenkripsi ulang memakai $k_e$ asli milik Penerima agar tidak ketahuan!
  - **Solusi — Sertifikat Digital (*Digital Certificate*) & Certificate Authority (CA):** Sertifikat digital membungkus identitas pemilik + kunci publiknya lalu **ditandatangani secara digital oleh pihak tepercaya (*Certificate Authority / CA*)** menggunakan kunci privat CA tersebut. Browser/OS sudah menyimpan kunci publik resmi berbagai CA tepercaya secara bawaan, sehingga dapat langsung memverifikasi bahwa suatu kunci publik benar-benar milik server tujuan—menggagalkan pemalsuan kunci oleh MITM (seperti pada protokol **TLS/HTTPS**, yang selanjutnya menegosiasikan *session key* simetris yang cepat).

> [!warning] Jebakan Ujian
> - **Jangan tertukar arah pemilik kunci!**
>   - **Enkripsi asimetris** pakai pasangan kunci milik **PENERIMA** (**Publik penerima** untuk enkripsi, **Privat penerima** untuk dekripsi).
>   - **Tanda tangan digital** pakai pasangan kunci milik **PENGIRIM** (**Privat pengirim** untuk menandatangani, **Publik pengirim** untuk memverifikasi).
> - Jika seseorang ingin mengirim pesan yang **rahasia sekaligus terautentikasi** dari Alice ke Bob: Alice **menandatangani *hash* pesan dengan kunci PRIVAT Alice**, lalu **mengenkripsi hasilnya dengan kunci PUBLIK Bob** (atau kunci sesi simetris).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#4. Autentikasi Dua Faktor (2FA) dan Pemilihan Pertahanan Berlapis|➡️ Lanjut ke Subbab 4: 2FA & Pertahanan Berlapis]]

---

## 4. Autentikasi Dua Faktor (2FA) dan Pemilihan Pertahanan Berlapis

> [!note] 🎯 Fokus Kisi-Kisi
> Menjelaskan konsep **autentikasi dua/multi-faktor (2FA/MFA)** dan **memilih pertahanan yang tepat** berdasarkan analisis skenario serangan (*defense in depth, firewall, DMZ, IDS*).

### 4.1 Autentikasi Pengguna dan Autentikasi Dua/Multi-Faktor (2FA/MFA)

Sistem proteksi dan ACL OS bergantung pada kebenaran identitas pengguna (*user ID*). Karena kata sandi tunggal rentan terhadap *sniffing*, *shoulder surfing*, *keystroke logger*, dan *phishing*, sistem kritis menerapkan **autentikasi dua atau multi-faktor (2FA/MFA)** yang menggabungkan minimal **dua kategori faktor independen**:

1. **Something you know (sesuatu yang diketahui):** Kata sandi, *passphrase*, atau PIN.
2. **Something you have (sesuatu yang dimiliki):** *One-Time Password (OTP)* dari aplikasi/token perangkat keras (*key fob* berbasis *seed* yang terus berubah) atau *USB hardware dongle*.
3. **Something you are (sesuatu yang melekat / biometrik):** Sidik jari, pemindaian wajah/iris, atau telapak tangan.

> *(Catatan: meminta "kata sandi + PIN" saja tetap dianggap **satu faktor** karena keduanya bertipe *something you know*, bukan 2FA sejati!)*

### 4.2 Defense in Depth, IDS, dan Firewall (Matriks Pemilihan Pertahanan)

Teori utama implementasi keamanan adalah **defense in depth**—menumpuk pertahanan di beberapa lapisan (kebijakan keamanan $\to$ penilaian kerentanan $\to$ *hardening*/patch $\to$ enkripsi & autentikasi $\to$ IDS/antivirus/*sandbox* $\to$ *firewall* $\to$ *audit logging*).

![[so-k13-firewall-domains-07.png]]

- **Domain Separation via Network Firewall:** *Firewall* jaringan ditempatkan di antara domain tepercaya (*company computers*), zona perantara semi-publik (**DMZ** untuk server web/mail yang memang harus diakses publik dari Internet), dan jaringan tak tepercaya (**Internet**). Selain *network firewall*, OS modern juga memakai **personal firewall**, **application proxy firewall** (memahami protokol aplikasi seperti SMTP/HTTP), serta **system-call firewall** (membatasi *system call* yang boleh dipanggil proses). *(Kelemahan firewall berbasis IP/port saja: dapat diakali lewat **tunneling** di dalam protokol yang diizinkan atau **IP spoofing**).*
- **Intrusion Detection System (IDS):**
  - **Signature-based detection:** Cepat mengenali pola serangan yang **sudah dikenal**, tetapi gagal menghadapi serangan baru (*zero-day*).
  - **Anomaly detection:** Mendeteksi penyimpangan dari perilaku normal sehingga **mampu menangkap serangan *zero-day***, namun rentan menghasilkan *false positive* / *false negative*.

| Skenario Ancaman / Kerentanan | Pertahanan Paling Tepat yang Dipilih |
| :--- | :--- |
| Kebocoran *hash* kata sandi yang sama pada dua pengguna lewat *rainbow table* | Gunakan **salted hash** (tambahkan *salt* acak unik per pengguna) + berkas bayangan terproteksi (`/etc/shadow`). |
| Penyerang mencuri kata sandi lewat *phishing* / *keylogger* | Terapkan **autentikasi dua faktor (2FA/MFA)** (*password* + token OTP/biometrik). |
| Penyerang menyisipkan kunci publik palsu saat pertukaran kunci (*MITM*) | Wajibkan **sertifikat digital** yang ditandatangani oleh **Certificate Authority (CA)** tepercaya (TLS/HTTPS). |
| Eksploitasi `strcpy` / masukan panjang di bahasa C (*buffer overflow*) | Terapkan **bounds checking** (`strncpy`), *code review*, **DEP/NX**, dan **ASLR**. |
| Serangan baru yang belum memiliki pola tanda tangan virus (*zero-day*) | Gunakan **anomaly-based IDS** dan jalankan program berisiko dalam **sandbox** dengan hak akses minimum (*least privilege*). |
| Server publik (web/email) perlu diakses Internet tanpa membuka jaringan internal | Pisahkan ke zona **DMZ** dengan penyaringan lalu lintas di antara tiga zona oleh **firewall**. |
| Data terenkripsi tebusan oleh *ransomware* (*breach of availability*) | Pemulihan dari **backup offline/*immutable*** + edukasi anti-*phishing* + *patching* OS. |

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Latihan Soal Evaluasi Bab|➡️ Lanjut ke Latihan Soal Evaluasi Bab]]

---

## Latihan Soal Evaluasi Bab

Latihan terarah Kisi-Kisi UAS KOM1313 tersedia pada halaman HTML interaktif di bawah ini lengkap dengan verifikasi otomatis, aturan penalti multi-jawaban, dan kunci pembahasan tersembunyi:

- **Buka Halaman Latihan Interaktif:** [[K13_Keamanan_dan_Proteksi_Soal.html|K13: Keamanan dan Proteksi — Latihan Kisi-Kisi UAS (20 Soal)]]
- **Cakupan Kompetensi yang Diuji:**
  1. **15 Soal Kuis Resmi K13** yang selaras langsung dengan Kisi-Kisi UAS (*MITM, salt & rainbow table, least privilege, DDoS botnet, DMZ, NX bit, AES vs RSA, Tripwire/integrity, kunci tanda tangan digital, collision resistance, user layer/phishing, enkripsi sepihak ransomware, kode C `strcpy()`, session hijacking, sertifikat digital CA*).
  2. **5 Soal Format Ujian Non-PG** (*Isian Angka enkripsi RSA, analisis log port scanning, menjodohkan pertahanan & 2FA, multi-jawaban penalti `-1`, serta pengurutan alur tanda tangan digital*).

> [!navigasi] Navigasi Subbab
> [[#Daftar Isi & Navigasi Cepat Bab|⬆️ Kembali ke Daftar Isi]] | [[#Peta Konsep Holistik|➡️ Lanjut ke Peta Konsep Holistik]]

---

## Peta Konsep Holistik

```mermaid
flowchart TD
    K13["K13: Keamanan dan Proteksi"]

    K13 --> S1["Ancaman & Model 4 Lapis"]
    K13 --> S2["Kriptografi, Hash & Sertifikat"]
    K13 --> S3["Autentikasi & Pertahanan Berlapis"]

    S1 --> S1A["Pelanggaran CIA+DoS+Theft & Metode (Masquerade, Replay, MITM, Hijack)"]
    S1 --> S1B["4 Lapisan: Physical, Network, OS, Application + Phishing/Social Eng."]
    S1 --> S1C["Program & Net: Trojan, Buffer Overflow/Code Inj., Ransomware, DoS, Port Scan"]

    S2 --> S2A["Simetris (AES: cepat, 1 kunci) vs Asimetris (RSA: lambat, pasangan ke/kd)"]
    S2 --> S2B["Enkripsi pakai Publik Penerima; Tanda Tangan pakai Privat Pengirim"]
    S2 --> S2C["Hash + Salt (cegah rainbow table) & Sertifikat Digital CA (cegah MITM)"]

    S3 --> S3A["2FA/MFA: gabung >=2 faktor (Know, Have, Are) cegah akun bocor"]
    S3 --> S3B["IDS (Signature vs Anomaly untuk Zero-Day) & Sandbox + Least Privilege"]
    S3 --> S3C["Firewall & DMZ: pisahkan Internet, zona publik DMZ, dan LAN internal"]
```

> [!navigasi] Navigasi Materi
> **Sebelumnya:** [[K12_File_System_Implementation|K12: File System Implementation]] | **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | **Selanjutnya:** [[K14_Virtual_Machine|K14: Virtualization]]
