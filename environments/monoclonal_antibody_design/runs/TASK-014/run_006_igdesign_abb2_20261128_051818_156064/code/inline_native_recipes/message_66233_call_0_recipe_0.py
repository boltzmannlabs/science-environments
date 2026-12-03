from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
# central mapping of findings -> stage IDs we will create
# Plan stage IDs: PREP, FREEZE, CTRL, A3_1, A3_100, A123_1, A123_100, EVAL_AAR, C_DESIGN, QC, BOLTZ2, EVAL_SCRMSD, BUNDLE
M={
"ANTIGEN-001":["PREP","EVAL_AAR"],"ANTIGEN-002":["PREP","CTRL"],"ANTIGEN-003":["PREP","A3_1","A123_1"],"ANTIGEN-004":["EVAL_SCRMSD","BUNDLE"],
"ANTIGEN-005":["BUNDLE"],"ANTIGEN-006":["PREP"],"ANTIGEN-007":["BUNDLE"],"ANTIGEN-008":["PREP","EVAL_AAR"],"ANTIGEN-009":["BUNDLE"],
"SCOUT-001":["A3_1","A3_100","A123_1","A123_100"],"SCOUT-002":["B_DESIGN"],"SCOUT-003":["C_DESIGN","QC"],"SCOUT-004":["EVAL_SCRMSD"],"SCOUT-005":["EVAL_AAR"],
"SCOUT-006":["PREP","QC"],"SCOUT-007":["BUNDLE"],"SCOUT-008":["BUNDLE"],"SCOUT-009":["BUNDLE"],
"BENCH-001":["PREP"],"BENCH-002":["CTRL","EVAL_AAR"],"BENCH-003":["EVAL_AAR"],"BENCH-004":["EVAL_SCRMSD"],"BENCH-005":["BUNDLE"],
"BENCH-006":["FREEZE","BUNDLE"],"BENCH-007":["BUNDLE"],"BENCH-008":["BUNDLE"],
"REVIEW-001":["PREP"],"REVIEW-002":["PREP"],"REVIEW-003":["FREEZE"],"REVIEW-004":["FREEZE"],"REVIEW-005":["CTRL","EVAL_AAR"],
"REVIEW-006":["EVAL_SCRMSD","BUNDLE"],"REVIEW-007":["B_DESIGN"],"REVIEW-008":["BUNDLE"],"REVIEW-009":["BUNDLE"],"REVIEW-010":["BUNDLE"],
"WORKFLOW-001":["A3_1","A3_100","A123_1","A123_100"],"WORKFLOW-002":["B_DESIGN"],"WORKFLOW-003":["C_DESIGN"],"WORKFLOW-004":["CTRL"],
"WORKFLOW-005":["FREEZE"],"WORKFLOW-006":["A3_1","A3_100","A123_1","A123_100"],"WORKFLOW-007":["FREEZE"],
"WORKFLOW-008":["BUNDLE"],"WORKFLOW-009":["CTRL"],"WORKFLOW-010":["BUNDLE"]}
# need decide all 46; use --stages comma-separated (leave out for inapplicable)
for fid, stages in M.items():
    dec="incorporated"
    if fid in ["SCOUT-007","SCOUT-008","SCOUT-009","ANTIGEN-005","ANTIGEN-009","BENCH-007","BENCH-008","REVIEW-008","REVIEW-009","REVIEW-010","WORKFLOW-008","WORKFLOW-010"]:
        dec="inapplicable"
    cmd="python3 %s --root %s decide --finding-id %s --decision %s --reason '%s'"%(L,R,fid,dec,{
      "incorporated":"Applied to frozen stage inputs/protocol in this run",
      "inapplicable":"Retained as context; no change to this run's executable stage contract"}[dec])
    if dec=="incorporated" and stages:
        cmd+=" --stages "+",".join(stages)
    out=terminal(cmd)
    if out["exit_code"]!=0 or "error" in out["output"].lower(): print("FAIL",fid,out["output"][:300],out.get("stderr","")[:300])
print("done")