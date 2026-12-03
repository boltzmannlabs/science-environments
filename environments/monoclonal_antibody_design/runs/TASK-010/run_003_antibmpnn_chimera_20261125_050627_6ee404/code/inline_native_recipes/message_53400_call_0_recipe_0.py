from sci_tools import terminal, web_search
import json
# Check published comparator values available in benchmark research
r = terminal("find /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/benchmark -type f | head -20", timeout=30)
print(r["output"])
r = terminal("grep -rl 'published\\|leaderboard\\|reference_values' /home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/research/benchmark/ 2>/dev/null | head", timeout=30)
print(r["output"])
