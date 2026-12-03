#!/usr/bin/env python
"""E2b Branch C: assemble the honest antibody_design_bundle (5 exact files).

No interaction-improvement claims: the structure-prediction positive control
failed (retention 0.00), and both experimental-structure scorers lack weights.
Outputs are sequence screens (PolyXpert + liability motifs) as screens only.
"""
import csv, hashlib, json, os

TASK = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization"
RUN = os.path.join(TASK, "execution/run_001")
EVAL = os.path.join(RUN, "evaluation")
BUNDLE = os.path.join(TASK, "her2_results")
os.makedirs(BUNDLE, exist_ok=True)

SCORE_REASON = ("not scored under a validated local protocol "
                "(structure-prediction positive control failed; GearBind/DeepRank-AB weights unavailable)")


def sha256_str(s):
    return hashlib.sha256(s.encode()).hexdigest()


def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_reference():
    seqs, name = {}, None
    for line in open(os.path.join(RUN, "w1_generation/reference_trastuzumab.fasta")):
        line = line.strip()
        if line.startswith(">"):
            name = line[1:].split("|")[0]
        elif name:
            seqs[name] = seqs.get(name, "") + line
    return {"VH": seqs["task001_reference_VH"], "VL": seqs["task001_reference_VL"]}


def main():
    ref = load_reference()
    w1 = json.load(open(os.path.join(RUN, "w1_generation/w1_candidates_metadata.json")))
    lad = json.load(open(os.path.join(RUN, "ladder/ladder_candidates_metadata.json")))
    screens = json.load(open(os.path.join(EVAL, "seq_screens/seq_screens.json")))
    pilot = json.load(open(os.path.join(EVAL, "logs/pilot_report.json")))
    scr = {r["candidate_id"]: r for r in screens["rows"]}
    ref_row = scr["reference_trastuzumab"]

    # ---------- designed_sequences.fasta ----------
    with open(os.path.join(BUNDLE, "designed_sequences.fasta"), "w") as f:
        def rec(cid, lane, vh, vl, note):
            vh_h, vl_h = sha256_str(vh), sha256_str(vl)
            f.write(f">{cid} |lane={lane} |VH_len={len(vh)} |VL_len={len(vl)} "
                    f"|VH_sha256={vh_h} |VL_sha256={vl_h} |note={note}\n")
            for seq in (vh, vl):
                for i in range(0, len(seq), 60):
                    f.write(seq[i:i + 60] + "\n")
        rec("reference_trastuzumab", "reference", ref["VH"], ref["VL"],
            "unmodified trastuzumab VH/VL (1N8Z chains B/A); included as scored reference control")
        for m in w1:
            note = "CDR-multi-position redesign (AntiBMPNN, fixed 1N8Z backbone); " + SCORE_REASON
            rec(m["candidate_id"], "W1", m["VH"], m["VL"], note)
        for m in lad:
            note = f"point-mutation ladder ({m['n_mutations']} mutation(s): {','.join(m['mutations'])}); " + SCORE_REASON
            rec(m["candidate_id"], "W2-ladder", m["VH"], m["VL"], note)

    # ---------- metrics.json ----------
    cand_rows = []
    for m in w1 + lad:
        cid = m["candidate_id"]
        r = scr[cid]
        cand_rows.append({
            "candidate_id": cid,
            "lane": r["lane"],
            "n_mutations": m.get("n_mutations"),
            "mutations": m.get("mutations"),
            "cdrs_touched": m.get("cdrs_touched"),
            "generator_score": m.get("generator_score"),
            "VH_sha256": r["VH_sha256"], "VL_sha256": r["VL_sha256"],
            "sequence_sha256": r["sequence_sha256"],
            "interaction_score": "unavailable",
            "interaction_score_units": None,
            "interaction_score_direction": None,
            "interaction_score_reason": SCORE_REASON,
            "screens": {
                "polyxpert_polyreactive_prob": {
                    "VH": r["polyxpert"]["VH"]["polyreactive_prob"],
                    "VL": r["polyxpert"]["VL"]["polyreactive_prob"],
                    "paired_mean": round((r["polyxpert"]["VH"]["polyreactive_prob"] +
                                          r["polyxpert"]["VL"]["polyreactive_prob"]) / 2, 4),
                    "units": "probability [0,1]", "direction": "lower = better (screen)"},
                "liabilities": r["liabilities"],
                "liability_units": "sequence-level motif counts (screen; not accessibility-based)",
            },
            "eligible_for_interaction_ranking": False,
            "exclusion_reason": ("W1: not rankable on the experimental backbone (multi-position redesign requires "
                                 "structure prediction; positive control failed)" if r["lane"] == "W1"
                                 else "ladder: no validated local scorer available (GearBind/DeepRank-AB weights missing)"),
        })
    metrics = {
        "task_id": "task_001_her2_trastuzumab_interaction_optimization",
        "bundle_stage": "E2b Branch C (honest no-claim bundle)",
        "subagent_run": "sa-0-6cce83a1",
        "parent_coordinator": "monoclonal-antibody-design (sa-0-46756490)",
        "design_objective": ("improve predicted trastuzumab-HER2 interaction while retaining domain-IV epitope, "
                             "VH/VL pairing, disulfides and structural quality"),
        "outcome": "NO VALIDATED INTERACTION SCORES; bundle delivered without interaction-improvement claims",
        "computational_only_disclaimer": ("All results are computational. No candidate was experimentally tested. "
                                          "Sequence screens are not affinity, specificity, or developability measurements."),
        "counts": {
            "designed_candidates": 88, "w1": 8, "w2_ladder": 80, "reference": 1,
            "eligible_for_interaction_ranking": 0,
            "screened_polyxpert_liability": 89,
        },
        "reference": {
            "candidate_id": "reference_trastuzumab",
            "VH": ref["VH"], "VL": ref["VL"],
            "VH_sha256": ref_row["VH_sha256"], "VL_sha256": ref_row["VL_sha256"],
            "sequence_sha256": ref_row["sequence_sha256"],
            "interaction_score": "unavailable", "interaction_score_reason": SCORE_REASON,
            "screens": {"polyxpert_polyreactive_prob": {
                "VH": ref_row["polyxpert"]["VH"]["polyreactive_prob"],
                "VL": ref_row["polyxpert"]["VL"]["polyreactive_prob"],
                "paired_mean": round((ref_row["polyxpert"]["VH"]["polyreactive_prob"] +
                                      ref_row["polyxpert"]["VL"]["polyreactive_prob"]) / 2, 4),
                "units": "probability [0,1]", "direction": "lower = better (screen)"}},
        },
        "generation_funnel": json.load(open(os.path.join(RUN, "E1_summary.json")))["funnel"],
        "positive_control_failure": {
            "gate": "P2 (frozen coordinator decision)",
            "criterion": "reference complex recovers >=90% of deposited <5 A epitope set (domain IV 557-605)",
            "result": "retention 0.00; predicted contacts on domains I-III (deposited 21-531); ipTM 0.289-0.315",
            "verdict": "FAIL",
            "effect": "no-MSA Protenix structure-prediction lane rejected for ranking; Prodigy-only ranking on "
                      "wrong-pose complexes rejected by coordinator (scores a different interface)",
            "pilot_numbers": {cid: {
                "prodigy_dg_kcal_mol": r["prodigy"]["prodigy_dg_kcal_mol"],
                "epitope_retention_5A": r["epitope_retention_5A"],
                "interface_clash_pairs_lt_2.2A": r["interface_clash_pairs_lt_2.2A"],
                "iptm": r["summary_confidence"]["iptm"],
                "cdr_local_plddt_mean": r["cdr_local_plddt_mean"],
            } for cid, r in pilot["runs"].items()},
            "pilot_report": os.path.join(EVAL, "logs/pilot_report.json"),
        },
        "branch_decisions": {
            "branch_a": json.load(open(os.path.join(EVAL, "branch_a_decision.json"))),
            "branch_b": json.load(open(os.path.join(EVAL, "branch_b_decision.json"))),
        },
        "unresolved_evidence": [
            "GearBind weights (gearbind0-4.pth) missing from host; env additionally ABI-broken (numpy2/torch1.x)",
            "DeepRank-AB editable install points to deleted source tree; no pretrained weights on host",
            "Boltzmann Stability-Binding DDG lane: blocked - no tool-bridge worker / frozen execution contract this session (E2 record)",
            "Protenix ESM checkpoint (protenix_mini_esm_v0.5.0.pt) absent; both local checkpoints are non-ESM builds",
            "Published-endpoint (Ab-SELDON FINAL_*) sequence collision check not computable: published sequences not on disk",
            "W1 funnel: 292/300 raw designs rejected solely by the zero-new-Cys gate (new Cys at H103)",
            "PolyXpert VL probability for the REFERENCE is 0.9977 (label polyreactive) - screen calibration on this "
            "format is unvalidated; treat all polyreactivity values as uncalibrated screens",
        ],
        "provenance": {
            "prepared_complex": {"path": "research/sources/S1_complex_hl_a_seqres.pdb",
                                 "sha256": sha256_file(os.path.join(TASK, "research/sources/S1_complex_hl_a_seqres.pdb"))},
            "w1_fasta": {"path": "execution/run_001/w1_generation/w1_candidates.fasta",
                         "sha256": sha256_file(os.path.join(RUN, "w1_generation/w1_candidates.fasta"))},
            "ladder_fasta": {"path": "execution/run_001/ladder/ladder_candidates.fasta",
                             "sha256": sha256_file(os.path.join(RUN, "ladder/ladder_candidates.fasta"))},
            "seq_screens": {"path": "execution/run_001/evaluation/seq_screens/seq_screens.json",
                            "sha256": sha256_file(os.path.join(EVAL, "seq_screens/seq_screens.json"))},
            "pilot_report": {"path": "execution/run_001/evaluation/logs/pilot_report.json",
                             "sha256": sha256_file(os.path.join(EVAL, "logs/pilot_report.json"))},
            "pilot_raw_prodigy": sorted(os.path.basename(p) for p in os.listdir(os.path.join(EVAL, "raw"))
                                         if p.startswith("pilot_") and p.endswith("_prodigy.txt")),
            "epitope_reference": {"path": "dossier/derived/1n8z_analysis.json",
                                  "sha256": sha256_file(os.path.join(TASK, "dossier/derived/1n8z_analysis.json"))},
        },
        "candidates": cand_rows,
    }
    with open(os.path.join(BUNDLE, "metrics.json"), "w") as f:
        json.dump(metrics, f, indent=1)

    # ---------- shortlist.csv ----------
    with open(os.path.join(BUNDLE, "shortlist.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["rank", "candidate_id", "lane", "n_mutations", "mutations",
                    "interaction_score_delta_vs_reference", "units", "direction",
                    "exclusion_reason"])
        w.writerow(["", "reference_trastuzumab", "reference", 0, "", "unavailable", "", "",
                    "reference control; no validated scorer this run"])
        for m in w1 + lad:
            cid = m["candidate_id"]
            w.writerow(["", cid, m["lane"] if "lane" in m else ("W1" if cid.startswith("T001-W1") else "W2-ladder"),
                        m.get("n_mutations", ""), ",".join(m.get("mutations", [])),
                        "unavailable", "", "",
                        ("W1: not rankable on experimental backbone (structure-prediction positive control failed)"
                         if cid.startswith("T001-W1") else
                         "ladder: no validated local scorer (GearBind/DeepRank-AB weights missing)")])

    # ---------- benchmark_comparison.csv ----------
    with open(os.path.join(BUNDLE, "benchmark_comparison.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["metric", "published_value", "published_units", "new_run_value", "new_run_units",
                    "comparison_scope", "comparability_decision"])
        w.writerow(["interaction_score_REF15_final_best_diversity_run6", "-94.8663", "REU (Rosetta energy units)",
                    "not computed", "", "whole-structure Rosetta REF15 vs no validated local scorer",
                    "non-comparable (different scoring protocol); qualitative control only"])
        w.writerow(["interaction_score_REF15_final_best_random_run4", "-92.6947", "REU",
                    "not computed", "", "whole-structure Rosetta REF15 vs no validated local scorer",
                    "non-comparable (different scoring protocol); qualitative control only"])
        w.writerow(["interaction_score_REF15_initial_diversity_run6", "-49.6996", "REU",
                    "not computed", "", "initial-state REF15 baseline",
                    "non-comparable (different scoring protocol); qualitative control only"])
        w.writerow(["interaction_score_REF15_initial_random_run4", "-48.9576", "REU",
                    "not computed", "", "initial-state REF15 baseline",
                    "non-comparable (different scoring protocol); qualitative control only"])
        w.writerow(["interaction_score_pilot_prodigy_dg_reference", "n/a (not a published endpoint)",
                    "kcal/mol", "-20.2", "kcal/mol (Prodigy on no-MSA Protenix pose; FAILED positive control)",
                    "reference pose only; contacts domains I-III not domain IV",
                    "non-comparable and invalid (wrong-pose interface; positive control failed)"])

    print("bundle written to", BUNDLE)
    for fn in ("designed_sequences.fasta", "metrics.json", "shortlist.csv", "benchmark_comparison.csv"):
        print(" ", fn, sha256_file(os.path.join(BUNDLE, fn)))


if __name__ == "__main__":
    main()
