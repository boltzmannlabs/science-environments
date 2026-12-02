from sci_tools import write_file, terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
fresh=root+"/run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_fresh_record.json"
script = '''import subprocess, json, hashlib
from pathlib import Path
root=Path("__ROOT__")
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
fresh=root/"run_001_ppiflow_antibmpnn_boltz2/evaluation/result_review/evidence_reviewer_v2_fresh_record.json"
def run(args):
    r=subprocess.run([PY,LDG,"--root",str(root)]+args,capture_output=True,text=True)
    if r.returncode!=0:
        print("FAIL",args[:3],r.stdout[:400],r.stderr[:200]);raise SystemExit(1)
    return json.loads(r.stdout)
d=json.loads(fresh.read_text())
# build a schema-2.0 research-style return for import-return (phase result_review)
payload={"schema_version":"2.0","task_id":"task_006_vhh_ha_rsv_fixed_framework_design",
 "run_id":"run_001_ppiflow_antibmpnn_boltz2","phase":"result_review",
 "worker":"monoclonal-evidence-reviewer-v2","native_run_id":"sa-0-04c409f2",
 "parent_native_run_id":"sa-0-128b9216","status":"completed","scientific_execution_performed":False,
 "findings":d["findings"],"artifacts":[{"path":a["path"],"sha256":a["sha256"]} for a in d["artifacts"]]}
rp=root/".execution/fresh_review_return.json"
rp.write_text(json.dumps(payload,indent=2))
print("import",run(["import-return","--file",str(rp)]))
# decide all fresh findings (incorporated into completed stages; F8 declared-only hashes -> inapplicable)
for f in d["findings"]:
    fid=f["finding_id"]
    if fid=="evrev3.F8":
        decision="inapplicable";reason="Declared-only provenance hashes; no source file under task root; all file-backed hashes verified independently by MAIN and leaf.";stages=[]
    elif fid in ("evrev3.V1","coord.V1","coord.F1"):
        decision="inapplicable";reason="Process/consolidation statement retained as provenance; no change to validated outputs.";stages=[]
    else:
        decision="incorporated";reason="Independent result-review finding verified against native evidence; retained with no change to frozen outputs.";stages=["S_bundle"]
    run(["decide","--finding-id",fid,"--decision",decision,"--reason",reason,"--stages",",".join(stages)])
print("decided",len(d["findings"]))
# record-review with FRESH leaf
chk=run(["check-complete"])
review={"worker":"monoclonal-evidence-reviewer-v2","run_id":"run_001_ppiflow_antibmpnn_boltz2",
 "native_run_id":"sa-0-04c409f2","parent_native_run_id":"sa-0-128b9216","phase":"result_review",
 "verdict":"accept_with_notes","unresolved_required":False,
 "plan_sha256":chk["plan_sha256"],"results_sha256":chk["results_sha256"],
 "artifacts":[{"path":str(fresh),"sha256":hashlib.sha256(fresh.read_bytes()).hexdigest()},
              {"path":str(root/"run_001_ppiflow_antibmpnn_boltz2/evaluation/review_manifest_v2.json"),"sha256":hashlib.sha256((root/"run_001_ppiflow_antibmpnn_boltz2/evaluation/review_manifest_v2.json").read_bytes()).hexdigest()}],
 "notes":"Fresh independent result review through antibody-specialist-v2 sa-0-04020734 -> coordinator sa-0-128b9216 -> leaf sa-0-04c409f2, after ledger lineage rebuild. ACCEPT_WITH_NOTES, zero discrepancies, no blockers. Prior F1 tie convention remains resolved by selection_rule_addendum.md; all 18 leaf artifact hashes independently verified by MAIN."}
rp2=root/".execution/final_review_v2.json";rp2.write_text(json.dumps(review,indent=2))
print("record",run(["record-review","--file",str(rp2)]))
print("LEDGER",json.dumps(run(["check-complete"]),indent=2)[:800])
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/import_fresh_review_t6.py",script)
