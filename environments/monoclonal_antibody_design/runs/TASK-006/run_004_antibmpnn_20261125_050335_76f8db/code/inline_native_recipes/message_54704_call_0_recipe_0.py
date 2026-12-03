from sci_tools import terminal
run = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2"
lock="/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_ram_stage.lock"
out = terminal(f"/home/boltzmann10/anaconda3/bin/python {run}/evaluation/fix_canonical.py", timeout=60)
print(out["output"][:500])
# Re-run aggregation for only the 16 antibody candidates (postprocess + A3D, no model)
script = f'''
import json, subprocess, hashlib, csv, shutil
from pathlib import Path
from Bio.PDB import PDBParser, ShrakeRupley
from Bio.SeqUtils import seq1
RUN=Path("{run}"); EVAL=RUN/"evaluation"; RAW=EVAL/"native"/"aggrescan3d"; WORK=RAW/"workdir"
A3D="/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan"
tabs=json.loads((EVAL/"candidates"/"candidate_table.json").read_text())
KD={{"A":1.8,"R":-4.5,"N":-3.5,"D":-3.5,"C":2.5,"Q":-3.5,"E":-3.5,"G":-0.4,"H":-3.2,"I":4.5,"L":3.8,"K":-3.9,"M":1.9,"F":2.8,"P":-1.6,"S":-0.8,"T":-0.7,"W":-0.9,"Y":-1.3,"V":4.2}}
sr=ShrakeRupley()
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def kd(pdb):
  s=PDBParser(QUIET=True).get_structure("x",pdb); sr.compute(s,level="R")
  surf=[]; seq=[]
  for r in s[0]["A"]:
    if r.id[0]!=" ": continue
    aa=seq1(r.get_resname())
    if aa not in KD: continue
    seq.append(KD[aa])
    if r.sasa>0.3: surf.append(KD[aa])
  return (sum(surf)/len(surf) if surf else None,len(surf),sum(seq)/len(seq),len(seq))
# read existing rows
rows=list(csv.DictReader(open(EVAL/"native"/"aggregation_results.csv")))
byid={{r["candidate_id"]:r for r in rows}}
for c in tabs["candidates"]:
  if c["branch"]!="antibmpnn_frozen_backbone": continue
  cid=c["candidate_id"]; pdb=RUN/c["canonical_pdb"]
  wd=WORK/cid
  if wd.exists(): shutil.rmtree(wd)
  wd.mkdir(parents=True)
  proc=subprocess.run([A3D,"-i",str(pdb),"-w",str(wd),"-v","0"],capture_output=True,text=True)
  csvf=wd/"A3D.csv"; per=[]
  if csvf.is_file():
    for r in csv.DictReader(open(csvf)):
      if r.get("protein")=="folded": per.append({{"residue":int(r["residue"]),"aa":r["residue_name"],"sap":float(r["score"])}})
  total=sum(x["sap"] for x in per)/len(per) if per else None
  nat=RAW/f"{{cid}}__A3D.csv"
  if csvf.is_file(): shutil.copyfile(csvf,nat)
  km,kn,ks,ksn=kd(pdb)
  r=byid[cid]
  r["structure_sha256"]=sha(pdb); r["sap_total"]=total; r["sap_n_residues"]=len(per)
  r["sap_residue_contributions"]=json.dumps(per)
  r["sap_native_csv"]=str(nat.relative_to(RUN)) if nat.is_file() else None
  r["kd_surface_mean"]=km; r["kd_surface_n"]=kn; r["kd_seq_mean"]=ks; r["kd_seq_n"]=ksn
  r["sap_returncode"]=proc.returncode
  print(cid,total,flush=True)
with open(EVAL/"native"/"aggregation_results.csv","w",newline="") as fh:
  w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print("sap_ok",sum(1 for r in rows if r["sap_total"] not in ("","None")))
'''
write_file("/home/boltzmann10/.sci/cache/scratch/reagg_t6.py",script)
out = terminal(f"flock -n {lock} -c '/home/boltzmann10/anaconda3/bin/python /home/boltzmann10/.sci/cache/scratch/reagg_t6.py > {run}/logs/aggregation_fix.log 2>&1'", timeout=600)
print("exit",out.get("exit_code"))
tl=terminal(f"tail -25 {run}/logs/aggregation_fix.log",timeout=30)
print(tl["output"][:2000])
