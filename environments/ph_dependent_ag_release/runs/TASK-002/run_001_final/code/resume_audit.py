"""Audit imported Task 002 without executing invalid-target simulations."""
from pathlib import Path
import collections,csv,datetime,hashlib,json,os,re,subprocess
import numpy as np
B=Path('.');RUN='run_20261125T095500Z'
R=B/'runs/TASK-002'/RUN;O=B/'results/TASK-002'/RUN
D=R/'resume_audit_20261203';D.mkdir(exist_ok=False)
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
manifest=json.loads((B/'config/tasks/TASK-002'/RUN/'run_manifest.json').read_text())
checks=[]
for name,info in manifest['artifacts'].items():
 if 'sha256' not in info:continue
 p=O/name
 checks.append({'path':str(p),'expected_sha256':info['sha256'],'actual_sha256':sha(p) if p.is_file() else None,'match':sha(p)==info['sha256'] if p.is_file() else False})
(D/'artifact_integrity.json').write_text(json.dumps(checks,indent=2)+'\n')
logs=[];records=[]
for root in [R,O]:
 for p in sorted(root.rglob('*')):
  if not p.is_file() or D in p.parents:continue
  if p.suffix in ['.log','.out'] or p.name=='cph_out':
   lines=p.read_text(errors='replace').splitlines();hits=[{'line':i+1,'text':x[:500]} for i,x in enumerate(lines) if re.search(r'Fatal error|Segmentation fault|Traceback|DIVERGED|nan|FAILED|ERROR:|vlimit exceeded|converged to|did not converge|Finished mdrun',x,re.I)]
   logs.append({'path':str(p),'sha256':sha(p),'lines_read':len(lines),'hit_count':len(hits),'first_hits':hits[:4],'last_hits':hits[-4:]})
  elif p.suffix=='.json':
   try:
    obj=json.loads(p.read_text());records.append({'path':str(p),'sha256':sha(p),'parse_ok':True,'keys':list(obj) if isinstance(obj,dict) else None})
   except Exception as e:records.append({'path':str(p),'parse_ok':False,'error':str(e)})
(D/'evidence_audit.json').write_text(json.dumps({'log_count':len(logs),'logs':logs,'json_record_count':len(records),'json_records':records},indent=2)+'\n')
identity=[]
T1=B/'runs/TASK-001/run_001_final/inputs'
for name in ['parent_HL.pdb','parent_sequences.fasta','fixed_sequences.fasta','sequence_edits.json']:
 p=R/'inputs'/name;other=T1/name
 identity.append({'filename':name,'task002_sha256':sha(p),'task001_sha256':sha(other),'byte_identical':p.read_bytes()==other.read_bytes()})
edit=json.loads((R/'inputs/sequence_edits.json').read_text())
def residues(p):
 out=collections.OrderedDict()
 for x in p.read_text().splitlines():
  if x.startswith('ATOM'):out.setdefault((x[21],x[22:26].strip(),x[26]),x[17:20].strip())
 return out
parent=residues(R/'inputs/parent_HL.pdb');panel=residues(R/'01_panel/parent.pdb')
assert parent==panel
# Verify the prepared parent backbone sequence remains the same antibody.
AA={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V','HIE':'H','HID':'H','HIP':'H','GLH':'E','ASH':'D','CYX':'C'}
input_seq={ch:''.join(AA[n] for (c,_,_),n in parent.items() if c==ch) for ch in ['L','H']}
lines=(R/'07_systems/parent_ph74/protein.gro').read_text().splitlines();ca=[]
for x in lines[2:-1]:
 if x[10:15].strip()=='CA':ca.append((int(x[:5]),AA.get(x[5:10].strip(),'?')))
def chain_atoms(path):
 atoms=[];section=None
 for line in path.read_text().splitlines():
  text=line.strip()
  if text.startswith('['):section=text.split(']')[0][1:].strip()
  elif section=='atoms' and text and not text.startswith((';','#')):atoms.append(text.split())
 return atoms
chainA=chain_atoms(R/'07_systems/parent_ph74/topol_Protein_chain_A.itp')
chainB=chain_atoms(R/'07_systems/parent_ph74/topol_Protein_chain_B.itp')
assert len(chainA)+len(chainB)==int(lines[1])
light=''.join(AA.get(a[3],'?') for a in chainA if a[4]=='CA')
heavy=''.join(AA.get(a[3],'?') for a in chainB if a[4]=='CA')
input_fasta={};name=None
for line in (R/'inputs/parent_sequences.fasta').read_text().splitlines():
 if line.startswith('>'):name=line[1:];input_fasta[name]=''
 elif name:input_fasta[name]+=line.strip()
identity_result={'required_task_accession':'9T46','supplied_edit_structure_id':edit.get('structure_id'),'input_comparison':identity,'stage1_panel_parent_matches_supplied_4NYL_parent':parent==panel,'prepared_parent_CA_sequences':{'L':light,'H':heavy},'prepared_parent_L_matches_supplied_coordinate_sequence':light==input_seq['L'],'prepared_parent_H_matches_supplied_coordinate_sequence':heavy==input_seq['H'],'prepared_parent_L_prefix_matches_supplied_parent':light[:100]==input_seq['L'][:100],'prepared_parent_H_prefix_matches_supplied_parent':heavy[:100]==input_seq['H'][:100],'supplied_polymer_L89_L90_L93':{str(n):input_fasta['L'][n-1] for n in [89,90,93]},'mutation_trace':json.loads((R/'01_panel/mutation_trace.json').read_text()),'conclusion':'No verified 9T46/40G5c starting system is present among these imported prepared panel systems. They were built from the Task 001 4NYL input. Existing numbers must not be reported as anti-CD3 task results.'}
(D/'identity_validation.json').write_text(json.dumps(identity_result,indent=2)+'\n')
counts=list(csv.DictReader((O/'cluster_counts.csv').open()));assign=list(csv.DictReader((O/'cluster_assignments.csv').open()));stability=list(csv.DictReader((O/'representative_stability.csv').open()));pdbs=sorted((O/'representatives_pdb').glob('*.pdb'))
npys=sorted(O.glob('*_cluster*_rep.npy'))
shapes=[{'file':p.name,'shape':list(np.load(p,mmap_mode='r').shape)} for p in sorted(O.glob('*_frames.npy'))]
steps=sorted(set(int(v['steps']) for v in stability))
assert len(stability)==len(pdbs)==len(npys)==sum(int(v['n_clusters']) for v in counts)
# Native long-attempt arrays are physical-state snapshots, not full engine checkpoints.
long=[]
for p in sorted(R.glob('08_long_metad*/*.npz')):
 with np.load(p) as a:
  long.append({'path':str(p),'keys':list(a.files),'step':int(a['step']) if 'step' in a else None,'has_engine_checkpoint':False,'native_rng_state_preserved':False,'note':'Do not equate coordinates/velocities/hills with a complete restartable OpenMM context.'})
observed={'system_count':len(counts),'assignment_rows':len(assign),'representative_pdb_count':len(pdbs),'representative_array_count':len(npys),'stability_rows':len(stability),'stability_step_counts':steps,'stability_ns_per_rep_at_2fs':[n*.002/1000 for n in steps],'required_stability_ns_per_rep':200,'frame_array_shapes':shapes,'declared_code_metad_steps_per_replica':50000,'code_metad_ns_per_replica':50000*.002/1000,'code_pooled_metad_ns_per_system':6*50000*.002/1000,'historical_sampling_ns_column':sorted(set(v['sampling_ns'] for v in counts)),'duration_discrepancy_note':'The saved 0.72 ns label does not agree with final_pipeline.py: six 50000-step replicas at 2 fs = 0.6 ns, excluding 2000-step equilibration per replica. Retain original labels as evidence, not corrected production results.','long_attempt_snapshots':long,'mandatory_remaining':['100 ns parental CpHMD at each pH on the correct antibody with state/transition histories','verified charge registry on correct residue mapping','true six-replica well-tempered bias exchange, 1000 ns per replica per system/condition with specified sin/cos psi features','matched primary clustering after variable-domain alignment','200 ns unbiased MD per selected representative','orientations from combined unbiased representative trajectories with correlation-aware uncertainty'],'input_dialog':'Timed out without an answer. No authorization to retrieve/rebuild replacements was supplied.'}
(D/'endpoint_validation.json').write_text(json.dumps(observed,indent=2)+'\n')
# Read-only runtime capability test: do not launch a scientific job on the wrong antibody.
probe="import openmm as mm,json; print(json.dumps({'version':mm.__version__,'platforms':[mm.Platform.getPlatform(i).getName() for i in range(mm.Platform.getNumPlatforms())]})); mm.Platform.getPlatformByName('CUDA')"
env=os.environ.copy();env.pop('PYTHONPATH',None)
p=subprocess.run(['<python-env>/bin/python','-I','-c',probe],env=env,capture_output=True,text=True,timeout=60)
(D/'openmm_runtime.stdout.log').write_text(p.stdout);(D/'openmm_runtime.stderr.log').write_text(p.stderr)
(D/'runtime_validation.json').write_text(json.dumps({'command':['<python-env>/bin/python','-I','-c',probe],'returncode':p.returncode,'scope':'Check original CUDA-required scripts against the existing local runtime, not a new simulation','stdout':p.stdout,'stderr':p.stderr,'alternatives':'CPU/OpenCL platforms exist; this does not resolve the wrong molecular identity. No package changes made.'},indent=2)+'\n')
summary={'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'status':'INCOMPLETE','stop_reason':'NEEDS_INPUT: imported prepared systems are the wrong antibody; no verified allowed continuation checkpoint','infrastructure_issue_separate':'Original CUDA scripts also cannot run against the probed local OpenMM installation; platform absent. This is not the reason for molecular-identity rejection.','hash_matches':sum(x['match'] for x in checks),'hash_entries':len(checks),'mismatches':[v for v in checks if not v['match']],'representatives_verified':len(pdbs),'new_MD_executed':False,'logs_read':len(logs),'json_records_read':len(records)}
(D/'verification.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2));print(json.dumps(identity_result,indent=2));print(json.dumps(observed,indent=2))
