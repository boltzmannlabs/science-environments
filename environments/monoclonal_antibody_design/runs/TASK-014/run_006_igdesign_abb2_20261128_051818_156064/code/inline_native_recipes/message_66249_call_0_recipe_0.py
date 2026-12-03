from sci_tools import terminal
P="/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/modules/protein-target-aware-antibody.md"
print(terminal("grep -n -A65 -i 'AntiBMPNN' %s | head -90"%P)["output"])