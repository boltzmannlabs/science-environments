# kill the deadlocked flock child only (scheduler + runner stay alive)
import os, signal
# 237957 is the flock process waiting; killing it lets bash proceed to exit with error
try:
    os.kill(237957, signal.SIGTERM)
    print('killed flock 237957')
except ProcessLookupError:
    print('flock already gone')
