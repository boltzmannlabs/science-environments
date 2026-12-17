
import subprocess, os, shutil
GMX="/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx"
N_HIS=75
os.makedirs("prepared/ph6", exist_ok=True)
os.makedirs("prepared/ph74", exist_ok=True)
for ph in ["ph6","ph74"]:
    d=f"prepared/{ph}"
    os.makedirs(d, exist_ok=True)
    shutil.copy("prepared/fixed_HL.pdb", d+"/fixed_HL_"+ph+".pdb")
    answers=("2\n")*N_HIS
    r=subprocess.run([GMX,"pdb2gmx","-f",d+"/fixed_HL_"+ph+".pdb","-o",d+"/processed_"+ph+".gro","-p",d+"/topol_"+ph+".top","-ff","oplsaa","-water","spce","-ss","1"],capture_output=True,text=True,input=answers)
    print(ph, "exit", r.returncode)
    print(r.stdout[-800:])
    if r.stderr: print("ERR:", r.stderr[-800:])
