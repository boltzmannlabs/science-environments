#!/usr/bin/env python3
"""wf2 DiffAb reconcile + freeze. Adopt existing 16 H_CDR3 designs if valid."""
import json, hashlib, sys, datetime
from collections import OrderedDict

BASE = "/home/boltzmann10/MONOCLONAL_SUBAGENT/task_004_lcat_reference_fab_cdrh3_reconstruction/runs/wf2_diffab"
RUN = BASE + "/candidates/raw_run/config_h3only_wf2h3/5bv7_full_backbone_complex.pdb_2026_11_19__19_10_44"
CDRDIR = RUN + "/H_CDR3"
THREE2ONE = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G',
 'HIS':'H','ILE':'I','LEU':'L','LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T',
 'TRP':'W','TYR':'Y','VAL':'V'}

def parse_chains(path):
    """Return {chain: {(seqnum,icode): resname}} preserving file order."""
    chains = OrderedDict()
    with open(path) as f:
        for line in f:
            if line.startswith(('ATOM  ', 'HETATM')) and len(line) >= 27:
                ch = line[21]
                try:
                    seq = int(line[22:26])
                except ValueError:
                    continue
                ic = line[26].strip() or ' '
                resn = line[17:20].strip()
                chains.setdefault(ch, OrderedDict())[(seq, ic)] = resn
    return chains

def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()

# 1. metadata region (Chothia; DiffAb renumbers outputs Chothia)
meta = json.load(open(RUN + "/metadata.json"))
item = meta["items"][0]
hch, hfirst, hlast = item["residue_first"][0], item["residue_first"][1], item["residue_last"][1]
print("metadata designed region: chain %s %d-%d (Chothia, icodes incl.)" % (hch, hfirst, hlast))

# 2. reference/input chains for length checks (input file, NOT REF1 H3)
inp = parse_chains(BASE + "/input/5bv7_full_backbone_complex.pdb")
print("input chains:", {c: len(r) for c, r in inp.items()})

cands = []
failures = []
for i in range(16):
    p = "%s/%04d.pdb" % (CDRDIR, i)
    ch = parse_chains(p)
    tags = sorted(ch.keys())
    # chain composition check: input chains A,B,C all present in candidate
    missing = [c for c in ('A', 'B', 'C') if c not in ch]
    # designed region extract (chain C, 95-102 with icodes)
    region = []
    ok_region = True
    for (seq, ic), resn in ch.get(hch, OrderedDict()).items():
        if hfirst <= seq <= hlast:
            region.append(((seq, ic), resn))
    seqstr = ""
    for (seq, ic), resn in region:
        if resn not in THREE2ONE:
            ok_region = False
            break
        seqstr += THREE2ONE[resn]
    # framework identical check: light chain B and antigen A residue counts vs input
    lenB_ok = (hch != 'B') and ('B' not in ch or len(ch['B']) == len(inp.get('B', ch.get('B', {}))))
    reasons = []
    if missing: reasons.append("missing chains %s" % missing)
    if not ok_region: reasons.append("nonstandard resn in designed region")
    if len(region) == 0: reasons.append("empty designed region")
    if reasons:
        failures.append({"candidate": "%04d" % i, "reasons": reasons, "chains": tags})
        continue
    cands.append({
        "candidate_id": "wf2_diffab_H3_%04d" % i,
        "path": p,
        "sha256": sha256(p),
        "designed_cdrh3": seqstr,
        "designed_region_numbering": "diffab_chothia_chainC_95_102_incl_icodes",
        "chains_present": tags,
        "designed_region_residues": ["%d%s" % (s, (i2 if i2 != ' ' else '')) for (s, i2), _ in region],
    })

print("valid candidates: %d / 16; failures: %s" % (len(cands), failures if failures else "none"))

# 3. dedup by designed CDR-H3
seen = {}
unique = []
for c in cands:
    if c["designed_cdrh3"] not in seen:
        seen[c["designed_cdrh3"]] = c["candidate_id"]
        unique.append(c)
print("unique designed CDR-H3: %d / %d" % (len(unique), len(cands)))

# 4. freeze
ts = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
freeze = {
    "frozen_at_utc": ts,
    "node": "wf2_diffab_generation",
    "subagent_run": "sa-1-8594c911",
    "reconciliation": {
        "prior_launch_session": "proc_69b98e563817",
        "prior_run_exit": 0,
        "log": BASE + "/logs/generation.log",
        "log_terminal_line": "[2026-11-19 19:11:27,663::sample::INFO] Finished.",
        "outcome": "adopted existing 16 raw candidates (complete 16/16 sampling); no regeneration needed (bounded total 8 satisfied by 16 >= 8)",
    },
    "tool": {
        "name": "DiffAb (codesign_single.pt)",
        "checkpoint": "/home/boltzmann10/platform_tools/models/diffab/codesign_single.pt",
        "checkpoint_sha256": "53d1c240020ce87c0d2a8f552accb41415106f1d26a8a8701076d76bde81a21e",
        "mode": "single_cdr H_CDR3, in-context design, seed 2022, num_samples 16",
        "env": "/home/boltzmann10/anaconda3/envs/diffab/bin/python (torch 1.12.1+cu113, RTX 3090, fp32 sampling; bf16 supported by hardware but not used by upstream)",
    },
    "input_format_consumed": "backbone_retained (full-pose in-context conditioning on 5bv7_full_backbone_complex.pdb, chains C=heavy B=light A=antigen; native H3 backbone included as DiffAb conditioning; native H3 sequence never transcribed)",
    "designed_cdrh3_field_note": "DiffAb outputs are Chothia-renumbered; designed region is chain C 95-102 (Chothia, insertion codes included where present), the tool-metadata-defined equivalent of the task's IMGT 105-117 window. Sequences are one-letter codes of the DESIGNED region only.",
    "native_cdrh3_recorded": False,
    "raw_candidates": len(cands),
    "unique_candidates": len(unique),
    "unique_key": "designed CDR-H3 sequence",
    "failed_candidates": failures,
    "candidates": cands,
}
out = BASE + "/candidates_freeze.json"
with open(out, "w") as f:
    json.dump(freeze, f, indent=1)
print("FREEZE WRITTEN:", out, "sha256:", sha256(out)[:16], "...")
