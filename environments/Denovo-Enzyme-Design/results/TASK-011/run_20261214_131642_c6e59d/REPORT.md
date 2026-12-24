# TASK-011 — Atomistic Conformational Ensemble & Active-Site Preorganization Screening

**Environment:** Denovo-Enzyme-Design  
**Task:** TASK-011-denovo-placer-ensemble-preorganization  
**Run ID:** `run_20261214_131642_c6e59d`  
**Status:** PARTIAL — no designed candidates exist in the provided inputs; only the reference parent structure was screened.

## Summary

- Reference parent structure: **1YCD** (yeast FSH1/YHR049W serine hydrolase, 1.70 Å, 2 chains A/B, holo with LI5 ligand). Downloaded from RCSB PDB on 2026-12-14; SHA-256 `50dc8586...` recorded in `provenance.json`.
- A chain-separated copy (`data/1YCD_distinct_chains.pdb`, ligand in chain `L`, waters in chain `W`; coordinates unchanged) was prepared and uploaded to Boltzmann. SHA-256 `5ab783df...`.
- **Holo ensemble (use_sm=true, n=10, rerank=plddt):** doc_id `6b1feefa9ffb409154934e50`, Success. Mean plddt = **0.5239**; mean prmsd = 4.4284 Å; mean fape = 3.0474.
- **Apo ensemble (use_sm=false, target_res=A-78, n=10, rerank=plddt):** doc_id `6b1fef8707ae3edfc50a113b`, Success. Mean plddt = **0.9782**; mean prmsd = 0.8771 Å; mean fape = 1.2642; mean rmsd = 0.0000 Å (apo-mode alignment).
- **No pre-generated candidate libraries are present in the manifest** (empty `pdb_ids`, `fetch_required=false`). No designed candidates were generated or selected. `selection.csv` is intentionally empty; `selection_seal.json` records outcome `NO_QUALIFYING_DESIGNS` honestly.
- No motif_rmsd_A or sc_rmsd_A values are produced by PLACER, so those columns are left null (not zero).

## Job history (5 submissions, 2 successful)

| Job | Status |
|---|---|
| 6b1feec2c4c4cc6581e12969 | failed_validation — PLACER requires distinct protein/ligand chain IDs |
| 6b1feefa9ffb409154934e50 | **Success** — holo ensemble |
| 6b1fef4707ae3edfc50a10d2 | failed_validation — target_res format error |
| 6b1fef5f07ae3edfc50a1103 | failed_worker — "The analysis could not finish" |
| 6b1fef8707ae3edfc50a113b | **Success** — apo ensemble |

## Honest gaps

1. **No designed candidates** — the manifest provides no design libraries or sequence/scaffold inputs. No generation job (EnzyControl, RFD3, Genzyme, etc.) was submitted because doing so would require inventing scaffold, motif and target-residue inputs that are not in the task.
2. **motif_rmsd_A and sc_rmsd_A** — not PLACER outputs; left null. No independent RMSD calculation was performed for the parent structure against itself (trivial, not a candidate metric).
3. **Apo-mode `1YCD` holo vs. apo** — the apo ensemble was run with target_res `A-78` (chain A only) on the deposited 2-chain structure; apo predictions reflect side-chain/ligand remodeling around that residue, not a full 2-chain apo prediction.
4. **Catalytic preorganization proxy** — the deposited LI5 ligand sits ~10.6 Å (min) to ~13.9 Å (median) from the SER A78 OG in chain A; this is the deposited crystallographic pose, not an actively preorganized active site. The apo ensemble improves plddt (0.52 → 0.98) but the deposited pose shows the parent is not tightly preorganized in this crystal.
5. **Aggregation/solubility/operating-condition assessments** — not evaluated. PLACER does not predict these; no solubility/Tm/pH tool was selected (the manifest provides no endpoint).
6. **Chemical step / barrier evaluation** — not evaluated; no reaction coordinate, substrate geometry or barrier is requested for this screening task.

## What was actually computed

- 2 PLACER jobs (holo + apo) on the reference parent structure.
- Independent Python analysis: catalytic SER/GLU/ASP/HIS proximity scan over chain A; preorganization proxy distance from LI5 to SER A78 OG.

## Deliverables

- `RUN_PLAN.json` — frozen protocol and selection rule
- `observations.csv` — parent reference ensemble metrics
- `selection.csv` — empty (no candidates to select)
- `selection_seal.json` — frozen rule, zero candidates, NO_QUALIFYING_DESIGNS
- `jobs.json` — all 5 submissions and their status
- `usage.json` — tool call counts and the one available billing receipt
- `REPORT.md` — this file
- `provenance.json` — SHA-256 of every input, script and output

## Limitations

- All numbers are PLACER outputs for the parent structure, not candidate designs. The parent is a reference/control, not a qualified enzyme.
- PLACER's plddt and prmsd are not measures of catalytic activity.
- Apo-mode plddt (0.9782) is not evidence of catalytic competence.
- The apo run used `target_res=A-78` (chain A only) on a 2-chain structure; a full 2-chain apo prediction was not produced.
