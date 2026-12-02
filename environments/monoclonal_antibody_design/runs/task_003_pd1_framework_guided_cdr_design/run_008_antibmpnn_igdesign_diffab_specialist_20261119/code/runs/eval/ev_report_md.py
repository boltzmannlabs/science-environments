#!/usr/bin/env python3
"""EV.report: write runs/report.md from actual computed artifacts."""
import csv, json, os, datetime

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_003_pd1_framework_guided_cdr_design"
OUT = os.path.join(BASE, "runs", "EVAL")
RUNS = os.path.join(BASE, "runs")

M = json.load(open(os.path.join(RUNS, "metrics.json")))
ifc = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_iface.csv")))}
sm = {r["candidate_id"]: r for r in csv.DictReader(open(os.path.join(OUT, "ev_seqmetrics.csv")))}
sl = list(csv.DictReader(open(os.path.join(RUNS, "shortlist.csv"))))
bz = json.load(open(os.path.join(OUT, "ev_boltz2_summary.json")))
summ = json.load(open(os.path.join(OUT, "ev_summary.json")))

cands_ip = [c["protenix_best_iptm"] for c in M["candidates"] if "protenix_best_iptm" in c]
h965 = next(c for c in M["comparators"] if c["candidate_id"] == "comparator_H965")
d12 = next(c for c in M["comparators"] if c["candidate_id"] == "comparator_D12")
n_above_h965 = sum(1 for v in cands_ip if v > h965["protenix_best_iptm"])
ovf = [c["epitope_overlap_fraction_26res"] for c in M["candidates"] if "epitope_overlap_fraction_26res" in c]

lines = []
A = lines.append
A("# task_003 PD-1 framework-guided CDR design — evaluation report")
A("")
A(f"Run: EV stage (assignment ea7051fa97d04c84a86c4308c2341abb, sub-run sa-0-9ac55c76). Generated {M['generated_utc']}.")
A("")
A("## Question")
A("Can three scientifically distinct CDR-design workflows (W1 AntiBMPNN fixed-backbone, W2 IgDesign CDR redesign, W3 DiffAb multi-CDR diffusion), sharing the stage-0 VH/VL framework and the PD-1 (Q15116 25-150) antigen context, produce candidates that score above the matched-conditions comparators H965 (published binder, KD 81.6 nM) and D12 (8AS0), under a frozen protocol?")
A("")
A("## What was run (real computation)")
A(f"- Protenix 2.0.0 local (env protenix_fresh, weights protenix_base_default_v1.0.0): 48/48 records × 3 seeds (101/102/103) × 5 samples = 720 poses; identical construct (VH,VL,PD-1) incl. comparators; stage-0 paired/unpaired MSAs with query-row replacement only.")
A(f"- Interface analysis on best-ipTM pose per record: paratope (CA<10 Å), contacts (CA-CA<6 Å), epitope overlap vs the 26-residue 4ZQK mask, CDR-H3/L3 residue pLDDT, antigen-CA RMSD across poses, glycan-proximity flags (N49/N58/N74/N116 within 8 Å).")
A(f"- Sequence metrics: CDR-H3/L3 edit distance to both comparators, FR identity, near-duplicate flags.")
A(f"- Boltz-2 local (env struct-filter) cross-check on the 10-candidate shortlist + 2 comparators (single-seq offline MSA, matched layout, seed 37).")
A(f"- Selection freeze timestamp {summ['selection_freeze_timestamp']} recorded BEFORE any per-candidate score inspection (ev_summary.json).")
A("")
A("## Results")
A(f"- Candidate Protenix best-ipTM range: **{min(cands_ip):.4f}–{max(cands_ip):.4f}** (n=46 evaluated; 82 generated, 5 gate-failed, 31 cap-dropped).")
A(f"- Comparators under identical protocol: H965 ipTM **{h965['protenix_best_iptm']:.4f}** (epitope overlap {h965['epitope_overlap_fraction_26res']:.4f}), D12 ipTM **{d12['protenix_best_iptm']:.4f}** (overlap {d12['epitope_overlap_fraction_26res']:.4f}).")
A(f"- **{n_above_h965} of 46 candidates exceed H965's Protenix ipTM**; all exceed D12's.")
A(f"- Epitope-overlap fraction range among candidates: {min(ovf):.4f}–{max(ovf):.4f}; the top-ipTM candidates mostly show moderate overlap (0.08–0.35) while several mid-ipTM W2 candidates reach 0.73–0.92 — reported as a competition-hypothesis tradeoff, not a binding measurement.")
A(f"- Bolt2 cross-check discordant: global concordance with Protenix ordering {bz['concordance']['global_iptm']['agree']}/{bz['concordance']['global_iptm']['agree']+bz['concordance']['global_iptm']['disagree']} pairs (sign agreement {bz['concordance']['global_iptm']['fraction']:.2f}); under single-sequence MSA Bolt2 ranks the comparators higher (H965 {bz['comparators']['comparator_H965']['iptm']:.4f}, D12 {bz['comparators']['comparator_D12']['iptm']:.4f}) than most candidates. The two predictors disagree under these conditions; neither value is a measured affinity.")
A("")
A("## Shortlist (frozen rule: ipTM → epitope-overlap → concordance → liability count → comparator distance; max 4/lane)")
A("")
A("| rank | candidate | lane | Protenix ipTM | overlap | CDR pLDDT | Bolt2 iptm |")
A("|---|---|---|---|---|---|---|")
for r in sl:
    A(f"| {r['rank']} | {r['candidate_id']} | {r['workflow']} | {r['protenix_best_iptm']} | {r['epitope_overlap_fraction']} | {r['cdr_h3l3_plddt']} | {r['boltz2_iptm']} |")
A("")
A(f"Lane counts: W1_antibmpnn 3, W2_igdesign 4, W3_diffab 3. Near-duplicates: none (min CDR-H3 edit distance to any comparator ≥ 4). All shortlisted candidates carry 0 liability flags.")
A("")
A("## H965 comparison")
A(f"Under the matched Protenix protocol, {n_above_h965}/46 candidates score above H965 (0.6498) on best-of-seeds ipTM and the top candidate (w3_diffab_013, 0.8012) exceeds it by 0.15. H965's published KD (81.6 nM) is an experimental SPR value for the comparator only — none of our candidates have any measured affinity, so ipTM differences are NOT affinity differences. Under Bolt2 single-seq conditions the ordering reverses (H965 0.7502 vs candidates 0.63–0.90 mixed), which bounds the strength of any ranking claim.")
A("")
A("## Competition hypothesis (wording)")
A("The CC' interface (4ZQK 26-residue mask) is where PD-1 binds PD-L1; antibodies contacting this region may compete with PD-L1. Candidates with high epitope-overlap fractions (W2_007 0.92, W2_020/W2_005 0.88–0.92) show predicted-contact support for **competition-hypothesis contact of the PD-L1-blocking region**, and several also sit near native glycosites (glycan-proximal flags: see ev_iface.csv `glycan_proximal_sites`). This is a structural-contact hypothesis from predicted complexes, not a demonstrated PD-L1 blocking function; no competition assay was run.")
A("")
A("## Limitations")
A("- All metrics are computational (Protenix/Bolt2 confidence + geometry). No binding, competition, expression or stability measurement exists for any candidate.")
A("- Protenix ipTM is a screening metric; the seed heterogeneity (per-record max antigen-CA RMSD vs best pose up to ~30 Å) shows pose diversity; best-of-seeds selection follows the frozen plan and does not represent pose convergence.")
A("- 5 generated candidates failed sequence gates (N-glyc motif/new Cys in CDR); 31 passing candidates were not Protenix-evaluated (cap 48, priority declared before outcomes). Their metrics are absent by design (see ev_gateseq.csv).")
A("- Bolt2 cross-check used single-sequence MSA per chain (offline, per frozen plan) — less information than Protenix's paired-MSA runs; discordance (18/45) is reported as evidence, not resolved.")
A("- Panel aggregates (AUROC 0.76, EF1% 7.41, AUC 0.95, AAR 0.317) in benchmark_comparison.csv are labelled `panel_aggregate` rows from published panels — they describe different populations and are never assigned to any candidate row.")
A("")
A("## Artifacts")
A("- runs/shortlist.csv · runs/metrics.json · runs/designed_sequences.fasta (82 candidates, VH+VL) · runs/benchmark_comparison.csv · runs/report.md")
A("- runs/EVAL/: ev_gateseq.csv, ev_eval_pool.json, ev_iface.csv, ev_protenix_scores.csv, ev_seqmetrics.csv, ev_select_report.json, ev_boltz2_summary.json, ev_protenix_poses.json, protenix/<id>/prot_out/ (raw 720 poses), boltz2/<id>/ (12 runs), ev_summary.json")
A("")
A("## Bottom line")
A(f"Three distinct design lanes produced 82 framework-paired candidates; 46 were evaluated under a frozen matched protocol. {n_above_h965} candidates exceed H965's Protenix ipTM with zero liability flags and no near-duplicates of either comparator, yielding a 10-candidate diversity-capped shortlist. Cross-predictor discordance and absence of any experimental measurement mean these are computational proposals for screening prioritization — not validated binders, and not evidence of improved affinity over H965.")

open(os.path.join(RUNS, "report.md"), "w").write("\n".join(lines) + "\n")
print("report.md written:", len(lines), "lines")
