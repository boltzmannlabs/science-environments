import json, glob
from pathlib import Path
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_seqs(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], "")
            seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return seqs
P = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_boltz2_payloads.json"))
import csv
rows = list(csv.DictReader(open(B / "src/task_009_trem2_scfv_design/run_001_antibmpnn_matched/outputs_antibmpnn_run2/antibmpnn_results.csv")))
LINK = "GGGGSGGGGSGGGGS"; SM = "SM"
allscfv = {SM + r["heavy_chain"] + LINK + r["light_chain"]: i+1 for i, r in enumerate(rows)}
# saved structures
print("== saved run_001 structures ==")
for p in sorted((B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched").rglob("*.pdb")):
    seqs = pdb_seqs(p)
    scfv = max(seqs.values(), key=len)
    m = allscfv.get(scfv)
    print(p.name, "| scFv matches gen row:", m, "| chains:", {c: len(s) for c, s in seqs.items()})
