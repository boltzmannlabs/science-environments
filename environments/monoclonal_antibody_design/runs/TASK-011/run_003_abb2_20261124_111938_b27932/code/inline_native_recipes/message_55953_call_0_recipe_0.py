import json, os, hashlib, shutil
ROOT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
D=ROOT+'/research/returns'
E=ROOT+'/research/evidence_snapshot'
os.makedirs(E,exist_ok=True)
mapping={
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign.md':'task_definition_task011.md',
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign/reference.md':'benchmark_reference_task011.md',
 '/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json':'tool_contracts_v1.json',
}
for src,name in mapping.items():
    dst=E+'/'+name
    shutil.copyfile(src,dst)
    print(name, hashlib.sha256(open(dst,'rb').read()).hexdigest())
for f in ['antigen-researcher-v2','antibody-tool-scout-v2','antibody-workflow-scientist-v2','evidence_review_task011']:
    p=D+'/'+f+'.json'
    d=json.load(open(p))
    changed=False
    for a in d.get('artifacts',[]):
        if a['path'] in mapping:
            a['path']='research/evidence_snapshot/'+mapping[a['path']]
            changed=True
    # also update any source strings in findings that are exact outside paths
    for fl in d.get('findings',[]):
        fl['sources']=[('research/evidence_snapshot/'+mapping[s]) if s in mapping else s for s in fl.get('sources',[])]
    if changed:
        json.dump(d,open(p,'w'),indent=2)
        print('updated',f,'sha',hashlib.sha256(open(p,'rb').read()).hexdigest())
