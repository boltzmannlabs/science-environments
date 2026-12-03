txt=open('/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py').read()
lines=txt.splitlines()
# print main() fully
start=next(i for i,l in enumerate(lines) if l.startswith('def main()'))
print('\n'.join(lines[start:start+120]))
