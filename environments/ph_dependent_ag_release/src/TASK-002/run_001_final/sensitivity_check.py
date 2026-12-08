#!/usr/bin/env python3
"""Sensitivity check: re-cluster EXISTING saved metad frames with alternate
alignment (Fv CA fit) and two thresholds (1.0, 1.2 A). No new MD is run.
Results are labeled non-comparable to the primary protocol.
"""
from pathlib import Path
import glob, math, csv
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import pdist
import importlib.util, openmm.unit as u

RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"06_results"
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)

# Fv CA selection per system from matching gro topology
fh=open(OUT/"sensitivity_clusters.csv","w",newline="")
w=csv.writer(fh);w.writerow(["antibody","model","alignment","threshold_A","n_clusters","note"])
for f in sorted(glob.glob(str(OUT/"*_frames.npy"))):
    key=Path(f).name.replace("_frames.npy","")
    parts=key.split("_")
    member=("Q90E_I93H" if parts[0]=="Q90E" and parts[1]=="I93H" else parts[0])
    cond=parts[-1]
    frames=np.load(f)
    try:
        gro,topo,_=fp.build(member,cond)
    except Exception as e:
        print(member,cond,"skip",e);continue
    fv=[a.index for r in topo.residues() if r.name not in ('HOH','SOL','NA','CL')
        and int(r.id) in (list(range(3,26))+list(range(40,71))+list(range(80,101))+[212+x-2 for x in list(range(3,26))+list(range(40,71))+list(range(80,101))])
        for a in r.atoms() if a.name=='CA']
    fv=np.array(fv); fv=fv[fv<frames.shape[1]]
    cdr=np.array(fp.cdr_idxs(topo));cdr=cdr[cdr<frames.shape[1]]
    # Kabsch align whole frame on Fv CA
    ref=frames[0][fv];ref=ref-ref.mean(0)
    P=[]
    for fr in frames:
        X=fr[fv];X=X-X.mean(0)
        U,S,Vt=np.linalg.svd(X.T@ref)
        d=np.sign(np.linalg.det(U@Vt));D=np.diag([1,1,d]);R=U@D@Vt
        Y=(fr[cdr]-fr[fv].mean(0))@R
        P.append(Y.reshape(-1))
    P=np.array(P)
    D=pdist(P)/math.sqrt(len(cdr))
    Z=linkage(D,method='average')
    for thr in (1.0,1.2):
        n=int(max(fcluster(Z,thr,criterion='distance')))
        w.writerow([member,cond,'Fv_CA_Kabsch',thr,n,
                    'SENSITIVITY ONLY; alternate alignment; not comparable to primary centroid protocol'])
fh.close()
print("wrote sensitivity_clusters.csv")
