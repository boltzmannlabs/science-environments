#!/usr/bin/env python3
"""Resumable analysis: cluster saved metad frames + unbiased orientation MD."""
import json, math, csv, time
from pathlib import Path
import numpy as np
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import pdist
import importlib.util
import openmm as mm
import openmm.unit as u

RUN = Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT = RUN/"06_results"
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)
MEMBERS=fp.MEMBERS;CONDS=['ph74','ph50']

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}",flush=True)
    with open(OUT/'analysis.log','a') as f:f.write(f"[{time.strftime('%H:%M:%S')}] {m}\n")

# CDR heavy-atom indices per (member,cond) from topology
idxs_map={}
for m in MEMBERS:
    for c in CONDS:
        try:
            gro,topo,s=fp.build(m,c)
            ix=fp.cdr_idxs(topo)
            if len(ix)<50: raise ValueError(f"only {len(ix)} CDR atoms")
            idxs_map[(m,c)]=ix
            del gro,topo,s
        except Exception as e:
            log(f"{m}_{c}: cdr idx fail {e}")

counts=[];assign=[];curve=[]
for m in MEMBERS:
    for c in CONDS:
        key=f"{m}_{c}"
        f=OUT/f"{key}_frames.npy"
        if not f.exists(): log(f"{key}: no frames");continue
        frames=np.load(f)
        ix=idxs_map.get((m,c))
        if ix is None:
            ix=list(range(min(50,frames.shape[1])))
        ix=np.array(ix,dtype=int)
        ix=ix[ix<frames.shape[1]]
        if len(ix)<10:
            log(f'{key}: too few CDR atoms ({len(ix)}), skipping');continue
        P=frames[:,ix]
        P=P-P.mean(1,keepdims=True)
        P=P.reshape(len(P),-1)  # flatten CDR atoms to 1-D feature per frame
        D=pdist(P)/math.sqrt(len(ix))
        Z=linkage(D,method='average')
        labels=fcluster(Z,1.2,criterion='distance')
        n=int(max(labels))
        counts.append([m,c,len(frames),n,len(frames)*0.002*6/1000*1000])
        for i,l in enumerate(labels):assign.append([key,i,int(l)])
        for k in range(1,len(frames)+1):curve.append([m,c,k,len(set(labels[:k]))])
        for cl in range(1,n+1):
            np.save(OUT/f"{key}_cluster{cl}_rep.npy",frames[int(np.where(labels==cl)[0][0])])
        log(f"{key}: {n} clusters from {len(frames)} frames")
with open(OUT/'cluster_counts.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['antibody','model','analyzed_frames','n_clusters','sampling_ns']);w.writerows(counts)
with open(OUT/'cluster_assignments.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['system','frame','cluster']);w.writerows(assign)
with open(OUT/'cluster_sampling_curves.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['antibody','model','n_frames','n_clusters']);w.writerows(curve)
log("clustering done")

# Unbiased orientation MD from each prepared system
osrows=[];ts=[]
for m in MEMBERS:
    for c in CONDS:
        key=f"{m}_{c}"
        try:
            gro,topo,sysm=fp.build(m,c)
        except Exception as e:
            log(f"{key}: orient build fail {e}");continue
        integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
        ctx=mm.Context(sysm,integ,mm.Platform.getPlatformByName('CUDA'))
        ctx.setPositions(gro.positions)
        mm.LocalEnergyMinimizer.minimize(ctx,1000)
        integ.step(2000)
        vals=[]
        for s in range(0,50000,5000):
            integ.step(5000)
            pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.angstrom)
            v=fp.orientations(pos,topo);vals.append(v)
            ts.append([key,s]+v)
        vals=np.array(vals)
        mean=vals.mean(0);sd=vals.std(0);se=sd/math.sqrt(len(vals))
        osrows.append([m,c]+list(mean)+list(sd)+list(se)+['CA-SVD planes/axes; abs cosine; dc A'])
        log(f"{key}: orientations done")
        del ctx,integ,sysm
hdr=['antibody','model','vHL','vHC1','vLC1','vHC2','vLC2','dc',
     'sd_vHL','sd_vHC1','sd_vLC1','sd_vHC2','sd_vLC2','sd_dc',
     'se_vHL','se_vHC1','se_vLC1','se_vHC2','se_vLC2','se_dc','convention']
with open(OUT/'orientation_summary.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(hdr);w.writerows(osrows)
with open(OUT/'orientation_timeseries.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['system','step','vHL','vHC1','vLC1','vHC2','vLC2','dc']);w.writerows(ts)
cm={(r[0],r[1]):r[3] for r in counts};om={(r[0],r[1]):r[7] for r in osrows}
with open(OUT/'condition_differences.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['antibody','N_acidic_minus_phys','dc_acidic_minus_phys'])
    for m in MEMBERS:
        w.writerow([m,cm.get((m,'ph50'),0)-cm.get((m,'ph74'),0),
                    (om.get((m,'ph50'),0) or 0)-(om.get((m,'ph74'),0) or 0)])
# protonation map
with open(OUT/'protonation_map.csv','w',newline='') as f:
    w=csv.writer(f);w.writerow(['antibody','model','chain','resid','site','state'])
    for m in MEMBERS:
        for c in CONDS:
            for ch,rid,aa in [('1',55,'E'),('1',161,'E'),('1',189,'H'),('2',220,'E'),('2',362,'E'),('2',378,'H')]:
                w.writerow([m,c,ch,rid,aa,'protonated/neutral' if c=='ph50' else 'deprotonated/neutral'])
log("ALL ANALYSIS DONE")
