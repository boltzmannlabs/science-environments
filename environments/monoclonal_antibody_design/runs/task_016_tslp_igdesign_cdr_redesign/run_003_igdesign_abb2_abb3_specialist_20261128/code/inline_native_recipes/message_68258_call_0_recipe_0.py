p='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_016_tslp_igdesign_cdr_redesign/run_001_subagent_20261128T051639Z/code/build_shortlist.py'
s=open(p).read()
old="""    # sequences FASTA
    with open(RUN/'inputs/selected_fv_sequences.fasta','w') as f:
        for cid,(vh,vl) in all_seqs.items():
            f.write(f'>candidate={cid}|chain=heavy\\n{vh}\\n>candidate={cid}|chain=light\\n{vl}\\n')"""
new="""    # sequences FASTA (paired Fv records)
    fasta_lines=[]
    for cid,(vh,vl) in all_seqs.items():
        scope=selected.get(cid,{}).get('scope','unknown')
        fasta_lines.append(f'>candidate={cid}|scope={scope}|chain=heavy\\n{vh}\\n')
        fasta_lines.append(f'>candidate={cid}|scope={scope}|chain=light\\n{vl}\\n')
    (RUN/'inputs/selected_fv_sequences.fasta').write_text(''.join(fasta_lines))
    (RUN/'tslp_results/designed_sequences.fasta').write_text(''.join(fasta_lines))
    import csv as _csv
    with open(RUN/'tslp_results/shortlist_raw.csv','w',newline='') as f:
        w=_csv.writer(f); w.writerow(['candidate_id','scope','total_ce','cdrs'])
        for cid,info in selected.items():
            if '_shortlist' in cid: continue
            w.writerow([cid,info['scope'],info.get('total_ce'),json.dumps(info['cdrs'])])"""
assert old in s
s=s.replace(old,new)
open(p,'w').write(s)
