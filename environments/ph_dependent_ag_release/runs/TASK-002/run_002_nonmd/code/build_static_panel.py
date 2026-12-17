"""Prepare verified 9T46 fixed static panel; never runs dynamics."""
from pathlib import Path
import csv,datetime,hashlib,json,sys,random,copy,urllib.request,contextlib
import numpy as np
B=Path('.');RUN='run_002_nonmd'
S=B/'src/TASK-002'/RUN;R=B/'runs/TASK-002'/RUN;O=B/'results/TASK-002'/RUN;C=B/'config/tasks/TASK-002'/RUN
for p in [S,R,O,C,R/'prepared',R/'logs']:p.mkdir(parents=True,exist_ok=True)
sys.path.insert(0,str(S/'tooling/python_deps'))
sys.path.append(str(B/'src/TASK-001/run_001_final/tooling/annotation_env/lib/python3.12/site-packages'))
from Bio.PDB import MMCIFParser,PDBIO,Select
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from abnumber import Chain
from pdbfixer import PDBFixer
import openmm as mm
from openmm import unit as u
from openmm.app import Topology,PDBFile
from openmm.app import element
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def writecsv(p,rows):
 with p.open('w',newline='') as f:w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
p=R/'inputs/9T46_authoritative.cif';d=MMCIF2Dict(str(p));assert d['_entry.id']==['9T46']
entities=dict(zip(d['_entity.id'],d['_entity.pdbx_description']))
assert '40G5c' in entities['1'] and 'Heavy' in entities['1'] and '40G5c' in entities['2'] and 'Light' in entities['2']
seqs={ch:seq.replace('\n','').replace(' ','') for ch,seq in zip(d['_entity_poly.pdbx_strand_id'],d['_entity_poly.pdbx_seq_one_letter_code_can']) if ch in ['H','L']}
# Official constant-domain numbering documentation only, never case-study publications/results.
numbering_docs=[]
for fname,url in [('IGHG_constant_numbering.html','https://www.imgt.org/IMGTScientificChart/Numbering/Hu_IGHGnber.html'),('IGKC_constant_numbering.html','https://www.imgt.org/IMGTScientificChart/Numbering/Hu_IGKCnber.html')]:
 dest=R/'inputs'/fname
 if not dest.exists():dest.write_bytes(urllib.request.urlopen(url,timeout=90).read())
 numbering_docs.append({'url':url,'path':str(dest),'sha256':sha(dest)})
# Full residue correspondence from deposited scheme, not guessed coordinate offsets.
keys=['asym_id','entity_id','seq_id','mon_id','auth_seq_num','pdb_strand_id','pdb_ins_code']
scheme=[dict(zip(keys,v)) for v in zip(*[d['_pdbx_poly_seq_scheme.'+k] for k in keys])]
auth={}
for row in scheme:
 if row['pdb_strand_id'] not in ['H','L'] or row['auth_seq_num'] in ['?','.']:continue
 ch=row['pdb_strand_id'];poly=int(row['seq_id']);auth[(ch,poly)]=(int(row['auth_seq_num']),'' if row['pdb_ins_code'] in ['?','.'] else row['pdb_ins_code'])
numbering=[];maps={};regions={};framework={};loop_poly={}
for ch in ['H','L']:
 c=Chain(seqs[ch],scheme='kabat',cdr_definition='kabat',name=ch,use_anarcii=True,anarcii_args={'cpu':True,'ncpu':2,'mode':'accuracy'})
 numbered=list(c);start=seqs[ch].index(c.seq);regmap={str(pos):reg for reg,items in c.regions.items() for pos in items}
 maps[ch]={};framework[ch]=[]
 for i,(pos,aa) in enumerate(numbered,start+1):
  region=regmap[str(pos)];poly=i;assert seqs[ch][poly-1]==aa
  coord,ins=auth[(ch,poly)];label=str(pos);maps[ch][label]=(poly,coord,ins,aa,'Kabat variable')
  numbering.append({'chain':ch,'polymer_index':poly,'coordinate_number':coord,'coordinate_insertion_code':ins,'amino_acid':aa,'label':label,'scheme':'Kabat variable','region':region})
  if region.startswith('FR'):framework[ch].append(poly)
  else:loop_poly.setdefault(ch+region,[]).append(poly)
 # Heavy CH1 is EU 118 onwards; light constant region is Kabat/EU 108 onwards.
 constant_start=118 if ch=='H' else 108;tail_start=start+len(c.seq)
 expected_anchor='ASTK' if ch=='H' else 'RTVA';assert c.tail.startswith(expected_anchor)
 for i,aa in enumerate(c.tail):
  label=ch+str(constant_start+i);poly=tail_start+i+1
  coord,ins=auth.get((ch,poly),(None,''));source='EU heavy constant' if ch=='H' else 'Kabat/EU light constant'
  maps[ch][label]=(poly,coord,ins,aa,source)
  numbering.append({'chain':ch,'polymer_index':poly,'coordinate_number':coord,'coordinate_insertion_code':ins,'amino_acid':aa,'label':label,'scheme':source,'region':'constant'})
writecsv(O/'residue_map.csv',numbering)
# Check every requested substitution and imposed-state site before mutation.
required=[('L','L89','T'),('L','L90','Q'),('L','L93','I'),('L','L55','E'),('L','L161','E'),('L','L189','H'),('H','H10','E'),('H','H152','E'),('H','H168','H')]
site_rows=[]
for ch,label,aa in required:
 poly,coord,ins,actual,scheme_name=maps[ch][label];assert actual==aa and coord is not None,(label,actual)
 site_rows.append({'chain':ch,'task_label':label,'expected_parent':aa,'observed_parent':actual,'polymer_index':poly,'coordinate_number':coord,'insertion_code':ins,'numbering_convention':scheme_name,'identity_verified':True})
writecsv(O/'site_validation.csv',site_rows)
model=MMCIFParser(QUIET=True).get_structure('9T46',str(p))[0]
class FabSelect(Select):
 def accept_chain(self,ch):return ch.id in ['H','L']
 def accept_residue(self,res):return res.id[0]==' '
 def accept_atom(self,a):
  obj=a.parent[a.name]
  return not obj.is_disordered() or a.get_altloc()==obj.selected_child.get_altloc()
raw=R/'inputs/parent_Fab_observed.pdb'
if not raw.exists():
 io=PDBIO();io.set_structure(model);io.save(str(raw),FabSelect())
# Never invent unresolved H221-224 or their missing interchain disulfide.
observed={ch:[res for res in model[ch] if res.id[0]==' '] for ch in ['H','L']}
policy={'scope':'Correct-target fixed-panel static preparation, no dynamics; original MD task remains incomplete','new_MD_steps':0,'source':{'url':'https://files.rcsb.org/download/9T46.cif','path':str(p),'sha256':sha(p),'entity_descriptions':entities},'numbering':'ANARCII/AbNumber Kabat variable domains; heavy constant EU anchored CH1 A118; light constant Kabat/EU anchored R108, from official IMGT correspondence tables. No nearest-residue substitution.','numbering_documents':numbering_docs,'fragment_boundaries':{'H':[observed['H'][0].id[1],observed['H'][-1].id[1]],'L':[observed['L'][0].id[1],observed['L'][-1].id[1]]},'unresolved_tail':'Deposited H221-224 are unobserved and are not rebuilt in this static observed-fragment adaptation. Possible native interchain connectivity involving missing H222 is not asserted. The four observed intrachain disulfides are preserved.','terminal_treatment':'Explicit NHE carboxamide appended at each observed C terminus as residue 500. Not methylamide. OXT removed when capping.','repair':'PDBFixer necessary missing atoms/fixed sidechain substitutions only; missing residues disabled. Save all reconstruction changes.','analysis_definition':'Formal standard Kabat loops as an explicitly labeled alternative; input-only loop atom specification remains absent. No exact clustering comparability is claimed.','static_relaxation':'Will be recorded separately; no integrator stepping permitted.','original_artifacts':'All imported incorrect-target systems remain untouched.'}
(C/'protocol.json').write_text(json.dumps(policy,indent=2)+'\n')
(C/'metric_selections.json').write_text(json.dumps({'framework_polymer_indices':framework,'CDR_polymer_indices':loop_poly,'atom_selection':'N, CA, C, O for backbone; separate fixed CA core geometry descriptors','status':'NONMD_ALTERNATIVE_KABAT_NOT_INPUT_SPEC_EXACT'},indent=2)+'\n')
MUT={'parent':[],'T89D':[('L89','T','D')],'Q90E':[('L90','Q','E')],'I93H':[('L93','I','H')],'Q90E_I93H':[('L90','Q','E'),('L93','I','H')]}
three={v:k for k,v in AA.items()}
traces=[];built=[]
def capped(top,positions):
 new=Topology();out=[];mapping={};caps=[]
 xyz=positions.value_in_unit(u.nanometer)
 for chain in top.chains():
  nc=new.addChain(chain.id);last=None;last_atoms={}
  for res in chain.residues():
   nr=new.addResidue(res.name,nc,id=res.id,insertionCode=res.insertionCode);last=nr;last_atoms={}
   for a in res.atoms():
    if a.name=='OXT':continue
    na=new.addAtom(a.name,a.element,nr);mapping[a]=na;last_atoms[a.name]=na;out.append(xyz[a.index])
  # Trigonal planar carbonyl C--NH2 cap. Existing coordinates are unchanged.
  pts={a.name:xyz[a.index] for a in list(chain.residues())[-1].atoms()};cc=pts['C'];ca=pts['CA'];oo=pts['O']
  v1=(ca-cc)/np.linalg.norm(ca-cc);v2=(oo-cc)/np.linalg.norm(oo-cc);direction=-(v1+v2);direction/=np.linalg.norm(direction)
  nn=cc+.1335*direction;normal=np.cross(v1,v2);normal/=np.linalg.norm(normal);side=np.cross(normal,-direction);side/=np.linalg.norm(side)
  nr=new.addResidue('NHE',nc,id='500');N=new.addAtom('N',element.nitrogen,nr);out.append(nn)
  for name,sign in [('HN1',1),('HN2',-1)]:
   H=new.addAtom(name,element.hydrogen,nr);out.append(nn+.101*(-.5*(-direction)+sign*np.sqrt(3)/2*side));new.addBond(N,H)
  caps.append((last_atoms['C'],N))
 for a,z in top.bonds():
  if a in mapping and z in mapping:new.addBond(mapping[a],mapping[z])
 for a,z in caps:new.addBond(a,z)
 return new,np.array(out)*u.nanometer
for k,mutations in MUT.items():
 dest=R/'prepared'/k;dest.mkdir(exist_ok=True)
 pdb=dest/'capped_heavy.pdb'
 if pdb.exists():
  built.append({'member':k,'path':str(pdb),'sha256':sha(pdb),'reused':True});continue
 fixer=PDBFixer(filename=str(raw));fixer.findMissingResidues();fixer.missingResidues={}
 requests=[]
 for label,fr,to in mutations:
  poly,coord,ins,aa,numbering_name=maps['L'][label];assert not ins and aa==fr
  actual=next(res for res in fixer.topology.residues() if res.chain.id=='L' and res.id==str(coord));assert actual.name==three[fr]
  requests.append(three[fr]+'-'+str(coord)+'-'+three[to]);traces.append({'member':k,'task_label':label,'polymer_index':poly,'coordinate_number':coord,'from':fr,'to':to,'identity_checked':True})
 if requests:fixer.applyMutations(requests,'L')
 fixer.findMissingAtoms();missing={str(res.chain.id)+res.id:[a.name for a in atoms] for res,atoms in fixer.missingAtoms.items()}
 fixer.addMissingAtoms(seed=73291)
 top,pos=capped(fixer.topology,fixer.positions)
 with pdb.open('w') as f:PDBFile.writeFile(top,pos,f,keepIds=True)
 expected={ch:''.join(AA[res.resname] for res in observed[ch]) for ch in ['H','L']}
 for label,fr,to in mutations:
  poly,coord,ins,aa,numbering_name=maps['L'][label];ix=next(i for i,res in enumerate(observed['L']) if res.id[1]==coord and res.id[2].strip()==ins)
  assert expected['L'][ix]==fr;expected['L']=expected['L'][:ix]+to+expected['L'][ix+1:]
 actual={ch.id:''.join(AA[res.name] for res in ch.residues() if res.name!='NHE') for ch in top.chains()}
 assert expected==actual
 ss=[(a.residue.chain.id,a.residue.id,z.residue.chain.id,z.residue.id) for a,z in top.bonds() if a.name==z.name=='SG'];assert len(ss)==4,ss
 record={'member':k,'path':str(pdb),'sha256':sha(pdb),'mutations':requests,'missing_atoms_rebuilt':missing,'disulfides':ss,'sequences':actual,'NHE_caps':sum(res.name=='NHE' for res in top.residues()),'new_MD_steps':0}
 (dest/'preparation.json').write_text(json.dumps(record,indent=2)+'\n');built.append(record)
 assert record['NHE_caps']==2
writecsv(O/'mutation_trace.csv',traces)
(O/'panel_sequences.fasta').write_text(''.join('>'+v['member']+'_'+ch+'\n'+seq+'\n' for v in built for ch,seq in v.get('sequences',{}).items()))
(C/'input_manifest.json').write_text(json.dumps({'source_sha256':sha(p),'source_path':str(p),'observed_parent':str(raw),'entities_verified':{'H':entities['1'],'L':entities['2']},'removed_epitope_chain':'P','original_full_polymer_sequences':seqs,'mapping_csv':str(O/'residue_map.csv'),'site_validation_csv':str(O/'site_validation.csv'),'fragment_adaptations':policy['unresolved_tail']},indent=2)+'\n')
(C/'run_manifest.json').write_text(json.dumps({'run_id':RUN,'original_task_status':'INCOMPLETE','static_preparation_stage':'BUILT_VERIFIED_PANEL','new_MD_steps':0,'members':built,'approved_changes':['Retrieve correct 9T46 and prepare separate static panel','Install Gemmi 0.7.5 and PROPKA 3.5.1 only in task-local tooling'],'numbering_implementation':'retained AbNumber 0.4.4 / ANARCII 2.0.8, CPU','no_publication_or_reference_results_used':True},indent=2)+'\n')
print(json.dumps({'site_validation':site_rows,'members':built,'protocol':str(C/'protocol.json')},indent=2))
