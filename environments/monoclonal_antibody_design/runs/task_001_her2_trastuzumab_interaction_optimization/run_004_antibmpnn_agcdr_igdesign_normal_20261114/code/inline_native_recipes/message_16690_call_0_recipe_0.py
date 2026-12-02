ONE2THREE = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
res = {}
for l in open("complex_hl_a_seqres.pdb"):
    if l.startswith("ATOM"):
        ch = l[21]
        res.setdefault(ch, {}).setdefault(int(l[22:26]), l[17:20])
for ch in sorted(res):
    s = "".join(ONE2THREE[res[ch][k]] for k in sorted(res[ch]))
    print(ch, len(s), s[:60])
VH = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
VL = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGSRSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"
print("H==VH:", "".join(ONE2THREE[res['H'][k]] for k in sorted(res['H'])) == VH)
print("L==VL:", "".join(ONE2THREE[res['L'][k]] for k in sorted(res['L'])) == VL)
