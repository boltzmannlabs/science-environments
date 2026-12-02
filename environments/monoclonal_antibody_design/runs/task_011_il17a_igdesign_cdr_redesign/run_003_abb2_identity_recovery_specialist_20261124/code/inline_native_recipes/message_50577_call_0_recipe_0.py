import subprocess, json, os, hashlib
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
L=['python3','/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py','--root','.']
def sha(rel): return hashlib.sha256(open(os.path.join(TASK,rel),'rb').read()).hexdigest()
EP=json.load(open(os.path.join(TASK,'.execution/plan.json')))['endpoints']
EPD={e['id']:e for e in EP}

def ev(arts, summary, endpoints):
    return {"artifacts":[{"path":os.path.join(TASK,a),"sha256":sha(a)} for a in arts],
            "outcome":"success","summary":summary,
            "endpoints":[{"id":e,"status":"computed","definition":EPD[e]['definition'],
                          "control_id":EPD[e]['control_id'],"value":v,
                          "evidence_path":os.path.join(TASK,ep)} for e,v,ep in endpoints]}

cases={
 "S_antibmpnn_hcdr3": ev(["results/raw/antibmpnn_hcdr3_sequences.csv","results/raw/antibmpnn_hcdr3_metrics.csv","results/raw/boltz2_metrics.json"],
    "AntiBMPNN HCDR3-only redesign: 40 sequences (job 6b05a35db5e9e7e2abe1d025, experiment AntiBMPNN - 20261124-144649Z - f389d1); edit-mask and native-VL constraints verified positionally; panel member Fv scRMSD 0.9482 A",
    [("ep_fv_scrmsd",0.9482,"results/raw/boltz2_metrics.json")]),
 "S_antibmpnn_hcdr123": ev(["results/raw/antibmpnn_hcdr123_sequences.csv","results/raw/antibmpnn_hcdr123_metrics.csv","results/raw/boltz2_metrics.json"],
    "AntiBMPNN HCDR123 redesign: 40 sequences (job 6b05a36d7fb17f3eac9cb5b6, experiment AntiBMPNN - 20261124-144707Z - 0edfc7); edit-mask and native-VL constraints verified positionally; panel member Fv scRMSD 0.9745 A",
    [("ep_fv_scrmsd",0.9745,"results/raw/boltz2_metrics.json")]),
}
for sid,e in cases.items():
    p=os.path.join(TASK,'.execution/evidence',sid+'.json'); json.dump(e,open(p,'w'),indent=1)
    r=subprocess.run(L+['validate','--stage',sid,'--evidence',f'.execution/evidence/{sid}.json'],capture_output=True,text=True,cwd=TASK)
    print(sid, r.stdout.strip()[:250])