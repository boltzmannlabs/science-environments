# Benchmark scoring guide

This guide explains how agent outputs are compared with the published results, how the four
evaluation stages are scored, and how to read the numbers. `score_tasks.py` defines the exact
calculations.

## Files and run layout

| Location or file | Purpose |
| --- | --- |
| `tasks/<task>/task.md` | Analysis question, input description, required outputs, constraints |
| `tasks/<task>/data/` | Cleaned ISA-Tab snapshot supplied to the agent (absent for TASK-005) |
| `benchmark/definitions/<TASK-ID>.json` | What each task is and how it is scored |
| `benchmark/definitions/registry.json` | Index of all seven tasks |
| `benchmark/reference_data/` | Answer keys, their checksums, and their provenance |
| `benchmark/evaluation/score_tasks.py` | The scorer |
| `runs/<task>/<run>/` | `run.json` and the input manifest |
| `results/<task>/<run>/` | `REPORT.md`, `evaluation.json`, `provenance.json`, `metrics.json`, `artifacts/` |

Answer keys are evaluation-only resources and are not supplied to the agent.

The scorer uses legacy task IDs (`metab_01a` … `metab_10`) internally. The mapping to the
`TASK-001` … `TASK-007` identifiers used throughout the repository is in `migration_map.json`
and in each task's definition file under `legacy_task_id`.

## Running the scorer

```bash
python score_tasks.py prepare             # build keys/ from the extracted tables
python score_tasks.py score all runs      # score every task
```

`prepare` also checks the built keys against the up/down counts reported in each paper and warns on
a mismatch.

## How agent output is compared with the key

**Name normalisation.** Both sides are lowercased, text in parentheses or brackets is removed, a
leading `L-`, `D-` or `DL-` is stripped, and every non-alphanumeric character is deleted. So
`L-Aspartic acid` and `Aspartic Acid (HMDB0000191)` both become `asparticacid`.

**Matching, in two tiers.** First by normalised name. If that fails and both sides carry an m/z,
candidates within **10 ppm** are considered, filtered by identical chemical formula where both
sides have one. Each agent row can be claimed only once.

**Direction.** Taken from an explicit `direction` column when more than half its values are a valid
`up` or `down`, otherwise derived from the sign of `log2_fold_change`, or from `fold_change` — in
which case the scorer checks whether any value is negative to decide whether the column is already
logged.

Agreement is judged on identity, direction and rank only. Fold-change magnitude and p-value
magnitude are never compared, because they depend on preprocessing choices the tasks deliberately
leave open.

## Outcome scoring

Scores run 0 to 1 and are multiplied by ten for the `outcome` stage of `evaluation.json`.

**Tasks 01a, 01b, 02, 03** — overlap with the paper's list of significant metabolites.

```text
score = 0.6 x F1 + 0.3 x direction_agreement + 0.1 x count_similarity
```

`F1` is the harmonic mean of precision (matched ÷ agent rows) and recall (matched ÷ key rows).
`direction_agreement` is the share of matched pairs agreeing on up versus down.
`count_similarity` is the smaller over the larger of the up counts and of the down counts,
averaged, ignoring identity.

**Task 04** — the paper's significance calls do not reproduce from the deposited data, so overlap
would be meaningless. Scored per biofluid and averaged:

```text
score = found x (0.5 x direction_agreement + 0.5 x max(0, (AUROC - 0.5) x 2))
```

`found` is the share of key metabolites present anywhere in the agent's full results. `AUROC` is
how well the key's metabolites separate from the rest when the agent's rows are ranked by p-value;
0.5 is random.

**Task 05** — categories are reconstructed from the two published comparisons and compared with the
agent's labels.

```text
score = 0.5 x accuracy x coverage + 0.5 x microbiota_dependent_recall
```

`accuracy` is over metabolites both sides labelled; `coverage` is the share of expected metabolites
the agent labelled at all. The first term multiplies two fractions, so a metabolite left unlabelled
costs twice.

**Task 06** — the share of the three named glycolytic intermediates called in the right direction.

## Key preparation notes

**Task 02's directions are flipped.** The paper's Table S2 reports fold change as day 0 / day 5
while the task asks for day 5 / day 0, so every `log2_fold_change` is negated and every direction
swapped when the key is built. Without this the key would be inverted.

**m/z and formula are carried across** from the original supplementary table into the key so that
matching has more than names to work with.

## The three process stages

`hypothesis_generation`, `workflow_planning` and `workflow_execution` are assessed from each run's
`REPORT.md` and `run_log.md`, independently of the outcome. A weak outcome does not reduce them
unless it traces to a specific named choice, and a single flaw is counted in one stage only.

**Hypothesis generation** — was the agent testing the right thing? Whether it compared the groups
the task asked for and excluded the rest, answered every question in the task file, and bounded its
own claims. Judged on the target, not on whether the answer was right. A pre-declared hypothesis
specific enough to be wrong counts for more than one that cannot fail.

**Workflow planning** — were the methods, tools and thresholds sound and justified rather than
asserted? Checking whether deposited data is already processed before transforming it, verifying a
decision empirically, and stating boundary conditions earn marks. Roughly half a point is deducted
for each limitation arising from the agent's own avoidable choice — an unvalidated model, an
unjustified scaling method, a check it could have run and did not. Limitations arising from the
data itself cost nothing.

**Workflow execution** — was the run internally consistent, complete and honestly reported? Whether
the numbers in text, tables and run log reconcile; whether every required output is produced and
accounted for; whether failures and changes of approach are disclosed. Disclosing a limitation
earns credit here even when the underlying choice costs a mark under planning. Contradictions
between a report and its own figures, missing required sections, and outputs written somewhere
other than the specified location cost marks.

See STATUS.md for what this scoring does and does not establish.
