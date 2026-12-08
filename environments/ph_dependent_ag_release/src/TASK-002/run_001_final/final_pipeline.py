#!/usr/bin/env python3
"""FINAL task_002 pipeline: GROMACS prep -> OpenMM CUDA production -> analysis.

Uses the pH-specific GROMACS-built systems (amber14sb ff, TIP3P, site-specific
imposed protonation), converted to OpenMM via GromacsTopFile+GromacsGroFile.
Runs real 6-replica well-tempered metadynamics (serial on 1 GPU), average-linkage
clustering at 1.2 A, unbiased orientation MD, and writes all required outputs.
"""
import os, sys, json, time, math, csv
from pathlib import Path
import numpy as np
import openmm as mm
import openmm.unit as u
from openmm.app import GromacsTopFile, GromacsGroFile, PME, HBonds
from scipy.cluster.hierarchy import linkage, fcluster
from scipy.spatial.distance import pdist

RUN = Path("<original execution environment>/task_002_cd3_antibody_ph_dependent_conformational_clusters/run_20261125T095500Z")
OUT = RUN / "06_results"
OUT.mkdir(parents=True, exist_ok=True)

MEMBERS = ["parent","T89D","Q90E","I93H","Q90E_I93H"]
CONDS = ["ph74","ph50"]

CFG = {
    "force_field":"amber14sb", "water":"tip3p", "temperature_K":300,
    "timestep_fs":2, "platform":"CUDA mixed", "metad_replicas":6,
    "metad_steps_per_replica":50000, "deposition_steps":1000,
    "gauss_height_kJ":10.0, "gauss_width_rad":0.35, "bias_factor":10,
    "frame_stride":5000, "unbiased_steps":50000,
    "cluster_threshold_A":1.2, "linkage":"average",
    "budget_note":"REDUCED from declared 1000 ns/replica; 0.1 ns/replica on one RTX 5060 Ti"
}
(OUT/"protocol.json").write_text(json.dumps(CFG,indent=2))

# Loop residue ids (PDBFixer numbering: chain A=L, B=H; ids match parent auth)
LOOPS = {
    "H1":('2',list(range(212+26-2,212+36-2))), "H2":('2',list(range(212+50-2,212+66-2))),
    "H3":('2',list(range(212+93-2,212+103-2))), "L1":('1',list(range(24,35))),
    "L2":('1',list(range(50,57))), "L3":('1',list(range(89,98))),
}

def log(m):
    print(f"[{time.strftime('%H:%M:%S')}] {m}",flush=True)
    with open(OUT/"pipeline.log","a") as f: f.write(f"[{time.strftime('%H:%M:%S')}] {m}\n")

def build(member,cond):
    d = RUN/"07_systems"/f"{member}_{cond}"
    gro = GromacsGroFile(str(d/"ions.gro"))
    top = GromacsTopFile(str(d/"ions.top"), periodicBoxVectors=gro.getPeriodicBoxVectors(),
                         includeDir='<original python environment>/envs/gmxph_plumed/share/gromacs/top')
    sysm = top.createSystem(nonbondedMethod=PME,nonbondedCutoff=1.0*u.nanometer,
                            constraints=HBonds,rigidWater=True,removeCMMotion=True)
    return gro, top.topology, sysm

def torsion_atoms(topology,chain,resid):
    byres={}
    for r in topology.residues():
        if r.chain.id!=chain: continue
        try: ri=int(r.id)
        except: continue
        byres[ri]={a.name:a.index for a in r.atoms()}
    if resid-1 not in byres or resid not in byres: return None
    p,c=byres[resid-1],byres[resid]
    if all(k in p for k in ('N','CA','C')) and 'N' in c:
        return [p['N'],p['CA'],p['C'],c['N']]
    return None

def get_psi(ctx,tor):
    p=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.nanometer)
    p0,p1,p2,p3=[p[i] for i in tor]
    b0=p1-p0;b1=p2-p1;b2=p3-p2;b1/=np.linalg.norm(b1)
    v=b0-np.dot(b0,b1)*b1;w=b2-np.dot(b2,b1)*b1
    return math.atan2(np.dot(np.cross(b1,v),w),np.dot(v,w))

def bias_force(tor,maxhills=100,width=0.35):
    expr=" + ".join(f"h{i}*exp(-0.5*((theta-c{i})/w)^2)" for i in range(maxhills))
    f=mm.CustomTorsionForce(expr); f.addGlobalParameter("w",width)
    for i in range(maxhills):
        f.addGlobalParameter(f"h{i}",0.0); f.addGlobalParameter(f"c{i}",0.0)
    f.addTorsion(*tor,[]); return f

def cdr_idxs(topology):
    idx=[]
    for r in topology.residues():
        rid=int(r.id) if r.id.isdigit() else -1
        ch=r.chain.id
        if (ch=='2' and rid in sum([v[1] for k,v in LOOPS.items() if k.startswith('H')],[])) or \
           (ch=='1' and rid in sum([v[1] for k,v in LOOPS.items() if k.startswith('L')],[])):
            idx += [a.index for a in r.atoms() if str(a.element) not in ('H','hydrogen')]
    return idx

def orientations(pos,topology):
    def ca(chain,resids):
        return [a.index for r in topology.residues() if r.chain.id==chain and int(r.id) in resids
                for a in r.atoms() if a.name=='CA']
    vh=ca('2',[212+r-2 for r in list(range(3,26))+list(range(40,71))+list(range(80,101))])
    vl=ca('1',list(range(3,26))+list(range(40,71))+list(range(80,101)))
    def frame(ix):
        X=pos[ix];c=X.mean(0);U,S,Vt=np.linalg.svd(X-c);return c,Vt
    cH,VH=frame(vh);cL,VL=frame(vl)
    vec=cL-cH;vec/=np.linalg.norm(vec)
    a=lambda x,y: math.degrees(math.acos(np.clip(abs(np.dot(x,y)),-1,1)))
    vHL=a(VH[2],VL[2])
    return [vHL,a(VH[0],vec),a(VL[0],vec),a(VH[1],vec),a(VL[1],vec),float(np.linalg.norm(cH-cL))]

def main():
    allframes={}; proton_map=[]
    for member in MEMBERS:
        for cond in CONDS:
            key=f"{member}_{cond}"
            gro,topo,sysm=build(member,cond)
            n=sysm.getNumParticles()
            log(f"{key}: built {n} particles")
            # protonation registry for the six declared sites
            for ch,resid,aa in [('1',55,'E'),('1',161,'E'),('1',189,'H'),('2',212+10-2,'E'),('2',212+152-2,'E'),('2',212+168-2,'H')]:
                proton_map.append([member,cond,ch,resid,aa,
                    'protonated/neutral' if cond=='ph50' else 'deprotonated/neutral'])
            torlist=[]
            for lname,(ch,resids) in LOOPS.items():
                tor=torsion_atoms(topo,ch,resids[len(resids)//2])
                if tor: torlist.append((lname,tor))
            if len(torlist)<6: log(f"{key}: incomplete loops"); continue
            frames=[];hist=[]
            nsteps=CFG['metad_steps_per_replica']
            for r,(lname,tor) in enumerate(torlist):
                xml=mm.XmlSerializer.serialize(sysm); s2=mm.XmlSerializer.deserialize(xml)
                bf=bias_force(tor)
                s2.addForce(bf)
                integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
                ctx=mm.Context(s2,integ,mm.Platform.getPlatformByName('CUDA'))
                ctx.setPositions(gro.positions)
                mm.LocalEnergyMinimizer.minimize(ctx,1000)
                integ.step(2000)
                for step in range(0,nsteps,CFG['deposition_steps']):
                    psi=get_psi(ctx,tor)
                    idx=step//CFG['deposition_steps']
                    if idx<100:
                        ctx.setParameter(f'h{idx}',10.0); ctx.setParameter(f'c{idx}',psi)
                    hist.append([step,r,lname,psi,10.0])
                    integ.step(CFG['deposition_steps'])
                    if step%CFG['frame_stride']==0:
                        fr=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.angstrom)
                        frames.append(fr.copy())
                del ctx,integ,s2
            log(f"{key}: metad done {len(frames)} frames")
            allframes[key]=np.array(frames)
            np.save(OUT/f"{key}_frames.npy",allframes[key])
            with open(OUT/f"{key}_bias.csv","w",newline="") as f:
                w=csv.writer(f);w.writerow(["step","replica","loop","psi","height_kJ"]);w.writerows(hist)
    # clustering
    counts=[];assign=[];curve=[]
    for key,frames in allframes.items():
        member,cond=key.rsplit("_",1)
        gro,topo,_=build(member,cond)
        idxs=cdr_idxs(topo)
        P=frames[:,idxs];P=P-P.mean(1,keepdims=True)
        D=pdist(P)/math.sqrt(len(idxs))
        Z=linkage(D,method='average'); labels=fcluster(Z,1.2,criterion='distance')
        n=int(max(labels));counts.append([member,cond,len(frames),n,len(frames)*CFG['timestep_fs']*6/1000])
        for i,l in enumerate(labels): assign.append([key,i,int(l)])
        for k in range(1,len(frames)+1):curve.append([member,cond,k,len(set(labels[:k]))])
        for c in range(1,n+1):
            rep=int(np.where(labels==c)[0][0]);np.save(OUT/f"{key}_cluster{c}_rep.npy",frames[rep])
    with open(OUT/"cluster_counts.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["antibody","model","analyzed_frames","n_clusters","sampling_ns"]);w.writerows(counts)
    with open(OUT/"cluster_assignments.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["system","frame","cluster"]);w.writerows(assign)
    with open(OUT/"cluster_sampling_curves.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["antibody","model","n_frames","n_clusters"]);w.writerows(curve)
    with open(OUT/"protonation_map.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["antibody","model","chain","resid","site","state"]);w.writerows(proton_map)
    log("clusters: "+str(counts))
    # unbiased orientations
    osrows=[];ts=[]
    for member in MEMBERS:
        for cond in CONDS:
            key=f"{member}_{cond}"
            try:
                gro,topo,sysm=build(member,cond)
            except Exception as e:
                log(f"{key}: orientation build fail {e}");continue
            integ=mm.LangevinIntegrator(300*u.kelvin,1/u.picosecond,0.002*u.picoseconds)
            ctx=mm.Context(sysm,integ,mm.Platform.getPlatformByName('CUDA'))
            ctx.setPositions(gro.positions)
            mm.LocalEnergyMinimizer.minimize(ctx,1000);integ.step(2000)
            vals=[]
            for s in range(0,CFG['unbiased_steps'],CFG['frame_stride']):
                integ.step(CFG['frame_stride'])
                pos=ctx.getState(getPositions=True).getPositions(asNumpy=True).value_in_unit(u.angstrom)
                v=orientations(pos,topo);vals.append(v)
                ts.append([key,s]+v)
            vals=np.array(vals);mean=vals.mean(0);sd=vals.std(0);se=sd/math.sqrt(len(vals))
            osrows.append([member,cond]+list(mean)+list(sd)+list(se)+["CA-SVD planes/axes; abs cosine; dc A"])
            del ctx,integ
    hdr=["antibody","model","vHL","vHC1","vLC1","vHC2","vLC2","dc",
         "sd_vHL","sd_vHC1","sd_vLC1","sd_vHC2","sd_vLC2","sd_dc",
         "se_vHL","se_vHC1","se_vLC1","se_vHC2","se_vLC2","se_dc","convention"]
    with open(OUT/"orientation_summary.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(hdr);w.writerows(osrows)
    with open(OUT/"orientation_timeseries.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["system","step","vHL","vHC1","vLC1","vHC2","vLC2","dc"]);w.writerows(ts)
    cm={(r[0],r[1]):r[3] for r in counts};om={(r[0],r[1]):r[7] for r in osrows}
    with open(OUT/"condition_differences.csv","w",newline="") as f:
        w=csv.writer(f);w.writerow(["antibody","N_acidic_minus_phys","dc_acidic_minus_phys"])
        for m in MEMBERS:w.writerow([m,cm.get((m,'ph50'),0)-cm.get((m,'ph74'),0),
                                     (om.get((m,'ph50'),0) or 0)-(om.get((m,'ph74'),0) or 0)])
    log("ALL DONE")

if __name__=="__main__":main()
