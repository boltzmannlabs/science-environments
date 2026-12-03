# Verify the deposited numbering is Kabat by checking CDR loop contents at Kabat definitions
import json
seq_vh = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
seq_vl = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"
d = {i+1: a for i, a in enumerate(seq_vh)}
dl = {i+1: a for i, a in enumerate(seq_vl)}
print("VH Kabat H1 31-35:", "".join(d[i] for i in range(31, 36)))
print("VH Kabat H2 50-65:", "".join(d[i] for i in range(50, 66)))
print("VH Kabat H3 95-102:", "".join(d[i] for i in range(95, 103)))
print("VL Kabat L1 24-34:", "".join(dl[i] for i in range(24, 35)))
print("VL Kabat L2 50-56:", "".join(dl[i] for i in range(50, 57)))
print("VL Kabat L3 89-97:", "".join(dl[i] for i in range(89, 98)))
# interface residues observed from crystal: VH 33,50,52,55,57,58,59,99,101-105 ; VL 28-32,49,50,53,66,91-94
print("VH interface 33,50,52,55,57-59,99,101-105:", "".join(d[i] for i in [33,50,52,55,57,58,59,99,101,102,103,104,105]))
print("VL interface 28-32,49,50,53,66,91-94:", "".join(dl[i] for i in [28,29,30,31,32,49,50,53,66,91,92,93,94]))
