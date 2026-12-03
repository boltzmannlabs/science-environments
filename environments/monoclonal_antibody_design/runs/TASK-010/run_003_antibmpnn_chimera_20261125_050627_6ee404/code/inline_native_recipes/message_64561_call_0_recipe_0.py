from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
st4={"id":"ST4_canonical","workflow":"WF_PROSPECTIVE_4G6J","operation":"package_canonical_single_case_bundle","tool":"python3","version":"stdlib",
 "parameters":{"task":"write the five required chimera_cdr_results deliverables from frozen evaluation (canonical paths; prior versioned evidence archived)"},
 "inputs":[{"path":"work/canonical_stage/report.md","role":"verified_source"}],
 "depends_on":["ST3_evaluate"],
 "outputs":[{"path":f"chimera_cdr_results/{f}","role":r} for f,r in [("designed_sequences.fasta","sequences"),("shortlist.csv","shortlist"),("metrics.json","metrics"),("benchmark_comparison.csv","bench_csv"),("report.md","report")]],
 "required_endpoints":["EP_BENCH_SCOPE"],"kind":"local","command":["/home/boltzmann10/anaconda3/bin/python","code/ST4_bundle_fix.py"],"cwd":".",
 "resources":{"cpu":2,"ram_mb":2048,"gpu":False},"seed":0}
json.dump(st4,open(f"{NR}/plan_st4_canonical.json","w"),indent=2)
r=terminal(f"{LED} replace-stage --stage ST4_bundle_fix --file {NR}/plan_st4_canonical.json --reason 'Canonical deliverable paths must be active validated evidence; prior versioned outputs preserved via supported archive; no science repeated.' --archive-overwritten-output 2>&1",timeout=30)
print("replace:",r["output"][:600])
r=terminal(f"{LED} schedule --max-local 2 --cpu 4 --ram-mb 4096 --gpu-lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock 2>&1",timeout=30);print("sched:",r["output"][:600])
