# D2R peripheral candidate prioritisation — RUN-RSI

- Task ID `TASK-001`
- Run ID `RUN-RSI`
- Execution status `completed`
- Configuration `CFG-TASK-001` version 1, documenting the published task inputs and output contract

## Execution and evidence

The agent delivered a shortlist and priorities. The submission records incomplete component outputs, and the evaluator found the brain-access selection claim unsupported. The [original agent report](agent-report.md) describes the method, ranking, and limitations. The [evaluator review](benchmark-review.md) records the historical comparison with the [benchmark criteria](../../../benchmark/definitions/BM-001/README.md).

The evaluator review flags the use of an inhibitor-probability endpoint to infer substrate efflux and the use of energy units for a unitless affinity score. Evidence is computational. Raw platform jobs, prepared inputs, and complete execution logs are outside this publication.

## Preserved files

- [assessment.json](assessment.json)
- [diffdock_mapped.csv](artifacts/diffdock_mapped.csv)
- [integrated_raw.csv](artifacts/integrated_raw.csv)
- [pose_distances.json](artifacts/pose_distances.json)
- [ranked_candidates.csv](artifacts/ranked_candidates.csv)
- [agent-report.md](agent-report.md)
- [tiera_strict_audit.csv](artifacts/tiera_strict_audit.csv)
- [vina_ranking.csv](artifacts/vina_ranking.csv)

## Reproducibility

- [Task definition](../../../tasks/TASK-001-d2r-peripheral-candidate-prioritisation/task.md)
- [Task configuration](../../../config/tasks/TASK-001.json)
- [Run record](../../../runs/TASK-001/RUN-RSI/run.json)
- [Source input manifest](../../../runs/TASK-001/RUN-RSI/input/manifest.json)
- [Result provenance and original filenames](provenance.json)

Historical workspace paths in the original report and assessment identify files from the original execution. The provenance record lists the files available in this publication.
