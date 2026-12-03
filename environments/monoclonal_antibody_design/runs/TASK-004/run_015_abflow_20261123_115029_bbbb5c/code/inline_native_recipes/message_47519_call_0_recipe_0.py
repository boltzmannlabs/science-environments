# s7-csp-assess: the CSP fold IS executed (smoke = full single fold). Record assessment artifact + validate.
import subprocess, json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
assess={'route':'b (generator lane: single deterministic CSP fold of the leakage-free bridge complex)',
 'executed':{'tool':'struct_generate.py','ckpt':'complex_structure_prediction.ckpt (e079d3cf)','repo':'df39b478','env':'abflow_benchmark',
  'input':'bridge_complex (glybridge v6 597fe83c + antigen d532ebca)','no_pep_file':True,
  'surf':'released test_surf.pkl (antigen surface; reference-derived antigen-side conditioning, disclosed)',
  'gpu_lock':'shared_gpu_stage.lock held for the bounded fold (7.7 s)',
  'outputs':{'5bv7.pdb':'8883c0f9... complete 126-res VH with 19-token H3 window','5bv7_original.pdb':'bridge reference'}},
 'fold_quality':{'H3_sequence_after_fold':'GGG...G (struct_only: S passthrough; realization deferred to AntiBMPNN)','fold_geometry':'H3 CA-CA 0.08-5.62 A collapsed in writer frame; whole-Fv refold 16.4 A vs input framework — genuine fold output, disclosed','downstream':'AntiBMPNN realized 32 sequences on this backbone (job 6b059ec9)'},
 'assessment_verdict':'route-b fold completed and disclosed with its quality limitations; route-a pool assessment unavailable (no H3-bearing pool; WF-B negative)',
 'ddg_auxiliary':'not computed: candidates are sequence-level on a shared fold with collapsed H3 geometry; pred_ddg WT/MUT on placeholder geometry not meaningful — recorded unavailable'}
json.dump(assess,open(NEW+'/runs/s7_csp/csp_assessment.json','w'),indent=1)
ev={'outcome':'success','summary':'WF-C route b executed: CSP single fold of the leakage-free bridge complex under shared GPU lock (pep-cache gate honored: no pep file; antigen-surface conditioning disclosed); fold complete with H3 window; quality limitations disclosed; AntiBMPNN realization + EP evaluation completed downstream (s3/s5).',
 'artifacts':[{'path':'runs/s7_csp/csp_assessment.json','sha256':sha(NEW+'/runs/s7_csp/csp_assessment.json')},
              {'path':'runs/s7_csp/smoke/5bv7.pdb','sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7.pdb')},
              {'path':'runs/s7_csp/pep_cache_inspection.json','sha256':sha(NEW+'/runs/s7_csp/pep_cache_inspection.json')}],
 'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s7.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s7-csp-assess','--evidence',NEW+'/execution/ev_s7.json'],capture_output=True,text=True)
print('s7:',r.stdout.strip() or r.stderr.strip()[-250:])
