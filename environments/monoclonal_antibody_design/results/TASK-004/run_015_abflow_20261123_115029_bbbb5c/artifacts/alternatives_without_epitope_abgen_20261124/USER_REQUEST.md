# Task 4 active user instruction: exclude epitope_abgen and execute other workflows

The user's latest instruction on 2026-11-24 is: "remove that epitope abgen other than that run other workflows". This supersedes the earlier WF-A selection. Continue in the SAME task4_subagent chat, session 20261123_115029_bbbb5c, model glm-5.3, YOLO enabled.

## Excluded branch

Remove epitope_abgen from ACTIVE workflow selection. Do not submit, poll, download or wait on further epitope_abgen work, including aliases of the same backend. Preserve all old inputs, outputs, failed attempts and receipts. Accepted unknown job 6b053046e20bc548f6f4fe16 and prior failed job 6b044b2f8e07760a3d1b018f remain historical evidence, not active dependencies. Do not relabel them as successful or terminal-failed, resubmit them, or delete their records. Record their disposition as excluded by the latest user instruction. No remote cancellation is implied or claimed.

## Remaining workflows and authorized scope

Original task request: /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/fresh-glm53-prompt.txt
Original task/evidence root: /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction
Previous continuation: /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/resume_20261124T043137Z/task4_subagent/continuation.txt
New active task-owned workflow/ledger root: /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124
Research portfolio: /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/research/antibody_workflow_scientist_v2.research.json
Environment root: /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design
Task ID: task_004_lcat_reference_fab_cdrh3_reconstruction

Explicitly use antibody-specialist-v2 -> monoclonal-research-coordinator -> the needed antibody-tool-scout-v2, antibody-workflow-scientist-v2, monoclonal-benchmark-analyst and monoclonal-evidence-reviewer-v2 for a BOUNDED update to the existing readiness/selection decision. Use intermediate delivery and return findings to MAIN. Retain previous antigen research. The scout shortlists and reads contracts only; MAIN runs pilots and scientific tools.

Reassess the already-curated remaining proposals: WF-B agcdr_diff with H3-gap input, and WF-C AbFlow CSP/ddG selection/independent assessment. These are candidates to qualify, not proof of readiness. WF-C's original dependence on the unavailable WF-A pool must be addressed explicitly: use an eligible pre-existing frozen non-native pool only with verified provenance and scientifically valid comparability, or select a qualified alternative. Keep H3-only versus all-CDR semantics explicit; reject or repair out-of-scope edits without silently relaxing the authoritative task. Consider other accessible non-excluded methods if these do not meet the contract. Do not treat renamed runs, seed changes, copied-native structures, or a repeated completed baseline as scientifically distinct new workflows.

MAIN must execute the feasible remaining workflows end to end, not stop after research or planning. Check actual APIs, weights, resources and input compatibility; run a cheap bounded pilot before scaling. Preserve authoritative target, Fab chain roles, masked H3 boundaries, protected framework, L4F/N5D and all benchmark endpoints. Never leak native held-out H3 sequence/coordinates into design; freeze candidates before native-reference evaluation. Reuse eligible completed outputs and calculators with provenance. Keep computational comparisons distinct from experimental claims.

Initialize the NEW active execution ledger under /home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/.execution/ledger.sqlite3. Keep the excluded WF-A ledger and its unknown remote job immutable as historical evidence. Track every selected remaining workflow and required endpoints in the new active plan. Import the original research returns with real native_run_id identities and all findings/dispositions; do not invent provenance or edit native SCI state. Carry the original task identity and new user exclusion in versioned task artifacts; the active monitor now follows this new ledger. Declare required deliverables as actual files or explicit verified directories. Add an ACTIVE_LEDGER.md pointer here when ready.

Re-inspect environment configs/src/results and allocate unused method-specific run IDs; preserve all existing runs. Package new source/config/results and matching benchmark comparisons per ENVIRONMENT_SPEC.md. Use shared GPU lock /home/boltzmann10/MONOCLONAL_SUBAGENT/shared_gpu_stage.lock. Preserve accepted IDs of other tools and reconcile before retries. Complete independent result review via antibody-specialist-v2 -> coordinator -> reviewer -> MAIN, record evidence and run check-complete. Do not change model/provider/security or specialist definitions. No commits or pushes.

Record the exclusion, selected replacements, readiness evidence, commands/jobs, failures, limitations and actual completion state in task-local issues and /home/boltzmann10/MONOCLONAL_SUBAGENT/MONITORING_ISSUES_AND_FIXES.md. A genuinely incompatible or unavailable method needs a precise evidence-backed disposition, not invented metrics or a fabricated success.
