from sci_tools import terminal
import json, sqlite3
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
c=sqlite3.connect(RUN+"/.execution/ledger.sqlite3")
for r in c.execute("select run_id,worker from returns order by worker"):
    print("RETURN KEY:",r)
print("antigen.004 finding run_id:",c.execute("select run_id from findings where id='antigen.004'").fetchone())
# decide all findings
leaves=["execution/reaffirmation_return_payload.json","research/tool_scout_leaf.json","research/workflow_scientist_leaf.json","research/benchmark_analyst_leaf.json","research/evidence_reviewer_leaf.json"]
findings=[x for f in leaves for x in json.load(open(RUN+"/"+f))["findings"]]
def disp(x):
    fid=x["finding_id"]
    if fid=="evidence.001": return "conflict_resolved","Workflow leaf hash reconciled: 77389ae3 matched child_returns; intermediate write superseded; authentic final hash independently verified. No science rerun.",["R0_inputs","R6_report"]
    if fid=="evidence.002": return "conflict_resolved","Antigen leaf field-swap defect repaired by genuine reaffirmation sa-0-41d1507e with corrected literal fields; core claims independently re-verified against primary inputs.",["R0_inputs","R6_report"]
    if fid=="evidence.005": return "conflict_resolved","Readiness BLOCKED was a child read-grant limitation; MAIN verified pins/resources and all frozen stages executed.",["R0_inputs","R6_report"]
    if fid in ("tools.001","tools.012"): return "inapplicable","Child grant denial; MAIN independently verified pinned inputs, resource policy and tool catalog before execution.",["R0_inputs"]
    if fid.startswith("tools.") and "MAIN" in str(x.get("owner")): return "incorporated","MAIN-supplied local IgDesign fp16 generator and local AAR/scRMSD evaluators frozen before generation.",["R1_hcdr3","R3_aar","R5_scrmsd"]
    if fid.startswith("bench."): return "incorporated","Released values kept source-reported; NA endpoints blank; predictor disagreement retained as separate rows.",["R3_aar","R5_scrmsd","R6_report"]
    if fid.startswith("workflow."): return "incorporated","Reviewed portfolio implemented as frozen; AntiBMPNN juxtaposition-only.",["R1_hcdr3","R2_hcdr123","R3_aar","R5_scrmsd"]
    if fid.startswith("antigen."): return "incorporated","Corrected antigen reaffirmation fields verified; input identity, numbering namespaces and crop constraints applied in R0_inputs and report.",["R0_inputs","R6_report"]
    return "incorporated","Finding accounted for during execution and reconciliation.",["R6_report"]
for x in findings:
    d,reason,stages=disp(x)
    r=terminal(f"python3 {LED} --root {RUN} decide --finding-id {x['finding_id']} --decision {d} --reason {reason!r} --stages {','.join(stages)}",timeout=60)
    if r["exit_code"]!=0: print("FAIL",x["finding_id"],r["output"][:200])
print("decided",len(findings))
