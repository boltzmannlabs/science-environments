# Tool Discovery — task_002 PD-L1 epitope-targeted scFv design (w_tool_discovery)

Phase: research/readiness (no scientific execution, no submissions, no installs).
Campaign: fresh_mab_campaign_20261120T071458Z · Task: task_002_pdl1_epitope_targeted_scfv_design
Prepared by: antibody-tool-scout-v2 (subagent run sa-1-684d7317), 2026-11-20.
Source order (user set no explicit choice): **Boltzmann → ToolUniverse → open source**. MAIN owns all scientific execution; readiness below is discovery evidence only — only actual MAIN input qualification establishes execution state.

## 1. Metadata inspected (actual files)

| Source | Path (under `/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/`) | State | Entries | sha256 |
|---|---|---|---|---|
| Boltzmann canonical | `catalog/tool_catalog.boltzmann.json` | installed_catalog_only (schema v2, canonical; from `Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json`) | 130 | 3954a6642bc5bbdb81d8cef0e64f8be097d09df87ff606efb2da4fd7572f27c0 |
| ToolUniverse | `catalog/tool_catalog.tooluniverse.json` | installed_metadata_only | 3028 | 6206ba4d5da724de957eadcb78169f5282199f653f0a526b3d114de37a2dad0e |
| MAIN session | `catalog/tool_catalog.main_session.json` | not_supplied | 0 | 3325f295403aeb2507a48c553db961e60256bc5de7602f8155345b79ec18be03 |
| Combined index | `catalog/tool_catalog.json` | index of the three above | — | — |
| Session snapshot | `task_002_pdl1_epitope_targeted_scfv_design/intake/tool_catalog_session.json` (+ `.main_session.json`) | captured_session_snapshot, 2026-11-20T07:17:40Z; 25 generic agent entries (browser, clarify, delegate_task, terminal, web_*, tool_search/describe/call, boltzmann deferred connectors) | 25 | 8aa4c5099a64d135cd6114fb68a959da3b0acc3d8e6299317f88dbd5016a3408 (main_session file) |

Boltzmann diagnostics throughout are `source_documented … historical evidence, not a current service check` → every Boltzmann tool below is **available-unverified** until MAIN qualifies inputs live. Absence of live bridges in this subagent session (snapshot lists `unavailable_sources: boltzmann, tooluniverse`) does not mean MAIN lacks them; deferred `boltzmann_submit/status/upload/download/fetch_tool_log` connectors exist in the snapshot for MAIN-side use.

Local verified evidence (reused, not regenerated; all paths confirmed to exist 2026-11-20): `Protenix_fresh_official/` (repo incl. `checkpoint/`), AntiBMPNN weights `feb_work/ProteinMPNN/model_weights/abmpnn.pt` and `agent_sci_boltpro_errors_tools/antibmpnn/antibmpnn_model_weights/antibmpnn_030.pt`, conda envs `abmpnn_gpu` + `proteinmpnn` present; `shared_metric_tools/metrics.py` (rmsd/tm/lddt), `shared_metric_tools/id35tl.py` (CDR identity); prior evidence `shared_metric_tools/results/task002_h5_rmsd.json`. Hardware at check: RTX 3090 24 GB (9 MiB used — free), ~13 GB RAM free, 375 GB disk. IgDesign import broken = unavailable.

## 2. DESIGN tools — framework-conditioned CDR/sequence design vs PD-L1 epitope

Primary operation: keep trastuzumab scFv VH-linker-VL framework, redesign CDRs against PD-L1 V-like-domain epitope.

### 2.1 Selected (Boltzmann, tier 1)

**D1. `epitope_abgen` — Target-Aware CDR Designer / Epitope-Conditioned Antibody Generation (module protein-target-aware-antibody)** — best task fit: epitope-residue-level conditioning + paired H/L framework + CDR masking.
- Readiness: available-unverified (contract source_documented; see blocker B1).
- Inputs (anyOf: `input_path` .pt/ZIP — currently blocks submission per contract note — OR the 10-field PDB route): `antigen_pdb_path`, `antibody_pdb_path`, `mask_cdrs` ∈ {hcdr3, heavy_cdrs, all_cdrs}, `heavy_chain_id`, `light_chain_id`, `antigen_chain_ids` (JSON array), `epitope_residues` (chain-qualified "C:23" strings), `samples_per_task` 1–16 (default 4), `seed` 0–4294967295 (default 2026), `max_tokens` 32–416 (default 384).
- Output: CDR backbone conformations + reports; **sequence design is a separate step** (pair with D5).
- Arguments to freeze (task): `mask_cdrs=all_cdrs` (task targets full scFv paratope; heavy_cdrs as cheaper variant), epitope_residues = reviewed PD-L1 V-like-domain epitope list (from antigen dossier, chain-qualified), H/L chain IDs matching the prepared framework PDB, `max_tokens=384`, `samples_per_task` 4–16 per budget, fixed `seed` recorded per run.
- Pitfall: inputs must be same-coordinate-frame structures (tool does not dock); scFv must be presented as paired chains per H/L chain IDs.

**D2. `ppiflowantibody` — PPI Flow Antibody (protein-generative-design)** — paired H+L CDR backbone generation guided by antigen hotspots.
- Readiness: available-unverified.
- Inputs: `antigen_pdb`, `framework_pdb` (framework-only, **IMGT numbering, CDR residues deleted leaving numbering gaps** H1,H2,H3,L1,L2,L3; wrapper detects integer jumps, no insertion codes), `specified_hotspots` ("A23,A24" — no colon), `antigen_chain` (default A), `heavy_chain`/`light_chain` (defaults H/L), `cdr_length` (default "CDRH1,5-12,CDRH2,4-17,CDRH3,5-26,CDRL1,5-12,CDRL2,3-10,CDRL3,4-13"), `samples_per_target` (default 5), `task_name="antibody"`.
- Output: ZIP of antibody–antigen PDBs + sample_metrics.csv; needs sequence design + evaluation after.
- Arguments to freeze: hotspots from reviewed epitope; CDR length ranges matched to trastuzumab CDR lengths (keep near-germline lengths; task constraint: CDR identity 40% floor / <52% ceiling vs H5 argues for constrained lengths); framework prep spec (IMGT, gap-only-CDR) is a required pre-step.
- Extra prep cost vs D1 (framework PDB surgery), but no pending-job baggage.

**D3. `rfdiffusion_proteinmpnn` — RF-Antibody (protein-target-aware-antibody)** — full RFantibody motif-scaffolding workflow + ProteinMPNN.
- Readiness: available-unverified.
- Inputs: `antibody_pdb_path` (framework), `antigen_pdb_path`, `num_sequences` (default 10), `antibody_type` ∈ {antibody, nanobody} → "antibody".
- Output: ZIP of ProteinMPNN-stage outputs (sequences + structures + metrics).
- Fit note: strongest for H3 grafting/motif scaffolding; framework preservation is less surgical than D1/D2 (documented RFdiffusion behavior; verify framework retention in outputs). Selection rank 3.

**D4. `agcdr_diff` — AgCDR-Diff (alias "Antibody RFD3")** — CDR backbone resampling conditioned on antibody–antigen complex.
- Readiness: available-unverified.
- Inputs: `antibody_pdb_path`, `antigen_pdb_path` (same coordinate frame, pre-positioned), `num_samples` 1–100, `num_steps` 2–100 (50 standard).
- Fit: no explicit epitope-residue conditioning (uses whole complex context) and requires a pre-docked placement → rank 4 / fallback for D1.

**D5. `AntiBMPNN` (protein-target-aware-antibody)** — structure-conditioned antibody sequence design on designed CDR backbones (the sequence stage for D1/D2/D4 outputs).
- Readiness: available-unverified (Boltzmann) **and** verified local fallback (weights + `abmpnn_gpu` env exist; prior smoke-test evidence in profile).
- Inputs: `input_path` (single .pdb or ZIP), `chains_to_design` (e.g. ["H","L"]), `residue_positions_to_design` (per-chain 1-based "101-106,115"; omit {} = full chain), `generation_count` 1–10000.
- Arguments to freeze: `residue_positions_to_design` = CDR positions only (framework fixed ⇒ framework-conditioned by construction); chains_to_design = the two scFv chains as present; generation_count sized to 470-designed / 48-shortlist campaign funnel.
- Local variant arguments (if MAIN runs local): same positions map via numbering (see E6); local VRAM estimate ~4–8 GB on 3090 (estimate, not measured).

### 2.2 Considered, not selected (with reasons)

| Tool | Reason for nonselection |
|---|---|
| `CDR_Generator` (Boltzmann) | Not antigen/epitope-conditioned (EvoDiff sequence replacement), **H-chain only, L unsupported** (operator note "Never submit L"); would break paired scFv design and epitope targeting. |
| `Random_Antibody_Generation`, `Backbone_Generation`, `Antibody_Backbone_to_Sequence_Generation`, `Uncondtional_Sampling` | No target/epitope conditioning; wrong operation class for epitope-targeted task; also random-backbone tools ignore the fixed trastuzumab framework. |
| `ppiflownanobody` | Nanobody (H-only) member of PPI_Flow; task is paired scFv. |
| `boltzgen` (protocol=antibody) | Generic conditional generation; epitope specificity weaker than D1/D2; many required fields (protein_id, sequence_len, budget, cyclic) oriented to generic proteins. Feasible fallback only. |
| ToolUniverse `NvidiaNIM_proteinmpnn` | Generic ProteinMPNN (soluble/CA-only variants), no antibody CDR model, input is inline PDB text, needs NVIDIA_API_KEY (no evidence key present). Superseded by Boltzmann AntiBMPNN + local AntiBMPNN. |
| ToolUniverse `NvidiaNIM_rfdiffusion` | Generic RFdiffusion binder design via contigs DSL + API key; no antibody-paired workflow; superseded by D3. |
| Small-molecule/RNA/enzyme modules (Cat_Pred, Ligand_MPNN, Vina, etc.) | Wrong domain. |

ToolUniverse (3028 entries, searched): **no antibody-CDR-specific design tool** present in installed metadata; antibody-adjacent entries are data lookups (SAbDab/TheraSAbDab, AntibodyRegistry) — useful for reference structures/therapeutic sequences (e.g., H5 comparator context), not for design execution.

## 3. EVALUATION tools (benchmark needs: H5 CA RMSD vs 1.25 Å published; CDR identity 40% floor/<52% ceiling vs H5; interface score IS≤0.2; epitope engagement on PD-L1 V-like domain; 470 designed/48 shortlisted)

### 3.1 Complex prediction + interface scores

**E1. `Boltz2` (protein-structure-prediction; Boltzmann)** — complex prediction with confidence/affinity outputs.
- Readiness: available-unverified (Boltzmann contract); **local Boltz2 CLI proven** (tier-3 verified fallback).
- Inputs: `Protein_Sequences` (array; each entity separate — H and L as separate entities for matched-construct comparison, or intact scFv+linker as one entity; see pitfall P1), DNA/RNA/SMILES `[]`.
- Freeze: entity split convention per construct; record ipTM/PAE outputs for E2.
- Prior evidence: local Boltz2 H5+PD-L1 run ipTM 0.9262, H5 CA RMSD 14.942 Å executed vs 1.25 Å published from a different predictor (`shared_metric_tools/results/task002_h5_rmsd.json`) → predictor mismatch must be stated in benchmark reporting (uncertainty U2).

**E2. `ipsae-protein` — ipSAE (protein-structure-prediction)** — interface confidence scores from AF2-multimer or **boltz2** archives.
- Readiness: available-unverified.
- Inputs: `model_type` ∈ {af2_multimer, boltz2} (must match archive producer), `input_path` ZIP of matched structures + confidence/PAE files (Boltz2: PDB/CIF + PAE NPZ; a lone PDB is insufficient), optional `pae_cutoff`/`dist_cutoff` (default 10.0 Å each).
- Freeze: model_type=boltz2 if consuming E1 local Boltz2 outputs (verify local Boltz2 run emits PAE NPZ); both cutoffs 10.0 default; per-chain-pair flattening noted for scFv(H,L)×PD-L1.
- **Metric gap (U1): ipSAE is an interface-confidence score (higher = more confident interface), not the benchmark's IS≤0.2 scale.** Mapping ipSAE→IS or substituting a directly comparable score must be decided by MAIN/benchmark reviewer; do not silently equate them.

**E3. `Prodigy` (protein-toolbox)** — binding affinity (ΔG/Kd) + interface residues from assembled complex PDB/ZIP; `input_path` (+ optional `chain_list`, e.g. ["H","L"] vs antigen). Evaluation-only (task forbids affinity claims beyond benchmark scope, but interface-residue output supports epitope-engagement check). Readiness: available-unverified.

**E4. Local Protenix (`/home/boltzmann10/Protenix_fresh_official`, protenix-v2.pt via symlink)** — tier-3 verified-for-inputs complex predictor (alternative/complement to E1).
- **Pitfall P1 (binding, from task context): split-chain vs intact-scFv inputs flip epitope-engagement conclusions — any Protenix (and Boltz2) workflow MUST use matched-construct comparisons.** Freeze one construct convention for all candidates + H5 comparator + controls.
- Resources: single RTX 3090 24 GB shared (advisory flock); Protenix antibody-complex inference typically fits in ≤16 GB VRAM (estimate); serialize with AntiBMPNN/D1 jobs.

### 3.2 Reference-based structural + sequence metrics

**E5. `tm_align` (protein-toolbox)** — TM-score + RMSD vs one reference PDB. Readiness: available-unverified. Limitation: **first chain of each structure only** — for scFv 2-chain or complex-level RMSD, prefer local metrics.py or run per-chain with prepared single-chain inputs. Freeze: wt_path = H5 (or PD-L1 reference) prepared single-chain.

**E6. Local `shared_metric_tools/metrics.py`** (rmsd/tm/lddt; verified) — primary for H5 CA RMSD comparison and per-chain RMSD/TM/lDDT tables. Caveat U2: published 1.25 Å came from a different predictor; report executed-vs-published with predictor identity, never as same-predictor agreement.

**E7. Local `shared_metric_tools/id35tl.py`** (CDR identity; verified) — CDR identity vs H5 (benchmark floor ~40%, ceiling <52%). Needs numbering maps; pair with:

**E8. `Antibody_Numbering` (protein-toolbox)** — AbNumber CSV (Heavy_chain/Light_chain columns), `scheme` ∈ {Kabat, Chothia, Aho, IMGT}, `property_name="AbNumber"`. Readiness: available-unverified. Freeze one scheme (recommend IMGT or Chothia) consistently across design, CDR-identity, and H5 comparator.

**E9. `stability-binding-ddg` (protein-optimization)** — binding ΔΔG for position-substitution variants from docked complex (chains A/B; 1-based positions; `num_mutations` as string). Use for refinement/shortlist discrimination, not a benchmark gate. Known sign-convention ambiguity (review_notes: upstream says negative = stronger; local README contradicts) — verify deployed sign before labeling. Readiness: available-unverified.

**E10. `Antibody_Prediction`** (thermal stability ProtBERT/ESM, Solubility_ESM, CDR_Prediction w/ scheme) — developability annotations; optional post-shortlist filter. Note: "Antigen_Antibody_binding is not available as a verified analysis through this interface."

### 3.3 Docking fallback / auxiliary
- `MegaDock`, `Placer` (protein-docking): fallback pose generation if a pre-positioned complex is needed for D4/E3 and no prediction-based pose is acceptable. Not primary.
- ToolUniverse `NvidiaNIM_alphafold2_multimer` (1–6 sequences, async, NVIDIA_API_KEY): alternative complex predictor; setup-required (API key, none evidenced) and adds a third predictor into an already predictor-sensitive benchmark — exclude unless MAIN chooses otherwise.
- ToolUniverse `ESMFold_predict_structure`: monomer only — unfit for Ab:Ag complex evaluation.
- ToolUniverse `PDBePISA_get_interfaces` / `PDBe_KB_get_interface_residues`: for PDB-deposited entries, not arbitrary designed models — reference use only.
- ToolUniverse SAbDab/TheraSAbDab/Foldseek: reference-structure and comparator retrieval (e.g., PD-L1 fab complexes, H5 context) — research tier, not evaluation execution.

## 4. Requirement → tool → readiness → fallback matrix

| # | Requirement | Primary (tier 1, Boltzmann) | Local verified (tier 3) | Readiness | Fallback |
|---|---|---|---|---|---|
| R1 | Epitope-conditioned CDR backbone design on fixed trastuzumab scFv framework | `epitope_abgen` (D1) | — | available-unverified; B1 pending-job reconciliation | `ppiflowantibody` (D2), `rfdiffusion_proteinmpnn` (D3), `agcdr_diff` (D4) |
| R2 | Framework-fixed CDR sequence design | `AntiBMPNN` (D5) w/ CDR-only positions | local AntiBMPNN weights + abmpnn_gpu env | available-unverified / verified-for-inputs (local) | NIM proteinmpnn (needs API key; weaker fit) |
| R3 | Ab:Ag complex prediction + confidence | `Boltz2` (E1) | local Boltz2 CLI (proven), Protenix (E4) | available-unverified / verified (local) | NIM AF2-multimer (setup-required) |
| R4 | Interface score (IS≤0.2 benchmark) | `ipsae-protein` (E2) | — | available-unverified; U1 metric mapping open | Prodigy (E3) ΔG + interface residues as complementary |
| R5 | H5 CA RMSD (vs published 1.25 Å) | `tm_align` (E5; first-chain limit) | metrics.py (E6) | verified-for-inputs (local) | per-chain prep + tm_align |
| R6 | CDR identity 40–<52% vs H5 | `Antibody_Numbering` (E8) maps | id35tl.py (E7) | verified-for-inputs (local) | — |
| R7 | Epitope engagement on PD-L1 V-like domain | E1/E4 predictions + ipSAE + Prodigy interface residues | metrics.py contact analysis | mixed; see U1/P1 | docking (MegaDock/Placer) |
| R8 | Variant binding ΔΔG (refinement) | `stability-binding-ddg` (E9) | — | available-unverified; sign-convention check | — |

Resource estimates (single shared RTX 3090 24 GB, ~13 GB RAM free, 375 GB disk): remote Boltzmann jobs (D1–D5, E1–E3, E5–E10) consume platform credits, not local GPU; local execution (AntiBMPNN ~4–8 GB VRAM est.; Boltz2/Protenix ≤16 GB VRAM est. per complex; metrics/identity CPU-only) must be serialized under the advisory GPU flock. Estimates marked "est." are planning figures, not measurements.

## 5. Blockers, uncertainties, next MAIN actions

- **B1 (design stage, D1):** prior accepted `epitope_abgen` job **doc_id 6aff4f14ed8fe7fa991f8ad9** has unknown result-service state; receipt `/home/boltzmann10/MONOCLONAL_SUBAGENT/task_002_pdl1_epitope_targeted_scfv_design/w2_platform/submission_receipt.json`. MAIN must reconcile (boltzmann_status/boltzmann_download) before any new epitope_abgen submission — never duplicate a pending/ambiguous job. Until reconciled, treat D1 readiness as available-unverified-with-pending-predecessor; D2 (ppiflowantibody) is the unobstructed alternative path.
- **U1 (evaluation):** IS≤0.2 vs ipSAE scale mismatch — MAIN + benchmark reviewer must fix the metric mapping (or substitute) before shortlisting.
- **U2 (benchmark):** H5 CA RMSD predictor mismatch (executed Boltz2 14.942 Å vs published 1.25 Å, different predictor) — report both with predictor identity; do not claim benchmark failure/success from cross-predictor numbers alone.
- **P1 (all structure work):** matched-construct convention (split-chain vs intact scFv) mandatory for Protenix and Boltz2; freeze before any run.
- **Setup-required:** ToolUniverse NIM path needs NVIDIA_API_KEY (none evidenced); main_session catalog snapshot is empty (0 entries) — request MAIN confirm its live scientific tool grants rather than treating this snapshot as exhaustive.
- **Next MAIN actions:** (1) reconcile B1 job; (2) qualify D1 or D2 inputs against reviewed PD-L1 epitope dossier; (3) freeze U1 metric mapping + P1 construct convention; (4) then submit design (one tool first, small samples_per_task), followed by D5 sequence design and E1/E2/E5–E7 evaluation chain.

## 6. Source guidance notes
Boltzmann contract notes are explicit that diagnostics are historical, not live checks; ToolUniverse metadata is package-specification only (`installed_metadata_only`), i.e., information-only — a configured discovery connection or key is not evidenced. Open-source tier claims here rest only on the verified local paths listed in §1 (existing files/envs/GPU state observed 2026-11-20), not on any new install or run.
