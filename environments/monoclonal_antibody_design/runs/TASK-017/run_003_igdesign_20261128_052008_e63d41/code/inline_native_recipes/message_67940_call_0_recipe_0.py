import json, hashlib, shutil, os
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
os.makedirs(root+'/tnfrsf9_results_v2',exist_ok=True)
for f in files: shutil.copyfile(root+'/tnfrsf9_results/'+f,root+'/tnfrsf9_results_v2/'+f)
p=root+'/research/replacement_BUNDLE.json'; d=json.load(open(p))
d['outputs']=[{'path':'tnfrsf9_results_v2/'+f} for f in files]
write_file(p,json.dumps(d,indent=2)+'\n')
# evidence for v2 paths
def sha(x): return hashlib.sha256(open(x,'rb').read()).hexdigest()
E02='Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.'
E05='Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.'
E06='Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.'
ev={'outcome':'success','summary':'Post-review corrected bundle at versioned path: shortlist structural attribution remapped by actual sequence identity, rank1 UNAVAILABLE, n_semantics clarified; verified against raw folds.',
 'artifacts':[{'path':'tnfrsf9_results_v2/'+f,'sha256':sha(root+'/tnfrsf9_results_v2/'+f),'size':len(open(root+'/tnfrsf9_results_v2/'+f,'rb').read())} for f in files],
 'endpoints':[
   {'id':'E02','status':'computed','definition':E02,'control_id':'unmodified_reference','evidence_path':'tnfrsf9_results_v2/shortlist.csv','value':'0 off-mask edits; 21 unique records'},
   {'id':'E05','status':'computed','definition':E05,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results_v2/metrics.json','value':'7 sequence-verified folds; hcdr123 rank1 UNAVAILABLE; released values context-only'},
   {'id':'E06','status':'computed','definition':E06,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results_v2/shortlist.csv','value':'prospective per-scope ranking; corrected structural attribution'}]}
p2=root+'/research/evidence_BUNDLE_corrected.json'; write_file(p2,json.dumps(ev,indent=2)+'\n')
print('stage/evidence prepared')
