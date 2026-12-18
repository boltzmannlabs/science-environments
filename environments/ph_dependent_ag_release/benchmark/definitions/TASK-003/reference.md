# Benchmark definition — TASK-003 (Histidine-free antibody C08 pH-dependent contact frequency)

- **Task definition:** [TASK-003](../../../tasks/TASK-003-histidine-free-antibody-ph-dependent-contact-frequency/task.md)
- **Target:** `C08` / `TPL0197_01_C08` paired heavy/light variable domains (`scFv`, `254 aa`, `0` His, `9` Glu)
- **Primary endpoints:**
  1. Light-chain `Glu55`–`Ser56` interaction frequency at `pH 7.4` vs `pH 5.5` (and sensitivity branch `pH 5.0` if acidic assignment unresolved).
  2. Heavy-chain intramolecular `Glu`–`Glu` hydrogen-bond occupancy across neutral and acidic pH.
- **Required workflow & gates:** Constant-pH MD + enhanced sampling/clustering/unbiased dynamics under matched `pH 7.4` and `pH 5.5` conditions; fail-closed reporting when a lambda-dynamics/CpH engine is unavailable.
