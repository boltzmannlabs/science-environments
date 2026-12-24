# Scientific tasks

Task IDs remain stable. Each directory contains one task.md assignment; configuration filenames identify model and approach, not scientific outcomes.

| Task | Scientific assignment | Configuration | Workflows/results |
|---|---|---|---|
| 001 | [RML lipase — stability](task_001_rml_stability/task.md) | [Settings](../config/tasks/task_001_rml_stability/README.md) | [Recorded workflows](../results/task_001_rml_stability/README.md) |
| 002 | [Limonene epoxide hydrolase — stability](task_002_leh_stability/task.md) | [Settings](../config/tasks/task_002_leh_stability/README.md) | [Recorded workflows](../results/task_002_leh_stability/README.md) |
| 003 | [Bacillus licheniformis alpha-amylase — high-temperature performance](task_003_bla_high_temperature/task.md) | [Settings](../config/tasks/task_003_bla_high_temperature/README.md) | [Recorded workflows](../results/task_003_bla_high_temperature/README.md) |
| 004 | [AtHOL1 methyltransferase — ethyl iodide substrate expansion](task_004_athol1_substrate/task.md) | [Settings](../config/tasks/task_004_athol1_substrate/README.md) | [Recorded workflows](../results/task_004_athol1_substrate/README.md) |
| 005 | [Sun LEH study — Pythia mutation scoring](task_005_sun_leh_pythia/task.md) | [Settings](../config/tasks/task_005_sun_leh_pythia/README.md) | [Recorded workflows](../results/task_005_sun_leh_pythia/README.md) |
| 006 | [Zhang study — cellulase and beta-glucanase scoring](task_006_zhang_hydrolases/task.md) | [Settings](../config/tasks/task_006_zhang_hydrolases/README.md) | [Recorded workflows](../results/task_006_zhang_hydrolases/README.md) |

## Added Tasks (2026-12-10 Scaling Expansion)

| Task ID | Task Spec | Size | Verifier | Title |
|---|---|---:|---|---|
| `TASK-007` | [TASK-007-ood-kcat-generalization](TASK-007-ood-kcat-generalization/task.md) | `M` | `deterministic_python` | an appropriate computational tool $k_{\text{cat}}$ Out-of-Distribution Generalization |
| `TASK-008` | [TASK-008-km-ki-uncertainty-calibration](TASK-008-km-ki-uncertainty-calibration/task.md) | `M` | `deterministic_python` | an appropriate computational tool $K_m$ & $K_i$ Uncertainty-Calibrated Screening |
| `TASK-009` | [TASK-009-unbiased-kinetic-variant-ranking](TASK-009-unbiased-kinetic-variant-ranking/task.md) | `M` | `deterministic_python` | an appropriate computational tool Unbiased $k_{\text{cat}}/K_m$ Variant Ranking |
| `TASK-010` | [TASK-010-unified-kcat-km-mutation-scoring](TASK-010-unified-kcat-km-mutation-scoring/task.md) | `M` | `deterministic_python` | an appropriate computational tool Unified $k_{\text{cat}}$ & $K_m$ Mutation Scoring |
| `TASK-011` | [TASK-011-uncharacterized-enzyme-kcat-benchmark](TASK-011-uncharacterized-enzyme-kcat-benchmark/task.md) | `M` | `deterministic_python` | an appropriate computational tool Uncharacterized-Enzyme $k_{\text{cat}}$ Benchmarking |
| `TASK-012` | [TASK-012-condition-matched-mutagenesis-campaign](TASK-012-condition-matched-mutagenesis-campaign/task.md) | `M` | `deterministic_python` | EnzyArena Condition-Matched Assay Campaign Ranking |
| `TASK-013` | [TASK-013-zero-shot-vs-supervised-kinetics](TASK-013-zero-shot-vs-supervised-kinetics/task.md) | `M` | `hybrid_python_plus_judge` | EnzyArena Zero-Shot vs. Supervised Consensus Kinetics |
| `TASK-014` | [TASK-014-dual-predictor-kinetic-prioritization](TASK-014-dual-predictor-kinetic-prioritization/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool + an appropriate computational tool Dual-Predictor Variant Prioritization |
| `TASK-015` | [TASK-015-petase-microenvironment-redesign](TASK-015-petase-microenvironment-redesign/task.md) | `M` | `hybrid_python_plus_judge` | FAST-PETase an appropriate computational tool Microenvironment Redesign |
| `TASK-016` | [TASK-016-lcc-cutinase-thermal-stabilization](TASK-016-lcc-cutinase-thermal-stabilization/task.md) | `M` | `hybrid_python_plus_judge` | LCC-ICCG Active-Site Contact & Thermal Stability Audit |
| `TASK-017` | [TASK-017-mhetase-substrate-bound-stabilization](TASK-017-mhetase-substrate-bound-stabilization/task.md) | `M` | `deterministic_python` | MHETase Substrate-Bound Stability Variant Screening |
| `TASK-018` | [TASK-018-sequence-based-topt-shift-prediction](TASK-018-sequence-based-topt-shift-prediction/task.md) | `M` | `deterministic_python` | an appropriate computational tool Sequence-Based $T_{\text{opt}}$ Shift Prediction |
| `TASK-019` | [TASK-019-single-point-ddg-dtm-calibration](TASK-019-single-point-ddg-dtm-calibration/task.md) | `M` | `deterministic_python` | ProThermDB & FireProtDB $\Delta\Delta G$ / $\Delta T_m$ Calibration |
| `TASK-020` | [TASK-020-thermostable-multipoint-mutation-design](TASK-020-thermostable-multipoint-mutation-design/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool Automated Thermostable Mutation Pipeline |
| `TASK-021` | [TASK-021-consensus-ddg-thermostability-screening](TASK-021-consensus-ddg-thermostability-screening/task.md) | `M` | `deterministic_python` | an appropriate computational tool + an appropriate computational tool + an appropriate computational tool Consensus $\Delta\Delta G$ |
| `TASK-022` | [TASK-022-epistatic-combinatorial-thermostability](TASK-022-epistatic-combinatorial-thermostability/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool Epistatic Combinatorial Thermostability Design |
| `TASK-023` | [TASK-023-enzyme-phopt-prediction-shift-ranking](TASK-023-enzyme-phopt-prediction-shift-ranking/task.md) | `M` | `deterministic_python` | an appropriate computational tool Enzyme $\text{pH}_{\text{opt}}$ Prediction & Shift Ranking |
| `TASK-024` | [TASK-024-acid-resistance-point-mutation-design](TASK-024-acid-resistance-point-mutation-design/task.md) | `M` | `deterministic_python` | an appropriate computational tool Acid-Resistance Point Mutation Design |
| `TASK-025` | [TASK-025-active-site-catalytic-pka-shift](TASK-025-active-site-catalytic-pka-shift/task.md) | `M` | `deterministic_python` | an appropriate computational tool Active-Site Catalytic $\text{p}K_a$ Shift (Alkaline) |
| `TASK-026` | [TASK-026-ligand-coupled-acidophilic-pka-design](TASK-026-ligand-coupled-acidophilic-pka-design/task.md) | `M` | `deterministic_python` | an appropriate computational tool Ligand-Coupled Acidophilic $\text{p}K_a$ Engineering |
| `TASK-027` | [TASK-027-halophilic-surface-charge-engineering](TASK-027-halophilic-surface-charge-engineering/task.md) | `M` | `deterministic_python` | an appropriate computational tool Halophilic Surface-Charge Variant Classification |
| `TASK-028` | [TASK-028-lipase-polar-surface-dmso-tolerance](TASK-028-lipase-polar-surface-dmso-tolerance/task.md) | `M` | `hybrid_python_plus_judge` | BsLA Polar Surface Engineering for DMSO Tolerance |
| `TASK-029` | [TASK-029-lipase-hydration-shell-organic-cosolvent](TASK-029-lipase-hydration-shell-organic-cosolvent/task.md) | `M` | `hybrid_python_plus_judge` | BsLA Hydration-Shell MD in Binary Organic Co-Solvents |
| `TASK-030` | [TASK-030-ecoli-sequence-solubility-optimization](TASK-030-ecoli-sequence-solubility-optimization/task.md) | `M` | `deterministic_python` | an appropriate computational tool Sequence-Based *E. coli* Solubility & Usability Filter |
| `TASK-031` | [TASK-031-structural-aggregation-patch-removal](TASK-031-structural-aggregation-patch-removal/task.md) | `M` | `deterministic_python` | an appropriate computational tool Intrinsic & Structural Aggregation Patch Removal |
| `TASK-032` | [TASK-032-dynamic-aggregation-propensity-reduction](TASK-032-dynamic-aggregation-propensity-reduction/task.md) | `M` | `deterministic_python` | an appropriate computational tool Dynamic Aggregation Propensity (A3D) Scoring |
| `TASK-033` | [TASK-033-surface-charge-immobilization-patch](TASK-033-surface-charge-immobilization-patch/task.md) | `M` | `deterministic_python` | an appropriate computational tool Surface Charge & Immobilization Patch Engineering |
| `TASK-034` | [TASK-034-surface-solubilization-redesign](TASK-034-surface-solubilization-redesign/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool & an appropriate computational tool Surface Solubilization Redesign |
| `TASK-035` | [TASK-035-structure-guided-block-recombination](TASK-035-structure-guided-block-recombination/task.md) | `M` | `deterministic_python` | SCHEMA Structure-Guided Recombination ($E$ Minimization) |
| `TASK-036` | [TASK-036-enzyme-substrate-specificity-scoring](TASK-036-enzyme-substrate-specificity-scoring/task.md) | `M` | `deterministic_python` | EZSpecificity Cross-Attention Enzyme–Substrate Specificity |
| `TASK-037` | [TASK-037-multimodal-enzyme-substrate-interaction](TASK-037-multimodal-enzyme-substrate-interaction/task.md) | `M` | `deterministic_python` | ProSmith Multimodal Substrate–Enzyme Interaction Scoring |
| `TASK-038` | [TASK-038-generalist-enzyme-substrate-pair-ood](TASK-038-generalist-enzyme-substrate-pair-ood/task.md) | `M` | `deterministic_python` | ESP Generalist Enzyme–Substrate Pair Prediction |
| `TASK-039` | [TASK-039-near-attack-conformation-enantioselectivity](TASK-039-near-attack-conformation-enantioselectivity/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool High-Throughput Near-Attack Conformation ($R/S$) |
| `TASK-040` | [TASK-040-access-tunnel-bottleneck-engineering](TASK-040-access-tunnel-bottleneck-engineering/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool + an appropriate computational tool Tunnel Bottleneck Engineering |
| `TASK-041` | [TASK-041-nadph-cofactor-specificity-reversal](TASK-041-nadph-cofactor-specificity-reversal/task.md) | `M` | `deterministic_python` | an appropriate computational tool NAD(P)H Cofactor Specificity Reversal |
| `TASK-042` | [TASK-042-stability-activity-pareto-optimization](TASK-042-stability-activity-pareto-optimization/task.md) | `M` | `hybrid_python_plus_judge` | an appropriate computational tool $\uparrow T_m + \uparrow k_{\text{cat}}$ Pareto Front Optimization |
| `TASK-043` | [TASK-043-solubility-retained-catalytic-activity](TASK-043-solubility-retained-catalytic-activity/task.md) | `M` | `deterministic_python` | $\uparrow$ Solubility (an appropriate computational tool/an appropriate computational tool) + Retained $\text{p}K_a$ / $k_{\text{cat}}$ |
| `TASK-044` | [TASK-044-thermophilic-alkaline-dual-adaptation](TASK-044-thermophilic-alkaline-dual-adaptation/task.md) | `M` | `hybrid_python_plus_judge` | $\uparrow T_{\text{opt}}$ (an appropriate computational tool) + Alkaline pH Shift (an appropriate computational tool/an appropriate computational tool) |
| `TASK-045` | [TASK-045-four-objective-pareto-variant-cocktail](TASK-045-four-objective-pareto-variant-cocktail/task.md) | `M` | `hybrid_python_plus_judge` | NSGA-II Multi-Objective Variant Cocktail & Stability–Activity |
