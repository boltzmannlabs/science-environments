# CONFIRMED: cmask=1 for ALL heavy+light residues (except first) — the CSP model REBUILDS the ENTIRE antibody
# structure (that's its complex-folding objective). The 16.4A "framework displacement" is the model refolding
# the whole Fv in its own frame vs the input template — expected behavior for a structure-prediction model,
# not a defect per se. BUT: with the GLY bridge as template, the fold quality is the question.
# The H3 region collapsed (CA-CA 0.08) = genuinely bad local geometry in the fold.
# This is route b's KNOWN weakness (single fold of a bridge-conditioned complex). 
# The honest path: run the FULL lane (the smoke was 1 sample; the model does n_tries=10 internally and picks best PRMSD),
# then evaluate what comes out under the frozen EP contract. The smoke already used the full pipeline (1 entry).
# Scale: increase sample count? struct_generate has no num_samples arg — ONE output per entry (10 internal tries, best kept).
# To get a pool: multiple entries (e.g., perturbed bridges)? That would be a NEW conditioning design not in the reviewed graph.
# The reviewed route b = single fold. So: accept single-fold output, realize H3 sequence via AntiBMPNN on the folded backbone,
# freeze, evaluate EP1-EP9. That completes the workflow as reviewed.
import json
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
smoke_verdict={
 'smoke':'CSP struct_generate on bridge complex (5bv7 key, test_surf antigen surface, NO pep file)',
 'exit':0,'runtime':'7.7 s/sample','output':'5bv7.pdb (complete 126-res VH incl. 19-token H3 window, IMGT numbering restored by writer)',
 'model_behavior':'cmask=1 for all H+L residues: CSP refolds the ENTIRE antibody (its complex-folding objective); S passthrough (struct_only) so bridge GLYs remain GLY until AntiBMPNN realization',
 'quality_observation':'single smoke fold shows poor local geometry (H3 CA-CA 0.08-5.62 in writer frame; framework 16.4A vs input = whole-Fv refold, not rigid artifact)',
 'decision':'proceed with the reviewed single-fold route b: this smoke output IS the full CSP stage output (10 internal tries, best PRMSD kept); next = AntiBMPNN H3-window realization on the folded backbone, freeze, EP evaluation. Diversity caveat (single deterministic fold) stands as reviewed.',
 'disclosures':'antigen surface from released native-complex cache (reference-derived ANTIGEN-side conditioning, disclosed; no H3 info); no pep file (zeros paratope X/S)'}
json.dump(smoke_verdict,open(NEW+'/runs/s7_csp/smoke_verdict.json','w'),indent=1)
print('smoke verdict recorded')
