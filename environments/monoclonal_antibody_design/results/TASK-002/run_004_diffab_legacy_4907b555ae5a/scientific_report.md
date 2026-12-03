# PD-L1 epitope-targeted scFv design - run_004 WF-1 (DiffAb backbone+sequence codesign, local evaluation)

## Design provenance

Parent framework: the study's starting scFv (Germinal repo pdbs/scfv.pdb, trastuzumab-derived VH(120)-AGGGGSGGGGSGGGS-VL(107), sha cbdb24aa...), verified byte-identical to the live repo. Target: PD-L1 V-like domain (pdl1.pdb chain A, 115 aa = UniProt Q9NZQ7 18-132; the chain-B VHH-like seed binder was EXCLUDED from generation). Pose anchor: the run_003 placed complex (5X8M durvalumab pose donor; antigen CA RMSD 0.559, framework RMSD 0.401; h5_coordinates_used=false). H5 experimental coordinates (35TL/EMD-77181) were used as evaluation evidence ONLY.

Generation: DiffAb codesign_multicdrs (local; all six CDRs jointly resampled in structure and sequence, conditioned on the placed antibody-antigen complex; 16 samples, seed 20261123). Hosted agcdr_diff+AntiBMPNN route was blocked by an unobtainable platform-upload approval and the declared same-operation local alternative was executed instead.

Assembly is parent-faithful: DiffAb's Chothia convention edits VL positions 33/56 (outside the frozen study windows L1 27-32, L2 50-55) and trims terminal K107; all protected positions were restored to the authoritative parent with per-candidate lineage (execution/S02R3/out/extraction_manifest.json). The first assembly attempt (0/16 integrity) is retained as execution/S03/integrity_report_v1_FAILED.json.

## Results (Boltz-2 2.2.1, matched single-sequence, split A/B/C, seed 37)

16/16 candidates passed the E1 integrity gate (0 framework edits outside declared windows; linker byte-exact; CDR lengths [8,8,13,6,6,9]). Evaluation completed on all 16 + parent control.

- Best interface confidence: t002r4_diffab_11 ipTM 0.8796, complex pLDDT 0.914.
- Best hotspot recovery: t002r4_diffab_00 (5/5 hotspots, ipTM 0.8713); 7/16 candidates recover all five requested hotspots (A37/A39/A41/A96/A98).
- Epitope coverage (6-residue set incl. constraint A40): range 0.0-0.833.
- Clashes (vdW overlap >=1.0 A, inter-chain): all candidates <= 8 pairs, max overlap <= 1.7 A.
- CDR identity to H5 (comparator-only scope): 0.0-6.5% mean per candidate.
- 4/16 eligible under the frozen local screen (ipTM>=0.75, hotspots>=3/5, clash<1.5 A).

Parent control (declared negative): the unedited parent shows ipTM 0.6644 with contacts only at A41/A96/A98 via VH and no A37/A39/A40 engagement - i.e. the parent framework alone does not engage the requested epitope in this convention; designed candidates improve both confidence and requested-epitope coverage over this control (e.g. t002r4_diffab_11 ipTM +0.215 with 4/5 hotspots; full 5/5 hotspot recovery is achieved by t002r4_diffab_00 at ipTM 0.8713).

## H5 comparison (separate endpoint)

H5 structural reconstruction is REUSED evidence (protocol P1, saved Boltz-2 result 2.05 A vs 35TL; published AF3 value 1.25 A applies to H5 reconstruction only). It was not regenerated and is not treated as ground truth for the new candidates. The +0.80 A difference reflects predictor change (AF3 vs Boltz-2), not candidate quality.

## Novelty and liabilities

Interface similarity IS: UNAVAILABLE - the study implementation (iAlign over Foldseek-Multimer PDB matches) is not MAIN-accessible; reported as explicit unavailable rows (benchmark_comparison.csv), no substitution. CDR identity is reported against the H5 comparator only and is NOT the study's database-wide novelty (~40%); the values are not comparable. Liability scan (reporting-only, frozen ET-07 rules): 9 Asp-isomerization motifs, 4 N-glyco sequons, 13 Met/Trp oxidation candidates across the 16 candidates' CDRs (per-candidate detail in metrics.json).

## Evaluation scope and limitations

All structural evidence is computational single-predictor (Boltz-2 2.2.1) under a frozen split-entity convention with empty MSA; no affinity, no experimental validation, no cross-predictor confirmation was run this pass (ET-09 optional Protenix cross-check not executed; the prior campaign's recorded Boltz2-vs-Protenix discordance warning stands). Candidate ipTM values are predictor-specific and must not be read as structural accuracy vs H5. Raw generation and prediction artifacts with full logs are retained under execution/S01R3 and execution/S04R (predictions.tar.gz).
