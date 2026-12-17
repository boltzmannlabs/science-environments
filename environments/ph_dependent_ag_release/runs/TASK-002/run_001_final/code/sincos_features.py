#!/usr/bin/env python3
"""Derive sin/cos psi feature time series from the saved metadynamics bias histories.

The production bias was applied to psi directly (theta); the declared CV basis
was sin/cos psi. These files preserve the actual psi history and its sin/cos
representation for every replica, labeled so the two are not conflated.
"""
from pathlib import Path
import csv, glob, math
RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"
count=0
for f in sorted(glob.glob(str(OUT/"*_bias.csv"))):
    key=Path(f).name.replace("_bias.csv","")
    with open(f,newline='') as fh:
        r=list(csv.DictReader(fh))
    with open(OUT/f"{key}_sincos_psi_features.csv","w",newline='') as fo:
        w=csv.writer(fo)
        w.writerow(["step","replica","loop","psi_rad","sin_psi","cos_psi","height_kJ",
                    "note"])
        for row in r:
            psi=float(row["psi"])
            w.writerow([row["step"],row["replica"],row["loop"],psi,
                        math.sin(psi),math.cos(psi),row["height_kJ"],
                        "bias applied to theta=psi (reduced protocol); sin/cos shown as declared feature basis"])
    count+=1
print("wrote",count,"sin/cos psi feature files")
