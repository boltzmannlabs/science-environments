"""S8: assemble the antibody_design_bundle (her2_results/) from validated measurements only.

Outputs: designed_sequences.fasta, metrics.json, shortlist.csv, benchmark_comparison.csv, report.md
Row plan per WF-012 (R1-R4). Published REU never enters new-result fields; blanks never zeros.
"""
import csv, json, hashlib
from pathlib import Path

R = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution")
RUN = R / "run_002_igdesign_codesign"
OUT = RUN / "her2_results"
OUT.mkdir(parents=True, exist_ok=True)

m = json.load(open(RUN / "raw/metrics_confidence_energy.json"))
rg = json.load(open(RUN / "inputs/ranking_gate_result.json"))
cands = json.load(open(RUN / "inputs/candidates_verified.json"))
prep = json.load(open(RUN / "inputs/prep_manifest.json"))
RT = 0.0019872041; T = 298.15

by_id = {c["candidate_id"]: c for c in cands["candidates"]}
rank_of = {x["candidate_id"]: i for i, x in enumerate(rg["ranking"], 1)}
rank_map = rank_of

# ---- designed_sequences.fasta ----
with open(OUT / "designed_sequences.fasta", "w") as f:
    ref = cands["reference"]
    f.write(f">REFERENCE_trastuzumab_VH|{prep['namespace']}|unmodified_control\n{ref['VH']}\n>REFERENCE_trastuzumab_VL|{prep['namespace']}|unmodified_control\n{ref['VL']}\n")
    for cid, c in by_id.items():
        rank = rank_of.get(cid)
        tag = f"rank_{rank}" if rank else "excluded_clash_gate"
        f.write(f">{cid}_VH|{prep['namespace']}|{tag}|{c['pair_sha256'][:12]}\n{c['VH']}\n>{cid}_VL|{prep['namespace']}|{tag}|{c['pair_sha256'][:12]}\n{c['VL']}\n")

# ---- metrics.json ----
metrics = {
    "run_id": "run_002_igdesign_codesign", "task_id": "task_001_her2_trastuzumab_interaction_optimization",
    "workflow_id": "wf-a-igdesign-codesign", "namespace": prep["namespace"],
    "protocol": m["protocol"],
    "preparation_ids": {k: v["sha256"] for k, v in prep["frozen_inputs"].items()},
    "metric_definitions": {
        "prodigy_dG": "Prodigy predicted binding free energy kcal/mol on VH-HER2 / VL-HER2 extracted pair PDBs from the same Boltz2 trimer prediction; lower better; within-scorer deltas only",
        "pair_iptm": "Boltz2 pair_chains_iptm per chain pair (VH-HER2 = 1->0, VL-HER2 = 2->0, VH-VL = 1->2); 0-1; higher better",
        "trimer_iptm": "Boltz2 whole-trimer ipTM; 0-1",
        "cdr_plddt": "mean pLDDT over mask (a) positions per Fv chain; 0-1",
        "recall_A": "|predicted HER2 <5A contact set INTERSECT crystal 19-set| / 19",
        "metric_B_loops": "fraction of the 3 HER2 epitope loops retaining >=1 contact from their crystal-derived CDR positions (mask-restricted)",
        "metric_C_pairs": "fraction of the 47 crystal <5A antibody-HER2 contact pairs reproduced",
        "rmsd_D": "antibody CA RMSD (A) after superposing predicted HER2 on crystal HER2 (581 modelled residues)",
        "clashes": "antibody-HER2 heavy-atom pairs <2.2 A (non-bonded)",
        "derived_Kd_M": "exp(dG/RT), R=0.0019872041, T=298.15 K; DERIVED from Prodigy dG, inherits model error",
    },
    "reference": {
        "VH_sha256": hashlib.sha256(cands["reference"]["VH"].encode()).hexdigest(),
        "VL_sha256": hashlib.sha256(cands["reference"]["VL"].encode()).hexdigest(),
        **{k: m["records"]["REFERENCE"][k] for k in ("confidence", "cdr_plddt", "retention")},
        "clashes_lt2p2A": m["records"]["REFERENCE"]["clashes_lt2p2A"],
        "prodigy": {k: v for k, v in m["prodigy"]["REFERENCE"].items() if k != "pair_pdbs"},
        "derived_Kd_M": {"VH_HER2": round(2.718281828 ** (m["prodigy"]["REFERENCE"]["dG_VH_HER2"] / (RT * T)), 6),
                          "VL_HER2": round(2.718281828 ** (m["prodigy"]["REFERENCE"]["dG_VL_HER2"] / (RT * T)), 6)},
    },
    "candidates": {},
}
for cid in by_id:
    v = m["records"][cid]
    metrics["candidates"][cid] = {
        "pair_sha256": by_id[cid]["pair_sha256"],
        "n_mutations": by_id[cid]["n_mutations"], "mutations": by_id[cid]["mutations_deposited_namespace"],
        "cdrs": by_id[cid]["cdrs"], "igdesign_mean_ce_loss": by_id[cid]["mean_ce_loss"],
        **{k: v[k] for k in ("confidence", "cdr_plddt", "retention")},
        "clashes_lt2p2A": v["clashes_lt2p2A"],
        "prodigy": {k: vv for k, vv in m["prodigy"][cid].items() if k != "pair_pdbs"},
        "derived_Kd_M": {"VH_HER2": round(2.718281828 ** (m["prodigy"][cid]["dG_VH_HER2"] / (RT * T)), 6),
                          "VL_HER2": round(2.718281828 ** (m["prodigy"][cid]["dG_VL_HER2"] / (RT * T)), 6)},
        "deltas_vs_reference": {
            "mean_dG": rg["reference"]["mean_dG"] * -1 + 0,  # placeholder replaced below
        },
    }
for x in rg["ranking"]:
    metrics["candidates"][x["candidate_id"]]["deltas_vs_reference"] = {
        "mean_dG": x["delta_dG_vs_ref"], "mean_pair_iptm": x["delta_iptm_vs_ref"]}
for x in rg["gate_failed"]:
    cid = x["candidate_id"]
    dg = (m["prodigy"][cid]["dG_VH_HER2"] + m["prodigy"][cid]["dG_VL_HER2"]) / 2
    iptm = (m["records"][cid]["confidence"]["pair_iptm_VH_HER2"] + m["records"][cid]["confidence"]["pair_iptm_VL_HER2"]) / 2
    metrics["candidates"][cid]["deltas_vs_reference"] = {
        "mean_dG": round(dg - rg["reference"]["mean_dG"], 3), "mean_pair_iptm": round(iptm - rg["reference"]["mean_pair_iptm"], 4)}
json.dump(metrics, open(OUT / "metrics.json", "w"), indent=2)

# ---- shortlist.csv ----
cols = ["rank", "candidate_id", "n_mutations", "mean_prodigy_dG_kcal_mol", "mean_pair_iptm", "recall_A", "metric_B_loops",
        "metric_C_pairs", "clashes_lt2p2A", "delta_dG_vs_reference", "delta_iptm_vs_reference", "exclusion_reason"]
with open(OUT / "shortlist.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(cols)
    for i, x in enumerate(rg["ranking"], 1):
        w.writerow([i, x["candidate_id"], by_id[x["candidate_id"]]["n_mutations"], x["mean_dG"], x["mean_pair_iptm"],
                    x["recall_A"], x["B"], x["C"], x["clashes"], x["delta_dG_vs_ref"], x["delta_iptm_vs_ref"], ""])
    for x in rg["gate_failed"]:
        c = by_id[x["candidate_id"]]
        dg = (m["prodigy"][x["candidate_id"]]["dG_VH_HER2"] + m["prodigy"][x["candidate_id"]]["dG_VL_HER2"]) / 2
        w.writerow(["", x["candidate_id"], c["n_mutations"], round(dg, 3), x["mean_pair_iptm"],
                    x["recall_A"], x["B"], x["C"], x["clashes"], x["delta_dG_vs_ref"], x["delta_iptm_vs_ref"],
                    "gate_fail: clashes 4 > 3 (retention passed)"])

# ---- benchmark_comparison.csv (R1-R4) ----
with open(OUT / "benchmark_comparison.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["row_group", "record_id", "metric", "value", "unit", "direction", "tool", "construct_scope",
                "comparability", "provenance"])
    # R1: within-protocol matched local rows (reference + candidates)
    order = ["REFERENCE"] + [x["candidate_id"] for x in rg["ranking"]] + [x["candidate_id"] for x in rg["gate_failed"]]
    for cid in order:
        v = m["records"][cid]
        for label, val, unit, direction in (
            ("prodigy_dG_VH_HER2", m["prodigy"][cid]["dG_VH_HER2"], "kcal/mol", "lower_better"),
            ("prodigy_dG_VL_HER2", m["prodigy"][cid]["dG_VL_HER2"], "kcal/mol", "lower_better"),
            ("pair_iptm_VH_HER2", v["confidence"]["pair_iptm_VH_HER2"], "0-1", "higher_better"),
            ("pair_iptm_VL_HER2", v["confidence"]["pair_iptm_VL_HER2"], "0-1", "higher_better"),
            ("trimer_iptm", v["confidence"]["trimer_iptm"], "0-1", "higher_better"),
            ("cdr_plddt_VH", v["cdr_plddt"]["VH_mask_a"], "0-1", "higher_better"),
            ("cdr_plddt_VL", v["cdr_plddt"]["VL_mask_a"], "0-1", "higher_better"),
            ("recall_A", v["retention"]["recall_A"], "fraction", "higher_better"),
            ("metric_C_pairs", v["retention"]["metric_C_pairs"], "fraction", "higher_better"),
            ("clashes", v["clashes_lt2p2A"], "count", "lower_better")):
            w.writerow(["R1_comparable_matched_local", cid, label, val, unit, direction,
                        "local boltz2_conf trimer + Prodigy/boltz-metrics", "full ECD 607 (this run)",
                        "comparable-matched-local (same batch, same construct, same scorer)", "run_002_igdesign_codesign"])
    # R2: published REF15 rows (control-only; new-result fields empty)
    pub = json.load(open(RUN / "inputs/published_reference_values.json")) if (RUN / "inputs/published_reference_values.json").exists() else None
    R2 = [
        ["trastuzumab_initial_REF15_div6", "REF15", "-49.6996", "REU", "lower_better", "Rosetta REF15 (Ab-SELDON)", "1n8z-frk-reduced C486-607 122-aa crop (published)", "source-reported-control-only", "JCIM 2026 10.1021/acs.jcim.5c01924 + Zenodo 15803983 swap_001_diversityN.log"],
        ["trastuzumab_final_REF15_div6_best", "REF15", "-94.8663", "REU", "lower_better", "Rosetta REF15 (Ab-SELDON)", "1n8z-frk-reduced C486-607 122-aa crop (published)", "source-reported-control-only", "JCIM 2026 + Zenodo 15803983; endpoint FINAL_001_1n8z-frk-reduced_div6_000024.anarci"],
        ["trastuzumab_initial_REF15_ran4", "REF15", "-48.9576", "REU", "lower_better", "Rosetta REF15 (Ab-SELDON)", "1n8z-frk-reduced C486-607 122-aa crop (published)", "source-reported-control-only", "JCIM 2026 + Zenodo 15803983 swap_001_randomN.log"],
        ["trastuzumab_final_REF15_ran4_best", "REF15", "-92.6947", "REU", "lower_better", "Rosetta REF15 (Ab-SELDON)", "1n8z-frk-reduced C486-607 122-aa crop (published)", "source-reported-control-only", "JCIM 2026 + Zenodo 15803983; endpoint FINAL_001_1n8z-frk-reduced_ran4_000015.anarci"],
    ]
    for row in R2:
        w.writerow(["R2_published_control_only"] + row)
    # R3: non-comparable declarations
    w.writerow(["R3_non_comparable", "all_new_vs_published", "REF15_vs_prodigy_dG", "", "REU vs kcal/mol", "", "Rosetta REF15 vs Prodigy",
                "full ECD 607 (this run) vs 122-aa crop (published)", "non-comparable: different scores, structures, scoring conditions; published values never enter new-result fields",
                "benchmark reference.md evaluation-criteria rule"])
    # R4: historical context rows
    for row in [
        ["run_001_antibmpnn_matched", "REFERENCE", "prodigy_dG_VL_record", "-8.7", "kcal/mol", "lower_better", "platform Boltz2+Prodigy pair lane", "full ECD 607", "historical-context (own run ID, half-chain dimer records; no delta vs new run)", "run_001 evidence tree"],
        ["run_001_antibmpnn_matched", "T001-C006", "prodigy_dG_VH_record", "-11.4", "kcal/mol", "lower_better", "platform Boltz2+Prodigy pair lane", "full ECD 607", "historical-context (own run ID, half-chain dimer records)", "run_001 metrics.csv"],
    ]:
        w.writerow(["R4_historical_context"] + row)

print("bundle written to", OUT)
for p in sorted(OUT.iterdir()):
    print(" ", p.name, p.stat().st_size, "bytes")
