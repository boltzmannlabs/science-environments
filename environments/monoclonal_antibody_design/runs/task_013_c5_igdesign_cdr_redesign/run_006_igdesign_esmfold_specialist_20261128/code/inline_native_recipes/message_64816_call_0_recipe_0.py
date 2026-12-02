from sci_tools import terminal
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
print(terminal(f"""
echo '=== boltzmann catalog candidates ==='
find /home/boltzmann10/.sci /home/boltzmann10/.sci/plugins -iname '*catalog*.json' 2>/dev/null | sed -n '1,30p'
echo '=== do export (correct home, no session pin -> omit session) ==='
python3 /home/boltzmann10/.sci/skills/monoclonal-main-execution/scripts/export_tool_catalog.py --home /home/boltzmann10/.sci --output {RUN}/research/tool_catalog.json 2>&1 | sed -n '1,30p'
echo '=== result ==='; ls -l {RUN}/research/tool_catalog*
""")["output"])
