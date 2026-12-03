import zipfile, os, shutil, hashlib, pandas as pd
OUT='/home/boltzmann10/.sci/workspace/outputs'
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
RAW=ROOT+'/results/il36r_results/raw'
NAT_VH=("QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRN"
        "KVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS")
for tag,z in [('hcdr3','antibmpnn_results-21.zip'),('hcdr123','antibmpnn_results-22.zip')]:
    d=ROOT+'/results/il36r_results/raw/antibmpnn_'+tag
    os.makedirs(d,exist_ok=True)
    with zipfile.ZipFile(OUT+'/'+z) as zf: zf.extractall(d)
    print('===',tag,'extracted ===')
    r=pd.read_csv(d+'/antibmpnn_results.csv'); m=pd.read_csv(d+'/antibmpnn_generation_metrics.csv')
    print('results cols',list(r.columns),'rows',len(r))
    print('metrics cols',list(m.columns),'rows',len(m))
    print(r.head(2).to_string()[:600])
    print('manifest',open(d+'/run_manifest.json').read()[:500])
