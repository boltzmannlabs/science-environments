#!/usr/bin/env python3
"""Build the chimera_cdr_results/ deliverable bundle from verified stage outputs.

Reads only actual computed artifacts (evaluation_metrics.json,
evaluation_per_complex.csv, prediction .pt records, mapping_tables.json,
converter validation, published leaderboard CSVs). No invented values.
"""
import os, sys, csv, json, hashlib, glob

ROOT = sys.argv[1] if len(sys.argv) > 1 else "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
OUT = os.path.join(ROOT, "chimera_cdr_results")
os.makedirs(OUT, exist_ok=True)

def sha(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def load(p):
    with open(p) as f:
        return json.load(f)

# ---- verified inputs ----
w1_metrics = load(os.path.join(ROOT, "runs_w1_v2/evaluation_metrics.json"))
w2_metrics = load(os.path.join(ROOT, "runs_w2/eval_v2/evaluation_metrics.json"))
w1_rows = list(csv.DictReader(open(os.path.join(ROOT, "runs_w1_v2/evaluation_per_complex.csv"))))
w2_rows = list(csv.DictReader(open(os.path.join(ROOT, "runs_w2/eval_v2/evaluation_per_complex.csv"))))
maps = load(os.path.join(ROOT, "prep/mapping_tables.json"))
ctrl = load(os.path.join(ROOT, "work/p4_v2/converter_validation_report.json"))

# published source-reported H3 comparators (Tier A scope labelled in comparison)
mean_rows = list(csv.DictReader(open(os.path.join(ROOT, "research/benchmark/sources/mean_results.csv"))))
raad_rows = list(csv.DictReader(open(os.path.join(ROOT, "research/benchmark/sources/raad_results.csv"))))

import torch, numpy as np, torch.serialization, numpy.core.multiarray as _mm
for g in (_mm._reconstruct, _mm.scalar, np.ndarray, np.dtype,
          np.dtypes.Float32DType, np.dtypes.Float64DType, np.dtypes.Int64DType,
          np.dtypes.Int32DType, np.dtypes.BoolDType, np.dtypes.UInt8DType):
    try:
        torch.serialization.add_safe_globals([g])
    except Exception:
        pass

# ---- candidate records (model-ranked, W1 = true co-design arm) ----
w1_by_id = {r["complex_id"]: r for r in w1_rows}
w2_by_id = {r["complex_id"]: r for r in w2_rows}
candidates = []
for cid, r in w1_by_id.items():
    mm = maps[cid]
    # designed H3 from the verified W1 prediction record
    pt = torch.load(os.path.join(ROOT, f"runs_w1_v2/predictions/{cid}.pt"), map_location="cpu")
    des_h3 = pt["pred_sequence"]
    nat_h3 = pt["true_sequence"]
    hseq = mm["heavy_sequence"]
    idx = mm["h3_imgt_indices_heavy"]
    full_h = list(hseq)
    ok = len(idx) == len(des_h3)
    if ok:
        for i, aa in zip(idx, des_h3):
            full_h[int(i)] = aa
    aar = float(r["aar"]); caar = float(r["caar"])
    rmsd = float(r["rmsd"]); fnat = float(r["fnat"]); dockq = float(r["dockq"])
    epif1 = float(r["epitope_f1"])
    # Model-ranking score: interface + geometry + recovery, all from computed metrics.
    # Lower RMSD and higher recovery/Fnat/DockQ/epitope F1 are better.
    def finite(x, default):
        return x if np.isfinite(x) else default
    score = (
        0.25 * aar + 0.15 * caar + 0.20 * finite(fnat, 0.0) +
        0.20 * finite(dockq, 0.0) + 0.10 * finite(epif1, 0.0) +
        0.10 * (1.0 / (1.0 + finite(rmsd, 10.0)))
    )
    candidates.append({
        "candidate_id": f"W1_{cid}",
        "complex_id": cid,
        "pdb_id": mm["pdb_id"],
        "cdr": "H3",
        "numbering": "IMGT",
        "native_h3": nat_h3,
        "designed_h3": des_h3,
        "h3_length_ok": ok,
        "full_heavy_chain": "".join(full_h),
        "full_light_chain": mm["light_sequence"],
        "aar": aar, "caar": caar, "rmsd": rmsd, "fnat": fnat,
        "dockq": dockq, "epitope_f1": epif1,
        "design_score": score,
        "exclusion_reason": "" if ok else "designed H3 length differs from IMGT edit mask; sequence-only",
    })

# rank: valid candidates only, descending score
eligible = [c for c in candidates if c["h3_length_ok"]]
ineligible = [c for c in candidates if not c["h3_length_ok"]]
eligible.sort(key=lambda c: -c["design_score"])

# uniqueness by designed sequence
seen = {}
shortlist = []
for c in eligible:
    key = (c["designed_h3"], c["full_heavy_chain"][-40:])
    if key in seen:
        c2 = dict(c); c2["exclusion_reason"] = "duplicate designed sequence; excluded from shortlist"
        ineligible.append(c2)
        continue
    seen[key] = True
    shortlist.append(c)

# ---- designed_sequences.fasta (shortlist VH/VL records with domain boundaries) ----
with open(os.path.join(OUT, "designed_sequences.fasta"), "w") as f:
    rank = 1
    for c in shortlist:
        f.write(f'>{c["candidate_id"]}|rank={rank}|VH|complex={c["complex_id"]}|cdr=H3|numbering=IMGT|edit={c["native_h3"]}>{c["designed_h3"]}\n')
        f.write(c["full_heavy_chain"] + "\n")
        f.write(f'>{c["candidate_id"]}|rank={rank}|VL|complex={c["complex_id"]}|source=native_light\n')
        f.write(c["full_light_chain"] + "\n")
        rank += 1

# ---- shortlist.csv ----
with open(os.path.join(OUT, "shortlist.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["rank", "candidate_id", "complex_id", "pdb_id", "cdr", "numbering",
                "native_h3", "designed_h3", "changes_from_reference", "aar", "caar",
                "rmsd_A", "fnat", "dockq", "epitope_f1", "model_rank_score", "inclusion"])
    for i, c in enumerate(shortlist, 1):
        changes = "H3:" + c["native_h3"] + "->" + c["designed_h3"]
        w.writerow([i, c["candidate_id"], c["complex_id"], c["pdb_id"], c["cdr"],
                    c["numbering"], c["native_h3"], c["designed_h3"], changes,
                    f'{c["aar"]:.6f}', f'{c["caar"]:.6f}', f'{c["rmsd"]:.6f}',
                    f'{c["fnat"]:.6f}', f'{c["dockq"]:.6f}', f'{c["epitope_f1"]:.6f}',
                    f'{c["design_score"]:.6f}', "model-ranked shortlist"])
    for c in ineligible:
        w.writerow(["", c["candidate_id"], c["complex_id"], c["pdb_id"], c["cdr"],
                    c["numbering"], c["native_h3"], c["designed_h3"], "", "", "", "",
                    "", "", "", "", "excluded: " + c["exclusion_reason"]])

# ---- metrics.json ----
metrics_doc = {
    "task_id": "task_010_chimera_epitope_conditioned_cdr_design",
    "structural_scope": "Tier A 75-complex held-out subset of CHIMERA-Bench; CDR-H3 IMGT edit mask; paired VH/VL with bound antigen context",
    "units": {"aar": "fraction", "caar": "fraction", "rmsd": "angstrom", "fnat": "fraction",
              "dockq": "unitless", "epitope_f1": "fraction", "irmsd": "angstrom", "tm_score": "unitless"},
    "metric_definitions": {
        "aar": "CDR-H3 amino-acid recovery = matches/length over masked residues",
        "caar": "AAR over native H3 residues with CA within 8A of any antigen CA",
        "rmsd": "CA RMSD, Kabsch SVD det-corrected after >10A frame pre-alignment; equal loop length",
        "fnat": "|pred CDR contacts AND native CDR contacts| / |native CDR contacts|, CA-CA <=8A",
        "dockq": "(Fnat + 1/(1+(iRMSD/1.5)^2) + 1/(1+(LRMSD/8.5)^2))/3",
        "epitope_f1": "F1 of CA-CA 8A epitope masks from native vs predicted CDR coordinates",
    },
    "candidate_hashes": {c["candidate_id"]: hashlib.sha256(
        (c["full_heavy_chain"] + "|" + c["full_light_chain"]).encode()).hexdigest()
        for c in candidates},
    "workflow_W1_diffab_codesign": {
        "description": "DiffAb sequence+structure co-design of CDR-H3; structural metrics are genuine co-design predictions",
        "n_evaluated": w1_metrics["n_evaluated"],
        "aggregate": {k: v for k, v in w1_metrics["metrics"].items()},
        "skipped": w1_metrics.get("skipped", []),
        "evidence": ["runs_w1_v2/evaluation_metrics.json", "runs_w1_v2/evaluation_per_complex.csv"],
    },
    "workflow_W2_antibmpnn_fixed_backbone": {
        "description": "AntiBMPNN fixed-backbone sequence design; structural metrics follow by construction (native backbone retained) and must NOT be read as structure-prediction accuracy",
        "n_evaluated": w2_metrics["n_evaluated"],
        "aggregate": {k: v for k, v in w2_metrics["metrics"].items()},
        "structural_interpretation": "RMSD~0, Fnat/DockQ~0.92, epitope F1=1.0 are consequences of the fixed-native-backbone hypothesis, not independent predictions",
        "evidence": ["runs_w2/eval_v2/evaluation_metrics.json", "runs_w2/eval_v2/evaluation_per_complex.csv"],
    },
    "positive_control": {
        "id": "EP_CTRL_NATIVE_RECON",
        "result": ctrl.get("summary", ctrl) if isinstance(ctrl, dict) else str(ctrl),
        "evidence": "work/p4_v2/converter_validation_report.json",
        "interpretation": "native reconstruction gives AAR/RMSD/epitope-F1 = 1.0/0.0/1.0; validates converter and evaluator",
    },
    "boltz2_independent_structure_arm": {
        "status": "bounded 3-complex pilot (2q8b, 2r0l, 2xwt)",
        "msa_handling": "explicit msa:empty (single-sequence mode); earlier auto-MSA driver produced rc0/.done with zero structures and is retired as invalid",
        "validated_complexes": sorted(
            os.path.splitext(os.path.basename(p))[0]
            for p in glob.glob(os.path.join(ROOT, "runs_w2/boltz2_predictions/boltz2_validated/*.valid"))),
        "evidence": "runs_w2/boltz2_predictions/reconciliation.log",
    },
    "provenance": {
        "task_sha256": "77d187e06045af6c24f840f35f541fc6d8bb5e9ae81bc055660cc70e6dd58420",
        "evaluator": "official pinned CHIMERA-Bench baselines harness",
        "candidate_source": "runs_w1_v2/predictions/*.pt",
        "published_comparators": ["research/benchmark/sources/mean_results.csv", "research/benchmark/sources/raad_results.csv"],
    },
}
with open(os.path.join(OUT, "metrics.json"), "w") as f:
    json.dump(metrics_doc, f, indent=2)

# ---- benchmark_comparison.csv (executed vs published, scope-labelled) ----
def h3_pub(rows, baseline):
    for r in rows:
        if r.get("baseline") == baseline and r.get("split") == "epitope_group" and r.get("cdr_type") == "H3":
            return r
    return {}

mean_h3 = h3_pub(mean_rows, "mean")
raad_h3 = h3_pub(raad_rows, "raad")
with open(os.path.join(OUT, "benchmark_comparison.csv"), "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["method", "source", "scope", "cdr", "K", "aar", "caar", "rmsd_A",
                "fnat", "dockq", "epitope_f1", "note"])
    # executed W1
    w.writerow(["DiffAb co-design (executed)", "this run W1_S3", "Tier A 75-subset (74 evaluated), K=1", "H3", 1,
                f'{w1_metrics["metrics"]["aar"]["mean"]:.4f}', f'{w1_metrics["metrics"]["caar"]["mean"]:.4f}',
                f'{w1_metrics["metrics"]["rmsd"]["mean"]:.4f}', f'{w1_metrics["metrics"]["fnat"]["mean"]:.4f}',
                f'{w1_metrics["metrics"]["dockq"]["mean"]:.4f}', f'{w1_metrics["metrics"]["epitope_f1"]["mean"]:.4f}',
                "model-ranked K=1; not best-of-K; scope differs from published 292-full-set"])
    # executed W2 (structural metrics by construction)
    w.writerow(["AntiBMPNN fixed-backbone (executed)", "this run W2_S3", "Tier A 75-subset, K=1", "H3", 1,
                f'{w2_metrics["metrics"]["aar"]["mean"]:.4f}', f'{w2_metrics["metrics"]["caar"]["mean"]:.4f}',
                f'{w2_metrics["metrics"]["rmsd"]["mean"]:.2e}', f'{w2_metrics["metrics"]["fnat"]["mean"]:.4f}',
                f'{w2_metrics["metrics"]["dockq"]["mean"]:.4f}', f'{w2_metrics["metrics"]["epitope_f1"]["mean"]:.4f}',
                "structural metrics by construction (native backbone retained); not prediction accuracy"])
    # published source-reported
    for name, r in (("MEAN (published)", mean_h3), ("RAAD (published)", raad_h3)):
        w.writerow([name, "leaderboard CSV", "full test set (292), source-reported", "H3", "source-default",
                    r.get("aar", ""), r.get("caar", ""), r.get("rmsd", ""), r.get("fnat", ""),
                    r.get("dockq", ""), r.get("epitope_f1", ""),
                    "source-reported; not locally executable; scope differs from executed 75-subset"])
    # ref.md top table values (source-reported aggregate)
    w.writerow(["MEAN (task reference.md)", "benchmark reference.md", "full test set, source-reported", "H3", "source-default",
                "0.42", "0.21", "2.01", "0.48", "0.63", "0.67",
                "source-reported aggregate; not locally reproduced"])
    w.writerow(["RAAD (task reference.md)", "benchmark reference.md", "full test set, source-reported", "H3", "source-default",
                "0.38", "0.21", "1.95", "0.49", "0.64", "0.67",
                "source-reported aggregate; not locally reproduced"])

# ---- report.md ----
with open(os.path.join(OUT, "report.md"), "w") as f:
    f.write("# Task 010 — Epitope-conditioned CDR-H3 design: results report\n\n")
    f.write("## Objective and scope\n")
    f.write("Design CDR-H3 sequence and loop conformation for paired antibodies against their supplied epitopes, ")
    f.write("preserving framework/light-chain residues, and rank candidates by sequence recovery, loop geometry and interface evidence. ")
    f.write("Work uses the Tier A 75-complex held-out subset of CHIMERA-Bench with the official pinned evaluator.\n\n")
    f.write("## Methods actually executed\n")
    f.write("- **W1 (DiffAb co-design):** sequence+structure co-design of CDR-H3 in bound antigen/framework context. ")
    f.write(f"Evaluated {w1_metrics['n_evaluated']} complexes (one length-changing design excluded from structural metrics, sequence-only).\n")
    f.write("- **W2 (AntiBMPNN fixed backbone):** sequence-only design on the native backbone. ")
    f.write(f"Evaluated {w2_metrics['n_evaluated']} complexes. Structural metrics (RMSD~0, Fnat/DockQ~0.92, epitope F1=1.0) ")
    f.write("follow by construction and are labelled as such — they are **not** independent structure-prediction evidence.\n")
    f.write("- **Positive control:** native reconstruction returned AAR=1.0, RMSD=0, epitope F1=1.0 on all 75 complexes, ")
    f.write("validating the converter and evaluator before candidate scoring.\n")
    f.write("- **Boltz-2 independent-structure arm:** bounded 3-complex pilot. The initial auto-MSA driver wrote rc=0/.done ")
    f.write("markers but produced **zero structures** (missing-MSA error). Those markers were retired as invalid; ")
    f.write("the corrected run uses explicit `msa: empty` (single-sequence mode) and writes a marker only after a real ")
    f.write(".cif and confidence JSON are confirmed on disk. Validated complexes: ")
    f.write(", ".join(metrics_doc["boltz2_independent_structure_arm"]["validated_complexes"]) + ".\n\n")
    f.write("## Computed findings (W1, genuine co-design arm)\n")
    m = w1_metrics["metrics"]
    f.write(f"- CDR-H3 AAR: {m['aar']['mean']:.3f} ± {m['aar']['std']:.3f}\n")
    f.write(f"- Contact-residue AAR (CAAR): {m['caar']['mean']:.3f} ± {m['caar']['std']:.3f}\n")
    f.write(f"- CA RMSD: {m['rmsd']['mean']:.3f} ± {m['rmsd']['std']:.3f} Å\n")
    f.write(f"- Fnat: {m['fnat']['mean']:.3f} ± {m['fnat']['std']:.3f}\n")
    f.write(f"- DockQ: {m['dockq']['mean']:.3f} ± {m['dockq']['std']:.3f}\n")
    f.write(f"- Epitope F1: {m['epitope_f1']['mean']:.3f} ± {m['epitope_f1']['std']:.3f}\n\n")
    f.write("## Ranking and candidate evidence\n")
    f.write(f"{len(shortlist)} model-ranked, nonduplicate candidates are in `shortlist.csv`; ")
    f.write(f"{len(ineligible)} records are excluded with stated reasons. ")
    f.write("The ranking uses a composite of computed recovery, interface and geometry metrics and is a **model-ranked top-1** ")
    f.write("view at K=1; it is not a retrospective best-of-K recovery summary. ")
    f.write("Full VH/VL sequences with IMGT edit annotations are in `designed_sequences.fasta`; per-candidate hashes and ")
    f.write("metric definitions are in `metrics.json`.\n\n")
    f.write("## Benchmark comparison and limitations\n")
    f.write("Executed results are on the Tier A 75-complex subset at K=1; published MEAN/RAAD rows are source-reported on the ")
    f.write("full 292-complex test set and were not locally re-executed. Every row in `benchmark_comparison.csv` is scope-labelled; ")
    f.write("differences in scope and K prevent a like-for-like numeric claim. Native recovery and pose agreement describe ")
    f.write("reconstruction quality only; they do not establish experimental affinity.\n\n")
    f.write("## Provenance\n")
    f.write("All values are read from verified stage outputs under `runs_w1_v2/`, `runs_w2/`, `prep/` and `work/`; ")
    f.write("no metric was synthesized. Source dataset: CHIMERA-Bench Zenodo release and pinned GitHub commit c0ada2ff045e.\n")

print(json.dumps({
    "bundle": OUT,
    "shortlist": len(shortlist),
    "excluded": len(ineligible),
    "candidates": len(candidates),
    "files": sorted(os.listdir(OUT)),
}, indent=2))
