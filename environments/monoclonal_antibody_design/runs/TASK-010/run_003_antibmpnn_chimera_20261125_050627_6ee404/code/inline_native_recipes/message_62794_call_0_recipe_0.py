from sci_tools import terminal
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
# Check replace-stage contract for failed stage (same operation/workflow/outputs, new id)
import json
spec=json.load(open(f"{RR}/plan_recovery_v1.json"))
a3=[s for s in spec['stages'] if s['id']=='REC_A3_findings_disposition'][0]
a3b=json.loads(json.dumps(a3)); a3b['id']='REC_A3_findings_disposition_v2'
json.dump(a3b,open(f"{RR}/plan_rec_a3_v2.json","w"),indent=2)
r=terminal(f"""
{LED} replace-stage --stage REC_A3_findings_disposition --file {RR}/plan_rec_a3_v2.json --reason 'Interface/format failure: SQLite row-factory not set caused dict(row) ValueError before any finding disposition was written; corrected driver sets db.row_factory=sqlite3.Row; no science repeated.' 2>&1
echo '=== ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;print([x['id'] for x in json.load(sys.stdin)])\"
""", timeout=30)
print(r["output"][:1500])
