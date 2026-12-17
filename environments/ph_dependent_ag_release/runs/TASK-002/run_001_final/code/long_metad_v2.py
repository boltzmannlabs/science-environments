#!/usr/bin/env python3
"""100 ns/replica well-tempered metadynamics - corrected online bias implementation.

Root cause of previous failure: bias grid was applied to the force field only once
per 2 ns chunk while hills accumulated every 2 ps, so the system felt a stale
(zero) bias and the CV got over-biased to 200 kJ/mol before a huge force was
applied, exploding coordinates.

Fix: represent the bias as a grid of OpenMM global parameters g_i. Each hill is
deposited by updating g_i via ctx.setParameter() at EVERY deposition (1000 steps)
with no context rebuild. Well-tempered height h = h0*exp(-V(psi)/(kB*dT)),
h0=10 kJ/mol, dT = (bf-1)*300 = 2700 K -> kB*dT = 22.45 kJ/mol.

Checkpoints every 2 ns store step, grid values, CDR frames and full state in
nanometres with velocities. Script auto-resumes.
"""
from pathlib import Path
import time, math, json, csv
import numpy as np
import openmm as mm
import openmm.unit as u
from openmm.app import GromacsTopFile, GromacsGroFile, PME, HBonds
import importlib.util

RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/("08_long_metad_v2" if __import__("os").environ.get("SMOKE_NS") else "08_long_metad_final")
OUT.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)

NB=36
CENTERS=np.linspace(-math.pi,math.pi,NB,endpoint=False)
DW=2*math.pi/NB
WHILL=0.35
KAPPA=1.0/(WHILL**2)  # 8.16; periodic Gaussian exponent
KT_DT=0.008314462618*(10-1)*300  # 22.45 kJ/mol
CFG={"ns_per_replica":100.0,"replicas":6,"deposit_every":1000,
     "height_kJ":10.0,"width_rad":0.35,"bias_factor":10,"temperature_K":300,
     "grid_points":NB,"frame_every_steps":50000,"checkpoint_every_steps":1000000,
     "adaptations":["OpenMM CUDA, serial replicas; bias as global-parameter grid updated every deposition"]}
(OUT/"protocol_long.json").write_text(json.dumps(CFG,indent=2))

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}",flush=True)
    with open(OUT/"long_metad.log","a") as f:f.write(f"[{time.strftime('%H:%M:%S')}] {m}\n")

def psi(tor,pos_nm):
    p0,p1,p2,p3=[pos_nm[i] for i in tor]
    b0=p1-p0;b1=p2-p1;b2=p3-p2;b1=b1/np.linalg.norm(b1)
    v=b0-np.dot(b0,b1)*b1;w=b2-np.dot(b2,b1)*b1
    return math.atan2(np.dot(np.cross(b1,v),w),np.dot(v,w))

def add_bias_force(system,tor):
    terms=" + ".join(
        f"g{i}*exp({KAPPA:.8f}*(cos(theta-{CENTERS[i]:.8f})-1))" for i in range(NB))
    f=mm.CustomTorsionForce(terms)
    for i in range(NB):f.addGlobalParameter(f"g{i}",0.0)
    f.addTorsion(*tor,[])
    system.addForce(f)
    return f

def grid_kernel(x):
    x=np.asarray(x)[:,None]
    return np.exp(KAPPA*(np.cos(x-CENTERS[None,:])-1))

def grid_interp(grid,x):
    k=grid_kernel([x])[0]
    return float(np.dot(grid,k)/np.sum(k))

def build(key):
    member,cond=key.rsplit("_",1)
    gro,topo,sysm=fp.build(member,cond)
    loops=[]
    for lname,(ch,resids) in fp.LOOPS.items():
        tor=fp.torsion_atoms(topo,ch,resids[len(resids)//2])
        if tor:loops.append((lname,tor))
    return gro,topo,sysm,loops,fp.cdr_idxs(topo)

def run_replica(key,r,gro,topo,sysm,loops,ix):
    lname,tor=loops[r]
    ck=OUT/f"{key}_rep{r}.npz"
    step=0;grid=np.zeros(NB);frames=[];last_pos=None;last_vel=None
    if ck.exists():
        d=np.load(ck);step=int(d["step"]);grid=d["grid"].copy();frames=list(d["frames"])
        last_pos=d["last_pos"];last_vel=d["last_vel"]
        log(f"{key} rep{r}: resume step {step}, gridmax={grid.max():.1f}")
    total=int(float(__import__("os").environ.get("SMOKE_NS",CFG["ns_per_replica"]))*1e9/2)
    if step>=total:return
    xml=mm.XmlSerializer.serialize(sysm);s=mm.XmlSerializer.deserialize(xml)
    bf=add_bias_force(s,tor)
    integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
    ctx=mm.Context(s,integ,mm.Platform.getPlatformByName('CUDA'))
    if last_pos is None:
        ctx.setPositions(gro.positions);mm.LocalEnergyMinimizer.minimize(ctx,1000);integ.step(2000)
    else:
        ctx.setPositions(last_pos*u.nanometer)
        ctx.setVelocities(last_vel*(u.nanometer/u.picosecond))
        for i in range(NB):ctx.setParameter(f"g{i}",float(grid[i]))
    dep=CFG["deposit_every"];t0=time.time()
    while step<total:
        pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.nanometer)
        p=psi(tor,pos)
        v=grid_interp(grid,p)
        h=min(CFG["height_kJ"]*math.exp(-v/KT_DT),CFG["height_kJ"])
        inc=h*grid_kernel([p])[0]
        grid+=inc
        # update only bins with meaningful increment
        ids=np.where(inc>1e-4)[0]
        for i in ids:ctx.setParameter(f"g{i}",float(grid[i]))
        integ.step(dep);step+=dep
        if step%CFG["frame_every_steps"]==0:
            frames.append(pos[ix].astype(np.float32))
        if step%CFG["checkpoint_every_steps"]==0:
            st=ctx.getState(getPositions=True,getVelocities=True)
            lp=st.getPositions(asNumpy=True).value_in_unit(u.nanometer)
            lv=st.getVelocities(asNumpy=True).value_in_unit(u.nanometer/u.picosecond)
            np.savez_compressed(ck,step=step,grid=grid,frames=np.array(frames),last_pos=lp,last_vel=lv)
            log(f"{key} rep{r}: {step/5e5:.0f} ns ({time.time()-t0:.0f}s), bias@CV={v:.1f}, max={grid.max():.1f} kJ/mol")
            if not np.all(np.isfinite(lp)):
                raise RuntimeError(f"NaN at {key} rep{r} {step}")
    with open(OUT/f"{key}_rep{r}_bias_summary.csv","w",newline="") as fh:
        w=csv.writer(fh);w.writerow(["replica","loop","ns","bias_max_kJ","bias_at_cv_kJ"])
        w.writerow([r,lname,step/5e5,float(grid.max()),float(v)])
    log(f"{key} rep{r}: DONE {step/5e5:.0f} ns")

def main():
    for key in ["parent_ph74","parent_ph50"]:
        gro,topo,sysm,loops,ix=build(key)
        log(f"{key}: built {sysm.getNumParticles()} atoms")
        for r in range(6):run_replica(key,r,gro,topo,sysm,loops,ix)
        log(f"{key}: ALL REPLICAS DONE")
        del gro,topo,sysm
if __name__=="__main__":main()
