# The KeyError 'huJ3p' — where does a 5-char name come from? Our parent.fasta is in PREP dir; 
# but the failing input path shown is parent.fasta — OK. The name 'huJ3p' is likely from MSA processing
# where the record gets written into an a3m with the id truncated at some pipe handling... 
# Actually! In parse_fasta, molecule protein id = 'huJ3parent', msa=None. In schema, msa None->0 auto MSA. 
# Then chain_to_msa['huJ3parent']=0. The KeyError means chain['name'] != 'huJ3parent' — chain_data names come from
# chains dict keys... 
# WAIT: check main.py process_input — it may prepend/modify the name. Look at how MSA dir + records are written.
import subprocess
r = subprocess.run("grep -n 'huJ3\\|stem\\[:\\|name =' /home/boltzmann10/anaconda3/envs/struct-filter/lib/python3.10/site-packages/boltz/main.py | head -20", shell=True, capture_output=True, text=True)
print(r.stdout)
