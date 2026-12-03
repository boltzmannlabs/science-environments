import json
from pathlib import Path
B = Path("."); T = "task_009_trem2_scfv_design"; SRC = B / f"src/{T}/run_002_epitope_abgen"
ok = []
logs = sorted(p.name for p in (SRC / "logs").iterdir())
ok.append(("logs exactly two .md", logs == ["agent_scientist_log.md", "execution_summary.md"], logs))
ok.append(("old logs preserved", all((SRC / f"inputs/history/{n}").exists() for n in ("poller.log", "poller_stdout.log")), ""))
ok.append(("v2 log exists + observed both docs", (SRC / "inputs/execution_records/polling_logs/poller_v2.log").exists()
           and (SRC / "inputs/execution_records/polling_logs/poller_v2.log").read_text().count("outcome_unknown") >= 2, ""))
import subprocess
ps = subprocess.run(["ps", "-p", "2248314"], capture_output=True, text=True)
ok.append(("v2 poller live", "poll_epitope_abgen_v2" in ps.stdout, ""))
ps2 = subprocess.run(["ps", "-p", "1063972"], capture_output=True, text=True)
ok.append(("old poller stopped", ps2.stdout.strip() == "", ""))
rj = json.load(open(B / f"results/{T}/run_002_epitope_abgen/run.json"))
ok.append(("run.json waiting_remote + new pid", rj["status"] == "waiting_remote" and "2248314" in json.dumps(rj), ""))
td = json.load(open(SRC / "inputs/execution_records/tool_details.json"))
ok.append(("tool_details handoff recorded", "poll_epitope_abgen_v2" in td["C02"]["tool"] and td["C02"]["pid"] == 2248314, ""))
ev = (SRC / "inputs/execution_records/observable_events.jsonl").read_text().strip().splitlines()
ok.append(("events >=7 with handoff", len(ev) >= 7 and "2248314" in ev[-3], len(ev)))
y = (SRC / "run.yaml").read_text()
ok.append(("run.yaml updated pid + hash intact", "PID 2248314" in y and y.count("sha256") == 1, ""))
for name, passed, detail in ok: print(("PASS" if passed else "FAIL"), name, detail if not passed else "")
print(f"{sum(1 for o in ok if o[1])}/{len(ok)}")
