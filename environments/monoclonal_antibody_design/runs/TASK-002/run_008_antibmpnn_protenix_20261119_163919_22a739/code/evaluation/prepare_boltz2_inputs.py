#!/usr/bin/env python3
"""W1.2 input prep: top-8 AntiBMPNN candidates -> Boltz-2 3-chain YAML inputs.

Chain convention (matches prior proven local run task002_h5_pdl1):
  A = PD-L1 target model (germinal_pdl1_target.pdb chain A, 115 res, contig 1-115)
  B = candidate VH  (scFv positions 1-120)
  C = candidate VL  (scFv positions 136-242)
Linker (121-135, G4S x3) OMITTED from complex prediction (same convention as
prior run: VH and VL entered as separate chains).
Matched protocol: single-sequence (msa: empty), no templates/constraints,
seed 37, recycling 3, sampling 200, diffusion_samples 1, pdb output.
"""
import json, hashlib, os

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design"
PDB = f"{BASE}/research/sources/germinal_pdl1_target.pdb"
SCORES = f"{BASE}/generation/scores.json"
FASTA = f"{BASE}/generation/candidates.fasta"
OUT = f"{BASE}/evaluation/boltz2"

three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
         'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S',
         'THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

# target chain A sequence from ATOM records (verified contiguous 1-115)
res, order = {}, []
for line in open(PDB):
    if line.startswith('ATOM') and line[21] == 'A':
        num = line[22:27].strip()
        if num not in res:
            res[num] = line[17:20].strip()
            order.append(num)
target = ''.join(three.get(res[n], 'X') for n in order)
assert len(target) == 115 and 'X' not in target, f"target seq bad: {len(target)}"

fa, name = {}, None
for line in open(FASTA):
    line = line.strip()
    if line.startswith('>'):
        name = line[1:]
    else:
        fa[name] = fa.get(name, '') + line
assert len(fa) == 75, len(fa)

scores = json.load(open(SCORES))['candidates']
top8 = sorted(scores.items(), key=lambda kv: kv[1]['score'])[:8]

manifest = {"target": {"pdb": PDB, "chain": "A", "length": len(target),
                       "source": "Germinal PD-L1 predicted model (paper antigen input; allowed)",
                       "seq_sha256": hashlib.sha256(target.encode()).hexdigest()},
            "protocol": "matched single-sequence Boltz-2 (msa empty), seed 37, recycling 3, "
                        "sampling 200, diffusion_samples 1, pdb, full PAE/PDE; one candidate per run",
            "chain_convention": "A=target PD-L1, B=VH(1-120), C=VL(136-242); linker 121-135 omitted",
            "candidates": []}

for cid, sc in top8:
    s = fa[cid]
    assert len(s) == 242, (cid, len(s))
    vh, vl = s[:120], s[135:]
    assert len(vh) == 120 and len(vl) == 107
    yaml_txt = (f"# Boltz-2 input | task_002 W1.2 screening | {cid} (antibmpnn score {sc['score']})\n"
                f"# Matched protocol: single-sequence (msa: empty), no templates/constraints.\n"
                f"version: 1\n"
                f"sequences:\n"
                f"  - protein:\n"
                f"      id: A\n"
                f"      sequence: \"{target}\"\n"
                f"      msa: empty\n"
                f"  - protein:\n"
                f"      id: B\n"
                f"      sequence: \"{vh}\"\n"
                f"      msa: empty\n"
                f"  - protein:\n"
                f"      id: C\n"
                f"      sequence: \"{vl}\"\n"
                f"      msa: empty\n")
    cdir = f"{OUT}/{cid}"
    os.makedirs(cdir, exist_ok=True)
    ypath = f"{cdir}/{cid}.yaml"
    with open(ypath, 'w') as f:
        f.write(yaml_txt)
    manifest["candidates"].append({
        "candidate_id": cid, "antibmpnn_score": sc['score'],
        "antibmpnn_global_score": sc['global_score'],
        "yaml": ypath,
        "yaml_sha256": hashlib.sha256(open(ypath,'rb').read()).hexdigest(),
        "vh_len": 120, "vl_len": 107})

with open(f"{OUT}/input_manifest.json", 'w') as f:
    json.dump(manifest, f, indent=2)
print("wrote", len(manifest["candidates"]), "inputs")
for c in manifest["candidates"]:
    print(c["candidate_id"], c["antibmpnn_score"], c["yaml_sha256"][:12])
