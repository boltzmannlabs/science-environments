import subprocess, json
cmd=["python3","/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/native_campaign/controller.py",
     "--config","/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_6_12_20261124T111609Z/task9_subagent/controller.json","--read-only"]
r=subprocess.run(cmd,capture_output=True,text=True,timeout=120)
print("rc",r.returncode, r.stderr[:300])
d=json.loads(r.stdout)
rt=d["routing"]
print("delivered:",rt["delivered_run_ids"])
print("failed_schema:",rt["failed_output_contract_run_ids"])
print("missing roles:",rt["missing_return_roles"])
print("active:",rt["active"])
print("issues:",rt["issues"])
print("fully_returned_review_ids:",rt["fully_returned_review_ids"])
print("\nLEDGER completion:",d["ledger"]["completion"])
print("\nCLOSURE:",json.dumps(d["completion"],indent=1))
