from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
r = terminal(f"""
echo '=== v3 BOLTZ + flags ==='; grep -nE 'BOLTZ=|use_msa|seed|out_dir' {ROOT}/code/W2_S2_boltz2_predict_pilot_v3.sh
echo '=== v4 ==='; grep -nE 'BOLTZ=|use_msa|seed|out_dir' {ROOT}/code/W2_S2_boltz2_predict_pilot_v4.sh
echo '=== v5 ==='; grep -nE 'BOLTZ=|use_msa|seed|out_dir' {ROOT}/code/W2_S2_boltz2_predict_pilot_v5.sh
echo '=== mtimes ==='; stat -c '%y %n' {ROOT}/runs_w2/boltz2_predictions/2q8b_H_L_A.boltz.log {ROOT}/runs_w2/boltz2_predictions/2q8b_H_L_A.done {ROOT}/runs_w2/boltz2_predictions/driver.log {ROOT}/runs_w2/boltz2_predictions/test_msa/boltz_results_2q8b_H_L_A/msa/2q8b_H_L_A_0.csv 2>/dev/null
""", timeout=30)
print(r["output"][:4000])
