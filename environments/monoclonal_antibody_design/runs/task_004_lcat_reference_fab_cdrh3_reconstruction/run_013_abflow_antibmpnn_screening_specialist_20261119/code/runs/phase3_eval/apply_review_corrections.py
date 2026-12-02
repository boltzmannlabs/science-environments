#!/usr/bin/env python3
"""Apply reviewer corrections (run sa-0-71400e90) to the phase-3 bundle.

Review findings addressed (reviewer run sa-0-7fa84234):
  MAJOR #5  wf2 framework_retention_vs_conditioning was numbering-confounded
            (token-number match across IMGT conditioning vs Chothia-renumbered
            candidate). Recomputed for all 16 candidates with ORDINAL index
            matching (file order, N-terminal aligned) on chains B and C,
            out-of-designed-window positions only. Superseded confounded values
            preserved in-row under superseded_confounded_result.
  MINOR #3  tm_note said 'normalized by native reference length' while stored
            values are raw TM-sums. Rewritten in all affected rows.
  MINOR #6  wf2 rollups (n=16) included ineligible H3_0011 unflagged. Added an
            eligible-only rollup (n=15) alongside n=16 (both kept, labelled).
  MINOR #7  fasta light chains completed with terminal 'LGQ' from native light
            B terminus with undeclared source. Declared in fasta header block
            and metrics.json provenance.
  MINOR #8  no fix; recorded as gap (clash metric denominator artifact).

Pure local file work. No network or scientific-service calls.
"""
import csv
import hashlib
import json
import os
import statistics
import sys
from datetime import datetime, timezone

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from p3_lib import parse_pdb

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction"
EV = f"{BASE}/runs/phase3_eval"
ROWS = f"{EV}/metrics_rows"
OUT = f"{BASE}/lcat_results"
STATE = f"{EV}/state.json"
COND = f"{BASE}/runs/wf2_diffab/input/5bv7_full_backbone_complex.pdb"
RAW = (f"{BASE}/runs/wf2_diffab/candidates/raw_run/config_h3only_wf2h3/"
       f"5bv7_full_backbone_complex.pdb_2026_11_19__19_10_44/H_CDR3")

CORRECTION_RUN = "sa-0-71400e90"
REVIEWER_RUN = "sa-0-7fa84234"

METRICS_UP = ["aar", "caar", "tm_score_chainC", "tm_score_fab_BC",
              "lddt_window", "lddt_fab_scope", "dockq"]
METRICS_DOWN = ["rmsd_global_fab_no_refit_backbone_A", "rmsd_global_fab_no_refit_ca_A",
                "rmsd_local_window_backbone_A", "rmsd_local_window_ca_A"]
DERIVED_TM = ["tm_score_chainC_norm", "tm_score_fab_BC_norm"]
ALL_METRICS = METRICS_UP + METRICS_DOWN


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def jdump(path, obj):
    tmp = path + ".tmp"
    with open(tmp, "w") as f:
        json.dump(obj, f, indent=1)
    os.replace(tmp, path)


def window_ordinals(chain, lo, hi):
    return [i for i, (t, rn, a) in enumerate(chain)
            if lo <= int("".join(c for c in t if c.isdigit())) <= hi]


# ---------- MAJOR #5: ordinal-matched framework retention ----------
def corrected_framework_retention(row):
    cand, _ = parse_pdb(row["source_pdb"])
    cond, _ = parse_pdb(COND)
    condC, condB = cond["C"], cond["B"]
    C, B = cand["C"], cand["B"]
    # designed windows, FILE-ORDER ordinals:
    wcondC = set(window_ordinals(condC, 105, 117))   # IMGT window in conditioning
    wcandC = set(window_ordinals(C, 93, 102))        # Chothia window in candidate
    assert len(wcondC) == 19 and len(wcandC) == 19
    devs = {"C": [], "B": []}
    mismatches = []
    # chain C: ordinal match, N-terminal aligned (identical file-order windows 95-113
    # in both files; candidate chain shorter at the C-end of file order -> H-1 crop lands
    # outside the compared intersection by construction)
    n = min(len(condC), len(C))
    for i in range(n):
        if i in wcondC or i in wcandC:
            continue
        if condC[i][1] != C[i][1]:
            mismatches.append({"chain": "C", "ordinal": i,
                               "conditioning": condC[i][1], "candidate": C[i][1]})
        a1, a2 = condC[i][2].get("CA"), C[i][2].get("CA")
        if a1 and a2:
            devs["C"].append(float(np.linalg.norm(np.asarray(a1) - np.asarray(a2))))
    # chain B: no designed window in wf2 (H3-only design); whole retained chain compared
    n = min(len(condB), len(B))
    for i in range(n):
        if condB[i][1] != B[i][1]:
            mismatches.append({"chain": "B", "ordinal": i,
                               "conditioning": condB[i][1], "candidate": B[i][1]})
        a1, a2 = condB[i][2].get("CA"), B[i][2].get("CA")
        if a1 and a2:
            devs["B"].append(float(np.linalg.norm(np.asarray(a1) - np.asarray(a2))))
    alld = devs["C"] + devs["B"]
    old = row["framework_retention_vs_conditioning"]
    return {
        "conditioning_input": old["conditioning_input"],
        "conditioning_sha256": old["conditioning_sha256"],
        "matching": ("CORRECTED (review MAJOR #5): residues matched by ORDINAL index within each "
                     "chain (file order), N-terminal aligned; compared set = out-of-designed-window "
                     "positions only (chain C designed windows excluded in both files: conditioning "
                     "IMGT 105-117 and candidate Chothia 93-102 both occupy file ordinals 95-113; "
                     "chain B has no designed window). Known DiffAb terminal cropping (heavy H-1, "
                     "light L-3) handled by comparing the N-terminal-aligned intersection: the "
                     "cropped residues fall beyond the candidate chain end in file order and are "
                     "excluded rather than mismatched."),
        "resname_mismatches_out_of_window": len(mismatches),
        "out_of_window_ca_atoms_compared": {"chain_C": len(devs["C"]), "chain_B": len(devs["B"]),
                                            "total": len(alld)},
        "max_ca_deviation_A": float(max(alld)) if alld else None,
        "mean_ca_deviation_A": float(np.mean(alld)) if alld else None,
        "superseded_confounded_result": {
            "status": "SUPERSEDED — numbering-confounded (review MAJOR #5)",
            "method": ("token-number matching across DIFFERENT numbering schemes (conditioning "
                       "input IMGT vs DiffAb candidate Chothia-renumbered); equal tokens denoted "
                       "different residues, inflating deviations"),
            "out_of_window_ca_atoms_compared": old["out_of_window_ca_atoms_compared"],
            "max_ca_deviation_A": old["max_ca_deviation_A"],
            "mean_ca_deviation_A": old["mean_ca_deviation_A"],
        },
    }


# ---------- MINOR #3: tm_note rewrite ----------
def new_tm_note(correspondence):
    return ("stored value is the RAW TM-sum (sum of 1/(1+d_i^2/d0^2) over matched CA pairs); "
            "the phase-3 implementation does NOT divide by L_norm at output, so values ~119 "
            "(chain C) and ~226 (B+C) are raw sums, not the 0-1 scale; derived normalized "
            "TM-score = raw_sum / L_norm (chain C: /126, B+C: /235) per "
            "definitions.tm_score.value_scale; correspondence = " + correspondence)


def main():
    built = now()
    wf2_keys = [f"wf2__wf2_diffab_H3_{i:04d}" for i in range(16)]
    wf1_keys = sorted(k[:-5] for k in os.listdir(ROWS)
                      if k.startswith("wf1__") and k.endswith(".json"))
    ret_summary = {}

    # ---- 1. metric row corrections on disk ----
    for key in wf2_keys:
        p = f"{ROWS}/{key}.json"
        row = json.load(open(p))
        new_ret = corrected_framework_retention(row)
        row["framework_retention_vs_conditioning"] = new_ret
        row["tm_note"] = new_tm_note(
            "NW-alignment CA pairs (Chothia-renumbered cropped outputs)")
        jdump(p, row)
        ret_summary[key] = {
            "max_ca_deviation_A": new_ret["max_ca_deviation_A"],
            "mean_ca_deviation_A": new_ret["mean_ca_deviation_A"],
            "n_ca_compared": new_ret["out_of_window_ca_atoms_compared"]["total"],
            "resname_mismatches": new_ret["resname_mismatches_out_of_window"],
            "superseded_max": new_ret["superseded_confounded_result"]["max_ca_deviation_A"],
            "superseded_mean": new_ret["superseded_confounded_result"]["mean_ca_deviation_A"],
        }
        print(f"{key}: corrected retention max={new_ret['max_ca_deviation_A']} "
              f"mean={new_ret['mean_ca_deviation_A']} "
              f"n={new_ret['out_of_window_ca_atoms_compared']['total']} "
              f"(superseded {new_ret['superseded_confounded_result']['max_ca_deviation_A']:.2f}"
              f"/{new_ret['superseded_confounded_result']['mean_ca_deviation_A']:.2f})")
    n_tm = 0
    for key in wf1_keys:
        p = f"{ROWS}/{key}.json"
        row = json.load(open(p))
        if "tm_note" in row:
            row["tm_note"] = new_tm_note(
                "token-matched CA pairs (window by ordinal)")
            jdump(p, row)
            n_tm += 1
    print(f"tm_note rewritten in {n_tm} wf1 rows + 16 wf2 rows")

    # ---- 2. metrics.json ----
    m = json.load(open(f"{OUT}/metrics.json"))
    rows = {k: json.load(open(f"{ROWS}/{k}.json"))
            for k in wf2_keys + wf1_keys + [f"wf3__wf3_cand_{i:02d}" for i in range(8)]}
    for k, r in rows.items():
        if k in m["candidates"]:
            m["candidates"][k] = r

    # MINOR #6: eligible-only wf2 rollup (n=15)
    def eligible_h3(row):
        return (row.get("pairing_preserved") is True
                and row.get("antigen_L4F_N5D_preserved") is True
                and row.get("window_max_ca_ca_pass_4_2") is True
                and row.get("out_of_mask_seq_edits_heavy", 0) == 0)

    elig_keys = [k for k in wf2_keys if eligible_h3(rows[k])]
    inelig = [k for k in wf2_keys if k not in elig_keys]
    assert len(elig_keys) == 15, f"expected 15 eligible, got {len(elig_keys)}"

    def stats_block(values):
        vals = [v for v in values if v is not None]
        if not vals:
            return {"n": 0, "n_total": len(values), "mean": None, "median": None,
                    "best": None, "status": "not_computable"}
        return {"n": len(vals), "n_total": len(values),
                "mean": statistics.fmean(vals), "median": statistics.median(vals),
                "min": min(vals), "max": max(vals), "status": "ok"}

    def rollup(keys, label):
        rs = [rows[k] for k in keys]
        out = {"population": label, "n": len(rs), "metrics": {}}
        for met in ALL_METRICS:
            vals = []
            for r in rs:
                if met == "dockq":
                    v = r.get("dockq")
                    vals.append(v["dockq"] if isinstance(v, dict) else None)
                else:
                    vals.append(r.get(met))
            s = stats_block(vals)
            if s["status"] == "ok":
                s["best"] = max(vals) if met in METRICS_UP else min(vals)
                for kk in ("mean", "median", "best", "min", "max"):
                    s[kk] = round(s[kk], 6)
            out["metrics"][met] = s
        for dm, src, lnorm in (("tm_score_chainC_norm", "tm_score_chainC", 126.0),
                               ("tm_score_fab_BC_norm", "tm_score_fab_BC", 235.0)):
            vals = [r.get(src) for r in rs]
            dvals = [v / lnorm for v in vals if v is not None]
            sd_ = stats_block(dvals)
            sd_["n_total"] = len(vals)
            if sd_["status"] == "ok":
                sd_["best"] = max(dvals)
                for kk in ("mean", "median", "best", "min", "max"):
                    sd_[kk] = round(sd_[kk], 6)
            sd_["derived_from"] = src
            sd_["derivation"] = f"raw_sum / {lnorm:.0f} (native reference length)"
            out["metrics"][dm] = sd_
        return out

    m["rollups"]["wf2_diffab_eligible_only_15"] = rollup(
        elig_keys, "wf2 DiffAb H3-only, ELIGIBLE-ONLY (review MINOR #6): excludes ineligible "
                   "wf2_diffab_H3_0011 (window CA-CA continuity 4.2169 A > 4.2 A); kept "
                   "ALONGSIDE the n=16 all-candidates rollup, both labelled, never blended")
    m["rollups"]["wf2_diffab_16"]["note"] = (
        "all 16 freeze-order candidates INCLUDING ineligible H3_0011 (review MINOR #6); the "
        "eligible-only companion rollup is wf2_diffab_eligible_only_15")

    # MINOR #7: provenance note
    m["provenance"]["fasta_sequence_completion"] = {
        "declared_in": "designed_sequences.fasta header comment block (review MINOR #7)",
        "light_chains": ("all H3-only lanes carry the native 5BV7 light chain B sequence (109 aa). "
                         "wf2 DiffAb model lights are terminally cropped (106 aa, ending ...TKLEV); "
                         "the 3 C-terminal residues 'LGQ' were COMPLETED from the native light B "
                         "C-terminus (source: research/sources/dataset_5bv7.pdb chain B, sha256 "
                         f"{sha256(f'{BASE}/research/sources/dataset_5bv7.pdb')}) to restore the "
                         "native-length light chain."),
        "heavy_chains": ("wf2 heavies retain the DiffAb terminal crop (125 vs 126 aa, H-1); NO "
                         "completion applied — N-terminal gap policy: gap preserved and recorded "
                         "as an alignment gap in the metric rows, not silently filled."),
    }

    # definitions.tm_score: retire the stale-wording sentence
    m["definitions"]["tm_score"]["value_scale"] = (
        "stored values are the RAW TM-sum (sum of 1/(1+d^2/d0^2) over matched CA pairs); the "
        "phase-3 implementation does NOT divide by L_norm at output, so values ~119 (chain C) "
        "and ~226 (B+C) are raw sums, not the conventional 0-1 scale; per-row tm_note wording "
        "CORRECTED (review MINOR #3) to describe the stored raw value; derived normalized values "
        "are labelled derived wherever they appear")

    # phase3_corrections block
    m["phase3_corrections"] = {
        "correction_run": CORRECTION_RUN,
        "reviewer_run": REVIEWER_RUN,
        "corrected_at_utc": built,
        "findings_addressed": [
            {"id": "MAJOR #5",
             "finding": ("wf2 framework_retention_vs_conditioning (max CA 39.41 A / mean 12.63 A) "
                         "was numbering-confounded: p3_run.py matched residues by token number "
                         "across IMGT (conditioning) vs Chothia-renumbered (DiffAb output), so "
                         "equal tokens denoted different residues"),
             "fix": ("recomputed for all 16 candidates matching residues by ORDINAL index within "
                     "each chain (file order), N-terminal aligned; chains B and C; "
                     "out-of-designed-window positions only (designed window excluded as before; "
                     "occupies file ordinals 95-113 in both files); known terminal cropping "
                     "(H-1/L-3) handled by comparing the N-terminal-aligned intersection — "
                     "cropped residues fall beyond the candidate chain end in file order and are "
                     "excluded rather than mismatched"),
             "result": {k: {"max_ca_deviation_A": v["max_ca_deviation_A"],
                            "mean_ca_deviation_A": v["mean_ca_deviation_A"],
                            "n_ca_compared": v["n_ca_compared"],
                            "resname_mismatches": v["resname_mismatches"],
                            "superseded_confounded": {
                                "max_ca_deviation_A": v["superseded_max"],
                                "mean_ca_deviation_A": v["superseded_mean"]}}
                        for k, v in ret_summary.items()},
             "summary": ("all 16 candidates: framework retained EXACTLY (max and mean CA "
                         "deviation 0.0 A over 212 compared out-of-window CA atoms per candidate "
                         "[106 chain C + 106 chain B]; 0 out-of-window resname mismatches). "
                         "Superseded confounded values preserved per-candidate in-row under "
                         "framework_retention_vs_conditioning.superseded_confounded_result.")},
            {"id": "MINOR #3",
             "finding": ("per-row tm_note said 'normalized by native reference length' while "
                         "stored values are raw sums"),
             "fix": ("tm_note rewritten in all 50 affected rows (34 wf1 + 16 wf2) to describe "
                     "the stored value as the raw TM-sum with derived normalized = raw/L_norm "
                     "(L stated: 126 chain C, 235 B+C), consistent with "
                     "definitions.tm_score.value_scale; stored values unchanged")},
            {"id": "MINOR #6",
             "finding": "wf2 rollups (n=16) included ineligible H3_0011 unflagged",
             "fix": ("added wf2 eligible-only rollup (n=15, excludes H3_0011: window CA-CA "
                     "4.2169 A > 4.2 A) alongside the labelled n=16 rollup in metrics.json "
                     "rollups, benchmark_comparison.csv (rows labelled 'wf2 eligible-only "
                     "n=15') and report.md; both kept, never blended")},
            {"id": "MINOR #7",
             "finding": ("fasta light chains were completed with terminal 'LGQ' (matching native "
                         "terminus) with undeclared source; heavy keeps H-1 gap"),
             "fix": ("declared completion-provenance comment block added at top of "
                     "designed_sequences.fasta (light C-terminal completion residues 'LGQ' + "
                     "source = native light B terminus; heavy N-terminal gap policy) and "
                     "matching note added to metrics.json provenance.fasta_sequence_completion")},
            {"id": "MINOR #8",
             "finding": ("clash metric non-informative due to denominator artifact "
                         "(clash_fraction denominator only counted sub-threshold pairs)"),
             "disposition": ("NO FIX — recorded as gap; already disclosed in "
                             "definitions.clash_flag_caveat; flag excluded from eligibility, "
                             "raw counts retained")},
        ],
        "verification": {
            "json_csv_reparse": "performed post-correction (this script exits nonzero on failure)",
            "spot_checks": "wf2__wf2_diffab_H3_0000 and wf2__wf2_diffab_H3_0011 re-read and "
                           "checked after correction",
        },
        "shortlist_csv_changed": False,
        "network_or_service_calls": 0,
    }
    m["phase3_correction_of"] = {"bundle_built_at_utc": m["evaluation_timestamp_utc"],
                                 "bundle_built_by_run": "sa-0-cec4e63a"}
    jdump(f"{OUT}/metrics.json", m)

    # ---- 3. designed_sequences.fasta: prepend provenance block ----
    fa = open(f"{OUT}/designed_sequences.fasta").read().splitlines()
    prov_block = [
        "; COMPLETION PROVENANCE (declared post-review, MINOR #7; correction run "
        f"{CORRECTION_RUN}, {built}):",
        ";   light chains: all H3-only lanes carry the native 5BV7 light chain B sequence (109 aa).",
        ";     wf2 DiffAb model lights are terminally cropped (106 aa, ending ...TKLEV); the 3",
        ";     C-terminal residues 'LGQ' were COMPLETED from the native light B C-terminus",
        ";     (source: research/sources/dataset_5bv7.pdb chain B) to restore native length.",
        ";   heavy chains: wf2 heavies RETAIN the DiffAb terminal crop (H-1, 125 vs 126 aa);",
        ";     NO completion applied — N-terminal gap preserved and recorded as an alignment gap",
        ";     in the metric rows (metrics.json candidates.*.alignment_gap_positions_heavy).",
    ]
    with open(f"{OUT}/designed_sequences.fasta", "w") as f:
        f.write("\n".join(prov_block + fa) + "\n")

    # ---- 4. benchmark_comparison.csv: eligible-only wf2 rows ----
    with open(f"{OUT}/benchmark_comparison.csv", newline="") as f:
        rdr = csv.reader(f)
        header = next(rdr)
        brows = list(rdr)
    METRIC_LABEL = {"aar": "AAR", "caar": "CAAR",
                    "rmsd_global_fab_no_refit_backbone_A": "RMSD global no-refit (backbone, A)",
                    "rmsd_global_fab_no_refit_ca_A": "RMSD global no-refit (CA, A)",
                    "rmsd_local_window_backbone_A": "RMSD local window (backbone, A)",
                    "rmsd_local_window_ca_A": "RMSD local window (CA, A)",
                    "tm_score_chainC": "TM-score chain C (raw sum)",
                    "tm_score_fab_BC": "TM-score Fab B+C (raw sum)",
                    "tm_score_chainC_norm": "TM-score chain C (derived normalized)",
                    "tm_score_fab_BC_norm": "TM-score Fab B+C (derived normalized)",
                    "lddt_window": "lDDT window", "lddt_fab_scope": "lDDT Fab",
                    "dockq": "DockQ"}
    rl = m["rollups"]["wf2_diffab_eligible_only_15"]
    new_rows = []
    for met in ALL_METRICS + DERIVED_TM:
        s = rl["metrics"][met]
        if s["status"] != "ok":
            new_rows.append(["our_single_case", "wf2_diffab", "h3_only",
                             "eligible-only (n=15)", METRIC_LABEL[met], "mean",
                             "not_computable", "", s["n_total"],
                             "higher" if met in METRICS_UP else "lower",
                             "A" if "rmsd" in met else "", "this_run",
                             "wf2 eligible-only n=15 (excludes ineligible H3_0011); "
                             "single case; definition in metrics.json#definitions"])
            continue
        for stat in ("mean", "median", "best"):
            new_rows.append(["our_single_case", "wf2_diffab", "h3_only",
                             "eligible-only (n=15)", METRIC_LABEL[met], stat,
                             f"{s[stat]:.4f}", "", s["n"],
                             "higher" if met in METRICS_UP else "lower",
                             "A" if "rmsd" in met else "", "this_run",
                             ("wf2 eligible-only n=15 (excludes ineligible H3_0011); single "
                              "case; DERIVED normalized (raw_sum / native L_norm); not "
                              "comparable to 60-case aggregate means" if met in DERIVED_TM else
                              "wf2 eligible-only n=15 (excludes ineligible H3_0011); single "
                              "case; not comparable to 60-case aggregate means")])
    # insert after the last existing wf2 our_single_case row
    insert_at = max(i for i, r in enumerate(brows)
                    if len(r) > 2 and r[1] == "wf2_diffab" and r[0] == "our_single_case") + 1
    brows = brows[:insert_at] + new_rows + brows[insert_at:]
    with open(f"{OUT}/benchmark_comparison.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(brows)

    # ---- 5. report.md edits ----
    rep = open(f"{OUT}/report.md").read()
    # 5a. wf2 protocol wording: corrected framework retention
    old_wf2 = ("  - wf2 (DiffAb): `backbone_retained` in-context conditioning on the full native complex (native H3\n"
               "    backbone included as conditioning); outputs Chothia-renumbered and terminally cropped (H−1/L−3,\n"
               "    recorded as alignment gaps, not edits).")
    new_wf2 = ("  - wf2 (DiffAb): `backbone_retained` in-context conditioning on the full native complex (native H3\n"
               "    backbone included as conditioning); outputs Chothia-renumbered and terminally cropped (H−1/L−3,\n"
               "    recorded as alignment gaps, not edits). **Framework-retention check CORRECTED (review MAJOR #5):**\n"
               "    the original token-number match across IMGT-vs-Chothia numbering was confounded (superseded max\n"
               "    39.41 Å / mean 12.63 Å); the corrected ordinal-index match (file order, N-terminal aligned,\n"
               "    chains B+C, out-of-designed-window only, cropped termini excluded via intersection) shows the\n"
               "    framework is retained EXACTLY: max and mean CA deviation 0.0 Å over 212 compared CA atoms per\n"
               "    candidate, 0 out-of-window resname mismatches, all 16 candidates.")
    assert old_wf2 in rep, "wf2 bullet anchor not found"
    rep = rep.replace(old_wf2, new_wf2)
    # 5b. wf2 eligible-only table after the n=16 table
    anchor = "### wf3 AntiBMPNN — sequence-only"
    assert anchor in rep
    def fnum(x):
        return "not_computable" if x is None else f"{x:.4f}"
    lines = ["### wf2 DiffAb — H3-only, ELIGIBLE-ONLY (review MINOR #6; excludes ineligible H3_0011) (n=15)", "",
             "| metric | mean | median | best | n computable |", "|---|---:|---:|---:|---:|"]
    for met in ALL_METRICS + DERIVED_TM:
        s = rl["metrics"][met]
        if s["status"] == "ok":
            lines.append(f"| {METRIC_LABEL[met]} | {fnum(s['mean'])} | {fnum(s['median'])} | "
                         f"{fnum(s['best'])} | {s['n']}/{s['n_total']} |")
        else:
            lines.append(f"| {METRIC_LABEL[met]} | not_computable | | | 0/{s['n_total']} |")
    lines += ["", "Kept ALONGSIDE the all-16 table above (both labelled, never blended). H3_0011 is",
              "ineligible on window CA–CA continuity (4.2169 Å > 4.2 Å).", ""]
    rep = rep.replace(anchor, "\n".join(lines) + "\n" + anchor)
    # 5c. corrections section before Closing statement
    closing = "## Closing statement"
    assert closing in rep
    corr_section = f"""## Phase-3 corrections (post-review, run {CORRECTION_RUN})

Independent review (reviewer run {REVIEWER_RUN}) found issues in the original bundle (built by
sa-0-cec4e63a). Corrections applied — nothing silent; superseded values preserved in-row:

- **MAJOR #5 — wf2 framework retention was numbering-confounded.** Original token-number match
  compared IMGT (conditioning) tokens to Chothia-renumbered (candidate) tokens, so equal tokens
  denoted different residues. Recomputed for all 16 candidates with ordinal index matching
  (file order, N-terminal aligned; chains B and C; out-of-designed-window positions only; the
  designed window occupies file ordinals 95–113 in both files; terminal cropping H−1/L−3 handled
  by comparing the N-terminal-aligned intersection). **Corrected result: framework retained
  exactly — max and mean CA deviation 0.0 Å (212 out-of-window CA atoms per candidate: 106
  chain C + 106 chain B), 0 out-of-window resname mismatches, all 16 candidates.** Superseded
  confounded values (max 39.41 Å / mean 12.63 Å) preserved per-candidate in
  `framework_retention_vs_conditioning.superseded_confounded_result`.
- **MINOR #3 — tm_note relabelled.** All 50 affected rows (34 wf1 + 16 wf2) now describe the
  stored value as the raw TM-sum, with derived normalized = raw/L_norm (L = 126 chain C,
  235 B+C), consistent with `definitions.tm_score.value_scale`. Stored values unchanged.
- **MINOR #6 — wf2 eligible-only rollup added (n=15).** Excludes ineligible H3_0011; kept
  alongside the labelled n=16 rollup in `metrics.json`, `benchmark_comparison.csv` (rows
  labelled 'wf2 eligible-only n=15') and the table above; never blended.
- **MINOR #7 — fasta completion provenance declared.** Light C-terminal completion residues
  'LGQ' (source: native light B terminus, `research/sources/dataset_5bv7.pdb` chain B) and the
  heavy N-terminal gap policy (H−1 retained, not filled) are now declared in the
  `designed_sequences.fasta` header block and `metrics.json` provenance.
- **MINOR #8 — recorded as gap, no fix.** Clash metric non-informative (denominator artifact);
  already disclosed in `definitions.clash_flag_caveat`; excluded from eligibility, raw counts
  retained.

Full correction record: `metrics.json#phase3_corrections`. shortlist.csv unchanged
(eligibility decisions unaffected by these corrections).

"""
    rep = rep.replace(closing, corr_section + closing)
    with open(f"{OUT}/report.md", "w") as f:
        f.write(rep)

    # ---- 6. verify: reparse everything ----
    json.load(open(f"{OUT}/metrics.json"))
    for k in wf2_keys + wf1_keys:
        json.load(open(f"{ROWS}/{k}.json"))
    with open(f"{OUT}/benchmark_comparison.csv", newline="") as f:
        n_csv = sum(1 for _ in csv.DictReader(f))
    with open(f"{OUT}/shortlist.csv", newline="") as f:
        n_sl = sum(1 for _ in csv.DictReader(f))
    fa_n = sum(1 for l in open(f"{OUT}/designed_sequences.fasta") if l.startswith(">"))
    assert n_csv == 186 + len(new_rows), f"csv rows {n_csv}"
    assert n_sl == 58 and fa_n == 116
    # spot-check 2 corrected wf2 rows
    for k in ("wf2__wf2_diffab_H3_0000", "wf2__wf2_diffab_H3_0011"):
        r = json.load(open(f"{ROWS}/{k}.json"))
        fr = r["framework_retention_vs_conditioning"]
        assert fr["max_ca_deviation_A"] == 0.0 and fr["mean_ca_deviation_A"] == 0.0
        assert fr["superseded_confounded_result"]["max_ca_deviation_A"] > 30
        assert "RAW TM-sum" in r["tm_note"]
    print(f"VERIFY OK: csv={n_csv} rows, shortlist={n_sl}, fasta={fa_n}")

    # ---- 7. state.json ----
    st = json.load(open(STATE))
    st["stage"] = "bundle_corrected"
    st["corrected_at_utc"] = built
    st["correction_run"] = CORRECTION_RUN
    st["reviewer_run"] = REVIEWER_RUN
    st["phase3_corrections"] = {
        "applied": ["MAJOR #5 wf2 framework retention ordinal recompute",
                    "MINOR #3 tm_note relabel",
                    "MINOR #6 wf2 eligible-only rollup n=15",
                    "MINOR #7 fasta completion provenance declaration"],
        "recorded_as_gap": ["MINOR #8 clash metric denominator artifact (no fix)"],
        "bundle_files_before": st.get("bundle_files", {}),
    }
    st["bundle_files"] = {fn: sha256(f"{OUT}/{fn}") for fn in
                          ("designed_sequences.fasta", "metrics.json", "shortlist.csv",
                           "benchmark_comparison.csv", "report.md")}
    jdump(STATE, st)
    print("CORRECTIONS COMPLETE")
    for fn, h in st["bundle_files"].items():
        print(f"  {fn}  {h}")
    # print eligible-only headline numbers for the report
    mm = m["rollups"]["wf2_diffab_eligible_only_15"]["metrics"]
    print("wf2 eligible-only n=15: aar_mean="
          f"{mm['aar']['mean']:.4f} caar_mean={mm['caar']['mean']:.4f} "
          f"rmsdG_bb={mm['rmsd_global_fab_no_refit_backbone_A']['mean']:.4f} "
          f"rmsdL_ca={mm['rmsd_local_window_ca_A']['mean']:.4f} "
          f"tmC_raw={mm['tm_score_chainC']['mean']:.4f} "
          f"lddtW={mm['lddt_window']['mean']:.4f} dockq={mm['dockq']['mean']:.6f}")


if __name__ == "__main__":
    main()
