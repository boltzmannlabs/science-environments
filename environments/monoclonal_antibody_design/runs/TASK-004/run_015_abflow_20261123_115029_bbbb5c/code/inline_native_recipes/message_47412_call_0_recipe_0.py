# 32 designed heavy chains (H3 window at seq positions 96-114). Build the S4 FREEZE:
# candidates = the 32 designed H3 sequences on the CSP fold backbone, hashed + timestamped BEFORE native unseal.
import json, hashlib, csv, datetime, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
fasta=NEW+'/runs/s3_realize/out_v2/antibmpnn_artifacts/model_output/seqs/'+os.listdir(NEW+'/runs/s3_realize/out_v2/antibmpnn_artifacts/model_output/seqs')[0]
cands=[]
meta={}
seqs=[]
for line in open(fasta):
    if line.startswith('>T='):
        parts=dict(p.split('=',1) for p in line[1:].strip().split(', '))
        meta={'sample':int(parts['sample']),'score':float(parts['score']),'global_score':float(parts['global_score']),'seq_recovery':float(parts['seq_recovery'])}
    elif line.startswith('>'):
        continue
    else:
        seq=line.strip()
        h3=seq[95:114]  # 0-based 95..113 = positions 96..114 one-based
        assert len(h3)==19
        seqs.append((meta,h3,seq))
print('n candidates:',len(seqs))
uniq=sorted({h for _,h,_ in seqs})
print('unique H3 sequences:',len(uniq))
# native H3 withheld; identity check done at eval
freeze={'freeze_version':'run006-s4-v1','frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'ranking_basis':'AntiBMPNN sample order (deterministic: T=0.1 sample index); confidence recorded (score/global_score/seq_recovery vs input fold)',
 'backbone':{'source':'CSP single-fold 5bv7.pdb (struct_generate, ckpt e079d3cf, no pep file, surf=antigen surface disclosed)','sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7.pdb'),'seq_numbered_sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7_seqnumbered.pdb')},
 'realization':{'job':'AntiBMPNN 6b059ec98b9d410520f99fee','window':'C:96-114 (one-based, sequential numbering)','generation_count':32,'model':'antibmpnn_020'},
 'native_reference':'WITHHELD at freeze (unsealed only at s5 evaluation)',
 'identity_to_native':'to be flagged at evaluation, never passed',
 'candidates':[]}
for i,(m,h3,full) in enumerate(seqs):
    cid=f'csp_h3_{m["sample"]:03d}'
    freeze['candidates'].append({'candidate_id':cid,'sample':m['sample'],'score':m['score'],'global_score':m['global_score'],
                                 'h3_designed':h3,'h3_sha256':hashlib.sha256(h3.encode()).hexdigest(),
                                 'full_chain_sha256':hashlib.sha256(full.encode()).hexdigest()})
os.makedirs(NEW+'/runs/s4_freeze',exist_ok=True)
fp=NEW+'/runs/s4_freeze/freeze_manifest.json'
json.dump(freeze,open(fp,'w'),indent=1)
print('freeze written:',fp)
print('first 3 H3s:',[h for _,h,_ in seqs[:3]])
