parent = "EVQLVESGGGLVQPGGSLRLSCAASGSIFNQYAMAWFRQAPGKEREFVAGMGAVPHYGEFVKGRFTISRDNSKNTVYLQMNSLRAEDTAVYYCARSKSTYISYNSNGYDYWGQGTLVTVSS"
print("parent len:", len(parent))
print("CDR1 26-33 (1-based):", parent[25:33])
print("full CDR3 segment 94-110 (1-based):", parent[93:110])
print("CDR3 mask 97,101,103-106:", [(p, parent[p-1]) for p in [97,101,103,104,105,106]])
print("protected 98-100:", [(p, parent[p-1]) for p in [98,99,100]])
import hashlib
print("parent sha256:", hashlib.sha256(parent.encode()).hexdigest())
# residues around 94-110 for context
print("context 90-115:", parent[89:115])
