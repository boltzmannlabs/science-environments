from sci_tools import write_file
script = '''import json, hashlib, csv, subprocess, re
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL=RUN/"evaluation"; STRUC=EVAL/"structures"/"assessment"; CAND=EVAL/"candidates"
PRODIGY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
man=json.loads((CAND/"complex_manifest.json").read_text())
# add parent RSV campaign: on=parent_on_RSV, decoy=parent_on_HA
entry={"candidate_id":"parent_3eakA","branch":"parent_control","campaign":"RSV",
  "on_target":"evaluation/structures/assessment/parent_on_RSV_complex.pdb",
  "on_target_sha256":sha(STRUC/"parent_on_RSV_complex.pdb"),"on_target_ag_chain":"T",
  "decoy":"evaluation/structures/assessment/parent_on_HA_complex.pdb",
  "decoy_sha256":sha(STRUC/"parent_on_HA_complex.pdb"),"decoy_ag_chain":"B",
  "decoy_antigen":"HA","placement":"S3-style framework superposition; canonical untouched"}
if not any(x["candidate_id"]=="parent_3eakA" and x["campaign"]=="RSV" for x in man):
    man.append(entry)
(CAND/"complex_manifest.json").write_text(json.dumps(man,indent=2))
# score the two structures (raw outputs) 
RAW=EVAL/"native"/"prodigy"
for role,pdb,ag in [("on_target",RUN/entry["on_target"],"T"),("decoy",RUN/entry["decoy"],"B")]:
    key=f"parent_3eakA__RSV__{role}"
    proc=subprocess.run([PRODIGY,str(pdb),"--selection","A",ag],capture_output=True,text=True)
    (RAW/f"{key}.stdout.txt").write_text(proc.stdout)
    (RAW/f"{key}.stderr.txt").write_text(proc.stderr)
    print(key, proc.returncode)
print("manifest entries",len(man))
'''
write_file("/home/boltzmann10/.sci/cache/scratch/parent_rsv_t6.py", script)
