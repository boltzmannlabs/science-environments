# wf6 — ToolUniverse registry/feasibility findings

Date: 2026-11-19. Run: sa-2-5d16fa66 (continuation of sa-2-dbd68e48). No GPU, no inference, no Boltzmann jobs.

## Install status: INSTALLED (dedicated venv, not base env)

- Venv: `/home/boltzmann10/.sci/environments/science-tooluniverse/gen-812c282f59a14dcc8dfe6948f9aed76c/venv` (Python 3.14)
- Verified live: `venv/bin/python -c "from tooluniverse import ToolUniverse"` → `ToolUniverse class ok`. CLI `tooluniverse` present in `venv/bin/`.
- Base `python3` / `pip show ToolUniverse` → `ModuleNotFoundError: No module named 'ToolUniverse'` / `WARNING: Package(s) not found` — registry work must use the venv interpreter.

## Credential status: NO KEYS PRESENT

- `/home/boltzmann10/.tooluniverse/` contains only `profile.yaml`, `cache.sqlite(+wal/shm)`. The documented API-key file `.tooluniverse/.env` does not exist (`cat: .env: No such file or directory`).
- `profile.yaml` is the factory default (all categories, cache on, LLM block commented out). No credentials are configured anywhere on disk for this profile.

## Registry inventory (from prior session dump, `registry_query_raw.txt`)

628 submodules / 719 root tool classes. Antibody-adjacent hits include AntibodyRegistryTool, SAbDabTool, TheraSAbDabTool, ESMFoldTool, ESM2VariantEffectTool, Boltz2DockingTool, AlphaFoldRESTTool, FoldseekTool, ProteinsPlusRESTTool and ~40 more (full list in `registry_query_raw.txt`).

## Feasibility verdict

FEASIBLE_KEYLESS_READONLY: registry enumeration and keyless REST lookup tools (SAbDab/TheraSAbDab/AlphaFold/EBI Proteins) are usable for reference/evidence lookups (e.g. LCAT Fab reference structures, therapeutic-antibody context) via the venv. NOT FEASIBLE here: any key-gated or GPU-inference ToolUniverse tool (ESM/ESMFold/Boltz2Docking require local model weights + GPU; LLM/agentic tools require the absent `.env` keys). No antibody **generation** capability exists in the registry that could serve task_004 CDR-H3 reconstruction; registry value is reference-data enrichment only, and even that is bounded by missing credentials for any protected endpoint.
