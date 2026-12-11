extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorPreset.initialize(Planet, int, boolean) (N2688, core/src/mindustry/type/SectorPreset.java)
	var skipped: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", null, false, "serpulo", 15, true, {"groundZero": 3}, 10)
	proof["sector_preset_initialize_override_skips_remap"] = skipped.get("sector_index") == 5 and skipped.get("original_position") == 15
	var unassigned: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", null, false, "serpulo", -1, false, null, 10)
	proof["sector_preset_initialize_override_negative_one_warns"] = unassigned.get("sector_index") == -1 and unassigned.get("assigned_sector_index") == 0 and unassigned.get("preset_called") == false and unassigned.get("preset_sector_index") == null and unassigned.get("warn_message") == "Preset 'groundZero' doesn't have a sector assigned."
	var wrapped: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", null, false, "serpulo", -11, false, null, 10)
	proof["sector_preset_initialize_override_negative_wrap"] = wrapped.get("sector_index") == -1 and wrapped.get("preset_called") == false
	var kept: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", "map1", true, "serpulo", 4, false, null, 10)
	proof["sector_preset_initialize_override_generator_kept"] = kept.get("generator_created") == false and kept.get("generator_file_name") == null
	var named: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", "map1", false, "serpulo", 4, false, null, 10)
	proof["sector_preset_initialize_override_file_name_used"] = named.get("generator_created") == true and named.get("generator_file_name") == "map1"
	proof["sector_preset_initialize_override_data_null_keeps"] = kept.get("sector_index") == 4 and kept.get("preset_sector_index") == 4 and kept.get("warn_message") == null
	var remapped: Dictionary = state.source_sector_preset_initialize_override_state("groundZero", null, false, "serpulo", 15, false, {"groundZero": 25}, 10)
	proof["sector_preset_initialize_override_remap_modulo"] = remapped.get("sector_index") == 5 and remapped.get("original_position") == 15
	proof["sector_preset_initialize_override_result_keys"] = remapped.size() == 9 and remapped.has("assigned_sector_index")

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetInitializeOverrideProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
