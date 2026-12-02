import re, json
cur=None; out={}
lines=open("anarci_candidates").read().splitlines()
for line in lines:
    if line.startswith("# ") and "_V" in line:
        name=line[2:].strip(); out[name]={}; cur=name; continue
    m=re.match(r"#\|(human)\|([A-Z])\|", line)
    if cur and m: out[cur]["chain_type"]=m.group(2)
    m2=re.match(r"#\|human\|([A-Z0-9\-\*\.]+)\|([\d.]+)\|([A-Z0-9\-\*\.]+)\|([\d.]+)\|", line)
    if cur and m2 and "germline" not in out[cur]:
        out[cur]["germline"]={"v":m2.group(1),"vid":float(m2.group(2)),"j":m2.group(3),"jid":float(m2.group(4))}
    # liabilities: unpaired cysteine, ASN glycosylation motif in CDRs -> simple scan post-hoc
print(json.dumps(out, indent=1))
json.dump(out, open("anarci_candidates_summary.json","w"), indent=2)
# quick developability liability scan on candidate sequences
cand=json.load(open("/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w2_cdr_design/outputs/extracted/candidate_designs.json"))
sel={c["candidate"]:c for c in cand if c["candidate"] in ("G3BPD-14","G3BPD-04","G3BPD-17")}
def liabilities(seq):
    liab=[]
    for i in range(len(seq)-1):
        if seq[i]=="C" and seq[i+1]=="C": liab.append((i+1,"CC"))
    for i in range(len(seq)-2):
        if seq[i:i+2]=="NG" or seq[i:i+2]=="NS": liab.append((i+1,seq[i:i+2]))
    if seq.count("M")>4: liab.append((0,"Met-rich"))
    if seq.count("W")>5: liab.append((0,"Trp-rich"))
    return liab
for name,c in sel.items():
    print(name, "VH liab:", liabilities(c["vh"]), "VL liab:", liabilities(c["vl"]))
