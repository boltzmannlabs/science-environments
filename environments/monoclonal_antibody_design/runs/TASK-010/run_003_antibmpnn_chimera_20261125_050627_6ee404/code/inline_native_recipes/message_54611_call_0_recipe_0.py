from sci_tools import terminal
B="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_010_chimera_epitope_conditioned_cdr_design/chimera_cdr_results"
r = terminal(f"""
/home/boltzmann10/anaconda3/envs/struct-filter/bin/python - <<'PY'
import csv
rows=list(csv.DictReader(open('{B}/shortlist.csv')))
same=sum(1 for r in rows if r['native_h3']==r['designed_h3'])
diff=len(rows)-same
print('total',len(rows),'native-identical',same,'changed',diff)
print('top10 native-identical', sum(1 for r in rows[:10] if r['native_h3']==r['designed_h3']))
# first genuinely changed candidate
for i,r in enumerate(rows,1):
    if r['native_h3']!=r['designed_h3']:
        print('first changed rank',i,r['candidate_id'],r['native_h3'],'->',r['designed_h3'],'aar',r['aar'])
        break
PY
""", timeout=30)
print(r["output"])
