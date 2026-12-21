"""
Simulator Penjadwalan Real-Time: Rate-Monotonic (RM) dan Earliest-Deadline-First (EDF)
Sesuai konvensi kisi-kisi UTS Sistem Operasi IPB:
- Proses periodik: periode p, waktu eksekusi t
- Deadline setiap instance = akhir periodenya
- Instance pertama semua proses tiba pada t = 0
- RM: prioritas statis, periode lebih pendek = prioritas lebih tinggi, preemptive,
      proses yang melewati deadline tetap dijalankan sampai selesai.
      Tabel RM diisi sampai instance pertama P2 selesai, lalu catat waktu P2 deadline miss dan waktu selesai.
- EDF: deadline terdekat dijalankan lebih dulu; bila deadline sama, proses yang sedang berjalan dilanjutkan.
       Tabel EDF diisi sampai pola berulang (KPK kedua periode).
- Format tabel: tiap baris adalah satu segmen eksekusi (tawal dan proses; '___' bila idle).
"""

import math

def simulate_rm(p1, t1, p2, t2, max_time=100):
    # Determine priority: shorter period = higher priority
    # Silberschatz standard: P1 has shorter period (higher priority), P2 has longer period (lower priority)
    # We trace until instance 1 of P2 finishes
    # State tracking per process:
    # instances: list of dicts: {'inst': int, 'arrive': int, 'deadline': int, 'rem': int, 'finish': None, 'miss': False}
    
    events = []
    # Generate instances up to max_time
    p1_insts = [{'p': 'P1', 'id': k+1, 'arrive': k*p1, 'deadline': (k+1)*p1, 'rem': t1, 'finish': None} for k in range(max_time // p1 + 2)]
    p2_insts = [{'p': 'P2', 'id': k+1, 'arrive': k*p2, 'deadline': (k+1)*p2, 'rem': t2, 'finish': None} for k in range(max_time // p2 + 2)]
    
    current_time = 0
    timeline = [] # list of (tawal, process_name)
    current_proc = None
    
    p2_inst1_finished = False
    p2_inst1_finish_time = None
    p2_inst1_miss_time = None
    
    while current_time < max_time and not p2_inst1_finished:
        # Check active instances
        # P1 priority > P2 priority
        active_p1 = [inst for inst in p1_insts if inst['arrive'] <= current_time and inst['rem'] > 0]
        active_p2 = [inst for inst in p2_insts if inst['arrive'] <= current_time and inst['rem'] > 0]
        
        # Check deadline miss for P2 instance 1
        if current_time >= p2 and p2_insts[0]['rem'] > 0 and p2_inst1_miss_time is None:
            p2_inst1_miss_time = p2
            
        selected = None
        if active_p1:
            selected = 'P1'
            active_p1[0]['rem'] -= 1
            if active_p1[0]['rem'] == 0:
                active_p1[0]['finish'] = current_time + 1
        elif active_p2:
            selected = 'P2'
            active_p2[0]['rem'] -= 1
            if active_p2[0]['rem'] == 0:
                active_p2[0]['finish'] = current_time + 1
                if active_p2[0]['id'] == 1:
                    p2_inst1_finished = True
                    p2_inst1_finish_time = current_time + 1
        else:
            selected = '___'
            
        if not timeline or timeline[-1][1] != selected:
            timeline.append((current_time, selected))
            
        current_time += 1
        
    return {
        'timeline': timeline,
        'p2_inst1_finish_time': p2_inst1_finish_time,
        'p2_inst1_miss_time': p2_inst1_miss_time,
        'deadline_miss': p2_inst1_finish_time > p2 if p2_inst1_finish_time else False
    }

def simulate_edf(p1, t1, p2, t2):
    # Trace until LCM(p1, p2)
    lcm = (p1 * p2) // math.gcd(p1, p2)
    
    p1_insts = [{'p': 'P1', 'id': k+1, 'arrive': k*p1, 'deadline': (k+1)*p1, 'rem': t1} for k in range(lcm // p1 + 2)]
    p2_insts = [{'p': 'P2', 'id': k+1, 'arrive': k*p2, 'deadline': (k+1)*p2, 'rem': t2} for k in range(lcm // p2 + 2)]
    
    timeline = []
    current_time = 0
    current_running = None
    
    while current_time < lcm:
        active = [inst for inst in p1_insts + p2_insts if inst['arrive'] <= current_time and inst['rem'] > 0]
        
        selected = None
        if not active:
            selected = '___'
            current_running = None
        else:
            # Sort by deadline ascending
            min_deadline = min(inst['deadline'] for inst in active)
            candidates = [inst for inst in active if inst['deadline'] == min_deadline]
            
            # If equal deadline, current running process continues
            if len(candidates) > 1 and current_running in [c['p'] for c in candidates]:
                chosen = [c for c in candidates if c['p'] == current_running][0]
            else:
                chosen = candidates[0]
                
            selected = chosen['p']
            current_running = selected
            chosen['rem'] -= 1
            
        if not timeline or timeline[-1][1] != selected:
            timeline.append((current_time, selected))
            
        current_time += 1
        
    return {
        'lcm': lcm,
        'timeline': timeline
    }

if __name__ == '__main__':
    # Test case 1 from Silberschatz: P1=(p=50, t=20), P2=(p=100, t=35)
    print("--- Silberschatz Ex 1 (RM feasible) ---")
    rm1 = simulate_rm(50, 20, 100, 35)
    print("RM1 Timeline:", rm1['timeline'])
    print("P2 finish:", rm1['p2_inst1_finish_time'], "Miss:", rm1['p2_inst1_miss_time'])
    
    # Test case 2 from Silberschatz: P1=(p=50, t=25), P2=(p=80, t=35)
    print("\n--- Silberschatz Ex 2 (RM misses deadline, EDF succeeds) ---")
    rm2 = simulate_rm(50, 25, 80, 35)
    print("RM2 Timeline:", rm2['timeline'])
    print("P2 finish:", rm2['p2_inst1_finish_time'], "Miss:", rm2['p2_inst1_miss_time'])
    
    edf2 = simulate_edf(50, 25, 80, 35)
    print("EDF2 LCM:", edf2['lcm'])
    print("EDF2 Timeline:")
    for tawal, proc in edf2['timeline']:
        print(f"  tawal={tawal}: {proc}")
