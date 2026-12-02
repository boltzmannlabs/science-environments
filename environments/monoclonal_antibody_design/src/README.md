# Source code

Reusable implementation belongs here. Run-specific preparation, inference and analysis code belongs under `runs/<task_id>/<run_id>/code/`.

```text
src/
├── README.md
├── archive_catalog.py
└── CODE_CATALOG.csv
```

`archive_catalog.py` inventories source files directly from run directories. `CODE_CATALOG.csv` records their paths and checksums.

[Run structure](../runs/README.md) · [Environment structure](../README.md)
