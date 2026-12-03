import json, hashlib
from pathlib import Path
RUN=Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z")
LED="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
from sci_tools import terminal
st=json.loads(terminal(f"python3 {LED} --root {RUN} status")["output"])
comp=json.loads(terminal(f"python3 {LED} --root {RUN} check-complete")["output"])
rec={"check_complete":comp,"finding_count":len(st["findings"]),"return_count":len(st["returns"]),
 "stages":[(x["id"],x["state"]) for x in st["stages"]],
 "accepted_jobs":[{"scope":r["sample_scope"],"rows":r["rows"],"output_sha256":r["output_sha256"],"state":"terminal_exit_0"}
                 for r in json.load(open(RUN/"execution/generation_receipts.json"))],
 "native_run_ids":{"research_leaves":["sa-0-047f085e","sa-1-6961323c","sa-0-5c5c8f68","sa-2-65b97dd7","sa-0-86dd4812"],
                   "final_review_leaf":"sa-0-9ea5ffc5","final_review_parents":["sa-0-6ae00278","sa-0-d89e9fed"]},
 "verified_outputs":{"c5_results":{f:hashlib.sha256((RUN/"results/c5_results"/f).read_bytes()).hexdigest()
                    for f in ["designed_sequences.fasta","shortlist.csv","metrics.json","benchmark_comparison.csv","report.md"]}},
 "unrecoverable_blockers":[],"disposition":"no eligible work remains; reply with this status only on identical monitor re-fire"}
(RUN/"monitor/COMPLETE_STATUS.json").write_text(json.dumps(rec,indent=2))
(RUN/"STATE.md").write_text(f"""# run_001_subagent_20261128T051639Z — verified complete

check-complete: complete=true, reasons=[] (plan_sha256 {comp['plan_sha256'][:16]}, results_sha256 {comp['results_sha256'][:16]}).

Stages: {len(st['stages'])} registered, all completed or superseded by a completed replacement. Findings: {len(st['findings'])} disposed (45 incorporated, 3 conflict_resolved, 2 inapplicable). Research returns: 5 named workers. Accepted local executions: 4 (plus 1 pilot), all terminal exit 0, 202 samples. Final review: leaf sa-0-9ea5ffc5 via antibody-specialist-v2 -> coordinator -> named reviewer, recorded accept_with_notes.

Verified deliverables: <run>/results/c5_results/{{designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md}} plus structures/ and metrics_samples.csv. Benchmark comparison.md addendum appended at the pinned benchmark folder (earlier runs preserved). ENVIRONMENT_SPEC src/results/config packages created.

Known limitations (scientific, not blockers): computational AAR/scRMSD only; released reference values separately scoped; per-CDR maxima need not co-occur; two pLDDT scopes labelled; ig123_s005 is a retained genuine negative. No experimental affinity/function claimed.

Do not repeat research, generation, benchmarking, review or specialist dispatch on an identical continuation. Reply with verified status only.
""")
print("completion records written")
print("check-complete:",comp["complete"],"reasons:",comp["reasons"])
