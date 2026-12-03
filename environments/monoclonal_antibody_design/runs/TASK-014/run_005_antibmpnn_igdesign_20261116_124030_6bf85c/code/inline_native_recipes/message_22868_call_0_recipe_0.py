import hashlib, json, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
def h(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ok=True
for run in ("run_001_antibmpnn_fixed_backbone","run_002_igdesign_native_reconstruction"):
    src=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign",run)
    res=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign",run)
    y=open(os.path.join(src,"run.yaml")).read()
    m1=h(os.path.join(res,"run.json")) in y; m2=h(os.path.join(A,"configs/task_014_fxi_igdesign_cdr_redesign",run+".json")) in y
    m3=os.path.exists(os.path.join(res,"report.md"))
    st=json.load(open(os.path.join(res,"run.json")))["status"]
    print(run,"status:",st,"| run.json hash:",m1,"| config hash:",m2,"| report:",m3)
    ok&=m1 and m2 and m3
# final echo + registry verification
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
e=json.load(open(os.path.join(R1,"raw/boltz2/sequence_echo_report.json")))
print("echo all exact:", all(v["vh_match"] and v["vl_match"] for v in e.values()), f"({len(e)}/10)")
d=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/execution_records/boltz2_doc_ids.json")))
print("D08 =", d["records"]["D08"]["doc_id"], d["records"]["D08"].get("version"))
print("wrong-input evidence:", list(d["wrong_input_evidence"].keys()))
m=json.load(open(os.path.join(R1,"metrics.json")))
print("metrics echo:", m["sequence_echo"]["verified"])
s=[r for r in csv.DictReader(open(os.path.join(R1,"shortlist.csv"))) if "s13" in r["candidate_id"]]
print("shortlist s13:", s[0]["boltz2_hcdr3_scrmsd_A"], s[0]["boltz2_hcdr123_scrmsd_A"], s[0]["boltz2_fv_scrmsd_A"])
print("v1 evidence dir:", os.path.exists(os.path.join(R1,"raw/boltz2/hcdr123_s13_v1_wronginput")))
print("ALL PASS" if ok else "FAIL")
