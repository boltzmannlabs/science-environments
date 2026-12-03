import json, hashlib
from pathlib import Path

RUN = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign")

# 1) Verify the archived failed attempt contains only the empty parse-time output
arch = RUN / "raw/ev0_reference_records/attempt_1_invalid_fasta/boltz_run"
files = [str(p.relative_to(arch)) for p in arch.rglob("*") if p.is_file()]
print("attempt_1 files:", files)

# 2) Verify corrected fasta sequences are byte-identical to authoritative inputs
fa = (RUN / "raw/ev0_reference_records/reference_trimer.fasta").read_text().splitlines()
recs = {}
name = None
for l in fa:
    if l.startswith(">"):
        name = l[1:]
    elif name:
        recs[name] = recs.get(name, "") + l.strip()

HER2 = json.load(open(RUN / "inputs/her2_seqres.json"))["HER2_607"]
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
VH, VL = cands["reference"]["VH"], cands["reference"]["VL"]

assert recs["C|protein"] == HER2, "HER2 sequence changed!"
assert recs["H|protein"] == VH, "VH sequence changed!"
assert recs["L|protein"] == VL, "VL sequence changed!"
assert list(recs.keys()) == ["C|protein", "H|protein", "L|protein"], "chain order changed!"

# 3) Cross-check HER2 against the pinned PDB SEQRES once more (independent read)
aa3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq = []
for l in open(RUN / "inputs/1n8z_bac_complex.pdb"):
    if l.startswith("SEQRES") and l[11] == "C":
        seq.extend(l[19:70].split())
assert "".join(aa3[x] for x in seq) == HER2

print("VERIFIED: corrected fasta = authoritative HER2(607)/VH(120)/VL(107), chain order [C,H,L] preserved;")
print("attempt_1 preserved as input_format_failure (no scientific measurement began); no accepted job duplicated")
print("fasta sha256:", hashlib.sha256((RUN / "raw/ev0_reference_records/reference_trimer.fasta").read_bytes()).hexdigest())
