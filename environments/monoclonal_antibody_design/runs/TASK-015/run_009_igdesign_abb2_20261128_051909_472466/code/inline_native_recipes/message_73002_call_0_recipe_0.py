import json, hashlib, subprocess, os, datetime
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(PHASE+'/research/plan.json'))
eps={e['id']:e for e in plan['endpoints']}
RAW=PHASE+'/results/il36r_results/raw'
def ep(eid,val,path):
    return {'id':eid,'status':'computed','value':val,'definition':eps[eid]['definition'],'control_id':eps[eid]['control_id'],'evidence_path':path}
# ALT_PREP
ev={'outcome':'success','summary':'Phase prep: calculator checks PASS (rigid ~1e-14, perturbation analytic |d|/sqrt(N) matched, echo PASS); inputs hashed; frozen config registered.',
 'artifacts':[{'path':'configs/frozen_settings.json','sha256':sha(PHASE+'/configs/frozen_settings.json')},{'path':'research/calculator_checks.json','sha256':sha(PHASE+'/research/calculator_checks.json')}],'endpoints':[]}
open(PHASE+'/research/ev_ALT_PREP.json','w').write(json.dumps(ev,indent=2)); print('ALT_PREP',run(['validate','--stage','ALT_PREP','--evidence','research/ev_ALT_PREP.json']))
# DESIGN_A
p='results/il36r_results/raw/design_a_selected.json'
ev={'outcome':'success','summary':'DESIGN_A reselection: 16 distinct eligible variants from existing pools; CE/NLL lower-better; zero new draws; no outside-mask edits; native VL preserved.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],'endpoints':[ep('E2_recovery','16 distinct reselected; native in evaluator only',p),ep('E4_selection','CE/NLL ascending + diversity',p)]}
open(PHASE+'/research/ev_DESIGN_A.json','w').write(json.dumps(ev,indent=2)); print('DESIGN_A',run(['validate','--stage','DESIGN_A','--evidence','research/ev_DESIGN_A.json']))
# DESIGN_B
p='results/il36r_results/raw/design_b_samples.csv'
ev={'outcome':'success','summary':'DESIGN_B: 24 genuine new IgDesign draws, 24 distinct HCDR3; new seed 101, budget 4x6x1, temp 0.8, global antigen conditioning; custom epitope conditioning UNAVAILABLE (igdesign.structure_utils.crop absent at 70431eef), recorded honestly.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)},{'path':'research/design_b_epitope_blocker.json','sha256':sha(PHASE+'/research/design_b_epitope_blocker.json')}],
 'endpoints':[ep('E1_validity','pass',p),ep('E2_recovery','24 draws; native in evaluator only',p)]}
open(PHASE+'/research/ev_DESIGN_B.json','w').write(json.dumps(ev,indent=2)); print('DESIGN_B',run(['validate','--stage','DESIGN_B','--evidence','research/ev_DESIGN_B.json']))
# DESIGN_C
p='results/il36r_results/raw/design_c_variants.csv'
ev={'outcome':'success','summary':'DESIGN_C conservative restricted-mutation optimization: 1 eligible minimal variant (2 substitutions in HCDR3); zero new generator draws; labelled optimization not de-novo recovery.',
 'artifacts':[{'path':p,'sha256':sha(PHASE+'/'+p)}],'endpoints':[ep('E1_validity','pass',p),ep('E4_selection','minimal substitutions preserve native loop geometry',p)]}
open(PHASE+'/research/ev_DESIGN_C.json','w').write(json.dumps(ev,indent=2)); print('DESIGN_C',run(['validate','--stage','DESIGN_C','--evidence','research/ev_DESIGN_C.json']))
