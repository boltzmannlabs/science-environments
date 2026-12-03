from sci_tools import terminal
import json
NR="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/single_target_4g6j_20261126T072534Z"
r=terminal(f"""
/home/boltzmann10/anaconda3/bin/python - <<'PY'
import glob,os,json,hashlib
NR='{NR}'
def sha(p):return hashlib.sha256(open(p,'rb').read()).hexdigest()
gen=json.load(open(NR+'/runs/generation/candidates.json'))
cands=[]
for seed in [42,123,7]:
    fa=glob.glob(NR+f'/runs/generation/raw/seed{seed}/seqs/*.fa')[0]
    lines=open(fa).read().strip().split('\\n')
    for i,ln in enumerate(lines):
        if ln.startswith('>T=') and i+1<len(lines):
            hdr=ln[1:];seq=lines[i+1].strip()
            score=float(hdr.split('score=')[1].split(',')[0])
            cands.append({{'candidate_id':f'AB_{seed}_s{{len([c for c in cands if c["seed"]==seed])+1}}',
              'seed':seed,'generator_score':score,'designed_full_heavy':seq,
              'source_fa':os.path.relpath(fa,NR),'source_sha256':sha(fa)}})
gen['candidates']=cands;gen['K_generated']=len(cands)
json.dump(gen,open(NR+'/runs/generation/candidates.json','w'),indent=2)
print('n candidates',len(cands),'scores',[c['generator_score'] for c in cands[:6]])
PY
""", timeout=30)
print(r["output"][:1000])
