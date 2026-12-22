# Stage 2 — Workflow Design

## Pipeline (high level)
1. Download/prepare structures: BCL-2 (PDB 6O0K, venetoclax-co-crystallized) + BCL-xL (PDB 6VWC, BCL2L1 human, 1.60 Å).
2. Curate FDA-approved small-molecule pool from ChEMBL (max_phase=4, small molecules, excluding venetoclax/navitoclax/BCL-2-specific inhibitors).
3. RDKit-based descriptors (MW, PSA, LogP, heavy atoms) + CNS filter.
4. Pose generation + docking scores for BCL-2 and BCL-xL using Boltzmann Vina_basic_docking (with local fallback).
5. Venetoclax positive control + QC.
6. Selectivity = BCL-2 score - BCL-xL score (more negative delta for BCL-2 = selective). Rank & Top-10 with diversity.
7. CNS/ADMET/safety metrics + manifest.

## Chosen Boltzmann tools (primary)
- Vina_basic_docking (Molecular Docking, small-molecule-toolbox): rigid-body Vina poses + scores for BCL-2 and BCL-xL.
  Input: processed_pdb (file), center_x/y/z, max_radius_size, exhaustivness (16), upload_sdf (False), smiles CSV (file) with columns SMILES,NAMES.
- global_binding_affinity (QSPR) as secondary / supplementary evidence (MW/PSA-aware energy estimates).

## Fallbacks
- Local autodock-vina via pip (`pip install autodock-vina`) if Boltzmann docking fails or is unavailable.
- Local rdkit QED/LogP/PSA if Boltzmann QSPR unavailable.

## QC gates
- Venetoclax positive control: docked score must be in a plausible range (roughly -6 to -12 kcal/mol).
- Pose QC: poses within the 6O0K binding box; no NaN scores; finite atom coordinates.
- All Top-10 SMILES parse via RDKit.

## Ranking criteria (weights)
- BCL-2 docking score (most negative, calibrated vs venetoclax).
- Selectivity delta: BCL-2 score - BCL-xL score (prefer more negative, i.e., BCL-2 engages better).
- CNS/BBB: PSA < 70 Å², MW < 450, LogP 0–5 (best-effort).
- Safety / non-vanopathy flags: no CYP inhibition risk notes, avoid known CNS-injuring classes; record primary indication.
- Class diversity: max 2 per pharmacological class.

## Explicit exclusion rule
Exclude Venetoclax, Navitoclax (ABT-263), and any molecule whose name/prescription indicates already-approved BCL-2 inhibitor. Venetoclax is controlled as positive control in Stage 3.
