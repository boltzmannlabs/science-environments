# r-s3-identity: gate executed (negative for injected folds; co-design also negative) -> validate with negative evidence.
import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={'outcome':'negative',
 'summary':'Identity+geometric gate executed on 32 injected folds: chains A/B/C, 19 H3 CAs and sidechains present, 0 HETATM, median pairwise H3 RMSD 0.569 A; BUT all 32 have collapsed H3 (7 CA-CA bonds <2.5 A each, min 0.07 A) -> excluded as valid structures. WF4-B co-design also failed geometry (1 bond 1.47 A, one 35.42 A). No candidate-specific valid full-atom complex exists; structural/interface endpoints EP3a-c/EP4/EP5-allatom/EP6/EP7 cannot be computed on valid structures.',
 'artifacts':[{'path':'runs/s8_fullatom_candidates/identity_gate.json','sha256':sha(R+'/runs/s8_fullatom_candidates/identity_gate.json')}],
 'endpoints':[]}
json.dump(ev,open(R+'/execution/ev_s3.json','w'))
r=subprocess.run(['python3',L,'--root',R,'validate','--stage','r-s3-identity','--evidence',R+'/execution/ev_s3.json'],capture_output=True,text=True)
print('r-s3:',r.stdout.strip() or r.stderr.strip()[-300:])
