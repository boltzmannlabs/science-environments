import json, hashlib, difflib, shutil
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
P = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design')
OLDBASE = '/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design'
NEWBASE = str(root / 'priorbase_alias')   # we instead rewrite to run root directly
RUNROOT = str(root)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
EVAL = root/'runs/EVAL'; (EVAL/'anarci').mkdir(parents=True, exist_ok=True); (EVAL/'boltz2').mkdir(exist_ok=True)
diffs = {}
def copy_rebase(src, dst, replacements):
    s = Path(src).read_text(); t = s
    for a, b in replacements:
        assert t.count(a) >= 1, (src, a)
        t = t.replace(a, b)
    Path(dst).write_text(t)
    d = list(difflib.unified_diff(s.splitlines(), t.splitlines(), lineterm='', fromfile=str(src), tofile=str(dst)))
    diffs[str(dst.relative_to(root))] = d
    return t
# Eval scripts expect BASE/runs/EVAL and BASE/runs/shortlist.csv and BASE/research/sources/...
# Our run root has runs/EVAL, pd1_results/shortlist.csv, research/sources (we'll place derived seqs there).
reps = [(OLDBASE, RUNROOT)]
copy_rebase(P/'runs/EVAL/ev_prep.py', EVAL/'ev_prep.py', reps + [('runs/W2_igdesign", "w2_candidates.fasta','runs/W2/outputs/w2_candidates.fasta'),
                                                                  ('runs/W2_igdesign", "outputs", "w2_samples_raw.csv','runs/W2/outputs/w2_samples_raw.csv'),
                                                                  ('runs/W3_diffab", "w3_candidates.fasta','runs/W3/outputs/w3_candidates.fasta'),
                                                                  ('runs/W3_diffab", "w3_collect.json','runs/W3/outputs/w3_collect.json'),
                                                                  ('DiffAb codesign_multicdrs.pt seed=20261119','DiffAb codesign_multicdrs.pt seed=20261123'),
                                                                  ('"published_KD_nM": 81.6','"published_KD_nM": 81.6, "published_locator": "Nat Commun s41467-025-67361-9 Supplementary Table 7"'),
                                                                  ('n/a (published final design, Suppl Table 6 MOESM1)','n/a (published final design, Supplementary Table 7)')])
copy_rebase(P/'runs/EVAL/ev_gateseq.py', EVAL/'ev_gateseq.py', reps + [('runs/W3_diffab", "w3_collect.json','runs/W3/outputs/w3_collect.json')])
copy_rebase(P/'runs/EVAL/anarci/anarci_calls.py', EVAL/'anarci/anarci_calls.py', reps)
copy_rebase(P/'runs/EVAL/ev_protenix_prep.py', EVAL/'ev_protenix_prep.py', reps)
copy_rebase(P/'runs/EVAL/ev_iface.py', EVAL/'ev_iface.py', reps)
copy_rebase(P/'runs/EVAL/ev_scores.py', EVAL/'ev_scores.py', reps)
copy_rebase(P/'runs/EVAL/ev_seqmetrics.py', EVAL/'ev_seqmetrics.py', reps)
copy_rebase(P/'runs/EVAL/ev_select.py', EVAL/'ev_select_frozen_copy.py', reps + [('runs", "shortlist.csv','pd1_results/shortlist.csv')])
copy_rebase(P/'runs/EVAL/bz_prep.py', EVAL/'bz_prep.py', reps + [('runs", "shortlist.csv','pd1_results/shortlist.csv')])
copy_rebase(P/'runs/EVAL/boltz2/bz_collect.py', EVAL/'boltz2/bz_collect.py', reps + [('runs", "shortlist.csv','pd1_results/shortlist.csv')])
# research/sources for ev_gateseq T1 + comparators
(root/'research/sources').mkdir(parents=True, exist_ok=True)
shutil.copyfile(P/'research/sources/derived_sequences_and_analysis.json', root/'research/sources/derived_sequences_and_analysis.json')
print('derived sha', sha(root/'research/sources/derived_sequences_and_analysis.json'))
# W2 collect copy (RUN constant)
copy_rebase(P/'runs/W2_igdesign/w2_collect.py', root/'runs/W2/w2_collect_run004.py', [(f'RUN = Path("{OLDBASE}/runs/W2_igdesign")', f'RUN = Path("{RUNROOT}/runs/W2")')])
# W3 collect copy (RUN + OUTROOT dynamic)
w3c = (P/'runs/W3_diffab/w3_collect.py').read_text()
w3c2 = w3c.replace(f'RUN = Path("{OLDBASE}/runs/W3_diffab")', f'RUN = Path("{RUNROOT}/runs/W3")')
w3c2 = w3c2.replace('OUTROOT = RUN / "out_h3l3_n32" / "w3_h3l3_codesign_h3l3" / "stage0_complex.pdb_2026_11_20__10_22_04"',
                    'OUTROOT = sorted((RUN / "out_h3l3_n32" / "w3_h3l3_codesign_h3l3").glob("stage0_complex.pdb_*"))[-1]')
assert w3c2 != w3c
(root/'runs/W3').mkdir(exist_ok=True)
(root/'runs/W3/w3_collect_run004.py').write_text(w3c2)
diffs['runs/W3/w3_collect_run004.py'] = list(difflib.unified_diff(w3c.splitlines(), w3c2.splitlines(), lineterm=''))
# W3 inputs: config (seed updated to 20261123, recorded), prep pdb, stage0 pdb
(root/'runs/W3/inputs').mkdir(exist_ok=True)
cfg = (P/'runs/W3_diffab/inputs/w3_h3l3_codesign.yml').read_text()
assert 'seed: 20261120' in cfg
cfg2 = cfg.replace('seed: 20261120', 'seed: 20261123')
(root/'runs/W3/inputs/w3_h3l3_codesign.yml').write_text(cfg2)
diffs['runs/W3/inputs/w3_h3l3_codesign.yml'] = list(difflib.unified_diff(cfg.splitlines(), cfg2.splitlines(), lineterm=''))
shutil.copyfile(P/'runs/W3_diffab/inputs/prep_stage0_complex_chothia.pdb', root/'runs/W3/inputs/prep_stage0_complex_chothia.pdb')
shutil.copyfile(root/'inputs/stage0_complex.pdb', root/'runs/W3/inputs/stage0_complex.pdb')
shutil.copyfile(P/'runs/W2_igdesign/inputs/w2_region_map_decision.json', root/'runs/W2/inputs/w2_region_map_decision.json')
shutil.copyfile(P/'runs/W2_igdesign/inputs/w2_region_map.json', root/'runs/W2/inputs/w2_region_map.json')
# record diffs
(root/'runs/recipe_rebase_diffs.json').write_text(json.dumps(diffs, indent=1))
print({k: len(v) for k, v in diffs.items()})
print('prep pdb sha', sha(root/'runs/W3/inputs/prep_stage0_complex_chothia.pdb'))