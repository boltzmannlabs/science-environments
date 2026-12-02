# The designed H3 has a different LENGTH (loop length sampling): native H3 16 ARQKFYTGGQGWYFDL vs designed ...CARLRGVYDGGSYYMDVWG...
# DiffAb codesign samples H3 length? It should keep native length by default. designed H3 region ends with ...YYMDVWG (MDVWG=WGQG motif)
# Count: designed loop between CAR and WGR: LRGVYDGGSYYMDV = 14 vs native 16 -> insertion/deletion at boundary. Aligner maps 15/16 — one H3 residue unmapped.
# This is a genuine length-changing sample (WF-002 anticipated: sequence metrics only, or excluded by length rule).
# Policy per plan: any length-changing output gets sequence metrics only (RMSD requires equal length). Handle gracefully instead of failing.
import numpy as np, torch, json, glob
print('policy: keep conversion with len mismatch flagged; evaluator computes sequence metrics, structural metrics skipped per source (kabsch_rmsd requires equal length -> harness guards len(cdr_indices)==len(pred_coords))')
