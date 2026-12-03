#!/usr/bin/env python3
"""Prepare label-free inputs: mutation list (IDs only) and PDB structure for scoring.

Reads ONLY non-label columns from the pinned AbAgym CSV and writes a scoring
manifest containing no experimental score columns. The label-bearing CSV is
never opened by downstream scoring scripts.
"""
import csv
import json
import hashlib
import os
import sys
from datetime import datetime, timezone

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
SRC = os.path.join(ROOT, "src/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z/inputs")
CSV = os.path.join(SRC, "AbAgym_data_full_interface.csv")
OUT = os.path.join(SRC, "scoring_panel.json")
LABEL_FIELDS = {"DMS_score", "MinMax_normalized_DMS_score", "Rank_quartile_normalized_DMS_score"}

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    with open(CSV, newline="") as fh:
        reader = csv.DictReader(fh)
        assert not (set(reader.fieldnames) & LABEL_FIELDS) == set(), "label columns expected in source but ignored here"
        rows = [r for r in reader if r["DMS_name"] == "EGFR_2013_Cetuximab" and r["chain"] in ("H", "L")]
    panel = []
    for r in rows:
        panel.append({
            "mut_name": r["mut_name"],
            "chain": r["chain"],
            "site": int(r["site"]),
            "wildtype": r["wildtype"],
            "mutation": r["mutation"],
        })
    assert len(panel) == 659, f"expected 659, got {len(panel)}"
    assert len({r["mut_name"] for r in panel}) == 659
    # Confirm no experimental label field leaked into the scoring panel
    assert not any(k in LABEL_FIELDS for r in panel for k in r)
    out = {
        "prepared_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "source_csv": os.path.relpath(CSV, ROOT),
        "source_csv_sha256": sha256(CSV),
        "selection": "DMS_name == EGFR_2013_Cetuximab and chain in {H,L}",
        "n_variants": len(panel),
        "n_unique_mut_names": len({r["mut_name"] for r in panel}),
        "labels_excluded": sorted(LABEL_FIELDS),
        "panel": panel,
    }
    with open(OUT, "w") as fh:
        json.dump(out, fh, indent=2)
    print(json.dumps({"output": OUT, "sha256": sha256(OUT), "n_variants": len(panel),
                      "chains": sorted({r["chain"] for r in panel}),
                      "sites": len({(r["chain"], r["site"]) for r in panel})}))

if __name__ == "__main__":
    main()
