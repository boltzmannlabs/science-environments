# Sequence-echo verification: predicted chains must match submitted VH/VL exactly
import json
pdb="boltz2/reference/boltz_pdb/1_model_0.pdb"
three={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seqs={}
for l in open(pdb):
    if l.startswith('ATOM') and l[17:20].strip() in three:
        ch=l[21]; key=(ch,l[22:27])
        seqs.setdefault(ch,{})
        seqs[ch][key]=three[l[17:20].strip()]
for ch in sorted(seqs):
    s=''.join(seqs[ch][k] for k in sorted(seqs[ch], key=lambda t:(int(t[1][:4].strip()) if t[1][:4].strip().lstrip('-').isdigit() else 0, t[1])))
    print(ch, len(s), s[:60])
ref=json.load(open('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_014_fxi_igdesign_cdr_redesign/run_002_igdesign_native_reconstruction/inputs/submitted_requests/boltz2_t014_reference_osocimab.json'))['Protein_Sequences']
got=[ ''.join(seqs[ch][k] for k in sorted(seqs[ch], key=lambda t:(int(t[1][:4].strip()) if t[1][:4].strip().lstrip('-').isdigit() else 0, t[1]))) for ch in sorted(seqs)]
assert got==ref, f"MISMATCH: got lengths {[len(g) for g in got]} vs ref {[len(r) for r in ref]}"
print("SEQUENCE ECHO OK: both chains identical to submitted reference VH/VL")
