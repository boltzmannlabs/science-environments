# Continue the pep-cache inspection: what does the released test.pkl contain for 5bv7?
# CRITICAL: pep_seq=True + pep_struct=True means if use_pep is on with the released test.pkl,
# X/S at the paratope (H3) would be replaced by the CACHED (native!) H3. This is the leak the user warned about.
# Find the released test.pkl and check its 5bv7 entry provenance.
import subprocess
r=subprocess.run(['find','/home/boltzmann10/lcat_task004','-maxdepth','4','-name','*.pkl'],capture_output=True,text=True)
print(r.stdout)
