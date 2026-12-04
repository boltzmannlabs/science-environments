#!/usr/bin/env python3
"""Build the run-to-run benchmark comparison from recorded evidence.

Standard library only. Reads the metric files that each campaign recorded
(Run-1 .. Run-4) and produces:

  benchmark/run_comparison.csv          one row per recorded measurement, long format
  generated table blocks                inside benchmark/**/*.md, between the markers
                                        <!-- BEGIN run_comparison:<block> --> ... <!-- END -->

No value is typed into a table by hand and nothing is recomputed from raw
predictions: every CSV row names the file it was read from. The only derived
values are marked in the ``derivation`` column (medians of recorded per-refit
values and differences between two recorded values).

Usage (from the environment directory):
  python3 scripts/benchmarks/build_run_comparison.py           write CSV + table blocks
  python3 scripts/benchmarks/build_run_comparison.py --check   exit 1 on any drift

Generating tables documents evidence; it is not scientific validation.
"""
import argparse
import csv
import hashlib
import io
import json
import os
import re
import statistics
import sys
from pathlib import Path

ENV = Path(__file__).resolve().parents[2]
ARCH = "execution_history/before_completed_only_20261112T061830Z"
R1 = ARCH + "/benchmark/001_Xiang2021-clean-evaluation"
R2 = ARCH + "/benchmark/000_Protocol-reproduction/Run-2_2026-11-12"
R3 = ARCH + "/benchmark/000_Publication-label-benchmarks/Run-3_2026-11-12"
R4 = "results/benchmarks"
OUT_CSV = "benchmark/run_comparison.csv"

RUN1 = "Run-1_2026-11-10"
RUN2 = "Run-2_2026-11-12"
RUN3 = "Run-3_2026-11-12"
RUN4 = "Run-4_2026-11-12"

COLUMNS = ["run", "benchmark", "area", "model", "cohort", "endpoint", "metric", "k", "n",
           "value", "ci_low", "ci_high", "ci_method", "panel", "inference", "derivation",
           "source"]

CAS9_COHORTS = ["Aguirre2016", "Behan2019", "Chari2015", "Kim2019_test", "Koike-Yusa2014", "Shalem2014"]


# --------------------------------------------------------------------------- io
def read_json(rel):
    return json.loads((ENV / rel).read_text(encoding="utf-8"))


def read_csv(rel):
    with (ENV / rel).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(x):
    if x is None or x == "":
        return None
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def rows():
    out = []

    def add(run, benchmark, area, model, cohort, endpoint, metric, source, n=None, value=None,
            lo=None, hi=None, ci_method="", panel="", inference="", k=None, derivation=""):
        out.append({
            "run": run, "benchmark": benchmark, "area": area, "model": model, "cohort": cohort,
            "endpoint": endpoint, "metric": metric, "k": "" if k is None else str(int(float(k))),
            "n": "" if n is None else int(float(n)),
            "value": "" if value is None else repr(float(value)),
            "ci_low": "" if lo is None else repr(float(lo)),
            "ci_high": "" if hi is None else repr(float(hi)),
            "ci_method": ci_method, "panel": panel, "inference": inference,
            "derivation": derivation, "source": source})

    # ===================================================================== Run-1
    src = R1 + "/benchmark_metrics.json"
    d = read_json(src)
    expo = d["exposure"]
    for key, label in [("rs3_hsu2013", "RS3 Sequence (Hsu2013 tracr)"), ("crispron", "CRISPRon v1.0"),
                       ("ruleset1", "Rule Set 1"), ("crisprater", "CRISPRater")]:
        m = d[key]
        add(RUN1, "run1_xiang2021", "Cas9", label, "Xiang-2021 TRAP12K D10+dox",
            "total_indel_eff (indel efficiency)", "spearman", src, d["cohort_n"], m["spearman"],
            m["ci95"][0], m["ci95"][1], "bootstrap, 1000 resamples",
            "full library, n = 11,461 joined", "FROZEN_LOCAL_ENDPOINTS")
    add(RUN1, "run1_xiang2021", "Cas9", "label replicate concordance (D8+dox vs D10+dox)",
        "Xiang-2021 TRAP12K", "total_indel_eff", "spearman", src, 11559,
        d["replicate_ceiling_d8_d10"], panel="measured label-label concordance",
        inference="MEASURED_LABELS")
    src = "results/002_knockout_gene_disruption/" + RUN1 + "/run_record_stage1.json"
    d = read_json(src)
    add(RUN1, "run1_workflow_002", "Knockout workflow", "crisprDesign/crisprScore stack", "KIF11 (task 002)",
        "canonical NGG windows", "count", src, d["windows_total"], d["windows_total"],
        inference="EXECUTED_WORKFLOW_STAGE_1")
    add(RUN1, "run1_workflow_002", "Knockout workflow", "crisprDesign/crisprScore stack", "KIF11 (task 002)",
        "coding-valid guides scored", "count", src, d["coding_valid"], d["coding_valid"],
        inference="EXECUTED_WORKFLOW_STAGE_1")

    # ===================================================================== Run-2
    rep = R2 + "/evidence/reports/"
    src = rep + "cas9_exact_published_protocol_metrics.csv"
    for r in read_csv(src):
        add(RUN2, "cas9", "Cas9", model_name(r["model"]), r["dataset"], "official processed sgRNA activity",
            "spearman", src, r["size"], r["spearman"], r["spearman_025"], r["spearman_975"],
            "guide-row percentile bootstrap (source-style)", "source-weighted rows", r["inference_mode"])
        add(RUN2, "cas9", "Cas9", model_name(r["model"]), r["dataset"], "official processed sgRNA activity",
            "pearson", src, r["size"], r["pearson"], r["pearson_025"], r["pearson_975"],
            "guide-row percentile bootstrap (source-style)", "source-weighted rows", r["inference_mode"])

    src = rep + "cas9_RS3_protocol_metrics.csv"
    for r in read_csv(src):
        m = model_name(r["model"])
        panel = "deduplicated"
        if m == "CRISPRon v1" and r["inference_mode"] == "AUTHOR_SCORE_REPLAY":
            panel = "deduplicated (author-score column)"
        add(RUN2, "cas9", "Cas9", m, r["dataset"], "official processed sgRNA activity", "spearman", src,
            r["n"], r["spearman"], r["ci95_lo"], r["ci95_hi"], "guide-row percentile bootstrap (1000)",
            panel, r["inference_mode"])
        for col, metric in [("mean_absolute_within_gene_rank_loss", "within_gene_rank_loss"),
                            ("supplemental_mean_gene_ndcg20", "ndcg_at_20")]:
            if num(r.get(col)) is not None:
                add(RUN2, "cas9", "Cas9", m, r["dataset"], "within-gene ranking", metric, src,
                    r.get("n_genes") or r["n"], r[col], panel=panel, inference=r["inference_mode"])

    src = rep + "CRISPRon_fresh_external_panel_metrics.csv"
    for r in read_csv(src):
        add(RUN2, "cas9", "Cas9", "CRISPRon v1", r["dataset"], "official processed sgRNA activity", "spearman",
            src, r["n"], r["spearman"], r["ci95_lo"], r["ci95_hi"], "guide-row percentile bootstrap (1000)",
            "deduplicated", r["inference_mode"])

    for rel, version in [("specificity_benchmark.json", "V1"), ("specificity_benchmark_source_concordant.json", "V2")]:
        src = rep + rel
        d = read_json(src)
        lo, hi = (d["average_precision_guide_cluster_bootstrap_ci95"] if version == "V1"
                  else d["guide_cluster_AP_ci95"])
        panel = ("V1: corrected indel > 0.1%" if version == "V1"
                 else "V2: corrected indel >= 0.1%; 3 annotated bulges excluded")
        add(RUN2, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
            "corrected indels vs assay threshold", "average_precision", src, d["n"], d["average_precision"],
            lo, hi, "guide-cluster bootstrap (1000)", panel, "FRESH_INFERENCE")
        pr = d["trapezoid_PR_AUC"] if version == "V1" else d["PR_AUC_trapezoid"]
        add(RUN2, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
            "corrected indels vs assay threshold", "pr_auc_trapezoid", src, d["n"], pr,
            panel=panel, inference="FRESH_INFERENCE")
        for k in d["macro_recall_at_K"]:
            add(RUN2, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
                "corrected indels vs assay threshold", "macro_recall", src, d["n"], k["macro_recall"],
                k=k["K"], panel=panel, inference="FRESH_INFERENCE")
            add(RUN2, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
                "corrected indels vs assay threshold", "macro_precision", src, d["n"], k["macro_precision"],
                k=k["K"], panel=panel, inference="FRESH_INFERENCE")

    src = rep + "PRIDICT2_measured_label_OOF_metrics.csv"
    for r in read_csv(src):
        add(RUN2, "pe_pridict2", "Prime editing", "PRIDICT2.0", "Library-Diverse " + r["cell"], r["endpoint"],
            "spearman", src, r["n"], r["OOF_spearman"], r["guide_bootstrap_ci_low"], r["guide_bootstrap_ci_high"],
            "guide-row bootstrap", "grouped out-of-fold predictions; guide-row interval", "FRESH_INFERENCE")
    src = rep + "PRIDICT2_target_cluster_confidence_intervals.csv"
    for r in read_csv(src):
        add(RUN2, "pe_pridict2", "Prime editing", "PRIDICT2.0", "Library-Diverse " + r["cell"], r["endpoint"],
            "spearman", src, r["n"], r["spearman"], r["target_cluster_ci_low"], r["target_cluster_ci_high"],
            "target-cluster bootstrap", "grouped out-of-fold predictions; target-cluster interval", "FRESH_INFERENCE")

    src = rep + "DeepPrime_base_heldout_metrics.json"
    d = read_json(src)
    coh, endp = "HEK293T PE2 conventional scaffold fixed test", "measured PE efficiency"
    add(RUN2, "pe_deepprime", "Prime editing", "DeepPrime base", coh, endp, "spearman", src, d["n"],
        d["spearman"], d["pair_bootstrap_spearman_ci95"][0], d["pair_bootstrap_spearman_ci95"][1],
        "pair bootstrap", "official fixed test; pair-bootstrap interval", "FRESH_INFERENCE")
    add(RUN2, "pe_deepprime", "Prime editing", "DeepPrime base", coh, endp, "spearman", src, d["n"],
        d["spearman"], d["target_cluster_spearman_ci95"][0], d["target_cluster_spearman_ci95"][1],
        "target-cluster bootstrap", "official fixed test; target-cluster interval", "FRESH_INFERENCE")
    add(RUN2, "pe_deepprime", "Prime editing", "DeepPrime base", coh, endp, "pearson", src, d["n"], d["pearson"],
        panel="official fixed test", inference="FRESH_INFERENCE")

    src = rep + "BEHive_external_efficiency_metrics.json"
    d = read_json(src)
    coh, endp = "HEK293T BE4 external disease library", "normalized logit any-edit efficiency Y"
    add(RUN2, "be_hive", "Base editing", "BE-Hive BE4", coh, endp, "spearman", src, d["n"], d["spearman"],
        d["guide_bootstrap_Spearman_ci95"][0], d["guide_bootstrap_Spearman_ci95"][1], "guide-row bootstrap",
        "external library; known training contexts excluded", "FRESH_INFERENCE")
    add(RUN2, "be_hive", "Base editing", "BE-Hive BE4", coh, endp, "pearson", src, d["n"], d["pearson"],
        d["guide_bootstrap_Pearson_ci95"][0], d["guide_bootstrap_Pearson_ci95"][1], "guide-row bootstrap",
        "external library; known training contexts excluded", "FRESH_INFERENCE")

    src = rep + "cas13_RFcombined_1000_resampling_metrics.csv"
    vals = [num(r["spearman"]) for r in read_csv(src)]
    add(RUN2, "cas13_rfcombined", "Cas13", "RFcombined", "1000 screen-balanced 70/30 refits",
        "normCS guide activity", "median_spearman", src, len(vals), statistics.median(vals),
        panel="paper settings: 2000 trees, mtry 12", inference="NATIVE_REFITS",
        derivation="median of recorded per-refit values")
    src = rep + "cas13_RFcombined_leave_screen_out.csv"
    for r in read_csv(src):
        add(RUN2, "cas13_rfcombined", "Cas13", "RFcombined", "leave-screen-out: " + r["screen"],
            "normCS guide activity", "spearman", src, r["n"], r["spearman"],
            panel="leave-one-screen-out", inference="NATIVE_REFITS")
    src = rep + "cas13_author_metric_reference.json"
    d = read_json(src)
    add(RUN2, "cas13_rfcombined", "Cas13", "RFcombined (author output table)", "author 1000-row output",
        "normCS guide activity", "median_spearman", src, d["source_rows"], d["median_spearman"],
        d["published_output_percentiles"][0], d["published_output_percentiles"][1],
        "author output percentiles", "author metric reference only", "AUTHOR_OUTPUT_REFERENCE")

    src = rep + "CRISPRi_component_phenotype_metrics.json"
    d = read_json(src)
    coh, endp = "held-out CRISPRi guides", "source normalized activity >= 0.75"
    add(RUN2, "crispri_window", "CRISPRi", "fixed TSS-window gate [-75, +200] bp", coh, endp, "precision", src,
        d["n"], d["precision_for_high_normalized_activity"], *d["gene_bootstrap_precision_ci95"],
        "gene bootstrap (1000)", "component test: 307 held-out genes", "COMPONENT_ONLY")
    add(RUN2, "crispri_window", "CRISPRi", "fixed TSS-window gate [-75, +200] bp", coh, endp, "recall", src,
        d["n"], d["recall_for_high_normalized_activity"], *d["gene_bootstrap_recall_ci95"],
        "gene bootstrap (1000)", "component test: 307 held-out genes", "COMPONENT_ONLY")
    add(RUN2, "crispri_window", "CRISPRi", "fixed TSS-window gate [-75, +200] bp", coh, endp, "auroc", src,
        d["n"], d["binary_window_AUROC"], panel="component test: 307 held-out genes",
        inference="COMPONENT_ONLY")

    src = rep + "plant_assay_matched_score_replay.csv"
    for r in read_csv(src):
        add(RUN2, "plant_assay", "Plant", r["model"].replace("_author", " (author scores)"),
            "N. benthamiana dataset " + r["dataset"], "mean in-planta indel frequency", "spearman", src, r["n"],
            r["spearman"], r["guide_bootstrap_ci_low"], r["guide_bootstrap_ci_high"], "guide-row bootstrap (1000)",
            "assay-matched author scores", "AUTHOR_SCORE_REPLAY")

    src = rep + "bacterial_metric_replay.json"
    d = read_json(src)
    add(RUN2, "microbial_merf", "Microbial", "MERF fixed-effect RF (author predictions)",
        "pooled-gene aggregation (first pass)", "guide depletion", "median_within_gene_spearman", src,
        d["n_observations"], d["median_within_gene_Spearman"], *d["median_gene_bootstrap_ci95"],
        "gene-cluster bootstrap", "retained as sensitivity; not the published endpoint",
        "AUTHOR_SCORE_REPLAY")
    src = rep + "bacterial_source_faithful_replay.json"
    d = read_json(src)
    add(RUN2, "microbial_merf", "Microbial", "MERF fixed-effect RF (author predictions)",
        "gene x dataset aggregation (source-faithful)", "guide depletion", "median_spearman", src,
        d["gene_dataset_comparisons"], d["median_spearman"], *d["gene_cluster_bootstrap_median_ci95"],
        "gene-cluster bootstrap", "published endpoint aggregation", "AUTHOR_SCORE_REPLAY")
    for b in d["by_dataset"]:
        add(RUN2, "microbial_merf", "Microbial", "MERF fixed-effect RF (author predictions)",
            "gene x dataset aggregation, dataset " + str(int(b["dataset"])), "guide depletion", "median_spearman",
            src, b["count"], b["median"], panel="published endpoint aggregation", inference="AUTHOR_SCORE_REPLAY")

    # ===================================================================== Run-3
    rep = R3 + "/reports/"
    src = rep + "measured_label_correlations.csv"
    for r in read_csv(src):
        bench = "pe_deepprime" if r["model"] == "DeepPrime base" else bench_of(r["benchmark"])
        add(RUN3, bench, r["benchmark"], r["model"], r["cohort"], r["endpoint"], "spearman",
            src, r["n"], r["spearman"], r["ci_low"], r["ci_high"],
            "1000 percentile resamples; unit = " + r["resampling_unit"], "deduplicated common prediction keys",
            r["inference_origin"])
    src = rep + "Cas9_paired_differences.csv"
    for r in read_csv(src):
        add(RUN3, "cas9", "Cas9", "RS3 Sequence minus CRISPRon v1", r["cohort"], "official processed sgRNA activity",
            "paired_delta_spearman", src, r["n"], r["delta_RS3_minus_CRISPRon"], r["paired_ci_low"],
            r["paired_ci_high"], "paired bootstrap; unit = " + r["resampling_unit"],
            "deduplicated common prediction keys", "METRIC_EXECUTION",
            derivation="RS3 minus CRISPRon on identical rows")
    src = rep + "specificity.json"
    d = read_json(src)
    add(RUN3, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
        "corrected indels vs assay threshold", "average_precision", src, d["sites"], d["average_precision"],
        *d["guide_cluster_AP_ci"], "1000 percentile resamples; unit = guide cluster",
        "V2: corrected indel >= 0.1%; 3 annotated bulges excluded", "METRIC_EXECUTION")
    src = rep + "cas13_refit_comparison.json"
    d = read_json(src)
    add(RUN3, "cas13_rfcombined", "Cas13", "RFcombined", "1000 screen-balanced 70/30 refits",
        "normCS guide activity", "median_spearman", src, d["refits"], d["median_spearman"],
        *d["split_refit_interval"], "split/refit percentiles (not an independent-target interval)",
        "paper settings: 2000 trees, mtry 12", "METRIC_EXECUTION")
    src = rep + "diagnostic_metrics.csv"
    for r in read_csv(src):
        add(RUN3, "diagnostics_easydesign", "Diagnostics", r["model"], r["cohort"],
            "original measured fluorescence activity", "spearman", src, r["n"], r["spearman"], r["ci_low"],
            r["ci_high"], "1000 percentile resamples; row; shared-target dependence unmodeled",
            "numeric author scores only", "AUTHOR_NUMERIC_SCORE_REPLAY_ONLY")

    # ===================================================================== Run-4
    def r4(model_dir, bench, area):
        base = R4 + "/" + model_dir + "/" + RUN4 + "/"
        src = base + "metrics.csv"
        for r in read_csv(src):
            add(RUN4, bench, area, r["model"], r["cohort"], r["endpoint"], "spearman", src, r["n"], r["spearman"],
                r["ci_low"], r["ci_high"], "1000 percentile resamples; unit = " + r["resampling_unit"],
                "deduplicated common prediction keys", r["inference_origin"])

    r4("001_RS3_Sequence", "cas9", "Cas9")
    r4("002_CRISPRon", "cas9", "Cas9")
    r4("004_BEHive_BE4", "be_hive", "Base editing")
    r4("005_PRIDICT2", "pe_pridict2", "Prime editing")
    r4("006_DeepPrime_PE2", "pe_deepprime", "Prime editing")

    base = R4 + "/002_CRISPRon/" + RUN4 + "/"
    src = base + "paired_Cas9_comparison.csv"
    for r in read_csv(src):
        add(RUN4, "cas9", "Cas9", "RS3 Sequence minus CRISPRon v1", r["cohort"], "official processed sgRNA activity",
            "paired_delta_spearman", src, r["n"], r["delta_RS3_minus_CRISPRon"], r["paired_ci_low"],
            r["paired_ci_high"], "paired bootstrap; unit = " + r["resampling_unit"],
            "deduplicated common prediction keys", "RETAINED_FROM_RUN3",
            derivation="RS3 minus CRISPRon on identical rows")

    base = R4 + "/003_CFD2016/" + RUN4 + "/"
    src = base + "metrics.json"
    d = read_json(src)
    add(RUN4, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
        "corrected indels vs assay threshold", "average_precision", src, d["sites"], d["average_precision"],
        *d["guide_cluster_AP_ci"], "1000 percentile resamples; unit = guide cluster",
        "V2: corrected indel >= 0.1%; 3 annotated bulges excluded", "RETAINED_FROM_RUN3")
    src = base + "recall_at_K.csv"
    per = {}
    for r in read_csv(src):
        # Run-2's recorded macro recall averages every guide with at least one positive site,
        # including a panel once it is exhausted (its recall stays at the final value).
        if num(r["recall"]) is not None:
            per.setdefault(int(r["K"]), []).append((num(r["recall"]), num(r["precision"])))
    for k in sorted(per):
        add(RUN4, "specificity_cfd", "Specificity", "CFD2016 (WT SpCas9)", "HEK293 AmpliSeq assayed sites",
            "corrected indels vs assay threshold", "macro_recall", src, d["sites"],
            statistics.fmean(x[0] for x in per[k]), k=k, panel="V2 panel; guides with at least one positive site, exhausted panels included",
            inference="FRESH_INFERENCE_VERIFIED", derivation="mean of recorded per-guide recall")

    base = R4 + "/007_RFcombined/" + RUN4 + "/"
    src = base + "metrics.csv"
    vals = [num(r["spearman"]) for r in read_csv(src)]
    add(RUN4, "cas13_rfcombined", "Cas13", "RFcombined", "1000 screen-balanced 70/30 refits",
        "normCS guide activity", "median_spearman", src, len(vals), statistics.median(vals),
        panel="paper settings: 2000 trees, mtry 12", inference="RETAINED_NATIVE_RUN",
        derivation="median of recorded per-refit values")
    src = base + "independent_verification.json"
    d = read_json(src)
    add(RUN4, "cas13_rfcombined", "Cas13", "RFcombined", "1000 screen-balanced 70/30 refits",
        "normCS guide activity", "median_spearman", src, d["replicates_verified"], d["median_spearman_full_precision"],
        *d["split_refit_interval"], "split/refit percentiles (not an independent-target interval)",
        "paper settings: 2000 trees, mtry 12", "RETAINED_NATIVE_RUN")
    src = base + "leave_screen_out.csv"
    for r in read_csv(src):
        add(RUN4, "cas13_rfcombined", "Cas13", "RFcombined", "leave-screen-out: " + r["screen"],
            "normCS guide activity", "spearman", src, r["n"], r["spearman"],
            panel="leave-one-screen-out", inference="RETAINED_NATIVE_RUN")
    return out


def model_name(m):
    m = m.replace("Rule Set 3 (sequence)", "RS3 Sequence").replace("CRISPRon_v1", "CRISPRon v1")
    return "CRISPRon v1" if m == "CRISPRon" else m


def bench_of(area):
    return {"Cas9": "cas9", "Base editing": "be_hive", "Prime editing": "pe_pridict2",
            "Specificity": "specificity_cfd", "Diagnostics": "diagnostics_easydesign"}.get(area, area)


# ------------------------------------------------------------------ lookups
def pick(data, run, bench, model=None, cohort=None, endpoint=None, metric="spearman", k=None, panel=None, derived=None):
    """Return the single recorded row that matches; abort if the match is not unique."""
    hit = [r for r in data if r["run"] == run and r["benchmark"] == bench and r["metric"] == metric
           and (model is None or r["model"] == model) and (cohort is None or r["cohort"] == cohort)
           and (endpoint is None or r["endpoint"] == endpoint)
           and (k is None or r["k"] == str(k)) and (panel is None or r["panel"] == panel)
           and (derived is None or r["derivation"] == derived)]
    if len(hit) != 1:
        raise SystemExit(f"lookup is not unique ({len(hit)} rows): {run} {bench} {model} {cohort} {endpoint} "
                         f"{metric} k={k} panel={panel!r} derived={derived!r}")
    return hit[0]


def f(v, d=4):
    return "—" if v in ("", None) else f"{float(v):.{d}f}"


def cell(r, d=4):
    if r is None:
        return "not reported"
    if r["ci_low"] == "":
        return f(r["value"], d)
    return f"{f(r['value'], d)} [{f(r['ci_low'], d)}, {f(r['ci_high'], d)}]"


def diff(a, b, d=4):
    if a is None or b is None or a["value"] == "" or b["value"] == "":
        return "—"
    return f"{float(a['value']) - float(b['value']):+.{d}f}"


def same(a, b, tol=1e-12):
    if a is None or b is None:
        return "—"
    return "identical" if abs(float(a["value"]) - float(b["value"])) <= tol else "differs"


def table(header, body):
    out = ["| " + " | ".join(header) + " |", "| " + " | ".join(["---"] * len(header)) + " |"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in body]
    return "\n".join(out)


def published(reg, key):
    for p in reg["published_references"]:
        if p["key"] == key:
            return p
    raise SystemExit("unknown published reference key: " + key)


# ------------------------------------------------------------------- blocks
def N(r):
    """Sample size with thousands separators."""
    return f"{int(float(r['n'])):,}"


def render_blocks(data, reg):
    B = {}
    pub = lambda key: published(reg, key)["text"]

    # ---- Cas9 cohorts: lineage across runs for the two freshly inferred models
    body = []
    for c in CAS9_COHORTS:
        n = int(pick(data, RUN4, "cas9", "RS3 Sequence", c)["n"])
        for m in ("RS3 Sequence", "CRISPRon v1"):
            sw = pick(data, RUN2, "cas9", m, c, panel="source-weighted rows")
            dd = pick(data, RUN2, "cas9", m, c, panel="deduplicated")
            r3 = pick(data, RUN3, "cas9", m, c)
            r4 = pick(data, RUN4, "cas9", m, c)
            body.append([c, f"{n:,}", m, pub("cas9." + m), cell(sw), cell(dd), cell(r3), cell(r4), diff(r4, dd), same(r4, r3)])
    B["cas9_cohorts"] = table(
        ["Cohort", "n", "Model", "Published", "Run-2 source-weighted", "Run-2 deduplicated",
         "Run-3 (retained predictions)", "Run-4 (fresh, verified)", "Δ Run-4 − Run-2 (dedup.)", "Run-4 vs Run-3"], body)

    body = []
    for c in CAS9_COHORTS:
        r3 = pick(data, RUN3, "cas9", "RS3 Sequence minus CRISPRon v1", c, metric="paired_delta_spearman")
        r4 = pick(data, RUN4, "cas9", "RS3 Sequence minus CRISPRon v1", c, metric="paired_delta_spearman")
        unit = r3["ci_method"].split("= ")[-1]
        body.append([c, N(r3), "gene cluster" if unit == "gene" else "guide rows", cell(r3), same(r4, r3)])
    B["cas9_paired"] = table(["Cohort", "n", "Resampling unit", "Δ Spearman, RS3 − CRISPRon (Run-3) [95% CI]", "Run-4 copy"], body)

    body = []
    for c in CAS9_COHORTS:
        a = pick(data, RUN2, "cas9", "DeepSpCas9", c, panel="deduplicated")
        b = pick(data, RUN2, "cas9", "Rule Set 2", c, panel="deduplicated")
        body.append([c, N(a), cell(a), cell(b)])
    B["cas9_comparators"] = table(["Cohort", "n", "DeepSpCas9 (author scores)", "Rule Set 2 (author scores)"], body)

    body = []
    for c in ("Aguirre2016", "Behan2019", "Koike-Yusa2014", "Shalem2014"):
        r = pick(data, RUN2, "cas9", "RS3 Sequence", c, metric="within_gene_rank_loss")
        body.append([c, N(r)] + [f(pick(data, RUN2, "cas9", m, c, metric="within_gene_rank_loss")["value"], 3)
                                   for m in ("RS3 Sequence", "CRISPRon v1", "DeepSpCas9", "Rule Set 2")]
                    + [f(pick(data, RUN2, "cas9", m, c, metric="ndcg_at_20")["value"], 3)
                       for m in ("RS3 Sequence", "CRISPRon v1", "DeepSpCas9", "Rule Set 2")])
    B["cas9_rank_loss"] = table(
        ["Cohort", "Genes", "Rank loss: RS3", "Rank loss: CRISPRon", "Rank loss: DeepSpCas9", "Rank loss: Rule Set 2",
         "nDCG@20: RS3", "nDCG@20: CRISPRon", "nDCG@20: DeepSpCas9", "nDCG@20: Rule Set 2"], body)

    # ---- Run-1 first benchmark
    d = read_json(R1 + "/benchmark_metrics.json")
    ctx = {"rs3_hsu2013": "independent-data envelope " + d["published_references"]["konstantakos_envelope"].split(" independent")[0]
           + " (Konstantakos 2022)",
           "crispron": "internal " + f(d["published_references"]["crispron_internal_independent_test"], 2)
           + " (own split); external " + d["published_references"]["crispron_external_sets"],
           "ruleset1": "non-training " + d["published_references"]["crispor_nontraining_scores"] + " (Haeussler 2016)",
           "crisprater": "non-training " + d["published_references"]["crispor_nontraining_scores"] + " (Haeussler 2016)"}
    expo = {"rs3_hsu2013": "possibly exposed", "crispron": "exposed (training library)",
            "ruleset1": "clean (2014)", "crisprater": "clean (2016)"}
    body = []
    for key, label in [("rs3_hsu2013", "RS3 Sequence (Hsu2013 tracr)"), ("crispron", "CRISPRon v1.0"),
                       ("ruleset1", "Rule Set 1"), ("crisprater", "CRISPRater")]:
        r = pick(data, RUN1, "run1_xiang2021", label, metric="spearman")
        body.append([label, cell(r), ctx[key], expo[key]])
    r = pick(data, RUN1, "run1_xiang2021", "label replicate concordance (D8+dox vs D10+dox)", metric="spearman")
    body.append(["*Replicate concordance, D8+dox vs D10+dox*", f(r["value"]), "label–label agreement; not a predictor ceiling", "—"])
    B["run1_xiang"] = table(["Endpoint", "Spearman ρ [95% CI]", "Published context", "Training exposure"], body)

    # ---- Specificity: definition versions across runs
    coh, endp = "HEK293 AmpliSeq assayed sites", "corrected indels vs assay threshold"
    v1 = pick(data, RUN2, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="average_precision", panel="V1: corrected indel > 0.1%")
    v2 = pick(data, RUN2, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="average_precision", panel="V2: corrected indel >= 0.1%; 3 annotated bulges excluded")
    r3 = pick(data, RUN3, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="average_precision")
    r4 = pick(data, RUN4, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="average_precision")
    j1 = read_json(R2 + "/evidence/reports/specificity_benchmark.json")
    j2 = read_json(R2 + "/evidence/reports/specificity_benchmark_source_concordant.json")
    j3 = read_json(R3 + "/reports/specificity.json")
    j4 = read_json(R4 + "/003_CFD2016/" + RUN4 + "/metrics.json")
    body = [
        ["V1", "Run-2", "corrected indel > 0.1%", f"{N(v1)} ({j1['positives']} positive)", cell(v1),
         f(j1["trapezoid_PR_AUC"], 6), "superseded inside Run-2"],
        ["V2", "Run-2", "≥ 0.1%; 3 annotated bulges excluded", f"{N(v2)} ({j2['positives']} positive)", cell(v2),
         f(j2["PR_AUC_trapezoid"], 6), "definition carried forward"],
        ["V2", "Run-3", "same", f"{N(r3)}", cell(r3), f(j3["PR_AUC_trapezoid"], 6),
         "metric re-execution; point estimate " + same(r3, v2) + " to Run-2"],
        ["V2", "Run-4", "same", f"{N(r4)}", cell(r4), f(j4["PR_AUC_trapezoid"], 6),
         "fresh scoring verified; value and interval " + same(r4, r3) + " to Run-3"],
    ]
    B["specificity_versions"] = table(["Definition", "Run", "Positive definition", "Sites", "Average precision [95% CI]",
                                       "PR-AUC (trapezoid)", "Status"], body)

    body = []
    for k in (1, 5, 10, 20, 50, 100, 500):
        a = pick(data, RUN2, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="macro_recall", k=k, panel="V2: corrected indel >= 0.1%; 3 annotated bulges excluded")
        p = pick(data, RUN2, "specificity_cfd", "CFD2016 (WT SpCas9)", coh, endp, metric="macro_precision", k=k, panel="V2: corrected indel >= 0.1%; 3 annotated bulges excluded")
        hit = [r for r in data if r["run"] == RUN4 and r["benchmark"] == "specificity_cfd" and r["metric"] == "macro_recall" and r["k"] == str(k)]
        body.append([k, f(a["value"], 4), f(p["value"], 4), f(hit[0]["value"], 4) if hit else "not defined (all panels exhausted)",
                     same(hit[0], a) if hit else "—"])
    B["specificity_recall"] = table(["Top K", "Macro recall (Run-2, V2)", "Macro precision (Run-2, V2)",
                                     "Macro recall (Run-4 per-guide file)", "Agreement"], body)

    # ---- Editing-outcome models
    body = []
    for c in ("HEK", "K562"):
        for e, pkey in (("averageedited", "pridict2.%s.averageedited" % c.lower()), ("averageunintended", None), ("averageunedited", None)):
            coh = "Library-Diverse " + c
            r2 = pick(data, RUN2, "pe_pridict2", "PRIDICT2.0", coh, e, panel="grouped out-of-fold predictions; guide-row interval")
            later = {r["run"]: r for r in data if r["run"] in (RUN3, RUN4) and r["benchmark"] == "pe_pridict2"
                     and r["cohort"] == coh and r["endpoint"] == e}
            r3, r4 = later.get(RUN3), later.get(RUN4)
            if pkey:
                ref = {"value": repr(published(reg, pkey)["value"])}
                text, delta = pub(pkey), diff(r4, ref)
            else:
                text, delta = "no matched value recorded", "—"
            body.append([c, e, N(r2), text, cell(r2), cell(r3), cell(r4), delta])
    B["pridict2"] = table(["Cell line", "Endpoint", "n", "Published", "Run-2", "Run-3", "Run-4", "Δ Run-4 − published"], body)

    coh, endp = "HEK293T PE2 conventional scaffold fixed test", "measured PE efficiency"
    r2 = pick(data, RUN2, "pe_deepprime", "DeepPrime base", coh, endp, panel="official fixed test; target-cluster interval")
    r3 = pick(data, RUN3, "pe_deepprime", "DeepPrime base", coh, endp)
    r4 = pick(data, RUN4, "pe_deepprime", "DeepPrime base", coh, endp)
    B["deepprime"] = table(["Cohort", "n", "Published", "Run-2 (target-cluster CI)", "Run-3", "Run-4", "Δ Run-4 − Run-2", "Run-4 vs Run-3"],
                           [[coh, N(r2), pub("deepprime"), cell(r2), cell(r3), cell(r4), diff(r4, r2), same(r4, r3)]])

    coh, endp = "HEK293T BE4 external disease library", "normalized logit any-edit efficiency Y"
    r2 = pick(data, RUN2, "be_hive", "BE-Hive BE4", coh, endp)
    r3 = pick(data, RUN3, "be_hive", "BE-Hive efficiency", coh, endp)
    r4 = pick(data, RUN4, "be_hive", "BE-Hive efficiency", coh, endp)
    pear = pick(data, RUN2, "be_hive", "BE-Hive BE4", coh, endp, metric="pearson")
    B["behive"] = table(["Cohort", "n", "Published", "Run-2", "Run-3", "Run-4", "Δ Run-4 − Run-2", "Run-4 vs Run-3"],
                        [[coh, N(r2), pub("behive"), cell(r2), cell(r3), cell(r4), diff(r4, r2), same(r4, r3)],
                         ["same (Pearson r, Run-2)", N(r2), "—", cell(pear), "not reported", "not reported", "—", "—"]])

    # ---- CRISPRi component
    coh, endp = "held-out CRISPRi guides", "source normalized activity >= 0.75"
    body = []
    for metric, label in (("precision", "Precision"), ("recall", "Recall"), ("auroc", "AUROC (binary window)")):
        r = pick(data, RUN2, "crispri_window", "fixed TSS-window gate [-75, +200] bp", coh, endp, metric=metric)
        body.append([label, cell(r), "retained; no new value", "not in the completed registry", pub("crispri") if metric == "precision" else "—"])
    B["crispri_window"] = table(["Metric", "Run-2 (component test)", "Run-3", "Run-4", "Published"], body)

    # ---- Cas13
    coh, endp = "1000 screen-balanced 70/30 refits", "normCS guide activity"
    r2 = pick(data, RUN2, "cas13_rfcombined", "RFcombined", coh, endp, metric="median_spearman")
    r3 = pick(data, RUN3, "cas13_rfcombined", "RFcombined", coh, endp, metric="median_spearman")
    r4 = pick(data, RUN4, "cas13_rfcombined", "RFcombined", coh, endp, metric="median_spearman",
              panel="paper settings: 2000 trees, mtry 12", derived="")
    r4file = pick(data, RUN4, "cas13_rfcombined", "RFcombined", coh, endp, metric="median_spearman",
                  derived="median of recorded per-refit values")
    au = pick(data, RUN2, "cas13_rfcombined", "RFcombined (author output table)", "author 1000-row output", endp, metric="median_spearman")
    h2 = hashlib.sha256((ENV / r2["source"]).read_bytes()).hexdigest()
    h4 = hashlib.sha256((ENV / r4file["source"]).read_bytes()).hexdigest()
    ident = "byte-identical to Run-2 (SHA-256)" if h2 == h4 else "DIFFERS from Run-2"
    body = [
        ["Median Spearman over 1,000 refits", pub("cas13"), cell(au), cell(r2), cell(r3), cell(r4),
         diff(r4, r2), same(r4, r3)],
        ["Same median, from the 1,000-row per-refit file", "—", "—", cell(r2), "—", cell(r4file),
         diff(r4file, r2), same(r4file, r3)],
        ["Per-refit file (1,000 rows)", "—", "author output table", "recorded", "—", "recorded", "—", ident],
    ]
    B["cas13"] = table(["Measure", "Paper", "Authors' output table", "Run-2", "Run-3", "Run-4",
                        "Δ Run-4 − Run-2", "Run-4 vs Run-3"], body)
    body = []
    for s in ("CD46", "CD55", "CD71", "GFP"):
        a = pick(data, RUN2, "cas13_rfcombined", "RFcombined", "leave-screen-out: " + s, endp)
        b = pick(data, RUN4, "cas13_rfcombined", "RFcombined", "leave-screen-out: " + s, endp)
        body.append([s, N(a), cell(a), cell(b), same(b, a)])
    B["cas13_loso"] = table(["Held-out screen", "n", "Run-2 Spearman", "Run-4 Spearman", "Agreement"], body)

    # ---- Diagnostics (Run-3 only)
    body = []
    for m in ("CNN12ae", "CNN12a", "CNND", "Transformer12ae", "Transformer12a", "TransformerD"):
        a = pick(data, RUN3, "diagnostics_easydesign", m, "per_model_available")
        c = pick(data, RUN3, "diagnostics_easydesign", m, "all_six_models_common")
        body.append([m, N(a), cell(a), N(c), cell(c), pub("easydesign") if m == "CNN12ae" else "—"])
    B["diagnostics"] = table(["EasyDesign model (author scores)", "Available rows", "ρ, available-case [95% CI]",
                              "Common rows", "ρ, 859 common rows [95% CI]", "Published"], body)

    # ---- Plant (Run-2, retained in Run-3)
    body = []
    for ds in ("1", "2"):
        for m in ("CRISPRon", "CRISPick_Doench2022", "DeepHF", "DeepSpCas9"):
            r = pick(data, RUN2, "plant_assay", m + " (author scores)", "N. benthamiana dataset " + ds, metric="spearman")
            body.append([ds, N(r), m, cell(r)])
    B["plant"] = table(["Dataset", "Guides", "Model (author scores)", "Spearman ρ [95% CI] (Run-2; retained in Run-3)"], body)

    # ---- Microbial (Run-2, retained in Run-3)
    pv = float(published(reg, "microbial")["value"])
    a = pick(data, RUN2, "microbial_merf", "MERF fixed-effect RF (author predictions)", "pooled-gene aggregation (first pass)", metric="median_within_gene_spearman")
    b = pick(data, RUN2, "microbial_merf", "MERF fixed-effect RF (author predictions)", "gene x dataset aggregation (source-faithful)", metric="median_spearman")
    B["microbial"] = table(["Aggregation", "n", "Median Spearman [95% CI]", "Published", "Δ vs published", "Status"], [
        ["pooled-gene (first pass)", f"{int(a['n']):,} observations", cell(a), pub("microbial"),
         f"{float(a['value']) - pv:+.4f}", "retained as sensitivity only"],
        ["gene x dataset (source-faithful)", f"{int(b['n']):,} comparisons", cell(b), pub("microbial"),
         f"{float(b['value']) - pv:+.4f}", "current endpoint; difference unresolved"]])

    # ---- Registry-level: Run-4 against every prior run
    body = []
    for r in [x for x in data if x["run"] == RUN4 and x["metric"] == "spearman" and x["derivation"] == "" and x["benchmark"] in
              ("cas9", "be_hive", "pe_pridict2", "pe_deepprime")]:
        bm = r["benchmark"]
        m = r["model"]
        if bm == "cas9":
            prior = pick(data, RUN2, bm, m, r["cohort"], panel="deduplicated")
        else:
            m2 = {"BE-Hive efficiency": "BE-Hive BE4", "PRIDICT2.0": "PRIDICT2.0", "DeepPrime base": "DeepPrime base"}[m]
            panel = {"BE-Hive efficiency": "external library; known training contexts excluded",
                     "PRIDICT2.0": "grouped out-of-fold predictions; guide-row interval",
                     "DeepPrime base": "official fixed test; target-cluster interval"}[m]
            prior = pick(data, RUN2, bm, m2, r["cohort"], r["endpoint"], panel=panel)
        r3 = pick(data, RUN3, bm, m, r["cohort"], r["endpoint"])
        body.append([r["benchmark"], r["model"], r["cohort"], r["endpoint"], f"{int(r['n']):,}", cell(prior),
                     cell(r3), cell(r), same(r, r3), same(r, prior), diff(r, prior)])
    B["run4_vs_prior"] = table(["Benchmark", "Model", "Cohort", "Endpoint", "n", "Run-2", "Run-3", "Run-4",
                                "Run-4 vs Run-3", "Run-4 vs Run-2", "Δ Run-4 − Run-2"], body)

    # ---- Traceability: every execution linked to task, configuration, run metadata, results
    B["traceability_active"] = traceability(reg, "ACTIVE_COMPLETED")
    B["traceability_history"] = traceability(reg, None)
    B["run_lineage"] = lineage(reg)
    B["external_evidence"] = external_table(reg)
    return B


def lineage(reg):
    """Render the runs from the registry: summary table, then one section per run."""
    def lk(path):
        target = path.split("#")[0]
        return f"[{Path(target).name}]({os.path.relpath(target, 'benchmark')})"

    pretty = lambda key: key.replace("_", " ")
    summary = table(["Run", "Date", "Title", "Status"], [
        [r["run_id"], r["date"], r["title"], r["status"]] for r in reg["runs"]])
    parts = [summary, ""]
    for r in reg["runs"]:
        parts += [f"### {r['run_id'].split('_')[0]}: {r['title']}", ""]
        facts = [("Purpose", r["purpose"]), ("Config delta vs the prior run", r["config_delta_vs_prior"]),
                 ("What ran", r["what_ran"]), ("Status", r["status"])]
        if r.get("addressed_by"):
            facts.append(("Addressed by", r["addressed_by"]))
        parts += [table(["", ""], [[a, b] for a, b in facts]), "", "**Drawbacks**", ""]
        parts += [f"- {d}" for d in r["drawbacks"]]
        parts += ["", "**Evidence**: " + " · ".join(
            (lk(v) if isinstance(v, str) else " · ".join(lk(x) for x in v)) for v in r["evidence"].values()), ""]
    return "\n".join(parts).rstrip("\n")


def external_table(reg):
    """Evidence that stays in the source workspace, identified by content hash."""
    body = [[f"`{Path(e['path']).name}`", e["role"], e["sha256"]] for e in reg.get("external_evidence", [])]
    return table(["File (source workspace)", "What it records", "SHA-256"], body)


def traceability(reg, status):
    """Render the registry's executions. Links are relative to benchmark/BENCHMARK_RUNS.md."""
    task_doc = {t["task_id"]: t["task_doc"] for t in reg["task_records"]}
    name = lambda x: Path(x.split("#")[0]).name
    known = {e["path"]: e for e in reg.get("external_evidence", [])}

    def lk(path, label=None):
        """Markdown link to an environment-relative path, from benchmark/BENCHMARK_RUNS.md."""
        target, _, anchor = path.partition("#")
        rel = os.path.relpath(target, "benchmark") + ("#" + anchor if anchor else "")
        return f"[{label or name(path)}]({rel})"

    def files(items):
        return " · ".join(lk(x) for x in items or [])

    def outside(items):
        out = []
        for x in items or []:
            e = known.get(x)
            ident = f", SHA-256 {e['sha256'][:12]}…" if e else ""
            out.append(f"`{Path(x).name}` (external{ident})")
        return "<br>".join(out)

    def cell(*parts):
        """Join the non-empty parts; an em dash when nothing is linked."""
        parts = [x for x in parts if x]
        return "<br>".join(parts) if parts else "—"

    body = []
    for x in reg["executions"]:
        if (status is None) == (x["publication_status"] == "ACTIVE_COMPLETED"):
            continue
        meta, cfg, res = x["run_metadata"], x["configuration"], x["results"]
        meta_cell = cell(files([meta["benchmark_record"]]) if meta.get("benchmark_record") else "",
                         files([meta["execution_log"]]) if meta.get("execution_log") else "",
                         files(meta.get("files", [])), outside(meta.get("external_files")))
        cfg_cell = cell(lk(cfg["definition"], "definition") if cfg.get("definition") else "",
                        files(cfg.get("files", [])))
        res_cell = cell(lk(res["report"], "report"), files(res.get("metrics", [])),
                        lk(res["predictions"], "predictions") if res.get("predictions") else "",
                        files([res["table"]]) if res.get("table") else "")
        if x.get("scripts"):
            script_cell = files(x["scripts"])
        else:
            script_cell = lk(x["script"]) if x.get("script") else "—"
        row = [f"**{x['title']}**<br>`{x['execution_id']}`",
               "<br>".join(lk(task_doc[t], t) for t in x["tasks"]),
               cfg_cell, meta_cell, res_cell, script_cell]
        if status is None:
            row.insert(1, f"{x['run_id'].split('_')[0]}<br>{x['publication_status']}")
        body.append(row)
    head = ["Execution", "Tasks", "Configuration", "Run metadata", "Results", "Script"]
    if status is None:
        head.insert(1, "Run · status")
    return table(head, body)



# ------------------------------------------------------------------- driver
BEGIN = "<!-- BEGIN run_comparison:{id} -->"
END = "<!-- END run_comparison:{id} -->"


def docs_with_blocks():
    for p in sorted((ENV / "benchmark").rglob("*.md")):
        if "BEGIN run_comparison:" in p.read_text(encoding="utf-8"):
            yield p


def apply_blocks(text, blocks):
    used = []
    for bid, body in blocks.items():
        b, e = BEGIN.format(id=bid), END.format(id=bid)
        if b not in text:
            continue
        used.append(bid)
        pattern = re.compile(re.escape(b) + r".*?" + re.escape(e), re.S)
        text, n = pattern.subn(lambda _: b + "\n" + body + "\n" + e, text)
        if n != 1:
            raise SystemExit(f"block {bid} appears {n} times in one document")
    return text, used


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="report drift instead of writing")
    a = ap.parse_args()

    data = rows()
    reg = read_json("benchmark/run_registry.json")
    blocks = render_blocks(data, reg)
    buf = io.StringIO()
    w = csv.DictWriter(buf, fieldnames=COLUMNS, lineterminator="\n")
    w.writeheader()
    w.writerows(data)
    csv_text = buf.getvalue()

    drift, used = [], []
    current = (ENV / OUT_CSV).read_text(encoding="utf-8") if (ENV / OUT_CSV).exists() else None
    if current != csv_text:
        drift.append(OUT_CSV)
        if not a.check:
            (ENV / OUT_CSV).write_text(csv_text, encoding="utf-8")

    for p in docs_with_blocks():
        text = p.read_text(encoding="utf-8")
        new, u = apply_blocks(text, blocks)
        used += u
        if new != text:
            drift.append(str(p.relative_to(ENV)))
            if not a.check:
                p.write_text(new, encoding="utf-8")
    unused = sorted(set(blocks) - set(used))

    print(f"{len(data)} measurements from {len({r['source'] for r in data})} recorded files; "
          f"{len(blocks)} table blocks; {len(used)} block placements")
    if unused:
        print("WARNING: blocks defined but not placed in any document: " + ", ".join(unused))
    if a.check:
        if drift:
            print("DRIFT (regenerate with scripts/benchmarks/build_run_comparison.py):")
            for d in drift:
                print("  " + d)
            return 1
        print("comparison tables match recorded evidence")
    else:
        print("written: " + (", ".join(drift) if drift else "no change"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
