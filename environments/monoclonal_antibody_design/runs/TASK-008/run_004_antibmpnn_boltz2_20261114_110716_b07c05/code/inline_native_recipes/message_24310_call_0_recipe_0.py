p='benchmark_figures.py'
t=open(p).read()
# run_001 lane: remove internal AntiBMPNN docID (scientific diagram, no job-ID clutter)
old1="box(2.15, 9.7, 1.9, 0.7, 'AntiBMPNN (Boltzmann)\\n6afafc87239a6b9f38bf3f9f\\nCDR-only mask, 20 designs', '#cfe3f7')"
new1="box(2.15, 9.7, 1.9, 0.7, 'AntiBMPNN (Boltzmann)\\nCDR-only mask,\\n20 designs', '#cfe3f7')"
assert old1 in t; t=t.replace(old1,new1)
# run_002 lane: taller boxes to fit 4-5 text lines; shortened v2 text; arrows re-centered
old2="""# run_002 lane
box(0.1, 6.4, 1.75, 0.7, 'Same shared inputs\\nantibody_hl.pdb +\\nantigen_egfr.pdb', '#dfe9f3')
box(2.15, 6.4, 1.9, 0.7, 'agcdr_diff x2 (Boltzmann)\\nVOID: framework displaced\\n15-28 A; evidence archived', '#f7d6d6')
box(4.35, 6.4, 1.7, 0.7, 'epitope_abgen remote\\nunresolved (result 404;\\nnot resubmitted)', '#fdeecb')
box(6.35, 6.4, 1.75, 0.7, 'Same-method local v2\\n(complete conditioning,\\naudited): 0 of 4\\neligible passed QC', '#f2d7d5')
box(8.4, 6.4, 1.6, 0.7, 'AntiBMPNN + Boltz2\\nstages BLOCKED on\\nregeneration output', '#eeeeee')
arrow(1.85, 6.75, 2.15, 6.75); arrow(4.05, 6.75, 4.35, 6.75); arrow(6.05, 6.75, 6.35, 6.75); arrow(8.1, 6.75, 8.4, 6.75)"""
new2="""# run_002 lane (taller boxes: 4-5 text lines fit completely)
box(0.1, 6.15, 1.75, 1.1, 'Same shared inputs\\nantibody_hl.pdb +\\nantigen_egfr.pdb', '#dfe9f3')
box(2.15, 6.15, 1.9, 1.1, 'agcdr_diff x2 (Boltzmann)\\nVOID: framework displaced\\n15-28 A; evidence archived', '#f7d6d6')
box(4.35, 6.15, 1.7, 1.1, 'epitope_abgen remote\\nunresolved (result 404;\\nnot resubmitted)', '#fdeecb')
box(6.35, 6.15, 1.75, 1.1, 'Same-method local v2\\n(complete conditioning,\\nindependently audited):\\n0 of 4 eligible passed QC', '#f2d7d5')
box(8.4, 6.15, 1.6, 1.1, 'AntiBMPNN + Boltz2\\nstages BLOCKED on\\nregeneration output', '#eeeeee')
arrow(1.85, 6.7, 2.15, 6.7); arrow(4.05, 6.7, 4.35, 6.7); arrow(6.05, 6.7, 6.35, 6.7); arrow(8.1, 6.7, 8.4, 6.7)"""
assert old2 in t; t=t.replace(old2,new2)
open(p,'w').write(t)
print('figure script patched (taller run_002 boxes, docID removed from run_001 box)')
