import subprocess
# find su.crop
out = subprocess.run(['grep','-rn','def crop','src/'],capture_output=True,text=True,cwd='/home/boltzmann10/agent_sci_boltpro_errors_tools/igdesign')
print(out.stdout)
