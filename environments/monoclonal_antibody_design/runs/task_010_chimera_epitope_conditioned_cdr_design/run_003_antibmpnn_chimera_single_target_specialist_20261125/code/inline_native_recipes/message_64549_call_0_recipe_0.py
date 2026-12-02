from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
LED=f"python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root {NR}"
# Replace ST4 with a new ID whose declared outputs use a versioned path (no collision), validate, then use a manual canonical stage.
import json
plan=json.load(open(f"{NR}/plan_single_target_v1.json"))
st4=[s for s in plan['stages'] if s['id']=='ST4_bundle'][0]
v=json.loads(json.dumps(st4));v['id']='ST4_bundle_fix'
v['parameters']={'task':'build single-case five-deliverable bundle via corrected driver (interface repair)','out_paths':'work/canonical_stage/'}
v['outputs']=[{"path":f"work/canonical_stage/{f}","role":r} for f,r in [("designed_sequences.fasta","sequences"),("shortlist.csv","shortlist"),("metrics.json","metrics"),("benchmark_comparison.csv","bench_csv"),("report.md","report")]]
json.dump(v,open(f"{NR}/plan_st4_fix.json","w"),indent=2)
r=terminal(f"{LED} replace-stage --stage ST4_bundle --file {NR}/plan_st4_fix.json --reason 'Interface failure repaired; corrected driver builds canonical bundle; versioned evidence copies avoid collision.' 2>&1",timeout=30)
print("replace:",r["output"][:400])
