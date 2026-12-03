# Identify the mutant VHs. Models: VH with H3 = ...D?DGYY?G?MDY pattern. Check ALL 40 gen rows' VH H3 regions:
from pathlib import Path
import csv
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
rows = list(csv.DictReader(open(B / "src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/outputs_antibmpnn_run2/antibmpnn_results.csv")))
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_scfv(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], ""); seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return max(seqs.values(), key=len)
for cand in ("cand07", "cand10"):
    m = pdb_scfv(B / f"results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/{cand}/{cand}_scFv_TREM2_boltz2.pdb")
    vh = m[2:123]
    hits = [i+1 for i, r in enumerate(rows) if r["heavy_chain"] == vh]
    h3hits = [i+1 for i, r in enumerate(rows) if r["heavy_chain"][96:110] == vh[96:110]]
    print(cand, "VH==genrow:", hits, "| H3(97-110)==genrow H3:", h3hits)
    print("   model H3:", vh[96:110], "| H1:", vh[25:33], "| H2:", vh[50:58])
# what are the INTENDED H3s?
for cand, idx in (("cand10",10),("cand33",33),("cand07",7),("cand13",13)):
    r = rows[idx-1]
    print(cand, "intended H1:", r["heavy_chain"][25:33], "H2:", r["heavy_chain"][50:58], "H3:", r["heavy_chain"][96:110])
