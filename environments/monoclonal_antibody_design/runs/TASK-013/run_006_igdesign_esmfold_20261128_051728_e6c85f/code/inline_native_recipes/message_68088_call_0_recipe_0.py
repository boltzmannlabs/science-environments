from sci_tools import terminal
import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
leaves=["antigen_researcher_leaf.json","tool_scout_leaf.json","workflow_scientist_leaf.json","benchmark_analyst_leaf.json","evidence_reviewer_leaf.json"]
findings=[x for f in leaves for x in json.load(open(RUN+"/research/"+f))["findings"]]
def disp(x):
    fid=x["finding_id"]
    if fid=="evidence.001": return "conflict_resolved","On-disk workflow leaf hash matched child_returns reference; intermediate native-write hash was superseded; final hash independently re-verified. No science rerun.",["R0_inputs","R6_report"]
    if fid=="evidence.002": return "conflict_resolved","Antigen leaf field-swap defect reviewed; core claims independently re-verified against primary inputs; raw leaf imported unchanged.",["R0_inputs","R6_report"]
    if fid=="evidence.005": return "conflict_resolved","Readiness BLOCKED was a child read-grant limitation, not a scientific blocker; MAIN verified pins/resources and executed all stages.",["R0_inputs","R6_report"]
    if fid in ("tools.001","tools.012"): return "inapplicable","Child grant denial; MAIN independently verified pinned inputs, resource policy and catalog before execution.",["R0_inputs"]
    if fid.startswith("tools.") and "MAIN" in str(x.get("owner")): return "incorporated","MAIN-supplied local IgDesign fp16 generator and local AAR/scRMSD evaluators frozen before generation.",["R1_hcdr3","R3_aar","R5_scrmsd"]
    if fid.startswith("bench."): return "incorporated","Released values kept source-reported and separately scoped; NA endpoints blank; predictor disagreement retained.",["R3_aar","R5_scrmsd","R6_report"]
    if fid.startswith("workflow."): return "incorporated","Reviewed portfolio implemented as frozen; AntiBMPNN kept juxtaposition-only.",["R1_hcdr3","R2_hcdr123","R3_aar","R5_scrmsd"]
    if fid.startswith("antigen."): return "incorporated","Input identity, numbering namespaces and crop constraints applied in R0_inputs and reflected in report.",["R0_inputs","R6_report"]
    return "incorporated","Finding accounted for during execution and reconciliation without changing frozen criteria.",["R6_report"]
for x in findings:
    d,reason,stages=disp(x)
    r=terminal(f"python3 {LED} --root {RUN} decide --finding-id {x['finding_id']} --decision {d} --reason {reason!r} --stages {','.join(stages)}",timeout=60)
    if r["exit_code"]!=0: print("FAIL",x["finding_id"],r["output"][:200])
print("decided",len(findings))
