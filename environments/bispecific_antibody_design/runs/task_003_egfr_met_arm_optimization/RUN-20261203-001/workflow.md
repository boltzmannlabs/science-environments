# Workflow — task_003_egfr_met_arm_optimization / RUN-20261203-001

Protocol actually executed (dates UTC 2026-12-03 to 2026-12-07):

1. **Panel recovery.** Recovered the 7-variant C225 (cetuximab) EGFR-arm panel from
   Sellmann et al. 2016 (J Biol Chem 291:26178-26192, Table 1) and mapped the hu225-L/M/H
   mutations from patent WO2017076492A1 (SEQ IDs 43-46) to PDB 1YY9 numbering:
   C225-L S53R, C225-M N92Y, C225-H1 T100D, C225-H2 N93E, C225-H3 T96N, C225-H triple.
   Source: benchmark/definitions/task_003_egfr_met_arm_optimization/reference.md.

2. **Workflow A — StaB-ddG local panel.** Scored all 6 non-WT variants on the 1YY9
   CD_A complex (EGFR D1 + CDR-grafted Fab chains, renumbered) using local StaB-ddG.
   Script: code/run_stabddg.py. Output: inputs/stabddg/output/output.csv.
   Sign convention: negative = stronger binding (upstream docs; local README contradicts —
   flagged, upstream adopted).

3. **Workflow B — Boltz-2 structure prediction.** Assembled VL (211aa) + VH (220aa) +
   EGFR D1 (613aa) 3-entity inputs for WT, C225-H1, C225-H. Submitted via Boltzmann API.
   Boltz-2 split each into pairwise predictions (VL+VH, VL+EGFR). C225-H first submission
   (doc_id 6b16610729f8dfc6f002c9e5) carried a corrupted VL sequence (209 aa frameshift);
   invalidated and resubmitted as 6b16637a774c7c28d6a0ef12. Outputs:
   inputs/boltz2_wt/, inputs/boltz2_h1/, inputs/boltz2_h_corrected/,
   inputs/boltz2_h_INVALID_malformed_VL/.

4. **Workflow C — Boltzmann StaB-ddG saturation scan.** Submitted VH chain + EGFR D1
   (chain A) 2-chain complex as boltzmann_scan_vh_ab.pdb. Scanned 20 variants at VH
   positions 53 and 100. doc_id 6b164fb8c6a4dbe3fbcf14ff.
   Output: inputs/boltzmann_scan/output.csv.

5. **Benchmark comparison.** Joined computed StaB-ddG values with published Rosetta
   ddGcalc and assay ddGexp (Sellmann Table 1). Evaluation mask: 5 finite mutants
   (C225-M, H1, H2, H3, H); WT excluded (0 by definition); C225-L excluded (no assay).
   C225-M predicted/measured sign disagreement preserved. Computed agreement statistics
   are evaluator outputs, not published correlation targets.

6. **Outputs.** predictions.csv, benchmark_comparison.csv, agreement_statistics.json,
   metrics.csv, run_summary.json, REPORT.md, provenance.json under results/.
