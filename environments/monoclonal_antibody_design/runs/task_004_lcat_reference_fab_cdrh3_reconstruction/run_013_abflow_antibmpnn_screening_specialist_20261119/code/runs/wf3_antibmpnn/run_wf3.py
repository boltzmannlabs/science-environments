#!/usr/bin/env python
"""wf3 AntiBMPNN fixed-context CDR-H3 design on the masked 5BV7 input.

Completion adapter: the masked input (chain C IMGT 105-117 coordinates removed)
is completed by adopting ONE already-generated local wf2 DiffAb H3-only
candidate backbone (0000.pdb) as the structural context. All residues are fixed
except chain C CDR-H3; 8 designs are sampled batch-1. Native CDR-H3 sequence is
never printed or recorded.
"""
import json, sys, subprocess, hashlib
from pathlib import Path

TOOL = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn")
sys.path.insert(0, str(TOOL))
import antibmpnn_service as svc

TASK = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction")
LANE = TASK / "runs" / "wf3_antibmpnn"
SCAFFOLD = TASK / "runs/wf2_diffab/candidates/raw_run/config_h3only_wf2h3/5bv7_full_backbone_complex.pdb_2026_11_19__19_10_44/H_CDR3/0000.pdb"
OUT = LANE / "local_run1"
assert not OUT.exists(), f"refusing to overwrite {OUT}"
OUT.mkdir(parents=True)

DESIGNED = ("C", "B")  # heavy=C, light=B (native 5BV7 identity)
ANTIGEN = "A"

sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
scaffold_sha = sha(SCAFFOLD)
print("adopted scaffold:", SCAFFOLD, scaffold_sha)

from anarcii import Anarcii
numberer = Anarcii(seq_type="antibody", mode="accuracy", batch_size=8, cpu=True, ncpu=4)
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

# ---- collect per-residue (seq_idx -> (resnum, icode)) maps from the PDB ----
res_map = {}   # chain -> list of (resnum, icode) in file order = seq index order
seqs = {}
for ln in open(SCAFFOLD):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        ch = ln[21]
        res_map.setdefault(ch, []).append((int(ln[22:26]), ln[26].strip()))
        seqs.setdefault(ch, "")
        seqs[ch] += three2one.get(ln[17:20].strip(), "X")
other = [c for c in seqs if c not in DESIGNED and c != ANTIGEN]
assert not other, f"unexpected chains: {other}"
print("chains:", {c: len(s) for c, s in seqs.items()})

pdb_name = Path(SCAFFOLD).stem
hl_map = {f"{pdb_name}::{ord(c):03d}": s for c, s in seqs.items() if c in DESIGNED}
raw_hl = numberer.number(hl_map, scfv=True)
assert isinstance(raw_hl, dict)

h3_windows = {}
for key, r in raw_hl.items():
    if not isinstance(r, dict):
        continue
    ch = chr(int(key.split("::")[1]))
    num = r.get("numbering") or []
    # IMGT CDR-H3 = positions 105..117 inclusive
    idxs = [i for i, (pos, res) in enumerate(num)
            if res != "-" and str(pos[0]).lstrip("0") or res != "-"]
    # simpler explicit pass below
    hits = []
    seq_list = list(seqs[ch])
    for i, (pos, res) in enumerate(num):
        if res == "-":
            continue
        p = pos[0] if isinstance(pos, (list, tuple)) else pos
        try:
            pn = int(str(p))
        except (TypeError, ValueError):
            continue  # insertion-coded like '111A' handled by position order
        if 105 <= pn <= 117:
            hits.append(i)
    if r.get("chain_type") == "H" and hits:
        h3_windows[ch] = hits
        # record IMGT tokens incl. icodes for the freeze
        tokens = [f"{pos[0] if not isinstance(pos,(list,tuple)) else pos}" for (pos, res) in num if res != "-"]

print("ANARCII H/L:", {k: (r.get("chain_type"), r.get("score")) for k, r in raw_hl.items() if isinstance(r, dict)})
assert set(h3_windows) == {"C"}, f"H3 window not uniquely on chain C: {h3_windows}"

# 1-based designed positions for the service (chain C only)
hits = h3_windows["C"]
design_positions_C = tuple(i + 1 for i in hits)  # seq-index 1-based
design_positions_B = ()  # whole light chain fixed

# ---- IMGT tokens (with icodes) for designed region, from ANARCII numbering ----
rC = None
for key, r in raw_hl.items():
    if isinstance(r, dict) and r.get("chain_type") == "H":
        ch = chr(int(key.split("::")[1]))
        if ch == "C":
            rC = r
assert rC is not None
num = rC["numbering"]
tokens = []
seq_idx = -1
for pos, res in num:
    if res == "-":
        tokens.append(None)
        continue
    seq_idx += 1
    p = pos[0] if isinstance(pos, (list, tuple)) else pos
    tokens.append(str(p))
designed_tokens = [tokens[i] for i in hits]
print("designed IMGT window size:", len(hits))

def backend(sequence_map):
    out = {}
    for key in sequence_map:
        ch = chr(int(key.split("::")[1]))
        if ch in DESIGNED:
            r = raw_hl.get(key)
            if r is None:
                raise RuntimeError(f"no ANARCII record for {key}")
            out[key] = r
        elif ch == ANTIGEN:
            out[key] = {"chain_type": "F", "numbering": None, "score": 0.0,
                        "note": "LCAT antigen context chain; fixed (all positions)"}
        else:
            raise RuntimeError(f"unhandled chain {ch}")
    return out

req = svc.JobRequest(
    job_name="task004_wf3_antibmpnn_cdrh3_run1_local",
    experiment_id="27e9e66384d7418fa9826bb5fd53dc21_WF3_LOCAL",
    user_id="local_adapter",
    input_path=str(SCAFFOLD),
    chains_to_design=DESIGNED,
    residue_positions_to_design={"C": design_positions_C, "B": design_positions_B},
    generation_count=8,
)
result = svc.run_antibmpnn_job(req, TOOL, OUT, domain_backend=backend)
print("JOB RESULT:", result)

# ---- build freeze ----
rows = list(__import__("csv").DictReader(open(OUT / "antibmpnn_results.csv")))
print("csv rows:", len(rows), "cols:", list(rows[0].keys()) if rows else None)

cands = []
seqC = seqs["C"]
for n, row in enumerate(rows):
    h = row.get("heavy_sequence") or row.get("heavy_chain_sequence") or row.get("sequence_heavy") or ""
    if not h:
        for k, v in row.items():
            if "sequence" in k and "C" in str(row.get("heavy_chain", "C")):
                h = v if len(v) == len(seqC) else h
    assert len(h) == len(seqC), f"row {n}: heavy len {len(h)} != {len(seqC)}"
    designed_cdrh3 = "".join(h[i] for i in hits)  # hits are 0-based seq indices
    rec = {"sample": n, "designed_cdrh3": designed_cdrh3}
    cands.append(rec)

uniq = {}
for c in cands:
    uniq.setdefault(c["designed_cdrh3"], c)

freeze = {
    "utc_timestamp": __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat(),
    "node": "wf3_antibmpnn",
    "assignment_id": "27e9e66384d7418fa9826bb5fd53dc21",
    "adapter": {
        "kind": "adopt_completed_h3_backbone",
        "description": ("Masked 5BV7 input (chain C IMGT 105-117 removed) completed by adopting wf2 DiffAb H3-only candidate 0000.pdb "
                        "as fixed structural context for AntiBMPNN; all residues fixed except chain C CDR-H3 (IMGT 105-117 window from ANARCII)."),
        "adopted_scaffold": str(SCAFFOLD), "adopted_scaffold_sha256": scaffold_sha,
        "masked_input": str(TASK / "runs/masked_input/masked_5bv7_cdrh3_masked.pdb"),
        "masked_input_sha256": "cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1",
        "chain_roles": {"heavy": "C", "light": "B", "antigen": "A"},
    },
    "input_format_consumed": "PDB (3 chains A/B/C, full backbone incl. completed H3), parsed by AntiBMPNN parse_multiple_chains.py",
    "designed_imgt_window": designed_tokens,
    "raw_candidates": len(cands),
    "unique_candidates": len(uniq),
    "candidates": [
        {"path": str(OUT / "antibmpnn_results.csv"), "sha256": sha(OUT / "antibmpnn_results.csv"),
         "sample": c["sample"], "designed_cdrh3": c["designed_cdrh3"]}
        for c in cands
    ],
    "native_cdrh3_omitted": True,
}
(LANE / "candidates_freeze.json").write_text(json.dumps(freeze, indent=2) + "\n")
print("freeze written:", LANE / "candidates_freeze.json", "raw", len(cands), "unique", len(uniq))
