src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def replace(self, stage_id, replacement")
seg = src[i:i+4000]
j = seg.find("reused=set()")
print(seg[j:j+1500])