import pandas as pd, json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
VH="EVQLVQSGAEVKKPGESLRISCKGSGYSFSTYWISWVRQMPGKGLEWMGKIYPGDSYTNYSPSFQGQVTISADKSISTAYLQWSSLKASDTAMYYCARGYGIFDYWGQGTLVTVSS"
VL="SYELTQPPSVSVSPGQTASITCSGDNIGDQYAHWYQQKPGQSPVLVIYQDKNRPSGIPERFSGSNSGNTATLTISGTQAMDEADYYCATYTGFGSLAVFGGGTKLTVLG"
POS={'hcdr1':(25,33),'hcdr2':(50,58),'hcdr3':(96,105)}
def build(h1,h2,h3):
    s=list(VH)
    for r,seq in [('hcdr1',h1),('hcdr2',h2),('hcdr3',h3)]:
        a,b=POS[r]; assert len(seq)==b-a,(r,seq); s[a:b]=list(seq)
    return ''.join(s)
rows=[]
for scope in ['hcdr3_only','hcdr123']:
    d=pd.read_csv(f'{root}/runs/{scope}/results_manual.csv')
    loss=[c for c in d.columns if c.startswith('ce_loss')]
    d['loss']=d[loss].mean(axis=1)
    for i,r in d.iterrows():
        h1=r['hcdr1'] if scope=='hcdr123' else 'GYSFSTYW'
        h2=r['hcdr2'] if scope=='hcdr123' else 'IYPGDSYT'
        h3=r['hcdr3']
        rows.append({'scope':scope,'idx':int(i),'loss':float(r['loss']),'h1':h1,'h2':h2,'h3':h3,'vh':build(h1,h2,h3)})
allc=pd.DataFrame(rows)
# dedupe by CDR triple, keep best loss; top 3 per scope plus native reference
ded=allc.sort_values('loss').drop_duplicates(['h1','h2','h3'])
sel=[{'id':'reference_utomilumab','scope':'reference','vh':VH,'loss':None,'h1':'GYSFSTYW','h2':'IYPGDSYT','h3':'ARGYGIFDY'}]
for scope in ['hcdr3_only','hcdr123']:
    sub=ded[ded.scope==scope].head(3)
    for j,(_,r) in enumerate(sub.iterrows(),1):
        sel.append({'id':f'{scope}_rank{j}','scope':scope,'vh':r.vh,'loss':r.loss,'h1':r.h1,'h2':r.h2,'h3':r.h3})
for s in sel: s['vl']=VL
p=root+'/raw/fold_set.json'; write_file(p,json.dumps(sel,indent=2)+'\n')
print('fold set',len(sel))
for s in sel: print(s['id'], s['h1'],s['h2'],s['h3'],'loss',s['loss'])
print('sha',hashlib.sha256(open(p,'rb').read()).hexdigest())
