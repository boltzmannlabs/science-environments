import re
p="igdesign_preflight.py"
t=open(p).read()
t=t.replace('"gal3bp_results/inputs/gal3bp_w1_ref_complex/igdesign_input_complex.pdb"','"igdesign_input_complex.pdb"')
# robust: force absolute correct path
t=re.sub(r'PDB = ".*"','PDB = "/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"',t)
open(p,"w").write(t)
print(open(p).read()[:400])
