import json, hashlib
D='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
rev={
 'research/evidence_snapshot/task_definition_task011.md':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign.md',
 'research/evidence_snapshot/benchmark_reference_task011.md':'/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign/reference.md',
 'research/evidence_snapshot/tool_contracts_v1.json':'/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json',
}
expected={'antigen-researcher-v2':'8d8d35d2dae99ac6b25c9833219bd780c32eff19835e94aab37f1954dca8270c',
          'antibody-tool-scout-v2':'39d51da54e3ebd20eb3ccebf5c4c650e7d95d6700477077c5bd20cc567720bbb'}
for f in expected:
    p=D+'/'+f+'.json'
    d=json.load(open(p))
    for a in d.get('artifacts',[]):
        if a['path'] in rev: a['path']=rev[a['path']]
    for fl in d.get('findings',[]):
        fl['sources']=[rev.get(s,s) for s in fl.get('sources',[])]
    json.dump(d,open(p,'w'),indent=2)
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    print(f,'restored',h[:12],'expected',expected[f][:12],'MATCH' if h==expected[f] else 'MISMATCH')
