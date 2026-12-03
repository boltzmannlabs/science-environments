from sci_tools import read_file
import re

# Read the pdb_antibody.py from scratch (already downloaded)
with open('/home/boltzmann10/.sci/cache/scratch/tslp_igdesign/igdesign_pdb_antibody.py') as f:
    content = f.read()

# Show the key parts: class definition and methods related to chain parsing
# Find def lines
for i, line in enumerate(content.split('\n')):
    if re.match(r'\s*(def |class )', line):
        print(i, line)
print('---total lines:', len(content.split('\n')))
