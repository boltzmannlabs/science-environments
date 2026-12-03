import json, pathlib, hashlib
run=pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z')
ck={p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in (run/'checkpoints').glob('*.pth')}
cfg={
 'task_id':'task_018_iggm_paired_cdr_sequence_structure_codesign',
 'run_id':'run_001_subagent_20261128T051639Z',
 'workflow_id':'WF_A_plain_IgGM_plus_WF_B_framework_prior',
 'task_file_sha256':'1ecd04f119ae49da1a222c1be3c9ff4cc0e657d51d82a45fa6f79af408bdeee4',
 'reference_sha256':'41dc4157d80661c838d75cf4b26d44ffe29f94d2cf39ef4a55f490f435dd28c8',
 'target':'Human VISTA (VSIR) ECD, PDB 8TBQ author chains H/L/P',
 'preparation':{
   'source_structure':'/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb',
   'source_structure_sha256':hashlib.sha256(pathlib.Path('/home/boltzmann10/Recursive_self_improvement/abscidiff_protenixv2_training_transfer_bundle_20260527/data/interim/cleaned_complexes/8tbq_H_L_P.pdb').read_bytes()).hexdigest(),
   'antigen_only':'inputs/8tbq_vista_antigen_only.pdb',
   'masked_fasta':'inputs/8tbq_sns101_allcdr_design.fasta',
   'imgt_cdrs':{'H1':'SGFTFD','H2':'EWVSYISSDADTI','H3':'CAREAGGVLGRVDFQHW','L1':'SQDI','L2':'PKLLIYD','L3':'FTISSLQPE'},
   'epitope_author_P':[86,87,88,93,94,95,96,98,110,116,155,156,157,159],
   'epitope_antigen_A_index':[54,55,56,61,62,63,64,66,78,84,123,124,125,127],
   'framework_Fv_H_length':122,'framework_Fv_L_length':107,
   'glycans':'deposited NAG retained in rcsb reference; polymer-only cleaned construct used for generation and scoring (declared limitation)'},
 'tools':{
   'generator':'IgGM design.py, repo revision 06abc563b3fc8c7ea020543add16b69b6f8a1c8d, run_002 seed+structure-init amendment',
   'generator_code_sha256':'eb90b8b681ac577e996bf46b4c13e352406929c21ace2497fdea5eedf5fb47b2',
   'checkpoints':ck,
   'evaluator':'code/evaluate_candidates.py v1 (MAIN task-local, N/CA/C because IgGM omits O)'},
 'sampling':{'samples_per_method':5,'seeds':[20261128,20261129,20261130,20261131,20261132],
   'steps':10,'temperature':1,'chunk_size':32,'device':'cuda:0'},
 'ranking':json.loads((run/'shortlist_rule.json').read_text()),
 'workflow_branches':[
   {'id':'WF_A','name':'plain IgGM six-CDR co-design','status':'executing'},
   {'id':'WF_B','name':'IgGM with reference framework-only backbone prior (CDR frames displaced), separate track','status':'executing'}],
 'comparison_scope':'8TBQ single-case computed values are reported separately from ICLR 2025 SAb-2023H2-Ab population aggregates',
 'heldout_status':'unverified (post-window release but related pre-2023 templates and public sequence disclosure)',
 'limitations':['IgGM emits backbone N/CA/C only; declared N/CA/C/O RMSD reduced to N/CA/C with recorded deviation',
   'IgGM samples variable CDR lengths; per-CDR native-length compliance is checked in E6',
   'no claim about pH-selective binding from structural metrics']}
(run/'run_config.json').write_text(json.dumps(cfg,indent=2)+'\n')
print('config written',hashlib.sha256((run/'run_config.json').read_bytes()).hexdigest()[:16])
