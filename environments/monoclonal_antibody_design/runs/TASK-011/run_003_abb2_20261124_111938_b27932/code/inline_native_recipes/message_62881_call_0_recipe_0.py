import os, shutil, hashlib, json
OLD='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/run_001_full_stack'
REC='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/benchmark_recovery_20261126T050919Z'
OUT=REC+'/il17a_results'
# Reuse validated prior artifacts by copy (hash-identical); no new science.
mapping={
 'designed_sequences.fasta':'sequences.fasta',   # candidate VH/VL sequences, scope-labelled in report
 'sequences.fasta':'sequences.fasta',
 'candidates.csv':'candidates.csv',
 'shortlist.csv':'shortlist.csv',
 'metrics.json':'metrics.json',
 'benchmark_comparison.csv':'benchmark_comparison.csv',
}
for dst,src in mapping.items():
    s=OLD+'/'+src; d=OUT+'/'+dst
    if not os.path.exists(d): shutil.copyfile(s,d)
    print(dst,hashlib.sha256(open(d,'rb').read()).hexdigest()[:12],'(from',src+')')
# Add scope label to the reused metrics.json as a versioned sidecar (do not edit validated bytes)
label={'scope':'IL-17F-conditioned IgDesign + antigen-free Boltz2 geometry (prior run); NOT IL-17A binding',
 'reused_artifacts':{k:hashlib.sha256(open(OUT+'/'+k,'rb').read()).hexdigest() for k in ['designed_sequences.fasta','candidates.csv','shortlist.csv','metrics.json','benchmark_comparison.csv']},
 'new_recovery_measurements':'matched_scrmsd_v1.json (ABodyBuilder2 native control, antigen-free)'}
json.dump(label,open(OUT+'/reused_artifact_scopes.json','w'),indent=2)
