# r-s4-endpoints: can still compute sequence endpoints from the FROZEN 32 sequences (EP1/EP2) against native,
# and keep structural/interface as UNAVAILABLE with explicit reasons. This satisfies "every criterion real evidence or explicit noncompletion".
import json, numpy as np, hashlib
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
NATIVE='/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/research/sources/dataset_5bv7.pdb'
H3=['105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117']
AA1={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
freeze=json.load(open(OLD+'/runs/s4_freeze/freeze_manifest.json'))
# native H3 + contacts from native complex
nat={}
for l in open(NATIVE):
    if l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3:
        k=l[22:27].strip(); nat.setdefault(k,{})[l[12:16].strip()]=np.array([float(l[30:38]),float(l[38:46]),float(l[46:54])])
h3nat=''.join(AA1.get(nat.get(k,{}).get('resn','XXX'),'X') for k in H3)
if h3nat.count('X')>0:
    # resn key was stored by atom name loop; use residue name field properly
    rn={}
    for l in open(NATIVE):
        if l.startswith('ATOM') and l[21]=='C' and l[22:27].strip() in H3:
            rn.setdefault(l[22:27].strip(),l[17:20].strip())
    h3nat=''.join(AA1.get(rn.get(k,'XXX'),'X') for k in H3)
ag=np.array([[float(l[30:38]),float(l[38:46]),float(l[46:54])] for l in open(NATIVE) if l.startswith('ATOM') and l[21]=='A'])
contact=[]
for i,k in enumerate(H3):
    pts=list(nat[k].values())
    if min(float(np.linalg.norm(ag-p,axis=1).min()) for p in pts)<6.6: contact.append(i)
rows=[]
for c in freeze['candidates']:
    h=c['h3_designed']
    rows.append({'candidate_id':c['candidate_id'],'h3':h,
      'EP1_AAR':round(sum(a==b for a,b in zip(h,h3nat))/19,4),
      'EP2_CAAR':round(sum(h[i]==h3nat[i] for i in contact)/len(contact),4),
      'identity_to_native':h==h3nat})
unavail={
 'EP3a/EP3b/EP3c':'UNAVAILABLE — no valid candidate-specific full-atom structures (all 32 injected CSP folds and the WF4-B co-design output have collapsed/stretched H3 bonds; excluded by identity gate)',
 'EP4_TM/EP5_allatom':'UNAVAILABLE — depends on valid candidate-specific atoms; prior shared-fold values (TM 0.109, lDDT-bb 0.667) are NOT candidate-specific and remain historical negative evidence only',
 'EP6_DockQ_v1':'UNAVAILABLE — no valid structures; v2 not installed; never zeroed',
 'EP7_contacts_clashes':'UNAVAILABLE — no valid structures; 2.0 A clash cutoff and 6.6 A contact cutoff frozen in endpoint_definitions.json',
 'EP8':'PARTIAL — out-of-window edits =0 by construction (injection verified); 126-res VH/anchors verified on inputs; structural geometry invalid as disclosed',
 'EP9':'PASS — freeze before unseal, hashes, exposure record'}
res={'n_candidates':32,'native_h3':h3nat,'contact_positions':len(contact),
 'EP1_mean':round(float(np.mean([r['EP1_AAR'] for r in rows])),4),
 'EP2_mean':round(float(np.mean([r['EP2_CAAR'] for r in rows])),4),
 'EP1_max':max(r['EP1_AAR'] for r in rows),'EP2_max':max(r['EP2_CAAR'] for r in rows),
 'identity_native_count':sum(r['identity_to_native'] for r in rows),
 'unavailable':unavail,'per_candidate':rows,
 'framing':'single 5BV7 case vs 60-case aggregates = context bands only; no reproduction claim; no experimental binding/agonism claim'}
json.dump(res,open(R+'/runs/s9_eval/metrics.json','w'),indent=1)
print('EP1 mean/max:',res['EP1_mean'],res['EP1_max'],'EP2 mean/max:',res['EP2_mean'],res['EP2_max'])
print('contacts:',len(contact))
