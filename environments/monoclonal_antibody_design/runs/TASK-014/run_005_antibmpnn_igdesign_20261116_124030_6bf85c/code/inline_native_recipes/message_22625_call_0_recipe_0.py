import json, os, csv, zipfile
A="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design"
R1=os.path.join(A,"results/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone")
T={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}

payload=json.load(open(os.path.join(A,"src/task_014_fxi_igdesign_cdr_redesign/run_001_antibmpnn_fixed_backbone/inputs/submitted_requests/boltz2/boltz2_t014r001_hcdr123_scope_s13.json")))["Protein_Sequences"]
rows=list(csv.DictReader(open(os.path.join(R1,"raw/hcdr123_scope/antibmpnn_results.csv"))))
csv_vh=rows[12]["heavy_chain"]; csv_vl=rows[12]["light_chain"]

# LITERAL string as typed in the boltzmann_submit tool call for D08/s13 (from session transcript):
typed="EVQLLESGGGLVQPGGSLRLSCAASGFTFSSYGMDWVRQAPGKGLEWVSGISSSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCARDGDYDYYAMDYWGQGTTVTVSS"
typed_vl="DIQMTQSPSSLSASVGDRVTITCQASQDISNYLNWYQQKPGKAPKLLIYDASNLETGVPSRFSGSGSGTDFTFTISSLQPEDIATYYCQQANSFPVTFGGGTKVEIK"

# model: full CA records with numbering for chain A; also SEQRES
pdb=os.path.join(R1,"raw/boltz2/hcdr123_s13/boltz_pdb/boltz_pdb/1_model_0.pdb")
ca=[]; seqres={}
for line in open(pdb):
    if line.startswith("ATOM") and line[12:16].strip()=="CA":
        ca.append((line[21], int(line[22:26]), line[26], line[17:20].strip(), line[30:54]))
    if line.startswith("SEQRES"):
        ch=line[11]
        seqres.setdefault(ch,[]).extend(line[19:].split())
model_vh="".join(T.get(r[2] if False else r[3],'X') for r in ca if r[0]=='A')
model_vl="".join(T.get(r[3],'X') for r in ca if r[0]=='B')
seqres_vh="".join(T.get(x,'X') for x in seqres.get('A',[]))
print("n CA A/B:", sum(1 for r in ca if r[0]=='A'), sum(1 for r in ca if r[0]=='B'))
print("SEQRES present:", {k:len(v) for k,v in seqres.items()})

def cmp(name,a,b):
    d=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    print(f"{name}: len {len(a)}/{len(b)} diffs={d} " + " ".join(f"{i}:{b[i]}->{a[i]}" for i in d))

cmp("model vs payload", model_vh, payload[0])
cmp("model vs CSV13", model_vh, csv_vh)
cmp("model vs typed", model_vh, typed)
cmp("typed vs payload", typed, payload[0])
cmp("typed vs CSV13", typed, csv_vh)
print("payload==CSV13:", payload[0]==csv_vh, "| payload VL==CSV VL:", payload[1]==csv_vl)
print("model VL==payload VL:", model_vl==payload[1])
if seqres_vh:
    cmp("SEQRES vs payload", seqres_vh, payload[0])
    cmp("SEQRES vs model", seqres_vh, model_vh)
# zip contents: any input echo?
z=os.path.join(R1,"raw/boltz2/hcdr123_s13")
for f in os.listdir(z):
    print("zip item:", f)
# check model against ALL unique candidates (payload mixup test)
gate=json.load(open(os.path.join(R1,"mask_gate_results.json")))
uniques={r["vh"]:r["candidate_id"] for sc in ("hcdr3_scope","hcdr123_scope") for r in gate["rows"][sc]}
hits=[cid for vh,cid in uniques.items() if vh==model_vh]
print("model matches any unique candidate:", hits)
nat="EVQLLESGGGLVQPGGSLRLSCAASGFTFSQYGMDWVRQAPGKGLEWVSGIGPSGGSTVYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCTRGGPYYYYGMDVWGQGTTVTVSS"
print("model==native:", model_vh==nat)
# residue-level dump around diff region
for ch,num,icode,rn,xyz in ca:
    if ch=='A' and 100<=num<=110:
        print("A",num,icode or '-',rn)
