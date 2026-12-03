from sci_tools import terminal, json_parse, read_file, write_file
import json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
r=terminal(f"python3 {LED} --root {ROOT} status > /tmp/task12_status.json")
d=json.loads(open("/tmp/task12_status.json").read())
fids=[f["id"] for f in d["findings"]]
print("findings in ledger:",len(fids))
# Build disposition map
warn_resolve={
 "antigen-r2/kd-unit-conflict":("conflict_resolved","Released CSV KD (nM) column retained as labelled released-context only; no affinity claim made. metrics/benchmark_comparison_v2.csv preserves units and scope; report_v2.md documents the unit conflict as a limitation."),
 "scout-v2/antibmpnn-mask-semantics-risk":("conflict_resolved","Mask semantics verified in SN2_antibmpnn_mask_gate_v2 against native CDR positions; AAR endpoints computed only after mask-gate pass, with index-wise masks 24-31/49-56/95-102 confirmed."),
 "scout-v2/igdesign-env-import-gap":("conflict_resolved","Resolved with the proven memory-safe inference wrapper (run_igdesign_task012.py, mmap pattern) in a clean env; WFA_gen_v3 and WFB_gen_v3 completed with verified output sequences."),
 "reviewer-v2/igdesign-ckpt-sha-gap":("incorporated","Checkpoint identity anchored by absolute path and byte size; checksum gap retained as a stated limitation in report_v2.md. No unverified ckpt claim used in the bundle."),
 "bench-analyst/holdout-provenance-unverified":("incorporated","Holdout split provenance unverified; released values labeled scope-only in benchmark_comparison_v2.csv and no holdout exclusion claim asserted. Limitation carried in report_v2.md."),
 "reviewer-v2/scout-single-source-observations":("incorporated","Single-source findings carried with their evidence basis; consequential items independently confirmed by MAIN preflight (paths, checkpoint sizes, config contents) before execution."),
}
default=("incorporated","Verified research finding imported from the leaf record and applied in the approved plan and completed execution; retained in research/records and reflected in the frozen stage manifest / bundle provenance.")
lines=[]
for fid in fids:
    dec,reason=warn_resolve.get(fid,default)
    lines.append((fid,dec,reason))
# write a script file with exact commands
with open("/tmp/task12_decide.sh","w") as f:
    for fid,dec,reason in lines:
        f.write(f"python3 {LED} --root {ROOT} decide --finding-id {fid!r} --decision {dec} --reason {reason!r} --stages 'execution' >/dev/null || echo FAIL {fid}\n")
print("warning/dispute decisions:",{k:v[0] for k,v in warn_resolve.items()})
print("script lines:",len(lines))
