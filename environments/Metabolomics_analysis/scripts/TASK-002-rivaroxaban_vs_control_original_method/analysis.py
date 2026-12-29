"""Reproduce MTBLS15531 NC vs R from the actual locally supplied file contents.
Run: python analysis.py prep; Rscript fit_ropls.R; python analysis.py finish
"""
import os
import sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import ttest_ind
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent
SCRATCH = Path(os.environ.get("METAB_SCRATCH_DIR", "scratch"))
OUT = ROOT / 'results'
CONTROL = ['NC1', 'NC2', 'NC3', 'NC4']
TREATED = ['R01', 'R02', 'R03', 'R04']
ALL_IDS = ['QC01', 'QC02', 'QC03', 'QC04'] + CONTROL + TREATED + ['RB1','RB2','RB3','RB4'] + [f'ABX-R{i}' for i in range(1,5)] + [f'ABX-RB{i}' for i in range(1,5)]
# Actual contents differ from filenames in supplied snapshot; identify by header, not prefix.
MODE_PATHS = [('positive', ROOT / 'i_Investigation.txt'), ('negative', ROOT / 'a_MTBLS15531_LC-MS_negative_reverse-phase.txt')]
ASSAY_PATH = ROOT / 's_MTBLS15531.txt'
NEG_ASSAY_PATH = ROOT / 'm_MTBLS15531_LC-MS_positive_reverse-phase_v2_maf.tsv'
META_PATH = ROOT / 'a_MTBLS15531_LC-MS_positive_reverse-phase.txt'
FIELDS = ['metabolite','database_identifier','formula','mz','log2_fold_change','p_value','fdr','vip','direction']

def read_data():
    a = pd.read_csv(ASSAY_PATH, sep='\t', dtype=str, keep_default_na=False)
    b = pd.read_csv(NEG_ASSAY_PATH, sep='\t', dtype=str, keep_default_na=False)
    for sheet, mode in [(a,'positive'),(b,'negative')]:
        assert set(sheet['Sample Name']) == set(ALL_IDS) and not sheet['Sample Name'].duplicated().any()
        assert (sheet['Sample Name'] == sheet['MS Assay Name']).all()
        assert set(sheet['Parameter Value[Scan polarity]']) == {mode}
    assert a['Sample Name'].tolist() == b['Sample Name'].tolist()
    protocol = META_PATH.read_text()
    assert 'sum normalization' in protocol and 'log10-transformed' in protocol
    frames=[]; blocks=[]
    for mode, file in MODE_PATHS:
        m = pd.read_csv(file, sep='\t', dtype=str, keep_default_na=False)
        assert m.columns.tolist()[21:] == ALL_IDS, f'Unmapped columns in {file}'
        assert (m['database_identifier'] != '').all() and (m['metabolite_identification'] != '').all()
        x = m[CONTROL+TREATED].apply(pd.to_numeric, errors='raise').to_numpy(dtype=float)
        assert np.isfinite(x).all() and (x > 0).all(), 'Unexpected input values'
        assert np.all(x.std(axis=1) > 0), 'Zero-variance feature'
        # MAF stores the pre-normalized, log10-transformed intensities (protocol).
        # Back-transform for arithmetic group means, but fit tests/model on log10 values.
        a0, a1 = np.power(10.0, x[:,:4]).mean(axis=1), np.power(10.0,x[:,4:]).mean(axis=1)
        t, p = ttest_ind(x[:,4:], x[:,:4], axis=1, equal_var=True, alternative='two-sided')
        info = pd.DataFrame({'mode':mode,'row_number':np.arange(1,len(m)+1),
            'metabolite':m['metabolite_identification'],
            'database_identifier':m['database_identifier'],
            'formula':m['chemical_formula'], 'mz':m['mass_to_charge'],
            'log2_fold_change':np.log2(a1/a0), 'p_value':p})
        frames.append(info)
        blocks.append(x)
    return pd.concat(frames,ignore_index=True), np.vstack(blocks)

def prep():
    OUT.mkdir(exist_ok=True)
    SCRATCH.mkdir(parents=True,exist_ok=True)
    info, x = read_data()
    # Combined modes, identical 8 biological samples; unique positional names for R model.
    model = pd.DataFrame(x.T, columns=[f'feature_{i+1}' for i in range(len(info))])
    model.insert(0,'sample',CONTROL+TREATED)
    model.to_csv(SCRATCH/'metab_01b_ropls_input.tsv',sep='\t',index=False)
    info.to_csv(SCRATCH/'metab_01b_univariate.csv',index=False)
    print('Prepared',len(info),'features',info.groupby('mode').size().to_dict(), 'samples',model['sample'].tolist())

def finish():
    info, _ = read_data()
    r_stats = pd.read_csv(SCRATCH/'metab_01b_model_stats.csv')
    vip = pd.read_csv(SCRATCH/'metab_01b_vip.csv')
    assert len(vip) == len(info) and vip['feature'].tolist() == [f'feature_{i+1}' for i in range(len(info))]
    assert (r_stats['model_type'] == 'OPLS-DA').all()
    info['vip'] = vip['vip'].to_numpy()
    assert np.isfinite(info['vip']).all()
    info['fdr'] = multipletests(info['p_value'],method='fdr_bh')[1]
    info['direction'] = np.where(info['log2_fold_change']>0,'up','down')
    sig=info[(info['vip']>1)&(info['p_value']<0.05)].copy().sort_values(['p_value','vip'],ascending=[True,False])
    all_out=info.sort_values(['p_value','vip'],ascending=[True,False])
    all_out[FIELDS].to_csv(OUT/'all_metabolites.csv',index=False)
    sig[FIELDS].to_csv(OUT/'differential_metabolites.csv',index=False)
    stats=r_stats.iloc[0]
    top='\n'.join(f'{i+1}. {row.metabolite} ({row.database_identifier}; {row["mode"]}, m/z {row.mz}) — {row.direction}, log2FC {row.log2_fold_change:+.2f}, p={row.p_value:.3g}, VIP={row.vip:.2f}' for i, (_,row) in enumerate(sig.head(10).iterrows()))
    grps = 'NC1–NC4=PBS control; R01–R04=rivaroxaban; RB1–RB4=rivaroxaban+LCB; ABX-R1–ABX-R4=antibiotics+rivaroxaban; ABX-RB1–ABX-RB4=antibiotics+rivaroxaban+LCB; QC01–QC04=pooled QC.'
    report=f'''# Rivaroxaban vs PBS control, MTBLS15531

Samples: NC1–NC4 ({len(CONTROL)} controls) versus R01–R04 ({len(TREATED)} treated); no other groups/QC in tests or model. Both ion modes jointly modeled. {len(info)} features tested (positive {sum(info['mode']=='positive')}; negative {sum(info['mode']=='negative')}); {len(sig)} significant (up {sum(sig.direction=='up')}; down {sum(sig.direction=='down')}).

Mapping: every 24 abundance column in each MAF maps by exact column name = Sample Name = MS Assay Name in the corresponding supplied assay-like table. {grps} Sample-to-group labels are inferred from the study description/sample-collection protocol, not an available Factor Value column.

Methods/assumptions: the investigation-like text (locally named `a_MTBLS15531_LC-MS_positive_reverse-phase.txt`, study protocol line 110) explicitly says sum-normalized peak intensities followed by log10 transformation after 80%-presence, minimum-value imputation, and QC RSD ≤30% filtering. We treat both supplied MAF matrices as already processed on that log10 scale: do not normalize/log twice; no extra filtering or imputation (no missing values). Two-sided unpaired equal-variance Student t-tests on log10 data; BH FDR across both modes is reported but not used for calling. FC=log2(mean(10^log10-intensity)_R / mean(10^log10-intensity)_NC). Joint 1-predictive/1-orthogonal-component OPLS-DA (ropls {stats['ropls_version']}; Pareto scaling), 7-fold CV, 200 label permutations, seed 15531; significance requires VIP>1 and nominal p<0.05.

Model: R2Y={stats['R2Y']:.4f}; Q2={stats['Q2']:.4f}; permutation p(R2Y)={stats['pR2Y']:.4f}, p(Q2)={stats['pQ2']:.4f}. These are exploratory with only four mice/group; VIP and t-tests use the same samples, not independent confirmation.

Top {min(10,len(sig))} significant features (sorted nominal p):
{top or 'None.'}

Problems/limitations: snapshot filenames do not reflect contents: `i_Investigation.txt` is the positive MAF, `a_*negative*.txt` is the negative MAF, `a_*positive*.txt` contains investigation/protocol text, `s_*.txt` is the positive-mode assay and `m_*.tsv` is the negative-mode assay. A true ISA sample sheet with Factor Value[Treatment] is absent. MAF intensities are processed rather than raw, preventing independent verification of normalization and QC filters. The requested ropls 1.6.2 was unavailable; nearest installable here is {stats['ropls_version']}. One orthogonal component was prespecified because automatic component selection is unstable with n=8; small n and correlated/adduct features limit inference. Source annotations are putative; distinct ion-mode features are not deduplicated.
'''
    (OUT/'report.md').write_text(report)
    print('MODEL',r_stats.to_string(index=False)); print('SIGNIFICANT',len(sig),'UP',sum(sig.direction=='up'),'DOWN',sum(sig.direction=='down')); print('TOP',sig.head(10)[['metabolite','mode','p_value','vip','direction']].to_string(index=False));print('RESULTS',OUT)

if __name__=='__main__':
    {'prep':prep, 'finish':finish}[sys.argv[1]]()
