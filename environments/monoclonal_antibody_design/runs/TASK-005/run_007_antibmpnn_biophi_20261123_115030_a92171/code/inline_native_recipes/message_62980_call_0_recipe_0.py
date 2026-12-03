import subprocess, json, hashlib, csv
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
xlsx=RUN/'results/oasis_humanness.xlsx'
code=f"""
import openpyxl,json
wb=openpyxl.load_workbook('{xlsx}',data_only=True); ws=wb['Overview']
hdr=[c.value for c in ws[1]]
print(json.dumps([dict(zip(hdr,r)) for r in ws.iter_rows(min_row=2,values_only=True)],default=str))
"""
rows=json.loads(subprocess.run(["/home/boltzmann10/anaconda3/bin/python","-c",code],capture_output=True,text=True).stdout)
by={r['Antibody']:r for r in rows}
arms=['CTRL-REF','CTRL-MUT1','G3BP-F1-02','G3BP-F1-15','G3BP-F1-33','G3BP-F1-34','G3BP-F1-37']
assert set(by)==set(arms), (set(by),set(arms))
ref=by['CTRL-REF']
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
receipt={
 'tool':'BioPhi OASis','version':'1.0.11','binary':'/home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi',
 'pythonpath':'/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi',
 'scheme':'kabat','cdr_definition':'kabat','min_percent_subjects':10,
 'tool_reported_threshold_label':'relaxed',
 'oasis_db':{'path':'/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db','bytes':23114940416,
             'gzip_md5':'28fa18135b3ef1710970f72b5953cbc5','gzip_md5_reverified':True,
             'sidecar_decompressed_sha256':'e23f604b1a33cc7dddae01b1e7e0d11992ab7618fb3dc1629e56f2815023a349','sidecar_status':'not_recomputed_timeout_in_task006'},
 'input_fasta':{'path':'inputs/panel_chains.fa','sha256':sha(RUN/'inputs/panel_chains.fa'),'records':14,'arms':7},
 'output':{'path':'results/oasis_humanness.xlsx','sha256':sha(xlsx)},
 'aggregation':'conservative min of per-chain (Heavy OASis Percentile, Light OASis Percentile); both retained',
 'paired_delta':'candidate conservative-min minus CTRL-REF conservative-min, same run',
 'chain_handling':'per-chain native, two records per arm, no concatenation',
 'sapiens':'not used','germline_identity':'orthogonal descriptor only, NOT humanness',
 'prep_gate_sha256':sha(RUN/'inputs/prep_gate.json'),
 'execution':{'rc':0,'lock':'shared RAM lock held for stage lifetime','elapsed_s':8},
 'claim_boundary':'OASis percentile is a sequence-population descriptor, not experimental immunogenicity; positive/negative has no calibrated in-vivo meaning.'}
(RUN/'results/oasis_receipt.json').write_text(json.dumps(receipt,indent=1))

cols=['arm','heavy_oasis_percentile','light_oasis_percentile','conservative_min_percentile',
      'paired_delta_vs_CTRL_REF','heavy_v_germline','light_v_germline','tool_threshold_label']
with open(RUN/'results/humanness_panel.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=cols); w.writeheader()
    for a in arms:
        r=by[a]; h=float(r['Heavy OASis Percentile']); l=float(r['Light OASis Percentile']); m=min(h,l)
        w.writerow({'arm':a,'heavy_oasis_percentile':h,'light_oasis_percentile':l,
                    'conservative_min_percentile':m,
                    'paired_delta_vs_CTRL_REF':(m-min(float(ref['Heavy OASis Percentile']),float(ref['Light OASis Percentile']))),
                    'heavy_v_germline':r['Heavy V Germline'],'light_v_germline':r['Light V Germline'],
                    'tool_threshold_label':r['Threshold']})
print((RUN/'results/humanness_panel.csv').read_text())
print("receipt sha:",sha(RUN/'results/oasis_receipt.json')[:16],"csv sha:",sha(RUN/'results/humanness_panel.csv')[:16])