
import re
with open('/home/boltzmann10/.sci/cache/scratch/lgals3bp.xml') as f:
    xml = f.read()

# Find the features section
idx = xml.find('glycosylation site')
print(xml[idx-200:idx+800])
