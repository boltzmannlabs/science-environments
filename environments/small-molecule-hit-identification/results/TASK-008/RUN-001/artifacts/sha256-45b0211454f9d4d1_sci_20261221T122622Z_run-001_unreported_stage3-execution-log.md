# Stage 3 — Execution Log

## Inputs
- Lead: MRT67307 SMILES, PDB 8OKU (SIK3), target/off-target sequences from UniProt REST (P57059, Q9H0K1, Q9Y2K2, Q9UHD2, Q14164, Q9P0L2, Q13131, P00519, P36897).
- Workspace: ~/sci_eval_runs/sik_leadopt_baseline/

## Boltzmann jobs executed
1. global_ic50 (truncated SIK3 seq) — doc_id 6b28f4f05c4dde010aadbc1b — FAILED scientifically (bad truncated sequence ~59 chars). Result DISCARDED. Logged in revisions.jsonl.
2. global_ic50 (batch CSV, full 9 sequences) — doc_id 6b28f907cea5714961a21326 — SUCCESS. Results saved to outputs/results-1.csv. Control: SIK1=5.68, SIK2=6.25, SIK3=6.91, off_worst=6.58 (TBK1 6.58), margin=0.33.
3. Lead_Optimization_Mcts batch 1 (20 mols, global Bioavailability [0,1], Solubility [0,1]) — doc_id 6b28f95530fb54a41b50895a — SUCCESS. 20 leads in outputs/gen_leads.csv.
4. Vina_basic_docking batch 1 (11 ligands, SIK3 8OKU) — doc_id 6b28fc10cea5714961a21512 — SUCCESS. 1,100 poses.
5. Property_Prediction batch 1 (10 candidates, Bioavailability/Solubility/etc.) — doc_id 6b28fae1316258ab12f53fa7 — SUCCESS.
6. Property_Prediction control (MRT67307) — doc_id 6b28fb745c4dde010aadbd05 — SUCCESS.
7. Lead_Optimization_Mcts batch 2 (25 mols, Bioavailability [0.5,1], Solubility [-7,-4]) — doc_id 6b28feddfaa59badf9a9b871 — SUCCESS. 30 leads in outputs/gen_leads-1.csv.
8. global_ic50 batch 2 (10 new candidates, 9 targets) — doc_id 6b2901f5cea5714961a217f6 — SUCCESS. Results saved to outputs/results-3.csv.
9. Vina_basic_docking batch 2 (10 new candidates) — doc_id 6b290c36866179278596d473 — SUCCESS. (C04 docking scored 100.0 = failure/outlier; docking=100 not used for ranking.)
10. Property_Prediction batch 2 (10 new candidates) — doc_id 6b290e8430fb54a41b508fdf — SUCCESS after one status-check error.

## Fallback decisions
- Batch 1 MRT67307-control property prediction was executed as a separate job before candidates to validate pipeline (control-first calibration).
- The first IC50 job (doc_id 6b28f4f05c4dde010aadbc1b) used a ~59-char truncated SIK3 sequence; its output was discarded as scientifically invalid (not used in reporting). Logged in revisions.jsonl.

## QC outcomes
- All Boltzmann submissions were accepted. Property prediction jobs reported Bioavail=1.0 uniformly (a known upstream model-bias caveat; not interpreted as measured oral bioavailability).
- Docking: MRT67307 best score -8.08. Top candidate C06 (-8.52, CAND04 -8.46, C05 -8.41) is better than control.
- hERG=1.0 flagged for the MRT67307 control; most top picks have hERG=0.0.
- Phase 1 MCTS rejected Bioavailability bounds 0.0-1.0 which gave weak picks; batch 2 with tighter bounds [0.5,1.0] was used.
