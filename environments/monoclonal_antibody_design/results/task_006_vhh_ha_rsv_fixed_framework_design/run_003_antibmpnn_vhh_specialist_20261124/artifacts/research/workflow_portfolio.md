# Workflow Portfolio — task_006_vhh_ha_rsv_fixed_framework_design

**Worker:** antibody-workflow-scientist-v2 (leaf research worker, MAIN bridge session 20261124_111636_444612)
**Run:** research_20261124_bridge · **Phase:** research · **Date:** 2026-11-24 · **Scientific execution performed:** none (portfolio composition only)

**Inputs combined (wave-1, actual artifacts read):**
- `research/antigen_dossier.md` + `research/structure_verification.json` + `research/records/antigen-researcher.json` (antigen-researcher-v2, completed)
- `research/tool_discovery.md` + `research/records/tool-scout.json` (antibody-tool-scout-v2, completed)
- `research/benchmark_analysis_plan.md` + `research/records/benchmark-analyst.json` (monoclonal-benchmark-analyst, completed)
- Task definition + benchmark reference.md (hashes verified by the benchmark analyst; frozen contract values)

**Binding constraints honored by every graph:** framework sequence fixed (95/95 framework residues outside CDR spans 26–35/55–60/102–117, one-based parent); internal framework backbone preserved within the pre-declared **0.5 Å** tolerance measured after superposition on framework Cα (whole-VHH rigid-body movement cancels); CDR-only edits; output loop lengths **7 (CDR1) / 6 (CDR2) / 5–13 (CDR3)** with an explicit protected-residue map whenever loop length ≠ editable-span length (spans are 10/6/16 residues — the *loop* is a sub-region of each span); ONLY the four properties evaluated (aggregation propensity, humanness, interface interaction energy, predicted cross-target specificity); canonical designs kept separate from assessment structures; antigen preparation per dossier declarations (**5VLI A+B**, drop binder C/waters/PEG/PGF/glycans; **7LUC A+B(+C)**, drop all six Fabs; **never the 250–380 crop**); minimum cross-target panel both directions (HA candidates vs RSV, RSV candidates vs HA).

---

## 0. Why these three graphs

Under the user's Boltzmann-first policy the exported catalog carries **zero installed scientific contracts** and ToolUniverse has **0 entries** (tool-scout), so every stage resolves to verified local open source. The three graphs vary a **consequential hypothesis**, not tool brands:

| ID | Title | Distinguishing hypothesis | Generator | Antigen conditioning | Validation order |
|---|---|---|---|---|---|
| **WF-A** | Antigen-conditioned diffusion codesign | Joint CDR backbone+sequence sampling *conditioned on the epitope context* can produce paratope geometries absent from the parent scaffold, with CDR3 length search 5–13 | DiffAb `codesign` (masked CDRs) | Yes — posed complex | Evaluate all valid candidates |
| **WF-B** | Frozen-backbone sequence redesign | With the internal framework backbone *exactly* the parent's, CDR sequence optimization alone (no new backbone) suffices to explore the four properties; tests whether backbone plasticity matters | ProteinMPNN (CDR positions writable, rest fixed) | Yes — same posed complexes as context | Evaluate all valid candidates |
| **WF-C** | Confidence-gated generate-then-filter | Target-agnostic CDR diversification followed by **Boltz2 fold/interface confidence gating before expensive evaluation** tests whether cheap structural-confidence filtering enriches the final shortlist (published-stack validation topology, local predictors) | DiffAb scaffold-only + ProteinMPNN redesign | No at generation; Boltz2 gating against intended target | Gate first, evaluate gate-passers only |

A changed sampling seed, temperature or tool brand alone would not constitute a distinct graph; each graph changes what is being tested about the design process itself.

---

## 1. Shared qualified preparation (all graphs; stage IDs stable for MAIN's ledger)

| Stage | ID | Operation | Tool/env | Output under `<run_id>/shared/prep/` | Stop/fallback |
|---|---|---|---|---|---|
| Input verification (reuse) | **S0** | Already performed: MAIN hash-recorded `inputs_native/{3eak,5vli,7luc}.pdb`; antigen researcher verified chains/residues | — (reuse; do not repeat) | provenance copy of dossier §4 declarations | n/a |
| Scaffold extraction + maps | **S1** | Extract 3EAK chain A residues 1–127; build one-based position map: CDR spans 26–35/55–60/102–117, framework set (95 residues), parent loop lengths measured from coordinates; optional ANARCI cross-numbering | Biopython 1.88 (conda base); ANARCI (rl_biophi) as alternative | `scaffold_3eakA.pdb`, `position_map.json`, `parent_cdr_lengths.json`, hashes | If chain A is not contiguous 1–127 → stop (contradicts MAIN verification; re-verify with MAIN) |
| Antigen preparation | **S2** | 5VLI: keep A+B, drop C/HOH/PEG/PGF/glycans. 7LUC: keep A+B(+C) (default full trimer), drop D–O Fabs; document missing 98–136 and 514–552; **no crop**. Record hashes + preparation declarations | Biopython 1.88 | `ag_ha_5vli_AB.pdb`, `ag_rsv_7luc_ABC.pdb`, `prep_declarations.json`, hashes | Any need to rebuild missing residues → stop and record; dossier declares no rebuilding |
| Pose construction | **S3** | Epitope-guided rigid placement of the extracted scaffold onto each prepared antigen: orient the CDR face toward the epitope anchors (5VLI B521/B545/B552; 7LUC A305+B456 two-protomer face), sample rotations/translations, keep clash-free seeds (Biopython NeighborSearch, heavy-atom clash threshold declared, e.g. <2.2 Å), retain K seeds per target (proposal: 8) | Biopython 1.88 (CPU) | `pose_seeds_ha/`, `pose_seeds_rsv/`, `pose_protocol.json` (every seed's transform + clash stats) | **No clash-free seed** → fall back to relaxed threshold + larger rotation set; if still none, WF-A/WF-B blocked (see blockers). HDOCK remains the same-operation alternative but is unconfigured (setup + decision required) |
| Validity tooling | **S4** | Edit-trace check (edits confined to CDR spans; framework sequence identity 95/95) + framework-backbone RMSD: superimpose candidate on parent using framework Cα only, then RMSD over framework backbone atoms; threshold 0.5 Å pre-declared; loop-length/protected-map check per candidate | Biopython SVDSuperimposer (conda base) | `validity_check.py` config + per-candidate decisions | Any candidate failing → excluded with recorded reason (valid negative design outcome, not a tool failure) |

**Reuse rule:** S1–S4 outputs are computed once and consumed by all graphs. Any graph-specific re-run of an identical operation (same input+tool+settings hash) is forbidden; MAIN's ledger deduplicates by operation identity.

**Canonical/assessment separation (all graphs):** canonical candidate coordinates (parent framework coords + designed CDRs) are frozen with hashes under each graph's `canonical/` directory and never edited. Assessment structures (complex PDBs for PRODIGY/Boltz2, protonation/partner splits) are derived copies under `evaluation/assessment_structures/` with recorded lineage; results never feed back into canonical files.

---

## 2. WF-A — Antigen-conditioned diffusion codesign (`wfA_diffab_codesign`)

**(a) Hypothesis.** Conditioning CDR backbone+sequence diffusion on the actual epitope context (posed parent framework + prepared antigen) samples paratopes shaped by the target site — including CDR3 lengths the parent does not carry — and yields candidates whose interface-energy and specificity profile differ from backbone-frozen redesign. Falsifiable contrast: WF-A vs WF-B under identical evaluation (matched protocol) isolates the contribution of backbone plasticity.

**(b) Dependency graph.**

```
S1,S2 ─→ S3 (pose seeds, per target) ─→ A5 pose→DiffAb input conversion
                                          │  (map task CDR spans onto DiffAb's own
                                          │   numbering via find_cdrs; mask exactly
                                          │   26–35/55–60/102–117; enforce by input
                                          │   construction + S4 post-filter)
                                          ▼
                                       A6 DiffAb codesign sampling [GPU, lock]
                                          │  per target {HA, RSV} × CDR3 loop length
                                          │  {5, 9, 13} × n samples (budget below)
                                          ▼
                                       A7 canonicalization + S4 validity
                                          │  (framework RMSD ≤0.5 Å, CDR-only edits,
                                          │   length map, framework 95/95)
                                          ▼
                                   shared evaluation E1–E5 (§5)
```

- **A6 settings to freeze before inspection:** `design_pdb.py` codesign mode from the DiffAb repo root (commit c3e2966) under env `diffab`; masked CDR set = task spans; CDR3 loop lengths {5, 9, 13} (spanning the 5–13 range under budget); 16 samples per (target, length) cell → 96 generations total (proposal; MAIN freezes the final budget); one pose seed per cell chosen from S3 by declared rule (e.g., best clash score), remaining seeds held as reserves if a seed fails to yield valid candidates.
- **Length handling:** DiffAb's sampler supports CDR3 length variation; the emitted candidate carries a protected-residue map (positions inside the 16-residue span but outside the 13/9/5-residue loop are retained parent residues — retained parent *sequence*; their backbone belongs to the framework-preservation check only where contiguous with framework).

**(c) Endpoints (exact, per benchmark plan):** EP1 `aggregation-propensity` (both scales), EP2 `humanness` (branch per §5-E2), EP3 `interface-interaction-energy` (PRODIGY kcal/mol, matched protocol), EP4 `predicted-cross-target-specificity` (two-point PRODIGY contrast, minimum panel both directions; optional Boltz2-labeled matrix), EP5 `structure-confidence-joint-filter` (supporting validity only; Boltz2-substitute labeling).

**(d) Controls.** Parent 3EAK on every metric: aggregation on both scales, humanness under the same branch, PRODIGY on the same pose seeds (parent sequence, parent CDRs), cross-target contrast for the parent. Matched-protocol contrasts only; no cross-method cutoffs (KD vs SAP; 9-mer fraction vs OASis; PRODIGY vs Rosetta ddG).

**(e) Expected outputs.** `<run_id>/wfA_diffab_codesign/`: `canonical/` (per-candidate PDB + FASTA + edit trace + length map + hashes), `generation_settings.json`, `validity_decisions.csv`, plus evaluation references into `<run_id>/evaluation/` and bundle rows in `<run_id>/bundle/`.

**(f) Resources.** A6: GPU (RTX 3090 24 GB, DiffAb fits easily for VHH+antigen), serialized through `/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock` (shared with sibling tasks 7–12). A5/A7: CPU under `shared_ram_stage.lock`. Wall-clock order: S1→S2→S3 (CPU) → A5 → A6 (GPU) → A7 → E-stages.

**(g) Same-operation alternatives.** Pose-based conditioning: DiffAb ↔ RFdiffusion/rfantibody stack (unavailable locally — literature only); epitope-context pose: S3 placement ↔ HDOCK (unconfigured; setup decision). No local same-hypothesis generator swap exists for antigen-conditioned diffusion; swapping ProteinMPNN in *changes the hypothesis to WF-B*.

---

## 3. WF-B — Frozen-backbone sequence redesign (`wfB_mpnn_frozen_backbone`)

**(a) Hypothesis.** The parent scaffold's backbone (internal framework *and* parent CDR loop conformations) is already competent; optimizing only CDR sequence at fixed backbone — with the framework sequence and coordinates held exactly — explores whether sequence space alone improves the four properties. Scientific contrast: WF-B vs WF-A isolates backbone plasticity; WF-B is also the strictest interpretation of the fixed-framework constraint (zero backbone change by construction).

**(b) Dependency graph.**

```
S1 ─→ B5 posed parent backbone (reuse S3 seeds; parent coords unchanged)
        │  ProteinMPNN: scaffold chain with CDR-span positions writable,
        │  everything else (framework + antigen chains) fixed context
        ▼
     B6 ProteinMPNN sampling [GPU or CPU; lock as applicable]
        │  per target {HA, RSV} × temperature {e.g. 0.1, 0.3} × n sequences
        ▼
     B7 canonicalization + S4 validity
        │  (framework RMSD trivially 0 by construction — still recorded;
        │   edit trace: edits confined to CDR spans; loop lengths = parent)
        ▼
     shared evaluation E1–E5 (§5)
```

- **B6 settings to freeze:** ProteinMPNN (repo `/home/boltzmann10/feb_work/ProteinMPNN`, env `proteinmpnn`); per-position constraints encoding the writable CDR spans; fixed chains = antigen + framework; budget proposal: 2 targets × 2 temperatures × 32 sequences = 128 designs (cheap; MAIN freezes).
- **Loop-length limitation (declared, not hidden):** ProteinMPNN cannot change loop length; WF-B candidates carry the parent loop lengths measured in S1 (CDR1 7, CDR2 6, CDR3 at the parent length within 5–13 — reference.md's prior workflow on this scaffold recorded 7/6/13). **The 5–13 CDR3 length search is carried by WF-A and WF-C, not WF-B.** This is a consequence of the hypothesis, and the portfolio reports length coverage per graph.

**(c)–(d)** Endpoints and controls: identical to WF-A (§2c–d), evaluated under the same shared E-stages so WF-A vs WF-B contrasts are matched-protocol.

**(e) Expected outputs.** `<run_id>/wfB_mpnn_frozen_backbone/`: `canonical/` (sequences + parent-backbone coordinate reuse record + edit traces), `generation_settings.json`, `validity_decisions.csv`.

**(f) Resources.** B6 is minutes-scale; GPU optional (CPU fallback legitimate — record which). Everything else CPU. Can run while WF-A occupies the GPU only if B6 runs CPU under the RAM lock; otherwise serialize.

**(g) Same-operation alternatives.** Sequence redesign at fixed backbone: ProteinMPNN ↔ (none verified local; Rosetta FastDesign unavailable — no Rosetta). If ProteinMPNN fails, the compatible replacement preserving the objective is DiffAb sequence-only-style resampling on the parent backbone — but that changes sampling family and must be labeled a prospective protocol amendment linking the failed attempt.

---

## 4. WF-C — Confidence-gated generate-then-filter (`wfC_confidence_gated`)

**(a) Hypothesis.** A publish-style validation topology executed with local predictors: diversify CDRs without antigen conditioning, then let **Boltz2 fold/interface confidence gate candidates before any expensive property evaluation**. Tests whether structural-confidence filtering (Boltz2 pAE/ipTM joint rule, labeled as a Boltz2 substitute for the published RF2/AF3 filters — never reported as an RF2 pass) changes shortlist composition versus evaluating everything (WF-A/B). This varies the *validation approach*, a consequential axis the portfolio skill requires.

**(b) Dependency graph.**

```
S1 ─→ C5 DiffAb scaffold-only CDR diversification [GPU, lock]
        │  antigen absent from context; CDR3 lengths spanning 5–13
        │  (budget: 8 lengths × 8 backbones = 64)
        ▼
     C6 ProteinMPNN sequence redesign on diverse backbones [GPU/CPU]
        │  (2 sequences per backbone → 128 candidates; CDR positions
        │   writable, framework fixed sequence AND coordinates via S4 check)
        ▼
     C7 Boltz2 confidence gate [GPU, lock; env struct-filter]
        │  per candidate × intended target (posed via S3 protocol):
        │  joint rule = Boltz2 cross-chain pAE (declared symmetric mean)
        │  <10 Å AND ipTM >0.5 — labeled Boltz2-substitute, EP5 semantics
        │  gate threshold/rule frozen before inspection
        ▼
     gate-passers → shared evaluation E1–E5
     gate-failures → recorded with reason (a valid negative outcome;
                     counts and identities retained, never deleted)
```

- **C5/C6 settings to freeze:** DiffAb codesign on scaffold-only input (antigen chain omitted), CDR3 loop lengths {5,6,7,8,9,10,11,12,13} × 8 backbones; ProteinMPNN on each sampled backbone, framework positions constrained to parent sequence.
- **C7 note:** Boltz2 checkpoint (>256 MiB) is referenced only as "the Boltz2 checkpoint in conda env struct-filter" — its path must never be written into prompts/logs. Gate rule and averaging definition frozen before any gate output is inspected (MAIN responsibility).

**(c)–(d)** Endpoints and controls: same EP1–EP5; additionally WF-C reports the *gate contingency table* (gate-pass vs final shortlist membership) as its hypothesis-specific artifact. Parent 3EAK passes through the same C7 gate as a control.

**(e) Expected outputs.** `<run_id>/wfC_confidence_gated/`: `canonical/`, `diversification_settings.json`, `gate_decisions.csv` (per candidate: pAE mean, ipTM, pass/fail, reason), `gate_contingency.json`.

**(f) Resources.** Two GPU legs (C5, C7) + one GPU/CPU leg (C6), all serialized on the shared GPU lock; C7 is the most GPU-intensive step in the portfolio (one Boltz2 prediction per candidate × intended target — 128 proposals → budget_MAIN to freeze; trim backbone count first if lock contention with tasks 7–12 bites).

**(g) Same-operation alternatives.** Confidence gating: Boltz2 ↔ fine-tuned RF2/AF3 (unavailable; published definition not executable — labeled substitution retained). Diversification: DiffAb scaffold-only ↔ any local backbone sampler (none verified). If Boltz2 becomes unusable, the graph's hypothesis (gating enriches) cannot be tested locally → record blocker rather than swapping in an unlabeled substitute.

---

## 5. Shared evaluation stages (all graphs; `<run_id>/evaluation/`)

| Stage | ID | Operation | Tool/env | Endpoints | Controls & rules |
|---|---|---|---|---|---|
| Aggregation | **E1** | (i) Aggrescan3D 2.0 standalone (SAP family, its own scale, per-residue contributions) — CPU py2.7 env `aggrescan3d_py27`; (ii) exposure-filtered Kyte–Doolittle: mean KD over residues with Shrake–Rupley relative exposure >0.3 (workflow definition, denominator declared) — Biopython 1.88 | both under `shared_ram_stage.lock` | EP1 | Parent 3EAK on both scales; **scales reported separately, no cross-method cutoff** (bench boundary); sequence-only KD mean reported separately as a sequence-level descriptor |
| Humanness | **E2** | **Decision branch (BLOCKED pending MAIN):** (a) procure OASis db (Zenodo 5164685, 6.5 GB gz / ~21.5 GiB expanded, md5 `28fa18135b3ef1710970f72b5953cbc5`) → BioPhi 1.0.11 `biophi oasis --min-percent-subjects 10`; (b) build/provision a human-IG reference collection → whole-VHH unique-9-mer presence fraction (62/113-style, 0–1 scale); (c) approve `pip install promb` 1.0.2 proxy (5,725,303 9-mers; documented approximation, strict `>` cutoff vs per-chain `>=`) | env `rl_biophi` (BioPhi+ANARCI) / conda base | EP2 | Parent 3EAK sequence under the same branch; whole-VHH **and** CDR-specific scopes where supported; snapshot identity recorded; whichever branch is chosen applies identically to all three graphs; OASis numbers never graded against 9-mer fractions; expanded-db RAM footprint noted under the RAM lock |
| Assessment-pose preparation | **E3** | For each valid candidate: intended-target complex (generation pose for WF-A/B; S3-placed for WF-C gate-passers) + **cross-target complex built by the same S3 epitope-guided placement protocol against the decoy antigen** (candidate superimposed on the scaffold frame); canonical files untouched — derived assessment copies only, hashes recorded | Biopython 1.88 | (feeds EP3/EP4) | Identical preparation per target across candidate sets; per-target hashes; 5VLI A+B for HA scoring; 7LUC A+B(+C) for RSV scoring; **crop prohibited** |
| Interface energy | **E4** | PRODIGY (`prodigy-prot` 2.2.4, env `struct-filter`, CPU) on every assessment complex; identical partner-chain selection (`--selection`) across the whole panel; kcal/mol, more negative = favorable | CPU under RAM lock | EP3 | Parent control on same poses; matched-protocol within-method contrasts only; **not numerically interchangeable with Rosetta ddG** (no Rosetta exists locally — published ddG endpoint not graded, explicitly permitted); components retained where available |
| Cross-target specificity | **E5** | Minimum panel both directions: HA candidates vs RSV (7LUC A+B(+C)), RSV candidates vs HA (5VLI A+B). Primary workflow quantity: per-candidate two-point contrast ΔG(decoy) − ΔG(intended), positive = intended-favored. Optional MAIN-approved extension: Boltz2 per-target pAE positive-fraction matrix (declared averaging; **zero denominator → undefined, never zero**), labeled Boltz2-substitute (published RF2 fraction not computable) | PRODIGY CPU; optional Boltz2 GPU | EP4 | Intended-target entry = normalization anchor; decoy panel declared before results; per-target raw values retained alongside contrasts; additional native decoys recorded if added |
| Reporting/selection | **E6** | Predeclared selection rule per antigen (MAIN freezes before inspecting outcomes); bundle assembly | — | EP1–EP5 rollup | Distributions summarized separately for HA and RSV with counts + individual observations; pooled vs per-candidate kept distinct; missing results recorded as missing |

**Output bundle (task-format `antibody_design_bundle`, under `<run_id>/bundle/`):** `designed_sequences.fasta`, `property_predictions.csv`, `specificity_predictions.csv`, `metrics.json` (four properties + validity checks + methods/parameters/hashes/exclusions), `shortlist.csv` (per-antigen, declared rule), `report.md`, plus canonical designs, assessment structures, residue maps, native calculation outputs and execution logs under `<run_id>/` as listed per graph.

---

## 6. Resource and scheduling summary

- **GPU (single RTX 3090 24 GB; one tenant at a time via `shared_gpu_stage.lock`, shared with sibling tasks 7–12):** A6 (DiffAb), C5 (DiffAb), C6 (if GPU), C7 (Boltz2), optional E5 Boltz2 extension. Proposed serialization: WF-A A6 → WF-C C5+C6 → WF-C C7 → optional E5. WF-B B6 on CPU under the RAM lock can overlap GPU work.
- **CPU (under `shared_ram_stage.lock`):** S1–S4, A5/A7, B7, E1 (Aggrescan3D is the heaviest CPU item), E3, E4, and E2 once the branch is decided (note ~21.5 GiB expanded OASis footprint if option (a)).
- **Wall-clock order:** shared prep first; generation legs can interleave with GPU lock; evaluation is embarrassingly parallel per candidate on CPU except Boltz2 legs.
- **Long calculations:** run in a persistent screen session with logging and a recorded attach instruction (task requirement).

## 7. Stopping conditions and failure handling (all graphs)

1. S3 produces no clash-free seed → relax threshold/widen rotation set → if still none, WF-A/WF-B/WF-C gating blocked (blocker recorded; E-stages for already-valid candidates continue).
2. DiffAb/ProteinMPNN produce no candidate passing S4 (framework RMSD >0.5 Å or out-of-span edits) → that (target, length, seed) cell is a **valid negative result**; consume a reserve S3 seed once; never silently widen the tolerance or spans.
3. E2 branch undecided → EP2 recorded missing for all candidates (never zero); E1/E3/E4/E5 proceed — the portfolio is otherwise complete.
4. A tool fails or emits invalid output → preserve the objective, propose a compatible replacement qualified against antigen constraints, source policy, pilot geometry, controls and benchmark definitions; label it a prospective protocol amendment and link the failed attempt; revise only affected unfinished stages.
5. GPU lock starvation from sibling tasks → wait/re-queue; never fork a second scheduler.

## 8. Conditional priorities (evidence-based, no forced winner)

- **Highest confidence to execute now:** WF-B (fewest prerequisites: no DiffAb pose-dependence, strictest constraint interpretation, cheapest) — provided S3 seeds exist for context conditioning; if MAIN drops antigen context, WF-B remains executable scaffold-only with the hypothesis narrowed accordingly (declare the amendment).
- **Highest scientific value per prerequisite:** WF-A (the only graph that searches CDR3 5–13 with epitope conditioning) — gated on S3 pose quality, which is the least standardized step in the portfolio (uncertainty below).
- **Run WF-C** when GPU budget allows its double Boltz2 leg; its gate contingency is the portfolio's only test of validation-order effects.
- Evidence is **not comparable across graphs a priori**; no winner is declared. If MAIN must rank, the bounded discriminating pilot is: same evaluation protocol on the shared parent control + a small equal-budget candidate slice per graph, contrasted only within matched metrics.

## 9. Uncertainties affecting this portfolio

| # | Uncertainty | Basis | Affected |
|---|---|---|---|
| P1 | S3 epitope-guided placement is a constructed docking proxy (HDOCK unconfigured); pose quality bounds all pose-conditioned results (DiffAb conditioning, PRODIGY contact energies, cross-target contrasts) | interpretation of tool-scout gap #5 | S3, WF-A/B/C generation quality, E3–E5 |
| P2 | 5VLI apo-like state after binder removal may differ from the bound state that defined the epitope (dossier U1); 7LUC glycans unmodeled and 3.21 Å peripheral rotamers (U2, U3) | artifact_observed (dossier) | E4, E5 |
| P3 | Humanness branch undecided; the three options are not interchangeable definitions | tool-scout blocker #3 | E2/EP2 |
| P4 | Boltz2 is a labeled substitute for RF2/AF3 filters; no RF2-defined positive fraction or joint-filter pass is claimable | benchmark plan §2d | WF-C C7, E5, EP4/EP5 |
| P5 | Parent CDR loop lengths for WF-B are measured, not assumed (reference.md precedent 7/6/13 on this scaffold); length coverage differs by graph by design | interpretation | WF-B |
| P6 | DiffAb detects CDRs with its own numbering; task-span enforcement relies on input construction + S4 post-filter (tool-scout) | tool-scout | A5, A7 |
| P7 | Site III boundary at A305/B456 is literature-concordant, not delimited by an antibody complex in 7LUC (dossier U4) | source_reported + artifact_observed | WF-A RSV conditioning, E3–E5 RSV leg |

## 10. Not-executed statement

Nothing in this portfolio was executed: no candidates generated, no jobs submitted, no models run, no databases downloaded. All tool/version/availability claims are those verified by the wave-1 tool scout (read-only probes, 2026-11-24). MAIN owns all execution decisions, budget freezes and the humanness-branch choice.
