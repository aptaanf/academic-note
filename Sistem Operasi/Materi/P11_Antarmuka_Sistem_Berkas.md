---
title: "Antarmuka Sistem Berkas (File-System Interface): Konsep Berkas, Metode Akses, Struktur Direktori, Mounting, dan Proteksi"
course: "Sistem Operasi"
meeting: "P11"
tags:
  - course/sistem-operasi
  - type/lecture-notes
  - semester-5
date_created: 2026-11-11
---

# P11: Antarmuka Sistem Berkas (File-System Interface)

> [!navigasi] Navigasi Materi
> ⬅️ **Sebelumnya:** [[P10_Struktur_Penyimpanan_Sekunder|P10: Struktur Penyimpanan Sekunder]] | 🏠 **Index Matkul:** [[Sistem Operasi|Halaman Utama Sistem Operasi]] | ➡️ **Selanjutnya:** [[P12_Implementasi_Sistem_Berkas|P12: Implementasi Sistem Berkas]]

> [!abstract] Ringkasan Eksekutif
> Modul perkuliahan Pertemuan 11 (P11) ini menyajikan telaah komprehensif mengenai **Antarmuka Sistem Berkas (*File-System Interface*)** pada sistem operasi modern, mengacu pada buku teks kanonikal *Operating System Concepts, 10th Edition* oleh Abraham Silberschatz, Peter B. Galvin, dan Greg Gagne (Bab 13). Sistem berkas bertindak sebagai lapisan abstraksi perangkat lunak yang mentransformasikan sifat fisik media penyimpanan sekunder yang heterogen (sektor disk magnetik, sel memori non-volatile NAND Flash) menjadi ruang penyimpanan logis yang seragam, persisten, dan mudah diakses oleh pemrogram.
> 
> Pembahasan diawali dengan dekonstruksi **Konsep Berkas (*File Concept*)** sebagai tipe data abstrak (*Abstract Data Type* / ADT) yang menempati ruang alamat logis kontinu (*contiguous logical address space*). Diuraikan secara mendalam spektrum atribut berkas, operasi-operasi primitif berkas, hingga struktur data internal kernel pengelola berkas terbuka melalui pemisahan arsitektur antara **Tabel Berkas Terbuka Tingkat Proses (*Per-Process Open-File Table*)** dan **Tabel Berkas Terbuka Sistem-Luas (*System-Wide Open-File Table*)**. Modul ini membedah mekanisme **Penguncian Berkas (*File Locking*)**—membandingkan kunci bersama (*shared*) dan eksklusif (*exclusive*), serta penegakan wajib (*mandatory*) versus penasihat (*advisory*)—yang dilengkapi implementasi nyata Java NIO `FileChannel`.
> 
> Selanjutnya, modul ini menganalisis **Metode Akses (*Access Methods*)**, membandingkan transmisi data linear pada **Akses Sekuensial (*Sequential Access*)** dengan kecepatan lompatan $O(1)$ pada **Akses Langsung (*Direct / Relative Access*)**, serta arsitektur indeks hierarkis bertingkat seperti **IBM ISAM (*Indexed Sequential-Access Method*)**. Pada domain struktural, dieksplorasi hierarki disk, partisi, volume (*VTOC*), dan komparasi mendalam antara sistem berkas tujuan umum (*ext4, NTFS, ZFS*) dan tujuan khusus (*tmpfs, procfs, ctfs, objfs* pada Solaris). Evolusi topologi direktori dikaji secara kritis dari *Single-Level*, *Two-Level*, *Tree-Structured*, hingga isu pembagian berkas pada *Acyclic-Graph Directories* (tautan keras, tautan simbolik, *dangling pointers*, dan *reference counting*) serta bahaya siklus tak terhingga pada *General Graph Directories*.
> 
> Bab ini diakhiri dengan telaah arsitektur **Pemasangan Sistem Berkas (*File-System Mounting*)**, paradigma **Berbagi Berkas Jarak Jauh (*Remote File Systems*)** berbasis arsitektur klien-server (**NFS** vs **CIFS/SMB**) di bawah payung *Distributed Naming Services* (LDAP, Active Directory), komparasi semantik konsistensi (*UFS immediate write* vs *AFS session semantics*), serta sistem ketahanan kegagalan (*stateful* vs *stateless*). Sebagai benteng keamanan, dibedah skema **Proteksi Berkas (*Protection*)** melalui matriks hak akses, dekomposisi matematis 3 kelas pengguna UNIX (*Owner, Group, Public*) dalam notasi oktal bitmask, hingga daftar kontrol akses terperinci (*Access-Control Lists* / ACL) pada Windows dan interpretasi teknis luaran perintah `ls -l`.

---

> [!abstract]+ 📑 Daftar Isi & Navigasi Cepat Bab
> - [[#1. Konsep Dasar Berkas (*File Concept*) & Manajemen Berkas Terbuka|1. Konsep Dasar Berkas (*File Concept*) & Manajemen Berkas Terbuka]]
>   - [[#1.1 Definisi Berkas dan Ruang Alamat Logis Kontigu|1.1 Definisi Berkas dan Ruang Alamat Logis Kontigu]]
>   - [[#1.2 Atribut Berkas dan Informasi Metadata Direktori|1.2 Atribut Berkas dan Informasi Metadata Direktori]]
>   - [[#1.3 Operasi Primitif Berkas (*File Operations*)|1.3 Operasi Primitif Berkas (*File Operations*)]]
>   - [[#1.4 Struktur Data Manajemen Berkas Terbuka (*Open-File Tables*)|1.4 Struktur Data Manajemen Berkas Terbuka (*Open-File Tables*)]]
>   - [[#1.5 Mekanisme Penguncian Berkas (*File Locking*: Shared vs Exclusive, Mandatory vs Advisory)|1.5 Mekanisme Penguncian Berkas (*File Locking*: Shared vs Exclusive, Mandatory vs Advisory)]]
>   - [[#1.6 Tipe, Struktur Internal, dan Peran Ekstensi Berkas|1.6 Tipe, Struktur Internal, dan Peran Ekstensi Berkas]]
> - [[#2. Metode Akses Berkas (*Access Methods*)|2. Metode Akses Berkas (*Access Methods*)]]
>   - [[#2.1 Akses Sekuensial (*Sequential Access*)|2.1 Akses Sekuensial (*Sequential Access*)]]
>   - [[#2.2 Akses Langsung (*Direct / Relative Access*)|2.2 Akses Langsung (*Direct / Relative Access*)]]
>   - [[#2.3 Simulasi Akses Sekuensial pada Berkas Akses Langsung|2.3 Simulasi Akses Sekuensial pada Berkas Akses Langsung]]
>   - [[#2.4 Metode Akses Terindeks (*Indexed Access*) & Arsitektur ISAM|2.4 Metode Akses Terindeks (*Indexed Access*) & Arsitektur ISAM]]
> - [[#3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)|3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)]]
>   - [[#3.1 Struktur Disk, Partisi, RAID, dan Konsep Volume|3.1 Struktur Disk, Partisi, RAID, dan Konsep Volume]]
>   - [[#3.2 Ragam Sistem Berkas: *General-Purpose* vs *Special-Purpose*|3.2 Ragam Sistem Berkas: *General-Purpose* vs *Special-Purpose*]]
>   - [[#3.3 Konsep dan Operasi Primitif Direktori|3.3 Konsep dan Operasi Primitif Direktori]]
>   - [[#3.4 Desain Struktur Direktori: *Single-Level* dan *Two-Level*|3.4 Desain Struktur Direktori: *Single-Level* dan *Two-Level*]]
>   - [[#3.5 Struktur Direktori Pohon (*Tree-Structured Directories*) & Navigasi Path|3.5 Struktur Direktori Pohon (*Tree-Structured Directories*) & Navigasi Path]]
>   - [[#3.6 Struktur Direktori Graf Asiklik (*Acyclic-Graph Directories*), Tautan (*Links*), dan *Dangling Pointers*|3.6 Struktur Direktori Graf Asiklik (*Acyclic-Graph Directories*), Tautan (*Links*), dan *Dangling Pointers*]]
>   - [[#3.7 Struktur Direktori Graf Umum (*General Graph Directories*), Deteksi Siklus, dan *Garbage Collection*|3.7 Struktur Direktori Graf Umum (*General Graph Directories*), Deteksi Siklus, dan *Garbage Collection*]]
> - [[#4. Pemasangan Sistem Berkas (*File-System Mounting*)|4. Pemasangan Sistem Berkas (*File-System Mounting*)]]
>   - [[#4.1 Prinsip Kerja dan Peran Titik Pemasangan (*Mount Point*)|4.1 Prinsip Kerja dan Peran Titik Pemasangan (*Mount Point*)]]
>   - [[#4.2 Semantik dan Implikasi Operasi Mounting pada Struktur Pohon Direktori|4.2 Semantik dan Implikasi Operasi Mounting pada Struktur Pohon Direktori]]
> - [[#5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi|5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi]]
>   - [[#5.1 Berbagi Berkas pada Lingkungan Multi-Pengguna (UID, GID, Owner, Group)|5.1 Berbagi Berkas pada Lingkungan Multi-Pengguna (UID, GID, Owner, Group)]]
>   - [[#5.2 Arsitektur Sistem Berkas Jarak Jauh (*Remote File Systems*: NFS dan CIFS/SMB)|5.2 Arsitektur Sistem Berkas Jarak Jauh (*Remote File Systems*: NFS dan CIFS/SMB)]]
>   - [[#5.3 Sistem Penamaan Terdistribusi (*Distributed Naming Services*: LDAP, Active Directory)|5.3 Sistem Penamaan Terdistribusi (*Distributed Naming Services*: LDAP, Active Directory)]]
>   - [[#5.4 Penanganan Modus Kegagalan (*Failure Modes*): *Stateful* vs *Stateless Protocol*|5.4 Penanganan Modus Kegagalan (*Failure Modes*): *Stateful* vs *Stateless Protocol*]]
>   - [[#5.5 Semantik Konsistensi (*Consistency Semantics*): UFS vs AFS Session Semantics|5.5 Semantik Konsistensi (*Consistency Semantics*): UFS vs AFS Session Semantics]]
> - [[#6. Proteksi Sistem Berkas (*File-System Protection*)|6. Proteksi Sistem Berkas (*File-System Protection*)]]
>   - [[#6.1 Domain Proteksi dan Jenis Hak Akses|6.1 Domain Proteksi dan Jenis Hak Akses]]
>   - [[#6.2 Skema Proteksi UNIX: 3 Kelas Pengguna dan Notasi Izin Oktal|6.2 Skema Proteksi UNIX: 3 Kelas Pengguna dan Notasi Izin Oktal]]
>   - [[#6.3 Daftar Kontrol Akses Lanjutan (*Access-Control Lists* / ACL) pada Windows & Linux|6.3 Daftar Kontrol Akses Lanjutan (*Access-Control Lists* / ACL) pada Windows & Linux]]
>   - [[#6.4 Anatomi Teknis Output Perintah UNIX `ls -l`|6.4 Anatomi Teknis Output Perintah UNIX `ls -l`]]
> - [[#🧠 Bank Flashcard & Active Recall|🧠 Bank Flashcard & Active Recall]]
> - [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]
> - [[#🗺️ Peta Konsep Holistik|🗺️ Peta Konsep Holistik]]

---

## 1. Konsep Dasar Berkas (*File Concept*) & Manajemen Berkas Terbuka

### 1.1 Definisi Berkas dan Ruang Alamat Logis Kontigu
Secara formal dalam rekayasa sistem operasi, **berkas (*file*)** didefinisikan sebagai koleksi informasi terkait yang diberi nama (*named collection of related information*) dan direkam ke media penyimpanan sekunder yang bersifat persisten (tak volatil). Dari sudut pandang pemrogram, berkas merepresentasikan unit alokasi penyimpanan logis terkecil; sistem operasi tidak mengizinkan penulisan data langsung ke perangkat fisik tanpa melalui pembungkus abstraksi berkas.

Ciri fundamental berkas adalah penyediaan **ruang alamat logis yang kontinu (*contiguous logical address space*)**. Artinya, data di dalam berkas dialamatkan mulai dari offset byte $0$ hingga bita ke-$(\text{Size} - 1)$, tanpa memedulikan apakah secara fisik blok-blok data tersebut tersebar acak (*scattered*) di ribuan sektor piringan magnetik atau blok memori kilat (*flash memory*). Berkas dapat mengkapsulasi berbagai kategori informasi:
1. **Data:**
   - *Numerik:* Barisan bilangan bulat atau floating-point berformat biner tetap.
   - *Karakter:* Barisan teks yang dienkode dalam standar ASCII, UTF-8, atau Unicode.
   - *Biner murni:* Struktur data kompleks, citra bitmap, berkas suara, atau data terkompresi.
2. **Program:**
   - *Kode Sumber (*Source Code*):* Teks ASCII/Unicode tingkat tinggi (C, Java, Python).
   - *Kode Objek (*Object Code*):* Hasil kompilasi yang belum terhubung (*unlinked binary*).
   - *Kode Biner Eksekusi (*Executable File*):* Instruksi mesin mentah yang siap dimuat oleh pemuat (*loader*) langsung ke ruang memori kerja CPU.

### 1.2 Atribut Berkas dan Informasi Metadata Direktori
Sebuah berkas tidak hanya terdiri atas deretan muatan data (*payload*), melainkan terikat erat dengan serangkaian informasi deskriptif yang disebut **atribut berkas (*file attributes*)** atau **metadata**. Metadata ini bervariasi antar-sistem operasi, namun mencakup komponen-komponen esensial berikut:

| Atribut Berkas | Sifat Representasi | Fungsi & Interpretasi Sistem |
| :--- | :--- | :--- |
| **Name** | Teks *Human-readable* | Satu-satunya atribut berkas yang disajikan dalam format teks terbaca manusia untuk identifikasi pengguna. |
| **Identifier** | Tag numerik non-human-readable | Angka unik internal (seperti *inode number* pada sistem berkas berbasis UNIX) yang mengidentifikasi berkas secara mutlak di dalam sistem berkas lokal. |
| **Type** | Karakteristik struktural | Penanda format internal berkas, krusial bagi sistem operasi yang mendukung variasi tipe berkas heterogen. |
| **Location** | Penunjuk (*pointer*) fisik | Alamat referensi yang menunjuk ke perangkat penyimpanan spesifik dan alamat blok awal pada perangkat fisik tersebut. |
| **Size** | Kuantitatif (Byte/Blok) | Ukuran berkas saat ini dalam bita, serta alokasi ruang maksimum yang diizinkan (*quota*). |
| **Protection** | Matriks bit kendali akses | Informasi otorisasi yang menetapkan subjek yang berhak membaca (*read*), menulis/mengubah (*write*), dan mengeksekusi (*execute*). |
| **Time, Date, & User ID** | Stempel waktu & identitas | Rekaman telemetri sistem untuk pemantauan keamanan: waktu pembuatan (*creation time*), modifikasi terakhir (*last modification*), akses terakhir (*last access*), serta identitas pemilik (*UID*). |
| **Extended Attributes** | Pasangan *Key-Value* dinamis | Metadata tambahan seperti tanda tangan digital, hash biner (*checksum*) untuk verifikasi integritas data, atau tag pencarian cepat. |

Seluruh informasi atribut ini diorganisir dan disimpan di dalam **struktur direktori (*directory structure*)**, yang juga menetap secara permanen di media disk sekunder.

![[so-p11-file-attributes-macos-info-01.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Jendela Informasi Berkas pada macOS
> Gambar di atas memperlihatkan representasi visual antarmuka grafis (*Graphical User Interface* / GUI) sistem operasi macOS (`Get Info` window) untuk berkas dokumen `11.tex`:
> 1. **Dekomposisi Elemen Arsitektural:**
>    - **Panel General:** Memetakan nama berkas (`11.tex`), tipe format (*TeX Document*), ukuran logis ($111.389\text{ bytes}$) versus konsumsi ruang fisik disk ($115\text{ KB on disk}$ akibat alokasi batas blok), lokasi absolut jalur direktori (`/Users/greg/Dropbox/osc9e/tex`), serta stempel waktu pembuatan dan modifikasi terakhir.
>    - **Panel Name & Extension:** Mengendalikan nama antarmuka pemrogram serta visibilitas ekstensi penentu asosiasi program pengeksekusi.
>    - **Panel Open with:** Memetakan asosiasi tipe berkas logis ke aplikasi biner sistem (`texmaker`).
>    - **Panel Sharing & Permissions:** Mengimplementasikan matriks kontrol akses pengguna (`greg (Me)` berstatus *Read & Write*, kelompok `staff` berstatus *Read only*, dan publik `everyone` berstatus *No Access*).
> 2. **Aliran Kontrol Sistem:** Ketika jendela ini dibuka, antarmuka Finder memicu serangkaian pemanggilan sistem (`stat()` pada subsistem POSIX) untuk membaca blok *inode* berkas dari disk, kemudian memetakan bitfield izin dan ukuran blok ke representasi visual.
> 3. **Implikasi Kinerja & Desain:** Visualisasi ini membuktikan pemisahan antara metadata deskriptif dengan data riil. Sistem operasi dapat memeriksa hak akses atau ukuran berkas hanya dengan membaca simpul direktori/inode tanpa perlu membaca muatan bita berkas di disk.

### 1.3 Operasi Primitif Berkas (*File Operations*)
Sebagai tipe data abstrak, sistem operasi menyediakan sekumpulan antarmuka panggilan sistem (*system calls*) dasar untuk memanipulasi berkas:
1. **Membuat Berkas (*Create*):**
   Sistem operasi mengalokasikan ruang disk baru dan menyisipkan entri baru yang memuat nama dan atribut berkas ke dalam struktur direktori terkait.
2. **Menulis Berkas (*Write*):**
   Sistem melakukan pencarian entri direktori, melacak posisi penunjuk penulisan (*write pointer*), dan mentransfer data dari buffer memori utama ke blok disk. *Write pointer* diperbarui secara otomatis.
3. **Membaca Berkas (*Read*):**
   Sistem mencari entri direktori, membaca data dari lokasi yang ditunjuk oleh *read pointer*, menyalinnya ke buffer memori proses pemanggil, dan memajukan posisi penunjuk pembacaan.
4. **Mengubah Posisi Penunjuk (*Reposition within File / Seek*):**
   Mengubah nilai penunjuk berkas saat ini (*current-file-position pointer*) ke lokasi offset byte tertentu tanpa melakukan operasi baca atau tulis fisik. Operasi ini dikenal sebagai pemanggilan sistem `lseek()`.
5. **Menghapus Berkas (*Delete*):**
   Mencari entri berkas di direktori, melepaskan seluruh blok ruang disk yang sebelumnya dialokasikan ke daftar blok bebas (*free-space list*), dan menghapus entri direktori terkait.
6. **Memotong Ukuran Berkas (*Truncate*):**
   Mengosongkan muatan data berkas dengan menyetel panjang (*length*) menjadi $0$ dan mengembalikan blok disknya, tetapi **tetap mempertahankan seluruh atribut dan metadata berkas** di dalam direktori.
7. **Membuka Berkas (*Open*):**
   ```text
   Open(Fi) -> Mengambil atribut Fi dari direktori disk, menyalinnya ke memori utama, 
               dan mengembalikan indeks penunjuk (file descriptor / handle).
   ```
8. **Menutup Berkas (*Close*):**
   ```text
   Close(Fi) -> Menyalin perubahan metadata di memori ke disk dan menghapus entri Fi 
                dari tabel berkas terbuka proses.
   ```

### 1.4 Struktur Data Manajemen Berkas Terbuka (*Open-File Tables*)
Pencarian struktur direktori pada disk untuk setiap operasi `read` atau `write` tunggal menimbulkan latensi I/O disk yang sangat mahal. Oleh karena itu, sistem operasi modern menerapkan operasi `open()` sebelum berkas dimanipulasi, dan memelihara dua tingkatan struktur data di dalam memori utama:
- **Tabel Berkas Terbuka Sistem-Luas (*System-Wide Open-File Table*):** Menyimpan entri tunggal independen proses untuk setiap berkas yang sedang dibuka oleh satu atau lebih proses di seluruh sistem. Memuat salinan *inode*, lokasi blok disk fisik, dan pencacah pembukaan.
- **Tabel Berkas Terbuka Per-Proses (*Per-Process Open-File Table*):** Dikelola di dalam *Process Control Block* (PCB). Setiap entri memetakan deskriptor berkas lokal (*file descriptor* pada UNIX atau *file handle* pada Windows) ke entri yang sesuai di tabel sistem-luas.

```mermaid
flowchart LR
    subgraph Proses_A["Proses Pengguna A"]
        FD_A["File Descriptor: 3"]
    end

    subgraph Proses_B["Proses Pengguna B"]
        FD_B["File Descriptor: 4"]
    end

    subgraph PerProcessTable["Per-Process Open-File Table"]
        PPA["Offset Pointer A<br/>Akses: Read-Only"]
        PPB["Offset Pointer B<br/>Akses: Read-Write"]
    end

    subgraph SystemWideTable["System-Wide Open-File Table"]
        SWO["<b>File: data.txt</b><br/>- File-Open Count = 2<br/>- Inode & Disk Location Cache<br/>- Kunci Akses (Lock Status)"]
    end

    subgraph DiskStorage["Penyimpanan Fisik (Disk)"]
        FData["Blok Data Berkas Fisik"]
    end

    FD_A --> PPA
    FD_B --> PPB
    PPA --> SWO
    PPB --> SWO
    SWO --> FData
```

Informasi krusial yang dikelola dalam manajemen berkas terbuka meliputi:
1. **Penunjuk Berkas (*File Pointer*):** Menandai posisi bita terakhir yang dibaca atau ditulis. Penunjuk ini bersifat unik per-proses (*per-process*) sehingga dua proses berbeda dapat membaca berkas yang sama pada offset yang saling independen.
2. **Pencacah Pembukaan Berkas (*File-Open Count*):** Mengindikasikan berapa banyak proses yang sedang membuka berkas tersebut secara bersamaan. Ketika proses memanggil `close()`, pencacah ini didekrementasikan ($C_{\text{open}} \leftarrow C_{\text{open}} - 1$). Entri pada tabel sistem-luas hanya akan dihapus jika $C_{\text{open}} = 0$.
3. **Cache Lokasi Disk (*Disk Location Cache*):** Informasi alamat blok fisik berkas di-cache di memori utama agar operasi baca/tulis selanjutnya tidak perlu melakukan pembacaan metadata disk berulang kali.
4. **Hak Akses (*Access Rights*):** Mode otorisasi spesifik yang disahkan saat proses membuka berkas (misal: hanya membaca atau membaca-menulis).

### 1.5 Mekanisme Penguncian Berkas (*File Locking*: Shared vs Exclusive, Mandatory vs Advisory)
Ketika sistem operasi mendukung lingkungan multiprogramming dan banyak proses berbagi akses ke berkas yang sama, timbul ancaman kondisi balapan (*race conditions*). Untuk memediasi akses konkuren, sistem operasi menyediakan mekanisme **Penguncian Berkas (*Open File Locking*)**, yang berakar pada paradigma *Readers-Writers Problem*:

1. **Tipe Kunci Berdasarkan Izin Berbagi:**
   - **Kunci Bersama (*Shared Lock*):** Analog dengan kunci pembaca (*reader lock*). Beberapa proses dapat memperoleh *shared lock* secara serentak untuk membaca berkas tanpa saling mengganggu. Selama ada proses yang memegang *shared lock*, tidak ada proses lain yang diizinkan memperoleh *exclusive lock*.
   - **Kunci Eksklusif (*Exclusive Lock*):** Analog dengan kunci penulis (*writer lock*). Hanya **satu proses tunggal** yang diizinkan memegang kunci ini pada suatu waktu untuk menulis data. Seluruh permintaan kunci lain (baik *shared* maupun *exclusive*) akan diblokir atau ditolak.

2. **Tipe Penegakan Kunci oleh Sistem Operasi:**
   - **Penguncian Wajib (*Mandatory Locking*):** Sistem operasi secara aktif memaksakan aturan kunci. Jika suatu proses memegang *exclusive lock*, sistem operasi akan memblokir atau menggagalkan panggilan `read()` atau `write()` dari proses lain, meskipun proses lain tersebut tidak secara eksplisit meminta penguncian. Lazim diterapkan pada sistem operasi Windows.
   - **Penguncian Penasihat (*Advisory Locking*):** Sistem operasi memelihara status kunci, tetapi tidak memaksakannya secara otomatis pada operasi I/O standar. Proses bertanggung jawab secara kooperatif untuk memeriksa status kunci sebelum melakukan pembacaan atau penulisan. Jika sebuah proses mengabaikan status kunci dan langsung memanggil `write()`, integritas data dapat rusak. Standar default pada sistem operasi UNIX / Linux.

#### Implementasi Nyata File Locking: Java NIO API
Bahasa pemrograman modern menjembatani antarmuka sistem penguncian berkas melalui API tingkat tinggi, seperti pustaka `java.nio.channels.FileChannel`:

```java
import java.io.*;
import java.nio.channels.*;

public class LockingExample { 
    public static final boolean EXCLUSIVE = false;
    public static final boolean SHARED = true;

    public static void main(String args[]) throws IOException { 
        FileLock sharedLock = null;
        FileLock exclusiveLock = null;
        try { 
            RandomAccessFile raf = new RandomAccessFile("file.txt", "rw");
            FileChannel ch = raf.getChannel();

            // Mengunci separuh pertama berkas secara EKSKLUSIF (penulisan data)
            exclusiveLock = ch.lock(0, raf.length() / 2, EXCLUSIVE);
            /** Modifikasi data separuh pertama berkas di sini... **/
            exclusiveLock.release();

            // Mengunci separuh kedua berkas secara BERSAMA (pembacaan data)
            sharedLock = ch.lock(raf.length() / 2 + 1, raf.length(), SHARED);
            /** Pembacaan data separuh kedua berkas di sini... **/
            sharedLock.release();
        } catch (IOException ioe) {
            System.err.println("Terjadi kesalahan I/O: " + ioe);
        } finally {
            // Memastikan seluruh kunci dilepaskan pada blok pembersihan
            if (exclusiveLock != null && exclusiveLock.isValid())
                exclusiveLock.release();
            if (sharedLock != null && sharedLock.isValid())
                sharedLock.release();
        }
    }
}
```

> [!tip] Analisis Arsitektur API Penguncian
> Kode di atas menunjukkan fitur canggih **Penguncian Rentang Byte (*Byte-Range Locking*)**: proses tidak harus mengunci keseluruhan berkas secara monolitik. Parameter `ch.lock(position, size, shared)` memungkinkan penguncian region spesifik ($0$ hingga $\frac{\text{Length}}{2}$), sehingga proses lain secara bersamaan dapat mengakses region sisanya tanpa mengalami *blocking*.

### 1.6 Tipe, Struktur Internal, dan Peran Ekstensi Berkas
Sistem operasi mengelompokkan berkas berdasarkan tipe untuk menentukan tindakan yang valid. Tabel berikut merangkum taksonomi tipe berkas standar:

| Tipe Berkas | Ekstensi Umum | Fungsi dan Deskripsi Teknis |
| :--- | :--- | :--- |
| **Executable** | `.exe`, `.com`, `.bin` | Program biner mesin siap eksekusi yang langsung dikenali pemuat sistem. |
| **Object** | `.obj`, `.o` | Berkas biner terkompilasi yang belum di-link dengan pustaka eksternal. |
| **Source Code** | `.c`, `.cc`, `.java`, `.pas`, `.asm` | Kode sumber dalam bahasa pemrograman aras tinggi atau assembly. |
| **Batch** | `.bat`, `.sh` | Kumpulan perintah skrip yang dieksekusi sekuensial oleh penerjemah perintah (*shell*). |
| **Text** | `.txt`, `.doc` | Dokumen teks murni berformat ASCII atau representasi bita karakter tak terformat. |
| **Word Processor**| `.wp`, `.tex`, `.rtf`, `.docx` | Berkas teks yang memuat kode kontrol pemformatan tata letak grafis kompleks. |
| **Library** | `.lib`, `.a`, `.so`, `.dll` | Pustaka rutin subprogram biner yang dapat di-link secara statis maupun dinamis (*shared*). |
| **Print / View** | `.ps`, `.pdf`, `.jpg` | Format representasi data halaman atau citra raster/vektor siap cetak atau tampil. |
| **Archive** | `.zip`, `.tar`, `.gz`, `.arc` | Himpunan berkas yang digabungkan dan dipadatkan untuk efisiensi penyimpanan/transfer. |
| **Multimedia** | `.mp3`, `.avi`, `.mov`, `.mp4` | Aliran data audio dan video biner terkompresi dengan format sinkronisasi frame. |

#### Variasi Struktur Internal Berkas
1. **None (Deretan Bita / *Sequence of Words/Bytes*):**
   Pendekatan yang diadopsi UNIX dan Windows. Sistem operasi memperlakukan berkas sebagai deretan bita biner tanpa struktur bawaan. Fleksibilitas maksimal berada di tangan program aplikasi untuk menafsirkan bita tersebut.
2. **Simple Record Structure:**
   Berkas tersusun atas baris atau rekaman dengan dua variasi:
   - *Fixed-length records:* Setiap rekaman memiliki panjang tetap $L$ bita.
   - *Variable-length records:* Panjang rekaman bervariasi dengan pembatas khusus (*delimiter*).
3. **Complex Structures:**
   Berkas memiliki format internal berjenjang, seperti *Formatted Document* (memuat header pohon XML/JSON) atau *Relocatable Load File* (memuat tabel relokasi, segmen bss, teks, dan tabel simbol debugging).

> [!navigasi] Navigasi Subbab
> 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#2. Metode Akses Berkas (*Access Methods*)|Selanjutnya: 2. Metode Akses Berkas (*Access Methods*)]]

---

## 2. Metode Akses Berkas (*Access Methods*)

Sistem berkas menyimpan informasi yang harus dapat diambil kembali oleh proses. Pola pergerakan data dari berkas ke memori utama diatur oleh **Metode Akses (*Access Methods*)**.

### 2.1 Akses Sekuensial (*Sequential Access*)
Metode akses paling sederhana dan paling umum adalah **Akses Sekuensial (*Sequential Access*)**. Informasi di dalam berkas diproses secara berurutan, satu bita atau satu rekaman demi satu rekaman:

![[so-p11-sequential-access-file-structure-02.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Struktur Berkas Akses Sekuensial
> Diagram di atas memodelkan mekanisme penelusuran linear berkas akses sekuensial:
> 1. **Komponen Arsitektur:** Ruang berkas dibagi menjadi dua domain berdasarkan posisi saat ini (*current position*): bagian yang telah selesai diproses (sisi kiri) dan bagian yang belum dibaca/ditulis (sisi kanan) yang berakhir pada penanda akhir berkas (*end*).
> 2. **Operasi Akses:**
>    - `read next`: Membaca rekaman bita pada *current position* dan memajukan penunjuk secara otomatis satu langkah ke kanan.
>    - `write next`: Menulis data baru di ujung penunjuk, memperbesar ukuran berkas, dan memajukan penunjuk.
>    - `rewind` (atau `reset`): Mengembalikan *current position* melompat langsung kembali ke titik awal berkas (*beginning*).
> 3. **Batasan Komputasi:** Operasi lompat acak tidak didukung secara natif; untuk membaca rekaman ke-$k$, sistem terpaksa membaca seluruh rekaman $0$ hingga $(k-1)$ terlebih dahulu. Metode ini mencerminkan karakteristik fisik media pita magnetik (*magnetic tape*).

### 2.2 Akses Langsung (*Direct / Relative Access*)
Berkas dirancang sebagai deretan **rekaman logis berukuran tetap (*fixed-length logical records*)**. Berkas akses langsung (disebut juga **akses acak / *random access***) memungkinkan program membaca atau menulis rekaman mana pun secara instan tanpa urutan tertentu.

Akses langsung didasarkan pada nomor blok disk relatif:
$$n = \text{Nomor Blok Relatif}$$
Nomor blok relatif $n$ adalah indeks yang dihitung mulai dari $0$ terhadap awal berkas. Pemrogram mengeluarkan permintaan:
- `read n`
- `write n`
- `position to n; read next;`

Keuntungan besar dari skema nomor blok relatif adalah pemisahan logika: pemrogram cukup merujuk pada blok logis $n$, dan sistem operasi yang bertanggung jawab memetakan blok relatif tersebut ke sektor dan silinder disk fisik riil. Ini mempermudah penyelesaian masalah alokasi disk (*allocation problem*).

Perhitungan offset byte fisik untuk rekaman $n$ diformulasikan secara matematis:
$$\text{Offset Byte} = n \times L_{\text{record}}$$
*Keterangan:*
- $n$ : Nomor blok atau rekaman logis relatif ($n \in \{0, 1, 2, \dots\}$).
- $L_{\text{record}}$ : Panjang tetap dari satu rekaman logis dalam satuan bita.

### 2.3 Simulasi Akses Sekuensial pada Berkas Akses Langsung
Sistem operasi yang mendukung arsitektur akses langsung dapat dengan mudah mensimulasikan metode akses sekuensial dengan memelihara variabel penunjuk posisi saat ini (*current position* / $cp$):

| Operasi Sekuensial | Implementasi Ekuivalen pada Berkas Akses Langsung |
| :--- | :--- |
| `reset` | $cp = 0;$ |
| `read next` | $\text{read } cp;$<br/>$cp = cp + 1;$ |
| `write next` | $\text{write } cp;$<br/>$cp = cp + 1;$ |

Variabel $cp$ menyimpan indeks blok relatif. Setiap pemanggilan `read next` mengeksekusi I/O acak pada alamat $cp$, kemudian menginkrementasikan $cp$ sebesar $1$.

### 2.4 Metode Akses Terindeks (*Indexed Access*) & Arsitektur ISAM
Untuk berkas berukuran raksasa (seperti basis data transaksi perbankan atau retail), pencarian rekaman secara sekuensial membutuhkan waktu komputasi yang tidak dapat diterima ($O(N)$). Solusinya adalah membangun **Metode Akses Terindeks (*Indexed Access Method*)** di atas fondasi berkas akses langsung.

Konsep dasarnya analog dengan indeks di bagian belakang buku teks: sistem membuat berkas indeks terpisah yang berukuran jauh lebih kecil. Indeks memuat pasangan:
$$\langle \text{Kunci Pencarian (*Search Key*)}, \text{Penunjuk Blok Relatif (*Pointer*)} \rangle$$

![[so-p11-indexed-relative-file-access-03.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Contoh Berkas Indeks dan Berkas Relatif
> Diagram di atas mendemonstrasikan resolusi pencarian rekaman data pegawai:
> 1. **Dekomposisi Struktur Data:**
>    - **Berkas Indeks (*Index File*):** Tabel terurut yang memetakan kunci string nama belakang (`last name`: Adams, Arthur, Asher, ..., Smith) ke nomor rekaman logis (*logical record number*).
>    - **Berkas Relatif (*Relative File*):** Berkas data riil yang menyimpan muatan informasi lengkap (`smith, john | social-security | age`).
> 2. **Aliran Eksekusi Pencarian:**
>    - Ketika proses mencari rekaman data untuk subjek "Smith", sistem operasi melakukan pencarian biner (*binary search*) berkecepatan tinggi $O(\log M)$ pada berkas indeks yang di-cache di memori utama.
>    - Ditemukan penunjuk blok relatif yang mereferensikan lokasi data "Smith".
>    - Sistem operasi langsung melompat (*direct seek*) ke blok disk yang dituju pada berkas relatif hanya dengan satu kali pembacaan I/O fisik disk ($O(1)$).
> 3. **Arsitektur ISAM (*Indexed Sequential-Access Method*):**
>    Jika ukuran berkas indeks terlalu besar untuk ditampung seluruhnya di RAM fisik, sistem operasi IBM menerapkan skema **Hierarki Indeks Bertingkat**:
>    $$\text{Master Index (Memori Utama)} \longrightarrow \text{Secondary Index (Disk)} \longrightarrow \text{Data Rekaman Relatif (Disk)}$$
>    Master index berukuran kecil disimpan di RAM untuk menunjuk ke blok-blok sekunder di disk, meminimalkan operasi I/O saat pencarian data skala terabyte.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#1. Konsep Dasar Berkas (*File Concept*) & Manajemen Berkas Terbuka|Sebelumnya: 1. Konsep Dasar Berkas (*File Concept*) & Manajemen Berkas Terbuka]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)|Selanjutnya: 3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)]]

---

## 3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)

### 3.1 Struktur Disk, Partisi, RAID, dan Konsep Volume
Perangkat penyimpanan fisik (seperti Hard Disk Drive / HDD atau Solid State Drive / SSD) dapat dipecah atau digabungkan secara logis oleh sistem operasi:
- **Partisi (*Partitions / Slices / Minidisks*):** Subdivisi fisik atau logis dari sebuah disk tunggal. Partisi membatasi ruang operasi suatu sistem berkas sehingga kegagalan satu sistem berkas tidak merembet ke partisi lain.
- **Perlindungan RAID (*Redundant Array of Independent Disks*):** Menggabungkan beberapa disk fisik menjadi satu unit logis untuk memberikan redundansi data terhadap kegagalan perangkat keras (RAID 1 *mirroring*, RAID 5 *parity*).
- **Format Partisi:**
  - *Raw (Mentah):* Partisi tanpa sistem berkas. Digunakan langsung oleh subsistem yang membutuhkan performa I/O deterministik tinggi tanpa overhead metadata filesystem (contoh: partisi *swap space* kernel Linux atau *raw data space* mesin basis data Oracle).
  - *Cooked (Diformat):* Partisi yang telah diformat dengan struktur sistem berkas terstruktur (tabel direktori, alokasi blok bebas, inode table).
- **Volume:** Entitas penyimpanan logis yang memuat sebuah sistem berkas mandiri. Sebuah volume dapat menempati sebagian disk, satu disk utuh, atau membentang melintasi beberapa disk fisik (seperti pada *Logical Volume Management* / LVM). Setiap volume menyimpan direktori perangkat atau **Tabel Daftar Isi Volume (*Volume Table of Contents* / VTOC)**.

![[so-p11-disk-partition-filesystem-organization-05.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Organisasi Tipikal Sistem Berkas
> Diagram di atas menyajikan dua variasi arsitektural pemetaan volume dan disk:
> 1. **Dekomposisi Kolom Kiri (Disk 1):** Sebuah disk fisik tunggal (`disk 1`) disubdivisi menjadi dua partisi logis independen: `partition A` dan `partition B`. Masing-masing partisi memelihara struktur direktori (*directory*) dan kumpulan berkas (*files*) mandiri. Struktur ini lazim digunakan untuk memisahkan partisi sistem operasi (`/`) dengan partisi data pengguna (`/home`).
> 2. **Dekomposisi Kolom Kanan (Disk 2 & Disk 3):** Dua disk fisik terpisah (`disk 2` dan `disk 3`) digabungkan ke dalam satu kesatuan partisi logis tunggal (`partition C`). Partisi gabungan ini mengelola satu struktur direktori bersama yang membawahi ruang berkas raksasa melintasi batas fisik disk.
> 3. **Implikasi Desain:** Sistem operasi modern memberikan fleksibilitas alokasi di mana batas logis sistem berkas tidak lagi terikat kaku pada batas fisik perangkat keras penyimpanan.

### 3.2 Ragam Sistem Berkas: *General-Purpose* vs *Special-Purpose*
Sistem operasi kontemporer tidak hanya memuat satu jenis sistem berkas tujuan umum (*general-purpose*), melainkan mengorkestrasi berbagai sistem berkas tujuan khusus (*special-purpose*) dalam satu lingkungan komputasi. Studi kasus pada sistem operasi Solaris / UNIX memperlihatkan koeksistensi sistem berkas berikut:

| Nama Sistem Berkas | Kategori | Mekanisme & Tujuan Fungsional |
| :--- | :--- | :--- |
| **ufs, zfs** | *General-Purpose* | Sistem berkas persisten standar disk; mengelola hierarki data pengguna, kuota, snapshot, dan integritas data tingkat lanjut. |
| **tmpfs** | *Special-Purpose* | Sistem berkas berbasis RAM (*volatile*). Data disimpan murni di memori utama untuk menjamin operasi I/O berkecepatan ultra-tinggi bagi berkas sementara; data lenyap saat sistem reboot. |
| **objfs** | *Special-Purpose* | Antarmuka dinamis ke dalam ruang memori kernel untuk mengekstraksi simbol modul kernel demi keperluan *debugging* tingkat rendah. |
| **ctfs** (*Contract FS*) | *Special-Purpose* | Sistem berkas pelacak daur hidup daemon; memastikan jika sebuah layanan latar belakang mati (*crash*), proses anaknya terlacak dan dapat direstart secara atomik. |
| **lofs** (*Loopback FS*) | *Special-Purpose* | Memungkinkan suatu cabang direktori sistem berkas diakses di lokasi lain tanpa menduplikasi data fisik (mirip konsep *bind mount*). |
| **procfs** | *Special-Purpose* | Menghosting antarmuka kernel ke struktur data proses. Direktori `/proc` tidak menempati ruang disk riil, melainkan digenerasi secara dinamis oleh kernel untuk memantau status memori, PID, dan thread proses aktif. |

### 3.3 Konsep dan Operasi Primitif Direktori
**Direktori** adalah struktur data internal yang bertindak sebagai tabel simbol penerjemah: memetakan representasi nama berkas yang dipahami manusia (*symbolic file name*) ke entri deskriptor atribut atau alamat fisik disk.

![[so-p11-directory-and-files-concept-04.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Konsep Struktur Direktori dan Berkas
> Diagram di atas memodelkan hubungan hierarki struktural antara simpul direktori dan muatan berkas:
> 1. **Dekomposisi Simpul:** Lingkaran atas merepresentasikan simpul-simpul entri di dalam **Directory**, sedangkan kotak-kotak bawah merepresentasikan berkas fisik riil ($F_1, F_2, F_3, F_4, F_n$) yang tersimpan pada blok-blok data disk.
> 2. **Relasi Penunjukan (*Pointer Association*):** Setiap simpul direktori memuat metadata serta satu atau lebih penunjuk (*pointers*) langsung ke lokasi fisik berkas di piringan magnetik.
> 3. **Lokasi Fisik Bersama:** Baik tabel direktori maupun berkas data sama-sama berdiam secara fisik di media disk sekunder; direktori itu sendiri diperlakukan oleh kernel sebagai berkas khusus (*special file*) yang hanya boleh dimodifikasi strukturnya melalui *system call* berhak istimewa (*privileged mode*).

Operasi-operasi fundamental yang wajib didukung oleh struktur direktori:
- **Mencari Berkas (*Search for a file*):** Menemukan entri berkas tertentu berdasarkan pola nama.
- **Membuat Berkas (*Create a file*):** Menambahkan entri baru ke dalam tabel direktori.
- **Menghapus Berkas (*Delete a file*):** Menghapus entri berkas dari tabel direktori.
- **Mendaftar Isi Direktori (*List a directory*):** Menelusuri seluruh entri direktori dan menampilkan metadata berkas kepada pengguna.
- **Mengubah Nama Berkas (*Rename a file*):** Memperbarui komponen nama simbolik pada simpul entri direktori.
- **Menelusuri Sistem Berkas (*Traverse the file system*):** Mengunjungi setiap direktori dan subdirektori secara rekursif (misalnya untuk operasi pencadangan / *backup* sistem).

Sasaran utama optimasi desain organisasi direktori:
1. **Efisiensi (*Efficiency*):** Menemukan lokasi berkas secepat mungkin ($O(1)$ via hashing atau $O(\log n)$ via B-Tree).
2. **Kenyamanan Penamaan (*Naming*):** Pengguna bebas memberi nama berkas tanpa takut terjadi konflik dengan berkas milik pengguna lain, serta mendukung keberadaan banyak nama berbeda untuk satu berkas yang sama (*aliasing*).
3. **Pengelompokan (*Grouping*):** Kemampuan mengelompokkan berkas secara logis berdasarkan sifatnya (seluruh kode program Java, modul basis data, koleksi multimedia).

### 3.4 Desain Struktur Direktori: *Single-Level* dan *Two-Level*

#### 1. Direktori Tingkat Tunggal (*Single-Level Directory*)
Semua berkas milik seluruh pengguna disimpan di dalam **satu direktori global tunggal**:

![[so-p11-single-level-directory-structure-06.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Direktori Tingkat Tunggal
> Diagram di atas memperlihatkan tabel direktori monolitik yang memuat entri nama berkas `cat`, `bo`, `a`, `test`, `data`, `mail`, `cont`, `hex`, `records` yang menunjuk ke berkas masing-masing:
> - **Kelemahan Fatal 1 (Masalah Tabrakan Nama / *Naming Problem*):** Setiap berkas harus memiliki nama yang unik secara global. Jika Pengguna A membuat berkas `test`, Pengguna B dilarang membuat berkas bernama `test` karena akan menimpa berkas milik Pengguna A.
> - **Kelemahan Fatal 2 (Masalah Pengelompokan / *Grouping Problem*):** Pengguna tidak memiliki kemampuan untuk memisahkan atau mengelompokkan berkas tugas kuliah dengan berkas pribadi; seluruh berkas tercampur aduk dalam satu ruang daftar flat raksasa.

#### 2. Direktori Dua Tingkat (*Two-Level Directory*)
Untuk mengeliminasi tabrakan nama antar-pengguna, dibuat hierarki dua tingkat:
- **Master File Directory (MFD):** Direktori tingkat pertama yang diindeks berdasarkan nama pengguna (*User ID*). Setiap entri MFD menunjuk ke direktori berkas pengguna yang bersangkutan.
- **User File Directory (UFD):** Direktori tingkat kedua yang didedikasikan secara eksklusif untuk satu pengguna tertentu.

![[so-p11-two-level-directory-structure-07.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Direktori Dua Tingkat
> Diagram di atas membedah pemisahan ruang nama pengguna:
> 1. **Dekomposisi Tingkat:** Simpul `master file directory` bercabang ke `user 1`, `user 2`, `user 3`, dan `user 4`. Masing-masing pengguna memiliki tabel `user file directory` lokal.
> 2. **Eliminasi Tabrakan Nama:** Perhatikan bahwa `user 1` memiliki berkas bernama `a` dan `test`, sementara `user 2` juga memiliki berkas bernama `a`, dan `user 3` memiliki berkas bernama `a` dan `test`. Hal ini sepenuhnya valid karena berkas berada di UFD yang terisolasi.
> 3. **Pengenalan Nama Jalur (*Path Name*):** Untuk merujuk berkas secara unik dari luar, digunakan sintaks jalur akses: `/user1/test` berbeda secara mutlak dengan `/user3/test`.
> 4. **Keterbatasan:** Meskipun menyelesaikan tabrakan nama dan mempercepat pencarian, skema ini **tidak mendukung pengelompokan hierarkis di tingkat pengguna**; seorang pengguna tetap tidak dapat membuat subdirektori untuk memecah proyek-proyeknya.

### 3.5 Struktur Direktori Pohon (*Tree-Structured Directories*) & Navigasi Path
Perluasan alami dari direktori dua tingkat adalah **Struktur Direktori Pohon (*Tree-Structured Directories*)**. Struktur ini mengizinkan pengguna untuk membuat subdirektori sebanyak dan sedalam yang diinginkan di bawah direktori utama (*root*).

![[so-p11-tree-structured-directory-08.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Struktur Direktori Pohon
> Diagram di atas memvisualisasikan hierarki pohon biner/n-ary sistem berkas:
> 1. **Akar Sistem (*Root*):** Simpul puncak sistem berkas (`/`) menaungi direktori `spell`, `bin`, dan `programs`.
> 2. **Percabangan Bertingkat:** Direktori `programs` bercabang ke subdirektori `p`, `e`, dan `mail`. Subdirektori `p` selanjutnya memuat berkas eksekusi `reorder`, `list`, `find`, sementara subdirektori `mail` memuat subdirektori lanjutan `prog`, `copy`, `prt`, `exp`.
> 3. **Kemampuan Pengelompokan Penuh (*Grouping Capability*):** Pengguna memiliki kendali penuh untuk menyusun hierarki file sesuai dengan struktur organisasi logis proyek komputasi mereka.

#### Mekanisme Navigasi dan Jalur Relatif vs Absolut
Sistem operasi memelihara konsep **Direktori Kerja (*Current / Working Directory*)** untuk setiap proses yang sedang berjalan. Navigasi alamat berkas dibedakan menjadi:
- **Nama Jalur Absolut (*Absolute Path Name*):** Jalur yang didefinisikan mulai dari akar hierarki (`/` pada UNIX atau `C:\` pada Windows). Jalur absolut bersifat invarian terhadap direktori kerja proses saat ini. Contoh: `/spell/mail/prog/list`.
- **Nama Jalur Relatif (*Relative Path Name*):** Jalur yang dihitung relatif terhadap posisi direktori kerja saat ini. Jika proses sedang berada di direktori kerja `/spell/mail/prog`, berkas `list` cukup diakses dengan perintah `type list` atau `./list`.
- **Perubahan Direktori:** Menggunakan panggilan sistem `chdir()` atau perintah shell `cd /spell/mail/prog`.

#### Operasi Pembuatan dan Penghapusan Subdirektori
- **Membuat Subdirektori:** Panggilan sistem `mkdir <dir-name>`. Jika berada di `/mail`, perintah `mkdir count` akan membentuk entri direktori baru bernama `count` di bawah simpul `/mail`.
- **Menghapus Berkas:** Panggilan sistem `unlink()` atau perintah `rm <file-name>`.
- **Menghapus Direktori Subpohon (*Subtree Deletion*):**

![[so-p11-tree-directory-subtree-deletion-09.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Penghapusan Subpohon pada Direktori Pohon
> Diagram di atas memperlihatkan konsekuensi struktural dari penghapusan simpul direktori:
> 1. Simpul direktori `mail` menaungi subdirektori dan berkas: `prog`, `copy`, `prt`, `exp`, dan `count`.
> 2. **Semantik Rekursif:** Menghapus entri direktori `mail` secara otomatis **menghapus seluruh subpohon (*entire subtree*)** yang berakar pada `mail`. Seluruh blok disk dari file-file di bawahnya dikembalikan ke daftar blok bebas sistem berkas.
> 3. Sebagian sistem operasi mewajibkan direktori berstatus kosong terlebih dahulu sebelum dapat dihapus via `rmdir()`, sementara perintah tingkat lanjut seperti `rm -rf mail` memicu penelusuran *post-order traversal* untuk menghapus daun-daun berkas terlebih dahulu sebelum simpul induk dilepas.

### 3.6 Struktur Direktori Graf Asiklik (*Acyclic-Graph Directories*), Tautan (*Links*), dan *Dangling Pointers*
Pada lingkungan kolaboratif, pengguna sering kali perlu berbagi berkas atau subdirektori yang sama tanpa membuat duplikasi fisik data. Struktur direktori pohon tidak mengizinkan simpul daun memiliki lebih dari satu induk. Solusinya adalah mengadopsi **Struktur Direktori Graf Asiklik (*Acyclic-Graph Directories*)**:

![[so-p11-acyclic-graph-directory-shared-files-10.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Direktori Graf Asiklik dengan Berkas Berbagi
> Diagram di atas memodelkan arsitektur berkas bersama (*shared files*):
> 1. **Topologi Pembagian:** Simpul `root` membawahi dua direktori pengguna: `dict` dan `spell`.
> 2. **Simpul Berbagi Ganda:** Perhatikan bahwa subdirektori `count` dapat diakses dari direktori `dict` maupun direktori `spell`. Selain itu, berkas data `list` diakses secara simultan dari direktori `dict` dan subdirektori `w`.
> 3. **Fenomena Aliasing:** Satu berkas fisik riil memiliki dua nama jalur yang berbeda (*aliasing*): `/dict/count` dan `/spell/count` menunjuk ke objek disk yang persis sama. Modifikasi yang dilakukan oleh `dict` akan langsung terlihat oleh `spell`.

#### Mekanisme Implementasi Tautan (*Links*)
Pembagian berkas diimplementasikan melalui pembuatan entri direktori baru bertipe **Link**:
1. **Tautan Keras (*Hard Link*):**
   Entri direktori baru dibuat dengan menunjuk langsung ke nomor *inode* fisik berkas yang sama pada disk. Metadata berkas dimiliki bersama secara setara.
2. **Tautan Simbolik (*Symbolic Link / Soft Link*):**
   Berkas penunjuk khusus (*pointer file*) yang di dalamnya hanya berisi string nama jalur (*path name*) menuju berkas target. Ketika tautan simbolik diakses, sistem operasi mengeksekusi operasi **Penyelesaian Tautan (*Resolve the Link*)** dengan menelusuri string jalur tersebut.

#### Bahaya *Dangling Pointer* dan Solusi Rekayasa
Masalah kritis pada graf asiklik terjadi ketika salah satu pengguna menghapus berkas bersama:
$$\text{dict menghapus berkas list} \implies \text{spell memiliki penunjuk kosong (*dangling pointer*)}$$
Jika berkas fisik langsung dihapus saat `dict` memanggil `delete`, maka penunjuk di direktori `spell` akan mereferensikan blok memori disk yang telah dialokasikan ke proses lain, mengakibatkan korupsi data parah.

Tiga solusi rekayasa untuk mengatasi isu ini:
1. **Penunjuk Balik (*Backpointers*):**
   Setiap berkas memelihara daftar penunjuk balik ke seluruh entri direktori yang menunjuk dirinya. Ketika berkas dihapus, sistem menelusuri penunjuk balik dan menghapus seluruh referensi. Kelemahan: ukuran rekaman metadata menjadi dinamis dan bervariasi (*variable-size records problem*).
2. **Penunjuk Balik Rantai Daisy (*Daisy Chain Organization*):**
   Menggunakan rantai senarai berkait (*linked list*) yang melingkar antar-entri direktori untuk menghemat memori.
3. **Pencacah Referensi (*Reference Count / Entry-Hold-Count* - Standar UNIX):**
   Metadata berkas (*inode*) menyimpan pencacah numerik integer non-negatif $R_{\text{count}}$:
   - Setiap pembuatan *hard link* baru: $R_{\text{count}} \leftarrow R_{\text{count}} + 1$.
   - Setiap pemanggilan penghapusan berkas (`unlink()`): $R_{\text{count}} \leftarrow R_{\text{count}} - 1$.
   - **Aturan Penghapusan Fisik:** Blok disk berkas dan inode-nya **hanya akan dibebaskan ke daftar blok bebas jika dan hanya jika $R_{\text{count}} = 0$**.

### 3.7 Struktur Direktori Graf Umum (*General Graph Directories*), Deteksi Siklus, dan *Garbage Collection*
Jika tautan simbolik atau direktori diizinkan dibuat tanpa restriksi asiklik, struktur direktori dapat bermutasi menjadi **Graf Umum (*General Graph Directory*)** yang memuat **siklus tertutup (*cycles*)**:

![[so-p11-general-graph-directory-cycles-11.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Struktur Direktori Graf Umum Berpotensi Siklus
> Diagram di atas mendemonstrasikan terbentuknya siklus tautan dalam sistem berkas:
> 1. **Jalur Siklik (*Cycle Formation*):** Direktori `avi` memuat subdirektori `book`, yang menunjuk kembali ke subdirektori `avi/count`. Subdirektori ini memiliki tautan balik yang membentuk lingkaran tak berujung.
> 2. **Dampak Kerusakan Sistem:**
>    - **Infinite Loop Traversal:** Utilitas pencarian berkas atau pencadangan (*backup utility*) yang menelusuri direktori secara rekursif akan terjebak dalam putaran tanpa henti (*infinite loop*), mengakibatkan sistem membeku (*hang*) atau memori stack meluap.
>    - **Pencacah Referensi Palsu (*Reference Count Leak*):** Siklus direktori yang saling menunjuk akan mempertahankan nilai $R_{\text{count}} > 0$ meskipun seluruh pengguna di luar siklus telah menghapus berkas induknya. Ruang disk ini menjadi sampah yang tidak pernah bisa dibebaskan oleh sistem berkas standar.

#### Strategi Penjaminan dan Penanganan Siklus
Untuk mencegah anomali di atas, sistem operasi menerapkan salah satu dari tiga strategi:
1. **Restriksi Arsitektur (Hanya Izinkan Tautan ke Berkas):**
   Sistem operasi secara mutlak melarang pembuatan *hard link* ke direktori (hanya berkas biasa yang boleh di-link). Tautan simbolik ke direktori diperbolehkan, tetapi algoritma traversal dibekali pendeteksi kedalaman. Aturan ini diterapkan secara ketat oleh sebagian besar varian sistem operasi UNIX/Linux modern.
2. **Algoritma Deteksi Siklus (*Cycle Detection Algorithm*):**
   Setiap kali pengguna menambahkan tautan baru, kernel menjalankan algoritma pelacakan graf (seperti algoritma pendeteksi siklus Floyd atau DFS berbasis pewarnaan simpul) untuk memastikan penambahan tautan tidak menghasilkan siklus. Kelemahan: memicu *overhead* komputasi yang tinggi pada sistem berkas berskala besar.
3. **Pengumpul Sampah (*Garbage Collection*):**
   Sistem operasi menjalankan rutin utilitas latar belakang berkala (analog dengan garbage collector pada Java). Rutin ini melakukan dua fase:
   - *Fase 1 (Mark):* Menandai seluruh berkas yang dapat dijangkau dari simpul akar (`root`).
   - *Fase 2 (Sweep):* Mengidentifikasi simpul yang tidak terjangkau (meskipun memiliki $R_{\text{count}} > 0$ akibat isolasi siklus) dan membebaskan blok disknya ke sistem.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#2. Metode Akses Berkas (*Access Methods*)|Sebelumnya: 2. Metode Akses Berkas (*Access Methods*)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#4. Pemasangan Sistem Berkas (*File-System Mounting*)|Selanjutnya: 4. Pemasangan Sistem Berkas (*File-System Mounting*)]]

---

## 4. Pemasangan Sistem Berkas (*File-System Mounting*)

### 4.1 Prinsip Kerja dan Peran Titik Pemasangan (*Mount Point*)
Sama halnya dengan program yang harus dimuat ke memori fisik sebelum dapat dieksekusi, suatu sistem berkas pada partisi penyimpanan harus **dipasang (*mounted*)** terlebih dahulu sebelum dapat dibaca atau dimanipulasi oleh proses sistem.

Konsep fundamental:
- **Titik Pemasangan (*Mount Point*):** Lokasi direktori pada hierarki pohon sistem berkas aktif tempat sistem berkas baru akan dicangkokkan. Biasanya berupa direktori kosong (misal: `/mnt`, `/media`, atau `/users/jane`).
- Sistem operasi memverifikasi integritas struktur volume (memeriksa *magic number*, membaca superblock, dan memastikan konsistensi partisi) sebelum mengizinkan proses mounting berhasil.

![[so-p11-file-system-mounting-before-after-12.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Kondisi Sistem Berkas Sebelum dan Sesudah Mounting
> Diagram di atas mengilustrasikan dua kondisi arsitektur pohon direktori:
> 1. **Panel (a) - Sistem Berkas Utama Eksisting:** Pohon sistem berkas utama yang sedang aktif berakar pada `/`, menaungi subdirektori `users`, yang membawahi subdirektori pengguna `bill` dan `fred`.
> 2. **Panel (b) - Sistem Berkas Mandiri pada Media Eksternal (Belum Terpasang / *Unmounted*):** Sistem berkas pada volume kedua yang independen, memiliki hierarki mandiri yang berakar pada direktori `sue` dan `jane`, serta subdirektori `prog` dan `doc`.
> 3. **Tindakan Mounting:** Panel (b) tidak dapat diakses sama sekali oleh proses di sistem hingga administrator menetapkan titik temu logis (*mount point*) untuk menyatukan kedua pohon tersebut ke dalam satu ruang nama global tunggal.

### 4.2 Semantik dan Implikasi Operasi Mounting pada Struktur Pohon Direktori

![[so-p11-mount-point-tree-detail-13.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Integrasi Pohon Sistem Berkas pada Titik Pemasangan
> Diagram di atas memvisualisasikan kondisi pasca-eksekusi perintah pemasangan (*post-mounting*):
> 1. **Penyatuan Topologi:** Volume eksternal pada Gambar 11-11(b) berhasil dipasang tepat pada titik pemasangan:
>    $$\text{Mount Point} = \text{/users/jane}$$
> 2. **Transparansi Akses:** Pengguna kini dapat mengakses subdirektori `prog` dan `doc` milik Jane secara transparan melalui jalur alamat tunggal:
>    $$\text{Path Baru} = \text{/users/jane/prog/doc}$$
> 3. **Semantik Penutupan Direktori Eksisting (*Hiding Existing Files*):**
>    Jika direktori yang dijadikan *mount point* (`/users/jane`) sebelumnya telah berisi berkas lokal sebelum proses pemasangan dilakukan, maka berkas-berkas lama tersebut **akan disembunyikan sementara oleh sistem operasi**. Selama volume baru terpasang, penelusuran ke `/users/jane` akan dialihkan kernel ke akar sistem berkas baru. Berkas lama akan muncul kembali dalam kondisi utuh saat volume tersebut dilepas (*unmounted*).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)|Sebelumnya: 3. Struktur Disk dan Organisasi Direktori (*Disk & Directory Structure*)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi|Selanjutnya: 5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi]]

---

## 5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi

### 5.1 Berbagi Berkas pada Lingkungan Multi-Pengguna (UID, GID, Owner, Group)
Pada sistem operasi modern yang mendukung banyak pengguna (*multi-user systems*), mekanisme berbagi berkas wajib dimediasi oleh skema otentikasi dan otorisasi yang ketat:
- **User IDs (UID):** Bilangan integer unik yang mengidentifikasi setiap pengguna secara personal. Setiap berkas memiliki atribut **Owner** yang mencatat UID pemiliknya. Izin individual diberlakukan berdasarkan UID ini.
- **Group IDs (GID):** Bilangan unik yang mengelompokkan sekumpulan pengguna dengan hak istimewa sejenis (misal: grup `mahasiswa`, grup `dosen`, grup `sudo`). Setiap berkas memiliki atribut **Group** yang mencatat GID asosiasinya. Anggota grup yang sama mendapatkan hak akses kolektif.

### 5.2 Arsitektur Sistem Berkas Jarak Jauh (*Remote File Systems*: NFS dan CIFS/SMB)
Kemajuan jaringan komputer memungkinkan akses sistem berkas melintasi batas fisik mesin:
1. **Metode Manual:** Pengguna secara eksplisit mentransfer berkas menggunakan protokol seperti FTP (*File Transfer Protocol*) atau SFTP/SCP.
2. **Metode Otomatis / Transparan (Sistem Berkas Terdistribusi / *Distributed File Systems*):**
   Sistem operasi mengadopsi model **Klien-Server (*Client-Server Model*)**: mesin klien memasang (*mount*) direktori sistem berkas yang berlokasi fisik di server jarak jauh ke dalam hierarki direktori lokal klien. Panggilan sistem lokal (`read()`, `write()`) dicegat kernel dan diterjemahkan secara transparan menjadi panggilan prosedur jarak jauh (**Remote Procedure Call / RPC**).
   - **Network File System (NFS):** Protokol standar terbuka untuk lingkungan UNIX dan Linux yang dikembangkan oleh Sun Microsystems.
   - **Common Internet File System (CIFS) / Server Message Block (SMB):** Protokol berbagi berkas standar pada sistem operasi keluarga Microsoft Windows.

### 5.3 Sistem Penamaan Terdistribusi (*Distributed Naming Services*: LDAP, Active Directory)
Tantangan terbesar sistem berkas jarak jauh adalah konsistensi identitas: UID 1001 pada Klien A tidak boleh merujuk ke orang yang berbeda dengan UID 1001 pada Server B. Oleh karena itu, diterapkan **Layanan Penamaan Terdistribusi (*Distributed Information Systems / Naming Services*)**:
- **LDAP (*Lightweight Directory Access Protocol*):** Protokol standar industri untuk kueri dan modifikasi layanan direktori berbasis X.500.
- **Microsoft Active Directory:** Menggabungkan LDAP, Kerberos, dan DNS untuk mengelola otentikasi terpusat, kontrol akses, dan kebijakan keamanan di seluruh domain enterprise.
- **NIS (*Network Information Service*) & DNS:** Layanan resolusi nama host dan distribusi kredensial pada arsitektur jaringan UNIX tradisional.

### 5.4 Penanganan Modus Kegagalan (*Failure Modes*): *Stateful* vs *Stateless Protocol*
Sistem berkas lokal hanya rentan terhadap kegagalan korupsi struktur media disk fisik (kerusakan *metadata*). Namun, sistem berkas jarak jauh menghadapi modus kegagalan baru:
$$\text{Modus Kegagalan Remote} = \text{Kegagalan Jaringan (*Network Partition*)} + \text{Kerusakan Server (*Server Crash*)}$$

Arsitektur protokol pemulihan dibedakan menjadi dua paradigma:

| Parameter Komparasi | Protokol Berstatus (*Stateful Protocol*) | Protokol Nir-Status (*Stateless Protocol*, misal NFSv3) |
| :--- | :--- | :--- |
| **Penyimpanan Status Klien** | Server mencatat informasi setiap berkas terbuka, posisi offset penunjuk, dan status kunci proses klien. | Server **tidak menyimpan informasi status sesi apa pun** di memori; setiap permintaan bersifat mandiri. |
| **Muatan Paket Request** | Cukup mengirimkan *handle* dan jumlah bita yang diminta (ukuran paket kecil). | Setiap permintaan wajib memuat identitas pengguna lengkap, token otentikasi, *file handle*, dan offset byte absolut. |
| **Pemulihan Pasca-Crash** | Kompleks; membutuhkan protokol jabat tangan pemulihan (*recovery protocol*) untuk merestorasi status kunci setelah server reboot. | **Sangat mudah dan transparan**; ketika server menyala kembali (*reboot*), klien cukup mengulang *request* tanpa tahu server sempat mati. |
| **Tingkat Keamanan** | Lebih tinggi; verifikasi status dilakukan secara terpusat pada koneksi awal. | Lebih rentan terhadap *spoofing* paket jika transmisi RPC tidak dienkripsi secara kriptografis. |

### 5.5 Semantik Konsistensi (*Consistency Semantics*): UFS vs AFS Session Semantics
**Semantik Konsistensi (*Consistency Semantics*)** menetapkan aturan baku kapan modifikasi data yang ditulis oleh satu proses ke berkas bersama akan dapat dilihat oleh proses-proses lain yang sedang mengakses berkas tersebut:

1. **Semantik Sistem Berkas UNIX (*UNIX File System / UFS Semantics*):**
   - **Visibilitas Instan:** Penulisan data ke berkas terbuka langsung terlihat seketika (*visible immediately*) oleh seluruh proses lain yang sedang membuka berkas yang sama.
   - **Berbagi Penunjuk (*Shared File Pointer*):** Mengizinkan beberapa proses berbagi penunjuk posisi berkas yang sama secara konkuren, menghasilkan aliran pembacaan/penulisan bersilangan.
   - *Konsekuensi:* Menuntut penegakan kunci dan sinkronisasi memori buffer cache yang sangat ketat pada kernel lokal.
2. **Semantik Andrew File System (*AFS Session Semantics*):**
   - **Semantik Sesi (*Session Semantics*):** Perubahan data yang ditulis oleh suatu proses **TIDAK langsung terlihat** oleh proses lain selama sesi berlangsung.
   - **Pembaruan Pasca-Tutup:** Modifikasi berkas baru diekspor ke server dan hanya akan dapat dilihat oleh sesi-sesi baru yang dibuka **setelah proses penulis menutup berkas (*close*) secara resmi**.
   - *Konsekuensi:* Sangat ideal untuk sistem terdistribusi berskala masif karena meminimalkan lalu lintas jaringan I/O secara drastis melalui mekanisme *local disk caching*.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#4. Pemasangan Sistem Berkas (*File-System Mounting*)|Sebelumnya: 4. Pemasangan Sistem Berkas (*File-System Mounting*)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#6. Proteksi Sistem Berkas (*File-System Protection*)|Selanjutnya: 6. Proteksi Sistem Berkas (*File-System Protection*)]]

---

## 6. Proteksi Sistem Berkas (*File-System Protection*)

### 6.1 Domain Proteksi dan Jenis Hak Akses
Sistem berkas harus menjaga integritas dan kerahasiaan data dari gangguan tidak sah maupun kerusakan program yang tidak disengaja. Pemilik berkas (*owner*) harus memiliki kendali mutlak untuk menentukan:
- **Tindakan apa yang boleh dilakukan (*What can be done*):**
  - **Read ($r$):** Membaca isi bita data berkas.
  - **Write ($w$):** Menulis, memperbarui, atau menimpa muatan berkas.
  - **Execute ($x$):** Memuat berkas ke memori utama dan mengeksekusinya sebagai program mesin.
  - **Append ($a$):** Menulis data baru terbatas hanya pada ujung akhir berkas tanpa mengubah data sebelumnya.
  - **Delete ($d$):** Menghapus berkas dari direktori dan membebaskan blok disknya.
  - **List ($l$):** Menelusuri dan melihat daftar nama berkas di dalam sebuah direktori.
- **Oleh siapa tindakan itu boleh dilakukan (*By whom*):** Mengatur subjek pengguna atau entitas proses yang memegang hak tersebut.

### 6.2 Skema Proteksi UNIX: 3 Kelas Pengguna dan Notasi Izin Oktal
Penerapan Daftar Kontrol Akses (*Access-Control List* / ACL) murni yang mencantumkan nama setiap pengguna secara eksplisit menimbulkan beban memori yang besar (*variable-length directory entries*). Oleh karena itu, sistem operasi UNIX dan Linux memelopori skema ringkas yang memadatkan proteksi ke dalam **3 kelas pengguna**:

$$\text{Kelas Pengguna} = \text{Owner (Pemilik)} \;|\; \text{Group (Kelompok)} \;|\; \text{Public / Others (Publik)}$$

Setiap kelas memiliki 3 bit kontrol akses dasar: **$r$ (Read)**, **$w$ (Write)**, dan **$x$ (Execute)**. Struktur ini membentuk bilangan biner 3-bit dengan rentang nilai oktal $0$ hingga $7$:

$$P_{\text{oktal}} = (b_r \times 2^2) + (b_w \times 2^1) + (b_x \times 2^0) = 4b_r + 2b_w + 1b_x$$
*Keterangan:*
- $b_r \in \{0, 1\}$ : Bit izin membaca (bobot nilai desimal = $4$).
- $b_w \in \{0, 1\}$ : Bit izin menulis/memodifikasi (bobot nilai desimal = $2$).
- $b_x \in \{0, 1\}$ : Bit izin mengeksekusi program atau menelusuri direktori (bobot nilai desimal = $1$).

![[so-p11-unix-access-classes-chmod-14.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Dekomposisi Perintah `chmod 761` dan Perubahan Grup UNIX
> Diagram di atas membedah translasi matematis konfigurasi hak akses berkas:
> 1. **Dekomposisi Triad Bit Oktal:**
>    - **Owner Access ($7_{10} = 111_2 \implies \text{RWX}$):** Pemilik berkas memiliki hak penuh untuk membaca ($4$), menulis ($2$), dan mengeksekusi ($1$).
>    - **Group Access ($6_{10} = 110_2 \implies \text{RW-}$):** Anggota grup memiliki hak membaca ($4$) dan menulis ($2$), namun dilarang mengeksekusi berkas ($0$).
>    - **Public Access ($1_{10} = 001_2 \implies \text{--X}$):** Pengguna luar publik hanya diizinkan mengeksekusi berkas ($1$), dilarang membaca ($0$) maupun mengubah ($0$) berkas.
> 2. **Sintaks Administrasi Berkas:**
>    - Perintah `chmod 761 game`: Menerapkan bitmask $761_8$ secara atomik ke simpul inode berkas `game`.
>    - Perintah `chgrp G game`: Mengikatkan berkas `game` ke kelompok pengguna unik bernama `G`.

### 6.3 Daftar Kontrol Akses Lanjutan (*Access-Control Lists* / ACL) pada Windows & Linux
Meskipun skema 9-bit UNIX sangat efisien, skema tersebut tidak cukup ekspresif untuk sistem korporat modern (misal: memberikan hak baca kepada Bob, hak tulis kepada Alice, dan melarang Charlie, padahal ketiganya berada di grup yang sama). Sistem operasi modern mengimplementasikan **Daftar Kontrol Akses Terperinci (*Full Access-Control Lists*)**:

![[so-p11-windows-access-control-list-gui-15.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Pengelolaan ACL pada Antarmuka Windows 7
> Antarmuka properti berkas `ListPanel.java` di atas memperlihatkan arsitektur keamanan Windows NT Security Descriptor:
> 1. **Komponen Pengguna & Objek:** Menampilkan daftar *Security Identifiers* (SID) grup dan akun: `SYSTEM`, `Gregory G. Gagne`, `Guest`, `FileAdmins`, dan `Administrators`.
> 2. **Matriks Granularitas Izin (*Access Mask*):**
>    Tersedia dua kolom diskrit: **Allow** (Izinkan) dan **Deny** (Tolak). Operasi dibagi ke tingkat granular: *Full control*, *Modify*, *Read & execute*, *Read*, *Write*, dan *Special permissions*.
> 3. **Prinsip Evaluasi Keamanan Windows:** Aturan **Deny** selalu dievaluasi terlebih dahulu dan memiliki preseden mutlak dibandingkan aturan **Allow**. Jika akun `Guest` memiliki hak *Allow Read* dari suatu grup tetapi menerima *Deny Read* secara langsung, akses pembacaan akan ditolak seketika oleh kernel Security Reference Monitor (SRM).

### 6.4 Anatomi Teknis Output Perintah UNIX `ls -l`
Perintah antarmuka baris teks UNIX `ls -l` menyajikan rincian metadata lengkap dari struktur direktori:

![[so-p11-unix-sample-directory-listing-16.png]]

> [!info] Analisis Teknis Komprehensif Diagram: Contoh Daftar Direktori UNIX
> Tampilan terminal di atas mendemonstrasikan bagaimana sistem berkas UNIX mengekspos atribut dan izin berkas:
> 1. **Kolom 1 - Mode Berkas (10 Karakter):**
>    - Karakter ke-1: Indikator tipe berkas (`-` untuk berkas reguler, `d` untuk direktori).
>    - Karakter ke-2 s.d. 4: Triad hak akses **Owner** (`rwx`).
>    - Karakter ke-5 s.d. 7: Triad hak akses **Group** (`rwx`).
>    - Karakter ke-8 s.d. 10: Triad hak akses **Public/Others** (`rwx`).
>    - *Contoh Analisis Baris:*
>      - `drwxrwxr-x`: Direktori (`d`), Owner = `rwx` ($7$), Group = `rwx` ($7$), Public = `r-x` ($5$).
>      - `-rw-r--r--`: Berkas reguler (`-`), Owner = `rw-` ($6$), Group = `r--` ($4$), Public = `r--` ($4$).
> 2. **Kolom 2 - Pencacah Tautan Keras (*Hard Link Count*):**
>    Menunjukkan berapa banyak entri direktori yang menunjuk ke *inode* berkas tersebut ($R_{\text{count}}$). Direktori `doc/` bernilai $2$ (ditunjuk oleh direktori induk dan dirinya sendiri via `.`), sedangkan direktori `private/` bernilai $5$.
> 3. **Kolom 3 & 4 - Identitas Pemilik & Kelompok:** Pemilik berkas (`pbg`) dan nama grup terikat (`staff`, `student`, `faculty`).
> 4. **Kolom 5 - Ukuran Berkas (*File Size*):** Panjang muatan data dalam satuan bita fisik (misal berkas biner `program` berukuran $20.471\text{ bytes}$).
> 5. **Kolom 6 s.d. 8 - Stempel Waktu Modifikasi Terakhir:** Tanggal dan jam terakhir kali isi berkas mengalami perubahan fisik (misal: `Feb 24 2003`).
> 6. **Kolom 9 - Nama Berkas Simbolik:** Identifier nama berkas (`intro.ps`, `program.c`, `lib/`, `mail/`).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi|Sebelumnya: 5. Berbagi Berkas (*File Sharing*) & Sistem Berkas Terdistribusi]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🧠 Bank Flashcard & Active Recall|Selanjutnya: 🧠 Bank Flashcard & Active Recall]]

---

## 🧠 Bank Flashcard & Active Recall

#flashcards/sistem-operasi/p11

Apa definisi formal dari berkas (file) dalam rekayasa sistem operasi?::Koleksi informasi logis terkait yang diberi nama (named collection of related information) dan disimpan secara persisten pada media penyimpanan sekunder tak-volatil.

Apa yang dimaksud dengan konsep contiguous logical address space pada berkas?::Data berkas dialamatkan secara linear dan bersambung dari bita $0$ hingga bita $(\text{Size} - 1)$, terabstraksi penuh dari lokasi blok fisik disk yang mungkin tersebar acak.

Sebutkan 7 atribut berkas standar yang dikelola di dalam struktur direktori sistem operasi!
?
1. Name: Nama berkas dalam format human-readable.
2. Identifier: Nomor tag unik (inode number) non-human-readable di dalam sistem berkas.
3. Type: Informasi tipe ekstensi berkas.
4. Location: Penunjuk (pointer) ke blok fisik disk tempat berkas disimpan.
5. Size: Ukuran berkas saat ini dalam satuan bita atau blok disk.
6. Protection: Kendali hak akses (read, write, execute).
7. Time, Date, and User ID: Stempel waktu pembuatan, modifikasi, akses, dan identitas kepemilikan.

Apa perbedaan mendasar antara operasi truncate dengan delete pada berkas?::Delete menghapus entri direktori dan membebaskan seluruh blok disk, sedangkan truncate mengosongkan ukuran berkas menjadi $0$ bita dan membebaskan blok data disk TETAPI tetap mempertahankan seluruh atribut metadata berkas pada direktori.

Jelaskan pemisahan peran antara Per-Process Open-File Table dan System-Wide Open-File Table!
?
1. Per-Process Open-File Table: Menyimpan informasi spesifik proses pengguna, seperti file pointer (current offset) dan mode akses lokal.
2. System-Wide Open-File Table: Menyimpan entri tunggal global untuk setiap berkas yang aktif, memuat cache lokasi blok disk (inode), status kunci, dan pencacah file-open count.

Apa fungsi dari pencacah file-open count pada tabel berkas terbuka sistem-luas?::Menghitung berapa banyak proses yang sedang membuka berkas tersebut secara simultan; entri metadata pada tabel sistem-luas hanya akan dihapus jika file-open count mencapai nilai $0$.

Bandingkan karakteristik mekanisme Shared Lock dan Exclusive Lock pada penguncian berkas!
?
1. Shared Lock (Reader Lock): Beberapa proses dapat memegang kunci ini secara konkuren untuk membaca berkas bersamaan; memblokir permintaan exclusive lock.
2. Exclusive Lock (Writer Lock): Hanya satu proses tunggal yang boleh memegang kunci untuk menulis data; memblokir seluruh proses lain baik yang meminta shared maupun exclusive lock.

Dalam penguncian berkas, pada skema ==mandatory locking== sistem operasi secara otomatis menolak akses proses yang melanggar kunci, sedangkan pada skema ==advisory locking== sistem operasi membiarkan proses memeriksa status kunci secara kooperatif tanpa pemaksaan otomatis oleh kernel.

Bagaimana formula matematis penentuan offset byte fisik untuk rekaman logis ke-$n$ pada metode Direct Access?::$$\text{Offset Byte} = n \times L_{\text{record}}$$ di mana $n$ adalah nomor blok/rekaman relatif dan $L_{\text{record}}$ adalah panjang rekaman tetap dalam bita.

Bagaimana arsitektur IBM ISAM (Indexed Sequential-Access Method) mempercepat pencarian data skala besar?::Menggunakan indeks hierarkis dua tingkat: Master Index kecil yang disimpan di RAM utama menunjuk ke blok-blok Secondary Index pada disk, yang kemudian mengarahkan ke data rekaman aktual tanpa memerlukan pembacaan disk sekuensial penuh.

Apa perbedaan antara partisi disk bertipe raw dan cooked?::Partisi raw digunakan secara mentah tanpa sistem berkas (digunakan oleh swap space atau database engine untuk bypass overhead OS), sedangkan partisi cooked telah diformat dengan struktur sistem berkas (tabel direktori, alokasi blok, superblock).

Sebutkan 2 kelemahan fatal dari struktur direktori tingkat tunggal (Single-Level Directory)!
?
1. Naming Problem: Terjadi tabrakan nama (name collision) global karena semua pengguna berbagi satu direktori; tidak boleh ada dua berkas dengan nama yang sama.
2. Grouping Problem: Pengguna tidak dapat mengelompokkan berkas secara logis berdasarkan subjek, proyek, atau mata kuliah.

Dalam struktur direktori graf asiklik, fenomena di mana satu berkas fisik yang sama memiliki dua atau lebih nama jalur akses yang berbeda disebut ==aliasing==.

Apa ancaman utama penghapusan berkas pada graf asiklik dan bagaimana standar UNIX menanganinya?::Ancaman dangling pointer (penunjuk kosong ke blok disk yang telah dibebaskan). Standar UNIX menanganinya menggunakan Reference Count ($R_{\text{count}}$); blok disk dan inode hanya dihapus secara fisik jika $R_{\text{count}} = 0$.

Mengapa siklus direktori pada General Graph Directory berbahaya bagi utilitas traversal sistem operasi?
?
1. Infinite Loop: Algoritma pencarian atau pencadangan (backup) rekursif akan terjebak dalam putaran tanpa henti.
2. Memory Leak pada Disk: Siklus referensi yang saling menunjuk mempertahankan $R_{\text{count}} > 0$ selamanya, sehingga ruang disk tidak pernah dapat dibebaskan meskipun telah diisolasi dari pengguna.

Apa yang terjadi pada berkas-berkas lokal yang berada di dalam direktori mount point ketika sistem berkas baru dipasang (mounted)?::Berkas-berkas lokal lama disembunyikan sementara oleh sistem operasi selama volume eksternal terpasang, dan akan muncul kembali secara utuh saat volume tersebut di-unmount.

Bandingkan konsistensi penulisan berkas bersama pada UNIX File System (UFS) dan Andrew File System (AFS)!
?
1. UFS Semantics: Penulisan ke berkas terbuka terlihat secara instan (immediately visible) oleh seluruh proses lain yang membuka berkas yang sama.
2. AFS Session Semantics: Penulisan data bersifat privat dalam sesi lokal dan HANYA terlihat oleh sesi lain yang dibuka setelah proses penulis menutup (close) berkas tersebut secara resmi.

Berapa nilai oktal izin akses UNIX jika Owner memiliki izin baca, tulis, eksekusi; Group memiliki izin baca dan tulis; serta Public hanya memiliki izin baca?::$764_8$, dengan rincian Owner = $4+2+1 = 7$, Group = $4+2+0 = 6$, dan Public = $4+0+0 = 4$.

Pada output perintah UNIX `ls -l`, karakter pertama `d` menandakan objek berupa ==direktori==, sedangkan tanda `-` menandakan objek berupa ==berkas reguler==.

> [!navigasi] Navigasi Subbab
> ⬅️ [[#6. Proteksi Sistem Berkas (*File-System Protection*)|Sebelumnya: 6. Proteksi Sistem Berkas (*File-System Protection*)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Selanjutnya: 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]]

---

## 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)

### Soal 1 (Konseptual: Karakteristik Atribut & Operasi Berkas)
Di antara pilihan berikut, manakah pernyataan yang **PALING TEPAT** mengenai atribut berkas dan operasi pemotongan (*truncate*) pada sistem berkas modern?
A. Atribut *identifier* adalah nama berkas teks yang diberikan oleh pengguna agar mudah dibaca oleh manusia.  
B. Operasi *truncate* menghapus seluruh atribut berkas dari direktori serta membebaskan seluruh ruang blok disknya.  
C. Operasi *truncate* menyetel panjang berkas menjadi $0$ bita dan melepaskan blok data disknya, namun tetap mempertahankan atribut dan metadata berkas pada struktur direktori.  
D. Struktur direktori disimpan murni di dalam memori utama (RAM) dan tidak pernah dituliskan ke media penyimpanan disk fisik.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 1
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **Operasi Truncate:** Didefinisikan sebagai operasi yang mengosongkan isi muatan berkas tanpa menghapus eksistensi berkas itu sendiri. Panjang berkas (*file length/size*) direset menjadi $0$, dan seluruh blok data disk fisik yang sebelumnya dialokasikan dikembalikan ke daftar blok bebas (*free-space list*). Namun, simpul atribut berkas (seperti nama, kepemilikan, stempel waktu, dan matriks proteksi) **tetap dipertahankan secara utuh** di dalam struktur direktori disk.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A **salah**: Atribut yang mudah dibaca manusia adalah *Name*, sedangkan *Identifier* berupa angka/tag biner internal (misal nomor *inode*).
> - Opsi B **salah**: Menghapus atribut dan entri direktori adalah definisi dari operasi *Delete*, bukan *Truncate*.
> - Opsi D **salah**: Struktur direktori wajib menetap secara persisten di media disk sekunder agar tidak hilang saat komputer dimatikan (*non-volatile*).

---

### Soal 2 (Konseptual: Model Penguncian Berkas)
Sebuah sistem operasi menerapkan penguncian berkas (*file locking*). Aplikasi basis data ingin memastikan bahwa proses pelaporan dapat membaca berkas tanpa terganggu oleh proses lain yang sedang mengubah data, sementara beberapa proses pelaporan lain dapat membaca secara serentak. Jenis penguncian dan skema penegakan apakah yang harus dipilih?
A. Kunci Eksklusif (*Exclusive Lock*) dengan penegakan *Advisory Locking*.  
B. Kunci Bersama (*Shared Lock*) dengan penegakan *Mandatory Locking*.  
C. Kunci Bersama (*Shared Lock*) dengan penegakan *Advisory Locking* tanpa pengecekan.  
D. Kunci Eksklusif (*Exclusive Lock*) dengan penegakan *Mandatory Locking*.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 2
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Pemilihan Tipe Kunci:** Persyaratan menyatakan "beberapa proses pelaporan dapat membaca secara serentak" dan "tidak terganggu oleh proses yang mengubah data". Sifat ini persis merupakan definisi dari **Kunci Bersama (*Shared Lock*)**, di mana banyak proses pembaca (*readers*) diizinkan mengakses data bersamaan, tetapi secara mutlak mencegah perolehan kunci penulis (*writer / exclusive lock*).
> 2. **Pemilihan Penegakan Kunci:** Persyaratan "memastikan tanpa terganggu" menuntut sistem operasi menjamin secara deterministik agar tidak ada proses luar liar yang menembus penulisan data tanpa izin. Penegakan otomatis ini hanya dijamin oleh skema **Penguncian Wajib (*Mandatory Locking*)**.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A dan D **salah**: Kunci eksklusif akan memblokir proses pembaca lain sehingga pembacaan serentak antar-proses pelaporan menjadi mustahil.
> - Opsi C **salah**: Skema *advisory locking* tanpa disiplin pengecekan kooperatif rawan disusupi oleh proses penulis nakal yang langsung memanggil sistem `write()`.

---

### Soal 3 (Konseptual: Topologi Direktori & Aliasing)
Pada struktur direktori Graf Asiklik (*Acyclic-Graph Directories*), fenomena *aliasing* memberikan manfaat kolaborasi tetapi memicu kerentanan kritis jika tidak ditangani dengan benar. Manakah risiko utama yang timbul ketika berkas bersama dihapus tanpa mekanisme penanganan khusus?
A. Terjadinya putaran rekursif tak terhingga (*infinite loop*) saat penelusuran berkas.  
B. Kegagalan alokasi memori tabel berkas terbuka sistem (*open-file table overflow*).  
C. Terbentuknya penunjuk kosong (*dangling pointer*) yang menunjuk ke blok disk yang telah dibebaskan.  
D. Berkas secara otomatis terkonversi menjadi direktori graf umum.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 3
> **Kunci: C**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - Pada graf asiklik, beberapa entri direktori dapat menunjuk ke satu berkas fisik yang sama (*shared file*). Jika Pengguna A menghapus berkas tersebut dan sistem langsung membebaskan blok fisiknya, maka entri pada direktori Pengguna B masih menyimpan alamat blok disk lama tersebut. Entri ini menjadi **penunjuk kosong / tergantung (*dangling pointer*)**. Jika blok tersebut kemudian dialokasikan untuk berkas baru milik Pengguna C, Pengguna B secara tidak sengaja dapat membaca atau menimpa data rahasia Pengguna C.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A **salah**: *Infinite loop* adalah risiko yang melekat pada Graf Umum (*General Graph* yang memiliki siklus), bukan graf asiklik (*acyclic* secara definisi tidak memiliki siklus).
> - Opsi B dan D **salah**: Fenomena *aliasing* tidak memengaruhi kapasitas tabel berkas terbuka secara abnormal dan tidak mengubah definisi struktur graf menjadi umum.

---

### Soal 4 (Konseptual: Semantik Konsistensi Berkas Bersama)
Perbedaan arsitektural yang paling mendasar antara semantik konsistensi UNIX File System (UFS) dan Andrew File System (AFS) pada lingkungan berbagi berkas konkuren adalah:
A. UFS menggunakan protokol nir-status (*stateless*), sedangkan AFS berbasis protokol berstatus (*stateful*).  
B. UFS menerapkan visibilitas seketika (*immediate write visibility*), sedangkan AFS menerapkan semantik sesi (*session semantics*) di mana modifikasi hanya terlihat setelah berkas ditutup.  
C. UFS hanya mengizinkan akses sekuensial, sedangkan AFS mendukung akses langsung secara penuh.  
D. UFS melarang tautan keras (*hard links*), sedangkan AFS mewajibkan tautan simbolik.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 4
> **Kunci: B**
> 
> **Langkah Pengerjaan & Landasan Teori:**
> - **UFS Semantics:** Dirancang untuk sistem lokal/tersentralisasi di mana penulisan data oleh suatu proses yang membuka berkas langsung terlihat seketika (*visible immediately*) oleh proses lain yang membuka berkas yang sama pada saat itu juga.
> - **AFS Session Semantics:** Dirancang untuk sistem terdistribusi skala luas (*wide-area network*). Penulisan data dilakukan ke cache lokal klien dan perubahan tersebut hanya disinkronisasi ke server pusat saat berkas ditutup (*close*). Proses lain hanya akan melihat versi baru tersebut jika mereka membuka sesi berkas baru setelah penutupan tersebut terjadi.
> 
> **Analisis Jebakan & Opsi Lain:**
> - Opsi A **salah**: Baik UFS maupun AFS memiliki komponen stateful; protokol nir-status murni adalah karakteristik NFSv3.
> - Opsi C dan D **salah**: Tidak ada hubungan antara metode akses sekuensial/langsung atau jenis link dengan definisi semantik konsistensi penulisan data.

---

### Soal 5 (Hitungan & Tracing: Kalkulasi Hak Akses UNIX & Bitmask Oktal)
Sebuah berkas skrip otomasi sistem `/opt/scripts/deploy.sh` memiliki hak akses awal `0755` (oktal). Tim pengembang sistem ingin mengubah aturan keamanan dengan kriteria baru:
1. **Owner:** Tetap memiliki hak penuh (Read, Write, Execute).
2. **Group:** Hanya boleh membaca (*Read*) dan mengeksekusi (*Execute*), hak menulis dicabut.
3. **Public/Others:** Dilarang secara mutlak melakukan operasi apa pun (seluruh hak akses dicabut).

Tentukan:
a) Notasi string izin akses awal dan izin akses baru (format 9 karakter `rwx`).  
b) Nilai numerik oktal baru untuk perintah `chmod`.  
c) Jika sistem memiliki nilai `umask 0027`, bagaimanakah representasi izin bawaan berkas reguler yang baru dibuat?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 5
> **Kunci:**
> a) Izin awal: `rwxr-xr-x`, Izin baru: `rwxr-x---`  
> b) Nilai numerik oktal: `750` (Perintah: `chmod 750 /opt/scripts/deploy.sh`)  
> c) Izin default berkas baru: `0640` (string: `rw-r-----`)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Triad Bit Oktal Awal ($0755_8$):**
>    - Owner = $7_{10} = 4 + 2 + 1 \implies \text{rwx}$
>    - Group = $5_{10} = 4 + 0 + 1 \implies \text{r-x}$
>    - Public = $5_{10} = 4 + 0 + 1 \implies \text{r-x}$
>    - String awal = `rwxr-xr-x`
> 
> 2. **Formulasi Triad Bit Oktal Baru:**
>    - **Owner:** Read ($4$) + Write ($2$) + Execute ($1$) $= 7$ (`rwx`)
>    - **Group:** Read ($4$) + Write ($0$) + Execute ($1$) $= 5$ (`r-x`)
>    - **Public:** Read ($0$) + Write ($0$) + Execute ($0$) $= 0$ (`---`)
>    - Nilai oktal baru = **`750`** $\implies$ string baru = **`rwxr-x---`**
> 
> 3. **Kalkulasi Bawaan dengan Umask (`umask 0027`):**
>    Standar izin maksimum berkas reguler baru di UNIX adalah `0666` (`rw-rw-rw-`).
>    Rumus penyaringan umask matematis bitwise:
>    $$\text{Izin Efektif} = \text{Default (0666)} \ \& \ (\sim \text{Umask (0027)})$$
>    - Default: $666_8 = (110)(110)(110)_2$
>    - Umask: $027_8 = (000)(010)(111)_2$
>    - Inversi Umask ($\sim \text{Umask}$): $(111)(101)(000)_2$
>    - Operasi AND:
>      $$\begin{aligned}
>      \text{Owner} &: 110_2 \ \& \ 111_2 = 110_2 = 6_{10} \ (\text{rw-}) \\
>      \text{Group} &: 110_2 \ \& \ 101_2 = 100_2 = 4_{10} \ (\text{r--}) \\
>      \text{Public} &: 110_2 \ \& \ 000_2 = 000_2 = 0_{10} \ (\text{---})
>      \end{aligned}$$
>    - Hasil akhir: **`0640`** (`rw-r-----`).

---

### Soal 6 (Hitungan & Tracing: Pemetaan Alamat Berkas Akses Langsung)
Sebuah berkas basis data transaksi perbankan diorganisir menggunakan metode **Direct Access** dengan rekaman logis berukuran tetap (*fixed-length record*) $L_{\text{record}} = 512\text{ bita}$. Ukuran blok fisik penyimpanan pada disk sekunder adalah $4.096\text{ bita}$ ($4\text{ KB}$).
Sebuah transaksi menuntut pembaruan data pada **rekaman logis relatif ke-$73$** ($n = 73$, penomoran berbasis nol $0, 1, 2, \dots$).
Hitunglah:
a) Offset byte absolut di dalam berkas tempat rekaman tersebut bermula.  
b) Nomor blok fisik disk relatif (dimulai dari indeks $0$) yang memuat rekaman tersebut.  
c) Offset byte internal di dalam blok disk tersebut tempat rekaman ke-$73$ berada.

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 6
> **Kunci:**
> a) Offset byte absolut = $37.376\text{ bita}$  
> b) Nomor blok disk relatif = Blok ke-$9$  
> c) Offset internal di dalam blok = $512\text{ bita}$
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Perhitungan Offset Byte Absolut:**
>    Mengacu pada formula pemetaan berkas akses langsung:
>    $$\text{Offset Byte} = n \times L_{\text{record}}$$
>    $$\text{Offset Byte} = 73 \times 512\text{ bita} = 37.376\text{ bita}$$
> 
> 2. **Perhitungan Nomor Blok Disk Relatif:**
>    Diketahui ukuran satu blok disk $S_{\text{block}} = 4.096\text{ bita}$.
>    Banyaknya rekaman yang dapat ditampung dalam satu blok disk utuh:
>    $$\text{Kapasitas Blok} = \frac{S_{\text{block}}}{L_{\text{record}}} = \frac{4096}{512} = 8\text{ rekaman per blok}$$
>    Nomor blok disk dihitung melalui pembagian integer (*floor division*):
>    $$\text{Nomor Blok} = \left\lfloor \frac{\text{Offset Byte}}{S_{\text{block}}} \right\rfloor = \left\lfloor \frac{37376}{4096} \right\rfloor = \lfloor 9,125 \rfloor = 9$$
>    *(Atau secara ekuivalen: $\lfloor \frac{n}{8} \rfloor = \lfloor \frac{73}{8} \rfloor = 9$).*
> 
> 3. **Perhitungan Offset Internal Blok Disk:**
>    Sisa pembagian (*modulo*) menentukan posisi relatif di dalam blok disk terpilih:
>    $$\text{Offset Internal} = \text{Offset Byte} \pmod{S_{\text{block}}} = 37376 \pmod{4096} = 512\text{ bita}$$
>    *(Atau via nomor rekaman: $(73 \pmod 8) \times 512 = 1 \times 512 = 512\text{ bita}$).* Rekaman ke-$73$ merupakan rekaman kedua (indeks $1$) pada blok ke-$9$.

---

### Soal 7 (Hitungan & Tracing: Penelusuran Siklus Hidup Reference Count Inode)
Perhatikan urutan pemanggilan sistem shell UNIX berikut yang dieksekusi secara berurutan pada direktori kerja:
```bash
touch dokumen.txt            # Baris 1
ln dokumen.txt hardlink1.txt # Baris 2
ln -s dokumen.txt softlink.txt # Baris 3
ln dokumen.txt hardlink2.txt # Baris 4
rm dokumen.txt               # Baris 5
rm hardlink1.txt             # Baris 6
```
Tentukan nilai **Reference Count ($R_{\text{count}}$)** pada simpul *inode* fisik berkas asli setelah setiap baris dieksekusi, dan jelaskan status keterbacaan data melalui `softlink.txt` serta `hardlink2.txt` setelah Baris 5 dan Baris 6 selesai dieksekusi!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 7
> **Kunci:**
> - Nilai $R_{\text{count}}$ berturut-turut: Baris 1 = $1$, Baris 2 = $2$, Baris 3 = $2$, Baris 4 = $3$, Baris 5 = $2$, Baris 6 = $1$.  
> - Status pasca-Baris 5: `hardlink2.txt` tetap dapat dibaca normal; `softlink.txt` rusak (*broken symlink* / *dangling pointer*).  
> - Status pasca-Baris 6: `hardlink2.txt` tetap utuh dan memegang satu-satunya referensi fisik; data tidak terhapus dari disk.
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Penelusuran Tahap per Tahap:**
>    - **Baris 1 (`touch dokumen.txt`):** Inode baru dialokasikan. $R_{\text{count}} = 1$.
>    - **Baris 2 (`ln dokumen.txt hardlink1.txt`):** Pembuatan *hard link* menambah satu entri direktori baru yang menunjuk ke inode fisik yang sama. $R_{\text{count}} \leftarrow 1 + 1 = 2$.
>    - **Baris 3 (`ln -s dokumen.txt softlink.txt`):** Pembuatan *symbolic link* menciptakan berkas penunjuk mandiri baru dengan inode baru berisi string `"dokumen.txt"`. Tautan simbolik **TIDAK mengubah** $R_{\text{count}}$ pada inode berkas target. $R_{\text{count}} = 2$.
>    - **Baris 4 (`ln dokumen.txt hardlink2.txt`):** Hard link kedua dibuat. $R_{\text{count}} \leftarrow 2 + 1 = 3$.
>    - **Baris 5 (`rm dokumen.txt`):** Menghapus nama entri pertama dari direktori via `unlink()`. $R_{\text{count}} \leftarrow 3 - 1 = 2$. Karena $R_{\text{count}} > 0$, blok disk dan inode **TIDAK dihapus**.
>    - **Baris 6 (`rm hardlink1.txt`):** Menghapus nama entri kedua. $R_{\text{count}} \leftarrow 2 - 1 = 1$. Berkas tetap bertahan di disk.
> 
> 2. **Analisis Akses Berkas:**
>    - Setelah Baris 5, `dokumen.txt` sudah tiada. `softlink.txt` yang menyimpan string path `"dokumen.txt"` akan mengalami kegagalan resolusi tautan (*No such file or directory* / *dangling link*).
>    - `hardlink2.txt` memegang penunjuk langsung ke inode fisik yang sama; data berkas tetap dapat diakses, dibaca, dan ditulis dengan sempurna.

---

### Soal 8 (Hitungan & Tracing: Analisis Kedalaman Hierarki Indeks ISAM)
Sebuah sistem arsip kepegawaian menyimpan berkas data sebesar $800.000\text{ rekaman}$ pada disk sekunder.
- Panjang setiap rekaman data pada berkas relatif adalah $256\text{ bita}$.
- Ukuran blok disk fisik adalah $2.048\text{ bita}$ ($2\text{ KB}$).
- Berkas indeks dirancang dengan entri indeks berukuran $16\text{ bita}$ (memuat kunci pencarian string dan penunjuk blok).
Jika sistem menerapkan arsitektur indeks dua tingkat (Master Index di memori utama dan Secondary Index di disk):
a) Berapa banyak blok disk yang dibutuhkan untuk menampung seluruh berkas data relatif?  
b) Berapa banyak blok disk yang dibutuhkan untuk menampung seluruh berkas Secondary Index?  
c) Jika Master Index memuat satu entri untuk setiap blok Secondary Index, berapa total bita memori utama (RAM) yang dikonsumsi oleh Master Index?

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 8
> **Kunci:**
> a) Kebutuhan blok data relatif = $100.000\text{ blok}$  
> b) Kebutuhan blok Secondary Index = $782\text{ blok}$  
> c) Kapasitas memori RAM untuk Master Index = $12.512\text{ bita}$ ($\approx 12,22\text{ KB}$)
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Kalkulasi Blok Berkas Data Relatif:**
>    - Kapasitas rekaman per blok disk data:
>      $$C_{\text{data}} = \frac{S_{\text{block}}}{L_{\text{record}}} = \frac{2048}{256} = 8\text{ rekaman per blok}$$
>    - Total blok disk data yang dibutuhkan:
>      $$\text{Total Blok Data} = \frac{800000\text{ rekaman}}{8\text{ rekaman/blok}} = 100.000\text{ blok disk}$$
> 
> 2. **Kalkulasi Blok Secondary Index:**
>    - Pada arsitektur ISAM sparse/dense, setiap blok data memiliki satu entri penunjuk pada Secondary Index ($100.000\text{ entri indeks}$).
>    - Kapasitas entri indeks yang dapat ditampung dalam satu blok disk indeks:
>      $$C_{\text{idx}} = \frac{S_{\text{block}}}{L_{\text{entry}}} = \frac{2048}{16} = 128\text{ entri indeks per blok}$$
>    - Total blok Secondary Index yang dibutuhkan di disk:
>      $$\text{Blok Sec-Index} = \left\lceil \frac{100000}{128} \right\rceil = \lceil 781,25 \rceil = 782\text{ blok disk}$$
> 
> 3. **Kalkulasi Ukuran Master Index di RAM:**
>    - Master index memuat satu entri penunjuk untuk setiap blok Secondary Index ($782\text{ entri}$).
>    - Setiap entri Master Index berukuran $16\text{ bita}$.
>    - Total konsumsi RAM fisik:
>      $$\text{Ukuran Master Index} = 782\text{ entri} \times 16\text{ bita/entri} = 12.512\text{ bita} \ (\approx 12,22\text{ KB})$$
>    *Kesimpulan Desain:* Hanya dengan mengorbankan $\approx 12\text{ KB}$ RAM untuk Master Index, sistem dapat mencari data di antara $800.000$ rekaman hanya dengan **maksimum 2 kali I/O disk** (1 baca blok secondary index + 1 baca blok data riil).

---

### Soal 9 (Studi Kasus & Desain: Pemilihan Arsitektur Protokol Berkas Terdistribusi)
Sebuah institusi riset meteorologi memiliki kluster komputasi terdistribusi beranggotakan $500$ mesin pekerja (*worker nodes*) yang secara kontinu membaca data sensor cuaca dan menuliskan hasil simulasi ke penyimpanan bersama terpusat. Jaringan lokal kampus kerap mengalami gangguan koneksi singkat (*transient packet drops*) dan server penyimpanan sesekali perlu direstart untuk pemeliharaan sistem.
Arsitektur sistem berkas jaringan manakah yang lebih optimal antara **NFSv3 (Stateless)** dan arsitektur **Stateful Protocol**, serta semantik konsistensi mana yang paling tepat antara **UFS Immediate Write** versus **AFS Session Semantics**? Lakukan analisis trade-off komprehensif!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 9
> **Kunci:**
> Kombinasi Arsitektur Paling Optimal: **NFSv3 (Stateless)** dipadukan dengan **AFS Session Semantics** (atau semantik berbasis *caching* lokal).
> 
> **Langkah Pengerjaan & Landasan Teori:**
> 1. **Analisis Protokol: Stateless (NFSv3) vs Stateful:**
>    - Pada kondisi di mana server sering direstart dan jaringan lokal kerap mengalami putus koneksi singkat, **protokol stateless (NFSv3)** jauh lebih unggul dalam hal keandalan (*resilience*).
>    - Pada arsitektur *stateful*, ketika server reboot, seluruh tabel berkas terbuka, penunjuk offset, dan kunci dari 500 node pekerja akan musnah; server harus menjalankan prosedur sinkronisasi pemulihan status (*recovery protocol*) yang rumit dan rentan deadlock.
>    - Pada NFSv3 (*stateless*), setiap permintaan RPC memuat seluruh metadata lengkap (kredensial, file handle, offset). Jika server mati, 500 node pekerja cukup memblokir prosesnya sementara dan mengulang request (*retry*) secara transparan hingga server menyala kembali, tanpa ada sesi yang rusak.
> 
> 2. **Analisis Semantik Konsistensi: UFS vs AFS Session Semantics:**
>    - **UFS Immediate Write** menuntut setiap operasi penulisan data disebarkan seketika melintasi jaringan ke server pusat dan cache seluruh 500 node disinkronkan. Dengan 500 node yang menulis kontinu, lalu lintas jaringan akan mengalami saturasi parah (*bottleneck* latensi jaringan dan disk).
>    - **AFS Session Semantics** memungkinkan setiap node melakukan simulasi komputasi dan penulisan data secara lokal pada cache disk cepat mesin pekerja. Data baru ditransfer kembali ke server secara atomik saat berkas simulasi ditutup (`close()`). Ini memangkas beban I/O jaringan hingga 90% dan memisahkan konkurensi antar-node.

---

### Soal 10 (Studi Kasus & Desain: Restrukturisasi Direktori & Mitigasi Siklus Graf)
Sebuah perusahaan rekayasa perangkat lunak mengizinkan para pengembang membuat tautan fleksibel antar-direktori proyek untuk berbagi modul kode bersama. Setelah beberapa bulan, sistem mengalami degradasi kinerja ekstrem: utilitas pencadangan harian (*nightly backup script*) mogok karena kehabisan memori (*out-of-memory*), dan pemindaian kuota disk melaporkan kapasitas penggunaan melampaui kapasitas fisik drive yang terpasang.
a) Analisislah akar masalah arsitektural yang memicu anomali tersebut!  
b) Rancanglah strategi mitigasi jangka panjang pada tingkat konfigurasi sistem operasi dan struktur direktori untuk menstabilkan sistem!

> [!success]- Kunci Jawaban & Pembahasan Lengkap Soal 10
> **Kunci:**
> a) **Akar Masalah:** Terbentuknya siklus (*cycles*) pada struktur direktori sehingga hierarki bermutasi menjadi **Graf Umum (*General Graph*)**. Tautan simbolik antar-subdirektori membentuk loop tertutup yang menjebak skrip pencadangan dalam putaran rekursif tak berujung (*infinite loop*), sementara penghitungan ruang disk menghitung blok berkas yang sama berulang-ulang secara multiplikatif.  
> b) **Strategi Mitigasi Desain:**
> 1. Menerapkan restriksi standar UNIX: Larang keras pembuatan tautan langsung (*hard links*) ke direktori.
> 2. Konfigurasi utilitas backup dengan batas kedalaman maksimum (*depth limiter*, misal flag `-maxdepth` pada `find`) atau opsi deteksi tautan fisik saja (`--no-dereference` / `-d` pada skrip rsync/tar).
> 3. Jalankan utilitas pembersih sistem berkas berkala (*file system consistency check / fsck*) yang menerapkan algoritma deteksi siklus graf dan *garbage collection* untuk memutus rantai referensi yang terisolasi.
> 
> **Analisis Arsitektur:**
> Membiarkan struktur direktori berubah menjadi graf umum tanpa mekanisme kontrol adalah anti-pola desain sistem berkas. Solusi terbaik adalah mempertahankan pohon direktori (*tree-structured*) sebagai kerangka utama, dan hanya mengizinkan *soft links* dengan algoritma traversal yang mengabaikan (*skip*) tautan ke simpul leluhur (*ancestor nodes*).

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🧠 Bank Flashcard & Active Recall|Sebelumnya: 🧠 Bank Flashcard & Active Recall]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | ➡️ [[#🗺️ Peta Konsep Holistik|Selanjutnya: 🗺️ Peta Konsep Holistik]]

---

## 🗺️ Peta Konsep Holistik

```mermaid
flowchart TD
    Root["<b>P11: Antarmuka Sistem Berkas (File-System Interface)</b>"]

    Root --> B1["<b>1. Konsep Berkas & Operasi</b>"]
    Root --> B2["<b>2. Metode Akses Berkas</b>"]
    Root --> B3["<b>3. Struktur Disk & Direktori</b>"]
    Root --> B4["<b>4. Mounting Sistem Berkas</b>"]
    Root --> B5["<b>5. Berbagi Berkas & Terdistribusi</b>"]
    Root --> B6["<b>6. Proteksi & Kontrol Akses</b>"]

    %% Cabang 1: Konsep Berkas & Operasi
    B1 --> B1_1["<b>Abstraksi & Atribut Berkas</b><br/>- Ruang alamat logis kontinu dari offset bita 0<br/>- Metadata direktori: Name, Identifier, Type, Size, Inode<br/>- Extended attributes: Checksum dan tanda tangan digital"]
    B1 --> B1_2["<b>Tabel Berkas Terbuka Kernel</b><br/>- Per-Process Table: File pointer dan mode akses lokal<br/>- System-Wide Table: Inode cache dan file-open count<br/>- Close mereduksi counter; dihapus fisik jika nol"]
    B1 --> B1_3["<b>Mekanisme File Locking</b><br/>- Shared Lock (Reader) vs Exclusive Lock (Writer)<br/>- Mandatory (Penegakan OS) vs Advisory (Kooperatif)<br/>- Dukungan byte-range locking pada Java NIO Channel"]

    %% Cabang 2: Metode Akses Berkas
    B2 --> B2_1["<b>Akses Sekuensial & Langsung</b><br/>- Sequential: Operasi read next, write next, rewind O(N)<br/>- Direct: Rekaman logis tetap n, lompat instan O(1)<br/>- Formula offset absolut: Offset = n × L_record"]
    B2 --> B2_2["<b>Metode Akses Terindeks (ISAM)</b><br/>- File indeks terurut memetakan kunci ke blok relatif<br/>- Hierarki dua tingkat: Master Index RAM & Secondary Disk<br/>- Memangkas latensi pencarian data skala raksasa"]

    %% Cabang 3: Struktur Disk & Direktori
    B3 --> B3_1["<b>Organisasi Disk & Ragam FS</b><br/>- Partisi raw (swap, DB) vs cooked (berstruktur FS)<br/>- General-Purpose (ext4, NTFS) vs Special-Purpose<br/>- Solaris: tmpfs (RAM), procfs (proses), objfs (kernel)"]
    B3 --> B3_2["<b>Evolusi Topologi Direktori</b><br/>- Single-Level: Tabrakan nama global & nihil pengelompokan<br/>- Two-Level: MFD memisah UFD per akun pengguna<br/>- Tree-Structured: Subdirektori leluasa, path absolut/relatif"]
    B3 --> B3_3["<b>Graf Asiklik vs Graf Umum</b><br/>- Acyclic: Berbagi berkas via link, aliasing, ref-counting<br/>- Mengatasi dangling pointer via reference count inode<br/>- General: Bahaya infinite loop traversal & kebocoran kuota"]

    %% Cabang 4: Mounting Sistem Berkas
    B4 --> B4_1["<b>Titik Pemasangan (Mount Point)</b><br/>- Pencangkokan sistem berkas baru pada direktori lokal<br/>- Menyatukan volume heterogen ke ruang nama global tunggal"]
    B4 --> B4_2["<b>Semantik Penutupan Direktori</b><br/>- Berkas asli pada direktori mount point disembunyikan<br/>- Akses dialihkan ke volume baru; pulih saat unmount"]

    %% Cabang 5: Berbagi Berkas & Terdistribusi
    B5 --> B5_1["<b>Arsitektur DFS Klien-Server</b><br/>- Akses transparan via RPC: NFS (UNIX) & CIFS/SMB (Win)<br/>- Naming Services terpusat: LDAP, NIS, Active Directory"]
    B5 --> B5_2["<b>Stateless vs Stateful Recovery</b><br/>- NFSv3 Stateless: Request mandiri, recovery instan pasca-crash<br/>- Stateful: Overhead jabat tangan pemulihan status koneksi"]
    B5 --> B5_3["<b>Semantik Konsistensi Data</b><br/>- UFS: Penulisan langsung terlihat serentak (immediate)<br/>- AFS: Session semantics, sinkronisasi hanya saat close"]

    %% Cabang 6: Proteksi & Kontrol Akses
    B6 --> B6_1["<b>Matriks Akses & 3 Kelas UNIX</b><br/>- Tipe operasi: Read (r=4), Write (w=2), Execute (x=1)<br/>- 3 Kelas: Owner, Group, Public/Others (notasi oktal 0-7)<br/>- Perintah manajemen: chmod 761 game dan chgrp G game"]
    B6 --> B6_2["<b>Daftar Kontrol Akses Lanjutan (ACL)</b><br/>- Windows NT ACL: Allow vs Deny granular (Deny prioritas)<br/>- Linux POSIX ACLs melengkapi skema ringkas 9-bit"]
    B6 --> B6_3["<b>Dekonstruksi Perintah ls -l</b><br/>- Bit 1 tipe objek (- reguler, d direktori) + 9 bit izin<br/>- Hard link count, UID owner, GID group, ukuran bita, waktu"]
```

> [!navigasi] Navigasi Subbab
> ⬅️ [[#🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)|Sebelumnya: 🎯 Latihan Soal Evaluasi Bab (10 Soal Terverifikasi Bank Soal)]] | 📑 [[#📑 Daftar Isi & Navigasi Cepat Bab|Kembali ke Daftar Isi]] | 🏠 [[Sistem Operasi|Halaman Utama Mata Kuliah]]

---
