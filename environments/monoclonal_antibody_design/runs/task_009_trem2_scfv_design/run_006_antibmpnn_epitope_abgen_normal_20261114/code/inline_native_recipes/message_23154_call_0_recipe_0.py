import json
REF = json.load(open('/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/trem2_results/metrics.json'))
s = REF.get('samples') or REF.get('candidates')
for cid, c in s.items():
    print(cid, "iptm", c['boltz2']['iptm'], "ref_delta", c.get('deltas_vs_reference',{}).get('iptm'))
