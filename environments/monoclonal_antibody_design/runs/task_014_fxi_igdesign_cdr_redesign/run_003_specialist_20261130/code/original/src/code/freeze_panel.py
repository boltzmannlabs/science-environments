#!/usr/bin/env python3
"""PH_PANEL: freeze common panel (<=24 distinct variants + native) from ALT_A and ALT_B."""
import csv, json, hashlib
from pathlib import Path

N = Path(__file__).resolve().parents[2]
REF_VH = "EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
NATIVE = {"hcdr1": "GFTFSQYG", "hcdr2": "IGPSGGST", "hcdr3": "TRGGPYYYYGMDV"}
POS = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 109)}


def splice(edits):
    v = list(REF_VH)
    for c, s in edits.items():
        a, b = POS[c]
        v[a:b] = list(s)
    return "".join(v)


def main():
    sel = json.loads((N / "results/armA_selection.json").read_text())
    panel = [{"candidate_id": "phase_native", "arm": "native_control", "scope": "native",
              "vh": REF_VH, "vl": REF_VL, "cdrs": NATIVE, "n_substitutions": 0,
              "selection_basis": "native baseline, not eligible as designed winner",
              "sequence_hash": hashlib.sha256((REF_VH + "|" + REF_VL).encode()).hexdigest()[:16]}]
    seen = {REF_VH}
    # Arm A: 24 selected by blind loss/rowID (12 per stratum), dedupe globally
    for x in sel["selected"]:
        if len(panel) - 1 >= 24:
            break
        if x["vh"] in seen:
            continue
        seen.add(x["vh"])
        panel.append({"candidate_id": f"altA_{x['scope']}_r{x['row_id']:03d}", "arm": "ALT_A_RESELECT",
                      "scope": x["scope"], "vh": x["vh"], "vl": REF_VL, "cdrs": x["edits"],
                      "n_substitutions": sum(a != b for c in x["edits"] for a, b in zip(x["edits"][c], NATIVE[c])),
                      "selection_basis": "min summed independent CDR CE, deterministic row-ID tie-break; evaluator-only AAR",
                      "sequence_hash": x["seq_hash"]})
    # Arm B: parent-aware optimization arm, distinct from existing pool
    rows = list(csv.DictReader(open(N / "results/raw/armB_samples.csv")))
    bsel = []
    for i, r in enumerate(rows):
        edits = {"hcdr3": r["hcdr3"]}
        vh = splice(edits)
        if vh in seen or vh == REF_VH:
            continue
        loss = float(r.get("ce_loss_independent_hcdr3", 0))
        ham = sum(a != b for a, b in zip(r["hcdr3"], NATIVE["hcdr3"]))
        bsel.append((ham, loss, i, edits, vh))
    bsel.sort(key=lambda x: (x[0], x[1], x[2]))  # explicit parent-aware conservative tie-break
    n_taken = 0
    for ham, loss, i, edits, vh in bsel:
        if len(panel) - 1 >= 24:
            break
        seen.add(vh)
        panel.append({"candidate_id": f"altB_hcdr3_r{i:03d}", "arm": "ALT_B_PARENTAWARE",
                      "scope": "hcdr3", "vh": vh, "vl": REF_VL, "cdrs": edits,
                      "n_substitutions": ham, "selection_basis": "PARENT-AWARE OPTIMIZATION: lower parent Hamming tie-break (known-parent objective; NOT blind reconstruction)",
                      "sequence_hash": hashlib.sha256((vh + "|" + REF_VL).encode()).hexdigest()[:16],
                      "ce_loss": loss})
        n_taken += 1
    out = {"phase": "alternatives_20261128T170632Z", "panel_ceiling": 24,
           "n_distinct": len(panel) - 1, "n_with_native": len(panel),
           "counts": {"armA_draws": len(sel["selected"]), "armA_selected": len(sel["selected"]),
                      "armB_draws": len(rows), "armB_selected": n_taken,
                      "eligible": len(panel) - 1, "structurally_evaluated": len(panel)},
           "panel": panel}
    (N / "results/panel_phase.json").write_text(json.dumps(out, indent=2))
    print("panel", out["n_distinct"], "distinct +native; armB", n_taken)


if __name__ == "__main__":
    main()
