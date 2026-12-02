# Result-review dispositions and additive errata — run_002_igdesign_codesign

Reviewer: monoclonal-evidence-reviewer-v2, native run ID sa-0-bde83b04 (record:
result_review/monoclonal-evidence-reviewer-v2_result_review.json, sha256 35fe16f5d72acb66970e1ad7ba670208c07144302bd19c593a6a494d220e00c0,
routed antibody-specialist-v2 sa-0-c3347047 -> coordinator sa-0-260fba25 -> reviewer -> coordinator -> MAIN).
14 findings (RR2-001..014): 0 blocking, 2 warnings, 12 info. Dispositions below are MAIN's;
per the recovery procedure for reporting/metric discrepancies, corrections are recorded here as
ADDITIVE ERRATA — validated artifacts are not edited in place, and all underlying measurements
were independently verified correct by the reviewer.

## RR2-001 (warning; S9) — DISPOSITIONED: erratum recorded (corrected statement below)
report.md's Interpretation bullet states "Four candidates (D-008, D-001, D-004, D-006) improve
both mean Prodigy dG and pair ipTM over the reference". That is incorrect for T001-D-008: its
mean pair ipTM 0.4802 is BELOW the reference basis 0.5408 (delta -0.0606). The correct statement:
**three** candidates — T001-D-001 (+0.161), T001-D-004 (+0.121) and T001-D-006 (+0.104) — improve
both mean Prodigy dG and mean pair ipTM; the frozen rank-1 T001-D-008 improves mean dG only
(-9.30 vs -8.55) with lower pair ipTM. The published tables (shortlist.csv, metrics.json,
comparison.md) carry the correct per-candidate values and deltas; the wrong sentence is confined
to the report.md interpretation prose. Rank key (mean dG, frozen) applied correctly; no gate,
ranking or shortlist value changes.

## RR2-002 (warning; S8) — DISPOSITIONED: basis clarification recorded
The reference "mean pair ipTM" used for deltas (0.5408) is the VH-HER2 record only; the true
VH/VL mean is 0.5424 (VL-HER2 0.5440). All candidate values ARE two-record means, so candidate
deltas carry a uniform +0.0016 bias; effect bounded at 0.0016, changes no ranking (dG is the
rank key; ipTM is tie-break only and there are no ties) and no gate outcome. Corrected reference
values for any future reuse: VH-HER2 0.5408, VL-HER2 0.5440, mean 0.5424; corrected deltas
subtract 0.0016 from every published delta_iptm_vs_reference value.

## RR2-003 .. RR2-013 (info) — ACCEPTED as verified-correct confirmations
Files/hashes, units/directions, chain-order ipTM keys, candidate joins across all six published
views, sequence integrity (mask (a), framework byte-identity, disulfides), REU firewall (zero
published values in new-result fields), 97-row R1-R4 benchmark plan, retention-gate arithmetic
(7/8 pass; T001-D-003 excluded solely on 4 clashes), independent re-execution of the selection
rule from the raw igdesign library (identical 8 candidates), headline claims, ENVIRONMENT_SPEC
packaging (76 files), ledger integrity including documented rebinding and S3/S5 spec repairs.

## RR2-014 (info) — DISPOSITIONED: denominator provenance documented
Metric C denominator: published values are k/40 because the crystal 5A analysis file's unique
(ab,ag) closest-pairs set contains 40 pairs (22 VH-side + 18 VL-side), while its n_pairs counter
records 47 (including non-unique rows). The frozen computation (s6_s7_metrics.py: crystal_pairs =
closest_pairs set) uses 40; the "47" in early plan/finding labels refers to the counter. The
frozen intent (AG-004/AG-009: "47 crystal contact pairs" per the dossier's n_pairs field)
nominally names 47, but the unique-pair denominator 40 is the only arithmetic-consistent
reading and is applied identically to reference and candidates, so comparisons are internally
valid under one denominator. The EV-0-record metric_C 0.50 (gate-irrelevant; the gate uses
recall_A only) came from the earlier gate script's pair-mapping variant; final S7 values are
the authoritative ones. No value depended on this for gating or ranking.

## Closure basis
Reviewer verdict: zero blockers; "No scientific correction, rerun, or artifact change is
required by this review." MAIN records this review as accept_with_notes with the errata above;
the corrected three-candidate statement (RR2-001) and the ipTM basis note (RR2-002) are part of
the durable task record and must accompany any reuse of report.md's interpretation prose.
