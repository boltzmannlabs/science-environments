import json
d=json.load(open('/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/research/tool_catalog.json'))
for s in d['discovery_sources']:
    print(s.get('source'), '->', s.get('path'), 'entries:', s.get('entries'), 'state:', s.get('state'))
