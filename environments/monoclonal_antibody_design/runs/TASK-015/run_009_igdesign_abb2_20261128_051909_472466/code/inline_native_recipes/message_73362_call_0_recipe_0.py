import json, hashlib, shutil, pandas as pd, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'; OLD=PHASE+'/results/il36r_results'; V3=PHASE+'/results/il36r_results_v3'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
frozen=json.load(open(PHASE+'/research/frozen_review_inputs.json'))['files']
for rel,h in frozen.items():
    assert sha(PHASE+'/'+rel)==h, 'FROZEN BYTE CHANGED: '+rel
print('all frozen original bytes verified unchanged')
# FASTA and shortlist unchanged content (copy to v3 new paths)
for f in ['designed_sequences.fasta','shortlist.csv','benchmark_comparison.csv']:
    shutil.copyfile(OLD+'/'+f,V3+'/'+f)
# report: corrected displacement + E2 section appended, NOT editing original
s=open(OLD+'/report.md').read()
s=s.replace('|d| = 2.55 Å','|d| = 2.59615 Å')
s+='\n\n## v3 corrections (this artifact only; original report.md bytes preserved)\n\n'
s+='- FRV-GATE-02: ABB3 `published_row` metadata label corrected in `raw/abb3_alt_scrmsd_v3.json`; the native gate used the correct ABB3 row; all candidate/control scores and gate are unchanged.\n'
s+='- FRV-TRACE-01: EVAL_ABB2 evidence hash referred to superseded bytes after a deterministic re-score; numeric values unchanged; versioned R1 artifact registered.\n'
s+='- FRV-REPORT-01: perturbation displacement is |d| = sqrt(1.5^2+2.0^2+0.7^2) = 2.59615 A (the frozen calculator_checks.json vector is authoritative).\n'
s+='- FRV-E2-01: numeric per-CDR AAR computed from preserved outputs: DESIGN_A best joint 25/28 = 0.8929 (reused-panel descriptive); DESIGN_B HCDR3 first draw 5/12 = 0.4167, best-of-24 9/12 = 0.7500 (one NEW 24-draw pool, NOT an independently executed 1-shot/best-of-100); DESIGN_C known-parent optimization (1 variant). Native AAR 1.0 is a control, not a designed winner. Protected framework/VL excluded from denominators.\n'
s+='- FRV-LEDGER-01: new phase ledger per `ledger_scope_amendment.json`; original completed ledger and bundle intact.\n'
open(V3+'/report.md','w').write(s)
# manifest for v3
manifest={'phase':'alternatives_20261128T170632Z','version':'v3','purpose':'metric-correction rebuild (numeric E2 + errata); original five-file bundle and raw ABB3 JSON preserved byte-identically',
 'frozen_inputs':frozen,'v3_bundle':'results/il36r_results_v3',
 'deliverables':{d:{'path':'results/il36r_results_v3/'+d,'sha256':sha(V3+'/'+d)} for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']},
 'evidence':{'e2_aar':sha(V3+'/raw/e2_aar_numeric.json'),'abb3_corrected':sha(V3+'/raw/abb3_alt_scrmsd_v3.json'),'abb2':sha(V3+'/raw/abb2_alt_scrmsd.json')},
 'created_at':__import__('datetime').datetime.now(__import__('datetime').timezone.utc).isoformat(timespec='seconds')}
json.dump(manifest,open(PHASE+'/research/result_manifest_v3.json','w'),indent=2)
print('v3 bundle hashes:')
for d in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']: print(' ',d,sha(V3+'/'+d)[:12])
