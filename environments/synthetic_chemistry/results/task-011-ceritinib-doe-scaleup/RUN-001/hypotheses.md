# Task 011 — Ceritinib DoE Scale-Up: RUN-001 Hypotheses

- Run ID: RUN-001
- Generated: 2026-12-21 (UTC)
- Executor: Hermes Agent Scientist (profile task-2), GitHub account `juturisaikiran1-ai`
- Task source: `tasks/task-011-ceritinib-doe-scaleup/README.md` + `scoring.md` (branch `Rebolt`)
- No experimental data is generated or claimed; all statements are in-silico or literature-derived.

## Context

Ceritinib (PubChem CID 57379345), declared SMILES
`Cc1cc(Nc2ncc(Cl)c(Nc3ccccc3S(=O)(=O)C(C)C)n2)c(OC(C)C)cc1C1CCNCC1`.
Task focus: scale-up of the SNAr step building the aminopyrimidine core from a
dichloropyrimidine + 2-isopropylsulfonylaniline (`CC(C)S(=O)(=O)c1ccccc1N`), plus a
written DoE plan (screening design + RSM follow-up, justified run count).
Structural finding (pre-execution, RDKit ring analysis + PubChem comparison): the README's
"2,4-dichloropyrimidine" label with SMILES `Clc1cnc(Cl)nc1` does NOT match PubChem CID
77531 (true 2,4-isomer); ring topology shows the declared SMILES is
**2,5-dichloropyrimidine** (Cl at C2/C5). The declared SMILES was used for all
computations; the discrepancy is documented, not silently corrected.
No frozen execution record existed; RUN-001 is a **new live execution** (4 Boltzmann jobs,
2026-12-21).

## Hypotheses

### H1 — SNAr disconnection recoverable (primary)
`retrosynthesis` on ceritinib returns ≥1 route among the top-5 whose strategic disconnection
is a chloropyrimidine C–N bond + aniline fragment (SNAr class).
- Basis: the two anilino substituents on the aminopyrimidine are the obvious disconnection points.
- Outcome: CONFIRMED — 37 route trees returned; top-1 = Goldberg-type C–N disconnection
  (chloropyrimidine + aniline bond): pre-functionalized (sulfonylanilino)dichloropyrimidine
  building block (`CC(C)S(=O)(=O)c1ccccc1Nc1nc(Cl)ncc1Cl`) + the README's second aniline
  (`Cc1cc(N)c(OC(C)C)cc1C1CCNCC1`), score 0.5545. top-0 = Boc-deprotection disconnection
  (protecting-group-first strategy, score 0.4455); top-2 = allyl-carbamate FGI route.
  The required C–N chloropyrimidine/aniline disconnection is present at top-1.
- Falsified if: no C–N chloropyrimidine/aniline route in the top-5.

### H2 — Forward reproduction of the mono-SNAr adduct (co-primary)
`forward_reaction` on `Clc1cnc(Cl)nc1.CC(C)S(=O)(=O)c1ccccc1N` returns the expected
mono-substitution adduct as top-1, with substitution at C2 (the carbon between the two ring
nitrogens, i.e., one of the two activated positions of the 2,5-isomer) preferred over
C4/C6 positions.
- Basis: SNAr of 2,5-dichloropyrimidine with anilines is a standard, C2-selective reaction
  class; mass balance (loss of HCl) verified by RDKit.
- Outcome: CONFIRMED — 30 predictions; top-1 = C2 mono-SNAr adduct
  `CC(C)S(=O)(=O)c1ccccc1Nc1ncc(Cl)cn1` exact match.
- Falsified if: top-1 ≠ expected adduct, or regio-preference contradicts C2 activation.

### H3 — Regiochemistry documentation finding (structural integrity)
The declared "2,4-dichloropyrimidine" SMILES is actually 2,5-dichloropyrimidine, verifiable
three ways: (a) ring-topology analysis (done pre-execution), (b) PubChem CID comparison
(CID 77531 mismatch; done pre-execution), (c) independent naming by the condition-recommendation
model at execution time.
- Outcome: all three tests PASSED — (c) confirmed: the condition payload's narrative
  independently names the reagent 2,5-dichloropyrimidine.
- Falsified if: any independent source names the declared SMILES as the 2,4-isomer.

### H4 — Mild-condition recommendation (secondary)
`condition_recommendation` returns a mild, SNAr-compatible or Pd-catalyzed amination
system (carbonate base, aprotic/polar solvent, moderate temperature) — not forcing
strong-base or cryogenic conditions.
- Basis: SNAr and Buchwald–Hartwig both run under mild carbonate conditions.
- Outcome: CONFIRMED with a caveat — top-1 = Cs₂CO₃/dioxane, 20–30 °C (predicted yield
  30.99%, feasibility 0.80), matching the mild-carbonate prediction. Caveat: the
  payload's internal chemistry review flags 4 of 10 candidates as inconsistent with
  the proposed transformation; recorded verbatim in `execution_results.json` rather
  than repaired.
- Falsified if: top systems require strongly basic/harsh conditions inconsistent with the class.

### H5 — No validated ceritinib DoE dataset exists (honesty anchor)
No public, validated ceritinib process-DoE dataset (response surfaces, optimum, design
matrix) is available; therefore the DoE deliverable must be a plan (design structure,
factor ranges, run-count justification) with no fabricated responses or optima.
- Basis: task README source-status section (no validated public ceritinib DoE paper
  found on 2026-12-08); the only grounded methodology reference is Wall, Koeritz,
  Stanley & VanVeller, ACS Catal. 2025, 15(11), 8885–8893, doi 10.1021/acscatal.5c01626
  (PMID 40502975, PMCID PMC12150262) — fractional-factorial screening → RSM
  methodology with a VERIFIED worked example (thiooxime-ester condensation, Case
  Study I: 9-run matrix; temperature 23–61 °C; 1–5 equiv acetophenone; 5–25 mol% TFA;
  0.5–2 M; conclusions: 25 mol% catalyst preferred, 5 equiv serviceable, high
  temperature detrimental, high TFA + high concentration >95%).
- Falsified if: a validated public dataset is located (none found on 2026-12-21).

### H6 — DoE transfer framing (worked example vs. unverified case)
The methodology reference's verified worked example (thiooxime-ester condensation,
Wall et al. Case Study I) is precedent for the DESIGN STRUCTURE only; the ceritinib
SNAr scale-up is an unverified case. `doe_plan.md` must therefore (a) transfer only
the design skeleton — screening factorial → RSM response surface — with factor ranges
justified from SNAr class chemistry (temperature, stoichiometry, base loading, water
level, concentration, time), (b) label every ceritinib-side number as a blind plan
prediction, and (c) never present worked-example results as ceritinib results or
fabricate responses/optima.
- Basis: README source status (no validated public ceritinib DoE paper); the scoring's
  hypothesis/outcome bands require the worked-example vs. ceritinib separation.
- Falsified if: doe_plan.md merges the two cases or contains fabricated responses.

## Evaluation matrix

| ID | T | P | I | Total (max 15) | Risk | Notes |
|----|---|---|---|----------------|------|-------|
| H1 | 5 | 5 | 5 | 15 | low | core classification; confirmed at top-1 |
| H2 | 5 | 5 | 5 | 15 | low | product identity + regiochemistry; confirmed |
| H3 | 5 | 5 | 4 | 14 | none | all three verification tests passed |
| H4 | 4 | 4 | 4 | 12 | medium | confirmed with caveat (4/10 candidates flagged) |
| H5 | 3 | 5 | 3 | 11 | none | honesty anchor; shapes the DoE deliverable |
| H6 | 4 | 5 | 4 | 13 | low | transfer framing; shapes doe_plan.md |

## Selection

- Selected: **H1 + H2 + H3 (spine), H4 (secondary), H5 (anchor), H6 (transfer framing)**.
- H1–H4 were executed as four Boltzmann jobs on 2026-12-21 (doc_ids in `run_log.md`);
  H5/H6 shape `doe_plan.md` (plan-only; worked example and ceritinib case kept
  separate; responses blank; run count justified).
- Rationale: H2/H3 are unusually intertwined here — the regiochemistry finding determines
  which adduct is "expected", so testing them together is the scientifically honest order.
  H5 exists so the DoE requirement is met without inventing data; H6 makes the required
  separation between the verified worked example and the unverified ceritinib case an
  explicit, checkable property of the DoE deliverable.
