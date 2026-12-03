three2one = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def chains(path):
    out = {}
    for ln in open(path):
        if ln.startswith("ATOM") and ln[12:16].strip() == "CA":
            c = ln[21]
            out.setdefault(c, {"nums": [], "seq": ""})
            out[c]["nums"].append(int(ln[22:26]))
            out[c]["seq"] += three2one.get(ln[17:20].strip(), "X")
    return out

REF_VH = "SMEVQLLESGGGLVSPGGSLRLSCAASGFTFSYYYMGWVRQAPGKGLEWVSGISPSSGYTYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARYYYGYYYSHMDYWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCRASQSISSYLNWYQQKPGKAPKLLIYAASSLQSGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQQSRSGLHTFGQGTKLEIK"

import glob
p1 = glob.glob("/home/boltzmann10/new_agent_scienece_env/*/src/task_009*/run_001_antibmpnn_matched/inputs/complex_A_TREM2_H_VH_L_linkerVL.pdb")
print("run_001 input:", p1)
if p1:
    ch = chains(p1[0])
    for c, d in sorted(ch.items()):
        print(f"  chain {c}: n={len(d['nums'])} range {min(d['nums'])}-{max(d['nums'])} seq[:20]={d['seq'][:20]}")
        if len(d["nums"]) > 107:
            print(f"    contains VL at 16..122? VL match: {d['seq'][15:15+107] == REF_VL}")
            print(f"    CDR1 zone 42-47 (1-based): {d['seq'][41:47]}")
        else:
            print(f"    equals REF_VL: {d['seq'] == REF_VL}; CDR1 27-32: {d['seq'][26:32]}")

print()
print("=== agcdr samples: do 2 and 7 share sequences? ===")
base = "/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/agcdr_extracted"
for s in (2, 7):
    ch = chains(f"{base}/generated_structures/generated_sample_{s}.pdb")
    seqs = {c: d["seq"] for c, d in sorted(ch.items())}
    print(f"sample {s}: A(VH) len {len(seqs['A'])} == ref VH(123): {seqs['A'] == REF_VH}")
    print(f"          B(VL) len {len(seqs['B'])} == ref VL: {seqs['B'] == REF_VL}")
    if s == 2:
        s2 = seqs
    else:
        s7 = seqs
print("sample2 seqs == sample7 seqs:", s2 == s7)
# where do they differ from reference?
ch = chains(f"{base}/generated_structures/generated_sample_2.pdb")
vh, vl = ch["A"]["seq"], ch["B"]["seq"]
print("VH diffs vs ref:", [(i+1, vh[i], REF_VH[i]) for i in range(len(vh)) if vh[i] != REF_VH[i]][:20])
print("VL diffs vs ref:", [(i+1, vl[i], REF_VL[i]) for i in range(len(vl)) if vl[i] != REF_VL[i]][:20])
