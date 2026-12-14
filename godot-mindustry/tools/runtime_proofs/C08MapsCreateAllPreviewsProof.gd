extends Node

const state := preload("res://src/game/SourceMapsState.gd")
const registry := preload("res://src/game/SourceSsotAccessorRuntimeState.gd")
const proof_state := preload("res://tools/runtime_proofs/RuntimeProofState.gd")


func _ready() -> void:
	var proof: Dictionary = {}

	var a: Dictionary = {"name": "a"}
	var b: Dictionary = {"name": "b"}
	var input: Array = [a, b]
	var r: Dictionary = state.source_maps_create_all_previews_state(input)
	proof["create_all_post_op"] = r.get("ops") == [["app_post", "create_all_previews"]]
	proof["create_all_list_unchanged_now"] = r.get("preview_list", []).size() == 2
	proof["create_all_queued_order"] = is_same(r.get("queued", [])[0], a) and is_same(r.get("queued", [])[1], b)
	proof["create_all_clear_after_post"] = r.get("clear_after_post") == true
	proof["create_all_error_texture"] = r.get("error_texture") == "sprites/error.png"
	var empty: Dictionary = state.source_maps_create_all_previews_state([])
	proof["create_all_empty"] = empty.get("queued", [1]).is_empty() and empty.get("ops") == [["app_post", "create_all_previews"]]
	var single: Dictionary = state.source_maps_create_all_previews_state([a])
	proof["create_all_single"] = single.get("queued", []).size() == 1 and is_same(single.get("queued", [])[0], a)
	proof["create_all_input_not_mutated"] = input.size() == 2

	var state_registry := registry.canonical_headquarter_registry_state()
	proof["registry_valid"] = state_registry.get("errors", []).is_empty()
	proof["one_headquarter_per_ssot"] = state_registry.get("one_headquarter_per_ssot", false)
	proof["matches"] = proof.values().all(func(value): return value == true)
	proof_state.write_proof("C08MapsCreateAllPreviewsProof", proof)
	if "--headless" in OS.get_cmdline_args():
		get_tree().quit(proof_state.exit_code(proof))
