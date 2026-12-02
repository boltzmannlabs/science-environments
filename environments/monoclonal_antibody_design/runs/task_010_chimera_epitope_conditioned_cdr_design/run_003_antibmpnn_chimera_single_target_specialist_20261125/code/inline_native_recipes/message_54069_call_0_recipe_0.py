from sci_tools import terminal
OUT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== test_msa processed manifest ==='
cat "$OUT/test_msa/boltz_results_2q8b_H_L_A/processed/manifest.json" 2>/dev/null | head -30
echo '=== test_msa msa csv header check ==='
head -1 "$OUT/test_msa/boltz_results_2q8b_H_L_A/msa/2q8b_H_L_A_0.csv" | cut -c1-100
echo '=== does yaml support msa path? ==='
grep -rn 'msa:' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/yaml.py 2>/dev/null | head -10
sed -n '1,120p' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/data/parse/yaml.py 2>/dev/null | head -120
""", timeout=30)
print(r["output"][:5000])
