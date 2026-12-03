import csv, json, hashlib, shutil, os
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
R=root+'/tnfrsf9_results/'
# 1) shortlist: restore old off-by-one attribution
rows=list(csv.DictReader(open(R+'shortlist.csv')))
by={r['candidate_id']:r for r in rows}
s={r['label']:r for r in json.load(open(root+'/raw/scrmsd.json'))}
# old mapping: rank1 row <- rank2 fold; rank2 row <- rank3 fold; rank3 row blank
for cid,tag in [('hcdr123_rank1','hcdr123_rank2'),('hcdr123_rank2','hcdr123_rank3')]:
    r=by[cid]; r['structural_model']=tag
    for k in ('HCDR1','HCDR2','HCDR3','HCDR123','Fv'): r['scrmsd_'+k]=s[tag][k]
    r['seq_match']=str(s[tag]['seq_match'])
with open(R+'shortlist.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
# 2) benchmark: drop n_semantics column
brows=list(csv.DictReader(open(R+'benchmark_comparison.csv')))
fields=[x for x in brows[0].keys() if x!='n_semantics']
with open(R+'benchmark_comparison.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=fields); w.writeheader()
    for r in brows: w.writerow({k:r[k] for k in fields})
# 3) report: remove the added UNAVAILABLE row
rep=open(R+'report.md').read()
rep=rep.replace('| hcdr123 rank1 (GYTFTNYW) | UNAVAILABLE (missubmitted fold) | — | — | — | — | — |\n','')
open(R+'report.md','w').write(rep)
old={'shortlist.csv':'292a6349502dec5acc7aa6e7f218a2f616c7c5deeaa466c3046717d8fe5abccf',
 'benchmark_comparison.csv':'6ccf65f888ddf9c93a3dd342daddb8c5e65397aecde23c98327a827ba2eab602',
 'report.md':'d34df2f0b0a17d7c2c34bdd1644d5542e83d78a21640da7210092ce4b2840e6b'}
for f,h in old.items():
    cur=hashlib.sha256(open(R+f,'rb').read()).hexdigest()
    print(f,'restored',cur==h,cur[:12])
