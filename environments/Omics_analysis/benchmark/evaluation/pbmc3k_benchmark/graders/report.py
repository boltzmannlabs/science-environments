"""Unavailable historical report grader; do not invent a replacement rubric."""


def grade(ctx, params):
    """Stop scoring rather than silently omit a historical rubric component."""
    raise RuntimeError(
        "The historical report grader is unavailable. Recover its original source "
        "before rescoring a rubric that includes report; saved evaluations remain "
        "historical evidence and have not been reproduced."
    )
