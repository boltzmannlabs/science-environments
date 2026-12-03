# Task 8: specialist run run_003_antibmpnn_esmfold_20261125_050509_1a0724

**Task:** `TASK-008`. **Scientific state:** `completed_with_reported_limitations`.

This adds a repository run record of existing Agent-Scientist execution. No sequence generation, model inference or accepted platform job was repeated during packaging.

## Performed methods and results

The retained [original report](raw/original_report.md) gives the actual methods, sample counts, numerical results and scientific limitations. Its original assertions are retained as provenance; the qualified interpretation below controls the comparisons in this added package.

Candidate inventory: saved selected/evaluated panel only; complete source pools remain in raw artifacts where retained. Shortlist: retained original shortlist; eligibility follows the source report.

[Candidates](candidates.csv) · [Shortlist](shortlist.csv) · [Sequences](sequences.fasta) · [Metrics](metrics.csv) · [Original benchmark comparison](benchmark_comparison.csv)

## Earlier base runs versus this specialist record

The accepted predictions and candidate scores are reused from earlier runs; specialist review/packaging is not a new winning scientific experiment.

A controlled experiment with identical underlying model, budget, inputs, scoring and independent repeats was not recorded. A method or protocol difference cannot be attributed causally to specialist delegation.

## Matched antibody reference and published benchmark

Same score pipeline. Reference ipTM remains higher than every candidate; sequence-compatibility improvement only.

Numerical example: **Own-backbone ProteinMPNN NLL**, matched reference **1.4692** → candidate **1.451 NLL**, `s18`; lower is preferred. This is a matched antibody/control comparison, not a base-agent ablation or a published-benchmark superiority result.

[Base versus specialist record](base_vs_specialist.json) · [Qualified reference finding](matched_reference_finding.json)

## Provenance and availability

Original native session: `20261125_050509_1a0724`. Original run/ledger root is preserved in [run.json](run.json). The source package contains the original task/benchmark snapshots, run-specific code and scientific inputs, actual stage specifications, numerical evidence, tool records and timestamped observable activity.

Missing values remain null or explicitly unavailable. Scientific completion, negative outcomes and scope blockers are distinct. Model checkpoints and bulk upstream dependencies remain external and are indexed in the execution records. All local original paths are provenance locations, not requirements to interpret the packaged numeric tables.

## Original numerical report (retained text)

# EGFR scFv design bundle report

**Task:** task_008_egfr_scfv_design
**Status:** bundle repaired after independent review; all required computational endpoints executed under matched conditions; genuine negative interface result preserved.

## Scientific rationale
Reference cetuximab scFv (vast-bear-marble) was the fixed comparator. AntiBMPNN generated 20 CDR-restricted samples (accepted run_001); six eligible, sequence-distinct candidates were evaluated against the matched 613-residue EGFR construct by Boltz2, and the same seven sequences were folded by ESMFold and scored on their own backbones by ProteinMPNN (accepted run_002). No accepted model job was repeated in this resume. E12 developability was executed by MAIN using the same sequence-liability code path as the accepted run_001 screen.

## Inputs and constraints
- Target: prepared 613-residue human EGFR extracellular construct.
- Reference: cetuximab scFv VH 119 aa + (G4S)3 linker 15 aa + VL 107 aa = 241 aa; reference sequence verified from run_002 and identical to the reference Boltz2/ESMFold PDB chain A.
- Editable Chothia CDR positions: VH 26-32, 52-56, 98-108; VL 24-34, 50-56, 89-97. Framework, linker, pairing and disulfides protected.
- All six candidates are sequence-distinct from each other and from the reference; each has only CDR edits (E01 pass).

## Matched results
The reference had the highest matched Boltz2 ipTM (0.9065); no candidate exceeded it (best s15 0.8549). The lowest own-backbone ProteinMPNN NLL among candidates was s18 (1.4510) versus reference 1.4692. This is a discordant signal: sequence compatibility can improve while predicted complex confidence declines. These are computational measurements; experimental affinity and EGFR inhibition were not measured.

### Interface and structure (matched Boltz2 / ESMFold, all 7 sequences)
| candidate | ipTM | confidence | complex_pLDDT | ESMFold_mean | VH_pLDDT | VL_pLDDT | linker_pLDDT | mpnn_NLL | contacts<=4A | clashes<1.5A | orient_deg |
|---|---|---|---|---|---|---|---|---|---|---|---|
| reference | 0.9065271615982056 | 0.9153591990470886 | 0.917567253112793 | 85.4 | 87.56285714285714 | 89.50168224299065 | 38.972 | 1.4692 | 82 | 0 | 126.08353118848561 |
| s02 | 0.6115304231643677 | 0.8484829068183899 | 0.9077209830284119 | 85.84 | 87.98563025210083 | 90.18672897196261 | 37.87333333333334 | 1.4718 | 72 | 0 | 128.60421079544253 |
| s06 | 0.7508042454719543 | 0.8691388964653015 | 0.8987225890159607 | 85.07 | 87.04352941176472 | 89.70682242990652 | 36.29066666666666 | 1.5384 | 92 | 0 | 122.45111108552935 |
| s08 | 0.6351383328437805 | 0.8650537729263306 | 0.9225326180458069 | 85.33 | 87.31764705882355 | 89.90663551401869 | 36.88666666666666 | 1.5123 | 55 | 0 | 129.24011067104058 |
| s14 | 0.7602095603942871 | 0.8648425936698914 | 0.8910008072853088 | 85.58 | 87.62100840336134 | 90.18859813084113 | 36.539333333333325 | 1.5124 | 77 | 1 | 125.38857585068308 |
| s15 | 0.8548718690872192 | 0.900765061378479 | 0.912238359451294 | 85.59 | 87.58310924369749 | 90.16 | 37.10066666666667 | 1.5138 | 84 | 0 | 128.58253466675046 |
| s18 | 0.7989489436149597 | 0.8802177309989929 | 0.900534987449646 | 85.45 | 87.65025210084035 | 90.0028971962617 | 35.542666666666655 | 1.451 | 91 | 0 | 127.80790123549255 |

Full-target clash result: the reference and five candidates (s02, s06, s08, s15, s18) have zero heavy-atom pairs <1.5 A; **s14 has 1 such clash**. This corrects the earlier all-zero prose.

## E12 developability (matched sequence-liability profile)
Executed by MAIN with the same code contract as accepted run_001 (`pep_calc.py` + `parse_screen.py`, Biopython `peptides.Peptide`, whole 241-residue scFv, same canonical cysteine set). Candidate pI/MW values reproduce the accepted run_001 values exactly; the reference was added under the same code path.

| candidate | pI (pH) | MW (Da) | NXST sequons | noncanonical Cys |
| --- | --- | --- | --- | --- |
| reference | 7.9108452341 | 25831.53834 | 2 | 0 |
| s02 | 7.8840736663 | 26146.90714 | 2 | 0 |
| s06 | 7.8965024753 | 26331.12174 | 2 | 0 |
| s08 | 7.2759788958 | 26237.99694 | 2 | 0 |
| s14 | 7.274429868 | 26220.96344 | 2 | 0 |
| s15 | 7.8965024753 | 26125.86264 | 2 | 0 |
| s18 | 7.2747667963 | 26221.94884 | 2 | 0 |

All six candidates retain the reference liability profile: 2 N-glycosylation sequons (positions 88, 175) and 0 noncanonical cysteines; no new liabilities were introduced. These are computational estimates, not experimental developability, stability, aggregation or immunogenicity.

## Candidate-specific evidence
- **s02** (sample 2): 19 CDR mutations, CDR recovery 0.62, ipTM 0.6115304231643677, own-backbone NLL 1.4718, 72 binding-region heavy-atom contacts (<=4 A), 0 full-target clash(es), E12 delta pI -0.0267715678 and MW 315.3688 Da. Edits: N31T S53W G54D A98D L99R T100Y E105V A107D G164N T165N N166Y I167L H168A E187Q N225S N226Y N227T W228S T230F.
- **s06** (sample 6): 19 CDR mutations, CDR recovery 0.62, ipTM 0.7508042454719543, own-backbone NLL 1.5384, 92 binding-region heavy-atom contacts (<=4 A), 0 full-target clash(es), E12 delta pI -0.0143427588 and MW 499.5834 Da. Edits: S53W A98D L99Y T100Y D103Y E105D A107D Y108F G164S T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W.
- **s08** (sample 8): 17 CDR mutations, CDR recovery 0.6599999999999999, ipTM 0.6351383328437805, own-backbone NLL 1.5123, 55 binding-region heavy-atom contacts (<=4 A), 0 full-target clash(es), E12 delta pI -0.6348663383 and MW 406.4586 Da. Edits: S53W G54D L99R T100D Y101P E105D A107D T165N N166Y I167L E187Q N225Y N226Y N227Y W228S P229M T230W.
- **s14** (sample 14): 17 CDR mutations, CDR recovery 0.6599999999999999, ipTM 0.7602095603942871, own-backbone NLL 1.5124, 77 binding-region heavy-atom contacts (<=4 A), 1 full-target clash(es), E12 delta pI -0.6364153661 and MW 389.4251 Da. Edits: S53W G54D L99Y T100Y E105D A107D G164S T165N N166Y I167L E187Q N225S N226Y N227A W228S P229M T230W.
- **s15** (sample 15): 14 CDR mutations, CDR recovery 0.72, ipTM 0.8548718690872192, own-backbone NLL 1.5138, 84 binding-region heavy-atom contacts (<=4 A), 0 full-target clash(es), E12 delta pI -0.0143427588 and MW 294.3243 Da. Edits: L99Y T100Y E105D A107D T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W.
- **s18** (sample 18): 18 CDR mutations, CDR recovery 0.64, ipTM 0.7989489436149597, own-backbone NLL 1.451, 91 binding-region heavy-atom contacts (<=4 A), 0 full-target clash(es), E12 delta pI -0.6360784378 and MW 390.4105 Da. Edits: N31T S53Y G54D A98D L99R T100D E105T A107D T165N N166Y I167L E187Q N225S N226Y N227Y W228S P229M T230W.

## Supported conclusions
1. No generated candidate exceeds the matched reference ipTM; the redesign is an honest negative for predicted interface confidence.
2. s18 has the lowest own-backbone ProteinMPNN NLL among candidates (1.4510 vs 1.4692 reference) — a sequence-compatibility signal only.
3. Domain-resolved ESMFold pLDDT is high for VH (~87-88) and VL (~89-90) while linker pLDDT is low (~35-39) for every sequence, consistent with a flexible linker.
4. s14 carries one full-target heavy-atom clash (<1.5 A); all other candidates and the reference have zero.
5. E12 developability was executed under a verified identical-contract implementation: no candidate introduced a new glycosylation sequon or noncanonical cysteine.

## Benchmark scope
Published ProteinBase catalog ranges are kept separate in benchmark_comparison.csv. Catalog redesigned-sequence scores and recovery describe a separate catalog calculation and were not executed here. Published molecular-weight and pI ranges are context, not acceptance thresholds for this construct.

## Structures and raw outputs
- Boltz2 complexes: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/structures
- ESMFold models: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/structures
- ProteinMPNN raw NLL arrays: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation/raw
- AntiBMPNN raw generation: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_008_egfr_scfv_design/run_001_antibmpnn_matched/raw/antibmpnn_out
- E12 executable and output: task root `src/e12_developability.py`, `egfr_results/e12_developability.json`

## Limitations
Computational compatibility, interface and developability estimates do not establish experimental affinity, EGFR inhibition, stability or immunogenicity. Only one prediction sample per sequence was available; no sampling-uncertainty estimate is implied. No experimental validation was performed.
