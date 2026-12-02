from abnumber import Chain
from pathlib import Path
import json
R=Path('/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design')
def fasta(p):
 out={}; name=None; seq=[]
 for line in p.read_text().splitlines():
  if line.startswith('>'):
   if name: out[name]=''.join(seq)
   name=line[1:].split()[0]; seq=[]
  elif line.strip(): seq.append(line.strip())
 if name: out[name]=''.join(seq)
 return out
# task2: candidate scFv records are concatenated VH-linker-VL; use source candidate sequences via existing shortlist CSV? use current designed_sequences.fasta, split at linker
p2=R/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/designed_sequences.fasta'
h5=fasta(R/'src/task_002_pdl1_epitope_targeted_scfv_design/source/h5_reference.fasta')
res2={}
link='GGGGSGGGGSGGGGS'
for name,scfv in fasta(p2).items():
 vh,vl=scfv.split(link,1)
 ch=Chain(vh,scheme='imgt'); cl=Chain(vl,scheme='imgt')
 res2[name]={'vh_cdr1':str(ch.cdr1_seq),'vh_cdr2':str(ch.cdr2_seq),'vh_cdr3':str(ch.cdr3_seq),'vl_cdr1':str(cl.cdr1_seq),'vl_cdr2':str(cl.cdr2_seq),'vl_cdr3':str(cl.cdr3_seq)}
hv=Chain(h5['h5_VH'],scheme='imgt'); hl=Chain(h5['h5_VL'],scheme='imgt')
h5cdr={'vh_cdr1':str(hv.cdr1_seq),'vh_cdr2':str(hv.cdr2_seq),'vh_cdr3':str(hv.cdr3_seq),'vl_cdr1':str(hl.cdr1_seq),'vl_cdr2':str(hl.cdr2_seq),'vl_cdr3':str(hl.cdr3_seq)}
for k,v in res2.items():
 v['identity_to_h5']={x:sum(a==b for a,b in zip(v[x],h5cdr[x]))/max(len(v[x]),len(h5cdr[x])) for x in h5cdr}
 v['mean_cdr_identity']=sum(v['identity_to_h5'].values())/6
res2['_reference_h5']=h5cdr
out2=R/'results/task_002_pdl1_epitope_targeted_scfv_design/20261110_rf_antibody_boltz2/evidence/open_source_cdr_numbering.json'; out2.write_text(json.dumps({'tool':'AbNumber','scheme':'imgt','reference':'H5 PDB 35TL sequence','results':res2},indent=2)+'\n')
print('task2',json.dumps(res2,indent=1)[:2000])
# task3: compare generated CDR-H3 to native H965 using AbNumber
p3=R/'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/designed_sequences.fasta'
h965=fasta(R/'src/task_003_pd1_framework_guided_cdr_design/sources/h965_control.fasta')
ref=Chain(h965['H965_VH'],scheme='imgt'); native=str(ref.cdr3_seq)
res3={}
for name,seq in fasta(p3).items():
 if '|chain=heavy' not in name: continue
 c=Chain(seq,scheme='imgt'); cdr=str(c.cdr3_seq)
 res3[name]={'cdrh3':cdr,'native_h965_cdrh3':native,'length_match':len(cdr)==len(native),'position_identity':sum(a==b for a,b in zip(cdr,native))/max(len(cdr),len(native))}
out3=R/'results/task_003_pd1_framework_guided_cdr_design/20261110_local_proteinmpnn_boltz2/evidence/open_source_cdr_numbering.json'; out3.write_text(json.dumps({'tool':'AbNumber','scheme':'imgt','reference':'H965 control','results':res3},indent=2)+'\n')
print('task3',json.dumps({'native':native,'results':res3},indent=1)[:2000])
