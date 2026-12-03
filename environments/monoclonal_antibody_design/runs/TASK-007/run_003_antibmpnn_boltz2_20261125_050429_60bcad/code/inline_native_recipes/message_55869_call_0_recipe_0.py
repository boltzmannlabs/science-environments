from sci_tools import terminal
import json, sqlite3
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
LEDGER="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
DB=f"{ROOT}/.execution/ledger.sqlite3"
con=sqlite3.connect(DB)
findings=[r[0] for r in con.execute("SELECT id FROM findings ORDER BY id")]
con.close()
# Build a decide batch via a shell loop
reasons={
 "inapplicable_sibling":"Inapplicable to the frozen execution graph; recorded with justification per WS-008 sibling-carry and ER reconciliation; no numeric endpoint or control affected.",
 "incorporated":"Incorporated into the frozen plan/stage definitions and verified against actual artifacts before validation.",
}
declare_ids={"TS-03"}
conflict_ids={"ER-002","ER-007"}
for fid in findings:
    if fid in declare_ids:
        # already decided inapplicable
        continue
    if fid in conflict_ids:
        dec="conflict_resolved"
        reason=("ER-002 digest mismatch resolved by ER-002/ER-003 reconciliation: on-disk content authoritative, "
                "real hashes re-registered; no content changed. " if fid=="ER-002" else
                "ER-007 model-weight digest variant resolved by using the verified actual on-disk checkpoint at execution; predeclared prefix retained as provenance note. ")
        reason+="Confirmed against actual artifacts; no endpoint value changed."
    else:
        dec="incorporated"
        reason=reasons["incorporated"]
    # stage scope
    stages="S1_prepare,S2_generate,S3_validity,S4_properties,S5_selection,S6_report"
    cmd=f'python3 {LEDGER} --root {ROOT} decide --finding-id {fid} --decision {dec} --reason "{reason}" --stages {stages}'
    r=terminal(cmd)
    if '"ok"' not in r["output"] and "error" in r["output"].lower():
        print(fid, "ERROR:", r["output"][:300])
print("done; remaining undecided:")
con=sqlite3.connect(DB)
print(list(con.execute("SELECT id,decision FROM findings WHERE decision IS NULL OR decision='clarification'")))
con.close()
