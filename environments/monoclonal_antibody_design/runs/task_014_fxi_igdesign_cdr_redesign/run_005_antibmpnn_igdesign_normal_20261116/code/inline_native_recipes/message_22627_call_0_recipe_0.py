import json, os, csv
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
payload=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2/boltz2_t014r001_hcdr123_scope_s13.json")))["Protein_Sequences"][0]
rows=list(csv.DictReader(open(os.path.join(R1,"raw/hcdr123_scope/antibmpnn_results.csv"))))
csv_vh=rows[12]["heavy_chain"]
pdb=os.path.join(R1,"raw/boltz2/hcdr123_s13/boltz_pdb/boltz_pdb/1_model_0.pdb")
ca={}
for line in open(pdb):
    if line.startswith("ATOM") and line[12:16].strip()=="CA" and line[21]=='A':
        ca[int(line[22:26])]=T.get(line[17:20].strip(),'X')
model="".join(ca[i] for i in sorted(ca))
nat="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"
print("pos:      32   105")
print("payload :", payload[32], " ", payload[105])
print("CSV s13 :", csv_vh[32], " ", csv_vh[105])
print("model   :", model[32], " ", model[105])
print("native  :", nat[32], " ", nat[105])
print("payload==CSV:", payload==csv_vh)
print("model[105] context 96-108:", model[96:109], "| payload HCDR3:", payload[96:109], "| CSV HCDR3:", csv_vh[96:109])
print("model HCDR1 25-32:", model[25:33], "| payload HCDR1:", payload[25:33], "| CSV HCDR1:", csv_vh[25:33])
# also: does the model sequence match ANY of the other 39 samples (cross-delivery)?
allv=[r["heavy_chain"] for sc in ("hcdr3_scope","hcdr123_scope") for r in csv.DictReader(open(os.path.join(R1,"raw",sc,"antibmpnn_results.csv")))]
hits=[i+1 for i,v in enumerate(allv) if v==model]
print("model equals sample#:", hits)
