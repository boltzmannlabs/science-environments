import json, subprocess, hashlib, csv
from pathlib import Path
ROOT=Path('.')
mapping={'hcdr3_1':('antibmpnn_results-17.zip','6b05b6586a16f64f7a9425e5','AntiBMPNN - 20261124-160750Z - a9fd80'),
 'hcdr3_100':('antibmpnn_results-18.zip','6b05b668b5e9e7e2abe1d52d','AntiBMPNN - 20261124-160806Z - 8f2153'),
 'hcdr123_1':('antibmpnn_results-19.zip','6b05b67a1715676d034060ae','AntiBMPNN - 20261124-160823Z - f9eea6'),
 'hcdr123_100':('antibmpnn_results-20.zip','6b05b68f6a16f64f7a942605','AntiBMPNN - 20261124-160845Z - ed8ff9')}
dl=Path('/home/boltzmann10/.sci/workspace/outputs')
out={'cells':{}}
NATIVE_VH="VQLVQSGAEVKKPGASVKVSCKASGYTFTSSYINWVRQAPGQGLEWMGTINPVSGSTSYAQKFQGRVTMTRDTSISTAYMELSRLRSDDTAVYYCARGGWFDYWGQGTLVTVS"
for cell,(z,doc,name) in mapping.items():
    d=ROOT/f'acvr2b_results/raw/antibmpnn_{cell}'
    d.mkdir(parents=True,exist_ok=True)
    subprocess.run(['unzip','-o','-q',str(dl/z),'-d',str(d)],check=True)
    res=d/'antibmpnn_results.csv'; met=d/'antibmpnn_generation_metrics.csv'
    rows=list(csv.DictReader(open(res))); mrows=list(csv.DictReader(open(met)))
    n=len(rows)
    mask_ok=0; fw_ok=0
    expect={'hcdr3':{'96-103'},'hcdr3_100':{'96-103'},'hcdr123':{'25-32,50-57,96-103'},'hcdr123_100':{'25-32,50-57,96-103'}}
    for r in rows:
        vh=r['heavy_chain']
        if len(vh)==113:
            diffs={i for i in range(113) if vh[i]!=NATIVE_VH[i]}
            allowed=set(range(95,103)) if cell.startswith('hcdr3') else set(range(24,32))|set(range(49,57))|set(range(95,103))
            if diffs<=allowed: mask_ok+=1
            if not (diffs-allowed): fw_ok+=1
    zh=hashlib.sha256((dl/z).read_bytes()).hexdigest()
    out['cells'][cell]={'doc_id':doc,'experiment_name':name,'zip':str(dl/z),'zip_sha256':zh,
        'results_csv':str(res),'metrics_csv':str(met),'n_rows':n,'n_metrics':len(mrows),
        'mask_conformant':mask_ok,'framework_outside_mask_clean':fw_ok}
    print(cell,'rows',n,'metrics',len(mrows),'mask_ok',mask_ok,'fw_clean',fw_ok)
Path('run-artifacts/antibmpnn_downloads.json').write_text(json.dumps(out,indent=1))
