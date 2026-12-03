import pandas as pd, os, shutil, hashlib, json
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
RAW=ROOT+'/results/il36r_results/raw'
NAT_VH=("QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRN"
        "KVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS")
NAT_VL=("QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSG"
        "SGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK")
# mask = 1-based full-H positions; full-H = VH 119 + CH1. VH positions 1..119 == full H 1..119.
MASKS={'hcdr3':set(range(97,109)), 'hcdr123':set(range(26,34))|set(range(51,59))|set(range(97,109))}
for tag in ['hcdr3','hcdr123']:
    d=RAW+'/antibmpnn_'+tag
    r=pd.read_csv(d+'/antibmpnn_results.csv'); m=pd.read_csv(d+'/antibmpnn_generation_metrics.csv')
    r['sample']=r.index+1
    merged=r.merge(m[['sample','score','seq_recovery']],on='sample')
    viol=0; vl_ok=0; lens=set()
    for _,row in merged.iterrows():
        vh=row.heavy_chain; vl=row.light_chain; lens.add(len(vh))
        vl_ok+= (vl==NAT_VL)
        for i,(a,b) in enumerate(zip(vh,NAT_VH),start=1):
            if a!=b and i not in MASKS[tag]: viol+=1
    print(f'{tag}: n={len(merged)} vh_lens={lens} VL_native={vl_ok}/{len(merged)} outside-mask edits={viol} unique_VH={merged.heavy_chain.nunique()}')
    # save declared canonical raw files
    out=RAW+f'/antibmpnn_{tag}_results.csv'
    merged.to_csv(out,index=False)
    print('  wrote',os.path.basename(out),hashlib.sha256(open(out,'rb').read()).hexdigest()[:12])
