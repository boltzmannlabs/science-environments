#!/usr/bin/env python3
"""RUN-20261208-001 Stage 4: freeze -> rank -> benchmark join.

Inputs (frozen before any join):
  results/.../metrics.csv            (Boltz-2 interface/confidence, computed here)
  results/.../developability.csv     (Workflow 5 heuristics)
  results/.../candidates.csv         (construct registry incl. published values)
  benchmark/reference_data/published_metrics.csv (source observations)

Outputs:
  results/.../shortlist.csv          ranked, candidate-minus-control deltas, exclusions
  results/.../model_agreement.csv    cross-metric agreement table
  benchmark/evaluation/task_001_tnf_il23_tandem_vhh_design/RUN-20261208-001/
      benchmark_comparison.csv       provenance-separated comparison (tags)

Strict rules:
  - Published ΔGbind values NEVER copied into computed fields.
  - Comparability tags: MATCHED_PROTOCOL / RELATED_BASELINE / NOT_COMPARABLE.
  - Failed/unquantifiable pairs retained with explicit reason.
"""
import csv, json
from pathlib import Path

RUN = Path(__file__).resolve().parents[1]
ENV = RUN.parents[2]
RESULTS = ENV / "results" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261208-001"
EVAL = ENV / "benchmark" / "evaluation" / "task_001_tnf_il23_tandem_vhh_design" / "RUN-20261208-001"
EVAL.mkdir(parents=True, exist_ok=True)

CONTROL = "Bsn3-1"  # matched control for new designs (recalculated, identical protocol)

def read_csv(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))

def f(row, key, default=None):
    v = row.get(key, default)
    try:
        return float(v)
    except (TypeError, ValueError):
        return default

def main():
    metrics = {r["pair_id"]: r for r in read_csv(RESULTS / "metrics.csv")}
    dev = {r["construct"]: r for r in read_csv(RESULTS / "developability.csv")}
    cands = {r["candidate_id"]: r for r in read_csv(RESULTS / "candidates.csv")}
    pub = [r for r in read_csv(ENV / "benchmark" / "reference_data" / "published_metrics.csv")
           if r["task_id"] == "task_001_tnf_il23_tandem_vhh_design"]

    # ---- per-target computed summary for every construct -------------------
    per = {}  # (construct, target) -> row
    def norm_target(t):
        return "IL-23" if t in ("IL23", "IL-23") else t
    for pid, r in metrics.items():
        if r.get("status") != "ok":
            continue
        per[(r["construct"], norm_target(r["target"]))] = r

    rows = []
    for cid, c in cands.items():
        for target in ("TNF", "IL-23"):
            r = per.get((cid, target))
            base = {
                "construct": cid, "target": target,
                "lineage": c["lineage"], "domain_order": c["domain_order"],
                "linker_key": c.get("linker_key", c.get("linker", "")),
            }
            if r is None:
                base.update(status="not_predicted",
                            exclusion_reason="no successful Boltz-2 prediction for this pair")
                rows.append(base)
                continue
            def g(k): return f(r, k)
            ct = sum(g(k) or 0 for k in r if k.startswith("ct_") and r[k] != "")
            base.update({
                "status": "ok",
                "complex_score": g("conf_confidence_score"), "iptm": g("conf_iptm"), "ptm": g("conf_ptm"),
                "plddt": g("conf_complex_plddt"),
                "contacts_total": ct,
                "clashes_lt_2.5A": g("clashes_lt_2.5A"),
                "bsa_total_A2": g("bsa_total"),
                "intra_N_C_min_dist_A": g("intra_N_C_min_dist_6A"),
                "maps": ";".join(f"{k[5:]}:{r[k]}" for k in r if k.startswith("maps_")),
                "dev_risk": (dev.get(cid, {}) or {}).get("risk_level", ""),
            })
            rows.append(base)

    # ---- matched deltas: new design minus recalculated control -------------
    deltas = []
    for target in ("TNF", "IL-23"):
        ctrl = per.get((CONTROL, target))
        if not ctrl:
            continue
        c_row = next((b for b in rows if b["construct"] == CONTROL and b["target"] == target
                      and b.get("status") == "ok"), None)
        if not c_row:
            continue
        for b in rows:
            if b["target"] != target or b.get("status") != "ok":
                continue
            if cands[b["construct"]]["lineage"] != "new_design":
                continue
            d = {k: (round(b[k] - c_row[k], 3) if isinstance(b.get(k), (int, float)) and
                     isinstance(c_row.get(k), (int, float)) else None)
                 for k in ("complex_score", "iptm", "ptm", "plddt", "contacts_total",
                           "bsa_total_A2", "clashes_lt_2.5A")}
            deltas.append({"construct": b["construct"], "target": target,
                           "control": CONTROL, **d})

    # ---- ranking ------------------------------------------------------------
    # transparent composite: engagement (contacts + BSA) with clash & confidence gates
    ranked = []
    for b in rows:
        if b.get("status") != "ok":
            ranked.append({**b, "rank": None,
                           "exclusion_reason": b.get("exclusion_reason", "prediction not ok")})
            continue
        excl = []
        if (b.get("plddt") or 0) < 0.70:
            excl.append("low_confidence_plddt<0.70")
        score = (b.get("contacts_total") or 0) * 0.5 + (b.get("bsa_total_A2") or 0) * 0.2 \
              + (b.get("plddt") or 0) * 100 - (b.get("clashes_lt_2.5A") or 0) * 20
        ranked.append({**b, "composite_score": round(score, 2),
                       "exclusion_reason": ";".join(excl) if excl else ""})
    ok_rows = [r for r in ranked if r.get("composite_score") is not None and not r["exclusion_reason"]]
    ok_rows.sort(key=lambda r: -r["composite_score"])
    for i, r in enumerate(ok_rows, 1):
        r["rank"] = i
    for r in ranked:
        r.setdefault("rank", None)

    # ---- write shortlist -----------------------------------------------------
    keys = []
    for r in ranked:
        for k in r:
            if k not in keys:
                keys.append(k)
    with open(RESULTS / "shortlist.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=keys)
        w.writeheader()
        w.writerows(ranked)
    with open(RESULTS / "delta_vs_control.csv", "w", newline="") as fh:
        if deltas:
            w = csv.DictWriter(fh, fieldnames=list(deltas[0].keys()))
            w.writeheader()
            w.writerows(deltas)

    # ---- model agreement table ------------------------------------------------
    agree = []
    for b in ok_rows:
        agree.append({
            "construct": b["construct"], "target": b["target"],
            "metric_A": "composite_interface_score", "value_A": b.get("composite_score"),
            "metric_B": "boltz2_complex_plddt", "value_B": b.get("plddt"),
            "metric_C": "boltz2_iptm", "value_C": b.get("iptm"),
            "agreement_note": "single structural predictor; internal confidence metrics only, "
                              "no independent second method computed",
        })
    # append orthogonal Protenix cross-predictor agreement rows (Workflow 3)
    xv_path = RESULTS / "cross_validation_protenix.csv"
    if xv_path.exists():
        for x in read_csv(xv_path):
            agree.append({
                "construct": x["pair_id"].split("__")[0], "target": "TNF" if x["pair_id"].endswith("TNF") else "IL-23",
                "metric_A": "boltz2_contacts_lt_4.5A", "value_A": x.get("boltz2_contacts_lt_4.5A"),
                "metric_B": "protenix_contacts_lt_4.5A", "value_B": x.get("protenix_contacts_lt_4.5A"),
                "metric_C": f"boltz2_iptm={x.get('boltz2_iptm')} protenix_iptm={x.get('protenix_iptm')}",
                "value_C": x.get("protenix_clashes_lt_2.5A"),
                "agreement_note": "independent Protenix model (seed 101, sample=1); higher clash count "
                                  "and looser interfaces than Boltz-2; see cross_validation_protenix.csv",
            })
    with open(RESULTS / "model_agreement.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=sorted({k for a in agree for k in a}))
        w.writeheader()
        w.writerows(agree)

    # ---- benchmark comparison (provenance-separated) --------------------------
    pub_map = {}
    for p in pub:
        cid, tgt = p["record_id"].split("__")
        tgt = "TNF" if "TNF" in tgt else "IL-23"
        pub_map[(cid, tgt)] = p
    comp = []
    for (cid, tgt), p in sorted(pub_map.items()):
        r = per.get((cid, tgt))
        comp.append({
            "record_id": p["record_id"], "construct": cid, "target": tgt,
            "published_value": p["value"], "published_unit": p["unit"],
            "published_evidence_type": p["evidence_type"], "published_method": p["method"],
            "published_source": p["source_url"] + " " + p["source_location"],
            "computed_boltz2_complex_score": r.get("conf_confidence_score") if r else "",
            "computed_boltz2_plddt": (r.get("conf_complex_plddt") if r else ""),
            "computed_contacts_total": sum(f(r, k) or 0 for k in r if k.startswith("ct_")) if r else "",
            "computed_bsa_total_A2": r.get("bsa_total") if r else "",
            "comparability": "RELATED_BASELINE",
            "justification": "published umbrella-sampling PMF ΔGbind is a source observation; "
                             "Boltz-2 structure/confidence is NOT a ΔGbind recomputation; "
                             "no matched protocol available",
        })
    # new designs: no published labels at all
    for b in rows:
        if cands[b["construct"]]["lineage"] == "new_design":
            comp.append({
                "record_id": f"{b['construct']}__{b['target']}", "construct": b["construct"],
                "target": b["target"], "published_value": "", "published_unit": "",
                "published_evidence_type": "", "published_method": "", "published_source": "",
                "computed_boltz2_complex_score": b.get("complex_score", ""),
                "computed_boltz2_plddt": b.get("plddt", ""),
                "computed_contacts_total": b.get("contacts_total", ""),
                "computed_bsa_total_A2": b.get("bsa_total_A2", ""),
                "comparability": "NOT_COMPARABLE",
                "justification": "new permitted design; no published counterpart exists; "
                                 "compared only against recalculated matched control "
                                 f"{CONTROL} (see delta_vs_control.csv)",
            })
    with open(EVAL / "benchmark_comparison.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(comp[0].keys()))
        w.writeheader()
        w.writerows(comp)

    print(f"shortlist.csv: {len(ranked)} rows ({len(ok_rows)} rankable)")
    print(f"delta_vs_control.csv: {len(deltas)} rows")
    print(f"benchmark_comparison.csv: {len(comp)} rows")
    for r in ok_rows[:12]:
        print(f"  #{r['rank']:>2} {r['construct']:<12} {r['target']:<6} "
              f"score={r['composite_score']:>8} plddt={r.get('plddt')} "
              f"ct={r.get('contacts_total')} bsa={r.get('bsa_total_A2')}")

if __name__ == "__main__":
    main()