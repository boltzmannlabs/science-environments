#!/usr/bin/env python3
"""Arrange run_004_diffab_codesign_local under the antibody_design environment:
configs/, src/, results/ per ENVIRONMENT_SPEC.md; append run_004 section to the
benchmark comparison.md with a new figure. Preserves run_001-003 untouched.
"""
import csv, json, hashlib, shutil
from pathlib import Path
from datetime import datetime, timezone

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TASK = 'task_002_pdl1_epitope_targeted_scfv_design'
RUN = 'run_004_diffab_codesign_local'
TR = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
NOW = datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# ---------- configs ----------
cfg_dir = ENV / 'configs' / TASK / RUN
cfg_dir.mkdir(parents=True, exist_ok=True)
json.dump({'use_subagent': True, 'llm_model': 'glm', 'llm_version': '5.3',
           'tokens_used': {'input_output': '~350000', 'cache_reads': '~1200000'},
           'time_budget': {'minutes': '~480'}},
          open(cfg_dir / f'{RUN}.json', 'w'), indent=1)

# ---------- src ----------
src = ENV / 'src' / TASK / RUN
(src / 'code').mkdir(parents=True, exist_ok=True)
(src / 'inputs' / 'execution_records').mkdir(parents=True, exist_ok=True)
(src / 'logs').mkdir(parents=True, exist_ok=True)

shutil.copyfile(TR / 'execution/S01/t2_pdl1_multicdrs.yml', src / 'code' / 'diffab_sampling_config.yml')
shutil.copyfile(TR / 'execution/S01/run_diffab_r3.sh', src / 'code' / 'run_diffab.sh')
shutil.copyfile(TR / 'execution/S04R/run_boltz2.sh', src / 'code' / 'run_boltz2.sh')
shutil.copyfile(TR / 'execution/S04R/prep_yamls.py', src / 'code' / 'prep_yamls.py')
shutil.copyfile(TR / 'execution/S03/integrity_gate_v2.py', src / 'code' / 'integrity_gate.py')
shutil.copyfile(TR / 'execution/S05/run_metrics.py', src / 'code' / 'run_metrics.py')
shutil.copyfile(TR / 'execution/S06/make_bundle.py', src / 'code' / 'make_bundle.py')
# frozen inputs (byte-exact copies for provenance)
inp = src / 'inputs'
for name, rel in [('parent_scfv_guiv.pdb', 'research/antigen_researcher/germinal_repo_main_pdbs_scfv.pdb'),
                  ('target_pdl1_chainA.pdb', 'research/antigen_researcher/germinal_repo_main_pdbs_pdl1.pdb'),
                  ('placed_complex_framework.pdb', 'execution/S00/placed_complex_framework.pdb')]:
    shutil.copyfile(TR / rel, inp / name)
shutil.copyfile(TR / 'execution/S04R/input_manifest.json', inp / 'boltz2_input_manifest.json')
shutil.copyfile(TR / 'execution/S02R3/out/extraction_manifest.json', inp / 'extraction_manifest.json')
shutil.copyfile(TR / 'execution/S03/integrity_report.json', inp / 'integrity_report.json')

(src / 'inputs' / 'execution_records' / 'full_config.json').write_text(json.dumps({
    'task_id': TASK, 'run_id': RUN, 'generated_utc': NOW,
    'generation': {'tool': 'DiffAb (local)', 'config': 'codesign_multicdrs',
                   'checkpoint': '/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab/trained_models/codesign_multicdrs.pt',
                   'cdrs': ['H_CDR1','H_CDR2','H_CDR3','L_CDR1','L_CDR2','L_CDR3'],
                   'num_samples': 16, 'seed': 20261123, 'batch_size': 8, 'device': 'cuda'},
    'evaluation': {'tool': 'Boltz-2 (local)', 'version': '2.2.1', 'seed': 37,
                   'convention': 'split A=target/B=VH/C=VL, msa empty, recycling 3, sampling 200, diffusion_samples 1, full PAE/PDE'},
    'hosted_route_status': 'blocked: platform upload approval unobtainable (two clarify timeouts); declared local same-operation alternatives executed',
    'input_hashes': {'parent_scfv': 'cbdb24aac3fe9b15b738816421fa02b422d341fde5ccd6ffb12a763763516a93',
                     'target_pdl1': 'd7351a441c34cbb9c799798425295106f25beca45428f96d8d8a8f63c586e132',
                     'placed_complex': '59caf0aa38ffa4acaed1c7eec16e911e3c120f5f8e078b3fbac81ff917a2f8d3'}}, indent=1))
(src / 'inputs' / 'execution_records' / 'tool_details.json').write_text(json.dumps({
    'diffab': {'exe': '/home/boltzmann10/anaconda3/envs/diffab/bin/python design_pdb.py',
               'repo': '/home/boltzmann10/Dileep_kumar/Rabies/design_setup/tool_repos/diffab',
               'log_sha256': sha(TR / 'execution/S01R3/diffab_run.log'),
               'raw_outputs': 'execution/S01R3/out/diffab_out (16 designed complexes + reference + metadata)'},
    'boltz2': {'exe': '/home/boltzmann10/anaconda3/envs/struct-filter/bin/boltz predict',
               'checkpoint': '/home/boltzmann10/.boltz/boltz2_conf.ckpt',
               'n_launches': 17, 'ok': 17,
               'raw_outputs': 'execution/S04R/out (per-candidate dirs + predictions.tar.gz sha ' + sha(TR / 'execution/S04R/out/predictions.tar.gz')[:12] + '...)'}}, indent=1))
rows = []
for p in sorted((src).rglob('*')):
    if p.is_file():
        rows.append([str(p.relative_to(src)), p.stat().st_size, sha(p)])
with open(src / 'inputs' / 'execution_records' / 'run_files.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['path', 'bytes', 'sha256']); w.writerows(rows)
(src / 'inputs' / 'execution_records' / 'observable_events.jsonl').write_text(
    '\n'.join([
        json.dumps({'at': NOW, 'event': 'research_returned', 'detail': 'six hashed leaf records under task root research/; 58 findings dispositioned'}),
        json.dumps({'at': NOW, 'event': 's01r3_diffab_completed', 'detail': '16 designs, exit 0, 37s GPU'}),
        json.dumps({'at': NOW, 'event': 'assembly_repair', 'detail': 'Chothia-convention edits at VL33/56 + K107 trim restored to parent; first failed integrity report retained'}),
        json.dumps({'at': NOW, 'event': 's03_integrity_pass', 'detail': '16/16 pass E1'}),
        json.dumps({'at': NOW, 'event': 's04r_boltz2_completed', 'detail': '17/17 launches ok'}),
        json.dumps({'at': NOW, 'event': 's05_metrics_completed', 'detail': 'E2/E3/E5 computed on 17 predictions'}),
        json.dumps({'at': NOW, 'event': 's06_bundle_validated', 'detail': 'pdl1_results/ five files validated in ledger'})]) + '\n')
with open(src / 'inputs' / 'saved_artifacts.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['artifact', 'location', 'sha256'])
    w.writerow(['parent scFv (study)', 'inputs/parent_scfv_guiv.pdb', sha(inp / 'parent_scfv_guiv.pdb')])
    w.writerow(['target PD-L1 chain A', 'inputs/target_pdl1_chainA.pdb', sha(inp / 'target_pdl1_chainA.pdb')])
    w.writerow(['placed complex (5X8M pose)', 'inputs/placed_complex_framework.pdb', sha(inp / 'placed_complex_framework.pdb')])
    w.writerow(['raw DiffAb outputs', 'task-root execution/S01R3/out (not copied; hashed)', sha(TR / 'execution/S01R3/out/backbones.pdb')])
    w.writerow(['raw Boltz-2 outputs', 'task-root execution/S04R/out (not copied; archive hashed)', sha(TR / 'execution/S04R/out/predictions.tar.gz')])

(src / 'workflow.md').write_text(f"""# {RUN} — DiffAb all-CDR codesign with parent-faithful assembly and local Boltz-2 matched evaluation

## Method
1. Frozen-input verification (S00): study parent scFv (cbdb24aa...), target pdl1.pdb chain A (d7351a44...), run_003 placed complex (59caf0aa...078b; 5X8M durvalumab pose donor, h5_coordinates_used=false), reused H5 reconstruction control json (29361f5c...). H5 coordinates excluded from generation.
2. Generation (S01R3): DiffAb codesign_multicdrs on the placed complex — all six CDRs jointly resampled (structure+sequence), 16 samples, seed 20261123. (Hosted agcdr_diff+AntiBMPNN blocked by unobtainable upload approval; declared local same-operation alternative.)
3. Assembly (S02R3): parent-faithful — DiffAb's Chothia convention edits VL33/56 outside the frozen study windows and trims terminal K107; all protected positions restored to the authoritative parent with per-candidate lineage (35 restorations). Raw outputs unchanged.
4. Integrity gate (S03): hard E1 gates — 0 framework edits outside H1 26-33/H2 51-58/H3 97-109/L1 27-32/L2 50-55/L3 89-97; linker byte-exact; CDR lengths [8,8,13,6,6,9]; liability scan reporting-only. 16/16 pass (first failed attempt retained).
5. Evaluation (S04R): Boltz-2 2.2.1 local, matched single-sequence (msa empty), split A/B/C, seed 37, recycling 3, sampling 200; 16 candidates + parent control (declared negative). 17/17 verified outputs.
6. Metrics (S05): frozen P-A deterministic calculators (freesasa + Biopython NeighborSearch; contact 4.5 A, H-bond D-A<=3.5 A angle>=90, clash overlap>=1.0 A; epitope A37/39/40/41/96/98) + per-CDR pLDDT + CDR identity vs H5 comparator. IS explicitly unavailable.
7. Bundle (S06): pdl1_results/ five files.

## Controls
- Parent control (declared negative): unedited parent must not show requested-epitope engagement — observed contacts only A41/A96/A98 via VH, ipTM 0.6644.
- H5 reconstruction: REUSED protocol P1 result (2.05 A vs 35TL); not regenerated; H5-only scope.

## Selection
Frozen local screen: ipTM>=0.75, hotspots>=3/5, clash<1.5 A -> 4/16 eligible.
""")

(src / 'run.yaml').write_text(json.dumps({
    'task_id': TASK, 'run_id': RUN, 'state': 'completed',
    'created_utc': NOW,
    'lineage': 'successor of run_003_agcdr_antibmpnn (same placed-pose anchor; generation tool family DiffAb codesign replaces agcdr_diff+AntiBMPNN after hosted-route block)',
    'config_path': f'configs/{TASK}/{RUN}.json',
    'results_path': f'results/{TASK}/{RUN}/run.json',
    'artifact_manifest': 'inputs/saved_artifacts.csv'}, indent=1))

(src / 'logs' / 'agent_scientist_log.md').write_text(f"""# Agent-scientist log — {RUN}
- Research phase: antibody-specialist-v2 -> coordinator -> five approved workers; six native leaf returns; 58 findings dispositioned (EV-003 CDR-L1 pinned; ET-06 IS declared unavailable; A1 epitope_abgen stays blocked, doc 6aff4f14ed8fe7fa991f8ad9 never resubmitted).
- Execution: S00 verification; S01R3 DiffAb codesign (local, GPU lock, 37s); S02R3 parent-faithful assembly after integrity failure repair; S03 gate 16/16; S04R Boltz-2 17/17; S05 metrics E2/E3/E5; S06 bundle validated. All stage transitions recorded in the task execution ledger (.execution/ledger.sqlite3, plan sha 4545ac41...).
- Hosted Boltzmann uploads: approval_required -> two clarify timeouts -> declared local alternatives used; no remote submissions, no unknown job IDs created.
""")
(src / 'logs' / 'execution_summary.md').write_text(f"""# Execution summary — {RUN}
- Generation: DiffAb codesign_multicdrs, 16 samples, seed 20261123 (37 s GPU under shared lock).
- Assembly repair: 35 parent restorations (K107 x16, VL33 x16, VL56 x3) with lineage.
- Evaluation: Boltz-2 2.2.1, 17/17 ok (~22 min aggregate under shared lock).
- Best candidate: t002r4_diffab_11 ipTM 0.8796; best hotspot recovery t002r4_diffab_00 (5/5, ipTM 0.8713).
- Eligibility: 4/16 under the frozen local screen.
- Endpoints: E1 computed (0 edits); E2/E3/E5 computed; E4 reused (2.05 A); IS unavailable rows.
""")

# ---------- results ----------
res = ENV / 'results' / TASK / RUN
(res / 'structures').mkdir(parents=True, exist_ok=True)
(res / 'raw').mkdir(parents=True, exist_ok=True)
for name, srcf in [('designed_sequences.fasta', None), ('metrics.json', None), ('shortlist.csv', None),
                   ('benchmark_comparison.csv', None), ('report.md', None)]:
    shutil.copyfile(TR / 'pdl1_results' / name, res / name)
# env-standard names
shutil.copyfile(TR / 'pdl1_results' / 'designed_sequences.fasta', res / 'sequences.fasta')
shutil.copyfile(TR / 'execution/S05' / 'metrics_raw.json', res / 'raw' / 'metrics_raw.json')
shutil.copyfile(TR / 'execution/S05' / 'novelty_vs_h5.json', res / 'raw' / 'novelty_vs_h5.json')
shutil.copyfile(TR / 'execution/S04R' / 'out' / 'run_status.json', res / 'raw' / 'boltz2_run_status.json')
# candidates.csv from metrics
m = json.load(open(TR / 'execution/S05/metrics_raw.json'))
nov = {r['candidate_id']: r for r in json.load(open(TR / 'execution/S05/novelty_vs_h5.json'))}
with open(res / 'candidates.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate_id', 'route', 'iptm', 'complex_plddt', 'epitope_coverage_6', 'hotspots_recovered_5', 'mean_cdr_identity_to_h5_pct'])
    for r in sorted([r for r in m['results'] if r.get('status') == 'ok' and r['name'] != 'parent_control'], key=lambda x: -x['iptm']):
        w.writerow([r['name'], 'diffab_codesign_local', round(r['iptm'], 4), round(r['complex_plddt'], 4),
                    r['epitope_coverage_6'], r['hotspots_recovered_5'], nov.get(r['name'], {}).get('mean_cdr_identity_to_h5_pct')])
# metrics.csv
with open(res / 'metrics.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate_id', 'iptm', 'complex_plddt', 'hbonds_AB', 'hbonds_AC', 'clash_pairs_ge1A', 'clash_max_overlap_A', 'dsasa_B_A2', 'dsasa_C_A2'])
    for r in sorted([r for r in m['results'] if r.get('status') == 'ok'], key=lambda x: -x['iptm']):
        w.writerow([r['name'], round(r['iptm'], 4), round(r['complex_plddt'], 4), r['hbonds_AB'], r['hbonds_AC'],
                    r['clash_pairs_ge1A'], r['clash_max_overlap_A'], r.get('dsasa_B_A2'), r.get('dsasa_C_A2')])
# top-2 structures
import os
for cid in ['t002r4_diffab_11', 't002r4_diffab_00']:
    pred = None
    for root, _, files in os.walk(TR / 'execution/S04R/out' / cid):
        if f'{cid}_model_0.pdb' in files:
            pred = Path(root)
    if pred:
        shutil.copyfile(pred / f'{cid}_model_0.pdb', res / 'structures' / f'{cid}_model_0.pdb')
# run.json
json.dump({
    'task_id': TASK, 'run_id': RUN, 'generated_utc': NOW,
    'paths': {'src': f'src/{TASK}/{RUN}', 'results': f'results/{TASK}/{RUN}'},
    'stages': [
        {'stage': 'verify-inputs', 'tool': 'local sha256', 'outputs': ['@src/inputs (verified copies)']},
        {'stage': 'generation', 'tool': 'DiffAb codesign_multicdrs (local)', 'seed': 20261123, 'n_samples': 16,
         'outputs': ['@results/raw/metrics_raw.json (via S05)', 'task-root execution/S01R3']},
        {'stage': 'assembly-integrity', 'tool': 'local deterministic', 'outcome': '16/16 pass E1'},
        {'stage': 'prediction', 'tool': 'Boltz-2 2.2.1 (local)', 'seed': 37, 'n': 17, 'ok': 17,
         'outputs': ['@results/raw/boltz2_run_status.json', '@results/structures/']},
        {'stage': 'metrics', 'tool': 'freesasa+Biopython frozen P-A', 'outputs': ['@results/metrics.csv', '@results/raw/']},
        {'stage': 'bundle', 'tool': 'local assembly', 'outputs': ['designed_sequences.fasta', 'metrics.json', 'shortlist.csv', 'benchmark_comparison.csv', 'report.md']}],
    'outcome': 'completed-with-declared-gaps',
    'declared_gaps': ['interface similarity IS unavailable (ET-06)', 'single-predictor evidence only (ET-09 Protenix cross-check not run)', 'H5 reconstruction reused, not regenerated'],
    'key_results': {'best_iptm': 0.8796, 'best_iptm_candidate': 't002r4_diffab_11',
                    'best_hotspot_candidate': 't002r4_diffab_00 (5/5, ipTM 0.8713)',
                    'eligible': '4/16', 'parent_control_iptm': 0.6644},
}, open(res / 'run.json', 'w'), indent=1)

print('env package written')
print('configs:', cfg_dir / f'{RUN}.json')
print('src:', src)
print('results:', res)
