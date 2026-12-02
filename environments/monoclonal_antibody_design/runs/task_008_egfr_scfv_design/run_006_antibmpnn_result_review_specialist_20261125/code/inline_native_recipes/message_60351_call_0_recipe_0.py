from pathlib import Path
import json
TASK=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
# Check benchmark protocol + evidence handoff for E12 endpoint definition and mandatory status
for fn in ['research/benchmark_protocol.md','research/evidence_review_handoff.json']:
    p=TASK/fn
    txt=p.read_text()
    print(f"=== {fn} ({len(txt)} chars) ===")
    # print E12-related lines
    for i,line in enumerate(txt.splitlines()):
        if 'E12' in line or 'developab' in line.lower() or 'endpoint' in line.lower()[:40]:
            print(f"  L{i+1}: {line[:300]}")
