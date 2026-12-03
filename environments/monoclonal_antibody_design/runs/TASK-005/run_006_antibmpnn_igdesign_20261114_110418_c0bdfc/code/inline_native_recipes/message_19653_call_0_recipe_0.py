f="/home/boltzmann10/.sci/cache/scratch/gal3bp_run/igdesign_input_complex.pdb"
n=0
for raw in open(f,"rb").readlines():
    line=raw.decode("utf-8","ignore").rstrip()
    if line[:6]=="SEQRES":
        n+=1
        if n<=2 or (line[11]=="C" and n<20):
            pass
print("total SEQRES lines:", n)
# replicate exact loop
entries=[]
for raw in open(f,"rb").readlines():
    line=raw.decode("utf-8","ignore").rstrip()
    if line[:6]!="SEQRES": continue
    if line[11]!="A": continue
    entries.append((int(line[6:10]), line[19:].split()))
print("chain A entries:", len(entries), "first:", entries[0])
res=[r for _,rs in sorted(entries) for r in rs]
print("joined len:", len("".join(res)))
