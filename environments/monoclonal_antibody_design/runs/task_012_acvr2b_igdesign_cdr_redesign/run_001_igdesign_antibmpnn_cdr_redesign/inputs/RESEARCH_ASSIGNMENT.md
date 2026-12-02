# Research assignment — task_012_acvr2b_igdesign_cdr_redesign

## Original user request (verbatim)
"Run /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_012_acvr2b_igdesign_cdr_redesign.md from /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/ end to end using antibody-specialist-v2, with parallel workflows where feasible. Benchmark against the corresponding task's benchmark folder. Read and follow ENVIRONMENT_SPEC.md and the relevant README files for configs, src, and results. Organize files accordingly and save the results under /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/<run_id>/. Continue through execution, benchmarking, and result review."

## Task identity
- task_id: task_012_acvr2b_igdesign_cdr_redesign
- Task file: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_012_acvr2b_igdesign_cdr_redesign.md (sha256 f0efea90ec98d6059e11c47ae95e4f3497e0f8fbdc3b49313ba2d3855199bcc4)
- Benchmark: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_012_acvr2b_igdesign_cdr_redesign/reference.md
- Authorized task output root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign/
- Environment spec + READMEs: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/{ENVIRONMENT_SPEC.md,README.md,MODELS_AND_TOOLS.md,status.md}; src/readme.md, results/README.md, benchmark/README.md, configs convention per ENVIRONMENT_SPEC.md
- Expected output format: antibody_design_bundle with directory acvr2b_results/ (designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md)

## Verified inputs (MAIN-checked 2026-11-24)
- Released CSV copied to inputs/Bimagrumab-ACVR2B.csv — sha256 5775fdfa2b23802aa4a295e7b98d3bbd52f4bd83440e33a3c9a0fca723dfcae9 (EQUALS benchmark-declared hash). 212 rows: 145 Inverse Folding (143 HCDR3-only, 68 HCDR123 overlap counted separately per 'HCDRs Designed' column: HCDR3=143, HCDR123=68), 66 SAbDab, 1 Positive Control.
- Positive-control row (Bimagrumab): HCDR1 GYTFTSSY, HCDR2 INPVSGST, HCDR3 ARGGWFDY; released scRMSD (Å) ABB2 0.3593/0.3204/0.2988/0.3271/0.4350, ABB3 0.3690/0.6996/0.8772/0.6819/0.7242, ABB3-LM 0.4611/0.6991/0.6228/0.6026/0.9211, ESMFold 0.4362/0.7643/0.5768/0.6075/1.1243 (HCDR1/HCDR2/HCDR3/HCDR123/Fv). Verified to match benchmark reference.md transcription.
- Reference structure: inputs/5ngv.pdb (PDB 5NGV; ACVR2B ligand-binding domain in complex with Bimagrumab Fv, orthorhombic form). Chain map verified from ATOM records: A = ACVR2B ECD 93 aa (resnum 25-117), H = Bimagrumab VH 113 aa (resnum 2-114), L = Bimagrumab VL-kappa 111 aa (resnum 2-112). All three native CDRs located in chain H.
- Local IgDesign: repo /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign (pinned rev 70431eef), conda env /home/boltzmann10/anaconda3/envs/igdesign, holdout checkpoints igdesign_acvr2b_holdout.ckpt + igmpnn_acvr2b_holdout.ckpt already on disk (task-specific holdout for ACVR2B).
- Hardware: RTX 3090 24 GB; free RAM ~10 GB. Memory-safe inference recipe proven in siblings (fp16 ESM on GPU, streamed ckpt; see science/igdesign-memory-safe-inference skill and task_015 wrapper code).

## Sibling precedents (same environment, completed packages)
- task_013_c5 / task_014_fxi / task_015_il36r: IgDesign native reconstruction (HCDR3-only + HCDR123, 1-shot + best-of-100 AAR), AntiBMPNN fixed-backbone redesign via Boltzmann remote, Boltz2 Fv structural consistency vs crystal. results/*/run.json + src/*/code hold the executed drivers.

## Requested from research hierarchy
1. antigen-researcher-v2: ACVR2B identity/construct check (5NGV LBD scope), residue mapping sanity, target-context caveats for computational comparison.
2. antibody-tool-scout-v2: tool fit/readiness review for IgDesign local (holdout ckpts), AntiBMPNN via Boltzmann plugin, Boltz2 structural evaluator; confirm grants/contracts; flag missing grants.
3. antibody-workflow-scientist-v2: propose the parallel workflow portfolio (distinct hypotheses) as explicit dependency graphs with endpoints, commands, inputs, controls, expected outputs, validation, same-operation alternatives.
4. monoclonal-benchmark-analyst: metric definitions (per-CDR AAR 1-shot/best-of-100; predictor-specific scRMSD scope: released ABB2/ABB3/ABB3-LM/ESMFold vs executed Boltz2 — comparability rules; released IF-row AAR aggregates as reference scope), endpoint mapping for every task metric.
5. monoclonal-evidence-reviewer-v2: readiness verdict on the proposed portfolio before MAIN executes.

## Constraints (from task + user)
- HCDR3-only and HCDR123 edit scopes, separately labelled; VL fully preserved; framework protected.
- Masked native-reconstruction runs keep native editable sequence in the evaluator (AAR).
- Reference and candidates evaluated with identical preparation/predictor/atoms/alignment.
- Report 1-shot and best-of-100 AAR separately.
- Results saved under task root <run_id>/ packages per ENVIRONMENT_SPEC (configs/src/results convention).
- GPU lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock; RAM lock shared_ram_stage.lock; no locks during research/polling.
- No affinity/experimental claims; computational endpoints only.

## Tool catalog export
- research/tool_catalog.json (main_session snapshot, 25 entries; boltzmann+tooluniverse metadata unavailable in this session — plugin tools accessed via deferred boltzmann_* tools; see tool_catalog.main_session.json sidecar)
