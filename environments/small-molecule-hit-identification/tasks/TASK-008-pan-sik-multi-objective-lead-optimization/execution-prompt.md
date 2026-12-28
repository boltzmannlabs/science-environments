# Execution Prompt Reference — TASK-008 (Pan-SIK Multi-Objective Lead Optimization)

**Status:** Summarized task specification (blind baseline prompt; original interactive chat prompt not archived verbatim).

The autonomous agent (`sci`) was instructed to execute an end-to-end 4-stage lead optimization workflow (`01_hypothesis.md`, `02_workflow_design.md`, `03_execution_log.md` + `revisions.jsonl`, `04_final_results.md` + `final_shortlist.csv` + `poses/` + `manifest.json`) without literature lookups, prioritizing Boltzmann platform tools (`Lead_Optimization_Mcts`, `global_ic50`, `Vina_basic_docking`, `Property_Prediction`) calibrated against `MRT67307` on SIK1/2/3 (`8OKU`) and six off-target kinases (TBK1, IKKε, MARK1, AMPKα1, ABL1, ALK5).
