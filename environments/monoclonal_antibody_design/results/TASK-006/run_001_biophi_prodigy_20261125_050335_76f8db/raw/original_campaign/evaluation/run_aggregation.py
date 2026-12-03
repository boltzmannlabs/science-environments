#!/usr/bin/env python3
"""Aggregation stage: (i) Aggrescan3D 2.0 standalone per-residue SAP on each
canonical candidate structure; (ii) exposure-filtered Kyte-Doolittle mean over
residues with Shrake-Rupley relative exposure >0.3 (workflow definition).
Parent 3EAK on both scales as matched control. Native A3D CSVs retained."""
import json, subprocess, hashlib, csv, shutil
from pathlib import Path
from Bio.PDB import PDBParser, ShrakeRupley
from Bio.SeqUtils import seq1

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN / "evaluation"
RAW = EVAL / "native" / "aggrescan3d"
WORK = RAW / "workdir"
RAW.mkdir(parents=True, exist_ok=True)
A3D = "/home/boltzmann10/anaconda3/envs/aggrescan3d_py27/bin/aggrescan"
tabs = json.loads((EVAL / "candidates" / "candidate_table.json").read_text())
cands = tabs["candidates"]

KD = {"A":1.8,"R":-4.5,"N":-3.5,"D":-3.5,"C":2.5,"Q":-3.5,"E":-3.5,"G":-0.4,
      "H":-3.2,"I":4.5,"L":3.8,"K":-3.9,"M":1.9,"F":2.8,"P":-1.6,"S":-0.8,
      "T":-0.7,"W":-0.9,"Y":-1.3,"V":4.2}
sr = ShrakeRupley()

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def kd_scores(pdb):
    s=PDBParser(QUIET=True).get_structure("x",pdb)
    sr.compute(s,level="R")
    surface=[]; seqonly=[]
    for res in s[0]["A"]:
        if res.id[0]!=" ": continue
        aa=seq1(res.get_resname())
        if aa not in KD: continue
        seqonly.append(KD[aa])
        if res.sasa > 0.3:  # Bio.PDB relative SASA in [0,1]
            surface.append(KD[aa])
    return (sum(surface)/len(surface) if surface else None, len(surface),
            sum(seqonly)/len(seqonly), len(seqonly))

rows=[]
for c in cands:
    cid=c["candidate_id"]
    pdb=RUN/c["canonical_pdb"]
    wd=WORK/cid
    if wd.exists(): shutil.rmtree(wd)
    wd.mkdir(parents=True)
    proc=subprocess.run([A3D,"-i",str(pdb),"-w",str(wd),"-v","0"],capture_output=True,text=True)
    csvf=wd/"A3D.csv"
    total=None; per=[]
    if csvf.is_file():
        with open(csvf) as fh:
            for r in csv.DictReader(fh):
                if r.get("protein")=="folded":
                    per.append({"residue":int(r["residue"]),"aa":r["residue_name"],"sap":float(r["score"])})
        total=sum(x["sap"] for x in per)/len(per) if per else None
    kd_mean,kd_n,kd_seq,kd_seqn=kd_scores(pdb)
    # preserve native CSV under RAW with candidate-specific name
    nat=RAW/f"{cid}__A3D.csv"
    if csvf.is_file(): shutil.copyfile(csvf,nat)
    rows.append({
        "candidate_id":cid,"branch":c["branch"],"campaign":c["antigen"],
        "structure":c["canonical_pdb"],"structure_sha256":sha(pdb),
        "sap_total":total,"sap_n_residues":len(per),
        "sap_definition":"Aggrescan3D 2.0 standalone folded-state per-residue SAP mean (A3D native scale)",
        "sap_residue_contributions":json.dumps(per),
        "sap_native_csv":str(nat.relative_to(RUN)) if nat.is_file() else None,
        "kd_surface_mean":kd_mean,"kd_surface_n":kd_n,
        "kd_seq_mean":kd_seq,"kd_seq_n":kd_seqn,
        "kd_definition":"Kyte-Doolittle mean over Shrake-Rupley relative SASA >0.3 (workflow scale); sequence-only KD separate",
        "sap_returncode":proc.returncode,
    })
    print(cid,round(total,4) if total is not None else None,round(kd_mean,4) if kd_mean is not None else None,flush=True)

with open(EVAL/"native"/"aggregation_results.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps({"candidates":len(rows),
                  "sap_ok":sum(1 for r in rows if r["sap_total"] is not None),
                  "kd_ok":sum(1 for r in rows if r["kd_surface_mean"] is not None)},indent=2))
