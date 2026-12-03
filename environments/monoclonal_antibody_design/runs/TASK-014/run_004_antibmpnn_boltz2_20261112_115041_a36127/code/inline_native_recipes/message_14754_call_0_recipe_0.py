import os, json, glob
DEST = "/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_014_fxi_igdesign_cdr_redesign/bench_run/complexes/reference"
for root, dirs, files in os.walk(DEST):
    for f in files:
        p = os.path.join(root, f)
        rel = os.path.relpath(p, DEST)
        if not any(s in rel for s in ("lightning_logs", "msa")):
            print(f"{rel} ({os.path.getsize(p)}B)")

three = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
print("\n=== chains per PDB ===")
for pdb in glob.glob(f"{DEST}/**/*.pdb", recursive=True):
    chains = {}
    for line in open(pdb):
        if line.startswith("ATOM") and line[12:16].strip() == "CA":
            chains.setdefault(line[21], 0)
            chains[line[21]] += 1
    print(os.path.relpath(pdb, DEST), chains)

print("\n=== confidence files ===")
for cf in glob.glob(f"{DEST}/**/confidence_*.json", recursive=True):
    c = json.load(open(cf))
    print(os.path.relpath(cf, DEST), {k: round(c[k], 4) for k in ("confidence_score", "ptm", "iptm", "complex_plddt")})