import json, urllib.request, urllib.error
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
# poll ALL prodigy docs
import sys
state = json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs/prodigy_state.json"))
for cid, st in state.items():
    body = json.dumps({"docId": st["doc"], "job_name": "Prodigy"}).encode()
    req = urllib.request.Request("https://nodeapis.boltzmann.co/api/result", data=body,
                                 headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"}, method="GET")
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            d = json.loads(r.read())
        print(cid, "->", d.get("status"))
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:160]
        print(cid, "->", msg)
