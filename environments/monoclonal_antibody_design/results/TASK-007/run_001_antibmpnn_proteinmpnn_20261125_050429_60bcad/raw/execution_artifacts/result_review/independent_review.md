# Independent result review — task_007_huj3_gp120_fixed_framework_design

- Phase: `result_review` (leaf: monoclonal-evidence-reviewer-v2 under antibody-specialist-v2 → monoclonal-research-coordinator → MAIN)
- task_id: `task_007_huj3_gp120_fixed_framework_design`
- run_id: `run_001_huj3_cdr_fixed_framework_design`
- Bundle audited (READ ONLY; nothing regenerated or modified):
  `/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/08_results/huj3_gp120_fixed_framework_design/run_001_huj3_cdr_fixed_framework_design/`
- Verdict: `accept_with_notes` — transport and scientific deliverables are complete and internally consistent; two low-severity documentation/implementation notes (N1, N2) do not affect any delivered result.

## Transport vs scientific completion

- Transport/artifact integrity: COMPLETE. Every hash in `review_manifest.json` was recomputed against the on-disk file and matched exactly (7 bundle files + 4 support files). Manifest sha256 `cbc1b471...`, task-definition sha256 `b24e936b...`, plan sha256 `ed50eac3...`, results sha256 `d4737b1b...` as declared. Source generation FASTAs and the frozen parent model also match their recorded sha256 values.
- Scientific completion: COMPLETE for the three requested physicochemical endpoints. Validity gate, three descriptors over S1/S2/S3/S4 for the fresh parent and all 40 unique valid candidates, in-batch parent deltas, controls, and the predeclared shortlist are present and internally consistent. Benchmark Fig 2c values are scope-labelled juxtaposition only. No experimental affinity, binding, or structural re-scoring is claimed (correctly out of scope).

## Checklist audit (verdict addresses every item)

### (1) Validity gate — PASS
- Parent length 121 aa; sha256 `ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797` (matches task definition, predeclaration, metrics, validity_report, compute_properties.py constant).
- `designed_sequences.fasta` has 41 records: 1 parent + 40 unique candidates (G1=4, G2=14, G3=22), all 121 aa, all distinct, no duplicate sequences.
- Independent re-check of every candidate: zero out-of-mask edits; protected positions 98/99/100 = S/T/Y in all sequences; framework byte-identity outside each graph's mask; each header `subs` count equals the observed in-mask substitution count; zero-substitution (parent-reversion) candidates absent. `validity_violations = []`.
- Generation source FASTAs: first record is the input passthrough (parent sequence), correctly excluded by `recs[1:]`; recorded source sha256 each match recomputation. Frozen parent model sha256 `bab44d65...` matches. Dedupe by sequence with counts; excluded_sample_count = 0 in all graphs.

### (2) Three descriptors — PASS
- Engine `peptides` 0.5.0; PD1 = `.physical_descriptors().pd1` (signed PCA descriptor, NOT Å³ volume); PD2 = `.pd2` (signed PCA, NOT Kyte–Doolittle); PD3 = `.charge(pH=7.4, pKscale="Lehninger")` with charged termini, elementary-charge units. No descriptor substitution anywhere.
- Parent and all 40 unique valid candidates have all four scopes S1 (26–33), S2 ({97,101,103,104,105,106}), S3 (94–110), S4 (1–121). `raw_pd.json`: parent has 4 scope entries, 40 candidates each with S1–S4. `property_predictions.csv` has 164 data rows (4 parent + 160 candidate = 40×4), `missing_status=computed` on all rows.
- Aggregation (arithmetic mean over exact segment residues), descriptor scale, pH 7.4, Lehninger scale, charged termini, method version 0.5.0 recorded consistently in `property_predictions.csv`, `raw_pd.json`, `metrics.json`, predeclaration and report.
- Calculator self-test (C5) reproduced the predeclared parent constants to 4 dp: GSIFNQYA = (−0.5175, −0.2162, −0.0072); ARSKSTYISYNSNGYDY = (−0.2947, +0.2406, +0.9858). Identical values appear in `metrics.json` selftest, `validity_report.json`, and `raw_pd.json`.
- Independent recomputation of every CSV `d_pd1/d_pd2/d_pd3` from `raw_pd.json` at 6 dp: 0 mismatches. Signed deltas retained.
- N1 (low): the literal numeric amino-acid coefficient table from `peptides` 0.5.0 is not reproduced in the artifacts; it is pinned indirectly by the exact engine/version and confirmed by the self-test constants. Task definition asks to "record the amino-acid coefficient table, normalization, aggregation rule, and descriptor scale"; normalization/aggregation/scale/version are recorded, the literal table is not. No correction to results needed; note for completeness of documentation.

### (3) Predeclared selection rule — PASS
- `predeclaration.json` frozen `2026-11-24T19:45:14Z`, `declared_before_any_generation_results: true`, before the `freeze_gate.json` time (`2026-11-24T19:57:42Z`) and before generation.
- Rule: per graph, mean rank of ascending |dPD1|, |dPD2|, |dPD3| vs fresh in-batch parent; top 5; selection scope S1 for G1 and S3 for G2/G3. Ties by fewer in-mask substitutions then order. No favorable-direction cutoff.
- Recomputed the declared rule from `raw_pd.json` deltas for all three graphs: reported `metrics.json` top5, avg ranks, and `shortlist.csv` match exactly (G1: c0002/c0001/c0003/c0004; G2: c0011/c0002/c0010/c0014/c0006; G3: c0006/c0018/c0019/c0015/c0016). Shortlist sequence sha256 all match their sequences.
- Raw signed deltas retained in `property_predictions.csv`, `raw_pd.json`, `shortlist.csv` and report table. No favorable-direction claim.
- N2 (low): the implemented final tiebreak in `compute_properties.py` (line 233–236) inserts `pd1` value before `candidate_id`, whereas the declared rule says "fewer in-mask substitutions then generation order". Recomputation shows this only reorders non-shortlisted G3 candidates (c0002↔c0005 and c0011↔c0014 in the full ranking); no reported top5 entry changes. No correction to delivered results needed.

### (4) Fig 2c labelling / no endpoint substitution — PASS
- `benchmark_comparison.csv`: published Fig 2c row labelled "published top cluster; different sequence, juxtaposition only"; our rows labelled as fresh parent and shortlist with deltas. Sequences differ (`ARSKSTYLSRDSSGYDY` published vs `ARSKSTYISYNSNGYDY` our parent).
- `report.md` lines 9 and 69: explicitly "not a replication", "no Figure 2c value is assigned to any of our candidates and no replication or improvement is claimed", "AF3 `ranking_score` is never substituted by Boltz-2 `ipTM`/`pTM`". No such substitution detected in any bundle file.
- G1 shortlist rows in `benchmark_comparison.csv` carry the parent S3 sequence and parent S3 descriptor values — correct, because G1 edits only CDR1 (S1), so S3 is unchanged; the label text records the S1 deltas. Consistent, not a defect.

### (5) No favorable-direction claim — PASS
- Keyword scan of report/metrics/benchmark: `beneficial`, `improvement`, `replication`, `favorable` appear only in negating contexts ("No direction of any descriptor change is claimed beneficial", "no replication or improvement is claimed", "No favorable-direction cutoff was applied"). No positive beneficial/superior claim found.

### Known limitations reported truthfully — PASS
- Low diversity (G1=4, G2=14, G3=22 unique of 1000) attributed to predeclared temperature-0.1 sampling, reported as observed not filtered: `report.md` line 30, `metrics.json` counts.
- Structural re-scoring of new candidates not performed, stated as not one of the three requested properties: `report.md` lines 69, 74.
- Ledger initialized late in resumed session: `report.md` line 75.

## Uncertainties
- Per assignment constraint, descriptors were NOT recomputed from sequence; verification is consistency-based (manifest hashes, raw-vs-CSV deltas, self-test constants, declared-rule recomputation) against recorded outputs, not an independent scientific reproduction.
- Coefficient-table identity (N1) is established by pinned engine version and self-test constants rather than by a reproduced literal table.
- No experimental affinity/binding or structural validation exists for these candidates; claims are strictly computational descriptor comparisons.

## Next owner / actions
- MAIN: accept bundle; no scientific rerun required. Optional documentation-only follow-up: append the literal `peptides` 0.5.0 physical-descriptor coefficient table to the artifacts (N1) and align the selection tiebreak description in `compute_properties.py` with the declared rule (N2). Neither changes any reported result.
