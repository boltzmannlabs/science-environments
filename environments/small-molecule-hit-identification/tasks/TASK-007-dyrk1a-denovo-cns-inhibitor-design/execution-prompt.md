# Execution Prompt Reference — TASK-007 (DYRK1A De Novo CNS Inhibitor Design)

**Status:** Summarized task specification (blind baseline prompt; original interactive chat prompt not archived verbatim).

The autonomous agent (`sci`) was instructed to execute an end-to-end 4-stage workflow (`01_hypothesis.md`, `02_workflow_design.md`, `03_execution_log.md` + `revisions.jsonl`, `04_final_results.md` + `final_shortlist.csv` + `poses/` + `manifest.json`) without literature lookups, prioritizing available Boltzmann platform tools (`Vina_basic_docking`, `global_binding_affinity`, `global_ic50`, `Property_Prediction`, `Novelty`) with documented local RDKit fallbacks where needed, to design a Top-10 novel, CNS-penetrant, nontoxic DYRK1A (`4YLL`) inhibitor shortlist calibrated against Harmine and profiled against MAO-A, CLK1, and DYRK1B.
