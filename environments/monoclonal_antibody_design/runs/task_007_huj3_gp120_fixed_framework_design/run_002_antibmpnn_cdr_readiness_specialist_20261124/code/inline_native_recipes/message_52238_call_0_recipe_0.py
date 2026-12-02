import json, hashlib, shutil, os

prep = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/01_preparation"
pred = f"{prep}/boltz2_parent/boltz_results_parent/predictions/parent"

conf = json.load(open(f"{pred}/confidence_parent_model_0.json"))
print("confidence:", json.dumps(conf))

# parse pdb: extract CA sequence
aa3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seen = []
last_res = None
n_atoms = 0
chain_ids = set()
for ln in open(f"{pred}/parent_model_0.pdb"):
    if ln.startswith("ATOM"):
        n_atoms += 1
        chain_ids.add(ln[21])
        key = (ln[21], ln[22:27])
        if key != last_res:
            seen.append((key, ln[17:20]))
            last_res = key
seq = "".join(aa3to1.get(r[1], "X") for r in seen)
print("chains:", chain_ids, "| residues:", len(seen), "| atoms:", n_atoms)
print("seq:", seq)
parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
print("MATCH parent:", seq == parent)
