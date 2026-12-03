import json, hashlib
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
ev={"artifacts":[
 {"path":R+"/work/p4_v2/convert_candidates.py","role":"converter_script","sha256":sha(R+"/work/p4_v2/convert_candidates.py")},
 {"path":R+"/work/p4_v2/converter_validation_report.json","role":"parity_report","sha256":sha(R+"/work/p4_v2/converter_validation_report.json")}],
 "checks":{"harness_import":"ok","n_complexes":75,"n_pass_strict":75,
 "zero_native_h3_contact":["2xwt_A_B_C","4nzt_H_L_M","6aod_B_A_C","7bei_H_L_E","7wnb_H_L_R","8qrg_H_L_E"],
 "control":"EP_CTRL_NATIVE_RECON: AAR=1.0 all 75; RMSD<1e-6 all 75; epitope F1=1.0 all 75; CAAR/Fnat=1.0 on the 69 complexes with native H3-antigen CA-CA 8A contacts"},
 "outcome":"success",
 "summary":"Converter contract validated with native-reconstruction positive control through the OFFICIAL baselines harness (evaluate_prediction_full): 75/75 pass on sequence/structure/epitope metrics; 6 complexes lack any native CDR-H3->antigen CA contact at 8A (source metric denominator zero) and are documented"}
json.dump(ev,open(R+'/work/p4_v2/p4_evidence.json','w'),indent=2); print('ok')
