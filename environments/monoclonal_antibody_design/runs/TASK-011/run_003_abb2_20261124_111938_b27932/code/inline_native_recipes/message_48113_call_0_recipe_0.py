import csv
NATIVE_VH="EVQLVESGGGLVQPGRSLRLSCAASGFTFDDYAMHWVRQAPGKGLEWVSGINWSSGGIGYADSVKGRFTISRDNAKNSLYLQMNSLRAEDTALYYCARDIGGFGEFYWNFGLWGRGTLVTVSS"
for scope,allowed in [("hcdr3",set(range(96,112))),("hcdr123",set(range(25,33))|set(range(50,58))|set(range(96,112)))]:
    rows=list(csv.DictReader(open(f'ab_{scope}/antibmpnn_results.csv')))
    m=list(csv.DictReader(open(f'ab_{scope}/antibmpnn_generation_metrics.csv')))
    ok=True; light_ok=True
    for i,r in enumerate(rows):
        h=r['heavy_chain']; l=r['light_chain']
        assert len(h)==123, (scope,i,len(h))
        for p,(a,b) in enumerate(zip(h,NATIVE_VH)):
            if a!=b and p not in allowed:
                print(scope,"VIOLATION row",i,"pos",p,a,b); ok=False
    print(scope, "rows:",len(rows),"| mask respected:",ok)
    print(scope, "scores(first3):",[x['score'] for x in m[:3]], "| native VL intact:", all(r['light_chain'].startswith("EIVLTQSPATLSLSPGERATLSCRASQSVRSYLAWYQQKPGQAPRLLIYDASNRAT") for r in rows))
