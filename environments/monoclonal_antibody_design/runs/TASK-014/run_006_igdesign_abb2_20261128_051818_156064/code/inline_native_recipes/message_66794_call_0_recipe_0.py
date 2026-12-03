from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
for scope in ["hcdr3","hcdr123"]:
    src="/home/boltzmann10/.sci/workspace/outputs/task014_%s/antibmpnn_results.zip"%scope
    dst=R+"/results/raw/antibmpnn/"+scope
    terminal("mkdir -p %s && unzip -o -q %s -d %s"%(dst,src,dst))
print(terminal("find %s/results/raw/antibmpnn -type f -printf '%%p %%s\\n' | sort | head -30"%R)["output"])
print(terminal("head -3 %s/results/raw/antibmpnn/hcdr3/antibmpnn_results.csv"%R)["output"])