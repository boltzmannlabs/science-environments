#!/usr/bin/env python3
"""S06: assemble the pdl1_results/ bundle for run_004 WF-1.

Outputs: designed_sequences.fasta, metrics.json, shortlist.csv,
benchmark_comparison.csv, report.md (exact task-required names).
"""
import csv
import json
import hashlib
from pathlib import Path

ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task2_subagent')
OUT = ROOT / 'pdl1_results'
OUT.mkdir(exist_ok=True)

metrics = json.load(open(ROOT / 'execution/S05/metrics_raw.json'))
novelty = {r['candidate_id']: r for r in json.load(open(ROOT / 'execution/S05/novelty_vs_h5.json'))}
per_cdr = json.load(open(ROOT / 'execution/S05/per_cdr_plddt.json'))['per_cdr_plddt']
integrity = json.load(open(ROOT / 'execution/S03/integrity_report.json'))
ig = {c['candidate_id']: c for c in integrity['candidates']}
manifest = json.load(open(ROOT / 'execution/S02R3/out/extraction_manifest.json'))
seqs = {}
for line in (ROOT / 'execution/S02R3/out/designed_scfv.fasta').read_text().splitlines():
    if line.startswith('>'):
        cid = line[1:].split()[0]
        seqs[cid] = ''
    else:
        seqs[cid] += line.strip()

# --- designed_sequences.fasta (copy with boundary-annotated headers) ---
with open(OUT / 'designed_sequences.fasta', 'w') as f:
    for r in manifest['records']:
        cid = r['candidate_id']
        f.write(f">{cid} VH=1-120|linker=121-135 AGGGGSGGGGSGGGS|VL=136-242|"
                f"CDRs H1=26-33 H2=51-58 H3=97-109 (VH 1-120); L1=27-32 L2=50-55 L3=89-97 (VL 1-107)|run=run_004_wf1_diffab|parentfaithful\n")
        f.write(seqs[cid] + '\n')

# --- metrics.json ---
rows = [r for r in metrics['results'] if r.get('status') == 'ok' and r['name'] != 'parent_control']
parent = next(r for r in metrics['results'] if r['name'] == 'parent_control')
cand_rows = []
for r in rows:
    cid = r['name']
    nr = novelty.get(cid, {})
    cand_rows.append({
        'candidate_id': cid,
        'iptm': round(r['iptm'], 4),
        'complex_plddt': round(r['complex_plddt'], 4),
        'per_cdr_plddt': per_cdr.get(cid),
        'epitope_coverage_6': r['epitope_coverage_6'],
        'hotspots_recovered_5': r['hotspots_recovered_5'],
        'epitope_contacts': r['epitope_contacts'],
        'hbonds_AB': r['hbonds_AB'], 'hbonds_AC': r['hbonds_AC'],
        'clash_pairs_ge1A': r['clash_pairs_ge1A'], 'clash_max_overlap_A': r['clash_max_overlap_A'],
        'dsasa_B_A2': r.get('dsasa_B_A2'), 'dsasa_C_A2': r.get('dsasa_C_A2'),
        'mean_cdr_identity_to_h5_pct': nr.get('mean_cdr_identity_to_h5_pct'),
        'cdr_identity_to_h5_pct': nr.get('cdr_identity_to_h5_pct'),
        'liability_flags': ig.get(cid, {}).get('liability_flags'),
    })
cand_rows.sort(key=lambda x: -x['iptm'])
metrics_json = {
    'run': 'run_004_wf1_diffab_local',
    'task_id': 'task_002_pdl1_epitope_targeted_scfv_design',
    'generated_utc': metrics['generated_utc'],
    'design_provenance': {
        'parent_scFv': 'research/antigen_researcher/germinal_repo_main_pdbs_scfv.pdb sha256 cbdb24aac3fe9b15b738816421fa02b422d341fde5ccd6ffb12a763763516a93',
        'target': 'germinal pdl1.pdb chain A sha256 d7351a44... (115 aa = UNP Q9NZQ7 18-132; chain B seed binder EXCLUDED from generation)',
        'placed_pose': 'run_003 placed_complex_framework.pdb sha256 59caf0aa38ffa4acaed1c7eec16e911e3c120f5f8e078b3fbac81ff917a2f8d3 (5X8M durvalumab pose donor; h5_coordinates_used=false)',
        'generation': 'DiffAb codesign_multicdrs local (checkpoint codesign_multicdrs.pt), all six CDRs, 16 samples, seed 20261123, batch 8, cuda; raw outputs execution/S01R3',
        'assembly': 'parent-faithful: all positions outside frozen CDR windows restored to authoritative parent (35 restorations: K107 x16, VL33 x16, VL56 x3; lineage in execution/S02R3/out/extraction_manifest.json)',
        'evaluation': 'Boltz-2 2.2.1 local, matched single-sequence (msa empty), split A/B/C, seed 37, recycling 3, sampling 200, full PAE/PDE; execution/S04R',
    },
    'frozen_definitions': {
        'cdr_map': 'H1 26-33, H2 51-58, H3 97-109, L1 27-32, L2 50-55, L3 89-97 (chain-local 1-based; EV-003 pinned; Germinal window L2 spans 6 aa incl FR3 53-55 vs IMGT 3 aa - declared)',
        'epitope': 'hotspots A37/A39/A41/A96/A98 + constraint A40 (Germinal numbering; UNP +17 offset)',
        'scfv_declaration': 'VH(120)-AGGGGSGGGGSGGGS(15)-VL(107), vh_first, 242 aa; CDR lengths [8,8,13,6,6,9]',
    },
    'candidates': cand_rows,
    'controls': {
        'parent_control_declared_negative': {
            'iptm': round(parent['iptm'], 4), 'complex_plddt': round(parent['complex_plddt'], 4),
            'epitope_coverage_6': parent['epitope_coverage_6'],
            'note': 'unedited study parent in the same split convention; contacts only A41/A96/A98 via VH (B) and misses A37/A39/A40; not an engagement-positive reference'},
        'h5_reconstruction_reused': {
            'protocol': 'shared_metric_tools protocol P1 (REUSED, not re-executed)',
            'global_ca_rmsd_vs_35TL_A': 2.05,
            'source': '/home/boltzmann10/shared_metric_tools/results/task002_h5_rmsd.json sha256 29361f5cd0e72bacf849e930fc1f00d1ae4e94569f0fd0d805c9bccd029cec9f'},
    },
    'non_comparability_flags': [
        'ipTM here is Boltz-2-predicted interface confidence under a fixed split convention; not comparable across predictor families without labelling (BA-05)',
        'H5 reconstruction RMSD benchmarks H5 ONLY; candidate ipTM is a different endpoint and must not be presented as structural accuracy (BA-03)',
        'IS (interface similarity) unavailable: study implementation (iAlign over Foldseek-Multimer) not MAIN-accessible; rows carried as unavailable (ET-06/TS2-02)',
        'CDR identity comparator scope is H5 variable domains only (positional identity over frozen windows); not the study database-wide novelty (~40%)',
    ],
}
json.dump(metrics_json, open(OUT / 'metrics.json', 'w'), indent=1)

# --- shortlist.csv ---
elig = []
for c in cand_rows:
    reasons = []
    if c['iptm'] < 0.75: reasons.append('iptm<0.75')
    if c['hotspots_recovered_5'] < 3: reasons.append('hotspots<3/5')
    if c['clash_max_overlap_A'] >= 1.5: reasons.append('clash>=1.5A')
    elig.append({**c, 'eligible': not reasons, 'exclusion_reasons': ';'.join(reasons)})
with open(OUT / 'shortlist.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate_id', 'iptm', 'complex_plddt', 'epitope_coverage_6', 'hotspots_recovered_5',
                'hbonds_AB', 'hbonds_AC', 'clash_max_overlap_A', 'mean_cdr_identity_to_h5_pct', 'eligible', 'exclusion_reasons'])
    for c in sorted(elig, key=lambda x: -x['iptm']):
        w.writerow([c['candidate_id'], c['iptm'], c['complex_plddt'], c['epitope_coverage_6'],
                    c['hotspots_recovered_5'], c['hbonds_AB'], c['hbonds_AC'], c['clash_max_overlap_A'],
                    c['mean_cdr_identity_to_h5_pct'], c['eligible'], c['exclusion_reasons']])

# --- benchmark_comparison.csv ---
with open(OUT / 'benchmark_comparison.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['metric', 'published_value', 'executed_value', 'class', 'comparison_scope'])
    w.writerow(['H5 predicted-vs-experimental global Ca RMSD (A)', '1.25', '2.05 (reused protocol P1 Boltz2 reconstruction; NOT regenerated this run)',
                'source_reported vs saved-local-reuse', 'H5 reconstruction only; different predictor (published AF3 vs saved Boltz2); not ground truth for new candidates'])
    w.writerow(['PD-L1 scFv designs passing computational filters (campaign yield)', '470', '16 generated, 16 passed E1 integrity, 4 eligible under the frozen local screen (13 pass the clash criterion alone)',
                'campaign_count', 'not an affinity or per-candidate quality metric; different campaign scale and filter definitions'])
    w.writerow(['CDR identity to known sequences (%)', '~40; <52', '0.0-6.5 mean per-candidate CDR identity vs H5 comparator only',
                'different_scope', 'study value is database-wide novelty across PD-L1/IL3 context; executed value is positional identity vs H5 alone - NOT comparable'])
    w.writerow(['Interface similarity IS', '<= 0.2', 'unavailable',
                'unavailable', 'ET-06: study implementation (iAlign over Foldseek-Multimer) not MAIN-accessible; ipsae measures a different quantity on a different scale and was not substituted'])
    w.writerow(['Best candidate ipTM (this run)', 'n/a', f"{cand_rows[0]['iptm']} ({cand_rows[0]['candidate_id']})",
                'executed_only', 'Boltz-2 2.2.1 matched single-sequence split convention; predictor-specific'])

# --- report.md ---
n_elig = sum(1 for c in elig if c['eligible'])
top = cand_rows[0]
best_hot = max(cand_rows, key=lambda c: (c['hotspots_recovered_5'], c['iptm']))
report = f"""# PD-L1 epitope-targeted scFv design - run_004 WF-1 (DiffAb backbone+sequence codesign, local evaluation)

## Design provenance

Parent framework: the study's starting scFv (Germinal repo pdbs/scfv.pdb, trastuzumab-derived VH(120)-AGGGGSGGGGSGGGS-VL(107), sha cbdb24aa...), verified byte-identical to the live repo. Target: PD-L1 V-like domain (pdl1.pdb chain A, 115 aa = UniProt Q9NZQ7 18-132; the chain-B VHH-like seed binder was EXCLUDED from generation). Pose anchor: the run_003 placed complex (5X8M durvalumab pose donor; antigen CA RMSD 0.559, framework RMSD 0.401; h5_coordinates_used=false). H5 experimental coordinates (35TL/EMD-77181) were used as evaluation evidence ONLY.

Generation: DiffAb codesign_multicdrs (local; all six CDRs jointly resampled in structure and sequence, conditioned on the placed antibody-antigen complex; 16 samples, seed 20261123). Hosted agcdr_diff+AntiBMPNN route was blocked by an unobtainable platform-upload approval and the declared same-operation local alternative was executed instead.

Assembly is parent-faithful: DiffAb's Chothia convention edits VL positions 33/56 (outside the frozen study windows L1 27-32, L2 50-55) and trims terminal K107; all protected positions were restored to the authoritative parent with per-candidate lineage (execution/S02R3/out/extraction_manifest.json). The first assembly attempt (0/16 integrity) is retained as execution/S03/integrity_report_v1_FAILED.json.

## Results (Boltz-2 2.2.1, matched single-sequence, split A/B/C, seed 37)

16/16 candidates passed the E1 integrity gate (0 framework edits outside declared windows; linker byte-exact; CDR lengths [8,8,13,6,6,9]). Evaluation completed on all 16 + parent control.

- Best interface confidence: {top['candidate_id']} ipTM {top['iptm']}, complex pLDDT {top['complex_plddt']}.
- Best hotspot recovery: {best_hot['candidate_id']} ({best_hot['hotspots_recovered_5']}/5 hotspots, ipTM {best_hot['iptm']}); {sum(1 for c in cand_rows if c['hotspots_recovered_5']>=5)}/16 candidates recover all five requested hotspots (A37/A39/A41/A96/A98).
- Epitope coverage (6-residue set incl. constraint A40): range {min(c['epitope_coverage_6'] for c in cand_rows)}-{max(c['epitope_coverage_6'] for c in cand_rows)}.
- Clashes (vdW overlap >=1.0 A, inter-chain): all candidates <= 8 pairs, max overlap <= 1.7 A.
- CDR identity to H5 (comparator-only scope): 0.0-6.5% mean per candidate.
- {n_elig}/16 eligible under the frozen local screen (ipTM>=0.75, hotspots>=3/5, clash<1.5 A).

Parent control (declared negative): the unedited parent shows ipTM {round(parent['iptm'],4)} with contacts only at A41/A96/A98 via VH and no A37/A39/A40 engagement - i.e. the parent framework alone does not engage the requested epitope in this convention; designed candidates improve both confidence and requested-epitope coverage over this control (e.g. {top['candidate_id']} ipTM +{top['iptm']-parent['iptm']:.3f} with {top['hotspots_recovered_5']}/5 hotspots; full 5/5 hotspot recovery is achieved by t002r4_diffab_00 at ipTM {next(c['iptm'] for c in cand_rows if c['candidate_id']=='t002r4_diffab_00')}).

## H5 comparison (separate endpoint)

H5 structural reconstruction is REUSED evidence (protocol P1, saved Boltz-2 result 2.05 A vs 35TL; published AF3 value 1.25 A applies to H5 reconstruction only). It was not regenerated and is not treated as ground truth for the new candidates. The +0.80 A difference reflects predictor change (AF3 vs Boltz-2), not candidate quality.

## Novelty and liabilities

Interface similarity IS: UNAVAILABLE - the study implementation (iAlign over Foldseek-Multimer PDB matches) is not MAIN-accessible; reported as explicit unavailable rows (benchmark_comparison.csv), no substitution. CDR identity is reported against the H5 comparator only and is NOT the study's database-wide novelty (~40%); the values are not comparable. Liability scan (reporting-only, frozen ET-07 rules): 9 Asp-isomerization motifs, 4 N-glyco sequons, 13 Met/Trp oxidation candidates across the 16 candidates' CDRs (per-candidate detail in metrics.json).

## Evaluation scope and limitations

All structural evidence is computational single-predictor (Boltz-2 2.2.1) under a frozen split-entity convention with empty MSA; no affinity, no experimental validation, no cross-predictor confirmation was run this pass (ET-09 optional Protenix cross-check not executed; the prior campaign's recorded Boltz2-vs-Protenix discordance warning stands). Candidate ipTM values are predictor-specific and must not be read as structural accuracy vs H5. Raw generation and prediction artifacts with full logs are retained under execution/S01R3 and execution/S04R (predictions.tar.gz).
"""
open(OUT / 'report.md', 'w').write(report)
print('bundle written:', sorted(p.name for p in OUT.iterdir()))
print('eligible:', n_elig, '/16')
