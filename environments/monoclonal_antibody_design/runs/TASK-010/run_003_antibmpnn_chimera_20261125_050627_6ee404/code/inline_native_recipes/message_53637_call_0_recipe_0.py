from sci_tools import terminal
# Inspect the existing test_msa dir and the pilot input format
r = terminal("""
ls -R /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions/test_msa | head -20
echo '--- boltz parse_fasta MSA handling ---'
grep -n 'def parse_fasta' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/io.py
""", timeout=30)
print(r["output"])
r = terminal("sed -n '/def parse_fasta/,/^def /p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/io.py | head -80", timeout=30)
print(r["output"][:5000])
