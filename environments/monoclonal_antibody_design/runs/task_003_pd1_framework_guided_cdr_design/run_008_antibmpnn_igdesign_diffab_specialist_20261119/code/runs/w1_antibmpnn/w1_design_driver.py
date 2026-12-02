#!/usr/bin/env python
"""W1.prep + W1.design driver — local AntiBMPNN fixed-backbone CDR redesign on stage-0 complex.

Adapts the proven task009 v3 adapter pattern (S6) to task_003:
  - input: runs/stage0/stage0_complex.pdb (chains H/L/A, sequential numbering)
  - designable: CDR-H3 99-107, CDR-L3 89-98 ONLY (1-based, submitted-PDB numbering)
  - antigen chain A injected as fixed-context chain_type F (PD-1 IgV-like trips
    'Expected exactly one heavy/VHH domain' otherwise — T2/R5)
  - service-fixed: model antibmpnn_020, T=0.1, noise=0, seed=37; 32 generations
Pre-inference domain asserts; unique empty output dir; no rmtree.
"""
import json, sys
from pathlib import Path

TASK = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design")
TOOL = Path("/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn")
sys.path.insert(0, str(TOOL))
import antibmpnn_service as svc
from anarcii import Anarcii

INPUT = str(TASK / "runs/stage0/stage0_complex.pdb")
OUT = TASK / "runs/W1_antibmpnn/antibmpnn_local_run1"

DESIGNED = ("H", "L")
ANTIGEN = "A"  # PD-1 ECD context chain, explicitly known
H3 = tuple(range(99, 108))   # 99-107 inclusive
L3 = tuple(range(89, 99))    # 89-98 inclusive

numberer = Anarcii(seq_type="antibody", mode="accuracy", batch_size=8, cpu=True, ncpu=4)

def key_chain(key: str) -> str:
    return chr(int(key.split("::")[1]))

three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

# ---- pre-inference verification (no model call yet) ----
seqs = {}
for ln in open(INPUT):
    if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
        seqs.setdefault(ln[21], "")
        seqs[ln[21]] += three2one.get(ln[17:20].strip(), "X")
pdb_name = Path(INPUT).stem
hl_map = {f"{pdb_name}::{ord(c):03d}": s for c, s in seqs.items() if c in DESIGNED}
other = [c for c in seqs if c not in DESIGNED and c != ANTIGEN]
assert not other, f"unexpected chains present: {other}"
print("pre-check chains:", {c: len(s) for c, s in seqs.items()}, flush=True)

# cross-check sequences against stage-0 manifest (framework/CDR source of truth)
man = json.load(open(TASK / "runs/stage0/inputs/stage0_input_manifest.json"))
assert seqs["H"] == man["construct"]["VH"]["sequence"], "H sequence drift vs manifest"
assert seqs["L"] == man["construct"]["VL"]["sequence"], "L sequence drift vs manifest"
assert seqs["A"] == man["construct"]["PD1"]["sequence"], "A sequence drift vs manifest"
print("pre-check: H/L/A sequences byte-match stage-0 manifest", flush=True)

raw_hl = numberer.number(hl_map, scfv=True)
if not isinstance(raw_hl, dict):
    raise RuntimeError(f"unexpected ANARCII bulk return type {type(raw_hl)}")
n_h = sum(1 for r in raw_hl.values() if isinstance(r, dict) and str(r.get("chain_type")) == "H")
n_l = sum(1 for r in raw_hl.values() if isinstance(r, dict) and str(r.get("chain_type")) in ("K", "L"))
assert n_h == 1, f"expected exactly 1 heavy domain, got {n_h}"
assert n_l <= 1, f"expected at most 1 light domain, got {n_l}"
print(f"pre-check PASS: {n_h} heavy + {n_l} light; antigen chain A -> fixed context F", flush=True)

def backend(sequence_map):
    out = {}
    for key in sequence_map:
        ch = key_chain(key)
        if ch in DESIGNED:
            r = raw_hl.get(key)
            if r is None:
                raise RuntimeError(f"no ANARCII record for designed chain key {key}")
            out[key] = r
        elif ch == ANTIGEN:
            out[key] = {"chain_type": "F", "numbering": None, "score": 0.0,
                        "note": "PD-1 antigen context chain; fixed (all positions); IgV-like V-set ectodomain is not an antibody domain"}
        else:
            raise RuntimeError(f"unhandled chain {ch} in {key}; refusing to mark unknown chains as F")
    return out

req = svc.JobRequest(
    job_name="task003_pd1_antibmpnn_cdrh3l3_run1_local",
    experiment_id="ea7051fa97d04c84a86c4308c2341abb_W1_LOCAL",
    user_id="local_adapter",
    input_path=INPUT,
    chains_to_design=DESIGNED,
    residue_positions_to_design={"H": H3, "L": L3},
    generation_count=32,
)
result = svc.run_antibmpnn_job(req, TOOL, OUT, domain_backend=backend)
print("JOB RESULT:", result, flush=True)
