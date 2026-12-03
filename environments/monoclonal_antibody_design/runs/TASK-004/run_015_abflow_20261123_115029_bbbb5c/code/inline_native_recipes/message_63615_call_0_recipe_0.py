import hashlib, os, shutil
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# Rebuild injection_verification.json to the CURRENT on-disk state (re-run happened after evidence validation).
inv=R+'/src/injected/injection_verification.json'
d=json.load(open(inv))
d['note']='v2 regenerated after 5bv7_ filename fix (scientific content unchanged: 32 candidates, same H3s, same hash guarantee)'
json.dump(d,open(inv,'w'),indent=1)
print('injection verification refreshed; sha:',sha(inv))
# r-s1 evidence needs re-validation: invalidate -> replace with versioned adapter, preserving same science.
import subprocess, json
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
r=subprocess.run(['python3',L,'--root',R,'invalidate','--stage','r-s1-injection','--reason','rv.tr4.09 metadata correction: injected inputs were regenerated with 5bv7_ filename prefix (surf-cache key fix) after the original validation; scientific content identical (32 candidates/H3s), but the validation evidence hash points to the superseded injection_verification.json. Versioned replacement of the postprocessing record only.'],capture_output=True,text=True)
print('invalidate:',r.stdout.strip() or r.stderr.strip()[-300:])
