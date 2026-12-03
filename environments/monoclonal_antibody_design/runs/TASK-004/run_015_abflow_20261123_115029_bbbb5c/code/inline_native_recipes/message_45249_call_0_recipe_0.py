import subprocess, json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={'outcome':'success','summary':'s0-reuse-gate: reused verified masked-input artifacts re-hashed byte-exact (masked cd5ddffc, antibody 1a1b79dd, antigen d532ebca, gate 60e504da); source dataset bfaa5a0e confirmed; verdict PASS',
 'artifacts':[{'path':'runs/s0_reuse/reuse_manifest.json','sha256':sha(NEW+'/runs/s0_reuse/reuse_manifest.json')}],'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s0.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s0-reuse-gate','--evidence',NEW+'/execution/ev_s0.json'],capture_output=True,text=True)
print(r.stdout.strip() or r.stderr.strip()[-300:])
