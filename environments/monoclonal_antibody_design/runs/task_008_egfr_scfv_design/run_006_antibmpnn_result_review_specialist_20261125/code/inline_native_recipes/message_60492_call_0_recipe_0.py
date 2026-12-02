from sci_tools import web_search
# Check whether a verified developability evaluator is available locally / in catalog
r=web_search("ProteinBase developability score antibody aggregation instability tool",limit=3)
print(str(r)[:1500])
