from sci_tools import terminal
print("=== local predictors ===")
for cmd in ["ls /home/boltzmann10/anaconda3/envs | head -40",
            "python3 -c 'import esm; print(esm.__file__)' 2>&1 | head -3",
            "ls /home/boltzmann10/.cache/torch/hub/checkpoints/ 2>/dev/null | head -20",
            "find /home/boltzmann10 -maxdepth 5 -iname '*esmfold*' -o -iname 'esm2*' 2>/dev/null | head -20"]:
    print(cmd, "=>", terminal(cmd)["output"][:1500])
print("=== predict.py interface ===")
print(terminal("grep -n 'def run_inference\\|config_name\\|argparse' /home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign/predict.py | head -20")["output"])
print("=== task17 wrapper ===")
print(terminal("ls -la /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/src/task_017_tnfrsf9_igdesign_cdr_redesign/code/ 2>/dev/null | head -20")["output"])