import pandas as pd, json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
RAW=ROOT+'/results/il36r_results/raw'
NAT_VH=("QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRN"
        "KVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS")
NAT_VL=("QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSG"
        "SGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK")
CDR_SLICES={'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,108)}
def embed(cdrs):
    vh=NAT_VH
    for name,(a,b) in CDR_SLICES.items():
        if name in cdrs and cdrs[name]:
            assert len(cdrs[name])==b-a,(name,cdrs[name])
            vh=vh[:a]+cdrs[name]+vh[b:]
    return vh
panel=[{'member_id':'reference','source_run':None,'vh':NAT_VH,'vl':NAT_VL,'selection':'unmodified Spesolimab reference (rank-0 control)'}]
# IgDesign W1 HCDR3: ascending CE loss, distinct
df=pd.read_csv(RAW+'/hcdr3_100.csv').drop_duplicates(subset=['hcdr3']).sort_values('ce_loss_independent_hcdr3').head(3)
for i,row in df.iterrows():
    cd={c:row[c] for c in ['hcdr3']}
    panel.append({'member_id':f'igdesign_hcdr3_top{i+1}','source_run':'W1','vh':embed(cd),'vl':NAT_VL,'selection':f'rank {i+1} by CE loss {row.ce_loss_independent_hcdr3:.4f}','cdrs':cd})
# IgDesign W2 HCDR123: ascending summed CE, distinct
df2=pd.read_csv(RAW+'/hcdr123_100.csv')
df2['ce_sum']=sum(df2[f'ce_loss_independent_{c}'] for c in ['hcdr1','hcdr2','hcdr3'])
df2=df2.drop_duplicates(subset=['hcdr1','hcdr2','hcdr3']).sort_values('ce_sum').head(3)
for i,row in df2.iterrows():
    cd={c:row[c] for c in ['hcdr1','hcdr2','hcdr3']}
    panel.append({'member_id':f'igdesign_hcdr123_top{i+1}','source_run':'W2','vh':embed(cd),'vl':NAT_VL,'selection':f'rank {i+1} by summed CE {row.ce_sum:.4f}','cdrs':cd})
# AntiBMPNN W3/W4: descending score, distinct
for tag,rid in [('hcdr3','antibmpnn_hcdr3'),('hcdr123','antibmpnn_hcdr123')]:
    m=pd.read_csv(RAW+f'/antibmpnn_{tag}_results.csv').drop_duplicates(subset=['heavy_chain']).sort_values('score',ascending=False).head(3)
    for i,row in m.iterrows():
        panel.append({'member_id':f'{rid}_top{i+1}','source_run':'W3' if tag=='hcdr3' else 'W4','vh':row.heavy_chain,'vl':row.light_chain,
                      'selection':f'rank {i+1} by generation score {row.score:.4f}','native_sample_index':int(row['sample'])})
# sanity
seen=set()
for p in panel:
    assert len(p['vh'])==119 and p['vl']==NAT_VL, p['member_id']
    fw=p['vh'][:25]+p['vh'][33:50]+p['vh'][58:96]+p['vh'][108:]
    nat_fw=NAT_VH[:25]+NAT_VH[33:50]+NAT_VH[58:96]+NAT_VH[108:]
    assert fw==nat_fw,p['member_id']
    assert p['vh'] not in seen or p['member_id']=='reference',p['member_id']
    seen.add(p['vh'])
out=ROOT+'/results/il36r_results/raw/boltz2_panel.json'
open(out,'w').write(json.dumps(panel,indent=2))
print('panel size',len(panel))
for p in panel:
    d=sum(a!=b for a,b in zip(p['vh'],NAT_VH))
    print(f"  {p['member_id']:26s} VH mutations={d:2d}  {p['selection'][:50]}")
print('sha',hashlib.sha256(open(out,'rb').read()).hexdigest())
