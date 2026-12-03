import json, hashlib, os, shutil, datetime, pandas as pd
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
OLD=PHASE+'/results/il36r_results'; V3=PHASE+'/results/il36r_results_v3'
os.makedirs(V3+'/raw',exist_ok=True); os.makedirs(V3+'/structures',exist_ok=True)
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# 1) Corrected ABB3 JSON copy (published_row label fixed) at NEW path; scores/gate unchanged
a3=json.load(open(OLD+'/raw/abb3_alt_scrmsd.json'))
a3['published_row']={"HCDR1":0.6263,"HCDR2":0.3967,"HCDR3":1.1363,"HCDR123":0.8428,"Fv":0.5498}
a3['erratum']={'at':datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
 'issue':'FRV-GATE-02: published_row field previously mislabeled with ABB2 row',
 'effect':'cosmetic metadata only; native control used correct ABB3 row; all scores/gate unchanged',
 'original_bytes_preserved_at':'results/il36r_results/raw/abb3_alt_scrmsd.json'}
json.dump(a3,open(V3+'/raw/abb3_alt_scrmsd_v3.json','w'),indent=2)
# copy ABB2 metrics + numeric AAR + panel + design outputs to v3 raw (new paths)
for f in ['abb2_alt_scrmsd.json','e2_aar_numeric.json','alt_panel.json','design_a_selected.json','design_b_samples.csv','design_c_variants.csv']:
    shutil.copyfile(OLD+'/raw/'+f if os.path.exists(OLD+'/raw/'+f) else PHASE+'/results/il36r_results/raw/'+f, V3+'/raw/'+f)
# 2) v3 metrics: copy old, add numeric E2 + errata
m=json.load(open(OLD+'/metrics.json'))
m['phase']='alternatives_20261128T170632Z_v3'; m['version']=3
m['lineage']='metric-correction rebuild of il36r_results; original bundle bytes preserved unchanged'
m['corrected_at']=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
m['E2_numeric_AAR']=json.load(open(V3+'/raw/e2_aar_numeric.json'))['arms']
m['E2_definitions']={'protected_excluded':True,'denominators':{'HCDR1':8,'HCDR2':8,'HCDR3':12,'HCDR123_joint':28},
 'DESIGN_A':'reused-pool descriptive recovery, NOT new generation','DESIGN_B':'one NEW 24-draw pool: first-draw and best-of-24, NOT separately executed 1-shot/best-of-100',
 'DESIGN_C':'known-parent optimization, NOT unbiased reconstruction','native_control':'AAR 1.0 by definition; not a designed winner'}
m['errata']={'FRV-GATE-02':"ABB3 published_row label corrected in v3 raw copy; scores/gate unchanged; original raw preserved",
 'FRV-TRACE-01':"EVAL_ABB2 evidence hash traceability documented; deterministic re-score; values unchanged",
 'FRV-REPORT-01':"displacement |d| corrected to 2.59615 in v3 report",
 'FRV-E2-01':"numeric per-CDR AAR added here; string values in prior evidence were not AAR",
 'FRV-LEDGER-01':"new phase ledger per ledger_scope_amendment.json; original ledger intact"}
json.dump(m,open(V3+'/metrics.json','w'),indent=2)
print('v3 raw + metrics written; corrected |d| =',round((1.5**2+2.0**2+0.7**2)**0.5,5))
