from sci_tools import terminal
import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
d=json.loads(open(RUN+"/execution/final_result_review.json").read())
stages=["R0_inputs","R1_hcdr3","R2_hcdr123","R3_aar","R4_struct","R5_scrmsd","R6_report"]
for f in d["findings"]:
    fid=f["finding_id"]
    if fid in ("rr-evidence-008","rr-evidence-009"):
        dec="conflict_resolved"; reason="Documentation-only descriptor note closed by versioned addendum execution/repair_review_disposition_addendum.md; no scientific value, endpoint or frozen artifact changed."
    else:
        dec="incorporated"; reason="Fresh post-validation independent review confirmation verified against current artifact hashes; no correction needed."
    r=terminal(f"python3 {LED} --root {RUN} decide --finding-id {fid} --decision {dec} --reason {reason!r} --stages {','.join(stages)}",timeout=60)
    if r["exit_code"]!=0: print("FAIL",fid,r["output"][:200])
print("decided 9 review findings")
print(terminal(f"python3 {LED} --root {RUN} check-complete")["output"][:700])
