extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	# --- SectorPreset.removeContent() (N2688, core/src/mindustry/type/SectorPreset.java)
	var cleared: Dictionary = state.source_sector_preset_remove_content_state(true, true)
	proof["sector_preset_remove_content_clears_self"] = cleared.get("sector_preset_cleared") == true
	proof["sector_preset_remove_content_keeps_other"] = state.source_sector_preset_remove_content_state(true, false).get("sector_preset_cleared") == false
	proof["sector_preset_remove_content_no_sector"] = state.source_sector_preset_remove_content_state(false, true).get("sector_preset_cleared") == false
	proof["sector_preset_remove_content_both_false"] = state.source_sector_preset_remove_content_state(false, false).get("sector_preset_cleared") == false
	proof["sector_preset_remove_content_result_keys"] = cleared.size() == 1 and cleared.has("sector_preset_cleared")
	proof["sector_preset_remove_content_bool_type"] = typeof(cleared.get("sector_preset_cleared")) == TYPE_BOOL
	proof["sector_preset_remove_content_deterministic"] = state.source_sector_preset_remove_content_state(true, true).get("sector_preset_cleared") == true
	proof["sector_preset_remove_content_second_call"] = state.source_sector_preset_remove_content_state(true, false).get("sector_preset_cleared") == false

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08SectorPresetRemoveContentProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
