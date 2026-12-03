# Result-review addendum (v1) — task_012_acvr2b_igdesign_cdr_redesign

This addendum closes the two traceability concerns raised by the independent
result review (leaf `monoclonal-evidence-reviewer-v2`, phase `result_review`,
native run `sa-0-c601af7b`; coordinator `sa-0-d102da6b`; specialist
`sa-0-dc6dcf69`). No scientific value, validated file, ranking or accepted job
is changed. All reviewed numeric values remain those in the frozen v2 bundle.

## CHK2/CHK8 — AntiBMPNN scRMSD candidate-ID crosswalk

`metrics_scrmsd_v2.json` and `report_v2.md` key six AntiBMPNN structural
candidates by per-cell design index (`_048/_049/_050` for hcdr3_only,
`_085/_086/_087` for hcdr123), while the candidate library
`candidates_v2.csv` and `designed_sequences_v2.fasta` use global VH record IDs
(`_136.._138`, `_173.._175`). The mapping is a +88 global offset and is
confirmed by exact HCDR3 sequence identity (not merely positional inference):

| scRMSD key | global candidate ID | HCDR3 | Fv mean ± sd (A) |
| --- | --- | --- | --- |
| AntiBMPNN_hcdr3_only_048 | AntiBMPNN_hcdr3_only_136 | ARGGVMDY | 0.290 +/- 0.0413 |
| AntiBMPNN_hcdr3_only_049 | AntiBMPNN_hcdr3_only_137 | ARGGVFDY | 0.3315 +/- 0.0517 |
| AntiBMPNN_hcdr3_only_050 | AntiBMPNN_hcdr3_only_138 | ARGGALDY | 0.290 +/- 0.0197 |
| AntiBMPNN_hcdr123_085 | AntiBMPNN_hcdr123_173 | ARGYAMDY | 0.5077 +/- 0.1056 |
| AntiBMPNN_hcdr123_086 | AntiBMPNN_hcdr123_174 | ARGGAMDY | 0.3797 +/- 0.0757 |
| AntiBMPNN_hcdr123_087 | AntiBMPNN_hcdr123_175 | ARGGVMDY | 0.2863 +/- 0.0186 |

These are the same candidates; the crosswalk is traceability only and introduces
no new measurement. IgDesign keys (`IgDesign_hcdr3_only_001/002/003`) already
match the global library IDs directly.

## CHK5/CHK8 — shortlist file location and field attribution

`report_v2.md` section 5 describes `shortlist.csv` and section 6 describes
`benchmark_comparison.csv` (the canonical, column-rich deliverables), while the
hash-manifest verified files are the lean `shortlist_v2.csv` (9 columns) and
`benchmark_comparison_v2.csv`. Both file pairs contain the same ranked candidate
set and CDR sequences; the canonical files additionally carry
`changes_from_reference`, `boltz2_fv_scrmsd_mean_A/sd_A`,
`boltz2_hcdr3_scrmsd_mean_A` and `delta_fv_vs_native_control_A`. Ranking and
selection (generator model score, top-3 non-duplicate per cell, scRMSD never
used for selection) are identical across both files. No explicit
exclusion-reason column is present; the exclusion rule is the pre-declared
top-3-per-cell ranking and is stated in the report, and the benchmark protocol
does not mandate a separate exclusion-reason field.

## Disposition

CHK1, CHK3, CHK4, CHK6, CHK7: pass (independently verified). CHK2, CHK5, CHK8:
traceability/documentation concerns, now documented above; no numeric or
scientific defect, no re-execution required. Overall review verdict:
`accept_with_notes`.
