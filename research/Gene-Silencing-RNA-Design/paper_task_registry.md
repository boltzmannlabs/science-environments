# Gene-Silencing-RNA-Design — paper-task registry (2026-12-10)

Each entry is a published protocol turned into a **task instantiation**.
Sources: `references.md` (PubMed/PMC-verified), ENVIRONMENT_SPEC §7 anchors,
plus web-verified additions (2026-12-10 pass; PMIDs confirmed).

## Cluster RNA-C1 — Efficacy design rules → house task 001 (general) / 002

| Paper | Protocol / objective | Anchor | Verdict |
|---|---|---|---|
| Reynolds A 2004, *Nat Biotechnol* 22:326 (PMID 14758366) | 8 functionality criteria (low GC, sense-3' low internal stability, position-specific base prefs) | foundational rule set | VALIDATE (rules as intake-filter protocol; efficacy endpoints) |
| Ui-Tei K 2004, *NAR* 32:936 (PMID 14729922, PMID to re-confirm) | 4 asymmetry rules (5' antisense A/U, 3' G/C …) | guide-strand selection rules | VALIDATE (co-protocol) |
| Sciabola M 2013 (Simone/Sciabola-322 Hep3B cohort) | independent measured-efficacy cohort | local RN.Ai AUC 0.7021 / Pearson 0.5074 (clean) | CURATED (clean evaluation anchor; labels post-hoc only) |
| Pelossof R 2017 SplashRNA (PMID 28263295) | ML efficacy selection | — | CURATED |
| Bai Y 2024 OligoFormer (PMID 39321261) | generator, paper AUC 0.8163 | local generator backend | CURATED (research-use license; no redistribution) |

## Cluster RNA-C2 — Seed off-target specificity → house task 002

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Birmingham A 2006, *Nature Methods* 3:199 (PMID 16489337) | off-targets driven by 6–7-nt seed matches to 3'UTRs, not overall identity | seed-driven OT doctrine | VALIDATE (seed-focused screen protocol: E4a both-strand + E4b 6/7/8-mer counts + E4c/d POTS/viability) |
| Naito Y 2009 siDirect (PMID 19948054; server v2.1 live) | seed-based specificity design (S-fold) | — | CURATED |

## Cluster RNA-C3 — Immune safety → house task 008

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Hornung V 2005, *Nat Med* (PMID 15723075) | UGUGU → TLR7/8 stimulation | hazard rule | VALIDATE (immune hazard scan vs published IFN-inducers; frozen rule specificity 1.00 / sensitivity 0.10) |
| Judge AD 2005, *Nat Biotechnol* (PMID 15778705) | GU-rich TLR7/8 | hazard rule | VALIDATE (co-protocol) |
| Kleinman ME 2008, *Nature* (PMID 18368052) | ≥21-nt length class → TLR3 | length flag | CURATED (E5a flag) |
| Hornung V 2006, *Science* (PMID 17038590) | 5'ppp → RIG-I | IVT-only flag | CURATED (E5a flag) |

## Cluster RNA-C4 — Allele selectivity → house task 004

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Pfister/Sibley/Miller/Alves/Hu (26 published allele-guides; local curated set) | mutant-vs-WT duplex ΔΔG discrimination | selective 6.7 vs weak 4.7 kcal/mol; Pearson 0.42 (n=5) | VALIDATE (allele-discrimination protocol on a verified variant) |

## Cluster RNA-C5 — Clinical anchors → house tasks 003 / 005

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Adams D 2018 Patisiran APOLLO, *NEJM* (PMID 29972753; doi 10.1056/NEJMoa1716153) | LNP siRNA vs TTR, phase 3 | approved class-defining trial | VALIDATE (same-side battery: approved TTR drug sequences vs our TTR top-20; efficacy bands coincide; sites #62/#107 of 598) |
| Balwani M 2020 Givosiran ENVISION, *NEJM* (PMID 32521132; doi 10.1056/NEJMoa1913147) | GalNAc siRNA vs ALAS1, phase 3 | GalNAc-conjugate class anchor | CURATED (chemistry/delivery context only; no delivery predictor exists — stated) |
| FDA GINAS + EMA EPAR approved-sequence records | decoded modification maps of approved siRNAs | per-drug source lines | CURATED (approved-drug cohort source) |
| Vutrisiran/Inclisiran labels (EPAR/GINAS) | successive-class anchors | — | CURATED |

## Scope-gate notes

- Antiviral/pathogen applications: review-only (house rule) — no paper becomes a
  generation task there.
- All paper-tasks inherit the frozen engine gates; published numbers join
  post-hoc as anchors, never as selection signals.

## Validation plan

One representative paper-task per cluster RNA-C1…C5, executed by qwen4-35b via
`sci`, scored with `scoring/workflow_score.py` + `evaluation.json`. Pass bar:
evaluation completed, zero disqualifiers, fidelity checks passing, anchor
comparison recorded. Request configs live in `config/paper_tasks/`.
