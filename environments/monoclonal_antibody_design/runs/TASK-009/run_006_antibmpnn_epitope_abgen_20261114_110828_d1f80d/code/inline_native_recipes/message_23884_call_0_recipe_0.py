import json
d = json.load(open("/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_epitope_abgen_local/outputs/local_run1/original_gates_evaluation.json"))
def region(ch, r):
    if ch == "A": return "antigen"
    cdr = (ch=="H" and ((28<=r<=35) or (53<=r<=60) or (99<=r<=112))) or (ch=="L" and ((42<=r<=47) or (65<=r<=67) or (104<=r<=112)))
    return f"{ch}_CDR" if cdr else f"{ch}_framework"
for i, s in d["samples"].items():
    from collections import Counter
    c = Counter(region(ch, l) for (ch, l, r, dist) in s["violations_outside_2p5_4p5"])
    print(f"sample {i}: {dict(c)}")
