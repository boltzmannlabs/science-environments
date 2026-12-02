pdb = open("/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_001_antibmpnn_matched/structures/reference_scFv_TREM2_boltz2_prediction.pdb")
chains = {}
order = []
for ln in pdb:
    if ln.startswith("ATOM"):
        ch = ln[21]
        rn = int(ln[22:26])
        if ch not in chains:
            chains[ch] = {}
            order.append(ch)
        chains[ch][rn] = ln[17:20]
three2one = {"ALA":"A","ARG":"R","ASN":"N","ASP":"D","CYS":"C","GLN":"Q","GLU":"E","GLY":"G",
             "HIS":"H","ILE":"I","LEU":"L","LYS":"K","MET":"M","PHE":"F","PRO":"P","SER":"S",
             "THR":"T","TRP":"W","TYR":"Y","VAL":"V"}
print("chain order:", order)
seqs = {}
for ch in order:
    resn = [chains[ch][k] for k in sorted(chains[ch])]
    seq = "".join(three2one.get(r, "X") for r in resn)
    seqs[ch] = seq
    print(f"chain {ch}: {len(seq)} aa, numbering {min(chains[ch])}-{max(chains[ch])}")
    print("  ", seq[:60])
REF_VH = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"
LINKER = "GGGGSGGGGSGGGGS"
TREM2 = None
for ch, s in seqs.items():
    if s.startswith("DIQMT"):
        print(f"\nchain {ch} == ref VL?", s == REF_VL)
    if s.startswith("EVQL") or s.startswith("SMEVQL"):
        print(f"chain {ch} == ref VH?", s == REF_VH, "| == VH[2:]?", s == REF_VH[2:])
    if "EVQL" not in s and "DIQMT" not in s:
        TREM2 = (ch, s)
if TREM2:
    print(f"\nTREM2 chain {TREM2[0]}: {len(TREM2[1])} aa")
    print(TREM2[1])
# scFv single-chain present?
joined = "".join(seqs[ch] for ch in order)
print("\nfull scFv (VH+linker+VL) present as one chain?", any(s == REF_VH+LINKER+REF_VL or s == REF_VH[2:]+LINKER+REF_VL for s in seqs.values()))
