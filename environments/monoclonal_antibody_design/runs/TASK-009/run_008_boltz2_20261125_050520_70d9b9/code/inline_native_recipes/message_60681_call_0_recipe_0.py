import hashlib, os, json, glob
root="/home/boltzmann10/new_agent_scienece_env/antibody_design/task_009_trem2_scfv_design"
checks={
 "research/leaf_returns/antigen-researcher-v2.json":"bb92aac3",
 "research/leaf_returns/antibody-tool-scout-v2.json":"3e74b7cf",
 "research/leaf_returns/antibody-workflow-scientist-v2.json":"47efe812",
 "research/research_handoff_run005.json":"f0d68bdb",
 "research/workflow_portfolio_run005.md":"0a249de0",
 "research/tool_shortlist.json":"5c916941",
 "research/benchmark_plan.md":"92f4cc61",
}
for rel,exp in checks.items():
    p=os.path.join(root,rel)
    if not os.path.exists(p):
        print("MISSING",rel); continue
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    print(f"{'OK' if h.startswith(exp) else 'MISMATCH'}  {h[:12]}  {rel}")
print("\n=== leaf_returns dir ===")
for f in sorted(glob.glob(root+"/research/leaf_returns/*")):
    print(os.path.basename(f), os.path.getsize(f))
