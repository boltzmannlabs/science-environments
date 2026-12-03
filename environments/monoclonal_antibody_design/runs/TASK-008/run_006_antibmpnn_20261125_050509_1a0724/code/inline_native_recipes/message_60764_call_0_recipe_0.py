from pathlib import Path
import json, hashlib
ROOT=Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design')
ENV=Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
def sh(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''):h.update(b)
    return h.hexdigest()
r1=ENV/'results/task_008_egfr_scfv_design/run_001_antibmpnn_matched'
r2=ENV/'results/task_008_egfr_scfv_design/run_002_esmfold_proteinmpnn_evaluation'
inputs=[
 {'path':str(r1/'candidates.csv'),'sha256':sh(r1/'candidates.csv'),'role':'accepted run_001 candidate sequences/mutations'},
 {'path':str(r1/'metrics.csv'),'sha256':sh(r1/'metrics.csv'),'role':'accepted run_001 Boltz2 complex scores'},
 {'path':str(r2/'metrics.csv'),'sha256':sh(r2/'metrics.csv'),'role':'accepted run_002 ESMFold/ProteinMPNN scores'},
 {'path':str(r2/'sequences.fasta'),'sha256':sh(r2/'sequences.fasta'),'role':'authoritative reference and candidate scFv sequences'},
]
# stage 1: reuse/extract accepted runs -> metrics + e12
stage1_outputs=['egfr_results/metrics.json','egfr_results/e12_developability.json']
# stage 2: bundle (depends stage1) -> four CSV/FASTA/report deliverables
stage2_outputs=['egfr_results/designed_sequences.fasta','egfr_results/shortlist.csv','egfr_results/benchmark_comparison.csv','egfr_results/reference_comparison.csv','egfr_results/report.md']
plan={
 'workflows':[{'id':'wf-a','objective':'Complete the task by reusing the two accepted matched runs, extracting/calculating all required endpoint evidence (including E12 developability), assembling the corrected six-file ranked bundle, and obtaining independent result review.'}],
 'endpoints':[
  {'id':'E01_reference_integrity','required':True,'definition':{'metric':'VH/VL identity, CDR/framework edits, linker and domain order','region':'whole 241-aa scFv','protocol':'verify candidate sequence vs run_002 reference and declared CDR mask'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E02_proteinmpnn_own_backbone','required':True,'definition':{'metric':'ProteinMPNN NLL on own ESMFold backbone','region':'whole scFv','protocol':'matched run_002 native score'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E03_esmfold_pLDDT_whole','required':True,'definition':{'metric':'mean ESMFold pLDDT','region':'241-aa whole scFv','protocol':'matched run_002 PDB B-factors'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E04_esmfold_pLDDT_VH','required':True,'definition':{'metric':'mean ESMFold pLDDT','region':'VH 1-119','protocol':'masked mean of run_002 PDB B-factors'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E05_esmfold_pLDDT_VL','required':True,'definition':{'metric':'mean ESMFold pLDDT','region':'VL 135-241','protocol':'masked mean of run_002 PDB B-factors'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E06_esmfold_pLDDT_linker','required':True,'definition':{'metric':'mean ESMFold pLDDT','region':'linker 120-134','protocol':'masked mean of run_002 PDB B-factors'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E07_complex_ipTM','required':True,'definition':{'metric':'Boltz2 ipTM','region':'antibody-EGFR complex','protocol':'matched run_001 native ipTM'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E08_complex_pTM','required':True,'definition':{'metric':'Boltz2 pTM','region':'antibody-EGFR complex','protocol':'matched run_001 native pTM'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E09_epitope_contacts','required':True,'definition':{'metric':'binding-region heavy-atom contacts <=4A','region':'declared CDRs vs EGFR','protocol':'computed from accepted run_001 Boltz2 PDBs, cutoff 4A'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E10_interface_geometry','required':True,'definition':{'metric':'domain orientation angle + interface CA distances','region':'antibody-EGFR complex','protocol':'computed from accepted run_001 Boltz2 PDBs'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E11_full_target_clashes','required':True,'definition':{'metric':'heavy-atom pair count <1.5A','region':'full scFv-EGFR assembly','protocol':'computed from accepted run_001 Boltz2 PDBs, cutoff 1.5A'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E12_developability','required':True,'definition':{'metric':'matched whole-scFv sequence-liability profile (pI, MW, NXST sequons, noncanonical Cys)','region':'whole 241-aa scFv','protocol':'run_001 pep_calc.py/parse_screen.py identical code path via src/e12_developability.py'},'control_id':'reference_cetuximab_scFv'},
  {'id':'E13_diversity_and_uncertainty','required':True,'definition':{'metric':'candidate distinctness + single-sample uncertainty','region':'candidate set','protocol':'SHA-12 identity check; state single-sample, no repeated predictions'},'control_id':'reference_cetuximab_scFv'},
 ],
 'stages':[
  {'id':'extract_and_e12','workflow':'wf-a','operation':'reuse accepted matched run metrics and compute E12 developability','tool':'MAIN postprocess + run_001 same-contract pep_calc','version':'task008-resume-v2','inputs':inputs,'parameters':{'candidate_panel':['s02','s06','s08','s14','s15','s18'],'reference_source':'run_002 sequences.fasta','e12_code':'src/e12_developability.py'},'seed':None,'depends_on':[],'outputs':[{'path':o} for o in stage1_outputs],'required_endpoints':[f'E{i:02d}' for i in range(1,14)],'kind':'manual'},
  {'id':'bundle','workflow':'wf-a','operation':'assemble corrected six-file ranked bundle','tool':'MAIN bundle writer','version':'task008-resume-v2','inputs':[{'path':o,'from_stage':'extract_and_e12'} for o in stage1_outputs],'parameters':{'deliverables':stage2_outputs},'seed':None,'depends_on':['extract_and_e12'],'outputs':[{'path':o} for o in stage2_outputs],'required_endpoints':[],'kind':'manual'},
 ]
}
json.dump(plan,open(ROOT/'.execution/plan.json','w'),indent=2)
print('plan written')
