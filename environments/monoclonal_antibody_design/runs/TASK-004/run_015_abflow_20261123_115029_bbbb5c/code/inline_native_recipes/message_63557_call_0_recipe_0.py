import subprocess, json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
for stage,arts,summary in [
 ('r-s0-intake',['runs/s8_fullatom_candidates/intake_verification.json'],'S0 intake verified: all 4 hashes match (freeze d69b49f9, shortlist 4038cfb, fasta 7834141d, recovery 6cf873b6); 32 ids/20 unique/19-res/WITHHELD all pass'),
 ('r-s1-injection',['src/injected/injection_verification.json','src/injected/injected_test_set.jsonl','src/injected/injection_gate.json'],'S1 injection adapter unit-tested: 32 injected full-atom complexes, 0 failures; only H3 residue names changed, all coordinates/out-of-window residues byte-identical; 0 HETATM; chains A/B/C intact')]:
    ev={'outcome':'success','summary':summary,'artifacts':[{'path':p,'sha256':sha(R+'/'+p)} for p in arts],'endpoints':[]}
    json.dump(ev,open(R+'/execution/ev_'+stage+'.json','w'))
    r=subprocess.run(['python3',L,'--root',R,'validate','--stage',stage,'--evidence',R+'/execution/ev_'+stage+'.json'],capture_output=True,text=True)
    print(stage,'->',r.stdout.strip() or r.stderr.strip()[-250:])
