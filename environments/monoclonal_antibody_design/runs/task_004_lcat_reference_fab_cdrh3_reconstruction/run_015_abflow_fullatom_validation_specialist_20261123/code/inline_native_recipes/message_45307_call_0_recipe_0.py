import subprocess, json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
L='/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime/ledger.py'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
# s2 evidence: succeeded job, but scientific outcome negative for the H3 objective
ev={'outcome':'negative',
 'summary':'agcdr_diff pilot (job 6b056214c45f4015f0eb3825, succeeded, 83 s) on the masked H3-gapped input: service renumbered chains contiguously, discarded the gap, redesigned only present CDRs (VH H1/H2 + VL L1/L2/L3, 35 designable), all sequences passthrough. No CDR-H3 was generated in any of the 8 samples (VH length 107 = 126-19). Valid scientific negative for the H3 reconstruction hypothesis; raw outputs retained.',
 'artifacts':[
  {'path':'runs/s2_agcdr/pilot_verdict.json','sha256':sha(NEW+'/runs/s2_agcdr/pilot_verdict.json')},
  {'path':'runs/s2_agcdr/out/reports/metrics.json','sha256':sha(NEW+'/runs/s2_agcdr/out/reports/metrics.json')},
  {'path':'runs/s2_agcdr/out/reports/preprocessing.json','sha256':sha(NEW+'/runs/s2_agcdr/out/reports/preprocessing.json')}],
 'endpoints':[]}
json.dump(ev,open(NEW+'/execution/ev_s2.json','w'))
r=subprocess.run(['python3',L,'--root',NEW,'validate','--stage','s2-agcdr-submit','--evidence',NEW+'/execution/ev_s2.json'],capture_output=True,text=True)
print('s2:',r.stdout.strip() or r.stderr.strip()[-250:])
