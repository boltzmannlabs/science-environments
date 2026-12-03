import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(ROOT+'/research/plan.json')); ep3=next(e for e in plan['endpoints'] if e['id']=='E3_structural_consistency')
res=json.load(open(ROOT+'/results/il36r_results/raw/abb2_scrmsd.json'))
nat=res['native_control']
print('native gate',nat['gate_pass'],'Fv',nat['scrmsd_A']['Fv'])
# Register a new E3 stage for the qualified ABB2 evaluation
c=__import__('sqlite3').connect(ROOT+'/.execution/ledger.sqlite3')
spec=json.loads(c.execute("select spec from stages where id='W5_PANEL'").fetchone()[0])
news=dict(spec); news['id']='W5_ABB2'; news['operation']='abb2_local_structural_consistency'
news['inputs']=[{'path':'results/il36r_results/raw/boltz2_panel.json','sha256':sha(ROOT+'/results/il36r_results/raw/boltz2_panel.json')},
                {'path':'research/amendment_E3_frozen.json','sha256':sha(ROOT+'/research/amendment_E3_frozen.json')}]
news['outputs']=[{'path':'results/il36r_results/raw/abb2_scrmsd.json'}]
news['parameters']={'predictor':'ABB2 ImmuneBuilder rank-0','env':'rl_structure','tolerance':res['tolerance'],'native_gate':'pass'}
news['required_endpoints']=['E3_structural_consistency']
p=ROOT+'/research/W5_ABB2_stage.json'; open(p,'w').write(json.dumps(news,indent=2))
print('register stage:',run(['replace-stage','--stage','W5_PANEL','--file',p,'--reason','Qualified same-objective local ABB2 structural evaluation under frozen amendment c0a4836... after Boltz2 service-pending blocker; W5_PANEL was planned with no metrics. Boltz2 jobs preserved accepted/unknown, not resubmitted.']))
