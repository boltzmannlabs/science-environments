from sci_tools import terminal
OUT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/runs_w2/boltz2_predictions"
r = terminal(f"""
echo '=== timestamps ==='
stat -c '%y %n' "$OUT/2q8b_H_L_A.boltz.log" "$OUT/2q8b_H_L_A.done" "$OUT/driver.log" "$OUT/2q8b_H_L_A.prep.log"
echo '=== prep log ==='
cat "$OUT/2q8b_H_L_A.prep.log"
echo '=== base boltz version ==='
/home/boltzmann10/anaconda3/bin/boltz --version 2>&1 | head -2
echo '=== struct-filter boltz version ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz --version 2>&1 | head -2
echo '=== struct-filter CLI use_msa_server ==='
/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz predict --help 2>&1 | grep -i 'use_msa' | head -3
echo '=== test_msa mtime ==='
stat -c '%y %n' "$OUT/test_msa/boltz_results_2q8b_H_L_A/msa/2q8b_H_L_A_0.csv" 2>/dev/null
""", timeout=60)
print(r["output"][:4000])
