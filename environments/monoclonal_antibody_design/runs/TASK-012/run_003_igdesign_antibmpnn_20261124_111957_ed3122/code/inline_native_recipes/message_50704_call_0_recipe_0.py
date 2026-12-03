import pandas as pd
NATIVE_VH="VQLVQSGAEVKKPGASVKVSCKASGYTFTSSYINWVRQAPGQGLEWMGTINPVSGSTSYAQKFQGRVTMTRDTSISTAYMELSRLRSDDTAVYYCARGGWFDYWGQGTLVTVS"
NATIVE_VL="SALTQPASVSGSPGQSITISCTGTSSDVGSYNYVNWYQQHPGKAPKLMIYGVSKRPSGVSNRFSGSKSGNTASLTISGLQAEDEADYYCGTFAGGSYYGVFGGGTKLTVLW"
for cell in ('hcdr3_100','hcdr123_100'):
    df=pd.read_csv(f'acvr2b_results/raw/antibmpnn_{cell}/antibmpnn_results.csv')
    m=pd.read_csv(f'acvr2b_results/raw/antibmpnn_{cell}/antibmpnn_generation_metrics.csv')
    uniq_vh=df['heavy_chain'].nunique(); uniq_vl=df['light_chain'].nunique()
    print(cell,'uniq VH:',uniq_vh,'uniq VL:',uniq_vl)
    print('  VL==native?', (df['light_chain']==NATIVE_VL).all(), 'len VL set:',{len(x) for x in df['light_chain']})
    print('  VH==native rows:', (df['heavy_chain']==NATIVE_VH).sum())
    diffs=df['heavy_chain'].apply(lambda s: tuple(i for i in range(113) if s[i]!=NATIVE_VH[i]))
    print('  distinct diff-sets:', diffs.nunique(), 'first few:', [d[:5] for d in diffs.unique()[:3]])
    print('  score col:', m.columns.tolist(), 'scores head:', m['score'].head(3).tolist(), 'seq_recovery head:', m['seq_recovery'].head(3).tolist())
