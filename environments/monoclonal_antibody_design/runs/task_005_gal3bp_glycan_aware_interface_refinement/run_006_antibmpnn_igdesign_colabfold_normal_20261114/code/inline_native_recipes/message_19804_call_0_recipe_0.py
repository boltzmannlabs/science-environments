import json, hashlib
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=f"{E}/src/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign"
# job registry + config + log update
reg={"valid":[
 {"candidate":"G3I-01","doc_id":"6af9a0ce9de6b44b075d9527","payload":"payload_G3I-01.txt","ag_sha12":"c58e032f7acc"},
 {"candidate":"G3I-02","doc_id":"6af9a0d7d29658acc304fdb4","payload":"payload_G3I-02.txt","ag_sha12":"c58e032f7acc"},
 {"candidate":"G3I-03","doc_id":"6af9a105d29658acc304fdc5","payload":"payload_G3I-03.txt","ag_sha12":"c58e032f7acc","note":"clean resubmit"}],
 "voided":[{"doc_id":"6af9a0e39030bff416449703","candidate":"G3I-03","reason":"antigen duplicated segment (hand-transcription corruption: PMMLPEELFELQFNLSLYWSHEALFQKKTLQALEFHTVPF inserted twice); caught pre-download by submitter diff vs payload file; superseded by 6af9a105d29658acc304fdc5"}]}
json.dump(reg,open(f"{R}/inputs/job_registry.json","w"),indent=1)
cfgp=f"{E}/configs/task_005_gal3bp_glycan_aware_interface_refinement/run_002_igdesign_codesign.json"
cfg=json.load(open(cfgp))
g1=cfg["workflow_plan"]["stages"][0]["tool_calls"][0]
g1.update({"status":"completed","outputs":"igdesign_run002_results.csv (100 samples) + gates JSON","validation":"97 unique pass gates (3 rejected: new Cys); top-3 by mean region CE loss selected"})
cfg["workflow_plan"]["stages"][1].update({"status":"completed","tool_calls":[{"call_id":"run002-gates","tool":"igdesign_gates.py local","source":"open_source","purpose":"dedupe/mask/framework/Cys/liability gates","status":"completed","outputs":"igdesign_run002_candidates.json","validation":"100->97 unique; 0 edits outside mask; framework byte-identical by construction; liab_new none in top-3","fallback":None}]})
cfg["workflow_plan"]["stages"][2].update({"status":"in_flight","tool_calls":[{"call_id":"run002-afm-G3I-01","tool":"Multimer_Structure_Prediction (Boltzmann)","source":"boltzmann","purpose":"matched AFM eval G3I-01","status":"in_flight","outputs":"pending","fallback":None},
 {"call_id":"run002-afm-G3I-02","tool":"Multimer_Structure_Prediction (Boltzmann)","source":"boltzmann","purpose":"matched AFM eval G3I-02","status":"in_flight","outputs":"pending","fallback":None},
 {"call_id":"run002-afm-G3I-03","tool":"Multimer_Structure_Prediction (Boltzmann)","source":"boltzmann","purpose":"matched AFM eval G3I-03","status":"in_flight","outputs":"pending","fallback":None},
 {"call_id":"run002-afm-G3I-03-VOID","tool":"Multimer_Structure_Prediction (Boltzmann)","source":"boltzmann","purpose":"corrupted-antigen submit (voided pre-download)","status":"failed","outputs":None,"fallback":"clean resubmit 6af9a105d29658acc304fdc5"}]})
import shutil
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_results.csv", f"{R}/inputs/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_candidates.json", f"{R}/inputs/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_gates.py", f"{R}/code/")
for C in ("G3I-01","G3I-02","G3I-03"):
    shutil.copy(f"/home/boltzmann10/.sci/cache/scratch/gal3bp_run/payload_{C}.txt", f"{R}/inputs/")
shutil.copy("/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_run002_job_manifest.json", f"{R}/inputs/")
json.dump(cfg,open(cfgp,"w"),indent=1)
h=hashlib.sha256(open(cfgp,'rb').read()).hexdigest()[:16]
y=open(f"{R}/run.yaml").read()
import re
y=re.sub(r"config_sha256_16: [0-9a-f]+",f"config_sha256_16: {h}",y)
y=re.sub(r"status: .*","status: in_flight (G3 eval jobs running)",y)
open(f"{R}/run.yaml","w").write(y)
with open(f"{R}/logs/agent_scientist_log.md","a") as f:
    f.write(f"""- [12:1x] Generation DONE 100 samples (fp16, 40 s sampling); gates: 97 unique pass (3 rejected new-Cys); ranked by mean region CE loss; top-3 G3I-01/02/03 selected.
- [12:1x] G3I-01 doc 6af9a0ce9de6b44b075d9527, G3I-02 doc 6af9a0d7d29658acc304fdb4 accepted. G3I-03 first submit 6af9a0e39030bff416449703 VOIDED pre-download (submitter duplicated an antigen segment vs payload file; format-valid corruption passed checked validation). Clean resubmit doc 6af9a105d29658acc304fdc5 accepted from verbatim payload. Registry + config updated; run.yaml hash {h}.
""")
print("registry + config + logs updated; hash", h)