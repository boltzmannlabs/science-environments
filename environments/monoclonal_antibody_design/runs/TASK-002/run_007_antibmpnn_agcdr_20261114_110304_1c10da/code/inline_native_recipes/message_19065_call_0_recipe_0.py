import json
rows = json.load(open('agcdr1_eval_scores.json'))
# replace cand4 with cand4b (verified)
rows = [r for r in rows if r['tag'] != 'agcdr1_cand4']
rows.append(dict(tag='agcdr1_cand4', iptm=0.5379, plddt=0.8516, epi=17, epi_cov=0.607,
                 hs=[37,41], h5_rec=None, seq_ok=True))
rows.sort(key=lambda r: -r['iptm'])
print('AGCDR1 LANE (backbone-redirected + AntiBMPNN sequence design):')
for r in rows:
    print(f"  {r['tag']}: ipTM {r['iptm']}, pLDDT {r['plddt']}, epitope {r['epi']}/28, hotspots {r['hs']}")
json.dump(rows, open('agcdr1_eval_scores_final.json','w'), indent=1)
print()
print('best: agcdr1_cand5 ipTM 0.8383, cand2 0.7458')
