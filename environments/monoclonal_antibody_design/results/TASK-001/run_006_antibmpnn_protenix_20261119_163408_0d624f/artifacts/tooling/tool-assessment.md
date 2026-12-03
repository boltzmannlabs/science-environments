# Tool Assessment — task_001_her2_trastuzumab_interaction_optimization

Trastuzumab-derived paired VH/VL redesign vs human HER2 ECD; reference complex PDB 1N8Z. Assessment date: 2026-11-19 (UTC). Prepared by antibody-tool-evidence-scout (subagent run sa-1-1cba7577) for coordinator monoclonal-antibody-design (parent sa-0-46756490).

Scope: research/verification only. No heavy inference run, no scientific jobs submitted. All statuses below are **install/contract verifications**, not execution tests.

Machine-readable record: `tool-assessment.json` (same directory; schema-validated).

---

## 0. Provider policy (frozen)

- Execution provider: Boltzmann plugin (active in the entry session) via tool_search/tool_describe/tool_call → boltzmann_submit/status/upload/download. Registered method name **`Stability-Binding DDG`** (job `stability-binding-ddg`); legacy names StabDDG/Boltz2-as-alias rejected for that job.
- Open-source/local tools within existing grants; **no new software installation authorized** in this pass.
- This subagent context has **no Boltzmann tool_search/tool_call bridge** — catalog facts were verified against the freshest on-disk plugin contract catalog (see §2, S3) and must be live-checked by an equipped worker before submission.

## 0.1 Corrections to inherited environment facts (verified 2026-11-19)

| Claimed (inherited) | Actual (verified) |
|---|---|
| PXDesign pipeline at `/home/boltzmann10/Dileep_kumar/PXDesign/` | **Path does not exist.** PXDesign service code exists at `/home/boltzmann10/agent_sci_boltpro_errors_tools/pxdesign` (Dockerfile, download_tool_weights.sh, main.py) — **no downloaded weights found** on quick scan (only the download script). |
| Conda env `pxdesign` | **Does not exist.** Not in `conda env list`. The envs that exist and matter: `abmpnn_gpu`, `stabddg`, `igdesign`, `mlfold`, `proteinmpnn`, `rl_igfold`, `rl_biophi`, `gearbind`, `deeprank-ab`, `protenix_fresh`, `admet3090` (many more; 60+ envs total). |
| task_009 AntiBMPNN adapter at `/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist` | **Path does not exist.** Actual adapter: `/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/code/task009_antibmpnn_local_v3.py` (snapshot S1). It targets the service at `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn` (snapshot S2), which **does** contain AntiBMPNN weights `antibmpnn_000–100.pt` (11 checkpoints × ~20 MB). |
| "weights under PXDesign" | No PXDesign weights verified anywhere; AntiBMPNN weights are under the antibmpnn service dir (above). PXDesign is **setup_required** (weights not downloaded). |

## 0.2 Resource snapshot (evidence/env-and-install-inspection.txt)

RTX 3090 24 GB: 9 MiB used / 24116 MiB free at check time; 40 CPU cores; 21 GB RAM total, ~11 GB available. Occupancy varies — every workflow must include a pre-run `nvidia-smi` memory check and batch-size cap.

---

## 1. Capability coverage summary

| Capability | Tools | State |
|---|---|---|
| A. Candidate generation (CDR redesign on fixed 1N8Z framework) | boltz-plugin AntiBMPNN; local AntiBMPNN adapter v3 + weights; agcdr_diff (plugin); epitope_abgen (plugin) | **covered** (two+ independent routes: plugin-remote and local-GPU) |
| A2. Candidate generation (de-novo-pose family, secondary/distinct workflow) | boltz-plugin boltzgen (antibody protocol **non-executable via this field set** per catalog note), ppiflowantibody | **conditional** |
| B. Structure prediction (paired VH/VL; Fab–HER2 complex) | Boltz2 plugin job; local IgFold (rl_igfold env, imports OK); Protenix 2.0.0 (protenix_fresh env, editable install); ESMFold via base `esm 3.2.3`/igdesign env | **covered** (remote + local fallbacks) |
| C. Interaction/complex scoring | boltz-plugin `stability-binding-ddg`; local Prodigy service code (no weights needed — distance-based); DeepRank-AB, GearBind (envs present, weights unverified); **no PyRosetta/Rosetta** → **REF15/REU (benchmark endpoint) not locally computable** | **conditional** |
| D. Numbering/annotation | ANARCII 2.0.5 (base py3.12) + 2.0.8 (mlfold env) | **covered** |
| E. Developability/liability screens | antibody_properties suite (Aggrescan3D, BioPhi-Sapiens, PolyXpert, heavy/light pairing models, DeepSp descriptors, deepStabP, deepViscosity); local scripts (biophi import currently broken in rl_biophi — editable install path lost) | **conditional** |

---

## 2. Boltzmann plugin catalog facts (from freshest on-disk catalog, 2026-11-19, 482814 bytes)

Catalog: `/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json` — extracts in `sources/S3_boltzmann_catalog_extracts.json` (sha256 dd2af0f4…).

| Job (exact name) | Module | Required fields | Notes |
|---|---|---|---|
| `stability-binding-ddg` ("Stability-Binding DDG") | protein-optimization | `sequence`, `chain`, `mutations`, `num_mutations` (all value-type); `pdb_path` optional file | Mutations as 1-based positions/ranges; `num_mutations` is a **string** in the public payload; experiment name → top-level `experimentName`, never `experimentData.job_name`. |
| `AntiBMPNN` | protein-target-aware-antibody | `input_path` (file), `chains_to_design`, `generation_count` | Optional `residue_positions_to_design`. Known trap (task_009): domain classification runs over EVERY chain in the uploaded complex; HER2 ECD is Ig-like → deterministic `Expected exactly one heavy/VHH domain … detected 0` rejection risk for complex uploads; the documented local-replica fallback exists (S1). |
| `agcdr_diff` | protein-target-aware-antibody | `antibody_pdb_path`, `antigen_pdb_path` (files), `num_samples`, `num_steps` | Separate antibody/antigen PDBs in same coordinate frame; does not dock. |
| `epitope_abgen` | protein-target-aware-antibody | none hard-required; `input_path`/`complex_pdb_path`, `epitope_residues` as plain `["A:23",…]` strings, `mask_cdrs` scalar string, `max_tokens` int 32–416 | Documented worker-side crash modes (exit 2 with `--min-finite-coordinate-rate 1.0`; 404-no-output limbo). Keep agcdr_diff alternative lane. |
| `Multimer_Structure_Prediction` | protein-structure-prediction | `input_path` (value) | For Fab–HER2 complex prediction. |
| `Protein_Structure_Prediction` | protein-structure-p-adiction module | `input_csv` (file), `property_name` | Monomer route. |
| `Boltz2` | protein-structure-prediction | none hard-required; `Protein_Sequences` etc. value fields | Shared stage-0 reference positioning candidate when no experimental complex exists — **not needed here**: 1N8Z experimental complex exists. |
| `Prodigy` | protein-toolbox | `input_path` (file), optional `chain_list` | ΔG-style interface score from complex PDB. |
| `Antibody_Numbering` | protein-toolbox | `dataPath` (file), `property_name`; optional `scheme` | Remote numbering alternative to local ANARCII. |
| `Antibody_Prediction` | protein-property-prediction | `dataPath`, `scheme`, `property_name`; optional `Epitope` | Developability property prediction route. |
| `boltzgen` | protein-generative-design | `protocol`, `file_path`, `protein_id`, `sequence_len`, `num_designs`, `budget`, `cyclic` | Catalog pitfall: antibody protocol "not available through this field set alone" → **non-executable as-is**; excluded from primary workflows. |
| `ppiflowantibody` | protein-generative-design | `antigen_pdb`, `framework_pdb`, `antigen_chain`, `heavy_chain`, `light_chain`, `samples_per_target`, `task_name` | Alternative de-novo CDR generation on user framework — distinct-workflow candidate. |

Unavailable catalog entries (no executable contract): `create_library`, `Deepcodon`, `Formulation_Search`, `fragments`, `Interactive Builder`, `QM_MM_SPE`, `toxic_screening`.

No tool in this catalog exposes a REF15/REU Rosetta score; the benchmark endpoint (Ab-SELDON REF15, REU, lower-better) has **no matched remote tool** — comparability decision needed at evaluation time (see §5).

## 3. Local tools (verified)

### Generation
- **Local AntiBMPNN (adapter v3 + service + weights)** — `available_unverified`→`verified_for_inputs` pending a 1-sample smoke test. Service code `/home/boltzmann10/agent_sci_boltpro_errors_tools/antibmpnn` (antibmpnn_service.py snapshot S2); weights `antibmpnn_000–100.pt` (11 ckpts, ~20 MB each, dated Aug 19). Env `abmpnn_gpu`: torch 2.5.1+cu121, CUDA available. Adapter v3 (S1) encodes the fixes for the two documented pitfalls: keyed-bulk ANARCII (`numberer.number(<keyed map>, scfv=True)`), pre-inference H/L assertion, only known antigen chain marked fixed-context. 121-aa heavy-chain output handling was a task_009 result-crop behavior, not in adapter code — re-verify on first HER2 output. GPU fit: small (~20 MB weights), trivially fits 24 GB; cap batch anyway.
- **PXDesign** — `setup_required`: code present, no weights, no env, referenced docs describe a Docker/ByteDance pipeline for de-novo binders (not Fab CDR redesign). Excluded from primary workflows; not recommended for this task's fixed-framework objective.
- **diffab env** — exists but site-packages has no diffab package (env is a generic py3.8/OpenMM env); DiffAb **not installed**. (ToolUniverse-local `Agcdrdiff_data` dir exists but no verified install.)

### Structure prediction (local)
- **IgFold 0.4.0** (`rl_igfold`, imports OK; ANARCII 2.0.5 co-installed) — antibody-specific Fv predictor; ideal for paired VH/VL variant structures. Weights auto-download on first run (network required — flag as conditional).
- **Protenix 2.0.0** (`protenix_fresh`, editable install) — complex prediction; heavier GPU user; needs memory check + batch cap; weights status unverified.
- **ESMFold** via base `esm 3.2.3` / igdesign `esm 3.2.1` — monomer fallback; no complex mode.
- **mlfold env** — ANARCII 2.0.8 + esm; auxiliary.

### Interaction scoring (local)
- **Prodigy service code** (`agent_sci_boltpro_errors_tools/prodigy`) — present; Prodigy is parameter/distance-based (no large weights); env resolution needed at run time.
- **DeepRank-AB** (`deeprank-ab` env, editable 0.1.0) and **GearBind** (`gearbind`/`gearbind_gpu` envs; gearbind has fair-esm 0.4.2) — installed; **model weights unverified** → conditional.
- **PyRosetta/Rosetta: absent** (only `pyrosetta_help` 0.5.9 in admet3090). **REF15 REU cannot be computed locally.** This is the single biggest endpoint-matching gap: the benchmark's published numbers are REF15 (Rosetta) scores; any local/plugin scorer (Prodigy ΔG, DeepRank-AB, GearBind, DDG methods) produces a *different* score definition → all benchmark comparisons must be marked **non-comparable numerically**, used only as qualitative controls, exactly as the benchmark reference itself instructs ("Different scoring conditions must be labelled non-comparable").

### Numbering
- **ANARCII** — base 2.0.5 (py3.12) and mlfold 2.0.8. Known pitfall verified in S1: `number([seq])` plain-list calls return keyed mappings, not domain records → zero domains detected; must mirror the service's keyed bulk call shape. Also remote `Antibody_Numbering` plugin job as alternative.

### Developability
- **antibody_properties suite** at `agent_sci_boltpro_errors_tools/antibody_properties`: aggrescan3d (with third-party source+models), biophi_sapiens (third-party BioPhi source), polyxpert (model_download dir), heavy_light_pairing (immunomatch/lichen/pabt5), deepsp_descriptors, deepstabp, deepviscosity. Verification level: directory/service-code presence + Dockerfiles; **no per-model weight audit** → conditional. `rl_biophi` env's `import biophi` currently fails (editable path lost) — use the service dir copy or fix env if needed.
- Plugin `Antibody_Prediction` job — remote alternative for property screens.

## 4. Best-fit workflow roles (scientifically distinct routes)

1. **W1 fixed-framework CDR sequence redesign (primary)**: 1N8Z Fab–HER2 prepared complex → plugin AntiBMPNN (`chains_to_design` H/L; CDR positions via `residue_positions_to_design`) → structure per variant (plugin Multimer/Boltz2, local IgFold fallback) → matched scoring (`stability-binding-ddg` on WT vs mutants; Prodigy interface score) → ANARCII numbering → developability screens. Local AntiBMPNN adapter+weights is the GPU-local twin if the plugin upload path hits the Ig-fold classifier rejection (known deterministic trap with HER2 ECD Ig-like domain).
2. **W2 CDR backbone regeneration**: split 1N8Z into antibody/antigen PDBs (same frame) → `agcdr_diff` → per-candidate AntiBMPNN sequence design → same evaluation ladder. `epitope_abgen` as same-operation alternative with documented payload traps (`epitope_residues` plain chain-qualified strings; `max_tokens` 32–416; crash/404 modes; framework RMSD void-output check mandatory).
3. **W3 framework-guided de-novo CDR graft**: `ppiflowantibody` on trastuzumab framework + HER2 antigen → evaluation ladder. Distinct generation paradigm (flow-based, no reference CDR placement), still fixed trastuzumab framework → satisfies "retain reference binding region/paired domains".
4. All routes share the evaluation ladder: matched WT/candidate preparation → identical score definitions → rank eligible nonduplicate pairs; benchmark REF15 numbers stay comparison-controls-only (non-comparable to any local/plugin score).

## 5. Unresolved comparisons / blockers for coordinator

1. **REF15 endpoint gap**: no local Rosetta/PyRosetta and no plugin REF15 job → new-run scores cannot be numerically compared to Ab-SELDON published REU. Options: (a) report as non-comparable qualitative controls (benchmark's own instruction), or (b) request PyRosetta install authorization (out of current grant). Decision needed.
2. **Live plugin contract check**: this subagent lacks the tool bridge; an equipped worker must confirm the on-disk catalog matches the live service before first submission.
3. **AntiBMPNN 1N8Z-complex classifier rejection**: deterministic per task_009 evidence; plan the local-replica lane (S1 pattern) as designed alternative, or use separated antibody-only PDB for design and rebuild complex after.
4. **DeepRank-AB / GearBind weights** unverified; IgFold first-run weight download needs network; Protenix weights unverified.
5. **PXDesign**: not usable as claimed (no env/weights) — removed from candidate set.
6. biophi import broken in `rl_biophi`; use service-dir copy.
7. developability models are author-reported metrics without independent HER2-matched validation — use as screens, not ranking evidence.

## 6. Sources & evidence artifacts (all under this tooling/ directory)

- `sources/S1_task009_antibmpnn_local_v3.py` — sha256 2a23a53efe511bd0d6a278d20b2a9e8fb16085e3b1ab42f0a2acaae4cf5d7292
- `sources/S2_antibmpnn_service.py` — sha256 6a6e2c735ae051331c5062af0f00455bfed20cb99c56c3bc97b0d9153756fb3e
- `sources/S3_boltzmann_catalog_extracts.json` — sha256 dd2af0f4515dc0baec061e989fb87e6e460988eadf88b3a4782a6276ce842629
- `sources/S4_benchmark_reference.md` (copy of benchmark reference; Ab-SELDON REF15 REU table)
- `evidence/env-and-install-inspection.txt` — sha256 3010a077b85f4c8a53242df9e965fd686373dbcd2df4e3f9d3f6d174e4bccfe8
- `evidence/hashes.txt`
- `tool-assessment.json` — schema-validated record (schema: antibody-tool-evidence-selection/references/tool-assessment.schema.json, v1.0)

External provenance (not fetched, cited from task/benchmark files): PDB 1N8Z; Ab-SELDON JCIM 2026 doi:10.1021/acs.jcim.5c01924 (+ SI, Zenodo 15803983); UniProt P04626 (HER2).
