import json, hashlib, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
plan = json.load(open(root/'plan_run004_g1.json')); epd = {e['id']:e for e in plan['endpoints']}
def A(rel): return {'path':rel,'sha256':sha(root/rel)}
def EP(code, value, path):
    eid = next(k for k in epd if k.startswith(code+'_'))
    return {'id':eid,'status':'computed','value':value,'evidence_path':path,'definition':epd[eid]['definition'],'control_id':epd[eid]['control_id']}
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
ev = {'outcome':'success','summary':'Postprocess-only v3 (fixes v2 extension typo): refinement outputs byte-unchanged. 10/10 records x 15 poses; shortlist best-of-15 ipTM 0.65-0.8236 vs H965 0.6537 / D12 0.6195; 8/8 above matched H965. No GPU rerun.',
 'artifacts':[A('runs/EVAL/ev_refine_scores_v2.csv'), A('runs/EVAL/ev_refine_run004.log')],
 'endpoints':[EP('E06','10/10 records refined (15 poses each); 8/8 shortlist above matched H965 best-of-15 ipTM 0.6537','runs/EVAL/ev_refine_scores_v2.csv')]}
(root/'.execution/e4v3_evidence.json').write_text(json.dumps(ev))
r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage','G1.E4_protenix_refinement_v3','--evidence',str(root/'.execution/e4v3_evidence.json')],capture_output=True,text=True)
print('E4v3:', r.stdout.strip(), r.stderr.strip()[-200:])
# now R1v2 (deps complete)
ev = json.load(open(root/'.execution/G1.R1_assemble_outputs_v2_evidence.json'))
r = subprocess.run(['python3',L,'--root',str(root),'validate','--stage','G1.R1_assemble_outputs_v2','--evidence',str(root/'.execution/G1.R1_assemble_outputs_v2_evidence.json')],capture_output=True,text=True)
print('R1v2:', r.stdout.strip(), r.stderr.strip()[-200:])