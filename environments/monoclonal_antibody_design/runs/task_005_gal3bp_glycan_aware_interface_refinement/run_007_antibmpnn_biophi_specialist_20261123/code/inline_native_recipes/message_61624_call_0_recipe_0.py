from sci_tools import read_file
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_issues_4_5_10_11_20261125T124319Z/BENCHMARK_ISSUES.md"
c=read_file(p,offset=1,limit=200)["content"]
# print task5 section
import re
idx=c.find("task_005"); print(c[:1500])
print("\n=== TASK5 markers ===")
for m in re.finditer(r"Task\s*5|task_005|task5", c, re.I):
    print(m.start(), c[max(0,m.start()-60):m.start()+500].replace("\n"," ")[:560]); print("---")
