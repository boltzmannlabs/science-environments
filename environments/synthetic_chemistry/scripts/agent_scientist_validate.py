#!/usr/bin/env python3
"""Agent Scientist run 2026-12-21: RDKit structure validation for tasks 007-011.

Validates every supplied input structure with RDKit, records canonical SMILES,
molecular formula and molecular weight, and checks identity against the
canonical SMILES declared in each task README. Writes one
structure_validation.json per task under results/<task-id>/RUN-001/artifacts/.

Provenance: run 2026-12-21, automated Agent Scientist loop.
No experimental data is produced or claimed by this script.
"""
import json
import os
import sys
from datetime import datetime, timezone

from rdkit import Chem
from rdkit.Chem import Descriptors, rdMolDescriptors

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # synthetic_chemistry/

TASKS = {
    "task-007-pdnhc-suzuki-solvent-screen": {
        "structures": {
            "4-chlorotoluene": {"smiles": "Cc1ccc(Cl)cc1", "role": "reactant_aryl_chloride",
                                 "declared_canonical": "Cc1ccc(Cl)cc1", "declared_formula": "C7H7Cl"},
            "phenylboronic acid": {"smiles": "OB(O)c1ccccc1", "role": "reactant_boronic_acid",
                                    "declared_canonical": "OB(O)c1ccccc1", "declared_formula": "C6H7BO2"},
            "4-phenyltoluene": {"smiles": "Cc1ccc(-c2ccccc2)cc1", "role": "target_product",
                                 "declared_canonical": "Cc1ccc(-c2ccccc2)cc1", "declared_formula": "C13H12"},
        },
        "reaction": "4-chlorotoluene + phenylboronic acid -> 4-phenyltoluene (Suzuki-Miyaura, Pd/NHC)",
    },
    "task-008-bayesian-optimization-flow-suzuki": {
        "structures": {
            "4,4,5,5-tetramethyl-2-p-tolyl-1,3,2-dioxaborolane": {
                "smiles": "Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1", "role": "reactant_boronate_ester",
                "declared_canonical": "Cc1ccc(B2OC(C)(C)C(C)(C)O2)cc1", "declared_formula": "C13H19BO2"},
            "o-bromobenzonitrile": {"smiles": "N#Cc1ccccc1Br", "role": "reactant_aryl_bromide",
                                     "declared_canonical": "N#Cc1ccccc1Br", "declared_formula": "C7H4BrN"},
            "2-cyano-4'-methylbiphenyl": {"smiles": "Cc1ccc(-c2ccccc2C#N)cc1", "role": "target_product",
                                           "declared_canonical": "Cc1ccc(-c2ccccc2C#N)cc1", "declared_formula": "C14H11N"},
        },
        "reaction": "boronate ester + o-bromobenzonitrile -> 2-cyano-4'-methylbiphenyl (Suzuki-Miyaura, Pd(OAc)2/PPh3)",
    },
    "task-009-sac-buchwald-hartwig-amination": {
        "structures": {
            "iodobenzene": {"smiles": "Ic1ccccc1", "role": "reactant_aryl_iodide",
                             "declared_canonical": "Ic1ccccc1", "declared_formula": "C6H5I"},
            "morpholine": {"smiles": "C1CCOCC1", "role": "reactant_amine",
                            "declared_canonical": "C1CCOCC1", "declared_formula": "C5H10O"},
            "N-phenylmorpholine": {"smiles": "c1ccc(N2CCOCC2)cc1", "role": "target_product",
                                    "declared_canonical": "c1ccc(N2CCOCC2)cc1", "declared_formula": "C10H13NO"},
        },
        "reaction": "iodobenzene + morpholine -> N-phenylmorpholine (Buchwald-Hartwig C-N amination, Pd1@C3N4)",
    },
    "task-010-adagrasib-second-gen-process": {
        "structures": {
            "adagrasib (MRTX849)": {
                "smiles": "C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N",
                "role": "target_api",
                "declared_canonical": "C=C(F)C(=O)N1CCN(c2nc(OCC3CCCN3C)nc3c2CCN(c2cccc4cccc(Cl)c24)C3)CC1CC#N",
                "declared_formula": "C32H35ClFN7O2"},
        },
        "reaction": "multistep API synthesis audit; late-stage amide coupling; SNAr; salt formation",
    },
    "task-011-ceritinib-doe-scaleup": {
        "structures": {
            "ceritinib (Zactima, LDK378)": {
                "smiles": "Cc1cc(Nc2ncc(Cl)c(Nc3ccccc3S(=O)(=O)C(C)C)n2)c(OC(C)C)cc1C1CCNCC1",
                "role": "target_api",
                "declared_canonical": "Cc1cc(Nc2ncc(Cl)c(Nc3ccccc3S(=O)(=O)C(C)C)n2)c(OC(C)C)cc1C1CCNCC1",
                "declared_formula": "C28H36ClN5O3S"},
            "2,4-dichloropyrimidine": {"smiles": "Clc1cnc(Cl)nc1", "role": "fragment_snar_electrophile",
                                        "declared_canonical": "Clc1cnc(Cl)nc1", "declared_formula": "C4H2Cl2N2"},
            "2-isopropylsulfonylaniline": {"smiles": "CC(C)S(=O)(=O)c1ccccc1N", "role": "fragment_snar_nucleophile_1",
                                            "declared_canonical": "CC(C)S(=O)(=O)c1ccccc1N", "declared_formula": "C9H13NO2S"},
            "4-(piperidin-4-yl)-2-isopropoxy-5-methylaniline": {
                "smiles": "Cc1cc(N)c(OC(C)C)cc1C1CCNCC1", "role": "fragment_snar_nucleophile_2",
                "declared_canonical": "Cc1cc(N)c(OC(C)C)cc1C1CCNCC1", "declared_formula": "C15H24N2O"},
        },
        "reaction": "ceritinib structure/route reasoning + representative SNAr on 2,4-dichloropyrimidine; DoE plan exercise",
    },
}


def validate_task(task_id, spec):
    entries = {}
    all_ok = True
    for name, info in spec["structures"].items():
        mol = Chem.MolFromSmiles(info["smiles"])
        ok = mol is not None
        rec = {
            "input_smiles": info["smiles"],
            "role": info["role"],
            "parse_ok": ok,
            "rdkit_canonical_smiles": None,
            "formula": None,
            "molecular_weight_g_mol": None,
            "matches_declared_canonical": None,
            "matches_declared_formula": None,
        }
        if ok:
            canon = Chem.MolToSmiles(mol)
            rec["rdkit_canonical_smiles"] = canon
            rec["formula"] = rdMolDescriptors.CalcMolFormula(mol)
            rec["molecular_weight_g_mol"] = round(Descriptors.MolWt(mol), 3)
            rec["matches_declared_canonical"] = (canon == info["declared_canonical"])
            rec["matches_declared_formula"] = (rec["formula"] == info["declared_formula"])
            if not (rec["matches_declared_canonical"] and rec["matches_declared_formula"]):
                all_ok = False
        else:
            all_ok = False
        entries[name] = rec
    return {
        "task_id": task_id,
        "reaction": spec["reaction"],
        "validated_at_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "rdkit_version": Chem.rdBase.rdkitVersion,
        "run_provenance": "Agent Scientist loop run 2026-12-21; automated, no experimental data",
        "all_structures_valid": all_ok,
        "structures": entries,
    }


def main():
    out_root = sys.argv[1] if len(sys.argv) > 1 else BASE
    for task_id, spec in TASKS.items():
        result = validate_task(task_id, spec)
        d = os.path.join(out_root, "results", task_id, "RUN-001", "artifacts")
        os.makedirs(d, exist_ok=True)
        path = os.path.join(d, "structure_validation.json")
        with open(path, "w") as f:
            json.dump(result, f, indent=2)
        n_ok = sum(1 for v in result["structures"].values() if v["parse_ok"])
        print(f"{task_id}: {n_ok}/{len(result['structures'])} valid, "
              f"all_match={result['all_structures_valid']} -> {path}")


if __name__ == "__main__":
    main()