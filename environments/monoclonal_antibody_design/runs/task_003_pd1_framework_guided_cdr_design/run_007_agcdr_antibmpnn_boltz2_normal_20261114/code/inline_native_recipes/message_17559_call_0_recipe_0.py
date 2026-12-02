# generate the 5 candidate payloads for Boltz2 (read back from processed results, not retyped)
import json
BASE='.'
sel = json.load(open('runs/run_001/candidates/screening_selection.json'))['selected']
pd1 = json.load(open('inputs/pd1_target.json'))['design_construct_33_134']
for c in sel:
    print(f"cand rank {c['selection_rank']}: H3={c['CDRs']['H3']}")
json.dump({'pd1': pd1, 'cands': {str(c['selection_rank']): {'VH': c['VH'], 'VL': c['VL']} for c in sel}},
          open('runs/run_001/candidates/boltz2_payloads.json','w'), indent=1)
print('payloads staged; PD-1 len', len(pd1))
