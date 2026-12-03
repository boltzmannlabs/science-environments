from sci_tools import terminal
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
echo '=== generated files ==='; find {NR}/runs/generation/raw -type f | grep -vE 'log|jsonl' | head -20
echo '=== one fasta headers ==='; F=$(find {NR}/runs/generation/raw/seed42 -name '*.fa' -o -name '*.fasta' | head -1); echo "$F"; grep -c '^>' "$F"; grep '^>' "$F" | head -8
""", timeout=30)
print(r["output"][:3000])
