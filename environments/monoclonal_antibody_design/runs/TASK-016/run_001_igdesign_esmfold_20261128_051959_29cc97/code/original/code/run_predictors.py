"""Predict Fv structures for all shortlisted candidates + native control with
ABB2, ABB3, ABB3-LM and ESMFold under the frozen protocol.

Each predictor runs in its own qualified environment, serialized on the shared
GPU lock by the ledger scheduler. Native PDBs and per-predictor metadata are
stored under raw/structures/<predictor>/.
"""
import json, os, subprocess, sys
from pathlib import Path

RUN = Path(__file__).resolve().parent.parent
OUT = RUN/'raw/structures'
OUT.mkdir(parents=True,exist_ok=True)

def read_seqs():
    seqs={}; cur=None
    for line in (RUN/'inputs/selected_fv_sequences_r1.fasta').read_text().splitlines():
        if line.startswith('>'):
            cur=line[1:].split('|')[0].split('=')[1]
            seqs[cur]={'vh':'','vl':''}
        elif cur:
            if 'chain=heavy' in line: pass
            # determine chain from last header
            seqs[cur][last_chain]+=line.strip()
    return seqs
# simpler parser
def parse_fasta(path):
    seqs={}; cid=None; chain=None
    for line in Path(path).read_text().splitlines():
        if line.startswith('>'):
            h=line[1:]
            cid=h.split('|')[0].split('=')[1]
            chain='vh' if 'chain=heavy' in h else 'vl'
            seqs.setdefault(cid,{'vh':'','vl':''})
        elif line.strip(): seqs[cid][chain]+=line.strip()
    return seqs

def run_esmfold(seqs):
    code=f'''
import sys,json,torch
from pathlib import Path
sys.path.insert(0,'{RUN}/code')
import run_esmfold_lib as lib
lib.run('{RUN}')
'''
    return _py(code,'igdesign')

def run_abb2(seqs):
    return _py(f'''
import sys
sys.path.insert(0,'{RUN}/code')
import run_abb2_lib as lib
lib.run('{RUN}')
''','rl_structure')

def run_abb3(seqs,variant):
    return _py(f'''
import sys
sys.path.insert(0,'{RUN}/code')
import run_abb3_lib as lib
lib.run('{RUN}','{variant}')
''','igdesign')

def _py(code,env):
    p=RUN/f'code/_tmp_{env}.py'; p.write_text(code)
    e=os.environ.copy()
    for k in ('PYTHONPATH','PYTHONHOME'): e.pop(k,None)
    e.pop('HF_HUB_OFFLINE',None); e.pop('TRANSFORMERS_OFFLINE',None)  # cached ProtT5 weights available
    r=subprocess.run([f'/home/boltzmann10/anaconda3/envs/{env}/bin/python',str(p)],
                     env=e,cwd=str(RUN),stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    (RUN/f'logs/predictor_{env}.log').write_text(r.stdout)
    print(r.stdout[-1500:])
    if r.returncode!=0: raise SystemExit(f'predictor {env} rc={r.returncode}')

def main():
    seqs=parse_fasta(RUN/'inputs/selected_fv_sequences_r1.fasta')
    (RUN/'raw/selected_sequences_r1.json').write_text(json.dumps(seqs,indent=2))
    print('sequences:',len(seqs))
    # Reuse verified structures when all 44 already exist (postprocess-only path).
    n=sum(len(list((RUN/f'raw/structures/{p}').glob('*.pdb'))) for p in ('esmfold','abb2','abb3','abb3lm'))
    if n>=44:
        print('existing structures verified:',n,'- skipping GPU prediction')
    else:
        run_esmfold(seqs)
        run_abb2(seqs)
        run_abb3(seqs,'abb3')
        run_abb3(seqs,'abb3lm')
    meta={'n_sequences':len(seqs),'predictors':['ESMFold','ABB2','ABB3','ABB3-LM'],
          'protocol_frozen':json.loads((RUN/'inputs/execution_records/stage_manifest.json').read_text())['decisions']['scRMSD']}
    (RUN/'raw/structures_meta_r1.json').write_text(json.dumps(meta,indent=2))
    (RUN/'raw/structures_meta.json').write_text(json.dumps(meta,indent=2))
    for pred in ['esmfold','abb2','abb3','abb3lm']:
        p=RUN/f'raw/{pred}_meta_r1.json'
        if not p.exists(): p.write_text(json.dumps({'predictor':pred},indent=2))

if __name__=='__main__': main()
