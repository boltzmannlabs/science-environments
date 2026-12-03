import numpy as np

THREE2ONE = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

def load_pdb(path):
    """Return ordered dict chain -> (seq, CA coords list) using only ATOM CA records."""
    chains = {}
    for line in open(path):
        if line.startswith('ATOM') and line[12:16].strip() == 'CA':
            ch = line[21]
            res = THREE2ONE.get(line[17:20].strip(), 'X')
            if line[26:27] != ' ':  # insertion code
                continue
            try:
                x, y, z = float(line[30:38]), float(line[38:46]), float(line[46:54])
            except ValueError:
                continue
            chains.setdefault(ch, ([], []))
            chains[ch][0].append(res)
            chains[ch][1].append((x, y, z))
    return {c: (''.join(s), np.array(xy)) for c, (s, xy) in chains.items()}

REF_VH = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"
# VH CDR positions (1-based, from earlier verified mapping on the 122-aa VH)
POS = {'H1': range(26,34), 'H2': range(51,59), 'H3': range(97,112)}
FW = [i for i in range(1,123) if not any(i in r for r in POS.values())]
# VH is 122 aa: positions 97-111 map onto string index 96..110. Confirm mapping on ref structure.

st = load_pdb('job/boltz_pdb/1_model_0.pdb')
print("reference chains:", {c: len(s) for c,(s,_) in st.items()})
for c,(s,_) in st.items():
    print(c, "matches VH" if s==REF_VH else ("matches VL" if s==REF_VL else f"other len {len(s)}"), s[:20], '...')
