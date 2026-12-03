# Diagnose the CSP smoke output properly: is the 16.4A framework RMSD a writer-frame artifact or a genuine refold?
# to_cplx rebuilds the whole antibody from model X for ALL residues (struct_only=True, cmask covers design region).
# Check the actual AbFlowStruct behavior: struct_only means S is NOT masked (sequence passthrough) but X IS refolded
# for the whole antibody? Look at what cmask is in the dataset for cdr=None.
import subprocess
r=subprocess.run(['grep','-n','cmask','/home/boltzmann10/lcat_task004/AbFlow/data/dataset.py'],capture_output=True,text=True)
print(r.stdout[:1500])
