import json, csv, hashlib, datetime, glob

# fix unique-residue hotspot counts from matched metrics
raw=json.load(open('w3_protenix/matched_interface_metrics.json'))
w3={}
for k,v in raw.items():
    uni=sorted(set(v['hotspots']))
    w3[k]={'hotspots_unique':uni,'n_hotspots_unique':len(uni),'hbonds':v['hbonds'],'clashes':v['clashes'],
           'plddt':v['plddt'],'ptm':v['ptm'],'iptm':v['iptm'],'ranking_score':v['ranking']}
    print(k, uni, 'iptm', v['iptm'])

# load existing bundle metrics, ADD w2/w3 sections (preserve all W1 content)
m=json.load(open('pdl1_results/metrics.json'))
m['w2_platform']={
 'job_name':'epitope_abgen','doc_id':'6aff4f14ed8fe7fa991f8ad9',
 'experiment_name':'Target-Aware CDR Designer / Epitope Conditioned Antibody Generation - 20261119-193338Z - 93caa8',
 'status':'OUTCOME_UNKNOWN — result-service blocker',
 'detail':'Submission accepted 2026-11-19T19:33:38Z; first boltzmann_status returned "No Output Found" (status unknown, safe_to_retry false). Per plugin contract: polling ended, no resubmission, job outcome unknown pending service fix or explicit recheck request.',
 'inputs':{'antigen':'w2_platform/inputs/w2_antigen_pdl1_A.pdb (sha256 59fccc0f...)','antibody':'w2_platform/inputs/w2_antibody_framework_HL.pdb (sha256 54311bda...)'},
 'pose_provenance':'W1 Boltz2 cand_038 model (ipTM 0.8899) split into antigen A / antibody B+C; H5 coordinates NOT used for generation',
 'request':'w2_platform/w2_request.json','receipt':'w2_platform/submission_receipt.json'}
m['w3_protenix_cross_predictor']={
 'model':'protenix-v2 local checkpoint reuse (APRIL_EXPERimentation sha256 8f931f9774a396b6...), no download',
 'protocol':'matched to W1 Boltz2 construct: A=PD-L1 115, B=VH 120, C=VL 107, linker omitted; use_msa=False, seed 42, 1 sample, cycle 4, step 60, bf16; GPU peak ~3.8 GB, single process',
 'matched_results':w3,
 'construct_sensitivity_finding':'An initial intact-scFv (242aa single chain) run showed 0-1/5 hotspot engagement and ipTM 0.25-0.36 for the same sequences; the matched split-chain construct shows full epitope engagement. Epitope-engagement conclusions are construct-convention-sensitive under Protenix; both runs preserved (w3_protenix/raw = scFv, w3_protenix/raw_matched = split).',
 'cross_predictor_reading':'Epitope engagement agrees across Boltz2 and Protenix for the shortlist (all cover 5/5 hotspots under matched construct). However Protenix ranks parent_control ipTM 0.7798 ABOVE every redesigned candidate (0.39-0.72); Boltz2 ranked candidates 0.70-0.89. Cross-predictor disagreement on candidate-vs-parent ordering is UNRESOLVED and is escalated, not averaged.'}
json.dump(m,open('pdl1_results/metrics.json','w'),indent=1)

# benchmark_comparison.csv: append cross-predictor rows (preserve original rows)
rows=list(csv.reader(open('pdl1_results/benchmark_comparison.csv')))
rows.append([])
rows.append(['Cross-predictor extension (this run)','Protenix ipTM (matched construct, this run)','Boltz2 ipTM (W1)'])
rows.append(['metric','protenix-v2 local','boltz-2 2.2.1 local','note'])
for k in ['cand_002','cand_034','cand_038','cand_050','cand_061','parent_control']:
    rows.append([k,w3[k]['iptm'],'(parent: n/a in W1 screened set)' if k=='parent_control' else '','hotspots '+','.join(map(str,w3[k]['hotspots_unique']))])
with open('pdl1_results/benchmark_comparison.csv','w',newline='') as f: csv.writer(f).writerows(rows)

# cross-predictor shortlist addendum
with open('pdl1_results/cross_predictor_shortlist.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['candidate','boltz2_iptm_W1','protenix_iptm_W3','protenix_hotspots_W3','protenix_hbonds','protenix_clashes','cross_predictor_note'])
    b={'cand_002':0.7422,'cand_034':0.7021,'cand_038':0.8899,'cand_050':0.7487,'cand_061':0.7165}
    for k in ['cand_002','cand_034','cand_038','cand_050','cand_061']:
        w.writerow([k,b[k],w3[k]['iptm'],len(w3[k]['hotspots_unique']),w3[k]['hbonds'],w3[k]['clashes'],
                    'engagement agrees; ranking disagrees (see report)'])
    w.writerow(['parent_control','not screened in W1',w3['parent_control']['iptm'],5,w3['parent_control']['hbonds'],w3['parent_control']['clashes'],'Protenix ranks parent above all candidates'])
print('metrics.json, benchmark_comparison.csv, cross_predictor_shortlist.csv updated')
