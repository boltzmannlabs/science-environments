import json,hashlib
from pathlib import Path
def h(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
dl=json.loads(Path('run-artifacts/antibmpnn_downloads.json').read_text())
# WFC outputs declared as hcdr3_antibmpnn_1.csv / _100.csv (v1 paths); v3 reality: extracted dirs. Write adapter CSVs at declared paths for WFC/WFD? WFC/WFD are ORIGINAL stages (not replaced) with declared outputs acvr2b_results/raw/hcdr3_antibmpnn_1.csv etc.
import csv
for cell,prefix in (('hcdr3_1','hcdr3_antibmpnn_1'),('hcdr3_100','hcdr3_antibmpnn_100'),('hcdr123_1','hcdr123_antibmpnn_1'),('hcdr123_100','hcdr123_antibmpnn_100')):
    src=Path(dl['cells'][cell]['results_csv'])
    dst=Path(f'acvr2b_results/raw/{prefix}.csv')
    dst.write_text(src.read_text())
    print('adapted',dst, h(dst)==h(src))
