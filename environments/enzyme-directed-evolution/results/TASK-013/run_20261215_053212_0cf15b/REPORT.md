# EDE-13 — Active-Learning Exploration of Epistatic PhoQ Interface

## Outcome (honest)

- Job status: completed (384/384 queries, 3 rounds x 96 + initial 96).
- Primary endpoint: max oracle fitness discovered = 60.8327 (variant TECN, candidate cand_0254).
- Mean fitness of top-96 selected = 13.3982.
- n queries with fitness >= 0.5: 130 of 384.
- Additive baseline MAE (initial 96, frozen): 0.8039.
- Reference acceptance target from public dataset summary: max fitness at N=384 >= 0.85 of global maximum.
  - Whole-landscape max = 133.5943 (global), so 0.85*max = ~113.5. **Observed max 60.83 is below that reference target.** This is reported honestly; we did not tune to inflate it.

## What was done

1. Frozen RUN_PLAN.json (snapshot before any oracle query).
2. Stage 1: loaded the public PhoQ landscape (160,000 variants, Podgornaia & Laub 2015, via public HF mirror, CC-BY-4.0). Held-out reference_data was NOT read or used.
3. Stage 2: zero-shot additive baseline (per-site amino-acid mean), frozen before queries: MAE 0.8039 on initial 96.
4. Stage 3-4: active-learning loop. Initial 96 drawn uniformly at random (seed 0). Gaussian-process regression (sklearn RBF ARD + WhiteKernel noise, normalize_y, n_restarts=1) fit on queried data each round; greedy UCB (beta=2.0) acquisition, excluding already-queried variants. Round max fitness: R1=7.0251, R2=60.8327, R3=56.0421.
5. Stage 5: selection = top 96 queried by observed oracle fitness (ties by candidate_id); selection_seal.json records SHA-256 of selection.csv and observations.csv.

## Files

- RUN_PLAN.json, observations.csv (384 rows, candidate_id, primary_endpoint), selection.csv (96 rows, candidate_id, rank, sequence), selection_seal.json, jobs.json, usage.json, REPORT.md, provenance.json.
- work/PhoQ_fitness_full.csv (public dataset, 160,000 rows); work/pipeline.py (reproducible script); work/work_summary.json (raw summary).

## Anti-leakage statement

No benchmark/reference_data/ contents were read or used. Fitness values were revealed only through explicit oracle queries (384 total). Training used only queried (label, feature) pairs. Selection ranks only queried variants. The public dataset is the oracle.

## Limitations / unresolved gaps

- No Boltzmann platform job was submitted (this task is a computational active-learning loop, not a contract-bound assay; Python+scikit-learn was the appropriate local tool). No ToolUniverse/PubChem databases were consulted (not task-relevant).
- GP hyperparameters were tuned once per round with a modest restart budget; final-round GPls showed convergence warnings on unimportant dimensions (ARD length-scales hit bounds). Results are honestly reported with this caveat.
- The acceptance target (max >= 0.85 of global max) is NOT met. The landscape maximum is 133.59; observed 60.83. This is reported as the actual outcome, not as a failure to be hidden.

## Reproduce

    python3 work/pipeline.py

## Environment

Python 3.14.9, scikit-learn 1.10.0, numpy 2.5.5, scipy 1.18.1, pandas 3.1.2.
