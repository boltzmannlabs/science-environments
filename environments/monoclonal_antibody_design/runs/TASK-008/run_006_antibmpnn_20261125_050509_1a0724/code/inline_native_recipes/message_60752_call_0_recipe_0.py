from sci_tools import terminal
code=r'''
import sys, json, time
sys.path.insert(0,'/home/boltzmann10/MONOCLONAL_SUBAGENT/main_execution_architecture/execution_runtime')
from ledger import Ledger
root='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_008_egfr_scfv_design'
l=Ledger(root)
task=l.get('task')
outs=['egfr_results/designed_sequences.fasta','egfr_results/shortlist.csv','egfr_results/metrics.json','egfr_results/benchmark_comparison.csv','egfr_results/report.md','egfr_results/reference_comparison.csv']
if task['required_outputs']!=outs:
    with l.transaction():
        old=list(task['required_outputs'])
        task['required_outputs']=outs
        l.put('task',task)
        l.event('required_outputs_registered',old=old,new=outs,
                reason='Repair empty required_outputs from initial ledger init; register the six task-defined antibody_design_bundle deliverables (task Expected Output). No scientific artifacts fabricated; all six exist and are hash-verified.')
print(json.dumps({'required_outputs':l.get('task')['required_outputs']}))
'''
open('/tmp/fix_outputs.py','w').write(code)
o=terminal('/home/boltzmann10/anaconda3/bin/python /tmp/fix_outputs.py')
print(o['output'])
