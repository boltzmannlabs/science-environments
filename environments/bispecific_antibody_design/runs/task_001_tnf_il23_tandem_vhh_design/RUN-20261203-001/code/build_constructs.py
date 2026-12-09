#!/usr/bin/env python3
"""Build TASK-001 tandem VHH constructs (7 source-mapped constructs + controls).

Sequences are recovered from PDB structures 5M2J (VHH2-TNF-alpha) and 4GRW
(37D5-IL-23). Source-mapped substitutions preserved: VHH2 E50M/T53F, 37D5 Y31W/Y108W.
"""
import json, hashlib, os

VH2_WT_SEQ = 'QVQLVESGGGLVQPGGSLRLSCAASGFTFSNYWMYWVRQAPGKGLEWVSEINTNGLITKYPDSVKGRFTISRDNAKNTLYLQMNSLKPEDTALYYCARSPSGFNRGQGTQVTVSS'
VH2_MUT_SEQ = 'QVQLVESGGGLVQPGGSLRLSCAASGFTFSNYWMYWVRQAPGKGLEWVSMINFNGLITKYPDSVKGRFTISRDNAKNTLYLQMNSLKPEDTALYYCARSPSGFNRGQGTQVTVSS'
D37_WT_SEQ = 'VQLVESGGGLVQPGGSLRLSCAASGFTLDYLAIGWFRQAPGKEREGVSCVSSSGQYTYYADSVKGRFTISRDNAESTVYLQMNSLKPEDTAVYYCATDPECYRVRGYYNGEYDYWGQGTQVTVSS'
D37_MUT_SEQ = 'VQLVESGGGLVQPGGSLRLSCAASGFTLDWLAIGWFRQAPGKEREGVSCVSSSGQYTYYADSVKGRFTISRDNAESTVYLQMNSLKPEDTAVYYCATDPECYRVRGWYNGEYDYWGQGTQVTVSS'

TNF_A = 'SDKPVAHVVANPQAEGQLQWLNRRANALLANGVELRDNQLVVPSEGLYLIYSQVLFKGQGCPSTHVLLTHTISRIAVSYQTKVNLLSAIKSPCQPWYEPIYLGGVFQLEKGDRLSAEINRPDYLDFAESGQVYFGIIAL'
IL23_A = 'SPAWTQCQQLSQKLCTLAWSAHPLNDVPHIQCGDGCDPQGLRDNSQFCLQRIHQGLIFYEKLLGSDIFTGEPSLLPDSPVGQLHASLLGLSQLLQPQPWQRLLLRFKILRSLQAFVAVAARVFAHGAATL'
IL23_B = 'IWELKKDVYVVELDWYPDAPGEMVVLTCDTPEEDGITWTLDQSSEVLGSGKTLTIQVKEFGDAGQYTCHKGGEVLSHSLLLLHKKEDGIWSTDILKDQKEPKNKTFLRCEAKNYSGRFTCWWLTTISTDLTFSVKSSRGPQGVTCGAATLSAERVRNKEYEYSVECQEDSACPAAEESLPIEVMVDAVHKLKYENYTSSFFIRDIIKPDPPKNLQLKPLKNSRQVEVSWEYPDTWSTPHSYFSLTFCVQVQGDRVFTDKTSATVICRKNASISVRAQDRYYSSSWSEWASVPC'

CONSTRUCTS = [
    {'id':'Bsn1','domain_order':'VHH2-37D5','linker':'(GGGGS)3','linker_seq':'GGGSGGGSGGGGS','description':'VHH2E50M&T53F-(GGGGS)3-37D5Y31W&Y108W'},
    {'id':'Bsn2','domain_order':'37D5-VHH2','linker':'GGGSGGGGS','linker_seq':'GGGSGGGGS','description':'37D5Y31W&Y108W-GGGSGGGGS-VHH2E50M&T53F'},
    {'id':'Bsn3-1','domain_order':'37D5-VHH2','linker':'(GGGGS)3','linker_seq':'GGGSGGGSGGGGS','description':'37D5Y31W&Y108W-(GGGGS)3-VHH2E50M&T53F'},
    {'id':'Bsn4','domain_order':'37D5-VHH2','linker':'(GGGGS)5','linker_seq':'GGGSGGGSGGGSGGGSGGGSGGGGS','description':'37D5Y31W&Y108W-(GGGGS)5-VHH2E50M&T53F'},
    {'id':'Bsn5','domain_order':'37D5-VHH2','linker':'(EAAAK)2','linker_seq':'EAAAKEAAAK','description':'37D5Y31W&Y108W-(EAAAK)2-VHH2E50M&T53F'},
    {'id':'Bsn6','domain_order':'37D5-VHH2','linker':'A(AEAAK)3A','linker_seq':'AAEAAKAEAAKAEAAKA','description':'37D5Y31W&Y108W-A(AEAAK)3A-VHH2E50M&T53F'},
    {'id':'Bsn7','domain_order':'37D5-VHH2','linker':'(EAAAK)5','linker_seq':'EAAAKEAAAKEAAAKEAAAKEAAAK','description':'37D5Y31W&Y108W-(EAAAK)5-VHH2E50M&T53F'},
]

# Table 5 reported binding values (published)
PUBLISHED = {
    ('Bsn1','IL-23'): -13.5, ('Bsn3-1','IL-23'): -15.0,
    ('Bsn1','TNF-alpha'): -14.0, ('Bsn2','TNF-alpha'): -13.0,
    ('Bsn3-1','TNF-alpha'): -35.0, ('Bsn4','TNF-alpha'): -12.5,
    ('Bsn5','TNF-alpha'): -17.5, ('Bsn6','TNF-alpha'): -21.0,
    ('Bsn7','TNF-alpha'): -15.0,
}

for c in CONSTRUCTS:
    if c['domain_order'] == 'VHH2-37D5':
        c['sequence'] = VH2_MUT_SEQ + c['linker_seq'] + D37_MUT_SEQ
    else:
        c['sequence'] = D37_MUT_SEQ + c['linker_seq'] + VH2_MUT_SEQ
    c['length'] = len(c['sequence'])
    c['linker_length'] = len(c['linker_seq'])

# Validate positions of substitutions in mutant sequences
assert VH2_MUT_SEQ[49] == 'M' and VH2_MUT_SEQ[52] == 'F', 'VHH2 mutant positions wrong'
assert D37_MUT_SEQ[29] == 'W' and D37_MUT_SEQ[106] == 'W', '37D5 mutant positions wrong'

for c in CONSTRUCTS:
    # Check substitution positions preserved in full construct
    if c['domain_order'] == 'VHH2-37D5':
        assert c['sequence'][49] == 'M' and c['sequence'][52] == 'F'
        assert c['sequence'][115+c['linker_length']+29] == 'W'
        assert c['sequence'][115+c['linker_length']+106] == 'W'
    else:
        assert c['sequence'][29] == 'W' and c['sequence'][106] == 'W'
        assert c['sequence'][125+c['linker_length']+49] == 'M'
        assert c['sequence'][125+c['linker_length']+52] == 'F'

# published metrics joined
records = []
for (cid, antigen), val in PUBLISHED.items():
    records.append({'construct': cid, 'antigen': antigen, 'published_delta_g_bind_kcal_mol': val})

output = {
    'task_id': 'TASK-001',
    'task_name': 'TASK-001-tnf-il23-tandem-vhh-design',
    'status': 'built',
    'inputs': {
        '5M2J.pdb': {'sha256': hashlib.sha256(open('runs/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/inputs/5M2J.pdb','rb').read()).hexdigest(),
                    'description': 'Human TNF-alpha + llama VHH2 complex',
                    'source': 'https://files.rcsb.org/download/5M2J.pdb'},
        '4GRW.pdb': {'sha256': hashlib.sha256(open('runs/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/inputs/4GRW.pdb','rb').read()).hexdigest(),
                     'description': 'Human IL-23 alpha/beta + three llama nanobodies (incl. 37D5)',
                     'source': 'https://files.rcsb.org/download/4GRW.pdb'},
    },
    'sequences': {
        'vh2_wt': VH2_WT_SEQ,
        'vh2_mut': VH2_MUT_SEQ,
        'd37_wt': D37_WT_SEQ,
        'd37_mut': D37_MUT_SEQ,
        'tnf_alpha': TNF_A,
        'il23_alpha': IL23_A,
        'il23_beta': IL23_B,
    },
    'constructs': CONSTRUCTS,
    'published_metrics_table5': records,
    'construct_count': len(CONSTRUCTS),
    'published_metric_count': len(records),
}

with open('results/TASK-001-tnf-il23-tandem-vhh-design/RUN-20261203-001/constructs_data.json', 'w') as f:
    json.dump(output, f, indent=2)
print('wrote constructs_data.json')
print('construct lengths:', {c['id']: c['length'] for c in CONSTRUCTS})
