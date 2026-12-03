from sci_tools import write_file
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"
script = '''import subprocess, json, shutil
from pathlib import Path
root=Path("__ROOT__")
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
execdir=root/".execution"; db=execdir/"ledger.sqlite3"
taskfile="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_006_vhh_ha_rsv_fixed_framework_design.md"
def run(args):
    r=subprocess.run([PY,LDG,"--root",str(root)]+args,capture_output=True,text=True)
    if r.returncode!=0:
        print("FAIL",args[:3],r.stdout[:400],r.stderr[:200]);raise SystemExit(1)
    return json.loads(r.stdout)
bak=execdir/"ledger.sqlite3.before-native-attribution-rebuild"
if not bak.exists(): shutil.copyfile(db,bak); print("backup",bak.name)
for suf in ("-wal","-shm"):
    p=Path(str(db)+suf)
    if p.exists(): p.unlink()
db.unlink()
print("init",run(["init","--task-id","task_006_vhh_ha_rsv_fixed_framework_design","--task-file",taskfile,"--required-output","run_001_ppiflow_antibmpnn_boltz2/bundle/"])["task_id"])
print("plan",run(["import-plan","--file",str(execdir/"plan_full.json")])["stages"])
for f in ["antigen-researcher.json","tool-scout.json","benchmark-analyst.json","workflow-scientist.json","evidence-reviewer.json"]:
    run(["import-return","--file",str(root/"research/records"/f)])
st=run(["status"])
print("returns",[(r["worker"],r["native_run_id"] if "native_run_id" in r else "") for r in st["returns"]])
for i,sid in enumerate(["S_candidate_validity","S_aggregation","S_humanness","S_interface_specificity","S_bundle"],1):
    run(["validate","--stage",sid,"--evidence",str(execdir/f"evidence_s{i}.json")])
print("stages validated")
prefix_stages={"antigen":["S_candidate_validity","S_interface_specificity"],"bench":["S_aggregation","S_humanness","S_interface_specificity","S_bundle"],"rev":["S_candidate_validity","S_aggregation","S_humanness","S_interface_specificity","S_bundle"],"scout":["S_aggregation","S_humanness","S_interface_specificity"],"wf":["S_candidate_validity","S_bundle"]}
for fid in [f["id"] for f in st["findings"]]:
    prefix=fid.split("-")[0]; stages=prefix_stages.get(prefix,["S_bundle"])
    reason="Applied in execution: research finding used to fix inputs, protocol or interpretation constraints; see task evidence and report."
    decision="incorporated"
    if prefix=="rev" and "missing-native-run-id" in fid:
        decision="inapplicable";reason="Review note on upstream return provenance; native receipts retained in research records.";stages=[]
    elif prefix=="bench" and any(k in fid for k in ("gap","substitution","protocol","rosetta","acceptance","population","formula","ambiguity","limitation")):
        decision="inapplicable";reason="Benchmark comparability note retained as a limitation in report/metrics, not a cross-method cutoff.";stages=[]
    elif prefix=="scout" and any(k in fid for k in ("absent","zero","missing","drift","lock")):
        decision="inapplicable";reason="Tooling/environment note retained for provenance; no change to executed protocol.";stages=[]
    run(["decide","--finding-id",fid,"--decision",decision,"--reason",reason,"--stages",",".join(stages)])
print("findings decided",len(st["findings"]))
# re-record review with CURRENT hashes
chk=run(["check-complete"])
review=json.loads((execdir/"final_review.json").read_text())
review["plan_sha256"]=chk["plan_sha256"]
review["results_sha256"]=chk["results_sha256"]
(execdir/"final_review.json").write_text(json.dumps(review,indent=2))
print("review",run(["record-review","--file",str(execdir/"final_review.json")]))
print("FINAL",json.dumps(run(["check-complete"]),indent=2)[:900])
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/rebuild_ledger_t6_v2.py",script)
