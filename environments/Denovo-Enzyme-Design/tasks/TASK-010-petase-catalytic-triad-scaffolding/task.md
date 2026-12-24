# TASK-010 — De Novo PET-Hydrolase Catalytic-Triad Scaffolding

## Metadata
- Task ID: TASK-010
- Environment: Denovo-Enzyme-Design
- Owner/team: enzyme-engineering
- Status: planned
- Complexity tier: S
- Created: 2026-12-10
- Updated: 2026-12-24

## Objective
Execute a complete, reproducible computational workflow for **De Novo PET-Hydrolase Catalytic-Triad Scaffolding** in `Denovo-Enzyme-Design`. Select appropriate tools independently from available Boltzmann, ToolUniverse, or verified scientific Python libraries matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md).

## Inputs
| Input | Required | Format | Description / source |
|---|---|---|---|
| `input_manifest.json` | yes | JSON | Verified public starting identifiers (`./inputs/input_manifest.json`) |
| Public PDB structures | yes | PDB / FASTA | `5XJH` (fetched on demand via `prepare_task_inputs.py`) |
| Public UniProt sequences | no | FASTA | `A0A0K8P6T7` |
| Substrate SMILES | yes | SMILES | `OCCOC(=O)c1ccc(C(=O)OCCO)cc1` |
| Product SMILES | no | SMILES | `OCCOC(=O)c1ccc(C(=O)O)cc1.OCCO` |

## Public Starting Inputs
- **Target System / Parent Enzyme:** De novo PET-hydrolase scaffolding Ser-His-Asp catalytic triad from IsPETase
- **Organism / Scope:** De novo (IsPETase triad motif)
- **EC Classification:** `3.1.1.101`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** none
- **Protected Catalytic / Motif Residues:** `S160, D206, H237`
- **Public Dataset / Benchmark Source:** Public IsPETase (5XJH) Ser160-Asp206-His237 triad + BHET substrate for de novo scaffolding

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
- Public dataset/benchmark source: Public IsPETase (5XJH) Ser160-Asp206-His237 triad + BHET substrate for de novo scaffolding
