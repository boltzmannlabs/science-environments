from abnumber import Chain
seq='EVQLVESGGGLVQPGGSLRLSCAASGFDISLGYIHWVRQAPGKGLEWVARIYAGFSGYTRYADSVKGRFTISADTSKNTAYLQMNSLRAEDTAVYYQAYSSIASAGGGFYAMDYWGQGTL'
c=Chain(seq,scheme='imgt')
print(c.chain_type, c.cdr1_seq, c.cdr2_seq, c.cdr3_seq)
print('keys first,last',list(c)[0],list(c)[-1])
