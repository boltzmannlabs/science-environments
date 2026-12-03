#!/usr/bin/env python3
"""MAIN-owned, label-free batch scorer for task20.

Scoring inputs contain heavy/light only (no fitness/enrichment columns).
Two methods share the exact same row order and per-row identity:
  G1: pinned FLAb ProGen2-Small autoregressive token perplexity, H/L averaged.
  G2: pinned FLAb ESM-2 150M masked pseudo-perplexity, H/L averaged.
Writes one shard receipt per 500 rows with raw scores and cumulative hashes.
"""
import argparse, csv, hashlib, json, math, os, sys, time
from datetime import datetime, timezone

RUN = '/home/boltzmann10/new_agent_scienece_env/antibody_design/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
RESULTS = RUN + '/results/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z'
FREEZE = json.load(open(RUN + '/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/code/method_freeze.json'))
assert FREEZE['population']['expected_rows'] == 4275
assert FREEZE['label_isolation']['exposure_disclosure']


def utc():
    return datetime.now(timezone.utc).isoformat()


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(65536), b''):
            h.update(b)
    return h.hexdigest()


def read_panel(path):
    with open(path) as f:
        rows = list(csv.DictReader(f))
    assert 'fitness' not in rows[0] and 'enrichment' not in rows[0], 'label column in scoring input'
    assert len(rows) == 4275, ('unexpected panel size', len(rows))
    return rows


class ProGen2:
    def __init__(self, device):
        import torch
        from tokenizers import Tokenizer
        self.torch = torch
        wd = RUN + '/weights/progen2-small'
        sys.path.insert(0, wd)
        self.tok = Tokenizer.from_file(wd + '/tokenizer.json')  # pinned FLAb create_tokenizer_custom
        self.encode = lambda seq: self.tok.encode(seq).ids
        cache = '/home/boltzmann10/.cache/huggingface/modules/transformers_modules'
        sys.path.insert(0, cache)
        from transformers_modules.progen2_hyphen_small.modeling_progen import ProGenForCausalLM
        from transformers_modules.progen2_hyphen_small.configuration_progen import ProGenConfig
        cfg = ProGenConfig.from_pretrained(wd, local_files_only=True)
        self.model = ProGenForCausalLM.from_pretrained(wd, config=cfg, local_files_only=True, torch_dtype=torch.float16 if device == 'cuda' else torch.float32).to(device)
        self.model.eval()
        self.device = device
        torch.manual_seed(42)

    @staticmethod
    def _stable_key(d):
        # transformers auto tokenizers add special tokens by default for tokenization
        return list(d.get('added_tokens_decoder', {}).keys())

    def ppl(self, seq):
        t = self.torch
        ids = self.encode(seq)
        x = t.tensor(ids, dtype=t.long, device=self.device).unsqueeze(0)
        with t.no_grad():
            logits = self.model(x, labels=x).logits[0]
            logits = logits[:-1, 5:30]
            target = x[0, 1:] - 5
            assert target.min().item() >= 0 and target.max().item() < 25, 'token target outside 5..29'
            nll = t.nn.functional.cross_entropy(logits.float(), target).item()
        assert math.isfinite(nll)
        return math.exp(nll)


class ESM2:
    def __init__(self, device):
        import torch
        from transformers import EsmForMaskedLM, EsmTokenizer
        self.torch = torch
        wd = RUN + '/weights/esm2_t30_150M_UR50D'
        self.tok = EsmTokenizer.from_pretrained(wd, local_files_only=True)
        self.model = EsmForMaskedLM.from_pretrained(wd, local_files_only=True).to(device)
        self.model.eval()
        self.device = device
        torch.manual_seed(42)

    def ppl(self, seq):
        t = self.torch
        x = self.tok.encode(seq, return_tensors='pt')
        n = x.size(-1) - 2
        rep = x.repeat(n, 1)
        mask = t.ones(n + 1).diag(1)[:-2].bool()
        masked = rep.masked_fill(mask, self.tok.mask_token_id)
        labels = rep.masked_fill(masked != self.tok.mask_token_id, -100)
        with t.no_grad():
            loss = self.model(masked.to(self.device), labels=labels.to(self.device)).loss.item()
        assert math.isfinite(loss)
        return math.exp(loss)


SCORERS = {'G1_progen2_small': ProGen2, 'G2_esm2_150m': ESM2}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--method', required=True, choices=list(SCORERS))
    ap.add_argument('--start', type=int, required=True)
    ap.add_argument('--end', type=int, required=True)
    ap.add_argument('--device', default='cuda')
    args = ap.parse_args()
    rows = read_panel(RUN + '/src/task_020_flab_antibody_developability_ranking/run_001_subagent_20261129T105945Z/inputs/scoring_panel/panel_unlabeled.csv')
    assert 0 <= args.start < args.end <= len(rows)
    out = RESULTS + '/raw/scores_%s_%04d_%04d.csv' % (args.method, args.start, args.end)
    if os.path.exists(out):
        # Preserve existing native shard; never duplicate a completed scoring stage.
        print(json.dumps({'status': 'exists', 'path': out, 'sha256': sha(out)}))
        return
    scorer = SCORERS[args.method](args.device)
    chunk = rows[args.start:args.end]
    with open(out, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['row_id', 'source_row', 'pair_hash', 'method', 'heavy_ppl', 'light_ppl', 'mean_ppl', 'status', 'started_utc', 'finished_utc'])
        t0 = utc()
        for r in chunk:
            try:
                hp = scorer.ppl(r['heavy'])
                lp = scorer.ppl(r['light'])
                mp = (hp + lp) / 2.0
                assert all(math.isfinite(v) and v > 0 for v in (hp, lp, mp))
                w.writerow([r['row_id'], r['source_row'], r['pair_hash'], args.method, repr(hp), repr(lp), repr(mp), 'scored', t0, utc()])
            except Exception as e:
                w.writerow([r['row_id'], r['source_row'], r['pair_hash'], args.method, '', '', '', 'failed:' + type(e).__name__ + ':' + str(e)[:120], t0, utc()])
    print(json.dumps({'status': 'scored', 'path': out, 'sha256': sha(out), 'rows': len(chunk)}))


if __name__ == '__main__':
    main()
