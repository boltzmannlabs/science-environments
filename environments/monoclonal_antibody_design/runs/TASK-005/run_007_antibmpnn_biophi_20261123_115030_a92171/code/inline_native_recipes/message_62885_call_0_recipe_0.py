import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
R=RUN/'results'; R.mkdir(parents=True,exist_ok=True)
metrics=json.loads((ORIG/'results/metrics.json').read_text())

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def wrel(rel,obj): p=RUN/rel; p.write_text(json.dumps(obj,indent=1)); return rel

# tool contract verification + accessibility (verified in this session)
wrel('results/tool_contract_verification.json',{
 'binary':'/home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi','version':'1.0.11',
 'pythonpath':'/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi',
 'oasis_help_verified':True,'scheme_default':'kabat','cdr_default':'kabat','min_percent_default':10,
 'method':'biophi oasis --help inspected in this recovery session'})
wrel('results/route_accessibility.json',{
 'cli_runnable':True,'db_gzip_md5':'28fa18135b3ef1710970f72b5953cbc5','db_gzip_md5_reverified':True,
 'db_decompressed_bytes':23114940416,'db_sha256_sidecar':'e23f604b1a33cc7dddae01b1e7e0d11992ab7618fb3dc1629e56f2815023a349',
 'route':'local BioPhi/OASis CLI (no Boltzmann humanness job exists)',
 'status':'accessible; execution deferred to shared RAM lock (task4 AbFlow holds it)'})

# structure_prep / Mut1 geometry blocker (from verified leaf evidence)
mut1_pdb=ORIG/'results/structures/CTRL-MUT1_complex.pdb'
wrel('results/geometry_evidence.json',{
 'pdb':str(mut1_pdb),'sha256':sha(mut1_pdb),
 'A58':'ASP','C169':'LYS','min_heavy_atom_distance_A':44.89,'nearest_antigen_lys':'Lys305','nearest_lys_nz_distance_A':19.6,
 'source':'antigen-researcher-v2 sa-0-3fd8e7f6 recomputation',
 'note':'mature K169 corresponds to FL K187 (offset 18); bridge absent due to local docked pose, not mutations'})
wrel('results/mut1_geometry_blocker.json',{
 'status':'PAPER_REPRODUCTION_NOT_ACHIEVED',
 'paper':'L58D-Lys187 salt bridge reported as 50% GaMD-conformation occupancy, not a fixed-pose distance',
 'local':'44.89 A A58(D)-C169(K); nearest Lys NZ 19.6 A on local predicted pose',
 'study_coordinates':'not deposited; data upon request (DOI 10.1016/j.compbiomed.2026.111550; Zenodo 15066729)',
 'action':'keep paper values source-reported only; local within-panel comparison valid; do not fabricate pose or substitute local 760 contacts for paper PLIP 165'})

# stability + glycan preserved values with comparability labels
md=get('md_snapshot',{}) if False else {}
wrel('results/stability_preserved.json',{
 'status':'PRESERVED_LOCAL_WITHIN_PANEL','protocol':'OpenMM GBn2 300 K, 3 seeds x (0.5 ns eq + 1.0 ns prod)',
 'paper_protocol':'heated hMD 310-390 K, 3 replicas',
 'comparability':'not_comparable_to_paper',
 'source_metrics_sha256':sha(ORIG/'results/metrics.json'),
 'note':'local 5 A boundary is in-house per-replica Boolean, not paper outcome; no MD re-run'})
wrel('results/md_glycan_protocol_blocker.json',{
 'md':'local short GBn2 300K vs paper heated hMD 310-390K -> not_comparable_to_paper',
 'glycan':'local Man5GlcNAc2 static conformer proxy (freesasa 2.2.1, probe 1.4A), E1 dSASA 0.0 A2, global ~188-192 A2 vs paper GlycoSHIELD poly-LacNAc E1 2.9 / global ~1299 -> not_comparable_to_paper',
 'e1_zero_caveat':'0.0 A2 is proxy-floor artifact from glycan-distal placement (>=16.9A), not biological no-occlusion',
 'action':'relabel only; no SASA/MD re-run'})

# preserve matched local + design + evaluation
wrel('results/matched_local_preserved.json',{'status':'PRESERVED_UNCHANGED','source':'prior validated run_003 within-panel matched comparison','metrics_sha256':sha(ORIG/'results/metrics.json')})
wrel('results/design_identities_preserved.json',{'status':'PRESERVED_UNCHANGED','fasta_sha256':sha(ORIG/'results/designed_sequences.fasta'),'arms':['CTRL-REF','CTRL-MUT1','G3BP-F1-02','G3BP-F1-15','G3BP-F1-33','G3BP-F1-34','G3BP-F1-37']})
wrel('results/evaluation_preserved.json',{'status':'PRESERVED_UNCHANGED','metrics_sha256':sha(ORIG/'results/metrics.json'),'note':'contacts, H-bonds, Prodigy dG, ipTM, SASA, MD, liabilities retained from validated prior run'})

# source-reported paper comparison
wrel('results/paper_comparison.json',{
 'basis':'source_reported_only',
 'paper':{'unique_interactions_ref':161,'unique_interactions_mut1':165,'hbond_share_pct':67,'boundary_A':5,'md_replicas':3,'e1_dsasa_A2':2.9,'e2_dsasa_A2':7.0,'global_dsasa_A2':1299,'glycan_model':'GlycoSHIELD poly-LacNAc','mut1':'BDBV-43 + L58D + Y91D'},
 'source':'Costa AHS et al., Comput Biol Med 204 (2026) 111550, DOI 10.1016/j.compbiomed.2026.111550; issue_report BM05-03/04',
 'mut1_geometry':'50% GaMD occupancy; no fixed pose; coordinates not deposited',
 'claim_boundary':'these are published values, NOT reproduced by local computation'})

# interpretation + comparability labels
wrel('results/interpretation.json',{
 'conclusion':'local run_003 is a valid matched WITHIN-panel comparison; exact paper reproduction NOT achieved',
 'separated':['source_reported_paper_values','local_matched_computed_values','unavailable_endpoints'],
 'no_substitution':True,'germline_identity_is_not_humanness':True})

wrel('results/comparability_labels.json',{
 'BM05-03':{'label':'not_comparable_to_paper','reason':'study Mut1 pose/coords unavailable; 50% GaMD occupancy vs local 44.89A; paper 165 PLIP vs local 760 contacts'},
 'BM05-04_md':{'label':'not_comparable_to_paper','reason':'GBn2 300K short vs heated hMD 310-390K'},
 'BM05_04_glycan':{'label':'not_comparable_to_paper','reason':'Man5GlcNAc2 proxy vs GlycoSHIELD poly-LacNAc; 0.0 A2 proxy-floor'},
 'preserved':'all local computed values retained unchanged'})

# coordinate acquisition status
wrel('results/coordinate_acquisition.json',{
 'status':'NOT_ACQUIRED','attempted':'research established no deposited study Mut1 coordinates; author/Zenodo route identified',
 'available_public':'Zenodo 14888002 (AbSet), 15066729 (Ab-SELDON) - not paper Mut1 complex',
 'consequence':'Graph B (study-pose matched reproduction) cannot proceed; paper values remain source-reported only'})

print("label-only repair outputs written:",len(list(R.glob('*.json'))))
for f in sorted(R.glob('*.json')): print("  ",f.name,sha(f)[:12])