extends Node

const registry_state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- Sector.name() (N2627):
	# Sector.name() (Sector.java:153-162):
	#     public String name(){
	#         if(preset != null && info.name == null && (preset.requireUnlock || preset.showHidden)){
	#             return preset.localizedName;
	#         }
	#         if(info.name == null && planet.sectors.size == 1){
	#             return planet.localizedName;
	#         }
	#         return info.name == null ? id + "" : info.name;
	#     }
	# TRAP (branch order): the preset branch is checked before the
	# single-sector branch, and the info-name check comes last.

	# The preset branch wins when the info has no name and the preset
	# requires unlock.
	proof["name_preset_branch_returns_localized"] = registry_state.source_sector_name_state(true, null, true, false, "Erekir Preset", 3, "Erekir", 7).get("name") == "Erekir Preset"

	# The preset branch also wins when the preset is shown hidden.
	proof["name_preset_hidden_branch"] = registry_state.source_sector_name_state(true, null, false, true, "Erekir Preset", 3, "Erekir", 7).get("name") == "Erekir Preset"

	# A preset that neither requires unlock nor is hidden falls
	# through to the single-sector planet branch.
	proof["name_preset_no_unlock_falls_through"] = registry_state.source_sector_name_state(true, null, false, false, "Erekir Preset", 1, "Erekir", 7).get("name") == "Erekir"

	# A single-sector planet lends its own name when the info has
	# no name and there is no preset.
	proof["name_single_sector_planet_branch"] = registry_state.source_sector_name_state(false, null, false, false, "Erekir Preset", 1, "Erekir", 7).get("name") == "Erekir"

	# A multi-sector planet with no info name falls back to the id
	# as a string.
	proof["name_multi_sector_falls_to_id"] = registry_state.source_sector_name_state(false, null, false, false, "Erekir Preset", 3, "Erekir", 7).get("name") == "7"

	# A present info name wins over everything, even a preset that
	# requires unlock.
	proof["name_info_present_wins"] = registry_state.source_sector_name_state(true, "My Sector", true, false, "Erekir Preset", 1, "Erekir", 7).get("name") == "My Sector"

	# The value is a real String, not an int.
	var result: Dictionary = registry_state.source_sector_name_state(false, null, false, false, "Erekir Preset", 3, "Erekir", 7)
	proof["name_returns_string"] = typeof(result.get("name")) == TYPE_STRING

	# The result carries exactly the one envelope key.
	proof["name_result_has_name_key"] = result.size() == 1 and result.has("name")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorNameProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
