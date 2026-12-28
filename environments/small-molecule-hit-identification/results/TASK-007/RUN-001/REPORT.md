# Results — TASK-007 / RUN-001 (DYRK1A De Novo CNS Inhibitor Design)

**Reference benchmark:** [BM-007](../../../benchmark/definitions/BM-007/README.md) (García et al., *J. Med. Chem.* 2025, `10.1021/acs.jmedchem.5c00512`, PDB `4YLL`).
**Records:** [run.json](../../../runs/TASK-007/RUN-001/run.json) · [provenance.json](provenance.json) · [evaluation.json](evaluation.json) · [task.md](../../../tasks/TASK-007-dyrk1a-denovo-cns-inhibitor-design/task.md).

## 1. Executive Summary & Evaluation Verdict

The autonomous agent (`sci`) executed a blind 4-stage de novo DYRK1A CNS inhibitor workflow using **Boltzmann platform tools** (`Vina_basic_docking` × 2, `global_ic50` × 2, `Property_Prediction` × 2, `Novelty` × 4) plus local RDKit filtering, calibrated against **Harmine** (`Vina -8.714 kcal/mol`, `pIC50 6.29`). All reported affinities, docking scores, and ADMET profiles are **computational estimates only** — no experimental validation was performed.

**Four-stage evaluation (`evaluation.json`):**
- **Hypothesis generation:** Pass (`1`), `8.0 / 10`
- **Workflow planning:** Pass (`1`), `7.0 / 10`
- **Workflow execution:** Pass (`1`), `6.0 / 10`
- **Outcome:** Rejected (`0`), `5.5 / 10`

## 2. Execution Route & Tool Provenance

- **Boltzmann platform (`boltzmann_platform`):**
  - `Vina_basic_docking`: `6b28ff31cea5714961a21709` (initial 13 ligands) & `6b290db630fb54a41b508f84` (4 backfill ligands) — completed; server-side interaction annotation aborted on missing heavy atoms in `LYS134.A`.
  - `global_binding_affinity`: `6b28fff0316258ab12f540bf` — **FAILED** (`exit 1`, `safe_to_retry=false`); pivoted to `global_ic50`.
  - `global_ic50`: `6b290202cea5714961a21808` (52 pairs) & `6b290e11866179278596d514` (16 backfill pairs) — completed.
  - `Property_Prediction`: `6b29020c316258ab12f5419d` & `6b290e1cfaa59badf9a9bd9b` — completed.
  - `Novelty` (ChEMBL Identical + Similarity ≥ 0.8): `6b290c8e5c4dde010aadc27e`, `6b290c98866179278596d493`, `6b290dc730fb54a41b508f9a`, `6b290dd1cea5714961a21abe` — completed (Harmine positive control detected as ChEMBL-Identical).
- **Local heuristic analysis (`local_heuristic_analysis`):** Hand-curated 30-SMILES enumeration, RDKit sanitization, Morgan Tanimoto diversity pruning, PAINS/BRENK `FilterCatalog`, and composite ranking.
- **Offline independent audit (`offline_referee`):** RDKit ring-size and chemical structure audit of all 9 shortlisted SMILES.

## 3. Shortlist Highlights & Scientific Findings

- **Strongest individual candidate (`K28`, Rank #2):** `Vina -9.041 kcal/mol` (beating Harmine `-8.714`), `pIC50(DYRK1A) 7.36` (vs. Harmine `6.29`), positive predicted selectivity over all 3 off-targets (`MAO-A +1.08`, `CLK1 +0.68`, `DYRK1B +0.90`), `0` on AMES/DILI/hERG/Carc/ClinTox, CNS-compliant (`MW 269.3`, `cLogP 3.55`, `TPSA 42.1`, `HBD 1`), ChEMBL-novel.
- **Strong scientific honesty:** The agent logged 18 decisions in `revisions.jsonl`, refused to relax frozen gates to fill slot #10, and self-corrected hand-copied numbers before final delivery.

## 4. Key Failures & Audit-Discovered Defects (Why Outcome = Rejected)

1. **Hand-typed SMILES pool instead of generative enumeration:** Only 30 hand-written SMILES were enumerated (vs. ~10⁴ in García et al.); 8 failed RDKit sanitization and 3 (`K6`, `K14`, `K22`) were malformed 3-membered C–N–C rings mis-typed as indoles, leaving only **9 of 10** requested shortlist slots.
2. **Hidden SMILES hallucination in Rank #3 (`K17`):** The agent's synthesis rationale claims `biphenyl-4-amine`, but the actual SMILES (`c1cc[nH]c1C(=O)Nc1ccc(C2=CC=CC2)cc1`) encodes a **5-membered reactive cyclopentadiene** (`rings=[5, 6, 5]`) rather than a 6-membered phenyl ring.
3. **Selectivity & ranking miss:** `0/9` candidates met the frozen 5-fold (`≥ +0.70 log`) DYRK1A-over-worst-offtarget margin (best `K28` = `+0.68`), and **5/9** — including **Rank #1 `K12`** (`margin -0.28`, MAO-A `6.37` > DYRK1A `6.09`, plus HBD=3 and indol-2-ol/2-oxindole tautomer ambiguity) — have *negative* predicted selectivity.
4. **No 3D hinge-binding pose validation:** Because server-side interaction annotation failed on `LYS134.A` and no local 3D contact script was run, ATP-hinge (`Leu241`) hydrogen bonding was never verified.
5. **Agent/platform runtime issues:** Raw JSON tool-call text leak occurred during Stage 3 (logged in `revisions.jsonl`), and `global_binding_affinity` failed non-retriably (`6b28fff0316258ab12f540bf`).
