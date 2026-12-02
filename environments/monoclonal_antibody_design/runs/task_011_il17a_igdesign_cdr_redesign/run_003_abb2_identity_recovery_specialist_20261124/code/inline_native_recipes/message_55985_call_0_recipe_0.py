import json, hashlib
D='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/research/returns'
rev={
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/tasks/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign.md':'research/evidence_snapshot/task_definition_task011.md',
 '/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_011_il17a_igdesign_cdr_redesign/reference.md':'research/evidence_snapshot/benchmark_reference_task011.md',
 '/home/boltzmann10/.sci/installs/5e04752af021f2a7/environments/0e455678de25453da64d919392205c35/workspace/plugins/boltzmann/skills/boltzmann-tools/references/tool-contracts.v1.json':'research/evidence_snapshot/tool_contracts_v1.json',
}
expected={'antigen-researcher-v2':'6989ec813e8a301d5f2bbf17048939ae42694b4f69ae4664cffe3cc34f83cecf',
          'antibody-tool-scout-v2':'c08ae0a5ed182ea7cd814d1b8e0ecc67c382d49043bbdc8e92c4a0afdeec369f'}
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
