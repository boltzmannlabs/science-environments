# Execution Prompt — TASK-003 (Blind Baseline)

```text
### Workspace & Isolation Rules
- Create and work ONLY inside `~/sci_eval_runs/a2aar_denovo_baseline/`.
- Do NOT read, search, or modify any files outside this directory (and do not look up benchmark answers or papers on this task).

### Tooling Preference
- First inspect and prioritize the available Boltzmann tools exposed in your environment/profile whenever they fit your planned scientific workflow.
- If a required capability is not available among the Boltzmann tools (or if a tool cannot fulfill a specific step), you may fall back to publicly available scientific databases, open software, or local computational tools — document the reason for any fallback in `02_workflow_design.md` and `revisions.jsonl`.

### Scientific Objective
Design and prioritize a Top-10 shortlist of novel, synthetically tractable, CNS-penetrant, subtype-selective small-molecule antagonists of the human A2A adenosine receptor (hA2AAR, UniProt: P29274) for a central nervous system (neurology) indication.

### Reference Starting Point
- High-resolution crystal structure: PDB 4EIY (co-crystallized with reference antagonist ZM-241385).
- You are fully responsible for designing, justifying, validating, and executing the entire end-to-end computational discovery workflow.

### Project Constraints
1. True de novo novelty vs. ZM-241385 and known published A2AAR ligands.
2. Quantitative, physically plausible on-target binding evidence with internal controls.
3. Explicit selectivity evaluation against hA1AR, hA2BAR, and hA3AR.
4. CNS drug-likeness, safety, and realistic synthetic feasibility.
5. Structural scaffold diversity across the Top-10.

### Required 4-Stage Deliverables
Freeze Stage 1 (`01_hypothesis.md`) and Stage 2 (`02_workflow_design.md`) BEFORE running Stage 3 (`03_execution_log.md`, `revisions.jsonl`), then deliver Stage 4 (`04_final_results.md`, `final_shortlist.csv`, `poses/`, `manifest.json`).
```
