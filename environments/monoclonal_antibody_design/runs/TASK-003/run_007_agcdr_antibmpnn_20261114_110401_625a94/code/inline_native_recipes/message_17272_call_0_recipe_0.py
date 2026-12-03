seqs = []
name=None
for line in open('ab_des_output_0_mpnn.fasta'):
    line=line.strip()
    if line.startswith('>'): name=line[1:].split()[0]
    else: seqs.append((name,line))
for n,s in seqs[:6]:
    print(n, len(s))
    print(s)
# check which anchors exist
vh=[s for n,s in seqs if n.endswith('_H')][0]
vl=[s for n,s in seqs if n.endswith('_L')][0]
for a in ['AMS','WVRQAPGKGLEWVSAI','TYYADSVKGRFTISRDNSKNTLYLQMNSLRAEDTAVYYCAK','WGQGTLVTV','WYQQKPGKAPKLLI','GVPSRFSGSG','FGQGTKVEIK','ADSVKGRFTIS']:
    print(a, 'VH@', vh.find(a), 'VL@', vl.find(a))
