from sci_tools import terminal
import json
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
recs=[("C_DESIGN","6b0a69d8f6e78e99d59f77d2","hcdr3"),("C_DESIGN","6b0a69e7a107027e78aba300","hcdr123")]
rec={"upload_receipt":"fdf0ee6b38914670894bbcdc269f8fa4","upload_sha256":"c59de3b4361ffe29d336329a2bd4e8efe564eb8e5b25ca013e3be3d6176dc100","jobs":recs}
open(R+"/inputs/execution_records/antibmpnn_submissions.json","w").write(json.dumps(rec,indent=1))
for _,jid,_ in recs:
    print(terminal("python3 %s --root %s record-job --stage C_DESIGN --job-id %s --state accepted"%(L,R,jid))["output"])