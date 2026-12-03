import re
flight = open('trem2_target_flight.txt').read()
# find sequence field on the target record
for key in ['"sequence"','construct','pdb','PDB','structureUrl','ectodomain','residues']:
    for m in re.finditer(re.escape(key), flight):
        s = flight[m.start()-100:m.start()+400]
        print(f"--- {key} @ {m.start()}")
        print(s[:480].replace('\\n',' '))
        break
