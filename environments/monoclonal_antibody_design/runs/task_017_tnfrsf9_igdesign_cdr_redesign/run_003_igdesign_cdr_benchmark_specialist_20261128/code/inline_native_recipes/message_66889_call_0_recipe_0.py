import json, shutil, hashlib
from sci_tools import write_file
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
for sid,newid,scope,cfg,oldres,newres in [
 ('GEN_HCDR3','GEN_HCDR3_manual','hcdr3_only','runs/hcdr3_only/configs/hcdr3_only.yaml','runs/hcdr3_only/results.csv','runs/hcdr3_only/results_manual.csv'),
 ('GEN_HCDR123','GEN_HCDR123_manual','hcdr123','runs/hcdr123/configs/hcdr123.yaml','runs/hcdr123/results.csv','runs/hcdr123/results_manual.csv')]:
    shutil.copyfile(root+'/'+oldres,root+'/'+newres)
    stage={
      'id':newid,'workflow':('wf_hcdr3_only' if scope=='hcdr3_only' else 'wf_hcdr123'),
      'operation':'igdesign_masked_native_reconstruction','tool':'IgDesign@70431eef0afa','version':'70431eef0afa',
      'parameters':{'scope':[scope],'samples':100,'split':'10x10x1','random_seed':0,'temperature':0.5,
                    'dtype':'fp16','condition_on_light_chain':True,'condition_on_antigen':True,'predict_light_chain':False,
                    'launch':'MAIN local execution under shared GPU lock; identical bytes copied to a versioned output path; scheduler conversion to manual because gpu_mb was absent from the frozen plan; no scientific setting changed'},
      'inputs':[{'path':cfg,'from_stage':'PREP','role':'frozen_config'},
                {'path':'inputs/reference_structure_6MI2.pdb','sha256':'13bfd67747ff4e9e2fe978c72218b8bc59b06979a7189f5464962450fa847530','role':'structure'}],
      'depends_on':['PREP'],'outputs':[{'path':newres}],'required_endpoints':['E01','E02'],'kind':'manual',
      'command':[],'cwd':'.','resources':{'cpu':1,'ram_mb':512,'gpu':False},
    }
    p=root+f'/research/replacement_{sid}.json'; write_file(p,json.dumps(stage,indent=2)+'\n')
    print(newres, hashlib.sha256(open(root+'/'+newres,'rb').read()).hexdigest())
