# Task 05 — Hypothesis generation

**Target:** Direct catalytic amidation (hindered pair) with microwave heating
**Phase status:** **Completed (computational)**

## Hypothesis

A multi-tool workflow can return ranked catalytic conditions, predict yields,
rank solvents and select a fixed protocol that maximizes the worst-performing
substrate class while limiting microwave time — without accessing withheld
experimental answers.

## Objective

Evaluate a multi-tool workflow for a blind, microwave-assisted, **catalytic**
direct amidation of a sterically hindered pair (2,6-dimethylaniline + o-toluic acid).

## Inputs

- Aryl amine: 2,6-dimethylaniline, `Nc1c(C)cccc1C`
- Aryl acid: 2-methylbenzoic acid, `O=C(O)c1ccccc1C`
- Target amide: N-(2,6-dimethylphenyl)-2-methylbenzamide, `O=C(Nc1c(C)cccc1C)c1ccccc1C`
- Constraint: `catalyst_required: true`; heating mode: microwave

## What was NOT established

- No catalyst identity in returned conditions.
- No microwave mode/time.
- No measured yield.
- No exact-pair designation paper.
