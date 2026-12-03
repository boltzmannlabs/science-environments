from sci_tools import terminal
ROOT="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design"
PY="/home/boltzmann10/anaconda3/envs/struct-filter/bin/python"
OUT=f"{ROOT}/runs_w2/boltz2_predictions"
r = terminal(f"""
{py:=echo} """, timeout=30) if False else terminal(f"""
{PY} {ROOT}/work/build_empty_msa_yaml.py {OUT} 2q8b_H_L_A 2r0l_H_L_A 2xwt_A_B_C
echo '=== head ==='; head -8 {OUT}/2q8b_H_L_A.empty.yaml
""", timeout=30)
print(r["output"][:2000])
