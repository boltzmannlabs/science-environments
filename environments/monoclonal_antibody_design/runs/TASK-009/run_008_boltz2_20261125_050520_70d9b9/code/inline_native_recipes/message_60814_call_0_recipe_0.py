import json
f="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/trem2_results/metrics.json"
d=json.load(open(f))
print(json.dumps(d["outcome"],indent=1))
print("cands#",len(d["candidates"]))
print("control",d["matched_control"])
print("\n=== shortlist head ===")
print("\n".join(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/trem2_results/shortlist.csv").read().splitlines()[:6]))
print("\n=== reference_comparison head ===")
print("\n".join(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/trem2_results/reference_comparison.csv").read().splitlines()[:5]))
print("\n=== benchmark_comparison ===")
print(open("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/trem2_results/benchmark_comparison.csv").read())
