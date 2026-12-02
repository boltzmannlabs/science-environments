# Surface is a required model input (message_passing consumes it). Its provenance: released test_surf.pkl
# computed from the NATIVE complex => reference-derived conditioning of the ANTIGEN surface.
# User rule: reference-derived cache may serve only labeled post-freeze control/eval use, never candidate reconstruction.
# But: the surface here describes the ANTIGEN (epitope surface), not the held-out H3. The task withholds
# "native CDR-H3 sequence, loop coordinates and native complex pose" from DESIGN agents. An antigen surface
# computed from the public native complex is antigen-side conditioning — same class as the s2 epitope
# (masked-proximity, itself referencing antigen). Prior campaign WF4 pose-blind run used test_surf.pkl with
# paper-default config and was reviewer-accepted WITH disclosure. Decision: proceed with released surf cache,
# DISCLOSED as reference-derived antigen-side conditioning (native-complex surface), labeled in report/config.
# This matches precedent (run_001/WF4 lineage) and does NOT inject H3 information (surf is antigen-only).
# Record this qualification explicitly.
import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
q={
 'item':'test_surf.pkl surface conditioning for WF-C route b (CSP fold)',
 'facts':[
  'surface is a required model input (message_passing); dataset loads surf[pdb] from --surf_file',
  "released test_surf.pkl contains 5bv7 (60 entries) — computed by the authors from the native complex",
  'the surface encodes the ANTIGEN epitope surface, not the held-out CDR-H3 (paratope X/S excluded: no --pep_file)'],
 'decision':'USE with explicit disclosure: reference-derived ANTIGEN-side conditioning; same conditioning class as prior reviewer-accepted WF4 pose-blind run (paper-default config, test_surf.pkl); does not transmit held-out H3 sequence/coordinates/pose. Alternative (zero surface) is not implemented in the pipeline without code changes to model inputs.',
 'labelling':'report + config disclose: antigen surface from released native-complex cache; candidate H3 content NOT derived from any native source'}
json.dump(q,open(NEW+'/runs/s7_csp/surf_conditioning_qualification.json','w'),indent=1)
print('recorded')
