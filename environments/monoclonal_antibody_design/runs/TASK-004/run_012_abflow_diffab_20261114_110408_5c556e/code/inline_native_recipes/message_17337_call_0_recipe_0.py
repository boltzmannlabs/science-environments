import json
p = 'run_5bv7_abflow/metrics_summary.json'
s = json.load(open(p))
s['metric_definitions'] = {
    'AAR H3': 'CDR-H3 identity fraction, positions 95-113 (19 aa) of heavy chain, authors cal_metrics',
    'CAAR H3': 'AAR restricted to H3 residues in antigen contact (<6.6 A any-atom) in native',
    'RMSD(CA) aligned': 'whole-antibody (VH+VL) CA RMSD AFTER Kabsch superposition (compute_rmsd aligned=False applies kabsch)',
    'RMSD(CA) CDRH3': 'CDR-H3 CA RMSD in complex frame WITHOUT superposition (compute_rmsd aligned=True skips kabsch) — paper Appendix C Table-1 RMSD definition',
    'RMSD(CA) CDRH3 aligned': 'CDR-H3 CA RMSD after Kabsch superposition of the loop itself',
    'TMscore': 'TM-score of antibody (H+L merged), TMscore binary in repo',
    'LDDT': 'lDDT of antibody vs native, lddt binary (-x); agreement-to-reference, NOT predicted confidence',
    'DockQ': 'DockQ v1 (repo binary) on antigen vs CDR-H3-only reduced complex (cdrh3_only=True, HERN-consistent)',
}
json.dump(s, open(p, 'w'), indent=2)
print('patched')
