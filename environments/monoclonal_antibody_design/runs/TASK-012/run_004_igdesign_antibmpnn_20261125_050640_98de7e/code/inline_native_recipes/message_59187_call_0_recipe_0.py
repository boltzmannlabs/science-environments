from sci_tools import terminal
for rid in ["sa-0-64213dca","sa-0-aad488aa","sa-0-ffd3256c","sa-1-2b4e3cf4","sa-2-67f27c00","sa-0-fc616f3b","sa-0-38f51667"]:
    r=terminal(f"python3 -c \"import json;d=json.load(open('/home/boltzmann10/.sci/subagent-runs/{rid}.json'));print({k:d.get(k) for k in ('run_id','specialist','status','parent_run_id','parent_session_id','root_run_id','session_id','created_at','finished_at')})\"")
    print(rid, "->", r["output"].strip()[:400])
