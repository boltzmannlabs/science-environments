import csv
RES='/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/results/task_002_pdl1_epitope_targeted_scfv_design/run1_epitope_abgen'
# append recomb_23 to candidates.csv + shortlist.csv
r = dict(candidate_id='t002r1_bmpnn_recomb23', lane='antiBMPNN_sequence_only', backbone='placed framework (recombinant: cand2 H3 + cand3 L3)',
         status='evaluated', H3='SRWGGDGFYAMDY', L3='QQHYTTPPT', mut_H='', mut_L='',
         iptm=0.2809, complex_plddt=0.924, epitope_coverage=0.0, hotspots_hit='', h5_interface_recovery=0.0)
with open(f'{RES}/candidates.csv','a',newline='') as f:
    w=csv.DictWriter(f, fieldnames=list(r.keys())); w.writerow(r)
ev=[]
with open(f'{RES}/shortlist.csv') as f: rows=list(csv.reader(f))[1:]
ev=[x for x in rows if x[1]!='t002r1_bmpnn_recomb23']
ev.append(['13','t002r1_bmpnn_recomb23','antiBMPNN_sequence_only','0.2809','0.924','0.0','','accidental recombinant evaluated for record; negative'])
ev.sort(key=lambda x: -float(x[3]))
for i,x in enumerate(ev): x[0]=str(i+1)
with open(f'{RES}/shortlist.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(['shortlist_rank','candidate_id','lane','iptm','complex_plddt','epitope_coverage','hotspots_hit','selection_reason']); w.writerows(ev)
# metrics.csv append
with open(f'{RES}/metrics.csv','a',newline='') as f:
    w=csv.writer(f)
    for m,v in [('iptm',0.2809),('complex_plddt',0.924),('epitope_coverage',0.0)]:
        w.writerow(['t002r1_bmpnn_recomb23','candidate',m,v,'unitless' if m!='epitope_coverage' else 'fraction of 28','Boltz2 AG+scFv 2-chain prospective','structures/candidates/recomb_23_v2_boltz2_prediction.pdb'])
    w.writerow(['t002r1_bmpnn_recomb23','candidate','n_hotspots_hit',0,'count of 5','hotspots 37/39/41/96/98 within 5 A','same'])
print('appended; totals now 18 candidates, 13 evaluated')
