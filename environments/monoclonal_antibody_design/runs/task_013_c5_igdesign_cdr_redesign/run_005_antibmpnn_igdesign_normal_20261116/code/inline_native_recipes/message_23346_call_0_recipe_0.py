import json, hashlib
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
# sanity: full_config.json == old scientific snapshot, unchanged
for run in ["run_001_antibmpnn_matched","run_002_igdesign_reconstruction"]:
    fc = f"src/$T/{run}/inputs/execution_records/full_config.json"
    d = json.load(open(fc))
    assert set(d) == {"task_id","run_id","workflow_id","objective","inputs","parameters","outputs","evaluation"}, (run, set(d))
    print(run, "full_config.json 8 scientific keys intact, sha:", sha(fc)[:16])
# 1. new 5-key configs (usage estimates; basis appended to observable_events below)
cfgs = {
 "run_001_antibmpnn_matched": {"use_subagent": False, "llm_model": "glm", "llm_version": "5.3",
   "tokens_used": {"input_output": "~410000", "cache_reads": "~1650000"}, "time_budget": {"minutes": "~115"}},
 "run_002_igdesign_reconstruction": {"use_subagent": False, "llm_model": "glm", "llm_version": "5.3",
   "tokens_used": {"input_output": "~150000", "cache_reads": "~600000"}, "time_budget": {"minutes": "~80"}},
}
for run, cfg in cfgs.items():
    p = f"configs/$T/{run}.json"
    json.dump(cfg, open(p, "w"), indent=2)
    d = json.load(open(p))
    assert set(d) == {"use_subagent","llm_model","llm_version","tokens_used","time_budget"}
    assert set(d["tokens_used"]) == {"input_output","cache_reads"} and set(d["time_budget"]) == {"minutes"}
    print(p, "5 keys exact; sha:", sha(p)[:16])
