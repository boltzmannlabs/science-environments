import json, os, hashlib

rdir = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/research/workers"
for f in sorted(os.listdir(rdir)):
    p = os.path.join(rdir, f)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    print(f, os.path.getsize(p), h[:16])
