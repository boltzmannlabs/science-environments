p='benchmark_figures.py'
t=open(p).read()
old="""box(4.35, 6.4, 1.7, 0.7, 'epitope_abgen (Boltzmann)\\n6afb04eb9850a93adf684c8f\\nsubmitted 13:28:11Z', '#fdeecb')
box(6.35, 6.4, 1.75, 0.7, 'PENDING REMOTE\\nresult endpoint 404;\\npoller active, not resubmitted', '#fdeecb')"""
new="""box(4.35, 6.4, 1.7, 0.7, 'epitope_abgen remote\\nunresolved (result 404;\\nnot resubmitted)', '#fdeecb')
box(6.35, 6.4, 1.75, 0.7, 'Same-method local v2\\n(complete conditioning,\\naudited): 0 of 4\\neligible passed QC', '#f2d7d5')"""
assert old in t, 'pattern not found'
t=t.replace(old,new)
open(p,'w').write(t)
print('figure script patched')
