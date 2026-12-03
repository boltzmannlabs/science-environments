import sys, os, json, time
sys.path.insert(0, "/home/boltzmann10/Agent-Scientist")
os.environ["SCI_HOME"] = "/home/boltzmann10/.sci"
import sci_bootstrap
sys.path.insert(0, '/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/monitor')
import native_helpers as n
from sci_cli.background_chats import request

HOME = "/home/boltzmann10/.sci"
TASK_ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_007_huj3_gp120_fixed_framework_design"
NEW_CHAT = "eb5aba51d32c4dcc9265f288345e6bde"
SESSION_ID = "20261124_144106_4b9a2f"

MESSAGE = (
    'Recovery continuation for the task_007 research-dispatch vehicle. The earlier '
    'delegate_task return was killed by a provider quota outage (HTTP 429, now reset). '
    'All five leaf workers already COMPLETED and their records are on disk under '
    'research/workers/ (antigen-researcher-v2, antibody-tool-scout-v2, '
    'antibody-workflow-scientist-v2, monoclonal-benchmark-analyst, '
    'monoclonal-evidence-reviewer-v2 .json). Do NOT re-dispatch any worker or repeat '
    'research. Remaining steps only: (1) validate the five on-disk records as the '
    'consolidated return (all five present, schema_version 2.0, findings intact; note '
    'the evidence-reviewer status=blocked item ER-002 is a digest-registration defect '
    'owned by MAIN, content validates); (2) write '
    'research/returns/research_return.json as {"vehicle_session_id": '
    '"20261124_144106_4b9a2f", "dispatched_at": <utc>, "specialist_run_id": '
    '"sa-0-a1211fa2", "coordinator_run_id": "sa-0-251a3d2e", "leaf_returns": [the five '
    'record objects verbatim from disk], "consolidated": {summary of portfolio + '
    'readiness + ER-002 digest reconciliation need}, "validation": '
    '{"five_workers_present": true, "native_run_ids": [worker run ids]}, "note": '
    '"coordinator final JSON consolidation interrupted by provider 429; assembled '
    'from completed on-disk worker records"}; (3) reply with a short confirmation and '
    'STOP. No scientific execution, no locks, no job submissions, no file edits '
    'outside research/returns/.'
)
assert len(MESSAGE) < 1900

worker = next(w for w in request("status", home=HOME)["chats"] if w["id"] == NEW_CHAT)
print("state:", worker.get("state"))
target = {"alias": "task7_research_vehicle", "session_id": SESSION_ID, "chat_id": NEW_CHAT,
          "known_session_ids": [SESSION_ID]}
receipt = n.steer(worker, target, MESSAGE, HOME)
print(json.dumps(receipt))
