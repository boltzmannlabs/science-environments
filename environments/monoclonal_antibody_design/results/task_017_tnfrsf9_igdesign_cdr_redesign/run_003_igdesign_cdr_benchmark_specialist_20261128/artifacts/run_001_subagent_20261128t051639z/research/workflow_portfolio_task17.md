# Task 017 — workflow portfolio (research only; MAIN executes)

Owner: antibody-workflow-scientist-v2. Scope: combine three sibling leaf returns into distinct,
feasible workflow graphs for BOTH declared edit scopes. No model execution, no job submission,
no uploads, no install, no profile/provider/permission change. All generation/scoring below is
MAIN-owned.

Child findings carried unchanged by ID (parent assembles full records):
- antigen-researcher-v2 (sa-0-cf16376f, BLOCKED): ANTIGEN-IDENTITY-001, ANTIGEN-CHAIN-002,
  ANTIGEN-CONSTRUCT-003, ANTIGEN-REFERENCE-004, ANTIGEN-NUMBERING-005, ANTIGEN-PARATOPE-006,
  ANTIGEN-PROTECTED-007, ANTIGEN-AFFINITY-008, ANTIGEN-INACCESSIBLE-009.
- antibody-tool-scout-v2 (sa-1-7827cfde, COMPLETED): SCOUT-grants-resolution,
  SCOUT-benchmark-rows-confirmed, SCOUT-design-igdesign-platform, SCOUT-design-antibmpnn,
  SCOUT-design-cdr-generator, SCOUT-design-conformation-and-broad, SCOUT-eval-sequence-validity,
  SCOUT-eval-aar-gap, SCOUT-eval-scrmsd-predictor-gap, SCOUT-eval-comparability,
  SCOUT-eval-ranking, SCOUT-local-igdesign-generality, SCOUT-memory-resource-risk,
  SCOUT-input-read-denial.
- monoclonal-benchmark-analyst (sa-2-e4702397, COMPLETED): BENCH-001 … BENCH-011.

## 0. Shared qualified preparation (common to every graph)

| Stage | Concrete MAIN action | Input / tool | Output | Gate |
|---|---|---|---|---|
| S0 | Verify frozen inputs by hash; declare canonical complex | 6MI2.cif (sha256 d679ef4f…5eea9), Q07011.json (aa4e9bed…aa9), Utomilumab-TNFRSF9.csv (5b805d1e…5619c); task md (e4d776bb…6994c) | verified-input record | G1 |
| S1 | Resolve chain map from CIF entity_poly: entity1 VH = A,D; entity2 lambda VL = B,E; entity3 antigen = F,C. Canonical complex = **A(VH)+B(VL)+C(antigen)**. D/E are extra Fab copies, F extra antigen; contest prose "C plus D/E/F copies". Never mix ASU copies. | CIF + ANTIGEN-CHAIN-002 (blocking) | single 6MI2_A_B_C complex PDB/ZIP (+ optional second D/E/F kept separate) | G1 |
| S2 | Confirm VH/VL exact sequences and CSV HCDR motifs; number with Antibody_Numbering (AbNumber, IMGT) → HCDR1 26-38, HCDR2 50-65, HCDR3 104-117 (C104 anchor). Build **IMGT→6MI2 auth PDB position map for VH chain A**. | ANTIGEN-REFERENCE-004/005; SCOUT-eval-sequence-validity; SCOUT-design-antibmpnn (map required) | numbering map file; verified CDR boundaries | G1 |
| S3 | Construct protected set: all VH framework outside IMGT HCDR1/2/3; conserved Cys23, Cys104, Trp41; VH/VL interface; entire lambda VL; loop lengths fixed. Mark as **prospective, unverified** — no pinned mask supplied and input_pins.json read denied. | ANTIGEN-PROTECTED-007, ANTIGEN-INACCESSIBLE-009 | protected-residue list + uncertainty note | G0/G1 |
| S4 | Freeze all evaluation/control settings before any generation (checklist §5). | BENCH-002/007/010 | frozen settings record | G0 |

## 1. HCDR3-only scope — two defensible, genuinely distinct graphs

**Graph A — HCDR3-only / joint structural, fixed-backbone, antigen-conditioned (primary).**
Scientific question: can an antigen-conditioned fixed-backbone sequence redesign recover/improve HCDR3
while leaving framework and VL untouched?
Inputs: canonical 6MI2 A+B+C complex PDB/ZIP; reference VH sequence; IMGT→PDB map; protected set.
Tools/steps: AntiBMPNN (deferred, protein-target-aware-antibody) with
`input_path`=complex PDB/ZIP, `chains_to_design=['H']`,
`residue_positions_to_design`=PDB positions of IMGT HCDR3 (104-117) only,
`generation_count`=MAIN-declared budget. Fixed backbone; antigen present → conditioning; VL and
non-HCDR3 VH not edited by construction.
Ordering: S0→S1→S2→S3→S4 → G0 → AntiBMPNN → E1→E2→E3→E4→E5.
Decision gates: G0 freeze; G1 prep/numbering; G2 generation QC; G3 validity; G4 matched scoring;
G5 frozen ranking; G6 independent review.
Outputs: designed_sequences.fasta, per-candidate records, AAR/scRMSD tables, shortlist, report.
Limitation: AntiBMPNN has **no seed field** — declare "seed not controllable" and record count.

**Graph B — HCDR3-only / sequence-only generative control (discriminating pilot).**
Scientific question: does removing structure/antigen conditioning change native recovery and
structural plausibility? Distinct method family and hypothesis vs Graph A — not a seed variant.
Inputs: reference VH sequence (csv, file_format=csv), HCDR3 length from reference.
Tools/steps: CDR_Generator (deferred, protein-antibody-generation) with `sequence`/`file_format=csv`,
`cdr_reg='HCDR3'`, `mode='H'`, `scheme='chothia'`, `n_samples`=MAIN-declared small pilot budget.
Adapter: reconcile Chothia HCDR3 with required IMGT HCDR3 (104-117) via S2 numbering; verify every
accepted edit lies in IMGT HCDR3; verify length retained.
Ordering: S0→S2→S3→S4 → G0 → CDR_Generator → IMGT adapter/validity → (downstream structure
prediction for scRMSD) → E1→E2→E3→E4→E5.
Decision gates: same chain plus G2 adapter check (off-IMGT edits rejected).
Outputs: same bundle; flagged "sequence-only, no antigen conditioning".
Limitation: no structure/backbone preservation guarantee; downstream folding must use the same
matched pipeline as Graph A for any scRMSD comparison.

*Why exactly two for this scope:* AntiBMPNN (structure-conditioned, fixed-backbone, maskable) and
CDR_Generator (sequence-only, single-CDR) are the only MAIN-visible generators that can be
constrained to HCDR3 alone. IgDesign platform exposes only pdb_path (no scope/mask), and broad
generators lack per-CDR mask control — they cannot honestly honor HCDR3-only.

## 2. HCDR123 scope — two defensible, genuinely distinct graphs

**Graph C — HCDR123 / joint fixed-backbone antigen-conditioned redesign (primary).**
Scientific question: jointly redesign all three antigen-contacting heavy CDRs (ANTIGEN-PARATOPE-006:
HCDR1/2/3 all contribute; VL also contacts antigen).
Inputs: canonical complex; IMGT→PDB map; protected set.
Tools/steps: AntiBMPNN with `chains_to_design=['H']` and
`residue_positions_to_design` = union of PDB positions for IMGT HCDR1 (26-38), HCDR2 (50-65),
HCDR3 (104-117); `generation_count`=MAIN-declared budget; antigen retained → conditioning;
fixed backbone; framework/VL untouched.
Ordering/gates/outputs: as Graph A, with union-mask check at G2.
Rationale: only generator that jointly covers all three CDRs with fixed backbone + antigen
conditioning + restricted edits.

**Graph D — HCDR123 / staged independent per-CDR sampling + recombination (discriminating pilot).**
Scientific question: does independent per-CDR sampling (combinatorial exploration) differ from joint
conditioned redesign? Distinct sampling strategy and hypothesis vs Graph C; distinct method family
(sequence-only) as in Graph B but applied as a three-stage recombination.
Tools/steps: CDR_Generator run three times (`cdr_reg`=HCDR1, then HCDR2, then HCDR3, `mode='H'`,
`scheme='chothia'`, `n_samples`=MAIN-declared bounded pilot budget each) → Chothia→IMGT adapter →
assemble combined VH with all three edited CDRs → structural evaluation under matched pipeline;
optional prospective amendment: AntiBMPNN fixed-backbone refinement over the union mask of the
assembled variant (label as amendment; do not merge with Graph C's criteria).
Ordering: S0→S2→S3→S4 → G0 → three CDR_Generator stages → adapter + recombination → E1→E2→E3→E4→E5.
Decision gates: G2 per-CDR on-mask check, length check, recombination integrity check.
Limitation: no joint conditioning during generation; combined variants may be structurally
implausible — validity/scoring gates decide, not assumption.

*Why exactly two for this scope:* AntiBMPNN is the sole joint-mask conditioned generator;
CDR_Generator is the sole per-CDR generator and must be staged because it has no joint HCDR123 mode.
agcdr_diff generates CDR backbone conformations (conflicts with fixed-backbone objective unless
declared amendment); rfdiffusion_proteinmpnn/ppiflowantibody/boltzgen lack per-CDR mask/native-
recovery control; epitope_abgen prepared-feature mode is execution_blocked. These are not primary.

## 3. Held / disqualified branches (record, do not silently delete)
- IgDesign **platform job** (`igdesign`, payload experimentData): exposes only `pdb_path` — no scope,
  seed, sample, conditioning, protected-residue control. **Disqualified** for scope-restricted runs.
- IgDesign **local CLI**: TRUNCATED transport claim; generality to TNFRSF9 undocumented (only
  ACVR2B-exclusion known); 11GB LMDesign ckpt on RTX 3090 24GB vs tested A100/H100/Mi300x class;
  ~15GiB system RAM shared, 2GiB reserve → real OOM risk. **HOLD**: admissible only if MAIN verifies
  read grant, resource_policy.json limits (measured compute <90%, adequate VRAM/RAM, reserve kept),
  and verifies default scope + VL preservation. Never as a replacement for A/C by default.
- Broad generators (rfdiffusion_proteinmpnn, ppiflowantibody, boltzgen, epitope_abgen, agcdr_diff):
  held as complementary/amendment only; not primary graphs.

## 4. Shared matched evaluation (all graphs)
- E1 sequence validity: diff vs reference; reject off-mask edits; assert VL and protected VH
  unchanged; loop lengths retained (local check — no tool certifies).
- E2 per-CDR AAR: local derivation; AAR=matching editable positions/editable positions per HCDR1/2/3
  plus length-weighted HCDR123; **1-shot and best-of-100 SEPARATELY**; mean/max/n/n_full_recovery;
  never pool or present per-CDR maxima as one molecule.
- E3 scRMSD: ZERO tools reproduce released ABB2/ABB3/ABB3-LM/ESMFold rows. Available
  Protein_Structure_Prediction (monomer)/Multimer_Structure_Prediction/Boltz2/tm_align (first chain
  only)/ipsae-protein use different scoring, atoms and predictors → **INCOMPARABLE**. Keep released
  rows as source-reported positive controls, context only; any local recomputation is a prospective
  protocol amendment requiring a NEW matched reference control + review; preserve predictor
  disagreement, no predictor shopping, no averaging into affinity. DockQ unavailable.
- E4 ranking: frozen prospective rule applied to matched values; oracle separate; no affinity claim.
- E5 bundle tnfrsf9_results/{designed_sequences.fasta, shortlist.csv, metrics.json,
  benchmark_comparison.csv, report.md}; benchmark_comparison.csv columns per BENCH-009; metrics.json
  fields per BENCH-010; separate computed/measured/source-reported/unavailable/not-applicable.

## 5. Exact pre-execution freeze checklist (MAIN records BEFORE generation and reference scoring)
1. Declared scope per graph: HCDR3-only OR HCDR123.
2. IMGT boundaries: HCDR1 26-38, HCDR2 50-65, HCDR3 104-117 (C104 anchor); confirmed via
   Antibody_Numbering; Chothia→IMGT adapter recorded for CDR_Generator branches.
3. Protected set: explicit residue list (all non-CDR VH framework, Cys23, Cys104, Trp41, VH/VL
   interface, entire lambda VL); loop lengths; marked prospective/unverified (input_pins denied).
4. Chain map/construct: A=VH, B=lambda VL, C=antigen (one canonical complex); antigen Q07011 25-162
   + TEV ENLYFQG 163-169; 6MI2.cif hash verified; no mixing of ASU copies.
5. Seeds: exact integer seeds per generator/candidate; AntiBMPNN "no seed field" declared explicitly.
6. Budgets: exact generation_count/n_samples per graph; 1-shot and best-of-100 separate; n,
   mean/max/n_full_recovery recorded; no invented candidate counts.
7. Ranking rule: prospective, frozen — matched scRMSD ascending per declared predictor with
   validity + AAR tie-breaks; oracle separate; all predictors reported; no affinity claim.
8. Predictor versions: exact name+version+checkpoint per row; released rows labelled source-reported
   positive controls, not reproduced; local substitute labelled INCOMPARABLE.
9. Atoms: exact convention declared (e.g. C-alpha only).
10. Alignment: exact convention declared (Kabsch on VH framework + complete VL).
11. Matched reference control: identical prep, predictor/version/weights, atoms, alignment,
    conditioning, seeds/budget, scope/boundaries for reference and all candidates; native self-
    compare 0.0000 Å is sanity only.
12. Fv definition and per-region mapping; DockQ declared not applicable.
13. Provenance: hashes of all inputs/artifacts; source classes separated.

## 6. Explicit constraint handling
- scRMSD predictor gap → §4 E3; endpoint "reproduce released rows" is not-executable with current
  tools (blocking for that endpoint); matched local recomputation is prospective amendment.
- AAR gap → §4 E2 local computation, budgets separate.
- input_pins denial → recorded once, not retried or routed; hashes from frozen assignment contract
  and supplied sibling artifact hashes used; protected set remains unverified.
- Chain conflict → §0 S1 CIF entity_poly authoritative; A/B/C canonical; prose contested.
- GPU memory risk → IgDesign local branch HOLD pending resource policy verification; MAIN owns
  execution; no swap clearing/process stopping; 2GiB reserve retained.
- Unverified protected mask → §0 S3 prospective list; local validity assertion; uncertainty carried.

## 7. Conditional priority (tradeoffs, not a scientific winner)
Tier 1: Graph A (HCDR3-only) and Graph C (HCDR123) — highest objective fidelity; share prep/eval;
run first. Tradeoff: AntiBMPNN has no seed control; depends on numbering→PDB adapter.
Tier 2 (bounded pilots, conditional on time/resources): Graph B and Graph D — diversity and
hypothesis discrimination (does conditioning/jointness matter?); lower fidelity to fixed-backbone
objective; require Chothia→IMGT adapter and downstream matched folding. Use small declared budgets.
Tier 3 (HOLD): local IgDesign CLI — only with verified grant/resource headroom/scope; otherwise
disqualified. Platform igdesign and broad generators not selected.
Bounded discriminating pilot is appropriate because available evidence cannot decide between
conditioned-joint and sequence-only-stepwise strategies for this target.

## 8. Best preservation of the fixed-backbone, antigen-conditioned, VL-preserved objective
The AntiBMPNN graphs — **A (HCDR3-only)** and **C (HCDR123)** — are the only graphs that satisfy all
three mechanics simultaneously: complex PDB input retains antigen, backbone is fixed, and
`chains_to_design=['H']` plus `residue_positions_to_design` restrict edits to declared heavy CDRs
while leaving VL and framework untouched. On the narrow objective-preservation dimension they are
tied; Graph C additionally covers all antigen-contacting heavy CDRs (ANTIGEN-PARATOPE-006), while
Graph A is the cleaner minimal controlled branch. B/D are inferior on this specific dimension
(no structure/antigen conditioning, no fixed-backbone guarantee) but are retained as hypothesis
discriminators. No winner is asserted across incomparable evidence; selection rule is frozen before
generation.

## 9. Boundaries of claims
Recovery and scRMSD do NOT establish experimental affinity. SPR KD ~69 nM WT vs CSV 45.66 nM are
assay/construct specific and not interchangeable; neither is a candidate-affinity claim. No candidate
counts, seeds, scores or results are invented here; all generation/scoring is MAIN-owned. A valid
negative result is a scientific outcome, not a tool failure demanding replacement.
