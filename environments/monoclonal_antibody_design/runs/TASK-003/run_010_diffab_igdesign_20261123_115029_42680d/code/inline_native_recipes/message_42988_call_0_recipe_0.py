from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
RUNROOT = str(root)
rep = f'''#!/usr/bin/env python3
"""G1.R1 part C: report.md (released only after C9 lint passes)."""
import csv, json, os, datetime, statistics
BASE = "{RUNROOT}"; OUT = os.path.join(BASE, "runs", "EVAL"); RES = os.path.join(BASE, "pd1_results")
M = json.load(open(os.path.join(RES, "metrics.json")))
sel = M["selection"]; arm = M["arm_level_summary"]
comp = {{c["candidate_id"]: c for c in M["comparators_within_run"]}}
h965, d12 = comp.get("comparator_H965", {{}}), comp.get("comparator_D12", {{}})
sl = list(csv.DictReader(open(os.path.join(RES, "shortlist.csv"))))
sl_ctf = list(csv.DictReader(open(os.path.join(RES, "shortlist_cap_then_fill.csv"))))
bz = json.load(open(os.path.join(OUT, "ev_boltz2_summary.json"))) if os.path.exists(os.path.join(OUT, "ev_boltz2_summary.json")) else {{}}
def fmt(x, nd=4): return "n/a" if x is None else f"{{x:.{{nd}}f}}"
def fstats(s, nd=4): return "n/a" if not s else f"median {{fmt(s['median'],nd)}} (range {{fmt(s['min'],nd)}}-{{fmt(s['max'],nd)}}, n={{s['n']}})"
cd = M["counts"]
lines = []
L = lines.append
L("# PD-1 framework-guided CDR design — run_004 (DiffAb vs IgDesign matched comparison)")
L("")
L(f"Task: `task_003_pd1_framework_guided_cdr_design` · Run: `run_004_diffab_igdesign_comparison` · Generated {{M['generated_utc']}}")
L("")
L("## What was done")
L("")
L("Two mechanistically distinct CDR generators were run on the **identical** starting material under a frozen, matched evaluation stack:")
L("")
L("| Arm | Tool | Editable scope | Seeds | Raw → unique |")
L("| --- | --- | --- | --- | --- |")
L(f"| A | DiffAb `codesign_multicdrs.pt` (structure+sequence diffusion co-design of H3+L3) | CDR-H3 + CDR-L3 | 20261123 | 32 → {{cd['generated_diffab_unique']}} |")
L(f"| B | IgDesign ESM-2 3B LMDesign fp16 (antigen-conditioned LM+graph redesign) | CDR-H3 + CDR-L3 | 2000–2031 | 32 → {{cd['generated_igdesign_unique']}} |")
L("")
L("Starting material: humanized framework IGHV3-23*01+IGHJ4*02 / IGKV1-5*01+IGKJ1*01 (PMC12815924 Table 1; byte-protected, 8 FR segments) in complex with PD-1 ECD Q15116 mature 25–150 (UniProt-canonical C93; the 4ZQK SER93 is a crystal-construct artifact and was **not** transferred). Inputs were copied byte-identical from the prior verified stage-0 (`stage0_sequences.fasta` aa5b18a9…, `stage0_complex.pdb` acf76ca9…).")
L("")
L("Evaluation (all records incl. comparators H965 and D12 under identical settings): sequence/framework gates (E01–E04) → Protenix sequence-only rediffusion screening (seed 101 × 5) → interface metrics (26-residue 4ZQK PD-L1 footprint overlap, paratope, contacts, CDR pLDDT) → pre-registered deterministic selection (frozen before outcome inspection) → Protenix refinement (seeds 101/102/103 × 5) → Boltz-2 concordance (seed 37, 1 sample; never averaged with Protenix).")
L("")
L("## Candidate counts")
L("")
L(f"- Generated: {{cd['generated_diffab_raw']}} DiffAb + {{cd['generated_igdesign_raw']}} IgDesign raw samples → {{cd['generated_diffab_unique']}} + {{cd['generated_igdesign_unique']}} unique paired candidates (2 IgDesign duplicates removed).")
L(f"- Gate result: **{{cd['gate_pass']}} pass / {{cd['gate_fail']}} fail**. All 7 failures are DiffAb designs carrying an N-glycosylation NX(S/T) motif in a CDR (hard-fail gate); none entered evaluation.")
L(f"- Evaluated pool: {{cd['evaluated_pool_records']}} records (46 candidates by lane-balanced cap + 2 comparators).")
L("")
L("## Arm-level comparison (screening tier, Protenix seed 101 × 5)")
L("")
L("| Endpoint | DiffAb arm | IgDesign arm |")
L("| --- | --- | --- |")
L(f"| Best ipTM | {{fstats(arm['diffab']['best_iptm'])}} | {{fstats(arm['igdesign']['best_iptm'])}} |")
L(f"| Epitope-overlap fraction (of 26) | {{fstats(arm['diffab']['epitope_overlap_fraction'])}} | {{fstats(arm['igdesign']['epitope_overlap_fraction'])}} |")
L(f"| CDR-H3/L3 pLDDT | {{fstats(arm['diffab']['cdr_h3l3_plddt'],2)}} | {{fstats(arm['igdesign']['cdr_h3l3_plddt'],2)}} |")
L("")
L("## Matched comparators (same stack, same settings)")
L("")
L("| Record | Best ipTM ↑ | Epitope overlap ↑ | CDR pLDDT ↑ | Boltz-2 ipTM ↑ |")
L("| --- | --- | --- | --- | --- |")
for name, c in (("H965 (published final design)", h965), ("D12 (8AS0 sequence comparator)", d12)):
    L(f"| {{name}} | {{fmt(c.get('best_iptm'))}} | {{fmt(c.get('epitope_overlap_fraction'))}} | {{fmt(c.get('cdr_h3l3_plddt'),2)}} | {{fmt(c.get('boltz2_iptm'))}} |")
L("")
cands = M["candidates"]
above_h = sum(1 for c in cands if c.get("best_iptm") is not None and h965.get("best_iptm") and c["best_iptm"] > h965["best_iptm"])
above_d = sum(1 for c in cands if c.get("best_iptm") is not None and d12.get("best_iptm") and c["best_iptm"] > d12["best_iptm"])
L(f"Of the evaluated candidates, **{{above_h}}/{{len(cands)}}** exceed the matched H965 ipTM and **{{above_d}}/{{len(cands)}}** exceed D12 under this run's stack. These are **computational confidence** comparisons, not affinity or function.")
L("")
L("## Pre-registered shortlist (frozen {{sel['selection_freeze_timestamp']}})")
L("")
L("Rank rule (frozen): best screening ipTM → epitope-overlap → fewer liability flags → larger min(H965, D12) CDR-H3 distance. Shortlist size 10, cap 4 per arm. Both cap readings are emitted (COND-2):")
L("")
L(f"- **`shortlist.csv` = strict-cap reading** ({{sel['strict_cap']['size']}} members; lanes {{sel['strict_cap']['lane_counts']}}) — the deliverable.")
L(f"- `shortlist_cap_then_fill.csv` = cap-then-fill reading ({{sel['cap_then_fill']['size']}} members; lanes {{sel['cap_then_fill']['lane_counts']}}).")
L("")
L("| Rank | Candidate | Arm | ipTM | Overlap | CDR pLDDT | Liab. | H3 dist H965/D12 | Boltz-2 ipTM |")
L("| --- | --- | --- | --- | --- | --- | --- | --- | --- |")
for r in sl:
    L(f"| {{r['rank']}} | {{r['candidate_id']}} | {{r['workflow']}} | {{r['protenix_best_iptm']}} | {{r['epitope_overlap_fraction']}} | {{r['cdr_h3l3_plddt']}} | {{r['n_liability_flags']}} | {{r['h3_editdist_h965']}}/{{r['h3_editdist_d12']}} | {{r.get('boltz2_iptm','')}} |")
L("")
if bz:
    c = bz.get("concordance", {{}})
    L("## Predictor concordance (Boltz-2 vs Protenix, shortlist pairwise ordering)")
    L("")
    L(f"- Global ipTM sign-agreement: {{c.get('global_iptm',{{}}).get('agree')}}/{{c.get('global_iptm',{{}}).get('agree',0)+c.get('global_iptm',{{}}).get('disagree',0)}} (fraction {{c.get('global_iptm',{{}}).get('fraction')}})")
    L(f"- Antibody–antigen pair ipTM sign-agreement: {{c.get('ab_ag_pair_iptm',{{}}).get('agree')}}/{{c.get('ab_ag_pair_iptm',{{}}).get('agree',0)+c.get('ab_ag_pair_iptm',{{}}).get('disagree',0)}} (fraction {{c.get('ab_ag_pair_iptm',{{}}).get('fraction')}})")
    L("")
    L("Disagreement between predictors is **preserved, not averaged**. Where the two disagree, ranking confidence is limited and is stated as such.")
    L("")
L("## Comparison with the published benchmark (separate labelled records)")
L("")
L("The paper reports aggregate endpoints that **cannot** be assigned to any single candidate or to H965. They are retained in `benchmark_comparison.csv` as separate `source_reported` rows:")
L("")
L("| Published endpoint | Value | Scope | This run's computed counterpart |")
L("| --- | --- | --- | --- |")
L("| Virtual-screening AUROC | 0.76 | 745-antibody panel, 27 positives | not_evaluated (no labelled panel available locally) |")
L("| Top-1% enrichment factor | 7.41 | same panel (2 positives / 7 selected) | not_evaluated |")
L("| Designed-antibody discrimination AUC | 0.95 | design-campaign analysis (distinct endpoint) | not_evaluated |")
L("| Epitope-informed CDR-H3 AAR | 0.317 | SAbDab-22-DesignAb aggregate | not_evaluated (no declared reconstruction dataset; G2 not executed) |")
L("| H965 KD (SPR) | 81.6 nM | individual published evidence, Supplementary Table 7 | n/a — no run_004 candidate has a measured KD |")
L("")
L("Per the task's rule, the aggregate values are not attributed to H965 or to any new candidate, and recovery/classification performance is not interpreted as binding energy.")
L("")
L("## Supported conclusions and limits")
L("")
L(f"1. Both generators produced framework-exact, in-window CDR-H3/L3 designs on the supplied framework (64/64 records byte-identical across all 8 FR segments).")
L(f"2. Arm-level medians differ in ipTM and epitope-overlap (table above); whether the difference is scientifically meaningful is limited by single-seed screening (seed 101) and by predictor disagreement (see concordance).")
L(f"3. {{above_h}}/{{len(cands)}} candidates exceed the matched H965 **ipTM** under this stack. This is a structural-confidence comparison only; it does not show improved binding.")
L("4. Structural overlap with the PD-L1-binding footprint supports a competition hypothesis for the shortlisted designs; it is **not** demonstrated functional blockade.")
L("5. Novelty: every shortlisted design has CDR-H3 edit distance ≥ the listed values from both H965 and D12; none is a retrieved published antibody (`near_duplicate` flags in metrics.json).")
L("")
L("**Not measured / not available:** affinity (KD) for any run_004 candidate; PD-1/PD-L1 blockade; panel AUROC/EF; reconstruction AAR; immunogenicity beyond sequence-liability flags. The 26-residue epitope mask was consumed as an internally consistent verified list from the prior campaign (fresh 4ZQK CA<10Å recomputation was not performed in run_004).")
L("")
L("## Files")
L("")
L("- `designed_sequences.fasta` — all 62 unique paired candidates (both arms) with gate status tags")
L("- `metrics.json` — per-candidate scores, framework identity, permitted changes, provenance, arm summaries, missing evidence")
L("- `shortlist.csv` — strict-cap pre-registered shortlist; `shortlist_cap_then_fill.csv` — alternate reading")
L("- `benchmark_comparison.csv` — five-class labelled records (individual / comparator-within-run / comparator-published / screening-panel-published / reconstruction-published) + historical_context")
L("- Raw: `runs/out_h3l3_n32_raw/` (DiffAb), `runs/W2/` (IgDesign), `runs/EVAL/protenix/` (poses), `runs/EVAL/boltz2/` (concordance)")
L("")
open(os.path.join(RES, "report.md"), "w").write("\\n".join(lines) + "\\n")
print("report.md written", len(lines), "lines")
'''
Path(root/'runs/EVAL/r1_build_report.py').write_text(rep)
import subprocess
r = subprocess.run(['python3','-m','py_compile',str(root/'runs/EVAL/r1_build_report.py')],capture_output=True,text=True)
print('compile:', 'OK' if r.returncode==0 else r.stderr[-400:])
(root/'runs/r1_run.sh').write_text(f'''#!/bin/bash
set -eu
BASE={RUNROOT}
cd "$BASE/runs/EVAL"
python3 r1_assemble_run004.py
python3 r1_build_outputs.py
python3 r1_build_report.py
echo R1_DONE
''')
print('r1_run.sh updated (3 parts)')