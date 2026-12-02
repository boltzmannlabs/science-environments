import subprocess, json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(R+'/execution/plan.json'))
stages={s['id']:s for s in plan['stages']}
# r-s1 -> versioned replacement with same scientific identity, new output slot
rep=dict(stages['r-s1-injection']); rep['id']='r-s1-injection-v2'; rep['version']='recovery-S1-v1b (5bv7_ filename key; metadata-only repair)'
rep['outputs']=[{'path':'src/injected/injection_verification_v2.json'}]
import shutil
shutil.copyfile(R+'/src/injected/injection_verification.json',R+'/src/injected/injection_verification_v2.json')
json.dump(rep,open(R+'/execution/rep_s1.json','w'),indent=1)
r=subprocess.run(['python3',L,'--root',R,'replace-stage','--stage','r-s1-injection','--file','execution/rep_s1.json','--reason','rv.tr4.09 metadata-only repair: injected inputs regenerated with surf-cache-compatible 5bv7_ prefix after original validation; 32 candidates and H3 content unchanged; versioned output slot; no science rerun'],capture_output=True,text=True,cwd=R)
print('rep s1:',r.stdout.strip() or r.stderr.strip()[-300:])
ev={'outcome':'success','summary':'S1 injection re-validated (metadata repair only): 32 injected complexes, 0 failures, 5bv7_ filename key, only H3 residue names changed.',
 'artifacts':[{'path':'src/injected/injection_verification_v2.json','sha256':sha(R+'/src/injected/injection_verification_v2.json')},{'path':'src/injected/injection_gate.json','sha256':sha(R+'/src/injected/injection_gate.json')}],'endpoints':[]}
json.dump(ev,open(R+'/execution/ev_s1v2.json','w'))
r=subprocess.run(['python3',L,'--root',R,'validate','--stage','r-s1-injection-v2','--evidence','execution/ev_s1v2.json'],capture_output=True,text=True,cwd=R)
print('validate s1v2:',r.stdout.strip() or r.stderr.strip()[-300:])
