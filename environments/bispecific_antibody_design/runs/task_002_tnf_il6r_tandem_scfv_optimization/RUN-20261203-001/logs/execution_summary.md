# Execution summary — task_002_tnf_il6r_tandem_scfv_optimization / RUN-20261203-001

**Overall status: PARTIAL.** Design inventory, Boltz-2 complex modeling, static
interface analysis and MD system preparation completed. NVT equilibration failed at
steps 0-2 (LINCS / water-settle); production, RMSD/Rg time series and MM/GBSA were
never reached. Benchmark comparison rows are NOT_COMPARABLE by evidence, not by choice.

## Stage outcomes

| Stage | Outcome | Evidence |
|---|---|---|
| 8-architecture inventory | completed | results/.../architecture_inventory.md, candidates.csv (8 rows, all axes flagged UNVERIFIED) |
| Construct assembly (model #1) | completed under declared assumption | model_1_tandem_scFv.fasta (492 aa); ESM1 bot-walled, exact axes unresolved |
| Boltz-2 complex prediction | completed (remote) | doc_id 6b11682fa2055e5de5161d80; complexes/model_1_complex_{tnf,il6r}.pdb |
| Interface analysis (static) | completed | interface_analysis.json: Ada-VH 137 / Ada-VL 73 contacts vs TNF-alpha; Toci arm vs IL-6R (158 Toci_VH / 46 Toci_VL); pLDDT 85.8/84.6 |
| MD system preparation | completed | md_prep/: 649 residues, 179,121 atoms, amber99sb-ildn/TIP3P, 164 Na+ / 170 Cl-; EM converged Fmax < 250 |
| NVT equilibration | FAILED | failed_nvt_diagnostics/: "water molecules cannot be settled" + LINCS >90 deg on THR342/LYS418/GLU127 C-H at steps 0-2 |
| NPT / 100 ns production | not reached | — |
| RMSD / Rg / MM/GBSA | not reached | no trajectory exists |
| Benchmark comparison | completed as NOT_COMPARABLE | benchmark/evaluation/.../comparison.md; published 0.73 nm / -60 kcal/mol retained as source observations |

## Key decisions and blockers

1. **Model-#1 definition is an assumption.** The supplementary ESM (exact axes:
   linker type, His-tag position, VH/VL order, arm order) is behind a bot wall and
   could not be retrieved. The construct was built under the declared assumption
   Ada VH-(G4S)3-VL-His6-G4S-Toci VH-(G4S)3-VL-His6 and every axis is flagged
   UNVERIFIED in candidates.csv. No candidate was discarded on a predicted metric.
2. **NVT failure is a genuine blocker, not a packaging artifact.** Ruled out with
   evidence: box atom overlaps (<0.06 nm: none), ion-protein clashes (min 0.625 nm),
   topology/coordinate mismatches (consistent after clean rebuild), position restraints
   (fails without them), timestep (fails at 1 fs). Remaining hypothesis: local protein
   geometry inherited from the Boltz-2 prediction is incompatible with constrained
   bond lengths after velocity assignment. Untried next steps: tighter EM (emtol 50),
   staged restrained minimization, alternate water model.
3. **Published values are observations, not thresholds.** 0.73 nm RMSD and
   -60 kcal/mol MM/GBSA concern the source model #1 under the source protocol; with no
   trajectory here they cannot be compared, and the source atom selection / partner
   partition remain unresolved.
4. **GPU policy respected.** Boltz-2 ran remotely; every local GROMACS launch requested
   the shared flock gpu_0.lock (serialized with concurrent TASK-003 work); no other
   task was terminated. The conda GROMACS build is CPU-only (no CUDA offload).

## What a completion path would require

1. Resolve the ESM-verified model-#1 axes (or accept and document the assumption).
2. Clear NVT: tighter EM (emtol 50) and/or staged restrained minimization before NVT;
   re-run under the GPU lock.
3. Run NPT (100 ps) then production (100 ns, dt 2 fs) with declared sampling.
4. Compute RMSD/Rg time series and MM/GBSA with predeclared atom selections and
   partner partition, then produce MATCHED_PROTOCOL/RELATED_BASELINE rows in
   benchmark/evaluation/.