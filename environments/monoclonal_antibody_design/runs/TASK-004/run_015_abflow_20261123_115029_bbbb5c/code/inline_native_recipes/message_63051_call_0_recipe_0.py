import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={'outcome':'success','summary':'Recovery package: report_recovery.md + benchmark_comparison_recovery.csv in lcat_results; environment run_008 config/results populated; review_manifest.sha256 with 109 hashed artifacts (no self-reference); full-atom endpoints explicitly UNAVAILABLE with geometric-failure blocker.',
 'artifacts':[{'path':'lcat_results/report_recovery.md','sha256':sha(R+'/lcat_results/report_recovery.md')},
              {'path':'lcat_results/benchmark_comparison_recovery.csv','sha256':sha(R+'/lcat_results/benchmark_comparison_recovery.csv')},
              {'path':'review_manifest.sha256','sha256':sha(R+'/review_manifest.sha256')}], 'endpoints':[]}
json.dump(ev,open(R+'/execution/ev_s5.json','w'))
r=subprocess.run(['python3',L,'--root',R,'validate','--stage','r-s5-package','--evidence',R+'/execution/ev_s5.json'],capture_output=True,text=True)
print('r-s5:',r.stdout.strip() or r.stderr.strip()[-300:])
