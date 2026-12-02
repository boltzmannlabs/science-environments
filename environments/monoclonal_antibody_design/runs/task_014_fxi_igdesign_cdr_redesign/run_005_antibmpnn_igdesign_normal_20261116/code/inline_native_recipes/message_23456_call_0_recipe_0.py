import json, os
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
R1s=os.path.join(N,"src",T,"run_001_antibmpnn_fixed_backbone")
R1r=os.path.join(N,"results",T,"run_001_antibmpnn_fixed_backbone")
d=json.load(open(os.path.join(R1r,"run.json")))
def resolve(a):
    rel=a[1:]
    if rel.startswith("benchmark/"): return os.path.join(N,rel)
    if rel.startswith("src/"): return os.path.join(R1s,rel[4:])
    if rel.startswith("results/"): return os.path.join(R1r,rel[8:])
    return None
bad=[]
def walk(o):
    if isinstance(o,dict):
        for v in o.values(): walk(v)
    elif isinstance(o,list):
        for v in o: walk(v)
    elif isinstance(o,str) and o.startswith("@"):
        p=resolve(o)
        if p is None or "<" in o or "(" in o or ";" in o or not os.path.exists(p): bad.append(o)
walk(d)
print("alias check (run-relative base):", "ALL RESOLVE — NONE templated/annotated/semicolon-joined" if not bad else bad)
# audit's own checker convention: verify v2 archive + figures exact paths exist
print("v2 archive dir exists:", os.path.isdir(os.path.join(R1r,"raw/boltz2/hcdr123_s13_v2_wronginput")))
print("figures dir exists:", os.path.isdir(os.path.join(N,"benchmark/monoclonal_antibody_design",T,"figures")))
