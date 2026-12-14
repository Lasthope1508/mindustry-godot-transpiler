extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var tags: Dictionary = {"name": "x", "author": "y"}
	var saved: Dictionary = {"name": "x"}
	var r: Dictionary = state.source_maps_save_map_state(tags, saved)
	proof["save_map_embed_true"] = r.get("embed_assets") == true
	proof["save_map_map_identity"] = is_same(r.get("map"), saved)
	var ops: Array = r.get("ops", [])
	proof["save_map_tags_identity"] = ops.size() == 1 and is_same(ops[0].get("base_tags"), tags)
	proof["save_map_op_kind"] = ops[0].get("op") == "save_map" and ops[0].get("embed_assets") == true
	var null_map: Dictionary = state.source_maps_save_map_state(tags, null)
	proof["save_map_null_map"] = null_map.get("map") == null and null_map.get("embed_assets") == true
	var empty: Dictionary = state.source_maps_save_map_state({}, saved)
	proof["save_map_empty_tags"] = empty.get("ops", [])[0].get("base_tags", {"x": 1}).is_empty()
	proof["save_map_single_op"] = ops.size() == 1
	proof["save_map_tags_not_copied"] = tags.size() == 2 and tags.get("name") == "x"

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsSaveMapProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
