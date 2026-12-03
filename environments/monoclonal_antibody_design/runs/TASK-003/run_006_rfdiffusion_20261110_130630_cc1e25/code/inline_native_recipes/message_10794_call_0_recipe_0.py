ids=[x.strip() for x in open('/home/boltzmann10/.sci/cache/scratch/tfold_task003/data/test_set/SAbDab-22H2-DesignAb/prot_ids.txt') if x.strip()]
for target in ['7rfp_I_M_B','7tuy_H_L_R','7urd_H_L_A','7urf_O_P_A']:
 print(target,ids.index(target)+1)