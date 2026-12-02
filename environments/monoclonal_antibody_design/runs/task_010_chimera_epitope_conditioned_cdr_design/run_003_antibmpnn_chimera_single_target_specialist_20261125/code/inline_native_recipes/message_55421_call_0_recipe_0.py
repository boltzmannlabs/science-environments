from sci_tools import terminal
import json, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {ROOT}"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
B=f"{ROOT}/chimera_cdr_results"
W2=f"{ROOT}/run_002_antibmpnn_fixbb_boltz2_h3/results"
# W2_S4 evidence (7 results files)
ev2={"stage":"W2_S4_package","outcome":"success",
 "summary":"W2 fixed-backbone run bundle assembled from validated W2_S3 eval outputs (75 complexes, fixed-backbone hypothesis); seven canonical result files verified.",
 "artifacts":[{"path":os.path.join(W2,f),"sha256":sha(os.path.join(W2,f))} for f in ["run.json","report.md","metrics.csv","benchmark_comparison.csv","shortlist.csv","candidates.csv","sequences.fasta"]],
 "endpoints":[]}
p2=f"{ROOT}/work/w2s4_evidence.json";json.dump(ev2,open(p2,'w'),indent=2)
print("schedule W2_S4:")
r=terminal(f"{LED} schedule --max-local 1 --cpu 4 --ram-mb 2048 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30)
print(r["output"][:1200])
