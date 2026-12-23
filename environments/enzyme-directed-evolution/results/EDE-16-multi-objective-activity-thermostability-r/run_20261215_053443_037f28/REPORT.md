# EDE-16 — Multi-Objective Activity–Thermostability Ranking in PETase

**Status: BLOCKED / INCOMPLETE — no scientific job submitted, no candidates selected.**

## What was done
- Read `brief/TASK.md`, `brief/ENVIRONMENT_SPEC.md`, `brief/MODELS_AND_TOOLS.md`, `inputs/input_manifest.json`, `inputs/fetched_inputs_receipt.json`.
- Inspected workspace: only brief + manifest + receipt; `pdb_ids=[]`, `fetched=[]`. **No parent structure, no variant library, no experimental Tm/activity labels** are present and none were supplied in the (timed-out) clarification dialog.
- Recorded the **public parent** IsPETase sequence (UniProtKB A0A0K8P6T7, public in-silico reference, not a benchmark input) with SHA-256. This is a reference-only fetch, not a delivered benchmark construct.
- Wrote frozen `RUN_PLAN.json` with the intended (unexecuted) workflow, budgets, endpoints, and the exact missing inputs.
- Wrote `observations.csv` (header + a single NOT_MEASURED parent row), `selection.csv` (header-only), `selection_seal.json` (status=`empty_no_eligible_selection`, SHA-256 of the actual empty file), `jobs.json` (zero scientific submissions; public UniProt reference inspected), `usage.json` (null/zero compute units; zero scientific submissions).

## Why no candidates were produced
The manifest lists no variant set, no train/query/held-out split, no parent structure, and no reaction/substrate definition. The skill's missing-input block path forbids inventing a toy parent, substrate, or candidates. Selection therefore cannot be honestly made.

## What is missing / unblocking requests
1. The curated benchmark CSV (paired experimental Tm °C and relative PET-degrading catalytic activity per variant/campaign) — or a pointer to it.
2. Train/query/held-out split assignments.
3. Parent structure file (PDB id / coordinates) — currently absent.
4. Reaction definition / substrate SMILES for kinetic scoring.
5. Anything protecting split isolation (e.g. a CSV that declares which rows are held-out).

Without these, endpoints are NOT_MEASURED and no ranking/Pareto selection is defensible.

## What would be run with the gaps closed
- Stage 2: zero-shot/baseline Tm (e.g., `enz_prop_agent` tmPred_enzymes / TemBERTure) and relative-activity surrogate on parent + candidate sequences.
- Stage 3: supervised surrogate (activity + Tm) on permitted labeled training data only.
- Stage 4: multi-round acquisition within the frozen query budget.
- Stage 5: Pareto export + seal.

No such jobs were submitted; no fabricated metrics exist.
