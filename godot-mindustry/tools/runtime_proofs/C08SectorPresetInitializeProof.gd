extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorPreset.initialize(Planet, int) (N2688, core/src/mindustry/type/SectorPreset.java)
	var r: Dictionary = state.source_sector_preset_initialize_state("groundZero", null, false, "serpulo", 15, {"groundZero": 3}, 10)
	proof["sector_preset_initialize_remap_applies"] = r.get("sector_index") == 3 and r.get("assigned_sector_index") == 3
	proof["sector_preset_initialize_generator_created_with_name"] = r.get("generator_created") == true and r.get("generator_file_name") == "groundZero"
	proof["sector_preset_initialize_original_position"] = r.get("original_position") == 15
	proof["sector_preset_initialize_preset_called"] = r.get("preset_called") == true and r.get("preset_sector_index") == 3
	proof["sector_preset_initialize_no_warn"] = r.get("warn_message") == null
	proof["sector_preset_initialize_result_keys"] = r.size() == 9 and r.has("sector_index") and r.has("warn_message")
	proof["sector_preset_initialize_planet_passthrough"] = r.get("planet") == "serpulo"
	proof["sector_preset_initialize_deterministic"] = state.source_sector_preset_initialize_state("groundZero", null, false, "serpulo", 15, {"groundZero": 3}, 10).get("sector_index") == 3

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetInitializeProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
