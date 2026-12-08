# Benchmark: cysteine hydrolase design

Task ID: `TASK-002`  
Benchmark definition: [`benchmark/definitions/TASK-002.md`](../../definitions/TASK-002.md)

## Published Results

Source: [Ahern et al., *Atom-level enzyme active site scaffolding using RFdiffusion2*, Nature Methods 23, 96–105 (2026)](https://doi.org/10.1038/s41592-025-02975-x), Figure 4b; [Supplementary Information](https://static-content.springer.com/esm/art%3A10.1038%2Fs41592-025-02975-x/MediaObjects/41592_2025_2975_MOESM1_ESM.pdf), section D.2 and Figure S12.

Workflow: PDB `1PPN` catalytic motif + first tetrahedral intermediate of 4-methylumbelliferyl butyrate → RFdiffusion2 scaffold generation → LigandMPNN sequence design + constrained Rosetta FastRelax → independent AlphaFold2 fold prediction → PLACER 50-sample substrate-bound and covalent acyl-enzyme (`CY4`) ensemble assessment.

| Published quantity | Value | Source and definition |
| --- | --- | --- |
| Global design–prediction agreement (Eta1) | Global Cα RMSD `0.57 Å` | Figure S12 caption: AlphaFold2 vs design model after LigandMPNN + FastRelax (individual design outcome, not pass threshold) |
| Global structural recovery filter | Global Cα RMSD `< 1.5 Å` | Section D.2 selection boundary |
| Catalytic-residue Cα recovery filter | Catalytic Cα RMSD `< 1.0 Å` | Section D.2 selection boundary (assessed after global Cα alignment) |
| Motif heavy-atom recovery filter | Motif heavy-atom RMSD `< 1.0 Å` | Section D.2 selection boundary (motif-aligned heavy-atom RMSD) |
| Catalytic triad distance filters (PLACER) | `Cys Sγ–His Nδ1 < 3.8 Å`; `His Nε2–Asn Oδ1 < 3.3 Å` | Section D.2 PLACER median-distance filters |
| Acyl-enzyme oxyanion filters (PLACER `CY4`) | `acyl carbonyl O–Cys N < 3.3 Å`; `acyl carbonyl O–Gln Nε2 < 3.5 Å` | Section D.2 covalent acyl-enzyme median-distance filters (measured separately) |
| Depicted design structural similarity | TM-score `0.53` against PDB `5K7V` | Figure 4b reference observation (not a universal acceptance boundary) |

## Saved workflow results

- [Agent Scientist vs reference comparison](../../evaluation/TASK-002/comparisons/agent_scientist_vs_reference.md)
- [Result report](../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/REPORT.md)
- [Four-stage evaluation record](../../../results/TASK-002/run_001_rfd2_mpnn_placer_20261203_093411_ddb46a/evaluation.json)
