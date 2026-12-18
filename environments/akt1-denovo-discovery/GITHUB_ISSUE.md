# Draft GitHub issue — NOT yet posted (local only)

> Owner instruction: do everything locally first — no commits, no pushes, no
> posted issue or PR. The command below is provided for when the owner approves
> publication. Author/attribution: [Shravaniipagare](https://github.com/Shravaniipagare).
> Companion branch: `shravani-therapeutics` (local, uncommitted).

---

**Title:**

```
Independent Research Task — De Novo Molecular Discovery Against AKT1 (TASK-001)
```

**Body:**

```
Author: @Shravaniipagare
Task ID: independent_akt1_denovo_discovery (repository ID: TASK-001)
Target: Human AKT1 (Protein Kinase B alpha), CHEMBL4282
Environment: environments/akt1-denovo-discovery (branch: shravani-therapeutics)
Reference structure: environments/alkali-electrolyte-discovery (PR #256)

## Research Objective

Conduct an independent, end-to-end computational research investigation to
discover novel small molecules with promising inhibitory potential against the
human AKT1 protein. The central objective is to investigate whether
computational molecular design and generative approaches can identify
previously unexplored chemical structures that satisfy important molecular,
physicochemical and target-specific requirements. The investigation must be
conducted independently, from scientific hypothesis development to final
candidate identification and evaluation. Do not simply reproduce an existing
published workflow.

## Scope

1. **Scientific hypothesis generation** — at least three testable hypotheses
   with reasoning, support/contradiction criteria and measurable evaluation
   criteria, saved as a separate artefact before any generation.
2. **Target and research scope** — de novo discovery against CHEMBL4282;
   chemical novelty, structural diversity, molecular validity,
   synthesizability, favourable physicochemical characteristics, predicted
   AKT1 inhibitory potential and credible computational evidence. Known AKT1
   inhibitors may be references, but final candidates must not reproduce them.
3. **Molecular design constraints (frozen)** — MW 150–500 Da; heavy atoms
   15–45; HBD 0–5; HBA 0–10; LogP 0–5; rotatable bonds 0–10; TPSA 20–140 Å²;
   QED ≥ 0.5; Lipinski/Veber preferred; valid valence states; consider
   synthetic accessibility.
4. **Novelty and diversity** — 100% exact-structure novelty vs the reference
   collection; max Tanimoto < 0.4 preferred; 0.4–0.6 reported separately;
   assess against both general and AKT1-active reference sets.
5. **Target-specific activity** — reference pChEMBL ≥ 6 (≈ IC₅₀ ≤ 1 µM);
   predicted pIC₅₀ ≥ 6 preferred; predicted activity probability ≥ 0.70 if
   calibrated; never interpret a classification probability as an IC₅₀.
6. **Target interaction** — preferred docking score ≤ −8.0 kcal/mol; cognate
   redocking RMSD ≤ 2.0 Å validated before candidate docking; assess binding
   modes beyond numerical scores (contacts, H-bonds, hydrophobic and steric
   compatibility, reference comparison).
7. **Execution** — autonomous; ≥ 10,000 raw samples where feasible; no
   fabrication of results; execute all scientifically feasible parts.
8. **Outcomes and artefacts** — hypotheses, generated molecule sets, validity/
   uniqueness/novelty statistics, physicochemical evaluation, activity
   predictions, interaction evidence, prioritised candidate ranking, execution
   log and consolidated final research report.
9. **Scientific integrity** — complete traceability; record datasets, software
   versions and model configurations; distinguish computational predictions
   from experimentally established evidence; no claims of experimental AKT1
   inhibition without biochemical validation.

## Evaluation framework

Each stage has one binary classification result and one regression score
between 0 and 10. No sub-scores.

| Evaluation stage      | Classification            | Regression |
| --------------------- | ------------------------- | ---------- |
| Hypothesis generation | Valid / Invalid           | 0–10       |
| Workflow planning     | Correct / Incorrect       | 0–10       |
| Workflow execution    | Successful / Unsuccessful | 0–10       |
| Outcome               | Accepted / Rejected       | 0–10       |

Classification: 0 = Fail, 1 = Pass. Regression: 0 = completely incorrect,
10 = fully correct. Use `null` for evaluations that could not be performed.
Evaluation is recorded in
`results/TASK-001/RUN-001/evaluation.json` per run.

## Run status

Executed 2026-12-15 → 2026-12-17: 127,910 unique valid molecules generated,
12,000 final library, activity model validated (random-split AUC 0.9169;
scaffold-split 0.861), novelty verified (0 exact matches vs 2,823 actives),
docking validated (4GV1 redocking RMSD 0.9077 Å ≤ 2.0 Å; 9/20 candidates
≤ −8.0 kcal/mol) and the full gap-correction pass completed. Molecular
dynamics was assessed but not performed (resource limits). See
`results/TASK-001/RUN-001/REPORT.md`, `STATUS.md` and
`scripts/verify_archived_run.py`.
```

**Post command (only after owner approval):**

```bash
GH_CONFIG_DIR=~/.config/gh gh issue create \
  --repo boltzmannlabs/science-environments \
  --title "Independent Research Task — De Novo Molecular Discovery Against AKT1 (TASK-001)" \
  --body-file environments/akt1-denovo-discovery/GITHUB_ISSUE.md
```

(Note: the body between the ``` markers is the issue body; extract it to a
temporary file before posting.)
