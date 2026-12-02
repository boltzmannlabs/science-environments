import json, hashlib
A=json.load(open("/home/boltzmann10/.sci/cache/scratch/codex_chat_monitor_20261116/task14_saved_artifact_audit.json"))
print("== audit keys:", list(A.keys()))
fails=[f for f in A.get("checks",A.get("failures",[])) if isinstance(f,dict) and not f.get("pass",f.get("ok",True))]
for f in fails: print("FAIL:", json.dumps(f)[:400])
N="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
T="task_014_fxi_igdesign_cdr_redesign"
d=json.load(open(f"{N}/results/{T}/run_001_antibmpnn_fixed_backbone/run.json"))
print("\n== run.json evidence:")
for k,v in d["evidence"].items(): print(f"[{k}] {v}")
fc=f"{N}/src/{T}/run_001_antibmpnn_fixed_backbone/inputs/execution_records/full_config.json"
print("\nfull_config.json actual sha256:", hashlib.sha256(open(fc,'rb').read()).hexdigest())
print("original_config_sha256 recorded:", d.get("original_config_sha256") or d["evidence"].get("original_config_sha256"))
print("top-level keys:", [k for k in d.keys() if "config" in k.lower() or "sha" in k.lower()])
