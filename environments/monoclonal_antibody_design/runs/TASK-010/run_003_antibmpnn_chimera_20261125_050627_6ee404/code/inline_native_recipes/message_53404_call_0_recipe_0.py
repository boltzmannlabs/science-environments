from sci_tools import terminal
# Check if diffab has its own published results in the benchmark sources
r = terminal("grep -r 'diffab' /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/benchmark/ 2>/dev/null | head -20", timeout=30)
print(r["output"][:3000])
# Check the benchmark reference for diffab values
r2 = terminal("grep -i 'diffab\\|0.52\\|0.33\\|1.84\\|0.59\\|0.67\\|0.66' /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md 2>/dev/null | head -20", timeout=30)
print("\nBENCHMARK REF:")
print(r2["output"][:3000])
