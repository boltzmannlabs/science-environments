import json
from pathlib import Path

raw = Path('/home/boltzmann10/.sci/cache/spillover/call_-7078825081333347650.txt').read_text()
data = json.loads(json.loads(raw)['content'])
modules = {m['id']: (m['domain'], m['title']) for m in data['modules']}
tools = data['tools']

# full inventory grouped by domain/module, flagging the antibody-related ones
from collections import defaultdict
by_dom = defaultdict(list)
for name, t in sorted(tools.items()):
    dom, title = modules.get(t.get('module_id'), ('?','?'))
    by_dom[(dom, title)].append(name)

ab_keywords = ('antib', 'cdr', 'vh', 'vl', 'nanob', 'sabdab', 'paired', 'humab', 'immune')
for (dom, title), names in sorted(by_dom.items()):
    mark = ' <== RELEVANT' if any(k in title.lower() for k in ab_keywords) else ''
    print(f"{dom} / {title} ({len(names)}): {', '.join(names)}{mark}")
