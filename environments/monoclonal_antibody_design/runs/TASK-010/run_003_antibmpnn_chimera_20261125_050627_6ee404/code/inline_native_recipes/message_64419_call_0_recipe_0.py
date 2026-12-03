from sci_tools import terminal
r=terminal("""
echo '=== reviewer evidence for pin copies ==='
grep -o '[^\"]*2cd87a2e[^\"]*\\|[^\\\"]*24ba0b64[^\\\"]*\\|[^\\\"]*319a0452[^\\\"]*' /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z/research_handoffs/evidence_review_preflight.json | head -20
echo '=== git status of science-environments ==='
cd /home/boltzmann10/new_agent_scienece_env/science-environments && git status --short 2>&1 | head -20
echo '=== git log for task file ==='
cd /home/boltzmann10/new_agent_scienece_env/science-environments && git log --oneline -3 -- environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md 2>&1 | head -5
""", timeout=60)
print(r["output"][:4000])
