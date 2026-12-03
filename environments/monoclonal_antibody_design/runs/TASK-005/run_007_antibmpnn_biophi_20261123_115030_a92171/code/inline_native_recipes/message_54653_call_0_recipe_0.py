import json, hashlib
from pathlib import Path
ROOT = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")

note = {
 "record": "closure_discrepancy",
 "at": "2026-11-25T07:16Z",
 "task": "task_005_gal3bp_glycan_aware_interface_refinement",
 "session_id": "20261123_115030_a92171",
 "monitor_label": "ledger_return_not_verified_in_native_parent:task5_subagent",
 "classification": "supported_api_limitation__duplicate_keyed_return_cannot_be_retired",
 "evidence": {
   "task5_controller_latest_json_completion": "complete=true at 07:03 with reasons=[]",
   "hourly_monitor_report": "complete=false, reasons=[ledger_return_not_verified_in_native_parent:task5_subagent, no_native_result_review_after_current_stage_validation]",
   "gap1_root_cause": "ledger import_return (ledger.py line 340) keys by payload.native_run_id or payload.run_id. benchmark-analyst return record.json had NO top-level native_run_id, so it was imported under shared campaign label 'task5_subagent' instead of its true native leaf 'sa-1-c4a5e0e0'.",
   "gap1_native_fact": "sa-1-c4a5e0e0 = monoclonal-benchmark-analyst, status=completed, parent=coordinator, present in native delivered_run_ids; research is NOT missing.",
   "gap1_sanctioned_action": "import-return with corrected native_run_id='sa-1-c4a5e0e0' succeeded (findings:8; retained under raw/benchmark_analyst_return_nativekey.json; its 8 finding IDs suffixed -nativekey, all decided incorporated).",
   "gap1_residual": "no ledger subcommand or source path can DELETE or re-key the original stale 'task5_subagent' return row; controller.closure() still flags that one row. Raw SQL / state.db edits are explicitly out of scope and were NOT performed. This is frozen-state protection behaving as designed (cf. task2 RETURN_KEY_RECONCILIATION.md).",
   "gap2_root_cause": "sole prior final review sa-0-1e00cc79 started 1795533271.9 BEFORE final validated stage e-benchmark-csv-v3 at 1795535354.6; controller.closure() lines 185-192 requires review start >= last validation.",
   "gap2_resolution": "fresh final review dispatched via antibody-specialist-v2 (sa-0-67ba912d) -> coordinator (sa-0-c5e708b8) -> leaf monoclonal-evidence-reviewer-v2 (sa-0-fc81c814), started 1795590478.4 post-validation, all delivered and verified against state.db. Artifact research/monoclonal-evidence-reviewer-v2/result_review_run004_fresh.json sha256 78b1b04a6ea823cf63b417305e533de96dea67ccc57853fb020fb9736322d932, verdict accept_with_notes, unresolved_required=[]. Recorded via supported ledger record-review API.",
   "no_state_db_edits": True, "no_completion_flags_forced": True, "no_scientific_rerun": True,
   "ledger_check_complete_after": {"complete": True, "plan_sha256": "a79c8cf9e26cb971e2009a164ce5434d8645ed503b43023a4361b638ef839ff3", "results_sha256": "e8d4576b757af5d9ff6713f7b128c60912b98e087efe3582b907e2eb03efe346", "reasons": []}
 },
 "conclusion": "Both monitor reasons were investigated with verifiable evidence. Gap 2 (stale review ordering) was a real fixable gap and has been repaired with an authentic fresh native review via the required hierarchy plus record-review. Gap 1 is a genuine keying defect in the task-owned ledger with a correctly-keyed duplicate return now present; the stale duplicate row cannot be retired by any supported API. Native provenance is complete (all 7 roles delivered, both reviews fully returned), and the task-owned ledger check-complete is true. The single residual controller flag is documentation-only duplication, not missing science or a missing native return."
}
p = ROOT/"raw/closure_discrepancy_20261125T0716Z.json"
p.write_text(json.dumps(note, indent=1))
print("wrote:", p, "sha256:", hashlib.sha256(p.read_bytes()).hexdigest())
print("verdict classification:", note["classification"])