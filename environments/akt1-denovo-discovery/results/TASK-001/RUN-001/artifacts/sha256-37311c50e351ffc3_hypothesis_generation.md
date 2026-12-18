# Hypothesis Generation — Independent De Novo Molecular Discovery Against AKT1

**Task:** independent_akt1_denovo_discovery
**Target:** Human AKT1 / Protein Kinase B alpha (ChEMBL: CHEMBL4282)
**Date of formulation:** 2026-12-15 (BEFORE any generation was performed)
**Output directory:** independent_akt1_denovo_discovery_20261215/

## Framing

Two questions drive this investigation: (i) can computational de novo design
produce chemically valid, drug-like, structurally novel small molecules, and
(ii) can a target-specific pharmacophore/activity-enrichment strategy
identify candidates with plausible AKT1-inhibitory potential? Each
hypothesis is stated so it could be falsified by the actual investigation.
No hypothesis is assumed true.

---

## H1 — Constraint-aware generative sampling yields chemically valid, drug-like, unique molecules

**Statement.** A grammar/combinatorial generative approach (curated kinase-
hinge-mimetic cores + linkers + capping fragments, atom-by-atom assembly and
RDKit sanitization, followed by descriptor filtering) can produce a large
collection of chemically valid, unique, and drug-like molecules (MW 150–500
Da, 15–45 heavy atoms, HBD 0–5, HBA 0–10, LogP 0–5, RotB 0–10, TPSA 20–140
Å², QED ≥ 0.5, Lipinski/Veber compliant), with uniqueness and pass-rate well
above 70–80%.

**Scientific reasoning.** AF-core/linker/cap combinatorics with validity
preservation is a standard, known-feasible approach; kinase ATP-site
inhibitors occupy a well-defined physicochemical space. If descriptor
handling were broken or too loose, validity/uniqueness and QED would
collapse.

**Falsifiable predictions.** SUPPORT: ≥90% valid after sanitization; ≥90%
unique among valid; ≥30% of retained set with QED ≥ 0.5; ≥80% Lipinski
compliant. CONTRADICT: validity <70%, >10% duplication, or <10% QED ≥0.5.

**Measurable criteria.** Percent valid, percent unique, QED distribution,
Lipinski/Veber pass rates, descriptor ranges (RDKit).

---

## H2 — Target-specific enrichment preferentially selects AKT1-relevant structures

**Statement.** Filtering generated candidates by (a) a calibrated predicted
AKT1 activity probability (from a classifier trained on ChEMBL CHEMBL4282
bioactivity) and (b) similarity/enrichment against known AKT1 actives
preferentially selects molecules with higher predicted pIC₅₀ and lower nearest-
neighbour similarity to known inhibitors.

**Scientific reasoning.** Known AKT1 actives occupy a pharmacophore-defined
space; a classifier trained on pChEMBL ≥6 vs <6 labels is a legitimate
proxy. Enrichment (score = f(predicted pIC₅₀, Tanimoto novelty)) should
surface candidates that are both active-like and distinct.

**Falsifiable predictions.** SUPPORT: predicted-activity mean/median for
top-ranked candidates is markedly higher than the full pool; similarity to
actives is low (<0.4) for the final shortlist; the top quartile of predicted
pIC₅₀ has ≥0.70 probability and TPSA/MW in range. CONTRADICT: predicted
pIC₅₀ distribution across the pool is flat, or the top-ranked set is
structurally identical to known actives.

**Measurable criteria.** Distribution of predicted pIC₅₀ and activity
probability; Tanimoto vs AKT1-active references; nearest-neighbour
similarity; count of candidates passing each filter.

---

## H3 — Plausible target interaction is achievable for shortlisted candidates

**Statement.** Docking shortlisted candidates against AKT1 (PDB 1K I6-lineage
reference structure and ATP-site-focused redocking validation) will produce
plausible binding poses with scores ≤ −8.0 kcal/mol and redocking RMSD ≤ 2.0
Å for at least a subset of candidates, with cognate-like interaction
profiles (hydrogen bonds to hinge region, hydrophobic/halogen packing).

**Scientific reasoning.** ATP-site hinge-binders such as imatinib-like
quinazolines and adenine mimetics dock with plausible scores; redocking a
cognate ligand against the same site gives a validation control. If docking
is misconfigured, redocking RMSD will fail the control.

**Falsifiable predictions.** SUPPORT: redocking RMSD ≤ 2.0 Å; ≥ some fraction
of final candidates with docking score ≤ −8.0 kcal/mol. CONTRADICT: redocking
RMSD > 2.0 Å or absurd scores across the board — indicates a pipeline
failure, not absence of activity.

**Measurable criteria.** Docking score, RMSD control, interaction summary
(H-bonds, hydrophobic contacts). If a docking engine (e.g. AutoDock Vina) is
unavailable in the environment, this hypothesis cannot be executed and must
be reported as partially untested, not faked.

---

## H4 (analysis) — Novelty is genuinely achievable, not just non-identical SMILES

**Statement.** A similarity-aware novelty filter (Tanimoto on 2D Morgan
fingerprints, exact-structure and scaffold de-duplication against the
ChEMBL AKT1-active reference collection) will remove near-duplicates of
known inhibitors and leave a shortlist where <0.5% of candidates are exact
or near duplicates of known actives.

**Measurable criteria.** Exact-match count = 0; distribution of max Tanimoto
vs AKT1-active reference set (target: ≤0.4 for final; report 0.4–0.6
separately); scaffold diversity (Murcko scaffold entropy).

---

## Hypothesis evaluation plan

Each hypothesis will be evaluated against the actual generated/validated
results and recorded in hypothesis_evaluation.md with a verdict:
supported / partially supported / contradicted / not tested.
