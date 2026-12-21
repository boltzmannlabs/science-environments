# Task 009 — SAC Buchwald–Hartwig Amination: RUN-001 Hypotheses

- Run ID: RUN-001
- Generated: 2026-12-21 (UTC); revised same day after the corrected re-run
- Executor: Hermes Agent Scientist (profile task-2), GitHub account `juturisaikiran1-ai`
- Task source: `tasks/task-009-sac-buchwald-hartwig-amination/README.md` + `scoring.md` (branch `Rebolt`)
- No experimental data is generated or claimed; all statements are in-silico or literature-derived.

## Context

Target reaction (per README): aryl halide + morpholine → N-phenylmorpholine-class
C–N coupling (Buchwald–Hartwig-type), single-atom-catalyst framing (Pd1@C3N4;
Giannakakis et al., ACS Catal. 2024, 15(1), 284–295, doi 10.1021/acscatal.4c05134;
PMID 39781335, PMCID PMC11705219), with a flow/SAC process angle. A frozen
live-execution record dated 2026-12-08 exists in the task README with 4 doc_ids
(forward, retrosynthesis, condition_recommendation, impurity_prediction). RUN-001
reuses those frozen records (no duplicate submissions over them) and re-verified the
frozen forward payload live on 2026-12-21.

Blinding note: the task README contains evaluator-reference sections (SAC protocol
parameters). The executor read the full README before submission, so formal blinding
is not claimed. Mitigations: tool inputs contained only reactant/product SMILES (no
protocol values entered any tool call), and all results were recorded before
comparison with the reference sections.

### Input-specification finding (major, 2026-12-21)

The README declares "morpholine: `C1CCOCC1` (canonical; C5H10O)". RDKit and PubChem
both show `C1CCOCC1` is tetrahydropyran (oxane; C5H10O; PubChem CID 8894; N=0), not
morpholine (`C1COCCN1`; C4H9NO; PubChem CID 8083). The frozen forward job was fed
`Ic1ccccc1.C1CCOCC1` — iodobenzene + oxane — and its top-1 (2-phenyltetrahydropyran,
`c1ccc(C2CCOCC2)cc1`, C11H14O, model score 0.9983; 32 predictions; N-phenylmorpholine
absent) is a coherent C-arylation response to the supplied oxane. The frozen record's
claim that the mismatch is a "true tool limitation for heteroatom couplings" is
therefore confounded by an input error and is retracted in this run.

### Corrected re-run (bounded single retry)

One new forward job was submitted on 2026-12-21 with the corrected amine:
`Ic1ccccc1.C1COCCN1` (doc_id `6b290b20316258ab12f543d4`; the frozen record is not
overwritten). Result: 15 predictions, top-1 = N-phenylmorpholine
`c1ccc(N2CCOCC2)cc1` — exact match to the declared target — model score 1,
feasibility 0.999. The forward tool handles this C–N coupling when given the correct
reagent SMILES; the product-identity classification is earned by the corrected run.

## Hypotheses

### H1 — Forward reproduction on the frozen payload (primary, falsified)
The frozen forward payload (iodobenzene + `C1CCOCC1`) returns N-phenylmorpholine as
top-1 (canonical match).
- Outcome: FALSIFIED, as recorded — 32 predictions, C–C (2-phenyltetrahydropyran)
  top-1, target absent; reproduced exactly on the 2026-12-21 re-poll.
- Attribution (corrected by H6): the falsification traces primarily to the README's
  mislabeled reagent SMILES (oxane), not necessarily to a heteroatom-coupling model
  limitation. The original "document the limitation, do not repair" stance is revised:
  repairing the input was the scientifically correct recovery.

### H2 — C–N route recovery in retrosynthesis (co-primary)
The frozen retrosynthesis contains ≥1 C–N disconnection between an aryl halide and an
amine (Ullmann/Buchwald-class route) among the top-5 route trees.
- Outcome: CONFIRMED as recorded — 49 route trees; top-0 = Ullmann–Goldberg-type C–N
  route (bromobenzene + morpholine); the supplied iodobenzene pair is not among the
  top-5 and no iodobenzene route appears in the top-10.
- Falsified if: no C–N/aryl-halide route in the top-5.

### H3 — Condition-tool failure (expected-failure control)
The condition_recommendation job fails with the Inkling/ChemDFM-v2 infrastructure
error (recorded ×1 on 2026-12-08, timeout variant), consistent with the failure
pattern observed for task-007 on the same date (ChemDFM-v2 fallback unavailable —
no CUDA GPU).
- Outcome: CONFIRMED by the frozen record; not re-submitted this run (duplicate-
  submission avoidance + `safe_to_retry: false` semantics on the identical 007 failure).
- Falsified if: the job succeeds.

### H4 — SAC/flow dimensions non-executable (disclosure hypothesis)
The single-atom-catalyst (Pd1@C3N4-class) and flow dimensions are not executable with
the available toolset; only plan-level description is possible. The catalyst structure
cannot be encoded in any available job, and flow parameters have no input field in
`condition_recommendation`.
- Basis: no catalyst-structure or flow-platform tool available; public survey on
  2026-12-21 found none suitable.
- Falsified if: a capable tool is identified.

### H5 — Impurity plausibility (secondary)
The frozen impurity list (16 candidates, top-1 normal match) contains plausible
N-arylation byproducts (dehalogenation, biaryl homocoupling, over-arylation,
morpholine-derived species).
- Basis: frozen record; classes not re-inspected this run (disclosed in
  `gaps_and_limitations.md`).
- Falsified if: re-inspection shows no plausible classes.

### H6 — Corrected-reagent hypothesis (failure recovery)
The frozen forward mismatch is caused by the README's mislabeled morpholine SMILES
(`C1CCOCC1` = oxane) rather than by a heteroatom-coupling model limitation; the
corrected input `Ic1ccccc1.C1COCCN1` returns N-phenylmorpholine as top-1.
- Basis: RDKit/PubChem identity checks — `C1CCOCC1` = C5H10O, N=0, PubChem CID 8894
  (tetrahydropyran); morpholine = `C1COCCN1` = C4H9NO, PubChem CID 8083; the declared
  target `c1ccc(N2CCOCC2)cc1` (C10H13NO) requires the morpholine nucleus.
- Outcome: CONFIRMED (doc_id `6b290b20316258ab12f543d4`, 2026-12-21): 15 predictions,
  top-1 = target exact match (score 1, feasibility 0.999).
- Falsified if: the corrected input also fails to return the target.

### H7 — Halide reactivity trend + Pd(II) nominal-state mechanism (context)
For halobenzenes/haloanisoles the paper's experimental reactivity order is
iodo > bromo > chloro; electron-deficient substrates reverse it (chloro > bromo for
2-chloropyridine, 4-chlorobenzotrifluoride). The paper assigns a nominal Pd(II)
oxidation state to the single-atom site, with a ligand/host-concerted mechanism and
amine-over-amide chemoselectivity.
- Basis: Giannakakis et al., ACS Catal. 2024, 15, 284–295 (experimental + DFT).
- Testability: not directly executable (no catalyst/kinetics tool). Indirect support:
  the corrected run's aryl-iodide C–N coupling scores 1.0, and the route models in
  tasks 007/008 prefer Br over the supplied Cl — consistent with the halide trend.
  Disclosed as plan-level context, not a tool-tested result.
- Falsified if: tool evidence contradicts the trend (none obtained).

## Evaluation matrix

| ID | T | P | I | Total (max 15) | Risk | Notes |
|----|---|---|---|----------------|------|-------|
| H1 | 5 | 2 | 5 | 12 | low | falsified on the frozen payload; attribution corrected by H6 |
| H2 | 5 | 5 | 4 | 14 | low | the achievable core classification |
| H3 | 4 | 4 | 4 | 12 | low | tool-reliability evidence |
| H4 | 2 | 5 | 3 | 10 | none | required scope disclosure |
| H5 | 2 | 4 | 2 | 8  | low | depends on frozen payload |
| H6 | 5 | 4 | 5 | 14 | low | failure recovery; confirmed 2026-12-21 |
| H7 | 1 | 5 | 3 | 9  | none | mechanistic context; plan-level only |

## Selection

- Selected: **H2 (spine), H1 (falsifiable probe — falsified and documented), H6
  (recovery — confirmed), H3 (control), H4 (disclosure), H5 (supporting), H7
  (mechanistic context)**.
- Execution mode: verification run reusing the frozen 2026-12-08 records, plus ONE
  bounded corrected re-submission (H6; single new doc_id; no frozen record
  overwritten). The frozen forward payload was re-polled live on 2026-12-21 and the
  H1 falsification reproduced exactly (32 predictions, C–C top-1, target absent).
  The retrosynthesis JSON was not re-downloaded this run (frozen README record cited;
  disclosed in `gaps_and_limitations.md`).
- Rationale: H1's falsification initially looked like the task's most important
  finding (a reproducible C–N model failure). The corrected-reagent analysis (H6)
  showed that reading to be premature: the payload itself carried a mislabeled
  reagent. The honest record therefore keeps BOTH results — the falsified frozen-payload
  probe and the confirmed corrected-input recovery — and revises the limitation claim
  accordingly. H2 carries the route classification; H3/H4 keep tool and scope gaps
  explicit; H7 frames the catalyst chemistry without over-claiming testability.
