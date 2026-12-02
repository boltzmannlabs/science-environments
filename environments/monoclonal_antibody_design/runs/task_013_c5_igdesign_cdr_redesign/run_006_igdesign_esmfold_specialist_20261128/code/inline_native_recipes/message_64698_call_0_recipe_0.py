from sci_tools import terminal
import hashlib, os
pins={
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign.md":"7ef98b17c067fdad84beec276cb87bfca3eba80db111bba8ae8a89cc57df9a66",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign/reference.md":"6d41c14407231f0faece467387c4b214f8edbfd01088bd0bec79429506ec4e23",
"/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/ENVIRONMENT_SPEC.md":"13ab42a290732b930361ca5f7c6ab67a81b24a43bb62c10a9130d7d69a4c6e47"}
for p,h in pins.items():
    try:
        d=hashlib.sha256(open(p,'rb').read()).hexdigest()
        print(("OK  " if d==h else "DRIFT"), p, d)
    except Exception as e:
        print("MISSING", p, e)
# find ledger.py and completion records
r=terminal("find /home/boltzmann10/.sci/skills -name 'ledger.py' 2>/dev/null; echo '---COMPLETION RECS---'; find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign -iname '*complete*' -o -iname '*status*' 2>/dev/null; echo '---SUBAGENT RUNS---'; find /home/boltzmann10/.sci/subagent-runs -maxdepth 2 -type f 2>/dev/null | sed -n '1,40p'")
print(r["output"])
