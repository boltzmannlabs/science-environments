from sci_tools import read_file
import json
RUN='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z'
# extract specific findings in full
want={
 'antibody-workflow-scientist-v2':['workflow.graphA.01','workflow.graphB.02','workflow.frozen_endpoints.06','workflow.preflight.07','workflow.resources.08','workflow.ranking.09','workflow.blockers.11'],
 'monoclonal-benchmark-analyst':['bench.aar.01','bench.aar.02','bench.scrmsd.01','bench.selection.01','bench.ved.01','bench.comparability.01'],
 'monoclonal-evidence-reviewer-v2':['review.sampling.05','review.preflight.gates.13','review.readiness.15','review.hash.02'],
 'antibody-tool-scout-v2':['scout.003','scout.005','scout.007'],
}
for name,ids in want.items():
    d=json.load(open(f'{RUN}/research/{name}.json'))
    print('\n=========',name,'=========')
    for f in d['findings']:
        if f['finding_id'] in ids:
            print('\n###',f['finding_id'],'\nCLAIM:',f['claim'])
            print('BASIS:',f.get('basis'),'SOURCES:',str(f.get('sources'))[:250])
