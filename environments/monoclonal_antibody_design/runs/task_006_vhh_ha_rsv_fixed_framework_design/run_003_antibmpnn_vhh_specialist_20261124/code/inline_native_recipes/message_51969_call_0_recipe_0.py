from Bio.PDB import PDBParser
p = PDBParser(QUIET=True)
s = p.get_structure("x", "/home/boltzmann10/APRIL_EXPERIMENTATION/april_pipeline/03_ppiflow_runs/smoke_nanobody_live/smoke_nanobody_live_0.pdb")
for ch in s[0]:
    residues = [r for r in ch if r.id[0]==" "]
    print("chain", ch.id, "n_res", len(residues), "range", residues[0].id[1], residues[-1].id[1])
# CDR positions from metrics csv: H1 [26-35], H2 [53-62], H3 [102-116]
chA = s[0]["A"]
def seqrange(a,b): return "".join(r.get_resname() for r in chA if a<=r.id[1]<=b)
print("26-35:", seqrange(26,35))
print("53-62:", seqrange(53,62))
print("102-116:", seqrange(102,116))
print("framework 1-10:", seqrange(1,10))
# atoms of a CDR residue
for r in chA:
    if r.id[1]==27:
        print("res27", r.get_resname(), [a.name for a in r])
        break
