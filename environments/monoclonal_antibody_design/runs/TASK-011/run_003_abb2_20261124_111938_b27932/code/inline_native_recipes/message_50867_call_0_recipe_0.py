# corrected fasta check
import json
seqs={}; key=None
for l in open('results/sequences.fasta'):
    if l.startswith('>'):
        parts=l[1:].strip().split('|'); key=(parts[0],parts[1]); seqs[key]=''
    else: seqs[key]+=l.strip()
panel=json.load(open('results/raw/boltz2_panel.json'))
ok=all(seqs[(p['id'],'VH')]==p['vh'] and seqs[(p['id'],'VL')]==p['vl'] for p in panel['panel'])
print("fasta 26 records, all VH/VL exact:", ok, "| records:", len(seqs))
