# Model file is clean. Then maybe the REFERENCE extraction is wrong: 6PPG H chain might not start at residue 1
# in ATOM records order... we verified. Last idea: compare our reference to the COMPLEX orientation used by
# the CSV protocol. Actually wait: check whether chain H of 6PPG and chain B are BOTH fabs, and my earlier
# contact analysis showed H contacts F antigen 198 pairs. But maybe the numbering of H includes an offset
# vs the CSV VH because H could contain a leader or missing loops.
# Compare H first 10 residues to CSV VH first 10:
VH="EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS"
T2O={'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq=[];seen=set()
for l in open('inputs/6ppg.pdb'):
    if l.startswith('ATOM') and l[21]=='H':
        rn=l[22:27]
        if rn not in seen:
            seen.add(rn); seq.append(T2O.get(l[17:20].strip(),'X'))
s=''.join(seq)
print("H[:20]:", s[:20])
print("VH[:20]:", VH[:20])
print("match:", s[:len(VH)]==VH)
# OK if match then reference is right. The only remaining explanation: Boltz2 predicted a poor/different
# conformation for this Fv (low quality for this target), OR the model chains A/B are swapped relative to
# sequence position: A=123 residues -> must be VH (123) - verified identity check passed.
print("identity already verified in analyzer: sequence_verified all True")
