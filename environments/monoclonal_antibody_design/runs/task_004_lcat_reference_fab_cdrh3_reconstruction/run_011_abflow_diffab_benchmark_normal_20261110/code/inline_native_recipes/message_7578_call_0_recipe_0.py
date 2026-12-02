
# Inspect exact column layout of original SEQRES
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb') as f:
    for line in f:
        if line.startswith('SEQRES') and line[11] == 'C':
            orig = line.rstrip('\n')
            break
print(repr(orig[:40]))
print("len:", len(orig))
# Column positions (0-indexed)
for i, ch in enumerate(orig[:30]):
    print(i, repr(ch))
