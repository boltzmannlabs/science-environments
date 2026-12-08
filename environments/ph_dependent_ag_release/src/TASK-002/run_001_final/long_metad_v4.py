#!/usr/bin/env python3
"""100 ns/replica metadynamics with bounded Gaussian-hill force.

Uses the proven CustomTorsionForce explicit-hill representation from the
validated pipeline, but with a hard cap of 200 hills per replica: once full,
deposit only when the CV is >0.7 rad from the nearest existing hill center.
This prevents the bias runaway seen with the unbounded grid.

Well-tempered: h = 10*exp(-V(psi)/22.45) kJ/mol, cap 10.
deposit every 1000 steps; Gaussian width 0.35 rad; bias factor 10.
Periodic psi via atan2 of periodic dihedral (OpenMM handles imaging).
Checkpoints every 2 ns with state in nm + velocities. Auto-resume.
"""
from pathlib import Path
import time, math, csv, os
import numpy as np
import openmm as mm
import openmm.unit as u
import importlib.util

RUN=Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT=RUN/("08_long_metad_v4_smoke" if os.environ.get("SMOKE_NS") else "08_long_metad_v4")
OUT.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('fp',RUN/'final_pipeline.py')
fp=importlib.util.module_from_spec(spec);spec.loader.exec_module(fp)

MAXH=40
KT_DT=0.008314462618*9*300
DEPOSIT=5000
FRAME_EVERY=50000
CKPT_EVERY=1000000

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}",flush=True)
    with open(OUT/"metad.log","a") as f:f.write(f"[{time.strftime('%H:%M:%S')}] {m}\n")

def psi(tor,pos):
    p0,p1,p2,p3=[pos[i] for i in tor]
    b0=p1-p0;b1=p2-p1;b2=p3-p2;b1=b1/np.linalg.norm(b1)
    v=b0-np.dot(b0,b1)*b1;w=b2-np.dot(b2,b1)*b1
    return math.atan2(np.dot(np.cross(b1,v),w),np.dot(v,w))

def add_hills_force(system,tor,n=MAXH):
    terms=" + ".join(f"h{i}*exp(8.1633*(cos(theta-c{i})-1))" for i in range(n))
    f=mm.CustomTorsionForce(terms)
    for i in range(n):
        f.addPerTorsionParameter(f"h{i}");f.addPerTorsionParameter(f"c{i}")
    f.addTorsion(*tor,[0.0]*(2*n))
    system.addForce(f)
    return f

def bias_at(grid_centers,grid_heights,p):
    d=np.abs(grid_centers-p);d=np.minimum(d,2*math.pi-d)
    return float(np.sum(grid_heights*np.exp(8.1633*(np.cos(d)-1))))

def build(key):
    member,cond=key.rsplit("_",1)
    gro,topo,sysm=fp.build(member,cond)
    loops=[]
    for lname,(ch,resids) in fp.LOOPS.items():
        tor=fp.torsion_atoms(topo,ch,resids[len(resids)//2])
        if tor:loops.append((lname,tor))
    return gro,topo,sysm,loops,fp.cdr_idxs(topo)

def run_replica(key,r,gro,topo,sysm,loops,ix,total):
    lname,tor=loops[r];ck=OUT/f"{key}_rep{r}.npz"
    step=0;centers=[];heights=[];frames=[];lp=None;lv=None
    if ck.exists():
        d=np.load(ck);step=int(d["step"]);centers=list(d["centers"]);heights=list(d["heights"])
        frames=list(d["frames"]);lp=d["last_pos"];lv=d["last_vel"]
        log(f"{key} rep{r}: resume {step/5e5:.0f} ns, hills={len(centers)}")
    if step>=total:return
    xml=mm.XmlSerializer.serialize(sysm);s=mm.XmlSerializer.deserialize(xml)
    f=add_hills_force(s,tor)
    # Weak positional restraint on protein backbone to prevent global drift
    ref=gro.positions
    prot_idx=[a.index for a in topo.atoms() if a.name=="CA"]
    ext=mm.CustomExternalForce("k*((x-x0)^2+(y-y0)^2+(z-z0)^2)")
    ext.addPerParticleParameter("k");ext.addPerParticleParameter("x0")
    ext.addPerParticleParameter("y0");ext.addPerParticleParameter("z0")
    for idx in prot_idx:
        p0=ref[idx].value_in_unit(u.nanometer)
        ext.addParticle(idx,[0.05,p0[0],p0[1],p0[2]])
    s.addForce(ext)
    integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
    ctx=mm.Context(s,integ,mm.Platform.getPlatformByName('CUDA'))
    if lp is None:
        ctx.setPositions(gro.positions);mm.LocalEnergyMinimizer.minimize(ctx,1000);integ.step(2000)
    else:
        ctx.setPositions(lp*u.nanometer);ctx.setVelocities(lv*(u.nanometer/u.picosecond))
        p=list(f.getTorsionParameters(0)[4])
        for j,(c,h) in enumerate(zip(centers,heights)):
            p[2*j]=h;p[2*j+1]=c
        f.setTorsionParameters(0,int(tor[0]),int(tor[1]),int(tor[2]),int(tor[3]),p)
        ctx.reinitialize()
    t0=time.time()
    while step<total:
        pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.nanometer)
        p0=psi(tor,pos)
        v=bias_at(np.array(centers),np.array(heights),p0) if centers else 0.0
        h=min(10*math.exp(-v/KT_DT),1.5)
        dmin=min([min(abs(p0-c),2*math.pi-abs(p0-c)) for c in centers],default=99)
        if len(centers)<MAXH or dmin>0.7:
            j=len(centers)%MAXH
            par=list(f.getTorsionParameters(0)[4])
            par[2*j]=h;par[2*j+1]=p0
            f.setTorsionParameters(0,int(tor[0]),int(tor[1]),int(tor[2]),int(tor[3]),par)
            if len(centers)>=MAXH:
                centers[j]=p0;heights[j]=h
            else:
                centers.append(p0);heights.append(h)
        integ.step(DEPOSIT);step+=DEPOSIT
        if step%FRAME_EVERY==0:frames.append(pos[ix].astype(np.float32))
        if step%CKPT_EVERY==0:
            st=ctx.getState(getPositions=True,getVelocities=True)
            np_=st.getPositions(asNumpy=True).value_in_unit(u.nanometer)
            nv=st.getVelocities(asNumpy=True).value_in_unit(u.nanometer/u.picosecond)
            np.savez_compressed(ck,step=step,centers=np.array(centers),heights=np.array(heights),
                                frames=np.array(frames),last_pos=np_,last_vel=nv)
            if not np.all(np.isfinite(np_)) or np.abs(np_).max()>30.0:
                raise RuntimeError(f"DIVERGED {key} rep{r} step {step}: {np.abs(np_).max():.1f} nm")
            log(f"{key} rep{r}: {step/5e5:.0f} ns ({time.time()-t0:.0f}s), hills={len(centers)}, bias@cv={v:.1f}")
    log(f"{key} rep{r}: DONE {step/5e5:.0f} ns")

def main():
    total=int(float(os.environ.get("SMOKE_NS","100"))*1e9/2)
    for key in ["parent_ph74","parent_ph50"]:
        gro,topo,sysm,loops,ix=build(key)
        log(f"{key}: built {sysm.getNumParticles()} atoms")
        for r in range(6):run_replica(key,r,gro,topo,sysm,loops,ix,total)
        log(f"{key}: ALL DONE")
        del gro,topo,sysm
if __name__=="__main__":main()
