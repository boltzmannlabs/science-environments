# Task index

Each numbered folder represents one complete scientific task, not one tool call. Use the same folder name in `tasks/`, `benchmarks/` and `results/`.

| Task | Overall objective | Expected outputs | Actual status |
|---|---|---|---|
| [task-01-fluorinated-quinoline-retrosynthesis](task-01-fluorinated-quinoline-retrosynthesis/README.md) | Generate and audit synthetic routes to the supplied fluorinated quinoline ether; compare with public literature | All-route structures, selected-route validation, evidence-tiered benchmark and numerical comparison | Computational audit completed; synthesis and superiority not experimentally validated |

- [task-01-fluorinated-quinoline-retrosynthesis benchmarks](../benchmarks/task-01-fluorinated-quinoline-retrosynthesis/README.md)
- [task-01-fluorinated-quinoline-retrosynthesis results](../results/task-01-fluorinated-quinoline-retrosynthesis/README.md)

## Task 02 — Impurity retrosynthesis

[Complete task](../tasks/task-02-impurity-retrosynthesis/README.md) · [Literature and achieved metrics](../benchmarks/task-02-impurity-retrosynthesis/README.md) · [Outputs and improvement gaps](../results/task-02-impurity-retrosynthesis/README.md). A/M: 19 paths and 59 reaction nodes screened. The separate parent racemic-ibuprofen run has 7 recovered paths and 25 node comparisons. No experimental literature superiority is claimed.

## Task 03 — Indole forward prediction

[Task and reactants](task-03-indole-forward-prediction/README.md) · [Literature references](../benchmarks/task-03-indole-forward-prediction/README.md) · [Results and all transcribed candidates](../results/task-03-indole-forward-prediction/README.md).

## Task 04 — Pd-NHC Suzuki–Miyaura blind optimization

[Task and inputs](task-04-pdnhc-suzuki-miyaura-optimization/README.md) · [Literature benchmark](../benchmarks/task-04-pdnhc-suzuki-miyaura-optimization/README.md) · [Results and comparisons](../results/task-04-pdnhc-suzuki-miyaura-optimization/README.md). Product prediction, Pd-NHC design candidates and a loading-aware frozen-yield study; no experimental validation.

## Task 05 — microwave catalytic amidation

[Task and inputs](task-05-microwave-catalytic-amidation/README.md) · [Literature benchmark](../benchmarks/task-05-microwave-catalytic-amidation/README.md) · [Results and comparisons](../results/task-05-microwave-catalytic-amidation/README.md). Blind condition audit, verified contextual amidation literature and a catalytic local design campaign with QC-flagged prior yields; benchmark NOT_EVALUABLE without the designated 2025 HTE paper.

## Task 06 — Green-solvent Suzuki–Miyaura optimization

[Task](task-06-green-solvent-suzuki-optimization/README.md) · [Literature benchmark](../benchmarks/task-06-green-solvent-suzuki-optimization/README.md) · [Results and comparisons](../results/task-06-green-solvent-suzuki-optimization/README.md). Blind solvent comparison against a verified 2025 ChemistryOpen paper; condition-aware design with a solvent-blind yield model; no experimental validation.

## Task 07 — Pd/NHC Suzuki–Miyaura solvent screen

[Task and inputs](task-07-pdnhc-suzuki-solvent-screen/README.md) · [Scoring](task-07-pdnhc-suzuki-solvent-screen/scoring.md). 10-condition-blind solvent screen benchmark (Suzuki–Miyaura, 4-chlorotoluene + phenylboronic acid → 4-phenyltoluene); yields withheld; model outputs reported as predictions, not measurements.

## Task 08 — Bayesian optimization of continuous-flow Suzuki–Miyaura

[Task and inputs](task-08-bayesian-optimization-flow-suzuki/README.md) · [Scoring](task-08-bayesian-optimization-flow-suzuki/scoring.md). Product/route-level validation of BO-optimized flow-Suzuki chemistry (sartan intermediate, 2-cyano-4′-methylbiphenyl); process-BO unenacted; no process-cost/PMI claims.

## Task 09 — Single-atom Pd1@C3N4 Buchwald–Hartwig amination

[Task and inputs](task-09-sac-buchwald-hartwig-amination/README.md) · [Scoring](task-09-sac-buchwald-hartwig-amination/scoring.md). Product/route/impurity validation of Buchwald–Hartwig amination on iodobenzene + morpholine; heterogeneous-catalyst operation unenacted; yield unavailable.

## Task 10 — Adagrasib second-generation process audit

[Task and inputs](task-10-adagrasib-second-gen-process/README.md) · [Scoring](task-10-adagrasib-second-gen-process/scoring.md). Route audit of the second-generation adagrasib (MRTX849) manufacturing process (Org. Lett. 2023, 25(6):944–949, PMID 36723667, PMC9942190); paper-reported step yields (94/81/79/70/78/90/85%) held evaluator-only; model outputs reported as predictions.

## Task 11 — Ceritinib DoE scale-up with source-gap disclosure

[Task and inputs](task-11-ceritinib-doe-scaleup/README.md) · [Scoring](task-11-ceritinib-doe-scaleup/scoring.md). SNAr route-development task on ceritinib (PubChem CID 57379345) with explicit source-status disclosure: no verifiable ceritinib DoE paper exists; grounded on verified structure + verified DoE methodology paper; penalizes inventing ceritinib DoE numbers.

## Task 12 — Pregabalin continuous-flow synthesis

[Task and inputs](task-12-pregabalin-continuous-flow/README.md) · [Scoring](task-12-pregabalin-continuous-flow/scoring.md). Flow-process planning for the key asymmetric conjugate-addition step of pregabalin (ACS Omega 2026, 11(35):52312–52331, PMID 42730214, PMC13563991); flow-reactor simulation and sustainability metrics unenacted; review-reported numbers held evaluator-only.

## Task 13 — Dilute extraction/workup DoE

[Task and inputs](task-13-dilute-workup-doe/README.md) · [Scoring](task-13-dilute-workup-doe/scoring.md). Extraction/recovery optimization by DoE/RSM on a verified environmental SPE dataset (Heliyon 2024, 10(23):e40583, PMID 39654765, PMC11625260); source-status disclosure: no pharmaceutical-workup DoE paper found; penalizes fabricating workup numbers.

## Task 14 — Shared synthetic routes for multiple APIs

[Task and inputs](task-14-shared-api-routes/README.md) · [Scoring](task-14-shared-api-routes/scoring.md). Multi-API route-tree and shared-intermediate detection across clonidine + the Seeberger modular platform APIs (Comm. Chem. 2026, 9:331, PMC13683395 + ACS Omega 2026, 11(35), PMID 42730214); source-status disclosure: no single multi-API shared-route paper; portfolio economics must be model-predicted with stated assumptions.

## Task 15 — DoE practical guide application (oxaborane optimization)

[Task and inputs](task-15-doe-practical-guide/README.md) · [Scoring](task-15-doe-practical-guide/scoring.md). DoE sequence (categorical → 2-level full factorial → RSM) applied to the verified Case Study II oxaborane optimization (ACS Catal. 2025, 15:8885–8893, doi 10.1021/acscatal.5c01626, PMID 40502975, PMC12150262); 15-run RSM table held evaluator-only; predicted yields >100% interpreted as the quantitative-yield plateau.
