"""
Simulator Penelusuran (Tracing) fork()
Sesuai konvensi Silberschatz Bab 3 & kisi-kisi UTS IPB:
- fork() mengembalikan:
  * 0 pada proses anak (child)
  * PID anak (> 0) pada proses induk (parent)
  * < 0 jika gagal
- n pemanggilan fork() independen menghasilkan 2^n proses total (1 induk + (2^n - 1) anak).
- wait(NULL) memblok induk hingga satu anaknya selesai.
- execlp/execvp menggantikan seluruh ruang alamat proses dengan program baru.
"""

def count_forks(n):
    total_processes = 2 ** n
    children_created = total_processes - 1
    return {
        'fork_calls': n,
        'total_processes': total_processes,
        'children_created': children_created
    }

if __name__ == '__main__':
    for n in range(1, 5):
        print(f"fork() {n} times:", count_forks(n))
