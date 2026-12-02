import json, copy
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
plan = json.load(open(R+'/.execution/plan_v1.json'))
new = copy.deepcopy(plan)
p0 = [s for s in new['stages'] if s['id']=='P0_input_acquisition'][0]
p0['outputs'] = [
 {"path": "inputs_external/chimera-bench-v1.0.zip", "role": "zenodo_zip"},
 {"path": "prep/p0_manifests/complex_features.json", "role": "features_manifest"},
 {"path": "prep/p0_manifests/structures.json", "role": "structures_manifest"},
 {"path": "prep/p0_manifests/metadata.json", "role": "metadata_manifest"},
 {"path": "prep/p0_manifests/splits.json", "role": "splits_manifest"},
 {"path": "prep/p0_receipt.json", "role": "receipt"},
 {"path": "inputs_external/chimera-bench-repo/README.md", "role": "source_repo_pinned"}
]
# fix other stages with directory outputs the same way: W1_S1 outputs dir-> manifest+receipt; runs dirs etc.
# We'll adjust: any output path that is an existing/planned DIRECTORY gets replaced by a manifest file convention under prep/manifests/<stage>/
def fix_outputs(stage, mapping):
    s=[x for x in new['stages'] if x['id']==stage][0]
    s['outputs']=mapping
# W1_S1: designed pdbs dir -> manifest path runs_w1/diffab_design_manifest.json + receipt
fix_outputs('W1_S1_diffab_design', [
 {"path":"runs_w1/diffab_design_manifest.json","role":"designed_pdbs_manifest"},
 {"path":"runs_w1/design_receipt.json","role":"receipt"}])
fix_outputs('W1_S2_convert_validate', [
 {"path":"runs_w1/predictions_manifest.json","role":"pred_manifest"},
 {"path":"runs_w1/convert_report.json","role":"report"}])
fix_outputs('W2_S0_qualification_pilot', [
 {"path":"runs_w2/qualification_report.json","role":"qualification"}])
fix_outputs('W2_S1_antibmpnn_design', [
 {"path":"runs_w2/antibmpnn_design_manifest.json","role":"designed_sequences_manifest"}])
fix_outputs('W2_S2_boltz2_prediction', [
 {"path":"runs_w2/boltz2_predictions_manifest.json","role":"pred_structures_manifest"}])
fix_outputs('W2_S3_convert_evaluate', [
 {"path":"runs_w2/predictions_manifest.json","role":"pred_manifest"},
 {"path":"runs_w2/evaluation_metrics.json","role":"metrics"},
 {"path":"runs_w2/evaluation_per_complex.csv","role":"per_complex"}])
json.dump(new, open(R+'/.execution/plan_v1_p0fix.json','w'), indent=2)
print('written plan_v1_p0fix.json')