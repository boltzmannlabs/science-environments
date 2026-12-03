#!/usr/bin/env python3
"""Build the tnfrsf9_results bundle from verified run_001 artifacts."""
import csv, hashlib, json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "results", "tnfrsf9_results")
os.makedirs(OUT, exist_ok=True)
def sha(b): return hashlib.sha256(b.encode()).hexdigest()[:12]

VH = "EVQLVQSGAEVKKPGESLRISCKGSGYSFSTYWISWVRQMPGKGLEWMGKIYPGDSYTNYSPSFQGQVTISADKSISTAYLQWSSLKASDTAMYYCARGYGIFDYWGQGTLVTVSS"
VL = "SYELTQPPSVSVSPGQTASITCSGDNIGDQYAHWYQQKPGQSPVLVIYQDKNRPSGIPERFSGSNSGNTATLTISGTQAMDEADYYCATYTGFGSLAVFGGGTKLTVLG"
NATIVE = {"hcdr1": "GYSFSTYW", "hcdr2": "IYPGDSYT", "hcdr3": "ARGYGIFDY"}
POS = {"hcdr1": (25, 33), "hcdr2": (50, 58), "hcdr3": (96, 105)}
def build_vh(h1, h2, h3):
    s = list(VH)
    for r, seq in (("hcdr1", h1), ("hcdr2", h2), ("hcdr3", h3)):
        a, b = POS[r]; assert len(seq) == b - a; s[a:b] = list(seq)
    return "".join(s)

import pandas as pd
rows = []
for scope in ("hcdr3_only", "hcdr123"):
    df = pd.read_csv(os.path.join(ROOT, "runs", scope, "results_manual.csv"))
    loss_cols = [c for c in df.columns if c.startswith("ce_loss")]
    df["loss"] = df[loss_cols].mean(axis=1)
    for i, r in df.iterrows():
        h1 = r["hcdr1"] if scope == "hcdr123" else NATIVE["hcdr1"]
        h2 = r["hcdr2"] if scope == "hcdr123" else NATIVE["hcdr2"]
        h3 = r["hcdr3"]
        rows.append({"scope": scope, "sample_idx": int(i), "HCDR1": h1, "HCDR2": h2, "HCDR3": h3,
                     "loss": float(r["loss"]), "VH": build_vh(h1, h2, h3)})
allc = pd.DataFrame(rows)
dedup = allc.sort_values("loss").drop_duplicates(["HCDR1", "HCDR2", "HCDR3"], keep="first")

scrmsd = {r["label"]: r for r in json.load(open(os.path.join(ROOT, "raw/scrmsd.json")))}
# candidate ID -> structural model tag (as-submitted, relabelled where applicable)
# Map structural model tags by actual submitted CDR sequence (not by rank): the
# folded set contains hcdr123_rank2 (GYTFSNYW/ARGEGVFDY) and hcdr123_rank3
# (GYTFTDYW/ARGEGVFDY); hcdr123_rank1 (GYTFTNYW) was never folded because its
# submission carried the hcdr3_only_rank3 sequence (see raw/fold_set.json).
struct_tag = {}
for tag in ["hcdr3_only_rank1", "hcdr3_only_rank2", "hcdr3_only_rank3",
            "hcdr3_only_rank3_replicate", "hcdr123_rank2", "hcdr123_rank3"]:
    f = next(x for x in json.load(open(os.path.join(ROOT, "raw/fold_set.json"))) if x["id"] == tag)
    struct_tag.setdefault((f["h1"], f["h2"], f["h3"]), tag)
    if tag == "hcdr3_only_rank3_replicate":
        continue  # replicate: keep the primary rank3 tag as the canonical attribution

shortlist = [{
    "candidate_id": "reference_utomilumab", "rank": 0, "scope": "reference",
    "HCDR1": NATIVE["hcdr1"], "HCDR2": NATIVE["hcdr2"], "HCDR3": NATIVE["hcdr3"],
    "mutations_vs_reference": 0, "independent_loss": "",
    "aar_hcdr1": 1.0, "aar_hcdr2": 1.0, "aar_hcdr3": 1.0,
    "structural_model": "reference_utomilumab",
    **{f"scrmsd_{k}": scrmsd["reference_utomilumab"][k] for k in ("HCDR1","HCDR2","HCDR3","HCDR123","Fv")},
    "seq_match": True, "exclusion_reason": "", "seq_hash": sha(VH),
}]
for scope in ("hcdr3_only", "hcdr123"):
    top = dedup[dedup.scope == scope].sort_values("loss").head(10)
    for rank, (_, r) in enumerate(top.iterrows(), 1):
        muts = sum(sum(x != y for x, y in zip(g, NATIVE[k])) for k, g in
                   (("hcdr1", r.HCDR1), ("hcdr2", r.HCDR2), ("hcdr3", r.HCDR3)))
        tag = struct_tag.get((r.HCDR1, r.HCDR2, r.HCDR3), "")
        sm = scrmsd.get(tag, {})
        aarvals = {}
        for k, g in (("hcdr1", r.HCDR1), ("hcdr2", r.HCDR2), ("hcdr3", r.HCDR3)):
            aarvals[k] = round(sum(x == y for x, y in zip(g, NATIVE[k])) / len(NATIVE[k]), 4)
        rec = {"candidate_id": f"{scope}_rank{rank}", "rank": rank, "scope": scope,
               "HCDR1": r.HCDR1, "HCDR2": r.HCDR2, "HCDR3": r.HCDR3,
               "mutations_vs_reference": muts, "independent_loss": round(r.loss, 4),
               **{f"aar_{k}": aarvals[k] for k in ("hcdr1","hcdr2","hcdr3")},
               "structural_model": tag}
        for k in ("HCDR1","HCDR2","HCDR3","HCDR123","Fv"):
            rec[f"scrmsd_{k}"] = sm.get(k, "")
        rec["seq_match"] = sm.get("seq_match", "")
        rec["exclusion_reason"] = ""
        rec["seq_hash"] = sha(r.VH)
        shortlist.append(rec)

short_path = os.path.join(OUT, "shortlist.csv")
with open(short_path, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(shortlist[0].keys())); w.writeheader(); w.writerows(shortlist)

with open(os.path.join(OUT, "designed_sequences.fasta"), "w") as f:
    f.write(">reference_utomilumab scope=reference rank=0 mutations=0 hash=" + sha(VH) + " | VH_var(1-116)+VL_var(1-109)\n")
    f.write(VH + "\n" + VL + "\n")
    for c in shortlist[1:]:
        vh = build_vh(c["HCDR1"], c["HCDR2"], c["HCDR3"])
        f.write(f">{c['candidate_id']} scope={c['scope']} rank={c['rank']} mutations={c['mutations_vs_reference']} hash={c['seq_hash']} | VH_var(1-116)+VL_var(1-109)\n")
        f.write(vh + "\n" + VL + "\n")

aar3 = json.load(open(os.path.join(ROOT, "raw/hcdr3_only_aar_manual.json")))
aar123 = json.load(open(os.path.join(ROOT, "raw/hcdr123_aar_manual.json")))
metrics = {
  "task_id": "task_017_tnfrsf9_igdesign_cdr_redesign",
  "run_id": "run_001_subagent_20261128T051639Z",
  "target": "human TNFRSF9 / 4-1BB, exact supplied reference construct",
  "reference_antibody": "Utomilumab",
  "construct": "paired VH (116 aa variable domain) + lambda VL (109 aa variable domain), antigen-conditioned",
  "chain_residue_map": {"6MI2": {"A": "VH", "B": "lambda VL", "C": "antigen (canonical)", "D/E/F": "separate ASU copies, not mixed"}},
  "declared_edit_scopes": ["hcdr3_only", "hcdr123"],
  "cdr_boundaries_0based_within_var_domain": {"HCDR1": [25,32], "HCDR2": [50,57], "HCDR3": [96,104]},
  "protected_residues": ["entire VL", "all VH framework outside declared mask", "native loop lengths", "antigen identity/extracellular construct", "fixed backbone"],
  "atoms": "CA", "alignment": "single Kabsch fit on Fv framework CA (all Fv except VH CDR1/2/3), applied to full coordinates",
  "structural_units": "Angstrom", "structural_direction": "lower is better",
  "predictor": {"name":"ColabFold alphafold2_multimer_v3 via Boltzmann Multimer_Structure_Prediction",
                "models":5,"templates":False,"rank":"rank_001","scope":"own protocol, NON-COMPARABLE to released predictor rows"},
  "sampling": {"per_scope_samples":100,"split":"10 decoding orders x 10 PMNN x 1 LM","seed":0,
               "temperatures":{"pmnn":0.5,"lm":0.5},"dtype":"fp16","1_shot_rule":"sample index 0 declared in advance",
               "best_of_100_rule":"max over the 100 samples, reported separately"},
  "candidate_count": {"hcdr3_only_distinct": int(dedup[dedup.scope=="hcdr3_only"].shape[0]),
                      "hcdr123_distinct": int(dedup[dedup.scope=="hcdr123"].shape[0])},
  "selection_criteria": "prospective: dedupe by CDR triple, rank by IgDesign independent cross-entropy (mean over designed CDRs, lower better); structural metrics descriptive own-protocol context; no affinity claim",
  "recovery": {"hcdr3_only": {"one_shot": aar3["one_shot"], "best_of_100_per_cdr_max": aar3["best_of_100_per_cdr_max"], "n": aar3["n_samples"]},
               "hcdr123": {"one_shot": aar123["one_shot"], "best_of_100_per_cdr_max": aar123["best_of_100_per_cdr_max"],
                           "best_single_sample": aar123["best_sample"]["total_aar"], "n": aar123["n_samples"]}},
  "structural_consistency": scrmsd,
  "released_source_reported_values": {
     "ABB2": {"HCDR1":0.2646,"HCDR2":0.3260,"HCDR3":0.4191,"HCDR123":0.3459,"Fv":0.3546},
     "ABB3": {"HCDR1":0.4546,"HCDR2":0.3979,"HCDR3":0.7384,"HCDR123":0.5596,"Fv":0.4268},
     "ABB3-LM": {"HCDR1":0.4905,"HCDR2":0.4455,"HCDR3":0.8773,"HCDR123":0.6462,"Fv":0.4578},
     "ESMFold": {"HCDR1":0.9242,"HCDR2":0.7900,"HCDR3":1.9720,"HCDR123":1.3686,"Fv":1.1179}},
  "provenance": {"source_csv_sha256":"5b805d1ee43902b4f0a8520085fb1c2921776f4d8620b70ff046789b4525619c",
                 "reference_pdb_sha256":"13bfd67747ff4e9e2fe978c72218b8bc59b06979a7189f5464962450fa847530",
                 "igdesign_commit":"70431eef0afaf0496d7d84e22dfdc1980ec9e70e",
                 "checkpoint":"igdesign_acvr2b_holdout.ckpt (generality undocumented; recovered native sequences in this construct)"},
  "candidate_hashes": {c["candidate_id"]: c["seq_hash"] for c in shortlist},
  "separate_value_classes": {"computed": ["recovery","structural_consistency","candidate_losses"],
     "source_reported_context_only": ["released_source_reported_values"],
     "unavailable": ["matched ABB2/ABB3/ABB3-LM/ESMFold reproduction","experimental affinity/function"]},
  "limitations": ["fp16 inference required by GPU memory; not asserted fp32-equivalent",
     "only cached checkpoint named acvr2b_holdout; target specificity undocumented",
     "own AF2 protocol is not absolute-comparable to released predictor rows",
     "computational recovery and scRMSD do not establish experimental affinity or activity"]
}
with open(os.path.join(OUT, "metrics.json"), "w") as f: json.dump(metrics, f, indent=2)

# benchmark_comparison.csv
bc = []
released = metrics["released_source_reported_values"]
for pred, vals in released.items():
    for region, v in vals.items():
        bc.append({"endpoint_id":"E05","scope_budget":"reference control","cdr_or_region":region,"predictor":pred,
          "value":v,"units":"Angstrom","direction":"lower","source_class":"released_source_reported",
          "source_scope":"source-reported positive-control row (reference antibody own score)","n":"",
          "mean_aar":"","max_aar":"","n_full_recovery":"","reference_control_value":"","candidate_value":"",
          "matched_status":"not_applicable","comparability_reason":"Released context only; not reproduced under a matched predictor in this run."})
for scope, obj in (("hcdr3", aar3), ("hcdr123", aar123)):
    for rule, key in (("1-shot","one_shot"),("best-of-100","best_of_100_per_cdr_max")):
        for cdr, v in obj[key].items():
            if cdr == "total": continue
            bc.append({"endpoint_id":"E03" if rule=="1-shot" else "E04","scope_budget":f"{scope} {rule}",
              "cdr_or_region":cdr.upper(),"predictor":"IgDesign fp16","value":round(v,4),"units":"fraction","direction":"higher",
              "source_class":"main_computed_candidate","source_scope":"masked native reconstruction, native retained in evaluator",
              "n":obj["n_samples"],"n_semantics":"sampling pool (one-shot value is declared index-0 sample from this pool)",
              "mean_aar":round(v,4),"max_aar":round(v,4),"n_full_recovery":"",
              "reference_control_value":1.0,"candidate_value":round(v,4),"matched_status":"matched",
              "comparability_reason":"Native sequence retained in evaluator; 1-shot and best-of-100 kept separate."})
for tag, r in scrmsd.items():
    for region in ("HCDR1","HCDR2","HCDR3","HCDR123","Fv"):
        isref = tag == "reference_utomilumab"
        bc.append({"endpoint_id":"E05","scope_budget":"own protocol","cdr_or_region":region,
          "predictor":"AF2-multimer v3 (ColabFold)","value":r[region],"units":"Angstrom","direction":"lower",
          "source_class":"main_recomputed_control" if isref else "main_computed_candidate",
          "source_scope":"antigen-free paired Fv, no templates, CA, framework Kabsch","n":1,
          "mean_aar":"","max_aar":"","n_full_recovery":"","reference_control_value":scrmsd["reference_utomilumab"][region],
          "candidate_value":"" if isref else r[region],
          "matched_status":"matched","comparability_reason":f"Own protocol, NON-COMPARABLE to released predictor rows; sequence_match={r['seq_match']}."})
fields=list(bc[0].keys())
if "n_semantics" not in fields: fields.insert(fields.index("n")+1,"n_semantics")
with open(os.path.join(OUT,"benchmark_comparison.csv"),"w",newline="") as f:
    w=csv.DictWriter(f,fieldnames=fields)
    w.writeheader()
    for row in bc:
        row.setdefault("n_semantics","")
        w.writerow(row)

print("shortlist rows", len(shortlist))
print("candidate distinct", metrics["candidate_count"])
print("benchmark rows", len(bc))
print("written to", OUT)
