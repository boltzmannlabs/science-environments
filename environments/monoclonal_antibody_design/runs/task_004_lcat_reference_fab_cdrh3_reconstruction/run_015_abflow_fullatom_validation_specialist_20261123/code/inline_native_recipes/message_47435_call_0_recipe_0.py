# 33 sequences = 1 input reference + 32 designed. Fix parser: skip the input-record sequence (header without T=).
import json, hashlib, datetime, os
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
fasta=NEW+'/runs/s3_realize/out_v2/antibmpnn_artifacts/model_output/seqs/'+os.listdir(NEW+'/runs/s3_realize/out_v2/antibmpnn_artifacts/model_output/seqs')[0]
seqs=[]; meta=None; in_designed=False
for line in open(fasta):
    line=line.strip()
    if line.startswith('>T='):
        parts=dict(p.split('=',1) for p in line[1:].split(', '))
        meta={'sample':int(parts['sample']),'score':float(parts['score']),'global_score':float(parts['global_score']),'seq_recovery':float(parts['seq_recovery'])}
        in_designed=True
    elif line.startswith('>'):
        in_designed=False  # input record header
    else:
        if in_designed and meta:
            seqs.append((meta,line))
            in_designed=False
print('designed sequences:',len(seqs))
hs=[s[1][95:114] for s in seqs]
print('all 19-res:',all(len(h)==19 for h in hs),'unique:',len(set(hs)))
freeze={'freeze_version':'run006-s4-v1','frozen_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
 'ranking_basis':'AntiBMPNN sample order (T=0.1 sample index, deterministic); confidence fields recorded',
 'backbone':{'source':'CSP single-fold 5bv7.pdb (struct_generate, ckpt e079d3cf, no pep file; antigen-surface conditioning disclosed)','sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7.pdb'),'seq_numbered_sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7_seqnumbered.pdb')},
 'realization':{'job':'AntiBMPNN 6b059ec98b9d410520f99fee','window':'C:96-114 one-based (sequential numbering)','generation_count':32,'model':'antibmpnn_020','attempt1_job_failed_icode_parse':'6b059dbb7fb17f3eac9cb40e (preserved)'},
 'native_reference':'WITHHELD at freeze (unsealed only at s5 evaluation)',
 'identity_to_native':'flagged at evaluation, never passed',
 'n_candidates':len(seqs),'n_unique_h3':len(set(hs)),
 'candidates':[{'candidate_id':f'csp_h3_{m["sample"]:03d}','sample':m['sample'],'score':m['score'],'global_score':m['global_score'],'seq_recovery':m['seq_recovery'],
                'h3_designed':s[95:114],'h3_sha256':hashlib.sha256(s[95:114].encode()).hexdigest(),'full_chain_sha256':hashlib.sha256(s.encode()).hexdigest()} for m,s in seqs]}
os.makedirs(NEW+'/runs/s4_freeze',exist_ok=True)
fp=NEW+'/runs/s4_freeze/freeze_manifest.json'
json.dump(freeze,open(fp,'w'),indent=1)
print('freeze written:',fp,'sha:',sha(fp))
