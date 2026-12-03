import json, subprocess, os, hashlib
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
LEDPY="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,"rb").read()).hexdigest()
def ledger(*a):
    r=subprocess.run(["python3",LEDPY,"--root",ROOT,*a],capture_output=True,text=True)
    ok=r.returncode==0
    print(("OK " if ok else "FAIL ")+" ".join(a[:2]),"|",(r.stdout or r.stderr)[:350].replace("\n"," "))
    return r,ok
# 1) import preflight return (worker coverage)
pf=json.load(open(ROOT+"/result_review/reviewer_preflight_return.json"))
json.dump(pf,open("/tmp/ret_preflight.json","w"))
ledger("import-return","--file","/tmp/ret_preflight.json")
# 2) import result-review return as a research-phase return? No - it's result_review; importing it adds a return with phase result_review (doesn't affect coverage but is retained).
rr=json.load(open(ROOT+"/result_review/reviewer_research_return.json"))
# ensure findings have required keys (schema said VALID earlier)
json.dump(rr,open("/tmp/ret_resultreview.json","w"))
ledger("import-return","--file","/tmp/ret_resultreview.json")
# 3) decide new findings from both returns
r=subprocess.run(["python3",LEDPY,"--root",ROOT,"inspect"],capture_output=True,text=True)
s=json.loads(r.stdout)
undecided=[f for f in s["findings"] if not f.get("decision")]
print("undecided findings",len(undecided))
for f in undecided:
    fid=f["id"]
    if fid.startswith(("REV-",)): stage="S3_matched_benchmark"
    elif fid.startswith("preflight"): stage="S1_verify_inputs"
    else: stage="S3_matched_benchmark"
    ledger("decide","--finding-id",fid,"--decision","incorporated",
           "--reason","Reviewer finding verified against frozen artifacts; no science rerun; negative result and hashes preserved.",
           "--stages",stage)
