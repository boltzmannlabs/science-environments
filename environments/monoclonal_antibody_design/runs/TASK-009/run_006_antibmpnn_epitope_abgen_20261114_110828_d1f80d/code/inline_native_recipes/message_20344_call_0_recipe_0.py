import json
p = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/raw/reference_control_nodeapi_result.json"
d = json.load(open(p))
def show(o, indent=0, key=""):
    pad = " " * indent
    if isinstance(o, dict):
        for k, v in o.items():
            if isinstance(v, (dict, list)):
                print(f"{pad}{k}:")
                show(v, indent + 2, k)
            else:
                s = str(v)
                print(f"{pad}{k} = {s[:120]}{'...' if len(s)>120 else ''}")
    elif isinstance(o, list):
        for i, v in enumerate(o[:6]):
            if isinstance(v, (dict, list)):
                print(f"{pad}[{i}]")
                show(v, indent + 2)
            else:
                print(f"{pad}[{i}] {str(v)[:120]}")
show(d)
