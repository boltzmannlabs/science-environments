# MAIN Decisions & Freeze Rules — task_004 fresh campaign (pre-generation)

MAIN session 20261120_071502_b6a869, decided 2026-11-20 after intermediate research return (sa-0-5c20db21) and S0 gate all-pass (fresh gate at runs/masked_input/masked_input_gate.json, masked sha256 cd5ddffc7b39a096479283450b73fb421df7f095077d10b199d01af72d3c96d1, all_checks_pass=true).

## Decisions (portfolio decision points, resolved by MAIN)
1. S0 masked input: REBUILT fresh (not copied) from hash-verified IMGT-numbered dataset source (dataset_5bv7.pdb, sha256 bfaa5a0e…, copied into research/sources/ fresh; RAbD manifest copied from lcat_task004/abflow_data). Gate re-run: all 11 checks pass, residues_removed=19, atom_rows_removed=155, insertions 111A-C/112A-C. Native H3 identities never written to any pre-freeze output.
2. CAAR reporting: AbFlow-contact CAAR only (protocol-matched to published Table 1; strict IMGT position-wise, no cyclic/rotational matching). TDC-cyclic CAAR labeled UNAVAILABLE (no ready tool in any tier; never reported as zero). Decision recorded pre-freeze.
3. WF1 input form: backbone-RETAINED variant, prior-campaign precedent (run_003 consumed antibmpnn_input_5bv7_seq.pdb = native complex, H3 sidechains Gly-masked, backbone N/CA/C/O kept, upload sha256 e5333129…). The coordinate-masked file is NOT suitable for fixed-backbone folding; WF1 is declared the native-backbone sequence-design track with native-H3-backbone exposure RECORDED (benchmark not blind; constraint requires recording, not withholding from the ledger).
4. WF1 upload/data-egress: APPROVED by user authorization [User-authorized recovery task4-20261120] (platform route for this campaign's design tools; prior run_003 used the same platform route on this exact case). Single job, n=32.
5. WF2 (agcdr_diff): bounded pilot n=32 as the submission-time request-check (available-unverified). Schema: antibody_pdb_path (C+B complex, same frame), antigen_pdb_path (chain A), num_samples=32, num_steps bounded (500, standard RFdiffusion-style count; recorded). On submission-time schema failure: report precise error as blocker, no provider switch.
6. WF5 (epitope_abgen): NOT-EXECUTED, reason: no defensible public-ground epitope definition exists (antigen_research.md deliberately withholds epitope enumeration; deriving from native paratope contacts is prohibited by constraint 1 — native-H3-contact leak). Portfolio remains valid at 4 executed workflows.
7. Ranking freeze rules (declared BEFORE any generation output is inspected):
   - WF3 DiffAb: no per-sample confidence → deterministic filename order (seeded sampling order), rank = filename index.
   - WF4 AbFlow: model pmets ascending (mean NLL of H3 seq under model, lower=better) — frozen before native scoring.
   - WF1 AntiBMPNN: platform model score ascending (tool's own FASTA-header confidence).
   - WF2 agcdr_diff: returned-sample filename order (no confidence metadata expected).
   - All n=32 candidates per workflow; NO pre-eval selection — every candidate evaluated; per-workflow mean±SD after per-candidate values.
8. Seeds (fresh, distinct from prior campaign): WF3 DiffAb seed 20261120; WF4 AbFlow seed 20261120 (setup_seed); WF1/WF2 platform seeds are service-side (record returned metadata).
9. Reference exposure ledger per run: (a) reference public (PDB 5BV7) — not a blind benchmark; (b) AbFlow/RAbD split: 5bv7 is in the RAbD TEST manifest — training overlap unverified, recorded exposure; (c) MAIN touched native complex only for: S0 mask build (MAIN), WF1 input prep (backbone-retained variant — native H3 backbone exposed to generator, recorded), WF3/WF4 use pose-blind/in-context conditioning per their track declarations; native recovery data computed only AFTER per-workflow freeze.
10. Identity-to-native candidates: any candidate with H3 sequence identical to the native will be flagged in shortlist (copied reference is not a design; here sequence recovery is the metric, so identity is an outcome to flag, not to exclude).
11. Evaluation: benchmark_protocol.md binding. Metrics: AAR_H3, CAAR_H3 (6.6 A contacts, strict IMGT), RMSD variants 2a (whole-Fv in-place)/2b (H3-align whole-complex, fresh MAIN implementation)/2c (H3 in-place), TMscore (H+L merged), lDDT (all-atom agreement, -x), DockQ v1 (cdrh3_only) + DockQ v2 secondary (bundled repo DockQ.py version pinned in-run), contacts+clashes (6.6 A), constraint compliance. Evaluator: AbFlow repo @ df39b478800e5117d4e58cd08b714755ec3d6ad2, env abflow_benchmark. Missing reference residues → unavailable, never zero. No exact-reproduction claim vs Table 1 RMSD; Table 1/Table 2 scopes never merged; n=1 → no significance claims vs 60-case aggregates.
12. GPU protocol: every local heavy job acquires .shared_gpu.lock via nonblocking flock -n -E 75 around the actual command after RAM/VRAM check; exit 75 = wait/retry; never race/weaken/terminate other sessions' jobs.

## Stage ledger
- S0 masked input: DONE (gate all-pass, fresh provenance).
- Decisions + freeze rules: DONE (this record, hashed before generation).
- WF3/WF4 generation: IN PROGRESS (local, flock).
- WF1/WF2 submission: next (platform).
- Per-WF freeze → eval → aggregates → lcat_results/ deliverables: pending.
