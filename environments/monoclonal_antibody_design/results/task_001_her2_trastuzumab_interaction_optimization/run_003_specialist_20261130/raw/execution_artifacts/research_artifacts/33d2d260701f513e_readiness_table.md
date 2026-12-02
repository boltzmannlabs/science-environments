# Readiness Table — task_001_her2_trastuzumab_interaction_optimization

**Campaign:** fresh_mab_campaign_20261120T071458Z · **Phase:** research_readiness
**Worker:** antibody-workflow-scientist-v2 (subagent run sa-0-9522725a; parent run sa-0-0c723197)
**Date (UTC):** 2026-11-20
**Companion artifact:** `research/workflow_portfolios.md` (portfolio definitions A–D; this table refers to its stage IDs)
**Ownership:** **MAIN owns every execution stage below.** No stage was executed in this phase.

**Vocabulary:** *ready* = inputs pinned + tool contracted in the Boltzmann catalog + adapter defined; no live-grant claim (see G6). *conditional* = ready except a named check MAIN must pass at input qualification. *blocked* = a named prerequisite is absent; exact blocker text given. "Contracted" = active entry with `execution_blocked: false` in `tool_catalog.boltzmann.json` (sha256 `3954a6642bc5bbdb81d8cef0e64f8be097d09df87ff606efb2da4fd7572f27c0`); historical diagnostics only — not a current service-health claim.

---

## 1. Per-stage readiness

| Stage ID | Stage (portfolio) | Tool(s), catalog names | Status | Exact blocker text / condition | Owner |
|---|---|---|---|---|---|
| RT-S0 | Wave-1 evidence base (all) | — (artifacts) | **ready** | None. All pinned artifacts verified readable with recorded sha256 (workflow_portfolios.md §0). | — |
| RT-S1 | Shared prep P0: CDR/protected declaration (A/B/C/D) | `Antibody_Numbering` (`protein-toolbox`) | **ready** (contracted) | Condition at qualification: output must cross-map Kabat ↔ deposited sequential numbering via `chain_numbering_map.csv`; mismatch freezes position lists until reconciled. | MAIN |
| RT-S2 | Shared prep P1: reference evaluation artifact decision (all) | — (MAIN decision) | **conditional** | Open decision (dossier §12.5): score on crystal A+B+C directly vs prepared derivative. Any derivative = new artifact needing its own sha256 + numbering map before use. | MAIN |
| RT-S3 | Adapter: igdesign B/A/C remap + zero-based positions (B) | — (script) | **ready** | None at research level. CPU-only, <1 GB RAM, minutes. | MAIN |
| RT-S4 | Adapter: same-frame antibody/antigen PDB splits (C, D) | — (script) | **ready** | None at research level. | MAIN |
| RT-S5 | Adapter: ppiflowantibody IMGT-numbered CDR-gapped framework (D fallback only) | — (script) | **conditional** | Only needed if D's primary engine fails input qualification. Wrapper detects integer jumps; does not validate IMGT or insertion codes — script must pre-validate the gap pattern. | MAIN |
| RT-S6 | Design A: paratope-core redesign (17 contact positions, H2/H3/L1/L3) | `AntiBMPNN` (`protein-target-aware-antibody`) | **ready** (contracted) | Condition: 17-position list from `epitope_contacts.csv` ∩ P0 map must pass one-based position-selection format at qualification. | MAIN |
| RT-S7 | Design B: full-CDR inverse folding (57 positions, all six CDRs) | `igdesign` (`protein-toolbox`) | **ready** (contracted) | Condition: fixed CDR position sets must express the landmark-defined ranges (zero-based, no auto-reannotation); any native-set restriction is recorded, not silently applied. | MAIN |
| RT-S8 | Design C stage 1: H3/H2 backbone diversification (24 positions) | `agcdr_diff` (`protein-target-aware-antibody`) | **ready** (contracted) | Requires RT-S4 splits in the same coordinate frame; `num_samples` ≈ 24, `num_steps` 50. | MAIN |
| RT-S9 | Design C stage 2: sequence redesign on diversified backbones | `AntiBMPNN` | **ready** (contracted) | Depends on RT-S8 outputs passing the pose gate (RT-S12) first. | MAIN |
| RT-S10 | Design D: epitope-conditioned paired regeneration (`hcdr3` primary) | `epitope_abgen` (`protein-target-aware-antibody`) | **ready** (contracted) | Condition: **PDB route only** — the .pt prepared-feature route "currently blocks submission" per contract; 19-residue epitope string must pass input qualification. Fallback `ppiflowantibody` gated on RT-S5. | MAIN |
| RT-S11 | Evaluation E1: mutation ΔΔG (all portfolios, primary interaction metric) | `stability-binding-ddg` (`protein-optimization`) | **conditional** | Exact blocker text: "sign-convention conflict between upstream StaB-ddG docs (negative = stronger binding) and the copied local README (opposite) — MAIN must verify the deployed convention before ranking direction." Reference + one control variant scored first; ranking direction frozen only after. | MAIN |
| RT-S12 | Evaluation E2: complex re-prediction + interface confidence | `Boltz2` + `ipsae-protein` (`protein-structure-prediction`) | **ready** (contracted) | Condition: entity-set protocol per candidate frozen (pair-scheduling semantics); ipSAE needs matched structure+confidence/PAE ZIPs, `model_type` matching the producer. | MAIN |
| RT-S13 | Evaluation E3–E5: Prodigy ΔG, Mol_Probity geometry, tm_align pose | `Prodigy`, `Mol_Probity`, `tm_align` (`protein-toolbox`) | **ready** (contracted) | Prodigy needs assembled candidate complexes (built on reference frame), identical `chain_list` grouping for reference and candidates; tm_align chain-ordering adapter mandatory (first-chain-only). | MAIN |
| RT-S14 | Evaluation E7–E8: developability + folding guard | `Antibody_Prediction` (`protein-property-prediction`), `Thermal_MPNN` (`protein-toolbox`) | **ready** (contracted) | Thermal_MPNN first-chain-only → adapter. `Antigen_Antibody_binding` enum is NOT a verified analysis here — interaction evidence comes from RT-S11–S13 only. | MAIN |
| RT-S15 | Optional: local Protenix cross-check of C's diversified backbones | local Protenix v2 (outside catalogs) | **conditional** | Precondition: "the v0.5.0 symlink in the same directory was reported BROKEN by MAIN" — repair + code-tree qualification required first; GPU protocol below is mandatory; optional stage, must never block the platform evaluation path. | MAIN |
| RT-S16 | Benchmark comparison assembly | — (reporting) | **ready** | Rules frozen in `benchmark_evidence_check.md` §3: comparability decision per metric row; REU rows `source-reported-control-only` with empty new-result fields; published values never copied into new-result fields. | MAIN |
| RT-S17 | Output bundle assembly (`her2_results/`) | — (reporting) | **ready** | `designed_sequences.fasta` (new IDs per portfolio), `metrics.json`, `shortlist.csv`, `benchmark_comparison.csv`, `report.md`; ID collision rule vs historical run_001 `T001-C0xx` enforced. | MAIN |

**Not proposed as executable (gaps, not stages):** REU/Rosetta reproduction (G1/B1: "no executable Rosetta/REF15 tool in the Boltzmann (130) or ToolUniverse (3028) catalogs"); light-chain sequence-only generation (G2); sequence-liability scanning (G3) and immunogenicity (G5) — reported as unresolved properties; dedicated CDR-local confidence endpoint (G4 — approximated by Boltz2 per-residue confidence + ipSAE + Antibody_Prediction CDR masks).

## 2. Shared-GPU rule (documentation requirement)

Mandatory protocol for **any** local GPU stage in this campaign (RT-S15 and any later MAIN-local inference):

1. Attempt nonblocking lock **before** checking RAM/VRAM: `flock -n -E 75 /home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/.shared_gpu.lock <command>` — hold the lock for the entire foreground job.
2. **Exit 75 = "waiting, not failure"** — retry later; never treat as job failure, never run unlocked.
3. Five parallel MAIN sessions share one RTX 3090 (24 GB VRAM) and ~14 GB free RAM; the run record for every GPU stage must quote: lock path, flock exit code, VRAM/RAM observed at start, and job duration. Platform-side Boltzmann jobs are exempt (server-side execution).

## 3. Top blockers summary (for MAIN)

1. **RT-S11 sign convention** — ranking direction unusable until the StaB-ddG control resolves it; run reference + control variant first.
2. **G6 live grants** — `tool_catalog.main_session.json` not_supplied (0 entries); every "ready" is contract-level, not grant-level.
3. **G1/B1 REU boundary** — no local Rosetta; REU stays `source-reported-control-only`, empty new-result fields.
4. **RT-S15 Protenix symlink** — broken v0.5.0 symlink; repair + qualification precondition (optional stage only).

## 4. Measurement classes in this table

- **[computed]**: evidence-artifact facts (contacts, numbering, disulfides, hashes) — from wave-1 parses re-read this session.
- **[source-reported]**: catalog contract text, benchmark published values, hardware reports.
- **[estimated]**: compute/resource figures — nothing was executed this phase.
