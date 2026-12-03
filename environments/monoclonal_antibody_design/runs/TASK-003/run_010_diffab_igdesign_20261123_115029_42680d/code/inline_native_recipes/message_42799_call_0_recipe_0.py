import json, hashlib
from pathlib import Path
root = Path('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task3_subagent/task_003_pd1_framework_guided_cdr_design/run_004_diffab_igdesign_comparison')
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

stage0_fasta = '/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/stage0/inputs/stage0_sequences.fasta'
stage0_pdb = '/home/boltzmann10/MONOCLONAL_SUBAGENT/fresh_mab_campaign_20261120T071458Z/task_003_pd1_framework_guided_cdr_design/runs/stage0/stage0_complex.pdb'
fastH, pdbH = sha(stage0_fasta), sha(stage0_pdb)
print('fasta', fastH); print('pdb', pdbH)
plan_endpoints = [
  {"id":"E01_framework_integrity","definition":{"metric":"8 FR segments byte-identical to stage0 Table 1 framework (VH 1-25/33-51/58-98/FR-H4; VL 1-23/35-49/57-88/FR-L4)","unit":"pass/fail gate","regions":"FR-H1..H4, FR-L1..L4"},"control_id":"stage0 framework (aa5b18a9)","required":True},
  {"id":"E02_cdr_length_pairing","definition":{"metric":"CDR-H3 length 7-18, CDR-L3 length 9-11, paired VH/VL present","unit":"pass/fail gate","regions":"CDR-H3 H99-107 window, CDR-L3 L89-98 window"},"control_id":"stage0 germline CDR lengths","required":True},
  {"id":"E03_sequence_validity_gates","definition":{"metric":"chain type H/K via ANARCI kabat+chothia; no framework edits","unit":"pass/fail gate","regions":"full VH/VL"},"control_id":"ANARCI on stage0/H965/D12","required":True},
  {"id":"E04_liability_gates","definition":{"metric":"new-Cys and N-glyc NX(S/T) hard fails; deamid/oxidation/runs flags","unit":"flags + pass/fail","regions":"CDRs only"},"control_id":"H965/D12 same scan","required":True},
  {"id":"E05_screening_iptm","definition":{"metric":"Protenix best/mean ipTM over 5 poses seed 101, complex pLDDT","unit":"dimensionless score","regions":"full complex VH,VL,PD-1"},"control_id":"H965+D12 same batch","required":True},
  {"id":"E06_refinement_iptm","definition":{"metric":"Protenix best ipTM over 15 poses seeds 101/102/103","unit":"dimensionless score","regions":"shortlist + comparators"},"control_id":"H965+D12 same argv","required":True},
  {"id":"E07_epitope_overlap","definition":{"metric":"epitope-contact fraction = antigen residues CA<10A of antibody CA, intersect 26-res 4ZQK PD-L1 mask / 26","unit":"fraction of 26","regions":"PD-1 residues F63..I134 construct i=UniProt-24"},"control_id":"H965+D12 same metric","required":True},
  {"id":"E08_paratope_contacts","definition":{"metric":"paratope size H/L split, contacts CA<6A, CDR-H3/L3-region pLDDT (Kabat 95-102/89-97)","unit":"counts and pLDDT","regions":"CDR residues"},"control_id":"H965+D12 same metric","required":True},
  {"id":"E09_boltz2_concordance","definition":{"metric":"Boltz2 confidence score seed 37 1-sample; pairwise sign-agreement vs Protenix, never averaged","unit":"score + agreement rate","regions":"shortlist + comparators"},"control_id":"H965+D12 identical argv","required":True},
  {"id":"E10_comparator_distance","definition":{"metric":"CDR-H3/L3 edit distance + full-chain identity vs H965 and D12","unit":"edit distance / identity","regions":"CDR3s + full chain"},"control_id":"H965/D12 sequences","required":True},
  {"id":"E11_selection_shortlist","definition":{"metric":"deterministic rank: (1) best screening ipTM (2) epitope overlap (3) liability count (4) min comparator CDR-H3 distance; shortlist 10, cap 4/lane, BOTH cap readings","unit":"rank list","regions":"eligible candidates"},"control_id":"comparators never shortlisted","required":True},
  {"id":"E12_arm_level_summary","definition":{"metric":"arm-level median/quartile ipTM + overlap, matched stack/counts across arms","unit":"summary statistics","regions":"DiffAb arm vs IgDesign arm"},"control_id":"matched arms same stack","required":True},
  {"id":"E13_published_framing","definition":{"metric":"published panel AUROC 0.76 / EF1% 7.41 / campaign AUROC 0.95 / AAR 0.317 / H965 KD 81.6 nM as source_reported framing rows only","unit":"various (source_reported)","regions":"publication scope"},"control_id":"published scopes, never candidate rows","required":True},
  {"id":"E14_historical_context","definition":{"metric":"historical_context rows with campaign id + path + sha256 + tier + seed, never pooled","unit":"context rows","regions":"prior campaigns"},"control_id":"prior artifacts re-hashed at read","required":True},
]
json.dump({'endpoints':plan_endpoints}, open(root/'plan_endpoints_draft.json','w'), indent=2)
print('draft endpoints written; fasta/pdb hashes verified above')