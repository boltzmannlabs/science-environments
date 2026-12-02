import zipfile, json
from pathlib import Path
z = zipfile.ZipFile('/home/boltzmann10/.sci/workspace/outputs/pdbs_outputs-11.zip')
print('pdbs zip:', z.namelist())
z2 = zipfile.ZipFile('/home/boltzmann10/.sci/workspace/outputs/outputs-1.zip')
print('outputs zip:', z2.namelist()[:20])
