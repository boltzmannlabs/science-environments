import re
p = "/home/boltzmann10/science-environments/environments/antibody_design/src/task_009_trem2_scfv_design/run_002_epitope_abgen/code/poll_epitope_abgen.py"
src = open(p).read()
print("LEN", len(src))
# show auth-related lines only, redact key values
for ln in src.splitlines():
    if re.search(r"api|key|auth|header|env|profile|nodeapi|http", ln, re.I):
        ln_red = re.sub(r'(["\'][A-Za-z0-9_\-]{40,}["\'])', '["<REDACTED>"]', ln)
        print(ln_red)
