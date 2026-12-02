# Environment specification

The `small-molecule-hit-identification` environment defines goal-oriented compound prioritisation tasks. Each task uses a fixed supplied library, target structure, and reference controls. The execution agent chooses tools, interprets results, and accounts for input or execution failures.

## Inputs and execution

Each [task profile](config/tasks/) identifies its input files and an immutable source revision. The task documents define the allowed candidate pool, constraints, and expected outputs. The source bundles contain the original data. The run input manifests record the checksums of the selected files. Working directories and runtime access are supplied with each execution request.

## Output contract and review

The task expects a ranked CSV, JSON assessment and a Markdown report. The task definition specifies shortlist and priority counts, evidence requirements, and how to report shortfalls. Candidate comparisons must use the task's reference controls and identify the scoring method and limitations. Review criteria and published references are in the [benchmark definitions](benchmark/definitions/).

Historical runs preserve the information available in the publication. The task requires reviewers to assess the scientific interpretation manually. Output completeness and file validation establish technical consistency. Experimental claims require appropriate evidence.
