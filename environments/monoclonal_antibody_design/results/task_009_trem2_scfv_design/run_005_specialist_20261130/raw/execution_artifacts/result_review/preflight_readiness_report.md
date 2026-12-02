# Independent pre-execution readiness (preflight) review — task_009_trem2_scfv_design / run_005

Reviewer: `monoclonal-evidence-reviewer-v2` (native run `sa-0-3364f2be`)
Parent coordinator native run: `sa-0-49504cfe`
Scope: frozen RESEARCH PACKAGE, EXECUTION PLAN and prepared inputs. NOT the result bundle; NOT the earlier post-validation result review (`sa-0-730aa776`).
`scientific_execution_performed = false`. No model, job, upload or file in `src/`, `research/`, `execution/` was run or modified.

## P1 — Five schema-2.0 leaf returns and stable artifact hashes

All four leaf files plus the coordinator roll-up are valid schema 2.0 (`schema_version="2.0"`, `task_id`/`run_id` correct, `status=completed`, `scientific_execution_performed=false`) and every finding carries `finding_id`, `affected_stages` and `owner`:

| file | file sha256 (actual bytes) | findings | embedded artifact hashes |
|---|---|---|---|
| research/leaf_returns/antigen-researcher-v2.json | bb92aac3f61b46d29fa62620a054cc91802a1ad8963e0fb968fae94054d5ce25 | 4 | 7/7 stable |
| research/leaf_returns/antibody-tool-scout-v2.json | 3e74b7cf9478f4e4680e9d26853f82040bd2a24a30c4d4b1d8da62c552bc3309 | 3 | 3/3 stable |
| research/leaf_returns/monoclonal-benchmark-analyst.json | ec6ecde2294eb3d4aa6dd706d6d9ed8f905fcf5d5cce09107c95105a62033c60 | 6 | 1/1 stable |
| research/leaf_returns/antibody-workflow-scientist-v2.json | 47efe81245af2859ca8ee422a61b7b38645beef99656413048507f359e2740f5 | 6 | 4/4 stable |
| research/research_handoff_run005.json (fifth roll-up) | f0d68bdb8cc4e8e7a8928a052924a435100077e64429b7016ad6c4ed00a82b12 | 37 | 7/8 stable — see below |

Nuances accounted for (not errors):
- Scout self-hash loop is fixed: the wrapper (`3e74b7cf…`) points to a SEPARATE `research/tool_shortlist.json` whose bytes hash to `5c916941f174805bf7983ecf6f704886263523eb88b81f8904d7d2da0895b953` (stable). The wrapper is not expected to hash to its own embedded value.
- Benchmark leaf is now schema 2.0: current bytes hash `ec6ecde2…` (the earlier frozen value `46016b2e…` was the pre-normalization version). All six findings carry the v2 fields.

Warning (finding `preflight-P1-handoff-stale-hash`): `research_handoff_run005.json` itself is stable at `f0d68bdb…`, but its `artifacts` and `child_returns` entries for `monoclonal-benchmark-analyst.json` still embed the pre-normalization digest `46016b2e974aab286f0a7249cd94bc8700e27d6e5bd88c0e8e25f73de50d781a`, which no longer matches the current leaf bytes `ec6ecde2…`. This is a stale embedded reference produced by the post-handoff schema normalization, not a changed frozen scientific artifact. Correction owner MAIN: record the normalization explicitly or update the embedded reference digest if the handoff may be amended. It does not block execution.

## P2 — Four matched-Boltz2 endpoints, control identity and positive control

`execution/plan.json` (sha256 `2cbd0a8fdaa1c77b80264903822f8cc2607d04354e375d1d551d164aa2ba65f8`) declares all four required endpoints — `boltz2_iptm`, `boltz2_ptm`, `boltz2_complex_plddt`, `boltz2_complex_pde` — each `required=true`, each `control_id="matched_reference_scfv"`, with scopes (scFv–TREM2 chain pair for ipTM; whole complex for pTM/pLDDT/PDE). S3 declares all four in `required_endpoints`.

Matched control metrics are consistent across every declaration — `execution/plan.json` S3 parameters, `execution/S1_verify_gate.json` (`037a0058…`), `execution/S3_benchmark_evidence.json` (`98212832…`) and `research/benchmark_plan.md` (`92f4cc61…`):

| metric | value | direction |
|---|---|---|
| ipTM | 0.8987 | higher |
| pTM | 0.9316 | higher |
| complex pLDDT (raw 0–1) | 0.9424 | higher |
| PDE (Å) | 0.3989 | lower |

Control identity is the unmodified reference scFv re-predicted through the identical prepared-complex protocol (`matched_reference_scfv`), not a candidate design. `research/benchmark_plan.md` §"Controls and positive control" and `research/benchmark_protocol.md` §"Controls and blockers" define it as a genuine positive control: it must reproduce ipTM ≈ 0.8987 under identical settings, and failure/different settings block the comparison. Published catalog values (ipTM 0.90096, pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are explicitly labelled context only and kept out of the matched-control column. Uncertainty: these control numbers are source-reported; no positive-control re-run was performed in preflight (MAIN owns execution), so their reproducibility under the final frozen settings remains to be demonstrated at execution.

## P3 — Inputs verified and negative-result stopping rule honest

Direct byte/residue checks (not author summaries):
- `src/inputs/ref_scFv.fasta` (133b562b…, 300 bytes): 245 aa, header `golden-gecko-stone_scFv_reference`, VH 123 + (G4S)3 15 + VL 107.
- `src/inputs/trem2_construct.fasta` (b9f87552…, 176 bytes): 126 aa, Q9NZC2 17-142 + C-terminal His6.
- `src/inputs/cdr_mask.json` (0e98d436…, 3972 bytes): editable VH 28-35/53-60/99-112, VL 42-47/65-67/104-112 (offset 15). Protected framework_H, framework_L, linker positions 1-15 on chain L, conserved Cys VH linear [24,98] and VL [23,88]. Verified no edit/protected overlap, no edit/linker overlap, and residues at the four Cys positions are indeed C and lie in protected sets.
- `src/inputs/imgt_numbering.json` (f9b586bf…, 17855 bytes) and `src/inputs/verify_report.json` (e3489c1b…, 2526 bytes): present and hash-stable; verify_report independently states lengths 245/126 and 91.27% recorded TREM2 identity.

Negative-result stopping rule is honest: `research/benchmark_plan.md` §Interpretation rules (5–6), `research/benchmark_protocol.md` beat-control rule and §Controls, and `research/workflow_portfolio_run005.md` §5 enumerate that a no-improvement outcome is reported as a negative optimization result with optimization stopped — no predictor switching, seed/sample changes or resubmission to chase a favorable value, and run_001–004 negatives are preserved. No clause silently converts a valid negative into a rerun.

Minor documentation note: `research/benchmark_protocol.md` cites `inputs/reference_scfv.fasta` and `inputs/trem2_scfv_complex.cif`, which do not exist at those exact paths; the canonical verified files are `src/inputs/ref_scFv.fasta` and `src/inputs/structures/placed_complex.pdb` (used by `execution/plan.json` and `S1_verify_gate.json`). Non-blocking path-label inconsistency only.

## P4 — No unresolved blocker to consolidation; consistency with the four-run negative

`execution/plan.json` stages S1–S4 are `kind="manual"` and use `src/aggregate_trem2_results.py` (6a789dea…) over four accepted echo-verified runs; `execution/S2_collection_manifest.json` (c63ade9d…) states "Scores copied from accepted, echo-exact verified Boltz2 jobs; no new model execution." Therefore the three `research_handoff_run005.json` preflight blockers (recover prior Boltz2 S/N/R; freeze developability thresholds; confirm IgDesign wire names/input contracts) belong to the W5-H1 generation branch and are MAIN-owned execution preconditions, not on the critical path for the S1–S4 consolidation. No unresolved blocker prevents the consolidation execution from proceeding. If a NEW generation branch is later pursued, those three must be resolved first.

Consistency with the preserved negative: `execution/S3_benchmark_evidence.json` records `outcome="negative"`, `n_evaluated=15`, best candidate `cand067` ipTM 0.8618, `delta_iptm_vs_control=-0.0369`, interpretation "Valid negative preserved; no experimental affinity inferred." This matches the four-run negative (all routes below control 0.8987) and the plan objective "preserve the valid negative optimization outcome." No forced positive, no experimental-affinity claim.

## Verdict and exact next MAIN action

Verdict: preflight readiness CONFIRMED with one warning (stale embedded benchmark hash in the frozen research handoff) and minor doc-path notes. Status `completed`; no execution performed; blockers `[]`.

Next MAIN action: proceed with the frozen S1–S4 consolidation exactly as declared in `execution/plan.json`, reusing the verified input hashes and the matched control values; record the benchmark-leaf schema-normalization note (current leaf `ec6ecde2…` vs stale reference `46016b2e…`) in the execution ledger; do not regenerate or relabel the four preserved negative runs. Only if a new W5-H1 generation branch is actually executed must MAIN first recover S/N/R, freeze developability gates pre-outcome, and confirm wire job names.
