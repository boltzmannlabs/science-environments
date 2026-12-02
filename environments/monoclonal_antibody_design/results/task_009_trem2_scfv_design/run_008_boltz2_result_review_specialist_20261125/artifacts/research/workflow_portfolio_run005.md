# task_009_trem2_scfv_design / run_005 — workflow portfolio and executable plan

Research/definition deliverable only. No design, prediction, scoring, benchmark, job submission or upload was performed by this worker (`scientific_execution_performed=false`). MAIN owns all scientific execution. Stable workflow/stage IDs below are intended for direct import into MAIN's task ledger.

## 0. Provenance, constraints and preserved negatives

Built only from authorized inputs: frozen `benchmark_plan.md`, `benchmark_protocol.md`, `tool_shortlist.json`, `shortlist_contracts.json`, peer leaf returns (antigen-researcher-v2, antibody-tool-scout-v2, monoclonal-benchmark-analyst), and `src/inputs/{cdr_mask.json,imgt_numbering.json,verify_report.json,ref_scFv.fasta}`. Source policy: the frozen shortlist (discovery order Boltzmann → ToolUniverse → open source; that order is not an accuracy claim). No new discovery, no catalog loop, no nearby-file substitution.

The four prior runs are **preserved valid negatives** and are never to be forced positive or silently replaced:

| run | generator | edit strategy / region | ranking objective | outcome |
|---|---|---|---|---|
| run_001 | AntiBMPNN | backbone-first, structure-conditioned residue design | ipTM | below control |
| run_002 | IgDesign | HCDR-only (VH CDR1/2/3) | ipTM | best `cand067` ipTM 0.8618 < 0.8987 |
| run_003 | agcdr_diff (AgCDR-Diff) | backbone conditioning, sequence step separate | ipTM | below control |
| run_004 | epitope_abgen | local epitope-conditioned CDR backbone | ipTM | below control |

Matched control (prior): ipTM 0.8987, pTM 0.9316, complex pLDDT 0.9424 (raw 0-1), PDE 0.3989 Å. Published catalog values (ipTM 0.90096, pTM 0.93278, pLDDT 0.92899, PDE 0.39703) are **context only** and never enter the matched-control comparison column.

## 1. Chosen distinct hypothesis — W5-H1 "paired six-CDR developability-gated co-design"

**Scientific question.** Can simultaneous, *paired* redesign of all six CDRs (VH HCDR1/2/3 + VL LCDR1/2/3) of the reference scFv, selected under a *joint* criterion requiring BOTH matched interface confidence AND retained intrinsic developability, beat the matched reference control — where HCDR-only, backbone-first, epitope-conditioned and single-objective ipTM runs did not?

**Why distinct (three independent axes):**

1. **Edit region** — all six CDRs co-edited in one paired pass. run_002 edited VH CDRs only; run_003 sampled backbone only (sequence in a separate step); run_004 required a specified epitope; run_001 was backbone-first. Here the VL CDRs are genuinely co-designed with VH, and VH/VL pairing, linker, framework and cysteines stay locked per `cdr_mask.json`.
2. **Generator application** — IgDesign paired inverse folding applied to the *full* six-CDR mask (heavy chain B / light chain A / antigen C layout from the frozen contract). IgDesign was used in run_002 but only on HCDRs; the paired all-CDR application is a different scientific operation, not a renamed one.
3. **Selection objective** — a developability-gated multi-objective criterion (interface confidence **and** thermal stability / solubility / monomer fold confidence) replaces ipTM-only ranking as the *selection* step. This is a distinct hypothesis: ipTM-only CDR search may have plateaued because sampled sequences were poorly folded or non-developable, not because the paratope search space was exhausted.

**Why meaningful / falsifiable.** The scFv paratope is formed jointly by VH and VL. Co-designing all six CDRs widens the searchable paratope space; gating on developability prevents selecting high-ipTM but unstable/insoluble sequences. The hypothesis is genuinely testable and **may yield another valid negative** — it is not a route to a forced positive.

**Epitope blindness is deliberate.** The antigen has no experimental epitope/paratope map, glycans are not modeled, and glycan-shielded epitope proximity is unverified. W5-H1 does **not** supply `epitope_residues`, so it does not depend on that unverified assumption; it conditions only on the prepared TREM2 construct in the same frame as the reference complex.

**Scope guard.** Developability endpoints are **additional selection filters**, not a replacement for the frozen matched Boltz2 ranking. Numeric gate thresholds must be frozen in `full_config.json` by MAIN **before** inspecting any outcome, applied identically to the reference control and every candidate, and never relaxed post hoc.

## 2. Shared frozen constants (C0) and qualified preparation (P0)

Both the generation branch and the evaluation branch consume the **same** C0 object. MAIN freezes C0 in `full_config.json` before execution; any difference in C0 between reference and candidates invalidates the matched comparison.

- `target_construct` = `src/inputs/trem2_construct.fasta` (TREM2 Q9NZC2 17-142 + C-terminal His6, 126 aa, 91.27% recorded identity).
- `cdr_mask` = `src/inputs/cdr_mask.json`; editable linear positions: H 28-35, 53-60, 99-112; L 42-47, 65-67, 104-112 (L offset 15). Fixed loop lengths, no indels, no new CDR cysteines; framework/linker/conserved Cys locked; VH-(G4S)3-VL and pairing preserved.
- `numbering_map` = `src/inputs/imgt_numbering.json`.
- `identity_record` = `src/inputs/verify_report.json`; reference = `src/inputs/ref_scFv.fasta` (245 aa).
- `chain_roles` for Boltz2: TREM2 = antigen, scFv = binder. IgDesign layout: heavy B, light A, antigen C.
- `seed = S`, `num_samples = N`, `refinement = R` (fixed integers/string). **These are NOT documented in the benchmark files** — MAIN must reuse the exact settings that produced the prior matched control; must not invent new values.
- `generation_count = 40`, `structure_prediction_top = 4`, `shortlist_size = 3` (from `cdr_mask.json` policy).
- Structural context for epitope-blind conditioning: `placed_complex.pdb` / `trem2_antigen.pdb` in one frame (predicted models, not experimental).

**P0 (shared qualified prep, CPU):** identity verification gate — modelled VH/VL must equal submitted sequence after applying the declared CDR mask; confirm no edits in protected framework/linker/cysteines; confirm construct identity. Any molecule failing P0 is excluded before generation/evaluation and reported as `excluded:<reason>`.

## 3. Matched design + evaluation DAGs

```
                         C0 (frozen constants) ──────────────┐
                                  │                          │
                                  ▼                          │
                         P0  identity/mask QC                │
                          │                                  │
          ┌───────────────┴────────────────┐                 │
          ▼                                ▼                 │
   W5-H1 generation branch          reference control        │
   G0→G1→G2→G3                      (unmodified scFv)        │
          │                                │                 │
          └───────────────┬────────────────┘                 │
                          ▼                                  │
                   E0 Boltz2 input prep  ◄───────────────────┘
                          ▼
                   E1 Boltz2 2.2.1 predict (one complex / molecule)
                          ▼
                   E2 native metric extraction
                          ▼
                   E3 secondary endpoints
                          ▼
                   E4 matched comparison
                          ▼
                   E5 selection + report
```

All C0 fields (construct, mask, chain roles, S, N, R) are identical for the generation branch, the reference control, and every evaluation node. Only the scFv sequence differs between molecules.

### Generation branch (W5-H1, workflow-specific)

| stage | role | inputs | tool / job (wire name) | outputs | resource |
|---|---|---|---|---|---|
| G0 | Prepare paired antibody–antigen complex PDB in IgDesign layout (VH=B, VL=A, TREM2=C), IMGT-aligned to editable CDR positions; no epitope residues supplied | `placed_complex.pdb`, `trem2_antigen.pdb`, C0 | local preparation (CPU) | `igdesign_input.pdb` | CPU |
| G1 | All-six-CDR paired inverse folding, generation_count 40, fixed seed | `igdesign_input.pdb`, C0 | IgDesign (`igdesign`, payload `experimentData`) | sampled CDR sequences + model scores CSV | GPU |
| G2 | Rebuild full scFv by writing only editable CDR positions; enforce no indels / no new Cys / locked framework, linker, pairing; identity gate | G1 CSV, C0, P0 | local mask-apply + verify (CPU) | `designed_sequences.fasta`, per-candidate edit table, exclusion report | CPU |
| G3 | **Developability gate (distinct selection stage)** — sequence-level stability/solubility + monomer fold confidence for every mask-passing candidate and the reference | G2 FASTA, C0 | `Antibody_Prediction` (`Thermal_Stability_ESM`, `Solubility_ESM`) + ESMFold monomer (`pLDDT` 0-100); thresholds frozen pre-outcome | `developability_scores.csv` (reference + candidates) | CPU / light |

### Evaluation branch (shared by reference control and all candidates, any workflow branch)

| stage | role | inputs | tool / job (wire name) | outputs | resource |
|---|---|---|---|---|---|
| E0 | Prepare one Boltz2 complex per molecule: same TREM2 construct, chain roles, seed S, samples N, refinement R; preserve chain/residue maps | C0, G2 candidates, unmodified reference | local preparation (CPU) | per-molecule Boltz2 input set | CPU |
| E1 | Complex structure prediction, identical settings for reference and every candidate | E0 inputs | Boltz2 (`Boltz2`, v2.2.1 struct-filter env) | native prediction bundles + chain/residue maps | GPU-heavy |
| E2 | Extract native scores only; per-model raw values; no external rescore | E1 outputs | native extraction (CPU) | `ipTM`, `pTM`, `pLDDT_complex` (raw 0-1), `PDE` (Å) per molecule | CPU |
| E3 | Secondary endpoints under identical settings: ESMFold `pLDDT` (0-100, whole-scFv / variable-domain / per-chain), sequence identity vs reference, CDR edit count, pairwise distance | E1/E2, G2 | ESMFold + local sequence stats | secondary metrics (reference + candidates) | GPU / CPU |
| E4 | Matched comparison, full distribution, discordance preserved | E2, E3, C0 | local tabulation (CPU) | `metrics.json`, `benchmark_comparison.csv`, `reference_comparison.csv` | CPU |
| E5 | Apply beat-control rule then frozen developability gates; shortlist top 3; write report with structures, maps, raw scores | E4, G3 | local (CPU) | `shortlist.csv`, `report.md` | CPU |

**Match invariant:** generation and evaluation share C0; reference and candidates share E0–E3 settings exactly. Any candidate whose modelled sequence ≠ submitted sequence is excluded (P0 rule) and reported, never silently dropped.

## 4. Exact endpoint definitions and comparison scope

| endpoint | definition / computation | scale, units | direction | control | scope / caveat |
|---|---|---|---|---|---|
| `ipTM` (primary) | Boltz2 2.2.1 native inter-chain interface pseudo-likelihood, per-model raw value from E1/E2 | 0-1 | higher | matched reference re-predicted under identical settings | complex; prediction uncertainty, **no experimental KD** |
| `pTM` | Boltz2 2.2.1 native overall pseudo-likelihood, per-model raw value | 0-1 | higher | matched reference | complex; identical settings |
| `pLDDT_complex` | Boltz2 2.2.1 complex per-residue confidence aggregated to complex score, **raw 0-1** (not 0-100) | 0-1 | higher | matched reference | complex; do not mix with ESMFold pLDDT |
| `PDE` | Boltz2 2.2.1 predicted distance error | Å | lower | matched reference | complex; identical settings |
| `pLDDT_esmfold` (secondary) | ESMFold native monomer pLDDT, whole / variable-domain / per-chain | 0-100 | higher | matched reference | unbound scFv; not a complex metric |
| stability / solubility (secondary, selection) | `Antibody_Prediction` `Thermal_Stability_ESM`, `Solubility_ESM` | native score | model-dependent | matched reference | model estimates; thresholds frozen pre-outcome |
| sequence identity, CDR edit count, pairwise distance (secondary) | vs reference, after mask application | 0-1 / count / 0-1 | identity higher, edit count descriptive | reference = 1.0 identity | descriptive |

**Beat-control rule (unchanged, frozen from `benchmark_protocol.md`):** candidate beats control iff `ipTM > 0.8987` **AND** at least one of `pTM > 0.9316`, `pLDDT_complex > 0.9424`, `PDE < 0.3989` holds. Differences are candidate − reference with units. Full candidate distribution is reported, not just the maximum. Published catalog values never enter this rule. Missing metrics are `unavailable`, not zero. A candidate improving a secondary endpoint but not ipTM is **partial evidence**, not a successful optimization.

## 5. Controls and negative-result stopping rules

**Positive control.** Unmodified reference scFv through P0 → E0–E4 under the exact C0 settings used for candidates. It must reproduce ipTM ≈ 0.8987 within numerical tolerance. If the positive control fails, is unavailable, or is evaluated under different settings, the matched comparison is **blocked** and all comparisons in that run are invalid. Do not relax a frozen cap, alignment, threshold, seed, sample count or gate to rescue it.

**Negative-result stopping rules (preserve prior negatives):**
1. If no candidate satisfies the beat-control rule → report a **negative optimization outcome** on that endpoint; stop optimization. Do not switch predictors, change seeds/samples, or resubmit in pursuit of a favorable value.
2. If a candidate beats control on ipTM but fails a frozen developability gate → report as **partial evidence with the explicit trade-off**; keep the gate; do not drop the candidate silently and do not drop the gate post hoc.
3. Identity/maskQC failure → exclude and report as `excluded:<reason>`; if all candidates are excluded, report a no-result, not a failure of the experiment.
4. Discordant Boltz2/ESMFold/developability predictors are preserved; no favorable-picker, no averaging into an invented affinity.
5. run_001–004 remaining below control stays a valid negative regardless of W5-H1 outcome; W5-H1 does not overwrite or re-label them.

## 6. Conditional branches / alternatives (matched controls preserved)

Replacements preserve the objective, shared C0, E0–E4 evaluation, positive control and stopping rules; they amend only the affected unfinished generation/selection stage and link the old attempt. No unknown accepted job is resubmitted and no successful stage is regenerated.

| ID | trigger | action (affected stage only) | control preservation |
|---|---|---|---|
| W5-A1 | IgDesign wire name / input contract preflight fails, or the all-six CDR mask cannot be expressed at G1 | Substitute **AntiBMPNN** (`AntiBMPNN`): `chains_to_design=["H","L"]`, `residue_positions_to_design` from one-based editable CDR positions of `cdr_mask.json`, `generation_count=40`. Label a **protocol amendment at G1**; keep G0 adapter only as needed, G2–G5 unchanged | Same C0, same reference control, same beat-control rule |
| W5-A2 | AntiBMPNN also preflight-fails | Two-step diffusion adapter at G1: `agcdr_diff` (`antibody_pdb_path`, `antigen_pdb_path`, `num_samples`, `num_steps`) for CDR backbone → `Antibody_Backbone_to_Sequence_Generation` (`dataPath` ZIP, `mode` H and L) for sequence. Explicit adapter; label amendment at G1 | Same C0 / evaluation; note extra adapter uncertainty |
| W5-A3 | `Antibody_Prediction` developability tool unavailable at G3 | Substitute ESMFold monomer `pLDDT` + ProteinMPNN NLL/recovery as developability proxies; **re-freeze** numeric gates in `full_config.json` before inspecting outcomes and apply to reference too. Label a **selection-criterion amendment** | Matched ipTM rule unchanged; reference re-gated identically |
| W5-A4 | All generation routes blocked at preflight | Report **blocked** with the concrete tool/contract failure; do **not** fall back to any prior-run graph (run_001–004) and do not fabricate a candidate | Prior negatives preserved unchanged |

A valid negative result is a scientific outcome, not a tool failure demanding a favorable replacement. Only unfinished affected stages are revised, each linked to its failed attempt.

## 7. Resource classification and overlap (MAIN schedules)

- **CPU-only:** P0, G0, G2, E2, E4, E5, all identity/mask/comparison steps.
- **GPU-heavy:** G1 IgDesign, E1 Boltz2 2.2.1, E3 ESMFold.
- **CPU/light:** G3 sequence-level property models.
- MAIN may overlap CPU prep/analysis with GPU stages where C0 dependencies allow. Multiple chats, different seeds, or outstanding service records are **not** parallel distinct workflows. No GPU inspection was performed by this worker; actual resource availability is MAIN's preflight check.

## 8. Uncertainties affecting stages

- Exact prior Boltz2 sampling settings (S, N, R) are undocumented → **benchmark blocker** until MAIN recovers them from the prior matched-control config.
- `full_config.json` numeric developability gate thresholds are not supplied → must be frozen pre-outcome; **selection blocker** until frozen.
- Exact wire job names / input compatibility for IgDesign and fallbacks must be confirmed at execution preflight → **generation blocker** until confirmed.
- Antigen: 91.27% recorded identity, glycans not modeled, no experimental epitope map, glycan-shield proximity unverified → W5-H1 is epitope-blind, so this does not gate generation, but it limits any mechanistic epitope claim from the result.
- All scores are predictions; no experimental binding/agonism/affinity can be claimed.

## 9. Ledger IDs and required MAIN outputs

Workflow: `W5-H1`. Stages: `P0, G0, G1, G2, G3, E0, E1, E2, E3, E4, E5`; alternatives `W5-A1..A4`. Required outputs unchanged from `benchmark_plan.md`: `trem2_results/{designed_sequences.fasta,shortlist.csv,metrics.json,benchmark_comparison.csv,report.md,reference_comparison.csv}`.
