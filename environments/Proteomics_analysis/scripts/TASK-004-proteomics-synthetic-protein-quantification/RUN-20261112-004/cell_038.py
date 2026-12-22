# Sanitized archival copy: execution paths are configurable; scientific calculations are unchanged.
import os as _proteomics_os
from pathlib import Path as _ProteomicsPath
_PROTEOMICS_ROOT = (_ProteomicsPath(__file__).resolve().parents[3]
                    if "__file__" in globals() else _ProteomicsPath.cwd())
_PROTEOMICS_INPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_INPUT", str(_PROTEOMICS_ROOT / "tasks/TASK-004-proteomics-synthetic-protein-quantification/peptide_intensities.csv")))
_PROTEOMICS_OUTPUT = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_OUTPUT", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004/artifacts")))
_PROTEOMICS_WORKDIR = _ProteomicsPath(_proteomics_os.environ.get("PROTEOMICS_WORKDIR", str(_PROTEOMICS_ROOT / "work/TASK-004-proteomics-synthetic-protein-quantification/RUN-20261112-004")))

from sci_tools import terminal,shell_quote
script='''import csv,json,math
from pathlib import Path
root=Path(__PROTEOMICS_OUTPUT__)
with Path(__PROTEOMICS_INPUT__).open(newline='') as f:
 reader=csv.DictReader(f); samples=reader.fieldnames[3:]; inp=list(reader)
with (root/'protein_matrix_log2.csv').open(newline='') as f:
 reader=csv.DictReader(f); assert reader.fieldnames==['protein_id',*samples]; out=list(reader)
r=json.loads((root/'run_manifest.json').read_text())
ids={row['Proteins'] for row in inp if row['Proteins'] and ';' not in row['Proteins']}
assert len(inp)==r['total_peptides']
assert sum(';' not in row['Proteins'] for row in inp)==r['unique_peptides']
assert sum(';' in row['Proteins'] for row in inp)==r['shared_peptides']
assert len(out)==len(ids)==r['quantified_proteins'] and {row['protein_id'] for row in out}==ids
assert all(math.isfinite(float(row[c])) for row in out for c in samples)
print('PASS: bookkeeping, ID coverage, column order, and all finite log2 cells; proteins:',len(out))'''
script = script.replace('__PROTEOMICS_INPUT__', repr(str(_PROTEOMICS_INPUT))).replace('__PROTEOMICS_OUTPUT__', repr(str(_PROTEOMICS_OUTPUT)))
result=terminal('python -c '+shell_quote(script));print(result)
