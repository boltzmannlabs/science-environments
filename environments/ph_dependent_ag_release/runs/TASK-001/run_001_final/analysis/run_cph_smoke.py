"""Execute a 0.2 ps restrained W1 constant-pH smoke test, not production."""
from pathlib import Path
import re,os,json,subprocess,time,argparse
from Bio import SeqIO
from Bio.Data.PDBData import protein_letters_3to1
R=Path(__file__).resolve().parents[1];D=R/'software_validation/cph_w1_smoke';G=R/'tooling/gromacs_cph_install/bin/gmx'
a=argparse.ArgumentParser();a.add_argument('--from-step',type=int,default=1);start_step=a.parse_args().from_step
E=os.environ.copy();E.update({'OMP_NUM_THREADS':'4','OPENBLAS_NUM_THREADS':'4','MKL_NUM_THREADS':'1','PATH':str(G.parent)+os.pathsep+E.get('PATH','')})
fixed={x.id:str(x.seq) for x in SeqIO.parse(R/'inputs/fixed_sequences.fasta','fasta')}
renames={'ASPT':'D','GLUT':'E','HSPT':'H','LYST':'K','CYS2':'C'};ss=[];residue_maps=[]
for ch,start,end in [('L',2,212),('H',1,219)]:
    atoms={};bonds=[];sec=None
    for line in (D/('topol_Protein_chain_'+ch+'.itp')).read_text().splitlines():
        line=line.split(';')[0].strip()
        if line.startswith('['):sec=line.strip('[] ').strip();continue
        fields=line.split()
        if not fields or line.startswith('#'):continue
        if sec=='atoms':atoms[int(fields[0])]={'resnr':int(fields[2]),'resname':fields[3],'name':fields[4]}
        elif sec=='bonds':bonds.append((int(fields[0]),int(fields[1])))
    residues={}
    for x in atoms.values():residues.setdefault(x['resnr'],x['resname'])
    names=list(residues.values());seq=''.join(renames.get(n,protein_letters_3to1.get(n,'?')) for n in names)
    assert seq==fixed[ch][start-1:end],(ch,seq)
    for offset,(rn,name) in enumerate(residues.items(),start):residue_maps.append({'chain':ch,'polymer_position':offset,'simulation_resnr':rn,'resname':name})
    ss.extend({'chain':ch,'atom_indices':[i,j],'residue_indices':[atoms[i]['resnr'],atoms[j]['resnr']]} for i,j in bonds if atoms[i]['name']==atoms[j]['name']=='SG')
assert len(ss)==4
for ch,pos in [('L',89),('L',91),('H',108)]:assert next(x for x in residue_maps if x['chain']==ch and x['polymer_position']==pos)['resname']=='HSPT'
(D/'topology_identity_audit.json').write_text(json.dumps({'fixed_sequences_verified':True,'substitutions_verified':True,'disulfides':ss,'residue_map':residue_maps},indent=2)+'\n')
def adapt(src,out,values):
    text=(D/src).read_text()
    for key,value in values.items():
        pat=r'(?m)^\s*'+re.escape(key)+r'\s*=.*$';replacement=key+' = '+str(value)
        if re.search(pat,text):text=re.sub(pat,replacement,text)
        else:text+='\n'+replacement+'\n'
    (D/out).write_text('; SOFTWARE SMOKE TEST ONLY: not equilibration/production/GaMD\n'+text)
adapt('EM.mdp','smoke_EM.mdp',{'nsteps':1000,'define':'-DPOSRES'})
adapt('MD.mdp','smoke_MD.mdp',{'nsteps':100,'define':'-DPOSRES','ref-t':310,'pcoupl':'no','gen-vel':'yes','gen-temp':310,'gen-seed':638291,'nstxout-compressed':100,'nstenergy':10,'nstlog':10,'nstcalcenergy':10,'lambda-dynamics-update-nst':10,'lambda-dynamics-calibration':'no'})
steps=json.loads((D/'runtime_execution.json').read_text()) if (D/'runtime_execution.json').exists() else []
def run(number,name,args,stdin=None,timeout=240):
    if number<start_step:return
    t=time.monotonic();p=subprocess.run([str(G),*args],cwd=D,env=E,input=stdin,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=timeout)
    log=D/(name+'.stdout.log');i=1
    while log.exists():i+=1;log=D/(name+'_attempt'+str(i)+'.stdout.log')
    log.write_text(p.stdout);steps.append({'step':number,'name':name,'command':[str(G),*args],'returncode':p.returncode,'elapsed_seconds':time.monotonic()-t,'log':str(log),'stdin':stdin});(D/'runtime_execution.json').write_text(json.dumps(steps,indent=2)+'\n');print(name,p.returncode,flush=True)
    if p.returncode:print(p.stdout[-14000:],flush=True);raise SystemExit(p.returncode)
# Exactly one reviewed EM-only warning is expected: steepest descent freezes lambda coordinates.
# That is intentional for static minimization; no MD grompp warnings are bypassed.
run(1,'07_EM_grompp',['grompp','-f','smoke_EM.mdp','-c','phneutral.pdb','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','smoke_EM.tpr','-maxwarn','1'])
run(2,'08_EM_mdrun',['mdrun','-deffnm','smoke_EM','-ntmpi','1','-ntomp','4','-pin','off'])
run(3,'09_MD_grompp',['grompp','-f','smoke_MD.mdp','-c','smoke_EM.gro','-r','phneutral.pdb','-p','topol.top','-n','index.ndx','-o','smoke_MD.tpr'])
run(4,'10_MD_mdrun',['mdrun','-deffnm','smoke_MD','-ntmpi','1','-ntomp','4','-pin','off'])
run(5,'11_extract_lambda',['cphmd','-s','smoke_MD.tpr','-e','smoke_MD.edr','-o','smoke_lambda','-numplot','1'])
run(6,'12_check_trajectory',['check','-f','smoke_MD.xtc'])
print(json.dumps({'directory':str(D),'status':'SMOKE_COMMANDS_EXECUTED_REQUIRES_OUTPUT_INSPECTION','production_ns':0,'GaMD':False},indent=2))
