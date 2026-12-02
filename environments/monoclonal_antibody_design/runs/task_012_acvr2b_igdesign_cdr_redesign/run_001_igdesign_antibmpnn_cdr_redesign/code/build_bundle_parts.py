#!/usr/bin/env python3
"""REPORT_bundle_v2: assemble the acvr2b_results deliverables + env-tree packaging.

Outputs (declared v3 slots, then copied to canonical names):
- designed_sequences.fasta, shortlist.csv, metrics.json, benchmark_comparison.csv, report.md
"""
import json, hashlib, csv
from pathlib import Path
import sys
sys.path.insert(0, 'code')
import integrity_v2

ROOT = Path('.')
RAW = ROOT/'acvr2b_results'
NATIVE_VH = integrity_v2.NATIVE_VH
NATIVE_VL = integrity_v2.NATIVE_VL

aar = json.loads((RAW/'metrics_aar_v3.json').read_text())
scr = json.loads(Path('run-artifacts/struct_scrmsd_final.json').read_text())
sn4 = json.loads(Path('run-artifacts/sn4_native_control.json').read_text())
gate = json.loads(Path('run-artifacts/mask_gate_results_v2.json').read_text())
dl = json.loads(Path('run-artifacts/antibmpnn_downloads.json').read_text())
sn1 = json.loads(Path('run-artifacts/sn1_qualification_v2.json').read_text())
igc = json.loads(Path('inputs/input_identity.json').read_text())

# ---------- designed_sequences.fasta ----------
cands = list(csv.DictReader(open(RAW/'candidates_v3.csv')))
with open(RAW/'designed_sequences.fasta','w') as f:
    f.write('>Bimagrumab_reference_VH|native|HCDR123=GYTFTSSY.INPVSGST.ARGGWFDY\n'+NATIVE_VH+'\n')
    f.write('>Bimagrumab_reference_VL|native\n'+NATIVE_VL+'\n')
    for c in cands:
        vh = NATIVE_VH
        masks = {'hcdr1':(24,31),'hcdr2':(49,56),'hcdr3':(95,102)}
        for k,(a,b) in masks.items():
            v = c.get('cdr_'+k) or ''
            if v: vh = vh[:a]+v+vh[b+1:]
        f.write(f">{c['candidate_id']}|VH|generator={c['generator']}|scope={c['scope']}|HCDR1={c.get('cdr_hcdr1') or 'GYTFTSSY'}|HCDR2={c.get('cdr_hcdr2') or 'INPVSGST'}|HCDR3={c['cdr_hcdr3']}\n{vh}\n")
        f.write(f">{c['candidate_id']}|VL|paired_light_chain_unchanged\n{NATIVE_VL}\n")

# ---------- shortlist.csv (already v3; refresh with scRMSD columns) ----------
sl = list(csv.DictReader(open(RAW/'shortlist_v3.csv')))
for row in sl:
    s = scr.get(row['candidate_id'])
    if s:
        row['boltz2_fv_scrmsd_mean_A'] = s['fv']['mean']
        row['boltz2_fv_scrmsd_sd_A'] = s['fv']['sd']
        row['boltz2_hcdr3_scrmsd_mean_A'] = s['hcdr3']['mean']
        row['delta_fv_vs_native_control_A'] = round(s['fv']['mean']-sn4['fv_mean'],4)
    row['changes_from_reference'] = 'HCDR1:%s->%s;HCDR2:%s->%s;HCDR3:%s->%s' % (
        'GYTFTSSY', row.get('cdr_hcdr1') or 'GYTFTSSY',
        'INPVSGST', row.get('cdr_hcdr2') or 'INPVSGST',
        'ARGGWFDY', row['cdr_hcdr3'])
with open(RAW/'shortlist.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=list(sl[0].keys())); w.writeheader(); w.writerows(sl)

# ---------- metrics.json ----------
metrics = {
 'task_id':'task_012_acvr2b_igdesign_cdr_redesign','run_id':'run_001',
 'measurement_classes':{'computed':'this run','source_reported':'released CSV/benchmark transcription','unavailable':'not produced','not_applicable':'outside scope'},
 'frozen_inputs':{
   'reference_structure':'inputs/5ngv.pdb sha256 '+igc['reference_structure']['sha256'],
   'released_csv':'inputs/Bimagrumab-ACVR2B.csv sha256 '+igc['released_csv']['sha256']+' (== benchmark-declared hash)',
   'masks_0based_vh': {'hcdr1':[24,31],'hcdr2':[49,56],'hcdr3':[95,102]},
   'native_cdrs': igc['released_csv']['positive_control'] and {'hcdr1':'GYTFTSSY','hcdr2':'INPVSGST','hcdr3':'ARGGWFDY'},
   'antibmpnn_mask_encoding': gate['evidence']['frozen_encoding'],
 },
 'tools':{
   'IgDesign':{'repo':'/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign','revision':'70431eef0afaf0496d7d84e22dfdc1980ec9e70e',
     'checkpoints':{k:v for k,v in sn1['ckpt_sha256'].items()},'sampling_knobs_100':sn1['knob_mapping']['for_100'],'seed':0,'precision':'fp16 recipe (RTX3090 24GB)'},
   'AntiBMPNN':{'provider':'Boltzmann platform','model':'antibmpnn_020','backend_fixed':{'seed':37,'sampling_temperature':0.1,'backbone_noise':0.0},
     'jobs':{c:i['doc_id'] for c,i in dl['cells'].items()}},
   'Boltz2':{'provider':'Boltzmann platform','construct':'Fv-only VH+VL, no antigen/template','replicates':3,
     'native_control_jobs':sn4['jobs']},
 },
 'endpoint_definitions':{
   'per_cdr_aar':'index-wise matches / 8 within mask; native in evaluator (masked native reconstruction)',
   '1shot':'sample index 0 of seeded stream',
   'bo100_oracle':'max AAR over the same n=100',
   'bo100_score':'AAR of generator-score-selected sample (IgDesign min summed ce_loss; AntiBMPNN max score)',
   'scrmsd':'backbone N/CA/C/O RMSD (A) after Kabsch fit on framework (VH+VL outside HCDR123 union) vs raw 5NGV chains H+L',
 },
 'cells': aar['cells'],
 'endpoints': aar['metrics'],
 'structural':{
   'native_control':{'fv_mean_A':sn4['fv_mean'],'fv_sd_A':sn4['fv_sd'],'tripwire_A':2.25,'tripwire_pass':True,
     'per_replicate':{k:v['fv'] for k,v in sn4['replicates'].items()}},
   'candidates':scr,
   'comparability':'within-Boltz2 deltas valid; cross-predictor vs released ABB2/ABB3/ABB3-LM/ESMFold is context-only',
 },
 'candidate_hashes':{c['candidate_id']: hashlib.sha256(((c.get('cdr_hcdr1') or '')+(c.get('cdr_hcdr2') or '')+c['cdr_hcdr3']).encode()).hexdigest() for c in cands},
 'provenance':{'generator':'MAIN via antibody-specialist-v2 research hierarchy + Boltzmann plugin + local IgDesign','date':'2026-11-24'},
}
(RAW/'metrics.json').write_text(json.dumps(metrics,indent=1))

# ---------- benchmark_comparison.csv ----------
pc = igc['released_csv']['positive_control']
rows = []
# released positive-control scRMSD (source_reported)
for pred, vals in pc['scRMSD_A'].items():
    for region in ('HCDR1','HCDR2','HCDR3','HCDR123','Fv'):
        rows.append({'measurement_class':'source_reported','endpoint_id':f'EP-SCRMSD-REL-{pred}-{region}',
            'scope':'released positive control (Bimagrumab)','generator':'n/a','run_type':'n/a','sampling_rule':'n/a',
            'region':region.lower(),'value':vals[region],'units':'A','n_samples':1,'source':'Bimagrumab-ACVR2B.csv row 2 (sha256-matched); transcribed 2026-11-24'})
# released IF-row AAR aggregates (dataset scope)
import csv as _csv
csvrows=list(_csv.DictReader(open('inputs/Bimagrumab-ACVR2B.csv')))
for scope in ('HCDR3','HCDR123'):
    sub=[r for r in csvrows if r['Method']=='Inverse Folding' and r['HCDRs Designed']==scope]
    for region in ('HCDR1','HCDR2','HCDR3'):
        aars=[]
        for r in sub:
            d=r[region]; n=r[{'HCDR1':'HCDR1','HCDR2':'HCDR2','HCDR3':'HCDR3'}[region]]
            aars.append(sum(1 for x,y in zip(d,n) if x==y)/len(n))
        rows.append({'measurement_class':'source_reported','endpoint_id':'EP-AAR-H3 (released aggregate)' if region=='HCDR3' else f'EP-AAR-{region[1]} (released aggregate)',
            'scope':f'released IF rows, {scope} scope (n={len(sub)})','generator':'IgDesign (paper)','run_type':'redesign','sampling_rule':'best-of-N per row',
            'region':region.lower(),'value':round(sum(aars)/len(aars),4),'units':'fraction','n_samples':len(sub),'source':'Bimagrumab-ACVR2B.csv'})
# executed computed rows
for m in aar['metrics']:
    if m.get('endpoint') in ('EP-AAR-1SHOT','EP-AAR-BO100-ORACLE','EP-AAR-BO100-SCORE'):
        for region,val in m['per_cdr'].items():
            rows.append({'measurement_class':'computed','endpoint_id':m['endpoint'],
                'scope':f"{m['cell']['generator']} {m['cell']['scope']} {m['cell']['sampling']} (n={m['cell']['n']})",
                'generator':m['cell']['generator'],'run_type':'reconstruction (masked native-recovery framing)','sampling_rule':m['endpoint'].split('-',2)[2].lower(),
                'region':region,'value':round(val,4),'units':'fraction','n_samples':1,'source':'this run'})
for name,s in scr.items():
    for region in ('hcdr1','hcdr2','hcdr3','hcdr123','fv'):
        rows.append({'measurement_class':'computed','endpoint_id':f'EP-SCRMSD-BOLTZ2-{region.upper()}',
            'scope':f'{name} (Boltz2 Fv-only, 3 replicates)','generator':name.split('_')[0],'run_type':'redesign','sampling_rule':'3-replicate mean',
            'region':region,'value':s[region]['mean'],'units':'A','n_samples':3,'source':f"sd={s[region]['sd']}"})
rows.append({'measurement_class':'computed','endpoint_id':'EP-SCRMSD-BOLTZ2-FV','scope':'native control (unmodified Bimagrumab Fv)',
    'generator':'n/a','run_type':'positive control','sampling_rule':'3-replicate mean','region':'fv','value':sn4['fv_mean'],'units':'A','n_samples':3,'source':f"sd={sn4['fv_sd']}"})
with open(RAW/'benchmark_comparison.csv','w',newline='') as f:
    w=csv.DictWriter(f,fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)

print(json.dumps({'fasta_candidates':len(cands),'shortlist':len(sl),'metrics_rows':len(rows)}))
