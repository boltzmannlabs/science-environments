import json, hashlib, os, subprocess
TASK='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
L='python3 /home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py --root .'
def sha(p): return hashlib.sha256(open(os.path.join(TASK,p),'rb').read()).hexdigest()

# Build validation evidence for each stage
ENDP=json.load(open(os.path.join(TASK,'.execution/plan.json')))['endpoints']
EPD={e['id']:e for e in ENDP}

def ev(artifacts, outcome, summary, endpoints):
    return {"artifacts":[{"path":os.path.join(TASK,a),"sha256":sha(a)} for a in artifacts],
            "outcome":outcome,"summary":summary,
            "endpoints":[{"id":e,"status":"computed","definition":EPD[e]['definition'],
                          "control_id":EPD[e]['control_id'],"value":v,
                          "evidence_path":os.path.join(TASK,ep)} for e,v,ep in endpoints]}

evidences={
 "S_igdesign_hcdr3_gen": ev(["results/raw/igdesign_hcdr3_1shot.csv","results/raw/igdesign_hcdr3_100.csv"],"success",
   "1-shot + 100-sample IgDesign HCDR3 masked reconstruction completed under GPU lock (receipts in logs)",
   [("ep_hcdr3_aar",0.6875,"results/raw/igdesign_hcdr3_aar.json")]),
 "S_igdesign_hcdr3_aar": ev(["results/raw/igdesign_hcdr3_aar.json"],"success",
   "HCDR3 AAR computed: 1-shot 0.5, best-of-100 0.6875, mean 0.518",
   [("ep_hcdr3_aar",0.6875,"results/raw/igdesign_hcdr3_aar.json")]),
 "S_igdesign_hcdr123_gen": ev(["results/raw/igdesign_hcdr123_1shot.csv","results/raw/igdesign_hcdr123_100.csv"],"success",
   "1-shot + 100-sample IgDesign HCDR123 masked reconstruction completed under GPU lock",
   [("ep_hcdr1_aar",0.875,"results/raw/igdesign_hcdr123_aar.json"),("ep_hcdr2_aar",1.0,"results/raw/igdesign_hcdr123_aar.json"),("ep_hcdr3_aar",0.6875,"results/raw/igdesign_hcdr123_aar.json")]),
 "S_igdesign_hcdr123_aar": ev(["results/raw/igdesign_hcdr123_aar.json"],"success",
   "HCDR123 AAR computed per CDR",
   [("ep_hcdr1_aar",0.875,"results/raw/igdesign_hcdr123_aar.json"),("ep_hcdr2_aar",1.0,"results/raw/igdesign_hcdr123_aar.json"),("ep_hcdr3_aar",0.6875,"results/raw/igdesign_hcdr123_aar.json")]),
 "S_antibmpnn_hcdr3": ev(["results/raw/antibmpnn_hcdr3_sequences.csv"],"success",
   "AntiBMPNN HCDR3 40 sequences; masks verified; job 6b05a35db5e9e7e2abe1d025",
   [("ep_fv_scrmsd",0.9482,"results/raw/boltz2_metrics.json")]),
 "S_antibmpnn_hcdr123": ev(["results/raw/antibmpnn_hcdr123_sequences.csv"],"success",
   "AntiBMPNN HCDR123 40 sequences; masks verified; job 6b05a36d7fb17f3eac9cb5b6",
   [("ep_fv_scrmsd",0.9745,"results/raw/boltz2_metrics.json")]),
 "S_boltz2_panel": ev(["results/raw/boltz2_panel.json"],"success",
   "13-member panel assembled: 3 per generation run + native control; framework/VL constraints verified",
   [("ep_fv_scrmsd",0.8161,"results/raw/boltz2_metrics.json")]),
 "S_boltz2_predict": ev(["results/structures/igdesign_hcdr3_top1.pdb","results/structures/native_reference.pdb"],"success",
   "13 Boltz2 models retrieved; every model sequence-verified against submitted VH/VL",
   [("ep_fv_scrmsd",0.8161,"results/raw/boltz2_metrics.json")]),
 "S_boltz2_metrics": ev(["results/raw/boltz2_metrics.json"],"success",
   "scRMSD computed for 13 members; native control 0.6316 A Fv; Kabsch corrected+verified",
   [("ep_fv_scrmsd",0.6316,"results/raw/boltz2_metrics.json")]),
 "S_benchmark_comparison": ev(["results/benchmark_comparison.csv"],"success",
   "41-row comparison: executed AAR/scRMSD vs released CSV values with scope labels",
   [("ep_benchmark_reference_comparison",41,"results/benchmark_comparison.csv")]),
}
os.makedirs(os.path.join(TASK,'.execution/evidence'),exist_ok=True)
for sid,evd in evidences.items():
    p=os.path.join(TASK,'.execution/evidence',sid+'.json')
    json.dump(evd,open(p,'w'),indent=1)
print("evidence files:",len(evidences))
for sid in evidences:
    r=subprocess.run(L.split()+['validate','--stage',sid,'--evidence',f'.execution/evidence/{sid}.json'],capture_output=True,text=True,cwd=TASK)
    print(sid, r.stdout.strip()[:200])