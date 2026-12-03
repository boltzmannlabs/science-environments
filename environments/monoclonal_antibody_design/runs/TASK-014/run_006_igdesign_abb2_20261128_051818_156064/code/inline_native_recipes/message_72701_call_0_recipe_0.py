from sci_tools import terminal
N="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/alternatives_20261128T170632Z"
print(terminal("find %s -name 'armA_selection.json' -o -name 'armB_samples.csv' -o -name 'panel_phase.json' | sort"%N)["output"])
print(terminal("grep -n '^N =' %s/src/code/armA_reselect.py %s/src/code/freeze_panel.py"%(N,N))["output"])