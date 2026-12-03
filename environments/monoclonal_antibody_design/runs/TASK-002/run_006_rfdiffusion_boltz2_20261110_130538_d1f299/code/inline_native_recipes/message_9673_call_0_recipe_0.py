from abnumber import Chain
print('abnumber ok')
for seq in ['EVQLVESGGGLVQPGGSLRLSCAASGFDISLGYIHWVRQAPGKGLEWVARIYAAGGGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYQAYTSNSSSGGFYAMDYWGQGTL']:
 c=Chain(seq, scheme='imgt')
 print(c.chain_type, c.cdr1_seq, c.cdr2_seq, c.cdr3_seq)
