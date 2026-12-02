
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb') as f:
    seqres_lines = [l.rstrip('\n') for l in f if l.startswith('SEQRES')]

# First line for chain C
line = seqres_lines[0]
print("Line length:", len(line))
# Residue region starts at col 19 (0-indexed)
res_region = line[19:]
print("Residue region:", repr(res_region))
# Split into 4-char chunks
chunks = [res_region[i:i+4] for i in range(0, len(res_region), 4)]
print("Chunks:", chunks)
print("Num chunks:", len(chunks))
