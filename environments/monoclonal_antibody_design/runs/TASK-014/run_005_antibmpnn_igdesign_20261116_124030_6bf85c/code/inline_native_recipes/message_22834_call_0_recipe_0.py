import json, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
vh,vl=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2/boltz2_t014r001_hcdr123_scope_s13.json")))["Protein_Sequences"]
pdb=os.path.join(R1,"raw/boltz2/hcdr123_s13/boltz_pdb/boltz_pdb/1_model_0.pdb")
ca={}
for line in open(pdb):
    if line.startswith("ATOM") and line[12:16].strip()=="CA":
        ca.setdefault(line[21],{})[int(line[22:26])]=T.get(line[17:20].strip(),'X')
mvh="".join(ca['A'][i] for i in sorted(ca['A']))
mvl="".join(ca['B'][i] for i in sorted(ca['B']))
print("VH echo exact:", mvh==vh, "| VL echo exact:", mvl==vl)
print("pos32:", mvh[32], "pos105:", mvh[105])
assert mvh==vh and mvl==vl
print("RESULT IDENTITY VERIFIED: returned model == intended candidate (all 227 residues)")
