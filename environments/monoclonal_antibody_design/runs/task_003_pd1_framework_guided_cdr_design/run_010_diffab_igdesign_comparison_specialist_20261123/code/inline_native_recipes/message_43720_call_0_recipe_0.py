import json, hashlib, shutil, os, csv, datetime, glob
from pathlib import Path
ROOT = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
ENV = Path('/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design')
TID = 'task_003_pd1_framework_guided_cdr_design'; RID = 'run_004_diffab_igdesign_comparison'
R = ENV/'results'/TID/RID
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def cp(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dst); return dst
now = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')

# core deliverables (env names)
for name in ['designed_sequences.fasta','metrics.json','benchmark_comparison.csv','report.md','shortlist.csv']:
    cp(ROOT/'pd1_results'/name, R/name)
for name in ['shortlist_v2.csv','shortlist_strict_cap.csv','shortlist_cap_then_fill.csv','shortlist_README.txt']:
    cp(ROOT/'pd1_results'/name, R/name)
# candidates.csv from manifest
man = json.load(open(ROOT/'runs/EVAL/ev_manifest.json'))
gs = {r['candidate_id']: r for r in csv.DictReader(open(ROOT/'runs/EVAL/ev_gateseq.csv'))}
with open(R/'candidates.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['candidate_id','workflow','label','vh_len','vl_len','h3_len','l3_len','h3_seq','l3_seq','gates_pass','n_liability_flags','liability_flags'])
    w.writeheader()
    for rec in man['records']:
        g = gs[rec['candidate_id']]
        w.writerow({'candidate_id':rec['candidate_id'],'workflow':rec['workflow'],'label':rec['label'],
            'vh_len':len(rec['vh']),'vl_len':len(rec['vl']),'h3_len':g['h3_len'],'l3_len':g['l3_len'],
            'h3_seq':g['h3_seq'],'l3_seq':g['l3_seq'],'gates_pass':g['gates_pass'],
            'n_liability_flags':g['n_liability_flags'],'liability_flags':g['liability_flags']})
# metrics.csv per-candidate computed table
iface = {r['candidate_id']: r for r in csv.DictReader(open(ROOT/'runs/EVAL/ev_iface.csv'))}
ref = {r['candidate_id']: r for r in csv.DictReader(open(ROOT/'runs/EVAL/ev_refine_scores_v2.csv'))}
sm = {r['candidate_id']: r for r in csv.DictReader(open(ROOT/'runs/EVAL/ev_seqmetrics.csv'))}
bz = json.load(open(ROOT/'runs/EVAL/boltz2/bz_summary_run004_v2.json'))['scores']
with open(R/'metrics.csv','w',newline='') as f:
    w = csv.DictWriter(f, fieldnames=['candidate_id','tier','workflow','best_iptm_screen','best_iptm_refine15','epitope_overlap_fraction','cdr_h3l3_plddt','contacts_ca_lt6','paratope_n','h3_editdist_h965','h3_min_editdist','n_liability_flags','boltz2_iptm'])
    w.writeheader()
    for cid in sorted(iface):
        r = iface[cid]; b = bz.get(cid, {})
        w.writerow({'candidate_id':cid,'tier':'refinement' if cid in ref else ('comparator' if cid.startswith('comparator') else 'screening'),
            'workflow':r['workflow'],'best_iptm_screen':r['best_iptm'],
            'best_iptm_refine15':ref[cid]['best_iptm_15'] if cid in ref else '',
            'epitope_overlap_fraction':r['epitope_overlap_fraction'],'cdr_h3l3_plddt':r['cdr_h3l3_plddt'],
            'contacts_ca_lt6':r['contacts_ca_lt6_pairs'],'paratope_n':r['paratope_n'],
            'h3_editdist_h965':sm[cid]['h3_editdist_h965'] if cid in sm else '','h3_min_editdist':sm[cid]['h3_min_editdist'] if cid in sm else '',
            'n_liability_flags':gs[cid]['n_liability_flags'],
            'boltz2_iptm':round(b['iptm'],4) if b else ''})
# structures: shortlist best poses + comparator best poses (10 records)
structs = R/'structures'
sl_ids = [r['candidate_id'] for r in csv.DictReader(open(R/'shortlist.csv'))] + ['comparator_H965','comparator_D12']
n_st = 0
for cid in sl_ids:
    d = ROOT/'runs/EVAL/protenix'/cid/'prot_out'
    # find best-pose cif via confidence jsons
    import math
    best = None
    for cj in glob.glob(str(d/'**'/'*summary_confidence*sample_*.json'), recursive=True):
        j = json.load(open(cj))
        def fk(o,k):
            if isinstance(o,dict):
                for kk,v in o.items():
                    if kk.lower()==k: return float(v)
                    r = fk(v,k)
                    if r is not None: return r
            elif isinstance(o,list):
                for v in o:
                    r = fk(v,k)
                    if r is not None: return r
            return None
        v = fk(j,'iptm')
        if v is not None and (best is None or v > best[0]): best = (v, cj)
    if best:
        cif = best[1].rsplit('summary_confidence',1)[0]
        if not cif.endswith('.cif'): cif = cif + '.cif'
        if os.path.exists(cif):
            cp(cif, structs/f'{cid}_best_pose.cif'); n_st += 1
# raw/: compact native outputs
RAW = R/'raw'
for rel, name in [('runs/EVAL/ev_protenix_scores.csv','ev_protenix_scores.csv'),('runs/EVAL/ev_refine_scores_v2.csv','ev_refine_scores.csv'),
                  ('runs/EVAL/ev_iface.csv','ev_iface.csv'),('runs/EVAL/ev_seqmetrics.csv','ev_seqmetrics.csv'),
                  ('runs/EVAL/ev_boltz2_summary.json','ev_boltz2_summary.json'),('runs/EVAL/ev_select_report_run004_v2.json','ev_select_report_run004.json'),
                  ('runs/EVAL/boltz2/bz_collect_count_fix.patch','bz_collect_count_fix.patch'),
                  ('runs/out_h3l3_n32','diffab_out_manifest.json'),('runs/W2/outputs/w2_samples_raw.csv','igdesign_w2_samples_raw.csv'),
                  ('runs/W2/outputs/w2_collect.json','igdesign_w2_collect.json'),('runs/W3/outputs/w3_collect.json','diffab_w3_collect.json'),
                  ('runs/EVAL/protenix_msa_stats.json','protenix_msa_stats.json')]:
    src = ROOT/rel
    if src.exists(): cp(src, RAW/name)
print('results core done; structures copied:', n_st)