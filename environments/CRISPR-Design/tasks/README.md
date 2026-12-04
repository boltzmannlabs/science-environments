# Tasks — CRISPR Design

One task per modality/application, plus the general routing task. All share the
environment core battery (E1–E6), draft gates and ranking contract
([ENVIRONMENT_SPEC](../ENVIRONMENT_SPEC.md)); application tasks add required stages,
hard vetoes, default weight emphasis, endpoint distinctions and honest benchmark status.
Example requests (in [config/](../config)) illustrate syntax only.

**How to read the evidence.** Benchmark evidence comes from four campaigns. Run-1
(2026-11-10) executed one knockout workflow and one benchmark; Run-2 (2026-11-12) ran the
validated benchmark campaign and example records for all 13 tasks; Run-3 (2026-11-12)
re-executed the metrics on Run-2's predictions; Run-4 (2026-11-12) is the active
completed-only registry of seven native-model evaluations. **Run-4 does not cover every
task**: for 007, 008, 010, 012 and 013 the latest evidence is Run-2 or Run-3. The full
lineage, with the drawback found in each run, is in the
[run registry](../benchmark/BENCHMARK_RUNS.md).

In the table, "Latest evidence" names the run that produced the newest measurement for the
task, not the newest run in the repository. Each task has its own page with the published
reference, the results of every run side by side, and what changed between them. The
published-anchor column is literature context, not a list of validated local capabilities;
no full application validation is claimed for any task.

| Task | Application | Latest evidence | Run-by-run comparison | Published-anchor status |
| --- | --- | --- | --- | --- |
| [001_crispr_design_general](001_crispr_design_general.md) | general routing + all modes | Shared Cas9 components, Run-4 (RS3 Sequence, CRISPRon v1). Routing accuracy not measured. | [Run-1 → Run-4](../benchmark/001_crispr_design_general/README.md#run-history-and-comparison) | no routing corpus exists |
| [002_crispr_knockout](002_crispr_knockout.md) | knockout / gene disruption | Strongest task: workflow executed in Run-1; RS3, CRISPRon and CFD completed in Run-4. | [Run-1 → Run-4](../benchmark/002_crispr_knockout/README.md#run-history-and-comparison) | **strongest** (Kim-2019 12,832; DeepHF 80,263; Konstantakos-2022 protocol) |
| [003_crispr_therapeutic-in-vivo](003_crispr_therapeutic-in-vivo.md) | therapeutic in-vivo editing | Specificity component only (CFD, Run-4). No therapeutic endpoint. | [Run-2 → Run-4](../benchmark/003_crispr_therapeutic-in-vivo/README.md#run-history-and-comparison) | CHANGE-seq; Kaufmann-2026 (not assay-matched) |
| [004_crispr_variant-correction](004_crispr_variant-correction.md) | variant correction & precision repair (modality router) | BE-Hive, PRIDICT2.0 and DeepPrime completed in Run-4. No allele-specific repair benchmark. | [Run-2 → Run-4](../benchmark/004_crispr_variant-correction/README.md#run-history-and-comparison) | BE-Hive 38,538 + Mathis-2023 (92,423 pegRNAs) + CUNE n=30 (HDR thin) |
| [005_crispr_base-editing](005_crispr_base-editing.md) | base editing (CBE/ABE, editor choice) | BE-Hive BE4 external test completed in Run-4; weak transfer. | [Run-2 → Run-4](../benchmark/005_crispr_base-editing/README.md#run-history-and-comparison) | BE-Hive R≈0.9 internal; no neutral benchmark |
| [006_crispr_prime-editing](006_crispr_prime-editing.md) | prime editing (pegRNA + PE3) | PRIDICT2.0 and DeepPrime completed in Run-4; matched published reference reproduced. | [Run-2 → Run-4](../benchmark/006_crispr_prime-editing/README.md#run-history-and-comparison) | PRIDICT2.0 ρ 0.91 HEK293T / 0.81 K562; DeepPrime 338,996 pairs |
| [007_crispr_regulation](007_crispr_regulation.md) | CRISPRi/a gene regulation | Component test only (CRISPRi TSS window, Run-2). No completed evaluation. | [Run-2; no later measurement](../benchmark/007_crispr_regulation/README.md#run-history-and-comparison) | Horlbeck-2016 (library-level) |
| [008_crispr_epigenome-editing](008_crispr_epigenome-editing.md) | CRISPRoff epigenome editing | Blocked in Run-2, Run-3 and Run-4. No evaluation. | [Blocked in every run](../benchmark/008_crispr_epigenome-editing/README.md#run-history-and-comparison) | Nuñez-2021 (3 design rules) |
| [009_crispr_rna-targeting-cas13](009_crispr_rna-targeting-cas13.md) | Cas13 RNA targeting | RFcombined refits completed in Run-2; verified and carried in Run-4. | [Run-2 → Run-4](../benchmark/009_crispr_rna-targeting-cas13/README.md#run-history-and-comparison) | Wessels-2020, ρ ≈ 0.67 |
| [010_crispr_diagnostics](010_crispr_diagnostics.md) | CRISPR diagnostics (Cas12/Cas13 biosensors) | Numeric author-score replay completed in Run-3; not native inference. **Pathogen design review-only.** | [Run-2 → Run-3](../benchmark/010_crispr_diagnostics/README.md#run-history-and-comparison) | EasyDesign ρ 0.812, n=11,496 |
| [011_crispr_library-screen-design](011_crispr_library-screen-design.md) | pooled library / screen design | Shared Cas9 guide metrics, Run-4. Not screen validation. | [Run-1 → Run-4](../benchmark/011_crispr_library-screen-design/README.md#run-history-and-comparison) | RS3 tiling 84,609; Lukasiak-2024 (screen-level) |
| [012_crispr_plant-editing](012_crispr_plant-editing.md) | plant / crop editing | Author-score replay executed in Run-2. **Task inactive.** | [Run-2; no later measurement](../benchmark/012_crispr_plant-editing/README.md#run-history-and-comparison) | pending species adapter |
| [013_crispr_microbial](013_crispr_microbial.md) | microbial CRISPR design | Author-score replay executed in Run-2; not native inference. | [Run-2; no later measurement](../benchmark/013_crispr_microbial/README.md#run-history-and-comparison) | Yu-2024 (bacterial CRISPRi) |

Non-runnable scopes stay gated by design: pathogen-targeting diagnostics sequence design
is review-only (task 010 documents the gate; contrived/non-pathogen targets remain
runnable); plant editing is inactive pending a species adapter (task 012 documents the
refusal). Adding a task does not make its application biologically validated — benchmark
status is stated per task; local model/component evidence must not be generalized to an
unvalidated application.
