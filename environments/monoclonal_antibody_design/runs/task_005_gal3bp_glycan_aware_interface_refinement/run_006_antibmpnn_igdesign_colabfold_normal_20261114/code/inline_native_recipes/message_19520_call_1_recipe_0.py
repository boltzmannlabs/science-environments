import json
E="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
c=json.load(open(f"{E}/configs/task_009_trem2_scfv_design/run_001_antibmpnn_matched.json")
)
# print stages + any antibmpnn-ish entries generically
def walk(o,p=""):
    if isinstance(o,dict):
        if any("antibmpnn" in str(k).lower() or "antibmpnn" in str(v).lower() for k,v in o.items() if isinstance(v,str)) and ("payload" in json.dumps(o)[:200] or "mask" in json.dumps(o)):
            pass
        for k,v in o.items(): walk(v,f"{p}.{k}")
    elif isinstance(o,list):
        for i,v in enumerate(o): walk(v,f"{p}[{i}]")
print("top keys:", list(c.keys()))
print("n stages:", len(c.get("stages",[])))
for s in c.get("stages",[]):
    print("--", s.get("stage_id"), s.get("status"))
    for tc in s.get("tool_calls",[]):
        print("   call:", tc.get("call_id"), "|", tc.get("tool"), "|", tc.get("status"))
        if tc.get("parameters"): print("      params:", json.dumps(tc["parameters"])[:800])
        if tc.get("request_payload"): print("      payload:", json.dumps(tc["request_payload"])[:800])