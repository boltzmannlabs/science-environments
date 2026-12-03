from sci_tools import terminal
cmd='''/home/boltzmann10/anaconda3/bin/python - <<'PY'
import fitz
p='/home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.pdf'
d=fitz.open(p)
text='\n'.join(page.get_text() for page in d)
open('/home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.txt','w').write(text)
print('pages',len(d),'chars',len(text))
PY
grep -ni -E 'AUROC|enrichment|AAR|amino acid recovery|745|27 positives|virtual screening|design campaign|SAbDab-22' /home/boltzmann10/.sci/cache/scratch/tfold_task003/tfold_paper.txt | sed -n '1,240p'
'''
r=terminal(cmd,timeout=120); print(r['output'])