import json

# ground truth from the PDB SEQRES (authoritative)
three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
ROOT = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign"
seqres = {}
for line in open(f"{ROOT}/inputs/6hhc_seqres.pdb"):
    if line.startswith('SEQRES'):
        seqres.setdefault(line[11], []).extend(line[19:].split())
VL_true = ''.join(three[r] for r in seqres['A'])
VH_true = ''.join(three[r] for r in seqres['B'])
FXI_true = ''.join(three[r] for r in seqres['C'])

# cross-check against the payload files
D = "/home/boltzmann10/.sci/cache/scratch/fxi_complex_payloads"
jobs = json.load(open(f"{ROOT}/bench_run/complex_jobs.json"))
ok = True
for name, seqs in jobs.items():
    assert seqs[1] == VL_true, f"{name}: payload VL != PDB VL"
    assert seqs[2] == FXI_true, f"{name}: payload FXI != PDB FXI"
    if name == "reference":
        assert seqs[0] == VH_true
print("all payload files match PDB ground truth (VL/FXI/reference-VH)")
print("VL FYPREAK region:", VL_true[160:185])
print("FXI region 175-200:", FXI_true[175:200])