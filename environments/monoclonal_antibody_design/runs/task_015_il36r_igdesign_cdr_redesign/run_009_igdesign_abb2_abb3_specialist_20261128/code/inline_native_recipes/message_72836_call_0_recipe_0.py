import json, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
p=PHASE+'/research/plan.json'; plan=json.load(open(p))
fix={'DESIGN_A':['E2_recovery','E4_selection'],'DESIGN_B':['E1_validity','E2_recovery'],
 'DESIGN_C':['E1_validity','E4_selection'],'PANEL_ALT':['E4_selection'],
 'EVAL_ABB2':['E3_consistency'],'EVAL_ABB3':['E3_consistency'],'PACKAGE_ALT':['E4_selection']}
for s in plan['stages']:
    if s['id'] in fix: s['required_endpoints']=fix[s['id']]
open(p,'w').write(json.dumps(plan,indent=2)+'\n')
r=subprocess.run(['python3',LED,'--root',PHASE,'import-plan','--file',p],capture_output=True,text=True)
print('import-plan',r.returncode,(r.stdout+r.stderr).strip())
