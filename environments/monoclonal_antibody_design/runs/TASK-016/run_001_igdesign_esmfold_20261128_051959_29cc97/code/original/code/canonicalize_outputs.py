"""Adapter for S2/S3/S4/S5 output naming: copy canonical driver products to the
exact output paths declared by the active ledger stage before validation."""
import json, sqlite3, shutil
from pathlib import Path
RUN=Path(__file__).resolve().parent.parent

def canonicalize(stage_base):
    db=sqlite3.connect(RUN/'.execution/ledger.sqlite3')
    row=db.execute("SELECT id,spec FROM stages WHERE id LIKE ? AND superseded_by IS NULL ORDER BY id DESC LIMIT 1",(stage_base+'%',)).fetchone()
    stage,spec=row
    declared=[(RUN/o['path']).relative_to(RUN) for o in json.loads(spec)['outputs']]
    # driver products -> declared names by index (stable output roles)
    products={
      'S2_validity_shortlist':['tslp_results/candidates.csv','tslp_results/designed_sequences.fasta',
                               'tslp_results/shortlist_raw.csv','inputs/selected_fv_sequences.fasta'],
      'S3_predictor_structures':['raw/structures_meta.json','raw/abb2_meta.json','raw/abb3_meta.json',
                                 'raw/abb3lm_meta.json','raw/esmfold_plddt.json'],
      'S4_scrmsd_package':['tslp_results/metrics.json','tslp_results/benchmark_comparison.csv',
                           'tslp_results/shortlist.csv','tslp_results/report.md','raw/scrmsd_all.json'],
      'S5_wfb_diagnostic':['raw/wfb_self_reference_metrics.json','tslp_results/wfb_comparison.csv'],
    }[stage_base]
    for src,dst in zip(products,declared):
        s=RUN/src; d=RUN/dst
        if not s.exists(): raise SystemExit(f'missing driver product {s}')
        d.parent.mkdir(parents=True,exist_ok=True)
        shutil.copyfile(s,d)
        print('canonicalized',src,'->',d.relative_to(RUN))
    return stage
