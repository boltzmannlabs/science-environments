import csv, json, hashlib
RUN="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_013_c5_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z"
NAT={"HCDR1":"GYIFSNYW","HCDR2":"ILPGSGST","HCDR3":"ARYFFGSSPNWYFDV"}
# reference VH domain (first 122) and VL domain (first 107) from extracted chain seqs
VH="QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
VL="DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIKRTV"
assert len(VH)==122 and len(VL)==107, (len(VH),len(VL))
assert VH[25:33]==NAT["HCDR1"] and VH[50:58]==NAT["HCDR2"] and VH[96:111]==NAT["HCDR3"], "native CDR mismatch"
print("VH/VL verified; native CDRs match")
POS={"HCDR1":(26,33),"HCDR2":(51,58),"HCDR3":(97,111)}
def aar(s,n): return 0.0 if len(s)!=len(n) else sum(a==b for a,b in zip(s,n))/len(n)
def build_vh(row):
    v=list(VH)
    for k,(a,b) in POS.items():
        kl=k.lower()
        if kl in row:
            s=row[kl].strip()
            assert len(s)==len(NAT[k]), (kl,s)
            v[a-1:b]=s
    return "".join(v)
# gather all samples with scores, pick distinct by (hcdr3,HCDR123 joint)
pools=[("hcdr3_100","runs/pools/hcdr3_pool.csv"),("hcdr123_100","runs/pools/hcdr123_pool.csv")]
cands=[]
for label,p in pools:
    for i,row in enumerate(csv.DictReader(open(RUN+"/"+p)),1):
        c=build_vh(row)
        h3=aar(row["hcdr3"],NAT["HCDR3"])
        if label=="hcdr123_100":
            joint=(aar(row["hcdr1"],NAT["HCDR1"])*8+aar(row["hcdr2"],NAT["HCDR2"])*8+h3*15)/31
        else: joint=h3
        cands.append({"candidate_id":f"{'ig3' if label=='hcdr3_100' else 'ig123'}_s{i:03d}","scope":label,
                      "sample_index":i,"vh":c,"hcdr3":row["hcdr3"],"hcdr3_aar":round(h3,4),"joint_aar":round(joint,4)})
# dedupe by VH, sort by joint AAR desc, pick 2 hcdr3 + 2 hcdr123, distinct HCDR3
seen=set(); uniq=[]
for c in sorted(cands,key=lambda x:-x["joint_aar"]):
    if c["vh"] in seen: continue
    seen.add(c["vh"]); uniq.append(c)
pick=[]
for scope,n in [("hcdr3_100",2),("hcdr123_100",2)]:
    got=[c for c in uniq if c["scope"]==scope][:n]
    pick.extend(got)
# assert distinct HCDR3
assert len({c["hcdr3"] for c in pick})==len(pick), "non-distinct HCDR3"
json.dump({"reference_vh":VH,"reference_vl":VL,"candidates":pick},open(RUN+"/analysis/candidate_selection.json","w"),indent=2)
for c in pick: print(c["candidate_id"],c["scope"],c["hcdr3"],c["hcdr3_aar"],c["joint_aar"])
print("TOTAL candidates:",len(pick))
