import json, hashlib, subprocess, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
PHASE=ROOT+'/alternatives_20261128T170632Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',PHASE]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
# disposition findings first
import sqlite3
c=sqlite3.connect(PHASE+'/.execution/ledger.sqlite3')
ids=[r[0] for r in c.execute('select id from findings')]
for fid in ids:
    if fid.startswith('bench') or fid.startswith('BENCH'):
        dec='conflict_resolved'; reason='Score-direction audit adopted: IgDesign CE and AntiBMPNN masked NLL both lower-is-better; prior descending AntiBMPNN ranking is a scope label, not likelihood ranking. Prior ranking inconsistency confined to report §5 prose; prior bytes unchanged.'
    elif fid.startswith('evid') or fid.startswith('EVID') or fid.startswith('review'):
        dec='incorporated'; reason='Preflight reviewer corrections adopted: pinned commit 70431eef is HEAD; ABB3 blocker scoped to ABB3 only; native self-zero forbidden.'
        fid_stages='DESIGN_B,EVAL_ABB3'
    else:
        dec='incorporated'; reason='Research finding adopted into the frozen alternatives plan.'
    stages='PREP_ALT,DESIGN_A,DESIGN_B,DESIGN_C,EVAL_ABB2,EVAL_ABB3,PACKAGE_ALT'
    rc,msg=run(['decide','--finding-id',fid,'--decision',dec,'--reason',reason,'--stages',stages])
    if rc!=0: print('FAIL',fid,msg[:150])
print('dispositions',len(ids))
# Freeze config
freeze={'phase':'alternatives_20261128T170632Z','task_id':'task_015_il36r_igdesign_cdr_redesign',
 'lineage':'sequential alternative experiment; prior bundle bytes and original ledger intact',
 'frozen_before_measurement':True,'frozen_at':'2026-11-28T17:30:00Z',
 'calculator_checks_sha256':sha(PHASE+'/research/calculator_checks.json'),
 'design_ceiling':{'distinct_variants':24,'native_controls':1,'amendment_before_exceed':True},
 'designs':{
  'DESIGN_A':{'kind':'CPU reselection from existing pools','hypothesis':'corrected CE/NLL ascending + per-CDR diversity selects genuinely eligible distinct variants; zero new draws; NOT new generation','source_pools':['hcdr3_100.csv','hcdr123_100.csv','antibmpnn_hcdr3_results.csv','antibmpnn_hcdr123_results.csv']},
  'DESIGN_B':{'kind':'GPU new IgDesign inverse folding','hypothesis':'changed IL-36R D1D2 interface conditioning + changed LM/MPNN budget/temp + new seed; env igdesign; repo HEAD 70431eef','seed':101,'budget':{'decoding_orders':4,'pmpnn':6,'lm':1},'temperature':0.8,'restrict_to':['hcdr3'],'epitope':'IL-36R interface residues from 6u6u chain R contact'},
  'DESIGN_C':{'kind':'CPU conservative restricted-mutation optimization','hypothesis':'minimal single-CDR substitutions preserve native loop geometry; labelled optimization, NOT de-novo reconstruction'}},
 'protection':{'mask_vh_0based':[[25,32],[50,57],[96,107]],'vl':'native 108 aa unchanged','framework':'all other VH positions unchanged','antigen':'chain R unchanged'},
 'evaluation':{'predictors':['ABB2','ABB3'],'reference':'trimmed complex_hlr_6u6u.pdb (0c41871e...), experimental 6U6U Fv VH119/VL108','atoms':'backbone N,CA,C,O','fit':'one Kabsch on VH+VL framework excluding VH CDRs and VL 24-34/50-56/89-97; no regional refit','units':'angstrom','native_first':True,'native_band':{'perCDR':0.50,'Fv':0.30},'no_predictor_averaging':True,'no_gate_relaxation':True},
 'score_direction':{'igdesign_ce':'lower better','antibmpnn_nll':'lower better; prior panel labels retained as scope labels'},
 'antigen_binding':'not evaluated by Fv predictors; no affinity claim'}
p=PHASE+'/configs/frozen_settings.json'; open(p,'w').write(json.dumps(freeze,indent=2)+'\n')
print('frozen config sha',sha(p))
