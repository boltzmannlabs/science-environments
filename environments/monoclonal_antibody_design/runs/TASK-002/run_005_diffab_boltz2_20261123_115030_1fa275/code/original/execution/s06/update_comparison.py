#!/usr/bin/env python3
"""Append run_004 section to the benchmark comparison.md + write figure PNG."""
import csv, json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path

ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
BM = ENV / 'benchmark/monoclonal_antibody_design/task_002_pdl1_epitope_targeted_scfv_design'
TR = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')

m = json.load(open(TR / 'execution/S05/metrics_raw.json'))
rows = sorted([r for r in m['results'] if r.get('status') == 'ok' and r['name'] != 'parent_control'],
              key=lambda x: -x['iptm'])
parent = next(r for r in m['results'] if r['name'] == 'parent_control')

fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
names = [r['name'].replace('t002r4_diffab_', '#') for r in rows] + ['parent']
iptms = [r['iptm'] for r in rows] + [parent['iptm']]
hots = [r['hotspots_recovered_5'] for r in rows] + [parent['hotspots_recovered_5']]
colors = ['#3b6fb6' if h >= 3 else '#b0b7c3' for h in hots]
colors[-1] = '#d95f02'
axes[0].bar(range(len(names)), iptms, color=colors)
axes[0].axhline(0.75, ls='--', lw=0.8, color='gray')
axes[0].set_xticks(range(len(names))); axes[0].set_xticklabels(names, rotation=90, fontsize=6.5)
axes[0].set_ylabel('Boltz-2 ipTM'); axes[0].set_title('run_004 WF-1 candidates (blue: hotspots>=3; orange: parent control)')
axes[1].bar(range(len(names)), hots, color=colors)
axes[1].set_xticks(range(len(names))); axes[1].set_xticklabels(names, rotation=90, fontsize=6.5)
axes[1].set_ylabel('hotspots recovered (of 5)'); axes[1].set_title('Requested-epitope hotspot recovery')
plt.tight_layout()
fig.savefig(BM / 'figures/run004_results.png', dpi=150)

lines = []
lines.append('\n## run_004_diffab_codesign_local — DiffAb all-CDR codesign, parent-faithful assembly, local Boltz-2 matched evaluation\n')
lines.append('| Run | Route | Returned designs | Evaluated / eligible |\n| --- | --- | --- | --- |\n'
             f'| run_004_diffab_codesign_local | Backbone+sequence codesign (DiffAb, local) | 16 paired scFv designs | 16 evaluated; 4 eligible |\n')
lines.append('| Candidate | Route | ipTM ↑ | pLDDT | Epitope coverage | Hotspots recovered |\n| --- | --- | --- | --- | --- | --- |\n')
for r in rows:
    lines.append(f"| {r['name']} | DiffAb codesign (local) | {r['iptm']:.4f} | {r['complex_plddt']:.4f} | {r['epitope_coverage_6']} | {r['hotspots_recovered_5']} |\n")
lines.append('| parent_control | unedited parent (control) | {:.4f} | {:.4f} | {} | {} |\n'.format(
    parent['iptm'], parent['complex_plddt'], parent['epitope_coverage_6'], parent['hotspots_recovered_5']))
lines.append("""
Interpretation: the DiffAb codesign route raises the candidate ipTM maximum to **0.8796** (t002r4_diffab_11; 0.8713 for t002r4_diffab_00 with 5/5 requested hotspots) against the parent control 0.6644 under the same frozen convention, and 7/16 candidates recover all five requested hotspots. This extends the backbone-plus-sequence evidence of run_003 with a distinct tool family (DiffAb codesign vs agcdr_diff+AntiBMPNN) at larger sample (16 vs 8). Differences to run_003's numbers are not directly comparable per-candidate: generation family, sample and convention details differ; both are Boltz-2 split-convention screens on the same placed-pose anchor. Candidate confidence remains below the H5 reconstruction control and is a distinct endpoint. The H5 reconstruction itself is REUSED protocol-P1 evidence (2.05 A vs published AF3 1.25 A; predictor change, not candidate quality). Interface similarity IS stays unavailable (study iAlign implementation not accessible); CDR identity to H5 (0.0–6.5%) is comparator-only and not the study's database-wide novelty.

![run_004 results](figures/run004_results.png)

**run_004 chart.** Left: Boltz-2 ipTM per candidate (dashed line: 0.75 eligibility threshold; blue: hotspot recovery >=3; orange: parent control). Right: requested-epitope hotspot recovery (A37/A39/A41/A96/A98). Single-predictor evidence under the frozen split convention; not structural accuracy vs H5.
""")
with open(BM / 'comparison.md', 'a') as f:
    f.writelines(lines)
print('comparison.md appended; figure written')
