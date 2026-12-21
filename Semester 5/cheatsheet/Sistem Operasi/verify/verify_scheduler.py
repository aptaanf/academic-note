"""
Simulator Penjadwalan CPU: FCFS, Non-Preemptive SJF, Round Robin (RR)
Sesuai konvensi kisi-kisi UTS Sistem Operasi IPB:
- Semua proses tiba pada waktu 0
- Antrean awal mengikuti nomor proses (P1, P2, P3, ...) kecuali disebutkan lain
- SJF non-preemptive: burst time terkecil dijalankan lebih dulu
- Round Robin: jika quantum habis sebelum selesai, proses masuk ke belakang antrean
"""

def fcfs(processes, bursts):
    # processes: list of names e.g. ['P1', 'P2', 'P3']
    # bursts: list of burst times
    n = len(processes)
    current_time = 0
    waiting_times = {}
    turnaround_times = {}
    gantt = []
    
    for p, b in zip(processes, bursts):
        waiting_times[p] = current_time
        gantt.append((p, current_time, current_time + b))
        current_time += b
        turnaround_times[p] = current_time
        
    avg_wait = sum(waiting_times.values()) / n
    avg_tat = sum(turnaround_times.values()) / n
    return {
        'gantt': gantt,
        'waiting_times': waiting_times,
        'turnaround_times': turnaround_times,
        'avg_wait': avg_wait,
        'avg_tat': avg_tat
    }

def sjf_non_preemptive(processes, bursts):
    # Sort by burst time ascending; if equal, preserve initial queue order
    n = len(processes)
    combined = list(zip(processes, bursts))
    combined.sort(key=lambda x: x[1])
    
    current_time = 0
    waiting_times = {}
    turnaround_times = {}
    gantt = []
    
    for p, b in combined:
        waiting_times[p] = current_time
        gantt.append((p, current_time, current_time + b))
        current_time += b
        turnaround_times[p] = current_time
        
    avg_wait = sum(waiting_times.values()) / n
    avg_tat = sum(turnaround_times.values()) / n
    return {
        'order': [p for p, b in combined],
        'gantt': gantt,
        'waiting_times': waiting_times,
        'turnaround_times': turnaround_times,
        'avg_wait': avg_wait,
        'avg_tat': avg_tat
    }

def round_robin(processes, bursts, quantum):
    n = len(processes)
    rem_burst = {p: b for p, b in zip(processes, bursts)}
    queue = list(processes)
    current_time = 0
    gantt = []
    finish_times = {}
    
    while queue:
        p = queue.pop(0)
        b = rem_burst[p]
        if b <= quantum:
            gantt.append((p, current_time, current_time + b))
            current_time += b
            rem_burst[p] = 0
            finish_times[p] = current_time
        else:
            gantt.append((p, current_time, current_time + quantum))
            current_time += quantum
            rem_burst[p] -= quantum
            queue.append(p)
            
    waiting_times = {p: finish_times[p] - b for p, b in zip(processes, bursts)}
    avg_wait = sum(waiting_times.values()) / n
    avg_tat = sum(finish_times.values()) / n
    
    return {
        'gantt': gantt,
        'finish_times': finish_times,
        'waiting_times': waiting_times,
        'avg_wait': avg_wait,
        'avg_tat': avg_tat
    }

if __name__ == '__main__':
    # Test with standard Silberschatz Chapter 5 example:
    # P1: 24, P2: 3, P3: 3
    procs = ['P1', 'P2', 'P3']
    bursts = [24, 3, 3]
    
    print("--- FCFS ---")
    res_fcfs = fcfs(procs, bursts)
    print("Waiting:", res_fcfs['waiting_times'], "Avg:", res_fcfs['avg_wait'])
    
    print("--- SJF ---")
    res_sjf = sjf_non_preemptive(procs, bursts)
    print("Order:", res_sjf['order'])
    print("Waiting:", res_sjf['waiting_times'], "Avg:", res_sjf['avg_wait'])
    
    print("--- RR (q=4) ---")
    res_rr = round_robin(procs, bursts, 4)
    print("Gantt:", res_rr['gantt'])
    print("Waiting:", res_rr['waiting_times'], "Avg:", res_rr['avg_wait'])
