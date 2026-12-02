import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"; RUN=REC/'run_001_antibmpnn_interface_refinement'
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# 07: recompute outside-root preservation hashes
mut1=ORIG/'results/structures/CTRL-MUT1_complex.pdb'
metrics=ORIG/'results/metrics.json'
print("Mut1 PDB sha:",sha(mut1),"expected 873f3d65789a7cc99002298af5c42e4a25f34dc95298815eefa226b09307f4af")
print("prior metrics sha:",sha(metrics),"expected 9b034bf05d5811a729e5dde82603d1e2cac27bf6679c30c289bf3a2078175f5e")
mut1_ok=sha(mut1)=='873f3d65789a7cc99002298af5c42e4a25f34dc95298815eefa226b09307f4af'
met_ok=sha(metrics)=='9b034bf05d5811a729e5dde82603d1e2cac27bf6679c30c289bf3a2078175f5e'
# 05: provenance note
prov={'record':'provenance_clarification','at':'2026-11-26',
 'EVREV-T005-05':'The phrase "prior validated run_003" in interpretation.json and matched_local_preserved.json denotes the ORIGINAL Task005 completed run preserved under the parent task root (results_v2/results). It is NOT the current recovery OASis run. Current recovery bundle is run_001_antibmpnn_interface_refinement; its new OASis humanness is computed here. Only the prior within-panel interface/MD metrics are preserved by reference hash; no run_003 values were recomputed or relabeled.',
 'EVREV-T005-06':'review_plan_v2.json was authored before the final review_manifest.json freeze; its recorded manifest hash a230a8b9... is stale. The authoritative frozen manifest hash is b059caa11c0f9b68071c7bdb7f7d939390f7c0a3b0fd3811cd29d616d852800c, verified in results/review_manifest.json and covered by the review record. Plan is not rewritten (frozen); this note is the versioned annotation.',
 'EVREV-T005-07':f'Outside-root preservation hashes recomputed by MAIN in qualified interpreter: Mut1 PDB 873f3d65... match={mut1_ok}; prior metrics 9b034bf0... match={met_ok}; designed_sequences.fasta be7f6e7d... match={sha(ORIG/"results/designed_sequences.fasta")=="be7f6e7dc9efc7f2c7c1429670ec6edcc387cd91f683e324d48f9fd44b816256"}.',
 'no_science_rerun':True}
p=REC/'results/provenance_clarification.json'; p.write_text(json.dumps(prov,indent=1))
print("provenance note written:",p,"sha",sha(p)[:12])