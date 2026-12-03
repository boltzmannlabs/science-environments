import os
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def parse_chain(pdb, chain_id):
    seq = []
    seen = set()
    for line in open(pdb):
        if not (line.startswith("ATOM") or line.startswith("HETATM")):
            continue
        if line[21:22] != chain_id:
            continue
        resi = line[22:27].strip()
        if line[12:16].strip() != "CA":
            continue
        if resi in seen:
            continue
        seen.add(resi)
        seq.append(three2one.get(line[17:20].strip(), "X"))
    return "".join(seq)

pdb = f"{ROOT}/boltz2_structures/reference/boltz_pdb/1_model_0.pdb"
for ch in "ABC":
    s = parse_chain(pdb, ch)
    if s:
        print(f"chain {ch} ({len(s)}): {s[:60]}...")