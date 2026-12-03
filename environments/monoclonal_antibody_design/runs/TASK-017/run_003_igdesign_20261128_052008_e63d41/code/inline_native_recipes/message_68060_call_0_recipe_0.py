import json
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
p=root+'/research/replacement_v2.json'; d=json.load(open(root+'/research/evidence_BUNDLE_corrected.json'))
# use the exact replacement stage spec from earlier with v2 outputs
spec=json.load(open(root+'/research/replacement_BUNDLE.json'))
spec['id']='BUNDLE_corrected_v2'
spec['outputs']=[{'path':'tnfrsf9_results_v2/'+f} for f in ['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']]
write_file(p,json.dumps(spec,indent=2)+'\n'); print(spec['id'])
