from pathlib import Path
import json,re,csv,datetime
base=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
# Parse DockQ outputs
p=base/'results/task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/raw/dockq'
res={}
for f in p.glob('*.txt'):
 m=re.search(r'DockQ ([\d.]+) Fnat ([\d.]+) iRMS ([\d.]+) LRMS ([\d.]+) Fnonnat ([\d.]+)',f.read_text())
 if m: res[f.stem]={'DockQ':float(m.group(1)),'Fnat':float(m.group(2)),'iRMS_A':float(m.group(3)),'LRMS_A':float(m.group(4)),'Fnonnat':float(m.group(5)),'tool':'DockQ.py (AbFlow repository)','settings':'-short -quiet -no_needle; model A vs native A, model B+C vs native B+C'}
(p/'dockq_results.json').write_text(json.dumps({'tool':'DockQ.py','results':res},indent=2)+'\n')
# Task reports
reports={}
reports['task_002_pdl1_epitope_targeted_scfv_design']='''# Missing-metric benchmark report — Task 002

Benchmark selected: the task-specific PD-L1 Germinal benchmark, not another antibody benchmark.
Source: Germinal, Nature Biotechnology 2026, PMC13366713. Principal structural benchmark: H5 predicted-versus-experimental global Cα RMSD = 1.25 Å, using the Germinal-generated H5/PD-L1 complex against cryo-EM PDB 35TL/EMDB EMD-77181. Campaign yield (470 passing designs), CDR identity (~40%, <52%) and interface similarity (IS ≤ 0.2) are dataset/campaign-level metrics, not candidate-level acceptance thresholds.

## Missing or non-matched metrics

| Metric | Benchmark method/scope | Our result | Comparison |
|---|---|---|---|
| H5 global Cα RMSD | Germinal prediction vs experimental 35TL H5/PD-L1 coordinates | 14.942 Å for the H5 Boltz-2 re-prediction; H5 pTM 0.9437, ipTM 0.9262 | Below the published structural result numerically, but not like-for-like: Germinal generator vs Boltz-2 predictor and different structure-generation protocol. |
| Candidate global Cα RMSD vs independent experimental structures | Requires an experimental structure for each new candidate | Not available; no experimental candidate structures | Cannot reproduce. |
| Exact interface-similarity IS | Paper/database-defined structural similarity calculation | Not reproduced; definition/database implementation unavailable in the retained package | Cannot reproduce without the paper's exact database, alignment and IS implementation. Do not replace with contact count or sequence identity. |
| Campaign yield: 470 passing designs | Full Germinal PD-L1/IL3 campaign and filter definitions | 20 RF-Antibody records generated; 10 evaluated; 5 shortlisted | Not comparable to a campaign yield. |
| Dataset-level CDR identity (~40%, <52%) | Germinal novelty analysis over the PD-L1/IL3 design context | Existing retained per-candidate CDR3-H identities: 6.9–27.6% | Candidate-level sequence novelty is lower than the dataset-level identity summary, but populations and exact identity procedure are not identical. |

The retained `novelty_recomputed.json` uses `difflib.SequenceMatcher`; it is not the paper's exact IS metric. No fabricated IS value is reported.

Tools actually verified: local Boltz-2 v2.2.1 was already used for the retained H5 and candidate structures; the retained local analysis scripts provide the RMSD and novelty records. No independent Germinal implementation is available locally.
'''
reports['task_003_pd1_framework_guided_cdr_design']='''# Missing-metric benchmark report — Task 003

Benchmark selected: the task-specific PD-1 tFold benchmark from PMC12815924, not the LCAT or PD-L1 benchmarks.
Published anchors: virtual-screening AUROC 0.76 on 745 antibodies with 27 positives; top-1% enrichment 7.41 on the same panel; design-campaign AUROC 0.95 on a separate campaign; epitope-informed CDR-H3 AAR 0.317 on the SAbDab-22-DesignAb aggregate.

## Missing or non-reproducible metrics

| Metric | Exact benchmark method/data | Our result | Comparison |
|---|---|---|---|
| Virtual-screening AUROC | Original labelled panel: 745 antibodies, 27 positives; original score orientation and top-1% rule | Not computed | Cannot reproduce without the original labelled panel and scoring definition. A single candidate cannot yield AUROC. |
| Top-1% enrichment | Same 745-antibody panel; two positives among seven selected | Not computed | Cannot reproduce without the panel and exact ranking score. |
| Design-campaign AUROC | Separate tFold design-campaign labelled set | Not computed | Cannot reproduce without campaign labels and score definitions. Do not substitute candidate ipTM. |
| CDR-H3 AAR 0.317 | SAbDab-22-DesignAb aggregate, epitope-informed mask | Not computed for the held-out dataset | Cannot reproduce without the exact dataset, mask and reconstruction protocol. |
| Candidate-level structural/interface comparison | Candidate-level tFold metrics are not published as a matching benchmark table | Historical local Boltz-2 values available: H965 ipTM 0.878; cand2 0.760; cand9 0.671; cand11 0.652 | These are local candidate-level predictions, not AUROC/enrichment/AAR and do not establish superiority. |

The platform six-CDR run remains pending; the historical local CDR-H3-only run is kept separate. No candidate-level metric is assigned to the unsubmitted platform workflow.

Tools/status: the retained local Boltz-2 confidence artifacts were inspected; no valid open-source route exists to reconstruct the missing labelled panel metrics from the available files.
'''
reports['task_004_lcat_reference_fab_cdrh3_reconstruction']='''# Missing-metric benchmark report — Task 004

Benchmark selected: the task-specific AbFlow KDD 2026 RAbD benchmark, 60-case aggregate, with 5BV7 as the local case. Published Table 1 anchors: AAR 0.4234±0.1334, CAAR 0.2824±0.2037, TM-score 0.9736±0.0090, lDDT 0.8522±0.0216, RMSD 8.25±4.55 Å and DockQ 0.423±0.161. Table 2 is a separate multi-CDR/full-atom evaluation and is not merged with Table 1.

## Independently recovered missing metric

DockQ was run with the open-source `DockQ.py` implementation from the AbFlow repository. Native: PDB 5BV7, antigen chain A plus Fab chains B+C. Models: task004 candidate structures with model chain A as antigen and B+C as Fab. `-no_needle` was used because EMBOSS `needle` is unavailable and the prepared model/native sequences are known to be identical for the mapped chains.

| Candidate | DockQ | Fnat | iRMS (Å) | LRMS (Å) | Fnonnat | Published AbFlow mean±SD | Difference from mean | Verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| task004_sample9 | 0.537 | 0.764 | 1.203 | 15.219 | 0.311 | 0.423±0.161 | +0.114 | Above aggregate mean; single-case comparison only |
| task004_sample1 | 0.539 | 0.745 | 1.427 | 11.647 | 0.339 | 0.423±0.161 | +0.116 | Above aggregate mean; single-case comparison only |
| task004_sample6 | 0.506 | 0.800 | 1.473 | 16.516 | 0.312 | 0.423±0.161 | +0.083 | Above aggregate mean; single-case comparison only |

## Remaining missing metrics

| Metric | Why missing | Comparison |
|---|---|---|
| Exact 5BV7-specific AbFlow benchmark values | Paper reports aggregate statistics, not a published per-case 5BV7 score | Cannot claim exact case-level superiority. |
| lDDT under AbFlow definition | Existing retained values are Boltz-2 confidence/lDDT-like outputs, not a verified reference-comparison lDDT implementation matched to AbFlow | Not reproduced. pLDDT is not lDDT. |
| TM-score under the same AbFlow protocol | Retained short-loop TM-score values use task-specific protocols; AbFlow's alignment/atom definition is not fully available | Not directly comparable. |
| Full-atom RMSD and multi-CDR Table 2 metrics | This task evaluates CDR-H3 reconstruction, not the separate multi-CDR/full-atom Table 2 protocol | Not applicable to the current task scope. |

Identity check: PDB 5BV7 is human LCAT L4F/N5D, not DENV-2. The DENV-2 wording was stale inherited text and was not used for scoring.
'''
reports['task_005_gal3bp_glycan_aware_interface_refinement']='''# Missing-metric benchmark report — Task 005

Benchmark selected: the task-specific Gal-3BP glycan-aware interface benchmark from the Computers in Biology and Medicine 2026 study. Published anchors: reference interactions 161, Mut1 interactions 165, H-bond share approximately 67%, interface-RMSD selection boundary 5 Å, no heated-MD replica exceeding 5 Å, E1 glycan-associated ΔSASA 2.9 Å², E2 ΔSASA 7.0 Å² and global glycan-associated SASA reduction approximately 1,299 Å².

## Available matched-condition calculations

The retained open-source Prodigy results and local contact/glycan calculations were inspected. Our matched-condition values are:

| Candidate | Prodigy ΔG (kcal/mol) | Prodigy Kd (M) | Interface residue pairs | H-bond share | Glycan clashes | Interpretation |
|---|---:|---:|---:|---:|---:|---|
| BDBV-43 reference | -11.2 | 6.1e-09 | 32 | 4.98% | 0 | Computational reference under our model |
| cand17 | -14.5 | 2.3e-11 | 54 | 3.61% | 0 | Strongest Prodigy estimate, not a matched paper result |
| cand11 | -11.1 | 7.3e-09 | 59 | 1.31% | 0 | Highest retained Boltz2 ipTM, not strongest Prodigy |
| cand7 | -10.8 | 1.2e-08 | 39 | 3.27% | 0 | Lower-confidence contrast |

Tool: Prodigy CLI, selection A,B versus C; exact executable version was not exposed by the installed CLI, so version is recorded as unavailable. Local contact definitions are documented in the task metrics.

## Missing or non-comparable metrics

| Metric | Benchmark requirement | Our status | Comparison |
|---|---|---|---|
| Paper interaction counts 161/165 | Same mature construct, glycan model, epitope mapping and interaction definitions | Not reproduced; our reference has 32 residue pairs under a different matched model | Not comparable. |
| H-bond share ≈67% | Paper-specific contact/trajectory analysis | Our values 1.31–4.98% under static heavy-atom proxy | Not comparable; lower values do not establish worse binding. |
| Interface RMSD and 5 Å stability boundary | Three independent heated-MD replicas per system | Not run; no validated MD system/replicas and exact paper setup available | Cannot reproduce. |
| Replica outcome: no replica >5 Å | Three heated-MD simulations for Mut1 | Not run | Unresolved. |
| E1/E2 glycan ΔSASA 2.9/7.0 Å² | Paper's exact E1/E2 mapping and glycan model | Our approximate BACK-domain model gives 34.2 Å² | Not comparable; exact epitope/glycan definition unavailable. |
| Global glycan SASA reduction ≈1,299 Å² | Full paper antigen/glycan system | Not reproduced | Exact glycan model and construct unavailable. |

The retained 34.2 Å² value is a matched-condition approximation, not a reproduction of the paper's 2.9 Å² E1 value.
'''
for t,txt in reports.items():
 r=runs[t] if 'runs' in globals() else None
 # explicit mapping
 rr={'task_002_pdl1_epitope_targeted_scfv_design':'20261110_rf_antibody_boltz2','task_003_pd1_framework_guided_cdr_design':'20261110_local_proteinmpnn_boltz2','task_004_lcat_reference_fab_cdrh3_reconstruction':'20261111_lcat_cdrh3_multworkflow','task_005_gal3bp_glycan_aware_interface_refinement':'20261110_cdrh3_boltz2_glycan_prodigy'}[t]
 p=base/'results'/t/rr/'evidence/benchmark_gap_report.md'; p.write_text(txt)
# global report
text='''# Missing Metrics and Benchmark Comparison — Antibody Design Tasks\n\nThis report covers tasks 002–005. Each task was matched only to its own benchmark file under `benchmark/monoclonal_antibody_design/`. No cross-task benchmark values were used. Existing scientific artifacts were reorganized before analysis; no antibody design or inference job was rerun.\n\n## Summary\n\n| Task | Fully recovered missing benchmark metrics | Partially comparable | Not reproducible / unresolved |\n|---|---|---|---|\n| task_002 PD-L1 scFv | H5 Boltz-2 RMSD and retained novelty records already existed | Sequence novelty at candidate level | Exact Germinal IS, campaign yield and like-for-like Germinal RMSD |\n| task_003 PD-1 CDR design | Candidate-level local Boltz-2 confidence already retained | None for published aggregate metrics | AUROC, enrichment and SAbDab AAR; platform six-CDR run not submitted |\n| task_004 LCAT reconstruction | DockQ independently calculated with open-source DockQ | Candidate vs AbFlow aggregate mean | Exact 5BV7-specific lDDT/TM/RMSD benchmark values and matched full protocol |\n| task_005 Gal-3BP refinement | Prodigy/contact/glycan approximation already retained | Matched-condition candidate ranking | Paper contact counts, heated-MD stability and exact glycan ΔSASA |\n\n## Tool and reproducibility record\n\n- DockQ: `/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/AbFlow/DockQ/DockQ.py`; model/native chain mapping was A versus B+C; `-short -quiet -no_needle`. `needle` was unavailable; `-no_needle` was used only because the mapped sequences were identical.\n- Prodigy: `/home/boltzmann10/anaconda3/bin/prodigy`; selection A,B versus C for task 005. The installed CLI did not expose a version string.\n- Boltz-2: local package v2.2.1 was used in retained task artifacts; it was not rerun for this packaging/comparison pass.\n- Existing task scripts and raw outputs were retained under each canonical result run's `evidence/raw/` and `evidence/reference/`.\n\n## Per-task reports\n\n- [Task 002](task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/benchmark_gap_report.md)\n- [Task 003](task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/benchmark_gap_report.md)\n- [Task 004](task_004_lcat_reference_fab_cdrh3_reconstruction/20261111_lcat_cdrh3_multworkflow/evidence/benchmark_gap_report.md)\n- [Task 005](task_005_gal3bp_glycan_aware_interface_refinement/20261110_cdrh3_boltz2_glycan_prodigy/evidence/benchmark_gap_report.md)\n\n## Overall conclusion\n\nTask 004 is the only task where a previously missing benchmark endpoint was independently recovered in this pass: DockQ values were calculated for the three shortlisted structural candidates. The values are above the AbFlow aggregate mean, but this is a single-case comparison and not evidence of beating the 60-case benchmark.\n\nThe other unresolved metrics require unavailable benchmark datasets, proprietary or paper-specific scoring definitions, experimental/reference structures, or multi-replica molecular-dynamics systems. They remain explicitly unresolved rather than estimated.\n'''
(base/'results/ALL_TASKS_MISSING_METRICS_BENCHMARK_REPORT.md').write_text(text)
print('reports written')