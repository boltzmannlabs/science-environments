import pandas as pd, numpy as np

def load(acc):
    return pd.read_csv(f'results/{acc}_all_metabolites.csv')

urine = load('urine'); serum = load('serum')

# format helper: formula column
def fmt(df):
    df = df.copy()
    df['chemical_formula'] = df['chemical_formula'].fillna('') if 'chemical_formula' in df.columns else ''
    df = df.rename(columns={'chemical_formula':'formula'}) if 'formula' not in df.columns else df
    # standard names
    cols = {'chemical_formula':'formula'}
    if 'formula' not in df.columns and 'chemical_formula' in df.columns:
        df = df.rename(columns={'chemical_formula':'formula'})
    df = df.rename(columns={'metabolite':'metabolite','database_identifier':'database_identifier','mz':'mz',
                            'log2_fold_change':'log2_fold_change','p_value':'p_value','fdr':'fdr','direction':'direction'})
    return df

for df, prefix in [(urine,'urine'), (serum,'serum')]:
    d = df.copy()
    d = d[['metabolite','database_identifier','formula' if 'formula' in d.columns else 'chemical_formula','mz',
           'log2_fold_change','p_value','fdr','direction']] if False else d
    # simpler: build explicitly
    d = pd.DataFrame({
        'metabolite': df['metabolite'],
        'database_identifier': df['database_identifier'].fillna(''),
        'formula': '',
        'mz': df['mz'],
        'log2_fold_change': df['log2_fold_change'],
        'p_value': df['p_value'],
        'fdr': df['fdr'],
        'direction': df['direction'],
    })
    d.to_csv(f'results/{prefix}_all_metabolites.csv', index=False)
    sig = d[d['fdr'] < 0.05].copy()
    sig.to_csv(f'results/{prefix}_differential_metabolites.csv', index=False)
    print(prefix, 'all:', len(d), 'sig:', len(sig))

# comparison
ur = pd.read_csv('results/urine_differential_metabolites.csv')
sr = pd.read_csv('results/serum_differential_metabolites.csv')
u_map = dict(zip(ur['metabolite'], ur['direction']))
s_map = dict(zip(sr['metabolite'], sr['direction']))
all_names = set(u_map) | set(s_map)
rows = []
for nm in sorted(all_names):
    ud, sd = u_map.get(nm), s_map.get(nm)
    found_in = 'both' if (ud and sd) else ('urine_only' if ud else 'serum_only')
    rows.append({'metabolite': nm,
                 'urine_direction': ud if ud else '',
                 'serum_direction': sd if sd else '',
                 'found_in': found_in})
comp = pd.DataFrame(rows)
comp.to_csv('results/biofluid_comparison.csv', index=False)
print(comp['found_in'].value_counts())
print(comp.head(10).to_string())
