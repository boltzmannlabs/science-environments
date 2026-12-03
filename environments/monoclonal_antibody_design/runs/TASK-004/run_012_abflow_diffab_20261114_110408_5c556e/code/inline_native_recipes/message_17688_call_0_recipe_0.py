# fix the mislabeled protocol string, then it's frozen properly
import json
p = 'run_5bv7_abflow/gen_mcdr_1shot/freeze_record.json'
m = json.load(open(p))
m['protocol'] = 'AbFlow multi-CDR 1-shot, seed 2023 (paper Table 2 protocol; declared separate track)'
json.dump(m, open(p,'w'), indent=2)
print(m['protocol'])
