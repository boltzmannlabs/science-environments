import json
RUN = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched"
d = json.load(open(RUN + "/inputs/execution_records/full_config.json"))
# find boltz2 control experiment config
def walk(o, path=""):
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + "/" + k)
    elif isinstance(o, list):
        for i, v in enumerate(o):
            walk(v, f"{path}[{i}]")
    else:
        s = str(o)
        if any(t in s for t in ("Boltz2", "boltz2", "EVQL", "DIQMT")) or "experiment" in path.lower() or "job" in path.lower():
            if len(s) < 300:
                print(path, "=", s)
walk(d)
print("\n--- top keys:", list(d.keys()))
