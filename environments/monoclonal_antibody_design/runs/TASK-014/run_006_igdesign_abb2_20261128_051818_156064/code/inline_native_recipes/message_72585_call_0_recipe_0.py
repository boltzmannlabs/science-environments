from sci_tools import terminal
import json,hashlib,os,subprocess
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
works={"antigen-researcher-v2":"antigen_researcher_record.json","antibody-tool-scout-v2":"tool_scout_record.json","antibody-workflow-scientist-v2":"workflow_scientist_record.json","monoclonal-benchmark-analyst":"benchmark_analyst_record.json","monoclonal-evidence-reviewer-v2":"evidence_reviewer_record.json"}
native={"antigen-researcher-v2":"sa-0-7c495a5f","antibody-tool-scout-v2":"sa-1-837f2793","antibody-workflow-scientist-v2":"sa-0-9ea9d26c","monoclonal-benchmark-analyst":"sa-2-eaadde79","monoclonal-evidence-reviewer-v2":"sa-1-f251864d"}
for w,f in works.items():
    d=json.load(open(N+"/research/"+f))
    fs=d.get("findings",[])
    if w=="antibody-tool-scout-v2":
        fs=[]
        for i,s in enumerate(d.get("shortlist",[])):
            fs.append({"finding_id":s.get("id",f"scout-{i+1}"),"claim":s.get("claim",s.get("fit","")),"basis":s.get("basis",s.get("evidence","")),"sources":[f],"uncertainty":"see record","affected_stages":["FREEZE"],"owner":w})
    arts=[]
    for a in (d.get("artifacts") or []):
        p=a.get("path") if isinstance(a,dict) else a
        if p and os.path.isfile(p): arts.append({"path":p,"sha256":hashlib.sha256(open(p,'rb').read()).hexdigest()})
    if not arts: arts=[{"path":"research/"+f,"sha256":hashlib.sha256(open(N+"/research/"+f,'rb').read()).hexdigest()}]
    for x in fs:
        for k,v in {"basis":x.get("evidence"),"sources":[x.get("sources") or "research/"+f],"uncertainty":x.get("uncertainty","see record"),"affected_stages":x.get("affected_stages") or ["FREEZE"],"owner":w}.items():
            if not x.get(k): x[k]=v
    p=N+"/research/import_"+w+".json"
    json.dump({"schema_version":"2.0","task_id":"task_014_fxi_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
               "native_run_id":native[w],"phase":d.get("phase","research"),"worker":w,"status":"completed",
               "scientific_execution_performed":False,"findings":fs,"artifacts":arts,"blockers":d.get("blockers",[]),"next_action":"MAIN executes phase science"},open(p,"w"),indent=1)
    r=subprocess.run(["python3",L,"--root",N,"import-return","--file",p],capture_output=True,text=True)
    print(w,"native",native[w],"findings",len(fs),"rc",r.returncode,r.stdout[:120],r.stderr[:120])