#!/usr/bin/env python
"""wf3 AntiBMPNN fixed-context CDR-H3 design (run2: IMGT-icode renumber adapter).

Masked 5BV7 input (chain C IMGT 105-117 removed) is completed by adopting the
wf2 DiffAb H3-only candidate 0000.pdb backbone. IMGT insertion codes (52A,
82A-C, 100A-I, 95A) arrive as unsupported ['-'] residues in the AntiBMPNN
parser, so an adapter renumbers every chain sequentially 1..N (file order,
same atoms) before inference; the seq-index -> original IMGT token map is
retained. All residues fixed except chain C CDR-H3; 8 samples, batch-1.
"""
import json, csv, hashlib, datetime
from pathlib import Path
import sys

TOOL = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn")
sys.path.insert(0, str(TOOL))
import antibmpnn_service as svc
from anarcii import Anarcii

TASK = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction")
LANE = TASK / "runs" / "wf3_antibmpnn"
SCAFFOLD = TASK / "runs/wf2_diffab/candidates/raw_run/config_h3only_wf2h3/5bv7_full_backbone_complex.pdb_2026_11_19__19_10_44/H_CDR3/0000.pdb"
ADAPTED = LANE / "scaffold_seqnumbered_0000.pdb"
OUT = LANE / "local_run2"
CANDDIR = LANE / "candidates"
assert not OUT.exists(), f"refusing to overwrite {OUT}"
OUT.mkdir(parents=True)
CANDDIR.mkdir(exist_ok=True)

DESIGNED = ("C", "B")
ANTIGEN = "A"
sha = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
scaffold_sha = sha(SCAFFOLD)
print("adopted scaffold:", SCAFFOLD, scaffold_sha)

# ---- adapter: sequential renumbering, preserving atoms/order; map retained ----
three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
lines = open(SCAFFOLD).read().splitlines(keepends=True)
counters, seen = {}, {}
index_token = {}  # (chain, seq_idx0) -> original resnum+icode string
seqs = {}
out_lines = []
for ln in lines:
    if ln.startswith("ATOM"):
        ch = ln[21]
        key = ln[21:27]
        if key not in seen:
            counters[ch] = counters.get(ch, 0) + 1
            seen[key] = counters[ch]
            index_token[(ch, counters[ch] - 1)] = ln[22:27].strip()
            seqs.setdefault(ch, "")
            seqs[ch] += three2one.get(ln[17:20].strip(), "X")
        new = ln[:22] + f"{seen[key]:4d}" + " " + ln[27:]
        out_lines.append(new)
    else:
        out_lines.append(ln)
ADAPTED.write_text("".join(out_lines))
adapted_sha = sha(ADAPTED)
print("adapter written:", ADAPTED, adapted_sha)

other = [c for c in seqs if c not in DESIGNED and c != ANTIGEN]
assert not other, f"unexpected chains: {other}"
print("chains:", {c: len(s) for c, s in seqs.items()})

numberer = Anarcii(seq_type="antibody", mode="accuracy", batch_size=8, cpu=True, ncpu=4)
pdb_name = Path(ADAPTED).stem
hl_map = {f"{pdb_name}::{ord(c):03d}": s for c, s in seqs.items() if c in DESIGNED}
raw_hl = numberer.number(hl_map, scfv=True)
assert isinstance(raw_hl, dict)

h3_hits, tokens_C = None, []
for key, r in raw_hl.items():
    if not (isinstance(r, dict) and r.get("chain_type") == "H"):
        continue
    ch = chr(int(key.split("::")[1]))
    if ch != "C":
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
assert h3_hits, "no IMGT 105-117 window found on chain C"
print("ANARCII H/L:", {k: (r.get("chain_type"), r.get("score")) for k, r in raw_hl.items() if isinstance(r, dict)})
print("designed window size:", len(h3_hits))
design_positions_C = tuple(i + 1 for i in h3_hits)

# original IMGT tokens (resnum+icode from scaffold) for the designed window
orig_tokens = [index_token[("C", i)] for i in h3_hits]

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
    job_name="task004_wf3_antibmpnn_cdrh3_run2_local",
    experiment_id="27e9e66384d7418fa9826bb5fd53dc21_WF3_LOCAL",
    user_id="local_adapter",
    input_path=str(ADAPTED),
    chains_to_design=DESIGNED,
    residue_positions_to_design={"C": design_positions_C, "B": ()},
    generation_count=8,
)
result = svc.run_antibmpnn_job(req, TOOL, OUT, domain_backend=backend)
print("JOB RESULT:", result)

# ---- extract candidates, write per-candidate FASTA, freeze ----
rows = list(csv.DictReader(open(OUT / "antibmpnn_results.csv")))
print("csv rows:", len(rows), "cols:", list(rows[0].keys()))
hcol = next(c for c in rows[0] if "sequence" in c.lower() and ("heavy" in c.lower() or c.lower().startswith("cdr") is False and rows[0][c] and len(rows[0][c]) == len(seqs["C"])))
seqC = seqs["C"]
cands = []
for n, row in enumerate(rows):
    h = row[hcol]
    assert len(h) == len(seqC), f"row {n}: heavy len {len(h)} != {len(seqC)}"
    designed_cdrh3 = "".join(h[i] for i in h3_hits)
    fa = CANDDIR / f"wf3_cand_{n:02d}.fa"
    fa.write_text(f">task004_wf3_cand_{n:02d} heavy=C light=B antigen=A fixed-context\n{h}\n")
    cands.append({"sample": n, "path": str(fa), "sha256": sha(fa), "designed_cdrh3": designed_cdrh3})
uniq = {c["designed_cdrh3"]: c for c in cands}

freeze = {
    "utc_timestamp": datetime.datetime.now(datetime.timezone.utc).isoformat(),
    "node": "wf3_antibmpnn",
    "assignment_id": "27e9e66384d7418fa9826bb5fd53dc21",
    "adapter": {
        "kind": "adopt_completed_h3_backbone + sequential_renumber",
        "description": ("Masked 5BV7 (chain C IMGT 105-117 coordinates removed) completed by adopting wf2 DiffAb H3-only "
                        "candidate 0000.pdb as AntiBMPNN structural context; IMGT insertion codes renumbered sequentially "
                        "(same atoms/order) to avoid parser '-' residues; all residues fixed except chain C CDR-H3."),
        "adopted_scaffold": str(SCAFFOLD), "adopted_scaffold_sha256": scaffold_sha,
        "adapted_input": str(ADAPTED), "adapted_input_sha256": adapted_sha,
        "masked_input": str(TASK / "runs/masked_input/masked_5bv7_cdrh3_masked.pdb"),
        "masked_input_sha256": "cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1",
        "chain_roles": {"heavy": "C", "light": "B", "antigen": "A"},
    },
    "input_format_consumed": "PDB (3 chains A/B/C, full backbone incl. completed H3, sequentially renumbered), parsed by AntiBMPNN parse_multiple_chains.py",
    "run_output": {"dir": str(OUT), "csv": str(OUT / "antibmpnn_results.csv"), "csv_sha256": sha(OUT / "antibmpnn_results.csv")},
    "designed_window_seq_indices_1based": list(design_positions_C),
    "designed_imgt_tokens_anarcii": tokens_C,
    "designed_imgt_tokens_scaffold_numbering": orig_tokens,
    "raw_candidates": len(cands),
    "unique_candidates": len(uniq),
    "candidates": cands,
    "native_cdrh3_omitted": True,
    "model": "antibmpnn_020 (service fixed), temp 0.1, seed 37, batch 1 loop, 8 samples",
}
(LANE / "candidates_freeze.json").write_text(json.dumps(freeze, indent=2) + "\n")
print("freeze written:", LANE / "candidates_freeze.json", "raw", len(cands), "unique", len(uniq))
