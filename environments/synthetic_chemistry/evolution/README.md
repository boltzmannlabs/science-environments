# Evolution — per-task metric reports

Per-task ChemEval2 and FEV metric reports for the synthetic_chemistry environment (Rebolt branch).

**No original tasks were rerun.** All inputs are saved responses, references, checkpoints, tool logs and artifacts already present on branch `Rebolt` (the environment lives at `environments/synthetic_chemistry/`).

## Framework summary

- **ChemEval2** (ACL Anthology, Findings EMNLP 2026): checkpoint-based evaluation. Metrics: OA (Overall Accuracy), FA (Final-Answer Accuracy), TCP (Tool Call Precision), TCR (Tool Call Recall), plus a separately labelled fully correct problem rate.
- **FEV** (Pham & Hy 2026, Briefings in Bioinformatics, doi:10.1093/bib/bbag650): Functionality–Evidence–Validation framework. F1–F6 (functionality) and E1–E6 (evidence) categories, adapted explicitly to chemistry. Validation levels V0–V4 with prerequisite levels and qualifiers.

**FEV paper caveat**: the paper's full text could not be downloaded — the tokenized Silverchair link returns "Your session has timed out" and the OUP PDF is behind a Cloudflare challenge. The shape of F1–F6 / E1–E6 categories (planning, coordination, execution, trace capture, repair, verification; traceability, sources, limitations, provenance, etc.) is adapted from the framework's structure; exact category texts are **not independently verified**. FEV profiles are therefore framework-anchored but incomplete.

## Structure

- `evolution/<task-name>/chem_eval2.md` — per-task ChemEval2 metrics + fully correct problem rate
- `evolution/<task-name>/fev_profile.md` — per-task FEV functionality and evidence profile + validation level

## Validation levels (FEV)

- **V0** — illustrative output
- **V1** — demonstrated execution (tool ran, output exists)
- **V2** — replayable computation (saved outputs can be re-derived/re-checked)
- **V3** — scientifically evaluated computation (matched metrics vs reference/literature)
- **V4** — prospective empirical evaluation (new experiments vs reference)

Prerequisites: V1 → V2 → V3 → V4. **V3 is never awarded from accuracy alone; V4 is never awarded from predictions or previously published experiments.**

## Per-task validation levels (this review)

| Task | V0 | V1 | V2 | V3 | V4 | Final |
|---|---|---|---|---|---|---|
| task-01-fluorinated-quinoline-retrosynthesis | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |
| task-02-impurity-retrosynthesis | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |
| task-03-indole-forward-prediction | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |
| task-04-pdnhc-suzuki-miyaura-optimization | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |
| task-05-microwave-catalytic-amidation | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |
| task-06-green-solvent-suzuki-optimization | ✓ | ✓ | ✓ | ✗ | ✗ | **V2** |

V3 is **not met** in any task this review — no matched, independent literature metrics, no measured yield or structure-validated experiment exists. V4 is **not met** in any task. These levels are qualified; do not invent a combined score.
