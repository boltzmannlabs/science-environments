import json
d = json.load(open('results/task_009_trem2_scfv_design/run_002_igdesign_local/raw/submission_records_corrected.json'))
for r in d: print(r['cand'], r['submit_response']['docId'])
m = json.load(open('results/task_009_trem2_scfv_design/run_002_igdesign_local/metrics.json'))
print('--- v3 panel doc_ids:')
for s in m['v3_panel']: print(s['candidate'], s['doc_id'], s['iptm'], s['echo_exact_match'])
print('--- ref scfv fasta:')
h=None
for ln in open('src/task_009_trem2_scfv_design/run_002_igdesign_local/inputs/ref_scFv.fasta'):
    print(ln[:80].rstrip())
