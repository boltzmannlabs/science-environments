import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
fv=os.path.join(R,"inputs","fv_osocimab.pdb")
res={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
atom={'A':{}, 'B':{}}
for line in open(fv):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch=line[21]; num=int(line[22:26]); rn=line[17:20].strip()
        if ch in atom: atom[ch][num]=res.get(rn,'X')
vh=''.join(atom['A'][k] for k in sorted(atom['A']))
vl=''.join(atom['B'][k] for k in sorted(atom['B']))
missing=[k for k in range(1,110) if k not in atom['B']]
print("VH len", len(vh), "VL len", len(vl))
print("B missing residue numbers:", missing)
ref_vl="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
print("VL == reference:", vl==ref_vl, "| len ref:", len(ref_vl))
print("VL:", vl)
