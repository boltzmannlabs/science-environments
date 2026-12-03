from sci_tools import terminal
R="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_014_fxi_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
o=terminal("cd %s && python3 code/build_bundle.py"%R)
print(o["output"][:3000],o.get("stderr","")[:2000])
print(terminal("ls -la %s/fxi_results/"%R)["output"])
print(terminal("wc -l %s/fxi_results/designed_sequences.fasta %s/fxi_results/shortlist.csv %s/fxi_results/benchmark_comparison.csv"%(R,R,R))["output"])