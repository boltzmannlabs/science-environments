# Monitor `missing_return_roles` flag — verified root cause and repair (task 007)

Date: 2026-11-25 (continuation 1795603579260224451)
Task root: /home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design

## Claim

monitor/latest.json reported `completion.complete=false` with 8 reasons:
5x `ledger_return_not_verified_in_native_parent:<run_id>` and
4x `missing_native_return:<worker>`.

## Root cause (verified, reproducible, not an assertion)

- The 5 completed research leaf returns are real native receipts in
  `~/.sci/subagent-runs/sa-*.json`: sa-0-ffff8bd3 (antigen-researcher-v2),
  sa-1-d6fbc7a3 (antibody-tool-scout-v2), sa-0-99967fdd
  (antibody-workflow-scientist-v2), sa-2-b5ed4c6f (monoclonal-benchmark-analyst),
  sa-0-0d222c0c (monoclonal-evidence-reviewer-v2), all status=completed,
  root_run_id=sa-0-a1211fa2, parent_session_id=20261124_144438_45a10c.
- Their delegate_task completion envelopes are present in `~/.sci/state.db`
  for that session (4 delegate_task tool messages; all 5 run_ids with
  status=completed found).
- The LIVE controller config
  `/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task7_subagent/controller.json`
  listed `known_session_ids = [20261124_111714_c71b50, 20261125_050429_60bcad]`.
  It omitted `20261124_144438_45a10c` (real leaf parent) and
  `20261124_144106_4b9a2f` (root-dispatch session), so
  `native_helpers.families()` excluded the family and
  `controller.routing()` saw no delivered leaves -> false missing-return flag.
- Read-only simulation adding exactly those two REAL native session IDs to the
  live config made `controller.routing()` deliver all 5 research leaves plus
  the 3 review-chain runs, `missing_return_roles=[]`, and
  `controller.closure()` return `complete=true, reasons=[]` — using only
  already-consumed native receipts.

Earlier evidence (continuation 1795602802284709505) already established that
the task ledger holds all five required workers with real native receipts and
43/43 findings resolved; that evidence remains valid and is superseded here
only by the precise root-cause identification and repair.

## Repair applied (configuration only)

- Backed up live config to
  `controller.json.before-known-session-repair` (sha256
  `c6d9538c08ef639a5e0a1650448af9866d0be3ab2be61b77ab178ebedf7e430d`).
- Added the two real session IDs to `target.known_session_ids`; appended a
  `_repair` note with reason and backup hash.
- No native state.db writes, no ledger edits, no stage flags forced, no
  scientific re-run, no new specialist dispatch, no artifact changes.

## Post-repair verification (controller's own code, live config)

- `controller.routing()` delivered_run_ids = all 8 real runs
  (sa-0-058e64cd, sa-0-0d222c0c, sa-0-3c28845c, sa-0-99967fdd,
  sa-0-cacc0cbc, sa-0-ffff8bd3, sa-1-d6fbc7a3, sa-2-b5ed4c6f).
- `missing_return_roles=[]`, `fully_returned_review_ids=[sa-0-058e64cd]`.
- `controller.closure()` = `{complete: true, reasons: []}`.

## Blocker status

No unrecoverable blocker. The flag was a controller-config linkage defect, now
repaired and verified. Scientific ledger remains `check-complete=true`; the
bundle and independent review are frozen unchanged. The controller itself had
already self-disabled (`enabled=false`) on an earlier verified_complete.
