import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
plan=json.load(open(str(RUN/"execution/rebuild_plan.json")))
sh=lambda p: hashlib.sha256((RUN/p).read_bytes()).hexdigest()
def arts(paths): return [{"path":p,"sha256":sh(p)} for p in paths]
aar_def=plan["endpoints"][0]["definition"]; scr_def=plan["endpoints"][1]["definition"]
specs={s["id"]:s for s in plan["stages"]}
ev={}
for sid,s in specs.items():
    outs=[a["path"] for a in s["outputs"]]
    endpoints=[]
    if sid=="R3_aar": endpoints=[{"id":"native_aar","status":"computed","value":0.6667,"definition":aar_def,"control_id":"native_in_evaluator","evidence_path":"analysis/aar_evaluation.json"}]
    if sid=="R5_scrmsd": endpoints=[{"id":"structural_consistency","status":"computed","value":0.263,"definition":scr_def,"control_id":"same_predictor_native_model","evidence_path":"analysis/scrmsd_analysis.json"}]
    if sid=="R6_report": endpoints=[{"id":"native_aar","status":"computed","value":0.6667,"definition":aar_def,"control_id":"native_in_evaluator","evidence_path":"c5_results/metrics.json"},{"id":"structural_consistency","status":"computed","value":0.263,"definition":scr_def,"control_id":"same_predictor_native_model","evidence_path":"c5_results/metrics.json"}]
    ev[sid]={"outcome":"success","summary":s["parameters"]["note"],"artifacts":arts(outs),"endpoints":endpoints}
    (RUN/"execution/evidence"/(sid+".json")).write_text(json.dumps(ev[sid],indent=2))
print("evidence written for",list(ev))
