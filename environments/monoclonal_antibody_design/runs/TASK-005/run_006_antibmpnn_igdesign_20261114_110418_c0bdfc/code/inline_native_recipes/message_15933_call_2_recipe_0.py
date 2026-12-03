import urllib.request, json
fasta = urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/Q08380.fasta").read().decode()
xml = urllib.request.urlopen("https://rest.uniprot.org/uniprotkb/Q08380.xml").read().decode()
print("=== FASTA ===")
print(fasta)
import re
print("=== FEATURES (signal, glyco, domain) ===")
# strip namespace for readability
entries = re.findall(r'<feature[^>]*type="([^"]+)"[^>]*description="([^"]*)"[^>]*>(.*?)</feature>', xml, re.S)
for t,d,body in entries:
    if any(k in t.lower() for k in ["signal","glycosylation","domain","region","chain","peptide"]):
        pos = re.findall(r'position="(\d+)"', body)
        rng = re.search(r'begin="(\d+)"[^>]*end="(\d+)"', body)
        loc = f"{rng.group(1)}-{rng.group(2)}" if rng else (pos[0] if pos else "?")
        print(f"{t:22s} {loc:>10s} {d[:70]}")
open("/home/boltzmann10/.sci/cache/scratch/Q08380.fasta","w").write(fasta)
open("/home/boltzmann10/.sci/cache/scratch/Q08380.xml","w").write(xml)
print("saved to scratch")