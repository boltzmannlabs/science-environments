import json, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
rec = json.load(open(root/'research/result_review_run004.json'))
fmap = {f.get('finding_id'): f for f in rec.get('findings', [])}
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
decisions = {
 'ERR004-DELIV-01': 'Verified: 5 deliverables hash-match ledger and env-repo; pd1_results/ directory-literal gap judged formal init-time defect (frozen identity not mutated); all files carry active validated evidence.',
 'ERR004-COUNTS-02': 'Verified: 124 records / 62 pairs; 55/7 gates; 7 N-glyc hard-fails on exact IDs.',
 'ERR004-ARM-03': 'Verified: arm medians 0.6357 (DiffAb n=21) vs 0.7046 (IgDesign n=25).',
 'ERR004-COMPARATOR-04': 'Verified: H965 0.6501 / D12 0.6154; 33/46 and 43/46; comparators never shortlisted.',
 'ERR004-REFINE-05': 'MAIN re-verified independently: w3_diffab_010 best-of-15 0.6500 < H965 0.6537 -> 7/8, not 8/8. E4_v3 ledger evidence-string error acknowledged (frozen deliverables carried no such claim). Amendable env-repo run.json wording corrected to 7/8 with errata note; frozen task-root files untouched; no rescoring.',
 'ERR004-CONCORD-06': 'Verified: Boltz2 discordance 12/28 and 14/28 reproduced; comparators reordered (H965 0.7502 < D12 0.8512); preserved never averaged.',
 'ERR004-SELECT-07': 'Verified: freeze 2026-11-23T18:54:26Z precedes E4/E5 outcome validation; strict-cap 8 consistent across variants.',
 'ERR004-BENCH-08': 'Verified: 454-row breakdown exact; published endpoints source_reported only; no candidate row carries AUROC/EF/AAR/KD.',
 'ERR004-HIST-09': 'MAIN adjudicated: CSV locator uses new_agent_science_env (nonexistent) while the actual dir is new_agent_scienece_env where comparison.md exists (sha 9f1973f2...). Additive errata; no CSV regeneration per reviewer; frozen bytes preserved.',
 'ERR004-CHAIN-10': 'Verified: S1_v2/E4_v3/E5_v2/R1_v2 replacements byte-unchanged science; archived history hash-equal; annotated receipts.',
 'ERR004-ENVREPO-11': 'Verified: env-repo packaging hashes match; runs 001-003 untouched.',
 'ERR004-INPUTS-12': 'Verified: frozen identity chain incl. continuation.txt 693e3d6b... and plan/results sha recomputation.',
 'ERR004-NOVELTY-13': 'Verified: min CDR-H3 edit distance 5; 0 near-duplicates.',
 'ERR004-LIMITS-14': 'Verified: all six disclosed limitations (a)-(f) present and accurate.',
 'MRC004-CONSOLIDATE-01': 'Coordinator consolidation verified: 14 leaf findings retained verbatim; no additions beyond consolidation.',
}
fails = []
for fid, reason in decisions.items():
    stages = ','.join(fmap.get(fid, {}).get('affected_stages') or ['G1.R1_assemble_outputs_v2'])
    r = subprocess.run(['python3',L,'--root',str(root),'decide','--finding-id',fid,'--decision','incorporated','--reason',reason,'--stages',stages],capture_output=True,text=True)
    out = r.stdout.strip() or r.stderr.strip()[-150:]
    if '"ok":true' not in out: fails.append((fid, out))
print('failures:', fails or 'NONE — all 15 dispositions recorded')
r = subprocess.run(['python3',L,'--root',str(root),'check-complete'],capture_output=True,text=True)
print('check-complete:', r.stdout.strip())