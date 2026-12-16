# TASK-001 — Independent alkali-metal battery electrolyte discovery

This environment's repository-assigned identifier is `TASK-001`; the source task identifier from the original request and archived run is `independent_alkali_metal_electrolyte_discovery`. The two identifiers refer to the same task and are kept distinct for repository organization. See the [preserved execution prompt](execution-prompt.md), and [configuration](../../config/tasks/TASK-001.json).

## Objective

Discover and evaluate promising molecular candidates for next-generation alkali-metal battery electrolytes through an independent, end-to-end computational investigation: dataset discovery and preparation, structural validation, frozen-threshold three-criterion screening, ML surrogate training and validation, high-accuracy thermochemical re-validation, solvation and ion-coordination assessment, and integrated candidate ranking.

## Inputs and acceptance criteria

- Apply the frozen thresholds with strict inequalities (ΔHf < 0 kcal/mol, GW LUMO > −2.00 eV, GW HOMO < −6.65 eV) to 1,080,843 structurally valid molecules from four public datasets; missing values classified as unevaluated.
- Maintain stable molecule_id / SMILES provenance throughout the investigation.
- Report ML surrogate models with held-out validation metrics, labeled as ML predictions and never entering the frozen primary screen.
- High-accuracy thermochemical validation using a documented CCSD(T)/cc-pVDZ atomization-energy route as the G4MP2 substitute, with an explicit benchmark against experimental references.
- Report solvation, ion coordination, DFT IP/EA, and GW spot-check results with explicit method labels.
- Produce a comprehensive final report and a structured verification record that distinguishes completed, partial, and unperformed work.
