#!/usr/bin/env python
"""wf3 post-run: extract candidates from local_run2 CSV, write FASTAs, freeze. Run3 = extraction only (inference already complete in run2)."""
import json, csv, hashlib, datetime
from pathlib import Path
import sys

TOOL = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn")
sys.path.insert(0, str(TOOL))

TASK = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction")
LANE = TASK / "runs" / "wf3_antibmpnn"
SCAFFOLD = TASK / "runs/wf2_diffab/candidates/raw_run/config_h3only_wf2h3/5bv7_full_backbone_complex.pdb_2026_11_19__19_10_44/H_CDR3/0000.pdb"
ADAPTED = LANE / "scaffold_seqnumbered_0000.pdb"
OUT = LANE / "local_run2"
CANDDIR = LANE / "candidates"
CANDDIR.mkdir(exist_ok=True)
DESIGNED = ("C", "B")
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()

# rebuild seq-index maps from adapted file exactly as v2 did
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seen, counters, index_token, seqs = {}, {}, {}, {}
for ln in open(SCAFFOLD):
    if ln.startswith("ATOM"):
        ch = ln[21]
        key = ln[21:27]
        if key not in seen:
            counters[ch] = counters.get(ch, 0) + 1
            seen[key] = counters[ch]
            index_token[(ch, counters[ch] - 1)] = ln[22:27].strip()
            seqs.setdefault(ch, "")
            seqs[ch] += three2one.get(ln[17:20].strip(), "X")
seqC = seqs["C"]

from anarcii import Anarcii
numberer = Anarcii(seq_type="antibody", mode="accuracy", batch_size=8, cpu=True, ncpu=4)
pdb_name = ADAPTED.stem
hl_map = {f"{pdb_name}::{ord(c):03d}": s for c, s in seqs.items() if c in DESIGNED}
raw_hl = numberer.number(hl_map, scfv=True)
h3_hits, tokens_C = None, []
for key, r in raw_hl.items():
    if not (isinstance(r, dict) and r.get("chain_type") == "H"):
        continue
    if chr(int(key.split("::")[1])) != "C":
        continue
    num = r["numbering"]
    hits, tokens = [], []
    seq_idx = -1
    for pos, res in num:
        if res == "-":
            continue
        seq_idx += 1
        tokens.append(str(pos))
        p = pos[0] if isinstance(pos, (list, tuple)) else pos
        try:
            pn = int(str(p))
        except (TypeError, ValueError):
            continue
        if 105 <= pn <= 117:
            hits.append(seq_idx)
    h3_hits, tokens_C = hits, tokens
assert h3_hits, "no IMGT 105-117 window"
design_positions_C = tuple(i + 1 for i in h3_hits)
orig_tokens = [index_token[("C", i)] for i in h3_hits]

rows = list(csv.DictReader(open(OUT / "antibmpnn_results.csv")))
assert len(rows) == 8 and all(len(r["heavy_chain"]) == len(seqC) for r in rows)
cands = []
for n, row in enumerate(rows):
    h = row["heavy_chain"]
    designed_cdrh3 = "".join(h[i] for i in h3_hits)
    fa = CANDDIR / f"wf3_cand_{n:02d}.fa"
    fa.write_text(f">task004_wf3_cand_{n:02d} heavy=C light=B antigen=A fixed-context\n{h}\n")
    cands.append({"sample": n, "path": str(fa), "sha256": sha(fa),
                  "heavy_sequence_sha256": hashlib.sha256(h.encode()).hexdigest(),
                  "designed_cdrh3": designed_cdrh3})
uniq = {}
for c in cands:
    uniq.setdefault(c["designed_cdrh3"], c)

freeze = {
    "utc_timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "node": "wf3_antibmpnn",
    "assignment_id": "27e9e66384d7418fa9826bb5fd53dc21",
    "adapter": {
        "kind": "adopt_completed_h3_backbone + sequential_renumber",
        "description": ("Masked 5BV7 (chain C IMGT 105-117 coordinates removed) completed by adopting wf2 DiffAb H3-only "
                        "candidate 0000.pdb as AntiBMPNN structural context; IMGT insertion codes (52A, 82A-C, 100A-I, 95A) "
                        "renumbered sequentially (same atoms/order) so the parser sees no '-' residues; all residues fixed "
                        "except chain C CDR-H3 window (ANARCII IMGT 105-117, 19 residues incl. insertion-coded positions)."),
        "adopted_scaffold": str(SCAFFOLD), "adopted_scaffold_sha256": sha(SCAFFOLD),
        "adapted_input": str(ADAPTED), "adapted_input_sha256": sha(ADAPTED),
        "masked_input": str(TASK / "runs/masked_input/masked_5bv7_cdrh3_masked.pdb"),
        "masked_input_sha256": "cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1",
        "chain_roles": {"heavy": "C", "light": "B", "antigen": "A"},
    },
    "input_format_consumed": "PDB (3 chains A/B/C, full backbone incl. completed H3, sequentially renumbered), parsed by AntiBMPNN parse_multiple_chains.py",
    "run_output": {"dir": str(OUT), "csv": str(OUT / "antibmpnn_results.csv"),
                   "csv_sha256": sha(OUT / "antibmpnn_results.csv"),
                   "manifest": str(OUT / "run_manifest.json"), "sequence_count": 8, "pdb_count": 1},
    "designed_window_seq_indices_1based": list(design_positions_C),
    "designed_imgt_tokens_anarcii": tokens_C,
    "designed_imgt_tokens_scaffold_numbering": orig_tokens,
    "raw_candidates": len(cands),
    "unique_candidates": len(uniq),
    "candidates": cands,
    "native_cdrh3_omitted": True,
    "model": "antibmpnn_020 (service fixed), sampling_temp 0.1, backbone_noise 0.0, seed 37, batch 1 (service exact_batch_size), 8 samples",
    "inference_log": str(LANE / "wf3_run2.log"),
}
(LANE / "candidates_freeze.json").write_text(json.dumps(freeze, indent=2) + "\n")
print("freeze:", LANE / "candidates_freeze.json", "raw", len(cands), "unique", len(uniq))
print("designed window tokens (scaffold numbering):", orig_tokens)
