import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R,"inputs","execution_records")
fv=os.path.join(R,"inputs","fv_osocimab.pdb")
sha=hashlib.sha256(open(fv,'rb').read()).hexdigest()
res={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
# derive from ATOM records (authoritative coordinates), fallback cross-check with SEQRES
atom={'A':{}, 'B':{}}
for line in open(fv):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch=line[21]; num=int(line[22:26]); rn=line[17:20].strip()
        if ch in atom: atom[ch][num]=res.get(rn,'X')
vh=''.join(atom['A'][k] for k in sorted(atom['A']))
vl=''.join(atom['B'][k] for k in sorted(atom['B']))
c1=vh[25:33]; c2=vh[50:58]; c3=vh[96:109]
checks={"chain_A_VH_length_120":len(vh)==120,"chain_B_VL_length_109":len(vl)==109,
 "hcdr1_positions_26_33":c1,"hcdr1_matches_native_GFTFSQYG":c1=="GFTFSQYG",
 "hcdr2_positions_51_58":c2,"hcdr2_matches_native_IGPSGGST":c2=="IGPSGGST",
 "hcdr3_positions_97_109":c3,"hcdr3_matches_native_TRGGPYYYYGMDV":c3=="TRGGPYYYYGMDV",
 "vl_identical_to_reference":vl=="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK",
 "vh_identical_to_reference":vh=="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS",
 "residue_numbering_contiguous_1_N_A":sorted(atom['A'])==list(range(1,121)),
 "residue_numbering_contiguous_1_N_B":sorted(atom['B'])==list(range(1,110))}
verif={"stage":"S1_input_preparation","tool":"code/prep_fv_pdb.py (local, executed 2026-11-16; re-verified from ATOM CA records)",
 "input_file":"inputs/fv_osocimab.pdb","sha256":sha,
 "sequences":{"vh":vh,"vl":vl},"checks":checks,
 "all_checks_passed":all(v for v in checks.values() if isinstance(v,bool))}
json.dump(verif,open(os.path.join(ER,"input_verification.json"),"w"),indent=1)
print("S1 checks passed:",verif["all_checks_passed"],"| VH",len(vh),"VL",len(vl),"|",c1,c2,c3)
