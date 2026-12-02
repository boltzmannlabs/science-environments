import urllib.request, json

query = {
  "query": {"type": "terminal", "service": "fulltext", "parameters": {"value": "eculizumab"}},
  "return_type": "structure",
  "request_options": {"paginate": {"start": 0, "rows": 40}}
}
body = json.dumps(query).encode()
url = "https://search.rcsb.org/rcsbsearch/v2/query"
req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}, method="POST")
with urllib.request.urlopen(req, timeout=30) as resp:
    data = json.loads(resp.read())
print("Total:", data.get("total_count"))
for r in data.get("result_set", []):
    ident = r["identifier"]
    info = r.get("services", {}).get("identity", {}).get("value", {})
    title = info.get("rcsb_primary_accession_2", "")
    print(ident, "|", title)
