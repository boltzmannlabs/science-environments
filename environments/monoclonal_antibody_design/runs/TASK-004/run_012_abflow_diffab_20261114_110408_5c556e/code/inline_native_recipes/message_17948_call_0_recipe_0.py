# Prepare AntiBMPNN input: native complex with H3 sequence masked to Gly in the PDB
# (AntiBMPNN is structure-conditioned; backbone stays native = declared native-backbone track)
import re
lines = open('native_5bv7_complex.pdb').read().splitlines()
# H3 residues on chain C: the 19-residue span found at seq idx 95-113
keys_order = ['2','3','4','5','6','7','8','9','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','35','36','37','38','39','40','41','42','43','44','45','46','47','48','49','50','51','52','53','54','55','56','57','58','59','62','63','64','65','66','67','68','69','70','71','72','74','75','76','77','78','79','80','81','82','83','84','85','86','87','88','89','90','91','92','93','94','95','96','97','98','99','100','101','102','103','104','105','106','107','108','109','110','111','111A','111B','111C','112C','112B','112A','112','113','114','115','116','117','118','119','120','121','122','123','124','125','126','127','128','129']
h3_nums = set(keys_order[95:114])
out = []
n_changed = 0
for line in lines:
    if line.startswith('ATOM') and line[21]=='C' and line[22:27].strip() in h3_nums:
        # mask side chain identity: keep N,CA,C,O (backbone); replace residue name with GLY
        atom = line[12:16].strip()
        if atom in ('N','CA','C','O'):
            line = line[:17] + 'GLY' + line[20:]
            n_changed += 1
        else:
            continue  # drop side-chain atoms of masked residues
        out.append(line)
    else:
        out.append(line)
open('antibmpnn_input_5bv7_h3gly.pdb','w').write('\n'.join(out) + '\n')
print('backbone lines masked to GLY:', n_changed, '(expect 19*4=76)')
# verify: the H3 region now reads as 19 GLY
import collections
c = collections.Counter()
for line in out:
    if line.startswith('ATOM') and line[21]=='C' and line[22:27].strip() in h3_nums:
        c[line[17:20].strip()] += 1
print(c)
