from sci_tools import terminal
r=terminal("""
echo '=== mtimes of changed files ==='
stat -c '%y %s %n' /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design/reference.md 2>&1
echo '=== search for pinned-hash copies ==='
for H in 2cd87a2eb38897f04f6c2cfbaf63b2a5ac203d821fd5c675a465f3698502ff55 24ba0b64965cc1d16f85f9e96c1a7da8f6afbc0b50eb1974eada965aa817e929 319a04525d05e9590a01acc751b7794b12829b6c1b335aa809ba6658e0dfb57b; do
  echo "--- $H ---"
  find /home/boltzmann10/MONOCLONAL_SUBAGENT /home/boltzmann10/new_agent_scienece_env -type f 2>/dev/null | while read f; do
    [ $(stat -c %s "$f" 2>/dev/null) -gt 1000000 ] && continue
    FH=$(sha256sum "$f" 2>/dev/null | cut -d' ' -f1)
    [ "$FH" = "$H" ] && echo "MATCH: $f"
  done | head -5
done
""", timeout=120)
print(r["output"][:4000])
