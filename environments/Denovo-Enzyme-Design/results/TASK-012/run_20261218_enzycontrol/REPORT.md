# TASK-012 report: EnzyControl substrate-conditioned backbone design

Run: `run_20261218_enzycontrol` | Status: `partial` | Target: PDB `1VA4` chain A (`UniProt P22862`, `EC 3.1.1.1`)

## Objective

Generate substrate-conditioned enzyme backbones using EnzyControl / Genzyme_Generation on `1VA4` chain A and evaluate designability (`scRMSD < 2.0 A`), fold confidence (`pLDDT > 80`), EC match rate (`>= 0.504`), and ligand clashes (`>= 1.5 A`).

## What was executed

1. **Input preparation:** Downloaded and verified `1VA4.pdb` and extracted chain A (`00_inputs/1VA4_chainA.pdb`, SHA-256 `f1a3f124...`).
2. **Hosted tool submission:** `enzycontrol` is not a callable job in the connector catalog; `Genzyme_Generation` was submitted as the declared substitute (`doc_id: 6b24d5fa8ca12fe4cf9c87ff`, no seed required by schema).
3. **Status retrieval:** `boltzmann_status` returned invalid JSON; zero generated structures or design artifacts were returned.

## Numerical findings

- `scRMSD`, `pLDDT`, `EC match rate`, and `clash count`: `unavailable` (0 design artifacts returned).

## Incomplete endpoints and limitations

- Hosted `Genzyme_Generation` job status could not be parsed; downstream LigandMPNN, refolding, and clash checks were not executed.
