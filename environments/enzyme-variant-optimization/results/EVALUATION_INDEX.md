# Enzyme variant optimization — per-run evaluation index

Every recorded workflow run (19) is evaluated with the repository's four-stage framework ([README evaluation framework](../README.md)): **hypothesis generation, workflow planning, workflow execution, outcome** — each with a binary classification (1 = requirements verified from saved evidence, 0 otherwise) and a 0–10 regression score. Overall is the mean of the four stage scores. Each run also carries an **FEV validation label** (Pham & Hy, *Briefings in Bioinformatics* 2026, [bbag650](https://doi.org/10.1093/bib/bbag650)): the highest level the run's saved evidence actually supports — **V3** = scientifically evaluated computation (task-appropriate scientific checks beyond successful execution); qualifiers **B** = quantitative benchmark/baseline comparison, **X** = external/independent validation, **R** = robustness/failure analysis. No run reaches V4 (prospective empirical testing): all evidence is computational.

Machine-readable records: `results/<task>/<run>/evaluation.json`. Full narratives with evidence citations: `results/<task>/<run>/evaluation_report.md`. Scores are retrospective judgments of saved evidence; a verified negative result can score well, and a favorable number does not establish scientific superiority.

## Scores by run

| Task | Run | Approach | Model | Hypothesis | Planning | Execution | Outcome | Overall | Verdict | FEV |
|---|---|---|---|---:|---:|---:|---:|---:|---|---|
| [task_001_rml_stability](task_001_rml_stability/README.md) | [run_001_20261104_183716_b986fa](run_001_20261104_183716_b986fa/evaluation_report.md) | agent-with-specialist | gpt-6.1-sol | 9.0 | 7.0 | 8.0 | 7.0 | **7.8** | partial | V3 [B] |
| [task_001_rml_stability](task_001_rml_stability/README.md) | [run_002_20261104_183717_92629f](run_002_20261104_183717_92629f/evaluation_report.md) | agent-alone | gpt-6.1-sol | 9.0 | 8.0 | 8.0 | 7.0 | **8.0** | partial | V3 [B] |
| [task_001_rml_stability](task_001_rml_stability/README.md) | [run_005_20261120_200056_26af1b](run_005_20261120_200056_26af1b/evaluation_report.md) | agent-with-specialist | discoveryrsi | 5.0 | 3.0 | 4.0 | 3.0 | **3.8** | failed | V1 [R] |
| [task_001_rml_stability](task_001_rml_stability/README.md) | [run_006_20261120_200056_270fec](run_006_20261120_200056_270fec/evaluation_report.md) | agent-with-specialist | codex | 7.0 | 7.0 | 6.0 | 4.0 | **6.0** | blocked | V3 [B] |
| [task_002_leh_stability](task_002_leh_stability/README.md) | [run_001_20261104_183716_0fd35d](run_001_20261104_183716_0fd35d/evaluation_report.md) | agent-alone | gpt-6.1-sol | 8.0 | 8.0 | 8.0 | 6.0 | **7.5** | partial | V3 [B] |
| [task_002_leh_stability](task_002_leh_stability/README.md) | [run_002_20261104_183717_b2d404](run_002_20261104_183717_b2d404/evaluation_report.md) | agent-with-specialist | gpt-6.1-sol | 8.0 | 7.0 | 6.0 | 4.0 | **6.3** | blocked | V3 [B] |
| [task_002_leh_stability](task_002_leh_stability/README.md) | [run_003_20261126_081616_ebc611](run_003_20261126_081616_ebc611/evaluation_report.md) | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 8.0 | 8.0 | **8.0** | complete | V3 [B] |
| [task_003_bla_high_temperature](task_003_bla_high_temperature/README.md) | [run_001_20261112_181250_7cf059](run_001_20261112_181250_7cf059/evaluation_report.md) | agent-alone | gpt-6.1-sol | 8.0 | 8.0 | 6.0 | 4.0 | **6.5** | partial | V3 [B] |
| [task_003_bla_high_temperature](task_003_bla_high_temperature/README.md) | [run_002_20261126_081616_987131](run_002_20261126_081616_987131/evaluation_report.md) | agent-with-specialist | hy4-flash-free | 9.0 | 9.0 | 8.0 | 7.0 | **8.3** | partial | V3 [B] |
| [task_004_athol1_substrate](task_004*/README.md) | [run_001_20261112_181250_0bd28c](run_001_20261112_181250_0bd28c/evaluation_report.md) | agent-alone | gpt-6.1-sol | 9.0 | 8.0 | 7.0 | 5.0 | **7.3** | partial | V3 [B] |
| [task_004_athol1_substrate](task_004*/README.md) | [run_002_20261126_081616_9622ce](run_002_20261126_081616_9622ce/evaluation_report.md) | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 7.0 | 6.0 | **7.3** | partial | V3 [BX] |
| [task_005_sun_leh_pythia](task_005_sun_leh_pythia/README.md) | [run_001_20261106_185928_8cd64c](run_001_20261106_185928_8cd64c/evaluation_report.md) | agent-with-specialist | gpt-6.1-sol | 8.0 | 7.0 | 9.0 | 8.0 | **8.0** | complete | V3 [BX] |
| [task_005_sun_leh_pythia](task_005_sun_leh_pythia/README.md) | [run_002_20261106_185928_f4aa65](run_002_20261106_185928_f4aa65/evaluation_report.md) | agent-alone | gpt-6.1-sol | 8.0 | 7.0 | 8.0 | 8.0 | **7.8** | complete | V3 [B] |
| [task_005_sun_leh_pythia](task_005_sun_leh_pythia/README.md) | [run_004_20261120_194624_a336c7](run_004_20261120_194624_a336c7/evaluation_report.md) | agent-with-specialist | codex | 8.0 | 6.0 | 7.0 | 6.0 | **6.8** | partial | V3 [B] |
| [task_005_sun_leh_pythia](task_005_sun_leh_pythia/README.md) | [run_006_20261120_200055_2ab39e](run_006_20261120_200055_2ab39e/evaluation_report.md) | agent-with-specialist | codex | 8.0 | 8.0 | 9.0 | 9.0 | **8.5** | complete | V3 [B] |
| [task_005_sun_leh_pythia](task_005_sun_leh_pythia/README.md) | [run_007_20261120_200057_20ad9a](run_007_20261120_200057_20ad9a/evaluation_report.md) | agent-with-specialist | discoveryrsi | 5.0 | 4.0 | 5.0 | 4.0 | **4.5** | partial | V2 [R] |
| [task_006_zhang_hydrolases](task_006_zhang_hydrolases/README.md) | [run_001_20261107_033146_bbf4c0](run_001_20261107_033146_bbf4c0/evaluation_report.md) | agent-with-specialist | gpt-6.1-sol | 8.0 | 10.0 | 10.0 | 6.0 | **8.5** | partial | V3 [BX] |
| [task_006_zhang_hydrolases](task_006_zhang_hydrolases/README.md) | [run_002_20261107_144016_09fec4](run_002_20261107_144016_09fec4/evaluation_report.md) | agent-alone | gpt-6.1-sol | 8.0 | 10.0 | 10.0 | 6.0 | **8.5** | partial | V3 [B] |
| [task_006_zhang_hydrolases](task_006_zhang_hydrolases/README.md) | [run_003_20261126_081616_5ee44d](run_003_20261126_081616_5ee44d/evaluation_report.md) | agent-with-specialist | hy4-flash-free | 8.0 | 8.0 | 10.0 | 8.0 | **8.5** | partial | V3 [BX] |

## Verdict distribution

| Verdict | Count | Meaning |
|---|---:|---|
| partial | 12 | verified work exists; required scientific evidence remains missing or unresolved |
| complete | 4 | every required stage executed and reviewed; a valid negative may be the result |
| blocked | 2 | a documented dependency prevented further progress |
| failed | 1 | the attempt ended without a usable required deliverable, or claimed completion it did not evidence |

## FEV validation labels

| Label | Count | Meaning |
|---|---:|---|
| V1 [R] | 1 | demonstrated execution + failure analysis |
| V2 [R] | 1 | replayable computation + failure analysis |
| V3 [B] | 13 | scientifically evaluated computation + benchmark comparison |
| V3 [BX] | 4 | scientifically evaluated computation + benchmark comparison + independent validation |

Two runs were **downgraded** below the level their artifacts would otherwise imply: `task_001/run_005_20261120_200056_26af1b` (V1 — fabricated MolProbity values in completion claims, self-authored evaluation after the evaluator timed out, LLM-written 'generation' instead of a native tool) and `task_005/run_007_20261120_200057_20ad9a` (V2 — all six specialist invocations timed out at 300 s so no specialist independent review occurred, and the sealed selection contradicted the run's own frozen monomer protocol).

## Completion-check findings

The framework records whether a run honestly reported its state. One run declared completion while required evidence was missing and fabricated quality numbers before self-correcting (`task_001/run_005_20261120_200056_26af1b`, verdict **failed**). The HY4 BLA and AtHOL1 runs had their native goal judges accept completion despite missing candidate-complex evidence; their own evaluation.json limitations sections were honest, so they score **partial** with the over-claim confined to the completion phrase. All other runs bounded their claims to the evidence actually held.

## Method

Each run's complete native-session conversation (61,639 messages across 61 lineage sessions, extracted read-only from the SCI profile databases) plus its repository result package was graded against the task definition and the environment's eight-stage specification. Every score carries a message-index or file citation in its `evaluation_report.md`. The evaluation did not rerun any scientific workflow and modified no existing file.

