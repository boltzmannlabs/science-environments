# s3-realize-csp is 'failed' (job 6b059dbb failed on icodes). The retry job 6b059ec9 (seq-numbered input)
# is accepted but the stage owns the failed job. Correct path: replace the failed stage with a v2 that
# carries the retry; the retry job will be recorded on the v2.
import json, hashlib
NEW='/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task4_subagent/task_004_lcat_reference_fab_cdrh3_reconstruction/alternatives_without_epitope_abgen_20261124'
def sha(p): return hashlib.sha256(open(p,'rb').read()).hexdigest()
rep=json.load(open(NEW+'/execution/replacement_s3.json'))
rep['id']='s3-realize-csp-v2'
rep['version']='AntiBMPNN on CSP fold, sequential-numbering input (6aae7c4) after icode-parse repair; attempt-1 job 6b059dbb7fb17f3eac9cb40e failed validation (unsupported "-" residues from IMGT insertion codes), preserved'
rep['inputs']=[{'path':NEW+'/runs/s7_csp/smoke/5bv7_seqnumbered.pdb','sha256':sha(NEW+'/runs/s7_csp/smoke/5bv7_seqnumbered.pdb')}]
json.dump(rep,open(NEW+'/execution/replacement_s3v2.json','w'),indent=1)
print('v2 replacement ready')
