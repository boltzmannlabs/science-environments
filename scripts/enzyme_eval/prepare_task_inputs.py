"""On-demand public input fetcher for enzyme tasks.

Reads `tasks/<task_dir>/inputs/input_manifest.json` and downloads any declared
public RCSB PDB structures and FASTA sequences into a local workspace directory
before launching a run, recording SHA-256 checksums without modifying tracked git files.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import urllib.request


def _download_with_sha256(url: str, dest: Path) -> str:
    dest.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url, timeout=30) as resp:
        data = resp.read()
    dest.write_bytes(data)
    return hashlib.sha256(data).hexdigest()


def prepare_inputs(manifest_path: Path, out_dir: Path) -> dict:
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    pub = manifest.get("public_inputs", {})
    pdb_ids = pub.get("pdb_ids", [])
    uniprot_ids = pub.get("uniprot_ids", [])
    out_dir.mkdir(parents=True, exist_ok=True)
    fetched: list[dict] = []
    errors: list[dict] = []

    for pdb_id in pdb_ids:
        pdb_upper = pdb_id.upper()
        pdb_dest = out_dir / f"{pdb_upper}.pdb"
        fasta_dest = out_dir / f"{pdb_upper}.fasta"
        try:
            pdb_sha = _download_with_sha256(f"https://files.rcsb.org/download/{pdb_upper}.pdb", pdb_dest)
            fasta_sha = _download_with_sha256(f"https://www.rcsb.org/fasta/entry/{pdb_upper}", fasta_dest)
            fetched.append({
                "pdb_id": pdb_upper,
                "pdb_file": pdb_dest.name,
                "pdb_sha256": pdb_sha,
                "fasta_file": fasta_dest.name,
                "fasta_sha256": fasta_sha,
            })
        except Exception as exc:
            errors.append({"pdb_id": pdb_upper, "error": str(exc)})

    for uid in uniprot_ids:
        uid_upper = uid.upper()
        fasta_dest = out_dir / f"{uid_upper}.fasta"
        try:
            fasta_sha = _download_with_sha256(f"https://rest.uniprot.org/uniprotkb/{uid_upper}.fasta", fasta_dest)
            fetched.append({
                "uniprot_id": uid_upper,
                "fasta_file": fasta_dest.name,
                "fasta_sha256": fasta_sha,
            })
        except Exception as exc:
            errors.append({"uniprot_id": uid_upper, "error": str(exc)})

    starter_payload = {
        "task_id": manifest["task_id"],
        "environment_id": manifest["environment_id"],
        "public_inputs": pub,
    }
    (out_dir / "starter_inputs.json").write_text(json.dumps(starter_payload, indent=2) + "\n", encoding="utf-8")

    receipt = {
        "task_id": manifest["task_id"],
        "environment_id": manifest["environment_id"],
        "source_manifest": str(manifest_path),
        "fetched": fetched,
        "errors": errors,
    }
    (out_dir / "fetched_inputs_receipt.json").write_text(json.dumps(receipt, indent=2) + "\n", encoding="utf-8")
    return receipt


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare public inputs for an enzyme task run.")
    parser.add_argument("--manifest", type=Path, required=True, help="Path to tasks/<task>/inputs/input_manifest.json")
    parser.add_argument("--out-dir", type=Path, required=True, help="Target run workspace input directory")
    args = parser.parse_args()
    receipt = prepare_inputs(args.manifest, args.out_dir)
    print(json.dumps(receipt, indent=2))


if __name__ == "__main__":
    main()
