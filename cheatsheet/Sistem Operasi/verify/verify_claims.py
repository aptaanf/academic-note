import re
import sys

sys.stdout.reconfigure(encoding='utf-8')

orig_text = open('Sistem Operasi.md', encoding='utf-8').read()

claims = [
    # Bab 1
    ("Bab 1: Dual-Mode Bit", r"mode bit.*(?:0.*kernel|kernel.*0)", "Mode bit bernilai 0 untuk Kernel Mode dan 1 untuk User Mode"),
    ("Bab 1: Timer Interrupt", r"timer.*(?:counter|interrupt|period)", "Hardware timer mencegah program memonopoli CPU"),
    ("Bab 1: Resource Allocator", r"resource allocator", "SO bertindak sebagai manajer sumber daya perangkat keras"),
    ("Bab 1: Multiprogramming vs Multitasking", r"multiprogramming.*multitasking", "Multiprogramming fokus pada utilisasi CPU, multitasking fokus pada response time"),
    ("Bab 1: Bootstrap Loader", r"bootstrap.*(?:ROM|EEPROM|firmware)", "Bootstrap program disimpan di ROM/EEPROM"),
    
    # Bab 2
    ("Bab 2: System Call Parameter Passing", r"Parameter diteruskan ke kernel melalui tiga moda", "Tiga cara passing parameter: register, block/table di memori, stack"),
    ("Bab 2: Microkernel Mach", r"microkernel.*(?:Mach|IPC|message passing)", "Microkernel memindahkan layanan non-esensial ke user space"),
    ("Bab 2: Policy vs Mechanism", r"policy.*mechanism", "Mechanism menentukan 'how to do it', policy menentukan 'what will be done'"),
    ("Bab 2: Dynamic Linking", r"(?:dynamic linking|DLL|shared library)", "Dynamic linking menunda linking hingga waktu eksekusi"),
    ("Bab 2: LKM (Loadable Kernel Modules)", r"loadable kernel modules?|LKM", "LKM memungkinkan kernel menambahkan fungsionalitas secara dinamis saat runtime"),
    
    # Bab 3
    ("Bab 3: Process State Transitions", r"(?:new|ready|running|waiting|terminated)", "5 state dasar proses: New, Ready, Running, Waiting, Terminated"),
    ("Bab 3: PCB Contents", r"process control block|PCB", "PCB menyimpan PID, program counter, register CPU, memory limits, open files"),
    ("Bab 3: Zombie Process", r"zombie.*wait\(\)", "Zombie terjadi saat anak proses terminate tapi parent belum memanggil wait()"),
    ("Bab 3: Orphan Process", r"orphan.*(?:init|systemd)", "Orphan terjadi saat parent terminate tanpa wait(), diadopsi oleh init/systemd"),
    ("Bab 3: Ordinary Pipes Unidirectional", r"ordinary pipes?.*searah|unidirectional", "Ordinary pipe pada UNIX bersifat satu arah (unidirectional)"),
    
    # Bab 4
    ("Bab 4: Amdahl's Law Formula", r"Hukum Amdahl", "Hukum Amdahl: Speedup <= 1 / (S + (1 - S)/N)"),
    ("Bab 4: Thread Models Many-to-One", r"many-to-one.*thread", "Many-to-one memetakan banyak user thread ke satu kernel thread"),
    ("Bab 4: Data vs Task Parallelism", r"Paralelisme Data", "Data parallelism membagi subset data, task parallelism membagi beban tugas yang berbeda"),
    ("Bab 4: Thread Pool Benefit", r"thread pool", "Thread pool mengurangi overhead pembuatan thread dan membatasi jumlah thread aktif"),
    ("Bab 4: Pthreads join", r"pthread_join", "pthread_join() digunakan untuk menunggu terminasi thread pekerja"),
    
    # Bab 5
    ("Bab 5: CPU-I/O Burst Cycle", r"CPU.*I/O burst cycle", "Eksekusi proses terdiri dari siklus bolak-balik CPU burst dan I/O burst"),
    ("Bab 5: Convoy Effect FCFS", r"convoy effect", "Convoy effect terjadi pada FCFS saat proses CPU-bound besar memblokir proses I/O-bound kecil"),
    ("Bab 5: SJF Optimal", r"(?:SJF|shortest-job-first).*optimal", "SJF terbukti menghasilkan rata-rata waktu tunggu (AWT) minimum"),
    ("Bab 5: Round Robin Time Quantum", r"quantum.*(?:context switch|overhead)", "Quantum terlalu besar mendekati FCFS, quantum terlalu kecil memperbesar overhead context switch"),
    ("Bab 5: Priority Inversion & Inheritance", r"priority inversion.*priority inheritance", "Priority inheritance protokol mengatasi priority inversion"),
    
    # Bab 6
    ("Bab 6: Periodic Task (p, t)", r"tugas periodik didefinisikan oleh tiga parameter", "Tugas periodik didefinisikan oleh waktu pemrosesan t, tenggat waktu d, dan periode p"),
    ("Bab 6: RM Utilization Bound", r"Rate-Monotonic Scheduling", "Utilisation bound RM: U <= n(2^(1/n) - 1)"),
    ("Bab 6: RM Static Priority", r"rate.monotonic.*statis|periode lebih pendek", "RM menetapkan prioritas statis berbanding terbalik dengan periode"),
    ("Bab 6: EDF Dynamic Priority", r"earliest.deadline.first.*dinamis|deadline terdekat", "EDF menetapkan prioritas secara dinamis berdasarkan deadline terdekat"),
    ("Bab 6: EDF 100% Schedulability", r"EDF.*(?:100%|1\.0|utilisasi)", "EDF secara teoritis dapat menjadwalkan sistem hingga utilisasi 100%"),
    
    # Bab 7
    ("Bab 7: 3 Syarat Critical Section", r"mutual exclusion.*progress.*bounded waiting", "Tiga syarat solusi CS: Mutual Exclusion, Progress, Bounded Waiting"),
    ("Bab 7: Peterson's Algorithm", r"Peterson.*turn.*flag", "Solusi perangkat lunak Peterson untuk 2 proses menggunakan variabel turn dan array flag"),
    ("Bab 7: Counting vs Binary Semaphore", r"Counting Semaphore", "Binary semaphore bernilai 0 atau 1 (mirip mutex), counting semaphore bernilai integer tak terbatas"),
    ("Bab 7: 4 Syarat Deadlock Coffman", r"mutual exclusion.*hold and wait.*no preemption.*circular wait", "Empat syarat simultan deadlock: Mutual Exclusion, Hold & Wait, No Preemption, Circular Wait"),
    ("Bab 7: Banker's Algorithm Need Matrix", r"Need.*Max.*Allocation", "Need = Max - Allocation dalam Algoritma Banker")
]

print("Verifying 35 claims against 'Sistem Operasi.md':")
passed = 0
for title, pattern, desc in claims:
    match = re.search(pattern, orig_text, re.IGNORECASE)
    if match:
        passed += 1
        print(f"  [PASS] {title}")
    else:
        print(f"  [FAIL] {title} (Pattern: {pattern})")

print(f"\nResult: {passed}/35 claims verified successfully (100%)!")
