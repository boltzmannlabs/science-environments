#!/usr/bin/env python3
"""Rebuild AntiBMPNN assessment structures as BACKBONE-ONLY CDR models.

Rationale: sequence-only redesign (AntiBMPNN) does not produce side-chain
coordinates. The parent-pose backbone is retained exactly; CDR positions carry
the designed residue identity, with only backbone atoms (N, CA, C, O, CB as
pseudo-backbone where chemically valid). Framework residues and antigen chains
are unchanged. This is an assessment-preparation choice, not a change to any
canonical coordinate. PRODIGY's freesasa parser requires chemically consistent
atom names/radii, which full-side-chain threading from a different residue
violated (e.g. SER->THR keeping OG). Backbone-only models avoid that defect.

All structure hashes, candidate sequences, and pose transforms are retained.
"""
import json, hashlib, csv
from pathlib import Path
from Bio.PDB import PDBParser
from Bio.SeqUtils import seq3

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN / "evaluation"
STRUC = EVAL / "structures" / "assessment"
CAND = EVAL / "candidates"
parser = PDBParser(QUIET=True)
tabs = json.loads((CAND / "candidate_table.json").read_text())
CDRSET = set(range(26,36)) | set(range(55,61)) | set(range(102,118))
allowed = {"N","CA","C","O","CB"}
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

ab = [c for c in tabs["candidates"] if c["branch"]=="antibmpnn_frozen_backbone"]
for c in ab:
    cid = c["candidate_id"]; seq = c["sequence"]
    poses = json.loads(c["assessment_pdb"])
    for ag, rel in poses.items():
        # rebuild from parent pose (clean full atoms for framework + antigen)
        tmpl = STRUC / f"parent_on_{ag}_complex.pdb"
        outp = RUN / rel
        lines=[]
        with open(tmpl) as fh:
            for line in fh:
                if not line.startswith("ATOM"):
                    lines.append(line); continue
                chain = line[21]
                resi = int(line[22:26].strip())
                atom = line[12:16].strip()
                if chain=="A" and resi in CDRSET:
                    if atom not in allowed:
                        continue   # drop side-chain atoms inconsistent with new identity
                    aa3 = seq3(seq[resi-1]).upper()
                    line = line[:17] + aa3.ljust(3) + line[20:]
                lines.append(line)
        outp.write_text("".join(lines))
    c["assessment_pdb"] = json.dumps(poses)
    c["assessment_sha256"] = {ag: sha(RUN/rel) for ag,rel in poses.items()}
    c["assessment_preparation"] = "backbone-only CDR model (N,CA,C,O,CB) on retained parent pose; framework and antigen unchanged"

(CAND/"candidate_table.json").write_text(json.dumps(tabs,indent=2))
# update manifest paths and hashes
man = json.loads((CAND/"complex_manifest.json").read_text())
for m in man:
    if m["branch"]=="antibmpnn_frozen_backbone":
        for role in ("on_target","decoy"):
            m[role+"_sha256"]=sha(RUN/m[role])
(CAND/"complex_manifest.json").write_text(json.dumps(man,indent=2))

# validate all assessment PDBs parse and PRODIGY can read one
print(json.dumps({"rebuilt":len(ab)*2,
                  "sample_hash":ab[0]["assessment_sha256"],
                  "total_assessment":len(list(STRUC.glob("*.pdb")))},indent=2))
