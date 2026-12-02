from sci_tools import write_file
import json, hashlib

# Build a JSON plan (ledger import-plan requires JSON with workflows/endpoints/stages)
plan = {
  "workflows": [
    {
      "id": "wfA_ppiflow_codesign",
      "objective": "Antigen-conditioned CDR backbone+sequence codesign via PPIFlow (antigen-aware diffusion): test whether epitope-conditioned sampling produces valid fixed-framework VHH candidates with CDR3 length variation and interface competence.",
      "tool": "PPIFlow",
      "version": "ppiflow (commit of /home/boltzmann10/agent_sci_boltpro_errors_tools/PPIFlow; env ppiflow)"
    },
    {
      "id": "wfB_antibmpnn_frozen_backbone",
      "objective": "Frozen-backbone CDR sequence redesign via AntiBMPNN: with the parent 3EAK-A backbone held exactly, test whether CDR sequence optimization alone improves the four properties under the strictest fixed-framework interpretation.",
      "tool": "AntiBMPNN (antibmpnn_020)",
      "version": "boltzmann platform AntiBMPNN job 20261124-200150Z - 6aa5c2 (accepted; 16 sequences)"
    },
    {
      "id": "evaluation_shared",
      "objective": "Matched-protocol evaluation of all valid candidates: spatial aggregation propensity (Aggrescan3D + exposure-filtered KD), human-repertoire humanness, interface interaction energy (PRODIGY), and predicted cross-target specificity (two-point PRODIGY contrast, both directions).",
      "tool": "Aggrescan3D 2.0 / BioPhi-or-proxy / PRODIGY 2.2.4",
      "version": "aggregation: Aggrescan3D py27 env + Biopython KD; humanness: branch chosen by scout finding (recorded); PRODIGY: prodi-prot 2.2.4 (env struct-filter)"
    }
  ],
  "endpoints": [
    {"id": "EP1_aggregation_propensity",
     "definition": "Spatial surface aggregation propensity: (i) Aggrescan3D 2.0 standalone per-residue SAP on the canonical candidate structure (solvent exposure per Aggrescan's own treatment); (ii) exposure-filtered Kyte-Doolittle mean KD over residues with Shrake-Rupley relative exposure >0.3. Both scales retained separately; parent 3EAK on both scales as matched control.",
     "control_id": "parent_3eakA"},
    {"id": "EP2_humanness",
     "definition": "Human-repertoire prevalence-based humanness of the whole VHH and CDR scopes: BioPhi OASis subject-prevalence fraction (min-percent-subjects branch) if the OASis DB is provisioned, otherwise the documented 9-mer presence-fraction proxy from the approved tool-scout branch decision. Whole-VHH and CDR-specific results where supported; snapshot identity recorded.",
     "control_id": "parent_3eakA"},
    {"id": "EP3_interface_interaction_energy",
     "definition": "PRODIGY (prodigy-prot 2.2.4) interaction energy of each valid candidate in its intended-target pose (5VLI A+B for HA, 7LUC A+B(+C) for RSV), kcal/mol, identical partner selection across the panel; bound-complex vs separated-partners energy difference under one protocol. Parent 3EAK on the same poses as control.",
     "control_id": "parent_3eakA"},
    {"id": "EP4_cross_target_specificity",
     "definition": "Per-candidate two-point PRODIGY contrast D = G_decoy - G_intended (positive = intended-target-favored): HA candidates vs RSV (7LUC A+B(+C)) and RSV candidates vs HA (5VLI A+B), using the same S3-style epitope-guided placement protocol for decoy complexes; zero-denominator normalized fractions reported as undefined.",
     "control_id": "parent_3eakA"}
  ],
  "stages": []
}
path = "/home/boltzmann10/new_agent_scienece_env/antibody_design/task_006_vhh_ha_rsv_fixed_framework_design/.execution/plan.json"
with open(path, "w") as f:
    json.dump(plan, f, indent=2)
print("plan written:", path)
