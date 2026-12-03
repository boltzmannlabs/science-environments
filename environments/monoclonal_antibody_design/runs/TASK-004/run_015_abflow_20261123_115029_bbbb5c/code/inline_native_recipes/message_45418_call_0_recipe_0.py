# Prepare the smoke-test test set JSON for struct_generate: bridged antibody + antigen as ONE complex pdb.
# E2EDataset expects JSON lines with pdb_data_path pointing at a PDB. Check what fields it needs (heavy/light/antigen chains).
import subprocess
r=subprocess.run(['sed','-n','1,80p','/home/boltzmann10/lcat_task004/AbFlow/data/dataset.py'],capture_output=True,text=True)
print(r.stdout[:3000])
