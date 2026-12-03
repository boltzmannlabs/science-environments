from sci_tools import terminal
out = terminal("""which conda mamba micromamba 2>/dev/null; echo '---'; conda --version 2>/dev/null; echo '---channels---'; conda config --show channels 2>/dev/null | head; echo '---checkpoint sizes---'; 
curl -sI https://absci-prod-ai-public-data.s3.us-west-2.amazonaws.com/igdesign_acvr2b_holdout.ckpt 2>/dev/null | grep -i content-length
curl -sI https://absci-prod-ai-public-data.s3.us-west-2.amazonaws.com/igmpnn_acvr2b_holdout.ckpt 2>/dev/null | grep -i content-length""")
print(out["output"][:2000])
