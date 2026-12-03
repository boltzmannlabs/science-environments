# The 4 models are TWO distinct sequences: {cand07,cand13} and {cand10,cand33}.
# Identify both against ALL known seq sources: 40 gen rows, igdesign payloads, all gate reports.
from pathlib import Path
import csv, json
B = Path("/home/boltzmann10/science-environments/environments/antibody_design")
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def pdb_scfv(p):
    seqs = {}
    for ln in open(p):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            seqs.setdefault(ln[21], ""); seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
    return max(seqs.values(), key=len)
LINK = "GGGGSGGGGSGGGGS"; SM = "SM"
m07 = pdb_scfv(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/cand07/cand07_scFv_TREM2_boltz2.pdb")
m10 = pdb_scfv(B / "results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/cand10/cand10_scFv_TREM2_boltz2.pdb")
# igdesign payloads (scratch)
try:
    IP = json.load(open("/home/boltzmann10/.sci/cache/scratch/task009_igdesign_payloads.json"))
    for k, v in (IP.items() if isinstance(IP, dict) else enumerate(IP)):
        seq = v[1] if isinstance(v, list) and len(v) > 1 else v
        if seq == m07: print("m07 == igdesign payload", k)
        if seq == m10: print("m10 == igdesign payload", k)
except Exception as e: print("igdesign payloads:", e)
# run_002 as-submitted docs? The excluded panel had ONE diff [56 S->G]. cand07/13 vs igdesign designed?
# Compare m07/m10 against igdesign gate report candidates
g2 = json.load(open(B / "src/task_009_trem2_scfv_design/run_002_igdesign_local/outputs/gate_report.json"))
for t in g2.get("top4", g2.get("top4_selection", [])) if isinstance(g2, dict) else []:
    pass
print("g2 keys:", list(g2.keys()) if isinstance(g2, dict) else type(g2))
# fallback: search entire repo for the two mutant sequences' VH segments
vh07, vh10 = m07[2:123], m10[2:123]
import subprocess
for tag, vh in (("m07", vh07), ("m10", vh10)):
    r = subprocess.run(["grep", "-rl", vh[:40], str(B)], capture_output=True, text=True)
    print(tag, "VH40 hits:", r.stdout.strip().splitlines()[:5] or "none")
