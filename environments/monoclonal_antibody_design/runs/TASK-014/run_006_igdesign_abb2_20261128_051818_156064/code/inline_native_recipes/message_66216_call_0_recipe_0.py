from sci_tools import read_file
P="/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/modules/"
for f in ["protein-structure-prediction.md","protein-toolbox.md"]:
    print("=====",f)
    print(read_file(P+f)["content"][:11000])