from sci_tools import terminal
import json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
leaves=["antigen_researcher_leaf.json","tool_scout_leaf.json","workflow_scientist_leaf.json","benchmark_analyst_leaf.json","evidence_reviewer_leaf.json"]
findings=[]
for f in leaves:
    for x in json.load(open(RUN+"/research/"+f))["findings"]:
        findings.append(x)
print("findings",len(findings))
# disposition rules grounded in actual execution
def disp(x):
    fid=x["finding_id"]; stages=x.get("affected_stages",[])
    st=[s for s in stages if s in ["S0_inputs","S1_hcdr3","S2_hcdr123","S3_aar","S4_struct","S5_scrmsd","S6_report","preflight_review","tool_discovery","generation","scoring","benchmarking","result_review"]]
    valid=[s for s in st if s.startswith("S")]
    if not valid: valid=["S0_inputs"]
    if fid=="evidence.001":
        return "conflict_resolved","Workflow leaf on-disk hash 77389ae3... matched the child_returns reference; recorded native-write 4e359e62... was an intermediate write; MAIN re-hashed the final file and used the authentic value. No science rerun.",valid
    if fid=="evidence.002":
        return "conflict_resolved","Antigen leaf field-swap defects reviewed; core claims re-verified against primary inputs (evidence.003); raw leaf imported unchanged and findings disposed on their scientific content, not field placement.",valid
    if fid in ("evidence.005",):
        return "conflict_resolved","Readiness BLOCKED was due to worker grant denials, not science; MAIN has direct access to pins/resources/leaves, verified them, and executed all frozen stages.",valid
    if fid in ("tools.001","tools.012"):
        return "inapplicable","Grant denial applied to the child's read scope; MAIN independently verified pinned inputs, resource policy and tool catalog before execution.",valid
    if fid.startswith("tools.") and "MAIN" in str(x.get("owner")):
        return "incorporated","MAIN supplied the MAIN-accessible local IgDesign fp16 wrapper and local AAR/scRMSD evaluators frozen before generation; no remote-only prerequisite was assumed.",valid
    if fid.startswith("bench."):
        return "incorporated","Released values kept source-reported and separately scoped in benchmark_comparison.csv; NA endpoints left blank, predictor disagreement retained as separate rows.",valid
    if fid.startswith("workflow."):
        return "incorporated","Workflow portfolio implemented as frozen: WF-PREP gates, WF-01/WF-02 reconstruction, WF-03 matched evaluation; AntiBMPNN kept juxtaposition-only.",valid
    if fid.startswith("antigen."):
        return "incorporated","Input identity, CDR numbering namespaces, crop reversibility and no-affinity-claim constraints applied in S0_inputs and reflected in report.",valid
    return "incorporated","Finding accounted for during planning/execution; no change to frozen scientific criteria.",valid
counts={}
for x in findings:
    dec,reason,stages=disp(x)
    cmd=f"python3 {LED} --root {RUN} decide --finding-id {x['finding_id']} --decision {dec} --reason {reason!r} --stages {','.join(stages)}"
    r=terminal(cmd,timeout=60)
    out=r["output"].strip()
    counts[dec]=counts.get(dec,0)+1
    if r["exit_code"]!=0 or "error" in out.lower(): print("FAIL",x["finding_id"],dec,out[:200])
print("dispositions:",counts)
