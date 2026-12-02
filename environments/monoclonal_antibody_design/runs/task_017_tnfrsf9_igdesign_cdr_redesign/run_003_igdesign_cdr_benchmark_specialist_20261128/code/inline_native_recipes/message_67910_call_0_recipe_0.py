import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
E02='Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.'
E05='Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.'
E06='Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.'
ev={'outcome':'success','summary':'Corrected post-review: shortlist HCDR123 structural attribution remapped by actual sequence identity (rank1 UNAVAILABLE, rank2/rank3 correctly assigned); benchmark n_semantics clarified. All values recomputed and verified against raw data.',
 'artifacts':[{'path':'tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f),'size':len(open(root+'/tnfrsf9_results/'+f,'rb').read())} for f in files],
 'endpoints':[
   {'id':'E02','status':'computed','definition':E02,'control_id':'unmodified_reference','evidence_path':'tnfrsf9_results/shortlist.csv','value':'0 off-mask edits; 21 unique records'},
   {'id':'E05','status':'computed','definition':E05,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/metrics.json','value':'7 sequence-verified folds; rank1 structural measurement UNAVAILABLE; released values context-only'},
   {'id':'E06','status':'computed','definition':E06,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/shortlist.csv','value':'prospective per-scope ranking; structural attribution corrected'}]}
p=root+'/research/evidence_BUNDLE_canonical_v2.json'; write_file(p,json.dumps(ev,indent=2)+'\n')
print('new evidence sha',sha(p))
for f in files: print(f,sha(root+'/tnfrsf9_results/'+f))
