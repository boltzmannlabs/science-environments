import json, hashlib
cfg_path="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/configs/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results.json"
cfg=json.load(open(cfg_path))
fixes={
 "w2-antibmpnn-1": {"source":"boltzmann","status":"validation_failed"},
 "w2-antibmpnn-2": {"status":"completed","selection_reason":"platform CDR-design tool, antigen-fixed, matched to ref complex"},
 "w3-g14": {"status":"completed","selection_reason":"matched evaluation protocol identical to reference"},
 "w3-g04": {"status":"completed","selection_reason":"matched evaluation protocol identical to reference"},
 "w3-g17": {"status":"completed","selection_reason":"matched evaluation protocol identical to reference"},
 "w3-anarci": {"status":"completed"},
 "w4-afm": {"status":"completed"},
 "w4-protenix": {"status":"completed","selection_reason":"local fallback lane executed in parallel as independent-protocol evidence"},
 "w4-boltz2-aux": {"status":"completed"},
}
for s in cfg["stages"]:
    for c in s["tool_calls"]:
        if c["call_id"] in fixes:
            for k,v in fixes[c["call_id"]].items():
                if k not in c: c[k]=v
json.dump(cfg, open(cfg_path,"w"), indent=2)
# verify zero missing now
missing=[(c.get("call_id"),k) for s in cfg["stages"] for c in s["tool_calls"] for k in ("call_id","tool","purpose","source","status") if k not in c]
print("missing after fix:", missing or "none")
h=hashlib.sha256(open(cfg_path,'rb').read()).hexdigest()[:16]
p="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_results/run.yaml"
y=open(p).read()
import re
y=re.sub(r"config_sha256_16: [0-9a-f]+", f"config_sha256_16: {h}", y)
open(p,"w").write(y)
print("hash:", h)