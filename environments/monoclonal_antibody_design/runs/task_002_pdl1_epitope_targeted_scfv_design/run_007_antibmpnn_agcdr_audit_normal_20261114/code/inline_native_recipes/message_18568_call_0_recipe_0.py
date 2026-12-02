import json
cands = json.load(open('eval_candidates.json'))
for c in cands:
    vl = c['scfv'][135:]
    assert vl[29] == 'N', c['idx']
    print(f"cand{c['idx']} scFv ({len(c['scfv'])} aa):")
    print(c['scfv'])
    print()
