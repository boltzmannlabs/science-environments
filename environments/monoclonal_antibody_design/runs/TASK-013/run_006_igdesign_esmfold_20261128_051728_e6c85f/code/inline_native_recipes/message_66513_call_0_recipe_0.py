from sci_tools import terminal
print(terminal("""
echo '=== scripts referencing ag_crop / task13 igdesign ==='
grep -rl 'ag_crop' /home/boltzmann10/MONOCLONAL_SUBAGENT /home/boltzmann10/new_agent_scienece_env /home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify 2>/dev/null | grep -iE '\\.py$' | sed -n '1,40p'
echo '=== task13 igdesign driver under science-environments src ==='
find /home/boltzmann10/new_agent_scienece_env/science-environments -type f -name '*.py' 2>/dev/null | xargs grep -l 'ag_crop\|hcdr3_100' 2>/dev/null | sed -n '1,30p'
echo '=== any run_igdesign local task13 driver anywhere ==='
find /home/boltzmann10 -type f -name '*.py' 2>/dev/null | xargs grep -l '5i5k_HLB\|Eculizumab' 2>/dev/null | sed -n '1,30p'
""")["output"])
