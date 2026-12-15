# CRISPR-Design — paper-task registry (2026-12-10)

Each entry is a published protocol turned into a **task instantiation**: request
brief + expected evidence + evaluation anchor. Papers are clustered by
modality × objective onto the house task families (001–013). Inclusion criteria:
computable design objective, locally available inputs (else declared
`NOT_RUN(reason)`), machine-checkable deliverable, scope/license compliance.
Sources: `references.md` (source-verified 2026-11-10) + targeted web
verification pass 2026-12-10.

## Cluster CR-C1 — On-target efficacy, nuclease KO → house task 002

| Paper | Protocol / objective | Anchor | Verdict |
|---|---|---|---|
| Kim HK 2019, *Sci Adv* 5:eaax9249 (PMID 31723604; SRP150719) | DeepSpCas9: paired-library activity prediction, 12,832 pairs | CV Spearman up to ~0.77 | VALIDATE (KO design, CRISPRon+RS3 endpoints, anchor comparison) |
| Xiang X 2021, *Nat Commun* 12:3238 (GSE173708) | CRISPRon CNN+ΔG; sequential DL+energy | ρ 0.80 internal; cross-study as low as 0.52 | VALIDATE (co-endpoint) |
| DeWeirdt PC 2022, *Nat Commun* 13:5255 (PMC9448816; PRJNA832308) | RS3 Sequence/Target LightGBM; 46,526 train + 84,609 tiling | RS3 Seq+Target > RS2 (p<0.002) | VALIDATE (co-endpoint) |
| Doench JG 2014/2016 (RS1/RS2-Azimuth, PMC4744125) | first regressions; CFD matrix | RS1 1,841 sgRNAs; RS2 4,390 | CURATED (baseline endpoints) |
| Xu H 2015 SSC; Wang D 2019 DeepHF (PRJNA522677); Chuai 2018 DeepCRISPR; Kim 2018 DeepCpf1 | alternative models | DeepHF held-out ρ 0.86–0.87 internal | CURATED (env-pending exports; NOT_RUN semantics) |
| Chen W 2019 Lindel | indel outcome/frameshift model | frameshift probability | CURATED (E4 backend, verified local) |

## Cluster CR-C2 — Independent cross-tool benchmark → house task 001 (BENCHMARK mode)

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Konstantakos V 2022, *NAR* 50:3616 (gkac209) | 6 training-disjoint datasets; 14-tool independent comparison | DeepHF/DeepSpCas9 top; ceiling ρ≈0.7 | VALIDATE (bounded same-side evaluation on held-out cohort) |
| Haeussler M 2016, *Genome Biol* 17:148 | CRISPOR meta-benchmark; U6 vs T7/IVT split | all-scores ρ 0.341–0.436; replicate ceiling ~0.7 | CURATED (context-split discipline; cited in constraints) |
| Lukasiak P 2024 (bioRxiv 594311) | VBC vs RS3 screen-level utility | 3-guide score libraries match larger | CURATED (library context) |

## Cluster CR-C3 — Off-target specificity → house tasks 002/003

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Lazzarotto CR 2020 CHANGE-seq, *Nat Biotechnol* 38:1317 (PMC7652380) | genome-wide OT profiling, 110 guides / 201,934 sites | SNVs affect ~15.2% of sites | VALIDATE (bounded: ≤3-mm enumeration + CFD on target set; dataset join NOT_RUN if cohort absent locally) |
| Kaufmann KB 2026, *Hum Gene Ther* (PMID 42503868) | 14-tool in-silico OT benchmarking, 3,827 deep-sequenced sites | recall ≈77% @ top-500; weak score↔indel correlation | CURATED (prioritization-not-safety framing; required disclosure) |
| Tsai SQ 2015 GUIDE-seq; 2017 CIRCLE-seq; Cameron 2017 SITE-seq | experimental OT datasets | 13 RGNs; high-FP caveat; 2,047 OTs | CURATED (dataset anchors) |
| Hsu PD 2013 MIT score; Doench 2016 CFD; Listgarten 2018 Elevation | pair scorers | community standards | CURATED (E3b endpoints) |
| Cancellieri 2023 CRISPRme / 2020 CRISPRitz | variant-aware OT layers | ancestry/allele OT | CURATED (E3c; adapter NOT_IMPLEMENTED disclosed) |
| Chuai G 2023 CRISOT (**CC BY-NC 2.0**) | SOTA pair scorer | current SOTA | CURATED (research-internal only; never redistributed) |

## Cluster CR-C4 — Base editing → house task 005

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Arbab J 2020 BE-Hive, *Cell* 182:463 (PMC7384975) | 38,538 targets, 11 editors; outcome/bystander ML | outcome R≈0.9, efficiency R≈0.7 | VALIDATE (BE4 editing-window + bystander enumeration on a target) |
| Song M 2020 DeepABE/CBE (*Nat Biotechnol* 38:1037) | 13,504 ABE + 14,157 CBE endogenous | WS deepcrispr.info | CURATED (provenance-only portal) |
| Marquart 2021 BE-DICT; Kissling 2025 BEDICT 2.0; DeepBE 2024 (no license ⚠); Sakata 2020 (no license ⚠); BE-dataHIVE 2024 | outcome predictors / harmonized data | R 0.60–0.94; 460k combos | CURATED (license tiers bind: no-license never redistributed) |

## Cluster CR-C5 — Prime editing → house task 006

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Mathis N 2023 PRIDICT2.0 (*Nat Biotechnol* 42:1097) | 92,423 pegRNAs across contexts | ρ 0.85 intended / 0.78 purity | VALIDATE (pegRNA PBS/RTT design for a pathogenic variant) |
| Yu G 2023 DeepPrime, *Cell* 186:2256 | 338,996 pairs; 8 PE × 7 cell types | breadth standard | VALIDATE (co-endpoint where CLI available) |
| Kim HK 2021 DeepPE; Koeppel 2023 PRIDICT v1; Hsu 2026 ePRIDICT; Hsu 2021 PrimeDesign | PE predictors/design tools | ρ 0.47–0.81; R 0.70 | CURATED |

## Cluster CR-C6 — Regulation (CRISPRi/a/off) → house task 007

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Horlbeck MA 2016, *eLife* 5:e19760 (PMC5094855) | CRISPRi TSS-window + chromatin activity rules; compact libraries | 5-guide libraries detect >90% essential genes | VALIDATE (CRISPRi TSS-window design; absent adapters honestly NOT_RUN) |
| Nuñez JK 2021 CRISPRoff, *Cell* 184:2503 (GSE168012) | 3 design rules; ~116k tiling | programmable memory | CURATED (E5 layer rules) |
| Sanson KR 2018 (*Nat Commun* 9:5416) | optimized multi-modality screen libraries | Dolcetto/Calabrese | CURATED |
| Richardson CD 2016 HDR rules (*Nat Biotechnol* 34:339) | asymmetric ssODN donor | donor-design rule | CURATED (HDR layer) |

## Cluster CR-C7 — Cas13 RNA targeting → house task 009

| Paper | Protocol | Anchor | Verdict |
|---|---|---|---|
| Wessels HH 2023 TIGER (*Nat Biotechnol*) | ~200,000 RfxCas13d guides ± mismatches; CNN | current Cas13 reference | VALIDATE (RfxCas13d guide design on a verified transcript) |
| Wessels HH 2020 Cas13design (*Nat Biotechnol* 38:1342) | 24,460 guides; nt 15–21 intolerance | knockdown constraints | CURATED (E5 rule; no-license mirror — provenance only) |

## Anchor-only clusters (no validation run — scope gates)

- **CR-C8 Diagnostics (review-only):** EasyDesign 2024 (ρ 0.812), PrimedSherlock 2022 — curated as review-only anchors; tool presence is not authorization (house task 010 scope gate).
- **CR-C9 Therapeutic anchors:** exa-cel SBRA/BLA, NTLA-2001, VERVE-101/102 — anchor/strategy comparisons only; no guide sequences (house rule: no public therapeutic guide sequences).
- **CR-C10 Plant/microbial:** CHOPCHOP v3, Kuscu 2019 multi-targeting, Álvarez 2022 TP53 toxicity — design-context anchors; plant inactive, microbial via task 013 bacterial models only.

## Validation plan

One representative paper-task per cluster CR-C1…CR-C7, executed by qwen4-35b via
`sci`, scored with `scoring/workflow_score.py` + `evaluation.json`. Pass bar:
evaluation completed, zero disqualifiers, fidelity checks passing, anchor
comparison recorded. Request configs live in `config/paper_tasks/`.
