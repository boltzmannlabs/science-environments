import urllib.request, json
def get(u):
    try:
        return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0"}), timeout=60).read().decode()
    except Exception as e:
        return f"ERR {e}"
epmc = get("https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=EXT_ID:41690254&format=json&resultType=core")
print("EPMC:", epmc[:2500])
print()
unp = get("https://api.unpaywall.org/v2/10.1016/j.compbiomed.2026.111550?email=naga@example.org")
print("UNPAYWALL:", unp[:1500])