import json, os, hashlib
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
ER=os.path.join(R,"inputs","execution_records")
fv=os.path.join(R,"inputs","fv_osocimab.pdb")
sha=hashlib.sha256(open(fv,'rb').read()).hexdigest()
res={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
atom={'A':{}, 'B':{}}
for line in open(fv):
    if line.startswith('ATOM') and line[12:16].strip()=='CA':
        ch=line[21]; num=int(line[22:26]); rn=line[17:20].strip()
        if ch in atom: atom[ch][num]=res.get(rn,'X')
vh=''.join(atom['A'][k] for k in sorted(atom['A']))
vl=''.join(atom['B'][k] for k in sorted(atom['B']))
ref_vl="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"
ref_vh="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"
checks={"chain_A_VH_length_120":len(vh)==120,"chain_B_VL_length_107":len(vl)==107,
 "hcdr1_positions_26_33_value":vh[25:33],"hcdr1_matches_native":vh[25:33]=="GFTFSQYG",
 "hcdr2_positions_51_58_value":vh[50:58],"hcdr2_matches_native":vh[50:58]=="IGPSGGST",
 "hcdr3_positions_97_109_value":vh[96:109],"hcdr3_matches_native":vh[96:109]=="TRGGPYYYYGMDV",
 "vl_identical_to_reference":vl==ref_vl,"vh_identical_to_reference":vh==ref_vh,
 "numbering_contiguous_A_1_120":sorted(atom['A'])==list(range(1,121)),
 "numbering_contiguous_B_1_107":sorted(atom['B'])==list(range(1,108))}
verif={"stage":"S1_input_preparation",
 "tool":"local verification from ATOM CA records (prep_fv_pdb.py output re-verified 2026-11-16)",
 "input_file":"inputs/fv_osocimab.pdb","sha256":sha,
 "sequences":{"vh":vh,"vl":vl},"checks":checks,
 "all_checks_passed":all(v for v in checks.values() if isinstance(v,bool)),
 "correction_note":"earlier draft workflow.md said VL 109 aa; actual Fv PDB chain B is 107 aa (crystal construct ends K107) and byte-identical to the reference VL — corrected in workflow.md"}
json.dump(verif,open(os.path.join(ER,"input_verification.json"),"w"),indent=1)
print("S1 checks passed:",verif["all_checks_passed"])
