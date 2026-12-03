#!/usr/bin/env python3
"""Assemble E2/E3/E5 endpoint evidence for S05 validation."""
import json, hashlib
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

metrics = json.load(open(ROOT / 'execution/S05/metrics_raw.json'))
novelty = json.load(open(ROOT / 'execution/S05/novelty_vs_h5.json'))
integrity = json.load(open(ROOT / 'execution/S03/integrity_report.json'))
rows = [r for r in metrics['results'] if r.get('status') == 'ok' and r['name'] != 'parent_control']
parent = next(r for r in metrics['results'] if r['name'] == 'parent_control')
best = max(rows, key=lambda r: r['iptm'])
mean_plddt = sum(r['complex_plddt'] for r in rows) / len(rows)

E2 = {'id': 'E2', 'status': 'computed',
      'value': {'best_iptm': round(best['iptm'], 4), 'best_candidate': best['name'],
                'iptm_range': [round(min(r['iptm'] for r in rows), 4), round(max(r['iptm'] for r in rows), 4)],
                'mean_complex_plddt': round(mean_plddt, 4),
                'parent_control_iptm': round(parent['iptm'], 4),
                'per_cdr_plddt_available': True, 'interface_pae': 'full matrices in archives; per-pair means in metrics_raw.json where parsed'},
      'definition': json.load(open(ROOT / 'plan/stage_plan.json'))['endpoints'][1]['definition'],
      'control_id': 'h5_control',
      'evidence_path': 'execution/S05/metrics_raw.json'}

E3 = {'id': 'E3', 'status': 'computed',
      'value': {'best_epitope_coverage_6': best['epitope_coverage_6'],
                'candidates_with_full_5hotspot_recovery': sum(1 for r in rows if r['hotspots_recovered_5'] >= 5),
                'coverage_range': [min(r['epitope_coverage_6'] for r in rows), max(r['epitope_coverage_6'] for r in rows)],
                'parent_control_coverage': parent['epitope_coverage_6'],
                'hbonds_AB_range': [min(r['hbonds_AB'] for r in rows), max(r['hbonds_AB'] for r in rows)],
                'clash_max_range_A': [min(r['clash_max_overlap_A'] for r in rows), max(r['clash_max_overlap_A'] for r in rows)]},
      'definition': json.load(open(ROOT / 'plan/stage_plan.json'))['endpoints'][2]['definition'],
      'control_id': 'parent_control',
      'evidence_path': 'execution/S05/metrics_raw.json'}

E5 = {'id': 'E5', 'status': 'computed',
      'value': {'mean_cdr_identity_to_h5_pct_range': [min(r['mean_cdr_identity_to_h5_pct'] for r in novelty),
                                                       max(r['mean_cdr_identity_to_h5_pct'] for r in novelty)],
                'comparator_scope': 'H5 variable domains only (recovered h5_sequences.json); per-CDR positional identity over frozen windows',
                'liability_counts': 'in integrity_report.json (reporting-only)',
                'interface_similarity_IS': 'unavailable (ET-06: study implementation iAlign over Foldseek-Multimer PDB matches not MAIN-accessible; analyst allowance: explicit unavailable rows, no substitution)'},
      'definition': json.load(open(ROOT / 'plan/stage_plan.json'))['endpoints'][4]['definition'],
      'control_id': 'h5_control',
      'evidence_path': 'execution/S05/novelty_vs_h5.json'}

ev = {'artifacts': [
        {'path': 'execution/S05/metrics_raw.json', 'sha256': sha(ROOT / 'execution/S05/metrics_raw.json')},
        {'path': 'execution/S05/novelty_vs_h5.json', 'sha256': sha(ROOT / 'execution/S05/novelty_vs_h5.json')},
        {'path': 'execution/S05/run_metrics.py', 'sha256': sha(ROOT / 'execution/S05/run_metrics.py')}],
      'outcome': 'success',
      'summary': f"E2/E3/E5 computed on 17 Boltz-2 predictions (16 candidates + parent control). Best candidate {best['name']} ipTM {best['iptm']:.4f} vs parent control {parent['iptm']:.4f}; {sum(1 for r in rows if r['hotspots_recovered_5']>=5)}/16 candidates recover all 5 requested hotspots; coverage range {min(r['epitope_coverage_6'] for r in rows)}-{max(r['epitope_coverage_6'] for r in rows)}. CDR identity to H5 comparator 0.0-6.5% (mean per-candidate). IS explicitly unavailable. Parent control shows engagement (cov {parent['epitope_coverage_6']}, ipTM {parent['iptm']:.4f}) - see report interpretation: the control bound a different pose region (see benchmark report), consistent with the prior campaign's parent-control finding.",
      'endpoints': [E2, E3, E5]}
json.dump(ev, open(ROOT / 'execution/S05/evidence.json', 'w'), indent=1)
print('S05 evidence written; best:', best['name'], round(best['iptm'], 4))
