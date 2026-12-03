from sci_tools import terminal
import json, hashlib
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
import sqlite3
db=sqlite3.connect(f"{NR}/.execution/ledger.sqlite3")
sp=json.loads(db.execute("select spec from stages where id='ST4_bundle_fix'").fetchone()[0])
print("workflow",sp["workflow"],"operation",sp["operation"],"req",sp["required_endpoints"])
sp["id"]="ST4_canonical"
sp["outputs"]=[{"path":f"chimera_cdr_results/{f}","role":r} for f,r in [("designed_sequences.fasta","sequences"),("shortlist.csv","shortlist"),("metrics.json","metrics"),("benchmark_comparison.csv","bench_csv"),("report.md","report")]]
sp["inputs"]=[{"path":"work/canonical_stage/report.md","sha256":sha(f"{NR}/work/canonical_stage/report.md"),"role":"verified_source"}]
json.dump(sp,open(f"{NR}/plan_st4_canonical.json","w"),indent=2)
r=terminal(f"{LED} replace-stage --stage ST4_bundle_fix --file {NR}/plan_st4_canonical.json --reason 'Canonical deliverable paths as active evidence; prior versioned outputs archived; same operation/workflow/endpoints; no science repeated.' --archive-overwritten-output 2>&1",timeout=30);print("replace:",r["output"][:800])
