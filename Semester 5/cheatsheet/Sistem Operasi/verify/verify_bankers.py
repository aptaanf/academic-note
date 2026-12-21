"""
Simulator Banker's Algorithm: Safety Algorithm & Resource-Request Algorithm
Sesuai konvensi Silberschatz Bab 7 & kisi-kisi UTS IPB:
- Data struktur: Available, Max, Allocation, Need = Max - Allocation
- Safety Algorithm: mencari safe sequence
- Resource-Request Algorithm: memeriksa apakah request <= Need dan request <= Available,
  simulasikan alokasi sementara, lalu uji Safety.
"""

def is_vector_lte(v1, v2):
    return all(x <= y for x, y in zip(v1, v2))

def vector_add(v1, v2):
    return [x + y for x, y in zip(v1, v2)]

def vector_sub(v1, v2):
    return [x - y for x, y in zip(v1, v2)]

def safety_algorithm(processes, available, allocation, need):
    work = list(available)
    finish = {p: False for p in processes}
    safe_seq = []
    
    changed = True
    while changed:
        changed = False
        for p in processes:
            if not finish[p] and is_vector_lte(need[p], work):
                work = vector_add(work, allocation[p])
                finish[p] = True
                safe_seq.append(p)
                changed = True
                break # greedily pick first valid process
                
    is_safe = all(finish.values())
    return {
        'is_safe': is_safe,
        'safe_sequence': safe_seq if is_safe else None,
        'final_work': work
    }

def resource_request(processes, available, allocation, need, proc, request):
    if not is_vector_lte(request, need[proc]):
        return {'status': 'ERROR_EXCEED_NEED', 'message': 'Proses meminta melebihi klaim maksimum (Need)'}
    if not is_vector_lte(request, available):
        return {'status': 'WAIT_RESOURCE_UNAVAILABLE', 'message': 'Sumber daya tidak tersedia saat ini, proses harus menunggu'}
        
    # Simulate allocation
    avail_sim = vector_sub(available, request)
    alloc_sim = {p: list(allocation[p]) for p in processes}
    alloc_sim[proc] = vector_add(alloc_sim[proc], request)
    need_sim = {p: list(need[p]) for p in processes}
    need_sim[proc] = vector_sub(need_sim[proc], request)
    
    safety_res = safety_algorithm(processes, avail_sim, alloc_sim, need_sim)
    if safety_res['is_safe']:
        return {
            'status': 'GRANTED_SAFE',
            'safe_sequence': safety_res['safe_sequence'],
            'new_available': avail_sim,
            'new_allocation': alloc_sim,
            'new_need': need_sim
        }
    else:
        return {
            'status': 'DENIED_UNSAFE',
            'message': 'Alokasi ditolak karena akan menyebabkan state tidak aman (unsafe state)'
        }

if __name__ == '__main__':
    # Standard Silberschatz Chapter 7 Example:
    # 5 processes: P0, P1, P2, P3, P4
    # 3 resources: A(10), B(5), C(7)
    procs = ['P0', 'P1', 'P2', 'P3', 'P4']
    alloc = {
        'P0': [0, 1, 0],
        'P1': [2, 0, 0],
        'P2': [3, 0, 2],
        'P3': [2, 1, 1],
        'P4': [0, 0, 2]
    }
    max_m = {
        'P0': [7, 5, 3],
        'P1': [3, 2, 2],
        'P2': [9, 0, 2],
        'P3': [2, 2, 2],
        'P4': [4, 3, 3]
    }
    need = {p: vector_sub(max_m[p], alloc[p]) for p in procs}
    avail = [3, 3, 2]
    
    print("Initial Safety Test:")
    res = safety_algorithm(procs, avail, alloc, need)
    print("Safe?", res['is_safe'], "Sequence:", res['safe_sequence'])
    
    # Request from P1: (1, 0, 2)
    print("\nRequest from P1: [1, 0, 2]:")
    req_res = resource_request(procs, avail, alloc, need, 'P1', [1, 0, 2])
    print("Result:", req_res['status'], "Seq:", req_res.get('safe_sequence'))
