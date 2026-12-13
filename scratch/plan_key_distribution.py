import json

with open('output/manifest.json', 'r', encoding='utf-8') as f:
    manifest = json.load(f)

# The pilot subbabs:
pilots = {
    (2, 6): [0, 2, 1],
    (4, 4): [1, 0, 3],
    (7, 3): [2, 3, 0]
}

# Type 0 (omits 0):
t0 = [
    [1, 2, 3], [2, 3, 1], [3, 1, 2],
    [3, 2, 1], [1, 3, 2], [2, 1, 3],
    [1, 2, 3], [2, 3, 1], [3, 1, 2],
    [3, 2, 1], [1, 3, 2], [2, 1, 3],
    [1, 2, 3], [2, 3, 1], [3, 1, 2]
]
# Type 1 (omits 1):
t1 = [
    [2, 3, 0], # pilot (7, 3)
    [0, 2, 3], [3, 0, 2], [0, 3, 2], [2, 0, 3], [3, 2, 0],
    [0, 2, 3], [2, 3, 0], [3, 0, 2], [0, 3, 2], [2, 0, 3],
    [3, 2, 0], [0, 2, 3], [2, 3, 0], [3, 0, 2]
]
# Type 2 (omits 2):
t2 = [
    [1, 0, 3], # pilot (4, 4)
    [0, 1, 3], [3, 0, 1], [0, 3, 1], [1, 3, 0], [3, 1, 0],
    [0, 1, 3], [1, 0, 3], [3, 0, 1], [0, 3, 1], [1, 3, 0],
    [3, 1, 0], [0, 1, 3], [1, 0, 3], [3, 0, 1]
]
# Type 3 (omits 3):
t3 = [
    [0, 2, 1], # pilot (2, 6)
    [0, 1, 2], [1, 2, 0], [2, 0, 1], [1, 0, 2], [2, 1, 0],
    [0, 1, 2], [1, 2, 0], [2, 0, 1], [0, 2, 1], [1, 0, 2],
    [2, 1, 0], [0, 1, 2], [1, 2, 0], [2, 0, 1]
]

key_plan = {}
key_plan['2_6'] = pilots[(2, 6)]
key_plan['4_4'] = pilots[(4, 4)]
key_plan['7_3'] = pilots[(7, 3)]

pool_0 = t0[:]
pool_1 = t1[1:] # first was used by pilot (7, 3)
pool_2 = t2[1:] # first was used by pilot (4, 4)
pool_3 = t3[1:] # first was used by pilot (2, 6)

all_pools = [pool_0, pool_1, pool_2, pool_3]
pool_idx = 0

for p in manifest:
    p_num = p['pertemuan']
    for s in p['subbabs']:
        k = f"{p_num}_{s['subbab_num']}"
        if k in key_plan:
            continue
        for offset in range(4):
            idx = (pool_idx + offset) % 4
            if len(all_pools[idx]) > 0:
                key_plan[k] = all_pools[idx].pop(0)
                pool_idx = (idx + 1) % 4
                break

counts = {0: 0, 1: 0, 2: 0, 3: 0}
for k, trips in key_plan.items():
    for x in trips:
        counts[x] += 1

print('Key plan counts:', counts)
assert counts == {0: 45, 1: 45, 2: 45, 3: 45}

with open('scratch/key_plan.json', 'w', encoding='utf-8') as f:
    json.dump(key_plan, f, indent=2)

print('key_plan.json generated successfully and verified perfectly balanced 45-45-45-45!')
