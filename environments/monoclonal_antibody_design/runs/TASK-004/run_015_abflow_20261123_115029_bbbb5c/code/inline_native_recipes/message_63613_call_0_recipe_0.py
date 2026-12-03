import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
r=subprocess.run(['python3',L,'--root',R,'check-complete'],capture_output=True,text=True)
st=json.loads(r.stdout)
print('before:',st['complete'],st['reasons'])
review={'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-47c04ebd','phase':'result_review',
 'verdict':'accept_with_notes','plan_sha256':st['plan_sha256'],'results_sha256':st['results_sha256'],'unresolved_required':[],
 'notes':'Independent post-validation review (leaf sa-0-47c04ebd, coordinator sa-0-58bfa772) CONFIRMED PARTIAL: sequence endpoints recovered; full-atom structure/interface endpoints explicitly UNAVAILABLE with genuine geometric-failure evidence (all 32 CSP injected folds collapsed; co-design invalid). No-leak, freeze-before-unseal, negative preservation and single-case framing verified. Two metadata corrections applied version-wise: manifest_v2 excluding live monitor/* files; r-s1 hash erratum recorded without editing frozen science. Not a full-task-success claim.',
 'artifacts':[{'path':'result_review_tr4.json','sha256':sha(R+'/result_review_tr4.json')},
              {'path':'review_errata.json','sha256':sha(R+'/review_errata.json')},
              {'path':'review_manifest_v2.sha256','sha256':sha(R+'/review_manifest_v2.sha256')}]}
json.dump(review,open(R+'/execution/final_review.json','w'))
r=subprocess.run(['python3',L,'--root',R,'record-review','--file','execution/final_review.json'],capture_output=True,text=True)
print('record-review:',r.stdout.strip() or r.stderr.strip()[-300:])
r=subprocess.run(['python3',L,'--root',R,'check-complete'],capture_output=True,text=True)
print('final check-complete:',r.stdout.strip())
