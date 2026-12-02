from sci_tools import read_file
p="/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_issues_4_5_10_11_20261125T124319Z/BENCHMARK_ISSUES.md"
c=read_file(p,offset=23,limit=16)["content"]
print(c)