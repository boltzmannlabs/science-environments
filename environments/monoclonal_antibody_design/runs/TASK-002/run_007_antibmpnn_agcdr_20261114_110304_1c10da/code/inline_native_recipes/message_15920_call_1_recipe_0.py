from sci_tools import web_search
for q in ["PDB 35TL PD-L1 scFv H5 Germinal", "Germinal antibody design github code Shan", "35TL PDB entry"]:
    r = web_search(q, limit=5)
    for item in r['data']['web']:
        print(q, '|', item['title'], '|', item['url'])
    print('---')