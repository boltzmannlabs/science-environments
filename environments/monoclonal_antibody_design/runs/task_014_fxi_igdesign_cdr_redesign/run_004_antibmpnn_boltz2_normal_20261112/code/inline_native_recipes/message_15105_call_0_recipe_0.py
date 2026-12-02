import sys
sys.path.insert(0, '/home/boltzmann10/NAGAJYOTHI/rl_tools_version2_real/external/BioPhi')
try:
    from biophi.humanization.methods.humanness import score_humanness
    print("score_humanness importable")
except ImportError as e:
    print("no:", e)
