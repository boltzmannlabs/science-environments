import json, hashlib, os
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_015_il36r_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()

# Frozen manifest: exact args, input hashes, settings, seeds, evaluation protocol, controls, candidate count - BEFORE execution.
manifest={
 "task_id":"task_015_il36r_igdesign_cdr_redesign","run_id":"run_001_subagent_20261128T051639Z",
 "frozen_at":"2026-11-28T05:30:00Z","frozen_before_generation":True,
 "inputs":{
   "6u6u.pdb":{"path":"src/inputs/6u6u.pdb","sha256":sha(ROOT+'/src/inputs/6u6u.pdb')},
   "Spesolimab-IL36R.csv":{"path":"src/inputs/Spesolimab-IL36R.csv","sha256":sha(ROOT+'/src/inputs/Spesolimab-IL36R.csv')},
   "task_definition_sha256":"0685a447f7aa37abec6739cf8302710f51ee1796c5ea2fa7a59221d0b67ed781",
   "benchmark_reference_sha256":"ac4f1a88d84f4a5c16e413fc9f14b8dd71e76b483ab351835d61daa3687ca743"},
 "masks":{"basis":"PDB author/positional on 221-aa H chain (variable-domain 0-based = full-H 1-based -1)",
   "HCDR3_only":{"full_H_1based":"97-108","variable_0based":"96-107","native":"TVVFYGEPYFPY","length":12},
   "HCDR123":{"full_H_1based":"26-33,51-58,97-108","variable_0based":"25-32,50-57,96-107",
              "native":{"hcdr1":"GYSFTSSW","hcdr2":"INPGNVRT","hcdr3":"TVVFYGEPYFPY"}}},
 "protected":{"framework_VH":"all positions outside declared mask","VL":"entire 108-aa native VL","antigen":"chain R D1D2 unchanged"},
 "native_VH_119":"QVQLVQSGAEVKKPGASVKVSCKASGYSFTSSWIHWVKQAPGQGLEWMGEINPGNVRTNYNENFRNKVTMTVDTSISTAYMELSRLRSDDTAVYYCTVVFYGEPYFPYWGQGTLVTVSS",
 "native_VL_108":"QIVLTQSPGTLSLSPGERATMTCTASSSVSSSYFHWYQQKPGQAPRLWIYRTSRLASGVPDRFSGSGSGTDFTLTISRLEPEDAATYYCHQFHRSPLTFGAGTKLEIK",
 "generation":{
   "W1":{"tool":"IgDesign local","mode":"HCDR3-only masked reconstruction","config":"src/code/hcdr3_1shot.yaml + hcdr3_100.yaml",
         "seed":0,"samples":{"1shot":1,"best100":100},"sampling":"orders x pmpnn x lm = 1x1x1 / 10x10x1","temperature":0.5,
         "conditioning":{"on_light":True,"on_antigen":True,"predict_light":False},"precision":"fp16 hardware adaptation",
         "config_sha256":{"hcdr3_1shot.yaml":sha(ROOT+'/src/code/hcdr3_1shot.yaml'),"hcdr3_100.yaml":sha(ROOT+'/src/code/hcdr3_100.yaml')}},
   "W2":{"tool":"IgDesign local","mode":"HCDR123 masked reconstruction","config":"src/code/hcdr123_1shot.yaml + hcdr123_100.yaml",
         "seed":0,"samples":{"1shot":1,"best100":100},"sampling":"orders x pmpnn x lm = 1x1x1 / 10x10x1","temperature":0.5,
         "conditioning":{"on_light":True,"on_antigen":True,"predict_light":False},"precision":"fp16 hardware adaptation",
         "config_sha256":{"hcdr123_1shot.yaml":sha(ROOT+'/src/code/hcdr123_1shot.yaml'),"hcdr123_100.yaml":sha(ROOT+'/src/code/hcdr123_100.yaml')}},
   "W3":{"tool":"AntiBMPNN platform","mode":"HCDR3-only fixed-backbone redesign","mask":"H 97-108 (1-based full chain)",
         "generation_count":40,"input":"complex_hlr_6u6u.pdb","selection":"descending reported generation score, distinct sequences"},
   "W4":{"tool":"AntiBMPNN platform","mode":"HCDR123 fixed-backbone redesign","mask":"H 26-33,51-58,97-108 (1-based full chain; matches frozen W4 HCDR123)",
         "generation_count":40,"input":"complex_hlr_6u6u.pdb","selection":"descending reported generation score, distinct sequences"}},
 "evaluation":{
   "E1_sequence_validity":"reject any edit outside declared mask; verify framework/VL/antigen identity; 1-based full-H + 0-based variable-domain maps",
   "E2_native_recovery":"per-CDR positional AAR vs native; 1-shot (1 sample) and best-of-100 (max over separate 100-sample pool) reported separately; per-CDR maxima vs joint length-weighted one-sequence recovery distinct; native kept in evaluator",
   "E3_structural_consistency":{"predictor":"Boltz2 platform Fv","reference":"experimental 6U6U Fv VH119/VL108","atoms":"backbone N,CA,C,O",
       "alignment":"single Kabsch fit on VH+VL framework excluding VH CDRs and VL 24-34/50-56/89-97; regions measured in common frame no refit",
       "regions":["HCDR1","HCDR2","HCDR3","HCDR123","Fv"],"units":"angstrom","control":"unmodified reference under identical protocol"},
   "E4_candidate_selection":"top-3 distinct per route: IgDesign ascending CE loss; AntiBMPNN descending generation score; VL native; framework preserved"},
 "controls":{"native_reference":"unmodified Spesolimab VH/VL; scored in W5","positive_control_scores":"published ABB2/ABB3/ABB3-LM/ESMFold native rows kept separate scope"},
 "panel":{"members":13,"composition":"1 reference + 3 from each of W1,W2,W3,W4","distinctness":"unique designed VH per member"},
 "protocol_separation":"published predictor scRMSD (ABB2/ABB3/ABB3-LM/ESMFold) not comparable to executed Boltz2 backbone-atom scRMSD; reported as separate scope",
 "acceptance":{"E1":"all designs valid under mask","E2":"AAR computed with native in evaluator","E3":"13 Fv models with exact sequence echo; reference control passes","E4":"ranked nonduplicate shortlist"},
 "unavailable_endpoints":["experimental affinity/function (no assay in task)","external predictor ABB2/ABB3/ABB3-LM/ESMFold evaluation (not installed/live-matched) - published values retained as reference context only"]
}
p=ROOT+'/research/stage_manifest_frozen.json'; open(p,'w').write(json.dumps(manifest,indent=2)+'\n')
print('wrote',p,'sha',sha(p))
print('manifest keys:',list(manifest))
