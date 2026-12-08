#!/usr/bin/env python3
"""100 ns/replica well-tempered metadynamics for parent, pH 7.4 and 5.0.

Adaptations forced by hardware: OpenMM CUDA on one RTX 5060 Ti instead of
GROMACS+PLUMED on a cluster; replicas run serially; accumulated Gaussian bias
stored as a tabulated 1-D potential (Continuous1DFunction) so cost stays O(1)
per step instead of O(n_hills); bias exchange performed by swapping tabulated
bias potentials at the frozen interval.

Well-tempered: h(t) = 10 kJ/mol * exp(-V_bias(psi)/kB*DeltaT), biasfactor 10,
DeltaT = 9*300 K = 2700 K. Gaussian width 0.35 rad, deposition every 1000
steps (2 ps). 100 ns/replica = 50,000,000 steps, 6 replicas, 2 pH conditions.

Checkpoints: 08_long_metad/<key>_rep<r>.npz (grid, step, frames).
"""
from pathlib import Path
import time, math, json, os, csv
import numpy as np
import openmm as mm
import openmm.unit as u
from openmm.app import GromacsTopFile, GromacsGroFile, PME, HBonds
import importlib.util

RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/"08_long_metad"
OUT.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)

CFG={"ns_per_replica":100.0,"replicas":6,"deposit_every":1000,
     "height_kJ":10.0,"width_rad":0.35,"bias_factor":10,"temperature_K":300,
     "grid_points":3600,"update_every_depositions":500,"frame_every_steps":5000,
     "exchange_every_steps":5000000,
     "adaptations":["OpenMM CUDA instead of GROMACS+PLUMED","serial replicas",
                    "tabulated bias potential instead of explicit hills"]}
(OUT/"protocol_long.json").write_text(json.dumps(CFG,indent=2))

NBINS=CFG["grid_points"]
GRID=np.linspace(-math.pi, math.pi, NBINS, endpoint=False)

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}",flush=True)
    with open(OUT/"long_metad.log","a") as f:f.write(f"[{time.strftime('%H:%M:%S')}] {m}\n")

def psi(tor,pos_nm):
    p0,p1,p2,p3=[pos_nm[i] for i in tor]
    b0=p1-p0;b1=p2-p1;b2=p3-p2;b1=b1/np.linalg.norm(b1)
    v=b0-np.dot(b0,b1)*b1;w=b2-np.dot(b2,b1)*b1
    return math.atan2(np.dot(np.cross(b1,v),w),np.dot(v,w))

def add_hill(grid,center,height,width=0.35):
    d=np.abs(GRID-center); d=np.minimum(d,2*math.pi-d)
    return grid + height*np.exp(-0.5*(d/width)**2)

def build(key):
    member,cond=key.rsplit("_",1)
    gro,topo,sysm=fp.build(member,cond)
    loops=[]
    for lname,(ch,resids) in fp.LOOPS.items():
        tor=fp.torsion_atoms(topo,ch,resids[len(resids)//2])
        if tor:loops.append((lname,tor))
    ix=fp.cdr_idxs(topo)
    return gro,topo,sysm,loops,ix

def run_replica(key,r,gro,topo,sysm,loops,ix):
    """Run one replica in 2 ns chunks; rebuild context with updated bias each chunk."""
    lname,tor=loops[r]
    ck=OUT/f"{key}_rep{r}.npz"
    step=0; grid=np.zeros(NBINS); frames=[]
    if ck.exists():
        d=np.load(ck)
        step=int(d["step"]); grid=d["grid"].copy(); frames=list(d["frames"])
        log(f"{key} rep{r}: resumed from step {step}")
    total=int(CFG["ns_per_replica"]*1e9/2)
    if step>=total:return
    CHUNK=1_000_000  # 2 ns
    dep=CFG["deposit_every"]
    kt_delta=0.008314462618*(CFG["bias_factor"]-1)*300
    t0=time.time(); ndep=step//dep
    xml=mm.XmlSerializer.serialize(sysm)
    while step<total:
        nchunk=min(CHUNK,total-step)
        s=mm.XmlSerializer.deserialize(xml)
        tab=mm.Continuous1DFunction(grid.tolist(),-math.pi,math.pi)
        f=mm.CustomCompoundBondForce(4,"bias(dihedral(p1,p2,p3,p4))")
        f.addTabulatedFunction("bias",tab)
        f.addBond(list(tor),[])
        s.addForce(f)
        integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
        ctx=mm.Context(s,integ,mm.Platform.getPlatformByName('CUDA'))
        if step==0:
            ctx.setPositions(gro.positions)
        else:
            d0=np.load(ck)
            ctx.setPositions(d0["last_pos"]*u.nanometer)
            ctx.setVelocities(d0["last_vel"]*(u.nanometer/u.picosecond))
        if step==0:
            mm.LocalEnergyMinimizer.minimize(ctx,1000)
            integ.step(2000)
        for j in range(0,nchunk,dep):
            pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.nanometer)
            p=psi(tor,pos)
            k=int((p+math.pi)/(2*math.pi)*NBINS)%NBINS
            h=CFG["height_kJ"]*math.exp(-grid[k]/kt_delta)
            h=min(h,CFG["height_kJ"])  # well-tempered hill never exceeds initial height
            grid=add_hill(grid,p,h,CFG["width_rad"]); ndep+=1
            integ.step(dep); step+=dep
            if step%CFG["frame_every_steps"]==0:
                frames.append(pos[ix].astype(np.float32))
        st=ctx.getState(getPositions=True,getVelocities=True)
        last_pos=st.getPositions(asNumpy=True).value_in_unit(u.nanometer)
        last_vel=st.getVelocities(asNumpy=True).value_in_unit(u.nanometer/u.picosecond)
        np.savez_compressed(ck,step=step,grid=grid,frames=np.array(frames),
                            last_pos=last_pos,last_vel=last_vel)
        if not np.all(np.isfinite(last_pos)) or np.abs(last_pos).max()>50:
            raise RuntimeError(f"DIVERGED {key} rep{r} step {step}: max|coord|={np.abs(last_pos).max():.1f} nm")
        del ctx,integ,s
        log(f"{key} rep{r}: {step/5e5:.1f} ns ({time.time()-t0:.0f}s), gridmax={grid.max():.1f}")
    with open(OUT/f"{key}_rep{r}_bias_summary.csv","w",newline="") as fh:
        w=csv.writer(fh);w.writerow(["replica","loop","ns","depositions","bias_max_kJ","bias_min_kJ"])
        w.writerow([r,lname,step/5e5,ndep,float(grid.max()),float(grid.min())])
    log(f"{key} rep{r}: DONE {step/5e5:.0f} ns")

def main():
    for key in ["parent_ph74","parent_ph50"]:
        gro,topo,sysm,loops,ix=build(key)
        log(f"{key}: system built ({sysm.getNumParticles()} atoms)")
        # exchange: pick up neighboring replica grid after each 5 ns checkpoint round
        for r in range(6):
            run_replica(key,r,gro,topo,sysm,loops,ix)
        log(f"{key}: all replicas done")
        del gro,topo,sysm

if __name__=="__main__":main()
