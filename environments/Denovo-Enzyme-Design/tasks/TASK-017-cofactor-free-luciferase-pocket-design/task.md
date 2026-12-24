# TASK-017 — Cofactor-Free Luciferase Active-Site Pocket Design

## Metadata
- Task ID: TASK-017
- Environment: Denovo-Enzyme-Design
- Owner/team: enzyme-engineering
- Status: planned
- Complexity tier: L
- Created: 2026-12-10
- Updated: 2026-12-24

## Objective
Execute a complete, reproducible computational workflow for **Cofactor-Free Luciferase Active-Site Pocket Design** in `Denovo-Enzyme-Design`. Select appropriate tools independently from available Boltzmann, ToolUniverse, or verified scientific Python libraries matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md).

## Inputs
| Input | Required | Format | Description / source |
|---|---|---|---|
| `input_manifest.json` | yes | JSON | Verified public starting identifiers (`./inputs/input_manifest.json`) |
| Public PDB structures | yes | PDB / FASTA | `7QXR` (fetched on demand via `prepare_task_inputs.py`) |
| Substrate SMILES | yes | SMILES | `O=c1c(Cc2ccccc2)nc2cc(-c3ccccc3)cnc2n1` |

## Public Starting Inputs
- **Target System / Parent Enzyme:** De novo cofactor-free diphenylterazine (DTZ) luciferase (LuxSit-i / NTF2 scaffold)
- **Organism / Scope:** De novo (NTF2-like scaffold)
- **EC Classification:** `1.13.12.-`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** none (cofactor-free O2-dependent chemiluminescence)
- **Protected Catalytic / Motif Residues:** `R98`
- **Public Dataset / Benchmark Source:** Public NTF2-like de novo luciferase template (7QXR) + diphenylterazine (DTZ) substrate SMILES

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
- Public dataset/benchmark source: Public NTF2-like de novo luciferase template (7QXR) + diphenylterazine (DTZ) substrate SMILES
