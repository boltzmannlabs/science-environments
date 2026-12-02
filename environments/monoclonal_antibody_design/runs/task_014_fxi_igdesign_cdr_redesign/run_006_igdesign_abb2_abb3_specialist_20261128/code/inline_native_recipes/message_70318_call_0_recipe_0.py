from sci_tools import terminal, read_file
import json,os,hashlib
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
L="/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py"
print("=== ledger status compact ===")
st=json.loads(terminal("python3 %s --root %s status"%(L,R))["output"])
print("complete",st["completion"],"findings",len(st["findings"]),"reviews",len(st["reviews"]))
for s in st.get("stages",[]): print(s.get("id"),s.get("state"),s.get("updated"))
print("=== produced result files ===")
for p,ds in [("results",["qc_results.json","aar_metrics.json","panel.json","raw/sequence_echo_manifest.json"]),("results/raw",["hcdr3_1shot_samples.csv","hcdr3_best100_samples.csv","hcdr123_1shot_samples.csv","hcdr123_best100_samples.csv"])]:
    for f in ds:
        q=os.path.join(R,p,f)
        print(p+"/"+f, os.path.getsize(q) if os.path.exists(q) else "MISSING", hashlib.sha256(open(q,'rb').read()).hexdigest()[:16] if os.path.exists(q) else "")
print("=== job ids ===")
print(read_file(R+"/inputs/execution_records/boltz2_doc_ids.json")["content"][:2500])
print("=== task16 ABB2 leads ===")
B="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_016_tslp_igdesign_cdr_redesign"
print(terminal("find %s -type f -printf '%%p %%s\\n' | sort | head -40"%B)["output"])
print(terminal("find /home/boltzmann10 -maxdepth 6 -iname '*abb2*' -o -iname '*abb3*' 2>/dev/null | head -30")["output"])