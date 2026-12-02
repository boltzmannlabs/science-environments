import json
rep = json.load(open('/home/boltzmann10/.sci/cache/scratch/task002/parallel_lanes_analysis.json'))
cands = rep['antibmpnn']
seen = set(); picked = []
for c in cands:
    key = (c['CDRs']['H3'], c['CDRs']['L3'], c['CDRs']['L1'])
    if key not in seen:
        seen.add(key); picked.append(c)
print(f'{len(picked)} distinct candidates of {len(cands)}')
LINK = 'AGGGGSGGGGSGGGS'
AG = 'FTVTVPKDLYVVEYGSNMTIECKFPVEKQLDLAALIVYWEMEDKNIIQFVHGEEDLKVQHSSYRQRARLLKDQLSLGNAALQITDVKLQDAGVYRCMISYGGADYKRITVKVNA'
out = []
for i, c in enumerate(picked[:4]):
    scfv = c['VH'] + LINK + c['VL']
    out.append(dict(idx=c['idx'], scfv_len=len(scfv), H3=c['CDRs']['H3'], L3=c['CDRs']['L3'],
                    mut_H=c['mut_H'], mut_L=c['mut_L'], scfv=scfv, antigen=AG))
    print(f"cand {c['idx']}: VH mut {c['mut_H']}, VL mut {c['mut_L']}, H3={c['CDRs']['H3']}, L3={c['CDRs']['L3']}, scFv {len(scfv)} aa")
json.dump(out, open('/home/boltzmann10/.sci/cache/scratch/task002/eval_candidates.json','w'), indent=1)
print('saved eval_candidates.json')
# show full CDR table
for c in cands:
    print(c['idx'], {k: v for k, v in c['CDRs'].items()})
