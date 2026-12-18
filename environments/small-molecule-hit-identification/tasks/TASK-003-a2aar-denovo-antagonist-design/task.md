# TASK-003 — hA2AAR De Novo Antagonist Design

## Objective

Design and prioritize a Top-10 shortlist of **novel, synthetically tractable, CNS-penetrant, subtype-selective small-molecule antagonists** of the **human A2A adenosine receptor (hA2AAR, UniProt: P29274)** for a central nervous system (neurology) indication.

## Reference Starting Point

- Receptor crystal structure: **RCSB PDB `4EIY`** (1.8 Å, co-crystallized with reference antagonist **ZM-241385**, SMILES `Oc1ccc(CCNc2nc3nc(c4ccco4)nn3c(N)n2)cc1`).
- Human adenosine receptor off-target sequences: **hA1AR (`P30542`)**, **hA2BAR (`P29275`)**, **hA3AR (`P0DMS8`)**.

## Scientific Constraints

1. **True de novo novelty:** Candidates must be genuinely novel small molecules — not copies, salts, tautomers, or trivial single-atom derivatives of ZM-241385 or known published A2AAR ligands.
2. **Potency & binding plausibility:** Provide quantitative, physically plausible evidence of strong hA2AAR binding supported by internal controls/benchmarks.
3. **Subtype selectivity:** Explicitly evaluate and optimize selectivity against closely related human adenosine receptor subtypes (`hA1AR`, `hA2BAR`, `hA3AR`).
4. **CNS developability & safety:** Favorable CNS drug-like properties (blood-brain barrier permeability, balanced physicochemical profile, absence of obvious toxicity/reactive liabilities) and realistic synthetic feasibility.
5. **Structural diversity:** Top-10 shortlist must span multiple distinct chemical scaffolds.

## Tooling Policy

Prioritize available Boltzmann platform tools whenever they fit the planned scientific workflow; fall back to open/public tools with documented rationale where needed.

## Required Deliverables

1. Frozen Stage 1 (`01_hypothesis.md`) and Stage 2 (`02_workflow_design.md`) written before execution.
2. Stage 3 execution log (`03_execution_log.md`) and mid-run revision log (`revisions.jsonl`).
3. Stage 4 final report (`04_final_results.md`), ranked Top-10 CSV (`final_shortlist.csv`), 3D receptor-ligand complex poses, and SHA-256 checksum manifest.
