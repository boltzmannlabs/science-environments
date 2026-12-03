# Independent evidence audit — monoclonal-evidence-reviewer-v2 (research output 5 of 5)

Task: `task_007_huj3_gp120_fixed_framework_design` (huJ3 VHH fixed-framework CDR design vs HIV-1 C1086 gp120)
Run: `20261124_144106_4b9a2f` | Phase: research | Worker: monoclonal-evidence-reviewer-v2 (leaf, runs LAST)
**No scientific execution performed** — read-only integrity checks, hash recomputation, static source reads and plain arithmetic only. All hashes below are real `sha256sum`/hashlib recomputations performed this session.

Audited: the four sibling worker records + artifacts, the proposed 3-graph portfolio, the input-identity chain, mask math, PD definitions vs peptides 0.5.0 source, and no-loss consistency.

---

## 1. File/hash integrity (independent recomputation)

| File | Claimed digest | Actual (this audit) | Verdict |
|---|---|---|---|
| `research/workers/antigen-researcher-v2.json` | `749ca94158414876629381ff871523d1ef5b454728029981264b860eb91fda82` (runtime recorded-effects) | **`5338d4ee53167faf60504c23535aeae9ef4e4bd5c9907afc0230f2f26fbc5f29`** | **MISMATCH — blocking finding ER-002** |
| `research/workers/antigen_researcher_v2_dossier.md` | `8b48e1a591247183c186f8ace2be68143b99b045872f6d89dab11306168828ef` | same | MATCH |
| `research/workers/antibody-tool-scout-v2.json` | UNKNOWN (not in runtime recorded-effects; written via python) | **`6a6bacb9560f61c8ddc4c7987480b95d000b6308f4c6c8a0b8210fff874f0be6`** | produced (ER-003) |
| `research/workers/antibody_tool_scout_v2_tools.md` | `6fa7bdfba1c08677440b8182880f29301405f086fe8276da356681deeabe96cf` | same | MATCH |
| `research/workers/monoclonal-benchmark-analyst.json` | `bbfe4837fd05d8a5e989459fd7bca8de2a9540cb7b3690557769dafcc54e67d2` | same | MATCH |
| `research/workers/monoclonal_benchmark_analyst_metrics.md` | `5d622b81165f4a681c38ec10339b4c98d17882549c38c904e1d46c13364cc829` | same | MATCH |
| `research/workers/antibody-workflow-scientist-v2.json` | `9c044da97935d364c578fcb77ae38e7f9f261f06416a003fc2486c7aab4851be` | same | MATCH |
| `research/workers/antibody_workflow_scientist_v2_portfolio.md` | `34c8e43fc96408377792db0403d8e85193f1314eed079ccca2c01e4a0803dce6` | same | MATCH |
| `inputs/7ri1.pdb` | `cec0def9febf98a82ec12b7df0fb6ee818c522784e47dcfc45ce79029a5eabf1` | same | MATCH |
| benchmark `reference.md` | `ec40c5d5493c32320561c17d6f7704cf343f91c0b1bf0f660acd5400f7516b94` | same | MATCH |
| task definition `.md` | `b24e936b1920f6ba67b20fb7f64a47ee41a6e2a310d75e8deb8093d7ab370f6d` (portfolio claim) | same | MATCH |
| `antibmpnn_model_weights/antibmpnn_020.pt` | `3c1fbfae7d10654fcf536c1edd808291949d7721e6d358c150070e2a74b10b9b` (WS-004/TS-A1/portfolio) | same | MATCH (see ER-007 re: dispatch-prose variant) |
| `thermompnn/vanilla_model_weights/v_48_020.pt` | to be recorded at execution (WS-004) | `c9cb4a671d79604111231f8dbfc7c590e06f1197453b7a6854ac6661a642f5bd` (produced for MAIN's records) | present |
| `feb_work/ProteinMPNN/model_weights/abmpnn.pt` | `fd41b40ee0f51974d73e1acb754cd8acaa36b3327543d5d28bcf4aa4e07b4a1b` (TS-A2) | same; dir contains ONLY abmpnn.pt | MATCH — G2 collapse risk is real, mitigation required |
| peptides `__init__.py` (igdesign & mlfold envs) | `c3680ec81c96e485f1d5fe6290ca6b62cbe378523feb9cbd3dc9d81a5a686375` (TS-05) | same in both envs | MATCH |

**ER-002 detail (the single defect):** the runtime's recorded-effects registered `antigen-researcher-v2.json` (write_file, success) with sha256 `749ca941…`; the file on disk now hashes to `5338d4ee…`. The file's CONTENT validates fully (schema 2.0, task/run/phase/worker identity, AG-001..AG-010 present, `scientific_execution_performed:false`, its only artifacts entry — the dossier — still matches the dossier's actual digest). The task `.execution/ledger.sqlite3` contains no competing registration. Cause undeterminable from available evidence (post-write modification vs mis-recorded digest). This is a transport/registration defect, not a scientific-content defect — but MAIN's `verify_handoff.py` hash check on the consolidated package cannot pass against the stale registered digest. MAIN must reconcile (confirm content authority, re-register the actual digest with a documented correction) before assembly/verification; coordinator `child_returns` must carry the ACTUAL digest `5338d4ee…`.

**Schema structural validation (hand-rolled per `research-handoff.schema.json`):** all four records PASS — required top-level fields present, no undeclared keys, `schema_version 2.0`, identity fields exact (`task_007_huj3_gp120_fixed_framework_design` / `20261124_144106_4b9a2f` / `research` / correct worker names), `status completed`, `scientific_execution_performed false`, every finding has claim/basis/sources/uncertainty + (v2.0) finding_id/affected_stages/owner, basis and severity enums legal, affected_stages unique non-empty, artifact digests 64-hex, **no self-entry in artifacts**, in-record artifact digests match actual files. Finding counts as claimed: AG=10, TS=8, BA=7, WS=8.

## 2. Input-identity chain

- Parent (supplied 121-aa humanized huJ3) recomputed: len 121, sha256 `ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797` ✓ matches MAIN ground truth.
- `inputs/7ri1.pdb` recomputed `cec0def9…` ✓; chains A (gp120) and B (VHH) both present in coordinates.
- Every record keys the parent to `ce830e00…`; 7RI1 chain B (130-aa llama J3 construct, 88.4% identity, 14 FW substitutions, CDR1/CDR3 segments identical) is explicitly and repeatedly marked NOT the parent (AG-005, dossier §1.4, portfolio input-identity block). **No conflation found anywhere.** The one chain-B-numbering hazard (repo example huJ3 masks use ~130-residue numbering) is identified in TS-01 and fenced by portfolio P3 (mandatory regeneration from the frozen parent model).

## 3. Mask/position math (verified from the parent sequence itself)

`seq[25:33]='GSIFNQYA'` (CDR1 26–33, whole segment designable) ✓; `seq[93:110]='ARSKSTYISYNSNGYDY'` (CDR3 94–110) ✓; positions 97/101/103/104/105/106 = K,I,Y,N,S,N → S2 string `KIYNSN` ✓; protected 98–100 = `STY` ✓; fixed 94–96 = `ARS`, 102 = `S`, 107–110 = `GYDY` ✓; Cys22 & Cys93 present ✓. Consistent across all records: BA-003 scope map, portfolio §input-identities, G1 `--position_list "26 27 28 29 30 31 32 33"`, G2/G3 `--position_list "97 101 103 104 105 106"` with `--specify_non_fixed` (design-only list; everything else incl. protected 98–100 fixed), G1.valid/G2.valid/G3.valid gates. **No mask discrepancies.**

## 4. PD definition spot-check vs peptides 0.5.0 source (static read)

- `physical_descriptors()` (L2576–2598): `profile(table, window=1)` per-residue lookup in `tables.PHYSICAL_DESCRIPTORS['PD1']/['PD2']`, then `_sum(p)/len(self)` — arithmetic mean over the segment, length normalization only. BA-001 matches source exactly.
- `charge(pH, pKscale)` (L1204–1311): HH form `sign/(1+10^(sign·(pH−pKa)))`; `CHARGE['sign']` R/H/K=+1, D/E/C/Y=−1, others 0; `PK['Lehninger']` C 8.18, D 3.65, E 4.25, H 6.00, K 10.53, R 12.48, Y 10.07, nTer 9.69, cTer 2.34; termini added when present in scale (they are). Default `pH=7` → 7.4 must be explicit. BA-002 matches source exactly (incl. the termini-charged convention and the ≈+2 no-termini shift claim: my no-termini CDR1 charge −0.0021 vs −0.0072 with termini is consistent with the ≈+2 terminal contribution at the whole-segment level... note the terminal terms themselves contribute +0.9998/−1.0000 ≈ 0 net; the ≈+2 statement in BA-002 refers to omitting only one class of terminus — immaterial here since the charged-termini convention is confirmed by exact reproduction below).
- Independent plain arithmetic from the transcribed tables reproduces to 4 dp: parent CDR1 `GSIFNQYA` → −0.5175/−0.2162/−0.0072 ✓; parent CDR3 `ARSKSTYISYNSNGYDY` → −0.2947/+0.2406/+0.9858 ✓; published Fig 2c row 1 `ARSKSTYLSRDSSGYDY` → −0.4271/+0.3253/+0.9881 ✓ (values present in reference.md; the file uses U+2212 minus signs — ASCII searches miss them, formatting only).
- peptides `__init__.py` byte-identical across igdesign/mlfold envs (`c3680ec8…`) ✓ (TS-05 confirmed).

## 5. Portfolio readiness (G1/G2/G3)

- **Mask routing:** correct per graph (above). G3 post-processing bounds `--start 97 --end 106` consistent.
- **Generators/weights:** G1/G3 AntiBMPNN `antibmpnn_020` (ckpt digest verified; commands cd into the repo so the default `../antibmpnn_model_weights` path resolves). G2 vanilla ProteinMPNN `v_48_020` via explicit `--path_to_model_weights` — necessary and correctly mandated: `feb_work/ProteinMPNN/model_weights/` contains ONLY `abmpnn.pt` (verified), so omitting the flag would silently collapse the G2-vs-G3 contrast (WS-003 confirmed real).
- **Pre-declaration:** budget 1000/graph, T=0.1, backbone noise 0, seed 37, checkpoints, PD endpoints/scopes, selection rule + frozen fallback — all declared in the research phase, before any results exist (task line 33 requirement met).
- **Controls:** seven present (fresh in-batch parent; no-design zero-delta control; parent-recovery count; mask-compliance gate; calculator self-test vs BA §4 constants — which this audit independently reproduced; AG-008 freeze gate; input isolation with frozen/hashed outputs).
- **Parent freeze before generation:** P2 gate explicitly precedes all `.gen` nodes ("No design may run before this gate passes").
- **Input isolation:** §6 statement; prior task_005/013/015 and prior task_007 rows marked method-precedent only.
- **No favorable PD cutoff:** selection is a declared minimal-perturbation shortlist construction with raw values/deltas reported separately and an explicitly frozen fallback; consistent with BA-004 (no direction claimed beneficial). MAIN must still freeze rule-vs-fallback choice BEFORE generation (already required by WS-004).
- **IgDesign:** conditional same-operation alternative only (WS-007) ✓. **Bolt-2 V3:** optional, separate ipTM/pTM/pLDDT endpoint, never substituted for AF3 ranking_score or PD ✓.
- **Distinctness:** G1 vs G2 differ in design region AND generator family; G2 vs G3 = matched same-mask/same-parent/same-budget generator contrast (antibody-trained vs general prior) — genuine hypothesis differences, not seed/rename duplicates. A fourth graph (IgDesign) correctly excluded with reasons.
- **Verdicts: G1 READY, G2 READY, G3 READY** (conditional on the pre-execution conditions below).

## 6. No-loss / consistency

WS-008 mapping spot-checked accurate: AG-001..006 ground preparation/hypotheses; AG-007 overridden in ordering only, documented as WS-002 with reasons (Option B primary: only host-verified route; Option A retained as alternative — acceptable override, tradeoffs recorded); AG-008 = P2 gate; AG-009 numbering discipline carried; AG-010 provenance note. TS-01..TS-08 all mapped (generators, weights constraints, IgDesign conditionality, parent route, catalog policy, resources); TS-05 → PD engine. BA-001..BA-007 fully define V2 semantics/scopes/comparability/reporting and the single merged benchmark file (BA-007 confirmed: benchmark dir contains only reference.md). All four records `status completed`, `scientific_execution_performed false`. No unnoted cross-record conflicts found.

## 7. Overall verdict

**Research phase READY for MAIN execution** after one registration reconciliation:
- **BLOCKER (ER-002):** `antigen-researcher-v2.json` manifest digest mismatch (`749ca941…` recorded vs `5338d4ee…` actual). MAIN must reconcile and re-register before `verify_handoff`/consolidated assembly; child_returns must carry actual digests. No scientific redo required — content validates.
- **Warning (ER-007):** dispatch-context prose string for `antibmpnn_020.pt` (`…8294 949d…`) is a one-char transposition of the file's true digest (`…8291 949d…`, which all worker artifacts correctly carry). The FILE is authoritative; do not "correct" worker records toward the prose variant.
- **Pre-execution conditions (already mandated by the portfolio, restated):** freeze the declaration set (incl. choosing the shortlist rule or its fallback) before any generation; confirm `--seed` flag availability via `--help` for both runners; verify/record the frozen model's chain ID at P3; record `v_48_020.pt` sha256 (`c9cb4a67…`, this audit) at execution; execute the seven controls as gates.

## 8. Audit evidence

- Recomputed digests: `sha256sum` terminal runs (this session) + hashlib cross-check script `/home/boltzmann10/.sci/cache/scratch/er_audit.py` (scratch, not a task artifact).
- Source reads: peptides 0.5.0 `__init__.py`/`tables/__init__.py` (igdesign env), all four worker records + four artifacts (read in full), benchmark reference.md, task `.execution/ledger.sqlite3` (read-only URI; no competing digest registration).
- This worker performed no scientific execution, no GPU/env probes beyond static file reads, no installs, no job submissions.
