import json, os, hashlib
ok=[]; bad=[]
def chk(cond,msg): (ok if cond else bad).append(msg)
cfg_path="configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
cfg=json.load(open(cfg_path))
chk(all(k in c for s in cfg["stages"] for c in s["tool_calls"] for k in ("call_id","tool","purpose","source","status")), "tool_call identity fields")
h=hashlib.sha256(open(cfg_path,'rb').read()).hexdigest()[:16]
chk(h in open("src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/run.yaml").read(), "run.yaml hash current")
print("PASS", len(ok), "FAIL", len(bad)); [print(" -",m) for m in bad]
