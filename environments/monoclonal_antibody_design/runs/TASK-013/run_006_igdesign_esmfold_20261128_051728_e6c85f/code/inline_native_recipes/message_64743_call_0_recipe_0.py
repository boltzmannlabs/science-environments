from sci_tools import terminal
print(terminal("""
echo '=== IgDesign task13 wrapper candidates ==='
find /home/boltzmann10 -type f \\( -name '*run_igdesign*task13*' -o -name '*igdesign*c5*' \\) 2>/dev/null | sed -n '1,40p'
echo '=== Task17 run_igdesign wrapper (head 120) ==='
sed -n '1,120p' /home/boltzmann10/MONOCLONAL_SUBAGENT/task_017_tnfrsf9_igdesign_cdr_redesign/run_001_20261121T065535Z/code/run_igdesign_mmap_task17.py
""")["output"])
