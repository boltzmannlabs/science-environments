import math, collections, json, sys

RES = "/home/boltzmann10/new_agent_scienece_env/science-environments-pr-bispecific-antibody-design/environments/bispecific_antibody_design/results/TASK-002-tnf-il6r-tandem-scfv-optimization/RUN-20261203-001"

# residue layout of assumed model #1 (Ada scFv - G4S - Toci scFv, VH-VL order, C-term His6 tags)
ADA_VH=115; ADA_VL=110; TOCI_VH=113; TOCI_VL=107
L1=15; L2=5; TAG=6
a1=ADA_VH; a2=a1+L1; a3=a2+ADA_VL; a4=a3+TAG; b0=a4+L2
b1=b0+TOCI_VH; b2=b1+L1; b3=b2+TOCI_VL; b4=b3+TAG

DOMAINS = {
 'Ada_VH':(1,a1),'Ada_intraL':(a1+1,a2),'Ada_VL':(a2+1,a3),'Ada_tag':(a3+1,a4),
 'inter_scFv_L':(a4+1,b0),'Toci_VH':(b0+1,b1),'Toci_intraL':(b1+1,b2),'Toci_VL':(b2+1,b3),'Toci_tag':(b3+1,b4)}

def domain_of(r):
    for k,(lo,hi) in DOMAINS.items():
        if lo<=r<=hi: return k
    return 'other'

def atoms(f):
    out=[]
    for l in open(f):
        if l.startswith('ATOM'):
            out.append((l[21], int(l[22:26]), l[17:20].strip(), (float(l[30:38]),float(l[38:46]),float(l[46:54]))))
    # (chain at col 21; resseq cols 22-26; coords 30-54 per this file's layout)
    return out

report={}
for f,name in [('boltz_pdb/1_model_0.pdb','model_1__TNF-alpha'),('boltz_pdb/2_model_0.pdb','model_1__IL-6R')]:
    A=atoms(f)
    Aa=[(r,p) for c,r,a,p in A if c=='A']
    Bb=[(r,p) for c,r,a,p in A if c=='B']
    # contacts
    dom_contacts=collections.Counter(); res_contact=set()
    for r,p in Aa:
        for r2,p2 in Bb:
            if abs(p[0]-p2[0])<5 and abs(p[1]-p2[1])<5 and abs(p[2]-p2[2])<5 and math.dist(p,p2)<4.5:
                dom_contacts[domain_of(r)]+=1
                res_contact.add(r)
    # b-factors mean per chain
    bfA=[float(l[60:66]) for l in open(f) if l.startswith('ATOM') and l[21]=='A']
    bfB=[float(l[60:66]) for l in open(f) if l.startswith('ATOM') and l[21]=='B']
    # radius of gyration of complex (chain A + interface residues of B)
    ncont_res=len({domain_of(r) for r in res_contact})
    report[name]={
      'scFv_residues_in_interface': len(res_contact),
      'domain_contact_counts': dict(dom_contacts),
      'mean_pLDDT_scFv': round(sum(bfA)/len(bfA),2),
      'mean_pLDDT_antigen': round(sum(bfB)/len(bfB),2),
    }
    print(name, json.dumps(report[name], indent=2))

json.dump(report, open(f"{RES}/boltz2/interface_analysis.json","w"), indent=2)
print("saved interface_analysis.json")
