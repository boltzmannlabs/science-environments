# TASK-014 — Electrostatics-Aware Activation Barrier Evaluation in SAM Methyltransferases

## Metadata
- Task ID: TASK-014
- Environment: Denovo-Enzyme-Design
- Owner/team: enzyme-engineering
- Status: active
- Complexity tier: M
- Created: 2026-12-10
- Updated: 2026-12-24

## Objective
Execute a complete, reproducible computational workflow for **Electrostatics-Aware Activation Barrier Evaluation in SAM Methyltransferases** in `Denovo-Enzyme-Design`. Select appropriate tools independently from available Boltzmann, ToolUniverse, or verified scientific Python libraries matching the capability classes in [ENVIRONMENT_SPEC.md](../../ENVIRONMENT_SPEC.md).

## Inputs
| Input | Required | Format | Description / source |
|---|---|---|---|
| `input_manifest.json` | yes | JSON | Verified public starting identifiers (`./inputs/input_manifest.json`) |
| Public PDB structures | yes | PDB / FASTA | `3BWM` (fetched on demand via `prepare_task_inputs.py`) |
| Public UniProt sequences | no | FASTA | `P21964` |
| Substrate SMILES | yes | SMILES | `Oc1ccccc1O` |
| Product SMILES | no | SMILES | `COc1ccccc1O` |

## Public Starting Inputs
- **Target System / Parent Enzyme:** Catechol O-methyltransferase (COMT) SAM-dependent methyltransferase active-site barrier
- **Organism / Scope:** Homo sapiens / Rattus norvegicus (SAM-MTase extension)
- **EC Classification:** `2.1.1.6`
- **Assembly Mode:** `monomer`
- **Cofactor / Metal Specification:** S-adenosyl-L-methionine (SAM), Mg(II) [cofactor-extension task]
- **Protected Catalytic / Motif Residues:** `K144, D141, D169, N170, E199`
- **Public Dataset / Benchmark Source:** Public COMT (3BWM) SAM-dependent methyltransferase active-site cluster + catechol/guaiacol SMILES (cofactor extension)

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
- Public dataset/benchmark source: Public COMT (3BWM) SAM-dependent methyltransferase active-site cluster + catechol/guaiacol SMILES (cofactor extension)
