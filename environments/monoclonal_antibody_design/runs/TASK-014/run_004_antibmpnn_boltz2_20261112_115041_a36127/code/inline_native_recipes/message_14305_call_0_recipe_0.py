import json
p = "/home/boltzmann10/.sci/installs/2f6cfbb8b5ec21d0/environments/b4d669922af44136b311cf4fe0e34aa7/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json"
c = json.load(open(p))
tools = c['tools']
t = tools.get('stability-binding-ddg', {})
sub = t.get('submission', {})
print("purpose:", t.get('purpose', '')[:300])
print("status:", t.get('status'), "| contract_status:", t.get('contract_status'))
print("required_fields:", json.dumps(t.get('required_fields'), indent=1)[:1800])
print("optional_fields:", json.dumps(t.get('optional_fields'), indent=1)[:800])
print("wire_job_name:", sub.get('wire_job_name'))
print("payload_shape:", json.dumps(sub.get('payload_shape'), indent=1)[:800])
print("input_files:", json.dumps(t.get('input_files'), indent=1)[:600])
print("variants:", json.dumps(t.get('variants'), indent=1)[:900])
