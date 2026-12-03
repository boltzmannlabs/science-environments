import json, subprocess, hashlib, os
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def art(rel): return {"path":rel,"sha256":sha(ROOT+"/"+rel)}
plan=json.load(open(ROOT+"/execution/plan.json"))
eps={e["id"]:e for e in plan["endpoints"]}
def ep(eid,status,value=None,evidence_path=None,reason=None):
    d={"id":eid,"status":status,"definition":eps[eid]["definition"],"control_id":eps[eid]["control_id"]}
    if value is not None: d["value"]=value
    if evidence_path: d["evidence_path"]=evidence_path
    if reason: d["reason"]=reason
    return d
ev={
 "S1_verify_inputs":{"outcome":"success",
   "summary":"Reference scFv (245 aa), TREM2 construct and CDR mask verified by hash against src/inputs; matched control confirmed (doc 6af92bea9030bff416448a17).",
   "artifacts":[art("execution/S1_verify_gate.json")]},
 "S2_collect_verified":{"outcome":"success",
   "summary":"Collected 15 echo-sequence-verified candidate results from four accepted Boltz2 evaluation runs; no new model execution.",
   "artifacts":[art("execution/S2_collection_manifest.json")]},
 "S3_matched_benchmark":{"outcome":"negative",
   "summary":"Matched benchmark complete: best cand067 ipTM 0.8618 < matched control 0.8987; valid negative preserved across all 15 candidates.",
   "artifacts":[art("execution/S3_benchmark_evidence.json")],
   "endpoints":[
     ep("boltz2_iptm","negative",evidence_path="execution/S3_benchmark_evidence.json",reason="Best cand067 ipTM 0.8618 below matched reference control 0.8987 (delta -0.0369); valid negative across 15 echo-verified candidates."),
     ep("boltz2_ptm","negative",evidence_path="execution/S3_benchmark_evidence.json",reason="Best candidate pTM 0.9198 below matched control 0.9316; candidate did not improve."),
     ep("boltz2_complex_plddt","negative",evidence_path="execution/S3_benchmark_evidence.json",reason="Best candidate complex pLDDT 0.9182 below matched control 0.9424; no improvement."),
     ep("boltz2_complex_pde","negative",evidence_path="execution/S3_benchmark_evidence.json",reason="Lowest recorded candidate PDE 0.5012 worse than matched control 0.3989; no improvement.")]},
 "S4_emit_bundle":{"outcome":"success",
   "summary":"Emitted six-file trem2_results bundle from accepted results; reference-preserving edits, matched benchmark and honest negative conclusion.",
   "artifacts":[art("trem2_results/designed_sequences.fasta"),art("trem2_results/shortlist.csv"),
                art("trem2_results/metrics.json"),art("trem2_results/benchmark_comparison.csv"),
                art("trem2_results/report.md"),art("trem2_results/reference_comparison.csv")]},
}
for sid,e in ev.items():
    fn=f"/tmp/ev_{sid}.json";json.dump(e,open(fn,"w"))
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,"validate","--stage",sid,"--evidence",fn],capture_output=True,text=True)
    print(("OK " if r.returncode==0 else "FAIL ")+sid,"|",(r.stdout or r.stderr)[:400].replace("\n"," "))
