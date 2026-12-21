# TASK-005 — BCL-2 Glioma Drug Repurposing

## Objective

Screen a curated library of **FDA-approved small-molecule drugs** to identify and prioritize a Top-10 shortlist of **repurposable BCL-2 inhibitors** for **glioblastoma / glioma**, balancing strong **BCL-2 (`PDB 6O0K`, UniProt P10415)** BH3-groove engagement, selectivity against **BCL-xL (`UniProt Q07817`)**, and clinical/CNS repurposing feasibility.

## Reference Starting Point

- **On-Target:** Human BCL-2 (`P10415`, PDB `6O0K`, co-crystallized with Venetoclax).
- **Off-Target:** Human BCL-xL (`Q07817`, platelet/thrombocytopenia liability).
- **Screening Space:** Public FDA-approved small-molecule drugs (~1,000–2,000 approved drugs, excluding Venetoclax/Navitoclax from the novel repurposed shortlist while using Venetoclax as positive control).

## Scientific Constraints

1. Genuine FDA-approved small-molecule drugs (no biologics, metals, contrast agents, or already-approved BCL-2 inhibitors).
2. Quantitative BCL-2 binding evidence calibrated against Venetoclax (`6O0K`).
3. Explicit selectivity evaluation for BCL-2 over BCL-xL.
4. Glioma CNS/BBB suitability, clinical safety/tolerability, and pharmacological class diversity across Top-10.
