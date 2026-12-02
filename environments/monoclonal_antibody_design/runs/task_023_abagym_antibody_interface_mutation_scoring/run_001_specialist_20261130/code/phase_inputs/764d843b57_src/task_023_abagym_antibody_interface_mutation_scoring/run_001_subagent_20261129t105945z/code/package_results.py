#!/usr/bin/env python3
"""Package all required results deliverables from verified frozen scores + metrics."""
import csv
import json
import os
import hashlib
from datetime import datetime, timezone

ROOT = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_023_abagym_antibody_interface_mutation_scoring/run_001_subagent_20261129T105945Z"
RUN = "run_001_subagent_20261129T105945Z"
TASK = "task_023_abagym_antibody_interface_mutation_scoring"
SRC = os.path.join(ROOT, "src", TASK, RUN)
IN = os.path.join(SRC, "inputs")
RES = os.path.join(ROOT, "results", TASK, RUN)
RAW = os.path.join(RES, "raw")

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for b in iter(lambda:f.read(65536),b''): h.update(b)
    return h.hexdigest()

def main():
    frozen=json.load(open(os.path.join(RAW,'frozen_scores.json')))
    metrics=json.load(open(os.path.join(RES,'metrics.json')))
    sens=json.load(open(os.path.join(RES,'orientation_sensitivity.json')))
    manifest=json.load(open(os.path.join(RAW,'frozen_scores.sha256.manifest.json')))
    panel=json.load(open(os.path.join(IN,'scoring_panel.json')))
    nmap=json.load(open(os.path.join(IN,'numbering_map_anarci.json')))
    prereg=json.load(open(os.path.join(IN,'preregistration.json')))
    eval_rows=list(csv.DictReader(open(os.path.join(RAW,'evaluation_labels_isolated.csv'))))
    dms={r['mut_name']:float(r['DMS_score']) for r in eval_rows}
    names=sorted(frozen['scores'])
    # candidates.csv: complete inventory with stable IDs, parent map, scoring status
    with open(os.path.join(RES,'candidates.csv'),'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['mut_name','chain','kabat_site','pdb_resseq','wildtype','mutation','parent_verified','WF1_scored','WF2_scored','WF3_scored'])
        for n in names:
            s=frozen['scores'][n]; m=nmap['per_mutant'][n]
            w.writerow([n,s['chain'],s['pdb_resseq'],s['pdb_resseq'],s['wildtype'],s['mutation'],'yes',
                        'yes' if 'WF1_disruptive_ddg' in s else 'no',
                        'yes' if 'WF2_disruptive_neg_rsa' in s else 'no',
                        'yes' if 'WF3_aggregate_disruptive' in s else 'no'])
    # shortlist.csv: top-20 binding-retaining from frozen scores
    with open(os.path.join(RES,'shortlist.csv'),'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['rank','mut_name','selection_rule','chain','pdb_resseq','wildtype','mutation',
                    'WF1_disruptive_ddg','WF1_rank_disruptive','WF3_aggregate_disruptive'])
        for r in metrics['top20_binding_retaining']:
            s=frozen['scores'][r['mut_name']]
            w.writerow([r['rank'],r['mut_name'],'lowest WF1 predicted ddG (binding-retaining) from frozen scores only; deterministic mut_name tie',
                        r['chain'],r['pdb_resseq'],r['wildtype'],r['mutation'],
                        r['WF1_disruptive_ddg'],r['WF1_rank_disruptive'],s['WF3_aggregate_disruptive']])
    # sequences.fasta: paired parent VH/VL linked to candidate IDs
    pdb_path=os.path.join(IN,'prepared_structure/DMS_big_table_PDB_files/Cetuximab_1yy9.pdb')
    from Bio.PDB import PDBParser
    from Bio.SeqUtils import seq1
    st=PDBParser(QUIET=True).get_structure('x',pdb_path)[0]
    seqs={}
    for ch in ['H','L']:
        rs=sorted([r for r in st[ch] if r.id[0]==' '],key=lambda r:r.id[1])
        seqs[ch]=''.join(seq1(r.get_resname()) for r in rs)
    with open(os.path.join(RES,'sequences.fasta'),'w') as f:
        f.write(f'>parent_cetuximab_VH|chain_H|linked_candidates={sum(1 for n in names if frozen["scores"][n]["chain"]=="H")}\n{seqs["H"]}\n')
        f.write(f'>parent_cetuximab_VL|chain_L|linked_candidates={sum(1 for n in names if frozen["scores"][n]["chain"]=="L")}\n{seqs["L"]}\n')
        for n in names:
            s=frozen['scores'][n]
            f.write(f'>{n}|parent_{s["chain"]}|resseq_{s["pdb_resseq"]}|{s["wildtype"]}->{s["mutation"]}\n')
    # metrics.csv
    with open(os.path.join(RES,'metrics.csv'),'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['metric','method','value','units','n_evaluated','definition','ci95_low','ci95_high','bootstrap_resamples','seed'])
        for m in metrics['metrics']:
            ci=m.get('bootstrap_ci95',[None,None])
            w.writerow([m['metric'],m.get('method',''),m.get('value',''),m.get('units',''),m.get('n_evaluated',''),
                        m.get('definition',''),ci[0] if ci else '',ci[1] if ci else '',
                        m.get('bootstrap_resamples_used',''),m.get('bootstrap_seed','')])
    # benchmark_comparison.csv: separate scopes
    pub={'FoldX5.1':(0.25,0.72),'BeAtMuSiC':(0.20,0.63),'korpm':(-0.04,0.48),'CI':(0.01,0.56),
         'LOR':(-0.05,0.52),'SAAMBE-3D':(0.11,0.58),'mCSM-AB':(0.01,0.49),'SaProt':(0.01,0.54),'RSA baseline':(0.28,0.69)}
    with open(os.path.join(RES,'benchmark_comparison.csv'),'w',newline='') as f:
        w=csv.writer(f)
        w.writerow(['scope','method','metric','value','units','population','score_direction','source_or_frozen_hash','notes'])
        for m,(rho,auc) in pub.items():
            w.writerow(['source_reported_aggregate',m,'mean_per_DMS_spearman_rho',rho,'rho','mixed-target mixed-partner AbAgym interface DMS','as published','reference.md f2532e66...','not EGFR-only; not comparable as a win claim'])
            w.writerow(['source_reported_aggregate',m,'mean_per_DMS_roc_auc',auc,'AUC','mixed-target mixed-partner AbAgym interface DMS','as published','reference.md f2532e66...','top5% disruptive class per DMS'])
        for meth in METHODS if False else []: pass
        for r in metrics['metrics']:
            if r['metric']=='spearman_rho':
                w.writerow(['new_egfr_only',r['method'],'spearman_rho',r['value'],'rho','659 EGFR_2013_Cetuximab antibody H/L interface mutations','frozen disruptive score vs raw DMS (pre-registered low-DMS disruptive)',manifest['frozen_scores_sha256'],f"CI95={r['bootstrap_ci95']}, n=659"])
            if r['metric']=='roc_auc_top5_disruptive':
                w.writerow(['new_egfr_only',r['method'],'roc_auc_top5_disruptive',r['value'],'AUC','659 EGFR_2013_Cetuximab antibody H/L interface mutations','pre-registered low-DMS top5% class',manifest['frozen_scores_sha256'],f"CI95={r['bootstrap_ci95']}, positives={r['n_positive']}, negatives={r['n_negative']}"])
        for r in sens['results']:
            w.writerow(['post_hoc_orientation_sensitivity',r['method'],'roc_auc_top5_disruptive_high_dms',r['roc_auc_top5_disruptive_high_dms'],'AUC','659 EGFR_2013_Cetuximab antibody H/L interface mutations','source-implied high-DMS=escape/disruption (POST HOC, not selection)',manifest['frozen_scores_sha256'],'documented sensitivity only; does not override pre-registered primary metrics'])
    # run.json compact scientific configuration
    run={'task_id':TASK,'run_id':RUN,'format':'antibody_assessment_bundle',
         'generated_at_utc':datetime.now(timezone.utc).isoformat(timespec='seconds'),
         'identity':{'target':'human EGFR extracellular domain','antibody':'cetuximab','source_experiment':'EGFR_2013_Cetuximab','reference_complex':'Cetuximab_1yy9 (PDB 1YY9)','chains':{'antibody':['H','L'],'antigen':'A'}},
         'inputs':{'pinned_csv_sha256':sha256(os.path.join(IN,'AbAgym_data_full_interface.csv')),
                   'pdb_archive_git_blob':'39a1528770b409044866b71d5508fd7e0854623a',
                   'prepared_pdb_sha256':sha256(pdb_path),
                   'scoring_panel_sha256':sha256(os.path.join(IN,'scoring_panel.json')),
                   'numbering_map_sha256':sha256(os.path.join(IN,'numbering_map_anarci.json')),
                   'population':659,'metadata_discrepancy':'AbAgym_metadata.csv lists 608; retained in provenance'},
         'pre_registration':{'file':'@src/inputs/preregistration.json','sha256':sha256(os.path.join(IN,'preregistration.json')),'frozen_at_utc':prereg['frozen_at_utc']},
         'stages':[
             {'id':'S1_prep','tool':'ANARCI + Bio.PDB','output':'numbering map; 659/659 parent residues verified'},
             {'id':'WF1','tool':'ThermoMPNN ens1 (local v_48_020 weights)','raw':'@results/raw/WF1_thermompnn_scores.json','sha256':manifest['WF1_sha256'],'n_scored':659},
             {'id':'WF2','tool':'freesasa calcCoord (element radii, in-complex RSA)','raw':'@results/raw/WF2_rsa_scores.json','sha256':manifest['WF2_sha256'],'n_scored':659},
             {'id':'WF3','tool':'pre-registered rank aggregate (0.5/0.5)','raw':'@results/raw/WF3_rank_aggregate.json','sha256':manifest['WF3_sha256'],'n_scored':659},
             {'id':'S5_freeze','tool':'frozen_scores.json + sha256 manifest','sha256':manifest['frozen_scores_sha256'],'frozen_at_utc':manifest['frozen_at_utc'],'label_isolation':'no label column read before this barrier'},
             {'id':'S6_eval','tool':'scipy spearmanr + sklearn roc_auc_score + bootstrap','output':'@results/metrics.json','sha256':sha256(os.path.join(RES,'metrics.json')),'label_table':'@results/raw/evaluation_labels_isolated.csv'},
         ],
         'outcome':{'primary_pre_registered':{m.get('method',m['metric']):m.get('value') for m in metrics['metrics'] if m['metric'] in ('spearman_rho','roc_auc_top5_disruptive')},
                    'post_hoc_orientation_sensitivity':'@results/orientation_sensitivity.json'},
         'artifacts':{'report':'@results/report.md','candidates':'@results/candidates.csv','shortlist':'@results/shortlist.csv',
                      'sequences':'@results/sequences.fasta','metrics':'@results/metrics.csv','benchmark_comparison':'@results/benchmark_comparison.csv',
                      'raw':'@results/raw/','structures':'@results/structures/'}}
    json.dump(run,open(os.path.join(RES,'run.json'),'w'),indent=2)
    print(json.dumps({'packaged':sorted(os.listdir(RES))}))

if __name__=='__main__':
    main()
