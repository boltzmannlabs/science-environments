import json
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")
aa3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

seq = {}
for l in open(RUN / "inputs/1n8z_bac_complex.pdb"):
    if l.startswith("SEQRES"):
        c = l[11]
        seq.setdefault(c, []).extend(l[19:70].split())

h = "".join(aa3[x] for x in seq["C"])
assert len(h) == 607, len(h)

payloads = json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/boltz2_payloads.json"))
cands = json.load(open(RUN / "inputs/candidates_verified.json"))

match_her2 = payloads[0]["experiment_data"]["Protein_Sequences"][0] == h
match_vh = payloads[0]["VH"] == cands["reference"]["VH"]
match_vl = payloads[0]["VL"] == cands["reference"]["VL"]
assert match_her2 and match_vh and match_vl, (match_her2, match_vh, match_vl)

json.dump({"HER2_607": h,
           "source": "SEQRES chain C of pinned 1n8z.pdb (deposited C1-607 = UniProt P04626 23-629)",
           "verified_identical_to_run_001_payload": True},
          open(RUN / "inputs/her2_seqres.json", "w"), indent=2)
print("HER2 607 aa written; identical to run_001 payload; VH/VL identical to run_001 payload")
