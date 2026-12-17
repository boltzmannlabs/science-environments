
import pexpect
import sys
cmd = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx pdb2gmx -f prepared/fixed_HL_repaired.pdb -o prepared/fixed_processed.gro -p prepared/fixed_topol.top -ff oplsaa -water spce -ss 1 -ter -ignh"
child = pexpect.spawn(cmd, cwd=".", timeout=300, encoding="utf-8")
child.logfile_read = sys.stdout
i = 0
while i < 1000:
    idx = child.expect(["HID", "HIE", "Link", "terminus type", "NH3", "GLY", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
    if idx == 0 or idx == 1:
        child.sendline("2")
    elif idx == 2:
        child.sendline("y")
    elif idx == 3:
        child.sendline("0")
    elif idx == 4 or idx == 5:
        child.sendline("0")
    elif idx == 6:
        break
    elif idx == 7:
        print("TIMEOUT")
        break
    i += 1
child.close()
print("exit status:", child.exitstatus)
