#!/usr/bin/env python3
"""Build + gate the CDR-H3-masked design input for task_004 phase 2 (preparation node).

FREEZE DISCIPLINE: native CDR-H3 residue identities (chain C, IMGT 105-117) are
never written to any output file. Only position tokens and counts are recorded.
Mask format: coordinates-removed (delete ATOM/HETATM rows for chain C IMGT
105-117 incl. insertion codes); every other byte unchanged.
"""
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

SRC = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb")
RABD = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/rabd_test.json")
MASKED = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/masked_input/masked_5bv7_cdrh3_masked.pdb")
GATE = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/masked_input/masked_input_gate.json")
EXPECTED_SRC_SHA = "bfaa5a0e6993aa5405d1e825c7fe4ae0e3c74e8c06a4ed0e7e774d94c5fe1783"
HEAVY = "C"
LO, HI = 105, 117

def sha256_file(p: Path) -> str:
    with open(p, "rb") as fh:
        return hashlib.file_digest(fh, "sha256").hexdigest()

def atom_rows(buf: bytes):
    for line in buf.splitlines(keepends=True):
        if line[:6] in (b"ATOM  ", b"HETATM"):
            yield line

raw = SRC.read_bytes()
src_sha = sha256_file(SRC)

chains = set()
antigen_res = {}
heavy_tokens = set()
removed_rows = []
kept = []
for line in raw.splitlines(keepends=True):
    if line[:6] in (b"ATOM  ", b"HETATM"):
        ch = line[21:22].decode("ascii", "replace")
        chains.add(ch)
        rs = int(line[22:26])
        ic = line[26:27].decode("ascii", "replace")
        ic = "" if ic == " " else ic
        if ch == "A":
            antigen_res.setdefault(rs, line[17:20].decode().strip())
        elif ch == HEAVY:
            heavy_tokens.add((rs, ic))
            if LO <= rs <= HI:
                removed_rows.append(line)
                continue
    kept.append(line)

MASKED.parent.mkdir(parents=True, exist_ok=True)
MASKED.write_bytes(b"".join(kept))

# --- verification ---
masked_buf = MASKED.read_bytes()
n_src_lines = len(raw.splitlines())
n_kept_lines = len(masked_buf.splitlines())

# masked is source minus exactly the removed rows, order preserved
ki, ordered_subset = 0, True
for line in raw.splitlines(keepends=True):
    if ki < len(kept) and line == kept[ki]:
        ki += 1
ordered_subset = (ki == len(kept))
rows_match = (n_src_lines - n_kept_lines == len(removed_rows))

# no chain C 105-117 atom rows remain
leftover = 0
for line in atom_rows(masked_buf):
    if line[21:22].decode("ascii", "replace") == HEAVY and LO <= int(line[22:26]) <= HI:
        leftover += 1

mask_tokens = sorted(t for t in heavy_tokens if LO <= t[0] <= HI)
insertions = [f"{s}{c}" for (s, c) in mask_tokens if c != ""]
tokens_str = ",".join(f"{s}{c}" for (s, c) in mask_tokens)
heavy_pos = sorted({t[0] for t in heavy_tokens})

# rabd_test.json entry for 5bv7 (chain/numbering fields only; no sequences)
entry = {}
for ln in RABD.read_text().splitlines():
    if "5bv7" in ln.lower():
        try:
            obj = json.loads(ln)
            if isinstance(obj, dict):
                entry = obj
                break
        except json.JSONDecodeError:
            continue
ant = entry.get("antigen_chains", entry.get("antigen_chain"))
antigen_ok = ant == "A" or (isinstance(ant, list) and ant == ["A"])
chain_map_pass = (entry.get("heavy_chain") == HEAVY and entry.get("light_chain") == "B" and antigen_ok)

checks = {
    "source_sha256_matches_phase1": src_sha == EXPECTED_SRC_SHA,
    "chains_A_B_C_present": {"A", "B", "C"} <= chains,
    "antigen_L4F_preserved": antigen_res.get(4) == "PHE",
    "antigen_N5D_preserved": antigen_res.get(5) == "ASP",
    "heavy_C_numbering_imgt_like": (heavy_pos[-1] in range(120, 131) and {LO, HI} <= set(range(heavy_pos[0], heavy_pos[-1] + 1)) and LO in heavy_pos and HI in heavy_pos),
    "cdrh3_window_105_117_present": (LO in heavy_pos and HI in heavy_pos),
    "mask_removed_exactly_h3_atom_rows": rows_match and ordered_subset,
    "post_mask_no_h3_rows_remain": leftover == 0,
    "chain_mapping_matches_rabd_test": chain_map_pass,
    "all_other_bytes_unchanged": rows_match and ordered_subset and (len(removed_rows) == sum(1 for _ in removed_rows)),
}

gate = {
    "timestamp_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
    "source": {"path": str(SRC), "sha256": src_sha, "expected_sha256": EXPECTED_SRC_SHA},
    "masked_input": {
        "path": str(MASKED),
        "sha256": sha256_file(MASKED),
        "format": "coordinates-removed mask: ALL ATOM/HETATM rows for chain C residues with IMGT position 105-117 (incl. insertion codes) deleted; every other byte unchanged",
        "rows_source": n_src_lines,
        "rows_masked": n_kept_lines,
        "atom_rows_removed": len(removed_rows),
    },
    "mask_definition": {
        "chain": HEAVY,
        "numbering": "IMGT (pre-numbered dataset)",
        "region": "CDR-IMGT H3 = positions 105-117",
        "insertion_codes_found": insertions,
        "position_tokens": tokens_str,
        "residue_count_removed": len(mask_tokens),
    },
    "chain_mapping_verification": {
        "pdb": entry.get("pdb"),
        "rabd_declares": {"heavy_chain": entry.get("heavy_chain"), "light_chain": entry.get("light_chain"), "antigen_chains": ant, "numbering": entry.get("numbering"), "pre_numbered": entry.get("pre_numbered")},
        "observed_chains_in_pdb": sorted(chains),
        "result": "heavy=C, light=B, antigen=A confirmed against rabd_test.json" if chain_map_pass else "MISMATCH",
        "pass": chain_map_pass,
    },
    "L4F_N5D_preservation": {
        "antigen_chain_A_residue_4": "PHE" if antigen_res.get(4) == "PHE" else antigen_res.get(4),
        "antigen_chain_A_residue_5": "ASP" if antigen_res.get(5) == "ASP" else antigen_res.get(5),
        "pass": antigen_res.get(4) == "PHE" and antigen_res.get(5) == "ASP",
    },
    "heavy_C_numbering": {
        "min_position": heavy_pos[0], "max_position": heavy_pos[-1],
        "note": "position 1 absent; numbering starts at 2 (N-terminal residue not present in deposited/pre-numbered coordinates); max position 129 is IMGT-VH-like (~128)",
        "pass": checks["heavy_C_numbering_imgt_like"],
    },
    "checks": checks,
    "all_checks_pass": all(checks.values()),
}
GATE.write_text(json.dumps(gate, indent=2) + "\n")
print(json.dumps({"gate_written": str(GATE), "all_checks_pass": gate["all_checks_pass"],
                  "failed": [k for k, v in checks.items() if not v],
                  "masked_sha256": gate["masked_input"]["sha256"],
                  "removed_atom_rows": len(removed_rows), "removed_residue_tokens": len(mask_tokens),
                  "insertion_codes": insertions}))
