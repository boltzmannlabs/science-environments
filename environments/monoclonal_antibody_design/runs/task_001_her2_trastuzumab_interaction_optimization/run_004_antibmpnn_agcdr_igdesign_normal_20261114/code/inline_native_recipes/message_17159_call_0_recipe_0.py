import re
path = "/home/boltzmann10/.sci/profiles/monoclonal_antibody_design_tools/.env"
new = "ff2f961dfacb1286118c5b12d1f134c0d0e634fded0e8cd721f1d4aaf633faeb"
txt = open(path).read()
txt2 = re.sub(r"(?m)^BOLTZMANN_API_KEY=.*$", "BOLTZMANN_API_KEY=" + new, txt)
assert txt2 != txt or ("BOLTZMANN_API_KEY=" + new) in txt
open(path, "w").write(txt2)
print("updated; key prefix now:", open(path).read().split("BOLTZMANN_API_KEY="[REDACTED]"...")
