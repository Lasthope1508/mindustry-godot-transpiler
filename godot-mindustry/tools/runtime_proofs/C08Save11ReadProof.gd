extends Node

const state := preload("res://src/game/SourceSaveIOState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}
	var r: Dictionary = state.source_save11_read_state("ctx_a", "", "")
	proof["region_order_with_patches"] = r.get("ops") == [["read_region", "meta", "ctx_a"], ["read_region", "content"], ["read_region", "patches"], ["read_region", "map", "ctx_a"], ["read_region", "entities"], ["read_region", "markers"], ["read_region", "custom"], ["set_temporary_mapper", null]]
	var meta: Dictionary = state.source_save11_read_state("ctx_a", "meta", "IOException")
	proof["meta_throw_no_clear"] = meta.get("mapper_cleared") == false and meta.get("ops").size() == 1
	var content: Dictionary = state.source_save11_read_state("ctx_a", "content", "IOException")
	proof["content_throw_no_clear"] = content.get("mapper_cleared") == false and content.get("ops").size() == 2
	var patches: Dictionary = state.source_save11_read_state("ctx_a", "patches", "IOException")
	proof["patches_throw_clears"] = patches.get("mapper_cleared") == true and patches.get("ops")[-1] == ["set_temporary_mapper", null]
	var map: Dictionary = state.source_save11_read_state("ctx_a", "map", "IOException")
	proof["map_throw_clears"] = map.get("mapper_cleared") == true and map.get("completed") == false
	var markers: Dictionary = state.source_save11_read_state("ctx_a", "markers", "IOException")
	proof["markers_throw_clears"] = markers.get("mapper_cleared") == true and markers.get("completed") == false
	var custom: Dictionary = state.source_save11_read_state("ctx_a", "custom", "IOException")
	proof["custom_throw_clears"] = custom.get("mapper_cleared") == true and custom.get("completed") == false
	proof["completed_clears"] = r.get("mapper_cleared") == true and r.get("completed") == true and r.get("error") == ""

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08Save11ReadProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
