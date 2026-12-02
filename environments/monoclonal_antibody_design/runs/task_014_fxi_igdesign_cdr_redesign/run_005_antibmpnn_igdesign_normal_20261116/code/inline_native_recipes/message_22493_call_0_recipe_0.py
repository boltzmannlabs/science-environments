# hcdr123_s13 vh mismatch — compare prediction VH vs submitted payload
import json, os
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
SUB=os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2")
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq=""
for line in open(os.path.join(R1,"raw/boltz2/hcdr123_s13/boltz_pdb/boltz_pdb/1_model_0.pdb")):
    if line.startswith("ATOM") and line[12:16].strip()=="CA" and line[21]=="A":
        seq+=T.get(line[17:20].strip(),"X")
payload=json.load(open(os.path.join(SUB,"boltz2_t014r001_hcdr123_scope_s13.json")))["Protein_Sequences"][0]
print("pred  :",seq)
print("payld :",payload)
print("equal :",seq==payload)
print("diff positions:", [i for i,(a,b) in enumerate(zip(seq,payload)) if a!=b])
# Also compare with the platform results CSV row for s13 (sample 13)
import csv
rows=list(csv.DictReader(open(os.path.join(R1,"raw/hcdr123_scope/antibmpnn_results.csv"))))
print("platform s13:", rows[12]["heavy_chain"][:60])
print("payload CDR3:", payload[96:109], "| platform CDR3:", rows[12]["heavy_chain"][96:109])
