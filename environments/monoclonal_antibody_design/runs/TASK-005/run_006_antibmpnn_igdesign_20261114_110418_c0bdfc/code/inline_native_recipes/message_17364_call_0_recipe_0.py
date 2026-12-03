import sys
sys.path.insert(0,'.')
# replicate parser logic verbosely on a few lines
path="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/src/task_005_gal3bp_glycan_aware_interface_refinement/gal3bp_w1_ref_complex/inputs/anarci_out"
cur=None; idx=0; H={}
for i,line in enumerate(open(path)):
    if line.startswith("#"):
        name=line[1:].strip(); cur = "H" if "_VH" in name else "L"; idx=0; continue
    if line.startswith("//"): cur=None; continue
    parts=line.split()
    if parts and parts[0]==cur and len(parts)>=2:
        idx+=1
        try: imgt=int(parts[1])
        except ValueError:
            print("skip non-int:", repr(line)); continue
        H.setdefault(cur,{})[imgt]=idx
print("H map size:", len(H.get('H',{})), "L map size:", len(H.get('L',{})))
h=H.get('H',{})
print("H IMGT 27-38 idx:", sorted(v for k,v in h.items() if 27<=k<=38))
print("H IMGT 56-65 idx:", sorted(v for k,v in h.items() if 56<=k<=65))
print("H IMGT 105-117 idx:", sorted(v for k,v in h.items() if 105<=k<=117))
l=H.get('L',{})
print("L IMGT 27-38 idx:", sorted(v for k,v in l.items() if 27<=k<=38))
print("L IMGT 105-113 idx:", sorted(v for k,v in l.items() if 105<=k<=113))
