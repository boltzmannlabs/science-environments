import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
rep=json.load(open(NEW+'/execution/replacement_s2.json'))
# scientific identity fields: operation, tool, version, parameters, seed, required_endpoints
# Add a version bump note in version (metadata-only change distinguishing the output-slot repair)
rep['version']='plugin pin 5e04752af021f2a7/env 0e455678de25453da64d919392205c35; contracts 06987e8c; output-slot v2 (file manifest)'
json.dump(rep,open(NEW+'/execution/replacement_s2.json','w'),indent=1)
print('version field updated')
