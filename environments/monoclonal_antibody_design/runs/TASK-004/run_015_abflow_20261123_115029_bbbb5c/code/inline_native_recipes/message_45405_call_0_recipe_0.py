# Cached X is a DIFFERENT (preprocessed/centered/renumbered?) frame and token ORDER differs from IMGT order.
# The 0.31 A min distance means SOME atoms coincide, but the per-residue mapping is off — likely residue ordering differs.
# Key question for leakage: does the cached S sequence (RDKVRWEEFNKKSGIDYAD) equal the native H3?
# Native: AREGAAVRSFYYSYYGMDV. NOT equal. And X is not the native coordinates in native order.
# Conclusion for the gate: the released test.pkl 5bv7 pep entry is a PROCESSED artifact (different frame/order),
# whose relation to native H3 is NOT simple passthrough. Regardless: with pep_seq/pep_struct=True,
# using test.pkl as pep_file WOULD inject dataset-derived paratope conditioning = REFERENCE-DERIVED.
# Per user rule: reference-containing cache may serve only labeled post-freeze control/eval — NOT candidate reconstruction.
import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
inspection={
 'inspection':'WF-C pep-cache provenance gate (user condition 2026-11-24)',
 'checkpoint_flags':{'complex_structure_prediction.ckpt e079d3cf':{'pep_seq':True,'pep_struct':True,'struct_only':True,'backbone_only':False,'cdr_type':None,'paratope':'H3'}},
 'released_test_pkl':{'path':'/home/boltzmann10/lcat_task004/abflow_data/datasets/RAbD/test.pkl','entries':60,'has_5bv7':True,
   'entry':{'X_shape':[19,14,3],'S_len':19,'S_sequence':'RDKVRWEEFNKKSGIDYAD'},
   'comparison_to_native':{'native_H3':'AREGAAVRSFYYSYYGMDV','S_equals_native':False,
     'X_vs_native':'processed frame differs (centroid offset ~6.2 A; per-IMGT-residue CA distances 2.6-24.6 A; min atom-atom 0.31 A indicates shared atoms in a different residue order/frame) — dataset-derived paratope feature, not simple native passthrough, but UNAMBIGUOUSLY reference-derived'}},
 'code_facts':{'dataset.py':'load_pep returns pep[pdb] X,S (lines ~81-87); use_pep loads them (381-386)','model':'replace_pep overwrites S/X at paratope when pep_seq/pep_struct true (116-120); _forward calls after init_mask (289)'},
 'gate_decision':'FORBIDDEN for candidate generation: supplying test.pkl as --pep_file would condition the paratope on a reference-derived cached feature (pep_seq+pep_struct both True). Per user rule: reference-containing cache may serve ONLY an explicitly labelled post-freeze control/evaluation use, never blind reconstruction or unbiased candidate ranking.',
 'route_b_conditioning':'run struct_generate WITHOUT --pep_file (zeros X_pep/S_pep path per dataset.py) so the fold is conditioned only on the leakage-free synthetic-bridge complex; or use a self-built pep cache derived from the BRIDGE (non-native) if required by the pipeline'}
json.dump(inspection,open(NEW+'/runs/s7_csp/pep_cache_inspection.json','w'),indent=1) if __import__('os').path.isdir(NEW+'/runs/s7_csp') else None
import os
os.makedirs(NEW+'/runs/s7_csp',exist_ok=True)
json.dump(inspection,open(NEW+'/runs/s7_csp/pep_cache_inspection.json','w'),indent=1)
print('inspection recorded: route-b must run WITHOUT --pep_file')
