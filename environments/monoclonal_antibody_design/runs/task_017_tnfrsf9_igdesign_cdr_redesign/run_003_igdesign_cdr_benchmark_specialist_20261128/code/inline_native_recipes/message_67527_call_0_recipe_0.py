import json, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
files=['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md']
stage={'id':'BUNDLE_canonical','workflow':'wf_hcdr3_only','operation':'bundle_report_and_comparison','tool':'local_python','version':'1.0',
 'parameters':{'outputs':['designed_sequences.fasta','shortlist.csv','metrics.json','benchmark_comparison.csv','report.md'],
               'ranking':'prospective_independent_cross_entropy','released_values':'source_reported_context_only',
               'note':'Byte-identical canonical deliverables at the task-expected root-level tnfrsf9_results/; same science as BUNDLE.'},
 'inputs':[{'path':'raw/hcdr3_only_aar_manual.json','from_stage':'EVAL_AAR','role':'aar_hcdr3'},
           {'path':'raw/hcdr123_aar_manual.json','from_stage':'EVAL_AAR','role':'aar_hcdr123'}],
 'depends_on':['EVAL_AAR'],
 'outputs':[{'path':'tnfrsf9_results/'+f} for f in files],
 'required_endpoints':['E02','E05','E06'],'kind':'manual','command':[],'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False}}
p=root+'/research/replacement_BUNDLE.json'; write_file(p,json.dumps(stage,indent=2)+'\n')
E02='Sequence validity: edits confined to declared HCDR3-only or HCDR123 mask, entire VL and protected VH framework unchanged, loop lengths retained; zero violations.'
E05='Structural consistency: own-protocol AF2-multimer CA scRMSD (A) over HCDR1/HCDR2/HCDR3/HCDR123/Fv in Angstrom, lower better, identical atoms/alignment/regions and reference control; labelled NON-COMPARABLE to released predictor rows.'
E06='Candidate ranking: prospective frozen rule within each declared scope over eligible nonduplicate pairs with reference control; retrospective oracle kept separate; no affinity claim.'
ev={'outcome':'success','summary':'Canonical five-file deliverable bundle at task-expected path, byte-identical to the verified results/ copy; genuine measured data only.',
 'artifacts':[{'path':'tnfrsf9_results/'+f,'sha256':sha(root+'/tnfrsf9_results/'+f),'size':len(open(root+'/tnfrsf9_results/'+f,'rb').read())} for f in files],
 'endpoints':[
   {'id':'E02','status':'computed','definition':E02,'control_id':'unmodified_reference','evidence_path':'tnfrsf9_results/shortlist.csv','value':'0 off-mask edits; 21 unique records'},
   {'id':'E05','status':'computed','definition':E05,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/metrics.json','value':'7 sequence-verified AF2 folds; reference control; released values context-only'},
   {'id':'E06','status':'computed','definition':E06,'control_id':'recomputed_reference_control','evidence_path':'tnfrsf9_results/shortlist.csv','value':'per-scope prospective ranking; 34/90 distinct CDR triples'}]}
p2=root+'/research/evidence_BUNDLE_canonical.json'; write_file(p2,json.dumps(ev,indent=2)+'\n')
print('stage',sha(p),'evidence',sha(p2))
