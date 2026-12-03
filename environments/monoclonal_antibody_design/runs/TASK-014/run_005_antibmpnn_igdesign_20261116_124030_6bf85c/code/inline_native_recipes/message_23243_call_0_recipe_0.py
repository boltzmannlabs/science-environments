from PIL import Image
import os, numpy as np
FIG="/home/boltzmann10/new_agent_scienece_env/science-environments/environments/antibody_design/benchmark/monoclonal_antibody_design/task_014_fxi_igdesign_cdr_redesign/figures"
for f in sorted(os.listdir(FIG)):
    im=Image.open(os.path.join(FIG,f)); im.load()
    a=np.array(im.convert("L"))
    nonwhite=(a<245).sum()/a.size
    edges=(a[:3,:]<200).sum()+(a[-3:,:]<200).sum()+(a[:,:3]<200).sum()+(a[:,-3:]<200).sum()
    print(f"{f}: {im.size[0]}x{im.size[1]} ink={nonwhite:.3f} edge_ink_px={edges}")
