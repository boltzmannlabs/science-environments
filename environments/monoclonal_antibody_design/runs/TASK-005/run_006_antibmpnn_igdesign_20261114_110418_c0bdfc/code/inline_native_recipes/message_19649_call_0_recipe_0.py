# Inspect what get_seqres_seq returns directly (debug chain-ID column)
f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
entries=[]
for line in open(f):
    line=line.rstrip("\n")
    if line[:6]!="SEQRES": continue
    print(repr(line[:25]))
    if len(entries)>3: break
    entries.append(line)
