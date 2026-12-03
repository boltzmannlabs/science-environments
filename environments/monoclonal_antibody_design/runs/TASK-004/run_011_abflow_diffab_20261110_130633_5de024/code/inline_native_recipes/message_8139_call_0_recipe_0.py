
# Verify CDR-H3 position in PDB vs dataset
AA3to1 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq = {}
with open('/home/boltzmann10/.sci/cache/scratch/lcat_task/5BV7.pdb') as f:
    for line in f:
        if line.startswith('ATOM') and line[21]=='C':
            resn = line[17:20].strip()
            if resn in AA3to1:
                rs = int(line[22:26].strip())
                if rs not in seq: seq[rs] = AA3to1[resn]

# Print PDB residues 94-117
print("PDB chain C residues 94-117:")
for rs in range(94, 118):
    marker = ""
    if 96 <= rs <= 114: marker = " <--- my CDR-H3 (96-114)"
    if 97 <= rs <= 115: marker = " <--- prior CDR-H3 (97-115)"
    print(f"  {rs}: {seq.get(rs,'?')} {marker}")

# Dataset VH sequence
vseq = "VQLVESGGGVVQPGRSLRLSCAASGFTFSSYGMHWVRQAPGKGLEWVAVIWYDGSNKFYEDSVKGRFTISRDNSKNTLYLQMDSLRAEDTAVYYCAREGAAVRSFYYSYYGMDVWGQGTTVTVSSA"
print(f"\nDataset VH length: {len(vseq)}")
print(f"Dataset VH[95:114] (0-idx, =1-idx 96-114): {vseq[95:114]}")
print(f"Dataset VH[96:115] (0-idx, =1-idx 97-115): {vseq[96:115]}")
print(f"Native CDR-H3 (dataset): AREGAAVRSFYYSYYGMDV")
