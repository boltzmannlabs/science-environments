from sci_tools import read_file
import json, glob, os
base="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design/research/"
for p in sorted(glob.glob(base+"**/*.json", recursive=True)):
    try:
        d=json.load(open(p))
    except Exception as e:
        print(p,"PARSE",e); continue
    keys=list(d.keys())
    print("\n==",os.path.basename(p), "keys:", keys[:20])
    for k in ["schema_version","task_id","run_id","native_run_id","phase","worker","status","scientific_execution_performed","verdict"]:
        if k in d: print(f"   {k}: {d[k]}")
    if "findings" in d and isinstance(d["findings"],list):
        print("   findings#:", len(d["findings"]), "ids:", [f.get("finding_id") for f in d["findings"]][:12])
    if "artifacts" in d:
        print("   artifacts:", [(a.get("path","").split("/")[-1], str(a.get("sha256"))[:12]) for a in d["artifacts"]][:8])
    if "blockers" in d: print("   blockers:", d["blockers"])
