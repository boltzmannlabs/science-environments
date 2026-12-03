from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
lock="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock"
# re-run PRODIGY only for antibody structures with changed hashes
script = f'''
import json, subprocess, hashlib, csv, re
from pathlib import Path
RUN=Path("{run}"); EVAL=RUN/"evaluation"; RAW=EVAL/"native"/"prodigy"
PRODIGY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/prodigy"
man=json.loads((EVAL/"candidates"/"complex_manifest.json").read_text())
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
AFF=re.compile(r"Predicted binding affinity \\(kcal\\.mol-1\\):\\s*(-?\\d+\\.?\\d*)")
n=0
for m in man:
  for role in ("on_target","decoy"):
    rel=m[role]; pdb=RUN/rel; key=f"{{m['candidate_id']}}__{{m['campaign']}}__{{role}}"
    # only recompute if stored native output hash mismatch
    cur=sha(pdb)
    had=None
    try:
      rows=list(csv.DictReader(open(EVAL/"native"/"prodigy_results.csv")))
      had=next((r for r in rows if r["candidate_id"]==m["candidate_id"] and r["campaign"]==m["campaign"] and r["role"]==role),None)
    except FileNotFoundError: pass
    if had and had.get("structure_sha256")==cur and had.get("status") in ("ok","no_contacts"):
      continue
    proc=subprocess.run([PRODIGY,str(pdb),"--selection","A",m[role+"_ag_chain"]],capture_output=True,text=True)
    (RAW/f"{{key}}.stdout.txt").write_text(proc.stdout)
    (RAW/f"{{key}}.stderr.txt").write_text(proc.stderr)
    n+=1
print("recomputed",n)
'''
write_file("/home/boltzmann10/.sci/cache/scratch/repro_t6.py",script)
out = terminal(f"flock -n {lock} -c '/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/repro_t6.py'", timeout=600)
print(out["output"][:2000])
# reparse
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/parse_prodigy.py", timeout=120)
print(out["output"][:2000])
