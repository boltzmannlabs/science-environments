# Task 17: Antibody specialist vs reference — tnfrsf9 igdesign cdr redesign

Task **17** · 1 specialist scientific records · 2 linked chat records. Repeated tables and chat views retain their identities and are not counted as independent experiments.

[Published reference and metric definitions](../../../definitions/task_017_tnfrsf9_igdesign_cdr_redesign/reference.md).

[Antibody specialist vs reference](specialist_vs_reference.md)

## Best verified specialist results

**hcdr123_rank2**: AF2-multimer HCDR123 scRMSD **0.92** versus matched control 1.2873 angstrom — **28.53% favorable score change**. Local AF2-Multimer, same native control and HCDR123 endpoint.

The highlighted result is metric-specific. The complete tables below include every available specialist workflow and saved revision; distinct protocols have separate leaders.

| Candidate | Metric | Matched reference | Specialist result | Candidate − reference | Favorable change |
|---|---|---|---|---|---|
| hcdr123_rank2 | AF2-multimer HCDR123 scRMSD (angstrom) | 1.2873 | 0.92 | -0.3673 | 28.53% |

## Runs included

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_001_specialist_20261130 | specialist | completed | scientific record | [run](../../../../runs/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130/run.json) · [config](../../../../config/tasks/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130.json) · [results](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130/REPORT.md) |
| run_003_igdesign_cdr_benchmark_specialist_20261128 | specialist | partial | chat: task17_subagent | [run](../../../../runs/task_017_tnfrsf9_igdesign_cdr_redesign/run_003_igdesign_cdr_benchmark_specialist_20261128/run.json) · [config](../../../../config/tasks/task_017_tnfrsf9_igdesign_cdr_redesign/run_003_igdesign_cdr_benchmark_specialist_20261128.json) · [results](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_003_igdesign_cdr_benchmark_specialist_20261128/REPORT.md) |

Reference columns distinguish published literature values from executed native/parent controls. Leaders apply to the stated metric, predictor, construct and sample scope. Score changes are computational results.

## Linked chat evidence

| Run / evidence record | Mode | Recorded status | Evidence type | Files |
|---|---|---|---|---|
| run_002_igdesign_colabfold_normal_20261112 | Agent Scientist | partial | chat: task17 | [run](../../../../runs/task_017_tnfrsf9_igdesign_cdr_redesign/run_002_igdesign_colabfold_normal_20261112/run.json) · [config](../../../../config/tasks/task_017_tnfrsf9_igdesign_cdr_redesign/run_002_igdesign_colabfold_normal_20261112.json) · [results](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_002_igdesign_colabfold_normal_20261112/REPORT.md) |

## Workflow outcomes

### run_001_specialist_20261130

[Scientific report](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130/scientific_report.md).

Saved shortlist, first five rows (original selection order).

| candidate_id | rank | scope | HCDR1 | HCDR2 | HCDR3 | mutations_vs_reference | independent_loss | aar_hcdr1 | aar_hcdr2 |
|---|---|---|---|---|---|---|---|---|---|
| reference_utomilumab | 0 | reference | GYSFSTYW | IYPGDSYT | ARGYGIFDY | 0 |  | 1.0 | 1.0 |
| hcdr3_only_rank1 | 1 | hcdr3_only | GYSFSTYW | IYPGDSYT | ARGAGVFDY | 2 | 0.3287 | 1.0 | 1.0 |
| hcdr3_only_rank2 | 2 | hcdr3_only | GYSFSTYW | IYPGDSYT | ARGEGVFDY | 2 | 0.3669 | 1.0 | 1.0 |
| hcdr3_only_rank3 | 3 | hcdr3_only | GYSFSTYW | IYPGDSYT | ARGAGIFDY | 1 | 0.3823 | 1.0 | 1.0 |
| hcdr3_only_rank4 | 4 | hcdr3_only | GYSFSTYW | IYPGDSYT | ARGAGLFDY | 2 | 0.4083 | 1.0 | 1.0 |

[Complete shortlist](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130/shortlist.csv).

## Highlighted endpoint

![Specialist computational results](figures/specialist_results.png)

## Complete benchmark tables

Each table preserves its original columns, units, sampling labels and comparison scope. Named revisions are retained as revisions, not additional experiments. Chat-observed tables document saved evidence and do not independently establish who generated it.

<details>
<summary>Table 1: scientific table — 63 rows</summary>


Records: `run_001_specialist_20261130`, `run_003_igdesign_cdr_benchmark_specialist_20261128`.


[benchmark_comparison.csv](../../../../results/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_specialist_20261130/benchmark_comparison.csv). Byte-identical copies are displayed once.


| endpoint_id | scope_budget | cdr_or_region | predictor | value | units | direction | source_class | source_scope | n | n_semantics | mean_aar | max_aar | n_full_recovery | reference_control_value | candidate_value | matched_status | comparability_reason |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E05 | reference control | HCDR1 | ABB2 | 0.2646 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR2 | ABB2 | 0.326 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR3 | ABB2 | 0.4191 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR123 | ABB2 | 0.3459 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | Fv | ABB2 | 0.3546 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR1 | ABB3 | 0.4546 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR2 | ABB3 | 0.3979 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR3 | ABB3 | 0.7384 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR123 | ABB3 | 0.5596 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | Fv | ABB3 | 0.4268 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR1 | ABB3-LM | 0.4905 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR2 | ABB3-LM | 0.4455 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR3 | ABB3-LM | 0.8773 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR123 | ABB3-LM | 0.6462 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | Fv | ABB3-LM | 0.4578 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR1 | ESMFold | 0.9242 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR2 | ESMFold | 0.79 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR3 | ESMFold | 1.972 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | HCDR123 | ESMFold | 1.3686 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E05 | reference control | Fv | ESMFold | 1.1179 | Angstrom | lower | released_source_reported | source-reported positive-control row (reference antibody own score) |  |  |  |  |  |  |  | not_applicable | Released context only; not reproduced under a matched predictor in this run. |
| E03 | hcdr3 1-shot | HCDR3 | IgDesign fp16 | 0.8889 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.8889 | 0.8889 |  | 1.0 | 0.8889 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E04 | hcdr3 best-of-100 | HCDR3 | IgDesign fp16 | 0.8889 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.8889 | 0.8889 |  | 1.0 | 0.8889 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E03 | hcdr123 1-shot | HCDR1 | IgDesign fp16 | 0.75 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.75 | 0.75 |  | 1.0 | 0.75 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E03 | hcdr123 1-shot | HCDR2 | IgDesign fp16 | 1.0 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 1.0 | 1.0 |  | 1.0 | 1.0 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E03 | hcdr123 1-shot | HCDR3 | IgDesign fp16 | 0.7778 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.7778 | 0.7778 |  | 1.0 | 0.7778 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E04 | hcdr123 best-of-100 | HCDR1 | IgDesign fp16 | 0.875 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.875 | 0.875 |  | 1.0 | 0.875 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E04 | hcdr123 best-of-100 | HCDR2 | IgDesign fp16 | 1.0 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 1.0 | 1.0 |  | 1.0 | 1.0 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E04 | hcdr123 best-of-100 | HCDR3 | IgDesign fp16 | 0.8889 | fraction | higher | main_computed_candidate | masked native reconstruction, native retained in evaluator | 100 | sampling pool (one-shot value is declared index-0 sample from this pool) | 0.8889 | 0.8889 |  | 1.0 | 0.8889 | matched | Native sequence retained in evaluator; 1-shot and best-of-100 kept separate. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.0602 | Angstrom | lower | main_recomputed_control | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 |  | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.6226 | Angstrom | lower | main_recomputed_control | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 |  | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.8053 | Angstrom | lower | main_recomputed_control | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 |  | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 1.2873 | Angstrom | lower | main_recomputed_control | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 |  | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.1382 | Angstrom | lower | main_recomputed_control | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 |  | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.118 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.118 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.6466 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.6466 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.8218 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.8218 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 1.3147 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 1.3147 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.1487 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.1487 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.018 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.018 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.5197 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.5197 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.2962 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.2962 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 1.0114 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 1.0114 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.0983 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.0983 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.0325 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.0325 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.6402 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.6402 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.329 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.329 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 1.0527 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 1.0527 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.0895 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.0895 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.0293 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.0293 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.6334 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.6334 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.3468 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.3468 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 1.0585 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 1.0585 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.0898 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.0898 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.0 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.0 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.5471 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.5471 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.0937 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.0937 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 0.92 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 0.92 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.0756 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.0756 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR1 | AF2-multimer v3 (ColabFold) | 1.0414 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.0602 | 1.0414 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR2 | AF2-multimer v3 (ColabFold) | 0.605 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 0.6226 | 0.605 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR3 | AF2-multimer v3 (ColabFold) | 1.1086 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.8053 | 1.1086 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | HCDR123 | AF2-multimer v3 (ColabFold) | 0.9522 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.2873 | 0.9522 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |
| E05 | own protocol | Fv | AF2-multimer v3 (ColabFold) | 1.0677 | Angstrom | lower | main_computed_candidate | antigen-free paired Fv, no templates, CA, framework Kabsch | 1 |  |  |  |  | 1.1382 | 1.0677 | matched | Own protocol, NON-COMPARABLE to released predictor rows; sequence_match=True. |


</details>


[Evaluation guide](../../README.md).
