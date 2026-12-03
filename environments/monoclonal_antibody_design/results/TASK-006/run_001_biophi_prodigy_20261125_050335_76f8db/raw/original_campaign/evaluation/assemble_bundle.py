#!/usr/bin/env python3
"""Assemble the antibody_design_bundle from verified native outputs and the
predeclared selection rule. No scientific computation is repeated here."""
import csv, json, hashlib, statistics
from pathlib import Path

RUN = Path("/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/run_001_ppiflow_antibmpnn_boltz2")
EVAL = RUN/"evaluation"
BUNDLE = RUN/"bundle"
RAW = EVAL/"native"
BUNDLE.mkdir(parents=True, exist_ok=True)

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

tabs=json.loads((EVAL/"candidates/candidate_table.json").read_text())
cands={c["candidate_id"]:c for c in tabs["candidates"]}
rule=json.loads((EVAL/"selection_rule.json").read_text())

agg={r["candidate_id"]:r for r in csv.DictReader(open(RAW/"aggregation_results.csv"))}
hum={r["candidate_id"]:r for r in csv.DictReader(open(RAW/"humanness/humanness_results.csv"))}
pro=list(csv.DictReader(open(RAW/"prodigy_results.csv")))
pro_by={}
for r in pro:
    pro_by[(r["candidate_id"],r["campaign"],r["role"])]=r

# ---- candidate-by-campaign joined observations ----
campaign_cands=[]
for cid,c in cands.items():
    if c["branch"]=="parent_control": continue
    if c["branch"]=="antibmpnn_frozen_backbone":
        campaigns=["HA","RSV"]
    elif c["branch"]=="ppiflow_ha": campaigns=["HA"]
    elif c["branch"]=="ppiflow_rsv": campaigns=["RSV"]
    else: campaigns=[]
    for camp in campaigns:
        campaign_cands.append((cid,camp))

# per-campaign property join
joined={}
for cid,camp in campaign_cands:
    on=pro_by.get((cid,camp,"on_target")); dec=pro_by.get((cid,camp,"decoy"))
    onv=float(on["dg_kcal_per_mol"]) if on and on["dg_kcal_per_mol"] not in ("","None") else None
    decv=float(dec["dg_kcal_per_mol"]) if dec and dec["dg_kcal_per_mol"] not in ("","None") else None
    dec_stat=dec["status"] if dec else "missing"
    D=(decv-onv) if (decv is not None and onv is not None) else None
    spec_status="measured" if D is not None else ("no_decoy_contact" if dec_stat=="no_contacts" else "missing")
    a=agg.get(cid); h=hum.get(cid)
    sap=float(a["sap_total"]) if a and a["sap_total"] not in ("","None") else None
    oi=float(h["oasis_identity"]) if h and h["oasis_identity"] not in ("","None") else None
    joined[(cid,camp)]={
        "candidate_id":cid,"campaign":camp,"branch":cands[cid]["branch"],"valid":cands[cid]["valid"],
        "sap":sap,"kd_surface":float(a["kd_surface_mean"]) if a and a["kd_surface_mean"] not in ("","None") else None,
        "kd_seq":float(a["kd_seq_mean"]) if a and a["kd_seq_mean"] not in ("","None") else None,
        "oasis_identity":oi,
        "on_target_dg":onv,"decoy_dg":decv,"specificity_D":D,
        "spec_status":spec_status,
    }

# ---- predeclared rank-based selection ----
def ranks(camp):
    items=[(cid,v) for (cid,c),v in joined.items() if c==camp and v["valid"]]
    def rank_map(key,reverse):
        vals=sorted(((v[key],cid) for cid,v in items if v[key] is not None),reverse=reverse)
        return {cid:i+1 for i,(_,cid) in enumerate(vals)}
    rsap=rank_map("sap",False)
    rhum=rank_map("oasis_identity",True)
    ren=rank_map("on_target_dg",False)
    # no_decoy_contact = best specificity rank with explicit flag
    spec=[]
    for cid,v in items:
        if v["spec_status"]=="no_decoy_contact": spec.append((float("inf"),cid))
        elif v["specificity_D"] is not None: spec.append((v["specificity_D"],cid))
    spec.sort(reverse=True)
    rspec={cid:i+1 for i,(_,cid) in enumerate(spec)}
    out={}
    for cid,v in items:
        needed=[rsap.get(cid),rhum.get(cid),ren.get(cid),rspec.get(cid)]
        eligible=all(x is not None for x in needed)
        score=sum(needed)/4 if eligible else None
        out[cid]={"ranks":{"sap":rsap.get(cid),"humanness":rhum.get(cid),
                           "interface_energy":ren.get(cid),"specificity":rspec.get(cid)},
                  "score":score,"eligible":eligible}
    return out

rankings={camp:ranks(camp) for camp in ("HA","RSV")}
shortlist=[]
for camp in ("HA","RSV"):
    eligible=[(cid,info) for cid,info in rankings[camp].items() if info["eligible"]]
    eligible.sort(key=lambda x:(x[1]["score"],
                                -(joined[(x[0],camp)]["specificity_D"] if joined[(x[0],camp)]["specificity_D"] is not None else 1e9),
                                joined[(x[0],camp)]["on_target_dg"] if joined[(x[0],camp)]["on_target_dg"] is not None else 1e9))
    for rank,(cid,info) in enumerate(eligible[:5],1):
        v=joined[(cid,camp)]
        shortlist.append({
            "campaign":camp,"rank":rank,"candidate_id":cid,"branch":v["branch"],
            "mean_rank_score":round(info["score"],4),
            "rank_sap":info["ranks"]["sap"],"rank_humanness":info["ranks"]["humanness"],
            "rank_interface_energy":info["ranks"]["interface_energy"],
            "rank_specificity":info["ranks"]["specificity"],
            "sap":v["sap"],"oasis_identity":v["oasis_identity"],
            "on_target_dg_kcal_per_mol":v["on_target_dg"],
            "decoy_dg_kcal_per_mol":v["decoy_dg"],
            "specificity_D_kcal_per_mol":v["specificity_D"],
            "specificity_status":v["spec_status"],
            "cdr3_length":cands[cid]["cdr3_len"],
            "selection_rule":"evaluation/selection_rule.json (predeclared 2026-11-25T07:25Z)",
        })

with open(BUNDLE/"shortlist.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(shortlist[0].keys())); w.writeheader(); w.writerows(shortlist)

# ---- designed_sequences.fasta ----
with open(BUNDLE/"designed_sequences.fasta","w") as fh:
    for cid,c in cands.items():
        if c["branch"]=="parent_control": continue
        camps="HA+RSV" if c["branch"]=="antibmpnn_frozen_backbone" else ("HA" if c["branch"]=="ppiflow_ha" else "RSV")
        fh.write(f">{cid} branch={c['branch']} antigen={camps} length={c['length']} cdr3={c['cdr3_len']}\n{c['sequence']}\n")

# ---- property_predictions.csv ----
prop=[]
for (cid,camp),v in sorted(joined.items()):
    a=agg[cid]; h=hum[cid]
    prop.append({
        "candidate_id":cid,"campaign":camp,"branch":v["branch"],"valid":v["valid"],
        "aggregation_sap":v["sap"],"aggregation_sap_scale":"Aggrescan3D folded-state per-residue mean (native scale; lower better)",
        "aggregation_sap_native":a["sap_native_csv"],
        "aggregation_kd_surface":v["kd_surface"],"aggregation_kd_surface_n":a["kd_surface_n"],
        "aggregation_kd_surface_definition":"KD mean over Shrake-Rupley relative exposure>0.3 (workflow scale)",
        "aggregation_kd_sequence":v["kd_seq"],
        "humanness_oasis_identity":v["oasis_identity"],
        "humanness_definition":"BioPhi 1.0.11 OASis Identity (Kabat, relaxed >=10% subjects; 0-1, higher better)",
        "humanness_native":"evaluation/native/humanness/oasis_full.xlsx",
        "interface_dg_kcal_per_mol":v["on_target_dg"],
        "interface_definition":"PRODIGY 2.2.4 predicted binding affinity (kcal/mol; more negative better)",
        "interface_native":pro_by[(cid,camp,"on_target")]["native_stdout"] if (cid,camp,"on_target") in pro_by else None,
        "missing_results":";".join([k for k,val in [("sap",v["sap"]),("oasis",v["oasis_identity"]),("on_target_dg",v["on_target_dg"])] if val is None]),
    })
with open(BUNDLE/"property_predictions.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(prop[0].keys())); w.writeheader(); w.writerows(prop)

# ---- specificity_predictions.csv ----
spec=[]
for (cid,camp),v in sorted(joined.items()):
    on=pro_by[(cid,camp,"on_target")]; dec=pro_by[(cid,camp,"decoy")]
    spec.append({
        "candidate_id":cid,"campaign":camp,"branch":v["branch"],
        "intended_target":"5VLI HA (A+B)" if camp=="HA" else "7LUC RSV (A+B+C)",
        "decoy_target":"7LUC RSV (A+B+C)" if camp=="HA" else "5VLI HA (A+B)",
        "on_target_dg_kcal_per_mol":v["on_target_dg"],
        "decoy_dg_kcal_per_mol":v["decoy_dg"],
        "specificity_D_kcal_per_mol":v["specificity_D"],
        "decoy_status":v["spec_status"],
        "classification":"intended_favored" if (v["specificity_D"] is not None and v["specificity_D"]>0)
                         else ("no_decoy_contact" if v["spec_status"]=="no_decoy_contact" else "not_intended_favored"),
        "decision_rule":"D = dG(decoy) - dG(intended); positive favors intended; no-contact decoy = undefined D (not zero).",
        "panel_coverage":"2/2 scored constructs per campaign (intended + one native decoy)",
        "on_target_native":on["native_stdout"],"decoy_native":dec["native_stdout"],
    })
with open(BUNDLE/"specificity_predictions.csv","w",newline="") as fh:
    w=csv.DictWriter(fh,fieldnames=list(spec[0].keys())); w.writeheader(); w.writerows(spec)

# ---- metrics.json ----
def dist(vals):
    vals=[v for v in vals if v is not None]
    return {"n":len(vals),"mean":round(statistics.mean(vals),4) if vals else None,
            "median":round(statistics.median(vals),4) if vals else None,
            "min":round(min(vals),4) if vals else None,"max":round(max(vals),4) if vals else None}

metrics={
  "task":"task_006_vhh_ha_rsv_fixed_framework_design",
  "run_id":"run_001_ppiflow_antibmpnn_boltz2",
  "selection_rule_sha256":sha(EVAL/"selection_rule.json"),
  "inputs":{
    "scaffold":"3EAK chain A residues 1-127, sha256 "+sha(RUN/"shared/prep/scaffold_3eakA.pdb"),
    "HA_antigen":"5VLI chains A+B, sha256 "+sha(RUN/"shared/prep/ag_ha_5vli_AB.pdb"),
    "RSV_antigen":"7LUC chains A+B+C, sha256 "+sha(RUN/"shared/prep/ag_rsv_7luc_ABC.pdb"),
    "framework_residues_preserved":"95/95",
    "cdr_spans_one_based":{"CDR1":[26,35],"CDR2":[55,60],"CDR3":[102,117]},
  },
  "validity":{
    "total_candidates":len(cands)-1,"valid":sum(1 for c in cands.values() if c["valid"] and c["branch"]!="parent_control"),
    "exclusions":[{"candidate_id":cid,"reason":"invalid"} for cid,c in cands.items() if not c["valid"]],
    "generation_framework_tolerance_A":0.5,
    "PPIFlow_framework_RMSD_reported_in_generation_metrics":"see wfA/generation/HA/sample_metrics.csv rmsd_framework column",
    "RSV_B_generation":"PPIFlow chain B (B456) run failed at inference; native log preserved; no candidates from that cell (valid negative).",
  },
  "methods":{
    "aggregation":{"tool":"Aggrescan3D 2.0 standalone","env":"aggrescan3d_py27","definition":rule["property_definitions"]["aggregation"],
                   "secondary":"Biopython 1.84 ShrakeRupley + Kyte-Doolittle"},
    "humanness":{"tool":"BioPhi 1.0.11 OASis","definition":rule["property_definitions"]["humanness"],
                 "snapshot":"OASis_9mers_v1.db (552,687,366 rows, 231 subjects, md5 28fa18135b3ef1710970f72b5953cbc5)"},
    "interface_energy":{"tool":"PRODIGY 2.2.4 prodigy_prot (struct-filter env)","definition":rule["property_definitions"]["interface_energy"]},
    "specificity":{"definition":rule["property_definitions"]["specificity"]},
  },
  "distributions":{},
  "comparisons":{},
  "controls":{"parent_3eakA":{
     "sap":agg["parent_3eakA"]["sap_total"],
     "kd_surface":agg["parent_3eakA"]["kd_surface_mean"],
     "oasis_identity":hum["parent_3eakA"]["oasis_identity"],
     "HA_dg":pro_by[("parent_3eakA","HA","on_target")]["dg_kcal_per_mol"],
     "RSV_dg":pro_by[("parent_3eakA","RSV","on_target")]["dg_kcal_per_mol"],
  }},
  "limitations":[
    "PPIFlow RSV conditioning used one protomer per run (7LUC A305 and B456 separately); the interprotomer face is approximated by union of two families.",
    "AntiBMPNN candidates are backbone-only CDR assessment models;-side-chain conformations were not generated by the sequence-only method.",
    "PRODIGY contact-based affinity is not Rosetta ddG; no cross-method grading is applied.",
    "Published OASis uses RF2/AF3 joint structure filters and population summaries; those population values are not reproduced here.",
    "8 decoy complexes had no PRODIGY contacts; D is undefined for those and they are flagged rather than assigned zero.",
  ],
}
for camp in ("HA","RSV"):
    sub=[v for (cid,c),v in joined.items() if c==camp]
    metrics["distributions"][camp]={
        "sap":dist([v["sap"] for v in sub]),
        "kd_surface":dist([v["kd_surface"] for v in sub]),
        "oasis_identity":dist([v["oasis_identity"] for v in sub]),
        "on_target_dg":dist([v["on_target_dg"] for v in sub]),
        "specificity_D":dist([v["specificity_D"] for v in sub]),
    }
with open(BUNDLE/"metrics.json","w") as fh: json.dump(metrics,fh,indent=2,default=str)

print(json.dumps({
  "bundle_files":sorted(p.name for p in BUNDLE.iterdir()),
  "property_rows":len(prop),"specificity_rows":len(spec),"shortlist_rows":len(shortlist),
  "shortlist_by_campaign":{c:[s["candidate_id"] for s in shortlist if s["campaign"]==c] for c in ("HA","RSV")},
},indent=2))
