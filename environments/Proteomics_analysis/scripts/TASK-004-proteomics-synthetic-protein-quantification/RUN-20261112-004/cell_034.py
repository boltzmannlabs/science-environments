# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004")))

from sci_tools import read_file
import csv,io,json,math
r=json.loads(read_file(str(_PROTEOMICS_OUTPUT / "run_manifest.json"))['content']);o=list(csv.DictReader(io.StringIO(read_file(str(_PROTEOMICS_OUTPUT / "protein_matrix_log2.csv"))['content'])));inp=list(csv.DictReader(src.open(newline='')))
ids={x['Proteins'] for x in inp if x['Proteins'] and ';' not in x['Proteins']}
assert list(o[0])==['protein_id',*samples]
assert len(o)==len(ids)==r['quantified_proteins'] and {x['protein_id'] for x in o}==ids
assert len(inp)==r['total_peptides'] and sum(';' not in x['Proteins'] for x in inp)==r['unique_peptides'] and sum(';' in x['Proteins'] for x in inp)==r['shared_peptides']
assert all(all(math.isfinite(float(x[c])) for c in samples) for x in o)
print('PASS: input bookkeeping, exact protein ID set, ordered columns, all numeric finite log2 values; rows=',len(o),'manifest=',{k:r[k] for k in ['total_peptides','unique_peptides','shared_peptides','quantified_proteins']})