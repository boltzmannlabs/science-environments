ONE2THREE = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G","HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S","THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
res = {}
for l in open("complex_hl_a_seqres.pdb"):
    if l.startswith("ATOM"):
        ch = l[21]
        res.setdefault(ch, {}).setdefault(int(l[22:26]), l[17:20])
VH = "EVQLVESGGGLVQPGGSLRLSCAASGFNIKDTYIHWVRQAPGKGLEWVARIYPTNGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYCSRWGGDGFYAMDYWGQGTLVTVSS"
VL = "DIQMTQSPSSLSASVGDRVTITCRASQDVNTAVAWYQQKPGKAPKLLIYSASFLYSGVPSRFSGTDFTLTISSLQPEDFATYYCQQHYTTPPTFGQGTKVEIK"
h = "".join(ONE2THREE[res['H'][k]] for k in sorted(res['H']))
l = "".join(ONE2THREE[res['L'][k]] for k in sorted(res['L']))
print("H residues:", len(res['H']), "H==VH:", h == VH)
print("L residues:", len(res['L']), "L==VL:", l == VL)
print("A residues:", len(res['A']))
