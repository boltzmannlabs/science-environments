import json, subprocess, os, zipfile
BASE='/home/boltzmann10/.sci/workspace/outputs/task011_boltz2'
links=json.load(open('results/raw/boltz2_download_links.json'))
STRUCT='/home/boltzmann10/new_agent_scienece_env/antibody_design/task_011_il17a_igdesign_cdr_redesign/results/structures'
ok=0; fail=[]
for member,url in links.items():
    z=os.path.join(BASE,member+'.zip')
    subprocess.run(['curl','-sL','--max-time','120',url,'-o',z],check=True)
    sz=os.path.getsize(z)
    try:
        with zipfile.ZipFile(z) as zf:
            pdbs=[n for n in zf.namelist() if n.endswith('.pdb')]
            zf.extractall(os.path.join(BASE,member))
        if pdbs and sz>10000:
            ok+=1
            # copy best pdb to structures as member.pdb
            src=os.path.join(BASE,member,pdbs[0])
            subprocess.run(['cp',src,os.path.join(STRUCT,member+'.pdb')],check=True)
            print(member,"OK",sz,pdbs[:1])
        else:
            fail.append((member,sz,pdbs)); print(member,"EMPTY?",sz,pdbs)
    except zipfile.BadZipFile:
        fail.append((member,sz,'badzip')); print(member,"BAD ZIP",sz)
print("ok:",ok,"fail:",fail)
