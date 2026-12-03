import json, urllib.request, urllib.error
key = [l.split('=',1)[1].strip() for l in open('/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env') if l.startswith('BOLTZMANN_API_KEY')][0]
INP = "/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_001_her2_trastuzumab_interaction_optimization/run_001_antibmpnn_matched/inputs"
payloads = json.load(open(INP + "/boltz2_payloads.json"))
p = payloads[1]
body = json.dumps({"experimentData": p["experiment_data"], "job_name": "Boltz2",
                   "experimentName": "Boltz-2 task001 cand %s" % p["candidate_id"]}).encode()
req = urllib.request.Request("https://nodeapis.boltzmann.co/api/submit-job", data=body,
                             headers={"Authorization": "[REDACTED]"+key, "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req, timeout=120) as r:
        print(r.read().decode()[:500])
except urllib.error.HTTPError as e:
    print("HTTP", e.code)
    print(e.read().decode()[:1000])
