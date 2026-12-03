from sci_tools import terminal
# Verify peptides API and self-test values before writing the full script
code = '''
import peptides, inspect
p = peptides.Peptide("GSIFNQYA")
pd = p.physical_descriptors()
print("pd type:", type(pd), "pd1:", pd.pd1, "pd2:", pd.pd2)
print("charge:", peptides.Peptide("GSIFNQYA").charge(pH=7.4, pKscale="Lehninger"))
p3 = peptides.Peptide("ARSKSTYISYNSNGYDY")
d3 = p3.physical_descriptors()
print("cdr3 pd1,pd2:", d3.pd1, d3.pd2, "charge:", p3.charge(pH=7.4, pKscale="Lehninger"))
print("version:", peptides.__version__ if hasattr(peptides,"__version__") else "n/a")
'''
r = terminal(f"/home/boltzmann10/anaconda3/envs/igdesign/bin/python -c '{code}'")
print(r["output"])
