import os, shutil, json, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction'
os.makedirs(R+'/runs/s4_abgen/attempt2_input/failed_versions',exist_ok=True)
cur=R+'/runs/s4_abgen/attempt2_input/antibody_HL_masked_glybridge.pdb'
shutil.copy(cur,R+'/runs/s4_abgen/attempt2_input/failed_versions/antibody_HL_masked_glybridge_v1_bulge_caonly_ded5040bf966b762a4709f9d.pdb')
# a4709f9d current
sha=hashlib.sha256(open(cur,'rb').read()).hexdigest()
print('retained current failed version sha:',sha)
retention={'failed_bridge_versions':[
  {'version':'v1_bulge_centroid_dir','sha256_prefix':'ded5040b','defect':'anchor-proximal FR1/FR2 clashes (CA-level 134 pairs <3A); superseded'},
  {'version':'v1b_bulge_nterm_dir','sha256_prefix':'f966b762','defect':'CDR1/CDR2-top + VL clashes (205 pairs <3A CA); superseded'},
  {'version':'v1c_bulge_scan_cafilter','sha256':'a4709f9ded3134a8cd5b7dcac9e42ee685ce8a1aa2caf46284813c63dbb37da4','defect':'passes CA scan but fails independent all-atom gate: 38 heavy-atom pairs <2.2A vs framework; 76A excursion physically wrong for a 19-res loop; retained file: failed_versions/antibody_HL_masked_glybridge_v1_bulge_caonly_ded5040bf966b762a4709f9d.pdb'}],
 'note':'All failed bridge attempts retained; native held-out H3 never used; placeholder construction uses masked-input geometry only.'}
json.dump(retention,open(R+'/runs/s4_abgen/attempt2_input/failed_versions/retention.json','w'),indent=1)
print('retention.json written')
