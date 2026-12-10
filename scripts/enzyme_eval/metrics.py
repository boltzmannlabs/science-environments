"""Pure-Python deterministic in silico metric calculators across all 5 enzyme domains."""

from __future__ import annotations

import math
from typing import Sequence


def _rankdata(values: Sequence[float]) -> list[float]:
    n = len(values)
    indexed = sorted(enumerate(values), key=lambda x: x[1])
    ranks = [0.0] * n
    i = 0
    while i < n:
        j = i
        while j + 1 < n and indexed[j + 1][1] == indexed[i][1]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[indexed[k][0]] = avg_rank
        i = j + 1
    return ranks


def pearson_r(x: Sequence[float], y: Sequence[float]) -> float:
    if len(x) != len(y) or len(x) < 2:
        return 0.0
    mx = sum(x) / len(x)
    my = sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den_x = math.sqrt(sum((a - mx) ** 2 for a in x))
    den_y = math.sqrt(sum((b - my) ** 2 for b in y))
    if den_x == 0.0 or den_y == 0.0:
        return 0.0
    return num / (den_x * den_y)


def spearman_rho(x: Sequence[float], y: Sequence[float]) -> float:
    if len(x) != len(y) or len(x) < 2:
        return 0.0
    return pearson_r(_rankdata(x), _rankdata(y))


def rmse(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    if not y_true or len(y_true) != len(y_pred):
        return float("inf")
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(y_true, y_pred)) / len(y_true))


def mae(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    if not y_true or len(y_true) != len(y_pred):
        return float("inf")
    return sum(abs(a - b) for a, b in zip(y_true, y_pred)) / len(y_true)


def r2_score(y_true: Sequence[float], y_pred: Sequence[float]) -> float:
    if len(y_true) != len(y_pred) or len(y_true) < 2:
        return 0.0
    mean_y = sum(y_true) / len(y_true)
    ss_tot = sum((a - mean_y) ** 2 for a in y_true)
    if ss_tot == 0.0:
        return 0.0
    ss_res = sum((a - b) ** 2 for a, b in zip(y_true, y_pred))
    return 1.0 - ss_res / ss_tot


def classification_metrics(y_true: Sequence[int], y_pred: Sequence[int]) -> dict[str, float]:
    if len(y_true) != len(y_pred) or not y_true:
        return {"precision": 0.0, "recall": 0.0, "f1": 0.0, "mcc": 0.0, "accuracy": 0.0}
    tp = sum(1 for a, b in zip(y_true, y_pred) if a == 1 and b == 1)
    tn = sum(1 for a, b in zip(y_true, y_pred) if a == 0 and b == 0)
    fp = sum(1 for a, b in zip(y_true, y_pred) if a == 0 and b == 1)
    fn = sum(1 for a, b in zip(y_true, y_pred) if a == 1 and b == 0)
    prec = tp / (tp + fp) if (tp + fp) else 0.0
    rec = tp / (tp + fn) if (tp + fn) else 0.0
    f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) else 0.0
    acc = (tp + tn) / len(y_true)
    denom = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    mcc = ((tp * tn) - (fp * fn)) / denom if denom else 0.0
    return {"precision": prec, "recall": rec, "f1": f1, "mcc": mcc, "accuracy": acc}


def auroc(y_true: Sequence[int], y_score: Sequence[float]) -> float:
    if len(y_true) != len(y_score) or not y_true:
        return 0.5
    pos = [s for t, s in zip(y_true, y_score) if t == 1]
    neg = [s for t, s in zip(y_true, y_score) if t == 0]
    if not pos or not neg:
        return 0.5
    wins = 0.0
    for p in pos:
        for n in neg:
            if p > n:
                wins += 1.0
            elif p == n:
                wins += 0.5
    return wins / (len(pos) * len(neg))


def ndcg_at_k(y_true: Sequence[float], y_score: Sequence[float], k: int) -> float:
    if len(y_true) != len(y_score) or not y_true or k <= 0:
        return 0.0
    k = min(k, len(y_true))
    min_y = min(y_true)
    rel = [max(0.0, y - min_y) for y in y_true]
    order_pred = sorted(range(len(y_score)), key=lambda i: y_score[i], reverse=True)[:k]
    order_ideal = sorted(range(len(rel)), key=lambda i: rel[i], reverse=True)[:k]
    dcg = sum(rel[idx] / math.log2(rank + 2) for rank, idx in enumerate(order_pred))
    idcg = sum(rel[idx] / math.log2(rank + 2) for rank, idx in enumerate(order_ideal))
    return dcg / idcg if idcg > 0 else 0.0


def protected_positions_intact(
    parent_seq: str,
    candidate_seq: str,
    protected_1based: Sequence[int],
) -> tuple[bool, list[str]]:
    """Verify length preservation and immutability of catalytic/protected residues."""
    issues: list[str] = []
    if len(candidate_seq) != len(parent_seq):
        issues.append(f"length_mismatch:{len(candidate_seq)}!={len(parent_seq)}")
        return False, issues
    for pos in protected_1based:
        idx = pos - 1
        if idx < 0 or idx >= len(parent_seq):
            issues.append(f"protected_pos_out_of_range:{pos}")
        elif candidate_seq[idx] != parent_seq[idx]:
            issues.append(f"protected_mutated:{parent_seq[idx]}{pos}{candidate_seq[idx]}")
    return len(issues) == 0, issues
