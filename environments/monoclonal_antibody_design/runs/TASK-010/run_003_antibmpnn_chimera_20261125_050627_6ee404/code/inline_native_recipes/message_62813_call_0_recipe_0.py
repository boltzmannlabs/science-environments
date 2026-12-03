from sci_tools import terminal
import json
RR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/benchmark_recovery_20261126T050919Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {RR}"
a3b=json.load(open(f"{RR}/plan_rec_a3_v2.json"))
a3b['parameters']={"task":"record_all_finding_dispositions with corrected SQLite row_factory (interface repair); same objective as failed attempt"}
a3b['command']=["/home/boltzmann10/anaconda3/bin/python","code/REC_A3_dispositions.py"]
json.dump(a3b,open(f"{RR}/plan_rec_a3_v2.json","w"),indent=2)
r=terminal(f"""
{LED} replace-stage --stage REC_A3_findings_disposition --file {RR}/plan_rec_a3_v2.json --reason 'Interface/format failure repaired: SQLite row_factory added; parameters record the interface fix; versioned output path; same scientific objective, no science repeated.' 2>&1
echo '=== ready ==='; {LED} ready 2>&1 | /home/boltzmann10/anaconda3/bin/python -c \"import json,sys;print([x['id'] for x in json.load(sys.stdin)])\"
""", timeout=30)
print(r["output"][:1500])
