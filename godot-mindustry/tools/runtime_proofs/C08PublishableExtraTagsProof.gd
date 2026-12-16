extends Node

const state := preload("res://src/game/SourceContentRegistryRuntimeState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var r: Dictionary = state.source_publishable_extra_tags_state()
	var r2: Dictionary = state.source_publishable_extra_tags_state()
	proof["pet_tags_empty"] = r.get("tags") == []
	proof["pet_tags_is_array"] = r.get("tags") is Array
	proof["pet_capacity_zero"] = r.get("capacity") == 0
	proof["pet_repeat_empty"] = r2.get("tags") == []
	proof["pet_tags_not_shared"] = not is_same(r.get("tags"), r2.get("tags"))
	proof["pet_no_error_key"] = not r.has("error")
	proof["pet_result_is_dictionary"] = r is Dictionary
	proof["pet_tags_size_zero"] = r.get("tags").size() == 0
	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08PublishableExtraTagsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
