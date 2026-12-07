# BM-001 — Reference-run review

This document is the benchmark review, not the structured machine-readable evaluation record referenced by `evaluation_record` in the provenance file. It records the comparison against the published imidazole crop-protection study.

- Task ID `TASK-001`
- Run ID `RUN-20261126-001`
- [Benchmark protocol](../../../benchmark/definitions/BM-001/README.md)
- [Consolidated report](artifacts/sha256-b45c363639867f94_python-docx_20261127T054554Z_run-20261126-001_gpt-6.2-sol_compounds32_evidencefiles2066.docx)

| Comparison | Reference-run observation |
| --- | --- |
| Identity | All 32 Table S1 IDs retained. Twenty-seven concordant neutral graphs were eligible, three records were ionic, and two were unresolved. |
| Physicochemical screen | 26 of 27 eligible graphs met all five thresholds. In the published nomination panel (29–32), the independent cutoff outcomes agreed on all four IDs. ID 30 exceeded the shared donor limit. The cLogP calculations used different methods. |
| Efficacy nominations | The paper nominated IDs 29–32 across its activity categories. The independent activity transfer gates yielded no supported efficacy nominations, so there were zero shared nominations. |
| Biodegradation | Independent positive class screens covered IDs 12–15 and 18. The paper reported negative predictions for those IDs. Model coverage and applicability limit agreement comparisons across the cohort. |
| Docking | The reference run recovered cognate poses for three setups and used two surrogate pockets for exploratory screening. The paper and reference run used different docking engines and protocols. |

The consolidated report also reproduces historical comparisons. Its historical zero-target redocking outcome belongs to a different run. The reported activity and environmental outcomes are computational.
