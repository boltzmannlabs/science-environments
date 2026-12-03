import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
arts=[{'path':'results/tnfrsf9_results/'+f,'sha256':sha(root+'/results/tnfrsf9_results/'+f),'size':len(open(root+'/results/tnfrsf9_results/'+f,'rb').read())} for f in files]
E02='Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.'
E05='Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.'
E06='Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.'
ev={'outcome':'success','summary':'Five-file antibody_design_bundle produced from genuine IgDesign samples, AAR computations, seven verified AF2-multimer folds and separately scoped released reference values; FASTA/shortlist CDR agreement verified programmatically.',
 'artifacts':arts,
 'endpoints':[
   {'id':'E02','status':'computed','definition':E02,'control_id':'unmodified_reference','evidence_path':'results/tnfrsf9_results/shortlist.csv','value':'0 off-mask edits; 21 unique records; VL and framework preserved'},
   {'id':'E05','status':'computed','definition':E05,'control_id':'recomputed_reference_control','evidence_path':'results/tnfrsf9_results/metrics.json','value':'7 sequence-verified folds; reference control present; released values kept context-only'},
   {'id':'E06','status':'computed','definition':E06,'control_id':'recomputed_reference_control','evidence_path':'results/tnfrsf9_results/shortlist.csv','value':'per-scope prospective ranking by independent cross-entropy; 34/90 distinct CDR triples'}]}
p=root+'/research/evidence_BUNDLE.json'; write_file(p,json.dumps(ev,indent=2)+'\n')
print('evidence sha',sha(p))
for a in arts: print(a['path'].split('/')[-1],a['sha256'])
