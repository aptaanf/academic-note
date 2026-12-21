import json, glob

for f in sorted(glob.glob('output/data/*.json')):
    print(f"=== {f} ===")
    with open(f, 'r', encoding='utf-8') as fl:
        data = json.load(fl)
    for q in data['questions']:
        if q['type'] == 'mcq':
            lengths = [(i, len(opt['text']), opt['correct']) for i, opt in enumerate(q['options'])]
            lens = [len(opt['text']) for opt in q['options']]
            correct_idx = [i for i, opt in enumerate(q['options']) if opt['correct']][0]
            max_len = max(lens)
            min_len = min(lens)
            is_longest_false = (lens.index(max_len) != correct_idx)
            correct_is_longest = (correct_idx == lens.index(max_len))
            print(f"  {q['id']}: lens={lens}, ratio={max_len/min_len:.2f}, correct_idx={correct_idx}, correct_len={lens[correct_idx]}, max_len={max_len}, longest_is_false={is_longest_false}")
