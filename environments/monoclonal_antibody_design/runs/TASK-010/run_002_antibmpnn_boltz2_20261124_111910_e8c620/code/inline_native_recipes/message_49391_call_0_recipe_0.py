import json, hashlib, os
root = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/'
p = root + '.execution/plan_v1.json'
d = json.load(open(p))
# Give every stage at least one frozen existing input (the plan basis / task file) to satisfy ledger freeze semantics.
task_file = '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_010_chimera_epitope_conditioned_cdr_design.md'
tf_h = hashlib.sha256(open(task_file,'rb').read()).hexdigest()
base_input = {"path": task_file, "role": "task_definition", "sha256": tf_h}
for s in d['stages']:
    if not s['inputs']:
        s['inputs'] = [dict(base_input)]
    else:
        for a in s['inputs']:
            fp = a['path']
            if not os.path.isabs(fp): fp = root + fp
            a['path'] = fp
            if a.get('sha256') is None:
                a['sha256'] = hashlib.sha256(open(fp,'rb').read()).hexdigest()
json.dump(d, open(p,'w'), indent=2)
print('ok; stages:', len(d['stages']))