import subprocess, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
r=subprocess.run(['python3',L,'--root',R,'check-complete'],capture_output=True,text=True)
st=json.loads(r.stdout)
print('current:',json.dumps(st))
rev={'worker':'monoclonal-evidence-reviewer-v2','run_id':'sa-0-3f71b7b4','phase':'result_review',
 'verdict':'accept_with_notes','plan_sha256':st['plan_sha256'],'results_sha256':st['results_sha256'],'unresolved_required':[],
 'notes':'GENUINE fresh post-validation independent review via antibody-specialist-v2 entry sa-0-636eee10 -> coordinator sa-0-d19e5ae5 -> leaf monoclonal-evidence-reviewer-v2 sa-0-3f71b7b4 (digest-correction return sa-0-316218b5), registered 2026-11-26. Ten findings imported and dispositioned. Confirms PARTIAL/BLOCKED: attempted recovery closure verified (sequence endpoints AAR 0.2665/0.3158, CAAR 0.1667) but the ORIGINAL full-atom/interface task remains incomplete — EP3a-c/EP4/EP5-allatom/EP6 DockQ/EP7 contacts+clashes explicitly UNAVAILABLE with geometric-failure evidence, never waived or zeroed. Native-H3 leak gate, freeze-before-unseal, identity/co-design negatives, single-case framing and manifest integrity verified. Metadata-only manifest drift documented (erratum + v3 manifest, 0/108 mismatches); no scientific artifact, metric or frozen timestamp altered.',
 'artifacts':[{'path':'result_review_fresh_postval.json','sha256':sha(R+'/result_review_fresh_postval.json')},
              {'path':'review_erratum_manifest_drift.json','sha256':sha(R+'/review_erratum_manifest_drift.json')},
              {'path':'review_manifest_v3.sha256','sha256':sha(R+'/review_manifest_v3.sha256')}]}
json.dump(rev,open(R+'/execution/fresh_review_record.json','w'))
r=subprocess.run(['python3',L,'--root',R,'record-review','--file','execution/fresh_review_record.json'],capture_output=True,text=True)
print('record-review:',r.stdout.strip() or r.stderr.strip()[-300:])
r=subprocess.run(['python3',L,'--root',R,'check-complete'],capture_output=True,text=True)
print('FINAL check-complete:',r.stdout.strip())
