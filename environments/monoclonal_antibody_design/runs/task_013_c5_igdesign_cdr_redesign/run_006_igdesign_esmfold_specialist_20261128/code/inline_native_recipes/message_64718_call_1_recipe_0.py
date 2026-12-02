from sci_tools import terminal
print(terminal("""
echo '=== ENV ROOT READMEs ==='
find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design -maxdepth 2 -iname 'readme*' -o -iname 'ENVIRONMENT_SPEC.md' 2>/dev/null | sort
echo '=== Task13 benchmark dir ==='
find /home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_013_c5_igdesign_cdr_redesign -maxdepth 2 -type f 2>/dev/null | sort
echo '=== Task17 IgDesign reference run (structure) ==='
T17=/home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z
find $T17 -maxdepth 3 -type f 2>/dev/null | sort | sed -n '1,160p'
""")["output"])
