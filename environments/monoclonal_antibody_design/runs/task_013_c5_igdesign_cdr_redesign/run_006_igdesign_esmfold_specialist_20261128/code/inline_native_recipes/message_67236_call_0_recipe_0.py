import csv, json
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
ref=json.load(open(RUN+"/analysis/reference_domains.json")); VH=ref["vh"]; VL=ref["vl"]
NAT={"HCDR1":"GYIFSNYW","HCDR2":"ILPGSGST","HCDR3":"ARYFFGSSPNWYFDV"}
POS={"HCDR1":(26,33),"HCDR2":(51,58),"HCDR3":(97,111)}
def aar(s,n): return 0.0 if len(s)!=len(n) else sum(a==b for a,b in zip(s,n))/len(n)
def build_vh(row):
    v=list(VH)
    for k,(a,b) in POS.items():
        kl=k.lower()
        if kl in row:
            s=row[kl].strip(); assert len(s)==len(NAT[k]); v[a-1:b]=s
    return "".join(v)
cands=[]
for scope,p in [("hcdr3_100","runs/pools/hcdr3_pool.csv"),("hcdr123_100","runs/pools/hcdr123_pool.csv")]:
    for i,row in enumerate(csv.DictReader(open(RUN+"/"+p)),1):
        c=build_vh(row); h3=aar(row["hcdr3"],NAT["HCDR3"])
        joint=(aar(row["hcdr1"],NAT["HCDR1"])*8+aar(row["hcdr2"],NAT["HCDR2"])*8+h3*15)/31 if scope=="hcdr123_100" else h3
        cands.append({"candidate_id":f"{'ig3' if scope=='hcdr3_100' else 'ig123'}_s{i:03d}","scope":scope,
                      "sample_index":i,"vh":c,"hcdr3":row["hcdr3"],"hcdr3_aar":round(h3,4),"joint_aar":round(joint,4)})
seen=set(); uniq=[]
for c in sorted(cands,key=lambda x:-x["joint_aar"]):
    if c["vh"] in seen: continue
    seen.add(c["vh"]); uniq.append(c)
pick=[]
for scope,n in [("hcdr3_100",2),("hcdr123_100",2)]:
    pick.extend([c for c in uniq if c["scope"]==scope][:n])
assert len({c["hcdr3"] for c in pick})==len(pick)
assert len({c["vh"] for c in pick})==len(pick)
json.dump({"reference_vh":VH,"reference_vl":VL,"candidates":pick},open(RUN+"/analysis/candidate_selection.json","w"),indent=2)
for c in pick: print(c["candidate_id"],c["scope"],c["hcdr3"],"hcdr3_aar",c["hcdr3_aar"],"joint",c["joint_aar"])
