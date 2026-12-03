import json, hashlib, shutil
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
shutil.copyfile(root+'/results/tnfrsf9_results/report.md',root+'/tnfrsf9_results/report.md')
def sha(x): return hashlib.sha256(open(x,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
E02='Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.'
E05='Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.'
E06='Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.'
ev={'outcome':'success','summary':'Final canonical bundle; documentation-only correction of a narrative mutation count for hcdr123 rank3 (4 to 5, matching shortlist/FASTA), no measured value changed. Structural attribution defect closed.',
 'artifacts':[{'path':'tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f),'size':len(open(root+'/tnfrsf9_results/'+f,'rb').read())} for f in files],
 'endpoints':[
   {'id':'E02','status':'computed','definition':E02,'control_id':'unmodified_reference','evidence_path':'tnfrsf9_results/shortlist.csv','value':'0 off-mask edits; 21 unique records'},
   {'id':'E05','status':'computed','definition':E05,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/metrics.json','value':'7 sequence-verified folds; hcdr123 rank1 UNAVAILABLE'},
   {'id':'E06','status':'computed','definition':E06,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/shortlist.csv','value':'prospective ranking; narrative typo corrected'}]}
p=root+'/research/evidence_BUNDLE_canonical_final_v3.json'; write_file(p,json.dumps(ev,indent=2)+'\n')
print('report sha',sha(root+'/tnfrsf9_results/report.md'),'evidence',sha(p))
