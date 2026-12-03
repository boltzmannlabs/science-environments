from pathlib import Path
import pickle,json,statistics
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/raw/abflow_benchmark_setup/rabd_paratope_h3_results')
with (base/'metrics.pkl').open('rb') as f: metrics=pickle.load(f)
print('n',len(metrics),'keys',metrics[0].keys())
for k in metrics[0]:
 vals=[m[k] for m in metrics]; print(k, 'mean',sum(vals)/len(vals),'std',statistics.pstdev(vals),'min',min(vals),'max',max(vals))
# identify 5bv7 index from summary
summ=[json.loads(x) for x in (base/'summary.json').read_text().splitlines() if x.strip()]
for s,m in zip(summ,metrics):
 if s['pdb'].lower()=='5bv7': print('5bv7',m)
