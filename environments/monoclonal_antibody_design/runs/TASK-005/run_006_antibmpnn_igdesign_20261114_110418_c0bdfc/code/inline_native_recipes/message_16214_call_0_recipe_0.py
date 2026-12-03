import urllib.request, json
def get(u):
    try:
        return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0"}), timeout=60).read().decode()
    except Exception as e:
        return f"ERR {e}"
ss = get("https://api.semanticscholar.org/graph/v1/paper/DOI:10.1016/j.compbiomed.2026.111550?fields=title,openAccessPdf,externalIds,abstract")
print("S2:", ss[:2000])