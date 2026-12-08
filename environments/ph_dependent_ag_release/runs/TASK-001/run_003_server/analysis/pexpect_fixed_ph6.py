
import pexpect
cmd = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx pdb2gmx -f prepared/fixed_HL_repaired_clean.pdb -o prepared/fixed_ph6_processed.gro -p prepared/fixed_ph6_topol.top -ff oplsaa -water spce -ss 1 -ter -ignh"
child = pexpect.spawn(cmd, cwd=".", timeout=300, encoding="utf-8")
f = open("prepared/pdb2gmx_fixed_ph6.log", "w")
child.logfile_read = f
i = 0
while i < 2000:
    idx = child.expect(["HID", "HIE", "Link", "terminus type", "NH3", "GLY", "COO", "NH1", "NH2", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
    if idx == 0 or idx == 1:
        child.sendline("2")
    elif idx == 2:
        child.sendline("y")
    elif idx in (3, 4, 5, 6, 7, 8):
        child.sendline("0")
    elif idx == 9:
        break
    elif idx == 10:
        break
    i += 1
child.close()
f.close()
print("fixed pH6 exit status:", child.exitstatus)
