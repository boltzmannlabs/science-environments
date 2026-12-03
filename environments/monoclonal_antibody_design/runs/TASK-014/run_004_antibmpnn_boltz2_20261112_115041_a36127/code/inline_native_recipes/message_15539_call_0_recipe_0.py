# Inspect contract_fixtures.py protocol-building to copy the exact shapes
import re
src = open("/home/boltzmann10/Naga_jyothi/antibody_benchmarks_agent_scientist/science-environments/environments/antibody_design/tests/monoclonal_antibody_with_reference/contract_fixtures.py").read()
print(len(src), "chars")
# find rule/method shapes
m = re.search(r'"rules".*?"methods"', src, re.S)
print(src[m.start():m.start()+1200] if m else "rules block not found")