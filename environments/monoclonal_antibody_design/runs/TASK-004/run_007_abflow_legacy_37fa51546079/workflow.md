# run_007 workflow (WF-C route b)
1. Non-native poly-GLY placeholder bridge (v6: Hermite trace + repair relaxation + bond projection; independently verified 0 nonbonded clashes, 12.42 A antigen clearance, framework byte-identical).
2. Pep-cache gate: CSP ckpt flags pep_seq/pep_struct=True; released test.pkl is reference-derived -> NOT used; fold run WITHOUT --pep_file (zeros paratope X/S). Antigen surface from released test_surf.pkl disclosed (reference-derived antigen-side; no H3 info).
3. CSP single fold: struct_generate.py, ckpt e079d3cf, repo df39b478, env abflow_benchmark, shared GPU lock (7.7 s). Output complete 126-res VH incl. H3 window.
4. Sequential renumber (service AntiBMPNN rejects IMGT icodes; attempt 6b059dbb failed, preserved) -> AntiBMPNN window 96-114, 32 seqs (job 6b059ec9).
5. Freeze before native unseal (32 candidates, 20 unique H3).
6. EP1-EP9 evaluation vs native (unsealed post-freeze); packaging; review.
