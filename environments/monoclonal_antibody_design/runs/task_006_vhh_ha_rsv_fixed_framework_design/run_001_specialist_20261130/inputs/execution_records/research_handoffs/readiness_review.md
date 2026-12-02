# Readiness Review — task_006_vhh_ha_rsv_fixed_framework_design

**Reviewer:** monoclonal-evidence-reviewer-v2 (leaf review worker) · native run `sa-0-c8dae6c1` · parent MAIN bridge `20261124_111636_444612`
**Task identity:** task_id `task_006_vhh_ha_rsv_fixed_framework_design` · run_id `research_20261124_bridge` · phase `research`
**Date:** 2026-11-24 · **Scientific execution performed by reviewer:** none (reads, sha256 recomputation, coordinate/distance recomputation from authorized native PDBs only)

Inputs examined (all digests independently recomputed with `sha256sum`):

| File | sha256 (recomputed) |
|---|---|
| research/records/antigen-researcher.json | `109c78b8b56b557a1604ecfe0d3bfb53b6a5378a6a62b9918020162dc354e48c` |
| research/records/tool-scout.json | `e5a594f379ad06788d344ff2abafd2062bcc1b92893d0f1463beaf9644739b02` |
| research/records/benchmark-analyst.json | `ff911f4fd00f549703c5603c8bf03ef6cd38758eacf0bc40cd3814588e51c5f6` |
| research/records/workflow-scientist.json | `138c65f30d7cdcde977a52d4287d1ebab9f4b0e32e37f10e6ddcec53f1f5d960` |
| research/antigen_dossier.md | `cee12c612941edcfc058e7edd1e0cb4ead0308e149fd7abc256d24d802d6fab0` |
| research/structure_verification.json | `10af83a2b5ad79d999e325441001f15943dda2f0aff90bda95d18c09924e8f15` |
| research/tool_discovery.md | `ab4cf16b153b9f5df951398a6b6b3192b2b91413e00f34f9f5892eca42df9d5a` |
| research/benchmark_analysis_plan.md | `95d13f1f0b527d68064717274834b7a6f21cc657a33eecd0639ce7b1b7ef4d2a` |
| research/workflow_portfolio.md | `b34c548d1fab4e1ac3af4a8ba57a5ef8f7e46c743fa8408b91f2cbb2c37fa512` |
| research/tool_catalog.json | `b408bf12ff630711414ff61b4b4859df384c33521da5267b39145c5d68c6ad25` |
| research/tool_catalog.main_session.json | `2ad8bec750533dce1cd7f172c2c79e8a1c0a4271ef3ef5dac40852a770782880` |
| research/tool_catalog.tooluniverse.json | `8c0f58f895f4e616ba7ba6494cafa8edfebd678930b5458066bc077328d00900` |
| inputs_native/3eak.pdb | `6aa99fa43e5d9da305a5f52f18b3cf48ad7c49c14c7a0faadb3e4fcadcbf9147` |
| inputs_native/5vli.pdb | `d417590cecbffcea9309e2804648682b08b8946748949dff1789a69693c301e1` |
| inputs_native/7luc.pdb | `05e47cf93e8b5d15e620d8ad03024b9946075e3a95f6f5e940970f760c06d1ee` |
| task definition .md | `74aac68408fa74d057c9a3ad2cf91bbcfaf04c4d93a7c9f79fb5e2b553f09089` (matches frozen contract) |
| benchmark reference.md | `413959f7aee05e54fb522644fa9f25a6f266accafc9068f0779d15779b65946c` (matches frozen contract) |

---

## 1. Integrity audit (per record)

| Check | antigen-researcher | tool-scout | benchmark-analyst | workflow-scientist |
|---|---|---|---|---|
| Exists | yes | yes | yes | yes |
| Valid JSON | yes | yes | yes | yes |
| schema_version | 2.0 | 2.0 | 2.0 | 2.0 |
| task_id / run_id / phase match assignment | yes | yes | yes | yes |
| worker field | antigen-researcher-v2 | antibody-tool-scout-v2 | monoclonal-benchmark-analyst | antibody-workflow-scientist-v2 |
| status / scientific_execution_performed | completed / false | completed / false | completed / false | completed / false |
| native_run_id in record | sa-0-d0434145 | sa-1-d9983214 | **absent** | sa-0-69012e35 |
| findings count | 12 | 9 | 12 | 12 |
| all findings have finding_id + affected_stages + owner | yes | yes | yes | yes |
| artifact digests well-formed 64-hex | yes (2) | yes (1) | yes (1) | yes (1) |
| **artifact digests match actual files (recomputed)** | **yes, 2/2** | **yes, 1/1** | **yes, 1/1** | **yes, 1/1** |

All five in-record artifact entries (antigen_dossier.md, structure_verification.json, tool_discovery.md, benchmark_analysis_plan.md, workflow_portfolio.md) match the actual files on disk. No fabricated or stale artifact digests inside any record.

### 1a. Known hash discrepancy — RESOLVED

- Actual current digest of `research/records/benchmark-analyst.json`: **`ff911f4fd00f549703c5603c8bf03ef6cd38758eacf0bc40cd3814588e51c5f6`** — this equals the worker's final-response self-report.
- The runtime write-receipt digest `8054e3bc0d3216d13dfbcdd5bc1a26eb142eb34b1249c4f4712ce1896068fce0` (recorded in the prior assignment's effects at write time) does **not** match the current bytes: it describes earlier bytes of a file that was amended after the initial native write (same pattern as tool-scout.json, which has an explicit patch receipt c3992458→e5a594f3).
- **Correction needed:** any MAIN manifest/import citing `8054e3bc…` for this record must be updated to `ff911f4f…`. The record's *content* is intact, valid, and identity-consistent; its one internal artifact digest (benchmark_analysis_plan.md `95d13f1f…`) matches.

### 1b. NEW: workflow-scientist.json post-write divergence (unflagged)

- Prior assignment recorded a native write of `research/records/workflow-scientist.json` at sha256 `195c4198a10bf4e935b0c4be5f7a5a313768bc7c3633d7ffc4c4f32e8df66c30`.
- Current actual digest: **`138c65f30d7cdcde977a52d4287d1ebab9f4b0e32e37f10e6ddcec53f1f5d960`** — divergence with **no patch receipt or later recorded effect** explaining it.
- Content review: current bytes are well-formed, schema-2.0, identity-matching, findings complete, internal artifact digest matches. Cannot determine what changed without the original bytes.
- **Action:** MAIN must reconcile provenance (confirm the current bytes are the worker's final output) and import using `138c65f3…`. Do not treat the `195c4198…` write receipt as covering the current file.

### 1c. Minor record defects

- benchmark-analyst record lacks `native_run_id` (assignment context gives the true value `sa-2-77779270`; MAIN should annotate at import).
- benchmark-analyst finding `bench-pae-predictor-substitution` cites `research/tool_catalog.json` with sha256 `2a77ef1ef0a3986c749f474d473b0af2eb939e543860c3541a5b7b547740dd75`; the actual file hashes `b408bf12ff630711414ff61b4b4859df384c33521da5267b39145c5d68c6ad25` (catalog `checked_at` 2026-11-24T11:31:04Z — the citation is stale or miscopied). The catalog's own `discovery_sources` correctly record the sidecar digests (`2ad8bec7…`, `8c0f58f8…`), both of which I verified. Citation correction only; the finding's substance is unaffected.

---

## 2. Consequential-evidence spot checks (independent recomputation)

All numbers below recomputed by this reviewer directly from the authorized native PDBs (fixed-column parse, heavy-atom minima), not taken from worker narrative.

### 2a. 5VLI epitope residues — CONFIRMED
- B521=TRP (14 atoms), B545=ILE (8), B552=VAL (7); no insertion codes, no altlocs, complete side chains.
- Min heavy-atom distance to binder chain C: 3.465 / 3.482 / 3.796 Å (record claimed 3.47/3.48/3.80 — matches).
- Min distance to glycan heteroatoms: 12.736 / 15.113 / 16.135 Å (record claimed ≥12.7 — matches).
- Chains A (5–325, 321 res) and B (501–670, 170 res) internally gap-free; chains D/E glycan-only. Consistent with the antigen researcher's record and structure_verification.json.

### 2b. 7LUC interprotomer site — CONFIRMED
- A305=LEU, B456=LEU, complete side chains, no insertion codes.
- Cα(A305)–Cα(B456) = 10.841 Å (claimed 10.84).
- A305 closest to protomer B at 6.648 Å (claimed 6.65); B456 closest to protomer A at 3.194 Å (claimed 3.19); protomer C ≥16.66 Å — the quaternary (interprotomer) character of the site is real.
- Zero HETATM records (no waters/ions/glycans modeled); F protomers A/B/C each 26–513 with 449 observed residues; chains D–O are the six Fabs. All matches the record.

### 2c. 3EAK scaffold — CONFIRMED
- Chain A residues 1–127 contiguous (127/127), chain B a duplicate 1–127 copy (to be excluded). Matches MAIN's verification and the task definition.

### 2d. Catalog "0 scientific connectors" — CONFIRMED, with one detail correction
- tool_catalog.main_session.json: exactly 25 tools (browser_*, clarify, delegate_task, execute_code, memory, patch, read_file, search_files, skill_*, terminal, web_*, write_file, tool_search/describe/call). **None is a scientific-execution connector**; the aggregator lists `boltzmann` under `unavailable_sources` and the policy order is boltzmann→tooluniverse→open_source with `user_policy_overrides_default: true`.
- Detail correction: the exported snapshot contains **zero** `boltzmann_*` entries — the scout's "five boltzmann_* deferred connector wrappers" were observed via live `tool_describe` probes, not in this exported artifact. The load-bearing conclusion (Boltzmann-first preference unexercisable → local open source everywhere) is **strengthened**, not weakened.
- tool_catalog.tooluniverse.json: `tools: {}`, `source_files: []` — 0 entries as claimed.

### 2e. OASis-db-absent claim — PLAUSIBLE, corroborated
- Prior sibling-task receipt exists verbatim at `MONOCLONAL_SUBAGENT/task_001_her2_trastuzumab_interaction_optimization/runs/run_001_antibmpnn_local_pilot/properties/oasis_blocked_error.txt`: `Error: Missing option '--oasis-db'.` — direct evidence BioPhi's OASis route had no database at task-001 time. Combined with the scout's system-wide filename search returning nothing, the "blocked solely by missing database" claim is well-supported. (A db under an unsearchable name remains formally unexcluded — the scout said so.)

### 2f. 250–380 crop prohibition — LOGIC VALIDATED
- reference.md L67 states verbatim: "The RSV crop does not include the complete interprotomer site containing residues 305 and 456." Residue 456 (chain B) lies outside a 250–380 residue window by inspection, and the F2 48–52 contribution is likewise excluded. The dossier/workflow prohibition on reusing that crop for this task's site-III target is correct and mandatory.

### 2g. Four metric comparability boundaries — CITATIONS VERIFIED VERBATIM
- L73: separate KD/SAP scales, "retain the separate scales without assigning a cross-method pass cutoff" ✓ (as quoted by bench-aggregation-definition-mapping).
- L74: report 0.5487 on the workflow 0–1 scale; OASis ≥10%-of-subjects prevalence stays the published method's separate definition ✓.
- L75: "PRODIGY kcal/mol and Rosetta ddG are not numerically interchangeable; an explicit complex-minus-separated energy calculation is distinct from a contact-based affinity estimate" ✓.
- L48/L76: "+1.4 kcal/mol … is an energy contrast, not a normalized pAE-positive fraction"; "General specificity and normalized positive fractions require their own defined panel and classification method" ✓. Task-definition L54 zero-denominator→undefined rule ✓.
- L67 internal inconsistency (P vs F at segment position 9 alongside "same VHH sequence retained") is real as written ✓ — the analyst's per-construct hash binding requirement is the right handling.

---

## 3. Task-constraint audit of the three proposed graphs

Constraints from the task definition (and assignment context) checked against `research/workflow_portfolio.md` (hash `b34c548d…`):

| # | Constraint | WF-A (DiffAb codesign) | WF-B (ProteinMPNN frozen-backbone) | WF-C (confidence-gated) | Verdict |
|---|---|---|---|---|---|
| 1 | Parent scaffold 3EAK chain A 1–127 | S1 extracts exactly this; excludes chain B | same S1 | same S1 | **Honored** (S1 shared; stop-condition if not contiguous) |
| 2 | CDR-only edits, spans 26–35/55–60/102–117 one-based, framework 95/95 preserved | mask = task spans; S4 edit-trace + 95/95 identity | CDR-span positions writable only | CDR positions writable, framework constrained to parent sequence | **Honored** (arithmetic consistent: 127−32=95; DiffAb own-numbering risk mitigated by input construction + S4 post-filter — declared as P6) |
| 3 | Loop lengths 7 / 6 / 5–13, protected-residue map when length ≠ span | CDR1/CDR2 at parent 7/6; CDR3 sampled {5,9,13} with protected map | parent lengths only (CDR3 at parent length, within 5–13) — **declared limitation** | CDR3 full sweep {5…13} | **Honored as a portfolio**; see finding rev-loop-length-coverage — the 5–13 search is exercised only if WF-A and/or WF-C is in MAIN's execution set |
| 4 | Framework sequence AND internal framework backbone preserved within declared 0.5 Å; whole-VHH rigid-body movement permitted | S4: superimpose on framework Cα, RMSD over framework backbone, 0.5 Å pre-declared | RMSD trivially 0 by construction, still recorded | same S4 check after diversification | **Honored** — superposition-before-RMSD exactly implements the rigid-body allowance |
| 5 | Evaluate ONLY the four properties | EP1–EP4 map 1:1; EP5 confidence is supporting validity only (task L72 permits) | same | same (gate is a filter, not a fifth objective) | **Honored** |
| 6 | Minimum cross-target panel both directions | E5: HA candidates vs RSV (7LUC A+B(+C)), RSV candidates vs HA (5VLI A+B); zero-denominator→undefined | same | same | **Honored** |
| 7 | Canonical designs separate from assessment structures | canonical/ hash-frozen; E3 derived copies only, lineage recorded | same | same | **Honored** (procedural enforcement via MAIN ledger + hashes) |
| 8 | Antigen chains per task (5VLI A+B; 7LUC A,B,C); verify vs author numbering; record missing regions/mods | S2 per dossier (5VLI A+B, drop binder/glycans; 7LUC A+B(+C), drop Fabs, document 98–136/514–552; **no 250–380 crop**) | same | same | **Honored** |

**No constraint violations found in any graph.** Two fidelity notes:
- **Interface-energy definition (warning):** the task metric wording is "energy difference between the bound complex and separated antibody/antigen partners" (task L49). PRODIGY is a contact-based affinity estimate, not an explicit complex-minus-separated calculation — reference.md L75 itself draws exactly this distinction. With no local Rosetta, MAIN must record EP3 as the contact-based proxy family under the L75 boundary (permitted by the task's open-source fallback clause L32 and the reference's workflow precedent), not as the literal published definition.
- **Loop-length coverage (warning):** if MAIN executes WF-B alone, the 5–13 CDR3 length request is not searched at all. The execution set must include WF-A and/or WF-C for the length-search constraint to be exercised; the portfolio declares this, MAIN must honor it when choosing the execution set.

---

## 4. Consolidated blockers for MAIN

| # | Stage | Reason | Owner | Next action |
|---|---|---|---|---|
| B1 | 5-humanness / E2 (EP2) | BioPhi OASis installed but its 9-mer database is absent (Zenodo 5164685, md5 28fa18135b3ef1710970f72b5953cbc5); the three candidate branches (download OASis db / build human-IG 9-mer reference / approve promb proxy) are non-interchangeable definitions and none is chosen | MAIN | Choose and freeze the E2 branch before evaluation; until then record EP2 as missing (never zero); E1/E3/E4/E5 may proceed |
| B2 | S3 / 2-cdr-generation | Pose construction (epitope-guided rigid placement) is a prerequisite for DiffAb conditioning, antigen-context ProteinMPNN and WF-C gating; protocol (seed count, clash threshold, seed-selection rule, fallback chain) is an unfrozen proposal; HDOCK alternative unconfigured | MAIN | Freeze the S3 protocol before any generation; if no clash-free seed exists for a target, record the blockage rather than substituting silently |
| B3 | all-stages provider | Boltzmann-first preference cannot be exercised: 0 scientific connectors in the exported catalog, ToolUniverse 0 entries, boltzmann listed unavailable; local-only execution needs explicit MAIN ratification (or user Boltzmann authorization) | MAIN (user only if Boltzmann is wanted) | MAIN ratifies verified local open-source stack for all stages, or the user authorizes the Boltzmann profile via /add_boltzmann before any submission |
| B4 | research-record import | Two records diverged from their recorded native write receipts (benchmark-analyst `8054e3bc…`→actual `ff911f4f…`, resolved as worker-final; workflow-scientist `195c4198…`→actual `138c65f3…`, unexplained); plus stale tool_catalog.json digest citation (`2a77ef1e…` vs actual `b408bf12…`) and missing native_run_id in benchmark-analyst record | MAIN | Import all four records using this review's recomputed digests; reconcile workflow-scientist provenance; annotate benchmark-analyst native_run_id `sa-2-77779270`; correct the catalog citation |

**Bottom line:** research phase is evidentially sound — all four records integrity-check clean at their current bytes, every load-bearing antigen/catalog/crop/metric-boundary claim survived independent recomputation, and all three workflow graphs honor the fixed-framework task constraints as a portfolio. Execution must not start until B1–B3 are resolved (B4 before no-loss assembly). Predictions vs verified: everything in this review is verified against artifacts; nothing herein depends on unexecuted model output.

*Record: research/records/evidence-reviewer.json (schema 2.0). Reviewer performed no scientific execution, no job submission, no candidate generation, no ledger writes.*
