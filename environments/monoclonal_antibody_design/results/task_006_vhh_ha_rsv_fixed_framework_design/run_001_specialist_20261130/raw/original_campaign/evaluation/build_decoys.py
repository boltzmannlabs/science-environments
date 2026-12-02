#!/usr/bin/env python
"""Build cross-target decoy complexes with the S3-style framework-superposition
placement protocol, and emit a matched manifest of on-target + decoy complexes."""
import json, hashlib
from pathlib import Path
from Bio.PDB import PDBParser, PDBIO, Select
from Bio.SVDSuperimposer import SVDSuperimposer
import numpy as np

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN / "evaluation"
STRUC = EVAL / "structures" / "assessment"
CAND = EVAL / "candidates"
parser = PDBParser(QUIET=True)

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

tabs = json.loads((CAND / "candidate_table.json").read_text())
cands = tabs["candidates"]
framework_pos = set(range(1,26)) | set(range(36,55)) | set(range(61,102)) | set(range(118,128))

# reference framework CA coords in each parent pose (parent numbering)
ref_framework_ca = {}
for ag in ("HA","RSV"):
    f = STRUC / f"parent_on_{ag}_complex.pdb"
    s = parser.get_structure("r", f)
    ref_framework_ca[ag] = {r.id[1]: r["CA"].coord.copy() for r in s[0]["A"] if r.id[0]==" "}

def framework_ca_of(structure):
    # generated chain A is sequential 1..n with CDRs at gaps; framework residues
    # are those whose sequential index maps back to a parent framework position.
    res = [r for r in structure[0]["A"].get_residues() if r.id[0]==" "]
    n = len(res); L3 = n - 108
    mapping = {}; gi=1
    for pp in range(1,26): mapping[gi]=pp; gi+=1
    gi+=7
    for pp in range(36,55): mapping[gi]=pp; gi+=1
    gi+=6
    for pp in range(61,102): mapping[gi]=pp; gi+=1
    gi+=L3
    for pp in range(118,128): mapping[gi]=pp; gi+=1
    out=[]
    for k,pp in mapping.items():
        if pp in framework_pos and pp in ref_framework_ca["HA"]:
            try: out.append((pp, res[k-1]["CA"].coord))
            except KeyError: pass
    return out

manifest = []
for c in cands:
    cid = c["candidate_id"]
    branch = c["branch"]
    # intended campaign
    if branch.endswith("ha") or branch == "parent_control":
        intended = "HA"; decoy = "RSV"
    elif branch.endswith("rsv"):
        intended = "RSV"; decoy = "HA"
    elif branch == "antibmpnn_frozen_backbone":
        # evaluated in BOTH campaigns; handled below
        intended = None; decoy = None
    else:
        continue

    if branch == "parent_control":
        on = STRUC / f"parent_on_HA_complex.pdb" if intended=="HA" else STRUC / f"parent_on_RSV_complex.pdb"
        dec = STRUC / f"parent_on_{decoy}_complex.pdb"
    elif branch.startswith("ppiflow"):
        on = STRUC / f"{cid}_on_{intended}.pdb"
        # build decoy: superimpose candidate framework onto parent decoy pose
        s = parser.get_structure("c", RUN / c["source_pdb"])
        if decoy == "RSV":
            # ref framework already in the parent-on-RSV pose; use parent-on-RSV coords
            pass
        mov_pairs = framework_ca_of(s)
        ref = ref_framework_ca[decoy]
        common=[(pp,mv) for pp,mv in mov_pairs if pp in ref]
        fixed=np.array([ref[pp] for pp,_ in common],float)
        mov=np.array([mv for _,mv in common],float)
        sup=SVDSuperimposer(); sup.set(mov,fixed); sup.run()
        rot,tran=sup.get_rotran()
        for atom in s.get_atoms():
            atom.coord = np.dot(atom.coord,rot)+tran
        dec = STRUC / f"{cid}_decoy_{decoy}.pdb"
        with open(dec,"w") as out:
            for atom in s[0]["A"]:
                for a in atom:
                    res=a.get_parent()
                    out.write(f"ATOM  {a.serial_number:5d} {a.get_name():^4s} {res.get_resname():>3s} A{res.id[1]:4d}    {a.coord[0]:8.3f}{a.coord[1]:8.3f}{a.coord[2]:8.3f}{a.get_occupancy():6.2f}{a.get_bfactor():6.2f}           {a.element:>2s}\n")
            # antigen chain
            ref_file = RUN / c["assessment_pdb"] if False else STRUC / f"parent_on_{decoy}_complex.pdb"
            with open(ref_file) as fh:
                for line in fh:
                    if line.startswith("ATOM") and line[21] in ("B","T"):
                        out.write(line)
            out.write("END\n")
    else:
        continue
    manifest.append({
        "candidate_id":cid,"branch":branch,"campaign":intended,
        "on_target":str(on.relative_to(RUN)),"on_target_sha256":sha(on),
        "on_target_ag_chain":"B" if intended=="HA" else "T",
        "decoy":str(dec.relative_to(RUN)),"decoy_sha256":sha(dec),
        "decoy_ag_chain":"B" if decoy=="HA" else "T",
        "decoy_antigen":decoy,
        "placement":"S3-style framework Cα superposition onto parent decoy pose; canonical untouched",
    })

# AntiBMPNN: both poses exist; write both campaign orientations
abtabs = [c for c in cands if c["branch"]=="antibmpnn_frozen_backbone"]
for c in abtabs:
    cid=c["candidate_id"]
    poses=json.loads(c["assessment_pdb"])
    for camp,onc,decc in [("HA","HA","RSV"),("RSV","RSV","HA")]:
        manifest.append({
            "candidate_id":cid,"branch":c["branch"],"campaign":camp,
            "on_target":poses[onc],"on_target_sha256":sha(RUN/poses[onc]),
            "on_target_ag_chain":"B" if onc=="HA" else "T",
            "decoy":poses[decc],"decoy_sha256":sha(RUN/poses[decc]),
            "decoy_ag_chain":"B" if decc=="HA" else "T",
            "decoy_antigen":decc,
            "placement":"frozen parent backbone threaded with designed CDR sequence; same transform for both poses",
        })

(CAND/"complex_manifest.json").write_text(json.dumps(manifest,indent=2))
print(json.dumps({
  "complex_pairs":len(manifest),
  "HA_campaign":sum(1 for m in manifest if m["campaign"]=="HA"),
  "RSV_campaign":sum(1 for m in manifest if m["campaign"]=="RSV"),
  "missing": [m["candidate_id"] for m in manifest if not (RUN/m["on_target"]).is_file() or not (RUN/m["decoy"]).is_file()],
},indent=2))
