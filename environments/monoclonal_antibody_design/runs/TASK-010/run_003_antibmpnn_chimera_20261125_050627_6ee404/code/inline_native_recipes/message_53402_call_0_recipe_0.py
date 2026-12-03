from sci_tools import read_file
# Check published reference values from the benchmark research
r = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/benchmark/sources/mean_results.csv", limit=30)
print("MEAN RESULTS:")
print(r["content"][:3000])
r2 = read_file("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/benchmark/sources/raad_results.csv", limit=30)
print("\nRAAD RESULTS:")
print(r2["content"][:3000])
