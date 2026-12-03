import json, subprocess, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r = subprocess.run(['python3',L,'--root',str(root),'block','--stage','G1.E4_protenix_refinement_v2','--reason','Spec typo in v2 replacement: declared output runs/EVAL/ev_refine_scores_v2.json but the actual byte-verified artifact is runs/EVAL/ev_refine_scores_v2.csv (sha 1fa428aa...). No scientific change; correcting the declared output path via v3 replacement.'],capture_output=True,text=True)
print('block:', r.stdout.strip(), r.stderr.strip()[-200:])
plan = json.load(open(root/'plan_run004_g1.json'))
s = dict([x for x in plan['stages'] if x['id']=='G1.E4_protenix_refinement'][0])
s['id']='G1.E4_protenix_refinement_v3'; s['kind']='manual'; s['command']=None; s.pop('cwd',None); s.pop('resources',None)
s['outputs']=[{'path':'runs/EVAL/ev_refine_scores_v2.csv'}]
s['parameters']=dict(s.get('parameters') or {}); s['parameters']['v2_note']='Postprocess-only versioned replacement (v3 fixes v2 output-extension typo: .json->.csv). Refinement outputs byte-unchanged from validated run; no GPU rerun.'
(root/'.execution/e4v3.json').write_text(json.dumps(s))
r = subprocess.run(['python3',L,'--root',str(root),'replace-stage','--stage','G1.E4_protenix_refinement_v2','--file',str(root/'.execution/e4v3.json'),'--reason','Correct declared output extension typo (.json->.csv) in the v2 postprocess replacement; artifact bytes already verified.'],capture_output=True,text=True)
print('replace:', r.stdout.strip(), r.stderr.strip()[-200:])