# Draft of tightened text for Sisi A and Sisi B

peta_materi = "Peta Materi: P1 Pengantar SO (Dual-mode, timer, hypervisor) • P2 Layanan & Struktur (Syscall, kernel, LKM) • P3 Proses & IPC (PCB, state, fork, pipe) • P4 Thread & Konkurensi (Pthreads, Amdahl) • P5 Penjadwalan CPU (FCFS, SJF, RR) • P6 Real-Time (RM, EDF) • P7 Sinkronisasi & Deadlock (Semaphores, RAG, Banker)"

p1_text = """• Peran SO: Resource Allocator (manajer CPU, RAM, I/O agar adil/efisien) & Control Program (cegah error & akses ilegal).
• Dual-Mode: User Mode (bit=1) vs Kernel Mode (bit=0, berhak penuh).
• Privileged Instructions: Hanya dieksekusi di Kernel Mode (akses I/O, ubah base/limit register, timer, halt). User mode panggil instruksi ini → trap/exception.
• Hardware Timer: Counter interupsi berkala; cegah program monopoli CPU.
• Multiprogramming vs Multitasking:
  ▸ Multiprogramming: Maksimalkan utilisasi CPU (alih proses saat I/O/idle).
  ▸ Multitasking (Time-Sharing): Maksimalkan respons pengguna via kuantum waktu.
• Boot Loader: Program bootstrap di ROM/EEPROM memuat kernel ke RAM saat boot.
• Hypervisor: Type 1 (Bare-Metal, langsung di HW: ESXi; cepat, server) vs Type 2 (Hosted, di atas Host OS: VirtualBox; overhead lebih besar, lab/desktop)."""

p2_text = """• Layanan SO: Eksekusi program, operasi I/O, sistem berkas, IPC, proteksi.
• System Call: Interface ke kernel. Kategori: Process (fork, exit), File (open, read), Device, Info (getpid), Comm, Protection.
• Alih Mode Syscall: User app panggil library → Trap software → Bit mode 1→0 → Cek System Call Table via nomor syscall → Handler eksekusi → Bit 0→1 → Kembali.
• Passing Parameter: (1) Register CPU (cepat, terbatas); (2) Blok/Tabel Memori (pointer di register, muatan besar); (3) Stack via push/pop.
• Loader & Pustaka:
  ▸ Loader: Muat biner dari disk ke RAM & siapkan eksekusi.
  ▸ Static Linking: Pustaka digabung saat kompilasi (file biner besar).
  ▸ Dynamic Linking (DLL/.so): Pustaka di-link saat runtime (hemat RAM, modular).
• Arsitektur Kernel SO:
  ▸ Monolitik: Semua layanan di kernel space; cepat, tapi crash 1 modul = runtuh total.
  ▸ Layered: Berlapis (0=HW..N=UI); mudah debug, tapi overhead antar-lapis tinggi.
  ▸ Microkernel (Mach): Kernel minimal (IPC, memori, thread); modul lain di user space; aman & modular, tapi overhead IPC tinggi.
  ▸ LKM (Modules): Monolitik modern; modul dimuat/dilepas dinamis saat runtime tanpa reboot; fleksibel & cepat.
• Policy vs Mechanism: Mechanism = BAGAIMANA (timer, alih konteks); Policy = APA YG DILAKUKAN (kuantum 10 ms, prioritas). Pisahkan demi fleksibilitas."""

p3_text = """• Proses vs Program: Program = entitas pasif di disk. Proses = program aktif di RAM + status (PC, register, stack, heap).
• Layout Memori: Text (kode biner, read-only) → Data (global diinisialisasi) → BSS (global tak diinisialisasi) → Heap (malloc; tumbuh ↑) → Stack (lokal, return; tumbuh ↓).
• PCB (Process Control Block): PID, state, PC, register, prioritas, limit memori, open files.
• Context Switch: Simpan state ke PCB lama & muat dari PCB baru. Murni overhead.
• Diagram 5 State: [New] →admit→ [Ready] ⇆timeout/dispatch [Running] →exit→ [Terminated]; [Running] →I/O wait→ [Waiting] →I/O selesai→ [Ready].
• Operasi Proses:
  ▸ fork(): Kloning proses. Return PID anak ke parent (>0), return 0 ke anak, <0 gagal.
  ▸ exec*(): Timpa total memori proses dengan program baru.
  ▸ wait(): Blokir parent hingga anak selesai; bersihkan entri PCB anak.
  ▸ Pohon Fork: n panggilan fork() sekuensial menghasilkan 2ⁿ proses total (2ⁿ − 1 anak).
• Zombie vs Orphan:
  ▸ Zombie: Anak terminasi (exit), tapi parent belum wait(). PCB tersisa di tabel proses.
  ▸ Orphan: Parent terminasi sebelum anak selesai. Anak diadopsi init/systemd (PID 1).
• IPC: Shared Memory (tercepat, tanpa trap kernel, butuh sinkronisasi pengguna) vs Message Passing (lewat kernel via send/recv, cocok sistem terdistribusi) vs Ordinary Pipe (unidirectional parent-child; write fd[1], read fd[0])."""

p4_text = """• Thread: Unit dasar eksekusi CPU. Berbagi text, data, files; memiliki TID, PC, register, dan stack sendiri.
• Manfaat: Responsif, resource sharing, hemat biaya (creation/switch << proses), skalabilitas multi-core.
• Model Thread:
  ▸ Many-to-One: Banyak user thread → 1 kernel thread. 1 blocking syscall memblokir semua; no parallel.
  ▸ One-to-One: 1 user → 1 kernel thread (Linux/Win). Konkuren sejati, overhead kernel thread lebih besar.
  ▸ Many-to-Many: M user → N kernel thread (M ≥ N). Fleksibel, tapi mapping kompleks.
• Implicit Threading: Thread Pool (antrean thread siap pakai; batasi memori & kurangi overhead buat baru), OpenMP, GCD.
• Data vs Task Parallelism: Data = sebar subset data identik ke core; Task = sebar fungsi/tugas berbeda ke core.
• Konkurensi vs Paralelisme: Konkurensi = multi-tugas interleaved (1 core); Paralelisme = multi-tugas fisik simultan (multi-core).
• Pthreads API: pthread_create(&tid, NULL, func, arg) (buat thread); pthread_join(tid, NULL) (tunggu terminasi); pthread_exit(NULL).
• Hukum Amdahl & Overhead Thread:
  ▸ Speedup ≤ 1 / (S + (1 − S)/N); batas N→∞ = 1/S (S = fraksi serial, N = core).
  ▸ Overhead Paralel (buat bersamaan): T_total = (T / n) + o
  ▸ Overhead Serial (buat satu per satu): T_total = (T / n) + (n × o)"""

print("Sisi A drafted.")
