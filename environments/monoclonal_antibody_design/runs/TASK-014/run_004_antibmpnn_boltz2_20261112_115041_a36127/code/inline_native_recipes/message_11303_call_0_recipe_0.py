p = "/home/boltzmann10/Agent-Scientist/plugins/boltzmann/skills/boltzmann-tools/references/modules/protein-toolbox.md"
text = open(p).read()
# Find the igdesign section
import re
idx = text.lower().find("ig design")
print(text[idx-200:idx+4000])
