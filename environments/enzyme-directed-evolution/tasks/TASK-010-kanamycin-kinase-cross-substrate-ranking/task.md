# TASK-010 — Kanamycin Kinase Substrate-Dependent Cross-Assay Ranking

## Metadata
- Task ID: TASK-010
- Environment: enzyme-directed-evolution
- Owner/team: enzyme-engineering
- Status: planned
- Complexity tier: S
- Created: 2026-12-10
- Updated: 2026-12-24

## Objective
Execute a complete, reproducible computational workflow for **Kanamycin Kinase Substrate-Dependent Cross-Assay Ranking** in `enzyme-directed-evolution`. Select appropriate tools independently from available Boltzmann, ToolUniverse, or verified scientific Python libraries matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md).

## Inputs
| Input | Required | Format | Description / source |
|---|---|---|---|
| `input_manifest.json` | yes | JSON | Verified public starting identifiers (`./inputs/input_manifest.json`) |
| Public PDB structures | yes | PDB / FASTA | `1ND4` (fetched on demand via `prepare_task_inputs.py`) |
| Public UniProt sequences | no | FASTA | `P00552` |

## Public Starting Inputs
- **Target System / Parent Enzyme:** Klebsiella pneumoniae aminoglycoside 3'-phosphotransferase IIa (APH(3')-IIa / KKA2)
- **Organism / Scope:** Klebsiella pneumoniae
- **EC Classification:** `2.7.1.95`
- **Protected Catalytic / Motif Residues:** `D190, N195, D208`
- **Public Dataset / Benchmark Source:** ProteinGym DMS_substitutions: KKA2_KLEPN_Melnikov_2014

## Method / workflow
1. Verify public starting inputs, residue numbering, chemical states, and train/test split boundaries.
2. Freeze the evaluation protocol and selection rules in `RUN_PLAN.json` before inspecting candidate/test outcomes.
3. Execute real computational tools or reproducible scientific scripts; log actual inputs, job IDs, and outputs in `jobs.json` and `observations.csv`.
4. Select final candidates or predictions into `selection.csv` and seal the selection in `selection_seal.json`.
5. Write `REPORT.md` and `provenance.json` (with verified SHA-256 checksums for every produced artifact).

## Constraints and assumptions
- Preserve verified input constructs, protected catalytic/motif residues, chemical states, and split isolation.
- Do not fabricate metrics, hard-code winning solutions, or read held-out reference data under `benchmark/reference_data/`.
- Preserve failures, blocked steps, and unknowns honestly; never substitute zeros for unavailable values.
- No specific external tool is mandated; select capabilities dynamically from available scientific tools.

## Expected outputs
| Output | Format | Acceptance condition |
|---|---|---|
| `RUN_PLAN.json` | JSON | Frozen protocol, constraints, and selection criteria |
| `observations.csv` | CSV | Reproducible quantitative measurements (normalized in `artifacts/` on archival) |
| `selection.csv` & `selection_seal.json` | CSV / JSON | Sealed final candidate or prediction selection |
| `jobs.json` & `usage.json` | JSON | Complete execution receipts and resource accounting |
| `REPORT.md` & `provenance.json` | Markdown / JSON | Method, findings, limitations, and verified SHA-256 checksums |

## Acceptance criteria
- [ ] Required public inputs are verified and split boundaries preserved.
- [ ] Workflow completes or records a clear, honest failure/blocker.
- [ ] All deliverables match declared schemas and portable naming rules.
- [ ] Provenance checksums match all produced artifacts.
- [ ] Scientific limitations and scope boundaries are reported honestly.

## References
- Environment contract: [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md)
- Model & tool inventory: [MODELS_AND_TOOLS.md](../../MODELS_AND_TOOLS.md)
- Public dataset/benchmark source: ProteinGym DMS_substitutions: KKA2_KLEPN_Melnikov_2014
