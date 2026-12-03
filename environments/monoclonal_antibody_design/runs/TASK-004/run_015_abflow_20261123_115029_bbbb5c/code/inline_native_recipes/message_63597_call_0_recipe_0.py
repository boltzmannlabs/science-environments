import subprocess, json, hashlib, os
R='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124/benchmark_recovery_20261126T050919Z'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# r-s2-codesign: executed but negative geometry -> validate as negative with outcome evidence
ev={'outcome':'negative',
 'summary':'WF4-B AbFlow co-design on leakage-free bridge (job local, 7.4 s) produced one full-atom complex with H3 ARDGGYGGYGSYYYYYMDV but invalid geometry: one CA-CA bond collapsed at 1.47 A and one stretched to 35.42 A; 0 HETATM, chains A/B/C intact. Same physical-failure class as the prior campaign pose-blind outputs; not a valid candidate-specific structure. Raw outputs retained.',
 'artifacts':[{'path':'runs/s10_codesign/out/5bv7.pdb','sha256':sha(R+'/runs/s10_codesign/out/5bv7.pdb')},
              {'path':'runs/s10_codesign/out/summary.json','sha256':sha(R+'/runs/s10_codesign/out/summary.json')},
              {'path':'runs/s8_fullatom_candidates/identity_gate.json','sha256':sha(R+'/runs/s8_fullatom_candidates/identity_gate.json')}],
 'endpoints':[]}
json.dump(ev,open(R+'/execution/ev_s2_codesign.json','w'))
r=subprocess.run(['python3',L,'--root',R,'validate','--stage','r-s2-codesign','--evidence',R+'/execution/ev_s2_codesign.json'],capture_output=True,text=True)
print('r-s2-codesign:',r.stdout.strip() or r.stderr.strip()[-300:])
