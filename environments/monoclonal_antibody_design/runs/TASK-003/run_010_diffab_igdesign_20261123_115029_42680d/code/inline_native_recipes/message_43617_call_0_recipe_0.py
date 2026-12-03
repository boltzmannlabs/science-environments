import json, hashlib, shutil, sys, subprocess
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
# --- build v2 artifacts ---
# S1v2: selection report v2 (original object + annotation note) + shortlist_v2 (current bytes)
sel = json.load(open(root/'runs/EVAL/ev_select_report_run004.json'))
sel_v2 = dict(sel)
sel_v2['v2_note'] = ('Versioned replacement of G1.S1_selection_freeze after invalidate: pd1_results/shortlist.csv bytes changed post-validation because the frozen E5 collector (bz_collect.py) appends boltz2 reporting columns to the shortlist it scored (prior-campaign flow). '
 'Selection membership, ranks and freeze timestamp are IDENTICAL to this report; selection-time column snapshot preserved in pd1_results/shortlist_strict_cap.csv (byte-unchanged since S1).')
(root/'runs/EVAL/ev_select_report_run004_v2.json').write_text(json.dumps(sel_v2, indent=1)+'\n')
shutil.copyfile(root/'pd1_results/shortlist.csv', root/'pd1_results/shortlist_v2.csv')
# E4v2: copy of unchanged scores
shutil.copyfile(root/'runs/EVAL/ev_refine_scores.csv', root/'runs/EVAL/ev_refine_scores_v2.csv')
# E5v2: copy of corrected summary
shutil.copyfile(root/'runs/EVAL/boltz2/bz_summary_run004.json', root/'runs/EVAL/boltz2/bz_summary_run004_v2.json')
for f in ['runs/EVAL/ev_select_report_run004_v2.json','pd1_results/shortlist_v2.csv','runs/EVAL/ev_refine_scores_v2.csv','runs/EVAL/boltz2/bz_summary_run004_v2.json','pd1_results/shortlist_strict_cap.csv']:
    print(f, sha(root/f)[:16])
plan = json.load(open(root/'plan_run004_g1.json'))
stages = {s['id']: s for s in plan['stages']}
def manual_v2(old_id, new_id, outputs, note):
    s = dict(stages[old_id])
    s['id'] = new_id; s['kind'] = 'manual'; s['command'] = None; s.pop('cwd', None); s.pop('resources', None)
    s['outputs'] = [{'path': o} for o in outputs]
    s['parameters'] = dict(s.get('parameters') or {}); s['parameters']['v2_note'] = note
    s['parameters']['postprocess_only'] = True
    return s
s1v2 = manual_v2('G1.S1_selection_freeze','G1.S1_selection_freeze_v2',
  ['runs/EVAL/ev_select_report_run004_v2.json','pd1_results/shortlist_v2.csv'],
  'Postprocess-only versioned replacement after invalidate; no selection rerun; membership/ranks/freeze-ts unchanged.')
e4v2 = manual_v2('G1.E4_protenix_refinement','G1.E4_protenix_refinement_v2',
  ['runs/EVAL/ev_refine_scores_v2.json'],
  'Postprocess-only versioned replacement; refinement outputs byte-unchanged from validated run; no GPU rerun.')
e5v2 = manual_v2('G1.E5_boltz2_concordance','G1.E5_boltz2_concordance_v2',
  ['runs/EVAL/boltz2/bz_summary_run004_v2.json'],
  'Postprocess-only versioned replacement; concordance outputs byte-unchanged (post count-fix); no GPU rerun.')
r1v2 = manual_v2('G1.R1_assemble_outputs','G1.R1_assemble_outputs_v2',
  ['pd1_results/designed_sequences.fasta','pd1_results/metrics.json','pd1_results/benchmark_comparison.csv','pd1_results/report.md'],
  'Postprocess-only versioned replacement; canonical deliverable names reused via archive-overwrite; bytes unchanged since R1 validation.')
for name, spec in [('s1v2',s1v2),('e4v2',e4v2),('e5v2',e5v2),('r1v2',r1v2)]:
    (root/f'.execution/{name}.json').write_text(json.dumps(spec))
print('v2 specs written')