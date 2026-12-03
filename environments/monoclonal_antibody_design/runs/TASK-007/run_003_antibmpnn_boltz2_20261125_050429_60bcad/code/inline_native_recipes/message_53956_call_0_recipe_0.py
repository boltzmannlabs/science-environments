from sci_tools import terminal
# Now I need to proceed with the remaining stages:
# 3. Check design validity (protected identities, sequence length, framework preservation, duplicate handling)
# 4. Predict physicochemical properties (residue-volume, hydrophilicity, net charge)
# 5. Compare and report (apply selection rule, summarize differences)
#
# Let me first write a script to process the generated sequences and do validity checks,
# then calculate the properties using the peptides library as declared in predeclaration.json

# First, let me check if the peptides library is available
r = terminal("python3 -c 'import peptides; print(peptides.__version__)' 2>&1 || /home/boltzmann10/anaconda3/bin/python -c 'import peptides; print(peptides.__version__)' 2>&1")
print(r["output"])
