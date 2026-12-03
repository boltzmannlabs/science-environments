import os
os.makedirs("/home/boltzmann10/.sci/cache/scratch/task002_inputs", exist_ok=True)
IN = "/home/boltzmann10/.sci/cache/scratch/germinal_repo/pdbs"
OUT = "/home/boltzmann10/.sci/cache/scratch/task002_inputs"

three2one = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

def read_atoms(path):
    atoms = []
    with open(path) as f:
        for line in f:
            if line.startswith("ATOM"):
                atoms.append(line.rstrip("\n"))
    return atoms

# --- Split scfv.pdb into VH (1-120) and VL (136-242), drop linker (121-135) ---
scfv_atoms = read_atoms(f"{IN}/scfv.pdb")
def get_resnum(a): return int(a[22:26])
vh_atoms = [a for a in scfv_atoms if 1 <= get_resnum(a) <= 120]
vl_atoms = [a for a in scfv_atoms if 136 <= get_resnum(a) <= 242]
# Reassign VL residue numbers to 1..107 and chain to L; VH chain H
def rewrite(atoms, newchain, startnum):
    out = []
    for a in atoms:
        oldnum = get_resnum(a)
        newnum = oldnum - (startnum-1)
        # ATOM record: cols 21=chain, 22-26=resnum
        a2 = list(a)
        a2[21] = newchain
        a2[22:26] = f"{newnum:>4d}"
        out.append("".join(a2))
    return out
vh_out = rewrite(vh_atoms, "H", 1)
vl_out = rewrite(vl_atoms, "L", 136)
with open(f"{OUT}/framework_scfv_HL.pdb","w") as f:
    f.write("\n".join(vh_out+vl_out)+"\n")
# Also separate VH and VL PDBs
with open(f"{OUT}/framework_VH.pdb","w") as f: f.write("\n".join(vh_out)+"\n")
with open(f"{OUT}/framework_VL.pdb","w") as f: f.write("\n".join(vl_out)+"\n")

# --- Extract PD-L1 chain A standalone ---
pdl1_atoms = read_atoms(f"{IN}/pdl1.pdb")
pdl1A = [a for a in pdl1_atoms if a[21]=="A"]
with open(f"{OUT}/pdl1_vlike_A.pdb","w") as f: f.write("\n".join(pdl1A)+"\n")

# --- Sequences ---
def seq_of(atoms):
    seen={}
    for a in atoms:
        n=get_resnum(a)
        if n not in seen: seen[n]=a[17:20].strip()
    return "".join(three2one[seen[n]] for n in sorted(seen))
vh_seq = seq_of(vh_atoms); vl_seq = seq_of(vl_atoms); pdl1_seq = seq_of(pdl1A)
print("VH len", len(vh_seq)); print("VL len", len(vl_seq)); print("PDL1 len", len(pdl1_seq))
with open(f"{OUT}/sequences.txt","w") as f:
    f.write(f">VH\n{vh_seq}\n>VL\n{vl_seq}\n>PDL1_Vlike\n{pdl1_seq}\n")

# Verify hotspot identities in pdl1 numbering
for pos in [37,39,41,96,98]:
    print(f"PD-L1 pos {pos}: {pdl1_seq[pos-1]}")
# Linker check
full = "".join(three2one[a[17:20].strip()] for a in sorted(scfv_atoms, key=lambda x:get_resnum(x)) if get_resnum(a) in (121,122,123,124,125))
print("Linker (121-125):", full)
print("Files written to", OUT)
for fn in os.listdir(OUT): print(" -", fn, os.path.getsize(f"{OUT}/{fn}"))
