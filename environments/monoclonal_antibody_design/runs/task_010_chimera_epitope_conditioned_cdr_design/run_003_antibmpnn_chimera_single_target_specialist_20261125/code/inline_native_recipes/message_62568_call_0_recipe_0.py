from sci_tools import read_file
import json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
for fn in ["benchmark_analyst_task10.json","evidence_reviewer_task10.json"]:
    d=json.load(open(f"{RR}/research_records/{fn}"))
    print("="*20,fn)
    print("keys:",list(d.keys()))
    print("schema_version:",d.get("schema_version"),"task_id:",d.get("task_id"))
    print("worker:",d.get("worker"),"run_id:",d.get("run_id"),"native_run_id:",d.get("native_run_id"),"phase:",d.get("phase"))
    print("status:",d.get("status"),"exec:",d.get("scientific_execution_performed"))
    print("n findings:",len(d.get("findings",[])))
    print("artifacts:",[a.get("path","").split("/")[-1] for a in d.get("artifacts",[])])
    print("first finding:",json.dumps(d["findings"][0])[:500] if d.get("findings") else None)
