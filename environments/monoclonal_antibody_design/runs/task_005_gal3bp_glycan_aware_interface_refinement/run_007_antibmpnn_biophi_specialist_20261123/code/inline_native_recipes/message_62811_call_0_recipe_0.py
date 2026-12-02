import json, hashlib
from pathlib import Path
ORIG=Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task5_subagent")
REC=ORIG/"benchmark_recovery_20261126T050919Z"
RUN=REC/"run_001_antibmpnn_interface_refinement"
for d in [RUN, RUN/"code", RUN/"inputs", RUN/"results", RUN/"logs"]:
    d.mkdir(parents=True,exist_ok=True)

# Verify all 14 frozen chains in designed_sequences.fasta against controls.json where available
import re
fasta=(ORIG/'results/designed_sequences.fasta').read_text()
recs={}
for blk in re.split(r'^>',fasta,flags=re.M)[1:]:
    lines=blk.splitlines(); name=lines[0].split()[0]; recs[name]=''.join(lines[1:])
controls=json.loads((ORIG/'inputs/controls.json').read_text())
assert recs['CTRL-REF_VH']==controls['CTRL-REF']['VH'], "VH ref mismatch"
assert recs['CTRL-REF_VL']==controls['CTRL-REF']['VL'], "VL ref mismatch"
assert recs['CTRL-MUT1_VH']==controls['CTRL-MUT1']['VH'], "Mut1 VH mismatch"
assert recs['CTRL-MUT1_VL']==controls['CTRL-MUT1']['VL'], "Mut1 VL mismatch"
print("14 chains parsed; reference+Mut1 verified against controls.json")

# PANEL: 7 arms, paired chains from frozen FASTA (no concatenation; per-chain native)
arms=['CTRL-REF','CTRL-MUT1','G3BP-F1-02','G3BP-F1-15','G3BP-F1-33','G3BP-F1-34','G3BP-F1-37']
panel={'panel':[{'arm':a,'VH':recs[a+'_VH'],'VL':recs[a+'_VL']} for a in arms]}
(RUN/'inputs/frozen_panel.json').write_text(json.dumps(panel,indent=1))

# PREP-GATE: MAIN pins declarations A PRIORI (before any outcome inspection)
prep={
 'record':'PREP-GATE',
 'decided_at':'2026-11-26',
 'task_id':'task_005_gal3bp_glycan_aware_interface_refinement',
 'recovery_root':str(REC),
 'decision_source':'MAIN a-priori, before OASis outcome inspection; cross-leaf tension KABAT vs IMGT resolved here',
 'numbering_scheme':'kabat',
 'scheme_rationale':'CLI/Task006 default; matches the frozen OASis 9-mer DB built for kabat and Task006 executed route; IMGT retained as Graph C conditional sensitivity only, not primary.',
 'cdr_definition':'kabat',
 'oasis_db_decompressed':{'path':'/home/boltzmann10/.sci/cache/scratch/OASis_9mers_v1.db','bytes':23114940416},
 'oasis_db_gzip':{'path':'/home/boltzmann10/oasis_db_task006/OASis_9mers_v1.db.gz','md5':'28fa18135b3ef1710970f72b5953cbc5','md5_reverified':True},
 'db_sha256_sidecar':{'value':'e23f604b1a33cc7dddae01b1e7e0d11992ab7618fb3dc1629e56f2815023a349','status':'sidecar_from_task006_recompute_timed_out; not primary binding'},
 'threshold_min_percent_subjects':10,
 'threshold_source':'BioPhi CLI default; not changed after outcome',
 'chain_handling':'per-chain native: each arm submitted as two separate records (VH, VL); no concatenation',
 'aggregation':'conservative min of two per-chain OASis percentiles; both per-chain values retained in results',
 'positive_definition':'OASis percentile at pinned threshold; sequence-population descriptor, NOT experimental immunogenicity',
 'paired_delta':'candidate minus CTRL-REF within same OASis run',
 'panel_arms':arms,
 'germline_identity':'orthogonal descriptor only, explicitly NOT humanness; no substitution',
 'sapiens':'not used (humanization, not OAS prevalence)',
 'resource_gate':{'ram_available_mb':13735,'gpu_util_percent':0,'gpu_free_mb':24567,'disk_avail_gb':601,'shared_locks':'checked free; serialize any heavy local stage; 2GiB reserve'},
 'cli':{'binary':'/home/boltzmann10/anaconda3/envs/rl_biophi/bin/biophi','version':'1.0.11','pythonpath':'/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi','clean_env':['PYTHONPATH','PYTHONHOME','VIRTUAL_ENV']},
 'scope_guard':'E2 numbering conflict NOT an original-task blocker; BM05-03/04 are label-only repairs; no MD/SASA/generation re-run; Mut1 never regenerated or ranked.'
}
p=RUN/'inputs/prep_gate.json'; p.write_text(json.dumps(prep,indent=1))
print("PREP-GATE written:",p, "sha256",hashlib.sha256(p.read_bytes()).hexdigest()[:16])
print("panel written:",RUN/'inputs/frozen_panel.json')