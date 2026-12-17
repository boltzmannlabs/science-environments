#!/usr/bin/env python3
"""Append the sensitivity result and the failed 100 ns attempt record."""
import json
from pathlib import Path
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
rep=(RUN/'report.md').read_text()
rep+="""
## Sensitivity check (no new MD)

`06_results/sensitivity_clusters.csv` re-clusters the *same* saved metad frames
after a Kabsch fit on Fv C-alpha atoms (instead of the primary CDR centroid
alignment), at 1.0 and 1.2 Å thresholds. Counts at 1.2 Å are 8–15 versus 10–18
in the primary analysis. This tests how much cluster count depends on alignment
choice; it is a QC artifact only and is not comparable to the primary protocol
or to the article.

## Abandoned 100 ns/replica attempt

An attempt was made to extend the parent to the declared 100 ns/replica at both
pH values. It is recorded as failed, not as a result. Four implementations were
tried, all preserved under `08_long_metad*/`:
1. tabulated 3600-bin bias rebuilt per 2 ns chunk — bias ran away to 145–200
   kJ/mol, coordinates expanded to ±250 Å, integration went NaN;
2. 36-bin global-parameter grid with periodic cos kernel — expression too slow
   to evaluate in OpenMM (~18 min/ns);
3. bounded Gaussian hills (200, then 60) — force per overlapping hill too
   strong, coordinates drifted past 41 nm;
4. 40 hills capped at 1.5 kJ/mol — bias stable (~48–51 kJ/mol) and coordinates
   finite through 4 ns, but the smoke-test step-count expression was 1000× too
   large (ns*1e9/2 rather than ns*5e5), so it would have run ~3000 ns.

The process was stopped, GPU freed, and no 100 ns trajectory is claimed. The
declared budget remains unmet; the reduced-budget bundle above is the deliverable.
Status stays COMPLETED_WITH_LIMITATIONS.
"""
(RUN/'report.md').write_text(rep)
m=json.loads((RUN/'metrics.json').read_text())
m['sensitivity_check']={'artifact':'06_results/sensitivity_clusters.csv',
  'note':'Fv-CA Kabsch alignment, 1.0/1.2 A; QC only, non-comparable'}
m['long_metad_100ns']={'status':'ABANDONED','reason':'four implementations failed or were too slow; see report.md and 08_long_metad*/'}
(RUN/'metrics.json').write_text(json.dumps(m,indent=2))
print("appended notes")
