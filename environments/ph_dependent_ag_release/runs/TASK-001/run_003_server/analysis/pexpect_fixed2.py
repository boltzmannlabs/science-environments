
import pexpect
import sys
cmd = "/home/<original-execution-host>/anaconda3/envs/gmxph/bin/gmx pdb2gmx -f prepared/fixed_HL_repaired.pdb -o prepared/fixed_processed.gro -p prepared/fixed_topol.top -ff oplsaa -water spce -ss 1 -ter -ignh"
child = pexpect.spawn(cmd, cwd=".", timeout=300, encoding="utf-8")
# Don't use logfile_read - capture all output
output = ""
i = 0
while i < 2000:
    idx = child.expect(["HID", "HIE", "Link", "terminus type", "NH3", "GLY", "COO", "NH1", "NH2", "Fatal", pexpect.EOF, pexpect.TIMEOUT], timeout=60)
    if idx == 0 or idx == 1:
        child.sendline("2")
    elif idx == 2:
        child.sendline("y")
    elif idx in (3, 4, 5, 6, 7, 8):
        child.sendline("0")
    elif idx == 9:  # Fatal
        # Read the rest of the output
        rest = child.before
        print("FATAL ERROR DETECTED:")
        print(rest[-500:] if len(rest) > 500 else rest)
        break
    elif idx == 10:
        break
    elif idx == 11:
        print("TIMEOUT")
        break
    i += 1
child.close()
print("exit status:", child.exitstatus)
