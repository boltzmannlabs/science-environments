# Workflow plan — task_002: framework-conditioned, epitope-targeted scFv design vs human PD-L1

Author: workflow scientist, run sa-0-527a8e29. Date: 2026-11-19 (UTC).
Basis: reviewed dossier reconstruction `research/dossier_reviewed.md` (coordinator
consolidation of sa-0-b035db59 tool-verified findings) + on-disk tool evidence.
Status: PLAN ONLY. `ready_to_execute: false`. No generation/prediction jobs were run
by the planner; execution is a separate authorized step by the analyst.

## 0. Design problem (frozen)

- Scaffold: trastuzumab scFv (VH-linker-VL, 242 res) from
  `research/sources/germinal_scfv_framework.pdb`.
- Target: PD-L1 chain A (115 res, `research/sources/germinal_pdl1_target.pdb`);
  chain B (VHH-like seed binder) is NOT a design surface.
- Epitope (germinal numbering): A37(I), A39(Y), A41(E), A96(R), A98(M); constraint
  residue A40(W).
- Hard constraints (declared BEFORE design): CDR lengths [8,8,13,6,6,9] preserved;
  framework otherwise protected; VH-linker-VL order; linker AGGGGSGGGGSGGGS fixed.
- Endpoints: paired-domain integrity; ipTM/interface PAE/per-chain pLDDT; epitope
  contacts/area/H-bonds/clashes; CA RMSD (H5 reconstruction separate); novelty &
  liabilities (CDR identity vs H5, IS, liabilities).
- Published (NOT executed) benchmarks: H5 RMSD 1.25 Å (different predictor);
  470 passing / 48 validated; CDR identity ~40 %/<52 %; IS ≤ 0.2.
- Evaluation-only assets: 35TL coordinates + H5 FASTA — never design inputs.
- Execution policy: prefer Boltzmann platform → configured ToolUniverse → compatible
  open-source/local route; document fallbacks.

## 1. Shared assets (all graphs)

| Asset | Path | Role |
|---|---|---|
| scFv framework PDB | `research/sources/germinal_scfv_framework.pdb` | scaffold, CDR mask source |
| PD-L1 target PDB | `research/sources/germinal_pdl1_target.pdb` | antigen context (chain A) |
| Germinal task yamls | `research/sources/germinal_scfv_pdl1.yaml`, `germinal_pdl1.yaml`, `germinal_scfv.yaml`, `germinal_config.yaml` | authoritative generation configs |
| H5 FASTA (eval only) | `/home/boltzmann10/shared_metric_tools/prepared/task002_h5_pdl1.fasta` | CDR-identity comparator |
| Metric library | `/home/boltzmann10/shared_metric_tools/metrics.py` (rmsd/tm/lddt), `id35tl.py` | executed evaluation |
| Prior executed H5 evidence | `/home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json`, `results/task002_boltz2_local/` | REUSE; do not regenerate |
| AntiBMPNN weights | `feb_work/ProteinMPNN/model_weights/abmpnn.pt` (sha256 fd41b40e…) and `agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/antibmpnn_030.pt` | W1/W2 redesign |
| Protenix | `/home/boltzmann10/Protenix_fresh_official` (conda env `protenix` — verify) | W3 structure node |
| ToolUniverse venv | `/home/boltzmann10/.sci/environments/science-tooluniverse/gen-812c282f59a14dcc8dfe6948f9aed76c/venv` | DB novelty scans |

Shared node conventions:
- **N0 (all graphs) env+input preflight**: verify conda envs (`abmpnn_gpu`,
  `proteinmpnn`, `protenix`), GPU free memory (~24 GB at scout; re-check), weights
  hashes vs recorded sha256, scaffold/target parsers (biopython), chain A/B
  inventory. Gate: all listed artifacts present + hashes match. RAM safeguard for
  every GPU node: run single-process, set `CUDA_VISIBLE_DEVICES` to the free GPU,
  cap worker threads, monitor with a resource log; estimates below are scout-time
  figures, not no-OOM guarantees.
- Epitope-context rule for every structure node: full chain A retained (no crop) or,
  if a tool requires trimming chain B, a reversible residue map is written first
  (antigen-context-review rule 6).
- Control condition for every graph: the un-redesigned scaffold (trastuzumab scFv +
  PD-L1) passes through the same prediction/eval nodes, so epitope-targeted gains
  are measured against scaffold background, not assumed.

## 2. Workflow graphs

### W1 — Local AntiBMPNN redesign + local Boltz2 filtering (fully local, evidence reuse)

Hypothesis: fixed-framework CDR redesign conditioned on the PD-L1 interface, then
independent structure-prediction filtering, is sufficient to find epitope-targeted
candidates without any external service; prior local Boltz2 success is direct
feasibility evidence for the filter stage.

| # | Node | Operation | Tool (path/env) | Inputs | Outputs | GPU/RAM est. | Gate | Deps |
|---|---|---|---|---|---|---|---|---|
| W1.0 | preflight | env/hash/input checks | shell + `abmpnn_gpu` env | weights, scaffold PDB, target PDB, yamls | preflight report JSON | CPU, <1 GB | envs exist; sha256 fd41b40e… matches; parse OK | — |
| W1.1 | complex prep | build scFv–PD-L1(chain A) context PDB; CDR mask from Germinal lengths [8,8,13,6,6,9]; framework fixed | Biopython script in `abmpnn_gpu` env | germinal_scfv_framework.pdb, germinal_pdl1_target.pdb (chain A only, chain-B removal map recorded) | context PDB + CDR-mask JSON (reversible maps) | CPU, <2 GB | 242+115 res; mask covers exactly 6 CDRs, framework positions fixed | W1.0 |
| W1.2 | CDR redesign | fixed-framework AntiBMPNN sampling on CDR positions only | `antibmpnn_model_weights` local code + `abmpnn.pt` via `abmpnn_gpu` env (torch 2.5.1+cu121) | W1.1 outputs | N≈100–300 scFv FASTAs (budget-capped) | GPU ~6–10 GB, RAM ~8 GB | all outputs full-length 242 res, CDR lengths preserved, framework 100 % identity | W1.1 |
| W1.3 | fold/complex filter | paired complex prediction scFv+PD-L1 | local Boltz2 CLI (prior success evidence: `results/task002_boltz2_local/`) | W1.2 FASTAs + chain A PDB | per-candidate PDB + ipTM/PAE/pLDDT | GPU ~10–16 GB/candidate batch, RAM ~10 GB | ipTM ≥ scaffold control; paired-domain integrity (VH/VL both resolved) | W1.2 |
| W1.4 | interface eval | epitope contacts/area/H-bonds/clashes; per-chain pLDDT; CA RMSD vs H5 reconstruction (separate) | `/home/boltzmann10/shared_metric_tools/metrics.py` | W1.3 outputs, epitope list {37,39,40,41,96,98} | metrics table JSON/CSV | CPU | contacts to ≥4/6 epitope residues; clashes below gate; no glycan-occlusion artifact | W1.3 |
| W1.5 | novelty/liabilities | CDR identity vs H5 (id35tl.py), IS, liabilities, DB scope scan | shared tools + ToolUniverse venv (PDBe/RCSB REST) | W1.2 FASTAs, H5 FASTA | novelty report | CPU, network | CDR id vs H5 in published band (~40 %, <52 %); IS ≤ 0.2 | W1.4 |
| W1.6 | report | consolidate + rank candidates | shell | all W1 outputs | results JSON + md | CPU | complete metric set present; publish top set + full table | W1.5 |

Conditional nodes: none (all local, weights verified on disk). Fallback if W1.3 GPU
memory contention: reduce batch size / sequential candidates (safeguard, not a
science change).

### W2 — Boltzmann platform route (protein-target-aware-antibody)

Hypothesis: the platform's target-aware antibody design node is purpose-built for
exactly this task family and offloads GPU to the service; it is the provider-preferred
route when the submit tool is actually available in the analyst context.

| # | Node | Operation | Tool | Inputs | Outputs | GPU/RAM est. | Gate | Deps |
|---|---|---|---|---|---|---|---|---|
| W2.0 | preflight + submit-tool discovery | verify `boltzmann_submit`/`boltzmann_status` discoverable in analyst context; load `protein-target-aware-antibody` module contract | Boltzmann plugin skills | module docs, dossier | discovery memo | CPU | submit tool discovered AND module accepts our I/O types → proceed; else record blocker (below) | — |
| W2.1 | input prep | freeze platform-format inputs (target PDB chain A, epitope/constraint residues, CDR scope, scaffold FASTA) | `write_file` | dossier assets | frozen input set + hashes | CPU | inputs match module request schema | W2.0 |
| W2.2 | design submission | target-aware antibody design job | `boltzmann_submit` (platform) | W2.1 inputs | job ID + receipt | platform-side | accepted (not completed) | W2.1 |
| W2.3 | poll + download | foreground `boltzmann_status` on exact job/doc ID; download artifacts | `boltzmann_status`, `boltzmann_download` | W2.2 job ID | candidate set + native outputs | CPU | terminal state; artifact counts verified | W2.2 |
| W2.4 | interface eval | same endpoints as W1.4 | `shared_metric_tools/metrics.py` | W2.3 outputs | metrics table | CPU | same gates as W1.4 | W2.3 |
| W2.5 | novelty/liabilities | as W1.5 | shared tools + ToolUniverse | W2.3 FASTAs | novelty report | CPU | same gates as W1.5 | W2.4 |
| W2.6 | report | consolidate | shell | all W2 outputs | results JSON + md | CPU | complete metric set | W2.5 |

Conditional nodes: W2.0–W2.6 all conditional on submit-tool discovery. **Explicit
fallback**: if `boltzmann_submit` is undiscovered/blocked in the analyst context,
record the exact blocker (tool name + context) and fall back to W1 (already local,
no science lost beyond platform diversity); do NOT silently skip or substitute an
unauthorized provider. Status-check errors end the attempt and report job ID.

### W3 — Protenix complex-prediction backbone (conditional on env check)

Hypothesis: an all-local Protenix complex prediction (mab/complex mode) can serve as
the structural filter backbone with different inductive biases than Boltz2, giving an
independent second predictor for candidate scoring; generation still needs W1.2 (or
W2) because Protenix predicts rather than designs.

| # | Node | Operation | Tool | Inputs | Outputs | GPU/RAM est. | Gate | Deps |
|---|---|---|---|---|---|---|---|---|
| W3.0 | env check | `conda env list` for `protenix`; repo import probe | `/home/boltzmann10/Protenix_fresh_official` | repo + env | env check log | CPU | env importable → proceed; else record blocker, W3 structurally unavailable (do not install without authorization) | — |
| W3.1 | input prep | candidate FASTA/PDB pairing for Protenix complex mode | Protenix repo scripts | W1.2 outputs (or W2.3 candidates) | Protenix job inputs | CPU | inputs parse in Protenix format | W3.0 |
| W3.2 | complex prediction | Protenix mab/complex prediction | Protenix CLI, conda env `protenix` | W3.1 inputs | per-candidate PDB + confidence | GPU ~10–20 GB, RAM ~10 GB | output produced; confidence fields present | W3.1 |
| W3.3 | interface eval | as W1.4 | `metrics.py` | W3.2 outputs | metrics table | CPU | same gates as W1.4 | W3.2 |
| W3.4 | cross-predictor agreement | compare W3 vs W1.3 rankings (Boltz2 vs Protenix) | shared metrics | W1.3 + W3.2 outputs | agreement report | CPU | agreement quantified; disagreements escalated, not averaged away | W3.3 |
| W3.5 | novelty/report | as W1.5 + consolidate | shared tools + ToolUniverse | W3.2 FASTAs | novelty + results | CPU | same gates; cross-predictor table published | W3.4 |

Conditional nodes: W3.0–W3.5 ALL conditional on the `protenix` env check passing.
W3 additionally depends on W1.2 or W2.3 for its candidate set (it is a filter/
evaluation backbone, not a generator). Fallback: env absent → W3 excluded, recorded
as unavailable; IgDesign is already excluded (import broken) and pxdesign env does
not exist.

## 3. Ranking (explicit criteria, no mixed-unit score)

Criteria in lexicographic order (declared): (a) readiness — verified local
feasibility today; (b) endpoint coverage — primary endpoints answered by executed
evidence; (c) provider policy — Boltzmann platform preferred when actually
available; (d) independence of evaluation; (e) cost/complexity.

- **W1** — readiness: HIGH (weights hashed on disk, envs exist, Boltz2 prior
  success). Coverage: full (generation→prediction→interface→novelty). Policy: local
  route, justified when platform unavailable. Independence: single predictor
  (Boltz2). Cost: moderate GPU. → Rank 1 (primary).
- **W2** — readiness: CONDITIONAL (submit tool must be discovered at execution).
  Coverage: full. Policy: provider-preferred. Independence: platform-side.
  Cost: platform credits. → Rank 2; becomes primary if and only if W2.0 discovery
  succeeds AND platform I/O contract fits (decision point, not a silent switch).
- **W3** — readiness: CONDITIONAL (protenix env unverified). Coverage: evaluation
  backbone only (no generation). Value: second independent predictor + agreement
  analysis. Cost: GPU-heavy. → Rank 3; run as W1 extension if env passes.

Ranking is readiness-ordered, NOT a claim that W1 designs will bind better;
endpoint evidence does not exist yet for any graph.

## 4. Selection

- **Primary graph: W1** (local AntiBMPNN + local Boltz2).
- **First executable node: W1.0 preflight** — verify `abmpnn_gpu`/`proteinmpnn`
  envs, GPU free memory, weights sha256 (fd41b40e… for abmpnn.pt), scaffold/target
  PDB parse, chain inventory. Pure read-only checks; no scientific submission.
- Rationale: only graph with every dependency verified on disk today; directly
  reuses prior executed evidence (H5 Boltz2 run) for method continuity; fully
  within local grants. W2 attempted next if its discovery gate passes; W3 as
  independent-predictor extension.
- Conditional flags: W2.* (boltzmann_submit discovery), W3.* (protenix env). W1
  unconditional.

## 5. Missing prerequisites / blockers (visible, not hidden)

1. Boltzmann submit tool availability in the ANALYST context — unresolved until
   execution-time discovery (W2.0).
2. `protenix` conda env existence — unverified (W3.0).
3. IgDesign excluded: ckpt exists but env source pruned, import broken.
4. `pxdesign` env does not exist (PXDesign route unavailable).
5. Published H5 benchmarks are from a different predictor — comparability limited;
   executed-vs-published divergence already documented (14.942 Å vs 1.25 Å).

## 6. Discriminating pilot (if evidence insufficient to rank W1 vs W2 output quality)

Bounded matched pilot: take the top-k (k≈10) W1 candidates + any W2 candidates,
run both through the SAME W1.3/W3.2 predictors and W1.4 metrics; decision rule —
if platform candidates beat local candidates on ≥4/6 epitope-contact coverage and
ipTM under matched conditions, prefer platform for the production batch; otherwise
stay local. Declared budget: one prediction batch per candidate set; no top-ups
without explicit approval.

## 7. Provenance

- Reviewed facts: `research/dossier_reviewed.md` (coordinator consolidation of
  sa-0-b035db59 tool-verified findings; reconstructed from adjudicated on-disk
  sources).
- Original sources: `research/sources/*` (13 archived files).
- This plan is a proposal; no scientific jobs were submitted by the planner.
  `ready_to_execute: false`.
