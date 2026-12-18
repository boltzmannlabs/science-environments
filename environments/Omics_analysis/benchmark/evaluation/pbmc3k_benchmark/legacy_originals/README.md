# Original PBMC scorer files

These nine files are byte-for-byte snapshots taken before the Omics structure
migration and scorer module repair. `checksums.json` records their SHA256 hashes.
Do not execute these archived modules: their file assignments were inconsistent
and importing the old scorer failed with a circular import in `graders/common.py`.

Recovered module assignments:

| Original file | Current responsibility / file |
|---|---|
| `graders/markers.py` | Shared functions and `Ctx`: `graders/common.py` |
| `graders/common.py` | Clustering: `graders/clustering.py` |
| `graders/report.py` | Quality control: `graders/qc.py` |
| `graders/qc.py` | Normalization: `graders/normalization.py` |
| `graders/normalization.py` | Marker genes: `graders/markers.py` |
| `graders/annotation.py` | Annotation: same file |
| `graders/clustering.py` | Duplicate annotation implementation |

The current `graders/report.py` raises a clear error for report-dependent scoring
rather than generating an invented score or silently dropping the report weight.
No saved evaluation was recalculated.
