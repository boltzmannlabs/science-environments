import json
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
d=json.load(open(f"{N}/results/{T}/run_001_antibmpnn_fixed_backbone/run.json"))
def walk(o, path=""):
    if isinstance(o,dict):
        for k,v in o.items(): walk(v, f"{path}.{k}")
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v, f"{path}[{i}]")
    elif isinstance(o,str) and ("@" in o or "<" in o or ";" in o or "results/structures" in o):
        print(f"{path}: {o[:180]}")
walk(d)
