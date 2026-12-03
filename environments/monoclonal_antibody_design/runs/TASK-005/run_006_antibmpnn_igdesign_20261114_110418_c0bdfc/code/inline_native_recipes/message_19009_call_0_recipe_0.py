import json, hashlib
cfg_path="configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
cfg=json.load(open(cfg_path))
# check all tool_calls have identity fields
missing=[]
for s in cfg["stages"]:
    for c in s["tool_calls"]:
        for k in ("call_id","tool","purpose","source","status"):
            if k not in c: missing.append((c.get("call_id"),k))
print("missing identity fields:", missing or "none")
h=hashlib.sha256(open(cfg_path,'rb').read()).hexdigest()[:16]
p="src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/run.yaml"
y=open(p).read().replace("config_sha256_16: 30efd044ea266d49", f"config_sha256_16: {h}")
open(p,"w").write(y)
print("run.yaml hash updated to", h)
