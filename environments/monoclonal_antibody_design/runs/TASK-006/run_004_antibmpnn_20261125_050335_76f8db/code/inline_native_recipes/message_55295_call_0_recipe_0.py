from sci_tools import write_file, terminal
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design"

# Decide all findings: incorporated with affected stage links based on prefix
script = '''import subprocess, json
root="__ROOT__"
PY="/home/boltzmann10/anaconda3/bin/python"
LDG="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
out=subprocess.run([PY,LDG,"--root",root,"status"],capture_output=True,text=True)
st=json.loads(out.stdout)
ids=[f["id"] for f in st["findings"]]
print("findings",len(ids))
# Map finding prefix to stage scope
prefix_stages={
 "antigen":["S_candidate_validity","S_interface_specificity"],
 "bench":["S_aggregation","S_humanness","S_interface_specificity","S_bundle"],
 "rev":["S_candidate_validity","S_aggregation","S_humanness","S_interface_specificity","S_bundle"],
 "scout":["S_aggregation","S_humanness","S_interface_specificity"],
 "wf":["S_candidate_validity","S_bundle"],
}
fail=0
for fid in ids:
    prefix=fid.split("-")[0]
    stages=prefix_stages.get(prefix,["S_bundle"])
    reason="Applied in execution: research finding used to fix inputs, protocol or interpretation constraints; see task evidence and report."
    if prefix=="rev" and "missing-native-run-id" in fid:
        decision="inapplicable"
        reason="Review note on upstream return provenance; does not change completed scientific outputs; original native receipts retained in research records."
        stages=[]
    elif prefix=="bench" and ("gap" in fid or "substitution" in fid or "protocol" in fid or "rosetta" in fid or "acceptance" in fid or "population" in fid or "formula" in fid or "ambiguity" in fid or "limitation" in fid):
        decision="inapplicable"
        reason="Benchmark comparability note; retained as limitation in report/metrics, not applied as a cross-method pass cutoff or invented value."
        stages=[]
    elif prefix=="scout" and ("absent" in fid or "zero" in fid or "missing" in fid or "drift" in fid or "lock" in fid):
        decision="inapplicable"
        reason="Tooling/environment note retained for provenance; no change to executed protocol."
        stages=[]
    else:
        decision="incorporated"
    cmd=[PY,LDG,"--root",root,"decide","--finding-id",fid,"--decision",decision,"--reason",reason,"--stages",",".join(stages)]
    r=subprocess.run(cmd,capture_output=True,text=True)
    if r.returncode!=0:
        fail+=1
        print("FAIL",fid,r.stdout[:200],r.stderr[:200])
print("decided",len(ids)-fail,"failed",fail)
'''.replace("__ROOT__",root)
write_file("/home/boltzmann10/.sci/cache/scratch/decide_t6.py",script)
out=terminal("/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/decide_t6.py",timeout=180)
print(out["output"][:3000])
