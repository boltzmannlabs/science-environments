# Wait — output numbering is CONTIGUOUS (no gaps). The service renumbered VH 1..107 compactly.
# So the original IMGT numbering (with 104->118 mask jump and IMGT gaps) was replaced by sequential numbering.
# The moved residues (chain A 25-32, 50-57) are CDR1/CDR2 regions in the COMPACT numbering.
# CRITICAL: did the output CONTAIN the CDR-H3 region at all? VH=107 residues contiguous: our masked VH was 107 residues => NO H3 was generated.
# The H3 gap was NOT filled: the tool treated the gapped chain as complete and redesigned only H1/H2 (heavy) + L1/L2/L3 (light).
# Check: which residues correspond to CDR3 in compact numbering? 126-19=107: H3 simply absent.
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
import json
# Sanity: designable_cdr_residues=35 = VH 16 + VL 19. H3 excluded because absent from input.
print('CONCLUSION: service renumbered the gapped VH to 1..107 contiguous;')
print('CDR-H3 region absent in all outputs (VH length 107 = 126-19).')
print('Redesigned: VH CDR1+CDR2 (16 res) + VL CDR1/L2/L3 (19 res).')
print('Tool cdr_rmsd 16.8-22.3 A measures the redesigned CDR set vs its own renumbered input frame (unaligned), not H3.')
# record pilot verdict
verdict={
 'pilot_job':{'job_name':'agcdr_diff','doc_id':'6b056214c45f4015f0eb3825','state':'succeeded','runtime_s':83},
 'pilot_question':'does agcdr_diff fill a 19-residue internal CDR-H3 gap on the masked input?',
 'observed_behavior':{
   'renumbering':'service renumbered all chains sequentially (VH=A 1..107, VL=B 108..216, antigen=C 217..593), discarding IMGT numbering including the mask jump',
   'gap_handling':'H3 gap NOT filled: output VH length 107 = masked VH length (126-19); no residues generated between the former anchors',
   'redesigned_regions':'VH CDR1/CDR2 (16 residues: compact 25-32, 50-57) + VL CDR1/L2/L3 (19 residues); antigen untouched (0 moved)',
   'sequences':'all 8 samples: sequence IDENTICAL to masked input (passthrough) — no new sequence content',
   'coordinates':'CDR backbone coordinates moved (max 18.8-34.3 A in service frame; unaligned measure)',
   'tool_cdr_rmsd':'16.8-22.3 A over its redesigned CDR set (service definition, unaligned)'},
 'pilot_verdict':'NEGATIVE for the WF-B hypothesis: agcdr_diff does not reconstruct a missing CDR-H3 from a gapped input; it renumbers and redesigns only the CDRs present. The H3 reconstruction objective cannot be met by this lane.',
 'classification':'valid scientific negative (input-compatibility), preserved per protocol; not a tool malfunction',
 'precedent_consistency':'matches the 2026-11-20 unmasked-input run (H3 passthrough) — the tool never (re)generates a CDR that is absent from its input',
 'disposition':'WF-B terminal for H3 reconstruction; record negative; evaluate the returned samples as what they are (H1/H2+L redesigns with H3 absent) or discard; proceed to WF-C route decision'
}
json.dump(verdict,open(NEW+'/runs/s2_agcdr/pilot_verdict.json','w'),indent=1)
print('pilot_verdict.json written')
