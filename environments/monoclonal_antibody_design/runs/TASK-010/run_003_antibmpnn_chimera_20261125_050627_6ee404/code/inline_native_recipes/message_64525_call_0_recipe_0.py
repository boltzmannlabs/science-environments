from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(f"{NR}/plan_single_target_v1.json"));defs={e['id']:e for e in plan['endpoints']}
e=dict(defs['EP_PER_CANDIDATE_METRICS']);e.update({"status":"computed","value":{"n_scored":16,"control_pass":True},"evidence_path":"runs/evaluation/per_candidate.csv"})
ev3={"stage":"ST3_evaluate","outcome":"success","summary":"Native reconstruction control passed (AAR=1, RMSD~2e-07, epitope F1=1); all 16 frozen candidates scored with pinned evaluator, zero errors, 16 eligible.",
 "artifacts":[{"path":f"{NR}/runs/evaluation/per_candidate.csv","sha256":sha(f"{NR}/runs/evaluation/per_candidate.csv")},
              {"path":f"{NR}/runs/evaluation/control.json","sha256":sha(f"{NR}/runs/evaluation/control.json")},
              {"path":f"{NR}/runs/evaluation/eligibility.json","sha256":sha(f"{NR}/runs/evaluation/eligibility.json")}],"endpoints":[e]}
json.dump(ev3,open(f"{NR}/work/st3_evidence.json","w"),indent=2)
r=terminal(f"{LED} validate --stage ST3_evaluate --evidence {NR}/work/st3_evidence.json 2>&1",timeout=30);print("ST3:",r["output"][:400])
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:800])
