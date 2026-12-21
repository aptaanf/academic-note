"""
Simulator Hukum Amdahl & Overhead Pembuatan Thread
Sesuai konvensi kisi-kisi UTS Sistem Operasi IPB:
- Hukum Amdahl:
  Speedup <= 1 / (S + (1 - S) / N)
  di mana S adalah fraksi serial (0 <= S <= 1), N adalah jumlah inti pemroses (core).
  Jika N -> inf, Speedup_max = 1 / S.
- Overhead Pembuatan Thread:
  Pekerjaan total T dibagi rata ke n thread (waktu per thread = T / n).
  Tiap thread punya overhead pembuatan o.
  1) Dibuat paralel (bersamaan): waktu total = (T / n) + o
  2) Dibuat serial (satu per satu): waktu total = (T / n) + n * o
"""

def amdahl_speedup(serial_fraction, num_cores):
    s = serial_fraction
    n = num_cores
    return 1.0 / (s + (1.0 - s) / n)

def amdahl_max_speedup(serial_fraction):
    if serial_fraction == 0:
        return float('inf')
    return 1.0 / serial_fraction

def thread_overhead(total_work, num_threads, overhead, creation_mode='parallel'):
    t_thread = total_work / num_threads
    if creation_mode == 'parallel':
        return t_thread + overhead
    elif creation_mode == 'serial':
        return t_thread + num_threads * overhead
    else:
        raise ValueError("creation_mode must be 'parallel' or 'serial'")

if __name__ == '__main__':
    # Test case Amdahl: S = 25% (0.25), N = 2 cores, N = 4 cores
    print("Amdahl S=0.25, N=2:", amdahl_speedup(0.25, 2)) # 1 / (0.25 + 0.375) = 1 / 0.625 = 1.6
    print("Amdahl S=0.25, N=4:", amdahl_speedup(0.25, 4)) # 1 / (0.25 + 0.1875) = 1 / 0.4375 = 2.2857
    print("Amdahl S=0.25, N->inf:", amdahl_max_speedup(0.25)) # 4.0
    
    # Test case Thread Overhead: Total work = 100 ms, n = 4 threads, overhead = 5 ms
    print("Overhead parallel (n=4, o=5):", thread_overhead(100, 4, 5, 'parallel')) # 25 + 5 = 30 ms
    print("Overhead serial (n=4, o=5):", thread_overhead(100, 4, 5, 'serial')) # 25 + 4*5 = 45 ms
