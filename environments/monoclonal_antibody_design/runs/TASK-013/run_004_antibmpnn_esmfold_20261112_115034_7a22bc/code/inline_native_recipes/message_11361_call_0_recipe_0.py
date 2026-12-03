from sci_tools import web_extract
# Look at the IgDesign repository to find the full sequences
result = web_extract(["https://github.com/AbSciBio/igdesign/tree/70431eef0afaf0496d7d84e22dfdc1980ec9e70e/data"], char_limit=20000)
for r in result["results"]:
    print("URL:", r["url"])
    print("Error:", r.get("error"))
    print("Content (first 3000):", r["content"][:3000])
    print("---")
