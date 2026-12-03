from pathlib import Path
p = Path("/home/boltzmann10/MONOCLONAL_SUBAGENT/subagent_tasks_1_5_20261123T111449Z/task1_subagent/execution/run_002_igdesign_codesign/code/s9_publish.py")
t = p.read_text()

# Idempotent: don't assert absence; write only if missing or content identical
t = t.replace('''assert not (cfg_dir / f"{RID}.json").exists(), "config slot taken"''',
'''if (cfg_dir / f"{RID}.json").exists():
    _want = json.dumps({
        "use_subagent": True,
        "llm_model": "glm",
        "llm_version": "5.3",
        "tokens_used": {"input_output": "~1800000", "cache_reads": "~15000000"},
        "time_budget": {"minutes": "~1600"}
    }, indent=2) + "\\n"
    assert (cfg_dir / f"{RID}.json").read_text() == _want, "config slot holds different content"''')

# the checkpoint cleanup for partial earlier attempts
t = t.replace('''logs = src_dir / "logs"
logs.mkdir(parents=True, exist_ok=True)
(logs / "agent_scientist_log.md").write_text(''', '''logs = src_dir / "logs"
logs.mkdir(parents=True, exist_ok=True)
_logs_done = (logs / "agent_scientist_log.md").exists() and (logs / "execution_summary.md").exists()
if not _logs_done:
  (logs / "agent_scientist_log.md").write_text(''')
p.write_text(t)
print("publisher made idempotent")
