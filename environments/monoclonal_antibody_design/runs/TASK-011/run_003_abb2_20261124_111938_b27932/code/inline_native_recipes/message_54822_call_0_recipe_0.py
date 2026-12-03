import json, hashlib, shutil
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
shutil.copyfile(R+'/results/benchmark_comparison.csv', R+'/results/benchmark_comparison_v4.csv')
p=R+'/.execution/replacement_benchmark_comparison_v3.json'
d=json.load(open(p)); d['id']='S_benchmark_comparison_v4'; d['version']='4'
d['outputs']=[{"path":"results/benchmark_comparison_v4.csv"}]
json.dump(d,open(R+'/.execution/replacement_benchmark_comparison_v4.json','w'),indent=2)
print(hashlib.sha256(open(R+'/results/benchmark_comparison_v4.csv','rb').read()).hexdigest())
