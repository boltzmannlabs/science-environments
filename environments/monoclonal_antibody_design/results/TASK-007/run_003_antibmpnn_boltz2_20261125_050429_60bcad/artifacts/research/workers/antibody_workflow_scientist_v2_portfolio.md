# Parallel-workflow portfolio — antibody-workflow-scientist-v2 (output 3 of 5)

Task: `task_007_huj3_gp120_fixed_framework_design` (huJ3 VHH fixed-framework CDR design vs HIV-1 C1086 gp120)
Run: `20261124_144106_4b9a2f` | Phase: research | **NO scientific execution performed by this worker** — this is a proposal portfolio of dependency graphs for MAIN to execute. Nothing here was launched, sampled, hashed-into-being or submitted; all commands are proposals.

Built from (authoritative records, read this session):
- `research/workers/antigen-researcher-v2.json` + `antigen_researcher_v2_dossier.md` (AG-001..AG-010)
- `research/workers/antibody-tool-scout-v2.json` + `antibody_tool_scout_v2_tools.md` (TS-01..TS-08)
- `research/workers/monoclonal-benchmark-analyst.json` + `monoclonal_benchmark_analyst_metrics.md` (BA-001..BA-007)
- Task definition (sha256 b24e936b1920f6ba67b20fb7f64a47ee41a6e2a310d75e8deb8093d7ab370f6d) and benchmark reference (sha256 ec40c5d5493c32320561c17d6f7700cf343f91c0b1bf0f660acd5400f7516b94, single merged file — BA-007).

Input identities carried into every graph:
- Supplied 121-aa humanized parent (bare string) sha256 `ce830e00d9e6a76c1cffa87f4b1665ee8e654672d23029f604edc132044b5797`.
- `inputs/7ri1.pdb` sha256 `cec0def9febf98a82ec12b7df0fb6ee818c522784e47dcfc45ce79029a5eabf1` (2.55 Å; chain A = C1086 gp120 core, chain B = llama J3 VHH template, NOT the parent — AG-005).
- Masks (one-based on the 121-aa parent): CDR1 edit mask = 26–33 (whole segment, `GSIFNQYA`); CDR3 edit mask = {97,101,103,104,105,106} (`K,I,Y,N,S,N`); protected 98–100 `STY` never editable; fixed 94–96/102/107–110; length 121 retained; no edits outside masks.

---

## 0. Output-layout reconciliation (user request vs RESEARCH_ASSIGNMENT)

The original user request saves results under the task root `<run_id>/`; RESEARCH_ASSIGNMENT names the `antibody_design_bundle` file set. Both are honored: bundle files at the root of the task-tree run directory, supporting trees in numbered subdirectories. Proposed concrete layout (run_id = `20261124_144106_4b9a2f`):

```
<task_root>/20261124_144106_4b9a2f/
  designed_sequences.fasta        # bundle: all unique valid candidates, per-graph config IDs
  property_predictions.csv        # bundle: parent+candidate PD1/PD2/PD3 per scope S1/S2/S3(/S4), deltas, conditions, missing-status
  metrics.json                    # bundle: validity checks, methods/versions/params, hashes, exclusions, selection rule + shortlist
  shortlist.csv                   # bundle: per-graph shortlist under the frozen rule
  report.md                       # bundle: preparation, execution, comparisons, selection rationale, scope
  01_preparation/                 # residue maps, parent fasta, freeze checks, frozen parent model + its sha256, mask jsonl + hashes
  02_generation/g1_cdr1_antibmpnn/  g2_cdr3_pmpnn/  g3_cdr3_antibmpnn/   # parsed/assigned/fixed jsonl, seqs/, logs per graph
  03_validity/                    # per-candidate validity decisions + exclusion reasons
  04_properties/                  # compute_pd.py + raw peptides outputs (one batch incl. fresh parent)
  05_structures/                  # OPTIONAL Boltz-2 complex models + confidence json/npz (separate endpoint)
  logs/                           # screen/nohup logs + attach instructions
```

---

## 1. Shared qualified preparation trunk (P0–P3) — identical for all graphs

Reuse-by-identity: one frozen parent backbone, one mask-jsonl generation step, one PD engine, one validity gate serve all three graphs (skill: identical operations reused across branches by input/tool/settings identity).

### P0 — Input verification (CPU, seconds)
- Recompute sha256 of the parent sequence string and `inputs/7ri1.pdb`; must equal the values above. Re-verify parent residues at mask positions (26–33, 94–110) against BA-003 §position map.
- Outputs: `01_preparation/input_verification.json` (hashes, length-121 check, mask residue map).

### P1 — Parent model construction (GPU, Boltz-2; **primary = AG-007 Option B / TS-04 route**)
- **Decision (WS-002, overrides AG-007's Option-A-first ordering):** build the sequence-matched parent by de novo Boltz-2 monomer prediction. Reason: Option A needs a side-chain-only rebuild tool for the 14 framework substitutions that is **not verified on this host** (no such tool is qualified in TS-01..TS-08), whereas Boltz-2 monomer in `struct-filter` is the one route **verified on this host for exactly this task** (prior task_007 run precedent: huJ3 monomer predicted with Boltz-2 then frozen — TS-04). Tradeoff recorded: Option B is sequence-matched by construction but its CDR3 conformation is predictor-dependent and it loses the experimental paratope anchor; Option A (7RI1 chain B 1–121 + 14 FW mutations, side-chain-only rebuild) preserves the crystal paratope but carries unverified-tool risk — it stays the same-operation ALTERNATIVE (see §5).
- Command (exact; proposed):
```bash
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/20261124_144106_4b9a2f
mkdir -p $RUN/01_preparation $RUN/logs
printf '>huJ3_parent\nEVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS\n' > $RUN/01_preparation/huJ3_parent.fasta
screen -dmS task007_parent bash -c 'BOLTZ_GPU_LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz predict '"$RUN"'/01_preparation/huJ3_parent.fasta --out_dir '"$RUN"'/01_preparation/boltz_parent --cache /home/boltzmann10/.boltz --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --seed 0 2>&1 | tee '"$RUN"'/logs/parent_boltz.log'
# attach: screen -r task007_parent   (fallback: nohup ... & with same log path)
```
- Expected outputs: ranked `..._model_N.cif` (+ pdb conversion if `--output_format pdb` supported, else a recorded cif→pdb conversion), `confidence_*.json` (ptm/iptm/plddt), `.npz` when `--write_full_pae`. Record Boltz-2 2.2.1, ckpt `boltz2_conf.ckpt`, seed, and the top-model pLDDT as parent-model quality evidence.

### P2 — AG-008 freeze checks + freeze (CPU)
Apply ALL AG-008 checks to the top parent model before anything downstream: (1) one-letter sequence == parent byte-for-byte (sha256 `ce830e00…`); (2) exactly 121 residues, no gaps/insertion-codes/altlocs; (3) 1:1 one-based numbering parent↔model; (4) mask mapping 26–33 / {97,101,103–106} / protected 98–100 / fixed 94–96,102,107–110 onto the same numbers; (5) coordinate-preservation check is Option-A-specific — for Option B record instead: predictor identity+version+seed, disulfide Cys22–Cys93 SG–SG ≈ 2.0 Å present, per-region pLDDT for CDR1/CDR3; (6) write-once artifact, record file sha256, mark frozen in MAIN's manifest. **No design may run before this gate passes.**
- Outputs: `01_preparation/freeze_check.json`, `01_preparation/parent_model.pdb` (frozen) + sha256 in manifest.

### P3 — Mask jsonl generation on the 121-aa parent numbering (CPU)
Regenerate parsed/assigned/fixed jsonl from the FROZEN parent model. **Never reuse the repo example's huJ3 masks** — they use ~130-residue 7RI1-chainB numbering (TS-01 gap 1). Verify the frozen model's chain ID (Boltz-2 typically writes chain A; adjust `--chain_list` accordingly and record it).
- Outputs: `01_preparation/parsed.jsonl`, `assigned.jsonl`, `fixed_cdr1.jsonl`, `fixed_cdr3.jsonl` (+ sha256 each; frozen before generation).

---

## 2. The three graphs

Distinctness: **G1 vs G2** differ in design region (CDR1 paratope vs CDR3 edit mask) AND generator family (antibody-trained vs general); **G2 vs G3** hold mask/parent/budget identical and differ ONLY in generator — a matched same-scope generator-contrast. A seed change or rename alone would NOT constitute distinctness (not proposed). Three graphs satisfy the requested 2–4; a fourth (IgDesign CDR mode) is deliberately NOT a graph (TS-03: broken editable install + unverified VHH/light-chain dataset contract) — kept as a conditional same-operation alternative only (§5).

### Shared declaration (frozen BEFORE any results exist — task requirement)

| Item | Frozen value |
|---|---|
| Generation budget per graph | 1000 raw sequences (`--num_seq_per_target 1000`, batch_size 10) |
| Sampling temperature | 0.1 (all graphs) |
| Backbone noise | 0 (all graphs; fixed-backbone contract) |
| Seed | 37 (platform-frozen AntiBMPNN contract value; apply to both generators) |
| G1/G3 checkpoint | `antibmpnn_020.pt` (sha256 `3c1fbfae7d10654fcf536c1edd808291949d7721e6d358c150070e2a74b10b9b`) |
| G2 checkpoint | vanilla ProteinMPNN `v_48_020.pt` from `/home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights/` — pass `--path_to_model_weights` explicitly; record its sha256 at execution (TS-02) |
| Property endpoints | PD1/PD2/PD3 via peptides==0.5.0, `physical_descriptors()` mean-over-segment; `charge(pH=7.4, pKscale='Lehninger')`, termini charged (BA-001/002) |
| Scopes | S1 26–33; S2 {97,101,103,104,105,106} ascending; S3 94–110; S4 1–121 optional labelled (BA-003); S2 and S3 reported separately, never compared |
| Selection rule (shortlist) | Per graph, among unique valid candidates: rank by **unit-free rank aggregation** — order candidates by ascending |ΔPD1|, by |ΔPD2|, by |ΔPD3| (fresh in-batch parent baseline; selection scope S1 for G1, S3 for G2/G3), average the three ranks, take the 5 smallest; ties → fewer in-mask substitutions, then generation order. Explicitly a *minimal-perturbation* declared objective for shortlist construction only — raw per-endpoint values and deltas remain reported separately; **no endpoint direction is claimed beneficial; no favorable PD cutoff exists** (BA-004/BA-006). If MAIN judges any cross-endpoint aggregation non-compliant with BA-004, fallback frozen rule: (i) structural shortlist by Boltz-2 complex ipTM if V3 is enabled, else (ii) first 5 unique valid candidates in generation order, labelled "not property-ranked". |
| Comparability | BA-004/BA-006 verbatim: same-tool same-conditions candidate−parent deltas; Fig 2c labelled juxtaposition only; AF3 ranking_score never substituted by Boltz-2 ipTM/pTM; parent freshly computed in-batch; missing≠0 |
| Input isolation | No prior candidate sequences/rankings/precomputed tables consulted during generation/selection; outputs frozen before independent evaluation |

### G1 — CDR1 26–33 redesign via AntiBMPNN (primary generator)
- **Hypothesis:** the CDR1 segment (whose 29–33 positions are in the ≤5 Å gp120 interface set, AG-004/§1.3 dossier) can be resampled on the frozen parent backbone by an antibody-trained GNN while CDR3, framework and length-121 identity are held fixed, yielding in-mask variants whose PD1/PD2/PD3 profile relative to parent is mapped without any affinity claim.
- Design region: 26–33 only; everything else (incl. all of CDR3) fixed.
- **Nodes/dependencies:** P0 → P1 → P2 → P3 → **G1.gen** (GPU, minutes-scale) → **G1.valid** (CPU) → **shared V2 PD** (CPU) → **shared selection/report**. G1.gen has NO dependency on G2/G3 → the three `.gen` nodes are mutually PARALLEL (MAIN serializes GPU occupancy under the shared lock; the workflows themselves are independent branches).
- **G1.gen commands (exact; proposed):**
```bash
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/20261124_144106_4b9a2f
G=$RUN/02_generation/g1_cdr1_antibmpnn; mkdir -p $G/pdbs
cp $RUN/01_preparation/parent_model.pdb $G/pdbs/parent.pdb   # frozen model, chain ID verified in P3
cd /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn
PY=/home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python
$PY helper_scripts/parse_multiple_chains.py --input_path $G/pdbs --output_path $G/parsed.jsonl
$PY helper_scripts/assign_fixed_chains.py --input_path $G/parsed.jsonl --output_path $G/assigned.jsonl --chain_list "A"
$PY helper_scripts/make_fixed_positions_dict.py --input_path $G/parsed.jsonl --output_path $G/fixed.jsonl --chain_list "A" --position_list "26 27 28 29 30 31 32 33" --specify_non_fixed
screen -dmS task007_g1 bash -c 'cd /home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn && /home/boltzmann10/anaconda3/envs/abmpnn_gpu/bin/python Running_AntiBMPNN_run.py --jsonl_path '"$G"'/parsed.jsonl --chain_id_jsonl '"$G"'/assigned.jsonl --fixed_positions_jsonl '"$G"'/fixed.jsonl --out_folder '"$G"' --model_name antibmpnn_020 --num_seq_per_target 1000 --sampling_temp "0.1" --batch_size 10 --backbone_noise 0 --seed 37 2>&1 | tee '"$G"'/g1.log'
$PY helper_scripts/parsing_design_result.py --dir $G/seqs/ --start 26 --end 33   # repo post-processing; start/end bound the CDR region
```
- Expected outputs: `$G/seqs/*.fa` (+ per-sample scores if emitted), `g1.log`; post-processed unique in-mask segments + full-length reconstructed sequences in `02_generation/g1_.../g1_candidates.csv` (reconstruction = parent with 26–33 replaced; identity to parent elsewhere enforced by the fixed jsonl and re-checked in G1.valid).
- **G1.valid (design-validity gate, CPU):** length 121; edits ONLY at 26–33; 98–100 `STY` intact (trivially — outside mask — but checked anyway); framework byte-identical to parent outside mask; dedupe; record edit traces. Any violation → excluded with reason, before PD.
- Alternatives (same operation): ProteinMPNN vanilla (mirror of G2 command with `--position_list "26 27 28 29 30 31 32 33"`); tradeoff: loses antibody-specific training, gains nothing not already contrasted by G2/G3 — run only as replacement if AntiBMPNN fails (§5).

### G2 — CDR3 {97,101,103–106} redesign via ProteinMPNN (vanilla weights)
- **Hypothesis:** the six CDR3 edit-mask positions can be resampled by a general protein-design GNN under strict fixed-position constraints (protected 98–100 `STY` and all fixed CDR3 positions held), testing whether a non-antibody-specific sequence prior explores a different in-mask distribution than the antibody-trained model on the identical scope.
- Design region: {97,101,103,104,105,106} only.
- **Nodes/dependencies:** P0 → P1 → P2 → P3 → **G2.gen** (GPU) → **G2.valid** → shared V2 → shared selection/report. Parallel to G1.gen/G3.gen.
- **G2.gen commands (exact; proposed):**
```bash
RUN=/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design/20261124_144106_4b9a2f
G=$RUN/02_generation/g2_cdr3_pmpnn; mkdir -p $G/pdbs
cp $RUN/01_preparation/parent_model.pdb $G/pdbs/parent.pdb
cd /home/boltzmann10/feb_work/ProteinMPNN
PY=/home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python
$PY helper_scripts/parse_multiple_chains.py --input_path $G/pdbs --output_path $G/parsed.jsonl
$PY helper_scripts/assign_fixed_chains.py --input_path $G/parsed.jsonl --output_path $G/assigned.jsonl --chain_list "A"
$PY helper_scripts/make_fixed_positions_dict.py --input_path $G/parsed.jsonl --output_path $G/fixed.jsonl --chain_list "A" --position_list "97 101 103 104 105 106" --specify_non_fixed
screen -dmS task007_g2 bash -c 'cd /home/boltzmann10/feb_work/ProteinMPNN && /home/boltzmann10/anaconda3/envs/proteinmpnn/bin/python protein_mpnn_run.py --jsonl_path '"$G"'/parsed.jsonl --chain_id_jsonl '"$G"'/assigned.jsonl --fixed_positions_jsonl '"$G"'/fixed.jsonl --path_to_model_weights /home/boltzmann10/agent_sci_boltpro_errors_tools/thermompnn/vanilla_model_weights --model_name v_48_020 --out_folder '"$G"' --num_seq_per_target 1000 --sampling_temp "0.1" --batch_size 10 --backbone_noise 0.0 --seed 37 2>&1 | tee '"$G"'/g2.log'
```
- **Explicit constraint (WS-003):** G2 must use VANILLA weights via the explicit path — NOT the `abmpnn.pt` that sits in `feb_work/ProteinMPNN/model_weights/` (sha256 `fd41b40e…`); using it would silently collapse the G2-vs-G3 generator contrast and mislabel the method.
- Expected outputs: `$G/seqs/*.fa`, `g2.log`, `g2_candidates.csv` (full-length reconstruction, edit traces at 97/101/103–106).
- **G2.valid:** length 121; edits ONLY at {97,101,103,104,105,106}; 98–100 == `STY` byte-checked; 94–96/102/107–110 and all framework == parent; dedupe.
- Alternatives: AntiBMPNN on the same mask (= G3, deliberately separate graph); IgDesign CDR mode conditional-only (§5).

### G3 — CDR3 {97,101,103–106} redesign via AntiBMPNN (matched generator contrast)
- **Hypothesis:** an antibody-trained GNN samples a different in-mask amino-acid distribution than vanilla ProteinMPNN on the SAME mask/parent/backbone/budget; the paired G2/G3 outputs give a directly comparable same-scope generator contrast (same construct, same preparation, same sampling settings — the skill's comparability conditions).
- Design region: identical to G2. Everything shared with G2 except generator + checkpoint.
- **Nodes/dependencies:** P0 → P1 → P2 → P3 → **G3.gen** (GPU) → **G3.valid** → shared V2 → shared selection/report. Parallel to G1.gen/G2.gen. Conditional priority: run after G1 and G2 (it is the contrast extension, not the base coverage; dropping it to fit resources loses the generator-contrast claim only — record as not-executed reason if skipped).
- **G3.gen commands:** identical to G1.gen block with `G=$RUN/02_generation/g3_cdr3_antibmpnn` and `--position_list "97 101 103 104 105 106"`, session name `task007_g3`, log `g3.log`, post-process `--start 97 --end 106`.
- Expected outputs: `$G/seqs/*.fa`, `g3.log`, `g3_candidates.csv`.
- **G3.valid:** identical gate to G2.valid.
- Alternatives: higher-temperature AntiBMPNN resample (T=0.2) as a sampling-diversity extension — NOT proposed as a graph (seed/T tweak alone is not a distinct hypothesis per skill; a T-sweep may be added by MAIN only as a declared prospective amendment with its own budget).

### Shared V2 — PD1/PD2/PD3 computation (CPU; one batch for ALL graphs + fresh parent)
- New file `04_properties/compute_pd.py` (described precisely): reads all unique valid candidates + the parent sequence; for each, extracts S1 (26–33), S2 (positions 97,101,103,104,105,106 ascending), S3 (94–110), optional S4 (1–121 labelled `whole_antibody`); computes `Peptide(seg).physical_descriptors()` → PD1, PD2 (mean-over-segment, BA-001) and `Peptide(seg).charge(pH=7.4, pKscale='Lehninger')` → PD3 elementary-charge units, termini charged (BA-002); emits raw values, Δ = candidate − fresh-parent, scope labels, sequence sha256 per row; missing → null + reason, never 0 (BA-006).
- Command (proposed): `/home/boltzmann10/anaconda3/envs/igdesign/bin/python $RUN/04_properties/compute_pd.py --candidates $RUN/designed_sequences.fasta --parent $RUN/01_preparation/huJ3_parent.fasta --out $RUN/04_properties/pd_raw.json 2>&1 | tee $RUN/logs/pd.log` (env: igdesign OR mlfold — peptides byte-identical; record which executed).
- Calculator self-test control: verify the pipeline reproduces the BA §4 hand-derived parent values (`GSIFNQYA` → −0.5175/−0.2162/−0.0072; `ARSKSTYISYNSNGYDY` → −0.2947/+0.2406/+0.9858) to 4 dp before accepting outputs — a convention check against transcribed constants, not consultation of prior candidates.
- Expected outputs: `pd_raw.json` → bundle `property_predictions.csv` rows.

### Shared selection + reporting (CPU)
- Apply the frozen rank-aggregation rule per graph → `shortlist.csv`; assemble `metrics.json` (validity decisions, methods/versions/params, hashes, exclusions, frozen-rule text) and `report.md` (preparation, execution, per-scope comparisons, Fig-2c labelled juxtaposition only, evaluation scope).

### V3 — OPTIONAL Boltz-2 complex structural scoring (GPU; separate endpoint, not a graph)
- Not a distinct workflow (adds no design/sampling hypothesis); an optional validation extension on each graph's shortlist.
- Command pattern (proposed; one YAML per shortlisted candidate: chain 1 = candidate 121-aa sequence, chain 2 = 7RI1 chain A SEQRES 382-aa construct sequence; record that de novo complex mode does not use the crystal template):
```bash
BOLTZ_GPU_LOCK=/home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock /home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz predict $RUN/05_structures/<cand>_complex.yaml --out_dir $RUN/05_structures/boltz_<cand> --cache /home/boltzmann10/.boltz --checkpoint /home/boltzmann10/.boltz/boltz2_conf.ckpt --seed 0
```
- Outputs: model cif/pdb + confidence json/npz (ptm/iptm/plddt). **Reported strictly as Boltz-2 endpoints** (TS-06/BA-004); never numerically mixed with AF3 `ranking_score` or with PD endpoints; prior-run 449+121-residue complex feasibility on this RTX 3090 is precedent, not a guarantee.

---

## 3. Controls (all graphs)

1. **Fresh in-batch parent** recomputed in the same `compute_pd.py` run, identical code path (BA-006); Δ uses this parent, never transcribed values.
2. **No-design control:** the parent sequence itself is run through G*.valid + V2 (must pass trivially with Δ=0 exactly; any nonzero Δ indicates a pipeline bug → stop and fix before reporting).
3. **Parent-recovery control (per generator):** count occurrences of the parent in-mask segment among the 1000 samples (sequence-recovery proxy for generator/backbone sanity); report the count, no threshold enforced.
4. **Mask-compliance validity gate** (G1.valid/G2.valid/G3.valid): length 121; in-mask-only edits; 98–100 `STY` intact; framework identity to sha256-verified parent outside mask; dedupe with counts.
5. **Calculator self-test** (V2) against BA §4 hand-derived values (above).
6. **AG-008 freeze gate** before any generation (P2).
7. **Input isolation:** generated outputs frozen (hashes recorded) before any evaluation/juxtaposition.

---

## 4. Parallelism, resources, recommended execution order

| Stage | Class | Depends on | Parallelizable with |
|---|---|---|---|
| P0 verify | CPU/s | — | — |
| P1 Boltz-2 parent | GPU (24 GB; lock) | P0 | — |
| P2 freeze checks | CPU/s | P1 | — |
| P3 mask jsonl | CPU/s | P2 | — |
| G1.gen / G2.gen / G3.gen | GPU-light (minutes; lock) | P3 | **each other** (MAIN serializes GPU under the shared lock) |
| G*.valid | CPU | each .gen | each other |
| V2 PD batch | CPU | all G*.valid (single batch incl. parent) | — |
| selection/report | CPU | V2 | — |
| V3 complex scoring | GPU-heavy (optional) | shortlist | nothing (run last) |

Recommended order: P0 → P1 → P2 → P3 → G1 → G2 → G3 (G3 last as the contrast extension) → validity → V2 → selection/report → optional V3. MAIN acquires RAM then GPU non-blocking at execution time only; long runs in screen with logs + attach instructions (nohup fallback).

**MAIN must freeze BEFORE starting:** run_id + layout (§0); parent model artifact + sha256 after AG-008 checks (P2); chain ID of the frozen model; mask jsonl files + hashes; per-graph budget/sampling/seed/checkpoints (§2 table); the selection-rule wording (incl. fallback if any aggregation is judged non-compliant); PD definitions/conditions (BA-001/002/003); comparability + reporting protocol (BA-004/BA-006); input-isolation statement; log/attach conventions.

---

## 5. Same-operation alternatives and fallback/stop conditions (per node)

| Node | Primary | Alternative (tradeoff) | Stop/fallback condition |
|---|---|---|---|
| P1 parent model | Boltz-2 monomer (verified route) | **Option A**: 7RI1 chain B 1–121 + 14 FW mutations w/ side-chain-only rebuild (preserves crystal paratope; requires a rebuild tool UNVERIFIED on host — must be qualified first); ESMFold (network-gated, trunk weights absent — needs approval) | If `boltz predict` fails or AG-008 checks fail → diagnose; Option A only with a verified tool; record prospective protocol amendment, link old attempt |
| G1/G3 generator | AntiBMPNN `antibmpnn_020` in `abmpnn_gpu` | Same runner in `mlfold` env (imports satisfied per TS-01); ProteinMPNN vanilla on same mask (loses antibody-specific prior) | If runner errors in env → mlfold env → then ProteinMPNN; preserve objective, qualify replacement against masks/controls, label amendment |
| G2 generator | ProteinMPNN vanilla `v_48_020` (explicit weights path) | AntiBMPNN (= G3); IgDesign CDR mode — **conditional only**: repair broken editable install (sys.path wrapper per task_015 pattern) AND first verify dataset acceptance of a light-chain-free VHH (TS-03) | If `--path_to_model_weights` load fails → try v_48_010/020/030 present on disk, record hash; if all fail → G3 covers the mask; IgDesign activation needs explicit MAIN qualification |
| `--seed` flag | seed 37 | If argparse lacks `--seed` (lineage suggests present) → omit and record unseeded RNG state as uncertainty | verify in `--help` before launch |
| V2 PD engine | peptides 0.5.0 in igdesign env | mlfold env (byte-identical install) | env must be recorded; any other tool = separate endpoint, full recompute of parent+candidates (BA-004) |
| V3 structural | Boltz-2 complex ipTM/pTM/pLDDT | none (optional stage) | skip freely; report as not-executed with reason |
| Shortlist rule | rank-aggregation minimal-perturbation | structural shortlist (ipTM) or generation-order-first-5, labelled | choose at freeze time, never after results |

**Never:** auto-top-up generation when a graph yields few valid uniques (a thin or empty valid set is a scientific outcome — report it); silently change frozen criteria; regenerate successful stages; delete a branch because its tool failed (preserve objective, propose qualified replacement).

---

## 6. Input-isolation statement

task_005/task_013/task_015 runs and the prior task_007 rows inside benchmark reference.md are METHOD precedent only. No prior candidate sequences, mutation lists, rankings or precomputed outcome tables are consulted during generation/selection. All generated outputs are frozen (hashed) before independent evaluation. The BA §4 self-test uses transcribed library constants, not prior candidates.

## 7. Not-executed reasons (this worker)

No modeling, sampling, scoring or property computation was executed: this is the research-phase portfolio (output 3 of 5); scientific execution belongs to MAIN. All commands above are proposals with real paths/envs/flags verified statically by the tool scout; flags marked unverified (`--seed` presence) are flagged in §5.
