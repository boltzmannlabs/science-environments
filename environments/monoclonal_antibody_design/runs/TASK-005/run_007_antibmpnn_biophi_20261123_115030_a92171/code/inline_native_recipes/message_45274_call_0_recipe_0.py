import json, os
from pathlib import Path
ENV = Path("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design")
TID = "task_005_gal3bp_glycan_aware_interface_refinement"
RID = "run_003_antibmpnn_e1matched"
cfg = ENV/"configs"/TID/RID
cfg.mkdir(parents=True, exist_ok=True)
(cfg/"../.." if False else cfg)
# configs/<task_id>/<run_id>.json is a FILE per spec
cfg_file = ENV/"configs"/TID/(RID + ".json")
# we accidentally made a dir; fix
try:
    cfg.rmdir(); print("removed empty dir", cfg)
except OSError as e:
    print("dir not empty:", e)
cfg_file.write_text(json.dumps({
 "use_subagent": True,
 "llm_model": "glm",
 "llm_version": "5.3",
 "tokens_used": {"input_output": "~2150000", "cache_reads": "~41000000"},
 "time_budget": {"minutes": "~1500"}
}, indent=1))
src = ENV/"src"/TID/RID
res = ENV/"results"/TID/RID
for d in [src/"code", src/"inputs"/"execution_records", src/"logs", res/"structures", res/"raw"]:
    d.mkdir(parents=True, exist_ok=True)
print("environment trees created:", src, res)
print("config written:", cfg_file)