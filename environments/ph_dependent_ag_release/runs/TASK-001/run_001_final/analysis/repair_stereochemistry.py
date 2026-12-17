"""Staged static stereochemical repair. No dynamics; preserve references and all stages."""
from pathlib import Path
import math,json,time,random
import numpy as np
from Bio.PDB.vectors import Vector,calc_dihedral
from openmm import unit,Platform,Context,VerletIntegrator,CustomExternalForce,CustomTorsionForce,LocalEnergyMinimizer,XmlSerializer
from openmm.app import PDBFile,ForceField,Modeller,NoCutoff,HBonds
from pdbfixer import PDBFixer
ROOT=Path(__file__).resolve().parents[1];OUT=ROOT/'prepared/stereochemistry_repair';OUT.mkdir(exist_ok=True)
start=time.monotonic();random.seed(42819);np.random.seed(42819)
p=PDBFile(str(ROOT/'prepared/static_alternative/W1_static_refined_with_H.pdb'))
xyz=np.asarray(p.positions.value_in_unit(unit.nanometer));res=list(p.topology.residues());idx={(r.chain.id,int(r.id)):{a.name:a.index for a in r.atoms()} for r in res}
fixer=PDBFixer(filename=str(ROOT/'inputs/parent_HL.pdb'))
def tor(v,inds):return float(calc_dihedral(*[Vector(*v[i]) for i in inds]))
def volume(v,inds):
    # center is first atom, then three ordered neighbors
    return float(np.linalg.det(np.array([v[i]-v[inds[0]] for i in inds[1:]])))
ff=ForceField('amber14-all.xml');sys=ff.createSystem(p.topology,nonbondedMethod=NoCutoff,constraints=HBonds)
# Explicit local modeling windows selected from QC defects, not scientific objective outcomes.
windows={'H':[(133,143),(156,159)],'L':[(105,110)]}
def local(ch,n):return any(lo<=n<=hi for lo,hi in windows.get(ch,[]))
restr=CustomExternalForce('0.5*kpos*((x-x0)^2+(y-y0)^2+(z-z0)^2)');restr.addGlobalParameter('kpos',10000)
for n in ['x0','y0','z0']:restr.addPerParticleParameter(n)
for a in p.topology.atoms():
    if a.name in ('N','CA','C','O') and not local(a.residue.chain.id,int(a.residue.id)):restr.addParticle(a.index,list(xyz[a.index]))
sys.addForce(restr)
chiral=CustomTorsionForce('kchi*(1-cos(theta-theta0))');chiral.addGlobalParameter('kchi',500);chiral.addPerTorsionParameter('theta0')
chiral_targets=[]
for r in res:
    d=idx[r.chain.id,int(r.id)];t=fixer._getTemplate(r.name);td={a.name:a.index for a in t.topology.atoms()};tx=np.asarray(t.positions.value_in_unit(unit.nanometer))
    patterns=[]
    if r.name!='GLY':patterns.append(('CA',['N','C','CA','CB'],['CA','N','C','CB']))
    if r.name=='THR':patterns.append(('CB',['CA','OG1','CB','CG2'],['CB','CA','OG1','CG2']))
    if r.name=='ILE':patterns.append(('CB',['CA','CG1','CB','CG2'],['CB','CA','CG1','CG2']))
    for center,tnames,vnames in patterns:
        inds=[d[n] for n in tnames];target=tor(tx,[td[n] for n in tnames]);v0=volume(tx,[td[n] for n in vnames]);before=volume(xyz,[d[n] for n in vnames])
        # Protect all chiral centers, not only the two previously flagged centers.
        chiral.addTorsion(*inds,[target]);chiral_targets.append({'chain':r.chain.id,'position':int(r.id),'resname':r.name,'center':center,'torsion_atoms':tnames,'theta0_rad':target,'volume_atoms':vnames,'expected_sign':1 if v0>0 else -1,'initial_sign_correct':v0*before>0})
sys.addForce(chiral)
peptide=CustomTorsionForce('komega*(1+cos(theta))');peptide.addGlobalParameter('komega',200)
omega_targets=[]
for r in res:
    c,n=r.chain.id,int(r.id)
    if (c,n+1) not in idx:continue
    nxt=next(rr for rr in res if rr.chain.id==c and int(rr.id)==n+1)
    if nxt.name=='PRO':continue
    # Restrain only QC-repair windows, including the inherited nonproline cis-like junction.
    if not(local(c,n) or local(c,n+1)):continue
    inds=[idx[c,n]['CA'],idx[c,n]['C'],idx[c,n+1]['N'],idx[c,n+1]['CA']]
    peptide.addTorsion(*inds,[]);omega_targets.append({'chain':c,'position':n,'next_position':n+1,'initial_omega_deg':math.degrees(tor(xyz,inds))})
sys.addForce(peptide)
(OUT/'modeling_restraints.json').write_text(json.dumps({'method':'Temporary geometric restraints to cross stereochemical/peptide barriers during static preparation; not MD or equilibrium sampling','local_windows':windows,'chiral_targets':chiral_targets,'trans_peptide_targets':omega_targets,'adaptation_note':'Includes conversion of parent L107-L108 cis-like non-proline geometry to a modeled trans junction. Original coordinates retained separately; this is not an experimental correction.'},indent=2)+'\n')
integ=VerletIntegrator(.002*unit.picoseconds);ctx=Context(sys,integ,Platform.getPlatformByName('CPU'),{'Threads':'4'});ctx.setPositions(p.positions)
stages=[]
for stage,kchi,komega,cap in [('repair_1',500,200,500),('repair_2',2000,1000,1000),('release_geometric_bias',0,0,500)]:
    print(f'STAGE {stage} max_iterations={cap} kchi={kchi} komega={komega}',flush=True)
    ctx.setParameter('kchi',kchi);ctx.setParameter('komega',komega)
    LocalEnergyMinimizer.minimize(ctx,20*unit.kilojoule_per_mole/unit.nanometer,cap)
    st=ctx.getState(getPositions=True,getEnergy=True);v=np.asarray(st.getPositions().value_in_unit(unit.nanometer))
    flags=[]
    for t in chiral_targets:
        d=idx[t['chain'],t['position']];vol=volume(v,[d[a] for a in t['volume_atoms']]);
        if vol*t['expected_sign']<=0:flags.append({'chain':t['chain'],'position':t['position'],'center':t['center']})
    omegas=[]
    for t in omega_targets:
        c,n=t['chain'],t['position'];inds=[idx[c,n]['CA'],idx[c,n]['C'],idx[c,n+1]['N'],idx[c,n+1]['CA']];deg=math.degrees(tor(v,inds))
        if 180-abs(deg)>30:omegas.append({**t,'omega_deg':deg})
    record={'stage':stage,'energy_kJ_mol_includes_restraints':st.getPotentialEnergy().value_in_unit(unit.kilojoule_per_mole),'chirality_flags':flags,'repair_window_nontrans_flags':omegas,'cap':cap}
    stages.append(record)
    with (OUT/(stage+'_with_H.pdb')).open('w') as h:PDBFile.writeFile(p.topology,st.getPositions(),h,keepIds=True)
    print(json.dumps(record),flush=True)
# Always save actual final output, even if QC fails. Do not label as accepted without independent QC.
final=ctx.getState(getPositions=True)
with (OUT/'W1_stereo_repaired_with_H.pdb').open('w') as h:PDBFile.writeFile(p.topology,final.getPositions(),h,keepIds=True)
heavy=Modeller(p.topology,final.getPositions());heavy.delete([a for a in heavy.topology.atoms() if a.element.symbol=='H'])
with (OUT/'W1_stereo_repaired_heavy_atoms.pdb').open('w') as h:PDBFile.writeFile(heavy.topology,heavy.positions,h,keepIds=True)
(OUT/'preparation_system.xml').write_text(XmlSerializer.serialize(sys))
log={'status':'EXECUTED_STATIC_REPAIR_REQUIRES_INDEPENDENT_QC','seed':42819,'stages':stages,'elapsed_seconds':time.monotonic()-start,'dynamics_steps':0,'production_ready':False,'temporary_protonation':'Inherited preparation-only fixed hydrogen assignment; no pH-dependent interpretation','modeling_adaptations':['Loop stereochemical restraints','Trans-peptide restraints in named local windows including source L107-L108','Backbone position restraints outside local windows','Final minimization with geometric bias released; positional restraints retained']}
(OUT/'repair_log.json').write_text(json.dumps(log,indent=2)+'\n')
print(json.dumps(log,indent=2),flush=True)
