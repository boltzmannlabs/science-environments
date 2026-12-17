"""Assemble non-MD comparison from verified static structures; no trajectories invented."""
from pathlib import Path
import contextlib,csv,datetime,hashlib,json,logging,math,os,shutil,sys
import numpy as np
from scipy.spatial import cKDTree
from Bio.SVDSuperimposer import SVDSuperimposer
import openmm as mm
from openmm import unit as u
from openmm.app import PDBFile
B=Path('.');RUN='run_002_nonmd';S=B/'src/TASK-002'/RUN;R=B/'runs/TASK-002'/RUN;O=B/'results/TASK-002'/RUN;C=B/'config/tasks/TASK-002'/RUN
sys.path.insert(0,str(S/'tooling/python_deps'))
from propka.run import single
for d in [O,R/'pka_fixed_scaffold']:d.mkdir(parents=True,exist_ok=True)
assert not (O/'verification.json').exists(),'Do not silently repeat a completed pass'
MEMBERS=['parent','T89D','Q90E','I93H','Q90E_I93H'];COND=['ph74','ph50']
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def csvout(name,rows):
 with (O/name).open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def coords(path):
 p=PDBFile(str(path));x=np.asarray(p.positions.value_in_unit(u.angstrom));atoms={(a.residue.chain.id,int(a.residue.id),a.name):a for a in p.topology.atoms() if a.residue.chain.id in ['H','L']}
 return p,x,atoms
mapping=list(csv.DictReader((O/'residue_map.csv').open()));poly={(x['chain'],int(x['polymer_index'])):int(x['coordinate_number']) for x in mapping if x['coordinate_number']}
select=json.loads((C/'metric_selections.json').read_text());fw_keys=[(ch,poly[(ch,i)],name) for ch,ids in select['framework_polymer_indices'].items() for i in ids for name in ['N','CA','C','O']]
loop_keys=[(key[0],poly[(key[0],i)],name) for key,ids in select['CDR_polymer_indices'].items() for i in ids for name in ['N','CA','C','O']]
loop3={ch:[(ch,poly[(ch,i)],name) for i in select['CDR_polymer_indices'][ch+'CDR3'] for name in ['N','CA','C','O']] for ch in ['H','L']}
ca_keys={ch:[(ch,poly[(ch,i)],'CA') for i in select['framework_polymer_indices'][ch]] for ch in ['H','L']}
parent_path=R/'inputs/parent_Fab_observed.pdb';ref,refxyz,refatoms=coords(parent_path)
reference_fw=np.array([refxyz[refatoms[k].index] for k in fw_keys])
def fit(x,y):
 mx=x.mean(0);my=y.mean(0);U,s,Vt=np.linalg.svd((x-mx).T@(y-my));D=np.eye(3);D[-1,-1]=np.linalg.det(U@Vt);rot=U@D@Vt
 transformed=(x-mx)@rot+my
 independent=SVDSuperimposer();independent.set(y,x);independent.run();rr,tt=independent.get_rotran();assert np.max(np.abs(x@rr+tt-transformed))<1e-6
 return rot,my-mx@rot

def core_frame(points,ref_frame=None):
 center=points.mean(0);U,s,Vt=np.linalg.svd(points-center);e1=Vt[0].copy();e3=Vt[2].copy()
 if ref_frame is None:
  if np.dot(e1,points[-1]-points[0])<0:e1=-e1
  normal=np.cross(points[len(points)//2]-points[0],points[-1]-points[0])
  if np.dot(e3,normal)<0:e3=-e3
 else:
  if np.dot(e1,ref_frame[1][0])<0:e1=-e1
  if np.dot(e3,ref_frame[1][2])<0:e3=-e3
 e2=np.cross(e3,e1);e2/=np.linalg.norm(e2);e1=np.cross(e2,e3);e1/=np.linalg.norm(e1)
 return center,np.array([e1,e2,e3])
ref_frames={ch:core_frame(np.array([refxyz[refatoms[k].index] for k in ca_keys[ch]])) for ch in ['H','L']}
def geom(path):
 p,x,a=coords(path);rot,shift=fit(np.array([x[a[k].index] for k in fw_keys]),reference_fw);x=x@rot+shift
 rms=float(np.sqrt(np.mean([np.sum((x[a[k].index]-refxyz[refatoms[k].index])**2) for k in loop_keys])))
 com={}
 for ch in ['H','L']:
  masses=np.array([{'N':14.0067,'CA':12.0107,'C':12.0107,'O':15.9994}[k[2]] for k in loop3[ch]])
  com[ch]=np.average(np.array([x[a[k].index] for k in loop3[ch]]),axis=0,weights=masses)
 frames={ch:core_frame(np.array([x[a[k].index] for k in ca_keys[ch]]),ref_frames[ch]) for ch in ['H','L']}
 h,H=frames['H'];l,L=frames['L'];dc=float(np.linalg.norm(l-h));axis=(l-h)/dc
 ph=H[2]-np.dot(H[2],axis)*axis;pl=L[2]-np.dot(L[2],axis)*axis;ph/=np.linalg.norm(ph);pl/=np.linalg.norm(pl)
 angle=lambda z,v:float(np.degrees(np.arccos(np.clip(np.dot(z,v),-1,1))))
 values={'CDR_backbone_RMSD_to_parent_A':rms,'HCDR3_LCDR3_backbone_COM_distance_A':float(np.linalg.norm(com['H']-com['L'])),'custom_static_vHL_deg':float(np.degrees(np.arctan2(np.dot(axis,np.cross(ph,pl)),np.dot(ph,pl)))),'custom_static_vHC1_deg':angle(H[0],axis),'custom_static_vLC1_deg':angle(L[0],-axis),'custom_static_vHC2_deg':angle(H[1],axis),'custom_static_vLC2_deg':angle(L[1],-axis),'custom_static_dc_A':dc}
 # Heavy-atom proximity screen excludes 1-2 and 1-3 bonded pairs. Not MolProbity.
 atomlist=list(p.topology.atoms());heavy=[z.index for z in atomlist if z.element.symbol!='H'];adj={z.index:set() for z in atomlist}
 for aa,zz in p.topology.bonds():adj[aa.index].add(zz.index);adj[zz.index].add(aa.index)
 close=[]
 for ii,jj in cKDTree(np.asarray(p.positions.value_in_unit(u.angstrom))[heavy]).query_pairs(1.2):
  i,j=heavy[ii],heavy[jj]
  if j in adj[i] or any(j in adj[z] for z in adj[i]):continue
  close.append((i,j))
 inverted=[]
 for key,atom in a.items():
  ch,n,name=key
  if name!='CA' or (ch,n,'CB') not in a or (ch,n,'CB') not in refatoms:continue
  ks=[(ch,n,z) for z in ['N','C','CB']]
  if not all(k in a and k in refatoms for k in ks):continue
  native=np.linalg.det(np.array([x[a[k].index]-x[atom.index] for k in ks]));rvalue=np.linalg.det(np.array([refxyz[refatoms[k].index]-refxyz[refatoms[(ch,n,'CA')].index] for k in ks]))
  if native*rvalue<0:inverted.append(ch+str(n))
 values['heavy_atom_proximity_pairs_under_1_2A_excluding_1_2_and_1_3']=len(close);values['CA_chirality_sign_changes_from_deposited_parent']=len(inverted);values['chirality_changed_residues']=';'.join(inverted)
 return values
geometry_policy={'scope':'Single-structure geometry only; never orientation-ensemble means or cluster counts','loop_selection':'All six standard Kabat CDR backbone N/CA/C/O selections; explicitly alternative to the missing input-only loop specification','alignment':'Joint H/L variable-domain framework backbone Kabsch fit; cross-checked against Biopython SVDSuperimposer','COM':'Backbone masses N=14.0067, C/CA=12.0107, O=15.9994','custom_orientation':'CA-framework PCA frames with fixed parent-referenced axis signs and right-handed cross product. dc is centroid distance. vHL is the signed torsion of the two plane normals around H-to-L centroid axis; four tilt angles use first/second frame axes and directed H-to-L / L-to-H center vectors. These are declared custom static descriptors, not an ABangle implementation or the requested unbiased-ensemble result.','input_spec_status':'COMPARABILITY_UNRESOLVED for exact task loop/feature definitions','backbone_frame_keys':fw_keys,'loop_keys':loop_keys,'new_MD_steps':0}
(C/'static_analysis_protocol.json').write_text(json.dumps(geometry_policy,indent=2)+'\n')
# Fixed-scaffold models form the matched non-MD pKa comparison; minimized branches are diagnostics only.
scaffolds={m:R/('prepared_isosteric' if m in ['Q90E','Q90E_I93H'] else 'prepared')/m/'capped_heavy.pdb' for m in MEMBERS}
static_rows=[]
for m,path in scaffolds.items():static_rows.append({'member':m,'model_label':'fixed_scaffold_no_pH_ensemble','source_path':str(path),**geom(path),'sampling_status':'ONE_STATIC_STRUCTURE_NO_DISTRIBUTION'})
csvout('fixed_scaffold_geometry.csv',static_rows)
# Select preparation branches by the recorded reconstruction/recovery procedure, never by energy ranking.
branches={}
for m in MEMBERS:
 for cond in COND:
  name=f'{m}_{cond}'
  if m=='parent':d=R/'systems_v3_centered'/name
  elif m in ['Q90E','Q90E_I93H']:d=R/'systems_v6_isosteric_double'/name
  else:d=R/'systems_v4_atomic'/name
  if name=='Q90E_ph74':d=R/'systems_v8_ion_relaxation'/name
  assert (d/'verification.json').is_file();branches[(m,cond)]=d
preparation=[];min_geom=[];registry=[]
for (m,cond),d in branches.items():
 rec=json.loads((d/'verification.json').read_text());assert rec['new_MD_steps']==0 and rec['context_time_ps']==0 and rec['NHE_caps']==2
 protein=Path(rec.get('protein_coordinate_path',d/'protein_minimized.pdb'));assert protein.stat().st_size>0
 prep={k:rec.get(k) for k in ['status','atoms','protein_atoms','water_residues','protein_charge_e','total_charge_e','initial_minimum_clearance_nm','final_preparation_energy_kJ_mol','max_force_kJ_mol_nm','full_minimization_convergence_asserted','NHE_caps','new_MD_steps']}
 preparation.append({'member':m,'condition':cond,'verification_path':str(d/'verification.json'),'precision':rec['platform']['Precision'],**prep,'warning':'Bounded preparation, not equilibrated; do not compare energy between different proton/ion compositions'})
 min_geom.append({'member':m,'condition':cond,'source_path':str(protein),**geom(protein),'sampling_status':'ONE_MINIMIZED_GEOMETRY_NOT_UNBIASED_ENSEMBLE','relaxation_comparability':'Supplemental reconstructions/ion treatment differ; not a matched conformational pH-effect estimate'})
 charge_source=d/'charge_registry.json'
 if not charge_source.exists():charge_source=Path(rec['source_verification']).parent/'charge_registry.json'
 for x in json.loads(charge_source.read_text()):registry.append(x)
 assert rec['initial_minimum_clearance_nm']>=1.5-1e-6 and abs(rec['total_charge_e'])<1e-4
csvout('preparation_summary.csv',preparation);csvout('static_minimized_geometry.csv',min_geom)
# Normalize registry columns, retaining every requested and observed charge assignment.
regkeys=sorted(set(k for row in registry for k in row))
with (O/'imposed_charge_registry.csv').open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=regkeys);w.writeheader();w.writerows(registry)
charge_compare=[]
for m in MEMBERS:
 a=next(x for x in preparation if x['member']==m and x['condition']=='ph74');z=next(x for x in preparation if x['member']==m and x['condition']=='ph50')
 charge_compare.append({'member':m,'protein_charge_ph74_e':a['protein_charge_e'],'protein_charge_ph50_e':z['protein_charge_e'],'acidic_minus_physiological_imposed_charge_e':z['protein_charge_e']-a['protein_charge_e'],'interpretation':'Verified imposed charge contrast, not titration occupancy or affinity'})
csvout('imposed_charge_comparison.csv',charge_compare)
# PROPKA on one matched fixed-scaffold geometry per member; analyze both pHs without re-running geometry.
pred=[];excluded=[];pka_provenance=[]
labels={('L',61):'L55',('L',166):'L161',('L',194):'L189',('H',10):'H10',('H',154):'H152',('H',170):'H168',('L',95):'L89',('L',96):'L90',('L',99):'L93'}
for m,path in scaffolds.items():
 d=R/'pka_fixed_scaffold'/m;d.mkdir(exist_ok=True);local=d/(m+'.pdb')
 if not local.exists():shutil.copy2(path,local)
 pka=d/(m+'.pka');log=d/'propka.log'
 if not pka.exists():
  cwd=Path.cwd()
  with log.open('w') as output,contextlib.redirect_stdout(output),contextlib.redirect_stderr(output):
   logging.basicConfig(stream=output,level=logging.WARNING,force=True);os.chdir(d)
   try:single(str(local),write_pka=True)
   finally:os.chdir(cwd)
 assert sha(path)==sha(local)
 p,xyz,atoms=coords(path);sskeys=set()
 for aa,zz in p.topology.bonds():
  if aa.name==zz.name=='SG':sskeys.update([(aa.residue.chain.id,int(aa.residue.id)),(zz.residue.chain.id,int(zz.residue.id))])
 summary=pka.read_text().split('SUMMARY OF THIS PREDICTION',1)[1].split('Free energy of',1)[0]
 for line in summary.splitlines():
  bits=line.split()
  if len(bits)<5:continue
  try:n=int(bits[1]);value=float(bits[3].rstrip('*'))
  except ValueError:continue
  aa,ch=bits[0],bits[2]
  if aa not in ['ASP','GLU','HIS','CYS','TYR','LYS','ARG','N+','C-']:continue
  if aa=='CYS' and (ch,n) in sskeys:
   excluded.append({'member':m,'chain':ch,'coordinate_number':n,'native_group':aa,'raw_PROPKA_value':value,'exclusion_reason':'Disulfide-bonded cysteine; native high pKa value is a sentinel, not a physical titration estimate'});continue
  for ph in [5.,7.4]:
   frac=float(1/(1+10**np.clip(ph-value,-100,100)));charge=frac-1 if aa in ['ASP','GLU','CYS','TYR','C-'] else frac
   pred.append({'member':m,'chain':ch,'coordinate_number':n,'task_label':labels.get((ch,n),''),'residue':aa,'model_pKa':value,'pH':ph,'independent_site_protonated_fraction':frac,'independent_site_mean_charge_e':charge,'evidence_stage':'STATIC_PROPKA_MODEL_NOT_CPHMD','geometry_basis':'Fixed scaffold; modeled sidechains; no solution ensemble','model_temperature_calibration':'Not established for 300 K'})
 pka_provenance.append({'member':m,'source':str(path),'source_sha256':sha(path),'native_pka':str(pka),'native_pka_sha256':sha(pka),'native_log':str(log)})
assert len(pka_provenance)==5 and pred
csvout('static_protonation_estimates.csv',pred);csvout('propka_disulfide_exclusions.csv',excluded)
# All six parental sites and each introduced titratable site must have an actual native prediction.
for m in MEMBERS:
 expected={('L',61),('L',166),('L',194),('H',10),('H',154),('H',170)}
 if m=='T89D':expected.add(('L',95))
 if 'Q90E' in m:expected.add(('L',96))
 if 'I93H' in m:expected.add(('L',99))
 assert expected.issubset({(x['chain'],x['coordinate_number']) for x in pred if x['member']==m}),m
selected=[x for x in pred if x['task_label']];csvout('task_site_static_protonation.csv',selected)
# No fictitious cluster counts or orientation distributions are produced.
stages=[{'stage':1,'task_requirement':'Verify/build correct panel','nonmd_result':'Executed: 9T46 H/L identities, numbering/site checks, five fixed variants, epitope removal','remaining_dynamic_requirement':'None in identity stage; missing H221-224 and exact loop specification remain limitations'}, {'stage':2,'task_requirement':'Prepare physical systems','nonmd_result':'Ten ff14SB/TIP3P capped, solvated and bounded-minimized states; native charge/cap/disulfide/clearance checks','remaining_dynamic_requirement':'Equilibration withheld; minimization convergence not asserted; terminal-tail and recovery adaptations retained'}, {'stage':3,'task_requirement':'100 ns parental CpHMD at each pH','nonmd_result':'Only static PROPKA estimates calculated; explicitly different method','remaining_dynamic_requirement':'Entire constant-pH sampling endpoint withheld by user'}, {'stage':4,'task_requirement':'Protonation registry','nonmd_result':'Task-imposed state map executed and native force-field charge sums verified','remaining_dynamic_requirement':'Sampling-derived parental registry unavailable without CpHMD'}, {'stage':5,'task_requirement':'Six-replica bias-exchange metadynamics','nonmd_result':'No substitute or fabricated ensemble','remaining_dynamic_requirement':'Entire enhanced-sampling endpoint withheld by user'}, {'stage':6,'task_requirement':'Conformational clusters','nonmd_result':'No valid correct-target trajectory ensemble; counts not calculated','remaining_dynamic_requirement':'Requires the requested sampled ensemble and exact loop specification'}, {'stage':7,'task_requirement':'200 ns representative stability','nonmd_result':'Not run; fixed-panel structures are not cluster representatives','remaining_dynamic_requirement':'Entire unbiased MD endpoint withheld by user'}, {'stage':8,'task_requirement':'Condition/orientation comparisons','nonmd_result':'Imposed-charge and static pKa comparisons plus declared custom single-model geometry only','remaining_dynamic_requirement':'Unbiased-ensemble orientation means/distributions/uncertainty unavailable'}]
csvout('stage_inventory.csv',stages)
summary={'run_id':RUN,'original_task_status':'INCOMPLETE_MD_WITHHELD_BY_USER','nonmd_pass_status':'EXECUTED_WITH_RECORDED_PREPARATION_AND_COMPARABILITY_LIMITS','new_MD_steps':0,'verified_members':5,'verified_condition_systems':len(branches),'numbered_sites_verified':9,'static_pKa_models':len(pka_provenance),'static_protonation_rows':len(pred),'task_site_protonation_rows':len(selected),'disulfide_groups_excluded':len(excluded),'fixed_scaffold_geometry_rows':len(static_rows),'minimized_geometry_rows':len(min_geom),'charge_comparison':charge_compare,'selected_preparation_paths':{m+'_'+c:str(d) for (m,c),d in branches.items()},'pka_provenance':pka_provenance,'primary_dynamic_cluster_counts_calculated':False,'primary_unbiased_orientation_ensemble_calculated':False,'preparation_energies_used_as_affinities':False}
(C/'evaluation_manifest.json').write_text(json.dumps(summary,indent=2)+'\n')
lines=['Task 002 non-MD evaluation','', 'The correct 9T46/40G5c static panel is prepared and evaluated. No new MD was run. The original MD-dependent task remains INCOMPLETE, now by explicit user scope rather than lack of the correct static target.','', 'Executed:','  Verified deposited H/L entity identities, removed epitope chain P, mapped nine requested sites and built the parent plus four exact variants. L89/L90/L93 map to coordinate residues 95/96/99. Heavy constant labels use documented EU correspondence; light variable labels use formal Kabat.','  Added explicit carboxamide caps (NHE force-field template; native PDB alias NH2), retained all four observed intrachain disulfides, prepared ten ff14SB/TIP3P states with 0.15 M NaCl and initial clearance at least 15 A, and executed bounded static minimization on the RTX 3060 through OpenCL. Context step count/time stayed zero.','  Verified each imposed task-site charge from native NonbondedForce parameters; all non-target assignments are frozen. These are mechanistic charge perturbations, not sampled titration.','  Ran PROPKA on five comparable fixed-scaffold models, then evaluated independent-site model fractions at pH 5.0 and 7.4. These are not the 100-ns CpHMD results, temperature-calibrated occupancies or affinity predictions.','  Exported static backbone/loop geometry and explicitly defined custom PCA-frame orientation descriptors. One model is not a distribution; these are not unbiased-ensemble means or ABangle outputs.','', 'Verified imposed acidic-minus-physiological protein charge contrasts (elementary charge):']
for row in charge_compare:lines.append(f"  {row['member']}: {row['acidic_minus_physiological_imposed_charge_e']:.0f}")
lines+=['','Preparation and comparability limitations:','  Observed fragments are H1-220 and L1-219. Deposited H221-224 are unresolved and were not invented; potential native interchain connectivity involving missing H222 remains unresolved. Caps are placed at the declared observed boundaries. This is an explicit construct adaptation.','  The input-only loop atom specification is absent. Standard Kabat loops and custom static frame geometry are labeled alternative definitions, not exact primary clustering comparability.','  The initial PDBFixer GLN-to-GLU repair placed OE2 within about 0.9 A of CG. Q90E-containing static copies were repaired by a documented isosteric mapping of deposited GLN NE2 to GLU OE2, preserving all other heavy coordinates. Original defective models and attempts remain.','  Repaired-atom branches used separately recorded double-precision minimization. A remaining Q90E physiological case had a short periodic chloride-water contact and received supplemental static ion-only then full minimization. Relaxation histories differ; minimized structures/energies are diagnostics, not a matched pH-effect estimate.','  Bounded 100-iteration minimizations do not establish full convergence or equilibration. Residual forces, local proximity counts and chirality-sign checks are exported without adding an arbitrary pass/fail scoring objective. Fixed-scaffold models, not differently relaxed models, underpin the pKa comparison.','  An interrupted command left empty outputs. Parent minimizations were not repeated; the acidic parent static state was recovered from saved rounded PDB coordinates and constraint projection, with its precision loss recorded. Other incomplete hydration/setup artifacts were rebuilt only after preserving the empty remnants. Atomic writes were then enabled.','  Earlier clearance-origin, position-container and cap-alias postprocessing failures remain in runs/. A finite whole-system energy increase in a mixed-precision trial was documented rather than converted into an invented result or affinity.','  Disulfide-associated native PROPKA sentinel values are excluded from physical pKa/fraction estimates and listed separately.','', 'Not calculated: primary conformational cluster counts, cluster populations/sampling curves from correct-target dynamics, physical parental titration histories, representative-trajectory stability, unbiased orientation distributions or production confidence intervals. No result from the imported wrong-target systems was reused as a 40G5c result.','', 'Main files: preparation_summary.csv, imposed_charge_comparison.csv, imposed_charge_registry.csv, static_protonation_estimates.csv, task_site_static_protonation.csv, fixed_scaffold_geometry.csv, static_minimized_geometry.csv, site_validation.csv, residue_map.csv and stage_inventory.csv.','', 'All imported data, task definitions and failed-attempt evidence are preserved. No publication/reference numerical outcomes were consulted; only authoritative structure data and numbering implementation/reference tables were used. No GitHub changes were made.']
(O/'report.md').write_text('\n'.join(lines)+'\n')
artifacts={str(p):sha(p) for root in [O,C] for p in root.rglob('*') if p.is_file() and p.name!='verification.json'}
summary['artifact_sha256']=artifacts;(O/'verification.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({k:v for k,v in summary.items() if k not in ['artifact_sha256','pka_provenance','selected_preparation_paths']},indent=2))
