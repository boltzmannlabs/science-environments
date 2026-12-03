from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
echo '=== ST1 status ==='; ps aux | grep -c '[R]unning_AntiBMPNN_run'
echo '=== generation logs ==='; ls -la {NR}/runs/generation/raw/ 2>/dev/null | head
echo '=== ST1 log tail ==='; tail -15 {NR}/.execution/attempts/87517016498e41caaca06e6f806e7699/output.log 2>/dev/null
echo '=== abmpnn run logs ==='; tail -10 {NR}/runs/generation/raw/seed42/run.log 2>/dev/null
""", timeout=30)
print(r["output"][:3000])
