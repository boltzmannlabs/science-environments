#!/usr/bin/env python3
"""EV.report builder: metrics.json, designed_sequences.fasta, benchmark_comparison.csv.
Report.md written separately (ev_report_md.py)."""
import csv, json, os, datetime

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design"
OUT = os.path.join(BASE, "runs", "EVAL")
RUNS = os.path.join(BASE, "runs")

manifest = {r["candidate_id"]: r for r in json.load(open(os.path.join(OUT, "ev_manifest.json")))["records"]}
gs = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_gateseq.csv")))}
ifc = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}
sm = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}
sl = list(csv.DictReader(open(os.path.join(RUNS, "shortlist.csv"))))
shortlist_ids = {r["candidate_id"] for r in sl}

# ---------- designed_sequences.fasta: ALL 82 unique candidates ----------
n_written = 0
with open(os.path.join(RUNS, "designed_sequences.fasta"), "w") as f:
    for cid, rec in manifest.items():
        if cid.startswith("comparator"):
            continue
        f.write(f">{cid}|VH|{rec['workflow']}\n{rec['vh']}\n")
        f.write(f">{cid}|VL|{rec['workflow']}\n{rec['vl']}\n")
        n_written += 1

# ---------- metrics.json ----------
metrics = {
    "task": "task_003_pd1_framework_guided_cdr_design",
    "generated_utc": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "evaluation": {
        "protocol": "Protenix 2.0.0 local (env protenix_fresh), weights protenix_base_default_v1.0.0, "
                    "seeds 101/102/103 x 5 samples, stage-0 paired/unpaired MSA with query-row replacement, "
                    "identical construct (VH,VL,PD-1 25-150) chain order for all records incl. comparators",
        "selection_rule_frozen": json.load(open(os.path.join(OUT, "ev_summary.json")))["frozen_selection_rule"],
        "selection_freeze_timestamp": json.load(open(os.path.join(OUT, "ev_summary.json")))["selection_freeze_timestamp"],
        "cap_pool": {"total": 48, "candidates": 46, "comparators": 2},
        "candidates_generated_total": 82,
        "gate_failures_5": json.load(open(os.path.join(OUT, "ev_eval_pool.json")))["failed_ids"],
        "not_in_cap_pool": "see ev_gateseq.csv fail_reasons=cap_dropped rows",
    },
    "provenance": {
        "protenix_scores": "runs/EVAL/ev_protenix_scores.csv",
        "interface": "runs/EVAL/ev_iface.csv",
        "seqmetrics": "runs/EVAL/ev_seqmetrics.csv",
        "boltz2": "runs/EVAL/ev_boltz2_summary.json",
        "raw_poses": "runs/EVAL/protenix/<id>/prot_out/ (15 poses each)",
        "manifest": "runs/EVAL/ev_manifest.json",
        "gateseq": "runs/EVAL/ev_gateseq.csv",
    },
    "candidates": [],
    "comparators": [],
    "shortlist": [r["candidate_id"] for r in sl],
    "concordance": json.load(open(os.path.join(OUT, "ev_boltz2_summary.json")))["concordance"],
}

for cid, rec in manifest.items():
    entry = {"candidate_id": cid, "workflow": rec["workflow"], "label": rec["label"],
             "in_cap_pool": cid in ifc}
    g = gs.get(cid)
    if g:
        entry["cdr_h3_kabat"] = g["h3_seq"]; entry["cdr_l3_kabat"] = g["l3_seq"]
        entry["n_liability_flags"] = int(g["n_liability_flags"])
    if cid in ifc:
        r = ifc[cid]
        entry.update({
            "protenix_best_iptm": float(r["best_iptm"]),
            "protenix_best_plddt": float(r["best_plddt"]),
            "cdr_h3l3_plddt_best_pose": float(r["cdr_h3l3_plddt"]),
            "epitope_overlap_fraction_26res": float(r["epitope_overlap_fraction"]),
            "contacts_ca_lt6_pairs": int(r["contacts_ca_lt6_pairs"]),
            "paratope_n": int(r["paratope_n"]),
            "ag_rmsd_max_vs_best_pose_A": float(r["ag_rmsd_max_vs_best"]),
            "glycan_proximal_sites": r["glycan_proximal_sites"],
        })
        srow = next((x for x in sl if x["candidate_id"] == cid), None)
        if srow:
            entry["boltz2_iptm"] = float(srow["boltz2_iptm"])
            entry["boltz2_ab_ag_pair_iptm"] = float(srow["boltz2_ab_ag_pair_iptm"])
        else:
            entry["boltz2"] = "not_run (shortlist-only scope per frozen plan)"
        if cid in sm:
            entry["h3_editdist_h965"] = int(sm[cid]["h3_editdist_h965"])
            entry["h3_editdist_d12"] = int(sm[cid]["h3_editdist_d12"])
            entry["fr_identity_pct_h965"] = float(sm[cid]["fr_identity_pct_h965"])
            entry["fr_identity_pct_d12"] = float(sm[cid]["fr_identity_pct_d12"])
            entry["near_duplicate"] = sm[cid]["near_duplicate"] == "true"
    else:
        entry["status"] = "gate_failed (see ev_eval_pool.json failed_ids) or cap_dropped; no structure prediction"
    (metrics["comparators"] if cid.startswith("comparator") else metrics["candidates"]).append(entry)

for comp in ("comparator_H965", "comparator_D12"):
    e = next(x for x in metrics["comparators"] if x["candidate_id"] == comp)
    if comp == "comparator_H965":
        e["published_KD_nM"] = 81.6
        e["published_KD_source"] = "sources/41467_2025_67361 MOESM1 (Supp Table 6) + main text, verbatim-verified in evidence_review F2"
    e["boltz2_iptm"] = json.load(open(os.path.join(OUT, "ev_boltz2_summary.json")))["comparators"][comp]["iptm"]
    e["boltz2_note"] = "comparator scored under identical boltz2 protocol"

metrics["missing_evidence"] = {
    "binding_affinity": "no measured KD for any candidate; computational ipTM only",
    "experimental_validation": "none; all metrics are model-derived",
    "boltz2_non_shortlist": "not computed by design (frozen scope: shortlist+comparators)",
}

json.dump(metrics, open(os.path.join(RUNS, "metrics.json"), "w"), indent=1)

# ---------- benchmark_comparison.csv ----------
# Separate labelled records: per-candidate rows NEVER carry panel aggregates.
hdr = ["record_type", "candidate_id", "workflow", "metric", "value", "unit_or_scale",
       "source_or_tool", "comparability_note"]
rows = []
for cid, e in [(c["candidate_id"], c) for c in metrics["candidates"]]:
    if "protenix_best_iptm" in e:
        rows.append(["candidate_individual", cid, e["workflow"], "protenix_best_ipTM",
                     e["protenix_best_iptm"], "0-1 (higher better)", "Protenix 2.0.0 local, this run",
                     "screening metric within this campaign; not comparable to published panel metrics"])
        rows.append(["candidate_individual", cid, e["workflow"], "epitope_overlap_fraction",
                     e["epitope_overlap_fraction_26res"], "0-1 vs 26-res 4ZQK mask",
                     "Protenix best pose, CA<10A", "campaign-internal competition-hypothesis support"])
for comp, e in ((c["candidate_id"], c) for c in metrics["comparators"]):
    rows.append(["comparator", comp, "comparator", "protenix_best_ipTM",
                 e["protenix_best_iptm"], "0-1", "Protenix 2.0.0 local, this run",
                 "matched-conditions comparator anchor"])
rows.append(["comparator", "comparator_H965", "comparator", "published_KD",
             81.6, "nM", "41467_2025_67361 (Supp Table 6, verbatim)",
             "experimental literature value for the comparator; NOT measured for any candidate here"])
rows.append(["panel_aggregate", "PD1_Ab_screening_panel", "-", "AUROC", 0.76, "0-1",
             "published panel (745-panel pairing per dossier C6 caveat)", "panel-level aggregate; never assignable to any single candidate"])
rows.append(["panel_aggregate", "PD1_Ab_enrichment_panel", "-", "EF1%", 7.41, "enrichment factor top-1%",
             "published panel; 2/7 positives", "panel-level aggregate"])
rows.append(["panel_aggregate", "PD1_Ab_binding_panel", "-", "AUC", 0.95, "0-1",
             "published panel", "panel-level aggregate"])
rows.append(["panel_aggregate", "PD1_CDR_design_panel", "-", "AAR", 0.317, "fraction",
             "published CDR-design benchmark", "panel-level aggregate; different population from this campaign"])
with open(os.path.join(RUNS, "benchmark_comparison.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(hdr); w.writerows(rows)

print(f"metrics.json: {len(metrics['candidates'])} candidates, {len(metrics['comparators'])} comparators")
print(f"designed_sequences.fasta: {n_written} candidates (VH+VL each)")
print(f"benchmark_comparison.csv: {len(rows)} rows "
      f"(candidate {sum(1 for r in rows if r[0]=='candidate_individual')}, "
      f"comparator {sum(1 for r in rows if r[0]=='comparator')}, "
      f"panel_aggregate {sum(1 for r in rows if r[0]=='panel_aggregate')})")
