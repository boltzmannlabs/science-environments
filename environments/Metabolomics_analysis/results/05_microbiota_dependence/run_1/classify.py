import os
import pandas as pd, numpy as np

BASE = os.environ.get("METAB_WORKDIR", "meta_5")
res = pd.read_csv(BASE + '/results/all_results.tsv', sep='\t')

res['significant'] = (res.vip > 1) & (res.p_value < 0.05)

# Feature key: unique per row. Use metabolite_identification + ion_mode to disambiguate
res['feature_id'] = res.ion_mode + '|' + res.database_identifier + '|' + res.metabolite_identification.astype(str)

# build dicts
dictA = res[res.comparison=='A'].set_index('feature_id')
dictB = res[res.comparison=='B'].set_index('feature_id')

rows = []
for fid in dictA.index:
    a = dictA.loc[fid]
    b = dictB.loc[fid] if fid in dictB.index else None
    sig_a = bool(a['significant'])
    sig_b = bool(b['significant']) if b is not None else False
    if not (sig_a or sig_b):
        continue
    dir_a = a['direction']
    dir_b = b['direction'] if b is not None else None
    if sig_a and not sig_b:
        cat = 'microbiota_dependent'
    elif sig_a and sig_b and dir_a == dir_b:
        cat = 'shared'
    elif sig_a and sig_b and dir_a != dir_b:
        cat = 'discordant'
    elif sig_b and not sig_a:
        cat = 'antibiotic_only'
    else:
        cat = 'unknown'
    rows.append({
        'ion_mode': a.ion_mode,
        'metabolite': a.metabolite_identification,
        'database_identifier': a.database_identifier,
        'direction_A': dir_a if sig_a else 'NS',
        'direction_B': (dir_b if sig_b else 'NS') if b is not None else 'NS',
        'category': cat,
        'log2_FC_A': a.log2_fold_change,
        'log2_FC_B': b.log2_fold_change if b is not None else np.nan,
        'p_A': a.p_value,
        'p_B': b.p_value if b is not None else np.nan,
        'vip_A': a.vip,
        'vip_B': b.vip if b is not None else np.nan,
        'sig_A': sig_a,
        'sig_B': sig_b,
    })

cls = pd.DataFrame(rows)
print('classification rows:', len(cls))
print(cls['category'].value_counts())
print()
print('category x ion_mode:')
print(pd.crosstab(cls.category, cls.ion_mode))

# Comparison CSVs - significant features per comparison
def comp_csv(comp):
    sub = res[(res.comparison == comp) & (res.significant)].copy()
    sub = sub[['metabolite_identification','database_identifier','log2_fold_change','p_value','vip','direction']].rename(columns={'metabolite_identification':'metabolite'})
    # sort by p_value
    sub = sub.sort_values('p_value')
    sub.to_csv(BASE + f'/outputs/comparison_{comp}.csv', index=False)
    print(f'comparison_{comp}.csv rows:', len(sub))

comp_csv('A')
comp_csv('B')

cls.to_csv(BASE + '/outputs/classification.csv', index=False)
print('classification.csv rows:', len(cls))

print()
print('Significant features A (both modes):', (res[res.comparison=='A'].significant).sum())
print('Significant features B (both modes):', (res[res.comparison=='B'].significant).sum())
print('Union significant:', cls.shape[0])
