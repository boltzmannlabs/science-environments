# Bundle Verification — task_001_her2_trastuzumab_interaction_optimization

**Reviewer:** `sa-0-fbb622c0` (antibody-evidence-reviewer) for coordinator `monoclonal-antibody-design` (`sa-0-46756490`)
**Bundle under review:** `her2_results/` (analyst `sa-0-6cce83a1`, stage E2b Branch C)
**Method:** local read-only checks only — `sha256sum`, `wc`, JSON/CSV parsing, hash recomputation (`review/bundle_verify_v2_v7.py`; machine detail in `review/bundle_verification.detail.json`). No GPU, no jobs, no new molecular claims.

## V1 — Files PASS

All 5 exact filenames present in `her2_results/`, no extras:

| File | Bytes | sha256 |
|---|---:|---|
| designed_sequences.fasta | 55,817 | `920dcd42ac5578c56629920f3117f91c210f155f48c31c3b1c33acdbef790039` |
| metrics.json | 175,613 | `09b2a08508fc6f49730589c72f5845d1e81902afe242a2b82ed70db247f7ac79` |
| shortlist.csv | 11,825 | `cf2480d6dedf5999eecf8c6e37b6ea3ed2c2571b66e0490ad03b31c1fec6cc18` |
| benchmark_comparison.csv | 1,180 | `cb29b50f31c29bf77cdb97f006ccbdcb9142bd7cbb31c8360d38ee2a23e35e9d` |
| report.md | 8,587 | `3c86fdc975e9750f33be21885d874c72701bd13265604e6d8306e60bd7790f71` |

`report.md` sha256 matches the assignment's recorded provenance entry — the file reviewed is the file recorded.

## V2 — FASTA PASS

89 records, 89 unique IDs. Every record's concatenated VH+VL = 227 aa (VH 120 / VL 107, annotated per header). Lane split: 1 `reference_trastuzumab` + 8 `T001-W1-C00x` + 80 `T001-W2-C0xx` = 89. **0 duplicate VH+VL pairs** (Counter over all 89 sequences).

## V3 — metrics.json PASS

- Parses; `counts` = designed 88 / W1 8 / W2 80 / reference 1 / eligible 0 / screened 89.
- Sequence-hash spot-check 6/6 (reference, W1-C001, W1-C008, W2-001, W2-040, W2-080): recomputed `sha256("VH\nVL\n")` matches each record's `sequence_sha256` and the FASTA bytes.
- 88/88 candidates and the reference: `interaction_score = "unavailable"` with explicit reason. No numeric score anywhere.
- Provenance 6/6 artifacts exist on disk **and** sha256-match: `research/sources/S1_complex_hl_a_seqres.pdb`, `w1_candidates.fasta`, `ladder_candidates.fasta`, `seq_screens.json`, `pilot_report.json`, `dossier/derived/1n8z_analysis.json`.
- Frozen context recorded: `positive_control_failure.verdict = FAIL`, pilot numbers table, branch decisions embedded.

## V4 — shortlist.csv PASS

89 rows (reference + 88), expected header. **0 ranked rows** (rank column empty for all) — the eligible set is empty as Branch C requires. 89/89 rows carry an explicit `exclusion_reason`; 89/89 `interaction_score_delta_vs_reference = unavailable`; all 8 W1 rows cite the positive-control failure.

## V5 — Published-value firewall PASS

- 5 rows, each with a `comparability_decision`: 4 × "non-comparable (different scoring protocol); qualitative control only", 1 × "non-comparable and invalid (wrong-pose interface)".
- Published REF15 REU values (−94.8663, −92.6947, −49.6996, −48.9576) appear **only** in `published_value` columns. New-run fields contain only `not computed` and the pilot's own −20.2 kcal/mol Prodigy value (explicitly flagged failed-control). No leak.
- No Ab-SELDON endpoint identifier (`FINAL_001_1n8z-frk-reduced_div6_000024` / `_ran4_000015`, or any `FINAL_001` / `1n8z-frk-reduced` fragment) appears in FASTA headers or candidate IDs.

## V6 — Report ↔ evidence-chain consistency PASS

- `branch_a_decision.json`: records Branch A SKIP (ESM checkpoint absent; both local checkpoints non-ESM builds) — matches report §Branch A.
- `branch_b_decision.json`: records GearBind weights missing + DeepRank-AB source/weights missing → Branch B FAILED — matches report §Branch B.
- `logs/pilot_report.json`: `positive_control_gate_P2` records retention 0.00 / FAIL, corrected `.cif`-aware re-analysis, original preserved as `pilot_report.e2_original.json` — matches report §Gate P2 (reference −20.2 kcal/mol, ipTM 0.290, contacts domains I–III, 0 in 557–605).
- `report.md` documents the central negative-control finding, 292 H103-Cys rejections, computational-only disclaimer, and a 7-item unresolved-evidence table.
- `seq_screens.json`: `rows` = 89 (88 candidates + reference) — matches report claim.

## V7 — Supporting raw artifacts PASS

All present and non-empty: `evaluation/raw/` (CIF→PDB conversions + Prodigy raw), `evaluation/pilot/` (3 CIFs: `reference_sample_0.cif`, `T001-W1-C001_sample_0.cif`, `T001-W1-C003_sample_0.cif`), `evaluation/seq_screens/` (json+csv), `w1_generation/` (FASTA + 11 metadata JSONs incl. generation_run/smoke_run), `ladder/` (FASTA + 2 metadata JSONs).

## Inconsistencies found

None blocking. Two non-defect observations:

1. `T001-W1-C002` and `T001-W1-C003` share an identical VH and differ only in VL — distinct pairs, not duplicates; expected from a paired generator keeping one heavy per light variant.
2. `shortlist.csv` is 89 exclusion rows, not an empty file — "empty eligible set" is expressed via blank `rank` + per-row reasons, which is the correct honest encoding for Branch C.

## Bottom line

**PASS — honestly labeled, parent-reportable.** The bundle is exactly the 5 declared files; all 89 sequence records are internally hash-consistent with metrics.json; every interaction measurement is explicitly `unavailable` with reason; the published-value firewall is intact; the negative-control finding, branch decisions A/B, 292 H103-Cys funnel, computational-only disclaimer, and unresolved-evidence list are each corroborated by the underlying recorded artifacts. No fabricated or transplanted values detected. Computational confidence and hashes do not establish binding or biological truth — the report itself states this and claims nothing beyond it.

**Artifacts:** this review (`review/bundle_verification.md`, `review/bundle_verification.json`, checker `review/bundle_verify_v2_v7.py`, machine detail `review/bundle_verification.detail.json`).
