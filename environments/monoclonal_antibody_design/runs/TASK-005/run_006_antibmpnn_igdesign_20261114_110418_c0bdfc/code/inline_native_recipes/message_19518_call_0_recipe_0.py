import json
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
c=json.load(open(f"{E}/configs/task_009_trem2_scfv_design/run_001_antibmpnn_matched.json"))
# find the AntiBMPNN tool_call and print its payload
def find_tc(obj, path=""):
    if isinstance(obj, dict):
        if obj.get("tool","").startswith("AntiBMPNN") or "antibmpnn" in str(obj.get("tool","")).lower():
            print("PATH:", path)
            print(json.dumps(obj, indent=1)[:3000])
        for k,v in obj.items(): find_tc(v, f"{path}.{k}")
    elif isinstance(obj, list):
        for i,v in enumerate(obj): find_tc(v, f"{path}[{i}]")
find_tc(c)
print("\n=== cdr_mask.json ===")
m=json.load(open(f"{E}/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/cdr_mask.json"))
print(json.dumps(m, indent=1)[:2000])
print("\n=== scFv fasta header ===")
h=open(f"{E}/src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/inputs/ref_scFv.fasta").read()
print(h[:400])