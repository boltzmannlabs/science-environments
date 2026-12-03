import hashlib, json, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
p=R+'/result_review_fresh_postval.json'
print('fresh review exists:',os.path.exists(p),'size:',os.path.getsize(p) if os.path.exists(p) else None)
if os.path.exists(p):
    print('sha:',sha(p))
    d=json.load(open(p))
    print('top keys:',list(d.keys())[:20])
    print('worker/run:',d.get('worker'),d.get('run_id'),d.get('phase'),d.get('status'))
# verify key artifact hashes claimed by reviewer
for f,exp in [('lcat_results/report_recovery.md','e7002abd'),('lcat_results/benchmark_comparison_recovery.csv','23b354c3'),('runs/s9_eval/metrics.json','9d9b8a1e'),('runs/s9_eval/endpoint_definitions.json','a52f255f'),('runs/s10_codesign/out/5bv7.pdb','48edcc45'),('runs/s8_fullatom_candidates/identity_gate.json','e00860f2'),('review_manifest_v2.sha256','b3be3bcf'),('src/injected/injection_verification.json','bc90856a'),('src/injected/injection_verification_v2.json','bc90856a')]:
    print(f,sha(R+'/'+f)[:8],'match' if sha(R+'/'+f).startswith(exp) else 'MISMATCH expected '+exp)
