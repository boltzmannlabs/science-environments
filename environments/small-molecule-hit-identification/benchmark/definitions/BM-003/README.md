# BM-003 — hA2AAR De Novo Antagonist Benchmark

- **Reference Publication:** Persico et al. (Evotec), *"Applying Deep-Learning-Driven De Novo Design to Hit Identification: A Case Study on A₂A Adenosine Receptor Antagonists"*, *Journal of Medicinal Chemistry* (2026), DOI: `10.1021/acs.jmedchem.6c00231`.
- **Target:** Human A₂A adenosine receptor (`hA2AAR`, UniProt `P29274`, PDB `4EIY`).
- **Control:** Co-crystallized antagonist `ZM-241385` (~1 nM Ki).
- **Paper-Aligned In-Silico Evaluation Criteria (7 axes):**
  1. Predicted hA₂AAR affinity (`NESSO`, calibrated at `1.00 ROC-AUC` on the paper's 12 HRMS-verified synthesized compounds: actives `#14` `691 nM` = `-0.204`, `#13` `6,071 nM` = `-0.022`; all 10 inactives `>30,000 nM` = `+0.449` to `+1.096`).
  2. 4-subtype selectivity (`hA2A` stronger than `hA1`, `hA2B`, `hA3`; `worst_case_sel_margin < 0`).
  3. CNS physicochemical profile (`CNS-MPO`, `MW`, `LogP`, `tPSA`).
  4. Novelty (`Tanimoto vs ZM-241385`, ChEMBL check) and Murcko scaffold diversity.
  5. 3D docking on prepared `PDB 4EIY` (`AutoDock Vina` and `GNINA`).
  6. 3D pharmacophore contacts (`Asn253 ≤ 3.5 Å`, `Phe168 ≤ 4.2 Å`, `0` steric clashes).
  7. Synthetic feasibility (`SA` score).
