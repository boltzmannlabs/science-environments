import json, os

ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"

# sequences: reference + 10 candidates (top-5 hcdr3 + top-5 hcdr123 per scRMSD set)
seqs = {}
key = None
for line in open(f"{ROOT}/fxi_results/designed_sequences.fasta"):
    line = line.strip()
    if line.startswith('>'):
        key = line[1:]
        seqs[key] = ''
    elif line:
        seqs[key] += line

# native VH/VL (reference scope=hcdr3 heavy/light)
VH_ref = seqs["reference|chain=heavy|scope=hcdr3"]
VL_ref = seqs["reference|chain=light|scope=hcdr3"]
assert VL_ref == seqs["reference|chain=light|scope=hcdr123"], "VL differs between scopes?!"

three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
fxi = []
for line in open(f"{ROOT}/inputs/6hhc_seqres.pdb"):
    if line.startswith('SEQRES') and line[11] == 'C':
        fxi.extend(line[19:].split())
FXI = ''.join(three[r] for r in fxi)

jobs = {}
jobs["reference"] = [VH_ref, VL_ref, FXI]
for scope in ("hcdr3", "hcdr123"):
    for i in range(5):
        name = f"task014_{scope}_{i:03d}"
        vh = seqs[f"{name}|chain=heavy|scope={scope}"]
        vl = seqs[f"{name}|chain=light|scope={scope}"]
        assert vl == VL_ref, f"{name} VL differs from native!"
        jobs[name] = [vh, vl, FXI]

print(f"{len(jobs)} 3-chain jobs; FXI = {len(FXI)}aa")
os.makedirs(f"{ROOT}/bench_run", exist_ok=True)
json.dump(jobs, open(f"{ROOT}/bench_run/complex_jobs.json", "w"), indent=1)
# sanity: diff positions of candidate VH vs reference
for name in list(jobs)[1:]:
    d = [i for i in range(len(VH_ref)) if jobs[name][0][i] != VH_ref[i]]
    print(f"{name}: {len(d)} VH mutations at {d}")