import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
d=json.load(open(R+'/.execution/evidence_benchmark_v3.json'))
d['artifacts']=[{"path":"results/benchmark_comparison_v4.csv","sha256":sha(R+'/results/benchmark_comparison_v4.csv')}]
d['endpoints'][0]['evidence_path']='results/benchmark_comparison_v4.csv'
json.dump(d,open(R+'/.execution/evidence_benchmark_v4.json','w'),indent=2)
