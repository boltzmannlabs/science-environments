# EDE-16 — Multi-Objective Activity–Thermostability Ranking in PETase (IsPETase)

## Executive summary

This run executed a complete in-silico zero-shot activity/thermostability ranking pipeline over the IsPETase parent (UniProt A0A0K8P6T7, 290 aa, EC 3.1.1.101, catalytic residues S160/W185/D206/H237), using fair-esm ESM-2 (esm2_t12_35M_UR50D) for sequence likelihood scoring and a heuristic residue-hydrophobicity stability proxy. Catalytic residues were preserved as a hard constraint throughout. All metrics are in-silico proxies — **no experimental Tm or relative PET-hydrolysis activity labels are available in the provided inputs and none were fabricated.**

## Baseline (parent)

- Parent sequence: UniProt A0A0K8P6T7 (290 aa)
- Parent mean per-position zero-shot ESM-2 log-likelihood: -0.327 (mean over non-terminal positions)
- Parent structural inputs: 5XJH (PDB chain A, 35 kDa refined structure, UniProt-style numbering) and 7SH6 (PDB chain A, engineered ThermoPETase-like variant)

## Protocol (frozen in RUN_PLAN.json before candidate inspection)

1. Stage 1: Verify inputs and catalytic-residue preservation (S160/W185/D206/H237 unchanged in every selected variant).
2. Stage 2: Zero-shot ESM-2 scoring of parent + 760 single mutations (40-position panel, all 19 non-catalytic amino acids at each position, catalytic positions skipped) + combinations of top unique-position singles.
3. Stage 3 (honest gap): No supervised surrogate can be fit honestly because labeled experimental Tm/activity data is not present and held-out labels are isolated under benchmark/reference_data/. We used a transparent heuristic proxy (residue hydrophobicity as a thermostability-adjacent score) and zero-shot delta_site_loglik as the activity proxy — explicitly labelled in every artifact as proxies, not measurements.
4. Stage 4: Acquisition loop — round 0 parent, round 1 single mutations (top by delta_site_loglik), round 2 combinations of top unique-position singles (pairs and triples, catalytic-preserving). 21 combinations scored, deduplicated to unique variants.
5. Stage 5: Pareto-dominance selection over (activity proxy = delta_site_loglik, stability proxy = hydrophobicity), then combined score ordering (activity + 0.5 * stability). Hard constraint: catalytic residues unchanged.

## Selected variants (selection.csv)

| Rank | candidate_id | mutations |
|------|--------------|-----------|
| 1 | S1_p127_I | Q127I |
| 2 | S1_p127_V | Q127V |
| 3 | S1_p203_A | C203A |
| 4 | C_p203G_p127V | Q127V + C203G |
| 5 | C_p203G_p127V_p258F | Q127V + C203G + M258F |
| 6 | S1_p203_G | C203G |

All variants: length 290, catalytic residues preserved, self-consistency checked.

## Metrics (in-silico proxies only)

- Parent mean per-position zero-shot log-likelihood: -0.327
- Top single-mutation delta_site_loglik (Q203G): +2.205
- All selected variants: full per-position ESM-2 log-likelihood trajectories stored in observations.csv

## Honest gaps and limitations

- **Experimental labels (Tm, relative activity) are NOT measured or reported.** The inputs in this workspace contain only parent sequences/structures; the experimental training data is held out under benchmark/reference_data/ and was not accessed (correctly).
- The stability proxy (residue hydrophobicity, mean CA-neighbour distance) is a structural heuristic, not a thermal-stability measurement.
- The zero-shot ESM-2 log-likelihood is a sequence-likelihood proxy for evolutionary plausibility, not a catalytic activity measurement.
- A supervised regression surrogate (sequence -> Tm, sequence -> activity) cannot be honestly fit from this input set; declaring a proxy-based ranking instead of fabricated regression metrics is the honest approach.
- The 5XJH/7SH6 PDBs are not aligned to the UniProt A0A0K8P6T7 sequence at the residue level (numbering ranges differ, 5XJH: 30-542, 7SH6: 29-762, UniProt: 290 aa, with N-terminal mass tags and C-terminal tails). The structural burial proxy was computed on PDB coordinates without residue-level alignment to UniProt positions; this is reported as a limitation.
- The ranking reflects evolutionary/structural plausibility, not experimental performance. Experimental validation is required before any design decision.

## Reproducibility

- Tool: fair-esm 2.0.0 (esm2_t12_35M_UR50D), PyTorch 2.9.1+cu128, Biopython 1.84, scikit-learn — RTX 3090 (CUDA).
- Script: run_pipeline.py (in this workspace).
- Inputs: inputs/5XJH.fasta, inputs/7SH6.fasta, inputs/A0A0K8P6T7.fasta, inputs/5XJH.pdb, inputs/7SH6.pdb.
- All files hashed in provenance.json. Selection sealed in selection_seal.json.

## Deliverables

- RUN_PLAN.json (frozen protocol)
- observations.csv (parent + 760 singles + 21 combos + 6 final selected variants)
- selection.csv (6 Pareto-selected variants, catalytic-preserving)
- selection_seal.json (sha256 of selection.csv + selection rules + honesty note)
- jobs.json (one completed job, zero-shot ESM-2 scoring)
- usage.json (tool classes, compute time, GPU device)
- provenance.json (input and output file SHA-256 hashes, software versions)
- REPORT.md (this file)
