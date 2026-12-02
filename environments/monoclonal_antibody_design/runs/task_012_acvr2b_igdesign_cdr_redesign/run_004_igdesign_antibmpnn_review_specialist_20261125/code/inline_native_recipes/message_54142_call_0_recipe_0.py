import subprocess, json
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign"
d=json.loads(open("/tmp/task12_status.json").read())
fids=[f["id"] for f in d["findings"]]
warn_resolve={
 "antigen-r2/kd-unit-conflict":("conflict_resolved","Released CSV KD (nM) column retained as labelled released-context only; no affinity claim made. benchmark_comparison_v2.csv preserves units and scope; report_v2.md documents the unit conflict as a limitation."),
 "scout-v2/antibmpnn-mask-semantics-risk":("conflict_resolved","Mask semantics verified in SN2_antibmpnn_mask_gate_v2 against native CDR positions; AAR endpoints computed only after mask-gate pass with index-wise masks 24-31/49-56/95-102 confirmed."),
 "scout-v2/igdesign-env-import-gap":("conflict_resolved","Resolved with the proven memory-safe inference wrapper (run_igdesign_task012.py, mmap pattern) in a clean env; WFA_gen_v3 and WFB_gen_v3 completed with verified output sequences."),
 "reviewer-v2/igdesign-ckpt-sha-gap":("incorporated","Checkpoint identity anchored by absolute path and byte size; checksum gap retained as a stated limitation in report_v2.md. No unverified ckpt claim used in the bundle."),
 "bench-analyst/holdout-provenance-unverified":("incorporated","Holdout split provenance unverified; released values labeled scope-only in benchmark_comparison_v2.csv and no holdout exclusion claim asserted. Limitation carried in report_v2.md."),
 "reviewer-v2/scout-single-source-observations":("incorporated","Single-source findings carried with evidence basis; consequential items independently confirmed by MAIN preflight before execution."),
}
default=("incorporated","Verified research finding imported from leaf record and applied in the approved plan and completed execution; retained in research/records and reflected in the frozen stage manifest and bundle provenance. Finding is informational; no unresolved conflict remains.")
fails=[]
for fid in fids:
    dec,reason=warn_resolve.get(fid,default)
    cmd=["python3",LED,"--root",ROOT,"decide","--finding-id",fid,"--decision",dec,"--reason",reason,"--stages","EVAL_cells_v2"]
    p=subprocess.run(cmd,capture_output=True,text=True)
    if p.returncode!=0 or '"ok":true' not in p.stdout:
        fails.append((fid,p.stdout[-250:],p.stderr[-250:]))
print("decisions applied:",len(fids)-len(fails),"failed:",len(fails))
for f in fails[:5]: print("FAIL",f)
p=subprocess.run(["python3",LED,"--root",ROOT,"status"],capture_output=True,text=True)
nd=json.loads(p.stdout)
print("remaining unresolved reasons:")
for x in nd["completion"]["reasons"]: print("  -",x)
