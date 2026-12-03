src = open("/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py").read()
i = src.find("def replace(self, stage_id, replacement")
seg = src[i:i+2600]
j = seg.find("paths={")
print(seg[j:j+700])