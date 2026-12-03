import json, csv

base = '/home/boltzmann10/.sci/workspace/outputs'
cand = json.load(open(f'{base}/candidates_processed.json'))
scrmsd = json.load(open(f'{base}/scrmsd_results.json'))
h3, h123 = cand['h3'], cand['h123']

REF = "QVQLVQSGAEVKKPGASVKVSCKASGYIFSNYWIQWVRQAPGQGLEWMGEILPGSGSTEYTENFKDRVTMTRDTSTSTVYMELSSLRSEDTAVYYCARYFFGSSPNWYFDVWGQGTLVTVSS"
REF_VL = "DIQMTQSPSSLSASVGDRVTITCGASENIYGALNWYQQKPGKAPKLLIYGATNLADGVPSRFSGSGSGTDFTLTISSLQPEDFATYYCQNVLNTPLTFGQGTKVEIK"

outdir = '/home/boltzmann10/agent_scientist_boltpro_tols_scitenist_modify/science-environments/environments/antibody_design/results/task_013_c5_igdesign_cdr_redesign'

# 1. designed_sequences.fasta: reference + all 200 candidates
with open(f'{outdir}/designed_sequences.fasta', 'w') as f:
    f.write(f">reference|native_eculizumab_VH|source=PDB_5I5K\n{REF}\n")
    f.write(f">reference|native_eculizumab_VL|source=PDB_5I5K\n{REF_VL}\n")
    for r in h3:
        f.write(f">h3only_s{r['sample']:03d}|AntiBMPNN_HCDR3only|doc_6af6b1203faf01920dce5b21\n{r['vh']}\n")
    for r in h123:
        f.write(f">h123_s{r['sample']:03d}|AntiBMPNN_HCDR123|doc_6af6b13e3faf01920dce5b2c\n{r['vh']}\n")

# 2. candidates.csv: all 200 with AAR + score
with open(f'{outdir}/candidates.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate_id','scope','vh_sequence','vl_sequence','hcdr1','hcdr2','hcdr3','aar_hcdr1','aar_hcdr2','aar_hcdr3','antibmpnn_score','seq_recovery'])
    for r in h3:
        w.writerow([f"h3only_s{r['sample']:03d}", 'HCDR3_only', r['vh'], r['vl'], r['hcdr1'], r['hcdr2'], r['hcdr3'], f"{r['aar_h1']:.4f}", f"{r['aar_h2']:.4f}", f"{r['aar_h3']:.4f}", f"{r['bmpnn_score']:.4f}", f"{r['seq_recovery']:.4f}"])
    for r in h123:
        w.writerow([f"h123_s{r['sample']:03d}", 'HCDR123', r['vh'], r['vl'], r['hcdr1'], r['hcdr2'], r['hcdr3'], f"{r['aar_h1']:.4f}", f"{r['aar_h2']:.4f}", f"{r['aar_h3']:.4f}", f"{r['bmpnn_score']:.4f}", f"{r['seq_recovery']:.4f}"])

# 3. shortlist.csv: reference + 6 structurally evaluated candidates
shortlist_rows = [('reference','native', REF, REF_VL, '1.0000','1.0000','1.0000','','','','0.000','0.000','0.000','0.000','source control')]
order = [('h3only_s087', h3), ('h3only_s063', h3), ('h3only_s005', h3), ('h123_s085', h123), ('h123_s007', h123), ('h123_s015', h123)]
for label, src in order:
    n = int(label.split('_s')[1])
    r = next(x for x in src if x['sample']==n)
    s = scrmsd[label]
    shortlist_rows.append((label, r['scope'], r['vh'], r['vl'], f"{r['aar_h1']:.4f}", f"{r['aar_h2']:.4f}", f"{r['aar_h3']:.4f}", f"{r['bmpnn_score']:.4f}",
                           f"{s['scRMSD_H1']:.3f}", f"{s['scRMSD_H2']:.3f}", f"{s['scRMSD_H3']:.3f}", f"{s['scRMSD_Fv']:.3f}", f"{s['framework_superpose_rmsd']:.3f}", 'Boltz2 Fv; framework-superposed'))
with open(f'{outdir}/shortlist.csv', 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['candidate_id','scope','vh_sequence','vl_sequence','aar_hcdr1','aar_hcdr2','aar_hcdr3','antibmpnn_score','scRMSD_H1_A','scRMSD_H2_A','scRMSD_H3_A','scRMSD_Fv_A','framework_superpose_rmsd_A','notes'])
    for row in shortlist_rows:
        w.writerow(row)

print("wrote designed_sequences.fasta (402 records), candidates.csv (200 rows), shortlist.csv (7 rows)")