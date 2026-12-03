from collections import OrderedDict
import json

def parse_pdb_seq(path):
    chains = OrderedDict()
    with open(path) as f:
        for line in f:
            if line.startswith("ATOM") and line[12:16].strip() == "CA":
                chain = line[21]
                resnum = int(line[22:26])
                resname = line[17:20].strip()
                if chain not in chains:
                    chains[chain] = {}
                if resnum not in chains[chain]:
                    chains[chain][resnum] = resname
    return chains

three2one = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}

for pdb in ["scfv.pdb", "pdl1.pdb"]:
    path = f"/home/boltzmann10/.sci/cache/scratch/germinal_repo/pdbs/{pdb}"
    chains = parse_pdb_seq(path)
    print(f"=== {pdb} ===")
    for ch, res in chains.items():
        nums = sorted(res)
        seq = "".join(three2one[res[n]] for n in nums)
        print(f"chain {ch}: {len(nums)} residues, {nums[0]}-{nums[-1]}")
        print(seq)
