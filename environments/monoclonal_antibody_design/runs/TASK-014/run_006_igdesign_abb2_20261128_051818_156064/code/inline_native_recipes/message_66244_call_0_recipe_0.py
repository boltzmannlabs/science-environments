from sci_tools import terminal
print(terminal("ls /home/boltzmann10/anaconda3/envs | grep -iE 'boltz|esm|openfold|alphafold|protein'")["output"])
print(terminal("/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c 'import boltz; print(boltz.__file__)' 2>&1 | head -5")["output"])
print(terminal("find /home/boltzmann10 -maxdepth 5 -type d -name 'boltz*' 2>/dev/null | head -20")["output"])
P="/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/modules/"
print(terminal("grep -ril 'AntiBMPNN' %s | head -10"%P)["output"])
print(terminal("grep -n -A25 '## AntiBMPNN' %sprotein-toolbox.md %sprotein-optimization.md 2>/dev/null | head -70"%(P,P))["output"])