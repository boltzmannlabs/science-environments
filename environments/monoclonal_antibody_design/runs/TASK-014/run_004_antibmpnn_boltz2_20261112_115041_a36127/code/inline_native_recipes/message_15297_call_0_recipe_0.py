# Prepare reference VH-FXI complex PDB for DDG upload: verify chain content and CDR positions
import json
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
P = f"{ROOT}/bench_run/complexes/reference/boltz_outputs/boltz_results_2/predictions/2/2_model_0.pdb"
three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs = {}
for line in open(P):
    if line.startswith("ATOM") and line[12:16].strip() == "CA":
        seqs.setdefault(line[21], []).append(three.get(line[17:20].strip(), "X"))
A = "".join(seqs["A"]); B = "".join(seqs["B"])
print("chain A:", len(A), "(VH)" if len(A) == 214 else "UNEXPECTED")
print("chain B:", len(B), "(FXI)" if len(B) == 229 else "UNEXPECTED")
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
print("A == reference VH:", A == jobs["reference"][0])
print("B == FXI:", B == jobs["reference"][2])
# mutations per candidate in 1-based A positions
VH_ref = jobs["reference"][0]
for scope in ("hcdr3", "hcdr123"):
    for i in (0, 1, 2):
        n = f"task014_{scope}_{i:03d}"
        vh = jobs[n][0]
        muts = [f"{VH_ref[p]}{p+1}{vh[p]}" for p in range(len(VH_ref)) if vh[p] != VH_ref[p]]
        print(n, muts)