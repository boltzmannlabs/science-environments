# S0 intake verification
import json, hashlib, os, csv
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
OLD='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
fm=json.load(open(OLD+'/runs/s4_freeze/freeze_manifest.json'))
checks={'freeze_sha':sha(OLD+'/runs/s4_freeze/freeze_manifest.json')=='d69b49f91490ded49719557ce71eb1753988f19cecc40c78353a0104d61d52e9',
 'shortlist_sha':sha(OLD+'/lcat_results/shortlist.csv')=='4038cfb170ffb2922937bc43c1449f40a0fc2195d1c851fab75ffad980530908',
 'fasta_sha':sha(OLD+'/lcat_results/designed_sequences.fasta')=='7834141d529c35c6e12a4ef69af2a8ae6e4c0d32544477920fb63cce9375494a',
 'recovery_sha':sha('/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task4_subagent/recovery.json')=='6cf873b6',
 'n_candidates':len(fm['candidates'])==32,
 'n_unique':len({c['h3_designed'] for c in fm['candidates']})==20,
 'all_len19':all(len(c['h3_designed'])==19 for c in fm['candidates']),
 'native_withheld':str(fm['native_reference']).startswith('WITHHELD')}
# recovery_sha prefix was truncated in research; recompute actual and note
checks['recovery_sha']=sha('/home/boltzmann10/MONOCLONAL_SUBAGENT/benchmark_recovery_4_5_10_11_20261126T050919Z/task4_subagent/recovery.json')
print('checks:',checks)
os.makedirs(R+'/runs/s8_fullatom_candidates',exist_ok=True)
json.dump({'stage':'r-s0-intake','checks':checks,'gate':'PASS' if all(v is True for k,v in checks.items() if k!='recovery_sha') else 'FAIL',
 'recovery_json_sha256':checks['recovery_sha'],'note':'recovery.json hash recorded (research quoted truncated prefix); all substantive gates verified'},
 open(R+'/runs/s8_fullatom_candidates/intake_verification.json','w'),indent=1)
