# Workflow Composition Plan — task_001_her2_trastuzumab_interaction_optimization

**Role:** antibody-workflow-scientist (subagent run sa-1-64419a68) for coordinator monoclonal-antibody-design (parent sa-0-46756490)
**Date:** 2026-11-19 · **Status: PLAN ONLY — nothing executed, no jobs submitted, no GPU runs.**
**Inputs built on (verified this session):** task file, benchmark reference, antigen dossier (task001-her2-trast-dossier-20261119, .md+.json+derived/), tool-assessment.md (+.json, 24 tools). Prepared-complex exemplar re-verified on disk: `research/sources/S1_complex_hl_a_seqres.pdb`, sha256 `9e54b25d680daa48749f87bf1cc4038a8a09d0dd3217387241aaa3d354bd98cd` (matches dossier).

---

## 0. Frozen design problem (from task + dossier)

- Derive paired VH/VL variants from trastuzumab (1N8Z chains B/A; VH 120 aa, VL 107 aa) improving predicted interaction vs HER2 ECD while retaining: reference binding region (domain-IV epitope), VH/VL pairing, intradomain disulfides (VH B22–B96, VL A23–A88), acceptable structural quality.
- Editable CDR mask (single declared namespace = **IMGT**, machine map to deposited numbering in `dossier/derived/cdr_summary.json`): VH deposited 26–33, 51–58, 97–109; VL deposited 27–32, 50–52, 89–97. Everything else protected (incl. Cys, W41/W118, F98 anchors, humanization residues Kabat VH 71/73/78/93/102, VL 55/66). No new Cys anywhere in CDRs. Antigen fixed context (never edited).
- Reference = unmodified trastuzumab VH/VL, scored through **every** node under identical conditions; benchmark REF15 REU (Ab-SELDON) = comparison control only, **numerically non-comparable** (no Rosetta/PyRosetta on host; no plugin REF15 job).
- Deliverable: `antibody_design_bundle` in `her2_results/` (designed_sequences.fasta, metrics.json, shortlist.csv, benchmark_comparison.csv, report.md).

## 0.1 Antigen-context decision (coordinator gate D0 — must be declared once before any scoring)

| Option | Construct | Preparation | Implication |
|---|---|---|---|
| **D0-a (recommended primary)** | Full deposited ECD: HER2 C 23–629, prepared exemplar sha `9e54b25d…` (H 1–120, L 1–107, A 1–581 sequential compaction; per-residue numbering + SEQRES + TER/END; gaps C102–110/303–305/361–364/581–590 left unresolved; no glycan modeling) | Reuse verified exemplar bytes; reversible deposited→prepared map already archived in dossier | Biologically complete 1:1:1 complex; matches task's "reference complex 1N8Z" scope |
| D0-b (sensitivity/secondary) | Reduced crop: deposited **C486–607** (subdomain IV, 122 aa) mirroring the Ab-SELDON input context | **Re-derive from `dossier/sources/1n8z_deposited.pdb` (sha ed934d36…)** with reversible residue map; prior-run crop files (dossier-cited sha 26e43537…/f4c49361…) were NOT found under the benchmark tree this session — regenerate rather than assume | Aligns context with published REF15 runs; smaller inputs for remote DDG jobs; a context-sensitivity check (reference + shortlist only) |

Rule: whichever is chosen applies to reference AND all candidates in that lane, identically (same crop, same unresolved gaps, same chain-ID conventions H/L/A).

## 0.2 Chain-ID and numbering conventions (all lanes)

- Prepared namespace: antibody heavy = **H** 1–120, light = **L** 1–107, antigen = **A** (sequential compaction of deposited C, map archived). Deposited→prepared = identity for H/L.
- Numbering schemes in play: deposited sequential (1N8Z) ⇄ IMGT (ANARCII, `derived/anarcii_vhvl_numbering.json`) ⇄ service-native (AntiBMPNN output namespace; **121-aa stub-strip pitfall**: assert exactly 120/107 outputs, else re-express mask in the platform's actual output namespace before verification) ⇄ DDG-service 1-based positions per chain.
- Every mask application asserts: lengths 120/107; framework byte-identical to reference outside mask; zero new Cys; disulfide Cys unchanged.
- ANARCII calls use the keyed-bulk shape (`numberer.number(<keyed map>, scheme=…)`, per task009 adapter S1) — plain-list calls return keyed mappings and produce "0 domains detected" failures.

---

## 1. Shared evaluation ladder (nodes S0–S2, S9 — used by all lanes)

| Node | Operation | Tool + version / env | Inputs → Outputs | Feeds bundle |
|---|---|---|---|---|
| **S0** | Freeze protocol: D0 choice, mask file (IMGT + deposited map), budgets, ranking rule (§4) | coordinator decision + this plan | plan snapshot → `run_manifest.json` | report.md provenance |
| **S1** | Prepare matched inputs: verify/reuse prepared complex (D0-a); derive crop + split antibody/antigen PDBs in same frame (D0-b, W3); reference VH/VL FASTA + sha | local scripts (biopython permitted); `dossier/sources/1n8z_deposited.pdb` sha `ed934d36…` | prepared PDB(s), crop + reversible maps, ref FASTA | metrics.json provenance |
| **S2** | **Reference control runs**: unmodified VH/VL through every scorer node the lanes use (same construct, same preparation, same call shape); recorded as REF rows | per-lane scorers | REF_* score rows | metrics.json (reference block), shortlist.csv (reference row), benchmark_comparison.csv (new-run columns) |
| **S9** | Global dedup + gates + ranking + bundle assembly (§4) | local scripts | all lane outputs → `her2_results/` bundle (5 files) | all |

**Memory safeguards (all GPU nodes, serialized — never two GPU lanes concurrently):** pre-run `nvidia-smi --query-gpu=memory.free --format=csv` gate (abort-and-poll if <4 GB free for AntiBMPNN, <8 GB for Protenix; RTX 3090 24 GB, occupancy varies); batch caps per node below; `torch.cuda.empty_cache()` after each batch and node; CPU-side tools capped at 8 workers / ~11 GB available RAM.

---

## 2. Workflow alternatives (3 distinct operation graphs)

### W1 (A-lane, PRIMARY) — Fixed-backbone CDR sequence redesign: local AntiBMPNN on the 1N8Z-fixed complex, Protenix-rebuilt complexes, Prodigy-first interface scoring

**Hypothesis:** interaction can improve by sequence-level CDR redesign on the experimentally determined paratope backbone (antigen-conditioned inverse folding), keeping framework, pairing and epitope pose fixed by construction.

| Node | Operation | Tool + version / env | Key parameters | Adapters / controls / safeguards | Fallback | Feeds |
|---|---|---|---|---|---|---|
| **W1.1** | GPU check + service launch + 1-sample smoke test on prepared complex | Local AntiBMPNN service (`/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn`), weights `antibmpnn_000–100.pt` (11 ckpts), adapter task009 v3 pattern; env `abmpnn_gpu` (torch 2.5.1+cu121) | 1 sample, CDR mask only | nvidia-smi ≥4 GB free; assert output lengths 120/107 (121-aa pitfall); keyed-bulk ANARCII call shape | If complex-upload classifier rejects ("detected 0 heavy/VHH"): the known Ig-fold trap on HER2 ECD — the local adapter marks only known antigen chain as fixed-context (S1 pattern); if still failing, design on antibody-only split + rebuild complex in W1.5 | readiness gate |
| **W1.2** | Generation: CDR-masked design, fixed framework + fixed HER2 context | same as W1.1 | ~300 raw paired designs; batch ≤32; sampling T typical 0.8–1.0 range declared at freeze | mask in deposited ns via `cdr_summary.json`; HER2 chain fixed; framework fixed | halve batch on OOM; reduce raw count | designed_sequences.fasta (raw) |
| **W1.3** | Sequence QC + numbering | ANARCII 2.0.5 (base) or 2.0.8 (`mlfold`) | renumber all outputs (keyed-bulk) | length/Cys/framework-byte asserts; mask-namespace re-verification after any stub-strip | reject violators (logged, not repaired) | metrics.json (per-candidate QC) |
| **W1.4** | Dedup + funnel selection | local script | exact (VH,VL) identity dedup; keep top ~96 by generator log-prob, stratified across CDRs | dedup vs reference and vs published Ab-SELDON endpoints (flag collisions as controls, not designs) | — | shortlist precursor |
| **W1.5** | Complex structure per candidate + reference (matched) | **Protenix 2.0.0** (`protenix_fresh`; weights unverified → gate) | 1 complex per inference; recycle count modest (declare at freeze); per-residue confidence retained | identical construct/prep for reference and all candidates (D0); nvidia-smi ≥8 GB; empty_cache per complex | fallback order: (a) plugin `Multimer_Structure_Prediction` (needs tool-bridge worker + live check), (b) IgFold 0.4.0 Fv-only + fixed-antigen superposition is NOT a complex predictor — only acceptable for Fv-quality triage, never for interface scoring; if neither (a) nor Protenix works, W1 scoring falls back to the W2 DDG scorer | metrics.json (structure block) |
| **W1.6** | Interface scoring + retention gates | **Prodigy service code** (local, distance-based, no weights) primary; GearBind (`gearbind` env, fair-esm 0.4.2) / DeepRank-AB 0.1.0 (`deeprank-ab`) conditional on weight verification | Prodigy ΔG (kcal/mol, lower=better predicted); contact overlap vs `derived/1n8z_analysis.json` epitope/paratope maps (≥90% of <5 Å set, 100% of <4 Å core) | interface-local vs global separation (§3); reference run in same batch | if GearBind/DeepRank weights unusable: Prodigy-only (declared) | metrics.json (scores), benchmark_comparison.csv |
| **W1.7** | Developability screens (conditional) | `antibody_properties` suite (Aggrescan3D, PolyXpert, pairing models; BioPhi via service-dir copy — `rl_biophi` import broken) | screens, not ranking evidence | CPU cap 8 workers | omit with explicit "unresolved" in report | metrics.json (developability), report.md |

### W2 (B-lane) — Paratope-targeted point-mutation ladder scored by Boltzmann Stability-Binding DDG on the experimental 1N8Z context

**Hypothesis:** small, rationally targeted mutation sets at documented paratope hotspots can improve the interaction while posing minimal structural risk; scoring uses a ΔΔG backbone that evaluates mutants on the experimental structure, i.e., a **different scoring backbone** from W1's re-predicted complexes and a different generation paradigm (targeted enumeration vs sampled inverse folding).

| Node | Operation | Tool + version / env | Key parameters | Adapters / controls / safeguards | Fallback | Feeds |
|---|---|---|---|---|---|---|
| **W2.0** | Live contract check (tool-bridge worker only) | Boltzmann plugin job **`stability-binding-ddg`** ("Stability-Binding DDG") per on-disk catalog: required `sequence`, `chain`, `mutations` (1-based), `num_mutations` (**string**); optional `pdb_path`; `experimentName` top-level | verify field semantics + mutation-count cap on live service | on-disk catalog extracts `tooling/sources/S3_boltzmann_catalog_extracts.json`; no submission in planning | if contract dead/different: W2 demoted, W1+W3 remain | readiness gate |
| **W2.1** | Mutation ladder construction | local script from dossier §4/§5 paratope-weighted set (VH B50/B52/B55–B59/B99–B105; VL A30–A32/A49–A53/A91–A94) | ~80 candidates, 1–3 point mutations each, within CDR mask only; positions/AA expressed in the service's 1-based per-chain ns; ligand-friendly substitutions prioritized at HER2 acidic contacts (D560/D570/D596/E598) | mask + no-new-Cys asserts; dedup vs reference | if service caps mutations below ladder width → restrict to ≤cap mutations per candidate | designed_sequences.fasta (W2 block) |
| **W2.2** | Matched ΔΔG scoring | Boltzmann `stability-binding-ddg` via plugin (tool-bridge worker; frozen execution contract from parent required before submission) | reference WT run + every mutant, identical `pdb_path` context (D0 choice; crop D0-b preferred for size if chosen), same call shape; ΔΔG = mutant − reference within-service | S2 reference control mandatory; record job IDs + receipts; never resubmit pending jobs | if a single submission fails without job ID: reconcile per assignment evidence rules before any retry | metrics.json (DDG block), benchmark_comparison.csv |
| **W2.3** | Gates + developability | shared logic (W1.7 tools) | as W1 | framework checks trivially satisfied (point mutants) | — | shortlist.csv |

### W3 (C-lane, CONDITIONAL) — CDR backbone regeneration (plugin `agcdr_diff`) + local AntiBMPNN sequence design, then the W1 evaluation ladder

**Hypothesis:** allowing CDR loop geometry to change (diffusion-regenerated backbones conditioned on the antigen) accesses sequence space a fixed backbone cannot, while the trastuzumab framework and epitope region are retained.

| Node | Operation | Tool + version / env | Key parameters | Adapters / controls / safeguards | Fallback | Feeds |
|---|---|---|---|---|---|---|
| **W3.0** | Live contract + upload check (tool-bridge worker) | plugin `agcdr_diff`: `antibody_pdb_path`, `antigen_pdb_path` (files, same coordinate frame), `num_samples`, `num_steps` | verify split-PDB frame identity | S1 split files derive from the same prepared complex | if dead: drop lane (W1+W2 intact) | readiness gate |
| **W3.1** | Backbone regeneration | plugin `agcdr_diff` | ~60 samples | framework RMSD void-output check mandatory (documented crash/404 modes; `epitope_abgen` exists as same-operation alternative with its own documented payload traps: `epitope_residues` as plain `["A:23",…]` strings, `max_tokens` 32–416 — NOT primary) | one documented retry with adjusted params; then drop lane | intermediate backbones |
| **W3.2** | Sequence design on regenerated backbones | local AntiBMPNN (W1.1 stack) | ~2 sequences per backbone → ~120 raw | mask re-expressed per-backbone ns; all W1.3 asserts | as W1 | designed_sequences.fasta (W3 block) |
| **W3.3** | Evaluation ladder | **same nodes W1.5 → W1.7** (referenced; identical parameters) | as W1 | as W1 (matched reference included) | as W1 | metrics.json |

**Distinctness check (why these are three workflows, not renames):** W1 = fixed-backbone sequence search, score on re-predicted complexes (interface-energy family); W2 = enumerated point ladder, score by ΔΔG on the experimental structure (mutation-energy family); W3 = backbone-variable search, W1 scoring. Generator family, structural degrees of freedom, and scoring backbone all differ pairwise.

---

## 3. Matched evaluation protocol (exact, all lanes)

1. **Construct/preparation identity:** reference and every candidate scored on the SAME D0 construct with the same preparation rules (per-residue numbering, SEQRES, TER/END; identical unresolved-gap set; no glycan modeling; no symmetry expansion — 1N8Z asymmetric unit is the biological unit). Any candidate whose evaluation used a different construct is excluded, not rescored silently.
2. **Reference control (S2):** WT runs through each scorer in the same batch/session as candidates; deltas = candidate − reference **within one scorer only**. No cross-scorer deltas.
3. **Interface/CDR-local vs global separation:**
   - *Interface-local:* Prodigy ΔG on the complex; epitope/paratope contact overlap vs deposited 5 Å maps (cutoff fixed at 5 Å, core at 4 Å per dossier §6.4); DDG ΔΔG (W2); CDR-local per-residue confidence (Protenix pLDDT/PAE restricted to CDR + epitope residues); interface clash count within 5 Å.
   - *Global:* whole-complex confidence, global geometry checks. Global measures are **gates** (thresholds), never ranking inputs.
4. **Units/direction recorded per score:** Prodigy ΔG kcal/mol (lower = more favorable prediction); DDG in service-reported units/direction (record as returned, label if direction undocumented); contact overlap fraction (higher = better retention).
5. **Benchmark comparability:** every `benchmark_comparison.csv` row: published Ab-SELDON REF15 REU vs new-run scorer → **decision = "non-comparable (different scoring protocol); qualitative control only"**. Published REU never enters new-run fields; published optimized sequences never returned as designs (flag exact reproductions as controls).

## 4. Ranking, dedup and gates (node S9)

Lexicographic gate order, then score:
1. **Constraint gates (hard):** paired VH/VL lengths 120/107; edits only inside declared mask; framework byte-identical outside mask; disulfide Cys retained; zero new Cys; antigen untouched.
2. **Retention gates:** ≥90% of <5 Å epitope-contact set preserved; 100% of <4 Å core; any material paratore change requires a written explanation (else excluded).
3. **Structural-quality gates (thresholds, from W1.5 outputs):** CDR-local confidence floor and interface clash ceiling — values frozen at S0 after the pilot's first real distributions are seen.
4. **Ranking within survivors:** primary = interface-score delta (candidate − reference) under the lane's matched scorer. Cross-lane numeric comparison ONLY where the scorer is literally identical (Prodigy across W1/W3). W2 DDG reported in its own column; no mixed-unit composite score, no forced single winner across scorers.
5. **Dedup rule:** exact (VH,VL) aa-pair identity → one representative; additionally cluster survivors at ≥95% pair identity, keep best-per-cluster by primary score, report cluster structure for diversity. Exclude sequences identical to published Ab-SELDON endpoints or reference from "newly generated".
6. Shortlist size: top 10–20 nonduplicate eligible pairs.

## 5. Discriminating bounded pilot (evidence cannot rank the lanes a priori)

Per lane: reference + **8 candidates** through the full ladder. Decision rules: lane proceeds to full budget if ≥50% of pilot candidates pass gates 1–2 AND its scorer returns finite, differentiated values for reference vs candidates; W1.5 fallback triggers if Protenix exceeds a frozen per-complex time ceiling or OOMs twice; W2 aborts to demotion if the live contract check (W2.0) contradicts the on-disk catalog. Pilot artifacts retained; pilot costs counted inside lane budgets.

## 6. Conditional priorities

1. **W1 first** (all-local generation; verified weights; no remote cost; direct fit to fixed-framework objective). 
2. **W2 second** (adds an independent scoring backbone on the experimental structure; cheap per candidate; blocked on live contract check + tool-bridge worker + parent-frozen execution contract for any submission).
3. **W3 third/conditional** (adds backbone diversity; blocked on plugin live checks; documented crash modes; drop-without-prejudice).

## 7. Readiness conditions before execution (per lane)

- **W1:** (a) W1.1 smoke test passes on the prepared complex (1 sample, 120/107 lengths); (b) Protenix weights verified in `protenix_fresh` (else fallback decision); (c) D0 declared; (d) mask file frozen; (e) GPU free-memory gate schedule accepted.
- **W2:** (a) W2.0 live contract confirmation incl. `num_mutations` semantics and any mutation-count cap; (b) parent freezes execution contract (`inputs`, `tool_arguments.boltzmann_submit` per job, `max_submissions`) — planning grants nothing; (c) D0 declared (crop preferred for payload size if chosen).
- **W3:** (a) W3.0 live checks; (b) split-PDB frame verification; else lane dropped.

## 8. Unresolved evidence (carried into report.md)

- REF15/REU not computable locally (no Rosetta/PyRosetta) and no plugin REF15 job → benchmark stays qualitative control (options: request PyRosetta authorization — outside current grant).
- Protenix, GearBind, DeepRank-AB weights unverified; IgFold first-run weight download needs network; developability suite weights unaudited; all author-reported metrics without HER2-matched validation → screens only.
- Reduced-crop files from the Ab-SELDON context not found this session — must be regenerated (S1) with reversible map if D0-b used.
- Specificity (ERBB1/3/4 panel) untested; single static structure context; computational improvement ≠ experimental affinity.

## 9. Bundle-field mapping summary

| Bundle field | Fed by |
|---|---|
| designed_sequences.fasta | W1.2/W1.4, W2.1, W3.2 (+ dedup at S9) |
| metrics.json | S1 provenance, S2 reference rows, W1.3/W1.5/W1.6/W1.7, W2.2, W3.3, hashes |
| shortlist.csv | S9 (gates + ranking §4) |
| benchmark_comparison.csv | S2 + W1.6/W2.2 outputs + §3.5 comparability decisions |
| report.md | all nodes' recorded rationales, failures, §8 unresolved list |

**Machine-readable graph with node IDs:** `plan.json` (same directory).
