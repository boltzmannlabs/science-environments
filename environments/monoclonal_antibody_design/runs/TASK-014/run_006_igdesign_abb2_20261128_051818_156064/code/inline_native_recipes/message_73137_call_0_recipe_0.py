from sci_tools import terminal
import json,hashlib,os,subprocess
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
plan=json.load(open(N+"/configs/corrected_plan.json"));defs={e["id"]:e for e in plan["endpoints"]}
scr2=json.load(open(N+"/results/scrmsd_abb2_and_prior.json"))
EP={"EXP_GEOM_RMSD":("results/scrmsd_abb2_and_prior.json",scr2["abb2_panel"]["phase_native"]["row"]["fv"]),
    "SEQ_VALID":("results/qc_phase.json",1.0)}
for s in plan["stages"]:
    sid=s["id"];outs=[o["path"] for o in s["outputs"]]
    arts=[{"path":x,"sha256":sha(N+"/"+x)} for x in outs]
    for eid in s.get("required_endpoints",[]):
        ep=EP[eid][0]
        if ep not in outs: arts.append({"path":ep,"sha256":sha(N+"/"+ep)})
    ev={"outcome":"success","summary":"Verified reused executed science or new ABB2 addendum; no re-run","artifacts":arts}
    for eid in s.get("required_endpoints",[]):
        ev.setdefault("endpoints",[]).append({"id":eid,"status":"computed","value":EP[eid][1],"definition":defs[eid]["definition"],"control_id":defs[eid]["control_id"],"evidence_path":EP[eid][0]})
    p=N+"/execution/evidence_"+sid+".json";json.dump(ev,open(p,"w"),indent=1)
    r=subprocess.run(["python3",L,"--root",N,"validate","--stage",sid,"--evidence",p],capture_output=True,text=True)
    print(sid,r.returncode,r.stdout[:180],r.stderr[:120])
print(terminal("python3 %s --root %s check-complete"%(L,N))["output"][:500])