#!/usr/bin/env python3
"""Assemble Task 018 run_001 results bundle from validated scoring outputs."""
import csv
import json
import pathlib
import shutil

BASE = pathlib.Path('/home/boltzmann10/new_agent_scienece_env/antibody_design')
RUN = BASE / 'task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RES = RUN / 'results/task_018_iggm_paired_cdr_sequence_structure_codesign/run_001_subagent_20261128T051639Z'
RAW = RUN / 'raw'
FIELDS = ['candidate_id','method','endpoint','region','value','units','status','detail']


def read_csv(p):
    with p.open(newline='') as fh:
        return list(csv.DictReader(fh))


def main():
    RES.mkdir(parents=True, exist_ok=True)
    (RES/'structures').mkdir(exist_ok=True)
    (RES/'raw').mkdir(exist_ok=True)
    metrics = read_csv(RAW/'scoring/metrics_all.csv')
    # candidates inventory: one row per candidate with eligibility + status
    cand = {}
    for r in metrics:
        c = cand.setdefault(r['candidate_id'], {'candidate_id': r['candidate_id'], 'method': r['method'],
             'status': 'scored', 'eligible': '', 'aar_computed': 0, 'rmsd_computed': 0, 'detail': ''})
        if r['endpoint'] == 'E6_ELIGIBILITY':
            c['eligible'] = r['value']
        if r['endpoint'] == 'E1_AAR' and r['status'] == 'computed':
            c['aar_computed'] += 1
        if r['endpoint'] == 'E2_RMSD' and r['status'] == 'computed':
            c['rmsd_computed'] += 1
    with (RES/'candidates.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['candidate_id','method','status','eligible','aar_computed','rmsd_computed','detail'])
        w.writeheader(); w.writerows(cand.values())
    # shortlist: frozen rule, ranks by E3/E4/E5 blinded descriptors then stable ID
    e3 = {r['candidate_id']: float(r['value']) for r in metrics if r['endpoint']=='E3_CONTACTS' and r['status']=='computed'}
    e4 = {r['candidate_id']: float(r['value']) for r in metrics if r['endpoint']=='E4_CLASHES' and r['status']=='computed'}
    e5 = {r['candidate_id']: float(r['value']) for r in metrics if r['endpoint']=='E5_GEOMETRY' and r['status']=='computed'}
    elig = {r['candidate_id']: int(r['value']) for r in metrics if r['endpoint']=='E6_ELIGIBILITY'}
    ordered = sorted(cand, key=lambda c: (-elig.get(c,0), -e3.get(c,0), e4.get(c,1e9), e5.get(c,1e9), c))
    rule = json.loads((RUN/'shortlist_rule.json').read_text())
    with (RES/'shortlist.csv').open('w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=['rank','candidate_id','method','eligible','E3_contacts','E4_clashes','E5_violations','selection_rule'])
        w.writeheader()
        for i,c in enumerate(ordered,1):
            w.writerow(dict(rank=i,candidate_id=c,method=cand[c]['method'],eligible=elig.get(c,''),
                            E3_contacts=e3.get(c,''),E4_clashes=e4.get(c,''),E5_violations=e5.get(c,''),
                            selection_rule=rule['selection_rule']))
    # sequences.fasta from generated candidate outputs
    seqs=[]
    for cd in sorted(RAW.glob('wf*_seed_*')):
        for fa in sorted(cd.glob('*_0.fasta')):
            txt=fa.read_text()
            cand_id=f'{"WF_A" if "wfA" in cd.name else "WF_B"}_{cd.name.split("_")[-1]}_s0'
            for block in txt.strip().split('>'):
                if not block.strip(): continue
                lines=block.strip().splitlines()
                chain=lines[0].strip()
                seq=''.join(lines[1:]).strip()
                seqs.append(f'>{cand_id}|{chain}\n{seq}\n')
    (RES/'sequences.fasta').write_text(''.join(seqs))
    # metrics.csv
    shutil.copy2(RAW/'scoring/metrics_all.csv',RES/'metrics.csv')
    # benchmark comparison: paper values (source-reported) vs computed 8TBQ per-CDR mean
    paper_aar={'H1':0.740,'H2':0.644,'H3':0.360,'L1':0.750,'L2':0.743,'L3':0.635}
    paper_rmsd={'H1':0.555,'H2':0.486,'H3':2.131,'L1':0.589,'L2':0.378,'L3':0.847}
    rows=[]
    for reg in ['H1','H2','H3','L1','L2','L3']:
        vals=[float(r['value']) for r in metrics if r['endpoint']=='E1_AAR' and r['region']==reg and r['status']=='computed']
        rms=[float(r['value']) for r in metrics if r['endpoint']=='E2_RMSD' and r['region']==reg and r['status']=='computed']
        rows.append(dict(endpoint='AAR',region=reg,source='paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab',
                         value=paper_aar[reg],units='fraction',scope='source_reported_population'))
        rows.append(dict(endpoint='AAR',region=reg,source='computed_8TBQ_run001',
                         value=round(sum(vals)/len(vals),4) if vals else 'unavailable',units='fraction',
                         scope=f'computed_single_case_n={len(vals)}'))
        rows.append(dict(endpoint='backbone_RMSD',region=reg,source='paper_IgGM_ICLR2025_Table2_SAb-2023H2-Ab',
                         value=paper_rmsd[reg],units='Angstrom',scope='source_reported_population'))
        rows.append(dict(endpoint='backbone_RMSD',region=reg,source='computed_8TBQ_run001',
                         value=round(sum(rms)/len(rms),3) if rms else 'unavailable',units='Angstrom',
                         scope='computed_single_case_NCACO_framework_fit'))
    with (RES/'benchmark_comparison.csv').open('w',newline='') as fh:
        w=csv.DictWriter(fh,fieldnames=['endpoint','region','source','value','units','scope']); w.writeheader(); w.writerows(rows)
    # structures and raw copies
    for cd in sorted(RAW.glob('wf*_seed_*')):
        for f in cd.glob('*_0.pdb'):
            shutil.copy2(f,RES/'structures'/f'{cd.name}_{f.name}')
    for f in RAW.glob('scoring/*'):
        shutil.copy2(f,RES/'raw'/f.name)
    print(json.dumps({'results':str(RES),'candidates':len(cand),'sequences':len(seqs),
                      'shortlist':len(ordered),'metrics_rows':len(metrics)}))


if __name__=='__main__':
    main()
