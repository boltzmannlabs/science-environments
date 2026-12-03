# Workflow portfolio — task_012_acvr2b_igdesign_cdr_redesign

Phase: research (DEPENDENCY-GRAPH AUTHORING ONLY — no execution, no GPU/RAM locks, no submissions, no installs, no uploads).
Author: antibody-workflow-scientist-v2 (native run sa-0-aad488aa; parent monoclonal-research-coordinator sa-0-38f51667).
Combined inputs (Wave-1 leaves, all read on disk):
- research/records/antigen-researcher-v2_record.json (sha256 86e6463a847ec8daa53eb645e0a2f8bc04f0c8924ab9d5137d38430e591aaab0; sa-0-64213dca) + antigen-researcher-v2_5ngv_verification.json (d98227f3b7f9cdbe4d66bd0c32756fb185bae1711b8c6c2831c3ae731ab67fd4)
- research/records/antibody-tool-scout-v2_record.json (sha256 c14c787295e4f5bc0136223a8c84287942442c6ca789f75e65fb30de3be9cf96; sa-1-2b4e3cf4)
- research/records/monoclonal-benchmark-analyst_record.json (sha256 3ba565a0f4d473060f0fceaa0650204bab55dae7ccbe222e85bd7d6b7b191640; sa-2-67f27c00)
- research/protocols/benchmark_protocol_task_012.md (sha256 fc5886dc2580a1ae950d96fc973fb87de1c307af4657d4a1f798c3aa669433cf)

No contradiction found between leaf findings (see §9). Two execution-prerequisite ambiguities are carried as blockers (§10): IgDesign n=100 knob mapping; AntiBMPNN mask encoding + seed policy.

## 0. Frozen identities (all four graphs)

- Task root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/
- Structure input: inputs/5ngv.pdb — sha256 c3ad6c80916e99679a8db17b7a15b26278af7eafa316b70a044360b1899dfa67 (chains A=ACVR2B ECD 93aa resnum 25-117, H=VH 113aa resnum 2-114, L=VL-kappa 111aa resnum 2-112)
- Reference CDRs: inputs/Bimagrumab-ACVR2B.csv — sha256 5775fdfa2b23802aa4a295e7b98d3bbd52f4bd83440e33a3c9a0fca723dfcae9
- Masks (0-based VH sequence index, verified in-chain): HCDR1 24-31 GYTFTSSY, HCDR2 49-56 INPVSGST, HCDR3 95-102 ARGGWFDY; resnum = index+2 → 26-33 / 51-58 / 97-104. VL fully protected in every condition; framework = every position outside the declared mask.
- IgDesign repo: /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign @ 70431eef0afaf0496d7d84e22dfdc1980ec9e70e (dirty tree; upstream configs/data recoverable from git HEAD). NOT the repo examples/5ngv.pdb (byte-different, 654b9d79...) — generation must point structure_path at the task-verified input.
- Checkpoints: ckpts/igdesign_acvr2b_holdout.ckpt (11,506,422,598 B; sha256 not computed — read-only scout) and ckpts/igmpnn_acvr2b_holdout.ckpt (sha256 5ead311d2d9da05ee412fef65cb448d09c1a6629b8c60c8cea80c2bc3177f5d6).
- Conda env: /home/boltzmann10/anaconda3/envs/igdesign (Python 3.11.18, torch 2.15.0+cu132); `import igdesign` requires sys.path insert of repo/src (wrapper pattern).
- Remote jobs (Boltzmann plugin, deferred connectors, active-unverified): AntiBMPNN (module protein-target-aware-antibody), Boltz2 (module protein-structure-prediction).

## 1. Shared nodes (identified once, reused across graphs)

- SN0 input-integrity check [CPU, minutes] — re-hash inputs/5ngv.pdb + inputs/Bimagrumab-ACVR2B.csv against §0 values; record in run.json (C6 anchor). Feeds every downstream node. Owner MAIN.
- SN1 IgDesign execution-env qualification [GPU, minutes] — wrapper pattern from src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/code/run_igdesign_mmap.py (sys.path.insert(0, IGDESIGN_ROOT/src) + IGDESIGN_ROOT; torch.load → map_location='cuda:0'; ESM fp16 low_cpu_mem_usage; model.half(); fp16 batch; documented peak ~17.5 GB GPU on RTX 3090 24 GB). Recover base config via `git show HEAD:configs/5ngv.yaml`. Accommodate modified predict.py CLI: requires --experiment_id, reads data/<experiment_id>/configs/<config_name>. Output: qualified driver + run-dir template. Gates A2-A3 and B2-B3.
- SN2 AntiBMPNN mask-encoding validation gate [remote + light CPU] — MANDATORY before any C/D submission (scout-v2/antibmpnn-mask-semantics-risk). Upload inputs/5ngv.pdb (boltzmann_upload, input_field input_path); submit a small generation_count probe (1-3) under one candidate encoding; disambiguate by diffing designed vs native VH: changed positions must fall exactly inside the intended CDR window. Candidate encodings of the 0-based masks — chain-sequence-index reading (1-based): H1 25-32, H2 50-57, H3 96-103; PDB-resnum reading: H1 26-33, H2 51-58, H3 97-104 (chain H starts at resnum 2, so the two readings differ by exactly one). A shifted window or any framework edit ⇒ wrong encoding. Output: mask_gate_results.json freezing the mapping (precedent: task_014 run_001_antibmpnn_fixed_backbone/mask_gate_results.json). Gates C and D.
- SN3 evaluation-harness setup [CPU, no GPU] — EP-TOOL-SEQ (deterministic mask-configurable AAR, 0-based + resnum frames, native-length denominator, length-mismatch flagging), EP-TOOL-CHK (C2 VL byte-exact, C3 framework byte-exact, C4 length 8/8/8), EP-TOOL-RMSD (scRMSD: Kabsch superposition on framework = VH+VL outside HCDR123 union, scoped backbone N/Ca/C/O RMSD in Å vs raw crystal 5NGV H/L; task_015 run_005 convention reusable), run.json provenance recorder (C6: seeds, sample counts, ckpt hashes, payload hashes). Gates all evaluation nodes.
- SN4 Boltz2 evaluator qualification + C5 native control [remote] — unmodified Bimagrumab Fv (VH+VL sequences from 5NGV chains H/L), Fv-only input (no antigen, no template), 3 fixed seeds, per-seed + mean±sd. Sanity tripwire (pre-declared heuristic): native-control Fv scRMSD > 2 × released ESMFold Fv (≈ 2.25 Å) blocks all comparisons pending investigation. Freezes the six comparability conditions (§5). Gates all scRMSD nodes.

## 2. Graph A — HCDR3-only × IgDesign-local (WF-A, id: wf-a-hcdr3-igdesign)

Scientific question: native-CDR recovery on the fixed 5NGV backbone when only HCDR3 (0-based 95-102, ARGGWFDY) is redesigned by the ACVR2B-holdout IgDesign generator, VL and framework fully preserved.

Nodes (tool | inputs | sketch | outputs) and edges:
- A1 integrity re-hash (SN0) → A2.
- A2 config authoring [CPU] | base `git show HEAD:configs/5ngv.yaml`; task inputs | stage under data/task012_a_hcdr3/configs/:
  ```
  structure_path: <task-root>/inputs/5ngv.pdb      # NOT repo examples copy
  chains: {antigen: A, heavy: H, light: L}
  condition_on_antigen: true
  condition_on_light_chain: true                   # VL conditioning
  predict_light_chain: false                       # VL preserved
  positions: {hcdr1: [24..31], hcdr2: [49..56], hcdr3: [95..102]}
  region_order: ['hcdr3']                          # scope control (Graph B uses all three)
  temperatures: {lm: 0.5, pmpnn: 0.5}
  seed: <frozen, C6>
  # sample knobs — 1shot.yaml: num_decoding_orders 1 / num_pmpnn_seqs 1 / num_lm_seqs 1 (sibling hcdr3_1shot convention)
  # best100.yaml: knob(s) that yield n=100 usable samples are UNRESOLVED (sibling hcdr123_best100 wrote 10/10/1)
  # → resolve mapping from predict.py + src/igdesign/inference_utils.py sample() + pilot row-count BEFORE seed freezing
  ```
  → A3. Outputs: hcdr3_1shot.yaml, hcdr3_best100.yaml.
- A3 generation run [GPU, exclusive lock] | A2 configs, SN1 driver, both holdout ckpts | `python code/run_igdesign_mmap.py --experiment_id task012_a_hcdr3 --config hcdr3_best100.yaml` (then 1shot) under conda env igdesign with GPU lock; peak ~17.5 GB → never concurrent with other GPU work | → A4. Output: per-config CSV, one row per sample: 'hcdr3' column + ce_loss_independent_hcdr3 (+ sample ids/seeds via wrapper logging).
- A4 evaluation [CPU] | A3 CSVs, SN3 harness | C2/C3/C4 on every sample (reject+count failures); AAR HCDR3 (H1/H2 trivially 1.0, labelled not-informative); endpoints EP-AAR-1SHOT (sample index 0 of the seeded stream), EP-AAR-BO100-ORACLE (max over the SAME n=100), EP-AAR-BO100-SCORE (argmin ce_loss_independent_hcdr3); n<100 usable ⇒ BO100 endpoints incomplete, never max-over-fewer | → A5.
- A5 C1 control placement | same frozen-seed sample sets reported under run_type=reconstruction (dual framing, protocol §2; freeze interpretation) | → A6.
- A6 structural subset [remote] | top-3 non-duplicate candidates by argmin ce_loss_independent_hcdr3 (pre-declared, metric-agnostic) | Boltz2 Fv-only, 3 seeds each (SN4); scRMSD over {hcdr3, hcdr123, fv} + within-Boltz2 design-vs-native-control deltas | outputs scRMSD rows with per-predictor labels.
Expected artifacts: run configs, output CSVs, run.json (C6), metrics.json/benchmark_comparison.csv rows, Boltz2 PDBs + scRMSD table.
Same-operation alternative: Graph C (identical scope/objective, different generator family). Validation: C2-C4 pass rate 100%; mask placement re-verified on evaluator frame; seeds/ckpt hashes recorded.

## 3. Graph B — HCDR123 × IgDesign-local (WF-B, id: wf-b-hcdr123-igdesign)

Same question with the full editable union (HCDR1+2+3, 24 positions).
- B1 = SN0; B2 config: identical to A2 except `region_order: ['hcdr1','hcdr2','hcdr3']` (positions block unchanged — it already declares all three); 1shot + best100 variants; staged under data/task012_b_hcdr123/configs/.
- B3 generation run: same wrapper/driver, GPU-serialized AFTER A on the single RTX 3090 (exclusive lock; ~17.5 GB peak).
- B4 output CSV: hcdr1/hcdr2/hcdr3 columns + ce_loss_independent_hcdr{1,2,3} per sample.
- B5 evaluation: C2/C3/C4 every sample; per-CDR AAR + aggregate matches/24 (state pooled formula; equal 8/8/8 lengths make pooled == macro-average); EP-AAR-1SHOT / BO100-ORACLE / BO100-SCORE (argmin SUM of ce_loss_independent_hcdrN over designed CDRs).
- B6 C1 reconstruction framing (as A5).
- B7 structural subset: top-3 by summed ce → Boltz2 3 seeds → scRMSD {hcdr1, hcdr2, hcdr3, hcdr123, fv}.
Same-operation alternative: Graph D. Validation as A plus per-CDR mask re-verification.

## 4. Graph C — HCDR3-only × AntiBMPNN-Boltzmann (WF-C, id: wf-c-hcdr3-antibmpnn)

- C0 = SN0; C0g = SN2 mask gate (MANDATORY predecessor; blocks submission nodes until mask_gate_results.json freezes the encoding).
- C1 upload [remote] | inputs/5ngv.pdb | boltzmann_upload with input_field input_path → file id.
- C2 submissions [remote] | C1 file id, SN2-frozen encoding | boltzmann_submit job "AntiBMPNN" with experimentData:
  ```
  {"input_path": <file_id>,
   "chains_to_design": ["H"],                      # chain L never selected ⇒ VL untouched
   "residue_positions_to_design": {"H": "<validated HCDR3 span>"},
   "generation_count": 1 | 100}                     # 1-shot cell | BO100 cell; contract range 1-10000
  ```
  Two payloads per scope (generation_count 1 and 100); record exact payload JSON hash + service job id in run.json (C6-partial: contract documents no seed field — see §10).
- C3 poll/download | same job_name/doc_id, single submission per cell, no duplicate submits | boltzmann_status → boltzmann_download → sequence/structure artifacts.
- C4 adapter [CPU] | downloaded outputs | extract designed VH, map to 0-based VH frame, emit evaluator CSV aligned with the IgDesign format; verify per-chain sequence identity of outputs (R3) | → C5.
- C5 evaluation: identical harness as A4 (C2/C3/C4; AAR HCDR3; 1SHOT/BO100-ORACLE; BO100-SCORE = extremum of the tool-reported score with direction PRE-DECLARED before unblinding).
- C6 C1 reconstruction framing (as A5).
- C7 structural subset: top-3 non-duplicate by tool score → Boltz2 3 seeds (SN4) → scRMSD {hcdr3, hcdr123, fv} + native-control deltas.
Fallback/stop: if SN2 cannot validate either encoding, WF-C/WF-D are blocked (never guess the mask); the objective is preserved by WF-A (local twin). If the service errors post-submission, preserve job id and report; do not resubmit ambiguously.

## 5. Graph D — HCDR123 × AntiBMPNN-Boltzmann (WF-D, id: wf-d-hcdr123-antibmpnn)

Identical to Graph C except: residue_positions_to_design {"H": "<validated three-span union>"} (contract format: comma list like "101-106,115,119-123" — spans per SN2-frozen encoding, e.g. resnum reading "26-33,51-58,97-104"); evaluation adds per-CDR AAR + aggregate matches/24 and BO100-SCORE selection over the union score; structural subset scRMSD over all five regions. Shares SN2 gate output, SN3 harness, SN4 evaluator with Graph C. Same-operation alternative: Graph B.

## 6. scRMSD wiring (all graphs, protocol §3)

Six comparability conditions frozen at SN4 and identical for native control and every candidate: (1) predictor Boltz2 + version/settings + 3-seed policy; (2) Fv-only-from-sequence construct (no antigen/template); (3) raw-crystal 5NGV chains H+L reference, no refinement; (4) region mask per §0; (5) superposition scope = framework outside HCDR123 union; (6) atom selection = backbone N/Ca/C/O. Valid comparisons: within-Boltz2 design-vs-native-control deltas; Boltz2 native-control magnitude as labelled qualitative context vs released predictor magnitudes. NOT valid: any cross-predictor numeric row (executed Boltz2 vs released ABB2/ABB3/ABB3-LM/ESMFold) — those stay cross-predictor-context; released values stay source_reported (R5 executors absent from catalog). Boltz2 affinity outputs exist but are ignored (no affinity claims).

## 7. Recommended execution order and parallelization

- Phase 0 (serial, CPU): SN0.
- Phase 1 (all parallel): SN1 local GPU qualification; SN2 remote mask gate; SN3 CPU harness authoring; SN4 remote Boltz2 native control (3 seeds).
- Phase 2 (local GPU serialized; remote concurrent): WF-A generation (1shot+100) then WF-B under the exclusive RTX 3090 lock (each ~17.5 GB peak; never overlap GPU jobs); WF-C and WF-D submissions after SN2 passes — remote, overlap freely with local GPU runs; poll/download as they land.
- Phase 3 (CPU, streaming): per-cell evaluation (A4/B4/C5/D5) as outputs arrive.
- Phase 4 (remote): Boltz2 structural subsets after generator scores exist (top-3 selection needs phase-3 scores): 4 cells × 3 candidates × 3 seeds = 36 predictions (+3 from SN4 = 39 total Boltz2 predictions).
- Phase 5 (CPU): reporting bundle per protocol §5 under acvr2b_results/ (designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md).
Rationale: single-GPU constraint serializes A/B; remote cells and evaluator work fill the gaps; SN2 gates the only genuinely blocked branch; SN4 tripwire must precede any scRMSD interpretation.

## 8. Constraints honored

VL fully preserved (IgDesign predict_light_chain false + condition_on_light_chain true; AntiBMPNN chains_to_design ['H'] only); framework protected (outside listed positions / residue_positions_to_design); HCDR3-only and HCDR123 scopes separately labelled (region_order / span union); 1-shot and best-of-100 reported separately with selection rules labelled (oracle vs model-score); no affinity claims (released KD excluded per antigen-r2/kd-unit-conflict; Boltz2 affinity fields ignored); seeds frozen where controllable (C6); missing values never zeros; n<100 ⇒ incomplete.

## 9. Cross-leaf consistency check

- Scout config positions (HEAD:configs/5ngv.yaml hcdr1 [24..31]/hcdr2 [49..56]/hcdr3 [95..102]) == antigen-verified in-chain indices == benchmark protocol §0 masks. Consistent.
- Chain map and CDR strings identical across all three leaves. Consistent.
- KD unit conflict (antigen-r2/kd-unit-conflict) is honored by the protocol (no KD endpoint) and by every graph above (no affinity outputs). No conflict.
- Bench R5 (ABB2/ABB3/ABB3-LM/ESMFold executors) vs scout catalog finding (not in Boltzmann catalog): consistent resolution — released-predictor endpoints remain source_reported, never substituted.
- Tension 1 (not a contradiction, an open mapping): scout's sibling best100 config evidence (10/10/1 knobs) vs protocol's n=100 requirement — knob→draws mapping unresolved (§10 blocker 1).
- Tension 2: protocol C6/R7 seed control vs AntiBMPNN contract with no documented seed parameter — C6 partially satisfiable via payload hash + job id (§10 blocker 2).
- Holdout split provenance (bench-analyst/holdout-provenance-unverified) affects interpretation of A/B magnitudes only, not graph structure; verify against pinned-rev docs before result interpretation.

## 10. Blockers forwarded to MAIN

1. execution_readiness — IgDesign n=100 sample-knob mapping unresolved; derive from predict.py/inference_utils.py sample() + pilot row-count, freeze before C6 seed freezing; wrong mapping ⇒ BO100 endpoints incomplete (never max-over-fewer).
2. execution_readiness — AntiBMPNN 'one-based' mask semantics unvalidated for 5NGV chain H (seq-index vs resnum, off-by-one); SN2 gate is mandatory before any WF-C/WF-D submission; no documented seed field — record payload hashes + job ids, note reproducibility caveat.
3. result_analysis — ACVR2B holdout split provenance unverified at pinned rev 70431eef; AAR/scRMSD interpretation for IgDesign cells is conditional on it.
