import json, datetime
blocker = {
  "recorded_at": "2026-11-24T14:12:00Z",
  "phase": "research_dispatch",
  "blocker": "Specialist dispatch unavailable in this conversation snapshot",
  "detail": "delegate_task catalog returned 0 specialists after session continuation/restarts. antibody-specialist-v2 definition exists on disk (/home/boltzmann10/.sci/subagents/antibody-specialist-v2.json, enabled=true, children=[monoclonal-research-coordinator]) but the conversation snapshot no longer registers it: 'Specialist antibody-specialist-v2 is not enabled in this conversation. Review /subagents and start /new.' Runtime note says specialist set needs a new conversation.",
  "prior_attempts": [
    {"assignment_id": "1dfaa7cbe5a64b5ab82d68011df3c0ae", "outcome": "interrupted", "cause": "wave-1 child dispatch used informal name monoclonal-benchmark-analyst; canonical is antibody-design-analyst", "returns": "none"},
    {"assignment_id": "d0f774c2229c40c995cbfe642b75879d", "outcome": "failed", "cause": "HTTP 429 before any child dispatch", "returns": "none"},
    {"assignment_id": "a2ddd28e0d054278b838af421a98487f", "outcome": "failed", "cause": "HTTP 429 before any child dispatch", "returns": "none"}
  ],
  "accepted_jobs": [],
  "state_preserved": ["ledger init done", "tool_catalog.json + sidecars exported", "task root + research/ created"]
}
p="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/research/dispatch_blocker.json"
open(p,"w").write(json.dumps(blocker, indent=2))
print("written", p)
