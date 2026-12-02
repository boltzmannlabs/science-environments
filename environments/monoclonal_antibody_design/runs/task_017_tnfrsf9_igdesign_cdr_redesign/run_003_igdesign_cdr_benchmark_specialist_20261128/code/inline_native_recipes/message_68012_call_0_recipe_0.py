import json, shutil, csv, hashlib, os
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
# Old hashes from BUNDLE_canonical evidence
old={'designed_sequences.fasta':'90c4d89b75c1b7d3d93fe5ca9de94c59027f735cdb88e4d5f4312c848b89775f',
 'shortlist.csv':'292a6349502dec5acc7aa6e7f218a2f616c7c5deeaa466c3046717d8fe5abccf',
 'metrics.json':'279fabe3ae20cb36005e753c00122682499ca777779d6093dbff277ea5d8d13f',
 'benchmark_comparison.csv':'6ccf65f888ddf9c93a3dd342daddb8c5e65397aecde23c98327a827ba2eab602',
 'report.md':'d34df2f0b0a17d7c2c34bdd1644d5542e83d78a21640da7210092ce4b2840e6b'}
for f,h in old.items():
    cur=hashlib.sha256(open(root+'/tnfrsf9_results/'+f,'rb').read()).hexdigest()
    print(f,'current',cur[:12],'old',h[:12],'same',cur==h)
