import json, os, shutil
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
# W2_S3 collision: predictions/manifest.json path also used by W1? No — W1 uses runs_w1_v2. The collision is with
# the ORIGINAL W2_S3 stage (blocked) itself owning runs_w2/predictions etc. Use v2-prefixed copies.
p=R+'/.execution/w2s3_replacement.json'
d=json.load(open(p))
os.makedirs(R+'/runs_w2/eval_v2', exist_ok=True)
for src,dst in [('runs_w2/predictions/manifest.json','runs_w2/eval_v2/predictions_manifest.json'),
                ('runs_w2/evaluation_metrics.json','runs_w2/eval_v2/evaluation_metrics.json'),
                ('runs_w2/evaluation_per_complex.csv','runs_w2/eval_v2/evaluation_per_complex.csv')]:
    shutil.copy(os.path.join(R,src), os.path.join(R,dst))
paths=['runs_w2/eval_v2/predictions_manifest.json','runs_w2/eval_v2/evaluation_metrics.json','runs_w2/eval_v2/evaluation_per_complex.csv']
d['outputs']=[{"path":pp,"role":o['role']} for pp,o in zip(paths,d['outputs'])]
json.dump(d, open(p,'w'), indent=2)
print('s3 paths fixed')
