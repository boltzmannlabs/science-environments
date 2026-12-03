# Build AntiBMPNN design input from agcdr sample 7 (next-best backbone; sample 2 proved invalid for platform validation)
src = '/home/boltzmann10/science-environments/environments/antibody_design/results/task_009_trem2_scfv_design/run_003_agcdr_backbone/raw/agcdr_extracted/generated_structures/generated_sample_7.pdb'
dst = '/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_003_agcdr_backbone/inputs/agcdr_sample7_design_input.pdb'
remap = {'A': ('H', 0), 'B': ('L', -123), 'C': ('A', -230)}
out = []
for ln in open(src):
    if ln.startswith(('ATOM', 'TER')):
        if ln.startswith('ATOM'):
            ch = ln[21]
            new_ch, off = remap[ch]
            rn = int(ln[22:26]) + off
            ln = ln[:21] + new_ch + f'{rn:4d}' + ln[26:]
        out.append(ln)
open(dst, 'w').writelines(out + ['TER\nEND\n'])
def summary(path):
    ch = {}
    for ln in open(path):
        if ln.startswith('ATOM') and ln[12:16].strip() == 'CA':
            ch.setdefault(ln[21], []).append(int(ln[22:26]))
    for c, nums in sorted(ch.items()):
        print(c, len(nums), 'contig', nums == list(range(min(nums), max(nums)+1)))
summary(dst)
import hashlib
print('sha256', hashlib.sha256(open(dst,'rb').read()).hexdigest())
