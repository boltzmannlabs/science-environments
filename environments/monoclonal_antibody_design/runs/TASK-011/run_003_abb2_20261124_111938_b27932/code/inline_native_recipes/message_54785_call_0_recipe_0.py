import json, hashlib, shutil
R='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
shutil.copyfile(R+'/results/benchmark_comparison.csv', R+'/results/benchmark_comparison_v3.csv')
d=json.load(open(R+'/.execution/replacement_boltz2_metrics_v3.json'))
d.update({'id':'S_benchmark_comparison_v3','operation':'write_benchmark_comparison','tool':'local analysis (executed vs released CSV reference values with scope labels; versioned re-registration)','version':'3',
 'inputs':[{"from_stage":"S_igdesign_hcdr3_aar","path":"results/raw/igdesign_hcdr3_aar.json"},
           {"from_stage":"S_igdesign_hcdr123_aar","path":"results/raw/igdesign_hcdr123_aar.json"},
           {"from_stage":"S_boltz2_metrics_v3","path":"results/raw/boltz2_metrics_v3.json"},
           {"path":"inputs/Afasevikumab-IL17A.csv","sha256":"71aeb8448410ddadd9ca65c126b7663399a5357eb51ffc80918c01071d24dd44"}],
 'parameters':{"released_reference":"inputs/Afasevikumab-IL17A.csv positive-control scRMSD rows","scope_note":"different predictors/protocols; reference context only","antigen_qualification":"executed conditioning used 6PPG IL-17F; exact IL-17A target-conditioned evidence unavailable"},
 'depends_on':['S_igdesign_hcdr3_aar','S_igdesign_hcdr123_aar','S_boltz2_metrics'],
 'outputs':[{"path":"results/benchmark_comparison_v3.csv"}],
 'required_endpoints':['ep_benchmark_reference_comparison']})
json.dump(d,open(R+'/.execution/replacement_benchmark_comparison_v3.json','w'),indent=2)
print('cmp_v3',sha(R+'/results/benchmark_comparison_v3.csv'))
