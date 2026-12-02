from sci_tools import terminal
r=terminal("git ls-remote https://github.com/TencentAI4S/tfold.git HEAD && python3 - <<'PY'\nimport urllib.request\nurl='https://api.github.com/repos/TencentAI4S/tfold/contents'\nprint(urllib.request.urlopen(url,timeout=30).read().decode()[:5000])\nPY", timeout=120)
print(r['output'])