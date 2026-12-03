from sci_tools import terminal
r = terminal("find /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz -name '*.py' | head -20 && echo --- && grep -rn 'def parse_fasta' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/ 2>/dev/null", timeout=30)
print(r["output"][:3000])
# check the MSA file format produced in test_msa
r2 = terminal("head -3 /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions/test_msa/boltz_results_2q8b_H_L_A/msa/2q8b_H_L_A_0.csv && wc -l /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions/test_msa/boltz_results_2q8b_H_L_A/msa/*.csv", timeout=30)
print(r2["output"][:2000])
