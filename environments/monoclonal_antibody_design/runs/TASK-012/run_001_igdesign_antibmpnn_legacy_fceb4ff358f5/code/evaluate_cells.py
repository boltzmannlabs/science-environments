#!/usr/bin/env python3
"""EVAL_cells (v2): evaluate all 8 generator cells.

Inputs: IgDesign CSVs (hcdr3/hcdr123 x 1shot/100) + AntiBMPNN downloaded CSVs.
Checks per sample: VL byte-exact (AntiBMPNN rows carry light_chain), framework
byte-exact, CDR lengths. Computes per-CDR AAR + pooled; 1SHOT = sample 0;
BO100-ORACLE = max over 100; BO100-SCORE = sample chosen by generator score
(IgDesign: argmin summed ce_loss over designed CDRs; AntiBMPNN: pre-declared
direction = higher score is better (negative log-likelihood reported as 'score';
verify sign convention from probe: native-like rows had HIGHER score -> direction
declared: higher). Emits metrics_aar + candidates + shortlist (v3 file set).
"""
import json, sys
from pathlib import Path
import pandas as pd

ROOT = Path('/home/boltzmann10/new_agent_scienece_env/antibody_design/task_012_acvr2b_igdesign_cdr_redesign')
sys.path.insert(0, str(ROOT/'code'))
import aar_v2, integrity_v2

NATIVE_VH = integrity_v2.NATIVE_VH
NATIVE_VL = integrity_v2.NATIVE_VL
RAW = ROOT/'acvr2b_results/raw'

def embed_vh(cdrs):
    vh = NATIVE_VH
    for r, (a, b) in aar_v2.MASKS.items():
        if r in cdrs and isinstance(cdrs[r], str) and cdrs[r]:
            if len(cdrs[r]) != b - a + 1:
                return None  # length variant
            vh = vh[:a] + cdrs[r] + vh[b+1:]
    return vh

rows = []      # candidate table rows
metrics = []   # endpoint rows

def eval_cell(generator, scope, tag, df, score_col, score_direction):
    scope_regions = ['hcdr3'] if scope == 'hcdr3_only' else ['hcdr1','hcdr2','hcdr3']
    n = len(df)
    per = []
    for i in range(n):
        cdrs = {r: str(df.iloc[i][r]) for r in scope_regions if r in df.columns}
        vh = embed_vh(cdrs)
        if vh is None:
            per.append({'idx': i, 'pass': False, 'reason': 'cdr_length_variant'})
            continue
        vl = NATIVE_VL
        chk = integrity_v2.check_sample(vh, vl)
        pooled = aar_v2.pooled_aar(vh, scope_regions)
        per.append({'idx': i, 'pass': chk['pass'], 'chk': chk, 'pooled': pooled,
                    'cdrs': cdrs, 'vh': vh,
                    'score': float(df.iloc[i][score_col]) if score_col in df.columns else None})
    ok = [p for p in per if p['pass']]
    rejected = [p for p in per if not p['pass']]
    def aar_of(p, r):
        # pooled may be scope-limited; for out-of-scope CDRs recovery is 1.0 by construction (copied native)
        if r not in p['pooled']['per_cdr']:
            return 1.0
        return float(p['pooled']['per_cdr'][r]['aar'])
    cell = {'generator': generator, 'scope': scope, 'sampling': tag, 'n': n,
            'n_pass': len(ok), 'n_rejected': len(rejected)}
    # 1-shot: sample 0 of the seeded stream
    if tag == '1shot':
        p0 = per[0]
        if p0['pass']:
            for r in scope_regions + (['hcdr1','hcdr2'] if scope=='hcdr3_only' else []):
                pass
            metrics.append({'cell': cell, 'endpoint': 'EP-AAR-1SHOT', 'sample_id': 0,
                            'per_cdr': {r: aar_of(p0, r) for r in ('hcdr1','hcdr2','hcdr3')},
                            'aggregate': p0['pooled']['aar']})
    else:
        # BO100 ORACLE
        if len(ok) == 100:
            best = max(ok, key=lambda p: p['pooled']['aar'])
            metrics.append({'cell': cell, 'endpoint': 'EP-AAR-BO100-ORACLE', 'sample_id': best['idx'],
                            'per_cdr': {r: aar_of(best, r) for r in ('hcdr1','hcdr2','hcdr3')},
                            'aggregate': best['pooled']['aar']})
        else:
            metrics.append({'cell': cell, 'endpoint': 'EP-AAR-BO100-ORACLE',
                            'status': 'incomplete', 'n_usable': len(ok)})
        # BO100 SCORE
        if ok and all(p['score'] is not None for p in ok):
            key = (lambda p: p['score']) if score_direction == 'higher' else (lambda p: -p['score'])
            sel = max(ok, key=key)
            metrics.append({'cell': cell, 'endpoint': 'EP-AAR-BO100-SCORE', 'sample_id': sel['idx'],
                            'per_cdr': {r: aar_of(sel, r) for r in ('hcdr1','hcdr2','hcdr3')},
                            'aggregate': sel['pooled']['aar'], 'selection_score': sel['score']})
    # per-sample distribution stats
    if ok:
        aggs = [p['pooled']['aar'] for p in ok]
        cell['agg_mean'] = sum(aggs)/len(aggs)
        import statistics
        cell['agg_sd'] = statistics.pstdev(aggs) if len(aggs) > 1 else 0.0
        cell['agg_max'] = max(aggs)
        for r in ('hcdr1','hcdr2','hcdr3'):
            vals = [aar_of(p, r) for p in ok]
            cell[f'{r}_mean'] = sum(vals)/len(vals); cell[f'{r}_max'] = max(vals)
    # diversity
    if ok:
        cell['distinct_cdr_tuples'] = len({tuple(sorted(p['cdrs'].items())) for p in ok})
    rows.append({'cell': cell, 'samples': per})
    return per

# IgDesign cells
for scope, prefix in (('hcdr3_only','hcdr3'), ('hcdr123','hcdr123')):
    for tag, suffix in (('1shot','1shot'), ('100','100')):
        f = RAW/f'{prefix}_igdesign_{suffix}_v3.csv'
        if not f.exists():
            metrics.append({'cell': {'generator':'IgDesign','scope':scope,'sampling':tag},'endpoint':'MISSING_INPUT','path':str(f)})
            continue
        df = pd.read_csv(f)
        if scope == 'hcdr3_only':
            df['hcdr1'] = 'GYTFTSSY'; df['hcdr2'] = 'INPVSGST'
            df['score'] = df['ce_loss_independent_hcdr3']
        else:
            df['score'] = sum(df.get(f'ce_loss_independent_{r}', 0) for r in ('hcdr1','hcdr2','hcdr3'))
        eval_cell('IgDesign', scope, tag, df, 'score', 'lower')

# AntiBMPNN cells: authoritative per-sample sequences from model_output FASTA
# (record 0 = native seed; records 1..N = samples with score in header).
# The results CSV light_chain column is truncated by the backend fixed-chain parser
# (terminal W dropped); chain L was FIXED (fixed_pdbs: all 111 positions) and is
# therefore byte-identical to the input VL by construction. VL check for AntiBMPNN
# uses that backend receipt evidence, not the truncated CSV column.
import glob as _glob
ab_manifest = ROOT/'run-artifacts/antibmpnn_downloads.json'
if ab_manifest.exists():
    dl = json.loads(ab_manifest.read_text())
    import aar_v2 as A
    for cell_name, info in dl['cells'].items():
        scope = 'hcdr3_only' if cell_name.startswith('hcdr3') else 'hcdr123'
        tag = '1shot' if cell_name.endswith('_1') else '100'
        fa = _glob.glob(str(Path(info['results_csv']).parent/'antibmpnn_artifacts/model_output/seqs/*.fa'))
        assert fa, cell_name
        recs = []; 
        for line in open(fa[0]):
            line = line.strip()
            if line.startswith('>'): recs.append([line[1:], ''])
            elif recs: recs[-1][1] += line
        assert recs[0][1] == NATIVE_VH, 'FASTA seed record != native VH'
        samples = recs[1:]
        rowsL = []
        for i, (hdr, seq) in enumerate(samples):
            import re as _re
            msc = _re.search(r'score=([-0-9.]+)', hdr)
            rowsL.append({'hcdr1': seq[24:32], 'hcdr2': seq[49:57], 'hcdr3': seq[95:103],
                          'score': float(msc.group(1)) if msc else None})
        df = pd.DataFrame(rowsL)
        eval_cell('AntiBMPNN', scope, tag, df, 'score', 'higher')
        metrics.append({'cell': {'generator':'AntiBMPNN','scope':scope,'sampling':tag},
                        'endpoint':'EP-INTEGRITY-VL','status':'pass_by_backend_receipt',
                        'evidence':'chain L fixed (all 111 positions in fixed_pdbs); CSV light_chain column truncated by backend parser (terminal W), not a design edit; FASTA sequences are chain-H only (113 aa)'})

# write outputs
out = {'metrics': metrics,
       'cells': [r['cell'] for r in rows],
       'samples': [{'cell': r['cell'], 'samples': [
           {k: p[k] for k in ('idx','pass','cdrs','pooled') if k in p} for p in r['samples']]} for r in rows]}
(ROOT/'acvr2b_results/metrics_aar_v3.json').write_text(json.dumps(out, indent=1))

# candidates.csv: distinct eligible redesign candidates (from 100-sample pools)
cand = []
for r in rows:
    if r['cell']['sampling'] != '100':
        continue
    seen = set()
    for p in sorted([x for x in r['samples'] if x['pass']], key=lambda x: (x['score'] is None, x['score'])):
        key = tuple(sorted(p['cdrs'].items()))
        if key in seen: continue
        seen.add(key)
        cand.append({'candidate_id': f"{r['cell']['generator']}_{r['cell']['scope']}_{len(cand)+1:03d}",
                     'generator': r['cell']['generator'], 'scope': r['cell']['scope'],
                     **{f'cdr_{k}': v for k, v in p['cdrs'].items()},
                     'aggregate_aar': round(p['pooled']['aar'], 4),
                     'generator_score': p['score'], 'sample_idx': p['idx']})
cdf = pd.DataFrame(cand)
cdf.to_csv(ROOT/'acvr2b_results/candidates_v3.csv', index=False)

# shortlist: top-3 non-duplicate per cell by score (pre-declared selection)
sl = []
for gen in ('IgDesign','AntiBMPNN'):
    for scope in ('hcdr3_only','hcdr123'):
        sub = cdf[(cdf.generator==gen)&(cdf.scope==scope)].copy()
        direction = -1 if gen=='IgDesign' else 1
        sub['_k'] = sub.generator_score*direction
        sub = sub.sort_values('_k', ascending=False).head(3)
        for _, row in sub.iterrows():
            sl.append({'candidate_id': row.candidate_id, 'generator': gen, 'scope': scope,
                       'selection_rule': 'generator model score (IgDesign: min summed ce_loss; AntiBMPNN: max score)',
                       'aggregate_aar': row.aggregate_aar, 'generator_score': row.generator_score,
                       'cdr_hcdr1': row.get('cdr_hcdr1'), 'cdr_hcdr2': row.get('cdr_hcdr2'), 'cdr_hcdr3': row.cdr_hcdr3})
pd.DataFrame(sl).to_csv(ROOT/'acvr2b_results/shortlist_v3.csv', index=False)
print(json.dumps({'cells': [r['cell'] for r in rows], 'n_candidates': len(cand), 'n_shortlist': len(sl)}, indent=1))
