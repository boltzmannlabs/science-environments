import glob, os
# Full coordinator JSON might be in the native run records DB. Check ~/.sci profiles for runs
for pat in ['/home/boltzmann10/.sci/**/*.db', '/home/boltzmann10/.sci/**/*.sqlite3', '/home/boltzmann10/.sci/profiles/**/*.json']:
    for p in glob.glob(pat, recursive=True):
        print(os.path.getsize(p), p)
