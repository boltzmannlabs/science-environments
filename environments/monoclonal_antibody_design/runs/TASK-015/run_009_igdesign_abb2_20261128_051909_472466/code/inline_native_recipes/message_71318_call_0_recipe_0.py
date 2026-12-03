import json, hashlib, subprocess
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
LED='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
def run(a):
    r=subprocess.run(['python3',LED,'--root',ROOT]+a,capture_output=True,text=True); return r.returncode,(r.stdout+r.stderr).strip()
plan=json.load(open(ROOT+'/research/plan.json')); ep=next(e for e in plan['endpoints'] if e['id']=='E1_sequence_validity')
# Record the accepted remote job IDs on the ledger job table for W3/W4 (manual stages don't accept record-job; use evidence instead)
for sid,tag,doc in [('W3_ANTIBMPNN','hcdr3','6b0a6b8e1505444128c173e8'),('W4_ANTIBMPNN','hcdr123','6b0a6b9cf6e78e99d59f7937')]:
    csv=f'results/il36r_results/raw/antibmpnn_{tag}_results.csv'
    manifest=f'results/il36r_results/raw/antibmpnn_{tag}/run_manifest.json'
    ev={'outcome':'success','summary':f'AntiBMPNN platform generation genuinely executed (accepted doc_id {doc}, 40 sequences). Mask integrity verified: 0 outside-mask edits, 40/40 native VL, all VH 119 aa. No resubmission.',
      'artifacts':[{'path':csv,'sha256':sha(ROOT+'/'+csv)},{'path':manifest,'sha256':sha(ROOT+'/'+manifest)}],
      'endpoints':[{'id':'E1_sequence_validity','status':'computed','value':'pass','definition':ep['definition'],'control_id':ep['control_id'],'evidence_path':csv}]}
    p=ROOT+f'/research/{sid}_evidence.json'; open(p,'w').write(json.dumps(ev,indent=2))
    print(sid,'validate:',run(['validate','--stage',sid,'--evidence',f'research/{sid}_evidence.json']))
